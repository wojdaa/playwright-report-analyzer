# TODO

## Compilation and syntax

- [x] All six tracked `.py` files compiled without errors on Python 3.12.14. `package.json` and `package-lock.json` parsed as valid JSON.
- [x] Checked the VS Code Problems panel. It showed 0 errors and 41 warnings.
- [x] Replaced `typing.Dict` and `typing.List` with `dict` and `list` in `analyzer/flakiness_detector.py` and `report_parser/junit_parser.py`. A rerun of Ruff rules `UP035` and `UP006` reported no warnings.
- [x] Added a CI compile check for `.py` files on the minimum supported Python version (3.11, in `.github/workflows/compile.yml`) and documented that version in the README. vermin reports that the code itself needs Python 3.8 or newer. The workflow has not run on GitHub yet.

## Runtime defects reproduced through the CLI

- [ ] Count JUnit cases with `<error>` as test errors. They currently end up in `passed`.
- [ ] Distinguish cases with the same name in different files and Playwright projects. Different statuses for those cases currently produce a false flakiness result.
- [ ] Reject XML that is not in JUnit format. Keep support for a valid empty report.
- [ ] Validate `time`. A `NaN` value ends up in invalid JSON, and text instead of a number raises an unhandled `ValueError`.
- [ ] Prevent CSV and JSON from being overwritten when writing HTML fails.
- [ ] Add regression tests for the cases above and run them in CI.

## Documentation mismatches

- [ ] Review the 32 markdownlint warnings in `README.md`, including missing blank lines around headings (`MD022`).
- [ ] Bring the README in line with how `flaky.json`, average execution time, timing anomalies and retries are actually handled. Verify retries against a report from a real Playwright run with retries.
- [ ] Decide what `npm test` is for. The command currently always exits with an error code and runs no tests.
