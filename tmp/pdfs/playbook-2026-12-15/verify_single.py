from pathlib import Path
import hashlib,json,re,subprocess
import pdfplumber,pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image,ImageDraw
root=Path.cwd();w=root/'tmp/pdfs/playbook-2026-12-15';m=json.loads((w/'manifest.json').read_text());pdf=root/m['pdf']
assert [s['path'] for s in m['sources']]==['playbook.md']
assert not m['unsupported_ast'] and not m['diagrams']
assert hashlib.sha256((root/'playbook.md').read_bytes()).hexdigest()==m['sources'][0]['sha256']
r=PdfReader(pdf);texts=[]
for p in r.pages:
 lines=(p.extract_text() or '').splitlines();texts.append('\n'.join(x for x in lines if not re.fullmatch(r'Agentic RE\s*·\s*\d+',x)))
full=''.join(c.lower() for c in '\n'.join(texts) if c.isalnum())
def inline(xs):
 out=[]
 for x in xs:
  t=x['t'];c=x.get('c')
  if t=='Str':out.append(c)
  elif t in ('Space','SoftBreak','LineBreak'):out.append(' ')
  elif t in ('Strong','Emph','SmallCaps','Strikeout','Superscript','Subscript'):out.append(inline(c))
  elif t in ('Span','Link','Image','Quoted','Cite'):out.append(inline(c[1]))
  elif t in ('Code','Math'):out.append(c[1])
 return ''.join(out)
def fragments(blocks):
 for b in blocks:
  t=b['t'];c=b.get('c')
  if t in ('Para','Plain'):yield inline(c)
  elif t=='Header':yield inline(c[2])
  elif t=='CodeBlock':yield c[1]
  elif t=='BlockQuote':yield from fragments(c)
  elif t in ('BulletList','OrderedList'):
   for item in (c if t=='BulletList' else c[1]):yield from fragments(item)
  elif t=='Div':yield from fragments(c[1])
  elif t=='Table':
   rows=c[3][1]+[r for body in c[4] for r in body[2]+body[3]]+c[5][1]
   for row in rows:
    for cell in row[1]:yield from fragments(cell[4])
blocks=json.loads(subprocess.check_output(['pandoc','playbook.md','-t','json']))['blocks']
missing=[];count=0
for text in fragments(blocks):
 s=''.join(c.lower() for c in text if c.isalnum())
 if len(s)<12:continue
 count+=1
 if s not in full:missing.append(text[:180])
issues=[];fonts=set()
with pdfplumber.open(pdf) as doc:
 for i,p in enumerate(doc.pages):
  if abs(p.width-444.96)>.1 or abs(p.height-592.08)>.1:issues.append((i+1,'size'))
  if not p.chars:issues.append((i+1,'empty'))
  for c in p.chars:
   fonts.add((c['fontname'],round(c['size'],1)))
   if c['x0']<22 or c['x1']>423 or c['top']<20 or c['bottom']>584:issues.append((i+1,'bounds',c['text']))
with pdfium.PdfDocument(pdf) as doc:
 for start in range(0,len(doc),9):
  sheet=Image.new('RGB',(705,972),'#dedede');draw=ImageDraw.Draw(sheet)
  for slot,i in enumerate(range(start,min(start+9,len(doc)))):
   im=doc[i].render(scale=.47).to_pil();x=slot%3*235;y=slot//3*324;sheet.paste(im,(x+12,y+5));draw.text((x+12,y+292),f'Seite {i+1}',fill='black')
  sheet.save(w/f'single-contact-{start//9+1}.png')
 for i in [0,2,11,20,26]:
  if i<len(doc):doc[i].render(scale=1.5).to_pil().save(w/f'single-page-{i+1}.png')
report={'pages':len(r.pages),'source_files':['playbook.md'],'fragments_checked':count,'missing':missing,'layout_issues':issues,'bookmarks':len(m['headings']),'fonts':sorted(fonts)}
(w/'single-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False))
assert not missing and not issues
