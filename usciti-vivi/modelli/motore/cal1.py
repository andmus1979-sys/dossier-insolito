from sv import *
def c0(c,t):
    night(c,t); sea(c,1150,t,1,30,190,1.6,hx("1F3E5A"),hx("3F6A88")); yy,r=ride(540,t,1300,2,30,190,1.6); gom(c,540,yy,1.0,r,t,1); sea(c,1330,t,2,30,190,1.6,OC1,None,.4); sea(c,1560,t,3,30,220,1.4,OC3,None,.4)
def c1(c,t):
    sky(c,hx("E8805A"),hx("F9DDB0")); sun(c,820,1000,90,hx("FFF3CF")); sea(c,1180,t,1,12,170,1.2,OC2,hx("4FB0B4")); yy,r=ride(540+30*t,t,1300,2,14,170,1.2); sloop(c,540+30*t,yy,.9,r,t); sea(c,1330,t,2,14,170,1.2,OC1,None,.4); text(c,"Storia vera, Oceano Atlantico 1982",90,272,42,CREAM,1,False)
def c2(c,t):
    ocean(c,t,hx("3A8FA0"),hx("F6E3B4")); yy,r=ride(560,t,1340,2,16,180,1.3); sloop(c,560,yy,1.25,r,t); sea(c,1370,t,2,16,180,1.3,OC1,None,.4)
def c3(c,t):
    night(c,t); sea(c,1200,t,1,20,170,1.4,hx("1F3E5A"),hx("3F6A88")); yy,r=ride(560,t,1320,2,20,170,1.4); sloop(c,560,yy+20*io(t/2),1.1,r+.12*math.sin(t*9)*math.exp(-t*1.2),t); whale(c,260,1345,.7,t,hx("0B1020")); glow(c,560,1360,300,CREAM,.5*math.exp(-t*2)); sea(c,1360,t,3,20,180,1.3,OC3,None,.4)
def c4(c,t):
    night(c,t); sea(c,1200,t,1,26,170,1.5,hx("1F3E5A"),hx("3F6A88")); u=io(t/2.4); c.save(); c.rectangle(0,0,W,1330); c.clip(); sloop(c,560,1320+220*u,1.1,-.2*u,t); c.restore(); sea(c,1330,t,2,26,170,1.5,OC1,None,.4); rain(c,t,.4,100)
def c5(c,t):
    night(c,t); sea(c,1150,t,1,34,190,1.7,hx("1F3E5A"),hx("3F6A88")); yy,r=ride(540,t,1310,2,34,190,1.7); gom(c,540,yy,1.25,r,t,1); sea(c,1340,t,2,34,190,1.7,OC1,None,.45); rain(c,t,.5,140)
def c6(c,t):
    night(c,t,1000); sea(c,1100,t,1,60,210,1.9,hx("2C5F78"),hx("5C93A8")); yy,r=ride(380-60*t,t,1300,2,80,230,2.1); gom(c,380-60*t,yy,.9,r,t,1); u=io(t/2.6); yy2,r2=ride(760+60*u,t,1280,3,80,230,2.1); c.save(); c.rectangle(0,0,W,1290+40); c.clip(); sloop(c,760+60*u,yy2+160*u,.8,r2-.3*u,t,.4); c.restore(); sea(c,1360,t,2,80,230,2.1,OC1,None,.5); rain(c,t,.6,160)
def c7(c,t):
    ocean(c,t,hx("3A6A90"),hx("D8E2E0")); yy,r=ride(540,t,1330,2,16,180,1.3); gom(c,540,yy,1.2,r,t,1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def c8(c,t):
    ocean(c,t,hx("E59A62"),hx("F9E3B4")); sun(c,820,1040,90,hx("FFF3CF")); yy,r=ride(540,t,1330,2,16,180,1.3); gom(c,540,yy,1.1,r,t,1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def c9(c,t):
    ocean(c,t,hx("3A8FA0"),hx("F6D9A0")); sun(c,300,1000,90,hx("FFF3CF")); yy,r=ride(540,t,1330,2,14,170,1.2); gom(c,540,yy,1.0,r,t,1); sea(c,1360,t,2,14,170,1.2,OC1,None,.4); days(c,int(1+20*io(t/2.4)),t,GOLD,CREAM,1,76)
def c10(c,t):
    night(c,t); sea(c,1200,t,1,14,170,1.2,hx("1F3E5A"),hx("3F6A88")); ship(c,820-30*t,1215,.45); yy,r=ride(330,t,1330,2,16,180,1.3); gom(c,330,yy,1.0,r,t,1); 
    if t>.8: f=min(1,(t-.8)/1.2); c.arc(330,1150-500*f,10,0,7); c.set_source_rgb(*hx("FF5A3A")); c.fill(); glow(c,330,1150-500*f,180,hx("FF7A50"),.6)
    sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def c11(c,t):
    night(c,t); sea(c,1200,t,1,14,170,1.2,hx("1F3E5A"),hx("3F6A88")); ship(c,620-60*t,1215,.35); yy,r=ride(380,t,1330,2,16,180,1.3); gom(c,380,yy,1.0,r,t,1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
TL=[(c1,1,0,[[("4 febbraio 1982,",400,96,CREAM),("Oceano Atlantico.",505,94,INK)]],None,.1),
(c2,1,0,[[("Steven Callahan, 29 anni,",400,74,INK),("naviga da solo.",500,94,RDT)]],None,.2),
(c3,1,0,[[("Di notte, un colpo.",400,92,CREAM)],[("Forse una balena.",505,92,GOLD)]],None,.3),
(c4,1,0,[[("La barca",400,108,CREAM),("si riempie d’acqua.",510,90,ROSE)]],None,.3),
(c5,1,0,[[("Salta su un gommone",400,86,CREAM),("largo meno di due metri.",500,72,GOLD)]],None,.2),
(c6,1,0,[[("Un’onda lo stacca",400,94,CREAM),("dalla barca.",505,100,ROSE)]],None,.3),
(c7,1,0,[[("Nessuno sa",400,110,INK),("che è disperso.",515,100,RDT)]],None,.4),
(c8,1,0,[[("Poca acqua.",400,108,INK),("Pochissimo cibo.",515,100,RDT)]],None,.2),
(c9,1,0,[[("I giorni passano.",400,100,INK)]],None,.8),
(c10,1,0,[[("Poi, una nave.",400,104,CREAM)],[("Accende un razzo.",515,96,GOLD)]],None,.4),
(c11,1,0,[[("La nave",400,120,CREAM),("non si ferma.",530,110,ROSE)]],None,.8),
(endcard,1,0,[[("Parte 2",400,130,CREAM),("domani.",540,120,GOLD)]],4.2,0)]
AU=dict(amb='wind',boom=(2,.3),bg=.6,sea=(0,1,2,4,5,6,7,8,9,10),hits=[],maj=(9,10),still=(6,))
HOOK=1; addhook(TL,c0,0,["76 giorni","su un gommone.","Nessuno lo sa."],1.15,1250)
