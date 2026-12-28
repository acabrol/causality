#!/usr/bin/env python3
"""Build the two standalone Causality playtest PDFs from the repository Markdown.

Requirements: Python 3, reportlab, lxml, pandoc; graphviz and PyMuPDF for the
causal diagram. DejaVu Sans fonts (set CAUSALITY_FONT_DIR if needed).
Run from anywhere: python scripts/build_quickstart.py
"""
from pathlib import Path
import argparse, html, io, math, os, re, subprocess, tempfile
from collections import OrderedDict
from xml.sax.saxutils import escape
from lxml import html as lh
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    PageBreak, LongTable, Table, TableStyle, KeepTogether, HRFlowable, Flowable, Image)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT=Path(__file__).resolve().parents[1]
FONT_DIR=Path(os.environ.get('CAUSALITY_FONT_DIR','/usr/share/fonts/truetype/dejavu'))
for name,filename in [('Body','DejaVuSans.ttf'),('BodyBold','DejaVuSans-Bold.ttf'),('BodyItalic','DejaVuSans-Oblique.ttf'),('BodyBoldItalic','DejaVuSans-BoldOblique.ttf'),('Mono','DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT_DIR/filename)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='BodyItalic',boldItalic='BodyBoldItalic')
NAVY=colors.HexColor('#11273c'); TEAL=colors.HexColor('#156b73'); CYAN=colors.HexColor('#83d7e2')
INK=colors.HexColor('#202c38'); GRAY=colors.HexColor('#577080'); PALE=colors.HexColor('#eef5f5'); LINE=colors.HexColor('#cddade'); AMBER=colors.HexColor('#b36b25')
W,H=A4; M=17*mm; FW=W-2*M
ST={}
def style(key,**kw):
    base=dict(fontName='Body',fontSize=10.4,leading=15.3,textColor=INK,spaceAfter=6,allowWidows=0,allowOrphans=0)
    base.update(kw); ST[key]=ParagraphStyle(key,**base)
style('body'); style('small',fontSize=9,leading=12.4,spaceAfter=5); style('bullet',leftIndent=13,firstLineIndent=-10,spaceAfter=3.5)
style('h1',fontName='BodyBold',fontSize=26,leading=30,textColor=NAVY,spaceBefore=5,spaceAfter=14,keepWithNext=True)
style('h2',fontName='BodyBold',fontSize=17,leading=21,textColor=TEAL,spaceBefore=13,spaceAfter=7,keepWithNext=True)
style('h3',fontName='BodyBold',fontSize=12.8,leading=17,textColor=NAVY,spaceBefore=10,spaceAfter=6,keepWithNext=True)
style('cell',fontSize=8.5,leading=11.3,spaceAfter=0,allowWidows=1,allowOrphans=1)
style('th',fontName='BodyBold',fontSize=8.4,leading=11.1,textColor=colors.white,spaceAfter=0,allowWidows=1,allowOrphans=1)
style('quote',fontName='BodyItalic',fontSize=10.1,leading=14.5,leftIndent=8,rightIndent=6,spaceAfter=6)
style('code',fontName='Mono',fontSize=8.5,leading=12,textColor=NAVY,spaceAfter=2,allowWidows=1,allowOrphans=1)
style('cover_title',fontName='BodyBold',fontSize=45,leading=51,textColor=colors.white,spaceAfter=9)
style('cover_sub',fontName='BodyBold',fontSize=23,leading=29,textColor=CYAN,spaceAfter=12)
style('cover_body',fontSize=12,leading=18,textColor=colors.white,spaceAfter=9)
style('cover_meta',fontName='Mono',fontSize=9,leading=13,textColor=colors.HexColor('#b5d3dc'),spaceAfter=5)
style('label',fontName='BodyBold',fontSize=10,leading=14,textColor=TEAL,spaceAfter=6)
style('toc0',fontName='BodyBold',fontSize=11,leading=15,textColor=NAVY,spaceBefore=6)
style('toc1',fontName='Body',fontSize=9.4,leading=13,textColor=INK,leftIndent=14,spaceBefore=1)
style('center',fontSize=8.5,leading=12,alignment=TA_CENTER,textColor=GRAY)
style('sheethead',fontName='BodyBold',fontSize=11.4,leading=14,textColor=TEAL,spaceBefore=5,spaceAfter=3,keepWithNext=True)
style('sheetbody',fontSize=8.7,leading=11.6,spaceAfter=4)
style('card',fontSize=10.4,leading=15,spaceAfter=0)

STR={
'en':dict(title='QUICKSTART',scenario='Glass Fever Protocol',edition='PLAYTEST EDITION  •  ENGLISH',tag='Investigate the past. Preserve the present.',cover='A complete introductory booklet for a Game Master and 2–5 players. Includes the original starter adventure, the advanced variant and printable sheets.',license='Creative Commons CC0 1.0  •  Alexandre Cabrol-Perales',contents='Contents',start='Start here',rules='01 / QUICKSTART RULES',gm='02 / GAME MASTER ONLY',aid='03 / PRINTABLE PLAY AIDS',stop='Players: stop here unless your GM asks you to continue. The following pages reveal the mystery and its solution.',first='Your first session',first_steps=['Read the Quickstart rules. Everyone starts with 10 Health, 0 Mental Load and one set of dice.','The GM reads the scenario premise, the hidden truth, the Main Timeline and the clue table. Choose starter mode for a first game.','Assign investigators, draw TU20 → TU00 and gather a few index cards. Use the player briefing to start.'],roles='Ready-to-play roles',who='The scenario supplies four investigator roles: Alice (medical), Bob (logistics), Charlie (technical), Dana (social). Give each player a sheet and choose roles appropriate to the group. These are starting roles, not extra mechanical bonuses.',tested='Table test: starter mode was played with two players in about four hours. The advanced version is provided for later play, with an active Time Offender.',print='Print one Investigator Sheet per player. Keep the Rewind lookup and reference at the table. The GM can print the evidence deck and use the case tables in the scenario.',sourcelabel='Source and full documentation',lookup='Rewind lookup — no calculation needed',lookupdesc='Read the target Time Unit (distance from TU00) and the face you rolled. Ignore results larger than the die you spent. The ranges use exact, unrounded Rewind Percentages.',distance='Distance',critical='Critical failure',failure='Partial failure',success='Partial success',criticalsuccess='Critical success',notpossible='—',branch='Branch',event='Event / conflict',merge='Merge at Now',yes='Yes',no='No',chart='Causal dependencies (Fact IDs)',chartnote='The diagram shows dependencies between Facts. The full Conditions and Evidence are listed in the hidden causal table.',timeline='Chronology at a glance',branchledger='Branch ledger',ledgernote='A compact print view of the source GitGraph. The Main Timeline is in the chronology; this table shows events on branches and their merge status.',stats='Statistics',part='Part',gmsection='Game Master preparation',aidtitle='Printable play aids',sheet='Investigator sheet',pagename='Page',source='French is the authoritative design reference. The English edition follows the synchronized French sources.',guidance='Use the starter replay as a worked example, not a script: players choose their own actions. In advanced mode the GM may introduce the Time Offender pressure.',ref='Aids and references'),
'fr':dict(title='QUICKSTART',scenario='Protocole Fièvre de Verre',edition='ÉDITION PLAYTEST  •  FRANÇAIS',tag='Enquêtez dans le passé. Préservez le présent.',cover='Un livret autonome pour un MJ et 2 à 5 joueurs. Contient le scénario d’initiation original, sa variante avancée et les fiches imprimables.',license='Creative Commons CC0 1.0  •  Alexandre Cabrol-Perales',contents='Sommaire',start='Par où commencer ?',rules='01 / RÈGLES DE DÉMARRAGE',gm='02 / RÉSERVÉ AU MJ',aid='03 / AIDES DE JEU À IMPRIMER',stop='Joueurs : arrêtez-vous ici, sauf indication du MJ. Les pages suivantes révèlent le mystère et sa résolution.',first='Votre première partie',first_steps=['Lisez les règles de démarrage. Chaque personnage commence avec 10 Health, 0 de Charge mentale et un set de dés.','Le MJ lit la prémisse, la vérité cachée, la Main Timeline et la table des indices. Choisissez le mode initiation pour une première partie.','Attribuez les enquêteurs, dessinez TU20 → TU00 et préparez quelques cartes. Lancez la partie avec le briefing des joueurs.'],roles='Rôles prêts à jouer',who='Le scénario propose quatre rôles : Alice (médical), Bob (logistique), Charlie (technique), Dana (social). Donnez une fiche à chaque joueur et choisissez des rôles adaptés au groupe. Ce sont des rôles de départ, sans bonus mécanique supplémentaire.',tested='Test à la table : le mode initiation a été joué à deux joueurs en environ quatre heures. Le mode avancé permet ensuite de jouer avec un Time Offender actif.',print='Imprimez une fiche Investigator par joueur. Gardez l’abaque et le mémo à la table. Le MJ peut imprimer le paquet d’indices et utiliser les tables du scénario.',sourcelabel='Sources et documentation complète',lookup='Abaque Rewind — sans calcul',lookupdesc='Repérez la Time Unit cible (distance depuis TU00), puis le résultat du dé lancé. Ignorez les valeurs supérieures au dé dépensé. Les plages utilisent le Rewind Percentage exact, sans arrondi.',distance='Distance',critical='Échec critique',failure='Échec partiel',success='Réussite partielle',criticalsuccess='Réussite critique',notpossible='—',branch='Branch',event='Événement / conflit',merge='Merge au Now',yes='Oui',no='Non',chart='Dépendances causales (ID des Facts)',chartnote='Le schéma représente les dépendances entre Facts. Les Conditions et Evidence détaillées figurent dans la Causal Table cachée.',timeline='Chronologie en un coup d’œil',branchledger='Registre des branches',ledgernote='Version imprimable du GitGraph source. La Main Timeline figure dans la chronologie ; ce tableau présente les événements des branches et leur statut de Merge.',stats='Statistiques',part='Partie',gmsection='Préparation du maître de jeu',aidtitle='Aides de jeu à imprimer',sheet='Fiche Investigator',pagename='Page',source='Version française de référence pour la conception. La traduction anglaise est maintenue en parallèle.',guidance='Utilisez le replay d’initiation comme exemple, pas comme un scénario linéaire imposé : les joueurs décident de leurs actions. Dans le mode avancé, le MJ peut introduire la pression du Time Offender.',ref='Aides et références')}

class BookDoc(BaseDocTemplate):
    def __init__(self,path,lang):
        self.lang=lang; self.s=STR[lang]; self.section=''; self.bookmarks=set(); self.headingidx=0
        super().__init__(str(path),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=18*mm,bottomMargin=18*mm,
          title=f'Causality — {self.s["title"]} — {self.s["scenario"]}',author='Alexandre Cabrol-Perales',subject='Quickstart / playtest')
        self.addPageTemplates([PageTemplate(id='cover',frames=Frame(M,18*mm,FW,H-36*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0),onPage=self.cover,autoNextPageTemplate='normal'),PageTemplate(id='normal',frames=Frame(M,18*mm,FW,H-36*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0),onPage=self.header)])
    def beforeDocument(self):
        self.section=''; self.bookmarks=set(); self.headingidx=0
    def cover(self,c,d):
        c.saveState(); c.setFillColor(NAVY); c.rect(0,0,W,H,fill=1,stroke=0)
        c.setStrokeColor(colors.HexColor('#28506a')); c.setLineWidth(.9)
        for k in range(7):
            x=M+k*(FW/6); y=21*mm+((k%3)*7*mm); c.line(x,y,x,64*mm); c.circle(x,y,2.1*mm,fill=0,stroke=1)
        c.setStrokeColor(CYAN); c.setLineWidth(2); c.line(M,64*mm,W-M,64*mm)
        for k in range(7): c.circle(M+k*(FW/6),64*mm,1.65*mm,stroke=1,fill=0)
        c.setFillColor(CYAN); c.setFont('Mono',9); c.drawString(M,70*mm,'TU20'); c.drawRightString(W-M,70*mm,'TU00 / NOW'); c.restoreState()
    def header(self,c,d):
        c.saveState(); c.setStrokeColor(LINE); c.setLineWidth(.65); c.line(M,H-13*mm,W-M,H-13*mm)
        c.setFillColor(TEAL); c.setFont('BodyBold',8); c.drawString(M,H-10.5*mm,'CAUSALITY  /  QUICKSTART')
        c.setFont('Body',8); c.setFillColor(GRAY); c.drawRightString(W-M,H-10.5*mm,self.section[:52] or self.s['edition'])
        c.line(M,13*mm,W-M,13*mm); c.setFont('Body',8); c.drawString(M,9*mm,'CC0 1.0  |  '+('Playtest edition' if self.lang=='en' else 'Édition playtest')); c.drawRightString(W-M,9*mm,f'{self.s["pagename"]} {d.page}'); c.restoreState()
    def afterFlowable(self,f):
        if getattr(f,'toc_level',None) is not None:
            key=f.bookmark; title=f.getPlainText(); level=f.toc_level
            if key not in self.bookmarks:
                self.canv.bookmarkPage(key); self.bookmarks.add(key)
                self.canv.addOutlineEntry(title,key,level=level,closed=False)
                if level==0: self.section=title
                self.notify('TOCEntry',(level,title,self.page,key))


def P(t,k='body'): return Paragraph(t,ST[k])
def heading(text,level,key=None,toc=True):
    p=P(escape(text),'h'+str(min(level,3))); key=key or re.sub(r'[^a-zA-Z0-9_-]+','-',text.lower()).strip('-')
    # Named destinations preserve both exact anchor targets and the document outline.
    if key: p=Paragraph(f'<a name="{escape(key)}"/>'+escape(text),ST['h'+str(min(level,3))]);
    if toc and level<=2: p.toc_level=level-1; p.bookmark=key
    return p

def markup(e,base,lang):
    def t(s): return escape(s or '')
    def walk(n):
        tag=n.tag if isinstance(n.tag,str) else ''
        inner=t(n.text)+''.join(walk(x)+t(x.tail) for x in n)
        if tag in ('strong','b'): return '<b>'+inner+'</b>'
        if tag in ('em','i'): return '<i>'+inner+'</i>'
        if tag=='code': return '<font name="Mono" color="#156b73">'+inner+'</font>'
        if tag=='br': return '<br/>'
        if tag=='a':
            if n.get('id') or n.get('name'): return '<a name="'+escape(n.get('id') or n.get('name'))+'"/>'+inner
            href=n.get('href','')
            if 'glass-fever-protocol-gm-prep.md' in href or 'protocole-fievre-de-verre-preparation-mj.md' in href: href='#scenario'
            elif href and not href.startswith(('http://','https://','#','mailto:')):
                full=(base.parent/href.split('#')[0]).resolve(); rel=full.relative_to(ROOT).as_posix() if full.is_relative_to(ROOT) else ''
                href='https://github.com/acabrol/causality/blob/main/'+rel+('#'+href.split('#',1)[1] if '#' in href else '')
            return f'<a href="{escape(href)}" color="#156b73">{inner}</a>' if href else inner
        return inner
    return walk(e).replace('\n',' ')

def table(rows,header=True,width=FW,cell_size='cell',sheet=False):
    n=len(rows[0]); n=max(1,n); data=[]
    for i,r in enumerate(rows):
        data.append([P((v or ' ') if isinstance(v,str) else escape(str(v)),'th' if i==0 and header else cell_size) for v in r])
    # Estimate widths using header and average body text, capped so long prose can wrap.
    weights=[]
    for j in range(n):
        lens=[len(re.sub('<[^>]+>','',str(r[j]))) for r in rows if j<len(r)]
        avg=sum(lens[1:])/max(1,len(lens)-1); w=max(9,min(48,(min(30,lens[0])/2+avg)**.76*2.7)); weights.append(w)
    if n==2 and max(weights)/min(weights)>1.5: weights=[max(w,12) for w in weights]
    widths=[width*w/sum(weights) for w in weights]
    tab=LongTable(data,colWidths=widths,repeatRows=1 if header else 0,hAlign='LEFT',splitByRow=1,spaceAfter=8)
    ts=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4.5 if not sheet else 3),('BOTTOMPADDING',(0,0),(-1,-1),4.5 if not sheet else 3),('LINEBELOW',(0,0),(-1,0),.5,TEAL),('LINEBELOW',(0,1),(-1,-1),.3,LINE)]
    if header: ts += [('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE])]
    else: ts += [('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,PALE])]
    tab.setStyle(TableStyle(ts)); return tab

def table_blocks(e,base,lang,sheet=False):
    rows=[[markup(cell,base,lang) for cell in row.xpath('./th|./td')] for row in e.xpath('.//tr')]
    rows=[r for r in rows if r]
    if not rows:return []
    n=len(rows[0]); s=STR[lang]
    if n<=8: return [table(rows,sheet=sheet)]
    # Transpose wide statistical tables to bands. The first identifier column is repeated.
    cap=5 if n>12 else 4; groups=[list(range(i,min(i+cap,n))) for i in range(1,n,cap)]; out=[]
    for k,idx in enumerate(groups,1):
        out.append(P(f'{s["stats"]} · {s["part"]} {k}/{len(groups)}','label'))
        subset=[[r[0]]+[r[j] if j<len(r) else '' for j in idx] for r in rows]
        out.append(table(subset,sheet=sheet))
    return out

def box(content,kind='quote'):
    # Wrap example or rule in a pale panel. A flowing list allows page splitting for long blocks.
    out=[]
    for para in content: out.append(P(para,kind))
    return out

def raw_code(s):
    # Keep source calculations and diagrams with line breaks; allow wrapping on small pages.
    return P('<br/>'.join(escape(l).replace(' ','&nbsp;') for l in s.rstrip().splitlines()),'code')

def mermaid(code,lang,temp):
    d=STR[lang]
    if 'gitGraph' in code:
        branches=OrderedDict(); current='main'; merged={}
        for line in code.splitlines():
            line=line.strip()
            if line.startswith('branch '):
                name=line.split()[1]; branches.setdefault(name,[])
            elif line.startswith('checkout '): current=line.split()[1]
            elif line.startswith('commit ') and current!='main':
                m=re.search(r'id:\s*"([^"]+)"',line); tag=re.search(r'tag:\s*"([^"]+)"',line)
                if m: branches.setdefault(current,[]).append(m.group(1)+(f' [{tag.group(1)}]' if tag else ''))
            elif line.startswith('merge '):
                br=line.split()[1]; m=re.search(r'id:\s*"([^"]+)"',line); merged[br]=m.group(1) if m else d['yes']
        rows=[[d['branch'],d['event'],d['merge']]]+[[escape(k.replace('_',' / ')),escape(' ; '.join(v)),escape(merged.get(k,d['no']))] for k,v in branches.items()]
        return [P(escape(d['ledgernote']),'small'),table(rows)]
    if 'flowchart' in code:
        labels=OrderedDict(); edges=[]
        for line in code.splitlines():
            if '-->' not in line: continue
            for m in re.finditer(r'([A-Z]+\d*|NOW)\["([^"]+)"\]',line): labels[m.group(1)]=m.group(2).replace('<br/>','\n')
            nx=re.sub(r'\["[^"]*"\](?:::\w+)?','',line).strip().split('-->')
            nx=[re.match(r'\s*([A-Z]+\d*|NOW)\b',x) for x in nx]
            edges += [(x.group(1),y.group(1)) for x,y in zip(nx,nx[1:]) if x and y]
        if any(k.startswith('TU') for k in labels):
            # Three columns with all 21 source labels in chronological order, no microscopic linear graph.
            items=[(k,labels[k]) for k in labels]
            rows=[['TU / '+('event' if lang=='en' else 'événement')]*3]
            for i in range(0,len(items),3):
                rows.append([escape(v.replace('\n',' · ')) for k,v in items[i:i+3]]+['']*max(0,3-len(items[i:i+3])))
            return [table(rows)]
        # Reduce the C→F→E network to the dependency graph between Facts, and keep the source details in its tables.
        fact_edges=[]
        for f,c in edges:
            if not f.startswith('F') or not c.startswith('C'):continue
            for x,y in edges:
                if x==c and y.startswith('F'):fact_edges.append((f,y))
        try:
            import fitz
            q=lambda x:'"'+x.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
            nodes=[k for k in labels if re.match(r'^F\d+$',k)]
            dot=['digraph G { graph [rankdir=TB, bgcolor="white",nodesep=.35,ranksep=.28]; node [shape=box,style="rounded,filled",fillcolor="#eef5f5",color="#156b73",fontname="DejaVu Sans",fontsize=11]; edge [color="#577080"];']
            dot += [f'{k} [label={q(labels[k])}];' for k in nodes]
            dot += [f'{a} -> {b};' for a,b in fact_edges];dot+=['}']
            pdf=subprocess.run(['dot','-Tpdf'],input='\n'.join(dot).encode(),stdout=subprocess.PIPE,check=True).stdout
            fdoc=fitz.open(stream=pdf,filetype='pdf');pix=fdoc[0].get_pixmap(matrix=fitz.Matrix(2.6,2.6),alpha=False); im=io.BytesIO(pix.tobytes('png')); scale=min(FW/pix.width,(H-75*mm)/pix.height); img=Image(im,width=pix.width*scale,height=pix.height*scale); return [P(escape(d['chartnote']),'small'),img,Spacer(1,8)]
        except Exception:
            return [P(escape(d['chartnote']),'small'),table([[d['chart'],d['event']]]+[[a,b] for a,b in fact_edges])]
    return [raw_code(code)]

def parse_doc(path,lang,temp,skip_h1=False,sheet=False):
    text=path.read_text(encoding='utf-8'); doc=lh.fragment_fromstring(subprocess.run(['pandoc','-f','gfm+raw_html','-t','html5','--wrap=none'],input=text.encode(),stdout=subprocess.PIPE,check=True).stdout.decode(),create_parent=True)
    out=[]; in_sheet=sheet
    for e in doc:
        tag=e.tag
        if tag in ('h1','h2','h3','h4'):
            if tag=='h1' and skip_h1:continue
            title=' '.join(e.text_content().split()); lvl=int(tag[1]); key=e.get('id')
            # Separate spoiler section and appendices using explicit top-level bookmarks.
            # Fold raw Mermaid headings into printable summaries, preserving IDs.
            if 'Mermaid' in title:
                title=STR[lang]['timeline'] if 'Main Timeline' in title else STR[lang]['chart']
            if 'GitGraph' in title: title=STR[lang]['branchledger']
            if sheet:
                out.append(P(escape(title),'sheethead')); continue
            out.append(heading(title, lvl, key, toc=True)); continue
        if tag=='p': out.append(P(markup(e,path,lang),'sheetbody' if sheet else 'body'));continue
        if tag in ('ol','ul'):
            for j,li in enumerate(e.xpath('./li'),1):
                prefix=f'{j}. ' if tag=='ol' else '• '
                out.append(P(prefix+markup(li,path,lang),'bullet'))
            out.append(Spacer(1,4));continue
        if tag=='table': out.extend(table_blocks(e,path,lang,sheet));continue
        if tag=='blockquote': out.extend(box([markup(x,path,lang) for x in e.xpath('./p')]));continue
        if tag=='hr':
            if not sheet:out.append(HRFlowable(width='100%',thickness=.4,color=LINE,spaceBefore=2,spaceAfter=4))
            continue
        if tag=='pre':
            code=e.text_content(); classes=' '.join([e.get('class','')]+[x.get('class','') for x in e.xpath('./code')]);
            if 'mermaid' in classes or code.strip().startswith(('flowchart','gitGraph','%%{init')): out.extend(mermaid(code,lang,temp))
            else: out.extend([raw_code(code),Spacer(1,6)])
            continue
        if tag=='div' and e.xpath('.//pre'):
            for pre in e.xpath('.//pre'):out.extend([raw_code(pre.text_content()),Spacer(1,6)])
            continue
        if e.text_content().strip():out.append(P(markup(e,path,lang)))
    return out

def rewind_lookup(lang):
    s=STR[lang]; rows=[[s['distance'],s['critical'],s['failure'],s['success'],s['criticalsuccess']]]
    for distance in range(1,21):
        buckets=[[],[],[],[]]
        for r in range(1,21):
            cat=3 if 100*r>=80*distance else 2 if 100*r>=50*distance else 1 if 100*r>20*distance else 0
            buckets[cat].append(r)
        rng=lambda a:s['notpossible'] if not a else str(a[0]) if len(a)==1 else f'{a[0]}–{a[-1]}'
        rows.append([f'TU{distance:02d}']+[rng(x) for x in buckets])
    return [heading(s['lookup'],2,'rewind-lookup'),P(escape(s['lookupdesc'])),table(rows)]

def scenario_block(path, start, end):
    src=path.read_text(encoding='utf-8'); a=re.search(r'^## '+start+r'\s*$',src,re.M); b=re.search(r'^## '+end+r'\s*$',src,re.M)
    return src[a.end():b.start()].strip() if a and b else ''

def printable_handouts(path,lang):
    eng=lang=='en'; title='Player briefing — handout' if eng else 'Briefing des joueurs — à remettre'; evidence='Evidence cards — GM use only' if eng else 'Cartes d’indices — réservées au MJ'
    brief=scenario_block(path,r'Initial Player Briefing' if eng else r'Briefing initial des joueurs',r'Clue Table' if eng else r'Table des indices')
    deck=scenario_block(path,r'Evidence Deck',r'Merge Requirements' if eng else r'Conditions de Merge')
    out=[PageBreak(),heading(title,2,'player-handout'),P('The GM can read or print this page for the players.' if eng else 'Le MJ peut lire ou remettre cette page aux joueurs.')]
    for line in brief.splitlines():
        if line.startswith('- '): out.append(P('• '+escape(line[2:].replace('`','')),'bullet'))
    out.append(PageBreak());out.append(heading(evidence,2,'printable-evidence'))
    out.append(P('Cut out or reveal individual cards only when discovered. Do not give the complete deck to players.' if eng else 'Découpez ou remettez les cartes individuellement lorsque les indices sont découverts. Ne donnez pas le jeu complet aux joueurs.','small'))
    cards=[]
    for l in deck.splitlines():
        m=re.match(r'- \[([^\]]+)\]\([^)]*\)\s*(.*)',l)
        if m:cards.append((m.group(1),m.group(2).replace('`','')))
    for start in range(0,len(cards),8):
        if start:out.append(PageBreak())
        pagecards=cards[start:start+8]; data=[]
        for k in range(0,len(pagecards),2):
            row=[]
            for id,body in pagecards[k:k+2]:
                row.append([P(escape(id),'label'),P(escape(body),'card')])
            if len(row)<2:row.append(P(' '))
            data.append(row)
        t=Table(data,colWidths=[FW/2]*2,rowHeights=[40*mm]*len(data),hAlign='LEFT');t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),8),('GRID',(0,0),(-1,-1),.6,LINE),('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,PALE])]))
        out.append(t)
    return out

def sheet_sections(path,lang):
    src=path.read_text(encoding='utf-8'); dom=lh.fragment_fromstring(subprocess.run(['pandoc','-f','gfm+raw_html','-t','html5','--wrap=none'],input=src.encode(),stdout=subprocess.PIPE,check=True).stdout.decode(),create_parent=True)
    sections=OrderedDict(); key='intro'
    for e in dom:
        if e.tag=='h1':continue
        if e.tag=='h2':key=e.get('id');sections[key]=[e];continue
        if e.tag!='hr':sections.setdefault(key,[]).append(e)
    return sections

def sheet_flow(els,path,lang):
    out=[]
    for e in els:
        if e.tag=='h2':out.append(P(escape(e.text_content()),'sheethead'))
        elif e.tag=='p':out.append(P(markup(e,path,lang),'sheetbody'))
        elif e.tag=='pre':out.extend([raw_code(e.text_content()),Spacer(1,5)])
        elif e.tag=='table':out.extend(table_blocks(e,path,lang,True))
    return out

def investigator_booklets(path,lang):
    s=STR[lang]; en=lang=='en';sects=sheet_sections(path,lang); quick='quick-reference' if en else 'reference-rapide'; notes='notes'; branch='branched-timelines';
    # The reference belongs at the table, while the two-page personal sheet leaves room to write.
    out=[PageBreak(),heading('Table reference' if en else 'Mémo de table',2,'table-reference')]+sheet_flow(sects[quick],path,lang)
    out.append(PageBreak());out.append(heading(s['sheet'],2,'investigator-sheet'))
    for key,els in sects.items():
        if key in (quick,notes,branch):continue
        out.extend(sheet_flow(els,path,lang))
    out.append(P('Use the separate table reference for dice outcomes and difficulty thresholds.' if en else 'Utilisez le mémo de table séparé pour les résultats des dés et les seuils de difficulté.','sheetbody'))
    out.extend([PageBreak(),P(escape(s['sheet']+' / '+('continued' if en else 'suite')),'h2')])
    out.append(P(escape(('Name' if en else 'Nom')+': __________________________________________'),'sheetbody'))
    for key,heights,cols in [(branch,35,[.05,.08,.09,.09,.24,.18,.15,.12]),(notes,22,[.13,.87])]:
        for e in sects[key]:
            if e.tag=='h2':out.append(P(escape(e.text_content()),'sheethead'))
            elif e.tag=='p':out.append(P(markup(e,path,lang),'sheetbody'))
            elif e.tag=='table':
                rows=[[markup(cell,path,lang) for cell in row.xpath('./th|./td')] for row in e.xpath('.//tr')];rows=[r for r in rows if r]
                dat=[[P(v or ' ','th' if i==0 else 'cell') for v in r] for i,r in enumerate(rows)]
                tab=Table(dat,colWidths=[FW*c/sum(cols) for c in cols],rowHeights=[29]+[heights]*(len(dat)-1),hAlign='LEFT');tab.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),4),('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,1),(-1,-1),.3,LINE),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE])]))
                out.extend([tab,Spacer(1,5)])
    return out

def make(lang,outdir):
    s=STR[lang]
    if lang=='en': quick=ROOT/'docs/quickstart.md'; scenario=ROOT/'docs/scenarios/glass-fever-protocol-gm-prep.md'; sheet=ROOT/'docs/investigator-sheet.md'
    else:quick=ROOT/'i18n/fr/quickstart.md';scenario=ROOT/'i18n/fr/scenarios/protocole-fievre-de-verre-preparation-mj.md';sheet=ROOT/'i18n/fr/fiche-investigator.md'
    # Use a single standalone PDF per language; the existing Markdown files remain the sources.
    f=outdir/f'Causality-Quickstart-{lang.upper()}.pdf'; doc=BookDoc(f,lang)
    try: revision=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','--short','HEAD'],text=True).strip()
    except (OSError,subprocess.CalledProcessError): revision='Markdown sources'
    story=[Spacer(1,29*mm),P('CAUSALITY','cover_title'),P(s['title'],'cover_sub'),P(escape(s['scenario']),'cover_sub'),Spacer(1,6*mm),P(escape(s['tag']),'cover_body'),P(escape(s['cover']),'cover_body'),Spacer(1,66*mm),P(escape(s['edition']),'cover_body'),P(escape(s['license']),'cover_body'),P(('Source revision: ' if lang=='en' else 'Révision source : ')+escape(revision),'cover_meta'),PageBreak()]
    story.append(P(escape(s['contents']),'h1')); toc=TableOfContents();toc.levelStyles=[ST['toc0'],ST['toc1']];toc.dotsMinLevel=0;story.extend([toc,PageBreak()])
    story.extend([heading(s['start'],1,'start'),P(escape(s['first']),'h2')])
    for j,t in enumerate(s['first_steps'],1):story.append(P(f'{j}. '+escape(t),'bullet'))
    story.extend([P(escape(s['roles']),'h2'),P(escape(s['who'])),P(escape(s['tested'])),P(escape(s['print'])),P(escape(s['source'])),P(f'<a href="https://github.com/acabrol/causality" color="#156b73">{escape(s["sourcelabel"])}: github.com/acabrol/causality</a>','small'),PageBreak()])
    with tempfile.TemporaryDirectory() as tmp:
        story.extend([P(s['rules'],'label'),heading('Quickstart',1,'quickstart')]);story.extend(parse_doc(quick,lang,tmp,skip_h1=True));story.append(PageBreak())
        story.extend([P(s['gm'],'label'),heading(s['scenario'],1,'scenario'),P('<b>'+escape(s['stop'])+'</b>','body'),P(escape(s['guidance']),'body'),HRFlowable(width='100%',thickness=1,color=AMBER,spaceBefore=5,spaceAfter=8)])
        story.extend(parse_doc(scenario,lang,tmp,skip_h1=True));story.append(PageBreak())
        story.extend([P(s['aid'],'label'),heading(s['aidtitle'],1,'play-aids')]);story.extend(rewind_lookup(lang));story.extend(investigator_booklets(sheet,lang));story.extend(printable_handouts(scenario,lang))
        doc.multiBuild(story,maxPasses=5)
    print(f)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,default=ROOT/'downloads');p.add_argument('--language',choices=['en','fr','both'],default='both');args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for lg in (('fr','en') if args.language=='both' else (args.language,)):make(lg,args.out)
