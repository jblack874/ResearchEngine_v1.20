# Contributions

- Start from an identified base commit. Work on a separate branch and open a draft pull request with the proposed scope, changed paths, acceptance criteria and evidence limitations.
- Preserve original source files and tags. Put modifications in separately identified paths, updating the explicit staging allowlist only for intended public-safe files.
- Stage exact files and inspect the staged diff. Never commit credentials, private datasets or answers, private URLs, operating-system details, execution receipts, internal authorization material, or archives.
- Independent review is required before merge. Tests should be described truthfully as proposed, executed, or not executed. Operational qualification requires separate private approvals and is outside this repository's scope.
- Do not add automated execution, deployment, or privileged runners without a separate authorized decision. Do not force push baseline branches or rewrite tags.
