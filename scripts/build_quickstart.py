#!/usr/bin/env python3
"""Build the two standalone Causality playtest PDFs from the repository Markdown.

Requirements: Python 3, reportlab, lxml, pandoc. All diagrams are drawn
as vector graphics directly from their Markdown source. DejaVu Sans fonts (set CAUSALITY_FONT_DIR if needed).
Run from anywhere: python scripts/build_quickstart.py
"""
from pathlib import Path
import argparse, hashlib, html, io, math, os, re, subprocess, tempfile
from collections import OrderedDict
from xml.sax.saxutils import escape
from lxml import html as lh
from reportlab import rl_config
rl_config.useA85 = 0  # Embed JPEG assets directly; no ASCII85 size overhead.
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    PageBreak, LongTable, Table, TableStyle, KeepTogether, HRFlowable, Flowable, Image, NextPageTemplate)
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

# Two approved editorial palettes. Functional diagram colors remain independent.
SCIENCE=dict(dark=NAVY,accent=TEAL,pale=PALE,line=LINE,muted=GRAY,ink=INK)
CONTAMINATION=dict(dark=colors.HexColor('#5D111C'),accent=colors.HexColor('#A51D2D'),pale=colors.HexColor('#FFF7F5'),line=colors.HexColor('#E7BDBA'),muted=colors.HexColor('#81534E'),ink=colors.HexColor('#302327'))
BASE_ST=ST.copy()
RED_ST={}
for name,base in BASE_ST.items():
    col=base.textColor
    if name in ('h1','h3','diagramTitle','toc0'):col=CONTAMINATION['dark']
    elif name in ('h2','label','sheethead'):col=CONTAMINATION['accent']
    elif name in ('body','small','bullet','cell','quote','card','sheetbody','toc1'):col=CONTAMINATION['ink']
    elif name=='center':col=CONTAMINATION['muted']
    RED_ST[name]=ParagraphStyle('contamination-'+name,parent=base,textColor=col)
BASE_ST['gmnotice']=ParagraphStyle('gmnotice',parent=BASE_ST['body'],fontName='BodyBold',textColor=CONTAMINATION['dark'],backColor=CONTAMINATION['pale'],borderColor=CONTAMINATION['accent'],borderWidth=1,borderPadding=8,spaceAfter=12,leading=15.8)
RED_ST['gmnotice']=BASE_ST['gmnotice']
ACTIVE_THEME=SCIENCE
ART_DIR=ROOT/'assets/visual'
def set_theme(name):
    global ST,ACTIVE_THEME
    ST=RED_ST.copy() if name=='contamination' else BASE_ST.copy()
    ACTIVE_THEME=CONTAMINATION if name=='contamination' else SCIENCE


STR={
'en':dict(title='QUICKSTART',scenario='Glass Fever Protocol',edition='PLAYTEST EDITION  •  ENGLISH',tag='Investigate the past. Preserve the present.',cover='A complete introductory booklet for a Game Master and 2–5 players. Includes the original starter adventure, the advanced variant and printable sheets.',license='Creative Commons CC0 1.0  •  Alexandre Cabrol-Perales',contents='Contents',start='Start here',rules='01 / QUICKSTART RULES',gm='02 / GAME MASTER ONLY',aid='03 / PRINTABLE PLAY AIDS',stop='Players: stop here unless your GM asks you to continue. The following pages reveal the mystery and its solution.',first='Your first session',first_steps=['Read the Quickstart rules. Everyone starts with 10 Health, 0 Mental Load and one set of dice.','The GM reads the scenario premise, the hidden truth, the Main Timeline and the clue table. Choose starter mode for a first game.','Assign investigators, draw TU20 → TU00 and gather a few index cards. Use the player briefing to start.'],roles='Ready-to-play roles',who='The scenario supplies four investigator roles: Alice (medical), Bob (logistics), Charlie (technical), Dana (social). Give each player a sheet and choose roles appropriate to the group. These are starting roles, not automatic mechanical bonuses; record any scenario-specific modifier only if the GM has agreed it.',tested='Table test: starter mode was played with two players in about four hours. The advanced version is provided for later play, with an active Time Offender.',print='Print one Investigator Sheet per player. Keep the Rewind lookup and reference at the table. The GM can print the evidence deck and use the case tables in the scenario.',sourcelabel='Source and full documentation',lookup='Rewind lookup — no calculation needed',lookupdesc='Read the target Time Unit (distance from TU00) and the face you rolled. Ignore results larger than the die you spent. The ranges use exact, unrounded Rewind Percentages.',distance='Distance',critical='Critical failure',failure='Partial failure',success='Partial success',criticalsuccess='Critical success',notpossible='—',branch='Branch',event='Event / conflict',merge='Merge at Now',yes='Yes',no='No',chart='Causal dependencies (Fact IDs)',chartnote='The diagram shows dependencies between Facts. The full Conditions and Evidence are listed in the hidden causal table.',timeline='Chronology at a glance',branchledger='Branch ledger',ledgernote='A compact print view of the source GitGraph. The Main Timeline is in the chronology; this table shows events on branches and their merge status.',stats='Statistics',part='Part',gmsection='Game Master preparation',aidtitle='Printable play aids',sheet='Investigator sheet',pagename='Page',source='French is the authoritative design reference. The English edition follows the synchronized French sources.',guidance='Use the starter replay as a worked example, not a script: players choose their own actions. In advanced mode the GM may introduce the Time Offender pressure.',ref='Aids and references'),
'fr':dict(title='QUICKSTART',scenario='Protocole Fièvre de Verre',edition='ÉDITION PLAYTEST  •  FRANÇAIS',tag='Enquêtez dans le passé. Préservez le présent.',cover='Un livret autonome pour un MJ et 2 à 5 joueurs. Contient le scénario d’initiation original, sa variante avancée et les fiches imprimables.',license='Creative Commons CC0 1.0  •  Alexandre Cabrol-Perales',contents='Sommaire',start='Par où commencer ?',rules='01 / RÈGLES DE DÉMARRAGE',gm='02 / RÉSERVÉ AU MJ',aid='03 / AIDES DE JEU À IMPRIMER',stop='Joueurs : arrêtez-vous ici, sauf indication du MJ. Les pages suivantes révèlent le mystère et sa résolution.',first='Votre première partie',first_steps=['Lisez les règles de démarrage. Chaque personnage commence avec 10 Health, 0 de Charge mentale et un set de dés.','Le MJ lit la prémisse, la vérité cachée, la Main Timeline et la table des indices. Choisissez le mode initiation pour une première partie.','Attribuez les enquêteurs, dessinez TU20 → TU00 et préparez quelques cartes. Lancez la partie avec le briefing des joueurs.'],roles='Rôles prêts à jouer',who='Le scénario propose quatre rôles : Alice (médical), Bob (logistique), Charlie (technique), Dana (social). Donnez une fiche à chaque joueur et choisissez des rôles adaptés au groupe. Ce sont des rôles de départ, sans bonus mécanique automatique ; notez un modificateur de scénario uniquement si le MJ l’a validé.',tested='Test à la table : le mode initiation a été joué à deux joueurs en environ quatre heures. Le mode avancé permet ensuite de jouer avec un Time Offender actif.',print='Imprimez une fiche Investigator par joueur. Gardez l’abaque et le mémo à la table. Le MJ peut imprimer le paquet d’indices et utiliser les tables du scénario.',sourcelabel='Sources et documentation complète',lookup='Abaque Rewind — sans calcul',lookupdesc='Repérez la Time Unit cible (distance depuis TU00), puis le résultat du dé lancé. Ignorez les valeurs supérieures au dé dépensé. Les plages utilisent le Rewind Percentage exact, sans arrondi.',distance='Distance',critical='Échec critique',failure='Échec partiel',success='Réussite partielle',criticalsuccess='Réussite critique',notpossible='—',branch='Branch',event='Événement / conflit',merge='Merge au Now',yes='Oui',no='Non',chart='Dépendances causales (ID des Facts)',chartnote='Le schéma représente les dépendances entre Facts. Les Conditions et Evidence détaillées figurent dans la Causal Table cachée.',timeline='Chronologie en un coup d’œil',branchledger='Registre des branches',ledgernote='Version imprimable du GitGraph source. La Main Timeline figure dans la chronologie ; ce tableau présente les événements des branches et leur statut de Merge.',stats='Statistiques',part='Partie',gmsection='Préparation du maître de jeu',aidtitle='Aides de jeu à imprimer',sheet='Fiche Investigator',pagename='Page',source='Version française de référence pour la conception. La traduction anglaise est maintenue en parallèle.',guidance='Utilisez le replay d’initiation comme exemple, pas comme un scénario linéaire imposé : les joueurs décident de leurs actions. Dans le mode avancé, le MJ peut introduire la pression du Time Offender.',ref='Aides et références')}

class BookDoc(BaseDocTemplate):
    def __init__(self,path,lang):
        self.lang=lang; self.s=STR[lang]; self.section=''; self.bookmarks=set(); self.headingidx=0
        super().__init__(str(path),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=18*mm,bottomMargin=18*mm,
          title=f'Causality — {self.s["title"]} — {self.s["scenario"]}',author='Alexandre Cabrol-Perales',subject='Quickstart / playtest',lang=lang)
        self.lang=lang
        def frame(): return Frame(M,18*mm,FW,H-36*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id='cover',frames=frame(),onPage=self.cover,autoNextPageTemplate='normal'),
            PageTemplate(id='normal',frames=frame(),onPage=self.header),
            PageTemplate(id='contamination_cover',frames=frame(),onPage=self.scenario_cover,autoNextPageTemplate='contamination'),
            PageTemplate(id='contamination',frames=frame(),onPage=self.red_header),
        ])
        self.revision=''
    def beforeDocument(self):
        self.section=''; self.bookmarks=set(); self.headingidx=0
    def _cover_art(self,c,scenario=False):
        """Use the approved composition without cropping, with a slim editorial footer."""
        c.saveState();bg=colors.HexColor('#2D0A0E' if scenario else '#081C2D');accent=colors.HexColor('#F1D2CF' if scenario else '#83D7E2');c.setFillColor(bg);c.rect(0,0,W,H,fill=1,stroke=0)
        path=ART_DIR/('causality-contamination-cover.jpg' if scenario else 'causality-cover.jpg')
        if not path.is_file():raise FileNotFoundError(f'Approved cover asset is missing: {path}')
        image=ImageReader(str(path));iw,ih=image.getSize();footer=24*mm;maxw=W-10*mm;maxh=H-footer-4*mm;scale=min(maxw/iw,maxh/ih);dw,dh=iw*scale,ih*scale;x=(W-dw)/2;y=footer+(maxh-dh)/2
        c.drawImage(image,x,y,width=dw,height=dh,mask='auto');c.setStrokeColor(accent);c.setLineWidth(.65);c.rect(x-.35,y-.35,dw+.7,dh+.7,stroke=1,fill=0)
        c.setFillColor(accent);c.setFont('BodyBold',16 if scenario else 18);title=self.s['scenario'] if scenario else 'QUICKSTART';c.drawString(10*mm,15.2*mm,title)
        c.setFont('BodyBold',8.5);right=('RÉSERVÉ AU MJ  •  SPOILERS' if self.lang=='fr' else 'GM ONLY  •  SPOILERS') if scenario else self.s['edition'];c.drawRightString(W-10*mm,15.7*mm,right)
        c.setFillColor(colors.white);c.setFont('Body',8.4)
        line=('Scénario original • Initiation et mode avancé' if self.lang=='fr' else 'Original adventure • Starter and advanced modes') if scenario else (('2 à 5 joueurs + MJ  •  '+self.s['scenario']) if self.lang=='fr' else ('2–5 players + GM  •  '+self.s['scenario']))
        c.drawString(10*mm,10.6*mm,line);c.setFont('Body',7.4);c.drawString(10*mm,5.5*mm,'CC0 1.0  •  Alexandre Cabrol-Perales');c.drawRightString(W-10*mm,5.5*mm,('Sources : ' if self.lang=='fr' else 'Sources: ')+self.revision);c.restoreState()
    def cover(self,c,d): self._cover_art(c,False)
    def scenario_cover(self,c,d): self._cover_art(c,True)
    def _header(self,c,d,contamination=False):
        pal=CONTAMINATION if contamination else SCIENCE;c.saveState();c.setStrokeColor(pal['line']);c.setLineWidth(.65);c.line(M,H-13*mm,W-M,H-13*mm)
        c.setFillColor(pal['accent']);c.setFont('BodyBold',8.5);c.drawString(M,H-10.5*mm,'CAUSALITY  /  '+('CONTAMINATION' if contamination else 'QUICKSTART'))
        c.setFont('Body',8);c.setFillColor(pal['muted']);c.drawRightString(W-M,H-10.5*mm,self.s['scenario'] if contamination else 'Quickstart')
        # Shared scientific measuring line, with a restrained organic branch motif in Contamination.
        c.setStrokeColor(pal['accent']);c.setLineWidth(.6)
        if contamination:
            y=H-13*mm;x=M+12*mm;path=c.beginPath();path.moveTo(x,y);path.curveTo(x+7,y+3,x+12,y-3,x+18,y);path.curveTo(x+24,y+3,x+28,y-1,x+34,y);c.drawPath(path);c.line(x+12,y,x+17,y+2.7);c.line(x+24,y,x+28,y-2.5)
        else:
            for i in range(13):
                x=M+i*3.2*mm;c.line(x,H-13*mm,x,H-13*mm+(2 if i%4==0 else .9))
        # A low-ink outer-margin motif reinforces each section without entering the text frame.
        c.saveState();rx=8*mm;top=H-24*mm;bottom=23*mm;c.setLineWidth(.55)
        if contamination:
            c.setStrokeColor(colors.HexColor('#E6C0BD'));path=c.beginPath();path.moveTo(rx,top);path.curveTo(rx-4,top-55,rx+7,top-105,rx,top-160);path.curveTo(rx-5,top-230,rx+5,top-300,rx,top-355);path.curveTo(rx-3,top-415,rx+5,top-495,rx,bottom);c.drawPath(path)
            for k,yy in enumerate([top-75,top-160,top-270,top-355,top-450]):
                delta=10 if k%2==0 else -6;branch=c.beginPath();branch.moveTo(rx,yy);branch.curveTo(rx+delta/2,yy-5,rx+delta,yy-15,rx+delta,yy-26);c.drawPath(branch)
        else:
            c.setStrokeColor(colors.HexColor('#CFE4E8'));c.line(rx,top,rx,bottom)
            for k in range(21):
                yy=top-k*(top-bottom)/20;c.line(rx,yy,rx+(7 if k%5==0 else 3.5),yy)
            c.setFillColor(colors.HexColor('#CFE4E8'));c.circle(rx,top,1.8,stroke=0,fill=1);c.rect(rx-1.6,bottom-1.6,3.2,3.2,stroke=0,fill=1)
        c.restoreState()
        c.setStrokeColor(pal['line']);c.line(M,13*mm,W-M,13*mm);c.setFont('Body',8);c.setFillColor(pal['muted']);c.drawString(M,9*mm,'CC0 1.0  |  '+('Playtest edition' if self.lang=='en' else 'Édition playtest'));c.drawRightString(W-M,9*mm,f'{self.s["pagename"]} {d.page}');c.restoreState()
    def header(self,c,d):self._header(c,d,False)
    def red_header(self,c,d):self._header(c,d,True)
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
    ts=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4.5 if not sheet else 3),('BOTTOMPADDING',(0,0),(-1,-1),4.5 if not sheet else 3),('LINEBELOW',(0,0),(-1,0),.5,ACTIVE_THEME['accent']),('LINEBELOW',(0,1),(-1,-1),.3,ACTIVE_THEME['line'])]
    if header: ts += [('BACKGROUND',(0,0),(-1,0),ACTIVE_THEME['dark']),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,ACTIVE_THEME['pale']])]
    else: ts += [('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,ACTIVE_THEME['pale']])]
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

# Print-native vector diagrams. Source Mermaid remains the single source of truth.
# The diagram layouts are deliberately paginated for A4 rather than shrinking
# the very wide original GitGraphs to unreadable sizes.
style('diagram',fontSize=9.1,leading=12,spaceAfter=0,spaceBefore=0)
style('diagramSmall',fontSize=8.1,leading=10.4,spaceAfter=0,spaceBefore=0)
style('diagramTitle',fontName='BodyBold',fontSize=10.5,leading=13,textColor=NAVY,spaceAfter=0)
for _key in ('diagram','diagramSmall','diagramTitle'):
    BASE_ST[_key]=ST[_key]; RED_ST[_key]=ST[_key]

DIAG={
 'en':dict(git='GitGraph',starter='Starter scenario — GitGraph',advanced='Complete scenario — GitGraph',timeline='Main Timeline — complete flow diagram',causal='Causal Table — complete dependency diagrams',legend='Read from top to bottom. Main is the left lane. Each colored lane begins at its branch point; a white circle marks a merge to Main, and a square identifies the Now. The numbered panels continue the same graph.',continuefrom='Continued from previous panel',continueon='Continues on next panel',open='Unmerged lanes at the Now',branchledger='Branch ledger — supplementary view',condition='Condition',fact='Fact',evidence='Evidence',incoming='Incoming dependencies',fromfact='From',causalintro='Every C, F and E node and every dependency arrow from the source Mermaid graph is shown. Incoming Fact references connect the panels.',chronointro='The full 21-node scenario chronology, from TU20 down to the Now. The chronological table gives the dates and GM notes.',quickold='Oldest',quicknow='Now',quickscale='20 atomic earlier states',gm='GM ONLY'),
 'fr':dict(git='GitGraph',starter='Scénario d’initiation — GitGraph',advanced='Scénario complet — GitGraph',timeline='Main Timeline — diagramme chronologique complet',causal='Causal Table — diagrammes de dépendances complets',legend='Lire de haut en bas. Main est la voie de gauche. Chaque voie colorée part de son point de branchement ; un cercle blanc marque un Merge vers Main, et un carré identifie le Now. Les panneaux numérotés prolongent le même graphe.',continuefrom='Suite du panneau précédent',continueon='Suite au panneau suivant',open='Branches non Merged au Now',branchledger='Registre des branches — vue complémentaire',condition='Condition',fact='Fact',evidence='Evidence',incoming='Dépendances entrantes',fromfact='Depuis',causalintro='Chaque nœud C, F et E et chaque flèche de dépendance du Mermaid source est représenté. Les références aux Facts entrants relient les panneaux.',chronointro='La chronologie complète des 21 états du scénario, de TU20 au Now. La table chronologique précise les dates et les notes MJ.',quickold='Plus ancien',quicknow='Now',quickscale='20 états antérieurs Atomic',gm='RÉSERVÉ AU MJ')}
LANE_COLORS={'main':NAVY,'Alice':colors.HexColor('#156b73'),'Bob':colors.HexColor('#b36b25'),'Charlie':colors.HexColor('#714ac2'),'Dana':colors.HexColor('#288454'),'Voss':colors.HexColor('#b43c43')}

def lane_color(name):return LANE_COLORS.get(name.split('_')[0],TEAL)
def lane_short(name):
    if name=='main':return 'M'
    m=re.match(r'(\w+)_TU(\d+)',name)
    return m.group(1)[0].upper()+m.group(2).zfill(2) if m else name[:4]

def arrow(c,x1,y1,x2,y2,color=GRAY,width=1.1,dash=False):
    c.saveState();c.setStrokeColor(color);c.setFillColor(color);c.setLineWidth(width)
    if dash:c.setDash(2.5,2)
    c.line(x1,y1,x2,y2);angle=math.atan2(y2-y1,x2-x1);a=4.5
    c.setDash();c.line(x2,y2,x2-a*math.cos(angle-.45),y2-a*math.sin(angle-.45));c.line(x2,y2,x2-a*math.cos(angle+.45),y2-a*math.sin(angle+.45));c.restoreState()

class QuickTimeline(Flowable):
    def __init__(self,lang): super().__init__();self.lang=lang;self.width=FW;self.height=54
    def draw(self):
        c=self.canv;s=DIAG[self.lang];c.setStrokeColor(TEAL);c.setFillColor(TEAL);c.setLineWidth(1.7)
        labs=['TU20','TU19','TU18','…','TU02','TU01','TU00'];xn=[18+i*(FW-36)/6 for i in range(7)];y=26
        for i,(x,l) in enumerate(zip(xn,labs)):
            if i<6:arrow(c,x+6,y,xn[i+1]-6,y,TEAL,1.3)
            if l=='…': c.setFillColor(GRAY);c.setFont('BodyBold',11);c.drawCentredString(x,y-3,l);continue
            c.setFillColor(TEAL if i==6 else colors.white);c.setStrokeColor(TEAL);c.setLineWidth(1.3)
            if i==6:c.rect(x-4,y-4,8,8,stroke=1,fill=1)
            else:c.circle(x,y,4.2,stroke=1,fill=1)
            c.setFillColor(NAVY);c.setFont('BodyBold',8);c.drawCentredString(x,y-14,l)
        c.setFont('Body',8.4);c.setFillColor(GRAY);c.drawString(0,47,s['quickold']);c.drawRightString(FW,47,s['quicknow']);c.drawCentredString(FW/2,47,s['quickscale'])

class ChronologyGraph(Flowable):
    def __init__(self,labels,edges,lang):
        super().__init__();self.labels=labels;self.edges=edges;self.lang=lang;self.width=FW;self.row_height=26;self.height=len(labels)*self.row_height+16
    def draw(self):
        c=self.canv;x=25;rows=list(self.labels.items());pos={k:self.height-13-i*self.row_height for i,(k,v) in enumerate(rows)}
        for a,b in self.edges:
            if a in pos and b in pos:arrow(c,x,pos[a]-4,x,pos[b]+5,TEAL,1.2)
        for i,(k,label) in enumerate(rows):
            yy=pos[k];c.setFillColor(PALE if i%2==0 else colors.white);c.roundRect(45,yy-9,FW-46,19,4,fill=1,stroke=0)
            c.setLineWidth(1.4);c.setStrokeColor(TEAL);c.setFillColor(TEAL if k=='NOW' else colors.white)
            if k=='NOW':c.rect(x-4.8,yy-4.8,9.6,9.6,fill=1,stroke=1)
            else:c.circle(x,yy,4.1,stroke=1,fill=1)
            ss=label.split('\n',1);c.setFillColor(NAVY);c.setFont('BodyBold',9.4);c.drawString(53,yy-3,ss[0]);
            if len(ss)>1:
                c.setFont('Body',9.1);c.setFillColor(INK);c.drawString(133,yy-3,ss[1].replace('\n',' '))

class CausalPanel(Flowable):
    def __init__(self,items,labels,edges,lang):
        super().__init__();self.items=items;self.labels=labels;self.edges=edges;self.lang=lang;self.width=FW;self.row_height=93;self.height=26+len(items)*self.row_height
    def draw(self):
        c=self.canv;d=DIAG[self.lang];gap=17;bw=(FW-2*gap)/3; xs=[0,bw+gap,2*(bw+gap)];col=[colors.HexColor('#e8f4ff'),colors.HexColor('#e0f3e5'),colors.HexColor('#f2eafb')];stroke=[colors.HexColor('#457ca8'),colors.HexColor('#2c8650'),colors.HexColor('#7958ab')]
        for i,t in enumerate([d['condition'],d['fact'],d['evidence']]):
            c.setFillColor(stroke[i]);c.setFont('BodyBold',10);c.drawCentredString(xs[i]+bw/2,self.height-11,t)
        for i,ident in enumerate(self.items):
            rowtop=self.height-24-i*self.row_height;y=rowtop-77;bh=52
            cn,fn,en='C'+ident,'F'+ident,'E'+ident
            incoming=[a for a,b in self.edges if b==cn and a.startswith('F')]
            # Cross-panel input references are explicit graph nodes, not omitted arrows.
            if incoming:
                c.setFillColor(GRAY);c.setFont('Body',7.1);c.drawString(xs[0],rowtop-3,d['fromfact'])
                bx=xs[0]+38
                for j,k in enumerate(incoming):
                    ww=32;c.setStrokeColor(stroke[1]);c.setFillColor(col[1]);c.roundRect(bx+j*40,rowtop-14,ww,13,3,fill=1,stroke=1);c.setFillColor(NAVY);c.setFont('BodyBold',8);c.drawCentredString(bx+j*40+ww/2,rowtop-10,k)
                    arrow(c,bx+j*40+ww/2,rowtop-14,xs[0]+bw/2,y+bh,stroke[1],1)
            for j,k in enumerate([cn,fn,en]):
                if k not in self.labels:raise ValueError('Missing source node '+k)
                color=col[j] if j!=0 or not incoming else colors.HexColor('#fff2d6');c.setFillColor(color);c.setStrokeColor(stroke[j]);c.setLineWidth(.9);c.roundRect(xs[j],y,bw,bh,5,fill=1,stroke=1)
                parts=self.labels[k].split('\n',1);text='<b>'+escape(parts[0])+'</b>'+(('<br/>'+escape(parts[1]).replace('\n','<br/>')) if len(parts)>1 else '')
                par=P(text,'diagram'); w,h=par.wrap(bw-13,bh-5)
                if h>bh-6:par=P(text,'diagramSmall');w,h=par.wrap(bw-13,bh-5)
                if h>bh-6:raise ValueError('Node is too tall: '+k)
                par.drawOn(c,xs[j]+6.5,y+(bh-h)/2)
            if (cn,fn) in self.edges:arrow(c,xs[0]+bw+1,y+bh/2,xs[1]-1,y+bh/2,TEAL,1.2)
            if (fn,en) in self.edges:arrow(c,xs[1]+bw+1,y+bh/2,xs[2]-1,y+bh/2,TEAL,1.2)

class TwoTimelines(Flowable):
    def __init__(self,labels,edges,lang):
        super().__init__();self.labels=labels;self.edges=edges;self.lang=lang;self.width=FW;self.height=218
        if set(labels)!={'H01','H02','H03'} or set(edges)!={('H01','H02'),('H02','H03')}:raise ValueError('Two-timeline diagram changed: update the renderer')
    def draw(self):
        c=self.canv;d=DIAG[self.lang];center=FW/2
        for key,y,hidden in [('H01',135,True),('H03',12,False)]:
            c.setFillColor(colors.HexColor('#edf0f3') if hidden else colors.HexColor('#e8f4f4'));c.setStrokeColor(GRAY if hidden else TEAL);c.roundRect(0,y,FW,80,7,stroke=1,fill=1)
            title,desc=self.labels[key].split('\n',1);c.setFillColor(NAVY);c.setFont('BodyBold',11.4);c.drawString(10,y+64,title);c.setFont('Body',9.0);c.drawString(10,y+49,desc)
            yy=y+25;xl=[23+i*(FW-46)/6 for i in range(7)];labs=['TU20','TU19','TU18','…','TU02','TU01','TU00']
            for i,(x,l) in enumerate(zip(xl,labs)):
                color=GRAY if hidden else TEAL
                if i<6:arrow(c,x+6,yy,xl[i+1]-6,yy,color,1)
                if l=='…':c.setFillColor(color);c.setFont('BodyBold',10);c.drawCentredString(x,yy-3,l);continue
                # Filled = already known / prepared; hollow = not yet revealed in this illustrative visible timeline.
                filled=hidden or i in (0,5,6);c.setStrokeColor(color);c.setFillColor(color if filled else colors.white);c.circle(x,yy,4.1,stroke=1,fill=1);c.setFillColor(NAVY);c.setFont('BodyBold',7.4);c.drawCentredString(x,yy-13,l)
        arrow(c,center,135,center,124,TEAL,1.3);arrow(c,center,99,center,93,TEAL,1.3)
        c.setFillColor(colors.white);c.setStrokeColor(TEAL);c.roundRect(center-155,101,310,25,5,fill=1,stroke=1);c.setFillColor(TEAL);c.setFont('BodyBold',10);c.drawCentredString(center,110,self.labels['H02'])
        c.setFont('Body',7.3);c.setFillColor(GRAY);c.drawRightString(FW,0,'Exemple : ○ non révélé   ● confirmé' if self.lang=='fr' else 'Illustration: ○ unrevealed   ● confirmed')

class BoardLayout(Flowable):
    def __init__(self,labels,edges,lang):
        super().__init__();self.labels=labels;self.edges=edges;self.lang=lang;self.width=FW;self.height=244
        if set(labels)!={'B01','B02','B03','B04'} or set(edges)!={('B01','B02'),('B02','B03'),('B03','B04')}:raise ValueError('Board diagram changed: update the renderer')
    def draw(self):
        c=self.canv;fr=self.lang=='fr';center=FW/2
        for key,y,col in [('B01',167,GRAY),('B03',42,TEAL)]:
            c.setFillColor(colors.HexColor('#edf0f3') if key=='B01' else colors.HexColor('#e8f4f4'));c.setStrokeColor(col);c.roundRect(0,y,FW,70,6,stroke=1,fill=1)
            title,desc=self.labels[key].split('\n',1);c.setFillColor(NAVY);c.setFont('BodyBold',11.4);c.drawString(10,y+54,title);c.setFont('Body',9.2);c.drawString(10,y+38,desc)
        # Shared horizontal timeline between the two areas; examples are explicitly illustrative.
        y=139;c.setStrokeColor(NAVY);c.setLineWidth(2);c.line(20,y,FW-20,y);xs=[20+i*(FW-40)/6 for i in range(7)];labs=['TU20','TU19','TU18','…','TU02','TU01','TU00']
        for x,l in zip(xs,labs):
            c.setFillColor(colors.white);c.setStrokeColor(NAVY);c.circle(x,y,3.8,stroke=1,fill=1);c.setFillColor(NAVY);c.setFont('BodyBold',7.4);c.drawCentredString(x,y-13,l)
        a,b=self.labels['B02'].split('\n',1);c.setFont('BodyBold',10);c.setFillColor(NAVY);c.drawCentredString(center,y+11,a+' · '+b)
        # GM contribution above, players' entries and Branch below, labeled as well as color-coded.
        c.setStrokeColor(NAVY);c.setLineWidth(1.3);c.line(xs[1],167,xs[1],y+3);c.setFillColor(NAVY);c.setFont('BodyBold',9);c.drawString(xs[1]-28,171,'MJ : fait révélé' if fr else 'GM: revealed fact')
        c.setStrokeColor(LANE_COLORS['Alice']);c.setLineWidth(1.4);c.line(xs[2],y-3,xs[2],92);c.line(xs[2],92,xs[3]-10,92);c.setFillColor(LANE_COLORS['Alice']);c.setFont('BodyBold',8.4);c.drawString(xs[2]-14,95,'J1 : indice' if fr else 'P1: clue')
        c.setStrokeColor(LANE_COLORS['Bob']);c.line(xs[4],y-3,xs[4],68);c.line(xs[4],68,xs[5],68);c.setFillColor(LANE_COLORS['Bob']);c.setFont('BodyBold',8.4);c.drawString(xs[4]-6,71,'J2 : Branch' if fr else 'P2: Branch')
        ttl,desc=self.labels['B04'].split('\n',1);c.setFont('BodyBold',9.5);c.setFillColor(NAVY);c.drawString(0,29,ttl+' · '+desc)
        names=['MJ' if fr else 'GM']+[('J' if fr else 'P')+str(i) for i in range(1,6)];cols=[NAVY,LANE_COLORS['Alice'],LANE_COLORS['Bob'],LANE_COLORS['Charlie'],LANE_COLORS['Dana'],LANE_COLORS['Voss']]
        for i,(l,col) in enumerate(zip(names,cols)):
            x=i*(FW/6)+3;c.setFillColor(col);c.roundRect(x,6,19,10,2,stroke=0,fill=1);c.setFillColor(NAVY);c.setFont('BodyBold',8);c.drawString(x+24,7,l)

class TurnFlow(Flowable):
    def __init__(self,labels,edges,lang):
        super().__init__();self.labels=labels;self.edges=edges;self.lang=lang;self.width=FW;self.height=373
        expected={('T01','T02'),('T02','T03'),('T02','T04'),('T02','T05'),('T03','T06'),('T04','T06'),('T05','T06'),('T06','T07'),('T07','T08'),('T08','T01')}
        if set(labels)!={f'T{i:02}' for i in range(1,9)} or set(edges)!=expected:raise ValueError('Turn diagram changed: update the renderer')
    def draw(self):
        c=self.canv;usable=FW-19;cx=usable/2;three=(usable-18)/3
        boxes={'T01':(cx-157,314,314,52),'T02':(cx-132,265,264,31),'T03':(0,177,three,66),'T04':(three+9,177,three,66),'T05':(2*(three+9),177,three,66),'T06':(cx-157,104,314,50),'T07':(cx-132,54,264,31),'T08':(cx-95,4,190,31)}
        # The three actions branch out and converge; the last arrow returns to the MJ.
        def top(k):x,y,w,h=boxes[k];return x+w/2,y+h
        def bottom(k):x,y,w,h=boxes[k];return x+w/2,y
        for a,b in self.edges:
            if a=='T08' and b=='T01':
                x,y,w,h=boxes[a];xt,yt,wt,ht=boxes[b];c.saveState();c.setStrokeColor(GRAY);c.setDash(3,2);c.setLineWidth(1.0);path=c.beginPath();path.moveTo(x+w,y+h/2);path.lineTo(FW-4,y+h/2);path.lineTo(FW-4,yt+ht/2);path.lineTo(xt+wt+2,yt+ht/2);c.drawPath(path);c.restoreState();arrow(c,xt+wt+12,yt+ht/2,xt+wt+1,yt+ht/2,GRAY,1,True);continue
            x1,y1=bottom(a);x2,y2=top(b)
            if a=='T02':
                mid=y1-8;c.saveState();c.setStrokeColor(TEAL);c.setLineWidth(1.1);c.line(x1,y1,x1,mid);c.line(x1,mid,x2,mid);c.restoreState();arrow(c,x2,mid,x2,y2,TEAL,1.1)
            elif b=='T06':
                mid=y2+10;c.saveState();c.setStrokeColor(TEAL);c.setLineWidth(1.1);c.line(x1,y1,x1,mid);c.line(x1,mid,x2,mid);c.restoreState();arrow(c,x2,mid,x2,y2,TEAL,1.1)
            else:arrow(c,x1,y1,x2,y2,TEAL,1.1)
        for k,(x,y,w,h) in boxes.items():
            action=k in ('T03','T04','T05');fill=colors.HexColor('#e1f3f3') if action else colors.HexColor('#edf1f5') if k!='T08' else colors.HexColor('#dceee0');border=TEAL if action or k=='T08' else GRAY
            c.setFillColor(fill);c.setStrokeColor(border);c.setLineWidth(1);c.roundRect(x,y,w,h,7,fill=1,stroke=1)
            parts=self.labels[k].split('\n',1);txt='<b>'+escape(parts[0])+'</b>'+(('<br/>'+escape(parts[1])) if len(parts)>1 else '')
            ps=ParagraphStyle('turnnode',fontName='Body',fontSize=9.6,leading=12.4,alignment=TA_CENTER,textColor=NAVY,spaceAfter=0)
            par=Paragraph(txt,ps);_,ph=par.wrap(w-13,h-8)
            if ph>h-6:raise ValueError('Turn node text overflow '+k)
            par.drawOn(c,x+6.5,y+(h-ph)/2)

def parse_gitgraph(code):
    rows=[];branches=OrderedDict();last={};current='main';merged={}
    for line in code.splitlines():
        line=line.strip()
        if line.startswith('branch '):
            name=line.split()[1]
            if name in branches:raise ValueError('Duplicate branch '+name)
            branches[name]={'parent':current,'parent_row':last.get(current,-1),'events':[],'first':None,'merge':None}
        elif line.startswith('checkout '):current=line.split()[1]
        elif line.startswith('commit '):
            m=re.search(r'id:\s*"([^"]+)"',line);tag=re.search(r'tag:\s*"([^"]+)"',line)
            if not m:raise ValueError('Unsupported commit '+line)
            entry=dict(kind='now' if 'type: HIGHLIGHT' in line else 'commit',lane=current,label=m.group(1),tag=tag.group(1) if tag else None,idx=len(rows))
            rows.append(entry);last[current]=entry['idx']
            if current!='main':
                b=branches[current];b['events'].append(entry);b['first']=entry['idx'] if b['first'] is None else b['first']
        elif line.startswith('merge '):
            name=line.split()[1];m=re.search(r'id:\s*"([^"]+)"',line)
            if not m:raise ValueError('Unsupported merge '+line)
            entry=dict(kind='merge',lane=current,source=name,label=m.group(1),tag=None,idx=len(rows));rows.append(entry);last[current]=entry['idx'];branches[name]['merge']=entry['idx'];merged[name]=m.group(1)
        elif line and not line.startswith(('%%','gitGraph')):raise ValueError('Unsupported GitGraph line: '+line)
    if any(v['first'] is None for v in branches.values()):raise ValueError('Unrepresented empty branch')
    return rows,branches,merged

def event_markup(entry):
    lane=entry['lane'];label=escape(entry['label']);tag=entry['tag'];kind=entry['kind']
    prefix=('<b>Merge '+escape(entry['source'].replace('_',' / '))+' → '+escape(lane)+'</b> · ' if kind=='merge' else ('<b>'+escape(lane.replace('_',' / '))+'</b> · ' if lane!='main' else ''))
    return prefix+label+('<br/><font color="#b43c43"><b>'+escape(tag)+'</b></font>' if tag else '')

class GitFlowPanel(Flowable):
    def __init__(self,rows,branches,start,stop,lang,panel,count):
        super().__init__();self.rows=rows;self.branches=branches;self.start=start;self.stop=stop;self.lang=lang;self.panel=panel;self.count=count;self.lanes=['main',*branches];self.dx=min(24,190/max(1,len(self.lanes)-1));self.lanew=self.dx*(len(self.lanes)-1)+24;self.labelx=self.lanew+8;self.labelw=FW-self.labelx-3;self.width=FW
        self.pars={};self.heights={}
        for row in rows[start:stop]:
            par=P(event_markup(row),'diagram');_,h=par.wrap(self.labelw,1000);self.pars[row['idx']]=(par,h);self.heights[row['idx']]=max(28,h+9)
        self.height=63+sum(self.heights.values())
    def draw(self):
        c=self.canv;d=DIAG[self.lang];top=self.height-48;bottom=17;pos={};y=top
        x={k:12+i*self.dx for i,k in enumerate(self.lanes)}
        for row in self.rows[self.start:self.stop]:
            idx=row['idx'];rh=self.heights[idx];pos[idx]=y-rh/2;y-=rh;c.setFillColor(PALE if idx%2==0 else colors.white);c.rect(0,y,FW,rh,fill=1,stroke=0)
        c.setFont('BodyBold',9);c.setFillColor(NAVY);mode=d['advanced'] if any(k.startswith('Voss_') for k in self.branches) else d['starter'];c.drawString(0,self.height-11,f'{mode} · {self.panel}/{self.count}')
        c.setFont('Body',7.9);c.setFillColor(GRAY);c.drawRightString(FW,self.height-11,(d['continuefrom'] if self.start else d['gm']))
        for k in self.lanes:
            c.saveState();c.translate(x[k]+1,top+7);c.rotate(60);c.setFont('BodyBold',8);c.setFillColor(lane_color(k));c.drawString(0,0,lane_short(k));c.restoreState()
        c.setStrokeColor(LINE);c.line(0,top+3,FW,top+3)
        # Main and active branches persist continuously between panels.
        c.setLineWidth(1.8);c.setStrokeColor(NAVY);c.line(x['main'],top,x['main'],bottom)
        for k,b in self.branches.items():
            first=b['first'];last=b['merge'] if b['merge'] is not None else len(self.rows)-1
            if first>=self.stop or last<self.start:continue
            ys=pos[first] if first in pos else top;ye=pos[last] if last in pos else bottom
            c.setStrokeColor(lane_color(k));c.setLineWidth(1.4);c.line(x[k],ys,x[k],ye)
            if b['merge'] is None and self.stop==len(self.rows):
                c.setFillColor(colors.white);c.circle(x[k],ye,2.4,stroke=1,fill=1)
            if first in pos:
                parent=b['parent'];pr=b['parent_row'];yp=pos.get(pr,top);ep=pos[first];c.setStrokeColor(lane_color(k));c.setLineWidth(1.2)
                # Actual parent row, even across a page transition.
                path=c.beginPath();path.moveTo(x[parent],yp);path.lineTo(x[parent],max(ep+3,yp-6));path.lineTo(x[k],ep);c.drawPath(path)
                if pr not in pos:arrow(c,x[parent],top,x[k],ep,lane_color(k),.9,True)
        for row in self.rows[self.start:self.stop]:
            idx=row['idx'];yy=pos[idx];lane=row['lane'];col=lane_color(lane)
            if row['kind']=='merge':
                source=row['source'];arrow(c,x[source],yy,x[lane]+(4 if x[source]>x[lane] else -4),yy,lane_color(source),1.25,True)
                c.setStrokeColor(col);c.setFillColor(colors.white);c.setLineWidth(1.4);c.circle(x[lane],yy,4.2,fill=1,stroke=1)
            elif row['kind']=='now':c.setStrokeColor(TEAL);c.setFillColor(TEAL);c.rect(x[lane]-4.4,yy-4.4,8.8,8.8,stroke=1,fill=1)
            else:c.setStrokeColor(col);c.setFillColor(col);c.circle(x[lane],yy,3.8,fill=1,stroke=1)
            par,h=self.pars[idx];par.drawOn(c,self.labelx,yy-h/2)
        c.setFont('Body',8);c.setFillColor(GRAY)
        if self.stop<len(self.rows):c.drawRightString(FW,5,d['continueon']+' →')
        else:
            left=[k for k,b in self.branches.items() if b['merge'] is None]
            if left:c.drawString(0,5,d['open']+': '+', '.join(k.replace('_',' / ') for k in left))

def git_panels(rows,branches,lang):
    spans=[];start=0
    while start<len(rows):
        stop=start+1
        while stop<len(rows):
            probe=GitFlowPanel(rows,branches,start,stop+1,lang,1,1)
            if probe.height>610:break
            stop+=1
        spans.append((start,stop));start=stop
    return [GitFlowPanel(rows,branches,a,b,lang,i+1,len(spans)) for i,(a,b) in enumerate(spans)]

def parse_flowchart(code):
    labels=OrderedDict();edges=[]
    for line in code.splitlines():
        if '-->' not in line:continue
        for m in re.finditer(r'([A-Z]+\d*|NOW)\["([^"]+)"\]',line): labels[m.group(1)]=m.group(2).replace('<br/>','\n')
        nx=re.sub(r'\["[^"]*"\](?:::\w+)?','',line).strip().split('-->')
        nx=[re.match(r'\s*([A-Z]+\d*|NOW)\b',x) for x in nx]
        edges.extend((x.group(1),y.group(1)) for x,y in zip(nx,nx[1:]) if x and y)
    if not labels or not edges:raise ValueError('Unsupported flowchart')
    if any(x not in labels or y not in labels for x,y in edges):raise ValueError('Missing node label')
    return labels,edges

def mermaid(code,lang,temp):
    d=STR[lang];diag=DIAG[lang]
    if 'gitGraph' in code:
        rows,branches,merged=parse_gitgraph(code);panels=git_panels(rows,branches,lang)
        out=[P(escape(diag['legend']),'small')]
        for i,panel in enumerate(panels):
            if i:out.append(PageBreak())
            out.append(panel)
        out.append(Spacer(1,8));out.append(P(escape(diag['branchledger']),'h3'))
        data=[[d['branch'],d['event'],d['merge']]]+[[escape(k.replace('_',' / ')),escape(' ; '.join(r['label']+(f' [{r["tag"]}]' if r['tag'] else '') for r in b['events'])),escape(merged.get(k,d['no']))] for k,b in branches.items()]
        out.append(table(data));return out
    if 'flowchart' in code:
        labels,edges=parse_flowchart(code)
        if 'T01' in labels: return [TurnFlow(labels,edges,lang),Spacer(1,8)]
        if 'H01' in labels: return [TwoTimelines(labels,edges,lang),Spacer(1,8)]
        if 'B01' in labels: return [BoardLayout(labels,edges,lang),Spacer(1,8)]
        if any(k.startswith('TU') for k in labels):return [P(escape(diag['chronointro']),'small'),ChronologyGraph(labels,edges,lang)]
        ids=[k[1:] for k in labels if re.match(r'^F\d+$',k)];supported={(f'C{i}',f'F{i}') for i in ids}|{(f'F{i}',f'E{i}') for i in ids}|{(a,b) for a,b in edges if a.startswith('F') and b.startswith('C')}
        if not set(edges)<=supported:raise ValueError('Unsupported causal graph edge; refusing to omit it')
        out=[P(escape(diag['causalintro']),'small')]
        for start in range(0,len(ids),6):
            if start:out.append(PageBreak())
            out.append(P(f'{escape(diag["causal"])} · {start//6+1}/{math.ceil(len(ids)/6)}','label'))
            out.append(CausalPanel(ids[start:start+6],labels,edges,lang))
        return out
    raise ValueError('Unsupported Mermaid diagram; refusing to omit it')

def parse_doc(path,lang,temp,skip_h1=False,sheet=False):
    text=path.read_text(encoding='utf-8'); doc=lh.fragment_fromstring(subprocess.run(['pandoc','-f','gfm+raw_html','-t','html5','--wrap=none'],input=text.encode(),stdout=subprocess.PIPE,check=True).stdout.decode(),create_parent=True)
    out=[]; in_sheet=sheet
    for e in doc:
        tag=e.tag
        if tag in ('h1','h2','h3','h4'):
            if tag=='h1' and skip_h1:continue
            title=' '.join(e.text_content().split()); lvl=int(tag[1]); key=e.get('id')
            # Separate spoiler section and appendices using explicit top-level bookmarks.
            # Preserve all diagrams as print-native vector panels with their source anchors.
            if title.lower() in ('deux timelines','two timelines','une timeline commune, deux côtés','one shared timeline, two sides',"fonctionnement d'un tour",'how a turn works'): out.append(PageBreak())
            if 'Mermaid' in title or 'GitGraph' in title:
                if 'Mermaid' in title: title=DIAG[lang]['timeline'] if 'Main Timeline' in title else DIAG[lang]['causal']
                else: title=DIAG[lang]['starter'] if 'starter' in title.lower() else DIAG[lang]['advanced']
                out.append(PageBreak());lvl=2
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
            if not sheet:out.append(HRFlowable(width='100%',thickness=.4,color=ACTIVE_THEME['line'],spaceBefore=2,spaceAfter=4))
            continue
        if tag=='pre':
            code=e.text_content(); classes=' '.join([e.get('class','')]+[x.get('class','') for x in e.xpath('./code')]);
            if 'mermaid' in classes or code.strip().startswith(('flowchart','gitGraph','%%{init')): out.extend(mermaid(code,lang,temp))
            elif code.strip().startswith('TU20 -- TU19 -- TU18'): out.extend([QuickTimeline(lang),Spacer(1,5)])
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
        t=Table(data,colWidths=[FW/2]*2,rowHeights=[40*mm]*len(data),hAlign='LEFT');t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),8),('GRID',(0,0),(-1,-1),.6,ACTIVE_THEME['line']),('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,ACTIVE_THEME['pale']])]))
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

class TimelinePanel(Flowable):
    """Printable half-board, rotated to maximize usable A4 landscape area."""
    def __init__(self,lang,hidden,part):
        super().__init__();self.lang=lang;self.hidden=hidden;self.part=part
        self.width=FW;self.height=H-36*mm-4
        if part==0:
            self.toc_level=1;self.bookmark='hidden-board' if hidden else 'shared-board'
    def getPlainText(self):
        return ('Timeline cachée du MJ' if self.hidden else 'Main Timeline partagée') if self.lang=='fr' else ('GM hidden timeline' if self.hidden else 'Shared Main Timeline')
    def draw(self):
        c=self.canv;fr=self.lang=='fr';w,h=self.height,self.width;mid=h/2;pad=23;dy=21
        c.saveState();c.translate(h,0);c.rotate(90)
        title=self.getPlainText();part=str(self.part+1)+'/2';left=20 if self.part==0 else 10;right=left-10
        c.setFillColor(NAVY);c.setFont('BodyBold',13);c.drawString(0,h-15,f'CAUSALITY  |  {title}  {part}')
        c.setFont('Body',8.4);c.setFillColor(GRAY)
        subtitle=('RÉSERVÉ AU MJ — garder hors de la vue des joueurs' if fr else 'GM ONLY — keep out of players’ sight') if self.hidden else ('Assembler les deux panneaux sur TU10 ; lire les numéros depuis chaque côté.' if fr else 'Join both panels at TU10; read the numbers from either side.')
        c.drawString(0,h-28,subtitle)
        # Room to write vertically and to draw long causal connections / branches.
        xs=[pad+i*(w-2*pad)/10 for i in range(11)]
        c.setStrokeColor(LINE);c.setLineWidth(.38);c.setDash(2,3)
        for x in xs:
            c.line(x,35,x,mid-dy);c.line(x,mid+dy,x,h-38)
        for i in range(1,5):
            c.line(pad,35+i*(mid-dy-35)/5,w-pad,35+i*(mid-dy-35)/5)
            c.line(pad,mid+dy+i*(h-38-mid-dy)/5,w-pad,mid+dy+i*(h-38-mid-dy)/5)
        c.setDash();c.setStrokeColor(NAVY);c.setFillColor(NAVY);c.setLineWidth(1.7);c.line(xs[0],mid,xs[-1],mid)
        for i,x in enumerate(xs):
            tu=left-i;label=f'TU{tu:02}' if tu else 'NOW'
            c.line(x,mid-6,x,mid+6);c.setFont('BodyBold',8);c.drawCentredString(x,mid-17,label)
            c.saveState();c.translate(x,mid+17);c.rotate(180);c.drawCentredString(0,-2,label);c.restoreState()
            if tu==10:
                c.setStrokeColor(TEAL);c.circle(x,mid,5,stroke=1,fill=0);c.setStrokeColor(NAVY)
        c.setFont('BodyBold',8.3);c.setFillColor(TEAL)
        top=('Faits préparés / indices / conditions' if fr else 'Prepared facts / evidence / conditions') if self.hidden else ('CÔTÉ MJ · graphite · faits et indices révélés' if fr else 'GM SIDE · graphite · revealed facts and clues')
        bottom=('Dépendances causales / notes cachées' if fr else 'Causal dependencies / hidden notes') if self.hidden else ('CÔTÉ JOUEURS · couleurs et initiales · Branches, indices, interventions' if fr else 'PLAYER SIDE · colors and initials · Branches, evidence, interventions')
        c.drawString(0,mid-29,bottom)
        c.saveState();c.translate(w,mid+30);c.rotate(180);c.drawString(0,0,top);c.restoreState()
        c.setFillColor(GRAY);c.setFont('Body',8)
        foot=('Code couleur / initiales : _____________________________________   Scénario : ______________________' if fr else 'Color key / initials: _____________________________________   Scenario: ______________________') if not self.hidden else ('Scénario : __________________   Date : ____________    Référence des faits : __________________' if fr else 'Scenario: __________________   Date: ____________    Fact references: __________________')
        c.drawString(0,14,foot);c.restoreState()

def investigator_booklets(path,lang):
    s=STR[lang]; en=lang=='en';sects=sheet_sections(path,lang); quick='quick-reference' if en else 'reference-rapide'; notes='notes'; branch='branched-timelines'; evidence='inventory-and-free-notes' if en else 'inventaire-et-notes-libres';
    # The reference belongs at the table, while the two-page personal sheet leaves room to write.
    out=[PageBreak(),heading('Table reference' if en else 'Mémo de table',2,'table-reference')]+sheet_flow(sects[quick],path,lang)
    out.append(PageBreak());out.append(heading(s['sheet'],2,'investigator-sheet'))
    for key,els in sects.items():
        if key in (quick,notes,branch,evidence):continue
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
    out.extend([PageBreak(),heading('Inventory and free notes' if en else 'Inventaire et notes libres',2,'investigator-log'),P(escape(('Name' if en else 'Nom')+': __________________________________________'),'sheetbody')])
    for e in sects[evidence]:
        if e.tag=='p':out.append(P(markup(e,path,lang),'sheetbody'))
        elif e.tag=='table':
            rows=[[markup(cell,path,lang) for cell in row.xpath('./th|./td')] for row in e.xpath('.//tr')];rows=[r for r in rows if r]
            dat=[[P(v or ' ','th' if i==0 else 'cell') for v in r] for i,r in enumerate(rows)]
            tab=Table(dat,colWidths=[FW*.40,FW*.25,FW*.35],rowHeights=[29]+[34]*(len(dat)-1),hAlign='LEFT');tab.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,1),(-1,-1),.3,LINE)]));out.extend([tab,Spacer(1,9)])
    out.append(P('Free notes (optional)' if en else 'Notes libres (facultatives)','sheethead'))
    blank=Table([[' '] for _ in range(8)],colWidths=[FW],rowHeights=[23]*8,hAlign='LEFT');blank.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),.3,LINE)]));out.append(blank)
    return out

def make(lang,outdir):
    set_theme('science');s=STR[lang]
    if lang=='en': quick=ROOT/'docs/quickstart.md'; scenario=ROOT/'docs/scenarios/glass-fever-protocol-gm-prep.md'; sheet=ROOT/'docs/investigator-sheet.md'
    else:quick=ROOT/'i18n/fr/quickstart.md';scenario=ROOT/'i18n/fr/scenarios/protocole-fievre-de-verre-preparation-mj.md';sheet=ROOT/'i18n/fr/fiche-investigator.md'
    # Use a single standalone PDF per language; the existing Markdown files remain the sources.
    f=outdir/f'Causality-Quickstart-{lang.upper()}.pdf'; doc=BookDoc(f,lang)
    visual_guide=ROOT/('docs/visual-style.md' if lang=='en' else 'i18n/fr/charte-visuelle.md')
    revision=hashlib.sha256(b'\n'.join(x.read_bytes() for x in (quick,scenario,sheet,visual_guide,ART_DIR/'causality-cover.jpg',ART_DIR/'causality-contamination-cover.jpg'))).hexdigest()[:12]
    doc.revision=revision;story=[Spacer(1,1),PageBreak()]
    story.append(P(escape(s['contents']),'h1')); toc=TableOfContents();toc.levelStyles=[ST['toc0'],ST['toc1']];toc.dotsMinLevel=0;story.extend([toc,PageBreak()])
    story.extend([heading(s['start'],1,'start'),P(escape(s['first']),'h2')])
    for j,t in enumerate(s['first_steps'],1):story.append(P(f'{j}. '+escape(t),'bullet'))
    story.extend([P(escape(s['roles']),'h2'),P(escape(s['who'])),P(escape(s['tested'])),P(escape(s['print'])),P(escape(s['source'])),P(f'<a href="https://github.com/acabrol/causality" color="#156b73">{escape(s["sourcelabel"])}: github.com/acabrol/causality</a>','small'),PageBreak()])
    with tempfile.TemporaryDirectory() as tmp:
        story.extend([P(s['rules'],'label'),heading('Quickstart',1,'quickstart')]);story.extend(parse_doc(quick,lang,tmp,skip_h1=True));story.extend([NextPageTemplate('contamination_cover'),PageBreak(),Spacer(1,1),PageBreak()])
        set_theme('contamination')
        story.extend([P(s['gm'],'label'),heading(s['scenario'],1,'scenario'),P(escape(s['stop']),'gmnotice'),P(escape(s['guidance']),'body'),HRFlowable(width='100%',thickness=1,color=CONTAMINATION['accent'],spaceBefore=5,spaceAfter=8)])
        story.extend(parse_doc(scenario,lang,tmp,skip_h1=True));story.extend([NextPageTemplate('normal'),PageBreak()]);set_theme('science')
        story.extend([P(s['aid'],'label'),heading(s['aidtitle'],1,'play-aids')]);story.extend(rewind_lookup(lang));story.extend(investigator_booklets(sheet,lang))
        for hidden in (False,True):
            for part in range(2):story.extend([PageBreak(),TimelinePanel(lang,hidden,part)])
        # The handout function begins with a page break. Switch to the red template for scenario-specific material.
        story.append(NextPageTemplate('contamination'));set_theme('contamination');story.extend(printable_handouts(scenario,lang));set_theme('science')
        doc.multiBuild(story,maxPasses=5)
    print(f)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,default=ROOT/'downloads');p.add_argument('--language',choices=['en','fr','both'],default='both');args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for lg in (('fr','en') if args.language=='both' else (args.language,)):make(lg,args.out)
