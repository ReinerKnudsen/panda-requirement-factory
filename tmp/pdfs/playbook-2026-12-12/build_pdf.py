from pathlib import Path
import subprocess, json, re, hashlib, html, math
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

ROOT=Path.cwd(); WORK=ROOT/'tmp/pdfs/playbook-2026-12-12'; OUT=ROOT/'output/pdf/Agentic-Requirements-Engineering-Playbook-2026-12-12.pdf'
INDIVIDUAL=ROOT/'output/pdf/Agentic-RE-2026-12-12'
FONT=Path('/System/Library/Fonts/Supplemental')
for family, files in {
 'Body':['Georgia.ttf','Georgia Bold.ttf','Georgia Italic.ttf','Georgia Bold Italic.ttf'],
 'Sans':['Arial.ttf','Arial Bold.ttf','Arial Italic.ttf','Arial Bold Italic.ttf'],
 'Mono':['Courier New.ttf','Courier New Bold.ttf','Courier New Italic.ttf','Courier New Bold Italic.ttf']}.items():
 names=[family,family+'-Bold',family+'-Italic',family+'-BoldItalic']
 for name,f in zip(names,files):pdfmetrics.registerFont(TTFont(name,str(FONT/f)))
 pdfmetrics.registerFontFamily(family,normal=names[0],bold=names[1],italic=names[2],boldItalic=names[3])
INK=colors.HexColor('#1e2d38'); BLUE=colors.HexColor('#244f6c'); MUTED=colors.HexColor('#5b6c77'); LINE=colors.HexColor('#ccd6dd'); PALE=colors.HexColor('#eef3f6')
PAGE_W,PAGE_H=A4; LEFT=49; RIGHT=47; TOP=51; BOTTOM=45; WIDTH=PAGE_W-LEFT-RIGHT
styles={
 'body':ParagraphStyle('Body',fontName='Body',fontSize=10.1,leading=13.6,textColor=INK,spaceAfter=5,splitLongWords=True,allowWidows=0,allowOrphans=0),
 'small':ParagraphStyle('Small',fontName='Sans',fontSize=8,leading=10.8,textColor=MUTED,spaceAfter=7,splitLongWords=True),
 'part':ParagraphStyle('Part',fontName='Sans-Bold',fontSize=10.2,leading=13,textColor=BLUE,spaceAfter=9,keepWithNext=True),
 'chapter':ParagraphStyle('Chapter',fontName='Sans-Bold',fontSize=20,leading=24,textColor=INK,spaceAfter=11,keepWithNext=True),
 'h2':ParagraphStyle('H2',fontName='Sans-Bold',fontSize=13.1,leading=16.5,textColor=BLUE,spaceBefore=11,spaceAfter=5,keepWithNext=True),
 'h3':ParagraphStyle('H3',fontName='Sans-Bold',fontSize=11,leading=14,textColor=INK,spaceBefore=10,spaceAfter=5,keepWithNext=True),
 'quote':ParagraphStyle('Quote',fontName='Body-Italic',fontSize=9.8,leading=14,textColor=INK,leftIndent=13,rightIndent=10,spaceBefore=3,spaceAfter=7),
 'code':ParagraphStyle('Code',fontName='Mono',fontSize=7.6,leading=10,textColor=INK,backColor=colors.HexColor('#f4f6f7'),borderPadding=5,spaceBefore=5,spaceAfter=7,splitLongWords=True),
 'table':ParagraphStyle('Cell',fontName='Sans',fontSize=8.05,leading=10.6,textColor=INK,spaceAfter=2,splitLongWords=True,allowWidows=1,allowOrphans=1),
 'th':ParagraphStyle('TableHead',fontName='Sans-Bold',fontSize=8.1,leading=10.7,textColor=BLUE,spaceAfter=1,splitLongWords=True),
}
styles['compactbody']=ParagraphStyle('CompactBody',parent=styles['body'],leading=13.2,spaceAfter=4)
GROUPS=[
 ('S','Kurzfassung',['kurzfassung.md']),
 ('A','Arbeitsmodell und fachliche Orientierung',['README.md','playbook.md','arbeitsoptionen.md','vertiefung.md','fachliches-gesamtbild.md','domain-model.md','fachmodelle.md','pbi-qualitaet.md','pbi-abhaengigkeiten.md']),
 ('B','Entscheidungen zur Methode',['decisions/README.md']+[str(p) for p in sorted((ROOT/'decisions').glob('DEC-*.md'))]),
 ('C','Vorlagen, Arbeitsregeln und wiederverwendbare Rollen',['templates/pbi.md','templates/pbi-abhaengigkeit.md','decisions/template.md','junior-review.md','templates/junior-reviewauftrag.md','agents-and-skills.md','AGENTS.md','.agents/skills/plan-work/SKILL.md','.agents/skills/groom-backlog/SKILL.md','.agents/skills/check-readiness/SKILL.md','.codex/agents/junior-engineer.toml']),
 ('D','Methodische Erkenntnisse aus der Erprobung',['feedback/methodik/README.md']+[str(p) for p in sorted((ROOT/'feedback/methodik').glob('FB-*-bewertung.md'))]),
 ('E','Projektgedächtnis und offener Klärungsstand',['memory.md']),
 ('F','Grundlagenanhang: Workshop-Mitschrift',['agentic_engineering_workshop_factual_transcript_en.md']),
]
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
DIAGRAMS={(d['file'],d['index']):d for d in json.loads((WORK/'diagrams.json').read_text())}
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
   out.append('<link href="'+esc(dest)+'" color="#244f6c">'+label+'</link>')
  elif t=='Image':out.append(esc(plain(c[1])))
  elif t=='Math':out.append(esc(c[1]))
  elif t=='Note':out.append(' <font size="8">['+esc(' '.join(plain(z.get('c',[])) for z in c if z['t'] in ('Para','Plain')))+']</font>')
  elif t=='RawInline':
   if c[0] in ('html','html5') and c[1] in ('<br>','<br/>','<br />'):out.append('<br/>')
   else:unsupported[t]+=1
  else:unsupported[t]+=1
 return ''.join(out)
def P(text,style='body',**attrs):return Paragraph(text,styles[style] if not attrs else ParagraphStyle('local',parent=styles[style],**attrs))
class Book(BaseDocTemplate):
 def __init__(self,*args,**kw):
  self.single_title=kw.pop('single_title','')
  super().__init__(*args,**kw);self.running=self.single_title or 'Lesefassung';self.page_map={};self.heading_map=[]
  frame=Frame(LEFT,BOTTOM,WIDTH,PAGE_H-TOP-BOTTOM,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='body')
  self.addPageTemplates(PageTemplate(id='main',frames=frame,onPage=self.draw_page))
 def draw_page(self,c,doc):
  if doc.page==1 and not self.single_title:return
  c.saveState();c.setStrokeColor(LINE);c.setLineWidth(.45);c.line(LEFT,PAGE_H-33,PAGE_W-RIGHT,PAGE_H-33)
  c.setFont('Sans',8);c.setFillColor(MUTED);c.drawString(LEFT,PAGE_H-25,'AGENTIC REQUIREMENTS ENGINEERING')
  c.drawRightString(PAGE_W-RIGHT,PAGE_H-25,('Einzeldokument' if self.single_title else 'Lesefassung')+' | 12.12.2026')
  c.line(LEFT,31,PAGE_W-RIGHT,31);c.setFont('Sans',7.4);c.drawString(LEFT,20,self.running[:95]);c.drawRightString(PAGE_W-RIGHT,20,str(doc.page));c.restoreState()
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
    ratio=min(WIDTH/image.imageWidth,440/image.imageHeight,1)
    image.drawWidth=image.imageWidth*ratio;image.drawHeight=image.imageHeight*ratio;image.hAlign='CENTER'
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
   table=LongTable(data,colWidths=widths,repeatRows=len(head_rows),hAlign='LEFT',splitByRow=1,splitInRow=0 if current=='memory.md' else 1,spaceBefore=5,spaceAfter=9)
   rules=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,-1),.3,LINE)]
   if head_rows:rules += [('BACKGROUND',(0,0),(-1,len(head_rows)-1),PALE),('LINEBELOW',(0,len(head_rows)-1),(-1,len(head_rows)-1),.7,colors.HexColor('#8ba2b2'))]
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
# Cover
story += [Spacer(1,75),P('ZUSAMMENARBEIT MIT DEM ASSISTENTEN','part'),Spacer(1,17),Paragraph('Agentic<br/>Requirements<br/>Engineering',ParagraphStyle('cover',fontName='Sans-Bold',fontSize=38,leading=44,textColor=INK)),Spacer(1,23),Paragraph('Playbook - aktuelle Lesefassung',ParagraphStyle('subcover',fontName='Sans',fontSize=17,leading=23,textColor=BLUE)),Spacer(1,25),P('Stand: 12. Dezember 2026','body'),P('Von der Idee zu einer belastbaren Anforderungsstruktur mit Epics, Features, PBIs, Akzeptanzkriterien und möglichst fachlichen Testfällen.','body'),Spacer(1,32),P('Zusammenstellung der aktuellen Repository-Dokumente. Bestätigte Vorgaben, Arbeitsentwürfe und methodische Erprobungshinweise behalten ihren jeweils dokumentierten Status.','body'),P(f'{len(SOURCES)} Quelldokumente · {len(DIAGRAMS)} gerenderte Diagramme','small'),PageBreak()]
# The standalone summary is deliberately placed before all reading notes and the TOC.
summary=documents['kurzfassung.md']
f=P('<a name="'+summary['prefix']+'"/>'+esc(summary['title']),'chapter')
f.bookmark=summary['prefix'];f.outline_level=0;f.toc_level=0;f.source_path='kurzfassung.md';f.running_title='Kurzfassung'
story.append(f)
h=next(b for b in summary['blocks'] if b['t']=='Header')
story.append(P('<a name="'+esc(anchors[('kurzfassung.md',h['c'][1][0])])+'"/>','small',fontSize=1,leading=1,spaceAfter=0))
story+=emit_blocks(summary['blocks'],'kurzfassung.md')
story.append(PageBreak())
story += [P('Hinweise zur Lesefassung','chapter'),P('Die Zusammenstellung bewahrt den Inhalt und Bestätigungsstand der Quelldokumente. Sie ergänzt eine Lesereihenfolge, Seitenzahlen, interne Verweise und ein Quellenverzeichnis. Wiederholungen zwischen Arbeitsunterlagen bleiben erhalten, damit keine redaktionelle Kürzung als Methodenentscheidung erscheint.','body'),P('Empfohlener Einstieg: Teil A enthält das Arbeitsmodell und die fachliche Orientierung. Teil B begründet die dokumentierten Entscheidungen. Teil C enthält Vorlagen und Arbeitsdefinitionen. Teil D sammelt ausschließlich methodische Erkenntnisse aus der Erprobung. Teil E zeigt Festlegungen und offene Methodenfragen im Projektgedächtnis. Die englische Workshop-Mitschrift steht als Grundlagenanhang in Teil F.','body'),P('Das Methodenrepository führt keine Produktstände der parallelen Produkterprobung. Die Zusammenstellung enthält die allgemeinen Methodenunterlagen, die angepassten lokalen Skills und die Agentendefinition. Unveränderte Webinar-Vorlagen im Ordner „agents and skills“ und das OpenSpec-Gerüst sind nicht Teil dieser Lesefassung.','body'),P('Dokumentinterne Verweise führen, soweit das Ziel enthalten ist, zur entsprechenden Stelle im PDF. Internetverweise und Verweise auf nicht enthaltene lokale Vorlagen bleiben als solche erhalten. Die Quelldatei ist am Anfang jedes Kapitels angegeben; das Quellenverzeichnis enthält zusätzlich eine Prüfsummenkennung.','body'),Spacer(1,12)]
toc=TableOfContents();toc.levelStyles=[ParagraphStyle('TOC0',fontName='Sans-Bold',fontSize=10.2,leading=14,textColor=BLUE,spaceBefore=7,leftIndent=0,firstLineIndent=0),ParagraphStyle('TOC1',fontName='Sans',fontSize=9,leading=11.5,textColor=INK,spaceBefore=0,leftIndent=13,firstLineIndent=0)];toc.dotsMinLevel=1
story += [PageBreak(),P('Inhaltsverzeichnis','chapter'),toc]
for letter,title,paths in GROUPS:
 if letter=='S':continue
 for n,path in enumerate(paths):
  rel=(ROOT/path).resolve().relative_to(ROOT).as_posix();d=documents[rel]
  story.append(PageBreak())
  if n==0:
   f=P('TEIL '+letter+' · '+esc(title),'part');f.bookmark='part-'+letter;f.outline_level=0;f.toc_level=0;f.running_title=title;story.append(f)
  f=P('<a name="'+d['prefix']+'"/>'+str(d['number'])+'. '+esc(d['title']),'chapter');f.bookmark=d['prefix'];f.outline_level=1;f.toc_level=1;f.source_path=rel;story.append(f)
  story.append(P('Quelle: '+esc(rel),'small'))
  h=next((b for b in d['blocks'] if b['t']=='Header'),None)
  if h:
   a=anchors[(rel,h['c'][1][0])];story.append(P('<a name="'+esc(a)+'"/>','small',fontSize=1,leading=1,spaceAfter=0))
  story+=emit_blocks(d['blocks'],rel)
story.append(PageBreak());f=P('Quellenverzeichnis und Dateistand','chapter');f.bookmark='sources';f.outline_level=0;f.toc_level=0;f.running_title='Quellenverzeichnis';story.append(f)
story.append(P('Die folgenden Kennungen sind die ersten zwölf Zeichen der SHA-256-Prüfsumme der bei der Erstellung gelesenen Quelldatei. Sie dienen der Wiedererkennung dieses Dateistands. Die vollständigen Prüfsummen werden im lokalen Erstellungsmanifest festgehalten.','body'))
data=[[P('Nr.','th'),P('Quelldatei','th'),P('SHA-256 (kurz)','th')]]
for d in metadata:data.append([P(str(d['number']),'table'),P(esc(d['path']),'table'),P(d['sha256'][:12],'table')])
t=LongTable(data,colWidths=[29,WIDTH-126,97],repeatRows=1,spaceBefore=6);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),PALE),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,0),(-1,-1),.3,LINE)]));story.append(t)
book=Book(str(OUT),pagesize=A4,leftMargin=LEFT,rightMargin=RIGHT,topMargin=TOP,bottomMargin=BOTTOM,title='Agentic Requirements Engineering Playbook - Lesefassung 12.12.2026',author='Requirements Engineering Playbook',pageCompression=1,allowSplitting=1)
book.multiBuild(story)
individual_mode=True
INDIVIDUAL.mkdir(parents=True,exist_ok=True)
special_names={
 'README.md':'README-Playbook',
 'decisions/README.md':'Entscheidungsverzeichnis',
 'decisions/template.md':'Vorlage-Decision-Record',
 'feedback/methodik/README.md':'Methodenfeedback-Verzeichnis',
 'templates/pbi.md':'Vorlage-PBI',
 'templates/pbi-abhaengigkeit.md':'Vorlage-PBI-Abhaengigkeit',
 'templates/junior-reviewauftrag.md':'Vorlage-Junior-Reviewauftrag',
 'agentic_engineering_workshop_factual_transcript_en.md':'Workshop-Transkript-EN',
}
file_names=set()
for row in metadata:
 rel=row['path']
 doc=documents[rel]
 stem=special_names.get(rel,Path(rel).stem)
 if stem=='SKILL':stem='Skill-'+Path(rel).parent.name
 filename=stem+'.pdf'
 assert filename.casefold() not in file_names,filename
 file_names.add(filename.casefold())
 target=INDIVIDUAL/filename
 heading=next(b for b in doc['blocks'] if b['t']=='Header')
 first_anchor=anchors[(rel,heading['c'][1][0])]
 title=P('<a name="'+doc['prefix']+'"/><a name="'+esc(first_anchor)+'"/>'+esc(doc['title']),'chapter')
 title.bookmark=doc['prefix'];title.outline_level=0
 doc.pop('diagram_number',None)
 blocks=[title,P('Quelle: '+esc(rel),'small')]+emit_blocks(doc['blocks'],rel)
 single=Book(str(target),pagesize=A4,leftMargin=LEFT,rightMargin=RIGHT,topMargin=TOP,bottomMargin=BOTTOM,title=doc['title'],author='Requirements Engineering Playbook',pageCompression=1,allowSplitting=1,single_title=doc['title'])
 single.build(blocks)
 row['individual_pdf']=str(target.relative_to(ROOT))
 row['individual_pages']=single.page
 row['individual_sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
manifest={'stand':'2026-12-12','pdf':str(OUT.relative_to(ROOT)),'pdf_sha256':hashlib.sha256(OUT.read_bytes()).hexdigest(),'pages':book.page,'sources':metadata,'source_start_pages':book.page_map,'headings':book.heading_map,'diagrams':list(DIAGRAMS.values()),'unsupported_ast':dict(unsupported),'link_fallbacks':link_fallbacks}
(WORK/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print(json.dumps({'pdf':str(OUT),'pages':book.page,'documents':len(SOURCES),'diagrams':len(DIAGRAMS),'unsupported':dict(unsupported),'link_fallbacks':len(link_fallbacks)},ensure_ascii=False))
