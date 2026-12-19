from lib import *
I0,I1,I2,I3,I4=hx("F3F7F4"),hx("CFE3E6"),hx("9CC4CF"),hx("5C93A8"),hx("2C5F78"); DK=hx("17324A"); WD=hx("6A4430"); WD2=hx("4A2E26"); JK=(hx("8A5A34"),hx("3A5A6E"),hx("A0522D"),hx("5A6A4A"),hx("7A3A34")); RDT=hx("8E2A20")
def man2(c,x,y,s,i,**k): stand(c,x,y,s,JK[i%5],hx("22303C"),hx("D0986F"),"wool",hatc=(RED,hx("E0A63E"),hx("2F7E98"),hx("F0E4CC"))[i%4],**k)
def ice(c,y,seed,col=I0,sh=I1,amp=34):
    ridge(c,y,seed,amp*.35,140,col,amp*.6); R=random.Random(seed+9)
    for i in range(7):
        x=R.uniform(-40,W); yy=y+R.uniform(60,420); w=R.uniform(90,260); poly(c,[(x,yy),(x+w*.4,yy-R.uniform(16,40)),(x+w,yy+6),(x+w*.6,yy+18)],sh)
def mount(c,y,seed,A,n,col,snow):
    R=random.Random(seed); P=[(-40,y)]; x=-40
    for i in range(n): x+=W/n*R.uniform(.8,1.15); P.append((x,y-A*(R.uniform(.55,1) if i%2==0 else R.uniform(.1,.35))))
    P.append((W+80,y)); poly(c,[(-40,H+10)]+P+[(W+80,H+10)],col)
    for i in range(1,len(P)-1):
        if P[i][1]<P[i-1][1] and P[i][1]<P[i+1][1]:
            p=P[i]; f=.42; a=(p[0]+(P[i-1][0]-p[0])*f,p[1]+(P[i-1][1]-p[1])*f); b=(p[0]+(P[i+1][0]-p[0])*f,p[1]+(P[i+1][1]-p[1])*f); d=b[0]-a[0]; poly(c,[p,b,(b[0]-d*.22,b[1]-24),(b[0]-d*.42,b[1]+26),(b[0]-d*.7,b[1]-16),a],snow)
def snow(c,t,n=130,sp=260,wind=-160,a=.9):
    R=random.Random(7)
    for i in range(n): d=R.uniform(.4,1); c.arc((R.uniform(0,W)+t*wind*d)%W,(R.uniform(0,H)+t*sp*d)%H,2+5*d,0,7); c.set_source_rgba(1,1,1,a*d); c.fill()
def tall(c,x,y,s,rot,sail=0):
    """tre alberi; y=galleggiamento"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*WD2); c.set_line_width(11)
    for X,h in((-180,400),(-20,470),(140,430)): c.move_to(X,-60); c.line_to(X,-h); c.stroke()
    c.set_line_width(7); 
    for X,hs in((140,(160,250,340)),(-20,(170,270,370)) ):
        for k,hh in enumerate(hs):
            w=92-18*k; c.move_to(X-w,-hh-40); c.line_to(X+w,-hh-40); c.stroke(); 
            if sail: c.save(); c.move_to(X-w+6,-hh-38); c.line_to(X+w-6,-hh-38); c.curve_to(X+w+4,-hh,X+w,-hh+20,X+w-4,-hh+34); c.line_to(X-w+4,-hh+34); c.close_path(); c.set_source_rgb(*hx("F4E6C8")); c.fill(); c.restore(); c.set_source_rgb(*WD2)
    c.move_to(-180,-120); c.line_to(-290,-170); c.stroke(); c.move_to(240,-84); c.line_to(372,-150); c.stroke(); c.set_line_width(2.6); c.set_source_rgba(*WD2,.8)
    for a,b in(((372,-150),(140,-430)),((140,-430),(-20,-470)),((-20,-470),(-180,-400)),((-180,-400),(-290,-80)),((240,-84),(140,-300))): c.move_to(*a); c.line_to(*b); c.stroke()
    c.rectangle(-70,-160,44,80); c.set_source_rgb(*hx("22303C")); c.fill(); c.rectangle(-70,-146,44,14); c.set_source_rgb(*CREAM); c.fill()
    c.move_to(-300,-86); c.line_to(260,-76); c.line_to(300,-96); c.curve_to(286,-20,262,26,236,56); c.line_to(-250,56); c.curve_to(-284,30,-296,-30,-300,-86); c.close_path(); c.set_source_rgb(*hx("22303C")); c.fill(); c.rectangle(-296,-64,578,9); c.set_source_rgb(*hx("E0A63E")); c.fill(); c.restore()
def skiff(c,x,y,s,rot,t,n=6,sail=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_width(9); c.set_source_rgb(*WD2)
    if sail: c.move_to(10,-20); c.line_to(10,-270); c.stroke(); poly(c,[(2,-262),(2,-70),(-118,-62)],hx("F4E6C8")); poly(c,[(18,-250),(18,-70),(112,-62)],hx("E3CFA8"))
    for i in range(n): X=-120+i*240/max(1,n-1); person(c,X,-14,78,hx("D0986F"),JK[i%5],.05*math.sin(t*3+i)); c.arc(X+2,-14-.78*66,11,math.pi,0); c.set_source_rgb(*(RED,hx("E0A63E"),hx("2F7E98"))[i%3]); c.fill()
    c.move_to(-196,-46); c.curve_to(-90,-18,90,-18,196,-46); c.curve_to(176,10,140,36,100,38); c.line_to(-100,38); c.curve_to(-140,36,-176,10,-196,-46); c.close_path(); c.set_source_rgb(*hx("E9DDC4")); c.fill(); c.move_to(-188,-24); c.curve_to(-90,2,90,2,188,-24); c.curve_to(170,14,138,36,100,38); c.line_to(-100,38); c.curve_to(-138,36,-170,14,-188,-24); c.close_path(); c.set_source_rgb(*hx("B99A6A")); c.fill(); c.restore()
def tent(c,x,y,s,lit=0):
    if lit: glow(c,x,y-60*s,190*s,GOLD,.5)
    poly(c,[(x-120*s,y),(x-20*s,y-150*s),(x+120*s,y)],hx("D9B98A")); poly(c,[(x-20*s,y-150*s),(x+120*s,y),(x+50*s,y)],hx("B48A5A")); poly(c,[(x-56*s,y),(x-22*s,y-96*s),(x+6*s,y)],GOLD if lit else WD2)
def s1(c,t):
    sky(c,hx("E8805A"),hx("F9DDB0")); sun(c,820,950,90,hx("FFF3CF")); mount(c,1180,3,150,9,I3,I1); tall(c,600,1270,.82,-.13); ice(c,1270,4); ice(c,1500,8,I1,I2); 
    for i in range(8): man2(c,430+i*66,1530+(i%3)*26,180,i)
    ridge(c,1700,12,8,150,I2,14); snow(c,t,60,160); text(c,"Storia vera, Antartide 1915",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("4F9FB0"),hx("F4E3BC")); sun(c,830,900,80,hx("FFF3CF")); mount(c,1200,5,120,9,I3,I1); u=io(t/1.6); sea(c,1290,t,2,6,140,1,I4); tall(c,500+30*u,1330,.95,.01*math.sin(t*2)*(1-u),1-(t>1.9)); 
    for k,(y,w) in enumerate(((1330,1),(1480,-1),(1640,1),(1780,-1))):
        for j in(-1,1): X=540+j*(760-250*u)+w*30; poly(c,[(X-430,y+130),(X-400,y+10),(X-180,y-24),(X+60,y+4),(X+300,y-14),(X+420,y+20),(X+440,y+140)],I0 if k%2==0 else I1)
    if t>1.2: ice(c,1380,6); ice(c,1600,9,I1,I2)
def s3(c,t):
    sky(c,hx("24486A"),hx("B7CBD0")); mount(c,1150,8,130,8,I4,I2); u=io(t/3); c.save(); c.rectangle(0,0,W,1330); c.clip(); tall(c,560,1320+250*u,.95,-.10-.28*u); c.restore(); ice(c,1310,5); c.move_to(250,1345); c.curve_to(350,1290,760,1290,850,1345); c.curve_to(760,1400,350,1400,250,1345); c.close_path(); c.save(); c.clip_preserve(); c.set_source_rgb(*DK); c.fill(); tall(c,560,1320+250*u,.95,-.10-.28*u); c.rectangle(0,1346,W,90); c.set_source_rgb(*DK); c.fill(); c.restore(); c.new_path(); ice(c,1520,11,I1,I2)
    for i in range(6): man2(c,120+i*88,1610+(i%2)*24,220,i)
    snow(c,t,120,300,-240)
def s4(c,t):
    sky(c,hx("0F1E3E"),hx("3F6A88")); stars(c,t,130,1050); c.arc(830,900,62,0,7); c.set_source_rgb(*hx("F0EBDA")); c.fill(); mount(c,1230,11,120,9,hx("2A4A68"),hx("6A93A8")); ridge(c,1330,4,9,150,hx("8FB6C4"),16)
    for x,y,s in((200,1440,.9),(880,1430,.85),(540,1500,1.15)): tent(c,x,y,s,1)
    ridge(c,1530,7,8,160,hx("6E9BB0"),12); skiff(c,800,1650,.8,-.06,t,0,0)
    for i,x in enumerate((130,230,350)): man2(c,x,1660+(i%2)*14,230,i)
    ridge(c,1690,13,10,170,hx("4A7A94"),12); snow(c,t,90,130,-60,.7)
def s5(c,t):
    sky(c,hx("5C93A8"),hx("E6E6D2")); mount(c,1330,21,470,5,hx("33475A"),I0); sea(c,1330,t,2,14,130,1.4,I4,I3); 
    for i,(x,y,s,sd) in enumerate(((250,1440,.62,1),(800,1500,.72,2),(440,1620,.95,3))): yy,r=ride(x,t,y,sd,18,160,1.6); sea(c,y+30,t,sd,18,160,1.6,(hx("25536C"),hx("1F475F"),hx("183A50"))[i],None,.3); skiff(c,x+14*t,yy+2,s,r*.6,t,6,1); 
    sea(c,1700,t,5,24,180,1.5,DK,None,.4)
    for x,y,s in((930,1660,1),(90,1780,1.3)): poly(c,[(x-110*s,y+40*s),(x-70*s,y-30*s),(x,y-60*s),(x+60*s,y-20*s),(x+110*s,y+40*s)],I0); poly(c,[(x,y-60*s),(x+60*s,y-20*s),(x+110*s,y+40*s),(x+20*s,y+40*s)],I2)
def s6(c,t):
    sky(c,hx("E59A62"),hx("F9E3B4")); sun(c,250,1010,90,hx("FFF3CF")); sea(c,1180,t,1,10,130,1.2,I3,hx("8FC0CC")); yy,r=ride(560,t,1290,2,20,170,1.5); skiff(c,480+60*t,yy,.95,r*.6-.03,t,6,1); sea(c,1320,t,2,20,170,1.5,I4,None,.4); ridge(c,1530,6,14,180,hx("55606A"),20); ridge(c,1620,9,12,160,hx("3C4650"),16)
    for i in range(11): man2(c,60+i*96,1690+(i%3)*30,250,i,arms=(2.6+.3*math.sin(t*6+i),-.2) if i%2==0 else (.12,-.12))
    ridge(c,1760,12,10,150,hx("2A323C"),16)
def s7(c,t):
    sky(c,hx("1A2F4A"),hx("7FA0AC")); cloud(c,250,900,130,hx("3F5A70"),3); cloud(c,820,860,150,hx("35506A"),5); sea(c,1180,t,1,70,210,1.9,hx("3F7288"),hx("5C93A8")); yy,r=ride(540,t,1330,2,95,230,2.2); skiff(c,540,yy-6,.95,r,t,6,1); sea(c,1370,t,2,95,230,2.2,hx("2C5F78"),None,.5); sea(c,1600,t,4,80,260,2.0,DK,None,.6); rain(c,t,.4,120)
def s8(c,t):
    sky(c,hx("3A6A90"),hx("F6D7A8")); mount(c,1260,31,400,5,I4,I1); mount(c,1440,17,330,4,hx("3C5F78"),I0); sl=.16; c.save(); c.translate(540,1540); c.rotate(-sl); c.rectangle(-900,0,1900,900); c.set_source_rgb(*I0); c.fill(); R=random.Random(3)
    for i in range(14): X=(R.uniform(0,1600)-t*110)%1600-800; c.rectangle(X,R.uniform(30,330),R.uniform(60,200),8); c.set_source_rgb(*I2); c.fill()
    c.set_line_width(5); c.set_source_rgb(*WD2); c.move_to(-230,-110); c.curve_to(-120,-70,-80,-70,20,-110); c.curve_to(120,-70,160,-70,250,-110); c.stroke()
    for i,X in enumerate((-230,10,250)): man2(c,X,6,270,i,ph=t*5.2+i*1.3,lean=.2)
    c.restore(); snow(c,t,120,260,-300)
def tug(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i in range(6): u=(t*.35+i/6)%1; c.arc(-10-190*u,-250-110*u,22+56*u,0,7); c.set_source_rgba(*hx("5A6470"),.6*(1-u)); c.fill()
    c.rectangle(-34,-236,52,120); c.set_source_rgb(*hx("E0A63E")); c.fill(); c.rectangle(-34,-236,52,24); c.set_source_rgb(*INK); c.fill(); c.rectangle(40,-190,110,110); c.set_source_rgb(*hx("F5EBD6")); c.fill(); c.rectangle(30,-200,130,14); c.set_source_rgb(*WD); c.fill(); [(c.rectangle(52+i*32,-172,20,26),c.set_source_rgb(*DK),c.fill()) for i in range(3)]; c.rectangle(-150,-116,320,50); c.set_source_rgb(*hx("F5EBD6")); c.fill(); c.set_line_width(7); c.set_source_rgb(*WD2); c.move_to(190,-70); c.line_to(190,-300); c.stroke()
    c.move_to(-250,-76); c.line_to(230,-76); c.line_to(290,-112); c.curve_to(276,-20,250,30,230,56); c.line_to(-220,56); c.curve_to(-246,20,-252,-30,-250,-76); c.close_path(); c.set_source_rgb(*hx("22303C")); c.fill(); c.rectangle(-236,28,474,28); c.set_source_rgb(*RDD); c.fill(); c.restore()
def s9(c,t):
    sky(c,hx("4F9FB0"),hx("F9E6B8")); sun(c,250,960,90,hx("FFF3CF")); sea(c,1230,t,1,10,130,1.2,I3,hx("8FC0CC")); yy,_=ride(700,t,1320,2,14,170,1.3); tug(c,900-70*t,yy,.95,t) ; sea(c,1350,t,2,14,170,1.3,I4,None,.4); ridge(c,1540,6,14,180,hx("55606A"),20)
    for i in range(10): man2(c,70+i*104,1670+(i%3)*28,255,i,arms=(2.7+.3*math.sin(t*8+i),-2.6-.3*math.sin(t*7+i)))
    ridge(c,1740,12,10,150,hx("2A323C"),16)
def s10(c,t):
    sky(c,hx("E8613A"),hx("FBD68C")); sun(c,540,1140,220,hx("FFE9B0")); mount(c,1260,13,170,8,I4,I1); ridge(c,1300,6,14,200,I2,16); n=0
    for y,s,m in((1420,190,9),(1520,225,10),(1650,270,9)):
        for i in range(m):
            if n/28<io(t/1.3)+.02: man2(c,W/2+(i-(m-1)/2)*(s*.5),y+6*abs(math.sin(t*5+n)),s,n,arms=(2.6,-2.6) if n%3==0 else (.12,-.12))
            n+=1
    ridge(c,1665,4,8,160,I0,14); ridge(c,1790,7,10,200,I1,14)
def s11(c,t):
    sky(c,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1020,110,hx("FFF3CF")); sea(c,1170,t,1,10,130,1.2,I3,hx("8FC0CC")); yy,r=ride(680,t,1270,2,16,170,1.4); skiff(c,680,yy,.7,r*.6,t,6,1); sea(c,1290,t,2,16,170,1.4,I4,None,.4); ridge(c,1480,6,12,180,hx("55606A"),18)
    for i in range(4): man2(c,150+i*110,1580+(i%2)*20,270,i)
    ridge(c,1620,12,10,150,hx("2A323C"),16); brand(c,t)
TL=[(s1,1,0,[[("28 uomini",400,118,CREAM)],[("senza nave,",520,110,CREAM),("tra i ghiacci.",635,110,CREAM)]],None,.2),
(s2,1,0,[[("Gennaio 1915.",400,100,INK)],[("Il ghiaccio blocca la nave.",500,72,RDT)]],None,.2),
(s3,1,0,[[("Dieci mesi dopo",400,98,CREAM),("la nave affonda.",510,96,ROSE)]],None,.7),
(s4,1,0,[[("Vivono sul ghiaccio",400,90,CREAM),("per oltre cinque mesi.",505,82,GOLD)]],None,.2),
(s5,1,0,[[("Poi in barca, fino",400,94,INK),("a un’isola deserta.",505,94,RDT)]],None,.3),
(s6,1,0,[[("In sei ripartono",400,102,INK),("a cercare aiuto.",510,102,RDT)]],None,.3),
(s7,1,0,[[("1.300 chilometri",400,102,CREAM),("in una scialuppa.",510,96,GOLD)]],None,.8),
(s8,1,0,[[("Poi a piedi sui monti,",400,84,CREAM),("per 36 ore.",505,100,GOLD)]],None,.4),
(s9,1,0,[[("Tre tentativi falliti.",400,86,INK)],[("Al quarto, la nave arriva.",500,74,RDT)]],None,.4),
(s10,1,0,[[("Tutti e 28.",400,120,CREAM)],[("Vivi.",530,130,INK)]],None,1.0),
(s11,1,0,[[("Tu saresti partito",400,96,INK),("o rimasto sull’isola?",505,84,RDT)]],4.6,0)]
def WIPE(c,y):
    R=random.Random(6); x=0
    while x<W+30: c.line_to(x,y+R.uniform(-90,50)); x+=R.uniform(60,150)
AU=dict(amb='wind',boom=(2,.3),sea=(4,5,6,8),hits=[(8,.5,'horn')],maj=(8,9,10),still=(3,))

HOOK=1; addhook(TL,s3,2.2,['La nave affonda', 'nel ghiaccio.', 'Sono in 28.'],1.2,1300)
