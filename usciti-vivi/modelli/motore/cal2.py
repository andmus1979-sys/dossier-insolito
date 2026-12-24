from cal1 import c0,c7,c8,c9,c11,night
from sv import *
def d1(c,t):
    ocean(c,t,hx("3A6A90"),hx("D8E2E0")); yy,r=ride(540,t,1330,2,16,180,1.3); gom(c,540,yy,1.2,r,t,1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4); text(c,"Storia vera, Oceano Atlantico 1982",90,272,42,CREAM,1,False)
def d2(c,t):
    ocean(c,t,hx("E8A060"),hx("FBE6B8")); sun(c,820,1000,110,hx("FFF3CF")); yy,r=ride(480,t,1330,2,14,170,1.2); gom(c,480,yy,1.1,r,t,1); 
    for k in(0,1): x=760+k*120; yk,_=ride(x,t,1330,3+k,14,170,1.2); poly(c,[(x-40,yk),(x,yk-90),(x+40,yk)],hx("CFE3E6")); glow(c,x,yk-50,80,CREAM,.4)
    sea(c,1360,t,2,14,170,1.2,OC1,None,.4)
def d3(c,t):
    deep(c,t) if False else sky(c,hx("2C7A90"),hx("123A55")); c.rectangle(0,0,W,700); c.set_source_rgb(*hx("4FB0B4")); c.fill(); sea(c,700,t,1,10,170,1.2,hx("4FB0B4"))
    for i in range(5): x=(200+i*230+80*t*(1+i%2))%1200-60; y=1100+i*90; c.save(); c.translate(x,y); c.scale(1.4,1); c.arc(0,0,40,0,7); c.restore(); c.set_source_rgb(*(GOLD,hx("4FB0A0"))[i%2]); c.fill(); poly(c,[(x-60,y),(x-100,y-30),(x-100,y+30)],(GOLD,hx("4FB0A0"))[i%2])
    u=io(t/1.4); c.move_to(540,640); c.line_to(540+120*u,640+520*u); c.set_line_width(8); c.set_source_rgb(*hx("D0D4D8")); c.stroke()
def d4(c,t):
    ocean(c,t,hx("4F7A90"),hx("C9D6D0")); [ship(c,1100-80*t-i*420,1190,.3) for i in range(3)]; yy,r=ride(330,t,1330,2,16,180,1.3); gom(c,330,yy,1.0,r,t,1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def d5(c,t):
    ocean(c,t,hx("E8613A"),hx("FBD68C")); sun(c,540,1080,180,hx("FFE9B0")); yy,r=ride(540,t,1330,2,12,160,1.2); gom(c,540,yy,1.1,r,t,1); sea(c,1380,t,2,12,160,1.2,OC1,None,.4); days(c,int(40+35*io(t/2.4)),t,GOLD,CREAM,39,76)
def d6(c,t):
    night(c,t); c.move_to(700,1200); c.curve_to(820,1150,960,1150,1100,1200); c.line_to(1100,1210); c.line_to(700,1210); c.close_path(); c.set_source_rgb(*hx("12263A")); c.fill()
    for i in range(7): glow(c,760+i*45,1195,30,GOLD,.6+.3*math.sin(t*3+i))
    sea(c,1210,t,1,14,170,1.2,hx("1F3E5A"),hx("3F6A88")); yy,r=ride(330,t,1330,2,16,180,1.3); gom(c,330,yy,1.0,r,t,1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4)
def d7(c,t):
    sky(c,hx("3A8FA0"),hx("F6D9A0")); poly(c,[(500,1200),(640,1120),(900,1100),(1100,1140),(1100,1200)],hx("3F7A4A")); sea(c,1200,t,1,12,170,1.2,OC2,hx("4FB0B4")); yy,r=ride(380,t,1330,2,14,170,1.2); gom(c,380,yy,1.0,r,t,1); boat(c,820-50*t,1340,.6,0,t,0)
    for i in range(6): bird(c,380+80*math.cos(t*2+i),1000+40*math.sin(t*3+i*2),.7,t+i)
    sea(c,1370,t,2,14,170,1.2,OC1,None,.4)
def d8(c,t):
    sky(c,hx("E59A62"),hx("F9E3B4")); sun(c,820,1040,90,hx("FFF3CF")); poly(c,[(-40,1240),(200,1140),(600,1150),(1120,1230),(1120,1260),(-40,1260)],hx("3F7A4A")); sea(c,1250,t,1,10,150,1,OC2,hx("4FB0B4"))
    for i,x in enumerate((360,470,580)): stand(c,x,1520,240,JK[i],hx("22303C"),hx("8A5A3A"),arms=(2.4+.3*math.sin(t*5+i),-.2))
    stand(c,720,1530,250,hx("D9C9A8"),hx("22303C"),hx("D0986F"),lean=.08)
def d9(c,t):
    ocean(c,t,hx("2F5F8A"),hx("C9D3D6")); yy,r=ride(540,t,1330,2,16,180,1.3); gom(c,540,yy,1.0,r,t,1); sea(c,1360,t,2,16,180,1.3,OC1,None,.4); 
    c.save(); c.translate(540,1700); u=io(t/2); c.set_line_width(6); c.set_source_rgba(*GOLD,.8); c.move_to(-420,0); c.curve_to(-200,-80*u,200,80*u,420*u,-20); c.stroke(); c.restore()
def d10(c,t): ocean(c,t,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1000,100,hx("FFF3CF")); yy,r=ride(540,t,1330,2,14,170,1.2); gom(c,540,yy,1.0,r,t,1); sea(c,1360,t,2,14,170,1.2,OC1,None,.4); brand(c,t,GOLD)
TL=[(d1,1,0,[[("Parte 2.",400,120,CREAM)],[("Steven è solo",520,96,INK),("nell’Atlantico.",620,96,RDT)]],None,.1),
(d2,1,0,[[("Due distillatori solari:",400,80,INK),("mezzo litro d’acqua al giorno.",495,64,RDT)]],None,.3),
(d3,1,0,[[("Caccia i pesci",400,104,CREAM),("con un arpione.",510,100,GOLD)]],None,.2),
(d4,1,0,[[("Nove navi passano.",400,96,INK)],[("Nessuna lo vede.",505,96,RDT)]],None,.3),
(d5,1,0,[[("Perde un terzo",400,104,CREAM),("del suo peso.",510,104,INK)]],None,.3),
(d6,1,0,[[("20 aprile, sera:",400,100,CREAM),("luci all’orizzonte.",510,90,GOLD)]],None,.4),
(d7,1,0,[[("Tre pescatori vedono",400,84,INK),("gli uccelli sopra il gommone.",495,64,RDT)]],None,.4),
(d8,1,0,[[("Giorno 76.",400,120,INK)],[("È salvo.",530,120,RDT)]],None,.9),
(d9,1,0,[[("3.300 km",400,120,CREAM),("alla deriva.",530,110,GOLD)]],None,.6),
(d10,1,0,[[("Tu avresti",400,108,INK),("resistito?",515,108,RDT)]],4.5,0)]
AU=dict(amb='wind',boom=(1,.4),bg=.6,sea=(0,1,3,4,5,6,8,9),hits=[(7,.4,'horn')],maj=(6,7,8,9),still=(2,))
HOOK=1; addhook(TL,d4,0,["Nove navi","ti passano accanto.","Nessuna si ferma"],1.15,1250)
