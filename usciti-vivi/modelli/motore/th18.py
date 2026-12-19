from s16 import *
import ok13 as O, m33 as M
J1,J2,J3,J4=hx("2F7A58"),hx("4F9A68"),hx("1F5A44"),hx("86BE7C"); R1,R2,R3,R4=hx("6A4A3A"),hx("4A3028"),hx("2E1E1C"),hx("1A1214"); WT=hx("4F7A6A"); WT2=hx("2E5A50")
SHIRT=(hx("D9382F"),hx("F5EBD6"),hx("D9382F"),hx("2F6E8A")); SKT=hx("B07A55")
def kid(c,x,y,s,i,**k):
    stand(c,x,y,s,SHIRT[i%4] if i!=12 else hx("3C5A4A"),hx("1E2A36"),SKT,None,**k)
    z=s/200; hx0=x+(2 if not k.get('fl',1)<0 else -2)*z; c.save(); c.translate(x,y); c.scale(z,z); c.arc(2,-178,15,math.pi*1.05,-.1); c.close_path(); c.set_source_rgb(*hx("161012")); c.fill(); c.restore()
def jungle(c,y,t=0,seed=3):
    ridge(c,y,seed,40,190,J1); R=random.Random(seed)
    for i in range(18): x=R.uniform(-40,W+40); yy=y+R.uniform(-20,40); r=R.uniform(40,90); c.arc(x+3*math.sin(t+i),yy,r,0,7); c.set_source_rgb(*(J2 if i%3 else J4)); c.fill()
def rock(c,seed=4):
    c.set_source_rgb(*R4); c.paint(); R=random.Random(seed)
    for i in range(26): x,y=R.uniform(-60,W+60),R.uniform(700,1900); c.save(); c.translate(x,y); c.rotate(R.uniform(0,3)); c.scale(R.uniform(1.4,2.4),1); c.arc(0,0,R.uniform(60,160),0,7); c.restore(); c.set_source_rgb(*(R3,R2)[i%2]); c.fill()
def tunnel(c,t,yw=None,lit=(540,1250,.0),wcol=WT):
    rock(c); c.move_to(-20,1700); c.curve_to(100,1050,300,980,540,1000); c.curve_to(800,1010,990,1080,1100,1700); c.close_path(); c.set_source_rgb(*R2); c.fill()
    c.move_to(80,1700); c.curve_to(200,1160,360,1120,540,1130); c.curve_to(720,1140,900,1180,1000,1700); c.close_path(); c.set_source_rgb(*R3); c.fill()
    if lit[2]: glow(c,lit[0],lit[1],560,GOLD,lit[2])
    if yw is not None:
        c.move_to(-20,1940); [c.line_to(x,yw+10*math.sin(x/80+t*2.6)) for x in range(-20,W+40,20)]; c.line_to(W+20,1940); c.close_path(); c.set_source_rgba(*wcol,.92); c.fill_preserve(); c.set_line_width(6); c.set_source_rgba(*hx("A8D8CC"),.7); c.stroke()
def ledge(c,t,light=0,n=13,arms=None,jump=0):
    tunnel(c,t,1600,(540,1250,.5 if light else .14)); poly(c,[(60,1520),(420,1440),(980,1470),(1030,1560),(40,1600)],R2)
    for i in range(n):
        x=110+i*70; y=1510-(i%2)*30; a=arms(i) if arms else (.12,-.12); kid(c,x,y-(14*abs(math.sin(t*6+i)) if jump else 0),188+(i%3)*12,i,arms=a)
    if light: O.m33lamp(c,1080,1050,math.pi*.93,980,.34)
def s0(c,t): ledge(c,t,1)
def s1(c,t):
    sky(c,hx("3A8FA0"),hx("F6E3B4")); sun(c,860,900,80,hx("FFF3CF")); ridge(c,1050,3,110,260,J3); jungle(c,1220,t); c.move_to(380,1470); c.curve_to(390,1270,650,1260,670,1470); c.close_path(); c.set_source_rgb(*R4); c.fill(); jungle(c,1460,t,8); ridge(c,1520,5,8,170,hx("A88A5A"))
    for i in range(6): x=140+i*120; c.set_line_width(7); c.set_source_rgb(*SHIRT[i%4]); c.arc(x-34,1600,30,0,7); c.stroke(); c.arc(x+34,1600,30,0,7); c.stroke(); c.move_to(x-34,1600); c.line_to(x,1560); c.line_to(x+34,1600); c.move_to(x,1560); c.line_to(x-10,1540); c.stroke()
    ridge(c,1640,9,9,160,hx("8A6A44")); text(c,"Storia vera, Thailandia 2018",90,272,42,CREAM,1,False)
def s2(c,t):
    sky(c,hx("4F9FB0"),hx("F6E3B4")); ridge(c,1000,3,120,260,J3); jungle(c,1180,t); c.save(); c.translate(540,1560); c.scale(2.2,2.2); c.move_to(-200,0); c.curve_to(-190,-260,190,-260,200,0); c.close_path(); c.set_source_rgb(*R4); c.fill(); c.restore()
    for i in range(7): u=min(1,max(0,(t*.55-i*.09))); kid(c,180+i*75+300*u,1640-150*u,240*(1-.6*u),i,ph=t*6+i)
    jungle(c,1700,t,12)
def s3(c,t):
    sky(c,hx("3A4A5A"),hx("8FA0A0")); cloud(c,250,820,150,hx("4A5868"),3); cloud(c,800,860,170,hx("55657A"),5); ridge(c,1050,3,110,260,J3); jungle(c,1230,t); c.move_to(380,1480); c.curve_to(390,1280,650,1270,670,1480); c.close_path(); c.set_source_rgb(*R4); c.fill(); jungle(c,1470,t,8); rain(c,t,.8,200)
def s4(c,t):
    yw=1700-330*io(t/2.6); tunnel(c,t,yw,(540,1200,.18))
    for i in range(5): kid(c,200+i*140-60*t,1560-(i%2)*30,220,i,ph=t*7+i)
    tunnel_w=None; c.move_to(-20,1940); [c.line_to(x,yw+10*math.sin(x/80+t*2.6)) for x in range(-20,W+40,20)]; c.line_to(W+20,1940); c.close_path(); c.set_source_rgba(*WT,.88); c.fill()
    O.bubbles(c,t,540,1800,10,300,300,3,.5)
def s5(c,t): ledge(c,t,0)
def s6(c,t):
    sky(c,hx("0F1E3E"),hx("3F5A78")); ridge(c,1050,3,110,260,hx("1E3A30")); jungle(c,1260,t)
    for i,x in enumerate((180,520,860)): tent(c,x,1520,1.1,1)
    for i in range(9): stand(c,90+i*112,1700+(i%2)*20,240,(hx("C8452F"),hx("2F6E8A"),hx("E0A63E"))[i%3],hx("22303C"),SKT,None,arms=(.12,-.12))
    rain(c,t,.6,160)
def s7(c,t):
    sky(c,hx("4F9FB0"),hx("F6E3B4")); ridge(c,1050,3,110,260,J3); jungle(c,1260,t); ridge(c,1500,5,8,170,hx("A88A5A"))
    for i in range(6):
        x=120+i*160+20*t; stand(c,x,1690+(i%2)*18,300,hx("22303C"),hx("22303C"),SKT,None,ph=t*4+i,pack=YE); c.rectangle(x-38,1690-200,22,80); c.set_source_rgb(*YE); c.fill()
YE=hx("F2B83A")
def s8(c,t):
    c.set_source_rgb(*hx("0E1A1A")); c.paint(); c.move_to(-20,900); c.curve_to(300,1040,700,980,1100,1000); c.line_to(1100,-10); c.line_to(-20,-10); c.close_path(); c.set_source_rgb(*R3); c.fill(); c.move_to(-20,1600); c.curve_to(300,1440,700,1520,1100,1470); c.line_to(1100,2000); c.line_to(-20,2000); c.close_path(); c.fill()
    O.diver(c,220+90*t,1240+10*math.sin(t*3),210,t,1,.05); c.set_source_rgba(*hx("6A5A3A"),.35); c.paint(); O.bubbles(c,t,330+90*t,1200,10,30,300,5)
def s9(c,t):
    ledge(c,t,io(t/.4)>0,arms=lambda i:(1.3,-1.3) if i%2 else (.4,-.4)); O.diver(c,1080-140*io(t/1.2),1080,170,t,-1,-.1,0)
def s10(c,t): ledge(c,t,1,arms=lambda i:(2.6+.3*math.sin(t*8+i),-2.6-.3*math.sin(t*7+i)) if i%3==0 else (.12,-.12)); O.diver(c,940,1080,170,t,-1,-.1,0)
def s11(c,t): ledge(c,t,1,arms=lambda i:(2.6+.3*math.sin(t*8+i),-2.6-.3*math.sin(t*7+i)),jump=1); O.diver(c,940,1080,170,t,-1,-.1,0)
def s12(c,t):
    c.set_source_rgb(*hx("0E1A1A")); c.paint(); c.set_line_width(120); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*hx("2E5A50")); c.move_to(980,1650); c.curve_to(700,1600,880,1300,560,1280); c.curve_to(250,1260,420,1000,120,960); c.stroke(); c.set_line_width(16); c.set_dash([30,24]); c.set_source_rgb(*GOLD); c.move_to(980,1650); c.curve_to(700,1600,880,1300,560,1280); c.curve_to(250,1260,420,1000,120,960); c.stroke(); c.set_dash([])
    u=io(t/2.4); P=((980,1650),(700,1600),(880,1300),(560,1280)) if u<.5 else ((560,1280),(250,1260),(420,1000),(120,960)); v_=(u*2)%1 if u<.5 else (u-.5)*2; b=[(1-v_)**3,3*v_*(1-v_)**2,3*v_*v_*(1-v_),v_**3]; x,y=[sum(b[i]*P[i][k] for i in range(4)) for k in(0,1)]; c.arc(x,y,24,0,7); c.set_source_rgb(*CREAM); c.fill()
    for X,Y,s in((980,1650,"grotta"),(120,960,"uscita")): c.arc(X,Y,30,0,7); c.set_source_rgb(*YE); c.fill(); text(c,s,X-60 if X>500 else X-20,Y+80 if X>500 else Y-50,44,CREAM,1,False)
def s13(c,t):
    rock(c,7); glow(c,540,1300,520,hx("6FA8A0"),.25); c.arc(540,1330,300,math.pi,0); c.set_source_rgb(*CREAM); c.fill(); c.arc(540,1330,300,math.pi,0); c.set_line_width(16); c.set_source_rgb(*INK); c.stroke()
    for k,(a0,a1,col) in enumerate(((math.pi,math.pi*1.35,RED),(math.pi*1.35,math.pi*1.6,YE),(math.pi*1.6,2*math.pi,hx("3C8A5F")))): c.arc(540,1330,250,a0,a1); c.set_line_width(40); c.set_source_rgb(*col); c.stroke()
    v_=21-6*io(t/2.4); a=math.pi+(v_-10)/14*math.pi; c.move_to(540,1330); c.line_to(540+230*math.cos(a),1330+230*math.sin(a)); c.set_line_width(14); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.stroke(); c.arc(540,1330,26,0,7); c.fill(); text(c,"ossigeno %d%%"%round(v_),370,1460,64,CREAM)
def s14(c,t):
    c.set_source_rgb(*hx("0A1416")); c.paint(); glow(c,540,1330,420,GOLD,.30+.04*math.sin(t*5)); c.rectangle(500,1260,80,190); c.set_source_rgb(*CREAM); c.fill(); c.move_to(540,1190+6*math.sin(t*7)); c.curve_to(504,1240,520,1262,540,1262); c.curve_to(560,1262,576,1240,540,1190+6*math.sin(t*7)); c.set_source_rgb(*hx("FFD070")); c.fill(); c.rectangle(-10,1450,W+20,500); c.set_source_rgb(*hx("14201E")); c.fill()
def s15(c,t):
    sky(c,hx("2A3440"),hx("6A7A80")); cloud(c,240,860,170,hx("3A4652"),3); cloud(c,820,820,190,hx("46525E"),5); cloud(c,540,1000,160,hx("3A4652"),7); ridge(c,1050,3,110,260,hx("1E3A30")); jungle(c,1260,t); rain(c,t,1.0,260)
def s16(c,t):
    c.set_source_rgb(*hx("0E2A2A")); c.paint(); O.bubbles(c,t,540,1900,22,400,900,8,.5); O.diver(c,600+40*math.sin(t*.8),1200,260,t,1,.04)
    c.save(); c.translate(420+40*math.sin(t*.8),1300); c.rotate(.06); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*hx("22303C")); c.move_to(-120,0); c.line_to(60,0); c.set_line_width(46); c.stroke(); c.arc(80,-6,30,0,7); c.set_source_rgb(*SKT); c.fill(); c.save(); c.translate(84,-6); c.scale(26,24); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx("BFE8EA")); c.fill(); c.rectangle(-60,-26,60,20); c.set_source_rgb(*YE); c.fill(); c.restore(); c.move_to(450,1300); c.line_to(560,1240); c.set_line_width(5); c.set_source_rgb(*YE); c.stroke()
def exitn(k,n):
    def f(c,t):
        sky(c,hx("4F9FB0"),hx("F6E3B4")); ridge(c,1050,3,110,260,J3); jungle(c,1230,t); c.move_to(300,1520); c.curve_to(320,1260,760,1240,780,1520); c.close_path(); c.set_source_rgb(*R4); c.fill(); jungle(c,1520,t,8)
        for i in range(4): stand(c,240+i*200,1700+(i%2)*18,280,hx("22303C"),hx("22303C"),SKT,None,arms=(2.6+.3*math.sin(t*8+i),-.2) if i%2 else (.12,-.12))
        for i in range(13):
            x=170+i*58; c.arc(x,920 if False else 1840,20,0,7); c.set_source_rgb(*(GOLD if i<k-(0 if t>.6 else n) else hx("3A4A40"))); c.fill()
    return f
def s20(c,t):
    sky(c,hx("E8613A"),hx("FBD68C")); sun(c,540,1150,220,hx("FFE9B0")); ridge(c,1250,3,60,260,J3); jungle(c,1380,t); n=0
    for y,s,m in((1520,200,6),(1660,250,7)):
        for i in range(m): kid(c,W/2+(i-(m-1)/2)*(s*.55),y+8*abs(math.sin(t*5+n)),s,n,arms=(2.6+.2*math.sin(t*8+n),-2.6-.2*math.sin(t*7+n))); n+=1
    jungle(c,1700,t,14)
def s21(c,t):
    sky(c,hx("3A8FA0"),hx("F6D9A0")); sun(c,820,1000,100,hx("FFF3CF")); ridge(c,1150,3,100,260,J3); jungle(c,1330,t); c.move_to(380,1560); c.curve_to(390,1370,650,1360,670,1560); c.close_path(); c.set_source_rgb(*R4); c.fill(); jungle(c,1560,t,8); brand(c,t)
TL=[(s1,1,0,[[("23 giugno 2018,",400,98,CREAM),("nord della Thailandia.",505,80,GOLD)]],None,.1),
(s2,1,0,[[("12 ragazzi di una squadra",400,74,INK),("di calcio e il loro allenatore",490,66,INK)],[("entrano in una grotta.",600,74,RDT)]],None,0),
(s3,1,0,[[("Fuori comincia",400,104,CREAM),("a piovere forte.",510,104,GOLD)]],None,.1),
(s4,1,0,[[("L’acqua sale",400,108,CREAM),("e chiude l’uscita.",515,96,ROSE)]],None,.2),
(s5,1,0,[[("Si rifugiano su una roccia,",400,72,CREAM),("chilometri dentro la montagna.",490,64,GOLD)]],None,0),
(s6,1,0,[[("Fuori, nessuno sa",400,98,CREAM),("se sono vivi.",510,104,GOLD)]],None,.1),
(s7,1,0,[[("Arrivano sommozzatori",400,84,INK),("da tutto il mondo.",500,90,RDT)]],None,0),
(s8,1,0,[[("Cunicoli allagati,",400,98,CREAM),("fango, buio totale.",505,90,GOLD)]],None,.1),
(s9,1,0,[[("2 luglio, dopo 9 giorni:",400,80,CREAM),("due sub li trovano.",495,90,GOLD)]],None,.2),
(s10,1,0,[[("“Quanti siete?”",400,108,CREAM)],[("“Tredici.”",520,130,GOLD)]],None,.2),
(s11,1,0,[[("Sono tutti vivi.",400,112,CREAM)]],None,.4),
(s12,1,0,[[("Ma per uscire servono ore",400,72,CREAM),("di nuoto sott’acqua, al buio.",490,68,GOLD)]],None,.2),
(s13,1,0,[[("E nella grotta",400,104,CREAM),("l’aria sta finendo.",510,96,ROSE)]],None,.3),
(s14,1,0,[[("6 luglio: Saman Kunan,",400,80,CREAM),("ex sub della Marina,",495,80,CREAM),("muore portando bombole d’aria.",590,64,GOLD)]],None,.4),
(s15,1,0,[[("Arrivano altre piogge.",400,84,CREAM),("Bisogna uscire adesso.",500,84,GOLD)]],None,0),
(s16,1,0,[[("Ogni ragazzo viene sedato",400,74,CREAM),("e legato a un sub.",495,84,GOLD)]],None,.2),
(exitn(4,4),1,0,[[("8 luglio:",400,108,INK),("escono i primi quattro.",515,80,RDT)]],None,.2),
(exitn(8,4),1,0,[[("9 luglio:",400,108,INK),("altri quattro.",515,96,RDT)]],None,.2),
(exitn(13,5),1,0,[[("10 luglio: gli ultimi",400,88,INK),("quattro e l’allenatore.",500,82,RDT)]],None,.3),
(s20,1,0,[[("Tutti e 13.",400,120,CREAM)],[("Vivi.",530,130,INK)]],None,.9),
(s21,1,0,[[("Tu saresti entrato",400,94,INK),("in quella grotta?",505,94,RDT)]],4.5,0)]
AU=dict(amb='cave',boom=(3,.3),bg=.4,sea=(3,7,15),hits=[(8,.3,'tap')],maj=(16,17,18,19,20),still=(13,))
HOOK=1; addhook(TL,s0,0,["13 intrappolati","in una grotta","allagata."],1.15,1300)
