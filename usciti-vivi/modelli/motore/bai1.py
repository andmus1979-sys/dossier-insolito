from sv import *
def b0(c,t):
    ocean(c,t,hx("3A6A90"),hx("D8E2E0")); yy,r=ride(540,t,1320,2,18,180,1.3); gom(c,540,yy,1.2,r,t,2); sea(c,1350,t,2,18,180,1.3,OC1,None,.4); sea(c,1560,t,3,20,220,1.2,OC3,None,.3)
def b1(c,t):
    sky(c,hx("E8805A"),hx("F9DDB0")); sun(c,820,1000,90,hx("FFF3CF")); sea(c,1180,t,1,12,170,1.2,OC2,hx("4FB0B4")); yy,r=ride(540+20*t,t,1300,2,14,170,1.2); sloop(c,540+20*t,yy,1.0,r,t); sea(c,1330,t,2,14,170,1.2,OC1,None,.4); text(c,"Storia vera, Oceano Pacifico 1973",90,272,42,CREAM,1,False)
def b2(c,t):
    sky(c,hx("4F9FB0"),hx("F4E3BC")); sea(c,1300,t,1,8,150,1,OC2,hx("4FB0B4")); yy,r=ride(820,t,1330,2,8,150,1); sloop(c,820,yy,.7,r,t); c.rectangle(0,1600,W,400); c.set_source_rgb(*hx("8A6A4A")); c.fill(); c.rectangle(0,1600,W,24); c.set_source_rgb(*hx("B48A5A")); c.fill()
    for x,col in((420,hx("2F7E98")),(640,RED)): stand(c,x,1620,320,col,hx("22303C"),hx("D0986F"),arms=(.3,-.3))
def b3(c,t):
    ocean(c,t,hx("3A8FA0"),hx("F6E3B4")); yy,r=ride(600,t,1320,2,16,180,1.3); sloop(c,600,yy,1.1,r+.1*math.sin(t*8)*math.exp(-t),t); whale(c,330-40*t,1360,.75,t); glow(c,500,1350,200,CREAM,.5*math.exp(-t*2)); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def b4(c,t):
    ocean(c,t,hx("4F7A90"),hx("C9D6D0")); u=io(t/2.6); c.save(); c.rectangle(0,0,W,1340); c.clip(); sloop(c,620,1320+240*u,1.0,-.25*u,t); c.restore(); yy,r=ride(330,t,1330,2,16,180,1.3); gom(c,330,yy,.9,r,t,2); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def b5(c,t):
    ocean(c,t,hx("3A8FA0"),hx("F6D9A0")); yy,r=ride(450,t,1330,2,14,170,1.2); gom(c,450,yy,1.1,r,t,2); yy2,r2=ride(760,t,1340,3,14,170,1.2); poly(c,[(660,yy2-10),(860,yy2-10),(840,yy2+30),(680,yy2+30)],hx("C8C0B0")); c.move_to(560,yy); c.line_to(660,yy2); c.set_line_width(4); c.set_source_rgb(*CREAM); c.stroke(); sea(c,1370,t,2,14,170,1.2,OC1,None,.4)
def b6(c,t):
    ocean(c,t,hx("2F5F8A"),hx("C9D3D6")); yy,r=ride(540,t,1330,2,20,180,1.4); gom(c,540,yy,1.1,r,t,2); sea(c,1360,t,2,20,180,1.4,OC1,None,.4); sea(c,1580,t,3,24,220,1.2,OC3,None,.3)
def b7(c,t):
    ocean(c,t,hx("E59A62"),hx("F9E3B4")); sun(c,820,1040,90,hx("FFF3CF")); yy,r=ride(540,t,1330,2,16,180,1.3); gom(c,540,yy,1.1,r,t,2); sea(c,1360,t,2,16,180,1.3,OC1,None,.4); days(c,int(1+30*io(t/2.4)),t,GOLD,CREAM,1,118)
def b8(c,t):
    ocean(c,t,hx("4F7A90"),hx("C9D6D0")); ship(c,860-40*t,1190,.4); yy,r=ride(330,t,1330,2,16,180,1.3); gom(c,330,yy,1.0,r,t,2)
    if t>.8: f=min(1,(t-.8)/1); c.arc(330,1150-200*f,9,0,7); c.set_source_rgba(*hx("8C97A0"),1-f); c.fill()
    sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def b9(c,t):
    ocean(c,t,hx("2F4F72"),hx("A8C8C8")); ship(c,600-70*t,1190,.3); yy,r=ride(330,t,1330,2,16,180,1.3); gom(c,330,yy,1.0,r,t,2); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
TL=[(b1,1,0,[[("Marzo 1973,",400,108,CREAM),("Oceano Pacifico.",510,96,INK)]],None,.1),
(b2,1,0,[[("Maurice e Maralyn Bailey",400,74,INK),("vendono tutto",495,94,RDT),("per partire in barca.",595,86,RDT)]],None,.2),
(b3,1,0,[[("4 marzo:",400,110,INK),("una balena",515,100,RDT),("colpisce la barca.",615,92,RDT)]],None,.3),
(b4,1,0,[[("In 40 minuti",400,108,INK),("affonda.",515,116,RDT)]],None,.5),
(b5,1,0,[[("Restano una zattera",400,90,INK),("e un gommone.",500,96,RDT)]],None,.2),
(b6,1,0,[[("Niente radio.",400,108,CREAM),("Niente motore.",515,104,GOLD)]],None,.3),
(b7,1,0,[[("Il cibo finisce.",400,104,INK)]],None,.6),
(b8,1,0,[[("Una nave all’orizzonte.",400,82,INK)],[("I razzi non funzionano.",495,80,RDT)]],None,.4),
(b9,1,0,[[("La nave",400,120,CREAM),("non li vede.",530,110,ROSE)]],None,.8),
(endcard,1,0,[[("Parte 2",400,130,CREAM),("domani.",540,120,GOLD)]],4.2,0)]
AU=dict(amb='wind',boom=(2,.3),bg=.6,sea=(0,2,3,4,5,6,7,8),hits=[],maj=(7,8),still=(5,))
HOOK=1; addhook(TL,b0,0,["118 giorni","su una zattera,","con tua moglie."],1.15,1250)
