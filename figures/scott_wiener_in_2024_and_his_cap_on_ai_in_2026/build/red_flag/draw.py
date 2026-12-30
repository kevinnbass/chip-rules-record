"""Card for RED_FLAG_1865: two cuts of the act as printed (300 dpi scan, legislation.gov.uk), yellow is ours. Places in marks.tsv."""
import csv,subprocess,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageChops
O=Path(__file__).resolve().parent; T=Path(__import__('tempfile').mkdtemp())
subprocess.run(['pdfimages','-png','-f','2','-l','3',str(O/'locomotives_1865.pdf'),str(T/'p')],stderr=subprocess.DEVNULL)
pg={2:Image.open(T/'p-000.png').convert('RGB'),3:Image.open(T/'p-001.png').convert('RGB')}
rows=[{k:(v if k=='what' else int(v)) for k,v in r.items()} for r in csv.DictReader(open(O/'marks.tsv'),delimiter='\t')]
def f(s,w,fam='inter'):
    x=ImageFont.truetype(str(O.parent/f'fonts/{fam}.woff2'),s); x.set_variation_by_axes([w if 'eight' in str(a['name']) else a['maximum'] for a in x.get_variation_axes()]); return x
W,L=3000,130; im=Image.new('RGB',(W,3700),'#faf9f5'); d=ImageDraw.Draw(im); y=110
def put(t,font,lead,col='#141413'):
    global y
    line=''
    for w in t.split()+[None]:
        if w is None or font.getlength((line+' '+w).strip())>W-2*L: d.text((L,y),line,font=font,fill=col); y+=lead; line=w or ''
        else: line=(line+' '+w).strip()
def cut(p):
    global y
    c=next(r for r in rows if r['page']==p and r['what']=='crop'); q=pg[p].copy()
    for r in rows:
        if r['page']==p and r['what']=='mark':
            b=(r['x0'],r['y0'],r['x1'],r['y1']); s=q.crop(b); q.paste(ImageChops.multiply(s,Image.new('RGB',s.size,'#ffe57b')),b)
    q=q.crop((c['x0'],c['y0'],c['x1'],c['y1'])); w=W-2*L-60; q=q.resize((w,round(q.height*w/q.width)),Image.LANCZOS)
    d.rectangle((L,y,W-L,y+q.height+60),fill='white',outline='#a29c8f',width=4); im.paste(q,(L+30,y+30)); y+=q.height+60+70
put('In 1865 an engine on a British road needed somebody walking in front of it with a red flag.',f(118,700,'newsreader'),138); y+=40
put('The rule for the walker, section 3',f(62,700),84); cut(2)
put('The speed limit, section 4: four miles an hour, two in town',f(62,700),84); cut(3)
put('The Locomotives Act 1865, 28 & 29 Vict. c. 83, pages 738 and 739. It was for every engine on the road that ran on "Steam or any other than Animal Power". Source: legislation.gov.uk. The yellow is ours.',f(52,450),74,'#4a4843')
im=im.crop((0,0,W,y+70)); im.save(O.parent.parent/'CARD_RED_FLAG_1865.png'); print(im.size)
