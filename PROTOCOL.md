# Reverse Engineering Protocol

Standard procedure for analyzing a suspicious/privacy-invasive Android app and filing a report in this repository. Use this protocol for every new application.

## 0. Repository layout

```
reverse_engineering_reports/
├── PROTOCOL.md                 # this file
├── tools/
│   ├── analyze_manifest.py     # manifest/permission/service/receiver extractor
│   └── make_html_report.py     # HTML report generator
└── applications/
    └── <app_name>/
        ├── artifacts.sha256    # hashes of pulled APKs
        ├── manifest_findings.txt # raw evidence dump
        └── report.html         # final deliverable (open in browser to save as PDF)
```

## 1. Extraction (from the user's phone)

```bash
# Find the real package name — don't guess
adb shell pm list packages -3
# Get the exact install path
adb shell pm path <package.name>
# Pull every entry it printed (base + all split_*.apk)
adb pull "<path>" ~/re_workdir/
```

## 2. Structural analysis

```bash
# Identify engine
unzip -l ../base.apk | grep -E "libunity|libgodot|assets/bin/Data"
# Identify native libs/SDKs
unzip -o -q ../split_config.<arch>.apk -d split_<arch>/
ls split_<arch>/lib/<arch>/
# Extract manifest findings
python3 tools/analyze_manifest.py ../base.apk > applications/<app>/manifest_findings.txt
# Record provenance
sha256sum ../base.apk ../split_*.apk > applications/<app>/artifacts.sha256
```

## 3. Evidence extraction (the "dark algorithm")

- **Permissions**: flag `ACCESS_ADSERVICES_*`, `WAKE_LOCK`, `USE_BIOMETRIC`, `FOREGROUND_SERVICE`, location.
- **Services/Receivers**: flag anything that wakes on system events (`BatteryChargingProxy`, `WAKE_LOCK` users, job schedulers, ad task watchers).
- **Strings mining**:
  ```bash
  strings base.apk | grep -iE "limited|offer|sale|urgent|hurry|reward|streak|miss" | sort -u
  strings base.apk | grep -iE "battery|thermal|wakelock|power" | sort -u
  ```

## 4. Report generation

1. Run: `python3 tools/make_html_report.py applications/<app>`
2. This generates a styled `applications/<app>/report.html`.
3. Open the file in a browser, and use **Print to PDF** for a professional PDF if needed.

## 5. Commit & push

1. Update the table in `README.md` (name, package, links to `report.html` and `manifest_findings.txt`).
2. Run: `git add . && git commit -m "<app>: add RE report" && git push`
