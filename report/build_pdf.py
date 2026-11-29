"""Build the paper and attach its unchanged evidence (report tooling only)."""
from pathlib import Path
import hashlib
import subprocess
from pypdf import PdfReader,PdfWriter

root=Path(__file__).resolve().parent
subprocess.run(['tectonic','--untrusted','--keep-logs','main.tex'],cwd=root,check=True)
reader=PdfReader(root/'main.pdf')
writer=PdfWriter();writer.clone_document_from_reader(reader)
for name in ['notice-evaluation-2026-11-19-results.json','final-readiness-summary.json','final-readiness-logs.zip']:
    data=(root/name).read_bytes()
    writer.add_attachment(name,data)
    print(name,hashlib.sha256(data).hexdigest())
writer.add_metadata({'/Title':'Hamar Access Lab: From Municipal Notices to Checkable Walking Assessments','/Author':'KIUA-2003 project group','/Subject':'Final white paper; raw model evaluation and final offline evidence attached'})
output=root/'Hamar-Access-Lab-White-Paper.pdf'
with output.open('wb') as f:writer.write(f)
final=PdfReader(output)
refs=[i+1 for i,p in enumerate(final.pages) if p.extract_text().lstrip().startswith('References')]
assert refs==[9],f'Expected 8 main-text pages; references at {refs}'
assert len(final.attachments)==3
assert hashlib.sha256(final.attachments['notice-evaluation-2026-11-19-results.json'][0]).hexdigest()=='3b462bbfbc804a032349fe3ca9bac1d8f2cfb9c68fca20114553f24f43172eb2'
print('Verified:',len(final.pages),'pages; 8 main-text pages; 3 evidence attachments')
