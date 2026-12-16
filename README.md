# Android Reverse Engineering Reports

An open research repository for investigating Android applications through APK inspection, code analysis, and evidence-led reporting.

The goal is to make application behavior easier to examine and discuss: document what can be established from an APK, distinguish observations from hypotheses, and invite independent technical review.

> **Research scope:** Reports in this repository are investigative work, not automatic malware verdicts, legal conclusions, or proof of runtime behavior. Static indicators must not be presented as proof that a behavior occurred.

[Browse application reports](applications/) · [Read the protocol](PROTOCOL.md) · [Contribute](CONTRIBUTING.md) · [Report a security issue](SECURITY.md)

## Applications investigated

| Application | Package | Report | Supporting artifacts |
|---|---|---|---|
| [Eatventure](applications/eatventure/) | `com.hwqgrhhjfd.idlefastfood` | [HTML report](applications/eatventure/report.html) | [Manifest findings](applications/eatventure/manifest_findings.txt) · [APK hashes](applications/eatventure/artifacts.sha256) |
| [ChillChat](applications/chillchat/) | `com.bite.chillchat` | [HTML report](applications/chillchat/report.html) | [Manifest findings](applications/chillchat/manifest_findings.txt) · [Dark-pattern string leads](applications/chillchat/dark_patterns.txt) · [Power-related string leads](applications/chillchat/power_findings.txt) · [APK hashes](applications/chillchat/artifacts.sha256) |
| [NetMirror](applications/netmirror/) | `com.streamhub.streamhub_app` | [HTML report](applications/netmirror/report.html) | [Manifest findings](applications/netmirror/manifest_findings.txt) · [Dark-pattern string leads](applications/netmirror/dark_patterns.txt) · [Power-related string leads](applications/netmirror/power_findings.txt) · [APK hashes](applications/netmirror/artifacts.sha256) |
| [MiChat](applications/michat/) | `com.michatapp.im` | [HTML report](applications/michat/report.html) | [Manifest findings](applications/michat/manifest_findings.txt) · [Dark-pattern string leads](applications/michat/dark_patterns.txt) · [Power-related string leads](applications/michat/power_findings.txt) · [APK hashes](applications/michat/artifacts.sha256) |
| [Dostt](applications/dostt/) | `live.friend.dostt` | [HTML report](applications/dostt/report.html) | [Manifest findings](applications/dostt/manifest_findings.txt) · [Dark-pattern string leads](applications/dostt/dark_patterns.txt) · [Power-related string leads](applications/dostt/power_findings.txt) · [APK hashes](applications/dostt/artifacts.sha256) |
| [FRND](applications/frnd/) | `com.dating.for.all` | [HTML report](applications/frnd/report.html) | [Manifest findings](applications/frnd/manifest_findings.txt) · [Dark-pattern string leads](applications/frnd/dark_patterns.txt) · [Power-related string leads](applications/frnd/power_findings.txt) · [APK hashes](applications/frnd/artifacts.sha256) |
| [Wint Wealth](applications/wintwealth/) | `com.fourdegreewater.wintwealth` | [HTML report](applications/wintwealth/report.html) | [Manifest findings](applications/wintwealth/manifest_findings.txt) · [Dark-pattern string leads](applications/wintwealth/dark_patterns.txt) · [Power-related string leads](applications/wintwealth/power_findings.txt) · [APK hashes](applications/wintwealth/artifacts.sha256) |
| [Dico](applications/dico/) | `org.dico.dream.android` | [HTML report](applications/dico/report.html) | [Manifest findings](applications/dico/manifest_findings.txt) · [Dark-pattern string leads](applications/dico/dark_patterns.txt) · [Power-related string leads](applications/dico/power_findings.txt) · [APK hashes](applications/dico/artifacts.sha256) |

Reports and supporting artifacts may evolve as analysis is reviewed. Read each report's methodology and limitations before relying on an individual conclusion.

## What this project does

The investigation workflow may include:

- APK acquisition from an Android device using ADB, or analysis of a supplied APK.
- APK structure, package metadata, manifest, permissions, components, and native-library inspection.
- Decompilation and code/resource inspection using appropriate Android analysis tools.
- Identification of frameworks and third-party SDK indicators.
- Investigation of potentially privacy-relevant, security-sensitive, or deceptive implementation patterns.
- Collection of artifact hashes and supporting evidence.
- Publication of a readable HTML report and supporting text artifacts.

The tools and depth of analysis can vary by application and available artifacts. The repository's report-generation scripts are currently application-specific; generalizing them is part of the ongoing work. Runtime behavior is not established by static analysis alone.

## How findings should be interpreted

Every claim should be traceable to evidence. Use these evidence labels consistently:

| Label | Meaning |
|---|---|
| **Confirmed** | Directly demonstrated by the cited artifact or reproducible test, within the stated scope. |
| **Observed** | Captured during a documented runtime test. Include device, OS, app version, steps, and logs where possible. |
| **Inferred** | A reasoned interpretation supported by evidence, but not directly demonstrated. Explain the reasoning and alternatives. |
| **Unverified** | A lead or hypothesis that needs further investigation. Do not present it as established behavior. |

Examples of important limitations:

- A declared permission does not prove that the app uses it.
- A service or receiver declaration does not prove that it runs continuously.
- A bundled SDK does not prove every capability of that SDK is used.
- A string found in a binary does not, by itself, prove that the corresponding UI or behavior is present.
- Static analysis cannot establish actual network activity, battery impact, or user experience without appropriate runtime evidence.

See [docs/evidence-classification.md](docs/evidence-classification.md) for the reporting standard.

## Repository layout

```text
.
├── PROTOCOL.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── docs/
│   └── evidence-classification.md
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── tools/
│   ├── analyze_manifest.py
│   ├── make_html_report.py
│   ├── make_netmirror_report.py
│   ├── make_chillchat_report.py
│   └── test_gen.py
└── applications/
    ├── eatventure/
    ├── netmirror/
    ├── chillchat/
    ├── michat/
    ├── dostt/
    ├── frnd/
    ├── wintwealth/
    └── dico/
```

## Contributing

Contributions are welcome from Android developers, reverse engineers, security researchers, privacy advocates, and curious learners.

Useful contributions include:

- Independently reviewing a report and identifying unsupported or missing claims.
- Adding a new application investigation with reproducible evidence.
- Improving APK extraction, decompilation, analysis, or report-generation tooling.
- Adding tests, documentation, and analysis recipes.
- Improving evidence classification and report accessibility.

Start with [CONTRIBUTING.md](CONTRIBUTING.md), browse open issues, or open an issue to discuss a substantial investigation before starting it. Pull requests should explain what changed and link every important claim to supporting evidence.

## Safety, legality, and responsible research

Only analyze applications and devices you are authorized to examine. Respect applicable laws, app terms, privacy rights, and third-party intellectual property. Do not publish APKs, proprietary source code, personal data, credentials, access tokens, or other sensitive material unless you have a clear right and a compelling reason to do so. Prefer hashes, concise excerpts, and reproducible descriptions.

If you believe you have found a security vulnerability, follow [SECURITY.md](SECURITY.md) rather than publishing exploitable details in a public issue.

## Project status

This is an evolving, maintainer-led research project. The methodology, automation, and report format are expected to improve through independent review and community contributions. Please treat reports as versioned research artifacts, not final judgments about an application or its developers.

## License

This project is licensed under the [MIT License](LICENSE).