# Reverse Engineering Reports

This repository documents the reverse engineering of potentially malicious or privacy-invasive mobile applications. Every application gets its own folder under `applications/` containing the analysis artifacts and a PDF report with code-level evidence, dark-pattern findings, and security concerns.

## Applications

| # | Application | Package | Report | Findings |
|---|-------------|---------|--------|----------|
| 1 | [Eatventure](applications/eatventure/) | `com.hwqgrhhjfd.idlefastfood` | [report.pdf](applications/eatventure/report.pdf) | [manifest_findings.txt](applications/eatventure/manifest_findings.txt) · [artifacts.sha256](applications/eatventure/artifacts.sha256) |

> **Eatventure** — Unity/IL2CPP idle game; 10+ ad/tracking SDKs (AppLovin, Mintegral, Singular, Facebook, Firebase, TikTok), battery-aware background services, WAKE_LOCK, biometric IAP. User-reported battery drain & heating confirmed consistent with its design.

## Repository layout

```
reverse_engineering_reports/
├── PROTOCOL.md                  # standard RE procedure — feed to your AI assistant
├── tools/
│   ├── analyze_manifest.py      # manifest/permission/service/receiver extractor
│   └── make_pdf.sh             # roff → PDF generator (groff + ps2pdf)
└── applications/
    └── <app_name>/
        ├── report.pdf           # final deliverable
        ├── report.roff          # editable source
        ├── manifest_findings.txt
        └── artifacts.sha256     # APK hashes (provenance)
```

## How to add a new app

1. Follow [PROTOCOL.md](PROTOCOL.md) (extraction → analysis → evidence → report).
2. Create a folder `applications/<app_name>/` with `report.roff`, `manifest_findings.txt`, `artifacts.sha256`.
3. Generate the PDF: `tools/make_pdf.sh applications/<app_name>`.
4. Add a row to the table above with links.
5. Commit and push.

Contributions are welcome! Please submit a pull request with your findings.

License: MIT
