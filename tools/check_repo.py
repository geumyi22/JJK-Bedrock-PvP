#!/usr/bin/env python3
"""Check repository or imported pack structure; not a Minecraft runtime test."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ["README.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
        ".editorconfig", ".gitattributes", ".gitignore", ".github/workflows/validate.yml",
        ".github/ISSUE_TEMPLATE/bug_report.yml", ".github/ISSUE_TEMPLATE/feature_request.yml",
        ".github/ISSUE_TEMPLATE/qa_report.yml", ".github/PULL_REQUEST_TEMPLATE.md",
        *["docs/" + f + ".md" for f in ("PROJECT_STATUS", "DECISIONS", "GAME_DESIGN", "SKILLS", "ARCHITECTURE", "ROADMAP", "QA_PLAN", "RELEASE_POLICY", "ASSET_POLICY", "IMPORT_SOURCE", "AUDIT_2026-11-29")],
        "tools/import_snapshot.py", "tools/package_addon.py"]
TESTS = ["energy_core", "energy_runtime", "support_core", "support_runtime"]

def check_source(root: Path) -> bool:
    dirs = [root / d for d in ("behavior_pack", "resource_pack", "models", "tests")]
    present = (root / "package.json").exists() or any(p.is_file() and p.name != "README.md" and p.suffix != ".pyc" for d in dirs for p in d.rglob("*"))
    if not present:
        print("SKIP: Source not imported; no game source or runtime tests executed.")
        return False
    required = ["package.json", "behavior_pack/manifest.json", "resource_pack/manifest.json",
                "behavior_pack/scripts/main.js", "behavior_pack/entities/player.json",
                *[f"tests/{name}.test.mjs" for name in TESTS]]
    for key in ("simple", "hwb", "fbe"):
        required += [f"resource_pack/models/entity/{key}.geo.json", f"resource_pack/textures/fx/{key}.png"]
        if not list((root / "models" / key).glob("*.bbmodel")):
            raise ValueError(f"Missing editable model: {key}")
    missing = [x for x in required if not (root / x).is_file()]
    if missing:
        raise ValueError(f"Incomplete import: {missing}")
    bp, rp = [json.loads((d / "manifest.json").read_text(encoding="utf-8")) for d in dirs[:2]]
    for m in (bp, rp):
        if not m.get("format_version") or not m.get("header", {}).get("uuid") or not m.get("header", {}).get("version"):
            raise ValueError("Invalid manifest")
    if not any(d.get("uuid") == rp["header"]["uuid"] and d.get("version") == rp["header"]["version"] for d in bp.get("dependencies", [])):
        raise ValueError("Behavior/resource manifest linkage mismatch")
    for d in dirs[:2]:
        for p in d.rglob("*.json"):
            json.loads(p.read_text(encoding="utf-8"))
    print("PASS: complete source structure, editable models and paired pack JSON")
    return True

def main() -> None:
    missing = [x for x in DOCS if not (ROOT / x).is_file()]
    if missing:
        raise SystemExit(f"Missing repository files: {missing}")
    print(f"PASS: {len(DOCS)} repository files exist")
    check_source(ROOT)
    print("Minecraft engine has NOT been launched.")

if __name__ == "__main__":
    main()
