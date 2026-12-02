# Hamar Access Lab

A local browser tool for checking how a modeled restriction changes walking
access in Hamar. It connects saved municipal notice evidence, explicit human
confirmation and Python-calculated routes. Normal municipal walking starts
without hypothetical works. The local model is an optional extraction experiment.

## Run the app

Use **Python 3.12 or newer**. The app and offline evaluation use the standard
library: no Python package installation is required.

```text
git clone https://github.com/lomrix/weather-demo-live.git
cd weather-demo-live
python hamar_workspace.py --open
```

Leave the terminal/server running and use the opened browser. Stop with Ctrl+C.
For the submitted version, use `git switch --detach exam` after cloning. The
`exam` tag identifies the final release and must remain unchanged after the
deadline. Both release evaluator jobs passed on clean Windows and Ubuntu
checkouts; the final release verification is recorded in the annotated tag.

Try municipal From/To search, or load **Koigen** to review the source, explicitly
confirm the modeled section and compare 323 m with 593 m (+270 m). Those values
model an assumed section/date, not a verified closure boundary or signed detour.
Save both a journey and confirmed scenario to reproduce its local alert.

## Run the complete offline evaluation

Choose fresh output directories; existing evidence is never overwritten:

```text
python -B -m harness.run_readiness --output out/my-new-readiness-run
python -B -m harness.release_stress --output out/my-new-stress-run
```

The readiness run takes several minutes: 230 regression tests, 9 traffic cases,
24 coverage cases, 35 bus-collection cases and 14 frozen journey expectations.
Eleven journeys return paths checked for continuity and against an independent
distance-only Dijkstra on the same saved graph. This is not a physical survey.

The separate stress runner has six fixed diagnostic cases. Its paired ablation
shows why literal quotation alone is insufficient; it also injects a model
refusal, checks the confirmation gate and pauses new AI work. Replies and the
refusal are authored/injected; there are **zero live model requests**. These six
cases are not added to the 230-test count. CI runs both commands on Windows
and Ubuntu and preserves complete logs and observations.

## Optional dependencies and actual scope

| Capability | Dependency and limit |
| --- | --- |
| Saved-map routing and offline checks | Local Python and repository fixtures; works without a model or cloud account |
| Geographic street/3D context | Internet/WebGL and OpenFreeMap; saved schematic fallback; does not extend routing coverage |
| House-number lookup | Official Kartverket service scoped to Hamar 3403; 564 saved road/path names and map selection remain available offline |
| Notice draft / AI mitigation comparison | Optional local Ollama with `qwen2.5:3b`; install that model separately if desired. Manual assessments remain usable without it |
| Bus route catalogue | Entur snapshot for 19 November 2026: 43 discovered lines, 173 variants, 383 municipal quays; not live departures or general bus-diversion calculation |
| Alerts | Reviewed saved notices and local scenarios, checked on opening/refresh; no continuous background push or presumed reopening |

The model cannot calculate authoritative distances, confirm geometry or publish
a closure. Python validates source quotations and enforces request/size bounds;
Ollama receives context/generation ceilings. The AI pause blocks new requests,
not in-flight server computation. See [safety and scope](docs/exam-readiness.md).

## Evidence and context

The exam report is submitted separately through Wiseflow; the PDF and its
editable source are not included in this checkout. The application, context
files, test cases and raw evaluation evidence remain available below.

- [Final readiness evidence](fixtures/evaluation/runs/2026-11-29-submission/README.md).
- [Paired stress observations](fixtures/evaluation/runs/2026-11-29-release-stress/summary.md).
- [Municipal graph/source policy](docs/municipal-walking-coverage.md) and
  [bus-source provenance](fixtures/transit/hamar/README.md).
- [Release checklist](docs/submission-release.md) and
  [requirement/rubric audit](docs/exam-requirements-audit.md).
- [Development instructions](AGENTS.md), [active specification](SPEC.md), and
  [historical component procedures](docs/historical-component-readme.md).

The app uses public/synthetic sources, sanitized OSM and dated official data.
No personal accounts, contact lists or continuous GPS are collected. Online
address search transmits the query to Kartverket and basemap tiles reveal the
viewed area to the map provider. Saved journeys remain in the browser.
OpenStreetMap attribution/ODbL, Kartverket attribution and Entur/NLOD provenance
are retained in the relevant manifests. Route availability does not establish
safe access, step-free conditions, physical entrance coverage or live reopening.
