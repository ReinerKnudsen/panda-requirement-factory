from pathlib import Path
import json, re, hashlib
import pypdf, pdfplumber, pypdfium2 as pdfium
from PIL import Image,ImageOps,ImageDraw,ImageFont
ROOT=Path.cwd();W=ROOT/'tmp/pdfs/playbook-2026-12-10';M=json.loads((W/'manifest.json').read_text());pdf=ROOT/M['pdf']
reader=pypdf.PdfReader(pdf);texts=[p.extract_text() or '' for p in reader.pages]
assert len(texts)>80
assert len(M['source_start_pages'])==len(M['sources'])
assert M['unsupported_ast']=={}
assert all(hashlib.sha256((ROOT/s['path']).read_bytes()).hexdigest()==s['sha256'] for s in M['sources'])
issues=[]; short=[]; imgs=[]
with pdfplumber.open(pdf) as doc:
 for num,page in enumerate(doc.pages,1):
  chars=page.chars
  bad=[c for c in chars if c['x0']<41 or c['x1']>page.width-39 or c['top']<10 or c['bottom']>page.height-8]
  if bad:issues.append({'page':num,'outside_characters':len(bad),'sample':''.join(c['text'] for c in bad)[:180]})
  if len(texts[num-1].split())<45:short.append({'page':num,'text':texts[num-1][:300]})
  if page.images:imgs.append({'page':num,'count':len(page.images)})
assert sum(x['count'] for x in imgs)==9,imgs
assert 'AN-01' in ''.join(texts)
assert 'Aktive kreative Mitarbeit ist eine verbindliche Kernaufgabe' in ''.join(texts)
assert not any('\ufffd' in text or '\u25a0' in text for text in texts)
for i,t in enumerate(texts,1):
 if '```mermaid' in t:issues.append({'page':i,'raw_mermaid':True})
for p in list(W.glob('page-*.png'))+list(W.glob('contact-*.jpg')): p.unlink()
D=pdfium.PdfDocument(pdf)
thumbs=[]
for i,page in enumerate(D):
 im=page.render(scale=1.35).to_pil().convert('RGB');im.save(W/f'page-{i+1:03d}.png')
 im.thumbnail((294,417))
 thumb=Image.new('RGB',(316,450),'#dce2e6');thumb.paste(im,((316-im.width)//2,10));ImageDraw.Draw(thumb).text((12,430),f'Seite {i+1}',fill='black')
 thumbs.append(thumb)
 if len(thumbs)==12 or i+1==len(D):
  sheet=Image.new('RGB',(1264,1350),'#c5ced4')
  for n,t in enumerate(thumbs):sheet.paste(t,((n%4)*316,(n//4)*450))
  sheet.save(W/f'contact-{(i//12)+1:02d}.jpg',quality=90);thumbs=[]
report={'pages':len(texts),'source_documents':len(M['sources']),'diagrams':imgs,'short_pages':short,'layout_issues':issues,'pdf_bytes':pdf.stat().st_size,'outline_entries':len(reader.outline),'text_characters':sum(len(t) for t in texts)}
(W/'review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
(W/'text.txt').write_text('\n\n'.join(f'PAGE {i+1}\n{t}' for i,t in enumerate(texts)))
print(json.dumps(report,ensure_ascii=False))
