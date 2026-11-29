# Submission release — 29 November 2026

## Selected version

Application main: `b3f5c385750ffc6038244f50e4a5c9819e02d025`.
PR #33 adds the direct bus stop list; PR #34 adds the biltrafikk retrieval fix
and archived experiment evidence. Both are merged. This packaging step changes
the paper, evidence and documentation, plus a separate frozen stress runner and CI step; it adds no application features.
The annotated `exam` tag identifies the complete release, records final CI and
the PDF checksum, and must remain unchanged after the examination deadline.

## Final evidence

- Fresh offline readiness: 230/230 unit tests; 9/9 traffic, 24/24 coverage,
  35/35 bus cases; 14/14 frozen journey expectations, including 11 routes.
- Python 3.12.12 local run; original application-checkpoint CI passed.
- Release code checkpoint `0a2c8fe`: both Windows/Ubuntu Python 3.12 jobs passed
  readiness and all six stress diagnostics: https://github.com/lomrix/weather-demo-live/actions/runs/46292822473.
  Final tagged-commit verification is linked in the annotated exam tag.
- Separate offline notice replay passed (3B 2/4, 9B 3/4). Four legacy funding
  checks passed. Do not add these separate runs into the 230-test total.
- Separate release mechanism diagnostic: 6/6 fixed cases passed; two negative
  quotation-only comparisons and one positive control, empty retrieval, injected
  refusal/confirmation/manual path, and AI pause. Zero live model requests.
- Report: 8 main-text pages in NeurIPS preprint format; references and mandatory
  appendices follow. Raw evaluation records accompany the source/PDF.

## Report corrections

Updated the stale revision/test counts, municipal graph/address behavior,
endpoint snapping evidence, actual token/request budgets and pause scope.
Removed unsupported claims that the unpublished outage-card interface ships.
Separated canonical source hashing from pinned CRLF street-index serialization.
Preserved live-versus-simulated, diagnosed-repair-versus-unseen evaluation and
developer-versus-human usability distinctions. Future work remains concise.

The supplied notice handoff is complete; no further teammate patch is expected.
The lecturer clarified on 26 November, as reported by the group, that an honest
account of actual discussions/work is sufficient and message attachments are
not required. No eight past meetings or human usability results were invented.

## Before the students submit

Both students read the final PDF, resolve any inaccurate account or source
interpretation, confirm Wiseflow's candidate-number requirements, and approve
the exact paper/repository release. Group invitation acceptance was confirmed.
The public repository and the local run do not replace uploading the required
white paper to Wiseflow. No submission or declaration has been made by the agent.

Known scope: saved timetables and refresh/on-open alerts; no continuous push,
verified reopening, door-to-door access guarantee or measured willingness to pay.
Independent usability testing remains undone and is not claimed in the paper.

## Final examiner-review response

Paper Section 4 now has the exact intervention→mechanism→outcome table and
reproduction path. Section 5.2 answers why the LLM is optional and what would
justify greater authority. Removed internal prototype-interface discussion and
replaced the editorial prompt example with a technical evidence challenge.
The root README, AGENTS purpose and active SPEC contract now describe the same
workflow; older instructions are clearly historical. The six-case diagnostic is
separate from the original 230-test run. CI includes both evaluation commands.
No independent user observation was available and none was fabricated.

## Publication

The user explicitly instructed completion of the release on 29 November.
The final additions are published through PR #35. Report-only release references
are finalized against verified code checkpoint 0a2c8fe. The public annotated
exam tag records the final merge commit, its CI proof and exact PDF checksum.
No Wiseflow upload, declaration or final submission has been made by the agent.
