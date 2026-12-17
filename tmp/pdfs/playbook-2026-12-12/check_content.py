from pathlib import Path
import subprocess,json,re
from pypdf import PdfReader
ROOT=Path.cwd();W=ROOT/'tmp/pdfs/playbook-2026-12-12';m=json.loads((W/'manifest.json').read_text());pages=PdfReader(ROOT/m['pdf']).pages

def clean(x):return ''.join(c.lower() for c in x if c.isalnum())
def ip(xs):
 out=[]
 for x in xs:
  t=x['t'];c=x.get('c')
  if t=='Str':out.append(c)
  elif t in ('Space','SoftBreak','LineBreak'):out.append(' ')
  elif t in ('Strong','Emph','SmallCaps','Strikeout','Superscript','Subscript'):out.append(ip(c))
  elif t in ('Span','Link','Image','Quoted'):out.append(ip(c[1]))
  elif t in ('Code','Math'):out.append(c[1])
 return ''.join(out)
def fragments(blocks):
 for b in blocks:
  t=b['t'];c=b.get('c')
  if t in ('Para','Plain'):yield ip(c)
  elif t=='Header':yield ip(c[2])
  elif t=='CodeBlock' and 'mermaid' not in c[0][1]:yield c[1]
  elif t=='BlockQuote':yield from fragments(c)
  elif t in ('BulletList','OrderedList'):
   for item in (c if t=='BulletList' else c[1]):yield from fragments(item)
  elif t=='Div':yield from fragments(c[1])
  elif t=='Table':
   rows=c[3][1]+[r for body in c[4] for r in body[2]+body[3]]+c[5][1]
   for row in rows:
    for cell in row[1]:yield from fragments(cell[4])
  elif t=='DefinitionList':
   for term,defs in c:
    yield ip(term)
    for d in defs:yield from fragments(d)
def rendered_text(pdf):
 texts=[]
 for page in pdf.pages:
  lines=(page.extract_text() or '').splitlines()
  if lines and lines[0].startswith('AGENTIC REQUIREMENTS') and len(lines)>3 and lines[3].isdigit():lines=lines[4:]
  texts.append('\n'.join(lines))
 return texts

texts=rendered_text(PdfReader(ROOT/m['pdf']))
missing=[]; checked=0
for n,s in enumerate(m['sources']):
 start=m['source_start_pages'][s['path']]-1
 end=m['source_start_pages'][m['sources'][n+1]['path']]-1 if n+1<len(m['sources']) else len(texts)
 combined=clean('\n'.join(texts[start:end]))
 single=clean('\n'.join(rendered_text(PdfReader(ROOT/s['individual_pdf']))))
 p=ROOT/s['path']
 if p.suffix=='.toml':fs=[p.read_text()]
 else:
  blocks=json.loads(subprocess.check_output(['pandoc',str(p),'-t','json']))['blocks'];fs=list(fragments(blocks))
 for x in fs:
  expected=clean(x)
  if len(expected)<12:continue
  for edition,found in [('Gesamt',combined),('Einzeln',single)]:
   checked+=1
   if expected not in found:missing.append({'edition':edition,'source':s['path'],'paragraph':x[:220]})
report={'checked_fragments':checked,'missing':missing};(W/'content-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({'checked_fragments':checked,'missing_count':len(missing),'examples':missing[:8]},ensure_ascii=False))
raise SystemExit(bool(missing))
