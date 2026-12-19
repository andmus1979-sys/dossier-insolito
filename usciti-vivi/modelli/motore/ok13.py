from s16 import *
D0,D1,D2,D3=hx("04141F"),hx("0A2C3D"),hx("124A5C"),hx("1F6F7E"); SKB=hx("6A4330"); YE=hx("F2B83A"); HU=hx("C8452F"); HU2=hx("8E2A22")
def deep(c,t,a=D3,b=D0):
    sky(c,a,b)
    for i in range(4): x=180+i*250+30*math.sin(t*.6+i); g=C.LinearGradient(0,0,0,1100); g.add_color_stop_rgba(0,*N4,.22); g.add_color_stop_rgba(1,*N4,0); c.move_to(x-40,-10); c.line_to(x+60,-10); c.line_to(x+190,1100); c.line_to(x-190,1100); c.close_path(); c.set_source(g); c.fill()
def bubbles(c,t,x,y,n=16,w=60,h=800,seed=3,a=.7):
    R=random.Random(seed)
    for i in range(n): u=(t*R.uniform(.25,.6)+R.random())%1; r=R.uniform(5,20); X=x+R.uniform(-w,w)*(.4+u)+12*math.sin(t*4+i); Y=y-h*u; c.arc(X,Y,r,0,7); c.set_source_rgba(*hx("BFE8EA"),a*(1-u)); c.set_line_width(4); c.stroke(); c.arc(X-r*.3,Y-r*.3,r*.25,0,7); c.fill()
def tugb(c,x,y,s,rot,lit=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.rectangle(-150,-190,210,120); c.set_source_rgb(*hx("F5EBD6")); c.fill(); c.rectangle(-110,-270,150,84); c.fill(); c.rectangle(-122,-284,176,16); c.set_source_rgb(*YE); c.fill(); c.rectangle(-60,-360,12,80); c.set_source_rgb(*INK); c.fill(); c.rectangle(80,-200,50,130); c.set_source_rgb(*YE); c.fill(); c.rectangle(80,-200,50,24); c.set_source_rgb(*INK); c.fill()
    for i in range(3): c.rectangle(-98+i*46,-256,34,44); c.set_source_rgb(*hx("2B4A5A")); c.fill()
    for i in range(4): c.arc(-118+i*48,-130,15,0,7); c.set_source_rgb(*(GOLD if lit and i==2 else hx("2B4A5A"))); c.fill()
    c.move_to(-280,-84); c.line_to(250,-84); c.line_to(310,-120); c.curve_to(290,-20,260,40,220,60); c.line_to(-240,60); c.curve_to(-276,20,-284,-30,-280,-84); c.close_path(); c.set_source_rgb(*HU); c.fill(); c.move_to(-276,0); c.line_to(276,0); c.curve_to(262,36,240,50,220,60); c.line_to(-240,60); c.curve_to(-262,40,-272,20,-276,0); c.close_path(); c.set_source_rgb(*HU2); c.fill()
    for i in range(8): c.arc(-230+i*62,-62,17,0,7); c.set_source_rgb(*hx("2A2228")); c.fill()
    c.restore()
def seabed(c,y=1560):
    ridge(c,y,4,18,200,hx("2A4A4A")); ridge(c,y+120,9,16,170,hx("1C3638")); R=random.Random(2)
    for i in range(9): x=R.uniform(0,W); yy=y+R.uniform(60,160); [ (c.move_to(x+k*10,yy),c.curve_to(x+k*10-20,yy-40,x+k*14+20,yy-70,x+k*16,yy-R.uniform(80,130)),c.set_line_width(8),c.set_source_rgb(*hx("2F6A5A")),c.stroke()) for k in(-1,0,1)]
def oke(c,x,y,s,t,arm=None,wet=1):
    """busto, y = pelo dell'acqua"""
    c.save(); c.translate(x,y); z=s/100; c.scale(z,z); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*SKB); c.move_to(-34,40); c.curve_to(-40,-6,-26,-16,0,-18); c.curve_to(26,-16,40,-6,34,40); c.close_path(); c.fill(); c.rectangle(-8,-30,16,20); c.fill(); c.save(); c.translate(0,-46); c.scale(19,23); c.arc(0,0,1,0,7); c.restore(); c.fill(); c.save(); c.translate(0,-54); c.scale(20,17); c.arc(0,0,1,math.pi,0); c.restore(); c.close_path(); c.set_source_rgb(*hx("1A1214")); c.fill()
    if arm is not None:
        c.set_source_rgb(*SKB); c.move_to(26,-4); c.line_to(26+math.sin(arm)*34,-4-math.cos(arm)*34); c.set_line_width(13); c.stroke(); c.arc(26+math.sin(arm)*38,-4-math.cos(arm)*38,8,0,7); c.fill()
    c.restore()
def diver(c,x,y,s,t,fl=1,rot=0,lamp=1):
    c.save(); c.translate(x,y); c.scale(fl*s/100,s/100); c.rotate(rot); c.set_line_cap(C.LINE_CAP_ROUND); SU=hx("22303C"); c.set_source_rgb(*SU); k=8*math.sin(t*5)
    for d in(-1,1): c.move_to(-40,6); c.line_to(-86,10+d*k); c.line_to(-124,6+d*k*1.8); c.set_line_width(13); c.stroke(); poly(c,[(-120,d*k*1.8),(-172,-10+d*k*2.4),(-172,16+d*k*2.4),(-120,12+d*k*1.8)],YE)
    c.set_source_rgb(*SU); c.move_to(-40,4); c.line_to(22,0); c.set_line_width(34); c.stroke(); c.move_to(-34,-22); c.line_to(14,-24); c.set_line_width(17); c.set_source_rgb(*YE); c.stroke(); c.set_source_rgb(*SU); c.move_to(18,8); c.line_to(48,22); c.line_to(78,10); c.set_line_width(12); c.stroke(); c.arc(52,-6,21,0,7); c.set_source_rgb(*YE); c.fill(); c.save(); c.translate(60,-6); c.scale(13,12); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx("BFE8EA")); c.fill(); c.arc(50,-30,7,0,7); c.set_source_rgb(1,1,.9); c.fill(); c.restore()
    if lamp: z=s/100; m33lamp(c,x+fl*52*z,y-30*z,.12 if fl>0 else math.pi-.12,7.2*s)
def m33lamp(c,x,y,a,l,al=.26):
    c.move_to(x,y); c.line_to(x+math.cos(a-.24)*l,y+math.sin(a-.24)*l); c.line_to(x+math.cos(a+.24)*l,y+math.sin(a+.24)*l); c.close_path(); g=C.RadialGradient(x,y,0,x,y,l); g.add_color_stop_rgba(0,*GOLD,al*2); g.add_color_stop_rgba(1,*GOLD,0); c.set_source(g); c.fill()
def room(c,t,yw,dark=0,wall=hx("35606A")):
    c.set_source_rgb(*D0); c.paint(); c.rectangle(70,900,940,820); c.set_source_rgb(*wall); c.fill(); c.set_source_rgba(*D0,.35); [(c.rectangle(70+i*188,900,7,820),c.fill()) for i in range(6)]
    c.save(); c.translate(800,1130); c.arc(0,0,78,0,7); c.set_source_rgb(*GD2); c.fill(); c.arc(0,0,56,0,7); c.set_source_rgb(*D1); c.fill(); c.restore(); c.rectangle(170,900,30,170); c.set_source_rgb(*YE); c.fill(); c.rectangle(170,1040,150,30); c.fill()
    c.rectangle(50,880,980,30); c.rectangle(50,1710,980,30); c.rectangle(50,880,30,860); c.rectangle(1000,880,30,860); c.set_source_rgb(*HU2); c.fill()
GD2=hx("9AA6A8")
def water(c,t,yw,a=.72,col=hx("0F4A5E")):
    c.save(); c.rectangle(80,900,920,810); c.clip(); c.move_to(60,1720); [c.line_to(x,yw+8*math.sin(x/70+t*2.4)+4*math.sin(x/31-t*3)) for x in range(60,1040,16)]; c.line_to(1040,1720); c.close_path(); c.set_source_rgba(*col,a); c.fill_preserve(); c.set_line_width(7); c.set_source_rgba(*hx("9FDCE0"),.8); c.stroke(); c.restore()
def s1(c,t):
    deep(c,t); seabed(c,1580); glow(c,500,1500,330,GOLD,.30); tugb(c,540,1395,1.0,math.pi+.07,1); bubbles(c,t,720,1330,14,40,700); ridge(c,1640,6,14,180,hx("16302F")); text(c,"Storia vera, Nigeria 2013",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("1A2F4A"),hx("7FA0AC")); cloud(c,250,860,130,hx("3F5A70"),3); cloud(c,830,820,150,hx("35506A"),5); sea(c,1200,t,1,60,210,1.9,hx("3F7288"),hx("5C93A8")); u=io((t-.7)/1.7); tugb(c,540,1300+40*u,.85,.10*math.sin(t*2)-1.5*u); sea(c,1370,t,2,80,230,2.2,hx("2C5F78"),None,.5); sea(c,1600,t,4,70,260,2.0,DK,None,.6); rain(c,t,.4,120)
def s3(c,t):
    deep(c,t,hx("3F90A4"),D0); u=io(t/2.8); seabed(c,1640); tugb(c,540,1010+420*u,.9,math.pi+.25*(1-u)+.07); bubbles(c,t,420,1150+380*u,16,90,700,4); bubbles(c,t,700,1150+380*u,12,60,600,8)
    c.set_source_rgba(*CREAM,.6); c.set_line_width(5); c.move_to(985,860); c.line_to(985,1640); c.stroke()
    for i in range(4): y=860+i*260; c.move_to(960,y); c.line_to(1010,y); c.stroke()
def s4(c,t):
    room(c,t,1); yw=1640-250*io(t/2.6); glow(c,540,1100,460,GOLD,.25); stand(c,470,1700,430,CREAM,hx("22303C"),SKB,None,arms=(1.6+.2*math.sin(t*6),-1.6-.2*math.sin(t*5)),lean=.06); c.arc(470+30,1700-430*.865,33,math.pi,0); c.set_source_rgb(*hx("1A1214")); c.fill(); water(c,t,yw,.68)
def s5(c,t):
    room(c,t,1); glow(c,520,1080,420,GOLD,.22); oke(c,500,1250+6*math.sin(t*2.4),330,t); water(c,t,1250,.74); bubbles(c,t,760,1690,8,60,400,5); c.set_source_rgb(*GOLD); c.set_line_width(6); c.move_to(930,925); c.line_to(930,1235); c.stroke(); poly(c,[(930,912),(916,940),(944,940)],GOLD); poly(c,[(930,1248),(916,1220),(944,1220)],GOLD)
def s6(c,t):
    c.set_source_rgb(*hx("020A10")); c.paint(); glow(c,540,1230,480,D3,.6); oke(c,540,1360+6*math.sin(t*2),360,t); c.rectangle(0,1370,W,H); c.set_source_rgba(*hx("03131C"),.94); c.fill(); c.set_source_rgba(*hx("02090E"),.42); c.paint()
    for i in range(3): u=((t*.5+i/3)%1); c.save(); c.translate(540,1385); c.scale(150+330*u,20+34*u); c.arc(0,0,1,0,7); c.restore(); c.set_line_width(4); c.set_source_rgba(*N4,.4*(1-u)); c.stroke()
def s7(c,t):
    deep(c,t,D2,D0); seabed(c,1600); tugb(c,690,1440,.85,math.pi+.07); diver(c,190+40*t,1080+12*math.sin(t*2),150,t,1,.22); diver(c,120+30*t,1330+10*math.sin(t*2+1),120,t+1,1,.1); bubbles(c,t,280+40*t,1030,8,20,420,7)
def s8(c,t):
    c.set_source_rgb(*D0); c.paint(); glow(c,420,1290,620,GOLD,.42); glow(c,420,1290,300,(1,1,.9),.35); u=io((t-.3)/1.2); c.save(); c.translate(980-250*u,1330); c.rotate(-.06+.03*math.sin(t*3)); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*SKB); c.move_to(420,40); c.line_to(60,6); c.set_line_width(120); c.stroke(); c.save(); c.scale(105,82); c.arc(0,0,1,0,7); c.restore(); c.fill()
    for i,(a,l) in enumerate(((-.34,190),(-.12,225),(.08,215),(.28,175))): w=.05*math.sin(t*5+i); c.move_to(-50,-48+i*32); c.line_to(-50-math.cos(a+w)*l*.55,-48+i*32+math.sin(a+w)*l*.55); c.line_to(-50-math.cos(a*.5+w)*l,-48+i*32+math.sin(a*.8+w)*l); c.set_line_width(36); c.stroke()
    c.move_to(10,-50); c.line_to(-50,-140); c.line_to(-90,-165); c.set_line_width(40); c.stroke(); c.restore(); bubbles(c,t,250,1650,12,150,800,6)
def s9(c,t):
    sky(c,hx("DCE6E2"),hx("F6EFDC")); ridge(c,1620,0,0,100,hx("8FA6A8")); c.rectangle(130,1080,820,400); c.set_source_rgb(*hx("F2EEE4")); c.fill()
    for X,d in((130,-1),(950,1)): c.save(); c.translate(X,1280); c.scale(90,200); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx("DAD6CC")); c.fill()
    c.rectangle(130,1080,820,400); c.set_source_rgb(*hx("F2EEE4")); c.fill(); c.rectangle(130,1400,820,80); c.set_source_rgb(*hx("D2CCBE")); c.fill(); c.rectangle(130,1130,820,20); c.set_source_rgb(*TEAL); c.fill()
    for X in(230,820): c.rectangle(X,1470,70,170); c.set_source_rgb(*hx("5C7478")); c.fill()
    c.arc(540,1285,128,0,7); c.set_source_rgb(*GD2); c.fill(); c.save(); c.arc(540,1285,104,0,7); c.clip(); c.set_source_rgb(*hx("3A6A78")); c.paint(); glow(c,540,1250,150,GOLD,.6); oke(c,540,1370,155,t,arm=.35+.25*math.sin(t*6)); c.restore()
    c.arc(300,1285,62,0,7); c.set_source_rgb(*CREAM); c.fill_preserve(); c.set_line_width(10); c.set_source_rgb(*INK); c.stroke(); a=t*2.2; c.move_to(300,1285); c.line_to(300+44*math.sin(a),1285-44*math.cos(a)); c.move_to(300,1285); c.line_to(300+28*math.sin(a/12),1285-28*math.cos(a/12)); c.set_line_width(8); c.stroke()
TEAL=hx("2F8E98")
def s10(c,t):
    sky(c,hx("E8613A"),hx("FBD68C")); sun(c,540,1200,210,hx("FFE9B0")); sea(c,1290,t,1,12,150,1.2,hx("2F8E98"),hx("4FB0B4")); yy,r=ride(540,t,1390,2,14,180,1.3); c.save(); c.translate(540,yy); c.rotate(r*.5); stand(c,0,-10,300,CREAM,hx("22303C"),SKB,None,arms=(2.6+.2*math.sin(t*6),-2.6-.2*math.sin(t*6))); c.arc(3,-10-300*.865-4,24,math.pi,0); c.set_source_rgb(*hx("1A1214")); c.fill(); c.move_to(-330,-60); c.line_to(330,-60); c.curve_to(310,10,270,50,220,60); c.line_to(-230,60); c.curve_to(-290,40,-322,0,-330,-60); c.close_path(); c.set_source_rgb(*HU); c.fill(); c.rectangle(-330,-64,660,16); c.set_source_rgb(*CREAM); c.fill(); c.restore(); sea(c,1420,t,2,14,180,1.3,hx("1F6478"),None,.4); sea(c,1640,t,3,20,200,1.1,hx("123A55"),None,.4)
def s11(c,t):
    deep(c,t,hx("3F90A4"),D1); seabed(c,1640); tugb(c,690,1505,.62,math.pi+.07,1); glow(c,670,1560,190,GOLD,.3); diver(c,230+14*t,1260+12*math.sin(t*2),140,t,1,.15); bubbles(c,t,330,1220,8,20,300,7); brand(c,t,GOLD)
TL=[(s1,1,0,[[("60 ore",400,124,CREAM)],[("in fondo",520,112,CREAM),("al mare.",637,112,GOLD)]],None,.4),
(s2,1,0,[[("26 maggio 2013.",400,92,CREAM)],[("La nave si ribalta.",505,88,ROSE)]],None,.4),
(s3,1,0,[[("Affonda",400,112,CREAM),("a 30 metri.",515,108,GOLD)]],None,.7),
(s4,1,0,[[("Harrison Okene",400,98,CREAM),("è il cuoco di bordo.",505,82,GOLD)]],None,.2),
(s5,1,0,[[("Trova una bolla d’aria.",400,78,CREAM)],[("È alta poco più di un metro.",495,66,GOLD)]],None,0),
(s6,1,0,[[("Buio totale.",400,108,CREAM)],[("Resta lì due giorni e mezzo.",505,66,GOLD)]],None,.1),
(s7,1,0,[[("Arrivano i sommozzatori.",400,72,CREAM)],[("Cercano corpi.",500,96,ROSE)]],None,.3),
(s8,1,0,[[("Nel buio,",400,108,CREAM),("una mano si muove.",510,90,GOLD)]],None,.8),
(s9,1,0,[[("Poi altre 60 ore",400,96,INK),("in camera iperbarica.",505,80,RDT)]],None,.2),
(s10,1,0,[[("Erano in 12 a bordo.",400,86,CREAM)],[("Solo lui è vivo.",510,104,INK)]],None,.9),
(s11,1,0,[[("Tu avresti",400,104,CREAM),("resistito al buio?",510,94,GOLD)]],4.5,0)]
def WIPE(c,y):
    for x in range(0,W+20,20): c.line_to(x,y+50*math.sin(x/120)+18*math.sin(x/41))
AU=dict(amb='cave',boom=(1,1.5),sea=(1,9),hits=[(6,.6,'tap')],maj=(8,9,10),still=(5,))

HOOK=1; addhook(TL,s8,1.3,['30 metri', 'sott’acqua.', 'Una mano si muove.'],1.15,1300)
