#!/usr/bin/env python3
"""Simple legacy CI inventory analyzer for Jenkins, Bamboo, and GitLab files."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEGACY_DIR = ROOT / "legacy-migration" / "legacy-ci"
OUTPUT_JSON = ROOT / "reports" / "pipeline_inventory.json"
OUTPUT_CSV = ROOT / "reports" / "pipeline_inventory.csv"

PATTERNS = {
    "jenkins": ["Jenkinsfile"],
    "bamboo": ["bamboo-specs.yml", "bamboo.yml"],
    "gitlab": [".gitlab-ci.yml"],
}

KEYWORDS = {
    "maven": "build_tool",
    "docker build": "container_build",
    "docker push": "container_push",
    "deploy": "deployment",
    "archiveArtifacts": "artifact_publish",
    "environment": "environment",
    "credentials": "secrets",
}


def analyze_file(path: Path, system: str) -> dict:
    text = path.read_text(encoding="utf-8", errors="ignore")
    findings = sorted({label for key, label in KEYWORDS.items() if key.lower() in text.lower()})
    risk = "medium" if "credentials" in text.lower() or "deploy" in text.lower() else "low"
    return {
        "system": system,
        "file": str(path.relative_to(ROOT)),
        "findings": findings,
        "risk": risk,
        "migration_target": "Azure DevOps YAML reusable templates",
    }


def main() -> None:
    inventory = []
    for system, names in PATTERNS.items():
        for name in names:
            for path in LEGACY_DIR.rglob(name):
                inventory.append(analyze_file(path, system))

    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps(inventory, indent=2), encoding="utf-8")

    lines = ["system,file,findings,risk,migration_target"]
    for item in inventory:
        findings = ";".join(item["findings"])
        lines.append(f'{item["system"]},{item["file"]},{findings},{item["risk"]},{item["migration_target"]}')
    OUTPUT_CSV.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Wrote {OUTPUT_JSON}")
    print(f"Wrote {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
