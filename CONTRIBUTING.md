# Contributing

Thank you for helping improve Android application research in this repository. Contributions can be code, documentation, new investigations, or careful challenges to existing findings.

## Before starting

1. Read [PROTOCOL.md](PROTOCOL.md) and [docs/evidence-classification.md](docs/evidence-classification.md).
2. Search existing issues and reports to avoid duplicating work.
3. For a new application investigation or a substantial change, open an issue first to agree on scope.
4. Only examine apps, devices, and artifacts you are authorized to access.

## Ways to contribute

- **Review a report:** verify a claim against the linked evidence, identify missing context, or suggest a more cautious interpretation.
- **Add an investigation:** contribute an application folder with provenance, supporting artifacts, and a report.
- **Improve tooling:** make extraction and analysis more reliable, portable, testable, or easier to reproduce.
- **Improve documentation:** clarify procedures, limitations, and safe research practices.

## Adding or updating an application report

A pull request should include, where applicable:

- App name, package name, version, and acquisition date/source.
- SHA-256 hashes for the analyzed APK and relevant split APKs.
- Tool names and versions, plus important commands or configuration.
- Supporting evidence with file paths, class/method names, offsets, or log references.
- Clear separation of static findings and runtime observations.
- Evidence classification for each substantive claim: Confirmed, Observed, Inferred, or Unverified.
- Limitations, alternative explanations, and steps needed to reproduce the result.

Do not include an APK merely because it was used for analysis. Do not upload personal device data, account information, credentials, tokens, private keys, or unrelated user content. Avoid publishing large copyrighted or proprietary code excerpts; link to the relevant artifact location and quote only what is necessary for technical explanation.

## Evidence and wording standards

- A permission declaration is not proof that the permission is exercised.
- A bundled library is not proof that all of its features are used.
- A string match is an investigative lead, not proof of a user-visible feature or behavior.
- A manifest component declaration is not proof of runtime execution.
- Static analysis alone does not prove network transmission, battery impact, intent, or user experience.
- Avoid calling an app malicious, spyware, fraudulent, or deceptive unless the report contains evidence that supports that specific conclusion.
- State uncertainty explicitly. It is acceptable for an investigation to end with an Unverified or inconclusive result.

Every important claim should point to the evidence that supports it. If evidence contradicts a claim, include that too.

## Pull request checklist

Before submitting, confirm:

- [ ] The change is focused and its purpose is explained.
- [ ] New or changed claims link to concrete evidence.
- [ ] Static findings and runtime observations are not conflated.
- [ ] Hashes and acquisition metadata are included when relevant.
- [ ] Sensitive data and unauthorized copyrighted artifacts are excluded.
- [ ] Documentation and application index links are updated.
- [ ] Scripts or tests relevant to the change have been run; any failures are disclosed.

## Review process

Maintainers may request clarification, additional evidence, narrower wording, or changes to protect privacy and safety. A technically critical review is welcome; disagreements should be resolved by examining evidence and documenting uncertainty.

By submitting a contribution, you agree that it may be distributed under the repository's [MIT License](LICENSE), subject to the rights you hold in the submitted material. Do not submit material you do not have permission to license.
