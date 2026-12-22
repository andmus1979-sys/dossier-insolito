import random,cairocffi as C,math,random,subprocess,sys,os
W,H,FPS=1080,1920,30
K=(.07,.07,.09);P=(.95,.95,.93);A=(1,.42,.16);SKY=(.49,.76,.86);SKY2=(.36,.63,.78);VIO=(.42,.25,.66);GR=(.36,.66,.36);GR2=(.31,.59,.32);SK=(.96,.76,.60);Y=(1,.83,.30);TEA=(.22,.50,.52);GY=(.78,.80,.80)
B,N='DIbangers','DIcomic'
def cl(x):return max(0.,min(1.,x))
def eo(x):x=cl(x);return 1-(1-x)**4
def io(x):x=cl(x);return x*x*(3-2*x)
def pop(x):
    x=cl(x);return 0 if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2 if x<1 else 1
def lp(a,b,p):return a+(b-a)*p
def ink(c,col,w=10):
    c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*K);c.set_line_width(w);c.set_line_join(1);c.stroke()
def ell(c,x,y,rx,ry,col,w=10,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,6.2832);c.restore()
    ink(c,col,w) if w else (c.set_source_rgb(*col),c.fill())
def limb(c,pts,w,col,o=9):
    for ww,cc in((w+2*o,K),(w,col)):
        c.new_path();c.move_to(*pts[0])
        if len(pts)==3:
            for q in pts[1:]:c.line_to(*q)
        else:
            for q in pts[1:]:c.line_to(*q)
        c.set_line_width(ww);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*cc);c.stroke()
_ht={}
def tone(c,col,al,step=22,r=5):
    key=(col,al,step,r)
    if key not in _ht:
        s=C.ImageSurface(C.FORMAT_ARGB32,step*2,step*2);q=C.Context(s);q.set_source_rgba(*col,al)
        for x,y in((step/2,step/2),(step*1.5,step*1.5)):q.arc(x,y,r,0,6.2832);q.fill()
        p=C.SurfacePattern(s);p.set_extend(C.EXTEND_REPEAT);_ht[key]=p
    c.set_source(_ht[key])
def tonebox(c,x,y,w,h,col,al,step=22,r=5):tone(c,col,al,step,r);c.rectangle(x,y,w,h);c.fill()
def rays(c,x,y,c1,c2,n=18,rot=0):
    c.set_source_rgb(*c1);c.paint();c.set_source_rgb(*c2)
    for i in range(n):
        a=rot+i*6.2832/n;c.move_to(x,y);c.line_to(x+2600*math.cos(a),y+2600*math.sin(a));c.line_to(x+2600*math.cos(a+3.1416/n),y+2600*math.sin(a+3.1416/n));c.close_path();c.fill()
def tw(c,s,f,z):c.select_font_face(f);c.set_font_size(z);return c.text_extents(s)[4]
def txt(c,s,x,y,f,z,col,out=0,ctr=True):
    w=tw(c,s,f,z);c.new_path();c.move_to(x-(w/2 if ctr else 0),y);c.text_path(s)
    if out:c.set_source_rgb(*K);c.set_line_width(out);c.set_line_join(1);c.stroke_preserve()
    c.set_source_rgb(*col);c.fill()
def at(c,x,y,s,r=0):c.translate(x,y);c.rotate(r);c.scale(max(s,.001),max(s,.001))
def cap(c,lines,x,y,t,t0,z=74,rot=-.02,col=Y):
    p=pop((t-t0)/.35)
    if p<=.01:return
    c.save();w=max(tw(c,l,B,z) for l in lines)+64;h=len(lines)*z*1.08+44;at(c,x+w/2,y+h/2,p,rot)
    c.rectangle(-w/2+12,-h/2+12,w,h);c.set_source_rgb(*K);c.fill();c.rectangle(-w/2,-h/2,w,h);ink(c,col,9)
    for i,l in enumerate(lines):txt(c,l,-w/2+32,-h/2+z*.98+i*z*1.08+10,B,z,K,ctr=False)
    c.restore()
def bub(c,lines,x,y,tx,ty,t,t0,z=66):
    p=pop((t-t0)/.32)
    if p<=.01:return
    c.save();c.translate(tx,ty);c.scale(p,p);c.translate(-tx,-ty)
    w=max(tw(c,l,N,z) for l in lines)/2*1.28+38;h=(len(lines)*z*1.1)/2*1.35+30
    a=math.atan2(ty-y,tx-x);c.new_path()
    c.save();c.translate(x,y);c.scale(w,h);c.arc(0,0,1,0,6.2832);c.restore()
    c.set_line_width(22);c.set_source_rgb(*K);c.stroke()
    nx,ny=-math.sin(a)*38,math.cos(a)*38;bx,by=x+math.cos(a)*w*.6,y+math.sin(a)*h*.6
    c.move_to(bx+nx,by+ny);c.line_to(tx,ty);c.line_to(bx-nx,by-ny);c.close_path();ink(c,P,12)
    c.save();c.translate(x,y);c.scale(w,h);c.arc(0,0,1,0,6.2832);c.restore();c.set_source_rgb(1,1,1);c.fill()
    c.move_to(bx+nx*.86,by+ny*.86);c.line_to(tx-(tx-bx)*.12,ty-(ty-by)*.12);c.line_to(bx-nx*.86,by-ny*.86);c.close_path();c.set_source_rgb(1,1,1);c.fill()
    for i,l in enumerate(lines):txt(c,l,x,y+z*.34+(i-(len(lines)-1)/2)*z*1.1,N,z,K)
    c.restore()
def sfx(c,s,x,y,z,col,t,t0,rot=-.12,d=9):
    p=pop((t-t0)/.25)*(1-cl((t-t0-d)/.2))
    if p<=.01:return
    c.save();at(c,x,y,p,rot+.02*math.sin(math.floor(t*10)*2.1));txt(c,s,9,9,B,z,K,24);txt(c,s,0,0,B,z,col,20);c.restore()
def eye(c,x,y,r,px,py,lid=0,pr=.42):
    ell(c,x,y,r*.86,r,(1,1,1),max(5,r*.1));ell(c,x+px*r*.4,y+py*r*.5,r*pr,r*pr,K,0);ell(c,x+px*r*.4-r*.12,y+py*r*.5-r*.14,r*.12,r*.12,(1,1,1),0)
def head(c,x,y,R,up,mouth,hair=K,glasses=False,tache=None,wide=0,lean=0):
    lw=max(7,R*.045);c.save();c.translate(x,y);c.rotate(lean)
    ell(c,-R*.93,R*.1,R*.2,R*.26,SK,lw);ell(c,R*.93,R*.1,R*.2,R*.26,SK,lw)
    c.new_path();c.move_to(-R*.92,-R*.25);c.curve_to(-R*.95,R*.75,-R*.45,R*1.16,0,R*1.16);c.curve_to(R*.45,R*1.16,R*.95,R*.75,R*.92,-R*.25);c.curve_to(R*.85,-R*1.1,-R*.85,-R*1.1,-R*.92,-R*.25);c.close_path();ink(c,SK,lw)
    c.new_path();c.move_to(-R*.98,-R*.05);c.curve_to(-R*1.12,-R*.95,-R*.5,-R*1.32,R*.1,-R*1.24);c.curve_to(R*.85,-R*1.2,R*1.1,-R*.6,R*.98,-R*.05);c.curve_to(R*.86,-R*.35,R*.7,-R*.55,R*.45,-R*.62);c.curve_to(R*.0,-R*.5,-R*.45,-R*.5,-R*.6,-R*.66);c.curve_to(-R*.8,-R*.5,-R*.9,-R*.3,-R*.98,-R*.05);c.close_path();ink(c,hair,lw)
    r=R*(.24+.07*wide);dy=-R*.06*up
    for s in(-1,1):
        eye(c,s*R*.38,R*.08+dy,r,0 if up else .2,-up*.95,pr=.42-.1*wide)
        c.move_to(s*R*.62,-R*.28-R*.16*wide+dy);c.curve_to(s*R*.5,-R*.4-R*.16*wide+dy,s*R*.3,-R*.4-R*.16*wide+dy,s*R*.17,-R*.3-R*.12*wide+dy);c.set_line_width(R*.1);c.set_line_cap(1);c.set_source_rgb(*(hair if hair!=GY else (.45,.47,.48)));c.stroke()
        if glasses:
            c.arc(s*R*.38,R*.08+dy,r*1.35,0,6.2832);c.set_line_width(lw*1.1);c.set_source_rgb(*K);c.stroke()
    if glasses:c.move_to(-R*.08,R*.05);c.line_to(R*.08,R*.05);c.set_line_width(lw*1.1);c.stroke()
    c.move_to(-R*.03,R*.3);c.curve_to(R*.12,R*.42,R*.14,R*.52,-R*.06,R*.52);c.set_line_width(lw);c.set_source_rgb(*K);c.stroke()
    if tache:c.move_to(-R*.42,R*.72);c.curve_to(-R*.2,R*.5,R*.2,R*.5,R*.42,R*.72);c.curve_to(R*.15,R*.72,-R*.15,R*.72,-R*.42,R*.72);ink(c,tache,lw)
    if mouth>0:ell(c,0,R*.82,R*(.2+.06*mouth),R*.2*mouth,(.55,.12,.14),lw)
    else:c.move_to(-R*.22,R*.78);c.curve_to(-R*.08,R*.86,R*.1,R*.86,R*.24,R*.74);c.set_line_width(lw);c.stroke()
    c.restore()
def ufo(c,x,y,rx,ry,col,t,ph=0,rot=0):
    y+=10*math.sin(t*2+ph);ell(c,x,y,rx,ry,col,12,rot)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx-7,ry-7);c.arc(0,0,1,0,6.2832);c.restore();c.save();c.clip()
    c.save();c.translate(x,y);c.rotate(rot);tonebox(c,-rx,ry*.08,2*rx,ry,K,.5,18,5.4)
    c.save();c.translate(-rx*.35,-ry*.45);c.scale(rx*.33,ry*.16);c.arc(0,0,1,0,6.2832);c.restore();c.set_source_rgba(1,1,1,.9);c.fill();c.restore();c.restore()


NT=(.09,.13,.27);PAP=(.90,.95,.88);RED=(.88,.16,.16)
random.seed(5);ST=[(random.random()*W,random.random()*1150,random.random()*4+2,random.random()*6) for _ in range(90)]
def cielo(c,t,gy=1380,n=1):
    c.set_source_rgb(*NT);c.paint();tonebox(c,0,0,W,gy,(.14,.21,.40),1,28,8)
    for x,y,r,p in ST:
        q=r*(1+.5*math.sin(t*4+p));c.new_path()
        for i in range(8):a=i*.7854;k=q*2.6 if i%2==0 else q*.8;c.line_to(x+k*math.cos(a),y+k*math.sin(a))
        c.close_path();c.set_source_rgb(1,.95,.75);c.fill()
    if n:c.rectangle(-20,gy,W+40,H-gy+20);ink(c,(.22,.34,.30),12)
def parab(c,x,y,s,r,col=(.86,.88,.90)):
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-90,300);c.line_to(-24,20);c.line_to(24,20);c.line_to(90,300);c.close_path();ink(c,(.55,.58,.64),12)
    c.move_to(-58,170);c.line_to(58,170);c.set_line_width(12);c.set_source_rgb(*K);c.stroke()
    c.rotate(r);limb(c,[(-120,-60),(0,-250),(120,-60)],14,(.55,.58,.64),8)
    c.new_path();c.move_to(-230,-110);c.curve_to(-170,90,170,90,230,-110);c.close_path();ink(c,col,13)
    c.save();c.translate(0,-110);c.scale(230,44);c.arc(0,0,1,0,6.2832);c.restore();ink(c,(.97,.97,.98),13);ell(c,0,-255,28,28,A,11);c.restore()
def onde(c,x,y,r0,t,n=4,col=Y,a0=0,a1=6.2832,sp=120,v=1.2):
    for i in range(n):
        q=(t*v+i)%n;r=r0+q*sp;c.new_path();c.arc(x,y,r,a0,a1);c.set_line_width(20);c.set_line_cap(1);c.set_source_rgb(*K);c.stroke_preserve();c.set_line_width(9);c.set_source_rgb(*col);c.stroke()

RED=(.88,.16,.16)

SAB=(.86,.62,.38);SAB2=(.74,.44,.28);STG=(.80,.86,.90)
def deserto(c,t,gy=1320,notte=0):
    if notte:cielo(c,t,gy+40,0)
    else:
        c.set_source_rgb(*SKY);c.paint();tonebox(c,0,0,W,gy,SKY2,.55,30,8);ell(c,880,330,120,120,Y,12)
    m=SAB2 if not notte else (.34,.24,.34);s_=SAB if not notte else (.50,.36,.36)
    c.new_path();c.move_to(-20,gy+60)
    for p in((-20,gy-120),(60,gy-130),(110,gy-330),(380,gy-330),(440,gy-110),(640,gy-100),(690,gy-230),(900,gy-230),(950,gy-90),(W+20,gy-80),(W+20,gy+60)):c.line_to(*p)
    c.close_path();ink(c,m,12)
    c.rectangle(-20,gy,W+40,H-gy+40);ink(c,s_,12);tonebox(c,-20,gy+10,W+40,H-gy,m,.35,34,7)
def cactus(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);limb(c,[(0,0),(0,-300)],56,GR,10);limb(c,[(0,-110),(90,-110),(90,-210)],38,GR,10);limb(c,[(0,-160),(-84,-160),(-84,-240)],38,GR,10);c.move_to(0,-20);c.line_to(0,-290);c.set_line_width(7);c.set_source_rgb(*GR2);c.stroke();c.restore()
def pezzo(c,x,y,s,r,col=STG):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.new_path();c.move_to(-60,-20);c.line_to(-10,-46);c.line_to(58,-24);c.line_to(44,30);c.line_to(-24,42);c.close_path();ink(c,col,9);c.move_to(-34,-8);c.line_to(8,-20);c.line_to(26,14);c.set_line_width(6);c.set_source_rgb(1,1,1);c.stroke();c.restore()
def stella(c,x,y,s):
    c.new_path()
    for i in range(8):a=i*.7854;k=s if i%2==0 else s*.3;c.line_to(x+k*math.cos(a),y+k*math.sin(a))
    c.close_path();ink(c,(1,1,.85),6)
def cowboy(c,x,y,s,col,mouth,up=0,arm=None,lean=0):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-210,620);c.curve_to(-230,230,-120,150,0,150);c.curve_to(120,150,230,230,210,620);c.close_path();ink(c,col,13)
    c.move_to(-60,158);c.line_to(0,240);c.line_to(60,158);c.close_path();ink(c,RED,11)
    for p in(arm or []):limb(c,p,62,col,11);ell(c,*p[-1],44,44,SK,11)
    head(c,0,0,165,up,mouth,hair=(.42,.26,.14),tache=(.42,.26,.14),lean=lean)
    c.save();c.rotate(lean);c.new_path();c.move_to(-150,-110);c.curve_to(-150,-330,-60,-290,0,-260);c.curve_to(60,-290,150,-330,150,-110);c.close_path();ink(c,(.62,.40,.20),13)
    c.new_path();c.move_to(-300,-150);c.curve_to(-180,-70,180,-70,300,-150);c.curve_to(230,-30,-230,-30,-300,-150);c.close_path();ink(c,(.70,.46,.24),13);c.restore();c.restore()
def pallone(c,x,y,s,t,n=3):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.05*math.sin(t*1.5));c.move_to(0,0);c.line_to(0,200+n*190);c.set_line_width(9);c.set_source_rgb(*K);c.stroke()
    c.new_path();c.move_to(0,170);c.curve_to(-60,130,-190,20,-190,-110);c.curve_to(-190,-310,190,-310,190,-110);c.curve_to(190,20,60,130,0,170);c.close_path();ink(c,(.97,.95,.90),13);ell(c,-80,-170,34,58,(1,1,1),0,.5)
    for i in range(n):
        yy=300+i*190;c.save();c.translate(0,yy);c.rotate(.25*math.sin(t*2+i));c.new_path()
        for a in range(6):c.line_to(84*math.cos(a*1.0472),84*math.sin(a*1.0472))
        c.close_path();ink(c,STG,11)
        for a in range(3):c.move_to(84*math.cos(a*1.0472),84*math.sin(a*1.0472));c.line_to(-84*math.cos(a*1.0472),-84*math.sin(a*1.0472))
        c.set_line_width(6);c.set_source_rgb(*K);c.stroke();c.restore()
    c.restore()
def s1(c,t):
    deserto(c,t);cactus(c,150,1480,1.05);r=random.Random(4)
    for i in range(16):
        x,y=r.uniform(60,1030),r.uniform(1420,1860);pezzo(c,x,y,.7+(y-1400)/700,r.uniform(-1,1),STG if i%4 else (.72,.50,.30))
    for i in range(5):
        if (t*2.2+i*.6)%1.6<.5:stella(c,[220,470,900,700,120][i],[1620,1790,1500,1850,1840][i],44)
    cowboy(c,640,1180,1.12,(.30,.46,.68),.3 if t>1 else 0,0,[[(-160,300),(-290,250),(-250,90)]],-.05)
    pezzo(c,355,1235,1.7,.3+.06*math.sin(t*5));cap(c,["Ma i rottami trovati","nel ranch erano strani"],60,110,t,.2,88);bub(c,["E questa roba","cos'è?"],400,620,560,960,t,1.0,82)
def s2(c,t):
    rays(c,540,1000,(1,.80,.28),(1,.70,.16),18,t*.12);p=eo(t/.45);c.save();at(c,540,1060,lp(.55,1,p),lp(-.9,-.05,p)+.01*math.sin(t*4))
    c.rectangle(-424,-584,880,1200);c.set_source_rgb(*K);c.fill();c.rectangle(-440,-600,880,1200);ink(c,(.97,.95,.88),13)
    txt(c,"L'ECO DEL DESERTO",0,-505,N,62,K);c.rectangle(-400,-475,800,9);c.set_source_rgb(*K);c.fill();txt(c,"8 luglio 1947",0,-420,N,40,K);c.rectangle(-400,-398,800,5);c.fill()
    txt(c,"L'ESERCITO:",0,-285,B,118,K);txt(c,"ABBIAMO UN",0,-150,B,142,K);txt(c,"DISCO VOLANTE!",0,0,B,148,RED)
    c.save();c.rectangle(-400,50,470,350);ink(c,(.62,.74,.80),9);c.rectangle(-400,50,470,350);c.clip();c.rectangle(-400,310,470,120);c.set_source_rgb(*SAB);c.fill();ufo(c,-165,205,130,46,(.80,.84,.86),t);c.restore()
    for i in range(9):c.rectangle(105,58+i*40,295 if i%4!=3 else 180,15);c.set_source_rgb(.55,.54,.50);c.fill()
    for i in range(3):c.rectangle(-400,440+i*42,800 if i<2 else 500,15);c.set_source_rgb(.55,.54,.50);c.fill()
    c.restore();cap(c,["8 luglio 1947.","L'esercito annuncia:"],60,110,t,.05,92);sfx(c,"INCREDIBILE!",560,1800,170,A,t,1.3,-.06)
def s3(c,t):
    c.set_source_rgb(.44,.56,.46);c.paint();tonebox(c,0,0,W,H,(.36,.48,.39),.8,36,9)
    c.rectangle(90,440,330,250);ink(c,(.90,.84,.66),12);c.move_to(130,620);c.curve_to(200,480,280,640,380,500);c.set_line_width(10);c.set_source_rgb(*RED);c.stroke()
    cx,cy=560,1060;c.save();c.translate(cx,cy);c.new_path();c.move_to(-330,900);c.curve_to(-340,330,-190,230,0,230);c.curve_to(190,230,340,330,330,900);c.close_path();ink(c,(.52,.46,.28),14)
    c.move_to(-70,236);c.line_to(0,420);c.line_to(70,236);c.close_path();ink(c,(.93,.90,.80),11);c.move_to(-18,262);c.line_to(18,262);c.line_to(26,400);c.line_to(0,430);c.line_to(-26,400);c.close_path();ink(c,(.30,.26,.16),9)
    for i in range(6):c.rectangle(110+(i%3)*54,400+(i//3)*44,46,34);ink(c,[RED,Y,TEA,VIO,A,GR][i],7)
    c.restore()
    limb(c,[(290,1500),(170,1640),(330,1610)],84,(.52,.46,.28),12);limb(c,[(830,1500),(960,1640),(790,1610)],84,(.52,.46,.28),12)
    for q in range(3):pezzo(c,470+q*90,1650+18*math.sin(q*3+t*8),2.2,.4*q+.04*math.sin(t*9))
    ell(c,340,1610,52,52,SK,12);ell(c,780,1610,52,52,SK,12)
    head(c,cx,cy-30,225,0 if t<2 else .15,.55 if int(t*7)%2 and 1<t<2.6 else .15,hair=GY,tache=None)
    c.new_path();c.move_to(cx-235,cy-150);c.curve_to(cx-290,cy-400,cx+290,cy-400,cx+235,cy-150);c.close_path();ink(c,(.52,.46,.28),14);c.new_path();c.move_to(cx-240,cy-160);c.curve_to(cx-120,cy-90,cx+120,cy-90,cx+240,cy-160);c.curve_to(cx+150,cy-30,cx-150,cy-30,cx-240,cy-160);c.close_path();ink(c,(.20,.17,.12),13);stella(c,cx,cy-255,56)
    for q in(.55,2.1):
        if q<t<q+.1:c.set_source_rgba(1,1,1,.45);c.paint()
    cap(c,["Poche ore dopo..."],60,110,t,.25,100);bub(c,["Contrordine!","È un pallone meteo."],540,520,560,800,t,.9,68)
def s4(c,t):
    cielo(c,t,1560,0);c.new_path();c.arc(880,330,110,0,6.2832);ink(c,(.97,.95,.82),12)
    c.rectangle(-20,1620,W+40,330);ink(c,(.50,.36,.36),12)
    pallone(c,700+18*math.sin(t),720-30*t,1.15,t,3)
    for k in(0,1):onde(c,700+18*math.sin(t),1390-30*t,60,t+k*.5,2,(1,.45,.30),.3,2.84,90)
    omino2(c,250,1560,t);cap(c,["Nel 1994 la verità:","era un pallone SPIA"],50,110,t,.25,92);bub(c,["Ascoltava le","bombe russe."],345,1010,290,1330,t,1.3,64)
def omino2(c,x,y,t):
    c.save();c.translate(x,y);c.new_path();c.move_to(-190,400);c.curve_to(-200,160,-110,110,0,110);c.curve_to(110,110,200,160,190,400);c.close_path();ink(c,(.24,.26,.32),13)
    head(c,0,-30,150,.9,.15,hair=K);c.save()
    for s in(-1,1):c.new_path();c.move_to(s*14,-42);c.line_to(s*112,-52);c.curve_to(s*112,20,s*30,24,s*14,-42);c.close_path();ink(c,(.16,.17,.2),8)
    c.restore();c.new_path();c.move_to(-135,-110);c.curve_to(-130,-270,130,-270,135,-110);c.close_path();ink(c,(.30,.32,.38),12);c.new_path();c.move_to(-230,-105);c.line_to(230,-105);c.set_line_width(44);c.set_line_cap(1);c.set_source_rgb(*K);c.stroke_preserve();c.set_line_width(24);c.set_source_rgb(.30,.32,.38);c.stroke();c.restore()
def s5(c,t):
    c.set_source_rgb(.62,.52,.42);c.paint();tonebox(c,0,0,W,H,(.54,.44,.35),.7,36,9)
    for r_ in range(4):
        y=470+r_*330;c.rectangle(-20,y+250,W+40,44);ink(c,(.46,.30,.18),11)
        for i in range(8):
            if (r_,i) in((1,2),(1,3),(1,4),(1,5)):continue
            h_=190+((i*37+r_*53)%50);c.rectangle(30+i*130,y+250-h_,104,h_);ink(c,[TEA,(.80,.48,.16),(.60,.24,.24),(.36,.42,.60)][(i+r_)%4],10);c.rectangle(48+i*130,y+250-h_+36,68,44);ink(c,P,6)
    if t>.5:
        for a in range(3):ell(c,lp(460,400,.5)+a*60,1010,9,9,K,0)
        txt(c,"1946-1949",542,1030,B,86,Y,16)
    for a in((0,0),):limb(c,[(850,1030),(560+6*math.sin(t*8),980)],0.1,K,0)
    omino3(c,300,1600,t);cap(c,["E i messaggi","della base?"],60,110,t,.25,104);sfx(c,"DISTRUTTI!",600,1360,220,A,t,1.2,-.1);bub(c,["Da chi?","Nessuno lo sa."],800,1660,480,1590,t,1.9,74)
def omino3(c,x,y,t):
    c.save();c.translate(x,y);c.new_path();c.move_to(-200,400);c.curve_to(-210,180,-110,130,0,130);c.curve_to(110,130,210,180,200,400);c.close_path();ink(c,(.36,.50,.40),13)
    k=-40*io((t-1.8)/.4);limb(c,[(-170,260),(-250,200),(-215,70+k)],46,(.36,.50,.40),10);limb(c,[(170,260),(250,200),(215,70+k)],46,(.36,.50,.40),10);ell(c,-215,60+k,38,38,SK,10);ell(c,215,60+k,38,38,SK,10)
    head(c,0,-20,165,0,.2 if t>1.2 else 0,hair=(.62,.36,.16),glasses=True,wide=.8);c.restore()
def s6(c,t):
    deserto(c,t,1480,1);b=abs(math.sin(t*3))*14;x,y=430,1330-b;cactus(c,930,1640,1.2);luc=.5+.5*math.sin(t*5)
    for i in range(6):pezzo(c,90+i*180,1700+(i%2)*90,1+.2*(i%3),i*.7)
    c.save();c.translate(x,y)
    for s in(-1,1):
        for i in range(4):
            x1,y1=s*(200+i*34-i*i*6),-70+i*58;fx,fy=s*(310-i*62),250+b-(3-i)*18
            if s>0 and i==0:x1,y1,fx,fy=250,-40,300,-170+16*math.sin(t*12)
            c.move_to(s*90,20);c.line_to(x1,y1);c.line_to(fx,fy);c.set_line_width(24);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*K);c.stroke()
    ell(c,0,20,185,170,VIO,13);c.save();c.scale(178,163);c.arc(0,.13,1,0,6.2832);c.restore();c.save();c.clip();tonebox(c,-190,70,380,130,K,.45);c.restore()
    for s in(-1,1):eye(c,s*68,-10,64,-.6 if t>1.2 else .7,-.4,pr=.4)
    c.move_to(-40,88);c.curve_to(-16,112,20,112,44,84);c.set_line_width(11);c.set_source_rgb(*K);c.stroke();ell(c,-124,74,26,15,A,0);ell(c,124,74,26,15,A,0)
    c.new_path();c.move_to(-160,-92);c.line_to(-110,-150);c.line_to(-40,-255);c.line_to(26,-170);c.line_to(110,-200);c.line_to(160,-92);c.close_path();ink(c,STG,12);c.move_to(-90,-110);c.line_to(-40,-225);c.line_to(0,-110);c.set_line_width(6);c.set_source_rgb(1,1,1);c.stroke()
    for s in(-1,1):limb(c,[(s*60,-170),(s*96,-300)],8,STG,5);ell(c,s*96,-310,22,22,A,8)
    c.restore()
    cap(c,["E gli alieni?","Nessuna prova."],70,120,t,.3,100);bub(c,["Mi avranno scambiato","per uno di loro."],540,800,x+10,y-250,t,1.2,68)

def sfera(c,x,y,r,t,k=None):
    cols=[(.62,.36,.95),(.30,.55,1.0),(.86,.16,.26)]
    if k is None:k=(t*1.1)%3
    a,b=int(k)%3,(int(k)+1)%3;f=k-int(k);col=tuple(lp(cols[a][q],cols[b][q],f) for q in range(3))
    g=C.RadialGradient(x,y,r*.6,x,y,r*2.6);g.add_color_stop_rgba(0,*col,.85+.1*math.sin(t*6));g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(x,y,r*2.6,0,6.2832);c.fill()
    ell(c,x,y,r,r,tuple(min(1,v*.8+.15) for v in col),12);ell(c,x,y,r*.55,r*.55,(1,1,.95),0,.9)
    return col

OLV=(.36,.42,.28);OLV2=(.28,.33,.22);CARTA=(.95,.93,.86)
def pino2(c,x,y,s,col):pino(c,x,y,s,col)
def bosco(c,t,gy=1500):
    cielo(c,t,H+80,0)
    for k in range(8):pino(c,-60+k*160,gy-380+(k%2)*50,2.0,(.08,.22,.14))
    c.rectangle(-20,gy,W+40,H-gy+40);ink(c,(.06,.15,.10),12)
    for k in range(7):pino(c,-90+k*190,gy+60+(k%2)*40,2.6,(.05,.13,.09))
def luce(c,x,y,r,col,a=.85):
    g=C.RadialGradient(x,y,r*.2,x,y,r*2.4);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(x,y,r*2.4,0,6.2832);c.fill();ell(c,x,y,r*.45,r*.45,(1,1,.95),5)
def elmetto(c,x,y,R):
    c.new_path();c.move_to(x-R*1.08,y-R*.2);c.curve_to(x-R*1.1,y-R*1.45,x+R*1.1,y-R*1.45,x+R*1.08,y-R*.2);c.close_path();ink(c,OLV,max(7,R*.05))
    tonebox(c,x-R*.9,y-R*1.1,R*1.8,R*.5,OLV2,.0)
def memo(c,x,y,s,r,t,firma=1):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
    c.rectangle(-300+16,-400+16,600,800);c.set_source_rgb(*K);c.fill();c.rectangle(-300,-400,600,800);ink(c,CARTA,12)
    txt(c,"DEPARTMENT OF THE AIR FORCE",0,-330,N,30,K)
    c.rectangle(-240,-305,480,5);c.set_source_rgb(*K);c.fill()
    txt(c,"13 Jan 81",170,-250,N,30,K)
    txt(c,"SUBJECT: Unexplained Lights",-240,-190,N,32,K,ctr=False)
    for k in range(9):c.rectangle(-240,-130+k*40,480 if k%4!=3 else 300,13);c.set_source_rgb(.62,.62,.58);c.fill()
    p=cl(firma)
    if p>0:
        c.new_path();c.move_to(-60,290)
        n=int(40*p)
        for i in range(n):u=i/40;c.line_to(-60+u*260,290-30*math.sin(u*14)-10*u)
        c.set_line_width(7);c.set_source_rgb(.15,.2,.55);c.stroke()
    txt(c,"CHARLES I. HALT, Lt Col",60,350,N,28,K)
    c.restore()
def documento(c,t):
    rays(c,540,1000,(.16,.18,.26),(.21,.23,.33),18,t*.1)
    memo(c,540,1080,1.18,-.05+.01*math.sin(t*2),t,cl((t-.6)/1.6))
    q=pop((t-1.9)/.3)
    if q>.01:
        c.save();at(c,770,1250,q,.25);c.rectangle(-170,-60,340,120);c.set_source_rgb(.85,.15,.15);c.set_line_width(12);c.stroke();txt(c,"FIRMATO",0,26,B,74,(.85,.15,.15));c.restore()
    cap(c,["Perché il colonnello","Halt ha firmato questo?"],50,110,t,.05,82)
def soldato(c,x,y,s,mouth,up,ang):
    c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();c.move_to(-200,640);c.curve_to(-220,240,-120,160,0,160);c.curve_to(120,160,220,240,200,640);c.close_path();ink(c,OLV,13)
    c.save();c.rotate(ang);c.new_path();c.move_to(150,300);c.line_to(2200,-400);c.line_to(2200,500);c.close_path()
    g=C.LinearGradient(150,300,1600,300);g.add_color_stop_rgba(0,1,.95,.6,.55);g.add_color_stop_rgba(1,1,.95,.6,0);c.set_source(g);c.fill()
    c.rectangle(60,270,120,60);ink(c,(.25,.25,.28),9);c.restore()
    head(c,0,0,160,up,mouth,hair=(.30,.20,.12));elmetto(c,0,-20,160)
    c.restore()
def pattuglia(c,t):
    bosco(c,t,1560)
    for q in range(3):
        x=560+q*170+30*math.sin(t*1.4+q*2);y=760+q*90+25*math.sin(t*2.1+q)
        luce(c,x,y,60,[(1,.35,.25),(.40,.65,1),(1,.88,.45)][q])
    soldato(c,250,1420,1.0,.5 if t>1.2 else .1,.6,-.35)
    cap(c,["Inghilterra,","dicembre 1980"],50,110,t,.05,90)
    bub(c,["Luci tra","gli alberi!"],760,1250,420,1380,t,1.1,62)
def registratore(c,x,y,s,t,on=1):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-170,-110,340,220);ink(c,(.20,.21,.24),12)
    c.rectangle(-140,-80,280,110);ink(c,(.62,.66,.70),8)
    for dx in(-65,65):
        c.save();c.translate(dx,-25);c.rotate(t*5*on);ell(c,0,0,38,38,P,7)
        for a in range(3):c.move_to(0,0);c.line_to(38*math.cos(a*2.094),38*math.sin(a*2.094))
        c.set_line_width(6);c.set_source_rgb(*K);c.stroke();ell(c,0,0,9,9,K,0);c.restore()
    ell(c,120,70,16,16,(1,.2,.2) if (on and int(t*3)%2==0) else (.4,.1,.1),5);c.restore()
def halt(c,t):
    bosco(c,t,1700)
    luce(c,820,520,55,(1,.88,.45),.6+.2*math.sin(t*3))
    c.new_path();c.move_to(140,1960);c.curve_to(150,1600,300,1480,520,1480);c.curve_to(740,1480,890,1600,900,1960);c.close_path();ink(c,OLV,13)
    head(c,520,1240,190,.5,.35 if t>.8 else 0,hair=(.42,.30,.18),tache=(.42,.30,.18));elmetto(c,520,1220,190)
    limb(c,[(760,1700),(820,1560),(780,1440)],58,OLV,11)
    registratore(c,760,1380,1.0,t)
    cap(c,["Due notti dopo:","il colonnello Halt"],50,110,t,.05,86)
    sfx(c,"CLICK!",860,900,120,Y,t,.5,.1)
    bub(c,["Registro","tutto."],300,760,420,1050,t,1.3,64)
def contatore(c,t):
    c.set_source_rgb(.07,.12,.09);c.paint();tonebox(c,0,0,W,H,(.10,.18,.12),.8,34,8)
    for k,(x,y) in enumerate(((270,1300),(560,1450),(820,1270))):
        p=pop((t-.3-k*.35)/.3)
        if p>.01:
            c.save();at(c,x,y,p);ell(c,0,0,140,48,(.20,.14,.09),10);ell(c,0,6,105,30,(.11,.08,.05),0);c.restore()
            txt(c,str(k+1),x,y-80,B,80,Y,16) if p>.9 else None
    c.save();c.translate(560,720);c.rotate(-.04);c.rectangle(-230,-170,460,340);ink(c,(.85,.70,.20),12)
    c.rectangle(-180,-130,360,170);ink(c,P,8)
    c.new_path();c.arc(0,40,150,3.6,5.82);c.set_line_width(6);c.set_source_rgb(*K);c.stroke()
    a=3.75+ (1.6*cl((t-1.4)/.6))*(.7+.3*math.sin(t*13)) if t>1.4 else 3.75
    c.move_to(0,40);c.line_to(140*math.cos(a),40+140*math.sin(a));c.set_line_width(9);c.set_source_rgb(.85,.12,.12);c.stroke()
    ell(c,0,40,14,14,K,0);txt(c,"RADIAZIONI",0,130,B,44,K);c.restore()
    limb(c,[(560,900),(560,1060)],20,K,4)
    cap(c,["Nel terreno:","3 buche"],50,110,t,.05,96)
    cap(c,["E il contatore","si muove!"],470,1580,t,1.5,80,.03,P)
    for k,d in enumerate((1.5,1.9,2.3,2.7)):sfx(c,"TIC!",[180,880,250,860][k],[520,480,1000,980][k],100,(.5,1,.5),t,d,[.1,-.1,-.15,.12][k],.5)

def auto(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-200,0);c.line_to(-200,-70);c.curve_to(-180,-90,-120,-95,-90,-100);c.line_to(-50,-170);c.line_to(90,-170);c.line_to(140,-100);c.curve_to(190,-95,210,-80,210,-60);c.line_to(210,0);c.close_path();ink(c,(.85,.82,.72),10)
    c.new_path();c.move_to(-35,-155);c.line_to(80,-155);c.line_to(115,-104);c.line_to(-62,-104);c.close_path();ink(c,(.25,.32,.42),7)
    for dx in(-120,130):ell(c,dx,0,46,46,K,0);ell(c,dx,0,20,20,GY,0)
    c.restore()
def scena_genova(c,t):
    cielo(c,t,1400,0);c.rectangle(-20,1330,W+40,630);ink(c,(.10,.12,.10),12)
    c.new_path();c.move_to(560,1330);c.line_to(560,1060);c.line_to(720,940);c.line_to(880,1060);c.line_to(880,1330);c.close_path();ink(c,(.30,.28,.30),11)
    for k in range(2):c.rectangle(600+k*160,1130,90,90);ink(c,(.08,.09,.12),8)
    for k in range(5):pino(c,-60+k*130,1250+(k%2)*40,1.5,(.08,.20,.13))
    for q in range(4):
        x=420+q*150+40*math.sin(t*1.3+q*2);y=lp(1250,1150,eo(t/2.5))+(q%2)*60+20*math.sin(t*2+q)
        luce(c,x,y,38,[(1,.3,.25),(.35,.6,1),(1,.85,.4),(.6,1,.6)][q])
    auto(c,240,1560,1.4)
    sfx(c,"...",380,1300,90,P,t,1.2,0,99)
SC=[(documento,0,3.3),(pattuglia,3.3,6.6),(halt,6.6,9.9),(contatore,9.9,13.1)]
T=21.4;GUT=30
def panel(c,f,tt,x,y,w,h):
    c.save();c.rectangle(x,y,w,h);c.clip();s=1+.035*cl(tt/3.6);c.translate(x+w/2,y+h/2);k=max(w/W,h/H)*s;c.scale(k,k);c.translate(-W/2,-H/2);f(c,tt);c.restore()
    c.rectangle(x,y,w,h);c.set_source_rgb(*K);c.set_line_width(14);c.stroke()
_pg=None
def pagina():
    global _pg
    if _pg is None:
        _pg=C.ImageSurface(C.FORMAT_RGB24,W*2,H*2);q=C.Context(_pg);q.scale(2,2);q.set_source_rgb(*P);q.paint()
        pw,ph=(W-3*GUT)/2,(H-4*GUT)/3
        for i,(f,a,b) in enumerate(SC):
            x=GUT+(i%2)*(pw+GUT);y=GUT+(i//2)*(ph+GUT);q.save();q.rectangle(x,y,pw,ph);q.clip();k=min(pw/W,ph/H)*1.0
            k=pw/W;q.translate(x,y+(ph-H*k)*[.62,.75,.55,.6,.5,.6][i]);q.scale(k,k);f(q,b-a-.1);q.restore();q.rectangle(x,y,pw,ph);q.set_source_rgb(*K);q.set_line_width(9);q.stroke()
    return _pg
def torre(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-60,0);c.line_to(-40,-420);c.line_to(40,-420);c.line_to(60,0);c.close_path();ink(c,(.36,.40,.48),11)
    c.new_path();c.move_to(-130,-420);c.line_to(130,-420);c.line_to(100,-560);c.line_to(-100,-560);c.close_path();ink(c,(.30,.34,.42),11)
    for k in range(3):c.rectangle(-86+k*62,-535,50,80);ink(c,(1,.86,.40),6)
    c.rectangle(-140,-590,280,34);ink(c,(.24,.27,.34),10);c.restore()
def aereo(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-150,0);c.curve_to(-150,-28,120,-30,160,-6);c.curve_to(150,22,-150,24,-150,0);c.close_path();ink(c,(.86,.88,.90),9)
    c.new_path();c.move_to(-10,0);c.line_to(-80,90);c.line_to(-40,90);c.line_to(50,0);c.close_path();ink(c,(.72,.75,.80),8)
    c.new_path();c.move_to(-120,-6);c.line_to(-160,-70);c.line_to(-130,-70);c.line_to(-90,-8);c.close_path();ink(c,(.72,.75,.80),8)
    for k in range(4):ell(c,40-k*36,-6,8,8,(.30,.55,.75),0)
    c.restore()
def pino(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-14,-20,28,80);ink(c,(.25,.17,.10),7)
    for k in range(3):c.new_path();c.move_to(-110+k*22,-20-k*95);c.line_to(0,-170-k*95);c.line_to(110-k*22,-20-k*95);c.close_path();ink(c,col,9)
    c.restore()
def scena_caselle_old(c,t):
    cielo(c,t,1400,0);c.rectangle(-20,1330,W+40,630);ink(c,(.08,.14,.10),12)
    for k in range(9):pino(c,-40+k*135,1010+(k%2)*40,1.4,(.10,.26,.16))
    for k in range(8):pino(c,-80+k*170,1340+(k%2)*30,1.8,(.06,.18,.11))
    for q in range(3):
        x=360+q*190+40*math.sin(t*1.3+q*2);y=lp(600,900,eo(t/2.5))+q*50+20*math.sin(t*2+q);col=[(1,.3,.25),(.35,.6,1),(1,.85,.4)][q]
        g=C.RadialGradient(x,y,10,x,y,110);g.add_color_stop_rgba(0,*col,.8);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(x,y,110,0,6.2832);c.fill();ell(c,x,y,24,24,(1,1,.95),5)
    c.rectangle(-20,1560,W+40,10);c.set_source_rgb(.6,.62,.6);c.fill()
    for k in range(12):c.rectangle(k*95,1500,8,100);c.set_source_rgb(.6,.62,.6);c.fill()
    c.save();c.translate(880,690);c.rotate(.1+.03*math.sin(t*2));c.rectangle(-120,-150,240,300);ink(c,P,9)
    txt(c,"MEMO",0,-95,B,56,K)
    for k in range(6):c.rectangle(-90,-55+k*36,180 if k%3!=2 else 110,12);c.set_source_rgb(.65,.65,.62);c.fill()
    c.restore()
def frame(c,t):
    c.set_source_rgb(*P);c.paint()
    m=GUT
    if t<13.5:
        for i,(f,a,b) in enumerate(SC):
            if a<=t<b+.42:
                p=eo((t-a)/.4) if i else 1;d=[(0,0),(1,0),(0,1),(-1,0)][i]
                c.save();c.translate(d[0]*(1-p)*W,d[1]*(1-p)*H)
                c.rectangle(0,0,W,H);c.set_source_rgb(*P);c.fill();panel(c,f,t-a,m,m,W-2*m,H-2*m);c.restore()
    if 13.1<=t<16.9:
        u=t-13.1;p=eo(u/.4);c.save();c.translate(0,(1-p)*H);c.rectangle(0,0,W,H);c.clip();rays(c,540,900,(.14,.16,.24),(.20,.22,.32),18,t*.1)
        q=pop((u-.2)/.4);c.save();at(c,540,880,max(q,.001)*1.15,-.04)
        c.new_path();c.move_to(-270,-180);c.curve_to(-270,-200,-260,-210,-240,-210);c.line_to(-90,-210);c.curve_to(-75,-210,-68,-206,-62,-196);c.line_to(-32,-154);c.line_to(240,-154);c.curve_to(260,-154,270,-144,270,-124);c.line_to(270,180);c.curve_to(270,200,260,210,240,210);c.line_to(-240,210);c.curve_to(-260,210,-270,200,-270,180);c.close_path();ink(c,(.93,.80,.55),16)
        txt(c,"RENDLESHAM",0,-40,B,84,K);txt(c,"1980",0,70,B,96,A);c.restore()
        for s_,y,z,d,col,f_ in(("COSA C'ERA",300,150,.35,P,B),("NEL BOSCO?",450,150,.55,Y,B),("La risposta è nel post",1250,72,1.3,P,N)):
            g=pop((u-d)/.35)
            if g>.01:c.save();at(c,540,y,g);txt(c,s_,0,0,f_,z,col,22 if f_==B else 0);c.restore()
        if u>1.8:
            g=pop((u-1.8)/.35);c.save();at(c,540,1440+10*math.sin(t*6),g);c.rectangle(-360,-95,720,190);ink(c,Y,0);txt(c,"APRI IL PROFILO",0,34,B,100,K);c.restore()
        c.restore()
    if t>=16.6:
        u=t-16.6;p=eo(u/.4);c.save();c.translate(0,(1-p)*H);c.rectangle(0,0,W,H);c.clip();c.set_source_rgb(*K);c.paint()
        panel(c,scena_genova,u,m,m+330,W-2*m,1000)
        for s_,y,z,d,col,f_,o in(("PROSSIMO CASO · SABATO",120,84,.2,Y,B,0),("Genova, 1978",250,110,.4,P,B,0),("Un metronotte chiama la centrale...",1430,54,1.0,P,N,0),("e la linea cade.",1505,54,1.4,Y,N,0)):
            g=pop((u-d)/.35)
            if g>.01:c.save();at(c,540,y,g);txt(c,s_,0,0,f_,z,col,o);c.restore()
        g=pop((u-2.1)/.35)
        if g>.01:
            c.save();at(c,540,1665+6*math.sin(t*6),g);w,h,r=330,90,45
            for dx,col in((12,P),(0,A)):
                c.new_path();c.arc(w-r+dx,-h+r+dx,r,-1.5708,0);c.arc(w-r+dx,h-r+dx,r,0,1.5708);c.arc(-w+r+dx,h-r+dx,r,1.5708,3.1416);c.arc(-w+r+dx,-h+r+dx,r,3.1416,4.7124);c.close_path();ink(c,col,13)
            txt(c,"SEGUICI!",0,46,B,130,K);c.restore()
        txt(c,"Disegni e dialoghi di fantasia.",540,1860,N,34,P);c.restore()
def surf(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);frame(C.Context(s),t);return s
if __name__=='__main__':
    if sys.argv[1]=='test':
        for t in map(float,sys.argv[2:]):surf(t).write_to_png(f't_{t}.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','tmp_v.mp4'],stdin=subprocess.PIPE)
        for i in range(int(T*FPS)):p.stdin.write(bytes(surf(i/FPS).get_data()))
        p.stdin.close();assert p.wait()==0;os.rename('tmp_v.mp4','v.mp4')
