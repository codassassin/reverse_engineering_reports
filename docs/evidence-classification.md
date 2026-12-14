# Evidence Classification and Reporting Standard

This document defines how findings in this repository should communicate what is known, what was observed, and what remains uncertain.

## Evidence classes

### Confirmed

Use when the claim is directly demonstrated by an artifact or a reproducible test within the stated scope.

Examples:
- The decoded manifest declares a named permission.
- A decompiled method contains a specific API invocation.
- A documented test reproduces a specific UI sequence.

A Confirmed code fact does not automatically confirm the real-world effect inferred from that code. Be precise about the claim: "the method calls X" may be confirmed while "the app continuously tracks the user" remains unverified.

### Observed

Use for behavior captured during runtime testing.

Record enough context for another researcher to understand the observation:
- App version and package.
- Device model and Android version.
- Test date and relevant settings or permissions.
- Steps taken and test duration.
- Logs, screenshots, packet captures, or measurements, with sensitive data redacted.

An observation applies to the tested conditions; do not assume it occurs on every device or in every session.

### Inferred

Use for a reasoned interpretation supported by one or more pieces of evidence but not directly demonstrated.

Explain:
- The evidence supporting the inference.
- The reasoning that connects evidence to the conclusion.
- Plausible alternative explanations.
- What additional test could confirm or refute it.

### Unverified

Use for leads and hypotheses that need more work. Examples include isolated string matches, SDK fingerprints, permission combinations, or suspicious-looking names without evidence of actual use.

Do not write an Unverified lead as an established behavior or headline accusation.

## Minimum evidence record

For each substantive finding, record as many of these fields as are applicable:

| Field | Description |
|---|---|
| Finding ID | Stable identifier within the report. |
| Claim | One concise, testable statement. |
| Evidence class | Confirmed, Observed, Inferred, or Unverified. |
| Source | APK hash, artifact path, class/method, manifest entry, log, screenshot, or capture. |
| Analysis method | Tool, version, command, or test procedure. |
| Interpretation | Why the evidence matters. |
| Limitations | What the evidence does not establish. |
| Confidence | High, Medium, or Low, with a short rationale. |
| Next step | Additional test or evidence needed, if any. |

## Common interpretation traps

| Indicator | What it establishes | What it does not establish by itself |
|---|---|---|
| Permission in manifest | The app declares the permission. | That the permission is granted, used, or abused. |
| Service or receiver declaration | A component is declared. | That it executes or runs continuously. |
| Third-party SDK fingerprint | Code or resources may include an SDK. | That every SDK feature is active or data is transmitted. |
| String match | A string exists in an analyzed artifact. | That it is displayed to users or controls app behavior. |
| Network hostname in code | A hostname is embedded or referenced. | That a connection was made or data was sent. |
| Wakelock-related class or dependency | Relevant code/dependency may be present. | That a wakelock was acquired or caused battery drain. |
| API call in decompiled code | A call site exists in the inspected code. | That the path is reachable or executed in normal use. |

## Recommended finding format

Use this structure in reports:

1. **Finding:** short, neutral title.
2. **Evidence class and confidence:** explicit labels.
3. **What was found:** factual description.
4. **Evidence:** exact artifact and location.
5. **Analysis:** reasoned interpretation.
6. **Limitations and alternatives:** what remains unknown.
7. **Recommended validation:** practical next step.

## Language guidance

Prefer precise wording such as "declares", "contains", "references", "invokes", "was observed during this test", and "may indicate".

Avoid unsupported language such as "proves spyware", "secretly steals", "always runs", or "causes battery drain". Strong conclusions require strong, directly relevant evidence.
