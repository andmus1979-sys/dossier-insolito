from maw1 import m10,m9
from sv import *
def n0(c,t):
    sky(c,hx("2C4A68"),hx("9CB0B8")); ice(c,1320,7,hx("CFE3E6"),hx("9CC4CF")); walker(c,540,1600,300,0,t,.3); snow(c,t,200,340,-340)
def n1(c,t):
    sky(c,hx("5C7A8C"),hx("D8E2E0")); mount(c,1220,8,140,8,I3,I1); ice(c,1330,6); sledge(c,700-25*t,1580,.8); c.move_to(560-25*t,1540); c.line_to(700-25*t-120*.8,1560); c.set_line_width(4); c.set_source_rgb(*WD2); c.stroke(); walker(c,520-25*t,1600,240,0,t,.3); ice(c,1660,9,I1,I2); snow(c,t,80,180,-160); text(c,"Storia vera, Antartide 1913",90,272,42,CREAM,1,False)
def n2(c,t):
    sky(c,hx("4F7A90"),hx("D8E2E0")); ice(c,1300,5); crevasse(c,480,1500,200,520,hx("0B1830")); sledge(c,760,1480,.8); u=io(t/1.2); man2(c,480,1500+260*u,220,0,arms=(2.6,-2.6)); ice(c,1650,11,I1,I2)
def n3(c,t):
    c.set_source_rgb(*hx("0B1830")); c.paint(); poly(c,[(0,0),(300,0),(380,1920),(0,1920)],hx("2C5F78")); poly(c,[(W,0),(780,0),(700,1920),(W,1920)],hx("2C5F78")); c.rectangle(0,0,W,180); c.set_source_rgb(*I1); c.fill()
    c.move_to(540,180); c.line_to(540,1150); c.set_line_width(6); c.set_source_rgb(*hx("D9B98A")); c.stroke(); sw=.08*math.sin(t*1.5); c.save(); c.translate(540,1150); c.rotate(sw); man2(c,0,330,300,0,arms=(3.0,-3.0)); c.restore(); snow(c,t,40,80,-30,.5)
def n4(c,t):
    c.set_source_rgb(*hx("0B1830")); c.paint(); poly(c,[(0,0),(300,0),(380,1920),(0,1920)],hx("2C5F78")); poly(c,[(W,0),(780,0),(700,1920),(W,1920)],hx("2C5F78")); c.rectangle(0,0,W,180); c.set_source_rgb(*I1); c.fill()
    c.set_source_rgb(*hx("D9B98A")); c.set_line_width(6); c.move_to(540,180); c.line_to(540,1700); c.stroke()
    for k in range(6): c.arc(540,300+k*220,12,0,7); c.fill()
    u=io(t/3); man2(c,540,1500-650*u,300,0,arms=(3.0,-3.0))
def n5(c,t):
    sky(c,hx("8FB6C4"),hx("F4E3BC")); sun(c,820,950,80,hx("FFF3CF")); mount(c,1200,5,120,9,I3,I1); ice(c,1300,6); poly(c,[(620,1500),(680,1380),(740,1500)],hx("6A7A84")); c.rectangle(650,1340,60,40); c.set_source_rgb(*hx("B48A5A")); c.fill(); walker(c,420,1520,230,0,t,.2); ice(c,1620,9,I1,I2)
def n6(c,t):
    sky(c,hx("E8805A"),hx("F9DDB0")); sun(c,820,1000,90,hx("FFF3CF")); sea(c,1180,t,1,8,150,1,hx("3F6A88"),hx("8FC0CC")); ice(c,1260,4); 
    for x in(300,420): c.rectangle(x,1330,100,70); c.set_source_rgb(*WD); c.fill(); poly(c,[(x-10,1330),(x+50,1290),(x+110,1330)],WD2)
    walker(c,760,1560,240,0,t,.2); ice(c,1600,8,I1,I2)
def n7(c,t):
    sky(c,hx("4F9FB0"),hx("F4E3BC")); sea(c,1150,t,1,8,150,1,hx("3F6A88"),hx("8FC0CC")); tall(c,900-25*t,1180,.22,0,1); ice(c,1240,4); stand(c,540,1560,280,JK[0],hx("22303C"),hx("D0986F"),"wool",hatc=RED,arms=(2.6,-.2)); ice(c,1620,8,I1,I2)
def n8(c,t):
    sky(c,hx("4F9FB0"),hx("F4E3BC")); ice(c,1260,4); [c.rectangle(x,1330,100,70) for x in(180,300)]; c.set_source_rgb(*WD); c.fill()
    for i in range(6): man2(c,460+i*95,1560+(i%2)*20,220,i,arms=(2.4,-.2) if i==0 else (.12,-.12))
    ice(c,1620,8,I1,I2)
def n9(c,t):
    sky(c,hx("0F1E3E"),hx("3F6A88")); stars(c,t,130,1050); c.arc(830,900,62,0,7); c.set_source_rgb(*hx("F0EBDA")); c.fill(); ice(c,1300,4,hx("8FB6C4"),hx("5C93A8"))
    for x in(380,500): c.rectangle(x,1360,110,80); c.set_source_rgb(*WD); c.fill(); glow(c,x+55,1400,90,GOLD,.5)
    snow(c,t,90,130,-60,.7)
def n10(c,t): icend(c,t) if False else (sky(c,hx("3A6A90"),hx("F6D7A8")), mount(c,1260,31,400,5,I4,I1), ice(c,1400,6), brand(c,t,GOLD))
TL=[(n1,1,0,[[("Parte 2.",400,120,CREAM)],[("Mawson cammina",520,96,INK),("da solo.",620,104,RDT)]],None,.1),
(n2,1,0,[[("La neve cede.",400,108,INK)],[("Cade in un crepaccio.",515,86,RDT)]],None,.4),
(n3,1,0,[[("Resta appeso",400,104,CREAM),("alla corda della slitta.",510,78,GOLD)]],None,.6),
(n4,1,0,[[("Risale,",400,118,CREAM),("un nodo alla volta.",525,94,GOLD)]],None,.4),
(n5,1,0,[[("29 gennaio: trova",400,92,INK),("cibo lasciato",500,92,RDT),("dai compagni.",595,92,RDT)]],None,.3),
(n6,1,0,[[("8 febbraio 1913:",400,98,INK),("arriva alla base.",505,96,RDT)]],None,.3),
(n7,1,0,[[("La nave è partita",400,94,INK),("da poche ore.",505,100,RDT)]],None,.6),
(n8,1,0,[[("Ma cinque compagni",400,92,INK),("sono rimasti",505,96,RDT),("ad aspettarlo.",605,96,RDT)]],None,.6),
(n9,1,0,[[("Passa un altro inverno",400,82,CREAM),("in Antartide.",500,96,GOLD)]],None,.4),
(n10,1,0,[[("Tu saresti",400,108,INK),("andato avanti?",515,104,RDT)]],4.5,0)]
AU=dict(amb='wind',boom=(1,.2),bg=.6,sea=(),hits=[(6,.4,'horn')],maj=(5,7,8,9),still=(2,3))
HOOK=1; addhook(TL,n0,0,["160 km da solo.","Nessuno sa","se sei vivo."],1.15,1350)
