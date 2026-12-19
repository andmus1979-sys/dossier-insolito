from s16 import *
PK=hx("8A5638"); PK2=hx("6A3F2A"); SKA=hx("C98A62"); FUR=hx("F0E4CC"); HR=hx("1E1618")
def ada(c,x,y,s,arms=(.25,-.25),sit=0,fl=1,hold=None):
    c.save(); c.translate(x,y); c.scale(fl*s/200,s/200); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*PK2)
    if not sit:
        for X in(-16,16): c.move_to(X,-50); c.line_to(X,-8); c.set_line_width(21); c.stroke(); c.move_to(X-2,-5); c.line_to(X+12,-5); c.set_line_width(12); c.stroke()
    dy=34 if sit else 0; c.translate(0,dy); c.move_to(-40,-44); c.line_to(-24,-126); c.curve_to(-14,-140,14,-140,24,-126); c.line_to(40,-44); c.close_path(); c.set_source_rgb(*PK); c.fill(); c.move_to(-41,-44); c.line_to(41,-44); c.set_line_width(13); c.set_source_rgb(*FUR); c.stroke(); c.rectangle(-31,-84,62,6); c.set_source_rgb(*RED); c.fill()
    for k,a in enumerate(arms): X=22 if k==0 else -22; kx,ky=X+math.sin(a)*30,-118+math.cos(a)*30; fx,fy=kx+math.sin(a*1.15)*26,ky+math.cos(a*1.15)*26; c.move_to(X,-118); c.line_to(kx,ky); c.line_to(fx,fy); c.set_line_width(17); c.set_source_rgb(*PK); c.stroke(); c.arc(fx,fy,9,0,7); c.set_source_rgb(*FUR); c.fill()
    c.arc(0,-154,29,0,7); c.set_source_rgb(*FUR); c.fill(); c.arc(0,-154,20,0,7); c.set_source_rgb(*SKA); c.fill(); c.save(); c.arc(0,-154,20,0,7); c.clip(); c.move_to(-22,-150); c.curve_to(-18,-168,-4,-168,0,-166); c.curve_to(4,-168,18,-168,22,-150); c.line_to(24,-180); c.line_to(-24,-180); c.close_path(); c.set_source_rgb(*HR); c.fill(); c.restore(); c.restore()
def cat(c,x,y,s,t,fl=1,col=hx("2E2A30"),w=CREAM):
    c.save(); c.translate(x,y); c.scale(fl*s/100,s/100); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*col); c.move_to(-26,-8); c.curve_to(-60,-6,-64,-40,-50+6*math.sin(t*2.5),-58); c.set_line_width(10); c.stroke(); c.move_to(-34,0); c.curve_to(-36,-46,-10,-62,8,-62); c.curve_to(26,-56,28,-20,26,0); c.close_path(); c.fill(); c.arc(12,-72,20,0,7); c.fill(); poly(c,[(-6,-80),(-4,-104),(10,-90)],col); poly(c,[(16,-90),(28,-104),(31,-80)],col); c.save(); c.translate(16,-34); c.scale(9,20); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*w); c.fill()
    if (t%2.6)>.14:
        for X in(8,22): c.arc(X,-74,3.6,0,7); c.set_source_rgb(*GOLD); c.fill()
    c.restore()
def fox(c,x,y,s,t,fl=1):
    c.save(); c.translate(x,y); c.scale(fl*s/100,s/100); F=hx("8A7A70"); F2=hx("5E5450"); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*F2); [(c.move_to(X,-34),c.line_to(X+6*math.sin(t*8+X),0),c.set_line_width(9),c.stroke()) for X in(-30,-18,20,32)]; c.set_source_rgb(*F); c.save(); c.translate(0,-44); c.scale(46,21); c.arc(0,0,1,0,7); c.restore(); c.fill(); c.move_to(-40,-48); c.curve_to(-86,-74,-108,-40,-92,-20); c.curve_to(-76,-18,-56,-30,-40,-38); c.close_path(); c.fill(); c.arc(50,-66,19,0,7); c.fill(); poly(c,[(60,-76),(86,-58),(60,-52)],F); poly(c,[(36,-78),(38,-100),(52,-84)],F); poly(c,[(54,-84),(64,-100),(66,-78)],F); c.arc(85,-58,4,0,7); c.set_source_rgb(*INK); c.fill(); c.arc(60,-68,3,0,7); c.fill(); c.restore()
def bear(c,x,y,s,t,fl=1):
    c.save(); c.translate(x,y); c.scale(fl*s/100,s/100); F=hx("FBF4E2"); F2=hx("DCCFB2"); c.set_line_cap(C.LINE_CAP_ROUND)
    for k,X in enumerate((-58,-34,34,58)): a=7*math.sin(t*4+k*1.6); c.move_to(X,-50); c.line_to(X+a,-6); c.set_line_width(27); c.set_source_rgb(*(F2 if k%2 else F)); c.stroke()
    c.move_to(-84,-52); c.curve_to(-90,-112,-40,-124,10,-112); c.curve_to(50,-106,70,-110,92,-112); c.curve_to(110,-112,118,-100,132,-94); c.curve_to(142,-88,136,-76,122,-78); c.curve_to(104,-74,96,-72,84,-60); c.curve_to(70,-36,40,-36,0,-36); c.curve_to(-50,-36,-80,-36,-84,-52); c.close_path(); c.set_source_rgb(*F); c.fill(); c.arc(90,-114,8,0,7); c.fill(); c.arc(136,-88,5,0,7); c.set_source_rgb(*INK); c.fill(); c.arc(110,-99,3.4,0,7); c.fill(); c.restore()
def s1(c,t):
    sky(c,hx("24386A"),hx("F0A878")); stars(c,t,70,600); mount(c,1230,5,170,9,I4,I2); ice(c,1290,4); tent(c,820,1390,1.05,1); ridge(c,1400,8,8,150,I0,14); ada(c,470,1620,430); cat(c,690,1625,150,t,-1); ice(c,1630,12,I1,I2); snow(c,t,80,160); text(c,"Storia vera, 1923",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("4F9FB0"),hx("F6E3B4")); sun(c,840,880,75,hx("FFF3CF")); sea(c,1230,t,1,8,130,1.1,I3,hx("8FC0CC")); tall(c,300-30*t,1290,.55,.01*math.sin(t*2),1); sea(c,1310,t,2,10,150,1.2,I4,None,.4); ridge(c,1480,6,14,180,hx("8A8F8A"),18); 
    for i in range(4): man2(c,370+i*135,1640+(i%2)*16,290,i)
    ada(c,230,1650,270); [(c.rectangle(80+k*70,1650-60*(k%2),66,60),c.set_source_rgb(*(hx("9A6A44"),hx("7A5034"))[k%2]),c.fill()) for k in(0,1)]; ridge(c,1650,12,10,150,hx("5F6A6C"),16)
def s3(c,t):
    c.set_source_rgb(*hx("2A1A22")); c.paint(); poly(c,[(-60,1800),(540,840),(1140,1800)],hx("7A5034")); poly(c,[(540,840),(1140,1800),(780,1800)],hx("5F3C2A")); glow(c,760,1330,620,GOLD,.55); c.move_to(760,860+330); c.line_to(760,1240); c.set_line_width(5); c.set_source_rgb(*INK); c.stroke(); c.rectangle(728,1240,64,80); c.set_source_rgb(*GOLD); c.fill(); c.rectangle(720,1226,80,16); c.rectangle(720,1318,80,16); c.set_source_rgb(*INK); c.fill()
    u=math.sin(t*4.2); ada(c,430,1690,520,arms=(1.0+.16*u,-.7),sit=1); c.move_to(270,1690); c.curve_to(330,1560,640,1560,720,1690); c.close_path(); c.set_source_rgb(*FUR); c.fill(); [(c.arc(330+i*48,1660-18*(i%2),7,0,7),c.set_source_rgb(*hx("C9B58E")),c.fill()) for i in range(8)]; c.move_to(560+24*u,1530-40*u); c.line_to(590,1625); c.set_line_width(4); c.set_source_rgb(*RED); c.stroke(); cat(c,850,1700,150,t,-1); c.rectangle(-10,1690,W+20,260); c.set_source_rgb(*hx("3A2430")); c.fill()
def s4(c,t):
    c.set_source_rgb(*hx("2A1A22")); c.paint(); c.rectangle(-10,860,W+20,780); c.set_source_rgb(*hx("5F3C2A")); c.fill(); [(c.rectangle(i*136-6,860,6,780),c.set_source_rgba(*INK,.25),c.fill()) for i in range(9)]; glow(c,540,1200,560,GOLD,.35)
    for y in(1120,1380): c.rectangle(110,y,860,28); c.set_source_rgb(*hx("9A6A44")); c.fill()
    n=12; gone=int(min(n-1,max(0,(t-.4)*6)))
    for k in range(n):
        x=180+(k%6)*130; y=1120+260*(k//6); a=1 if k<n-gone else 0
        if a: c.rectangle(x-40,y-110,80,110); c.set_source_rgb(*(hx("D9D2C4"),hx("C9A25A"),hx("B8C4C4"))[k%3]); c.fill(); c.rectangle(x-40,y-78,80,44); c.set_source_rgb(*(RED,hx("2F6E8A"),hx("5A6A4A"))[k%3]); c.fill()
    c.rectangle(-10,1640,W+20,320); c.set_source_rgb(*hx("3A2430")); c.fill(); cat(c,760,1660,210,t,-1)
def s5(c,t):
    sky(c,hx("5C7A92"),hx("D6DEDC")); mount(c,1200,8,150,8,hx("6E93A8"),I1); ice(c,1270,5,hx("E4EEEE"),I1)
    for i in range(3): man2(c,520+i*130+34*t,1440-14*i-6*t,200-8*i,i,ph=t*4.6+i*1.3,lean=.14)
    c.rectangle(380+34*t,1420,90,16); c.set_source_rgb(*WD); c.fill(); c.rectangle(390+34*t,1384,70,36); c.set_source_rgb(*hx("B48A5A")); c.fill(); ice(c,1480,9,I1,I2); ada(c,200,1720,330,arms=(2.5+.2*math.sin(t*6),-.2)); cat(c,350,1725,110,t); ridge(c,1725,13,9,150,I0,14); snow(c,t,230,330,-420)
def s6(c,t):
    sky(c,hx("0F1E3E"),hx("3F6A88")); stars(c,t,150,1050)
    for k in range(3):
        c.move_to(-20,820+k*70); [c.line_to(x,820+k*70+46*math.sin(x/170+t*.7+k)) for x in range(-20,W+40,30)]; [c.line_to(x,720+k*70+46*math.sin(x/170+t*.7+k)) for x in range(W+20,-40,-30)]; c.close_path(); c.set_source_rgba(*hx("6FD0A8"),.13); c.fill()
    mount(c,1260,11,130,9,hx("2A4A68"),hx("6A93A8")); ridge(c,1380,4,9,150,hx("8FB6C4"),14); tent(c,700,1540,1.8,1); ridge(c,1545,7,8,160,hx("6E9BB0"),12); ada(c,300,1700,330,arms=(.1,-.1)); cat(c,450,1705,115,t,-1); ridge(c,1705,13,10,170,hx("4A7A94"),12)
def s7(c,t):
    sky(c,hx("4F9FB0"),hx("F6E3C4")); sun(c,200,900,70,hx("FFF3CF")); mount(c,1230,5,150,9,I3,I1); ice(c,1310,4); fox(c,860-90*max(0,t-.8),1470-20*abs(math.sin(t*6)),190,t,-1); ice(c,1480,9,I1,I2); ada(c,290,1700,410,arms=(1.2+.05*math.sin(t*3),-.2)); c.save(); c.translate(560,1690); c.set_line_width(13); c.set_source_rgb(*hx("5F6A6C")); c.arc(0,0,80,math.pi,0); c.stroke(); c.move_to(-110,0); c.line_to(110,0); c.stroke(); [poly(c,[(-74+i*30,-2),(-62+i*30,-30),(-50+i*30,-2)],hx("5F6A6C")) for i in range(5)]; c.restore(); ridge(c,1700,12,9,150,I0,14); snow(c,t,50,150)
def s8(c,t):
    sky(c,hx("1A2F4A"),hx("C98A6A")); mount(c,1240,11,160,8,hx("2F5570"),I2); ice(c,1330,5,hx("CFE3E6"),I2); glow(c,360,1420,420,hx("FFC070"),.5); bear(c,830+8*math.sin(t*2),1530,250,t,-1); ice(c,1545,9,hx("B7D2D8"),I2); ada(c,250,1710,380,arms=(2.3+.15*math.sin(t*9),-2.4-.12*math.sin(t*8)))
    for k in range(3): h=90+30*math.sin(t*13+k*2); x=470+(k-1)*34; c.move_to(x-32,1705); c.curve_to(x-40,1705-h*.6,x,1705-h*.7,x+6*math.sin(t*9+k),1705-h*(1.5 if k==1 else 1)); c.curve_to(x+12,1705-h*.6,x+42,1705-h*.5,x+32,1705); c.close_path(); c.set_source_rgb(*(hx("F08A3A") if k!=1 else hx("FFD070"))); c.fill()
    ridge(c,1705,13,8,170,hx("7FA6B4"),12)
def s9(c,t):
    sky(c,hx("4F9FB0"),hx("F9E6B8")); sun(c,840,900,80,hx("FFF3CF")); sea(c,1230,t,1,9,130,1.1,I3,hx("8FC0CC")); tall(c,720-34*t,1315,.8,.015*math.sin(t*2),1); sea(c,1345,t,2,12,160,1.2,I4,None,.4); ridge(c,1520,6,14,180,hx("8A8F8A"),18); ada(c,300,1710,400,arms=(2.6+.25*math.sin(t*8),-2.6-.25*math.sin(t*7))); cat(c,520,1712,140,t); ridge(c,1710,12,10,150,hx("5F6A6C"),16)
def s10(c,t):
    sky(c,hx("E8613A"),hx("FBD68C")); sun(c,540,1180,230,hx("FFE9B0")); sea(c,1330,t,1,10,140,1.1,hx("2F8E98"),hx("4FB0B4")); ada(c,480,1590,480,arms=(.9,-.25)); cat(c,700,1590,200,t,-1); c.rectangle(-10,1585,W+20,360); c.set_source_rgb(*WD); c.fill(); [(c.rectangle(-10,1585+i*70,W+20,6),c.set_source_rgba(*INK,.3),c.fill()) for i in range(5)]; c.set_source_rgb(*WD2); c.rectangle(-10,1460,W+20,18); c.fill(); [(c.rectangle(40+i*200,1460,16,126),c.fill()) for i in (0,1,3,4,5)]
def s11(c,t):
    sky(c,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1000,100,hx("FFF3CF")); mount(c,1250,5,140,9,I3,I1); ice(c,1320,4); ada(c,420,1600,390); cat(c,620,1605,140,t,-1); ice(c,1610,12,I1,I2); brand(c,t)
TL=[(s1,1,0,[[("Sola nell’Artico.",400,104,CREAM)],[("Con un gatto.",520,108,GOLD)]],None,.9),
(s2,1,0,[[("Settembre 1921.",400,94,INK)],[("In cinque sbarcano sull’isola.",500,66,RDT)]],None,.1),
(s3,1,0,[[("Ada Blackjack cuce",400,86,CREAM),("i vestiti di pelliccia.",500,82,GOLD)]],None,.2),
(s4,1,0,[[("Dopo un anno",400,104,CREAM),("il cibo finisce.",510,102,ROSE)]],None,.6),
(s5,1,0,[[("In tre vanno a cercare aiuto.",400,64,INK)],[("Non torneranno.",500,94,RDT)]],None,.1),
(s6,1,0,[[("Il quarto si ammala",400,88,CREAM),("e muore a giugno.",500,86,GOLD)]],None,.3),
(s7,1,0,[[("Ada impara da sola",400,86,INK),("a cacciare.",505,98,RDT)]],None,.5),
(s8,1,0,[[("E a difendersi",400,102,CREAM),("dagli orsi polari.",510,94,GOLD)]],None,.5),
(s9,1,0,[[("Agosto 1923.",400,104,INK)],[("Arriva una nave.",510,94,RDT)]],None,.6),
(s10,1,0,[[("Ada è salva.",400,114,CREAM)],[("E anche il gatto.",515,96,INK)]],None,.9),
(s11,1,0,[[("Tu avresti resistito",400,90,INK),("da solo?",505,104,RDT)]],4.5,0)]
AU=dict(amb='wind',boom=(4,.1),bg=.12,sea=(1,8),hits=[(8,.5,'horn')],maj=(8,9,10),still=(5,))

HOOK=1; addhook(TL,s8,1.0,['Sola nell’Artico.', 'Fuori dalla tenda,', 'un orso polare.'],1.25,1450)
