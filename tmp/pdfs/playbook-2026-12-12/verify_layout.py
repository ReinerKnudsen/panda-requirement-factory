from pathlib import Path
import hashlib, json
from PIL import Image, ImageChops, ImageDraw
import pdfplumber
import pypdfium2 as pdfium
from pypdf import PdfReader

root=Path.cwd()
work=root/'tmp/pdfs/playbook-2026-12-12'
manifest=json.loads((work/'manifest.json').read_text())
sources=manifest['sources']
expected={p.as_posix() for p in Path('.').glob('*.md')}
for folder in ('decisions','templates','feedback/methodik','.agents/skills'):
    expected.update(p.as_posix() for p in Path(folder).rglob('*.md'))
expected.update(p.as_posix() for p in Path('.codex/agents').glob('*.toml'))
assert {s['path'] for s in sources}==expected
assert not manifest['unsupported_ast'] and not manifest['link_fallbacks']
combined=root/manifest['pdf']
reader=PdfReader(combined)
assert len(reader.pages)==manifest['pages']
assert manifest['source_start_pages']['kurzfassung.md']==2
for i,headline in enumerate(('1. Auftrag und Zusammenarbeit','2. Vom Gesamtbild ins Detail','3. Qualität der Anforderungen und nächster Schritt'),1):
    assert headline in reader.pages[i].extract_text()
assert 'Hinweise zur Lesefassung' in reader.pages[4].extract_text()

issues=[]
samples=[]
image_counts={}
files=[(combined,None)]
for s in sources:
    source=root/s['path']
    assert hashlib.sha256(source.read_bytes()).hexdigest()==s['sha256']
    single=root/s['individual_pdf']
    assert hashlib.sha256(single.read_bytes()).hexdigest()==s['individual_sha256']
    assert not any(word in source.read_text().casefold() for word in ('cat6','narrowleaf')),source
    files.append((single,s))

for pdf,source in files:
    render=pdfium.PdfDocument(pdf)
    image_pages=[]
    with pdfplumber.open(pdf) as doc:
        for i,page in enumerate(doc.pages):
            chars=page.chars
            for char in chars:
                if char['x0']<41 or char['x1']>page.width-39 or char['top']<10 or char['bottom']>page.height-8:
                    issues.append((pdf.name,i+1,'text bounds',char['text']))
            if not chars:
                issues.append((pdf.name,i+1,'empty text'))
            if page.images:
                image_pages.append(i)
            pixels=render[i].render(scale=.55).to_pil().convert('RGB')
            if ImageChops.difference(pixels,Image.new('RGB',pixels.size,'white')).getbbox() is None:
                issues.append((pdf.name,i+1,'blank render'))
            if source is None or i==0 or page.images or i==len(doc.pages)-1:
                samples.append((pdf.stem,i+1,pixels))
        image_counts[pdf.name]=sum(len(p.images) for p in doc.pages)
    if source:
        assert len(render)==source['individual_pages'],pdf
    render.close()
assert image_counts[combined.name]==sum(image_counts[p.name] for p,s in files if s)==len(manifest['diagrams'])
for offset in range(0,len(samples),24):
    sheet=Image.new('RGB',(1490,1040),'#e2e8ed')
    draw=ImageDraw.Draw(sheet)
    for position,(name,num,pixels) in enumerate(samples[offset:offset+24]):
        x=position%8*186;y=position//8*345
        pixels.thumbnail((174,305))
        sheet.paste(pixels,(x+6,y+5))
        draw.text((x+6,y+315),name[:25],fill='black')
        draw.text((x+6,y+330),f'S. {num}',fill='black')
    sheet.save(work/f'layout-{offset//24+1:02}.jpg',quality=84)
for index in (1,2,3):
    with pdfium.PdfDocument(combined) as render:
        render[index].render(scale=1.15).to_pil().save(work/f'summary-{index+1}.png')
report={'documents':len(files),'pages_checked':sum(s['individual_pages'] for s in sources)+len(reader.pages),'summary_pages':[2,3,4],'rendered_diagrams_per_edition':len(manifest['diagrams']),'issues':issues,'contact_sheets':(len(samples)+23)//24}
(work/'layout-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print({**report,'issues':issues[:10],'issue_count':len(issues)})
raise SystemExit(bool(issues))
