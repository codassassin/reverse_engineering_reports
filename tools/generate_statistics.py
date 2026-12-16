#!/usr/bin/env python3
"""Build evidence-derived dashboard data from repository artifacts."""
from __future__ import annotations
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APPLICATIONS = ROOT / "applications"
DATA = ROOT / "data"

SECTION_NAMES = {
    "permissions": "PERMISSIONS",
    "services": "SERVICES (background execution)",
    "receivers": "RECEIVERS (system-event wakeups)",
    "activities": "ACTIVITIES (foreground UI)",
}

def read_section(text: str, heading: str) -> list[str]:
    lines = text.splitlines()
    marker = f"--- {heading} ---"
    try:
        start = lines.index(marker) + 1
    except ValueError:
        return []
    values = []
    for line in lines[start:]:
        value = line.strip()
        if value.startswith("--- ") and value.endswith(" ---"):
            break
        if value:
            values.append(value)
    return values

def main() -> None:
    indicator_file = DATA / "privacy_indicators.json"
    indicators = json.loads(indicator_file.read_text(encoding="utf-8")) if indicator_file.exists() else {"categories": [], "applications": {}}
    category_map = {item["id"]: item for item in indicators.get("categories", [])}
    per_app = indicators.get("applications", {})
    apps = []
    permission_frequency: Counter[str] = Counter()
    totals = Counter()
    category_counts: Counter[str] = Counter()
    evidence_counts: Counter[str] = Counter()

    for folder in sorted(p for p in APPLICATIONS.iterdir() if p.is_dir()):
        manifest = folder / "manifest_findings.txt"
        report = folder / "report.html"
        if not manifest.is_file() or not report.is_file():
            continue
        content = manifest.read_text(encoding="utf-8", errors="replace")
        package = re.search(r"^Package:\s*(.+)$", content, re.MULTILINE)
        version = re.search(r"^Version:\s*(.+)$", content, re.MULTILINE)
        sections = {key: read_section(content, heading) for key, heading in SECTION_NAMES.items()}
        hashes_file = folder / "artifacts.sha256"
        hashes = [line for line in hashes_file.read_text(encoding="utf-8", errors="replace").splitlines()
                  if re.match(r"^[a-fA-F0-9]{64}\s+", line)] if hashes_file.is_file() else []
        findings = per_app.get(folder.name, [])
        for finding in findings:
            category_counts[finding["category"]] += 1
            evidence_counts[finding.get("evidence_level", "Unverified")] += 1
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
            "indicators": findings,
            "indicator_categories": sorted({f["category"] for f in findings}),
        }
        apps.append(app)
        permission_frequency.update(app["permissions"])
        totals["permissions"] += len(app["permissions"])
        for key in ("services", "receivers", "activities", "artifact_hashes"):
            totals[key] += app[key]

    apps_with_indicators = sum(bool(a["indicators"]) for a in apps)
    result = {
        "schema_version": 2,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "methodology": {
            "source": "applications/*/manifest_findings.txt, applications/*/artifacts.sha256 and data/privacy_indicators.json",
            "interpretation": "Privacy indicators describe capabilities or code patterns documented in static reports. They do not establish malicious intent, runtime use, data transfer, or misuse.",
            "classification_note": indicators.get("classification_note", ""),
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
            "applications_with_privacy_indicators": apps_with_indicators,
            "privacy_indicator_records": sum(category_counts.values()),
            "indicator_categories_present": sum(1 for key in category_map if category_counts[key]),
        },
        "categories": [
            {**category_map[key], "findings": category_counts[key],
             "applications": sum(any(f["category"] == key for f in a["indicators"]) for a in apps)}
            for key in category_map
        ],
        "evidence_levels": dict(evidence_counts),
        "permission_frequency": [
            {"name": name, "applications": count}
            for name, count in sorted(permission_frequency.items(), key=lambda item: (-item[1], item[0]))[:15]
        ],
        "applications": apps,
    }
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "research_statistics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Generated dashboard data for {len(apps)} applications")

if __name__ == "__main__":
    main()
