"""Reproduce pinned manufacturer-label/study PDFs using the shared downloader.

The supplemental manifest stays separate from the research batch manifest.
Existing raw paths are immutable. Newly downloaded PDFs are checked against the
known hash, byte size and page count before their final destination is created.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import tempfile

from pypdf import PdfReader
from pypdf.errors import PdfReadError

import acquire as shared

MANIFEST = shared.PROJECT_ROOT / 'data/catalogues/manufacturer_source_manifest.csv'
SUPPLEMENTAL_RAW = shared.RAW / 'manufacturer_labels'
FIELDS = ['source_id', 'url', 'local_file', 'bytes', 'sha256', 'pages', 'status',
          'role', 'retrieved_at_utc', 'error']


def source_target(row):
    """Preflight manifest paths without requesting a file or creating directories."""
    if not row['url'].startswith('https://'):
        raise ValueError('Manufacturer-source URLs must use HTTPS')
    if not re.fullmatch(r'[0-9a-fA-F]{64}', row['sha256']):
        raise ValueError('A pinned 64-character SHA-256 is required')
    if int(row['bytes']) <= 0 or int(row['pages']) <= 0:
        raise ValueError('Pinned byte size and PDF page count must be positive')
    target = shared.resolve_target(row, shared.PROJECT_ROOT / row['local_file'])
    if (not target.is_relative_to(SUPPLEMENTAL_RAW.resolve())
            or target.parent.name not in {'labels', 'studies'} or target.suffix.casefold() != '.pdf'):
        raise ValueError('Supplemental PDFs must be in manufacturer_labels/labels or manufacturer_labels/studies')
    return target


def verify_pdf(path, row):
    shared.validate(path, path.name)
    if path.stat().st_size != int(row['bytes']):
        raise ValueError('PDF size differs from the pinned source version')
    if hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256'].lower():
        raise ValueError('PDF SHA-256 differs from the pinned source version')
    pages = len(PdfReader(path).pages)
    if pages != int(row['pages']):
        raise ValueError('PDF page count differs from the pinned source version')
    return pages


def core_row(row, target):
    result = dict.fromkeys(shared.FIELDS, '')
    result.update(source_id=row['source_id'], file_name=target.name, url=row['url'],
        local_file=target.relative_to(shared.PROJECT_ROOT).as_posix(),
        bytes=row['bytes'], sha256=row['sha256'].lower(), status='acquired',
        retrieved_at_utc=row['retrieved_at_utc'])
    return result


def acquire_source(row):
    """Acquire one pinned file; keep original metadata fields on reuse/failure."""
    result = dict(row)
    staging = None
    try:
        target = source_target(row)
        request_row = core_row(row, target)
        if target.exists():
            verify_pdf(target, row)
            previous = {row['url']: request_row}
            acquired = shared.acquire(request_row, previous, target_path=target)
            if acquired['status'] != 'acquired':
                raise ValueError(acquired['error'])
            result.update(status='acquired', error='')
            return result
        # The shared downloader handles HTTPS, limits, signatures, partial files
        # and immutable destinations. Stage separately until pinned checks pass.
        shared.RAW.mkdir(parents=True, exist_ok=True)
        staging = Path(tempfile.mkdtemp(prefix='.manufacturer_download_', dir=shared.RAW)).resolve()
        if not staging.is_relative_to(shared.RAW.resolve()):
            raise ValueError('Unexpected staging directory outside data/raw')
        staged_target = staging / target.name
        acquired = shared.acquire(request_row, {}, target_path=staged_target)
        if acquired['status'] != 'acquired':
            raise ValueError(acquired['error'])
        verify_pdf(staged_target, row)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            raise ValueError('Destination appeared during acquisition; refusing overwrite')
        # Both resolved paths were checked before this within-RAW publication.
        shared.resolve_target(request_row, staged_target)
        shared.resolve_target(request_row, target)
        staged_target.rename(target)
        result.update(status='acquired', error='', retrieved_at_utc=acquired['retrieved_at_utc'])
    except (ValueError, OSError, PdfReadError) as error:
        result.update(status='failed', error=f'{type(error).__name__}: {error}')
    finally:
        if staging is not None:
            # Only our two explicitly named staging files may be removed; never
            # recursively remove a manifest destination or an unrelated directory.
            for candidate in [staging / Path(row['local_file']).name,
                              staging / (Path(row['local_file']).name + '.part')]:
                if candidate.parent.resolve() != staging or not staging.is_relative_to(shared.RAW.resolve()):
                    raise ValueError('Unexpected staging cleanup path')
                if candidate.exists():
                    candidate.unlink()
            staging.rmdir()
    return result


def load_manifest(path=None):
    path = MANIFEST if path is None else Path(path)
    with path.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames
        if fields is None or not set(FIELDS).issubset(fields):
            raise ValueError('Supplemental source manifest is missing required fields')
        rows = list(reader)
    if not rows:
        raise ValueError('Supplemental source manifest is empty')
    targets = [source_target(row) for row in rows]
    if len(set(targets)) != len(targets) or len({r['source_id'] for r in rows}) != len(rows):
        raise ValueError('Supplemental source IDs and destinations must be unique')
    return fields, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run', action='store_true', help='No network requests or writes')
    parser.add_argument('--sample', action='store_true', help='Only the first supplemental source')
    args = parser.parse_args()
    fields, rows = load_manifest()
    selected = rows[:1] if args.sample else rows
    if args.dry_run:
        print(json.dumps(dict(entries=len(selected), manifest=str(MANIFEST), sources=selected), indent=2))
        return
    results = [acquire_source(row) for row in selected]
    by_id = {row['source_id']: row for row in results}
    updated = [by_id.get(row['source_id'], row) for row in rows]
    if updated != rows:
        partial = MANIFEST.with_name(MANIFEST.name + '.part')
        if partial.exists():
            raise FileExistsError('Supplemental manifest partial already exists; refusing overwrite')
        shared.write_csv(partial, updated, fields)
        partial.replace(MANIFEST)
    print(json.dumps(dict(attempted=len(results), acquired=sum(r['status']=='acquired' for r in results),
        reused=sum(r == old for r, old in zip(results, selected)),
        results=[dict(source_id=r['source_id'], status=r['status'], error=r['error']) for r in results]), indent=2))
    if any(row['status'] != 'acquired' for row in results):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
