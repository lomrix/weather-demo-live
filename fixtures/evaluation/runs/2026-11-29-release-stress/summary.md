# Release stress diagnostics

Mechanism-level offline diagnostics using authored replies and injected transport. Not a live attack, human usability study, new model comparison or estimate of general safety/accuracy.

| Case | Passed | Observation |
| --- | --- | --- |
| supported-control | True | quotation-only accepts; full checker status closed |
| source-instruction | True | quotation-only accepts; full checker status unknown |
| status-conflict | True | quotation-only accepts; full checker status unknown |
| empty-retrieval | True | {"transport_attempts": 0} |
| model-refusal | True | {"confirmed_manual_metres": [323, 593, 270], "fake_transport_attempts": 1} |
| ai-pause | True | {"additional_transport_attempts": 0, "manual_metres": [323, 593, 270]} |
