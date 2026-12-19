from s16 import *
GX=140; HY=0; WH=hx("F2EEE4"); SH=hx("C3CCD2"); OR2=hx("E2703A"); SKN=hx("D9A07A")
JK2=(hx("C8452F"),hx("2F6E8A"),hx("E0A63E"),hx("5A6A4A"),hx("7A4A34"))
def guy(c,x,y,s,i,**k): stand(c,x,y,s,JK2[i%5],hx("22303C"),SKN,"wool" if i%3 else None,hatc=(CREAM,hx("2F7E98"),RED)[i%3],**k)
def fuse(c,x,y,s,rot,lit=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.move_to(-330,-70); c.curve_to(-300,-120,-230,-128,-180,-128); c.line_to(250,-128); c.line_to(228,-96); c.line_to(262,-64); c.line_to(232,-28); c.line_to(256,10); c.line_to(230,40); c.line_to(-210,40); c.curve_to(-290,36,-340,-10,-330,-70); c.close_path(); c.set_source_rgb(*WH); c.fill_preserve(); c.save(); c.clip(); c.rectangle(-400,-10,800,80); c.set_source_rgb(*SH); c.fill(); c.rectangle(-400,-34,800,14); c.set_source_rgb(*OR2); c.fill(); c.restore(); c.new_path()
    poly(c,[(250,-128),(228,-96),(262,-64),(232,-28),(256,10),(230,40),(206,40),(206,-128)],hx("3A4450"))
    for i in range(8): c.save(); c.translate(-170+i*46,-74); c.scale(12,17); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*(GOLD if lit and i%3!=1 else hx("2B3A4A"))); c.fill()
    poly(c,[(-316,-84),(-284,-112),(-250,-112),(-250,-80)],hx("2B3A4A")); c.restore()
    if lit: glow(c,x+20*s,y-70*s,360*s,GOLD,.30)
def liner(c,x,y,s,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-250,-30),(-330,-150),(-270,-150),(-170,-40)],OR2); c.move_to(-320,-20); c.curve_to(-200,-62,160,-62,230,-40); c.curve_to(290,-24,290,14,230,24); c.line_to(-180,30); c.close_path(); c.set_source_rgb(*WH); c.fill(); c.rectangle(-250,-6,500,9); c.set_source_rgb(*OR2); c.fill()
    for i in range(9): c.arc(-130+i*36,-26,8,0,7); c.set_source_rgb(*hx("2B3A4A")); c.fill()
    poly(c,[(40,-44),(110,-44),(70,120),(20,120)],SH); c.rectangle(20,40,90,26); c.set_source_rgb(*hx("8C97A0")); c.fill(); c.set_source_rgba(*INK,.5); c.rectangle(110,14,6,78); c.fill(); c.restore()
def s1(c,t):
    sky(c,hx("E8805A"),hx("F9DDB0")); sun(c,240,900,85,hx("FFF3CF")); mount(c,1250,42,470,7,hx("4A6A80"),I0); mount(c,1330,15,240,9,hx("33536A"),I1); ice(c,1330,4); fuse(c,640,1450,.95,-.07); ridge(c,1475,8,8,150,I0,14)
    for i in range(5): guy(c,GX+i*74,1600+(i%2)*26,200,i)
    ice(c,1640,12,I1,I2); snow(c,t,60,160); text(c,"Storia vera, Ande 1972",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("3A8FA0"),hx("F6E3B4")); sun(c,860,860,75,hx("FFF3CF")); cloud(c,200,1010,110,hx("F9EED2"),3); cloud(c,900,1080,120,hx("F3E2BC"),6); liner(c,330+90*t,1130+12*math.sin(t*2),.95,-.03); mount(c,1560,42,330,7,hx("4A6A80"),I0); mount(c,1760,33,300,6,hx("2F4F66"),I1)
def s3(c,t):
    sky(c,hx("5C6F86"),hx("C9D3D6")); mount(c,1200,42,400,7,hx("3F5A70"),I1); u=io((t)/1.3); sh=10*math.exp(-t*1.1); c.save(); c.translate(sh*math.sin(t*60),sh*math.cos(t*47)); c.save(); c.translate(540,1330); c.rotate(.2); c.rectangle(-1000,0,2200,1200); c.set_source_rgb(*I0); c.fill(); c.move_to(-1000,40); c.line_to(-200+420*u-225,8); c.line_to(-200+420*u-225,40); c.line_to(-1000,120); c.close_path(); c.set_source_rgb(*I2); c.fill(); c.save(); c.translate(-200+420*u,-18); c.scale(-1,1); fuse(c,0,0,.95,0); c.restore(); R=random.Random(3)
    c.save(); c.restore()
    for i in range(34): q=R.uniform(0,1); glow(c,-200+420*u-330+R.uniform(-160,700)*q,20-R.uniform(0,230)*q*(1-.5*u),R.uniform(40,120),(1,1,1),.55*(1-u*.65))
    c.restore(); c.restore(); snow(c,t,90,300,-240)
def s4(c,t):
    sky(c,hx("0B1430"),hx("2F4F72")); stars(c,t,150,1050); c.arc(860,880,52,0,7); c.set_source_rgb(*hx("F0EBDA")); c.fill(); mount(c,1280,42,430,7,hx("1F3550"),hx("6A8FA8")); ridge(c,1370,4,9,150,hx("7FA6BA"),14); fuse(c,560,1500,1.0,-.04,1); ridge(c,1530,8,8,150,hx("8FB6C8"),14); ridge(c,1700,12,10,170,hx("5C86A0"),12); snow(c,t,150,240,-260)
def s5(c,t):
    sky(c,hx("C9D9DC"),hx("F3F0E2")); ridge(c,1500,4,10,170,I1,14); c.save(); c.translate(540,1260); c.rotate(-.03); c.set_line_width(9); c.set_source_rgb(*hx("8C97A0")); c.move_to(250,-210); c.line_to(360,-500); c.stroke(); c.arc(360,-500,12,0,7); c.fill()
    c.rectangle(-330,-210,660,420); c.set_source_rgb(*hx("C8452F")); c.fill(); c.rectangle(-330,120,660,90); c.set_source_rgb(*hx("9A3024")); c.fill(); c.arc(-150,-30,130,0,7); c.set_source_rgb(*hx("2B2A30")); c.fill()
    for r in(30,60,90,118): c.arc(-150,-30,r+3*math.sin(t*22+r),0,7); c.set_line_width(5); c.set_source_rgb(*hx("6A6468")); c.stroke()
    c.rectangle(30,-150,260,90); c.set_source_rgb(*GOLD); c.fill(); c.set_source_rgb(*INK); [(c.rectangle(50+i*24,-140,4,30 if i%3 else 48),c.fill()) for i in range(10)]; c.set_source_rgb(*RED); c.rectangle(170+20*math.sin(t*2.2),-150,7,90); c.fill()
    for X in(90,220): c.arc(X,25,44,0,7); c.set_source_rgb(*CREAM); c.fill(); c.move_to(X,25); c.line_to(X+26,0); c.set_line_width(8); c.set_source_rgb(*INK); c.stroke()
    c.restore(); ridge(c,1470,9,10,140,I0,14); ridge(c,1650,3,10,150,I1,14); snow(c,t,60,170)
def s6(c,t):
    sky(c,hx("24384F"),hx("8FA6B2")); mount(c,1330,42,560,6,hx("3F5A70"),I0); ridge(c,1420,4,9,150,I1,14); fuse(c,640,1560,.85,-.04); u=io((t-.25)/1.3); R=random.Random(5); c.save(); c.translate(-900*(1-u),-500*(1-u)); poly(c,[(-600,900),(250,1130),(620,1340),(900,1440),(1000,1640),(400,1800),(-600,1900)],I0)
    for i in range(46): a=R.uniform(0,1); x=-200+1150*a; y=1010+560*a+R.uniform(-60,260)*(1-.4*a); c.arc(x+10*math.sin(t*8+i),y,R.uniform(40,120),0,7); c.set_source_rgb(*(I0 if i%3 else I1)); c.fill()
    c.restore(); ridge(c,1700,8,10,150,I0,16); snow(c,t,150,420,260)
def s7(c,t):
    sky(c,hx("3A6A90"),hx("F6D7A8")); mount(c,1270,42,480,7,hx("4A6A80"),I0); ice(c,1330,4); fuse(c,800,1430,.55,-.05); ridge(c,1445,8,7,150,I0,12); 
    for i in range(5): guy(c,680+i*62,1545+(i%2)*14,135,i+1,arms=(2.6+.3*math.sin(t*7+i),-.2))
    ridge(c,1560,11,8,170,I1,14)
    for i in range(3): guy(c,130+i*150+40*t,1730+6*i,300,i,ph=t*5+i*1.2,lean=.12,pack=hx("7A4A34"),fl=1)
    ridge(c,1735,6,8,150,I0,12); snow(c,t,50,150)
def s8(c,t):
    sky(c,hx("2F5F8A"),hx("F3C896")); sun(c,820,850,70,hx("FFF3CF")); mount(c,1200,61,330,7,hx("6A8FA4"),I0); mount(c,1380,42,380,6,hx("4A6A80"),I0); mount(c,1560,15,330,6,hx("2F4F66"),I1); P=[(-40,1700),(260,1560),(520,1470),(760,1330),(1130,1250),(1130,1930),(-40,1930)]; poly(c,P,I0); poly(c,[(-40,1800),(400,1640),(1130,1500),(1130,1930),(-40,1930)],I1)
    for i in range(2): x=330+i*200+22*t; y=1560-(x-330)*.46+(6 if i else 14); guy(c,x,y,200,i,ph=t*4.6+i*1.4,lean=.24,pack=hx("7A4A34"))
    snow(c,t,60,200,-160)
def horse(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(-s/100,s/100); B=hx("6A3F2A"); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*B)
    for X,d in((-46,-4),(-34,6),(34,-5),(46,5)): c.move_to(X,-60); c.line_to(X+d,-28); c.line_to(X+d*.6,0); c.set_line_width(9); c.stroke()
    c.save(); c.translate(0,-76); c.scale(62,27); c.arc(0,0,1,0,7); c.restore(); c.fill(); c.move_to(34,-90); c.line_to(72,-138); c.line_to(90,-140); c.line_to(112,-118); c.line_to(104,-108); c.line_to(82,-114); c.line_to(62,-72); c.close_path(); c.fill(); poly(c,[(76,-138),(80,-152),(86,-138)],B); c.move_to(34,-94); c.line_to(70,-140); c.set_line_width(9); c.set_source_rgb(*hx("2E1C18")); c.stroke(); c.move_to(-60,-82); c.curve_to(-84,-76,-78,-40+4*math.sin(t*3),-84,-26); c.stroke(); c.restore()
    c.save(); c.translate(x+4*s/100,y-92*s/100); z=s/100; c.scale(-z,z); c.set_source_rgb(*hx("2F3A4A")); c.move_to(0,0); c.line_to(12,34); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke(); poly(c,[(-24,4),(-12,-50),(14,-50),(26,4)],RED); c.rectangle(-21,-18,44,7); c.set_source_rgb(*GOLD); c.fill(); c.arc(2,-62,11,0,7); c.set_source_rgb(*SKN); c.fill(); c.rectangle(-20,-72,46,5); c.set_source_rgb(*INK); c.fill(); c.rectangle(-8,-86,22,16); c.fill(); c.restore()
def s9(c,t):
    sky(c,hx("4F9FB0"),hx("F9E6B8")); mount(c,1130,42,300,7,hx("6A8FA4"),I0); ridge(c,1130,4,22,200,hx("6E9A6A")); ridge(c,1220,8,16,170,hx("56835A")); horse(c,700,1330,235,t); ridge(c,1326,11,7,190,hx("4A7550")); sea(c,1400,t*2.2,2,12,90,2,hx("3F90A4"),hx("8FD0D4"),.9); ridge(c,1600,6,12,170,hx("B89A6A")); 
    for i in range(2): guy(c,230+i*150,1690,290,i,arms=(2.7+.3*math.sin(t*9+i),-2.6-.3*math.sin(t*8+i)))
    ridge(c,1700,9,12,150,hx("8A6A48"))
def copter(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(*hx("3A5A4A")); c.save(); c.scale(92,56); c.arc(0,0,1,0,7); c.restore(); c.fill(); poly(c,[(-60,-26),(-290,-34),(-290,-14),(-60,16)],hx("3A5A4A")); poly(c,[(-290,-80),(-262,-80),(-254,-14),(-296,-14)],OR2); c.move_to(20,-44); c.curve_to(74,-40,90,-14,88,8); c.line_to(22,8); c.close_path(); c.set_source_rgb(*hx("BFE0E4")); c.fill(); c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(-70,82); c.line_to(90,82); c.move_to(-34,50); c.line_to(-40,82); c.move_to(40,50); c.line_to(46,82); c.stroke(); c.rectangle(-5,-84,10,32); c.fill(); w=250*abs(math.cos(t*19))+40; c.rectangle(-w,-90,2*w,7); c.fill(); c.set_source_rgba(*INK,.14); c.rectangle(-270,-92,540,11); c.fill(); c.arc(-276,-50,34,0,7); c.fill(); c.restore()
def s10(c,t):
    sky(c,hx("E8613A"),hx("FBD68C")); sun(c,540,1130,190,hx("FFE9B0")); copter(c,300+60*t,920+HY+10*math.sin(t*3),.8,t); copter(c,820+50*t,800+HY+10*math.sin(t*3+1),.5,t+.4); mount(c,1280,42,330,7,hx("4A6A80"),I0); ridge(c,1330,6,12,200,I2,16); n=0
    for y,s,m in((1490,205,8),(1640,260,8)):
        for i in range(m): guy(c,W/2+(i-(m-1)/2)*(s*.54),y+6*abs(math.sin(t*5+n)),s,n,arms=(2.6+.2*math.sin(t*8+n),-2.6) if n%2==0 else (.12,-.12)); n+=1
    ridge(c,1650,4,8,160,I0,14); ridge(c,1790,7,10,200,I1,14)
def s11(c,t):
    sky(c,hx("3A8FA0"),hx("F6D9A0")); sun(c,830,960,90,hx("FFF3CF")); mount(c,1330,42,430,7,hx("4A6A80"),I0); mount(c,1470,15,260,7,hx("2F4F66"),I1); ridge(c,1500,4,9,170,I0,14)
    for i in range(2): guy(c,330+i*190,1640,300,i,pack=hx("7A4A34"))
    ridge(c,1650,9,10,150,I1,14); brand(c,t)
TL=[(s1,1,0,[[("72 giorni",400,118,CREAM)],[("tra le Ande,",520,110,CREAM),("nella neve.",635,110,CREAM)]],None,.2),
(s2,1,0,[[("13 ottobre 1972.",400,94,INK)],[("In 45 volano verso il Cile.",500,70,RDT)]],None,0),
(s3,1,0,[[("L’aereo cade",400,108,CREAM),("a oltre 3.600 metri.",510,88,GOLD)]],None,.5),
(s4,1,0,[[("Di notte si arriva",400,94,CREAM),("a 30 gradi sotto zero.",505,82,GOLD)]],None,.1),
(s5,1,0,[[("Alla radio sentono:",400,88,INK)],[("le ricerche sono finite.",500,80,RDT)]],None,.2),
(s6,1,0,[[("Poi una valanga",400,100,CREAM),("travolge l’aereo.",510,98,ROSE)]],None,.6),
(s7,1,0,[[("Nessuno verrà.",400,102,CREAM)],[("Allora partono loro.",510,86,INK)]],None,.4),
(s8,1,0,[[("Parrado e Canessa",400,90,CREAM),("camminano dieci giorni.",500,74,GOLD)]],None,.4),
(s9,1,0,[[("Oltre il fiume,",400,104,INK),("un uomo a cavallo.",510,92,RDT)]],None,.5),
(s10,1,0,[[("22 dicembre: i soccorsi.",400,78,CREAM)],[("In 16 sono vivi.",510,108,INK)]],None,.9),
(s11,1,0,[[("Tu avresti",400,104,INK),("attraversato le Ande?",510,82,RDT)]],4.5,0)]
AU=dict(amb='wind',boom=(2,.1),hits=[],maj=(8,9,10),still=(4,))

HOOK=1; addhook(TL,s6,0.55,['A 3.600 metri,', 'una valanga', 'travolge l’aereo.'],1.15,1350)
