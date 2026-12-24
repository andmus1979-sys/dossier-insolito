from bai1 import b0,b6,b7,b9
from sv import *
def e1(c,t): b0(c,t); text(c,"Storia vera, Oceano Pacifico 1973",90,272,42,CREAM,1,False)
def e2(c,t):
    ocean(c,t,hx("4F6A80"),hx("C9D3D6")); rain(c,t,.6,160); yy,r=ride(540,t,1330,2,16,180,1.3); gom(c,540,yy,1.1,r,t,2); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def e3(c,t):
    sky(c,hx("2C7A90"),hx("123A55")); c.rectangle(0,0,W,700); c.set_source_rgb(*hx("4FB0B4")); c.fill(); sea(c,700,t,1,10,170,1.2,hx("4FB0B4"))
    for i in range(4): x=(260+i*240+60*t)%1150; y=1150+i*110; c.save(); c.translate(x,y); c.scale(1.4,1); c.arc(0,0,34,0,7); c.restore(); c.set_source_rgb(*hx("C8D8D0")); c.fill(); poly(c,[(x-50,y),(x-86,y-26),(x-86,y+26)],hx("C8D8D0"))
    c.move_to(540,640); c.line_to(540,1100+20*math.sin(t*2)); c.set_line_width(3); c.set_source_rgb(*CREAM); c.stroke(); c.arc(540,1110+20*math.sin(t*2),14,0,math.pi); c.set_line_width(5); c.set_source_rgb(*hx("D0D4D8")); c.stroke()
def e4(c,t):
    sky(c,hx("2C7A90"),hx("123A55")); c.rectangle(0,0,W,700); c.set_source_rgb(*hx("4FB0B4")); c.fill(); sea(c,700,t,1,10,170,1.2,hx("4FB0B4")); x=300+80*t; y=1200
    c.save(); c.translate(x,y); c.scale(1.3,1); c.arc(0,0,110,0,7); c.restore(); c.set_source_rgb(*hx("5A6A3A")); c.fill(); c.arc(x+160,y-10,40,0,7); c.fill()
    for a in(-1,1): c.save(); c.translate(x+60,y+a*90); c.rotate(a*.5+.2*math.sin(t*3)); c.scale(1,.4); c.arc(0,0,70,0,7); c.restore(); c.fill()
    [bird(c,700+120*i,500+50*i,1.0,t+i) for i in range(2)]
def e5(c,t):
    ocean(c,t,hx("3A8FA0"),hx("F6D9A0")); yy,r=ride(540,t,1330,2,14,170,1.2); gom(c,540,yy,1.1,r,t,2); sea(c,1360,t,2,14,170,1.2,OC1,None,.4); fin(c,540+320*math.cos(t*1.4),1460+50*math.sin(t*1.4),1.4,t); fin(c,540+280*math.cos(t*1.4+3),1520+40*math.sin(t*1.4+3),1.1,t)
def e6(c,t):
    ocean(c,t,hx("E59A62"),hx("F9E3B4")); sun(c,820,1040,90,hx("FFF3CF")); yy,r=ride(540,t,1330,2,16,180,1.3); s=1.1-.06*(.5+.5*math.sin(t*2.4)); gom(c,540,yy,s,r,t,2); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def e7(c,t):
    ocean(c,t,hx("4F7A90"),hx("C9D6D0")); [ship(c,1100-90*t-i*380,1190,.3) for i in range(3)]; yy,r=ride(330,t,1330,2,16,180,1.3); gom(c,330,yy,1.0,r,t,2); sea(c,1360,t,2,16,180,1.3,OC1,None,.4); days(c,int(60+40*io(t/2.4)),t,GOLD,CREAM,59,118)
def e8(c,t):
    ocean(c,t,hx("3A8FA0"),hx("F6D9A0")); sun(c,300,1000,90,hx("FFF3CF")); u=io(t/2.6); ship(c,1000-200*u,1200,.7); yy,r=ride(330,t,1330,2,14,170,1.2); gom(c,330,yy,1.0,r,t,2); sea(c,1360,t,2,14,170,1.2,OC1,None,.4)
def e9(c,t):
    ocean(c,t,hx("E8613A"),hx("FBD68C")); sun(c,540,1100,190,hx("FFE9B0")); ship(c,640,1240,1.0); yy,r=ride(330,t,1340,2,12,160,1.2); gom(c,330,yy,.9,r,t,2); sea(c,1380,t,2,12,160,1.2,OC1,None,.4)
def e10(c,t):
    ocean(c,t,hx("E59A62"),hx("F9E3B4")); sun(c,540,1100,160,hx("FFF3CF")); yy,r=ride(540,t,1330,2,14,170,1.2); gom(c,540,yy,1.1,r,t,2); sea(c,1360,t,2,14,170,1.2,OC1,None,.4); days(c,118,t,GOLD,CREAM,100,118)
def e11(c,t): ocean(c,t,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1000,100,hx("FFF3CF")); yy,r=ride(540,t,1330,2,14,170,1.2); gom(c,540,yy,1.0,r,t,2); sea(c,1360,t,2,14,170,1.2,OC1,None,.4); brand(c,t,GOLD)
TL=[(e1,1,0,[[("Parte 2.",400,120,CREAM)],[("Maurice e Maralyn,",520,88,INK),("alla deriva.",615,100,RDT)]],None,.1),
(e2,1,0,[[("Bevono acqua piovana.",400,86,CREAM)]],None,.3),
(e3,1,0,[[("Pescano con spille",400,96,CREAM),("piegate ad amo.",505,96,GOLD)]],None,.3),
(e4,1,0,[[("Mangiano tartarughe",400,88,CREAM),("e uccelli marini.",500,94,GOLD)]],None,.2),
(e5,1,0,[[("Squali sotto",400,110,INK),("la zattera.",515,110,RDT)]],None,.3),
(e6,1,0,[[("La zattera si sgonfia.",400,86,INK),("Va gonfiata di continuo.",495,76,RDT)]],None,.3),
(e7,1,0,[[("Sette navi passano.",400,94,INK)],[("Nessuna li vede.",505,96,RDT)]],None,.3),
(e8,1,0,[[("30 giugno 1973:",400,100,INK),("un peschereccio coreano.",505,76,RDT)]],None,.3),
(e9,1,0,[[("Prima li supera.",400,104,CREAM)],[("Poi torna indietro.",510,94,INK)]],None,.9),
(e10,1,0,[[("118 giorni.",400,120,CREAM),("2.400 km alla deriva.",530,84,INK)]],None,.6),
(e11,1,0,[[("Tu ce",400,110,INK),("l’avresti fatta?",515,104,RDT)]],4.5,0)]
AU=dict(amb='wind',boom=(1,.3),bg=.6,sea=(0,1,4,5,6,7,8,9,10),hits=[(8,.5,'horn')],maj=(8,9,10),still=(2,3))
HOOK=1; addhook(TL,e7,0,["Sette navi","vi passano accanto.","Nessuna vi vede."],1.15,1250)
