# Contributing

Thanks for taking the time to improve deepstructureai.

## Before you start

Keep CLI and web behavior separate in the documentation. Read SECURITY.md before changing data handling. Preserve provenance, explicit memory controls, and the distinction between observations, hypotheses, and established results.

For substantial changes, open an issue describing the problem and proposed behavior before implementation. Small documentation corrections can go directly into a pull request.

## A useful issue or pull request

Include:

- The concrete problem and expected behavior.
- Steps to reproduce, or the documentation section that needs correction.
- The files or component affected.
- Validation performed and any remaining limitations.

Keep changes focused. Preserve existing work and avoid unrelated refactors.

## Validation

For Python changes, install the appropriate dependencies and run `python -m unittest discover -s tests -v`. For frontend changes, run `npm run build` from `frontend/`.

Report the tested commit, environment, and commands with their actual results. For model-dependent changes, identify the configured provider or mock fallback. Never present a generated research claim as a proved result.

Test document import and memory workflows with synthetic or public material rather than personal records.

## Working with AI assistants

Provide the task, relevant files, expected behavior, and a clear acceptance check. Verify generated changes against the source. Report only tests and external actions that actually ran; separate proposed improvements from implemented behavior.

Do not include secrets, private project material, or personal user data in prompts, logs, examples, or screenshots. Use minimal redacted reproductions for reports.

## Licensing

Do not add or change a license, claim ownership of third-party assets, or alter dependency notices as part of an unrelated contribution. Licensing decisions remain with the project author.

## Communication

Issues and pull requests are welcome in English or Portuguese. Clear examples and reproducible steps matter more than polished wording.
