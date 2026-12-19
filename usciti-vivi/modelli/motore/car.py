import sys,os; N=sys.argv[1]; os.environ['UV']=N
import run,cairocffi as C,numpy as np,cv2
v=run.v; from lib import hx,CREAM,INK
RD=hx("8E2A20"); GOLD=hx("FFE3A3"); txt=v.text; W,H=1080,1350; off=lambda *a,**k:None
ALL=dict(
m33=("Minatori Cile",{"s5":"0D1830"},[
("s1",1.0,330,CREAM,CREAM,"33 uomini|a 700 metri|sotto terra.","Cile, 2010. Storia vera.",None,1),
("s2",1.5,420,RD,INK,"Il crollo","5 agosto 2010, miniera di San José, nel deserto di Atacama. Verso le due del pomeriggio la miniera crolla. Dentro restano in 33.",None,0),
("s4",1.4,480,GOLD,CREAM,"Il rifugio","Si riparano in una stanza di circa 50 metri quadri, a 31 gradi. Ci sono qualche lattina di tonno, latte e frutta in scatola: cibo per due o tre giorni.",None,0),
("s6",1.8,480,GOLD,CREAM,"Diciassette giorni","Dividono tutto e lo fanno durare due settimane. Il 22 agosto una sonda arriva fino a loro e torna su con un biglietto: stanno bene, tutti e 33.",None,0),
("s5",2.4,440,GOLD,CREAM,"L’attesa","Ora cibo e notizie scendono dai fori della sonda. In superficie si lavora giorno e notte per scavare un pozzo in cui passi una persona.",None,0),
("s8",1.5,480,GOLD,CREAM,"La capsula","Si chiama Fénix 2 ed è larga 54 centimetri. Il 13 ottobre salgono uno alla volta, da 9 a 18 minuti a viaggio. L’ultimo è il capoturno, Luis Urzúa.",None,0),
("s10",2.2,370,CREAM,INK,"Tutti e 33","Sono rimasti sotto terra 69 giorni. In tutto il mondo, la gente ha seguito la loro risalita in diretta TV.","Tu avresti mantenuto la calma?|Fonti: Wikipedia, Avvenire, Il Post, History",0)]),
a13=("Apollo 13",{"s3":"0B1430"},[
("s1",1.0,330,CREAM,CREAM,"Un’esplosione|a 330.000 km|dalla Terra.","Apollo 13, 1970. Storia vera.",None,1),
("s2",2.5,420,RD,INK,"La partenza","11 aprile 1970. Jim Lovell, Jack Swigert e Fred Haise partono per la Luna. Dovrebbe essere il terzo sbarco della storia.",None,0),
("s3",1.7,470,hx("FF9A6B"),CREAM,"Il botto","Dopo quasi 56 ore di volo esplode un serbatoio di ossigeno. Lovell avvisa la base: “Houston, abbiamo avuto un problema”. Lo sbarco è cancellato.",None,0),
("s5",1.4,330,GOLD,CREAM,"La scialuppa","Si rifugiano nel modulo lunare. È fatto per tenere in vita due persone per due giorni. Loro sono in tre e di giorni ne servono quattro.",None,0),
("s8",2.5,390,GOLD,CREAM,"Il nastro adesivo","L’anidride carbonica sale. I filtri di riserva sono quadrati, gli attacchi rotondi. Da terra spiegano come adattarli con plastica e nastro adesivo.",None,0),
("s7",1.5,330,GOLD,CREAM,"Freddo e sete","Per risparmiare energia spengono quasi tutto. Si scende fino a 3 gradi, con un bicchiere d’acqua al giorno. In tre perdono 14 chili.",None,0),
("s10",1.6,300,RD,INK,"A casa","Girano dietro la Luna, a 400.171 km da noi: un record durato fino al 2026. Il 17 aprile scendono nel Pacifico. Vivi tutti e tre.","Tu saliresti su un razzo?|Fonti: NASA, Wikipedia, Space Center Houston",0)]),
an72=("Ande 1972",{"s4":"0B1430","s6":"24384F","s8":"2F5F8A"},[
("s1",1.0,290,CREAM,CREAM,"72 giorni|tra le Ande,|nella neve.","13 ottobre 1972. Storia vera.",None,1),
("s2",1.5,420,RD,INK,"Il volo","13 ottobre 1972. Un aereo con 45 persone va dall’Uruguay al Cile. A bordo ci sono i ragazzi di una squadra di rugby, con amici e parenti.",None,0),
("s4",1.5,480,GOLD,CREAM,"La neve","L’aereo cade sulle Ande, a oltre 3.600 metri. Di notte si arriva a 30 gradi sotto zero. Dopo otto giorni le ricerche si fermano: lo sentono alla radio.",None,0),
("s6",1.1,420,GOLD,CREAM,"La valanga","Il 29 ottobre una valanga travolge l’aereo e uccide otto persone. Il cibo è finito da giorni. Per non morire, si nutrono dei compagni morti.",None,0),
("s8",1.5,440,GOLD,CREAM,"In cammino","Il 12 dicembre partono in tre. Vizintín torna indietro, così il cibo basta per gli altri due. Parrado e Canessa camminano per dieci giorni.",None,0),
("s9",1.5,400,RD,INK,"L’uomo a cavallo","Oltre un fiume vedono Sergio Catalán, un mandriano cileno. L’acqua copre le voci, così si lanciano un biglietto legato a un sasso. Lui corre a chiamare aiuto.",None,0),
("s10",1.6,390,CREAM,INK,"Vivi in 16","Il 22 e 23 dicembre gli elicotteri salvano gli altri 14. Dei 45 che erano a bordo, tornano a casa in 16.","Tu saresti partito a piedi?|Fonti: National Geographic, Il Post, Wikipedia",0)]),
ok13=("Harrison Okene",{"s2":"1A2F4A"},[
("s1",1.0,330,CREAM,CREAM,"60 ore|in fondo|al mare.","Harrison Okene, 2013. Storia vera.",None,1),
("s2",1.3,480,GOLD,CREAM,"L’onda","26 maggio 2013, al largo della Nigeria. Prima dell’alba il mare grosso ribalta un rimorchiatore con 12 persone a bordo. Harrison Okene, 29 anni, è il cuoco.",None,0),
("s3",2.4,480,GOLD,CREAM,"Trenta metri","La nave affonda e si ferma sul fondale, a testa in giù. L’acqua trascina Harrison da una stanza all’altra, al buio.",None,0),
("s5",1.5,400,GOLD,CREAM,"La bolla d’aria","In una cabina è rimasta dell’aria: uno spazio alto poco più di un metro. Con dei pannelli di legno si fa una zattera, per stare fuori dall’acqua fredda.",None,0),
("s8",1.9,560,GOLD,CREAM,"La mano","Dopo due giorni e mezzo arrivano i sommozzatori, per recuperare i corpi. Uno vede una mano nell’acqua. La mano afferra la sua.",None,0),
("s9",1.5,520,RD,INK,"Altre 60 ore","Non può tornare subito in superficie: il cambio di pressione potrebbe ucciderlo. Passa altre 60 ore in una camera iperbarica.",None,0),
("s11",1.5,460,GOLD,CREAM,"E poi?","Gli altri 11 a bordo sono morti. Harrison aveva giurato di stare lontano dal mare. Due anni dopo è diventato sommozzatore.","Tu saresti tornato in acqua?|Fonti: BBC, The Guardian, Il Post, ExplorersWeb",0)]),
ada23=("Ada Blackjack",{"s5":"3F5A70"},[
("s1",1.0,330,CREAM,CREAM,"Sola|nell’Artico,|con un gatto.","Ada Blackjack, 1923. Storia vera.",None,1),
("s2",1.5,400,RD,INK,"L’isola","Settembre 1921. Quattro esploratori e Ada Blackjack, una sarta dell’Alaska, sbarcano sull’isola di Wrangel. Con loro c’è una gatta, Vic.",None,0),
("s3",1.5,480,GOLD,CREAM,"Perché è partita","Ada deve cucire i vestiti di pelliccia. Ha accettato perché le servono soldi per curare suo figlio. Il contratto è di un anno.",None,0),
("s5",1.5,500,GOLD,CREAM,"In tre","Dopo circa un anno il cibo finisce. A gennaio 1923 tre uomini partono sul ghiaccio verso la Siberia, per cercare aiuto. Nessuno li rivedrà più.",None,0),
("s6",1.5,500,GOLD,CREAM,"L’ultimo compagno","Con lei resta Lorne Knight, malato di scorbuto. Ada lo cura per mesi. Lui muore il 23 giugno. Ora sull’isola ci sono solo lei e la gatta.",None,0),
("s8",1.5,500,GOLD,CREAM,"Da sola","Ada ha imparato a mettere le trappole per le volpi e a tenere lontani gli orsi polari. Si è cucita anche una giacca di pelle di renna.",None,0),
("s10",1.5,360,CREAM,INK,"La nave","Ad agosto 1923 arriva la nave Donaldson e le trova vive, lei e Vic. Con i soldi guadagnati, Ada porta il figlio a farsi curare.","Tu avresti resistito da solo?|Fonti: National Park Service, History, Atlas Obscura, Wikipedia",0)]),
th18=("Grotta Thailandia",{"s4":"1A1214","s9":"1A1214","s16":"0E2A2A","s14":"0A1416"},[
("s1",1.0,420,CREAM,CREAM,"13 intrappolati|in una grotta|allagata.","Thailandia, 2018. Storia vera.",None,1),
("s2",1.5,420,RD,INK,"La grotta","23 giugno 2018. Dopo l’allenamento, 12 ragazzi di una squadra di calcio, tra gli 11 e i 16 anni, entrano con il loro allenatore nella grotta di Tham Luang.",None,0),
("s4",1.5,500,GOLD,CREAM,"L’acqua","Fuori arriva la pioggia. L’acqua allaga i cunicoli e chiude l’uscita. Il gruppo si rifugia su una roccia, a circa due chilometri dall’ingresso.",None,0),
("s9",1.0,500,GOLD,CREAM,"Nove giorni dopo","Il 2 luglio due sub britannici, John Volanthen e Rick Stanton, li trovano. “Quanti siete?” “Tredici.” Sono tutti vivi.",None,0),
("s14",1.5,520,GOLD,CREAM,"Saman Kunan","Il 6 luglio Saman Kunan, ex sub della Marina thailandese, perde la vita mentre porta bombole d’aria nella grotta. Lì dentro l’ossigeno sta calando.",None,0),
("s16",1.5,520,GOLD,CREAM,"Il piano","Ogni ragazzo viene sedato, gli viene messa una maschera integrale e viene legato a un sub. Il percorso dura ore, in cunicoli a volte larghi meno di un metro.",None,0),
("s20",1.5,330,CREAM,INK,"Tutti fuori","Tra l’8 e il 10 luglio escono tutti e 13. Al soccorso hanno lavorato più di cento sommozzatori.","Tu saresti entrato?|Fonti: BBC, Il Post, Wikipedia",0)]),
pl42=("Poon Lim",{"s2":"1A1A2E","s6":"1E3A48"},[
("s0",1.0,250,CREAM,CREAM,"133 giorni|da solo|su una zattera.","Poon Lim, 1942. Storia vera.",None,1),
("s2",1.2,420,GOLD,CREAM,"Il siluro","23 novembre 1942. Un sottomarino tedesco silura la nave britannica Benlomond nell’Atlantico, al largo del Brasile. Affonda in circa due minuti.",None,0),
("s3",1.5,330,RD,INK,"In mare","Poon Lim, marinaio cinese di 24 anni, cameriere di bordo, finisce in acqua. Trova una zattera di legno di poco più di due metri, con acqua, biscotti e razzi.",None,0),
("s6",1.8,430,GOLD,CREAM,"L’ingegno","Il cibo finisce verso il giorno 55, l’acqua poco dopo. Con la molla della torcia si fa un amo. Pesca, cattura uccelli marini e raccoglie la pioggia.",None,0),
("s8",1.5,330,RD,INK,"Le navi","Alcune navi lo vedono, ma nessuna si ferma. Lo avvista anche un aereo, poi una tempesta lo fa perdere di nuovo.",None,0),
("s10",1.5,330,CREAM,INK,"Il Brasile","Il 5 aprile 1943, dopo 133 giorni, tre pescatori lo trovano vicino alla costa del Brasile. È l’unico sopravvissuto della sua nave.",None,0),
("s11",1.5,330,CREAM,INK,"Il record","A chi gli disse che nessuno era sopravvissuto così a lungo su una zattera, rispose: “Spero che nessuno debba mai battere questo record”.","Tu quanto avresti resistito?|Fonti: Guinness World Records, War History Online, Wikipedia",0)]),
js85=("Joe Simpson",{"s6":"1A2436","s8":"0E1A28","s9":"0E1A28","s11":"0F1E3E"},[
("s0",1.0,330,CREAM,CREAM,"Appeso|sopra|il vuoto.","Joe Simpson, 1985. Storia vera.",None,1),
("s2",1.5,330,RD,INK,"La cima","Giugno 1985. Joe Simpson e Simon Yates, alpinisti inglesi, salgono per primi la parete ovest del Siula Grande, 6.344 metri, sulle Ande del Perù.",None,0),
("s3",1.5,420,RD,INK,"La caduta","Scendendo, Joe cade e si rompe la gamba destra. Simon lo cala giù con la corda, un tratto alla volta.",None,0),
("s6",1.5,420,GOLD,CREAM,"Il precipizio","Nella bufera, senza vedere, Simon cala Joe oltre il bordo di un dirupo. Joe resta appeso nel vuoto. Simon non riesce a tirarlo su e sta per essere trascinato giù.",None,0),
("s8",1.0,330,GOLD,CREAM,"La corda","Simon taglia la corda. Joe precipita in un crepaccio. Simon, convinto che sia morto, torna al campo base.",None,0),
("s10",1.5,400,RD,INK,"Tre giorni","Joe esce dal crepaccio e striscia per circa tre giorni, quasi senza cibo né acqua, per 8 chilometri di ghiacciaio e rocce.",None,0),
("s11",1.5,450,GOLD,CREAM,"Il campo","Arriva al campo poche ore prima che Simon e il terzo compagno ripartano. La storia è diventata il libro e il film “La morte sospesa”.","Tu avresti continuato?|Fonti: Wikipedia, Red Bull, Penguin Books",0)]),
s16=("Shackleton",{"s3":"2A4A68","s8":"2F5472"},[
("s1",1.0,330,CREAM,CREAM,"28 uomini|senza nave,|tra i ghiacci.","Ernest Shackleton, 1915. Storia vera.",None,1),
("s2",2.6,360,RD,INK,"La trappola","Ernest Shackleton vuole attraversare l’Antartide via terra. A gennaio 1915 il ghiaccio blocca la sua nave, l’Endurance, prima dello sbarco.",None,0),
("s3",1.5,480,GOLD,CREAM,"La nave affonda","Per mesi il ghiaccio stringe lo scafo. A ottobre devono lasciarla e il 21 novembre va a fondo. In 28 restano sul ghiaccio, con tende e scialuppe.",None,0),
("s5",1.5,390,RD,INK,"L’isola","Ad aprile 1916 il ghiaccio si rompe e salgono sulle barche. Arrivano a Elephant Island, deserta. È la prima terraferma dopo 497 giorni.",None,0),
("s7",1.4,560,GOLD,CREAM,"In sei","Shackleton riparte con cinque uomini su una scialuppa di sette metri. In circa 16 giorni fanno 1.300 km di oceano e arrivano in Georgia del Sud.",None,0),
("s8",1.5,480,GOLD,CREAM,"A piedi","Sono sbarcati sul lato opposto dell’isola. In tre attraversano le montagne: 36 ore di marcia fino alla stazione baleniera di Stromness.",None,0),
("s9",2.4,370,RD,INK,"Nessuno indietro","Il ghiaccio ferma tre tentativi. Il 30 agosto 1916 la nave cilena Yelcho raggiunge i 22 rimasti. I 28 dell’Endurance sono tutti vivi.","Tu saresti partito?|Fonti: Royal Geographical Society, Burke Museum, Wikipedia",0)]))
name,VE,P=ALL[N]; VE={getattr(v,k):x for k,x in VE.items()}; P=[(getattr(v,p[0]),)+p[1:] for p in P]; out=f"../consegna/Carosello {name}"; os.makedirs(out,exist_ok=True); ims=[]
v.TX=640; v.GX=470; v.HY=92; v.lines=off; v.days=off; v.text=off
def wrap(c,s,z,w):
    v.font(c,z,False); L=[];l=""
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
                v.font(c,z,True)
                if c.text_extents(h)[4]<=910: break
                z-=2
            txt(c,h,84,y,z,ch); y+=112
        for l in wrap(c,body,44,900): txt(c,l,86,y-22,44,cb,1,False); y+=56
        SC=INK if N in("s16","an72","ada23") else CREAM; txt(c,"Scorri",86,1270,44,SC); c.move_to(240,1255); c.line_to(318,1255); c.move_to(294,1235); c.line_to(318,1255); c.line_to(294,1275); c.set_line_width(7); c.set_source_rgb(*SC); c.stroke()
    else:
        txt(c,head,84,142,76,ch); y=212
        for l in wrap(c,body,42,915): txt(c,l,86,y,42,cb,1,False); y+=55
        if last: q,fo=last.split("|"); txt(c,q,84,y+38,62,ch); txt(c,fo,86,1300,30,INK if N=='an72' else CREAM,.85,False)
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; a=cv2.subtract(cv2.add(a,v.GP[:H]),v.GN[:H]); cv2.imwrite(f"{out}/{name} {i+1}.jpg",a,[1,95]); ims.append(cv2.resize(a,(432,540),interpolation=cv2.INTER_AREA))
ims.append(np.zeros_like(ims[0])); cv2.imwrite(f"car_{N}.png",np.vstack([np.hstack(ims[:4]),np.hstack(ims[4:])]))
