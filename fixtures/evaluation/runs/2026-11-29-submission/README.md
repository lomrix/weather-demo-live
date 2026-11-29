# Final submission verification — 29 November 2026

Tested application: `b3f5c385750ffc6038244f50e4a5c9819e02d025` (merged PRs 33 and 34).
Python 3.12.12. Full offline readiness passed: 230 regression tests, 9 traffic,
24 route-coverage, 35 bus-collection checks and 14/14 frozen journeys (11 routes).
These are distinct checks, not an inflated combined unit-test count. No live
model experiment was performed. The separate saved-response replay reproduced
3B 2/4 and 9B 3/4; four funding regressions also passed.

All generated run logs and journey outputs are preserved here. Local account
and executable path prefixes and line endings are normalized for publication; original
byte hashes and this transformation are recorded in capture-metadata.json.
The runner's `pending_human_evidence` list is historical static wording, not
an updated project status: the lecturer clarified collaboration reporting on
26 November, and the supplied notice-repair handoff is merged. Independent
usability/usefulness evidence remains unmeasured. The report does not claim
that passing these checks establishes physical accessibility or paid demand.

Reproduce from the repository root, choosing a fresh output directory:

    python -B -m harness.run_readiness --output out/my-new-readiness-run

The reported post-merge Windows/Ubuntu Python 3.12 CI run is:
https://github.com/lomrix/weather-demo-live/actions/runs/45866911349
