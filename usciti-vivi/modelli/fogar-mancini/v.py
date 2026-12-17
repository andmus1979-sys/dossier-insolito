import base as B, math, random, cairocffi as C
from base import hx,mix,ease,io,text,sky,sun,limb,INK,CREAM,W,H
font=B.font; GP,GN=B.GP,B.GN
GOLD=hx("FFD98A"); ROSE=hx("FF9A6B"); ORG=hx("EE6A2C"); ORD=hx("B94A20"); RED=hx("C8372D"); RDD=hx("92262A")
def lines(c,L,t): pass
def days(c,n,lt,col,off,n0=None):
    k0=n0 if n0 is not None else n-1; k=k0+(n-k0)*io((lt-.2)/(1.6 if n-k0>1 else .3))
    for i in range(74):
        x=90+i*7.1; c.rectangle(x,248,4.2,30); c.set_source_rgba(*(col if i<k else off),1 if i<k else .30); c.fill()
    text(c,"Giorno %d"%max(1,int(k+.001)),640,277,44,col)
def swell(x,t,seed,A,L,sp): return A*math.sin(x/L+t*sp+seed*1.7)+A*.42*math.sin(x/(L*.47)-t*sp*.7+seed*3.1)+A*.2*math.sin(x/(L*.21)+t*sp*1.6+seed)
def sea(c,y,t,seed,A,L,sp,col,hi=None,foam=.0):
    P=[(x,y+swell(x,t,seed,A,L,sp)) for x in range(-20,W+40,20)]
    c.move_to(-20,H+10); [c.line_to(*p) for p in P]; c.line_to(W+20,H+10); c.close_path(); c.set_source_rgb(*col); c.fill()
    if hi:
        # lati in luce delle onde
        c.save(); c.move_to(-20,H+10); [c.line_to(*p) for p in P]; c.line_to(W+20,H+10); c.close_path(); c.clip()
        c.set_source_rgb(*hi); step=L*6.283/1.0
        for k in range(-2,6):
            xc=k*step-(t*sp+seed*1.7)*L%step-L*1.57
            c.move_to(xc,y-A*1.8); c.curve_to(xc+L*.9,y-A*.2,xc+L*1.3,y+A*.5,xc+L*2.2,y+A*1.5); c.curve_to(xc+L*1.1,y+A*1.5,xc+L*.35,y+A*1.4,xc-L*.5,y+A*2.6); c.curve_to(xc+L*.1,y+A*1.1,xc-L*.05,y,xc,y-A*1.8); c.close_path(); c.fill()
        c.restore()
    if foam:
        R=random.Random(seed*7); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgba(*CREAM,foam)
        for i in range(16):
            d=R.random(); x=(R.uniform(0,1400)-t*(30+80*d))%1400-160; yy=y+A+25+d*300; l=50+150*d; c.move_to(x,yy); c.curve_to(x+l*.3,yy-9,x+l*.6,yy-9,x+l,yy); c.set_line_width(3+5*d); c.stroke()
def person(c,x,y,s,col,jac,lean=0,arm=None,beard=0,t=0):
    """busto seduto: y = base"""
    c.save(); c.translate(x,y); c.scale(s/100,s/100); c.rotate(lean); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    c.set_source_rgb(*jac); c.move_to(-19,4); c.curve_to(-21,-34,-17,-46,0,-48); c.curve_to(17,-46,21,-34,19,4); c.close_path(); c.fill()
    for k in(0,1):
        a=arm if(arm is not None and k==1) else (.35 if k else -.35)
        ax=12 if k else -12; c.set_source_rgb(*jac); kx,ky=ax+math.sin(a)*24,-38+math.cos(a)*24; fx,fy=kx+math.sin(a*1.1)*22,ky+math.cos(a*1.1)*22; c.move_to(ax,-38); c.line_to(kx,ky); c.line_to(fx,fy); c.set_line_width(10); c.stroke(); c.arc(fx,fy,5.5,0,7); c.set_source_rgb(*col); c.fill()
    c.set_source_rgb(*col); c.arc(2,-63,13,0,7); c.fill()
    if beard: c.set_source_rgb(*hx("5A4234")); c.arc(5,-57,11,-.2,math.pi+.2); c.fill()
    c.restore()
def raft(c,x,y,s,rot,t,n=2,wave=0,beard=0,open_=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    # capottina
    c.move_to(-150,-30); c.curve_to(-140,-150,-60,-190,0,-192); c.curve_to(60,-190,140,-150,150,-30); c.close_path(); c.set_source_rgb(*ORG); c.fill()
    c.move_to(30,-190); c.curve_to(80,-180,142,-140,150,-30); c.line_to(95,-30); c.curve_to(95,-110,70,-165,30,-190); c.close_path(); c.set_source_rgb(*ORD); c.fill()
    c.move_to(-95,-28); c.curve_to(-90,-110,-40,-142,0,-142); c.curve_to(40,-142,88,-110,92,-28); c.close_path(); c.set_source_rgb(*hx("2A1420")); c.fill()
    if n>1: person(c,-42,-28,92,hx("C08A66"),hx("2F6E8A"),.05,None,beard,t)
    if n>0: person(c,38,-28,96,hx("C08A66"),hx("E8C15A"),-.04,(2.6+.35*math.sin(t*7)) if wave else None,beard,t)
    for yy,h,co in((-30,30,ORG),(-4,30,ORD)):
        c.move_to(-165+15,yy); c.line_to(165-15,yy); c.arc(150,yy+h/2,h/2+1,-math.pi/2,math.pi/2); c.line_to(-150,yy+h+1); c.arc(-150,yy+h/2,h/2+1,math.pi/2,math.pi*1.5); c.close_path(); c.set_source_rgb(*co); c.fill()
    c.set_source_rgb(*CREAM); c.set_line_width(4)
    for i in range(6): X=-125+i*50; c.arc(X,-12,17,.25,math.pi-.25); c.stroke()
    c.restore()
def boat(c,x,y,s,rot,t,sails=1.0,keel=False):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if keel: c.move_to(-60,20); c.line_to(80,20); c.line_to(52,120); c.line_to(-36,120); c.close_path(); c.set_source_rgb(*RDD); c.fill(); c.move_to(-160,20); c.line_to(-128,20); c.line_to(-140,80); c.line_to(-166,80); c.close_path(); c.fill()
    c.rectangle(-4,-420,8,400); c.set_source_rgb(*hx("3A2A2E")); c.fill()
    if sails>0:
        b=8*math.sin(t*2)
        c.move_to(-12,-405); c.curve_to(-60+b,-260,-120+b,-140,-168,-62); c.line_to(-12,-62); c.close_path(); c.set_source_rgb(*hx("FBF1DA")); c.fill()
        c.move_to(-12,-405); c.curve_to(-40,-260,-60,-140,-80,-62); c.line_to(-12,-62); c.close_path(); c.set_source_rgb(*hx("E3CFA8")); c.fill()
        c.move_to(12,-400); c.curve_to(70+b,-280,150+b,-130,196,-40); c.curve_to(120,-60,60,-62,18,-62); c.close_path(); c.set_source_rgb(*hx("FBF1DA")); c.fill()
    c.rectangle(-172,-62,170,7); c.set_source_rgb(*hx("3A2A2E")); c.fill()
    c.move_to(-60,-36); c.line_to(-52,-60); c.line_to(52,-58); c.line_to(80,-36); c.close_path(); c.set_source_rgb(*hx("FBF1DA")); c.fill()
    c.move_to(-200,-40); c.curve_to(-80,-32,90,-34,222,-56); c.curve_to(190,-6,150,24,100,30); c.line_to(-150,30); c.curve_to(-184,20,-196,-10,-200,-40); c.close_path(); c.set_source_rgb(*RED); c.fill()
    c.move_to(-196,-14); c.curve_to(-80,-4,90,-6,204,-26); c.curve_to(180,6,140,26,100,30); c.line_to(-150,30); c.curve_to(-180,20,-192,4,-196,-14); c.close_path(); c.set_source_rgb(*RDD); c.fill()
    c.restore()
def orca(c,x,y,s,rot,t,fl=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*fl,s); w=10*math.sin(t*5)
    BK=hx("0B1020"); WH=hx("F5EBD6")
    c.move_to(200,6); c.curve_to(190,-40,120,-62,30,-60); c.curve_to(-60,-56,-130,-26,-200,-6+w*.6); c.line_to(-262,-34+w); c.curve_to(-250,-8+w,-250,8+w,-266,36+w); c.line_to(-200,10+w*.6); c.curve_to(-120,38,-30,62,70,56); c.curve_to(140,52,192,36,200,6); c.close_path(); c.set_source_rgb(*BK); c.fill()
    c.move_to(40,-56); c.curve_to(20,-100,-2,-128,-26,-146); c.curve_to(-30,-108,-34,-80,-40,-54); c.close_path(); c.fill()
    c.move_to(192,20); c.curve_to(150,30,120,24,80,34); c.curve_to(20,52,-40,44,-110,30); c.curve_to(-60,52,10,60,70,56); c.curve_to(130,52,180,40,192,20); c.close_path(); c.set_source_rgb(*WH); c.fill()
    c.save(); c.translate(128,-18); c.rotate(-.25); c.scale(30,11); c.arc(0,0,1,0,7); c.restore(); c.fill()
    c.move_to(70,30); c.curve_to(60,70,36,96,8,108); c.curve_to(10,80,18,50,30,34); c.close_path(); c.set_source_rgb(*BK); c.fill(); c.restore()
def ship(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.rectangle(-330,-190,110,130); c.set_source_rgb(*hx("F5EBD6")); c.fill(); c.rectangle(-345,-200,140,16); c.fill(); c.set_source_rgb(*hx("2B4A5A"))
    for r in range(3):
        for i in range(4): c.rectangle(-318+i*24,-176+r*34,14,12); c.fill()
    c.rectangle(-300,-262,46,64); c.set_source_rgb(*hx("2F6E8A")); c.fill(); c.rectangle(-300,-248,46,12); c.set_source_rgb(*CREAM); c.fill()
    for X in(-120,40,200): c.rectangle(X-5,-200,10,140); c.set_source_rgb(*hx("6A4A3A")); c.fill(); c.move_to(X,-196); c.line_to(X+80,-120); c.set_line_width(6); c.stroke(); c.rectangle(X-60,-80,110,22); c.set_source_rgb(*hx("D9B98A")); c.fill()
    c.move_to(-370,-62); c.line_to(330,-62); c.line_to(400,-96); c.curve_to(385,-30,350,40,330,70); c.line_to(-350,70); c.curve_to(-372,40,-372,-20,-370,-62); c.close_path(); c.set_source_rgb(*hx("1F3040")); c.fill()
    c.rectangle(-362,36,700,36); c.set_source_rgb(*RDD); c.fill(); c.restore()
def rain(c,t,a,n=170,sl=.30,sp=2400):
    R=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
    for _ in range(n): x=R.uniform(-100,W+700); d=R.uniform(.5,1); y=(R.uniform(0,2200)+t*sp*d)%2200-150; l=110*d; c.move_to(x-y*sl,y); c.line_to(x-(y+l)*sl,y+l); c.set_line_width(1+3*d); c.set_source_rgba(*CREAM,a*d); c.stroke()
def cloud(c,x,y,s,col,seed):
    R=random.Random(seed); c.set_source_rgb(*col)
    for i in range(9): c.arc(x+(i-4)*s*.42,y-R.uniform(0,.45)*s*(1-abs(i-4)/5),s*R.uniform(.36,.62),0,7); c.fill()
    c.rectangle(x-s*1.7,y-s*.05,s*3.4,s*.42); c.fill()
def stars(c,t,n=140,y=1150):
    R=random.Random(5)
    for i in range(n): c.arc(R.uniform(0,W),R.uniform(0,y),R.uniform(1,3.3),0,7); c.set_source_rgba(1,.95,.82,.4+.35*math.sin(t*2+i)); c.fill()
N0,N1,N2,N3,N4=hx("0C2438"),hx("123A55"),hx("1C5674"),hx("2F7E98"),hx("5FB0BC")
def ride(x,t,y,seed,A,L,sp): a=swell(x-60,t,seed,A,L,sp); b=swell(x+60,t,seed,A,L,sp); return y+(a+b)/2,math.atan2(b-a,120)
def s1(c,t):
    sky(c,hx("E8613A"),hx("FBC877")); sun(c,740,1060,215,hx("FFE9B0"))
    sea(c,1215,t,1,26,150,.8,N3,N4); sea(c,1330,t,2,42,190,1.0,N2,N3)
    y,r=ride(470,t,1440,3,52,210,1.1); raft(c,470,y+16,1.28,r,t); sea(c,1500,t,3,52,210,1.1,N1,N2,.22); sea(c,1710,t,4,50,240,1.3,N0,N1,.16)
    text(c,"Storia vera, 1978",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("2F8F9D"),hx("F6DDA6")); sun(c,230,1000,125,hx("FFF3CF")); cloud(c,900-t*24,900,110,hx("F6E7C8"),3)
    sea(c,1260,t,5,20,150,.9,N4,hx("8CCBCB")); y,r=ride(560,t,1410,6,30,180,1.2); boat(c,560+t*10,y+10,1.45,r*.6-.07,t); sea(c,1430,t,6,30,180,1.2,N3,N4,.3); sea(c,1600,t,7,38,210,1.4,N2,N3,.25); sea(c,1770,t,8,36,240,1.6,N1,N2)
def s3(c,t):
    sky(c,hx("5B8FA0"),hx("E9D6AC")); k=io((t-1.15)/.22); sh=math.exp(-max(0,t-1.3)*3.2)*math.sin(t*46)*k
    y,r=ride(560,t,1080,6,26,180,1.2)
    g=C.LinearGradient(0,1080,0,H); g.add_color_stop_rgb(0,*N3); g.add_color_stop_rgb(1,*N0)
    c.move_to(-20,H+10); [c.line_to(x,1085+swell(x,t,6,26,180,1.2)) for x in range(-20,W+40,20)]; c.line_to(W+20,H+10); c.close_path(); c.set_source(g); c.fill()
    boat(c,560+sh*10,y+20+sh*8-22*k*math.exp(-max(0,t-1.3)*2),1.12,r*.5+.16*k+sh*.05,t,1,True)
    e=io(t/1.3); orca(c,60+400*e+40*max(0,t-1.3),1560-300*e+70*max(0,t-1.3),1.15,-.62+.30*k,t); orca(c,1180-190*t*.6,1520,.82,.12,t+.7,-1); orca(c,-40+150*t,1750,.95,-.08,t+1.6)
    if k>0:
        R=random.Random(3)
        for i in range(34): u=max(0,t-1.2); a=R.uniform(3.4,6.0); q=R.uniform(150,620); X=520+math.cos(a)*q*u; Y=1110+math.sin(a)*q*u+420*u*u; c.arc(X,Y,R.uniform(4,13)*max(0,1-u*.55),0,7); c.set_source_rgba(*CREAM,.9); c.fill()
def s4(c,t):
    sky(c,hx("3B4F66"),hx("B98A78")); cloud(c,200+t*12,820,200,hx("54667C"),4); cloud(c,900+t*9,760,230,hx("4A5C72"),9)
    sea(c,1230,t,5,26,150,.9,N3,hx("4A94A6")); u=io(t/4.2); boat(c,650,1330+330*u,1.35,.55+.55*u,t,1)
    sea(c,1400,t,6,34,180,1.2,N2,N3,.3); y,r=ride(300,t,1560,7,38,200,1.3); raft(c,300,y+10,.92,r,t); sea(c,1610,t,7,38,200,1.3,N1,N2,.25); sea(c,1790,t,8,36,240,1.5,N0,N1)
    R=random.Random(1)
    for i in range(12): a=(t*.8+R.random())%1; c.arc(650+R.uniform(-90,130),1400-a*60,R.uniform(5,13)*(1-a),0,7); c.set_source_rgba(*CREAM,.8*(1-a)); c.fill()
def s5(c,t):
    sky(c,hx("EFC27A"),hx("FBE9C0")); sun(c,840,880,90,hx("FFF8E2"))
    sea(c,1190,t,5,16,150,.6,N4,hx("8CCBCB")); sea(c,1300,t,6,24,180,.8,N3,N4); y,r=ride(540,t,1490,7,30,210,.9); raft(c,540,y+10,1.75,r*.8,t); sea(c,1560,t,7,30,210,.9,N2,N3,.25); sea(c,1740,t,8,34,240,1.1,N1,N2,.2)
    days(c,1,t,hx("9C2A1C"),INK)
def s6(c,t):
    sky(c,hx("0D1830"),hx("3F5A78")); cloud(c,250-t*20,830,230,hx("1C2B48"),4); cloud(c,880-t*26,900,250,hx("24365a"),9)
    sea(c,1230,t,5,44,170,1.3,hx("244A68"),hx("2F5E7C")); y,r=ride(520,t,1470,7,74,220,1.7); raft(c,520,y+14,1.3,r,t); sea(c,1530,t,7,74,220,1.7,hx("143350"),hx("1E4766"),.35); sea(c,1760,t,8,60,250,1.9,hx("0A2036"),hx("143350"),.25); rain(c,t,.55)
    days(c,40,t,GOLD,CREAM,8)
def s7(c,t):
    sky(c,hx("7A3346"),hx("F2A065")); sun(c,540,1180,130,GOLD); sea(c,1215,t,5,14,150,.5,hx("8A4A58"),hx("A85F62")); sea(c,1330,t,6,20,180,.7,hx("5E3450"),hx("7A4458"))
    y,r=ride(560,t,1330,6,20,180,.7); raft(c,560,y+4,.42,r,t,2); sea(c,1380,t,7,22,200,.8,hx("4A2846"),hx("5E3450"),.2); sea(c,1600,t,8,30,240,1.0,hx("2F1B36"),hx("432742"),.15)
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*hx("3A1D30"))
    for i in range(4): X=300+i*70+t*60; Y=850+i%2*50+12*math.sin(t*3+i); w=26*math.sin(t*8+i); c.move_to(X-42,Y-w); c.curve_to(X-20,Y-8-w*.5,X-8,Y-4,X,Y); c.curve_to(X+8,Y-4,X+20,Y-8-w*.5,X+42,Y-w); c.set_line_width(7); c.stroke()
    days(c,65,t,GOLD,CREAM,45)
def s8(c,t):
    sky(c,hx("3A9AA0"),hx("FBE0A0")); sun(c,250,960,120,hx("FFF3CF")); sea(c,1230,t,5,14,150,.6,N4,hx("8CCBCB"))
    ship(c,1130-io(t/3.2)*380,1235+5*math.sin(t*1.3),1.12); sea(c,1300,t,6,20,180,.8,N3,N4,.3); y,r=ride(330,t,1500,7,30,210,.9); raft(c,330,y+10,1.15,r,t,2,1,1); sea(c,1560,t,7,30,210,.9,N2,N3,.25); sea(c,1740,t,8,34,240,1.1,N1,N2)
    days(c,74,t,hx("8E2A20"),INK,70)
def s9(c,t):
    sky(c,hx("0B1730"),hx("3D5F7C")); stars(c,t); c.arc(800,880,95,0,7); c.set_source_rgb(*CREAM); c.fill(); c.arc(800,880,125,0,7); c.set_source_rgba(*CREAM,.12); c.fill()
    sea(c,1250,t,5,14,150,.5,hx("1E4562"),hx("2A5674")); R=random.Random(6); c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(16): yy=1275+i*15; w=(26+i*8)*(.6+.4*math.sin(t*2+i*1.7)); c.move_to(800-w,yy); c.line_to(800+w,yy); c.set_line_width(5); c.set_source_rgba(*CREAM,.42); c.stroke()
    # ponte e parapetto
    c.rectangle(0,1560,W,H-1560); c.set_source_rgb(*hx("0E1C2C")); c.fill(); c.rectangle(0,1548,W,14); c.set_source_rgb(*hx("22384E")); c.fill(); c.set_source_rgb(*hx("22384E"))
    for x in range(30,W,150): c.rectangle(x,1385,9,170); c.fill()
    person(c,390,1570,250,INK,hx("E8C15A"),.06,None,0,t)
    for yy in(1385,1465): c.rectangle(0,yy,W,9); c.set_source_rgb(*hx("2C465E")); c.fill()
def s10(c,t):
    sky(c,hx("E8C48A"),hx("F8E6BE")); sea(c,1330,t,5,18,160,.6,N4,hx("8CCBCB")); sea(c,1450,t,6,26,190,.8,N3,N4,.3)
    c.save(); c.translate(540,1150+12*math.sin(t*1.6)); c.rotate(-.06+.025*math.sin(t*1.1)); c.rectangle(-232,-262,480,540); c.set_source_rgba(*INK,.16); c.fill(); c.rectangle(-245,-275,480,540); c.set_source_rgb(*hx("FFF9EA")); c.fill()
    c.move_to(235,-275+0); c.set_source_rgb(*hx("33506A")); c.set_line_cap(C.LINE_CAP_ROUND); n=11; k=min(1,t/2.6)*n; R=random.Random(8)
    for i in range(n):
        if k<=i: break
        y=-210+i*40; l=(390 if i%4!=3 else 230)*min(1,k-i); c.move_to(-200,y)
        x=0
        while x<l: c.curve_to(-200+x+6,y-12*R.uniform(.3,1),-200+x+12,y+9*R.uniform(.2,1),-200+x+19,y-R.uniform(-3,3)); x+=19
        c.set_line_width(4.2); c.stroke()
    c.restore(); sea(c,1600,t,7,32,210,1.0,N2,N3,.25); sea(c,1770,t,8,34,240,1.1,N1,N2)
def s11(c,t):
    sky(c,hx("E8613A"),hx("FBC877")); sun(c,560,1180,235,hx("FFE9B0")); sea(c,1300,t,1,20,150,.8,N3,N4); y,r=ride(500,t,1450,6,30,180,1.2); boat(c,470+t*14,y+10,1.0,r*.6-.06,t); sea(c,1470,t,6,30,180,1.2,N2,N3,.3); sea(c,1640,t,7,38,210,1.4,N1,N2,.2); sea(c,1790,t,8,36,240,1.6,N0,N1)
    a=ease((t-1.6)/.3); text(c,"Usciti Vivi",90,735+20*(1-a),64,CREAM,a); text(c,"Seguici: la storia completa è nel post.",90,795+20*(1-a),42,INK,a,False)
