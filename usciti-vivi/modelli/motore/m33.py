from lib import *
TX=300; E1,E2,E3,E4,E5=hx("D98A4A"),hx("B5623A"),hx("8A4434"),hx("5E2C2E"),hx("3A1B26")
def strata(c,y0,t=0,k=1):
    ridge(c,y0,3,14,160,E1); ridge(c,y0+170*k,7,22,190,E2); ridge(c,y0+400*k,9,26,170,E3); ridge(c,y0+650*k,12,24,210,E4); ridge(c,y0+880*k,15,20,180,E5)
    R=random.Random(5)
    for i in range(46):
        x,y,r=R.uniform(0,W),R.uniform(y0+60,H),R.uniform(6,20); c.save(); c.translate(x,y); c.rotate(R.uniform(0,3)); c.scale(1.6,1); c.arc(0,0,r,0,7); c.restore(); c.set_source_rgba(*(CREAM if i%3==0 else INK),.10); c.fill()
def tower(c,x,y,s,t,light=True):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(-34,0); c.line_to(-9,-190); c.line_to(9,-190); c.line_to(34,0); c.stroke(); c.set_line_width(4)
    for i in range(5): a=34-i*5; b=34-(i+1)*5; c.move_to(-a,-i*38); c.line_to(b,-(i+1)*38); c.move_to(a,-i*38); c.line_to(-b,-(i+1)*38); c.stroke()
    c.rectangle(34,-44,70,44); c.set_source_rgb(*RED); c.fill(); c.restore()
    if light: glow(c,x,y-195*s,40*s,(1,.4,.3),.6+.3*math.sin(t*6))
def miner(c,x,y,s,i=0,sit=False,arm=None,dark=True):
    sk=hx("8A5A40"); J=(hx("E27A36"),hx("2F6E8A"),hx("C8452F"))[i%3]; hc=(hx("F5C84B"),hx("F5EBD6"),hx("E8603A"))[(i*2)%3]
    stand(c,x,y,s,J,hx("22303C"),sk,"helmet",arms=arm or (.12,-.12),hatc=hc,fl=-1 if i%2 else 1)
def lampcone(c,x,y,a,l,al=.22):
    c.move_to(x,y); c.line_to(x+math.cos(a-.22)*l,y+math.sin(a-.22)*l); c.line_to(x+math.cos(a+.22)*l,y+math.sin(a+.22)*l); c.close_path(); g=C.RadialGradient(x,y,0,x,y,l); g.add_color_stop_rgba(0,*GOLD,al*2); g.add_color_stop_rgba(1,*GOLD,0); c.set_source(g); c.fill()
def cave(c,yt=1010,yb=1600,wall=E4,back=E3):
    c.set_source_rgb(*E5); c.paint(); c.move_to(-10,yb+20); c.line_to(-10,yt+120); c.curve_to(160,yt-40,300,yt+10,460,yt-20); c.curve_to(640,yt-60,820,yt-10,W+10,yt+90); c.line_to(W+10,yb+20); c.close_path(); c.set_source_rgb(*back); c.fill()
    R=random.Random(8)
    for i in range(16): x,y=R.uniform(0,W),R.uniform(yt+100,yb-90); c.save(); c.translate(x,y); c.scale(2,1); c.arc(0,0,R.uniform(10,34),0,7); c.restore(); c.set_source_rgba(*E5,.35); c.fill()
    ridge(c,yb,4,9,120,E4); ridge(c,yb+150,6,12,160,E5)
def s1(c,t):
    sky(c,hx("3A8FA0"),hx("F6D9A0")); sun(c,850,760,80,hx("FFF3CF")); z=40*t; c.save(); c.translate(0,-z*.35)
    ridge(c,905,5,24,200,hx("C98A5A")); strata(c,960); tower(c,TX,962,.62,t)
    c.move_to(TX,962); c.line_to(TX,1180+t*40); c.set_line_width(6); c.set_source_rgb(*CREAM); c.stroke()
    c.move_to(1090,985); c.curve_to(900,1090,1040,1180,880,1260); c.curve_to(760,1320,860,1400,760,1470); c.set_line_width(34); c.set_source_rgb(*hx("1E0F18")); c.stroke()
    c.save(); c.translate(560,1510); c.scale(290,105); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx("1E0F18")); c.fill(); glow(c,560,1520,260,GOLD,.42)
    for i in range(7): miner(c,395+i*55,1582,92,i)
    c.rectangle(0,H-10,W,200); c.set_source_rgb(*E5); c.fill(); c.restore(); text(c,"Storia vera, Cile 2010",90,272,42,CREAM,1,False)
def s2(c,t):
    k=io((t-.55)/.15); sh=9*k*math.exp(-max(0,t-.6)*1.1); dx,dy=sh*math.sin(t*61),sh*math.cos(t*53)
    sky(c,hx("E59A52"),hx("FBE0A8")); c.save(); c.translate(dx,dy); ridge(c,1010,2,60,230,hx("D08A55")); ridge(c,1130,6,40,200,E2)
    c.move_to(160,1520); c.curve_to(260,1010,820,980,960,1520); c.close_path(); c.set_source_rgb(*E3); c.fill(); c.move_to(360,1520); c.line_to(360,1330); c.arc(540,1330,180,math.pi,0); c.line_to(720,1520); c.close_path(); c.set_source_rgb(*hx("1E0F18")); c.fill()
    c.set_source_rgb(*hx("6A3A2A")); c.set_line_width(26); c.move_to(360,1520); c.line_to(360,1330); c.arc(540,1330,180,math.pi,0); c.line_to(720,1520); c.stroke(); ridge(c,1510,4,10,160,E1); ridge(c,1680,8,14,200,E2)
    R=random.Random(4)
    for i in range(30):
        u=max(0,t-.6-R.uniform(0,.8)); x=R.uniform(350,735); y0=R.uniform(1120,1280); g=R.uniform(1470,1540); y=min(g,y0+900*u*u); r=R.uniform(12,48)
        if u>0: c.save(); c.translate(x,y); c.rotate(R.uniform(0,3)+(u*3 if y<g else 0)); poly(c,[(-r,-r*.6),(r*.3,-r),(r,-r*.1),(r*.6,r*.8),(-r*.7,r*.7)],(E3,E4,hx("A5553A"))[i%3]); c.restore()
    for i in range(14): u=max(0,t-.7); a=R.uniform(0,1); glow(c,R.uniform(200,880),1500-110*u*a,(150+170*u)*R.uniform(.6,1),hx('EBC795'),.42*k*math.exp(-u*.6))
    c.restore()
def s3(c,t):
    cave(c); glow(c,540,1400,520,GOLD,.34+.02*math.sin(t*7))
    for i in range(8): x=130+i*118; miner(c,x,1590+(i%3)*14,265+(i%2)*14,i); 
    for i in(1,4,6): x=130+i*118; lampcone(c,x+(16 if i%2==0 else -16),1590-265+18,(-.5+.1*math.sin(t*1.5+i)) if i%2==0 else (math.pi+.5+.1*math.sin(t+i)),430)
    ridge(c,1640,4,9,120,E5)
def s4(c,t):
    cave(c); glow(c,540,1380,560,GOLD,.42); c.rectangle(130,1530,820,34); c.set_source_rgb(*hx("7A4A34")); c.fill(); c.rectangle(170,1564,30,130); c.rectangle(880,1564,30,130); c.set_source_rgb(*hx("5A3428")); c.fill()
    n=7; gone=int(min(n-1,max(0,(t-.9)*3.2)))
    for i in range(n):
        x=215+i*96; a=1 if i<n-gone else .16
        for yy,h,co in((1440,90,hx("D9D2C4")),(1464,44,RED)): c.rectangle(x-38,yy,76,h); c.set_source_rgba(*co,a); c.fill()
        for yy in(1440,1530): c.save(); c.translate(x,yy); c.scale(38,9); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(*(hx("F5EEDF") if yy==1440 else hx("B8B0A0")),a); c.fill()
def s5(c,t):
    sky(c,hx("0D1830"),hx("B5623A")); stars(c,t,110,1000); ridge(c,1170,2,40,230,hx("5E2C2E")); ridge(c,1270,6,22,200,hx("4A2228"))
    for i,(x,s) in enumerate(((240,1.25),(600,1.6),(900,1.1))): tower(c,x,1330,s,t+i); glow(c,x,1330-60*s,190*s,GOLD,.28)
    strata(c,1330,0,.8)
    for i,x in enumerate((240,600,900)): L=min(520,90+(70+i*22)*t*1.5); c.move_to(x,1330); c.line_to(x+(i-1)*-18*L/520,1330+L); c.set_line_width(9); c.set_source_rgb(*CREAM); c.stroke()
def s6(c,t):
    cave(c); k=io((t-.35)/.25); y=1010+230*k
    if k>0: glow(c,540,1130,620,GOLD,.5*k)
    c.rectangle(526,900,28,y-900); c.set_source_rgb(*hx("C9C2B4")); c.fill(); c.save(); c.translate(540,y)
    for i in range(7): a=t*14+i*.9; c.rectangle(-24+6*math.sin(a),-64+i*11,48,6); c.set_source_rgb(*hx("8C8578")); c.fill()
    poly(c,[(-30,10),(30,10),(0,64)],hx("E8E0D0")); c.restore(); R=random.Random(2)
    for i in range(22): u=max(0,t-.4-R.uniform(0,.3)); x=540+R.uniform(-150,150)*(.5+u); yy=1060+600*u*u; c.arc(x,min(1580,yy),R.uniform(5,16),0,7); c.set_source_rgba(*E1,1 if u>0 else 0); c.fill()
    for i in range(6): x=(110,235,360,720,845,970)[i]; miner(c,x,1600,290,i,arm=(2.7+.2*math.sin(t*9+i),-2.6-.2*math.sin(t*8+i)) if k>.5 else None)
    days(c,17,t,GOLD,CREAM,1,69)
def s7(c,t):
    sky(c,hx("F2B866"),hx("FBE7B4")); ridge(c,1500,4,20,200,E1); ridge(c,1640,8,20,200,E2); c.save(); c.translate(540,1140); c.rotate(-.04+.02*math.sin(t*1.5)); c.rectangle(-338,-232,690,480); c.set_source_rgba(*INK,.16); c.fill(); c.rectangle(-350,-245,690,480); c.set_source_rgb(*hx("FFF9EA")); c.fill()
    for i in range(6): c.rectangle(-350,-170+i*72,690,3); c.set_source_rgba(*hx("2F7E98"),.22); c.fill()
    L=("Estamos bien","en el refugio,","los 33"); k=min(1,t/1.5)*sum(map(len,L))
    for i,s in enumerate(L):
        n=int(max(0,min(len(s),k-sum(map(len,L[:i]))))); text(c,s[:n],-300,-110+i*144,96,hx("C22A22"))
    c.restore()
def capsule(c,x,y,s,win=True):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-45,-190); c.curve_to(-40,-262,40,-262,45,-190); c.line_to(45,170); c.line_to(30,210); c.line_to(-30,210); c.line_to(-45,170); c.close_path(); c.set_source_rgb(*hx("F5EBD6")); c.fill()
    c.rectangle(-45,-190,90,40); c.set_source_rgb(*hx("2F6E8A")); c.fill(); c.rectangle(-45,120,90,40); c.set_source_rgb(*RED); c.fill(); c.rectangle(-30,-140,60,250); c.set_source_rgb(*hx("22303C")); c.fill(); c.restore()
    if win:
        c.save(); c.rectangle(x-30*s,y-140*s,60*s,250*s); c.clip(); miner(c,x,y+185*s,300*s,0); c.restore()
    c.set_source_rgb(*hx("D9B98A")); c.set_line_width(4*s)
    for yy in(-100,-50,0,50): c.move_to(x-30*s,y+yy*s); c.line_to(x+30*s,y+yy*s); c.stroke()
def s8(c,t):
    c.set_source_rgb(*E4); c.paint(); z=t*170; R=random.Random(5)
    for i in range(60): x,y=R.uniform(0,W),(R.uniform(0,2100)+z)%2100-100; c.save(); c.translate(x,y); c.rotate(R.uniform(0,3)); c.scale(1.7,1); c.arc(0,0,R.uniform(10,40),0,7); c.restore(); c.set_source_rgb(*(E3 if i%2 else E5)); c.fill()
    c.rectangle(0,0,W,900); g=C.LinearGradient(0,0,0,900); g.add_color_stop_rgba(0,*E5,.95); g.add_color_stop_rgba(.75,*E5,.85); g.add_color_stop_rgba(1,*E5,0); c.set_source(g); c.fill()
    c.rectangle(425,880,230,H); c.set_source_rgb(*hx("1E0F18")); c.fill(); c.move_to(540,880); c.line_to(540,1050); c.set_line_width(7); c.set_source_rgb(*hx("C9C2B4")); c.stroke(); glow(c,540,1290,330,GOLD,.35); capsule(c,540+3*math.sin(t*9),1300,1.35)
    days(c,69,t,GOLD,CREAM,40,69)
def s9(c,t):
    sky(c,hx("0D1830"),hx("3F5A78")); stars(c,t,120,1000); ridge(c,1240,2,30,230,hx("2A2438")); glow(c,560,1300,560,GOLD,.5); ridge(c,1500,4,8,180,hx("5E3A34"))
    c.set_source_rgb(*hx("F2C14B")); c.set_line_width(20); c.move_to(390,1505); c.line_to(500,960); c.line_to(620,960); c.line_to(730,1505); c.stroke(); c.save(); c.translate(560,965); c.rotate(t*2.4); c.arc(0,0,64,0,7); c.set_line_width(15); c.set_source_rgb(*RED); c.stroke(); c.set_line_width(7)
    for i in range(3): c.move_to(-60*math.cos(i*1.05),-60*math.sin(i*1.05)); c.line_to(60*math.cos(i*1.05),60*math.sin(i*1.05)); c.stroke()
    c.restore(); u=io(t/1.5); c.save(); c.rectangle(0,0,W,1505); c.clip(); c.move_to(560,1020); c.line_to(560,1560-330*u); c.set_line_width(6); c.set_source_rgb(*CREAM); c.stroke(); capsule(c,560,1660-340*u,.86); c.restore(); ridge(c,1508,4,6,180,hx("7A4A3A")); ridge(c,1660,9,12,200,hx("4A2A2E"))
    for i,x in enumerate((90,190,290,830,930,1020)): stand(c,x,1600+(i%2)*26,260,(hx("2F6E8A"),hx("C8452F"),hx("3C8A5F"))[i%3],hx("1A2230"),hx("8A5A40"),None,arms=(2.5+.25*math.sin(t*8+i),-2.5-.25*math.sin(t*7+i)))
def s10(c,t):
    sky(c,hx("E8613A"),hx("FBD68C")); sun(c,540,1150,230,hx("FFE9B0")); ridge(c,1230,2,24,230,E2); ridge(c,1330,6,16,200,E3); n=0
    for r,(y,s,m) in enumerate(((1400,170,12),(1500,205,11),(1625,250,10))):
        for i in range(m):
            x=W/2+(i-(m-1)/2)*(s*.48); 
            if n/33<io(t/1.3)+.02: miner(c,x,y+6*abs(math.sin(t*5+n)),s,n,arm=(2.6,-2.6) if n%4==0 else None)
            n+=1
    ridge(c,1640,4,8,160,E4); ridge(c,1780,7,10,200,E5)
def s11(c,t):
    sky(c,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1010,110,hx("FFF3CF")); ridge(c,1120,5,30,220,hx("D9A06A")); ridge(c,1230,8,22,200,E1); miner(c,430,1420,290,0); miner(c,600,1430,300,1); miner(c,760,1422,285,2); ridge(c,1415,4,8,180,E2); ridge(c,1600,9,14,190,E3); ridge(c,1770,12,12,200,E4); brand(c,t)
RD=hx("8E2A20")
TL=[(s1,1,0,[[("33 uomini",410,118,CREAM)],[("a 700 metri",530,104,CREAM),("sotto terra.",640,104,CREAM)]],None,.2),
(s2,1,0,[[("5 agosto 2010.",400,92,INK)],[("La miniera crolla.",510,94,RD)]],None,.5),
(s3,1,0,[[("Nel rifugio c’è cibo",410,86,CREAM)],[("per due o tre giorni.",515,86,GOLD)]],None,0),
(s4,1,0,[[("Lo dividono.",410,100,CREAM)],[("Dura due settimane.",520,90,GOLD)]],None,.4),
(s5,1,0,[[("Sopra, si scava.",410,98,CREAM)],[("Nessuna risposta.",520,94,ROSE)]],None,.4),
(s6,1,0,[[("Una sonda",410,108,CREAM),("arriva a loro.",520,100,GOLD)]],None,.6),
(s7,1,0,[[("Il biglietto:",390,84,INK)],[("“Stiamo bene, nel rifugio,",500,72,RD),("tutti e 33”.",590,72,RD)]],None,0),
(s8,1,0,[[("Una capsula",410,104,CREAM),("larga 54 centimetri.",515,86,GOLD)]],None,.4),
(s9,1,0,[[("Salgono",400,108,CREAM),("uno alla volta.",510,100,GOLD)]],None,.6),
(s10,1,0,[[("Tutti e 33.",400,120,CREAM)],[("Vivi.",530,130,INK)]],None,1.0),
(s11,1,0,[[("Tu avresti",410,96,INK),("mantenuto la calma?",515,86,RD)]],4.5,0)]
def WIPE(c,y):
    R=random.Random(3); x=0
    while x<W+30: c.line_to(x,y+R.uniform(-70,60)); x+=R.uniform(50,110)

AU=dict(amb='cave',boom=(1,.6),hits=[(5,.75,'tap')],maj=(5,8,9,10),still=(4,))
