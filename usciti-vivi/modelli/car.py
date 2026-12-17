import sys,os; d=sys.argv[1]; os.chdir(d); sys.path.insert(0,'.')
import run,v,cairocffi as C,numpy as np,cv2
from v import hx,CREAM,INK
RD=hx("8E2A20"); GOLD=hx("FFE3A3"); OR=hx("FF9A6B"); txt=v.text; W,H=1080,1350
def F3(): return [
(v.s1,1.0,345,CREAM,CREAM,"74 giorni|su una zattera.","Fogar e Mancini, 1978. Storia vera.",None,1),
(v.s2,1.6,330,hx("7A1F18"),INK,"La partenza","6 gennaio 1978. Il navigatore Ambrogio Fogar e il giornalista Mauro Mancini salpano dall’Argentina sul Surprise. Vogliono arrivare in Antartide.",None,0),
(v.s3,2.6,200,hx("7A1F18"),INK,"Quattro minuti","18 gennaio, al largo delle Falkland. Un branco di orche, o forse di balene, colpisce la barca. Il Surprise affonda in quattro minuti.",None,0),
(v.s5,1.2,400,RD,INK,"Zucchero e pancetta","È quasi tutto quello che salvano. Poi bevono la pioggia e mangiano i molluschi attaccati sotto la zattera. Prendono anche due cormorani, a colpi di remo.",None,0),
(v.s7,1.2,370,GOLD,CREAM,"Li credono morti","Le ricerche non li trovano e le settimane passano. Sulla zattera, convinto di morire, Mancini scrive alla moglie una lettera d’addio.",None,0),
(v.s8,2.6,410,RD,INK,"Giorno 74","2 aprile: una nave greca, la Master Stefanos, li vede e li salva. Hanno perso circa 40 chili a testa. Mancini muore di polmonite due giorni dopo.",None,0),
(v.s10,3.2,350,RD,INK,"La lettera","Nel 2009 la vedova di Mancini rese pubblica una lettera scritta dal marito. Di Fogar diceva che era coraggioso, equilibrato e buono.","Tu saresti partito?|Fonti: Wikipedia, Geopop, Giornale della Vela, Blitz Quotidiano",0)]
off=lambda *a,**k:None
P=F3() if d=='f3' else [(v.s1,1.0,300,CREAM,CREAM,"Nove giorni|da solo nel Sahara.","Mauro Prosperi, aprile 1994. Storia vera.",None,1),
(v.s2,2.5,400,INK,INK,"La gara","Marathon des Sables, Marocco: 250 km a tappe nel deserto. Mauro Prosperi ha 38 anni, è un poliziotto ed ex pentatleta. È la sua prima volta nel Sahara.",None,0),
(v.s3,2.6,520,GOLD,CREAM,"La tempesta","14 aprile 1994, quarta tappa, fino a 46 gradi. Si alza il vento e la sabbia soffia per otto ore. Lui continua a correre e perde la pista.",None,0),
(v.s5,2.9,430,RD,INK,"Il santuario","Di notte un elicottero passa senza vedere il suo razzo. Il giorno dopo Prosperi trova un santuario vuoto. Racconterà di aver bevuto urina e mangiato pipistrelli.",None,0),
(v.s7,2.0,520,hx("1C6C79"),INK,"La pozza","Nessuno lo trova, così riparte a piedi. Mangia lucertole, serpenti e coleotteri. L’ottavo giorno vede una pozza d’acqua.",None,0),
(v.s8,4.0,400,RD,INK,"Salvo, in Algeria","Il nono giorno incontra una bambina con le capre. Ha passato il confine, oltre 200 km fuori rotta. Ha perso 15 chili e gli servono 16 litri di flebo.",None,0),
(v.s10,4.4,300,GOLD,CREAM,"E poi è tornato","Gli servirono circa due anni per riprendersi. Poi tornò nel deserto a correre la stessa gara. Non una volta: sei.","Tu ci saresti tornato?|Fonti: BBC, Discover Magazine, Wikipedia",0)] if d=="fp" else [
(v.s1,2.0,400,CREAM,CREAM,"Cade da 3.000 metri|e sopravvive.","Juliane Koepcke, 1971. Storia vera.",None,1),
(v.s2,2.5,380,hx("7A1F18"),INK,"La vigilia di Natale","24 dicembre 1971, Perù. Juliane ha 17 anni e si è diplomata il giorno prima. Vola con la madre per passare le feste con il padre, nella giungla.",None,0),
(v.s3,3.0,600,v.ROSE,CREAM,"Il fulmine","L’aereo entra in un temporale e un fulmine lo colpisce. Si spezza in volo. Lei cade per 3.000 metri, ancora legata alla sua fila di sedili.",None,0),
(v.s9,1.9,430,RD,INK,"Perché si è salvata?","Nessuno lo sa con certezza. Forse la fila di sedili ha frenato la caduta e gli alberi hanno attutito l’urto.",None,0),
(v.s5,2.5,500,v.GOLD,CREAM,"Segui l’acqua","Ha una clavicola rotta e un sacchetto di caramelle. Ricorda la lezione del padre: il ruscello porta al fiume, il fiume porta alle persone.",None,0),
(v.s8,2.8,470,RD,INK,"Undicesimo giorno","Dopo nove giorni trova una barca e una capanna vuota, e si ferma lì. Poi arrivano dei boscaioli, che la portano in salvo in canoa.",None,0),
(v.s10,2.5,320,v.GOLD,CREAM,"E dopo?","Morirono tutti gli altri a bordo, anche sua madre. Juliane è diventata biologa ed è tornata in quella giungla a studiare i pipistrelli.","Tu avresti seguito l’acqua?|Fonti: Irish Times, Spektrum, Wikipedia",0)]
VE={} if d=='f3' else {v.s3:'7A3B22'} if d=='fp' else {v.s5:'12443A',v.s3:'1A1538'}
name={"fp":"Prosperi","fk":"Koepcke","f3":"Fogar Mancini"}[d]; out=f"../consegna/Carosello {name}"; os.makedirs(out,exist_ok=True); ims=[]
v.lines=off; v.days=off; v.text=off
def wrap(c,s,z,w):
    v.B.font(c,z,False) if hasattr(v,'B') else v.font(c,z,False); L=[];l=""
    for q in s.split():
        if c.text_extents((l+" "+q).strip())[4]>w: L.append(l); l=q
        else: l=(l+" "+q).strip()
    return L+[l]
for i,(f,t,oy,ch,cb,head,body,last,cov) in enumerate(P):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); c.save(); c.translate(0,-oy); f(c,t); c.restore()
    if f in VE:
        g=C.LinearGradient(0,0,0,620); co=hx(VE[f]); g.add_color_stop_rgba(0,*co,.9); g.add_color_stop_rgba(.65,*co,.8); g.add_color_stop_rgba(1,*co,0); c.rectangle(0,0,W,620); c.set_source(g); c.fill()
    if cov:
        y=170
        for h in head.split("|"):
            z=104
            while True:
                (v.B.font if hasattr(v,'B') else v.font)(c,z,True)
                if c.text_extents(h)[4]<=910: break
                z-=2
            txt(c,h,84,y,z,ch); y+=112
        for l in wrap(c,body,44,900): txt(c,l,86,y-22,44,cb,1,False); y+=56
        txt(c,"Scorri",86,1270,44,CREAM); c.move_to(240,1255); c.line_to(318,1255); c.move_to(294,1235); c.line_to(318,1255); c.line_to(294,1275); c.set_line_width(7); c.set_source_rgb(*CREAM); c.stroke()
    else:
        txt(c,head,84,142,76,ch); y=212
        for l in wrap(c,body,42,915): txt(c,l,86,y,42,cb,1,False); y+=55
        if last: q,fo=last.split("|"); txt(c,q,84,y+38,62,ch); txt(c,fo,86,1300,30,CREAM,.85,False)
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; a=cv2.subtract(cv2.add(a,v.GP[:H]),v.GN[:H]); cv2.imwrite(f"{out}/{name} {i+1}.jpg",a,[1,95]); ims.append(cv2.resize(a,(432,540),interpolation=cv2.INTER_AREA))
ims.append(np.zeros_like(ims[0])); cv2.imwrite("car.png",np.vstack([np.hstack(ims[:4]),np.hstack(ims[4:])]))
