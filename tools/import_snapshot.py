#!/usr/bin/env python3
"""Safely import only curated source from the 0.3.2 Full ZIP. Dry-run by default."""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "JJK_Support_Skills_0.3.2/"
ARCHIVE_FILES = {
    "README_KO.md": "docs/archive/README_0.3.2_TEST.md",
    "docs/QA_REPORT.md": "docs/archive/QA_0.3.2_TEST.md",
    "docs/SOURCES.md": "docs/archive/SOURCES_0.3.2_TEST.md",
}
ROOT_FILES = {"package.json", "requirements-build.txt", "requirements-test.txt"}
GENERATORS = {
    "build_hwb_model.py", "build_visuals.py", "build_viewer.py",
    "check_viewer.py", "package_release.py", "viewer_shell.html",
}
MAX_ENTRY = 8 * 1024 * 1024

def destination(rel: str) -> str | None:
    pp = PurePosixPath(rel)
    if pp.is_absolute() or ".." in pp.parts or not pp.parts:
        raise ValueError(f"Unsafe path: {rel}")
    if rel in ARCHIVE_FILES:
        return ARCHIVE_FILES[rel]
    if rel in ROOT_FILES:
        return rel
    if rel.startswith(("behavior_pack/", "resource_pack/", "tests/")):
        return rel
    if rel.startswith("tools/") and pp.name in GENERATORS:
        return rel
    if rel.startswith("models/"):
        if pp.suffix in {".bbmodel", ".png"} or pp.name in {"construction.json"}:
            return rel
    return None

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("zip", type=Path, help="Original JJK_Support_Skills_0.3.2_Full.zip")
    p.add_argument("--apply", action="store_true", help="Write new files after review")
    args = p.parse_args()
    if not args.zip.is_file():
        p.error(f"File not found: {args.zip}")
    records = []
    with zipfile.ZipFile(args.zip) as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit(f"Corrupt ZIP entry: {bad}")
        for info in archive.infolist():
            if info.is_dir():
                continue
            if not info.filename.startswith(PREFIX):
                continue
            target = destination(info.filename[len(PREFIX):])
            if target is None:
                continue
            if info.file_size > MAX_ENTRY:
                raise SystemExit(f"Too large for safe importer: {info.filename}")
            contents = archive.read(info)
            dest = ROOT / target
            if dest.is_file():
                if dest.read_bytes() == contents:
                    records.append((target, "same", contents))
                    continue
                raise SystemExit(f"CONFLICT (preserved; manual review required): {dest}")
            records.append((target, "new", contents))
        if not records or not any(r[0] == "package.json" for r in records):
            raise SystemExit("Expected v0.3.2 source files not found in archive; no writes")
        for name, status, contents in records:
            print(f"{status.upper():4} {name} sha256:{hashlib.sha256(contents).hexdigest()[:12]}")
        if not args.apply:
            print(f"DRY RUN: {len(records)} selected. Rerun with --apply to import safely.")
            return
        for name, status, contents in records:
            if status != "new":
                continue
            dest = ROOT / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as out:
                out.write(contents)
        print(f"IMPORTED {sum(r[1] == 'new' for r in records)} new files (existing files preserved).")

if __name__ == "__main__":
    main()
