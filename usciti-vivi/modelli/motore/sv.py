from pl42 import *
def night(c,t,y=1180):
    sky(c,hx("0B1430"),hx("2F4F72")); stars(c,t,120,y-150)
def sloop(c,x,y,s,rot,t,sails=1.0): boat(c,x,y,s,rot,t,sails)
def gom(c,x,y,s,rot,t,n=1,open_=True): raft(c,x,y,s,rot,t,n=n,open_=open_)
def endcard(c,t):
    c.set_source_rgb(*hx("10182A")); c.paint(); glow(c,540,1250,520,GOLD,.35+.1*math.sin(t*2)); sea(c,1500,t,1,14,170,1.2,hx("1F3E5A"),hx("3F6A88")); sea(c,1620,t,3,18,200,1.1,hx("12263A"),None,.3); brand(c,t,GOLD,1.2)
def icend(c,t):
    c.set_source_rgb(*hx("0F1E3E")); c.paint(); glow(c,540,1250,520,GOLD,.35+.1*math.sin(t*2)); mount(c,1450,11,160,9,hx("2A4A68"),hx("6A93A8")); ridge(c,1560,4,9,150,hx("8FB6C4"),16); snow(c,t,70,120,-60,.6); brand(c,t,GOLD,1.2)
def whale(c,x,y,s,t,col=hx("3A4652")):
    c.save(); c.translate(x,y); c.scale(s,s); w=8*math.sin(t*3)
    c.move_to(-260,0); c.curve_to(-250,-90,-120,-120,40,-110); c.curve_to(180,-100,250,-40,270,0+w); c.line_to(340,-60+w); c.curve_to(330,-10+w,330,10+w,345,50+w); c.line_to(270,20); c.curve_to(150,40,-100,40,-260,0); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.arc(-200,-40,7,0,7); c.set_source_rgb(*CREAM); c.fill(); c.restore()
def crevasse(c,x,y,w,h,col=hx("17324A")):
    poly(c,[(x-w,y),(x-w*.4,y+h*.5),(x-w*.15,y+h),(x+w*.2,y+h*.6),(x+w,y)],col)
def sledge(c,x,y,s,load=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_width(8); c.set_source_rgb(*WD2); c.move_to(-120,0); c.line_to(110,0); c.curve_to(130,0,140,-12,140,-24); c.stroke()
    for X in(-90,-20,50): c.move_to(X,0); c.line_to(X,-24); c.stroke()
    if load: c.rectangle(-110,-64,200,40); c.set_source_rgb(*hx("B48A5A")); c.fill(); c.rectangle(-80,-88,120,26); c.set_source_rgb(*hx("8A5A38")); c.fill()
    c.restore()
def dog(c,x,y,s,t,ph=0):
    c.save(); c.translate(x,y); c.scale(s,s); b=4*math.sin(t*9+ph); c.set_source_rgb(*hx("5A4A3E")); c.save(); c.scale(1,.55); c.arc(0,-60+b,38,0,7); c.restore(); c.fill(); c.arc(34,-48+b,16,0,7); c.fill(); c.set_line_width(7)
    for X,p in((-22,0),(-8,1),(14,0),(26,1)): c.move_to(X,-24+b); c.line_to(X+8*math.sin(t*9+ph+p*3),0); c.stroke()
    c.restore()
def walker(c,x,y,s,i,t,lean=.12): man2(c,x,y,s,i,arms=(.4*math.sin(t*5+i),-.4*math.sin(t*5+i)),lean=lean)
