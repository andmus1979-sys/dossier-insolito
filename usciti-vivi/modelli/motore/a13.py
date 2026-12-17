from lib import *
K0,K1,K2,K3=hx("0B1430"),hx("16264D"),hx("27406F"),hx("3F6391"); TE=hx("2F8E98"); SK=(hx("D9A07A"),hx("C98F68"),hx("E0AC86")); GR=hx("C9CBD0"); GD=hx("7F8798"); GO=hx("E0A63E")
def space(c,t,a=K0,b=K1): sky(c,a,b); stars(c,t,190,H)
def shade(c,x,y,r,col,a):
    g=C.RadialGradient(x-r*.45,y-r*.3,0,x-r*.45,y-r*.3,r*1.7); g.add_color_stop_rgba(.70,*col,0); g.add_color_stop_rgba(.71,*col,a); g.add_color_stop_rgba(1,*col,a); c.rectangle(x-r,y-r,2*r,2*r); c.set_source(g); c.fill()
def earth(c,x,y,r,t=0):
    glow(c,x,y,r*1.35,hx("7CC4E0"),.45); c.arc(x,y,r,0,7); c.set_source_rgb(*hx("2F7EA8")); c.fill(); c.save(); c.arc(x,y,r,0,7); c.clip(); R=random.Random(6)
    for i in range(7):
        X,Y=x+R.uniform(-.8,.8)*r+t*r*.01,y+R.uniform(-.8,.8)*r
        for j in range(5): c.arc(X+R.uniform(-.2,.2)*r,Y+R.uniform(-.14,.14)*r,r*R.uniform(.08,.2),0,7); c.set_source_rgb(*hx("5FA46A")); c.fill()
    for i in range(6): c.save(); c.translate(x+R.uniform(-.7,.7)*r,y+R.uniform(-.8,.8)*r); c.scale(r*.4,r*.05); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(*CREAM,.85); c.fill()
    shade(c,x,y,r,K0,.42); c.restore()
def moon(c,x,y,r):
    glow(c,x,y,r*1.2,hx("E8E0D0"),.3); c.arc(x,y,r,0,7); c.set_source_rgb(*hx("D9D2C4")); c.fill(); c.save(); c.arc(x,y,r,0,7); c.clip(); R=random.Random(11)
    for i in range(22):
        X,Y,q=x+R.uniform(-.9,.9)*r,y+R.uniform(-.9,.9)*r,r*R.uniform(.04,.15); c.arc(X,Y,q,0,7); c.set_source_rgb(*hx("B9B0A2")); c.fill(); c.arc(X+q*.14,Y+q*.14,q*.82,0,7); c.set_source_rgb(*hx("C9C1B2")); c.fill()
    shade(c,x,y,r,K1,.45); c.restore()
def craft(c,x,y,s,rot,broken=0,lm=True):
    """punta a destra"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    poly(c,[(-210,-22),(-270,-52),(-270,52),(-210,22)],GD); c.rectangle(-210,-70,210,140); c.set_source_rgb(*GR); c.fill(); c.rectangle(-210,24,210,46); c.set_source_rgb(*hx("A4A8B4")); c.fill()
    for X in(-150,-70): c.rectangle(X,-70,5,140); c.set_source_rgb(*GD); c.fill()
    if broken: poly(c,[(-140,-62),(-84,-54),(-76,-4),(-98,20),(-146,8),(-134,-26)],hx("22263A")); poly(c,[(-126,-44),(-100,-40),(-104,-6),(-126,-8)],ORG)
    poly(c,[(0,-70),(78,-24),(78,24),(0,70)],hx("F2EDE2")); poly(c,[(0,24),(78,8),(78,24),(0,70)],hx("CFC9BE")); c.rectangle(24,-26,20,16); c.set_source_rgb(*K1); c.fill()
    if lm:
        c.rectangle(78,-18,16,36); c.set_source_rgb(*GD); c.fill(); poly(c,[(94,-36),(120,-62),(178,-62),(196,-30),(196,30),(178,62),(120,62),(94,36)],hx("DAD6CE")); poly(c,[(130,-30),(152,-30),(141,-4)],K1)
        poly(c,[(196,-66),(268,-66),(268,66),(196,66)],GO); poly(c,[(196,20),(268,20),(268,66),(196,66)],hx("B8822E")); poly(c,[(268,-20),(296,-34),(296,34),(268,20)],GD); c.set_line_width(7); c.set_source_rgb(*GO)
        for q in(-1,1): c.move_to(210,66*q); c.line_to(318,118*q); c.stroke(); c.move_to(318,98*q); c.line_to(318,138*q); c.stroke()
    c.restore()
def pilot(c,x,y,s,i,rot=0,arms=(.5,-.4),blanket=False):
    c.save(); c.translate(x,y); c.rotate(rot); stand(c,0,s*.45,s,hx("F0EADC"),hx("D9D2C4"),SK[i],None,arms=arms,fl=-1 if i==2 else 1); z=s/200
    hy=s*.45-173*z; c.save(); c.translate((2 if i!=2 else -2)*z,hy); c.scale(z,z); c.arc(0,-2,16,math.pi*1.02,-.05); c.curve_to(8,-10,-8,-10,-16,-2); c.close_path(); c.set_source_rgb(*(hx("4A3024"),hx("8A5A34"),hx("2E2426"))[i]); c.fill(); c.restore()
    c.rectangle(-10*z,s*.45-128*z,20*z,5*z); c.set_source_rgb(*RED if i==0 else TE if i==1 else GO); c.fill(); c.restore()
def cabin(c,col=hx("2E4468"),cold=0):
    c.set_source_rgb(*K1); c.paint(); c.save(); c.rectangle(-20,830,W+40,960); c.set_source_rgb(*mix(col,hx("3C6E92"),cold)); c.fill(); R=random.Random(4)
    for i in range(6): c.rectangle(i*190-20,830,8,960); c.set_source_rgba(*K0,.35); c.fill()
    for X,Y in((40,900),(820,900),(60,1560),(800,1540)):
        c.rectangle(X,Y,220,150); c.set_source_rgb(*hx("1B2B4A")); c.fill()
        for j in range(15): c.arc(X+26+(j%5)*42,Y+32+(j//5)*42,9,0,7); c.set_source_rgb(*R.choice([GD,GD,GO,RED,TE])); c.fill()
    c.restore(); c.rectangle(-20,1780,W+40,200); c.set_source_rgb(*K0); c.fill()
def window(c,x,y,r,t,what="earth"):
    c.arc(x,y,r+22,0,7); c.set_source_rgb(*GD); c.fill(); c.save(); c.arc(x,y,r,0,7); c.clip(); c.set_source_rgb(*K0); c.paint(); c.translate(x-W/2,y-900); stars(c,t,120,1800); c.restore(); c.save(); c.arc(x,y,r,0,7); c.clip(); (earth if what=="earth" else moon)(c,x+10,y+8,r*.42); c.restore()
def s1(c,t): space(c,t); moon(c,900,1660,330); earth(c,170,1010,80,t); craft(c,600,1290,1.0,-.35+.03*math.sin(t*1.4),1); text(c,"Storia vera, aprile 1970",90,272,42,CREAM,1,False); [glow(c,495-60*i-30*(t%1),1260+10*i-26*i,34+16*i,CREAM,.22-.03*i) for i in range(6)]
def s2(c,t):
    sky(c,hx("3A8FA0"),hx("F9DFA6")); sun(c,850,900,80,hx("FFF3CF")); ridge(c,1590,4,8,200,hx("3F7A6A")); y=1450-30*max(0,t-.35)**2; R=random.Random(3)
    c.rectangle(650,960,64,640); c.set_source_rgb(*RED); c.fill(); c.set_source_rgb(*hx("F9DFA6")); [ (c.rectangle(664,985+i*62,36,40),c.fill()) for i in range(9)]
    if t>.3:
        u=t-.3; c.move_to(508,y+120); c.curve_to(500,y+230,530,y+300,540,y+390+20*math.sin(t*40)); c.curve_to(552,y+300,580,y+230,572,y+120); c.close_path(); c.set_source_rgb(*GOLD); c.fill()
        for i in range(34): a=R.uniform(0,1); c.arc(540+(R.uniform(-1,1))*(140+230*min(1.4,u)),1610-R.uniform(0,90)*min(1.5,u),(34+60*a)*min(1.2,.3+u),0,7); c.set_source_rgb(*mix(CREAM,hx("F2C79A"),a)); c.fill()
    c.save(); c.translate(540,y); c.rectangle(-46,-330,92,460); c.set_source_rgb(*hx("F7F0E0")); c.fill(); c.rectangle(18,-330,28,460); c.set_source_rgb(*hx("D8D0C0")); c.fill(); c.set_source_rgb(*INK); [(c.rectangle(-46,yy,92,18),c.fill()) for yy in(-210,-60,80)]; poly(c,[(-46,-330),(-26,-400),(26,-400),(46,-330)],hx("D8D0C0")); poly(c,[(-26,-400),(0,-460),(26,-400)],hx("F7F0E0")); c.rectangle(-4,-520,8,64); c.set_source_rgb(*RED); c.fill(); poly(c,[(-46,60),(-84,130),(-46,130)],RED); poly(c,[(46,60),(84,130),(46,130)],RED); c.restore(); ridge(c,1690,9,10,190,hx("2A5A52"))
def s3(c,t):
    space(c,t); earth(c,900,1700,120,t); k=io((t-.6)/.12); q=max(0,t-.6); sh=12*k*math.exp(-q*1.6); c.save(); c.translate(sh*math.sin(t*63),sh*math.cos(t*51)); craft(c,560,1250,1.45,-.12-.10*io(q/2),k>.5)
    if k>0:
        f=math.exp(-q*1.3); glow(c,400,1230,420,hx("FFE9B0"),.95*f); R=random.Random(8)
        for i in range(34): a=R.uniform(-2.9,-.5); d=(90+R.uniform(80,520)*(1-math.exp(-q*1.5))); x,y=400+math.cos(a)*d,1210+math.sin(a)*d*.75; r=R.uniform(6,22); c.save(); c.translate(x,y); c.rotate(q*3+i); poly(c,[(-r,-r*.5),(r*.6,-r),(r,r*.6),(-r*.5,r)],(GR,ORG,GOLD)[i%3]); c.restore()
        for i in range(9): glow(c,380-i*14,1180-60*i*min(1,q),50+20*i,CREAM,.30*min(1,q*2))
    c.restore()
def s4(c,t):
    space(c,t); earth(c,540,1700,520,t); craft(c,800,1040,.42,-.4,1); c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(6): u=((t*.8+i/6)%1); r=60+420*u; c.arc(770,1070,r,1.75,2.55); c.set_line_width(9); c.set_source_rgba(*GOLD,.9*(1-u)); c.stroke()
def s5(c,t):
    cabin(c); c.arc(540,1300,330,0,7); c.set_source_rgb(*GD); c.fill(); c.arc(540,1300,290,0,7); c.set_source_rgb(*hx("C98F3A")); c.fill(); glow(c,540,1300,290,GOLD,.6); u=io(t/2.2); c.save(); c.arc(540,1300,290,0,7); c.clip(); pilot(c,540,1330-60*u,330-70*u,0,.25); c.restore()
    pilot(c,240+40*u,1480-60*u,420,1,.5,(2.2,-.3)); pilot(c,850-40*u,1450-50*u,420,2,-.5,(2.2,-.3))
def s6(c,t):
    cabin(c); window(c,540,1010,110,t); 
    for i,x in enumerate((230,540,850)): pilot(c,x,1440+14*math.sin(t*1.7+i*2),480,i,.07*math.sin(t*1.2+i),(.5,-.5))
def s7(c,t):
    cabin(c,hx("27456E"),.8); window(c,540,1010,110,t)
    for i,x in enumerate((230,540,850)):
        sh=2.5*math.sin(t*38+i*2); pilot(c,x+sh,1450,460,i,.05*(i-1),(.06,-.06)); 
        u=(t*.6+i*.33)%1; glow(c,x+(40 if i!=2 else -40)+50*u*(1 if i!=2 else -1),1270-30*u,24+50*u,CREAM,.5*(1-u))
    R=random.Random(2)
    for i in range(60): c.arc(R.uniform(0,W),R.uniform(850,1780)+6*math.sin(t+i),R.uniform(2,5),0,7); c.set_source_rgba(1,1,1,.5); c.fill()
    c.set_source_rgba(*hx("CFE8F0"),.85)
    for x in range(0,W,60): c.move_to(x,830); c.line_to(x+60,830); c.line_to(x+30,830+R.uniform(20,90)); c.close_path(); c.fill()
def s8(c,t):
    cabin(c); c.rectangle(560,1010,430,560); c.set_source_rgb(*GR); c.fill(); c.arc(775,1290,150,0,7); c.set_source_rgb(*GD); c.fill(); c.arc(775,1290,122,0,7); c.set_source_rgb(*K0); c.fill()
    u=io((t-1.1)/1.0); x=250+250*u; c.save(); c.translate(x,1290)
    if u>.02: c.set_line_width(44); c.set_source_rgb(*hx("EBDCB8")); c.move_to(130,0); c.curve_to(180,-60*(1-u),200,60*(1-u),525-250*u,0); c.stroke()
    c.rectangle(-150,-150,300,300); c.set_source_rgb(*hx("F0EADC")); c.fill(); c.rectangle(-118,-118,236,236); c.set_source_rgb(*hx("6A7284")); c.fill(); c.set_source_rgb(*hx("8A92A4")); [(c.arc(-90+45*i,-90+45*j,11,0,7),c.fill()) for i in range(5) for j in range(5)]
    k=io((t-1.3)/.5); c.set_source_rgb(*hx("B9BCC4"))
    if k>0: c.save(); c.rotate(-.62); c.rectangle(-215,-26,430*k,52); c.fill(); c.restore(); c.save(); c.rotate(.62); c.rectangle(-215,-26,430*k,52); c.fill(); c.restore()
    c.restore()
def s9(c,t):
    space(c,t); moon(c,560,1290,250); earth(c,170,1690,70,t); c.set_dash([26,20]); c.set_line_width(7); c.set_source_rgba(*GOLD,.85); c.move_to(250,1650); c.curve_to(560,1650,960,1560,960,1290); c.curve_to(960,930,560,900,330,1100); c.curve_to(170,1250,130,1450,160,1590); c.stroke(); c.set_dash([]); u=io(t/3.4); P=((960,1290),(960,930),(560,900),(330,1100)); b=[(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3]; x,y=[sum(b[i]*P[i][k] for i in range(4)) for k in(0,1)]; d=[-3*(1-u)**2,3*(1-u)**2-6*u*(1-u),6*u*(1-u)-3*u*u,3*u*u]; dx,dy=[sum(d[i]*P[i][k] for i in range(4)) for k in(0,1)]; craft(c,x,y,.42,math.atan2(dy,dx),1)
def chute(c,x,y,s,r):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); n=7
    for i in range(n):
        a0,a1=math.pi+i*math.pi/n,math.pi+(i+1)*math.pi/n; c.move_to(0,-150*.0); c.arc(0,0,150,a0,a1); c.close_path(); c.set_source_rgb(*(ORG if i%2 else CREAM)); c.fill()
    c.restore()
def s10(c,t):
    sky(c,hx("F08A4E"),hx("FCE0A0")); sun(c,540,1440,190,hx("FFF0C4")); y=1130+90*t; sw=.05*math.sin(t*1.5); c.save(); c.translate(540,y); c.rotate(sw); c.set_line_width(4); c.set_source_rgb(*INK)
    for X,Y in((-190,-250),(190,-250),(0,-330)):
        for q in(-130,0,130): c.move_to(0,40); c.line_to(X+q,Y+5); c.stroke()
    chute(c,-190,-250,1,-.25); chute(c,190,-250,1,.25); chute(c,0,-330,1,0); poly(c,[(-34,30),(34,30),(92,140),(-92,140)],hx("F7F0E0")); poly(c,[(10,30),(34,30),(92,140),(30,140)],hx("CFC6B4")); c.rectangle(-16,66,30,24); c.set_source_rgb(*K1); c.fill(); c.restore()
    sea(c,1560,t,1,20,150,1.4,TE,hx("4FB0B4"),.5); sea(c,1720,t,3,24,190,1.2,hx("1F6478"),None,.4)
def s11(c,t):
    space(c,t,K1,hx("3F5A88")); earth(c,540,1800,620,t); moon(c,850,1010,85)
    for i,x in enumerate((330,540,750)): pilot(c,x,1260+12*math.sin(t*1.5+i),330,i,.06*(i-1),(2.5,-.4) if i==0 else (.3,-.3))
    brand(c,t,GOLD)
TL=[(s1,1,0,[[("A 330.000 km",410,108,CREAM)],[("dalla Terra,",525,108,CREAM),("un’esplosione.",640,108,ROSE)]],None,.3),
(s2,1,0,[[("11 aprile 1970.",400,96,INK)],[("Partono per la Luna.",510,90,hx("8E2A20"))]],None,.4),
(s3,1,0,[[("Due giorni dopo",400,98,CREAM)],[("esplode un serbatoio.",510,86,ROSE)]],None,.7),
(s4,1,0,[[("“Houston, abbiamo",400,94,GOLD),("avuto un problema.”",510,94,GOLD)]],None,.5),
(s5,1,0,[[("Si rifugiano",400,104,CREAM),("nel modulo lunare.",510,92,GOLD)]],None,.4),
(s6,1,0,[[("È fatto per due.",400,104,CREAM)],[("Loro sono tre.",515,104,GOLD)]],None,.2),
(s7,1,0,[[("Tre gradi.",400,108,CREAM)],[("Un bicchiere d’acqua",510,84,GOLD),("al giorno.",605,84,GOLD)]],None,0),
(s8,1,0,[[("Filtro quadrato, foro tondo.",400,66,CREAM)],[("Lo adattano con il nastro.",490,70,GOLD)]],None,.5),
(s9,1,0,[[("Girano dietro la Luna",400,84,CREAM),("per tornare a casa.",500,84,GOLD)]],None,.3),
(s10,1,0,[[("17 aprile.",400,110,CREAM)],[("Tutti e tre vivi.",520,104,INK)]],None,.8),
(s11,1,0,[[("Tu saliresti",410,104,CREAM),("su un razzo?",520,104,GOLD)]],4.5,0)]
def WIPE(c,y): c.line_to(-5,y+80); c.curve_to(W*.3,y-110,W*.7,y-110,W+10,y+80)
AU=dict(amb='hum',boom=(2,.6),rumble=1,hits=[(3,.5,'beep'),(5,.2,'beep'),(8,.4,'beep')],maj=(8,9,10),still=(6,))
