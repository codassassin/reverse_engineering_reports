# Reverse Engineering Protocol

Standard procedure for analyzing a suspicious/privacy-invasive Android app and filing a report in this repository. Give this file (or just say "follow PROTOCOL.md") at the start of any RE session.

## 0. Repository layout

```
reverse_engineering_reports/
├── PROTOCOL.md                 # this file
├── tools/
│   ├── analyze_manifest.py     # manifest/permission/service/receiver extractor
│   └── make_pdf.sh             # roff -> pdf generator
└── applications/
    └── <app_name>/
        ├── artifacts.sha256    # hashes of pulled APKs
        ├── manifest_findings.txt   # raw evidence dump
        ├── report.roff         # structured report source
        └── report.pdf          # final deliverable
```

After adding a new app, update the table in `README.md` (name, package, links to report + findings).

## 1. Extraction (from the user's phone)

```bash
# Find the real package name — don't guess
adb shell pm list packages -3
# Get the exact install path (Android 11+ uses random ~~-encoded paths)
adb shell pm path <package.name>
# Pull every entry it printed (base + all split_*.apk)
adb pull "<path>" ~/re_workdir/
```

Notes:
- If the app lives in a work profile, list users: `adb shell pm list users`.
- Non-rooted shells cannot `find` under `/data/app`; use `pm path` instead.

## 2. Structural analysis

```bash
cd workdir
unzip -l ../base.apk | grep -E "libunity|libgodot|assets/bin/Data"   # identify engine
unzip -o -q ../split_config.<arch>.apk -d split_<arch>/              # native libs live here
ls split_<arch>/lib/<arch>/                                           # SDK inventory
python3 tools/analyze_manifest.py ../base.apk > <app>/manifest_findings.txt
sha256sum ../base.apk ../split_*.apk > <app>/artifacts.sha256
```

Look for in the native library inventory:
- Ad networks: `libapplovin*`, `libmbridge*` (Mintegral), `libtt_ugen_layout` (TikTok), `libturingoversea_ad` (Unity Ads), `libadsurge*`
- Analytics/attribution: `libFirebaseCppAnalytics`, Singular, AppsFlyer, Adjust
- Crash reporting: `libcrashlytics*`
- Anything unusual/unknown → investigate with `strings`

## 3. Evidence extraction (the "dark algorithm")

- **Permissions**: flag `ACCESS_ADSERVICES_*`, `WAKE_LOCK`, `USE_BIOMETRIC`, `FOREGROUND_SERVICE`, location.
- **Services/Receivers**: flag anything that wakes on system events (`BatteryChargingProxy`, `WAKE_LOCK` users, job schedulers, ad task watchers).
- **Strings mining** (perception/pressure/engagement):
  ```bash
  strings base.apk | grep -iE "limited|offer|sale|urgent|hurry|reward|streak|miss" | sort -u
  strings base.apk | grep -iE "battery|thermal|wakelock|power" | sort -u
  ```
- Never print API keys/credentials into the repo; name the *type* of data instead.

## 4. Report (every report must contain these sections)

1. Executive Summary
2. Artifacts (package name, version, SHA256, APK sizes, engine)
3. Psychological Dark Patterns (with exact string/service evidence)
4. Security & Privacy Findings (SDKs, permissions, trackers, data flows)
5. Hardware Impact (battery/thermal mechanisms, with code-level evidence)
6. Recommendations

## 5. PDF generation (no external pip packages needed)

```bash
tools/make_pdf.sh applications/<app>   # writes applications/<app>/report.pdf
```

## 6. Commit & push

```bash
git add . && git commit -m "<app>: add RE report" && git push
# Also: add a row for the app to the table in README.md
```
