#!/usr/bin/env python3
"""Import the reviewed 0.3.2 snapshot. Dry-run; never overwrite existing files."""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "JJK_Support_Skills_0.3.2/"
SHA256 = "8e9e9b6745a8bf95e4d54b1ad4b34442a106bed373e52cfbdd0944ff000ac02f"
ARCHIVE = "docs/archive/v0.3.2/"
ROOT_FILES = {"package.json", "requirements-build.txt", "requirements-test.txt"}
ARCHIVE_DOCS = {"QA_REPORT.md", "SOURCES.md", "unit_tests.txt", "assets_checks.json", "assets_check_log.txt", "exact_changes.json", "clean_rebuild.json", "viewer_checks.json", "model_summary.json", "file_hashes_sha256.json"}
LEGACY_TOOLS = {"build_hwb_model.py", "build_visuals.py", "build_viewer.py", "check_viewer.py", "package_release.py", "viewer_shell.html"}
TEST_FILES = {"energy_core.test.mjs", "energy_runtime.test.mjs", "support_core.test.mjs", "support_runtime.test.mjs"}

def destination(rel: str) -> str | None:
    p = PurePosixPath(rel)
    if p.is_absolute() or ".." in p.parts or "\\" in rel or ":" in rel:
        raise ValueError(f"Unsafe path: {rel}")
    if rel in ROOT_FILES or rel.startswith(("behavior_pack/", "resource_pack/")):
        return rel
    if len(p.parts) == 3 and p.parts[0] == "models" and p.parts[1] in {"simple", "hwb", "fbe"} and (p.suffix in {".bbmodel", ".png"} or p.name == "construction.json"):
        return rel
    if len(p.parts) == 2 and p.parts[0] == "tests" and p.name in TEST_FILES:
        return rel
    if rel == "README_KO.md":
        return ARCHIVE + rel
    if len(p.parts) == 2 and ((p.parts[0] == "docs" and p.name in ARCHIVE_DOCS) or (p.parts[0] == "tools" and p.name in LEGACY_TOOLS) or rel == "tests/assets_check.py"):
        return ARCHIVE + rel
    return None

def checked_path(root: Path, relative: str) -> Path:
    path = root / relative
    for part in [path, *path.parents]:
        if part == root:
            break
        if part.is_symlink():
            raise ValueError(f"Symlink destination refused: {part}")
        if part != path and part.exists() and not part.is_dir():
            raise ValueError(f"Non-directory parent refused: {part}")
    return path

def import_snapshot(archive: Path, root: Path, apply: bool = False) -> int:
    root = root.resolve()
    if hashlib.sha256(archive.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Archive hash differs from reviewed 0.3.2; no files written")
    records = {}
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise ValueError("Archive CRC check failed")
        for info in z.infolist():
            if info.is_dir() or not info.filename.startswith(PREFIX):
                continue
            dest = destination(info.filename[len(PREFIX):])
            if dest is None:
                continue
            if dest.casefold() in {k.casefold() for k in records}:
                raise ValueError(f"Duplicate destination: {dest}")
            if info.file_size > 8 * 1024 * 1024 or (info.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError(f"Unsupported ZIP entry: {info.filename}")
            records[dest] = z.read(info)
    if (sum(k.startswith("behavior_pack/") for k in records) != 35
            or sum(k.startswith("resource_pack/") for k in records) != 35
            or not all(f"tests/{name}" in records for name in TEST_FILES)
            or not all(any(k.startswith(f"models/{name}/") and k.endswith(".bbmodel") for k in records) for name in ("simple", "hwb", "fbe"))):
        raise ValueError("Incomplete reviewed source set")
    pending = []
    for name, data in records.items():
        path = checked_path(root, name)
        if path.exists():
            if not path.is_file() or path.read_bytes() != data:
                raise ValueError(f"CONFLICT: {name}; all existing files preserved")
        else:
            pending.append((path, data))
    print(f"Verified snapshot: {len(records)} selected; {len(pending)} new, {len(records)-len(pending)} identical")
    if not apply:
        print("DRY RUN: no files written. Use --apply after review.")
        return len(records)
    for path, data in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as out:
            out.write(data)
    print(f"Imported {len(pending)} files; original archive and existing files retained.")
    return len(records)

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("zip", type=Path)
    p.add_argument("--apply", action="store_true")
    args = p.parse_args()
    try:
        import_snapshot(args.zip, ROOT, args.apply)
    except (OSError, ValueError, zipfile.BadZipFile, AssertionError) as exc:
        raise SystemExit(str(exc)) from exc

if __name__ == "__main__":
    main()
