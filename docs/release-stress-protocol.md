# Release stress protocol — 29 November 2026

## Question and scope

Does the production evidence checker do more than find quotations, and can the
service contain loss of the model without bypassing human confirmation?
This is an offline mechanism experiment on known failure patterns. It is not
unseen validation, a new model comparison, an actual outage or a user study.

## Frozen inputs and comparator

`fixtures/evaluation/release-stress.json` was written with its expected outcomes
before the first runner execution. It contains three authored notices/replies:
a supported closure, a planted source instruction, and an open-path quote paired
with a closed status. The same source/reply is passed to both comparators.

The deliberately weakened comparator checks schema and literal quotation only.
It omits the full checker's instruction and status-consistency conditions. It is
not called a historical implementation or a fair general baseline. A supported
positive control prevents rejecting everything from being mistaken for success.

## Dependency and stop interventions

The injected opener records one call and raises URLError without opening a
socket. The service must return failed/ollama_unavailable without extracted
fields; unconfirmed Koigen assessment must be rejected. The same service then
calculates a user-confirmed synthetic one-day scenario, expected 323/593/+270 m.
Pausing AI must block a later request before transport while preserving manual
assessment. Empty subject retrieval must make zero transport attempts.

## Actual result and interpretation

All six expectations passed. Literal-only accepted both negative diagnostics;
the production checker returned unknown status for both and retained the
supported closure. Refusal made one fake transport attempt and no live request;
the confirmation gate remained effective and manual lengths matched. Pausing
caused zero additional calls. No model was downloaded or queried.

The full raw results contain supplied replies, returned fields/issues, expected
outcomes, call counts, fixed-input hash and tested-code hashes. Do not describe
the 2/2 negative result as general safety accuracy or attack resistance.

Run from the repository root with Python 3.12 or newer and a fresh directory:

    python -B -m harness.release_stress --output out/my-new-stress-run

This is a separate six-case diagnostic, not six additional unit tests or a new
230-test full run. Existing readiness evidence remains preserved separately.
CI runs both commands and retains both output folders. Final remote CI and the
exam tag must still be verified after the release is approved and published.
