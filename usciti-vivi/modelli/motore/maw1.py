from sv import *
def m0(c,t):
    sky(c,hx("4F7A90"),hx("D8E2E0")); mount(c,1200,8,130,8,I3,I1); ice(c,1300,5); u=io(t/1.6); crevasse(c,560,1420,180,420); c.save(); c.translate(560,1420+380*u); c.rotate(.6*u); sledge(c,0,0,1.0); c.restore(); ice(c,1560,11,I1,I2); snow(c,t,100,260,-200)
def m1(c,t):
    sky(c,hx("E8805A"),hx("F9DDB0")); sun(c,820,950,90,hx("FFF3CF")); mount(c,1180,3,150,9,I3,I1); ice(c,1270,4); ice(c,1500,8,I1,I2); text(c,"Storia vera, Antartide 1912",90,272,42,CREAM,1,False); snow(c,t,50,140)
def m2(c,t):
    sky(c,hx("4F9FB0"),hx("F4E3BC")); mount(c,1200,5,120,9,I3,I1); ice(c,1300,6); x0=200+40*t
    for k in range(2):
        X=x0+k*360; sledge(c,X,1520+k*40,.9); [dog(c,X+190+j*70,1520+k*40,.8,t,j) for j in range(3)]
    for i,X in enumerate((x0-60,x0+300,x0+620)): walker(c,X,1560+(i%2)*30,230,i,t)
    ice(c,1640,9,I1,I2)
def m3(c,t):
    sky(c,hx("8FB6C4"),hx("E6E6D2")); mount(c,1260,31,300,6,I4,I1); ice(c,1350,6); 
    for i,X in enumerate((380,540,700)): walker(c,X,1560,200,i,t,.2)
    ice(c,1640,9,I1,I2); snow(c,t,60,160,-120)
def m4(c,t):
    sky(c,hx("4F7A90"),hx("D8E2E0")); mount(c,1200,8,130,8,I3,I1); ice(c,1300,5); crevasse(c,560,1440,220,480); u=io(t/1.4); c.save(); c.rectangle(0,1440,W,600); c.clip(); sledge(c,560,1440+500*u,.9); c.restore(); walker(c,860,1480,200,1,0); ice(c,1600,11,I1,I2)
def m5(c,t):
    sky(c,hx("3A5A70"),hx("9CB0B8")); ice(c,1200,5); crevasse(c,540,1250,380,800,hx("0B1830")); 
    for i,(x,y) in enumerate(((330,1240),(760,1240))): man2(c,x,y,210,i,arms=(-1.2,1.2) if i==0 else (.12,-.12))
    snow(c,t,60,100,-80,.6)
def m6(c,t):
    sky(c,hx("24486A"),hx("B7CBD0")); mount(c,1150,8,130,8,I4,I2); ice(c,1310,5); crevasse(c,540,1420,200,300,hx("0B1830")); man2(c,400,1410,200,0); man2(c,680,1410,200,2); snow(c,t,80,200,-160)
def m7(c,t):
    sky(c,hx("5C7A8C"),hx("C9D6D0")); mount(c,1200,21,200,6,hx("33475A"),I0); ice(c,1330,6); sledge(c,620-30*t,1560,.8,0); dog(c,800-30*t,1560,.7,t); dog(c,870-30*t,1560,.7,t,1)
    for i,X in enumerate((360-30*t,480-30*t)): walker(c,X,1580,220,i*2,t,.25)
    ice(c,1640,9,I1,I2); snow(c,t,100,220,-200)
def m8(c,t):
    sky(c,hx("1A2F4A"),hx("7FA0AC")); ice(c,1300,5,hx("9CC4CF"),hx("5C93A8")); tent(c,540,1500,1.3,1); snow(c,t,260,420,-520,.95)
def m9(c,t):
    sky(c,hx("0F1E3E"),hx("3F6A88")); stars(c,t,130,1050); ice(c,1350,4,hx("8FB6C4"),hx("5C93A8")); tent(c,540,1520,1.4,1); snow(c,t,60,90,-40,.5)
def m10(c,t):
    sky(c,hx("2C4A68"),hx("9CB0B8")); ice(c,1320,7,hx("CFE3E6"),hx("9CC4CF")); walker(c,540,1600,280,0,t,.3); ice(c,1660,9,I1,I2); snow(c,t,160,300,-300)
TL=[(m1,1,0,[[("Novembre 1912,",400,100,CREAM),("Antartide.",505,104,INK)]],None,.1),
(m2,1,0,[[("Mawson, Ninnis e Mertz",400,80,INK),("partono con le slitte.",495,82,RDT)]],None,.2),
(m3,1,0,[[("14 dicembre:",400,104,INK),("sono a 500 km",510,96,RDT),("dalla base.",610,96,RDT)]],None,.2),
(m4,1,0,[[("Ninnis e la sua slitta",400,82,INK),("cadono in un crepaccio.",495,80,RDT)]],None,.4),
(m5,1,0,[[("Su quella slitta",400,98,CREAM),("c’era quasi tutto il cibo.",505,72,GOLD)]],None,.4),
(m6,1,0,[[("Chiamano per tre ore.",400,86,CREAM)],[("Nessuna risposta.",500,92,ROSE)]],None,.6),
(m7,1,0,[[("Tornano indietro",400,100,INK),("con poche scorte.",510,96,RDT)]],None,.2),
(m8,1,0,[[("Bufere. Fame.",400,108,CREAM),("Freddo.",515,110,GOLD)]],None,.3),
(m9,1,0,[[("Mertz si ammala.",400,100,CREAM)],[("L’8 gennaio muore.",505,90,ROSE)]],None,.6),
(m10,1,0,[[("Mawson è solo.",400,108,CREAM),("A 160 km dalla base.",515,84,GOLD)]],None,.8),
(icend,1,0,[[("Parte 2",400,130,CREAM),("domani.",540,120,GOLD)]],4.2,0)]
AU=dict(amb='wind',boom=(3,.3),bg=.6,sea=(),hits=[],maj=(8,9),still=(5,8))
HOOK=1; addhook(TL,m0,0,["500 km dalla base.","Poi il tuo amico","sparisce."],1.15,1350)
