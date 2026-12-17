import base as B, math, random, sys, subprocess, functools, cairocffi as C, numpy as np, cv2
from base import hx,mix,ease,io,text,sky,sun,limb,bat,INK,CREAM,W,H
GOLD=hx("FFD98A"); ROSE=hx("FF8F6B"); DRESS=hx("F7E3B0"); HAIR=hx("E9B45E")
def lines(c,L,lt):
    for s,y,size,col,ti,to in L:
        a=ease((lt-ti)/.25)*(1-ease((lt-to)/.18) if to else 1)
        if a>0: text(c,s,90,y+28*(1-ease((lt-ti)/.25)),size,col,a)
def days(c,n,lt,col,off,n0=None):
    k0=n0 if n0 is not None else n-1; k=k0+(n-k0)*io((lt-.3)/(1.6 if n-k0>1 else .3))
    for i in range(11):
        x=102+i*48; f=max(0,min(1,k-i)); c.arc(x,262,15,0,7); c.set_source_rgba(*off,.32); c.fill()
        if f>0: c.arc(x,262,15*f+4*math.sin(f*math.pi),0,7); c.set_source_rgb(*col); c.fill()
    text(c,"Giorno %d"%max(1,int(k+.001) if k<n else n),650,277,44,col)
def girl(c,x,y,s,ph=0,still=False,lean=.1,col=INK,dress=DRESS,run=0,arm=None):
    c.save(); c.translate(x,y); c.scale(s/200,s/200); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*col)
    A=.40; hip=(0,-92+(0 if still else -3*abs(math.sin(ph))))
    for k in(0,1):
        p=ph+math.pi*k; a=(-.10,.10)[k] if still else A*math.sin(p)+.08; b=a if still else a-max(0,math.cos(p))*.6-.05
        limb(c,*hip,a,46,b,46,13,12)
    sx,sy=hip[0]+math.sin(lean)*55,hip[1]-math.cos(lean)*55
    a2=.1 if still else -A*math.sin(ph+math.pi); limb(c,sx,sy+4,a2,29,a2+.3,28,9.5)
    sw=0 if still else 7*math.sin(ph)
    c.move_to(sx-12,sy-2); c.line_to(sx+11,sy-2); c.curve_to(hip[0]+16,hip[1]-14,hip[0]+20,hip[1]+8,hip[0]+25+sw,hip[1]+30); c.line_to(hip[0]+8+sw,hip[1]+25); c.line_to(hip[0]-4+sw,hip[1]+33); c.line_to(hip[0]-23+sw,hip[1]+28); c.curve_to(hip[0]-17,hip[1],hip[0]-12,hip[1]-20,sx-12,sy-2); c.close_path(); c.set_source_rgb(*dress); c.fill()
    c.set_source_rgb(*col); a1=arm if arm is not None else (.1 if still else -A*math.sin(ph)); limb(c,sx,sy+4,a1,29,a1+(.0 if arm is not None else .35),28,10)
    hxx,hy=sx+math.sin(lean)*20+3,sy-25; c.move_to(sx,sy); c.line_to(hxx-2,hy+8); c.set_line_width(10); c.stroke(); c.arc(hxx,hy,14.5,0,7); c.fill()
    c.set_source_rgb(*HAIR); w=4*math.sin(ph*2); c.arc(hxx-1,hy-2,16.5,math.pi*.95,math.pi*1.95); c.curve_to(hxx+4,hy-8,hxx-4,hy-6,hxx-6,hy+6); c.curve_to(hxx-8,hy+18,hxx-12,hy+26,hxx-20-w,hy+34); c.curve_to(hxx-28-w,hy+24,hxx-20,hy+8,hxx-17.5,hy); c.close_path(); c.fill(); c.restore()
@functools.lru_cache(None)
def crowns(seed,base,amp,r): 
    R=random.Random(seed); return [(x*r*.62-200+R.uniform(-12,12),base-amp*(.5+.5*math.sin(x*.37+seed))-R.uniform(0,amp*.4),r*R.uniform(.7,1.25)) for x in range(int(W*3.4/(r*.62)))]
def canopy(c,seed,base,amp,r,col,hi,ox=0):
    L=crowns(seed,base,amp,r); c.save(); c.translate(-ox,0); c.set_source_rgb(*col)
    V=[q for q in L if -r*2<q[0]-ox<W+r*2]
    for x,y,q in V: c.arc(x,y,q,0,7); c.fill(); c.rectangle(x-q,y,q*2,H); c.fill()
    c.set_source_rgb(*hi)
    for i,(x,y,q) in enumerate(V):
        if int(x)%3: c.arc(x-q*.18,y-q*.2,q*.62,math.pi*1.02,math.pi*1.72); c.arc_negative(x-q*.05,y-q*.02,q*.62,math.pi*1.72,math.pi*1.05); c.close_path(); c.fill()
    c.restore()
def trunks(c,seed,n,w,col,ox,y1=1700,shade=None):
    R=random.Random(seed); sp=1500
    for i in range(n):
        x=(R.uniform(0,sp)-ox)%sp-200; q=w*R.uniform(.6,1.3); b=R.uniform(-30,30); fl=q*R.uniform(.7,1.4)
        c.move_to(x-q/2+b,-10); c.curve_to(x-q/2,600,x-q/2,1200,x-q/2-fl,y1); c.line_to(x+q/2+fl,y1); c.curve_to(x+q/2,1200,x+q/2,600,x+q/2+b,-10); c.close_path(); c.set_source_rgb(*col); c.fill()
        if shade: c.move_to(x+q*.12+b,-10); c.curve_to(x+q*.12,600,x+q*.12,1200,x+q*.15,y1); c.line_to(x+q/2+fl,y1); c.curve_to(x+q/2,1200,x+q/2,600,x+q/2+b,-10); c.close_path(); c.set_source_rgb(*shade); c.fill()
def leaf(c,x,y,a,l,w,col,vein=None):
    c.save(); c.translate(x,y); c.rotate(a); c.move_to(0,0); c.curve_to(l*.25,-w,l*.7,-w*.8,l,0); c.curve_to(l*.7,w*.8,l*.25,w,0,0); c.set_source_rgb(*col); c.fill()
    if vein: c.move_to(0,0); c.line_to(l*.92,0); c.set_line_width(5); c.set_source_rgb(*vein); c.stroke()
    c.restore()
def fern(c,x,y,s,t,col,vein=None,seed=1,n=9):
    R=random.Random(seed)
    for i in range(n): a=-math.pi*(.08+.84*i/(n-1))+.04*math.sin(t*1.6+i); leaf(c,x,y,a+R.uniform(-.06,.06),s*R.uniform(.75,1.1),s*.13,col if i%2 else mix(col,vein or col,.35),None)
def ground(c,y,col,ox=0,seed=3):
    c.move_to(-10,H+10); c.line_to(-10,y)
    for x in range(0,W+60,40): c.line_to(x,y+16*math.sin((x+ox)*.006+seed)+7*math.sin((x+ox)*.019))
    c.line_to(W+10,H+10); c.close_path(); c.set_source_rgb(*col); c.fill()
def rain(c,t,a,n=150,sp=2300,sl=.16,col=(1,1,1)):
    R=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
    for _ in range(n):
        x=R.uniform(-200,W+300); d=R.uniform(.5,1); y=(R.uniform(0,2200)+t*sp*d)%2200-150; l=110*d; c.move_to(x-y*sl,y); c.line_to(x-(y+l)*sl,y+l); c.set_line_width(1+3*d); c.set_source_rgba(*col,a*d); c.stroke()
def cloud(c,x,y,s,col,seed):
    R=random.Random(seed); c.set_source_rgb(*col)
    for i in range(9): c.arc(x+(i-4)*s*.42,y-R.uniform(0,.45)*s*(1-abs(i-4)/5),s*R.uniform(.36,.62),0,7); c.fill()
    c.rectangle(x-s*1.7,y-s*.05,s*3.4,s*.42); c.fill()
def electra(c,x,y,s,rot,t,col,win,wing,broken=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    def fus(a,b):
        c.save(); c.rectangle(a,-200,b-a,400); c.clip(); c.move_to(250,4); c.curve_to(240,-26,205,-32,170,-32); c.line_to(-170,-32); c.line_to(-245,-112); c.line_to(-285,-112); c.line_to(-262,-18); c.curve_to(-200,18,-120,30,-60,30); c.line_to(190,30); c.curve_to(225,30,248,20,250,4); c.close_path(); c.set_source_rgb(*col); c.fill()
        c.set_source_rgb(*win)
        for i in range(17): c.arc(-150+i*20,-9,5,0,7); c.fill()
        c.move_to(212,-19); c.line_to(231,-13); c.line_to(236,-5); c.line_to(212,-5); c.close_path(); c.fill(); c.restore()
    def props():
        c.move_to(35,14); c.line_to(-50,14); c.line_to(-110,78); c.line_to(-74,78); c.close_path(); c.set_source_rgb(*wing); c.fill()
        for ex,ey in((38,26),(8,56)): 
            c.save(); c.translate(ex,ey); c.scale(44,11); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*wing); c.fill(); c.save(); c.translate(ex+46,ey); c.scale(4,44*(.55+.45*abs(math.sin(t*37+ex)))); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(*wing,.8); c.fill()
    if not broken: fus(-400,400); props()
    else:
        k=broken; c.save(); c.translate(26*k,-10*k); c.rotate(.18*k); fus(-40,400); props(); c.restore(); c.save(); c.translate(-70*k,46*k); c.rotate(-.5*k); fus(-400,-40); c.restore()
    c.restore()
def bolt(c,x,y0,y1,seed,w,col):
    R=random.Random(seed); P=[(x,y0)]; n=9
    for i in range(1,n+1): P.append((x+R.uniform(-75,75)*(i<n),y0+(y1-y0)*i/n))
    for lw,a in((w*4,.22),(w,1)):
        c.set_line_join(C.LINE_JOIN_MITER); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_line_width(lw); c.set_source_rgba(*col,a); c.stroke()
    for j in(3,5,6):
        a=P[j]; d=R.choice((-1,1)); c.move_to(*a); c.line_to(a[0]+d*90,a[1]+70); c.line_to(a[0]+d*130,a[1]+170); c.set_line_width(w*.5); c.set_source_rgb(*col); c.stroke()
def seats(c,x,y,s,rot,t,who=True,hair=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    R1,R2=hx("C8452F"),hx("93302B")
    for i in(0,1,2):
        X=-82+i*82; c.set_source_rgb(*R1)
        c.move_to(X-34,10); c.line_to(X-34,-92); c.curve_to(X-34,-122,X+34,-122,X+34,-92); c.line_to(X+34,10); c.close_path(); c.fill(); c.rectangle(X-34,-20,68,12); c.set_source_rgb(*R2); c.fill()
    c.rectangle(-122,8,244,30); c.set_source_rgb(*R2); c.fill(); c.set_source_rgb(*INK)
    for X in(-100,100): c.move_to(X,38); c.line_to(X-8,66); c.set_line_width(8); c.stroke()
    if who:
        X=82; f=8*math.sin(t*9)
        c.set_source_rgb(*DRESS); c.move_to(X-18,-58); c.line_to(X+18,-58); c.line_to(X+25,20); c.line_to(X-25,20); c.close_path(); c.fill(); c.set_source_rgb(*INK)
        limb(c,X-10,18,.25,34,.1+f*.02,34,11,9); limb(c,X+11,18,-.1,34,.2-f*.02,34,11,9); limb(c,X-16,-52,-2.2-f*.02,27,-2.8,26,8.5); limb(c,X+16,-52,2.2+f*.02,27,2.8,26,8.5)
        c.arc(X,-80,15,0,7); c.fill(); c.set_source_rgb(*HAIR); c.arc(X,-84,16.5,math.pi*.93,math.pi*.07); c.close_path(); c.fill()
        for k in range(6):
            x0=X-13+k*5.2; w=5*math.sin(t*11+k*.9); l=24+5*(k%3); c.move_to(x0,-90); c.curve_to(x0+w,-100,x0-w+6,-90-l*.7,x0+w+12,-92-l); c.set_line_width(5.5); c.set_source_rgb(*HAIR); c.stroke()
        c.move_to(X-24,2); c.line_to(X+24,2); c.set_line_width(7); c.set_source_rgb(*hx("3B2A3A")); c.stroke()
    c.restore()
def water(c,y0,y1,a,b,t,ox=0,hi=CREAM):
    g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.rectangle(0,y0,W,y1-y0); c.set_source(g); c.fill(); R=random.Random(4); c.set_line_cap(C.LINE_CAP_ROUND)
    for _ in range(46):
        d=R.random(); y=y0+20+(y1-y0-30)*d; x=(R.uniform(0,1500)-ox*(.5+d)+30*math.sin(t+d*9))%1500-200; l=(40+190*d)*(.7+.3*math.sin(t*2+d*20)); c.move_to(x,y); c.line_to(x+l,y); c.set_line_width(2+6*d); c.set_source_rgba(*hi,.30); c.stroke()
def vines(c,seed,n,col,t,ox=0):
    R=random.Random(seed); c.set_source_rgb(*col)
    for i in range(n): x=(R.uniform(0,1400)-ox)%1400-150; l=R.uniform(120,330); w=10*math.sin(t*1.1+i); c.move_to(x,-5); c.curve_to(x+10,l*.5,x+w,l*.7,x+w*1.5,l); c.set_line_width(R.uniform(5,10)); c.stroke(); leaf(c,x+w*1.5,l,1.2,50,15,col)
def shaft(c,x,w,a,col=GOLD):
    c.move_to(x,-10); c.line_to(x+w,-10); c.line_to(x+w-260,1750); c.line_to(x-420,1750); c.close_path(); g=C.LinearGradient(0,0,0,1750); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.fill()
def flies(c,t,x,y,r,n,col):
    c.set_source_rgb(*col)
    for i in range(n): a=t*(2.2+i%5*.5)+i*2.4; q=r*(.45+.55*math.sin(i*1.7+t*.9)**2); X,Y=x+math.cos(a)*q,y+math.sin(a*1.3)*q*.8; c.arc(X,Y,4.5,0,7); c.fill(); c.move_to(X-9,Y-6); c.line_to(X,Y); c.line_to(X+9,Y-6); c.set_line_width(2.5); c.stroke()
G0,G1,G2,G3,G4=hx("0C2A2B"),hx("123F3A"),hx("1E5E4B"),hx("3C8A5F"),hx("8FBF7A")
def s1(c,t):
    sky(c,hx("2B1B45"),hx("E0654A"))
    for i in range(7):
        R=random.Random(i+2); s=R.uniform(90,230); y=(R.uniform(0,2500)-t*(500+s*5))%2500-300; cloud(c,R.uniform(0,W),y,s,mix(hx("4B2E5E"),hx("F0906A"),R.uniform(.1,.75)),i)
    c.set_line_cap(C.LINE_CAP_ROUND); R=random.Random(3)
    for i in range(44): x=R.uniform(0,W); d=R.uniform(.5,1); y=(R.uniform(0,2300)-t*2600*d)%2300-200; c.move_to(x,y); c.line_to(x,y+170*d); c.set_line_width(5*d); c.set_source_rgba(*CREAM,.35*d); c.stroke()
    canopy(c,5,1900-60*t,50,90,G1,G2)
    seats(c,560+26*math.sin(t*2.2),1190+16*math.sin(t*3.1),2.05,.30*math.sin(t*1.9)+.12,t)
    text(c,"Storia vera, dicembre 1971",90,272,42,CREAM,1,False)
    lines(c,[("Cade da",410,108,CREAM,-9,0),("3.000 metri.",525,108,CREAM,-9,0),("E si risveglia viva.",650,78,GOLD,1.2,0)],t)
def s2(c,t):
    sky(c,hx("2F8F9D"),hx("FBD79A")); sun(c,250,1130,150,hx("FFF3CF"))
    cloud(c,860-t*30,900,120,hx("F6E7C8"),3); cloud(c,200-t*22,1240,90,hx("FBEFD6"),5)
    electra(c,430+t*62,1040-t*6,1.35,-.04,t,hx("F9F0DC"),hx("2B4A5A"),hx("C9452F"))
    canopy(c,11,1500,60,120,hx("5FA06A"),hx("86BE7C"),t*40); canopy(c,12,1620,60,130,hx("2F7A58"),hx("4F9A68"),t*90); canopy(c,13,1780,60,150,G1,G2,t*170)
    lines(c,[("Juliane Koepcke,",390,90,INK,.1,0),("17 anni.",488,90,INK,.1,0),("Vola sul Perù la vigilia",620,66,hx("7A1F18"),1.2,0),("di Natale.",698,66,hx("7A1F18"),1.2,0)],t)
def s3(c,t):
    fl=max(0,1-abs(t-1.25)/.10)+.7*max(0,1-abs(t-1.48)/.08); k=io((t-1.5)/1.6)
    sky(c,mix(hx("120F2B"),CREAM,.55*min(1,fl)),mix(hx("4A3566"),CREAM,.6*min(1,fl)))
    for i,(x,y,s) in enumerate(((150,760,190),(900,820,230),(480,690,170),(1000,1420,210),(80,1480,240),(620,1580,260))): cloud(c,x-t*(26+i*5),y,s,mix((hx("2A2148"),hx("35295A"))[i%2],hx("C9B6E0"),.5*min(1,fl)),i+20)
    if 1.12<t<1.62: bolt(c,610,600,1120,7,15,hx("FFF6D0")); bolt(c,900,560,1500,4,8,hx("FFF6D0"))
    electra(c,520+t*16,1170+190*k*k,1.5,.05+.42*k,t,hx("E9DFCB"),hx("FFD98A") if t<1.2 else hx("3B2A4A"),hx("B23A2A"),k)
    if t>1.55:
        R=random.Random(2)
        for i in range(26): u=t-1.55; x=500+R.uniform(-90,90)+R.uniform(-240,240)*u; y=1170+R.uniform(-160,60)*u+260*u*u; c.save(); c.translate(x,y); c.rotate(u*6+i); c.rectangle(-9,-5,18,10); c.set_source_rgb(*(CREAM if i%2 else ROSE)); c.fill(); c.restore()
    rain(c,t,.45)
    lines(c,[("Un fulmine",400,96,CREAM,.1,0),("colpisce l’aereo.",505,96,CREAM,.1,0),("Si spezza in volo.",640,84,ROSE,1.6,0)],t)
def s4(c,t):
    sky(c,hx("6FB07A"),hx("CFE0A0")); trunks(c,41,9,46,hx("5F9E72"),t*6); trunks(c,42,6,80,G3,t*12,1600,hx("2F7553")); shaft(c,760,200,.55); shaft(c,480,90,.35)
    ground(c,1500,G2); seats(c,700,1445,1.45,-.20,t,False); fern(c,960,1560,190,t,G2,G3,4)
    up=io((t-.5)/.8); girl(c,360,1535,290,0,True,.02+.25*(1-up),arm=.35)
    ground(c,1600,G1,seed=5); fern(c,60,1700,330,t,G0,G1,2); fern(c,1040,1760,350,t,G0,G1,3); vines(c,4,7,G2,t)
    g=C.LinearGradient(0,200,0,900); g.add_color_stop_rgba(0,*hx('D8E6AE'),.80); g.add_color_stop_rgba(.65,*hx('D8E6AE'),.72); g.add_color_stop_rgba(1,*hx('D8E6AE'),0); c.rectangle(0,0,W,900); c.set_source(g); c.fill()
    days(c,1,t,INK,INK)
    lines(c,[("È l’unica superstite.",410,82,INK,.1,0),("Una clavicola rotta.",545,70,hx("8E2A20"),1.2,0),("Qualche caramella.",630,70,hx("8E2A20"),2.0,0)],t)
def s5(c,t):
    ox=t*95; sky(c,hx("2C7A66"),hx("F0D98C")); trunks(c,51,9,44,hx("4F9A78"),ox*.3); canopy(c,52,1330,50,90,hx("3E8A68"),hx("5FA878"),ox*.5); trunks(c,53,5,86,G2,ox*.7,1500,hx("184D40"))
    ground(c,1430,G2,ox); girl(c,430,1450,270,t*6.6,False,.14); water(c,1470,1700,hx("56B5B0"),hx("2A7E8A"),t,ox)
    ground(c,1690,G0,ox*1.4,7); 
    for i in range(4): fern(c,(i*430-ox*1.5)%1720-250,1760,250,t,G0,G1,i+5)
    vines(c,6,8,G1,t,ox)
    days(c,5,t,CREAM,CREAM,1)
    lines(c,[("La lezione del padre:",405,76,CREAM,.1,0),("segui l’acqua,",520,104,GOLD,.9,0),("troverai persone.",625,88,GOLD,1.5,0)],t)
def s6(c,t):
    ox=t*55; sky(c,hx("3A1B3F"),hx("E8744A")); sun(c,740,1120,150,GOLD); canopy(c,61,1330,60,100,hx("5B2A4A"),hx("7A3A52"),ox*.4); canopy(c,62,1400,50,110,hx("3A1D3C"),hx("552A48"),ox*.8)
    water(c,1440,H,hx("D9694A"),hx("3A1B3F"),t,ox,GOLD)
    y=1560+6*math.sin(t*3); c.save(); c.rectangle(0,0,W,y); c.clip(); girl(c,430,y+112,330,t*4.4,False,.2); c.restore()
    for i in range(3): u=(t*.7+i/3)%1; c.save(); c.translate(440,y); c.scale(60+190*u,9+26*u); c.arc(0,0,1,0,7); c.restore(); c.set_line_width(5); c.set_source_rgba(*CREAM,.7*(1-u)); c.stroke()
    flies(c,t,470,1330,190,16,INK); fern(c,40,1830,330,t,hx("1F0F24"),hx("3A1D3C"),2); fern(c,1060,1850,360,t,hx("1F0F24"),hx("3A1D3C"),8)
    days(c,8,t,GOLD,CREAM,5)
    lines(c,[("Cammina, guada, nuota.",405,74,CREAM,.1,0),("Gli insetti",530,96,ROSE,1.3,0),("non le danno tregua.",625,76,ROSE,1.3,0)],t)
def boat(c,x,y,s,col,t,eng=True):
    c.save(); c.translate(x,y+5*math.sin(t*2)); c.scale(s,s); c.rotate(.012*math.sin(t*2)); c.move_to(-172,-34); c.curve_to(-60,-22,90,-24,205,-58); c.curve_to(170,0,120,24,60,26); c.line_to(-130,26); c.curve_to(-160,22,-168,0,-172,-34); c.close_path(); c.set_source_rgb(*col); c.fill(); c.move_to(-168,-12); c.curve_to(-60,0,90,-2,188,-30); c.curve_to(150,8,120,24,60,26); c.line_to(-130,26); c.curve_to(-156,22,-164,8,-168,-12); c.close_path(); c.set_source_rgba(*INK,.22); c.fill()
    if eng: c.rectangle(-188,-70,28,44); c.set_source_rgb(*INK); c.fill(); c.move_to(-178,-24); c.line_to(-182,18); c.set_line_width(7); c.stroke()
    c.restore()
def hut(c,x,y,s,light=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(*hx("4A2A22"))
    for X in(-110,-40,40,110): c.rectangle(X-6,-60,12,70); c.fill()
    c.rectangle(-135,-70,270,16); c.fill(); c.rectangle(-112,-170,224,102); c.set_source_rgb(*hx("7A4630")); c.fill(); c.rectangle(-38,-150,76,82); c.set_source_rgb(*mix(hx("2A1518"),GOLD,light)); c.fill()
    c.move_to(-175,-150); c.line_to(-40,-262); c.line_to(60,-262); c.line_to(175,-150); c.close_path(); c.set_source_rgb(*hx("E0B060")); c.fill(); c.move_to(60,-262); c.line_to(175,-150); c.line_to(30,-150); c.close_path(); c.set_source_rgb(*hx("BF8A42")); c.fill(); c.restore()
def s7(c,t):
    sky(c,hx("F2B866"),hx("FBE7B4")); canopy(c,71,1230,60,100,hx("9DBB72"),hx("BBD086")); canopy(c,72,1330,50,110,G3,hx("5FA878")); ground(c,1440,G2); hut(c,730,1455,1.35); fern(c,990,1470,170,t,G1,G2,3)
    x=130+min(t,1.9)*110; girl(c,x,1462,250,t*6.2,t>1.9,.12); water(c,1500,H,hx("56B5B0"),hx("1F6674"),t); boat(c,330,1640,1.5,hx("B4452F"),t)
    fern(c,1050,1840,330,t,G0,G1,6)
    days(c,9,t,hx("9C2A1C"),INK)
    lines(c,[("Una barca.",410,100,INK,.1,0),("Una capanna.",515,100,INK,.8,0),("Dentro, nessuno.",650,72,hx("9C2A1C"),1.8,0)],t)
def worker(c,x,y,s,t,arm=None):
    c.save(); c.translate(x,y); c.scale(-s/200,s/200); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*INK); limb(c,0,-92,-.1,46,-.1,46,17,12); limb(c,0,-92,.12,46,.12,46,17,12); c.set_source_rgb(*hx("2F6E8A")); c.move_to(0,-92); c.line_to(2,-146); c.set_line_width(34); c.stroke(); c.set_source_rgb(*INK); limb(c,0,-146,-.15,30,-.05,30,11); limb(c,4,-146,arm or .2,30,(arm or .2)+.2,30,11); c.arc(4,-178,15,0,7); c.fill(); c.save(); c.translate(4,-186); c.scale(33,6); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*GOLD); c.fill(); c.arc(4,-187,15,math.pi,0); c.fill(); c.restore()
def s8(c,t):
    sky(c,hx("3A9AA0"),hx("FBE0A0")); sun(c,800,1010,130,hx("FFF3CF")); canopy(c,81,1290,60,100,hx("6FB080"),hx("95CB92")); canopy(c,82,1380,50,110,G3,hx("5FA878")); ground(c,1470,G2); hut(c,180,1480,1.2,.7)
    girl(c,420,1492,270,0,True,.05,arm=.3+.15*math.sin(t*4)); e=io(t/1.5)
    for i,x in enumerate((640,790,930)): worker(c,x+260*(1-e),1496,290+(-14,8,-4)[i],t,1.5+.1*math.sin(t*5) if i==0 else None)
    water(c,1530,H,hx("56B5B0"),hx("1F6674"),t); boat(c,760,1680,1.4,hx("E0B060"),t); fern(c,30,1840,320,t,G0,G1,6)
    days(c,11,t,hx("8E2A20"),INK,9)
    lines(c,[("Arrivano dei boscaioli.",405,78,INK,.3,0),("È salva.",560,130,hx("8E2A20"),1.6,0)],t)
def s9(c,t):
    sky(c,hx("F3DDB0"),hx("EBCB90")); u=min(1,t/2.9); y=820+560*u
    c.set_line_width(5); c.set_source_rgba(*hx("B4321F"),.5); c.set_dash([4,20]); c.set_line_cap(C.LINE_CAP_ROUND); n=int(60*u)
    for i in range(n+1):
        q=i/60; X=540+150*math.sin(q*12); Y=760+560*q; (c.line_to if i else c.move_to)(X,Y)
    c.stroke(); c.set_dash([])
    for s in(-1,1):
        for k in range(3): Y=1250-k*130-(t*150)%130; c.move_to(540+s*370-28,Y+30); c.line_to(540+s*370,Y); c.line_to(540+s*370+28,Y+30); c.set_line_width(11); c.set_source_rgba(*hx("2F8F9D"),.75*(1-k*.22)); c.stroke()
    seats(c,540+150*math.sin(u*12),y,1.25,.5*math.sin(t*7),t)
    d=18*io((t-2.7)/.3); canopy(c,91,1560+d,50,100,hx("7FB27A"),hx("A3CC90")); canopy(c,92,1650+d,50,120,G3,hx("5FA878")); canopy(c,93,1790,50,140,G2,G3)
    lines(c,[("Perché è viva? Forse i sedili",390,62,INK,.1,0),("hanno frenato la caduta",470,68,hx("9C2A1C"),.6,0),("e gli alberi l’urto.",552,68,hx("1E5E4B"),1.5,0)],t)
def s10(c,t):
    sky(c,hx("10243F"),hx("3F7A78")); c.arc(790,960,125,0,7); c.set_source_rgb(*CREAM); c.fill(); c.arc(790,960,160,0,7); c.set_source_rgba(*CREAM,.14); c.fill()
    canopy(c,101,1330,60,100,hx("1F5560"),hx("2C6B70"),t*8); trunks(c,103,5,80,hx("123A46"),t*14,1600,hx("0D2C38")); ground(c,1540,hx("0E2B36"))
    for i in range(9): q=t*.35+i*.11; bat(c,(140+i*130+t*70+60*math.sin(t*1.7+i*2))%1200-60,880+i%4*95+40*math.sin(t*2.3+i),1.0+.22*(i%4),t+i*.23)
    x,y=360+72,1560-222; g=C.RadialGradient(x+20,y+22,0,x+20,y+22,330); g.add_color_stop_rgba(0,*GOLD,.65); g.add_color_stop_rgba(1,*GOLD,0); c.arc(x+20,y+22,330,0,7); c.set_source(g); c.fill()
    girl(c,360,1560,300,0,True,.0,dress=hx("D9C79A"),arm=1.45)
    c.rectangle(x+4,y+4,30,44); c.set_source_rgb(*GOLD); c.fill(); c.rectangle(x,y-4,38,9); c.set_source_rgb(*INK); c.fill()
    fern(c,30,1800,330,t,hx("081D26"),hx("123A46"),2); fern(c,1050,1820,340,t,hx("081D26"),hx("123A46"),3)
    lines(c,[("È diventata biologa.",400,84,CREAM,.1,0),("È tornata nella giungla",530,76,GOLD,1.2,0),("a studiare i pipistrelli.",625,72,GOLD,1.2,0)],t)
def s11(c,t):
    ox=t*70; sky(c,hx("2C7A66"),hx("F7C56A")); sun(c,540,1130,220,hx("FFE3A3")); canopy(c,111,1350,60,100,hx("3E8A68"),hx("5FA878"),ox*.4); ground(c,1480,G1,ox); girl(c,430,1500,230,t*6.2,False,.12); water(c,1520,1730,hx("E0A860"),hx("2A7E8A"),t,ox,CREAM); ground(c,1720,G0,ox*1.3,7)
    for i in range(4): fern(c,(i*430-ox*1.5)%1720-250,1790,240,t,G0,G1,i+5)
    lines(c,[("Tu avresti",395,94,CREAM,.1,0),("seguito l’acqua",495,94,CREAM,.1,0),("o aspettato aiuto?",595,94,INK,.1,0)],t)
    a=ease((t-1.6)/.3); text(c,"Usciti Vivi",90,735+20*(1-a),64,CREAM,a); text(c,"Seguici: la storia completa è nel post.",90,795+20*(1-a),42,INK,a,False)
SC=[(s1,3.2),(s2,3.6),(s3,3.7),(s4,4.0),(s5,3.8),(s6,3.6),(s7,3.7),(s8,3.5),(s9,3.9),(s10,3.8),(s11,4.5)]
ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))]; TOT=sum(d for _,d in SC); ST2,TOT2=ST,TOT
GP,GN=B.GP,B.GN
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); i=max(j for j in range(len(SC)) if ST[j]<=t+1e-6); lt=t-ST[i]
    if i and lt<.34:
        SC[i-1][0](c,t-ST[i-1]); u=io(lt/.34); y=H+200-(H+460)*u; c.save(); c.move_to(-5,H+5); c.line_to(-5,y+60)
        for k in range(7): x=k*180; c.curve_to(x+10,y-70-30*(k%2),x+150,y-80+20*(k%3),x+180,y+40+25*(k%2))
        c.line_to(W+200,H+5); c.close_path(); c.clip(); c.new_path(); SC[i][0](c,lt); c.restore()
    else: SC[i][0](c,lt)
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; return cv2.subtract(cv2.add(a,GP),GN)
if __name__=="__main__":
    if sys.argv[1]=="still": cv2.imwrite(sys.argv[2],cv2.hconcat([cv2.resize(frame(ST[int(x.split(':')[0])-1]+float(x.split(':')[1])),(540,960),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]))
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 18 -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 {out}".split(),stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n/30).tobytes())
        p.stdin.close(); sys.exit(p.wait())
