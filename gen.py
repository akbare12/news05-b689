from PIL import Image, ImageDraw, ImageFont
import textwrap, math, os
W=H=1024
img=Image.new('RGB',(W,H),(243,236,220)); d=ImageDraw.Draw(img)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s): return ImageFont.truetype(FD+n,s)
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); SB=lambda s:F('DejaVuSans-Bold.ttf',s); S=lambda s:F('DejaVuSans.ttf',s)
INK=(28,24,32); RED=(178,34,44); PLUM=(43,21,53); GOLD=(232,176,75); TEAL=(18,92,96)
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def txt(x,y,t,f,fill=INK,anchor='la'): d.text((x,y),t,font=f,fill=fill,anchor=anchor)
def wrap(t,f,w):
    words=t.split(); lines=[]; cur=''
    for wd in words:
        trial=(cur+' '+wd).strip()
        if d.textlength(trial,font=f)<=w: cur=trial
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines
def para(x,y,t,f,w,lh,fill=INK,maxl=4):
    for i,ln in enumerate(wrap(t,f,w)[:maxl]): txt(x,y+i*lh,ln,f,fill)
    return y+min(len(wrap(t,f,w)),maxl)*lh
def badge(x,y,n,fill=RED):
    d.ellipse([x,y,x+30,y+30],fill=fill,outline=(255,255,255),width=2)
    txt(x+15,y+15,str(n),SB(15),(255,255,255),'mm')
def pill(x,y,t,fill):
    w=d.textlength(t,font=SB(10))+16; rr([x,y,x+w,y+19],9,fill); txt(x+w/2,y+10,t,SB(10),(255,255,255),'mm'); return x+w
# masthead: deep plum, date right-heavy (geometry variant)
d.rectangle([0,0,W,96],fill=PLUM); d.rectangle([0,96,W,118],fill=RED)
txt(18,10,'THE PLUM LEDGER',SER(30),GOLD); txt(20,52,'WORLD IN ONE PAGE  •  24 STORIES  •  13 PICTURED',SB(12),(240,230,210))
txt(1006,8,'Saturday',SER(34),(255,255,255),'ra'); txt(1006,50,'5 December 2026',SER(30),GOLD,'ra')
txt(512,107,'GAMBIA VOTES  •  KYIV BARRAGE  •  FORT HOOD 1PM CST  •  BITCOIN BELOW $50K  •  REKO DIQ ATTACK',SB(13),(255,255,255),'mm')
# KPI strip shuffled order
kpis=[('1961','first US military\nexecution since'),('123','drones over\nKyiv + Kaniv'),('1.15M','Gambia voters\n7 candidates'),('26','killed in Fujian\ntunnel fire'),('5 + ~30','Reko Diq dead\n+ hostages'),('4','killed in Kyiv /\nKaniv barrage'),('3rd','night: missile\nover Riyadh')]
y=124
for i,(v,l) in enumerate(kpis):
    x=14+i*143; rr([x,y,x+134,y+54],7,(255,252,244),(190,175,150))
    txt(x+8,y+4,v,SER(21),RED if i%2 else TEAL)
    for j,ln in enumerate(l.split('\n')): txt(x+8,y+29+j*12,ln,S(10),INK)
# scene painter: simple bold pictograms, varied palettes
def scene(box,kind,sky,ground):
    global d
    _base=d; _ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(_ov)
    x0,y0,x1,y1=box; w=x1-x0; h=y1-y0
    d.rectangle(box,fill=sky); d.rectangle([x0,y1-h*0.28,x1,y1],fill=ground)
    d.ellipse([x1-52,y0+8,x1-20,y0+40],fill=(250,214,110))
    cx=(x0+x1)//2; gy=y1-h*0.28
    if kind=='ballot':
        for i,c in enumerate([(200,50,50),(40,110,180),(40,160,90)]):
            bx=x0+24+i*(w//3); d.rectangle([bx,gy-46,bx+52,gy+18],fill=c); d.ellipse([bx+16,gy-72,bx+36,gy-52],fill=(245,245,245),outline=INK)
        d.line([cx-70,y0+18,cx+70,y0+18],fill=INK,width=3)
    elif kind=='skyline':
        for i,bh in enumerate([70,105,55,90,65,110,50]):
            bx=x0+8+i*(w//7); d.rectangle([bx,gy-bh+30,bx+w//9,gy+22],fill=(52,58,78))
            for r in range(3): d.rectangle([bx+6,gy-bh+40+r*16,bx+14,gy-bh+48+r*16],fill=GOLD)
        for i in range(4): d.line([x0+30+i*60,y0+12,x0+70+i*60,y0+44],fill=RED,width=4); d.ellipse([x0+66+i*60,y0+40,x0+78+i*60,y0+52],fill=(255,140,60))
    elif kind=='fort':
        d.rectangle([cx-90,gy-58,cx+90,gy+22],fill=(150,116,84)); d.rectangle([cx-90,gy-78,cx-58,gy+22],fill=(120,90,64)); d.rectangle([cx+58,gy-78,cx+90,gy+22],fill=(120,90,64))
        d.polygon([(cx,gy-118),(cx+52,gy-104),(cx,gy-90)],fill=RED); d.line([cx,gy-118,cx,gy-58],fill=INK,width=4)
        d.rectangle([cx-18,gy-34,cx+18,gy+22],fill=(70,50,38))
    elif kind=='missile':
        d.line([x0+18,y1-18,x1-50,y0+24],fill=(240,240,240),width=7); d.polygon([(x1-50,y0+24),(x1-76,y0+30),(x1-58,y0+48)],fill=RED)
        d.ellipse([cx-16,y0+18,cx+34,y0+58],fill=(255,150,60)); d.ellipse([cx-4,y0+28,cx+24,y0+50],fill=(255,220,120))
        for i in range(4): d.rectangle([x0+14+i*(w//4),gy-26,x0+44+i*(w//4),gy+16],fill=(90,80,70))
    elif kind=='jet':
        d.polygon([(x0+16,cy:= (y0+y1)//2),(cx,cy-34),(x1-18,cy-6),(cx+20,cy+16),(cx-30,cy+30)],fill=(70,90,120))
        d.polygon([(cx-6,cy-30),(cx+34,cy-52),(cx+44,cy-18)],fill=RED); d.ellipse([cx+44,cy-18,cx+74,cy+2],fill=(170,220,245))
        for i in range(5): d.arc([x0+10+i*34,y1-34,x0+52+i*34,y1-6],0,180,fill=(40,110,170),width=3)
    elif kind=='fire':
        d.rectangle([x0+14,y0+22,x1-14,y1-8],fill=(60,55,60)); d.arc([x0+30,y0+26,x1-30,y1+40],180,360,fill=(20,20,24),width=22)
        for i in range(6):
            fx=x0+34+i*(w//7); d.polygon([(fx,gy+16),(fx+14,gy-42-(i%3)*16),(fx+28,gy+16)],fill=(240,110,40) if i%2 else (250,190,70))
    elif kind=='mine':
        d.polygon([(x0+10,gy+20),(cx-30,y0+24),(cx+40,gy+20)],fill=(120,96,72)); d.polygon([(cx,gy+20),(x1-46,y0+40),(x1-8,gy+20)],fill=(96,78,60))
        d.rectangle([cx-24,gy-8,cx+24,gy+20],fill=(30,26,24)); d.line([cx-70,gy+18,cx+80,gy+18],fill=INK,width=4)
    elif kind=='coin':
        r=min(44,(h-14)//2); d.ellipse([cx-r,y0+6,cx+r,y0+6+2*r],fill=(245,180,60),outline=(180,120,30),width=4); txt(cx,y0+6+r,'B',SER(max(20,r)),(120,80,20),'mm')
        pts=[(x0+12,y1-18),(cx-40,y1-30),(cx,y1-14),(x1-14,y1-44)]; d.line(pts,fill=RED,width=5)
    elif kind=='power':
        for i in range(3):
            px=x0+34+i*(w//3); d.line([px,gy+18,px,y0+22],fill=INK,width=5); d.line([px-24,y0+36,px+24,y0+36],fill=INK,width=4)
        d.line([x0+10,y0+36,x1-10,y0+50],fill=INK,width=3)
        d.polygon([(cx+6,y0+14),(cx-14,y0+52),(cx+2,y0+52),(cx-8,y0+84),(cx+26,y0+44),(cx+10,y0+44)],fill=GOLD,outline=INK)
    elif kind=='forum':
        d.polygon([(x0+18,y0+40),(cx,y0+12),(x1-18,y0+40)],fill=(235,230,220))
        for i in range(5):
            px=x0+30+i*((w-60)//4); d.rectangle([px,y0+44,px+14,gy+16],fill=(235,230,220))
        d.rectangle([x0+16,gy+12,x1-16,gy+22],fill=(200,190,170))
    elif kind=='tanker':
        d.polygon([(x0+16,gy-6),(x1-24,gy-6),(x1-52,gy+20),(x0+42,gy+20)],fill=(50,60,80))
        for i in range(4): d.rectangle([x0+44+i*36,gy-28,x0+74+i*36,gy-6],fill=[RED,TEAL,GOLD,(90,90,160)][i])
        d.polygon([(x1-70,gy-28),(x1-52,gy-70),(x1-36,gy-28)],fill=(245,140,50))
        for i in range(5): d.arc([x0+8+i*36,y1-26,x0+48+i*36,y1-2],0,180,fill=(240,250,255),width=3)
    elif kind=='blast':
        for a in range(0,360,30):
            ex=cx+int(58*math.cos(math.radians(a))); ey=(y0+y1)//2+int(38*math.sin(math.radians(a)))
            d.line([cx,(y0+y1)//2,ex,ey],fill=(245,140,50),width=6)
        d.ellipse([cx-30,(y0+y1)//2-26,cx+30,(y0+y1)//2+26],fill=(255,210,110))
    elif kind=='podium':
        d.rectangle([cx-34,y1-24,cx+34,y1-4],fill=(90,60,40)); d.ellipse([cx-13,y0+6,cx+13,y0+32],fill=(238,195,160))
        d.rectangle([cx-19,y0+32,cx+19,y1-22],fill=(44,54,96)); d.polygon([(cx-6,y0+34),(cx+6,y0+34),(cx,y1-28)],fill=RED)
        d.rectangle([x0+6,y0+8,x0+30,y0+30],fill=(60,90,180)); d.rectangle([x1-30,y0+8,x1-6,y0+30],fill=RED)
    else:
        d.ellipse([cx-40,y0+16,cx+40,y0+96],fill=GOLD)
    _mask=Image.new('L',(W,H),0); ImageDraw.Draw(_mask).rectangle(box,fill=255)
    img.paste(_ov,(0,0),Image.composite(_ov.split()[3],Image.new('L',(W,H),0),_mask)); d=_base
heroes=[
 (2,'UKRAINE · WAR','CONFIRMED','Russian barrage hits Kyiv and Kaniv','123 drones and 25 cruise missiles overnight; 4 killed.','skyline',(24,32,58),(40,44,60),14,332),
 (1,'GAMBIA · POLITICS','CONFIRMED','Gambia votes: Barrow seeks third term','1.15M voters, 7 candidates, marbles dropped into drums.','ballot',(150,205,235),(214,170,90),354,356),
 (3,'USA · JUSTICE','SCHEDULED','Fort Hood execution set for 1pm CST','Hasan firing squad: first US military execution since 1961. 2009 attack killed 13.','fort',(238,205,160),(170,140,96),718,292),
]
hy=186
for n,kick,st,head,why,kind,sky,gnd,x,w in heroes:
    rr([x,hy,x+w,hy+272],9,(255,252,244),(170,155,130),2)
    scene((x+6,hy+6,x+w-6,hy+152),kind,sky,gnd); badge(x+12,hy+12,n)
    txt(x+10,hy+158,kick,SB(11),TEAL); pill(x+w-10-d.textlength(st+' · WIRE',font=SB(10))-16,hy+154,st+' · WIRE',RED if st!='CONFIRMED' else TEAL)
    yy=para(x+10,hy+180,head,SER(22),w-20,25,INK,3)
    para(x+10,yy+2,'WHY: '+why,S(12),w-20,15,(70,62,58),3)
cards=[
 (8,'MARKETS · CRYPTO','REPORTED','Bitcoin below $50k','~$41–45k intraday range','coin',(30,34,64),(44,48,80)),
 (4,'SAUDI · DEFENCE','REPORTED','Houthi missile downed over Riyadh','Third night of attacks','missile',(250,205,150),(196,150,96)),
 (13,'USA · POLITICS','REPORTED','Waltz named White House press secretary','','podium',(205,222,245),(150,170,200)),
 (6,'CHINA · DISASTER','CONFIRMED','Fujian tunnel truck fire kills 26','','fire',(120,130,150),(80,80,86)),
 (10,'QATAR · DIPLOMACY','REPORTED','Doha Forum opens amid Iran/US stalemate','','forum',(170,220,225),(214,190,140)),
 (5,'HORMUZ · AIR','CLAIM','US F-16 down near Hormuz','Pilot rescued; cause disputed','jet',(160,215,245),(70,150,190)),
 (12,'RUSSIA · INCIDENT','REPORTED','Sarov explosion: 5 dead','Radiation reported normal','blast',(90,96,120),(70,72,84)),
 (7,'PAKISTAN · SECURITY','REPORTED','Reko Diq mine attack: 5 killed','~24–30 hostages, incl. foreigners','mine',(245,215,165),(190,150,100)),
 (11,'UAE · SHIPPING','REPORTED','Tankers hit, fire off Fujairah','Near Hormuz','tanker',(150,205,235),(50,130,180)),
 (9,'UKRAINE · ENERGY','CONFIRMED','All-day power cuts across Ukraine','After grid strikes','power',(60,66,96),(48,52,72)),
]
cy=466
for i,(n,kick,st,head,why,kind,sky,gnd) in enumerate(cards):
    x=14+(i%5)*199; y=cy+(i//5)*122; w=191
    rr([x,y,x+w,y+114],8,(255,252,244),(185,170,145))
    scene((x+5,y+5,x+86,y+62),kind,sky,gnd); badge(x+8,y+8,n,TEAL if i%2 else RED)
    txt(x+92,y+7,kick.split(' ·')[0],SB(10),TEAL)
    pill(x+92,y+22,st,RED if st!='CONFIRMED' else TEAL)
    yy=para(x+8,y+66,head,SB(12),w-16,14,INK,2)
    if why: para(x+8,yy+1,why,S(10),w-16,12,(80,72,66),2)
# bottom: map left, ALSO dark right
by=718
rr([14,by,486,by+232],9,(16,52,66))
txt(26,by+8,'WHERE IT HAPPENED',SB(13),GOLD)
# simplified continents
cont=[[(36,772),(74,748),(138,742),(172,764),(158,796),(128,812),(104,838),(76,826),(58,800),(38,792)],[(112,848),(152,842),(172,868),(154,922),(132,938),(118,888)],[(226,772),(252,748),(300,744),(322,764),(306,788),(272,792),(248,806),(228,792)],[(238,812),(292,806),(316,832),(302,892),(272,922),(250,874),(236,840)],[(322,764),(372,740),(448,742),(472,772),(446,806),(402,818),(366,842),(340,812),(318,788)],[(402,868),(452,858),(470,886),(438,908),(408,896)]]
for poly in cont: d.polygon(poly,fill=(96,168,150),outline=(190,225,205))
pins=[(1,240,830),(2,292,768),(3,96,800),(4,314,810),(5,352,794),(6,428,796),(7,374,806),(10,328,826),(11,366,822),(12,332,754)]
for n,px,py in pins:
    d.ellipse([px-11,py-11,px+11,py+11],fill=RED,outline=(255,255,255),width=2); txt(px,py,str(n),SB(10),(255,255,255),'mm')
txt(26,by+206,'Pins match story numbers. Map is schematic.',S(11),(220,235,230))
rr([496,by,1010,by+232],9,PLUM)
txt(510,by+8,'ALSO TODAY  14–24',SB(14),GOLD)
also=[(14,'Hezbollah: Qassem protest campaign','REPORTED'),(15,'China-linked hackers: Artex claim; China denies','CLAIM'),(16,'Farasan pier hit, limited damage','REPORTED'),(17,'Kaniv dam hit claim; traffic closed','CLAIM'),(18,'F-16 pilot ejected, rescued by drone boat','CLAIM'),(19,'950+ secured at Reko Diq mine','REPORTED'),(20,'Quantum / AI encryption fears hit Bitcoin','REPORTED'),(21,'Gambia marbles: drums for 7 candidates','CONFIRMED'),(22,'Bolton: 6 months prison — 4 Dec final','REPORTED'),(23,'US jobs −6,000 in Nov — 4 Dec final','REPORTED'),(24,'Tunisia migrants: 23 dead — 4 Dec','REPORTED')]
for i,(n,t,st) in enumerate(also):
    yy=by+34+i*17; txt(510,yy,str(n),SB(11),GOLD); txt(540,yy,t,SB(11),(248,242,230))
    txt(1000,yy,st,SB(9),(255,190,150) if st=='CLAIM' else (170,220,205),'ra')
# footer date check
d.rectangle([0,958,W,1024],fill=(255,252,244)); d.rectangle([0,958,W,962],fill=RED)
txt(16,966,'DATE CHECK',SB(14),RED)
para(16,986,'Bolton, US jobs and Tunisia are 4 Dec finals — left out of 5 Dec leads.  Hormuz cause + Kaniv dam = CLAIM, not settled fact.',S(12),700,15,INK,2)
txt(1008,970,'Sources: wire reports',SB(11),TEAL,'ra'); txt(1008,990,'Labels show status',S(11),INK,'ra')
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'))
print('saved entry.png')
