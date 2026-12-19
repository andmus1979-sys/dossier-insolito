from s16 import *
import ok13 as O
SKP=hx("C08A5E"); OC1,OC2,OC3=hx("1F6478"),hx("2C7A90"),hx("123A55")
def plank(c,x,y,s,rot,t,man=1,arm=None,line=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if man: person(c,10,-26,120,SKP,hx("F0EADC"),.06*math.sin(t*1.3),arm=arm)
    c.save(); c.translate(-6,-150); c.scale(1,1); c.arc(16,0,22,math.pi,0); c.set_source_rgb(*hx("161012")); c.fill(); c.restore() if False else c.restore()
    for i in range(5): c.rectangle(-180+i*72,-30,66,30); c.set_source_rgb(*(WD,hx("8A5A38"))[i%2]); c.fill()
    c.rectangle(-190,-6,380,26); c.set_source_rgb(*WD2); c.fill(); c.rectangle(110,-80,60,50); c.set_source_rgb(*hx("B48A5A")); c.fill()
    if line: c.move_to(80,-120); c.line_to(300,-160); c.line_to(300+40*math.sin(t),120); c.set_line_width(3); c.set_source_rgb(*CREAM); c.stroke()
    c.restore()
def fin(c,x,y,s,t):
    poly(c,[(x-30*s,y),(x+4*s,y-90*s),(x+40*s,y)],hx("3A4652")); c.move_to(x-80*s,y+6); c.curve_to(x-20*s,y-6,x+40*s,y-6,x+90*s,y+6); c.set_line_width(4); c.set_source_rgba(*CREAM,.6); c.stroke()
def bird(c,x,y,s,t):
    w=24*s*math.sin(t*9); c.move_to(x-60*s,y-w); c.curve_to(x-30*s,y-20*s,x-10*s,y-10*s,x,y); c.curve_to(x+10*s,y-10*s,x+30*s,y-20*s,x+60*s,y-w); c.set_line_width(6*s); c.set_source_rgb(*INK); c.stroke()
def ocean(c,t,a=hx("3A8FA0"),b=hx("F6E3B4"),y=1180):
    sky(c,a,b); sea(c,y,t,1,14,170,1.2,OC2,hx("4FB0B4")); 
def s0(c,t):
    sky(c,hx("1F4A6A"),hx("A8C8C8")); sea(c,1000,t,1,10,150,1,OC2,hx("4FB0B4")); yy,r=ride(540,t,1120,2,14,170,1.2); plank(c,540,yy,.5,r,t); sea(c,1140,t,2,14,170,1.2,OC1,None,.3); fin(c,540+300*math.cos(t*1.6),1260+40*math.sin(t*1.6),1.3,t); sea(c,1400,t,3,20,200,1.1,OC3,None,.3)
def s1(c,t):
    sky(c,hx("0B1430"),hx("2F4F72")); stars(c,t,120,1000); sea(c,1300,t,1,10,150,1,hx("1F3E5A"),hx("3F6A88")); ship(c,560,1360,1.2); u=io(t/2.2); x=-60+700*u; c.move_to(-80,1470); c.line_to(x,1440); c.set_line_width(10); c.set_source_rgba(*CREAM,.7); c.stroke(); c.arc(x,1440,14,0,7); c.set_source_rgb(*hx("8C97A0")); c.fill(); sea(c,1430,t,3,14,180,1.1,hx("12263A"),None,.3); text(c,"Storia vera, Oceano Atlantico 1942",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("1A1A2E"),hx("6A3A3A")); stars(c,t,60,800); sea(c,1300,t,1,14,150,1,hx("1F3E5A"),hx("3F6A88")); u=io(t/2.6); c.save(); c.translate(560,1360+260*u); c.rotate(.5*u); ship(c,0,0,1.2); c.restore(); glow(c,560,1300,420,hx("FF9A50"),.6*math.exp(-t*.6)); sea(c,1400,t,3,16,180,1.1,hx("12263A"),None,.3)
def s3(c,t):
    sky(c,hx("4F7A90"),hx("C9D6D0")); sea(c,1000,t,1,30,190,1.6,OC2,hx("4FB0B4")); yy,_=ride(540,t,1240,2,30,190,1.6); O.oke(c,540,yy,200,t,arm=-.4+.6*math.sin(t*4)); sea(c,1260,t,2,30,190,1.6,OC1,None,.4); sea(c,1500,t,3,30,220,1.4,OC3,None,.4)
def s4(c,t):
    ocean(c,t); yy,r=ride(540,t,1330,2,16,180,1.3); plank(c,540,yy,1.1,r,t); sea(c,1360,t,2,16,180,1.3,OC1,None,.4); sea(c,1580,t,3,20,220,1.2,OC3,None,.3)
def s5(c,t):
    ocean(c,t,hx("E59A62"),hx("F9E3B4")); sun(c,820,1040,90,hx("FFF3CF")); yy,r=ride(540,t,1330,2,16,180,1.3); plank(c,540,yy,1.1,r,t); sea(c,1360,t,2,16,180,1.3,OC1,None,.4); days(c,int(1+60*io(t/2.4)),t,GOLD,CREAM,1,133)
def s6(c,t):
    c.set_source_rgb(*hx("1E3A48")); c.paint(); glow(c,540,1250,420,GOLD,.3); c.save(); c.translate(540,1250); u=io(t/2.2)
    c.rectangle(-260,-30,420,60); c.set_source_rgb(*hx("8C97A0")); c.fill(); c.arc(-260,0,30,math.pi/2,math.pi*1.5); c.fill(); c.set_line_width(10); c.set_source_rgb(*hx("D0D4D8"))
    for i in range(8): x=200+i*22*(1-u)+60*u; c.move_to(x,-30*(1-u)); c.line_to(x+10*(1-u),30*(1-u)) if u<.9 else None
    c.stroke(); c.restore()
    if u>.6: c.arc(780,1300,40,math.pi*.1,math.pi*1.2); c.set_line_width(10); c.set_source_rgb(*hx("D0D4D8")); c.stroke(); c.move_to(780+40*math.cos(math.pi*.1),1300+40*math.sin(math.pi*.1)); c.line_to(820,1200); c.stroke()
def s7(c,t):
    ocean(c,t,hx("4F6A80"),hx("C9D3D6")); rain(c,t,.5,120); [bird(c,300+300*i+40*t,900+60*i,1.1,t+i) for i in range(2)]; yy,r=ride(540,t,1330,2,16,180,1.3); plank(c,540,yy,1.1,r,t,arm=2.7,line=1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def s8(c,t):
    ocean(c,t); ship(c,900-60*t,1185,.35); yy,r=ride(380,t,1330,2,16,180,1.3); plank(c,380,yy,1.0,r,t,arm=2.6+.3*math.sin(t*9)); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def s9(c,t):
    ocean(c,t,hx("2F5F8A"),hx("C9D3D6")); yy,r=ride(540,t,1300,2,16,180,1.3); plank(c,540,yy,1.0,r,t,arm=2.2); fin(c,540+340*math.cos(t*1.3),1440+60*math.sin(t*1.3),1.5,t); sea(c,1460,t,2,16,180,1.3,OC1,None,.4)
def s10(c,t):
    ocean(c,t,hx("E8613A"),hx("FBD68C")); sun(c,540,1100,200,hx("FFE9B0")); yy,r=ride(380,t,1330,2,12,160,1.2); plank(c,380,yy,1.0,r,t,arm=2.6+.3*math.sin(t*9)); boat(c,800-40*t,1330,1.0,0,t,1.0); sea(c,1380,t,2,12,160,1.2,OC1,None,.4); sea(c,1600,t,3,16,200,1.1,OC3,None,.3)
def s11(c,t):
    ocean(c,t,hx("E59A62"),hx("F9E3B4")); sun(c,540,1100,160,hx("FFF3CF")); yy,r=ride(540,t,1330,2,14,170,1.2); plank(c,540,yy,1.1,r,t); sea(c,1360,t,2,14,170,1.2,OC1,None,.4); days(c,133,t,GOLD,CREAM,100,133)
def s12(c,t):
    ocean(c,t,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1000,100,hx("FFF3CF")); yy,r=ride(540,t,1330,2,14,170,1.2); plank(c,540,yy,1.0,r,t); sea(c,1360,t,2,14,170,1.2,OC1,None,.4); brand(c,t,GOLD)
TL=[(s1,1,0,[[("23 novembre 1942,",400,94,CREAM),("Oceano Atlantico.",505,94,GOLD)]],None,.1),
(s2,1,0,[[("Un siluro colpisce",400,96,CREAM),("la nave. Affonda",505,96,CREAM),("in due minuti.",610,96,ROSE)]],None,.4),
(s3,1,0,[[("Poon Lim, 24 anni,",400,96,INK),("cameriere di bordo,",505,90,INK)],[("finisce in mare.",615,96,RDT)]],None,.1),
(s4,1,0,[[("Trova una zattera",400,96,INK),("di legno, lunga due metri.",505,76,RDT)]],None,.1),
(s5,1,0,[[("Cibo e acqua",400,104,CREAM),("finiscono.",510,110,INK)]],None,.3),
(s6,1,0,[[("Con la molla della torcia",400,80,CREAM),("si costruisce un amo.",495,84,GOLD)]],None,.3),
(s7,1,0,[[("Pesca. Cattura uccelli.",400,84,INK),("Beve la pioggia.",500,90,RDT)]],None,.2),
(s8,1,0,[[("Navi passano.",400,104,INK)],[("Nessuna si ferma.",515,96,RDT)]],None,.2),
(s9,1,0,[[("Uno squalo",400,108,CREAM),("gira intorno alla zattera.",515,78,GOLD)]],None,.2),
(s10,1,0,[[("5 aprile 1943:",400,100,CREAM),("tre pescatori brasiliani.",510,80,INK)]],None,.6),
(s11,1,0,[[("133 giorni.",400,120,CREAM)],[("Un record.",530,110,INK)]],None,.7),
(s12,1,0,[[("Tu quanto",400,108,INK),("avresti resistito?",515,96,RDT)]],4.5,0)]
AU=dict(amb='wind',boom=(1,.5),bg=.6,sea=(0,3,4,5,6,7,8,9,10,11),hits=[],maj=(9,10,11),still=(5,))
HOOK=1; addhook(TL,s0,0,["133 giorni","da solo","su una zattera."],1.1,1250)
