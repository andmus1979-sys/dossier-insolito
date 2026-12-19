import base as B, math, random, cairocffi as C
from base import hx,mix,ease,io,text,sky,sun,limb,INK,CREAM,W,H
font=B.font; GP,GN=B.GP,B.GN
GOLD=hx("FFD98A"); ROSE=hx("FF9A6B"); ORG=hx("EE6A2C"); ORD=hx("B94A20"); RED=hx("C8372D"); RDD=hx("92262A")
def lines(c,L,t): pass
def days(c,n,lt,col,off,n0=None,N=74):
    k0=n0 if n0 is not None else n-1; k=k0+(n-k0)*io((lt-.2)/(1.4 if n-k0>1 else .3)); w=525/N
    for i in range(N):
        c.rectangle(90+i*w,248,w*.6,30); c.set_source_rgba(*(col if i<k else off),1 if i<k else .30); c.fill()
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

def brand(c,t,col=INK,t0=1.7):
    a=ease((t-t0)/.3); text(c,"Usciti Vivi",90,735+20*(1-a),64,CREAM,a); text(c,"Seguici e mandalo a un amico.",90,795+20*(1-a),42,col,a,False)
def wipe(c,t,seed=0): pass
def stand(c,x,y,s,jac,pant=INK,skin=INK,hat=None,ph=None,arms=(.12,-.12),lean=0,hatc=None,pack=None,fl=1):
    """figura in piedi; y=piedi, s=altezza"""
    c.save(); c.translate(x,y); c.scale(fl*s/200,s/200); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*pant); hip=(0,-90)
    for k in(0,1):
        if ph is None: a=b=(-.10,.10)[k]
        else: p=ph+math.pi*k; a=.42*math.sin(p)+.08; b=a-max(0,math.cos(p))*.6-.05
        limb(c,*hip,a,45,b,45,17,12)
    sx,sy=math.sin(lean)*56,-90-math.cos(lean)*56
    if pack: c.save(); c.translate(sx*.5-20,(hip[1]+sy)/2-4); c.rotate(lean); c.rectangle(-18,-30,26,54); c.set_source_rgb(*pack); c.fill(); c.restore()
    c.set_source_rgb(*jac); c.move_to(0,-88); c.line_to(sx,sy+4); c.set_line_width(34); c.stroke()
    for k,a in enumerate(arms):
        if ph is not None: a=-.4*math.sin(ph+math.pi*k)
        c.set_source_rgb(*jac); ax=sx+(-12 if k else 12); kx,ky=ax+math.sin(a)*28,sy+2+math.cos(a)*28; fx,fy=kx+math.sin(a*1.1)*26,ky+math.cos(a*1.1)*26; c.move_to(ax,sy+2); c.line_to(kx,ky); c.line_to(fx,fy); c.set_line_width(12); c.stroke(); c.arc(fx,fy,6,0,7); c.set_source_rgb(*skin); c.fill()
    hx0,hy0=sx+math.sin(lean)*22+2,sy-27; c.set_source_rgb(*skin); c.arc(hx0,hy0,15,0,7); c.fill()
    if hat=="helmet":
        c.set_source_rgb(*(hatc or GOLD)); c.arc(hx0,hy0-3,18,math.pi,0); c.close_path(); c.fill(); c.rectangle(hx0-18,hy0-5,42,5); c.fill(); c.arc(hx0+14,hy0-11,4.5,0,7); c.set_source_rgb(1,1,.88); c.fill()
    elif hat=="wool": c.set_source_rgb(*(hatc or RED)); c.arc(hx0,hy0-2,17,math.pi,0); c.close_path(); c.fill(); c.rectangle(hx0-17,hy0-5,34,8); c.fill()
    elif hat=="space":
        c.set_source_rgb(*CREAM); c.arc(hx0,hy0,24,0,7); c.fill(); c.set_source_rgb(*(hatc or hx("2B4A5A"))); c.save(); c.translate(hx0+5,hy0); c.scale(16,13); c.arc(0,0,1,0,7); c.restore(); c.fill()
    c.restore()
def glow(c,x,y,r,col,a): 
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.arc(x,y,r,0,7); c.set_source(g); c.fill()
def poly(c,P,col): c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill()
def ridge(c,y,seed,A,L,col,jag=0,ox=0):
    R=random.Random(seed); c.move_to(-20,H+10); x=-20; ph=seed*1.3
    while x<W+40:
        yy=y+A*math.sin((x+ox)/L+ph)+A*.4*math.sin((x+ox)/(L*.37)+ph*2)+(R.uniform(-jag,jag) if jag else 0); c.line_to(x,yy); x+=26
    c.line_to(W+20,H+10); c.close_path(); c.set_source_rgb(*col); c.fill()
def hookscene(fn,o,zoom=1.28,cx=540,cy=1250,sp=.55):
    def h(c,t):
        c.save(); sh=14*math.exp(-t*2.5); s=zoom+.05*t; c.translate(cx+sh*math.sin(t*53),cy+sh*math.cos(t*47)); c.scale(s,s); c.translate(-cx,-cy); fn(c,o+t*sp); c.restore()
        g=C.LinearGradient(0,240,0,1080); g.add_color_stop_rgba(0,0,0,0,.62); g.add_color_stop_rgba(.7,0,0,0,.40); g.add_color_stop_rgba(1,0,0,0,0); c.rectangle(0,0,W,1080); c.set_source(g); c.fill()
        f=max(0,1-t/.18)
        if f>0: c.set_source_rgba(1,1,.92,.55*f); c.paint()
    return h
def addhook(TL,fn,o,lines,zoom=1.28,cy=1250,dur=1.7,sp=.55):
    TL.insert(0,(hookscene(fn,o,zoom,540,cy,sp),1,0,[[(s,420+i*132,136 if len(s)<14 else 116 if len(s)<18 else 98,GOLD if i==len(lines)-1 else CREAM) for i,s in enumerate(lines)]],dur,0))
