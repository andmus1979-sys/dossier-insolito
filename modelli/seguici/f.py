import importlib.util,sys,math,subprocess,os
def load(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for k in('cap','bub','sfx'):setattr(m,k,lambda *a,**q:None)
    return m
z0=importlib.util.spec_from_file_location('base','/home/claude/r47/fum/f.py');M=importlib.util.module_from_spec(z0);z0.loader.exec_module(M)
globals().update({k:v for k,v in vars(M).items() if not k.startswith('__')})
m1,m2,m3,m4,m5=[load(n,'/home/claude/'+p) for n,p in(('a','fumetto/f.py'),('b','fumetto2/f.py'),('d','s18/fum/f.py'),('e','w77/fum/f.py'),('g','h81/fum/f.py'))]
T=22.7
def ragno(c,x,y,s,t,look=(0,0),braccio=None,happy=0,filo=0):
    c.save();c.translate(x,y);c.scale(s,s)
    if filo:c.move_to(0,-150);c.line_to(0,-2400);c.set_line_width(8);c.set_source_rgb(*P);c.stroke()
    for q in(-1,1):
        for i in range(4):
            o=10*math.sin(t*6+i*1.3+q)
            if filo:x1,y1,fx,fy=q*(215+i*12),-90+i*70,q*(290-i*34),30+i*78+o
            else:x1,y1,fx,fy=q*(200+i*34-i*i*6),-70+i*58,q*(310-i*62),250-(3-i)*18
            if q>0 and i==0 and braccio:x1,y1,fx,fy=braccio
            elif q>0 and i==0:x1,y1,fx,fy=250,-60,320,-190+22*math.sin(t*11)
            c.move_to(q*90,20);c.line_to(x1,y1);c.line_to(fx,fy);c.set_line_width(26);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*K);c.stroke()
    ell(c,0,20,185,170,VIO,13);c.save();c.scale(178,163);c.arc(0,.13,1,0,6.2832);c.restore();c.save();c.clip();tonebox(c,-190,70,380,130,K,.45);c.restore()
    bl=(t%2.3)<.12
    for q in(-1,1):
        if bl:c.move_to(q*68-44,-6);c.curve_to(q*68-20,14,q*68+20,14,q*68+44,-6);c.set_line_width(12);c.set_source_rgb(*K);c.stroke()
        else:eye(c,q*68,-10,64,look[0],look[1],pr=.42)
    if happy:c.new_path();c.move_to(-58,82);c.curve_to(-36,146,40,146,62,82);c.close_path();ink(c,(.55,.12,.14),10)
    else:c.move_to(-40,88);c.curve_to(-16,112,20,112,44,84);c.set_line_width(11);c.set_source_rgb(*K);c.stroke()
    ell(c,-128,70,26,15,A,0);ell(c,128,70,26,15,A,0);c.restore()
def a1(c,t):
    cielo(c,t,H+60,0);k=1-eo(t/.6);y=1150-1500*k+26*math.sin(t*2.6);x=540+30*math.sin(t*1.7)
    ragno(c,x,y,1.55,t,(0,.15),None,0,1);cap(c,["Ehi, tu."],70,130,t,.35,130);bub(c,["Ti piacciono","le cose strane?"],540,560,x,y-250,t,.75,92)

def corpo(c,x,y,s,col,bracci=()):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-200,620);c.curve_to(-220,230,-120,150,0,150);c.curve_to(120,150,220,230,200,620);c.close_path();ink(c,col,13)
    for p in bracci:limb(c,p,58,col,11);ell(c,*p[-1],40,40,SK,10)
    c.restore()
def nuca(c,x,y,r,hair):
    for q in(-1,1):ell(c,x+q*r*.93,y+r*.12,r*.2,r*.26,SK,9)
    ell(c,x,y,r*.95,r*1.08,hair,12)
def b2(c,t):
    cielo(c,t,1500,0);c.new_path();c.move_to(-20,1560);c.curve_to(260,1380,760,1400,W+20,1540);c.line_to(W+20,H+20);c.line_to(-20,H+20);c.close_path();ink(c,(.20,.32,.30),12)
    x=lp(1250,560,eo(t/1.1))+40*math.sin(t*1.4);y=690+20*math.sin(t*2.2)
    c.new_path();c.move_to(x-120,y+50);c.line_to(x-330,1470);c.line_to(x+330,1470);c.line_to(x+120,y+50);c.close_path();c.set_source_rgba(1,.9,.45,.26+.06*math.sin(t*9));c.fill()
    ell(c,x,y-70,150,120,(.62,.84,.90),13);ell(c,x-50,y-120,30,40,(1,1,1),0,.5);ell(c,x,y,330,92,(.70,.74,.80),14);c.save();c.translate(x,y);c.scale(322,85);c.arc(0,0,1,0,6.2832);c.restore();c.save();c.clip();tonebox(c,x-330,y+12,660,90,K,.42,20,6);c.restore()
    for k in range(5):ell(c,x-230+k*115,y+26-abs(k-2)*9,25,25,(Y if int(t*6+k)%2 else A),9)
    up=.5+.5*math.sin(t*5)
    corpo(c,330,1490,.85,(.62,.26,.24),[[(120,260),(230,90),(250,-130-18*up)]]);nuca(c,330,1510,118,(.34,.20,.12))
    corpo(c,760,1540,.8,(.24,.42,.56));nuca(c,760,1560,112,(.80,.60,.24))
    cap(c,["Cose strane","viste nel cielo"],60,120,t,.2,108)
def b3(c,t):
    c.set_source_rgb(.80,.58,.46);c.paint();tonebox(c,0,0,W,1480,(.72,.49,.38),.8,36,9);c.rectangle(-20,1480,W+40,460);ink(c,(.48,.30,.20),13)
    for k in range(5):c.move_to(-20+k*270,1480);c.line_to(-140+k*320,H);c.set_line_width(7);c.set_source_rgb(*K);c.stroke()
    l=eo((t-.35)/.8);f=lambda q:22*math.sin(t*2.6+q)*l
    c.save();c.translate(840,lp(1400,900,l)+f(0));c.rotate(.22*l+.06*math.sin(t*2));c.scale(1.15,1.15)
    for q in(-1,1):c.rectangle(q*78-13,30,26,170);ink(c,(.60,.36,.18),10)
    c.rectangle(-105,-10,210,46);ink(c,(.72,.46,.24),11);c.rectangle(-100,-230,38,225);ink(c,(.60,.36,.18),10);c.rectangle(62,-230,38,225);ink(c,(.60,.36,.18),10);c.rectangle(-100,-210,200,54);ink(c,(.72,.46,.24),11);c.restore()
    c.save();c.translate(300,lp(1380,800,l)+f(2));c.rotate(-.25*l+.08*math.sin(t*2.3));c.scale(1.2,1.2)
    for q in(-70,-35,45,80):limb(c,[(q,40),(q+8*math.sin(t*9+q),130)],26,(.95,.60,.24),8)
    limb(c,[(110,0),(170,-40),(160,-120+14*math.sin(t*6))],24,(.95,.60,.24),8);ell(c,0,10,130,74,(.95,.60,.24),11)
    for q in(-1,1):c.new_path();c.move_to(-120+q*56,-70);c.line_to(-120+q*62,-150);c.line_to(-120+q*12,-104);c.close_path();ink(c,(.95,.60,.24),10)
    ell(c,-120,-45,84,74,(.95,.60,.24),11)
    for q in(-1,1):eye(c,-120+q*32,-54,30,0,.4,pr=.5)
    ell(c,-120,-18,9,7,(.6,.2,.2),0);c.restore()
    c.save();c.translate(600,lp(1440,600,l)+f(4));c.rotate(.3*math.sin(t*1.5));c.rectangle(-80,-52,160,104);ink(c,TEA,11);c.rectangle(-62,-52,14,104);c.set_source_rgb(*Y);c.fill();c.restore()
    corpo(c,540,1440,1.0,(.36,.50,.40));head(c,540,1420,158,.8,.7 if t>1 else 0,hair=(.42,.26,.14),wide=.9)
    cap(c,["Fatti difficili","da spiegare"],60,120,t,.2,104)
def b4(c,t):
    rays(c,540,1250,(.30,.55,.62),(.25,.48,.55),18,t*.1)
    c.rectangle(-20,1560,W+40,400);ink(c,(.52,.34,.20),13);tonebox(c,-20,1575,W+40,400,(.40,.25,.14),.5,30,7)
    ragno(c,540,1180+6*math.sin(t*4),1.35,t,(0,.5),(330,-40,300,150+abs(math.sin(t*5))*-60))
    for i,(d,n,r) in enumerate(((.7,"DOCUMENTI",-.10),(1.1,"TESTIMONI",.05),(1.5,"FONTI",-.04))):
        p=cl((t-d)/.16)
        if p<=0:continue
        c.save();at(c,[282,798,540][i],[1560,1590,1730][i],lp(2.4,1,p*p),r);c.rectangle(-225,-80,450,160);ink(c,P,11);txt(c,n,0,28,B,92,A if i!=1 else K);c.restore()
    cap(c,["Io scavo tra le carte"],60,120,t,.2,100);bub(c,["Con otto zampe","si fa prima."],540,610,540,930,t,1.75,80)
def b5(c,t):
    rays(c,540,1000,(1,.80,.28),(1,.70,.16),18,t*.1)
    c.save();at(c,540,1080,lp(.3,1,eo(t/.4)),-.03);c.new_path();c.move_to(-430,-430);c.line_to(-120,-430);c.line_to(-60,-350);c.line_to(430,-350);c.line_to(430,470);c.line_to(-430,470);c.close_path();ink(c,(.93,.80,.55),15)
    c.rectangle(-370,-280,740,680);ink(c,P,10);txt(c,"DOSSIER",0,-180,B,110,K)
    for k in range(9):c.rectangle(-310,-130+k*56,620 if k%4!=3 else 380,16);c.set_source_rgb(.72,.72,.69);c.fill()
    c.restore()
    for d,n,y,r,col in((1.0,"SPIEGATO",1090,-.12,(.16,.50,.30)),(1.75,"MISTERO",1370,.10,RED)):
        p=cl((t-d)/.15)
        if p>0:c.save();at(c,540,y,lp(3,1,p*p),r);c.rectangle(-330,-110,660,220);c.set_source_rgb(*P);c.fill_preserve();c.set_source_rgb(*col);c.set_line_width(18);c.stroke();txt(c,n,0,56,B,165,col);c.restore()
    cap(c,["A volte si spiega.","A volte no."],60,120,t,.2,104);sfx(c,"E TU CHE DICI?",540,1760,130,A,t,2.3,-.04)
def rr(c,x,y,w,h,r):
    c.new_path();c.arc(x+w-r,y+r,r,-1.5708,0);c.arc(x+w-r,y+h-r,r,0,1.5708);c.arc(x+r,y+h-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path()
def b6(c,t):
    rays(c,540,1050,(.52,.40,.74),(.46,.34,.68),18,t*.1)
    c.save();at(c,500,1120,lp(.5,1,eo(t/.4)),-.03);rr(c,-340,-640,680,1300,70);ink(c,K,0);rr(c,-310,-605,620,1230,46);ink(c,P,0)
    ell(c,-215,-495,66,66,A,9);c.rectangle(-250,-515,70,44);ink(c,P,6);txt(c,"dossierinsolito",70,-505,N,56,K);c.rectangle(-110,-470,250,16);c.set_source_rgb(.72,.72,.69);c.fill()
    cols=[NT,TEA,RED,Y,VIO,A,GR2,NT,(.48,.30,.20)]
    for i in range(9):
        p=pop((t-.35-i*.06)/.3)
        if p<=.01:continue
        x,y=-200+(i%3)*200,-290+(i//3)*250;c.save();at(c,x,y+10,p);c.rectangle(-92,-115,184,230);ink(c,cols[i],8)
        txt(c,"CASO",0,-50,B,52,P if i!=3 else K);txt(c,str(i+1),0,70,B,130,P if i!=3 else K);c.restore()
    q=eo((t-1.35)/.45)
    if q>0:
        c.save();c.translate(0,lp(-30,20,q));c.scale(lp(.3,1.22,q),lp(.3,1.22,q));c.rotate(.05*q);c.rectangle(-270+14,-330+14,540,680);ink(c,K,0);c.rectangle(-270,-330,540,680);ink(c,P,12)
        txt(c,"CASO 5",0,-215,B,120,A)
        for i,n in enumerate(("IL FATTO","I TESTIMONI","I DOCUMENTI","COSA NON TORNA")):
            g=pop((t-1.6-i*.16)/.25);yy=-120+i*112
            if g>.01:c.save();at(c,0,yy,g);c.rectangle(-225,-44,450,90);ink(c,(Y,(.80,.90,.92),(1,.80,.66),(.86,.80,.94))[i],8);txt(c,n,0,22,B,62,K);c.restore()
        c.restore()
    c.restore();ragno(c,835,1690+8*math.sin(t*4),.8,t,(-.5,-.7),(215,-60,250,-210+20*math.sin(t*9)),1)
    cap(c,["Sul profilo trovi","ogni caso nel dettaglio"],60,100,t,.15,94)
SC=[(a1,0,2.9),(b2,2.9,5.7),(b3,5.7,8.7),(b4,8.7,12.0),(b5,12.0,15.2),(b6,15.2,18.7)]
D=[(0,0),(1,0),(0,1),(-1,0),(0,-1),(1,0),(0,1)]
def frame(c,t):
    c.set_source_rgb(*P);c.paint();m=GUT
    for i,(f,a,b) in enumerate(SC):
        if a<=t<b+.35:
            p=eo((t-a)/.3) if i else 1;c.save();c.translate(D[i][0]*(1-p)*W,D[i][1]*(1-p)*H);c.rectangle(0,0,W,H);c.set_source_rgb(*P);c.fill();panel(c,f,t-a,m,m,W-2*m,H-2*m);c.restore()
    if t>=18.7:
        u=t-18.7;p=eo(u/.35);c.save();c.translate(0,(1-p)*H);c.rectangle(0,0,W,H);c.clip();rays(c,540,760,A,(1,.54,.24),18,t*.15)
        tap=u>1.75;g=cl((u-1.1)/.5);k=io(g)*(1 if u<2.0 else 1-.45*io((u-2.0)/.4))
        ragno(c,540,790+(0 if not tap else -34*abs(math.sin((u-1.75)*7))*max(0,1-(u-1.75)/1.6)),1.5,t,(0,.8) if not tap else (0,-.1),(lp(250,300,k),lp(-60,120,k),lp(320,215,k),lp(-190,350,k)),tap)
        for s,y,z,d,f,col,o in(("NUOVI CASI",265,160,.25,B,P,22),("OGNI SETTIMANA",410,130,.45,B,P,22),("@dossierinsolito",1595,74,.7,N,K,0)):
            q=pop((u-d)/.35)
            if q>.01:c.save();at(c,540,y,q);txt(c,s,0,0,f,z,col,o);c.restore()
        q=pop((u-.5)/.35)
        if q>.01:
            s=1-.08*math.exp(-((u-1.75)/.09)**2)+(.02*math.sin(u*8) if tap else 0)
            c.save();at(c,540,1370,q*s);w,h,r=370,105,50
            for dx,col in((14,K),(0,(Y if not tap else P))):
                c.new_path();c.arc(w-r+dx,-h+r+dx,r,-1.5708,0);c.arc(w-r+dx,h-r+dx,r,0,1.5708);c.arc(-w+r+dx,h-r+dx,r,1.5708,3.1416);c.arc(-w+r+dx,-h+r+dx,r,3.1416,4.7124);c.close_path();ink(c,col,15)
            txt(c,"SEGUICI!" if not tap else "CI SEI!",0,52,B,156,K);c.restore()
            if tap:
                v=u-1.75
                for i in range(14):
                    a=i*.4488;rr=eo(v/.6)*lp(330,520,(i%3)/2);ss=max(0,1-v/1.1)
                    if ss>.02:c.save();c.translate(540+rr*1.15*math.cos(a),1370+rr*.6*math.sin(a));stella(c,0,0,52*ss);c.restore()
        txt(c,"Disegni e dialoghi di fantasia.",540,1800,N,36,K);c.restore()
def surf(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);frame(C.Context(s),t);return s
if sys.argv[1]=='test':
    for t in map(float,sys.argv[2:]):surf(t).write_to_png(f't_{t}.png')
else:
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','tmp_v.mp4'],stdin=subprocess.PIPE)
    for i in range(int(T*FPS)):p.stdin.write(bytes(surf(i/FPS).get_data()))
    p.stdin.close();assert p.wait()==0;os.rename('tmp_v.mp4','v.mp4')
