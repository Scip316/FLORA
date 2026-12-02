"""Inline chart rendering preserves figures without external PNG copies."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "EDA/scripts"))
import notebook_support as support


class InlineFigureTests(unittest.TestCase):
    def test_chart_is_serialized_to_svg_in_memory(self):
        fig, ax = plt.subplots()
        self.addCleanup(plt.close, fig)
        ax.plot([1, 2], [3, 4])
        with patch.object(fig, "savefig", wraps=fig.savefig) as save:
            rendered = support.figure_svg(fig)
        self.assertIn("<svg", rendered)
        self.assertEqual(save.call_args.kwargs["format"], "svg")
        self.assertFalse(isinstance(save.call_args.args[0], (str, Path)))

    def test_display_failure_still_releases_figure(self):
        fig, _ = plt.subplots()
        with patch.object(support, "figure_svg", side_effect=RuntimeError("render failed")):
            with self.assertRaisesRegex(RuntimeError, "render failed"):
                support.display_figure(fig)
        self.assertFalse(plt.fignum_exists(fig.number))


if __name__ == "__main__":
    unittest.main()
