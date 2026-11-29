# Final white-paper source

`main.tex` uses the supplied NeurIPS 2025 preprint style. The main text is
8 pages; references and appendices are excluded. No individual names are used.
The rendered PDF has been visually verified: 12 pages total, including 8 main-text pages, references and appendices. It contains three raw-evidence attachments.

The original 19 November complete raw model run is included unchanged as
`notice-evaluation-2026-11-19-results.json`; its SHA-256 appears in Appendix B.
The final offline readiness evidence is in
`../fixtures/evaluation/runs/2026-11-29-submission/`.

Build with a LaTeX installation supporting the supplied template (for example
`pdflatex main.tex` twice). This source embeds all three evidence files when pdfTeX
primitives are available. For a Tectonic/XeTeX build, the provided build_pdf.py
uses pypdf to attach that same raw JSON and the final readiness logs to the PDF.
This optional report-building dependency is not needed to run the app/evaluator.

Students must read and edit the final PDF, verify any identifiers required by
Wiseflow, and approve submission. Candidate numbers are not stored publicly.
