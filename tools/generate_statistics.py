#!/usr/bin/env python3
"""Generate evidence-derived dashboard statistics from application artifacts.

This script counts declarations in manifest_findings.txt and entries in
artifacts.sha256. It does not infer runtime behaviour or malware verdicts.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APPLICATIONS = ROOT / "applications"
OUTPUT = ROOT / "data" / "research_statistics.json"

SECTION_NAMES = {
    "permissions": "PERMISSIONS",
    "services": "SERVICES (background execution)",
    "receivers": "RECEIVERS (system-event wakeups)",
    "activities": "ACTIVITIES (foreground UI)",
}


def read_section(text: str, heading: str) -> list[str]:
    pattern = re.compile(
        r"^---[ \t]+ + re.escape(heading) + r"\s+---\s*$\n"
        r"(.*?)(?=^---\s+.+?\s+---\s*$|r"(.*?)(?=^---[ \t]+.*?[ \t]+---[ \t]*$|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(text)
    if not match:
        return []
    return [line.strip() for line in match.group(1).splitlines() if line.strip()]


def main() -> None:
    apps = []
    permission_frequency: Counter[str] = Counter()
    totals = Counter()

    for folder in sorted(p for p in APPLICATIONS.iterdir() if p.is_dir()):
        manifest = folder / "manifest_findings.txt"
        report = folder / "report.html"
        if not manifest.is_file() or not report.is_file():
            continue

        content = manifest.read_text(encoding="utf-8", errors="replace")
        package = re.search(r"^Package:\s*(.+)$", content, re.MULTILINE)
        version = re.search(r"^Version:\s*(.+)$", content, re.MULTILINE)
        sections = {
            key: read_section(content, heading)
            for key, heading in SECTION_NAMES.items()
        }
        hashes_file = folder / "artifacts.sha256"
        hashes = []
        if hashes_file.is_file():
            hashes = [
                line for line in hashes_file.read_text(encoding="utf-8", errors="replace").splitlines()
                if re.match(r"^[a-fA-F0-9]{64}\s+", line)
            ]

        app = {
            "slug": folder.name,
            "package": package.group(1).strip() if package else None,
            "version": version.group(1).strip() if version else None,
            "report": f"applications/{folder.name}/report.html",
            "permissions": sections["permissions"],
            "services": len(sections["services"]),
            "receivers": len(sections["receivers"]),
            "activities": len(sections["activities"]),
            "artifact_hashes": len(hashes),
        }
        apps.append(app)
        permission_frequency.update(app["permissions"])
        for key in ("permissions", "services", "receivers", "activities", "artifact_hashes"):
            totals[key] += len(app["permissions"]) if key == "permissions" else app[key]

    data = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "methodology": {
            "source": "applications/*/manifest_findings.txt and applications/*/artifacts.sha256",
            "interpretation": "Counts describe static declarations and recorded hash entries, not runtime activity or maliciousness.",
        },
        "totals": {
            "applications": len(apps),
            "unique_permissions": len(permission_frequency),
            "permission_declarations": totals["permissions"],
            "services": totals["services"],
            "receivers": totals["receivers"],
            "activities": totals["activities"],
            "artifact_hashes": totals["artifact_hashes"],
            "reports": len(apps),
        },
        "permission_frequency": [
            {"name": name, "applications": count}
            for name, count in sorted(permission_frequency.items(), key=lambda item: (-item[1], item[0]))[:15]
        ],
        "applications": apps,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)} for {len(apps)} applications")


if __name__ == "__main__":
    main()
