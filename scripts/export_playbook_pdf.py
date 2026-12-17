from pathlib import Path
import subprocess, json, re, hashlib, html, math, argparse, os
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.parse import unquote
from collections import Counter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, LongTable, TableStyle, Image, HRFlowable, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.pagesizes import A4

parser=argparse.ArgumentParser(description='Export only playbook.md in the saved reMarkable layout; never include linked documents.')
parser.add_argument('--date',default=datetime.now(ZoneInfo('Europe/Berlin')).date().isoformat())
parser.add_argument('--prepare',action='store_true')
args=parser.parse_args()
ROOT=Path(__file__).resolve().parents[1]
DATE=args.date
DATE_LABEL=datetime.fromisoformat(DATE).strftime('%d.%m.%Y')
WORK=ROOT/'tmp/pdfs'/('playbook-'+DATE)
OUT=ROOT/'output/pdf'/('Agentic-Requirements-Engineering-Playbook-'+DATE+'.pdf')
WORK.mkdir(parents=True,exist_ok=True);OUT.parent.mkdir(parents=True,exist_ok=True)
PROFILE=json.loads((ROOT/'exports/remarkable-layout.json').read_text())
runtime=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies'
font_candidates=[Path(os.environ.get('REMARKABLE_FONT_DIR','/nonexistent')),runtime/'native/libreoffice-headless/libreoffice/LibreOfficeDev.app/Contents/Resources/fonts/truetype',Path('/usr/share/fonts/truetype/dejavu')]
FONT=next((p for p in font_candidates if (p/'DejaVuSans.ttf').is_file()),None)
if FONT is None:raise SystemExit('DejaVu fonts required; set REMARKABLE_FONT_DIR.')
for family, files in {
 'Body':['DejaVuSans.ttf','DejaVuSans-Bold.ttf','DejaVuSans-Oblique.ttf','DejaVuSans-BoldOblique.ttf'],
 'Sans':['DejaVuSans.ttf','DejaVuSans-Bold.ttf','DejaVuSans-Oblique.ttf','DejaVuSans-BoldOblique.ttf'],
 'Mono':['DejaVuSansMono.ttf','DejaVuSansMono-Bold.ttf','DejaVuSansMono-Oblique.ttf','DejaVuSansMono-BoldOblique.ttf']}.items():
 names=[family,family+'-Bold',family+'-Italic',family+'-BoldItalic']
 for name,f in zip(names,files):pdfmetrics.registerFont(TTFont(name,str(FONT/f)))
 pdfmetrics.registerFontFamily(family,normal=names[0],bold=names[1],italic=names[2],boldItalic=names[3])
INK=BLUE=colors.black;MUTED=colors.HexColor('#333333');LINE=colors.HexColor('#777777');PALE=colors.HexColor('#eeeeee')
PAGE_W=PROFILE['page_width_pt'];PAGE_H=PROFILE['page_height_pt']
LEFT=PROFILE['margin_left_pt'];RIGHT=PROFILE['margin_right_pt'];TOP=PROFILE['margin_top_pt'];BOTTOM=PROFILE['margin_bottom_pt'];WIDTH=PAGE_W-LEFT-RIGHT
styles={
 'body':ParagraphStyle('Body',fontName='Body',fontSize=10.5,leading=14,textColor=INK,spaceAfter=5,splitLongWords=True,allowWidows=0,allowOrphans=0),
 'small':ParagraphStyle('Small',fontName='Sans',fontSize=7.5,leading=10,textColor=MUTED,spaceAfter=7,splitLongWords=True),
 'part':ParagraphStyle('Part',fontName='Sans-Bold',fontSize=9.5,leading=12,textColor=INK,spaceAfter=9,keepWithNext=True),
 'chapter':ParagraphStyle('Chapter',fontName='Sans-Bold',fontSize=20,leading=24,textColor=INK,spaceAfter=11,keepWithNext=True),
 'h2':ParagraphStyle('H2',fontName='Sans-Bold',fontSize=14,leading=17,textColor=INK,spaceBefore=13,spaceAfter=9,keepWithNext=True),
 'h3':ParagraphStyle('H3',fontName='Sans-Bold',fontSize=11.5,leading=14.5,textColor=INK,spaceBefore=10,spaceAfter=5,keepWithNext=True),
 'quote':ParagraphStyle('Quote',fontName='Body',fontSize=10.5,leading=14,textColor=INK,leftIndent=10,rightIndent=10,borderColor=INK,borderWidth=.7,borderPadding=6,spaceBefore=7,spaceAfter=10),
 'code':ParagraphStyle('Code',fontName='Mono',fontSize=8.8,leading=11.5,textColor=INK,backColor=colors.HexColor('#f5f5f5'),borderPadding=5,spaceBefore=6,spaceAfter=8,splitLongWords=True),
 'table':ParagraphStyle('Cell',fontName='Sans',fontSize=9,leading=11.8,textColor=INK,spaceAfter=2,splitLongWords=True,allowWidows=1,allowOrphans=1),
 'th':ParagraphStyle('TableHead',fontName='Sans-Bold',fontSize=9,leading=11.8,textColor=INK,spaceAfter=1,splitLongWords=True),
}
styles['compactbody']=ParagraphStyle('CompactBody',parent=styles['body'],leading=14,spaceAfter=5)
GROUPS=[('P','Playbook',['playbook.md'])]
SOURCES=[]; documents={}; unsupported=Counter(); anchors={}; metadata=[]
def norm(s):return str(s).translate(str.maketrans({'\u2010':'-','\u2011':'-','\u2012':'-','\u2013':'-','\u2014':'-','\u00a0':' '}))
def esc(s):return html.escape(norm(s),quote=True)
def plain(inlines):
 out=[]
 for x in inlines:
  t=x['t'];c=x.get('c')
  if t=='Str':out.append(c)
  elif t in ('Space','SoftBreak','LineBreak'):out.append(' ')
  elif t=='Code':out.append(c[1])
  elif t in ('Strong','Emph','Strikeout','SmallCaps','Superscript','Subscript'):out.append(plain(c))
  elif t in ('Link','Image','Span'):out.append(plain(c[1]))
  elif t=='Quoted':out.append('“'+plain(c[1])+'”')
  elif t=='Math':out.append(c[1])
 return norm(''.join(out))
def collect_headers(blocks):
 for b in blocks:
  if b['t']=='Header':yield b
  elif b['t']=='Div':yield from collect_headers(b['c'][1])
for gi,(letter,title,paths) in enumerate(GROUPS):
 for path in paths:
  p=(ROOT/path).resolve();rel=p.relative_to(ROOT).as_posix();idx=len(SOURCES)+1;prefix=f'doc-{idx:02d}'
  raw=p.read_text()
  if p.suffix=='.toml':
   blocks=[{'t':'Header','c':[1,['junior-engineer-agent',[],[]],[{'t':'Str','c':'Agentendefinition: Junior Engineer'}]]},{'t':'CodeBlock','c':[['',['toml'],[]],raw]}]
  else:blocks=json.loads(subprocess.check_output(['pandoc','--from=markdown','--to=json'],input=raw.encode()))['blocks']
  heading=next((x for x in blocks if x['t']=='Header'),None)
  title_doc=plain(heading['c'][2]) if heading else p.stem
  row={'path':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'prefix':prefix,'title':title_doc,'group':letter,'number':idx}
  metadata.append(row);SOURCES.append(rel);documents[rel]={'blocks':blocks,**row}
  anchors[(rel,'')]=prefix
  for h in collect_headers(blocks):anchors[(rel,h['c'][1][0])]=prefix+'-'+h['c'][1][0]
if args.prepare:
 diagrams=[]
 for rel,doc in documents.items():
  number=0
  for match in re.finditer(r'^```mermaid\s*\n(.*?)^```\s*$',(ROOT/rel).read_text(),re.M|re.S):
   diagrams.append({'file':rel,'index':number,'code':match.group(1).strip(),'id':f'diagram-{len(diagrams)+1:02d}'})
   number+=1
 (WORK/'diagrams.json').write_text(json.dumps(diagrams,ensure_ascii=False,indent=2))
 (WORK/'sources.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2))
 print(json.dumps({'sources':len(metadata),'diagrams':len(diagrams)}));raise SystemExit(0)
DIAGRAMS={}
link_fallbacks=[]
individual_mode=False
def inline(xs,current):
 out=[]
 for x in xs:
  t=x['t'];c=x.get('c')
  if t=='Str':out.append(esc(c))
  elif t in ('Space','SoftBreak'):out.append(' ')
  elif t=='LineBreak':out.append('<br/>')
  elif t in ('Strong','Emph','Superscript','Subscript'):
   tag={'Strong':'b','Emph':'i','Superscript':'super','Subscript':'sub'}[t];out.append(f'<{tag}>'+inline(c,current)+f'</{tag}>')
  elif t in ('SmallCaps','Strikeout'):out.append(inline(c,current))
  elif t=='Code':out.append('<font name="Mono" size="8.5">'+esc(c[1])+'</font>')
  elif t=='Quoted':out.append('“'+inline(c[1],current)+'”')
  elif t=='Span':out.append(inline(c[1],current))
  elif t=='Link':
   label=inline(c[1],current);url=c[2][0]
   if re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:',url):dest=url
   else:
    parts=unquote(url).split('#',1);target=parts[0];frag=parts[1] if len(parts)>1 else ''
    p=((ROOT/current).parent/target).resolve() if target else ROOT/current
    try:rel=p.relative_to(ROOT).as_posix()
    except ValueError:rel=''
    if individual_mode and rel!=current:
     out.append(label)
     continue
    key=anchors.get((rel,frag))
    if key:dest='#'+key
    elif (rel,'') in anchors:
     dest='#'+anchors[(rel,'')];link_fallbacks.append({'source':current,'target':url})
    else:
     out.append(label)
     continue
   out.append('<link href="'+esc(dest)+'" color="#000000">'+label+'</link>')
  elif t=='Image':out.append(esc(plain(c[1])))
  elif t=='Math':out.append(esc(c[1]))
  elif t=='Note':out.append(' <font size="8">['+esc(' '.join(plain(z.get('c',[])) for z in c if z['t'] in ('Para','Plain')))+']</font>')
  elif t=='RawInline':
   if c[0] in ('html','html5') and c[1] in ('<br>','<br/>','<br />'):out.append('<br/>')
   else:out.append(esc(c[1]))
  elif t=='Cite':out.append(inline(c[1],current))
  else:unsupported[t]+=1
 return ''.join(out)
class RuledParagraph(Paragraph):
 def draw(self):
  super().draw();self.canv.saveState();self.canv.setStrokeColor(colors.black);self.canv.setLineWidth(.7);self.canv.line(0,-3,self.width,-3);self.canv.restoreState()
def P(text,style='body',**attrs):
 cls=RuledParagraph if style=='h2' else Paragraph
 return cls(text,styles[style] if not attrs else ParagraphStyle('local',parent=styles[style],**attrs))
class Book(BaseDocTemplate):
 def __init__(self,*args,**kw):
  self.single_title=kw.pop('single_title','')
  super().__init__(*args,**kw);self.running=self.single_title or 'Lesefassung';self.page_map={};self.heading_map=[]
  frame=Frame(LEFT,BOTTOM,WIDTH,PAGE_H-TOP-BOTTOM,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='body')
  self.addPageTemplates(PageTemplate(id='main',frames=frame,onPage=self.draw_page))
 def draw_page(self,c,doc):
  if doc.page==1 and not self.single_title:return
  c.saveState();c.setFillColor(colors.black);c.setFont('Sans',PROFILE['footer_font_pt']);c.drawCentredString(PAGE_W/2,13,'Agentic RE · '+str(doc.page));c.restoreState()
 def beforeDocument(self):self.running=self.single_title or 'Lesefassung';self.page_map={};self.heading_map=[]
 def afterFlowable(self,f):
  if hasattr(f,'bookmark'):
   self.canv.bookmarkPage(f.bookmark)
   if hasattr(f,'outline_level'):self.canv.addOutlineEntry(f.getPlainText(),f.bookmark,level=f.outline_level,closed=f.outline_level>0)
   if hasattr(f,'toc_level'):self.notify('TOCEntry',(f.toc_level,f.getPlainText(),self.page,f.bookmark))
   self.heading_map.append({'title':f.getPlainText(),'page':self.page,'key':f.bookmark})
  if hasattr(f,'running_title'):self.running=f.running_title
  if hasattr(f,'source_path'):self.page_map[f.source_path]=self.page
story=[]
def emit_blocks(blocks,current,in_table=False,depth=0,quote=False):
 out=[]; ds=documents[current];default='table' if in_table else ('quote' if quote else ('compactbody' if current in ('decisions/DEC-014-vom-groben-zum-detail.md','feedback/methodik/FB-014-bewertung.md') else 'body'))
 for b in blocks:
  t=b['t'];c=b.get('c')
  if t in ('Para','Plain'):
   out.append(P(inline(c,current) or ' ',default))
  elif t=='Header':
   level,attr,text=c
   if level==1:continue
   key=anchors[(current,attr[0])]
   f=P('<a name="'+esc(key)+'"/>'+inline(text,current),'h2' if level==2 else 'h3',**({'spaceBefore':9,'spaceAfter':4} if current in ('decisions/DEC-014-vom-groben-zum-detail.md','feedback/methodik/FB-014-bewertung.md') else {}))
   f.bookmark=key;f.outline_level=level-1
   out.append(f)
  elif t=='BulletList' or t=='OrderedList':
   items=c if t=='BulletList' else c[1];start=1 if t=='BulletList' else c[0][0]
   for n,item in enumerate(items,start):
    first=True
    for sub in item:
     if first and sub['t'] in ('Para','Plain'):
      indent=10 if in_table else 12+depth*13
      text=inline(sub['c'],current);bullet='•' if t=='BulletList' else str(n)+'.'
      st=ParagraphStyle('list',parent=styles[default],leftIndent=indent+8,firstLineIndent=0,bulletIndent=indent-4,spaceAfter=3)
      out.append(Paragraph(text,st,bulletText=bullet));first=False
     else:out+=emit_blocks([sub],current,in_table,depth+1,quote)
   if not in_table:out.append(Spacer(1,3))
  elif t=='BlockQuote':out+=emit_blocks(c,current,in_table,depth,True)
  elif t=='CodeBlock':
   attr,code=c
   if 'mermaid' in attr[1]:
    n=ds.setdefault('diagram_number',0);ds['diagram_number']=n+1;d=DIAGRAMS[(current,n)]
    image=Image(str(WORK/(d['id']+'.png')))
    ratio=min(WIDTH/d['width'],(PAGE_H-TOP-BOTTOM-28)/d['height'],.65)
    image.drawWidth=d['width']*ratio;image.drawHeight=d['height']*ratio;image.hAlign='CENTER'
    out.extend([Spacer(1,6),image,Spacer(1,8)])
   else:
    lines=esc(code).replace(' ','&#160;').replace('\n','<br/>')
    out.append(P(lines,'code'))
  elif t=='Table':
   _,caption,spec,head,bodies,foot=c
   head_rows=head[1];body_rows=[]
   for body in bodies:body_rows+=body[2]+body[3]
   rows=head_rows+body_rows+foot[1]
   if not rows:continue
   ncol=len(spec);data=[];weights=[0]*ncol
   for ri,row in enumerate(rows):
    cells=[]
    for ci,cell in enumerate(row[1]):
     cell_blocks=cell[4]
     vals=emit_blocks(cell_blocks,current,True)
     if ri<len(head_rows):
      vals=[P(inline(z['c'],current),'th') if z['t'] in ('Para','Plain') else k for z,k in zip(cell_blocks,vals)]
     cells.append(vals or [P(' ','table')])
     txt=' '.join(plain(z.get('c',[])) for z in cell_blocks if z['t'] in ('Para','Plain'))
     if ci<ncol:weights[ci]+=len(txt)
    while len(cells)<ncol:cells.append(P(' ','table'))
    data.append(cells)
   weights=[max(7,math.sqrt(w+1)) for w in weights]
   weights=[max(0.13,min(0.48,w/sum(weights))) for w in weights]
   widths=[WIDTH*w/sum(weights) for w in weights]
   if ncol==3 and head_rows:
    first_head=' '.join(plain(b.get('c',[])) for b in head_rows[0][1][0][4] if b['t'] in ('Para','Plain'))
    if first_head=='Schritt':widths=[WIDTH*.24,WIDTH*.43,WIDTH*.33]
   table=LongTable(data,colWidths=widths,repeatRows=len(head_rows),hAlign='LEFT',splitByRow=1,splitInRow=0,spaceBefore=5,spaceAfter=9)
   rules=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,-1),.3,LINE)]
   if head_rows:rules += [('BACKGROUND',(0,0),(-1,len(head_rows)-1),PALE),('LINEBELOW',(0,len(head_rows)-1),(-1,len(head_rows)-1),.7,colors.black)]
   table.setStyle(TableStyle(rules));out.append(table)
  elif t=='HorizontalRule':out.extend([Spacer(1,6),HRFlowable(width='100%',thickness=.5,color=LINE),Spacer(1,7)])
  elif t=='Div':out+=emit_blocks(c[1],current,in_table,depth,quote)
  elif t=='RawBlock':
   if c[0] in ('html','html5') and c[1].lstrip().startswith('<!--'):continue
   if c[0] in ('tex','latex') and c[1].strip() in ('\\newpage','\\pagebreak'):out.append(PageBreak())
   else:unsupported[t]+=1
  elif t=='DefinitionList':
   for term,defs in c:
    out.append(P('<b>'+inline(term,current)+'</b>',default))
    for definition in defs:out+=emit_blocks(definition,current,in_table,depth,quote)
  elif t=='Null':continue
  else:unsupported[t]+=1
 return out
# Exactly one source. No cover, summary, appendices or linked documents.
d=documents['playbook.md']
heading=next(b for b in d['blocks'] if b['t']=='Header')
first_anchor=anchors[('playbook.md',heading['c'][1][0])]
f=P('<a name="'+d['prefix']+'"/><a name="'+esc(first_anchor)+'"/>'+esc(d['title']),'chapter')
f.bookmark=d['prefix'];f.outline_level=0;f.source_path='playbook.md'
story=[f]+emit_blocks(d['blocks'],'playbook.md')
book=Book(str(OUT),pagesize=(PAGE_W,PAGE_H),leftMargin=LEFT,rightMargin=RIGHT,topMargin=TOP,bottomMargin=BOTTOM,title=d['title']+' - '+DATE_LABEL,author='Requirements Engineering Playbook',pageCompression=1,allowSplitting=1,single_title=d['title'])
book.build(story)
manifest={'stand':DATE,'pdf':str(OUT.relative_to(ROOT)),'pdf_sha256':hashlib.sha256(OUT.read_bytes()).hexdigest(),'pages':book.page,'layout':PROFILE,'git_commit':subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip(),'sources':metadata,'source_start_pages':book.page_map,'headings':book.heading_map,'diagrams':list(DIAGRAMS.values()),'unsupported_ast':dict(unsupported),'link_fallbacks':link_fallbacks}
(WORK/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
(ROOT/'output/pdf'/('Agentic-Requirements-Engineering-Playbook-'+DATE+'-quellenstand.json')).write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print(json.dumps({'pdf':str(OUT),'pages':book.page,'layout':PROFILE,'git_commit':subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip(),'documents':len(SOURCES),'diagrams':len(DIAGRAMS),'unsupported':dict(unsupported),'link_fallbacks':len(link_fallbacks)},ensure_ascii=False))
