#!/usr/bin/env python3
"""Repository structure validation. Minecraft gameplay is not tested here."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = [
    "README.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
    ".editorconfig", ".gitattributes", ".gitignore",
    ".github/workflows/validate.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/qa_report.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "docs/PROJECT_STATUS.md", "docs/DECISIONS.md", "docs/GAME_DESIGN.md",
    "docs/SKILLS.md", "docs/ARCHITECTURE.md", "docs/ROADMAP.md",
    "docs/QA_PLAN.md", "docs/RELEASE_POLICY.md",
    "docs/ASSET_POLICY.md", "docs/IMPORT_SOURCE.md",
]
missing = [name for name in DOCS if not (ROOT / name).is_file()]
if missing:
    raise SystemExit(f"Missing repository files: {missing}")
print(f"PASS: {len(DOCS)} required repository files exist")

bp, rp = ROOT / "behavior_pack", ROOT / "resource_pack"
bp_manifest, rp_manifest = bp / "manifest.json", rp / "manifest.json"
if bp_manifest.exists() or rp_manifest.exists():
    if not (bp_manifest.is_file() and rp_manifest.is_file()):
        raise SystemExit("Incomplete source import: both BP and RP manifests are required")
    for path in (bp_manifest, rp_manifest):
        obj = json.loads(path.read_text(encoding="utf-8"))
        if obj.get("format_version") is None or not obj.get("header", {}).get("uuid"):
            raise SystemExit(f"Invalid minimal manifest structure: {path}")
    print("PASS: Both BP and RP manifest JSON files parsed")
    if (bp / "scripts/main.js").is_file():
        print("INFO: Source present; JavaScript tests run separately")
    else:
        print("WARN: Source import incomplete (missing scripts/main.js)")
else:
    print("SKIP: Game source not yet imported. No engine or source tests run.")
print("Repository structure check complete; Minecraft has NOT been launched.")
