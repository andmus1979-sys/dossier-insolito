import cairocffi as C, math, random, sys, subprocess, functools
W,H,FPS=1080,1920,30
INK=(.10,.07,.09); CREAM=(.985,.93,.82)
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def io(t): t=max(0,min(1,t)); return t*t*(3-2*t)
FONT="Bitter"
# ---------- testo
def font(c,s,bold=True):
    c.select_font_face("BitterX Black" if bold else "BitterX SemiBold",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL); c.set_font_size(s)
def text(c,s,x,y,size,col,a=1,bold=True):
    font(c,size,bold); c.set_source_rgba(*col,a); c.move_to(x,y); c.show_text(s)
def lines(c,L,lt):
    # L: (testo,y,size,colore,t_in,t_out)
    for s,y,size,col,ti,to in L:
        a=ease((lt-ti)/.35)
        if to: a*=1-ease((lt-to)/.25)
        if a<=0: continue
        text(c,s,90,y+28*(1-ease((lt-ti)/.35)),size,col,a)
def days(c,n,lt,col,off):
    for i in range(9):
        x=104+i*58; c.arc(x,262,17,0,7)
        if i<n:
            k=ease((lt-.5)/.4) if i==n-1 else 1
            c.set_source_rgba(*off,.35); c.fill()
            c.arc(x,262,17*k+(5*math.sin(min(1,k)*math.pi) if i==n-1 else 0),0,7); c.set_source_rgb(*col); c.fill()
        else: c.set_source_rgba(*off,.35); c.fill()
    text(c,"Giorno %d"%n,640,277,44,col)
# ---------- paesaggio
def sky(c,a,b):
    g=C.LinearGradient(0,0,0,1500); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.paint()
def sun(c,x,y,r,col):
    for k,a in ((1.5,.10),(1.24,.16)):
        c.arc(x,y,r*k,0,7); c.set_source_rgba(*col,a); c.fill()
    c.arc(x,y,r,0,7); c.set_source_rgb(*col); c.fill()
@functools.lru_cache(None)
def peaks(seed,base,amp,step):
    r=random.Random(seed); P=[]; x=-step*2; hi=True
    while x<W*3.2:
        P.append((x,base-(amp*r.uniform(.6,1) if hi else amp*r.uniform(0,.2)))); x+=step*r.uniform(.7,1.2)*(1.25 if hi else .85); hi=not hi
    return P
def ridge_y(P,x):
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        if x0<=x<=x1: return y0+(y1-y0)*io((x-x0)/(x1-x0))
    return P[-1][1]
def dunes(c,seed,base,amp,step,lit,shade,ox=0):
    P=peaks(seed,base,amp,step); c.save(); c.translate(-ox,0)
    c.move_to(P[0][0],H+10); c.line_to(*P[0])
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        m=(x0+x1)/2; c.curve_to(x0+(m-x0)*.75,y0,x1-(x1-m)*.75,y1,x1,y1)
    c.line_to(P[-1][0],H+10); c.close_path(); c.set_source_rgb(*lit); c.fill()
    # lato in ombra: dalla cima giu' a destra
    for i in range(0,len(P)-1):
        (x0,y0),(x1,y1)=P[i],P[i+1]
        if y1<=y0: continue
        m=(x0+x1)/2; h=H-y0
        c.move_to(x0,y0); c.curve_to(x0+(m-x0)*.75,y0,x1-(x1-m)*.75,y1,x1,y1)
        c.curve_to(x1+step*.25,y1+h*.12,x1-step*.1,y1+h*.3,x1+step*.15,H+10)
        c.line_to(x0-step*.35,H+10)
        c.curve_to(x0+step*.28,y0+h*.62,x0-step*.30,y0+h*.34,x0,y0)
        c.set_source_rgb(*shade); c.fill()
    c.restore()
# ---------- figure
def limb(c,x,y,a1,l1,a2,l2,w,foot=0):
    kx,ky=x+math.sin(a1)*l1,y+math.cos(a1)*l1; fx,fy=kx+math.sin(a2)*l2,ky+math.cos(a2)*l2
    c.move_to(x,y); c.line_to(kx,ky); c.line_to(fx,fy)
    if foot: c.line_to(fx+math.cos(a2)*foot,fy-math.sin(a2)*foot*.6)
    c.set_line_width(w); c.stroke(); return fx,fy
def man(c,x,y,s,ph,run=1,lean=.15,col=INK,accent=None,still=False,arm=None):
    """x,y = piedi; s = altezza"""
    c.save(); c.translate(x,y); c.scale(s/200,s/200); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*col)
    A=.75 if run else .42
    hip=(-0,-92+(0 if still else abs(math.sin(ph))*(-9 if run else -3)))
    for k in (0,1):
        p=ph+math.pi*k
        if still: a=(-.12,.12)[k]; b=a
        else: a=A*math.sin(p)+.1; b=a-max(0,math.cos(p))*(1.25 if run else .6)-.05
        limb(c,*hip,a,46,b,46,15,13)
    sx,sy=hip[0]+math.sin(lean)*58,hip[1]-math.cos(lean)*58
    c.move_to(*hip); c.line_to(sx,sy); c.set_line_width(27); c.stroke()
    for k in (0,1):
        if arm is not None and k==0: limb(c,sx,sy,arm,30,arm,32,11); continue
        a=0.1 if still else -A*math.sin(ph+math.pi*k); limb(c,sx,sy+4,a,30,a+(.12 if still else (1.2 if run else .4)),28,11)
    # zaino
    c.save(); c.translate((hip[0]+sx)/2,(hip[1]+sy)/2-6); c.rotate(lean); c.rectangle(-36,-27,24,48); c.set_source_rgb(*(accent or col)); c.fill(); c.restore()
    c.set_source_rgb(*col); hx_,hy=sx+math.sin(lean)*24+3,sy-26
    c.arc(hx_,hy,15,0,7); c.fill()
    # cappello con telo sul collo
    c.set_source_rgb(*(accent or col)); c.arc(hx_,hy-3,16.5,math.pi,0); c.line_to(hx_+30,hy-1); c.line_to(hx_-15,hy-1); c.line_to(hx_-24-3*math.sin(ph*2),hy+23); c.line_to(hx_-17,hy-3); c.close_path(); c.fill()
    c.restore()
def goat(c,x,y,s,t,col,fl=1):
    c.save(); c.translate(x,y); c.scale(s/100*fl,s/100); c.set_source_rgb(*col); c.set_line_cap(C.LINE_CAP_ROUND)
    for lx,o in ((-28,0),(-18,1),(22,1),(32,0)):
        c.move_to(lx,-42); c.line_to(lx+3*math.sin(t*5+o*3),0); c.set_line_width(7); c.stroke()
    c.save(); c.translate(2,-52); c.scale(44,19); c.arc(0,0,1,0,7); c.restore(); c.fill()
    c.move_to(34,-58); c.line_to(52,-82); c.set_line_width(15); c.stroke()
    c.move_to(52,-86); c.line_to(70,-76); c.set_line_width(13); c.stroke()
    c.move_to(50,-92); c.curve_to(46,-108,36,-110,30,-106); c.set_line_width(5); c.stroke()
    c.move_to(64,-70); c.line_to(62,-58); c.set_line_width(4); c.stroke()
    c.move_to(-40,-60); c.line_to(-50,-70); c.set_line_width(6); c.stroke(); c.restore()
def girl(c,x,y,s,col,robe):
    c.save(); c.translate(x,y); c.scale(s/150,s/150)
    c.move_to(-14,-104); c.curve_to(-34,-60,-34,-20,-38,0); c.line_to(34,0); c.curve_to(28,-30,24,-70,12,-104); c.close_path(); c.set_source_rgb(*robe); c.fill()
    c.arc(-1,-122,17,0,7); c.set_source_rgb(*col); c.fill()
    c.move_to(-4,-143); c.curve_to(30,-146,24,-110,22,-84); c.line_to(6,-96); c.curve_to(14,-112,8,-128,-4,-132); c.close_path(); c.set_source_rgb(*robe); c.fill()
    c.set_source_rgb(*col); c.set_line_width(5); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(-40,-110); c.line_to(-46,2); c.stroke()
    c.move_to(-14,-88); c.line_to(-42,-66); c.set_line_width(9); c.stroke(); c.restore()
def heli(c,x,y,s,t,col):
    c.save(); c.translate(x,y); c.rotate(.06); c.scale(s,s); c.set_source_rgb(*col)
    c.save(); c.scale(52,28); c.arc(0,0,1,0,7); c.restore(); c.fill()
    c.move_to(-30,-14); c.line_to(-140,-18); c.line_to(-146,-44); c.line_to(-156,-44); c.line_to(-152,-6); c.line_to(-30,12); c.close_path(); c.fill()
    c.set_line_width(5); c.move_to(0,-26); c.line_to(0,-44); c.stroke()
    k=abs(math.sin(t*23)); c.move_to(-110*k-12,-44); c.line_to(110*k+12,-44); c.stroke()
    c.move_to(-34,42); c.line_to(44,42); c.move_to(-18,24); c.line_to(-22,42); c.move_to(22,24); c.line_to(26,42); c.set_line_width(4); c.stroke(); c.restore()
def plane(c,x,y,s,col):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(*col)
    c.move_to(70,0); c.curve_to(60,-14,20,-14,-70,-6); c.line_to(-88,-30); c.line_to(-98,-30); c.line_to(-92,4); c.curve_to(-40,14,50,14,70,0); c.fill()
    c.move_to(44,-30); c.line_to(-10,-30); c.line_to(-14,-19); c.line_to(44,-21); c.close_path(); c.fill(); c.set_line_width(4); c.move_to(26,-24); c.line_to(18,4); c.move_to(0,-24); c.line_to(0,4); c.stroke(); c.arc(30,20,8,0,7); c.fill(); c.move_to(28,8); c.line_to(30,20); c.stroke(); c.restore()
# ---------- scene
O=dict(sand=hx("F0A24B"),sand2=hx("DD7A35"),rust=hx("B44A2A"),wine=hx("6E2530"),sun=hx("FFE3A3"),blue=hx("16304F"),night=hx("0E1B33"))
def run_layer(c,P_args,lit,shade,x,s,ph,run,ox,**k):
    dunes(c,*P_args,lit,shade,ox); y=ridge_y(peaks(*P_args),x+ox); man(c,x,y+4,s,ph,run,**k)
def s1(c,t):
    sky(c,hx("E4572E"),hx("F7A94A")); sun(c,540,1030,330,O['sun'])
    dunes(c,3,1330,130,330,hx("D9652F"),hx("B8452A"),t*12)
    run_layer(c,(8,1440,110,520),hx("8C2F2A"),hx("5E1F2B"),430+t*22,230,t*5,0,t*34,accent=CREAM)
    dunes(c,12,1700,130,620,hx("4A1826"),hx("33111D"),t*70)
    lines(c,[("L’acqua",410,108,CREAM,-9,0),("sta finendo.",525,108,CREAM,-9,0),("E davanti ha",660,76,INK,1.3,0),("tutto il Sahara.",748,76,INK,1.3,0)],t)
    text(c,"Storia vera, aprile 1994",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("2F8F9D"),hx("F3D9A0")); sun(c,820,900,120,hx("FFF3CF"))
    dunes(c,21,1240,120,360,hx("F0BE6C"),hx("DD9A4C"),t*25)
    a=(24,1370,100,480)
    dunes(c,*a,hx("E8953F"),hx("CC6F31"),t*60)
    for i,(x,h) in enumerate(((860,92),(960,92),(730,92),(1060,92))):
        x=x+t*6; man(c,x,ridge_y(peaks(*a),x+t*60)+3,h,t*10+i*1.7,1,col=hx("6E2F2A"))
    run_layer(c,(27,1580,120,640),hx("B9502C"),hx("8E3528"),360+t*14,330,t*11,1,t*230,accent=CREAM)
    lines(c,[("Mauro Prosperi,",380,88,INK,.15,0),("38 anni, poliziotto.",476,88,INK,.15,0),("Corre 250 km a tappe",610,66,hx("7A1F18"),1.9,0),("nel deserto marocchino.",690,66,hx("7A1F18"),1.9,0)],t)
R=random.Random(5); PART=[(R.random(),R.random(),R.uniform(.4,1),R.uniform(60,260)) for _ in range(420)]
def s3(c,t):
    k=io(t/1.6); e=io((t-4.1)/.9); st=k*(1-e)
    sky(c,mix(hx("D98A3D"),hx("7A3B22"),st),mix(hx("F3C77A"),hx("B5622F"),st))
    dunes(c,31,1330,130,380,mix(hx("E29A4B"),hx("A5572C"),st),mix(hx("C87838"),hx("8F4526"),st),t*20)
    dunes(c,34,1540,120,560,mix(hx("B9502C"),hx("7C3322"),st),mix(hx("8E3528"),hx("64281F"),st),t*30)
    P=peaks(34,1540,120,560); x=500+8*math.sin(t*3)
    man(c,x,ridge_y(P,x+t*30)+4,280,t*4*(1-e),0,lean=.15+.42*st,accent=CREAM,still=e>.9)
    c.set_line_cap(C.LINE_CAP_ROUND)
    for px,py,d,l in PART:
        X=((px*1600+t*1900*d)%1900)-300; Y=560+py*1360+26*math.sin(t*4+px*9)
        c.move_to(X,Y); c.line_to(X+l,Y+l*.07); c.set_line_width(1.5+5*d); c.set_source_rgba(*hx("F4C889"),.55*st*d); c.stroke()
    for i in range(4):
        c.save(); c.translate(((t*520+i*620)%2500)-700,800+i*260); c.scale(620,150); g=C.RadialGradient(0,0,0,0,0,1); g.add_color_stop_rgba(0,*hx("E9A860"),.5*st); g.add_color_stop_rgba(1,*hx("E9A860"),0); c.set_source(g); c.arc(0,0,1,0,7); c.fill(); c.restore()
    lines(c,[("Tempesta di sabbia.",400,92,CREAM,.3,4.0),("Otto ore.",510,92,O['sun'],1.7,4.0),("Quando finisce,",400,92,INK,4.3,0),("la pista non c’è più.",505,92,INK,4.3,0)],t)
STAR=[(R.random()*W,R.random()*1150,R.uniform(1,3.4)) for _ in range(150)]
def s4(c,t):
    sky(c,hx("0B1730"),hx("27466B"))
    for i,(x,y,r) in enumerate(STAR): c.arc(x,y,r,0,7); c.set_source_rgba(1,.95,.82,.35+.35*math.sin(t*2+i)); c.fill()
    hxp=-200+t*300; 
    heli(c,hxp,930+18*math.sin(t*2),1.25,t,hx("050B18"))
    c.arc(hxp+50,950,5,0,7); c.set_source_rgba(1,.3,.2,1 if (t*3)%1<.4 else .2); c.fill()
    dunes(c,41,1360,120,380,hx("1D3556"),hx("142744"),0)
    P=peaks(44,1560,110,560); dunes(c,44,1560,110,560,hx("122240"),hx("0B1630"),0)
    y=ridge_y(P,430)+4; f=io((t-1.2)/.4)*(1-io((t-3.6)/.8))
    if f>0:
        px,py=430+62,y-262
        c.arc(px,py,170,0,7); g=C.RadialGradient(px,py,0,px,py,170); g.add_color_stop_rgba(0,*hx("FF6A3C"),.75*f*(.85+.15*math.sin(t*31))); g.add_color_stop_rgba(1,*hx("FF6A3C"),0); c.set_source(g); c.fill()
        c.arc(px,py,9,0,7); c.set_source_rgba(1,.93,.75,f); c.fill()
    man(c,430,y,250,0,0,lean=.02,col=hx("03070F"),accent=hx("D8CDB8"),still=True,arm=math.pi-.42)
    days(c,1,t,O['sun'],CREAM)
    lines(c,[("Passa un elicottero.",410,90,CREAM,.2,0),("Accende il razzo.",515,90,hx("FF9A6B"),1.2,0),("Nessuno lo vede.",650,76,CREAM,3.1,0)],t)
def marab(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.rectangle(-150,-190,300,200); c.set_source_rgb(*hx("F6E7C8")); c.fill()
    c.rectangle(40,-190,110,200); c.set_source_rgb(*hx("D9B98A")); c.fill()
    c.arc(0,-190,105,math.pi,0); c.set_source_rgb(*hx("F6E7C8")); c.fill()
    c.save(); c.rectangle(40,-300,200,110); c.clip(); c.arc(0,-190,105,math.pi,0); c.set_source_rgb(*hx("D9B98A")); c.fill(); c.restore()
    for i in (-138,-76,-14,52,96,138): c.rectangle(i-12,-208,24,20); c.set_source_rgb(*(hx("F6E7C8") if i<40 else hx("D9B98A"))); c.fill()
    c.move_to(-95,10); c.line_to(-95,-85); c.arc(-62,-85,33,math.pi,0); c.line_to(-29,10); c.close_path(); c.set_source_rgb(*hx("3A1A22")); c.fill()
    # bandiera
    c.set_source_rgb(*INK); c.rectangle(-3,-420,6,130); c.fill()
    n=18
    for j,co in enumerate(("2E8B57","FBF3E0","C8372D")):
        pts=[(3+ (j*34)+i*34/6, ) for i in range(7)]
        up=[(p[0],-420+6*math.sin(p[0]*.06-t*7)*(p[0]/100)) for p in pts]
        c.move_to(*up[0]); [c.line_to(*q) for q in up[1:]]; [c.line_to(q[0],q[1]+66) for q in up[::-1]]; c.close_path(); c.set_source_rgb(*hx(co)); c.fill()
    c.restore()
def bat(c,x,y,s,t):
    f=math.sin(t*16); c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(*hx("3A1A22"))
    for m in (-1,1):
        c.move_to(0,-6); c.curve_to(m*18,-24-14*f,m*36,-22-18*f,m*56,-4-26*f); c.curve_to(m*42,-6-10*f,m*38,4-8*f,m*32,10-6*f); c.curve_to(m*24,2,m*16,6,m*0,14); c.close_path(); c.fill()
    c.arc(0,0,9,0,7); c.fill(); c.restore()
def s5(c,t):
    sky(c,hx("F2B04E"),hx("FBE3A8")); sun(c,250,1010,150,hx("FFF6DC"))
    dunes(c,51,1380,110,360,hx("EBA04C"),hx("D67F38"),0)
    marab(c,640,1600,1.35,t)
    dunes(c,57,1640,120,760,hx("B9502C"),hx("8E3528"),100)
    if t>3:
        for i in range(7):
            u=(t-3)*.42-i*.07
            if u>0: bat(c,560+ (i%2*2-1)*u*(330+i*60)+30*math.sin(u*9+i),1380-u*(520+i*45),1+.15*(i%3),t+i*.21)
    days(c,2,t,hx("B4321F"),INK)
    lines(c,[("Un santuario vuoto.",410,90,INK,.2,3.0),("Mette la bandiera",515,74,INK,1.2,3.0),("sul tetto e aspetta.",600,74,INK,1.2,3.0),("Beve la propria urina.",410,82,hx("9C2A1C"),3.2,0),("Mangia pipistrelli.",510,82,hx("9C2A1C"),4.2,0)],t)
def s6(c,t):
    sky(c,hx("C9412B"),hx("F08A45")); sun(c,540,1180,210,O['sun'])
    if t<3.2: plane(c,-200+t*520,860,1.1,INK)
    dunes(c,61,1400,110,340,hx("A63A2A"),hx("842A29"),t*10)
    P=(66,1560,110,560)
    k=max(0,t-2.6); run_layer(c,P,hx("6E2530"),hx("4D1826"),460,250,k*5,0,k*55,accent=CREAM,still=k==0,lean=.05 if k==0 else .2)
    days(c,4 if t<2.7 else 5,t if t<2.7 else t-2.5,CREAM,CREAM)
    lines(c,[("Passa un aereo.",410,90,CREAM,.2,2.5),("Tira dritto.",515,90,CREAM,1.2,2.5),("Non viene nessuno.",410,90,CREAM,2.7,0),("Riparte a piedi.",515,90,O['sun'],3.5,0)],t)
def s7(c,t):
    sky(c,hx("F3C56B"),hx("FBE9BE"))
    dunes(c,71,1250,120,360,hx("EDB05A"),hx("DB9143"),0)
    dunes(c,74,1400,90,620,hx("D9803A"),hx("BC602F"),0)
    # pozza
    c.save(); c.translate(690,1560); c.scale(330,56); c.arc(0,0,1.07,0,7); c.set_source_rgb(*hx("A9542C")); c.fill(); c.arc(0,0,1,0,7); c.set_source_rgb(*hx("2F8F9D")); c.fill(); c.restore()
    for i in range(3):
        u=((t*.55+i/3)%1); c.save(); c.translate(600,1556); c.scale(40+210*u,7+34*u); c.arc(0,0,1,0,7); c.restore(); c.set_line_width(5); c.set_source_rgba(*hx("DFF3EC"),.9*(1-u)); c.stroke()
    # inginocchiato
    c.save(); c.translate(360,1570); c.scale(1.5,1.5); c.set_source_rgb(*INK); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); b=4*math.sin(t*2)
    c.move_to(-62,-4); c.line_to(-8,-4); c.line_to(-42,-46); c.set_line_width(17); c.stroke()
    c.move_to(-42,-50); c.line_to(22,-78+b); c.set_line_width(28); c.stroke()
    c.move_to(24,-74+b); c.line_to(52,-40+b); c.line_to(88,-14); c.set_line_width(11); c.stroke()
    c.arc(56,-84+b,15,0,7); c.fill()
    c.set_source_rgb(*CREAM); c.save(); c.translate(-12,-92+b/2); c.rotate(-.42); c.rectangle(-26,-14,50,24); c.fill(); c.restore()
    c.save(); c.translate(56,-86+b); c.rotate(.45); c.arc(0,0,17,math.pi,0); c.line_to(30,2); c.line_to(-15,2); c.line_to(-24,24); c.close_path(); c.fill(); c.restore(); c.restore()
    days(c,8,t,hx("B4321F"),INK)
    lines(c,[("Una pozza.",420,104,hx("1C6C79"),.3,0),("Acqua, finalmente.",530,74,INK,1.5,0)],t)
def s8(c,t):
    sky(c,hx("3A9AA0"),hx("F7D893")); sun(c,300,960,140,hx("FFF3CF"))
    dunes(c,81,1330,110,380,hx("EDB05A"),hx("D98F44"),0)
    P=peaks(88,1580,80,700); dunes(c,88,1580,80,700,hx("C4602F"),hx("9A402A"),0)
    for i,(x,s,f) in enumerate(((690,120,1),(850,135,-1),(960,110,1))): goat(c,x+5*math.sin(t+i),ridge_y(P,x)+6,s,t+i,hx("F6E7C8") if i!=1 else hx("4D1826"),f)
    girl(c,560,ridge_y(P,560)+5,205,hx("3A1A22"),hx("1F3F8F"))
    x=90+min(t,2.6)*62; man(c,x,ridge_y(P,x)+5,290,t*3.4,0,lean=.22,accent=CREAM,still=t>2.6)
    days(c,9,t,hx("8E2A20"),INK)
    lines(c,[("Una bambina",410,96,INK,.2,0),("con le sue capre.",515,96,INK,.2,0),("È salvo.",670,120,hx("9C2A1C"),2.4,0)],t)
def s9(c,t):
    c.set_source_rgb(*hx("F3DDB0")); c.paint()
    c.set_line_width(3)
    for i in range(16):
        c.set_source_rgba(*hx("D9A561"),.55); c.move_to(-20,820+i*72); 
        for x in range(-20,1200,60): c.line_to(x,820+i*72+26*math.sin(x*.006+i*.7)+14*math.sin(x*.017+i*1.9))
        c.stroke()
    # confine
    c.save(); c.set_dash([26,18]); c.set_line_width(7); c.set_source_rgb(*hx("B99058")); c.move_to(1080,900); c.line_to(700,1090); c.line_to(560,1260); c.line_to(250,1400); c.line_to(-10,1440); c.stroke(); c.restore()
    text(c,"MAROCCO",90,1180,44,hx("A57B44")); text(c,"ALGERIA",800,1540,44,hx("A57B44"))
    # gara
    c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*hx("2F8F9D")); c.move_to(160,960); c.curve_to(260,900,330,960,420,930); c.curve_to(540,890,640,960,780,880); c.stroke()
    text(c,"La gara",620,850,40,hx("1C6C79"))
    pts=[(420,930),(470,1010),(430,1090),(520,1130),(500,1230),(620,1270),(600,1370),(720,1400),(760,1480)]
    k=io((t-.3)/2.4)*(len(pts)-1); c.set_source_rgb(*hx("B4321F")); c.set_line_join(C.LINE_JOIN_ROUND); c.move_to(*pts[0])
    for i in range(1,len(pts)):
        if k>=i: c.line_to(*pts[i]); q=pts[i]
        else:
            f=k-(i-1); q=tuple(a+(b-a)*f for a,b in zip(pts[i-1],pts[i])); c.line_to(*q); break
    c.stroke(); c.arc(*q,22,0,7); c.fill(); c.arc(*q,9,0,7); c.set_source_rgb(*CREAM); c.fill()
    text(c,"Mappa indicativa",90,1620,32,hx("8A6535"),1,False)
    lines(c,[("Era in Algeria.",380,96,INK,.3,0),("Oltre 200 km fuori rotta.",485,70,hx("9C2A1C"),1.7,0),("15 chili in meno.",580,70,INK,2.9,0)],t)
def s10(c,t):
    sky(c,hx("5B1D2A"),hx("C9502F")); k=io((t-3.1)/.6)
    sun(c,540,1120-60*k,170+60*k,O['sun'])
    dunes(c,101,1360,120,380,hx("8C2F2A"),hx("6B2229"),t*20)
    P=(104,1570,110,560); m=max(0,t-3.1)
    run_layer(c,P,hx("3E1422"),hx("2A0D18"),430,290,m*11 if m else 0,1,m*200,accent=CREAM,still=m==0)
    lines(c,[("Nel 1998 il fondatore",390,78,CREAM,.2,3.0),("della gara disse:",480,78,CREAM,.2,3.0),("“Tutto inventato”?",0,1,CREAM,99,0),("è una montatura.",590,78,O['sun'],1.0,3.0),("Lui è tornato a correrla.",400,78,CREAM,3.3,0),("Sei volte.",520,110,O['sun'],4.4,0)],t)
def s11(c,t):
    sky(c,hx("E4572E"),hx("F7A94A")); sun(c,540,1150,250,O['sun'])
    dunes(c,3,1400,130,330,hx("B8452A"),hx("8C2F2A"),t*12)
    run_layer(c,(8,1540,110,520),hx("5E1F2B"),hx("3F1422"),430,200,t*4.4,0,t*30,accent=CREAM)
    lines(c,[("Tu saresti rimasto",410,94,CREAM,.1,0),("al riparo",515,94,CREAM,.1,0),("o saresti ripartito?",620,94,INK,.1,0)],t)
    a=ease((t-2)/.4); text(c,"Usciti Vivi",90,780+20*(1-a),64,CREAM,a); text(c,"Storie vere di chi ce l’ha fatta. Seguici.",90,840+20*(1-a),42,INK,a,False)
SC=[(s1,4.3),(s2,5),(s3,6.8),(s4,5.4),(s5,6.2),(s6,5.6),(s7,4.2),(s8,5),(s9,5.2),(s10,6.6),(s11,5.7)]
ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))]; TOT=sum(d for _,d in SC)
import numpy as np, cv2
rng=np.random.default_rng(1); g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1); g/=g.std(); g=np.clip(g*5,-16,16)
GP=cv2.merge([np.clip(g,0,255).astype(np.uint8)]*3); GN=cv2.merge([np.clip(-g,0,255).astype(np.uint8)]*3)
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s)
    i=max(j for j in range(len(SC)) if ST[j]<=t+1e-6); lt=t-ST[i]
    if i and lt<.5:
        SC[i-1][0](c,t-ST[i-1]); u=io(lt/.5); y=H+160-(H+420)*u
        c.save(); c.move_to(-5,H+5); c.line_to(-5,y+60); c.curve_to(300,y-110,480,y-60,620,y+40); c.curve_to(760,y+120,920,y+60,W+5,y-40); c.line_to(W+5,H+5); c.close_path(); c.clip(); c.new_path()
        SC[i][0](c,lt); c.restore()
    else: SC[i][0](c,lt)
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]
    return cv2.subtract(cv2.add(a,GP),GN)
KS=[1.5]*10+[1.25]; D2=[d/k for (_,d),k in zip(SC,KS)]; ST2=[sum(D2[:i]) for i in range(11)]; TOT2=sum(D2)
def remap(t):
    i=max(j for j in range(11) if ST2[j]<=t+1e-6); return min(TOT-.001,ST[i]+(t-ST2[i])*KS[i])
if __name__=="__main__":
    if sys.argv[1]=="still":
        ims=[cv2.resize(frame(float(x)),(540,960),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
        cv2.imwrite(sys.argv[2],cv2.hconcat(ims))
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 18 -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 {out}".split(),stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(remap(n/FPS)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
