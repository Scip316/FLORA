"""Load shared notebook definitions and execute notebooks in a real Python kernel.

Analysis source lives in topic notebooks. Only cells tagged flora-library are
imported for existing tests and notebook dependencies; findings never run on import.
"""
import argparse
import hashlib
import io
import json
import linecache
from pathlib import Path
from queue import Empty
import sys
import tempfile
import time
from types import ModuleType

PROJECT_ROOT = Path(__file__).resolve().parents[2]
NOTEBOOKS = {
    "eda": "EDA/notebooks/source_coverage/01_acquired_data.ipynb",
    "complete_eda": "EDA/notebooks/source_coverage/02_source_profiles.ipynb",
    "finish_eda": "EDA/notebooks/source_coverage/03_coverage_findings.ipynb",
    "preharvest_products": "EDA/notebooks/preharvest/01_products_reactions.ipynb",
    "retail_catalogue": "EDA/notebooks/preharvest/02_retail_inputs_fruits.ipynb",
    "product_chemistry": "EDA/notebooks/preharvest/03_product_compounds_crop_effects.ipynb",
    "retail_collection": "EDA/notebooks/preharvest/04_retail_catalogue_collection.ipynb",
    "chemistry_formulas": "EDA/notebooks/chemical_health/01_chemical_identity.ipynb",
    "chemical_health": "EDA/notebooks/chemical_health/02_health_evidence.ipynb",
    "malathion_case": "EDA/notebooks/chemical_health/03_malathion_malaoxon.ipynb",
    "reaction_health": "EDA/notebooks/chemical_health/04_reactions_health_food.ipynb",
    "product_chain": "EDA/notebooks/preharvest/05_product_fruit_health_chain.ipynb",
    "linked_databases": "EDA/notebooks/chemical_health/05_linked_databases.ipynb",
    "product_reaction_database": "EDA/notebooks/chemical_health/06_product_reaction_database.ipynb",
    "hypothesis_eda": "EDA/notebooks/monitoring/01_hypotheses.ipynb",
    "raw_fruit_eda": "EDA/notebooks/monitoring/02_concentrations_clusters.ipynb",
    "monitoring_followup": "EDA/notebooks/monitoring/03_reporting_origins.ipynb",
    "consolidate_assessment": "EDA/notebooks/retrieval/01_consolidated_evidence.ipynb",
    "shared_datasets": "EDA/notebooks/source_coverage/04_shared_datasets.ipynb",
}
DEPENDENCIES = {
    "eda": [], "complete_eda": ["eda"], "finish_eda": ["eda", "complete_eda"],
    "preharvest_products": ["eda"], "chemistry_formulas": ["eda"],
    "retail_catalogue": [],
    "product_chemistry": [],
    "retail_collection": [],
    "chemical_health": ["chemistry_formulas"], "hypothesis_eda": ["eda", "complete_eda"],
    "malathion_case": [],
    "reaction_health": [],
    "product_chain": [],
    "linked_databases": [],
    "product_reaction_database": [],
    "raw_fruit_eda": ["hypothesis_eda", "complete_eda"],
    "shared_datasets": [],
    "monitoring_followup": ["raw_fruit_eda"], "consolidate_assessment": ["eda"],
}


def text(cell):
    value = cell["source"]
    return "".join(value) if isinstance(value, list) else value


def read_notebook(path):
    notebook = json.loads(Path(path).read_text(encoding="utf-8"))
    if notebook.get("nbformat") != 4 or not isinstance(notebook.get("cells"), list):
        raise ValueError("Expected a version-4 notebook: " + str(path))
    ids = [cell["id"] for cell in notebook["cells"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate notebook cell IDs")
    return notebook


def source_bytes(path):
    """Fingerprint executable source, excluding changing notebook outputs."""
    path = Path(path)
    if path.suffix != ".ipynb":
        return path.read_bytes()
    notebook = read_notebook(path)
    cells = [{"type": cell["cell_type"], "source": text(cell),
              "tags": cell.get("metadata", {}).get("tags", [])}
             for cell in notebook["cells"]]
    return json.dumps(cells, sort_keys=True, ensure_ascii=False).encode("utf-8")


def source_sha256(path):
    return hashlib.sha256(source_bytes(path)).hexdigest()


def source_size(path):
    return len(source_bytes(path))


def hash_basis(path):
    return "notebook_source_cells" if Path(path).suffix == ".ipynb" else "file_bytes"


def figure_svg(figure):
    """Render a chart in memory; never create a standalone image file."""
    with io.StringIO() as buffer:
        figure.savefig(buffer, format="svg", metadata={"Date": None})
        return buffer.getvalue()


def display_figure(figure):
    """Display an inline vector chart and release the Matplotlib figure."""
    import matplotlib.pyplot as plt
    try:
        rendered = figure_svg(figure)
        from IPython.display import SVG, display
        display(SVG(data=rendered))
    finally:
        plt.close(figure)


def prepare_dependencies(name):
    for dependency in DEPENDENCIES[name]:
        load_module(dependency)


def load_into(name, namespace):
    prepare_dependencies(name)
    path = PROJECT_ROOT / NOTEBOOKS[name]
    notebook = read_notebook(path)
    cells = [text(cell) for cell in notebook["cells"]
             if cell["cell_type"] == "code" and "flora-library" in cell.get("metadata", {}).get("tags", [])]
    if not cells:
        raise ValueError("No importable definition cells: " + str(path))
    source = "\n\n".join(cells)
    namespace["__file__"] = str(path)
    namespace["__package__"] = ""
    linecache.cache[str(path)] = (len(source), None, source.splitlines(keepends=True), str(path))
    exec(compile(source, str(path), "exec"), namespace)
    return namespace


def load_module(name):
    if name not in NOTEBOOKS:
        raise ValueError("Unknown notebook module: " + name)
    existing = sys.modules.get(name)
    if existing is not None:
        location = Path(getattr(existing, "__file__", "")).resolve()
        if location not in [(PROJECT_ROOT / NOTEBOOKS[name]).resolve(),
                            (PROJECT_ROOT / "EDA/scripts" / (name + ".py")).resolve()]:
            raise ImportError("A different module already uses this name: " + name)
        return existing
    module = ModuleType(name)
    sys.modules[name] = module
    try:
        load_into(name, module.__dict__)
    except Exception:
        del sys.modules[name]
        raise
    return module


def execute_notebook(name, rebuild=False, sample=False, arguments=None, timeout=1800):
    """Execute every code cell in an isolated kernel and save actual outputs."""
    from jupyter_client import KernelManager

    path = PROJECT_ROOT / NOTEBOOKS[name]
    notebook = read_notebook(path)
    original_source = source_sha256(path)
    manager = KernelManager(kernel_name="python3")
    manager.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
    client = None
    profile = tempfile.TemporaryDirectory(prefix="flora-kernel-")
    try:
        import os
        environment = dict(os.environ, IPYTHONDIR=profile.name)
        manager.start_kernel(cwd=str(path.parent), env=environment,
                             extra_arguments=["--HistoryManager.hist_file=:memory:"])
        client = manager.client()
        client.start_channels()
        client.wait_for_ready(timeout=60)
        setup = "FLORA_REBUILD = " + repr(rebuild) + "\nFLORA_SAMPLE = " + repr(sample)
        if arguments:
            setup += "\nFLORA_ARGUMENTS = " + repr(arguments)
        cells = [{"cell_type": "code", "source": setup, "outputs": []}] + notebook["cells"]
        for number, cell in enumerate(cells):
            if cell["cell_type"] != "code":
                continue
            msg_id = client.execute(text(cell), allow_stdin=False, stop_on_error=True)
            cell["outputs"] = []
            deadline = time.monotonic() + timeout
            failure = None
            while True:
                if time.monotonic() >= deadline:
                    raise TimeoutError(f"Notebook {name}, cell {number} exceeded {timeout}s")
                try:
                    message = client.get_iopub_msg(timeout=5)
                except Empty:
                    if not manager.is_alive():
                        raise RuntimeError("Notebook kernel stopped: " + name)
                    continue
                if message.get("parent_header", {}).get("msg_id") != msg_id:
                    continue
                kind = message["header"]["msg_type"]
                content = message["content"]
                if kind == "status" and content["execution_state"] == "idle":
                    break
                if kind == "execute_input":
                    cell["execution_count"] = content["execution_count"]
                elif kind == "stream":
                    cell["outputs"].append({"output_type": "stream", "name": content["name"], "text": content["text"]})
                elif kind in {"display_data", "execute_result"}:
                    output = {"output_type": kind, "data": content["data"], "metadata": content.get("metadata", {})}
                    if kind == "execute_result":
                        output["execution_count"] = content["execution_count"]
                    cell["outputs"].append(output)
                elif kind == "error":
                    failure = content
                    cell["outputs"].append({"output_type": "error", **{key: content[key] for key in ["ename", "evalue", "traceback"]}})
                elif kind == "clear_output":
                    cell["outputs"] = []
            if failure:
                raise RuntimeError(f"Notebook {name}, cell {number}: {failure['ename']}: {failure['evalue']}")
        if source_sha256(path) != original_source:
            raise RuntimeError("Notebook source changed during execution: " + name)
        path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        if source_sha256(path) != original_source:
            raise RuntimeError("Saving notebook outputs changed source identity")
        print(f"PASSED {name}: executed code cells; rebuild={rebuild}, sample={sample}", flush=True)
    finally:
        if client is not None:
            client.stop_channels()
        if manager.has_kernel:
            manager.shutdown_kernel(now=True)
        profile.cleanup()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=[*NOTEBOOKS, "all"])
    parser.add_argument("--rebuild", action="store_true", help="Recompute exports; default displays existing results")
    parser.add_argument("--sample", action="store_true")
    args, extra = parser.parse_known_args()
    if extra[:1] == ["--"]:
        extra = extra[1:]
    failures = []
    for name in NOTEBOOKS if args.name == "all" else [args.name]:
        try:
            execute_notebook(name, args.rebuild, args.sample, extra)
        except (RuntimeError, TimeoutError, ValueError, OSError) as error:
            if args.name != "all":
                raise
            failures.append((name, str(error)))
            print(f"FAILED {name}: {error}", file=sys.stderr, flush=True)
    if failures:
        raise RuntimeError("Notebook failures: " + json.dumps(failures))


if __name__ == "__main__":
    main()
