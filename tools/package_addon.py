#!/usr/bin/env python3
"""Package paired source packs into dist. Never read/write Minecraft world directories."""
from pathlib import Path
from io import BytesIO
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def pack_addon(root: Path) -> Path:
    packs = [root / "behavior_pack", root / "resource_pack"]
    manifests = [json.loads((p / "manifest.json").read_text(encoding="utf-8")) for p in packs]
    bp, rp = [m["header"] for m in manifests]
    if not any(d.get("uuid") == rp["uuid"] and d.get("version") == rp["version"] for d in manifests[0].get("dependencies", [])):
        raise ValueError("Behavior pack resource dependency does not match")
    version = ".".join(map(str, bp["version"]))
    payloads = {}
    for folder, label in zip(packs, ("Behavior", "Resources")):
        if folder.is_symlink() or any(p.is_symlink() for p in folder.rglob("*")):
            raise ValueError(f"Symlink refused: {folder}")
        stream = BytesIO()
        with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for path in sorted(folder.rglob("*")):
                if path.is_file() and path.suffix.lower() not in {".md", ".pyc"} and "__pycache__" not in path.parts:
                    z.writestr(path.relative_to(folder).as_posix(), path.read_bytes())
        payloads[f"JJK_Support_{label}_{version}.mcpack"] = stream.getvalue()
    dest = root / "dist" / f"JJK_Support_Skills_{version}_TEST.mcaddon"
    if dest.parent.is_symlink() or dest.exists():
        raise ValueError(f"Refusing to overwrite: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "x", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in payloads.items():
            z.writestr(name, data)
    with zipfile.ZipFile(dest) as z:
        if z.testzip() is not None:
            raise ValueError("Package CRC check failed")
    return dest

if __name__ == "__main__":
    print(pack_addon(ROOT))
