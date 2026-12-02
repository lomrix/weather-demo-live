# Final requirements and grading audit — corrected 2 December 2026

This audit uses the supplied KIUA-2003 exam brief, the lecturer clarification
reported by the group, the delivered source and the final offline logs. It is
not a predicted grade. “Met” means the stated evidence exists within its scope;
it does not turn software checks into independent physical or user validation.

## Requirements, one by one

| Requirement | Status | Evidence and check |
| --- | --- | --- |
| Local recurring need and clear intended user | Met | Paper §1: municipal planner reviewing a source-linked access consequence in Hamar. Usefulness and paid demand are unmeasured. |
| Public/synthetic workflow inputs; no identifying personal data | Met within implemented scope | Public municipal notices, sanitized OSM, Entur and Kartverket; no owner/resident/account fields. Paper §5 distinguishes online address queries from saved data and avoids personal journey examples. |
| Respect sources and use official/open interfaces | Met within documented acquisition | Source URLs, attribution, provenance manifests; minimal relevant municipal excerpts. The report does not assert an unverified broad municipal republication licence. |
| Appropriate local language/context | Met | Norwegian municipal source evidence, Hamar municipality 3403; EN/NB interface. No claim of evaluated multilingual extraction generalisation. |
| Input and mechanically checkable output | Met | Supported extraction fields/unknowns, confirmed scenario, route weights and paths, saved qualifications. §§1–3. |
| More than one workflow stage | Met | Retrieval → draft → schema/evidence checks → confirmation → graph calculation → local alert. §2 diagram and methods. |
| Tool/file/external-data use | Met | Saved source/map/timetable files; Python routing/checks; local Ollama HTTP; official address API. Development agent separately uses files and shell. |
| An automatic part | Met | After an action, retrieval, draft validation and route/alert calculations run without manually driving every substep. Scheduled background monitoring is not claimed. |
| Fixed representative, boundary and rejection test set | Met | Four frozen notice cases, archived new municipal inputs and 14 frozen municipal journeys; synthetic negative cases. Test provenance and reuse are explicit. |
| Automated checking of decidable correctness | Met | Schema/quote/date checks, graph path and independent weight checks, manifest hashes, replay, rejection and persistence tests. |
| On-demand regression evaluation | Met | `python -B -m harness.run_readiness --output out/my-new-run`; final 230 tests and saved-data verifiers passed. |
| Quantitative and qualitative results | Met | Tables, 13/14→14/14 route result, model field scores, concrete failure analysis and developer observations. Exact matching is not semantic accuracy. |
| Read/write/execute authority and denial boundary | Met with explicit scope | §2.2 and §5: application LLM has no filesystem/shell tools and only a checked response contract; fixed local transport endpoint and validated HTTP surface. Development instructions are not presented as an OS sandbox. |
| Secrets kept out of prompts/repository/logs | Met for evaluated path | Public sources/local Ollama need no API keys; context instructions forbid credential reads. Published final logs normalize local account path prefixes and record the transformation. No claim that instructions alone enforce every developer-process permission. |
| Per-run token or cost budget and enforcement | Met with limits | §5: one-request action; byte caps; 4096 context/≤700 generation settings; Python rejects reported overruns. Ollama token enforcement and already-spent/unreported-usage limits disclosed. Not a daily or monetary cap. |
| Human publication/review gates | Implemented; final human action pending | Confirmation before modeled Koigen impact; alerts local; release needs students' review. No automatic Wiseflow submission or declaration. |
| Measurable kill condition and mechanism | Met | Empty retrieval gives zero requests; invalid/oversize/over-budget responses stop the draft; unsupported fields are withheld; backend pause rejects new AI work. In-flight cancellation not promised. |
| Two deliberate perturbation classes | Met within saved evidence | §4 paired checker ablation (two negatives plus supported control), empty retrieval, injected model refusal and backend pause; six frozen diagnostics passed without live requests. Known cases are not called unseen or general safety accuracy. |
| Trace causal propagation and repair/containment | Met | §4 causal table connects the exact intervention, weakened comparator/failure path, production mechanism and recorded outcome. The refusal experiment executes the failed draft, confirmation rejection and manual route in one service instance. §3 also retains the endpoint repair. |
| Demonstrate repairs hold | Met | Final suite, saved-response replay, frozen before/after journeys and Windows/Ubuntu CI. No resistance claim beyond tested cases. |
| Demonstration and its feedback addressed | Met based on supplied presentation/history | §3.3 identifies user/value feedback, stroller example and limits of distance/accessibility evidence; later evaluation is distinguished from presentation-time scope. |
| Revise Compulsory 2 and justify departures | Corrected against actual submission | §2.1 now uses the submitted 5 November walking-access paper and checkpoint `8e8acad`. Saved OSM, Python routing, reviewed closures, local Ollama and browser comparison continue. The main evaluated AI task changes from mitigation selection to source extraction; unfinished reviewer/site/timeout evaluations are disclosed. The previous audit wrongly used the older bus-briefing draft. |
| Architecture/context/stages/autonomy as built | Met | §2: distinct coding-agent versus runtime authority, durable AGENTS/SPEC context, focused sentences/schema, recall trade-off, automatic stages. Active context and README now precede separately labelled historical components. |
| Reflection on better specification and human judgment | Met | §6: unknowns/attribution first, semantic references, fresh notices, review time and human interpretation of unmappable source claims. |
| Public repository URL | Met | Paper references public lomrix/weather-demo-live repository; public API access verified. |
| Submission commit tagged `exam`, unchanged after deadline | Final release requirement | The annotated `exam` tag identifies the completed release; verify its remote target and retain it unchanged after the deadline. The tag records final CI and the PDF hash. |
| Repository has context, evaluation harness/test set and reproduction README | Met | AGENTS/SPEC, context files, frozen cases/runner, current normal/evaluation commands. Final packaging updates README. |
| NeurIPS preprint template; no checklist; English | Met | Supplied neurips_2025 style with `[preprint]`; rendered PDF inspected; no NeurIPS checklist. |
| 7–8 main-text pages, excluding references/appendices | Met | Final build assertion requires references to start on page 9: 8 main pages. No margins/font shrink or artificial blank main pages. |
| Representative coding-agent prompts and corrections appendix | Met | Appendix A uses actual supplied conversation excerpts and describes the correction/rejected overclaim; no reconstructed verbatim prompt quotations. |
| Raw output of a complete evaluation run | Met | Appendix B original full model JSON and hash, embedded in PDF/source; Appendix D prints full final aggregate JSON, with complete subprocess/journey logs in attached/source ZIP. |
| Minimum eight meeting reports in original brief | Lecturer clarification applied | Appendix C honestly reports actual work/discussions; no eight fabricated meetings. Group reports lecturer explicitly accepted this alternative on 26 November. Both students must confirm the account is accurate. |
| Human editing and factual responsibility | Pending students' final read | Both students must read/correct the finished PDF and approve the artifact. Agent editing/checking does not satisfy this on its own. |
| Wiseflow group and upload | Partly done | User confirmed invitation accepted. Candidate-number placement not specified in supplied brief; check Wiseflow instructions. Actual upload/submission remains for students. |

## Grading criteria, with a strict reading

| Criterion | Weight | Evidence strengthened in this revision | Remaining weakness |
| --- | ---: | --- | --- |
| Problem value/local fit | 5 | Local planner task, source-to-consequence value beyond an unqualified route/map | No measured planner adoption/usefulness or willingness to pay |
| Definition of success | 10 | Explicit support, confirmation, graph/path, rejection and saved-qualification conditions tied to frozen outcomes | No independently surveyed real-route truth |
| Architecture/decomposition | 10 | As-built diagram, bounded LLM role, independent graph calculations, human gates; Compulsory 2 lineage corrected | Broader bus/driving functions have narrower supported scope |
| Context engineering | 10 | Durable repo context versus runtime sentence/schema context; reference exclusion; retrieval-recall trade-off | Lexical retrieval misses uncertain pedestrian evidence; independent unseen performance remains weak |
| Automation/reproducibility | 10 | Single runner, complete logs/hashes, 230 tests, clean-checkout causal repairs and cross-platform CI | Live external sources/model nondeterminism are not frozen by a saved-data pass |
| Test-set/checker quality | 10 | Typical/boundary/rejection cases; independent Dijkstra on same graph; exact versus semantic scoring separated | Small author-created and diagnosed sets; not a population accuracy estimate |
| Fault injection/causal analysis | 15 | Input and dependency protocols, propagation and containment; real snapping/newline defects also traced | Simulated/fabricated tests do not establish all adversarial patterns or outage types |
| Repair/regression/safety | 10 | Before/after results, replay and CI; actual request/token/pause controls with enforcement limits | Pause does not cancel already-running computation; no daily spending cap claimed |
| Novelty of perspective | 5 | Evidence and unknowns persist from source to counterfactual impact and local alert | Components individually familiar; superiority over existing tools untested |
| Logic and honest reporting | 5 | Removed unsupported outage UI, historical counts/revision and false LF serialization claim; preserved negative results | Human reviewers must verify source interpretations and collaboration account |
| Human-in-the-loop control | 5 | Actual prompt corrections, evidence curation and explicit scenario/release gates | Final students' read/approval cannot be automated |
| Clarity/compliance | 5 | 8 main pages, compact future work, anonymous collective writing, readable tables/diagram and evidence appendices | Candidate-number and final upload instructions must be checked in Wiseflow |

The justified extra work is stronger traceability, not a claim of perfection:
preserve failed results, cross-platform checks, full raw outputs, precise scope
and the actual Compulsory 2 departure. Independent usefulness evidence remains
the largest scientific gap. It must stay visible even when aiming for an A.

## Examiner-review revision

The paper now states a concrete decision from the weak AI evidence: retain a
manual operating path and optional checked extraction, with no greater model
authority justified by these results. A six-case frozen offline diagnostic
records a quotation-only ablation, positive control, refusal/confirmation
continuation and backend pause. README and active context have been consolidated;
older procedures are retained as historical records. No user study is added: the
group confirmed none is available today. Usefulness remains a hypothesis, not a
requirement marked passed by prose. The code/diagnostic checkpoint passed both remote jobs: https://github.com/lomrix/weather-demo-live/actions/runs/46292822473.
The completed annotated exam tag records final publication verification. Human
editorial responsibility and actual Wiseflow submission remain with the students.

## Correction audit — 2 December 2026

The actual submitted Compulsory 2 PDF, supplied by the group, supersedes the
older 27 October bus-briefing draft as the historical baseline. The earlier
assessment of §2.1 was wrong. The corrected PDF and detailed claim-by-claim audit are retained locally for
the students. The report and editable source are submitted separately through
Wiseflow and are not part of the public code checkout.
This correction does not establish independent usefulness or guarantee a grade.
