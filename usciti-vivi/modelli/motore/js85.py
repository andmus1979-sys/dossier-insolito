from s16 import *
NV=hx("2A3A52"); RO=hx("E0A63E")
def climber(c,x,y,s,i,**k): stand(c,x,y,s,(hx("C8452F"),hx("2F6E8A"))[i],hx("22303C"),hx("D9A07A"),"helmet",hatc=(hx("F2B83A"),CREAM)[i],pack=hx("5A4A3A"),**k)
def peak(c,t,a=hx("3A6A90"),b=hx("F6D7A8"),night=0):
    sky(c,a,b); mount(c,1500,7,800,3,hx("4A6A80") if not night else hx("2A3A52"),I0)
def rope(c,P,col=RO,w=6): c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_line_width(w); c.set_source_rgb(*col); c.stroke()
def hang(c,x,y,s,t,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot+.08*math.sin(t*1.7)); climber(c,0,s,s,1,arms=(2.8,-2.8)); c.restore()
def s0(c,t):
    sky(c,hx("1A2436"),hx("5A6A80")); poly(c,[(-20,-10),(620,-10),(560,700),(640,1100),(560,1150),(-20,1150)],hx("3A4A5E")); poly(c,[(-20,1100),(560,1100),(640,1150),(-20,1180)],I0)
    rope(c,[(560,1110),(700+10*math.sin(t*1.7),1500)]); hang(c,700+10*math.sin(t*1.7),1480,300,t); ridge(c,1880,4,20,200,hx("1A2436")); snow(c,t,220,300,-420)
def s1(c,t):
    peak(c,t); sun(c,850,900,80,hx("FFF3CF")); mount(c,1650,15,330,6,hx("2F4F66"),I1); ice(c,1700,4); text(c,"Storia vera, Perù 1985",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("3A8FA0"),hx("F6E3B4")); sun(c,250,920,80,hx("FFF3CF")); poly(c,[(-40,1930),(540,1180),(1120,1930)],I0); poly(c,[(540,1180),(1120,1930),(760,1930)],I1)
    climber(c,470,1265,230,0,arms=(2.7,-.2)); climber(c,640,1310,230,1,arms=(.1,-2.7)); rope(c,[(500,1180),(560,1240),(610,1220)]); snow(c,t,40,120)
def s3(c,t):
    sky(c,hx("5C7A92"),hx("D6DEDC")); poly(c,[(-40,1930),(-40,1100),(700,1500),(1120,1700),(1120,1930)],I0); u=io(t/1.2); c.save(); c.translate(380+80*u,1260+190*u); c.rotate(1.3*u); climber(c,0,0,240,1,arms=(2.2,-2.6)); c.restore()
    R=random.Random(2)
    for i in range(16): c.arc(420+R.uniform(-90,90)+60*u,1300+R.uniform(-60,60)+180*u,R.uniform(8,20),0,7); c.set_source_rgba(1,1,1,.8*u); c.fill()
    snow(c,t,80,200)
def s4(c,t):
    sky(c,hx("4A6A80"),hx("C9D3D6")); poly(c,[(-40,1930),(-40,900),(1120,1700),(1120,1930)],I0); poly(c,[(-40,900),(1120,1700),(1120,1760),(-40,980)],I1); climber(c,200,1110,220,0,arms=(1.2,-1.4)); L=80+440*io(t/2.4); x=200+L*.82; y=1030+L*.57; rope(c,[(240,1030),(x,y)]); c.save(); c.translate(x,y+20); c.rotate(.7); climber(c,0,180,180,1,arms=(2.8,-2.4)); c.restore(); snow(c,t,140,240,-200)
def s5(c,t):
    s0(c,t)
def s6(c,t):
    sky(c,hx("1A2436"),hx("5A6A80")); poly(c,[(-40,1930),(-40,1000),(1120,1500),(1120,1930)],I0); c.save(); c.translate(420,1180); c.rotate(.35); climber(c,0,0,300,0,arms=(1.7+.12*math.sin(t*14),1.9+.12*math.sin(t*13)),lean=.5); c.restore(); rope(c,[(540,1060),(1120,1300)]); snow(c,t,240,320,-460)
def s7(c,t):
    c.set_source_rgb(*hx("1A2436")); c.paint(); u=io((t-.6)/.2); rope(c,[(-20,1300),(540-20*u,1300+40*u)],RO,26); rope(c,[(540+20*u,1300+300*u*u),(1120,1300+300*u*u)],RO,26)
    c.save(); c.translate(560,1140); c.rotate(-.5+.5*u); c.rectangle(-20,0,40,90); c.set_source_rgb(*hx("3A2A22")); c.fill(); poly(c,[(-16,0),(16,0),(10,-200),(0,-240),(-10,-200)],hx("C9CED6")); c.restore(); snow(c,t,200,300,-400)
def s8(c,t):
    c.set_source_rgb(*hx("0E1A28")); c.paint(); poly(c,[(-20,-10),(380,-10),(300,700),(420,1300),(260,1940),(-20,1940)],hx("5C86A0")); poly(c,[(1100,-10),(700,-10),(780,700),(640,1300),(820,1940),(1100,1940)],hx("4A7590")); glow(c,540,600,300,hx("CFE8F0"),.4)
    u=io(t/1.4); c.save(); c.translate(540,600+800*u); c.rotate(2*u); climber(c,0,0,200,1,arms=(2.6,-2.6)); c.restore(); rope(c,[(540,600+800*u-160),(560,600+800*u-500)]); snow(c,t,40,120)
def s9(c,t):
    c.set_source_rgb(*hx("0E1A28")); c.paint(); poly(c,[(-20,-10),(380,-10),(300,700),(420,1300),(260,1940),(-20,1940)],hx("5C86A0")); poly(c,[(1100,-10),(700,-10),(780,700),(640,1300),(820,1940),(1100,1940)],hx("4A7590")); glow(c,560,900,420,hx("FFF3CF"),.7)
    c.save(); c.translate(540,1500-260*io(t/2.6)); c.rotate(-.3); climber(c,0,0,220,1,arms=(2.6+.3*math.sin(t*5),-2.4)); c.restore()
def s10(c,t):
    sky(c,hx("4F9FB0"),hx("F6E3C4")); mount(c,1200,7,400,4,hx("6A8FA4"),I0); ridge(c,1340,4,10,180,hx("9A8A78"),40); ridge(c,1480,8,12,160,hx("7A6A5A"),50); c.save(); c.translate(200+90*t,1630); c.rotate(-1.35); climber(c,0,0,220,1,arms=(.6+.4*math.sin(t*4),-.6-.4*math.sin(t*4+1))); c.restore(); ridge(c,1680,12,10,170,hx("5A4A3A"),40); days(c,int(1+2*io(t/2)),t,GOLD,CREAM,1,3)
def s11(c,t):
    sky(c,hx("0F1E3E"),hx("3F6A88")); stars(c,t,150,1050); mount(c,1260,7,420,4,hx("1F3550"),hx("6A8FA8")); ridge(c,1400,4,10,180,hx("3A4A4A"),40); tent(c,760,1600,1.4,1); c.save(); c.translate(300,1650); c.rotate(-1.4); climber(c,0,0,200,1,arms=(.6,-.8)); c.restore(); ridge(c,1650,8,10,160,hx("2A3434"),40)
def s12(c,t):
    peak(c,t,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1000,90,hx("FFF3CF")); mount(c,1650,15,330,6,hx("2F4F66"),I1); climber(c,420,1700,300,0); climber(c,620,1710,300,1); ice(c,1720,4); brand(c,t)
TL=[(s1,1,0,[[("Perù, 1985.",400,108,CREAM)],[("Siula Grande, 6.344 metri.",515,78,GOLD)]],None,.1),
(s2,1,0,[[("Joe Simpson e Simon Yates",400,76,INK),("arrivano in cima.",490,90,RDT)]],None,.2),
(s3,1,0,[[("Scendendo, Joe cade",400,90,INK),("e si rompe una gamba.",500,84,RDT)]],None,.4),
(s4,1,0,[[("Simon lo cala giù",400,96,CREAM),("un tratto di corda alla volta.",500,68,GOLD)]],None,.2),
(s5,1,0,[[("Nella bufera, Joe finisce",400,80,CREAM),("oltre un precipizio.",495,90,GOLD)]],None,.2),
(s6,1,0,[[("Simon non riesce a tirarlo su.",400,66,CREAM)],[("Sta per cadere anche lui.",490,78,ROSE)]],None,.2),
(s7,1,0,[[("Taglia la corda.",400,112,CREAM)]],None,.9),
(s8,1,0,[[("Joe cade in un crepaccio.",400,80,CREAM)],[("Simon lo crede morto.",495,86,GOLD)]],None,.3),
(s9,1,0,[[("Joe trova una via d’uscita",400,78,CREAM),("e comincia a strisciare.",490,82,GOLD)]],None,.2),
(s10,1,0,[[("Tre giorni, 8 chilometri,",400,82,INK),("con una gamba rotta.",495,88,RDT)]],None,.3),
(s11,1,0,[[("Arriva al campo poche ore",400,78,CREAM),("prima che Simon riparta.",490,80,GOLD)]],None,.6),
(s12,1,0,[[("Tu avresti continuato",400,86,INK),("a strisciare?",500,104,RDT)]],4.5,0)]
AU=dict(amb='wind',boom=(7,.7),bg=.5,hits=[],maj=(10,11),still=(8,))
HOOK=1; addhook(TL,s0,0,["Appeso a una corda,","sopra il vuoto.","E una gamba rotta."],1.05,1350)
