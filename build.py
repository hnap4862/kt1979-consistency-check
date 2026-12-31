from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from pathlib import Path
for f,n in [('B','DejaVuSans-Bold'),('R','DejaVuSerif')]:
    fm.registerFont(TTFont(f,'/usr/share/fonts/truetype/dejavu/'+n+'.ttf'))
c=Canvas('KT1979-note.pdf',pagesize=(595,842))
c.setTitle('Can 61% choose both modal options?')
c.setAuthor('hnap')
ink='#182C40'
teal='#076B69'
def put(x,y,t,f='B',s=9,color=teal):
    c.setFillColor(color)
    c.setFont(f,s)
    c.drawString(x,y,t)
for p,page in enumerate(Path('paper.md').read_text().split('\n---\n'),1):
    put(48,802,'HNAP    /    DECISION THEORY                                      RESEARCH NOTE     •     01')
    c.setStrokeColorRGB(.45,.67,.69)
    c.line(48,791,547,791)
    y=775
    for t in page.splitlines():
        if not t or t.startswith('| ---'): continue
        if t.startswith('|'):
            a=t.strip('|').split('|')
            head=t.startswith(('| Report','| Paired'))
            c.setFillColor(teal if head else '#EDF4F5')
            c.rect(48,y-17,499,19,fill=1,stroke=0)
            for i,b in enumerate(a):put(58+i*(165 if len(a)==3 else 124),y-11,b.strip(),'B' if head else 'R',9,'white' if head else ink)
            y-=20
        elif t.startswith('**'):
            put(105,y-13,t.strip('*'),'B',12)
            y-=30
        else:
            s,f,col=next(((s,f,k) for a,s,f,k in [('# ',22,'B',ink),('## ',11,'B',teal),('### ',13,'B',teal),('hnap',9,'B',ink),('[',9,'R',ink),('Drafting',8,'R',teal)] if t.startswith(a)),(11.3,'R',ink))
            if t.startswith('###'):y-=5
            for l in simpleSplit(t.lstrip('# '),f,s,499):
                y-=s*1.4
                put(48,y,l,f,s,col)
            y-=7
    print(p,y)
    assert y>44
    c.line(48,46,547,46)
    put(48,28,'REVIEW DRAFT    /    v0.1',s=8)
    put(508,28,f'0{p} / 02',s=8)
    c.showPage()
c.save()
