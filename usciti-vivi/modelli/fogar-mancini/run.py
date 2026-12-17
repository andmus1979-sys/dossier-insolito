
import sys,subprocess,numpy as np,cv2,cairocffi as C
import v
CUR=[None,0]
def wc(g): return sum(len(l[0].split()) for l in g)
def phases(T): return T if isinstance(T[0][0],list) else [T]
def need(T): return sum(PAUSE+PW*sum(wc(g) for g in p) for p in phases(T))
PAUSE,PW=.75,.29
def lines2(c,L,lt):
    T,rt=CUR; t0=0
    P=phases(T)
    for k,p in enumerate(P):
        d=PAUSE+PW*sum(wc(g) for g in p); ti=t0+.08; last=k==len(P)-1
        for g in p:
            a=v.ease((rt-ti)/.2)*(1 if last else 1-v.ease((rt-(t0+d-.15))/.15)); 
            if k==0 and g is p[0] and NOANIM.get(id(T)): a=1 if last else a
            if a>0:
                for s,y,size,col in g: v.text(c,s,90,y+24*(1-a),size,col,a)
            ti+=.12+.17*wc(g)
        t0+=d
v.lines=lines2; NOANIM={}

from v import CREAM,INK,hx,GOLD,ROSE; RD=hx("8E2A20")
TL=[
(v.s1,1.0,0,[[("74 giorni",410,118,CREAM),("su una zattera.",528,104,CREAM)],[("In mezzo all’Atlantico.",650,74,INK)]],None,0),
(v.s2,1.0,0,[[("Ambrogio Fogar",390,92,INK),("e Mauro Mancini.",490,92,INK)],[("Rotta: Antartide.",630,82,hx("7A1F18"))]],None,0),
(v.s3,1.0,0,[[("Orche, o balene,",400,98,INK),("colpiscono la barca.",505,86,INK)]],None,.9),
(v.s4,1.1,0,[[("Affonda",400,112,CREAM),("in quattro minuti.",512,92,ROSE)]],None,.6),
(v.s5,1.0,0,[[("Da mangiare:",410,84,INK)],[("zucchero",520,104,RD),("e un po’ di pancetta.",620,80,RD)]],None,.1),
(v.s6,1.0,0,[[("Bevono la pioggia.",410,94,CREAM)],[("Mangiano molluschi.",520,86,GOLD)]],None,.4),
(v.s7,1.0,0,[[("Tutti li credono",410,96,CREAM),("morti.",520,120,GOLD)]],None,.5),
(v.s8,1.1,0,[[("Una nave",410,112,INK),("li vede.",525,112,INK)]],None,.9),
(v.s9,1.0,0,[[("Mancini muore",400,94,CREAM),("due giorni dopo.",505,94,CREAM)]],None,.7),
(v.s10,1.1,0,[[("In una lettera",390,92,INK),("di Mancini,",490,92,INK)],[("parole di stima",605,84,RD),("per Fogar.",700,84,RD)]],None,.5),
(v.s11,1.0,0,[[("Tu saresti partito",410,96,CREAM)],[("con loro?",520,110,INK)]],4.6,0)]
def WIPE(c,y):
    for k in range(4): x=k*300; c.curve_to(x+70,y-90,x+130,y-100,x+170,y-30); c.curve_to(x+210,y+40,x+260,y+70,x+300,y+20)
NOANIM[id(TL[0][3])]=1
D=[ (d if d is not None else need(T)+x) for f,K,o,T,d,x in TL]; ST2=[sum(D[:i]) for i in range(len(D))]; TOT2=sum(D); KK=[q[1] for q in TL]
def draw(i,c,lt): f,K,o,T,_,_=TL[i]; CUR[0],CUR[1]=T,lt; f(c,o+lt*K); lines2(c,None,lt)
W,H=1080,1920
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); i=max(j for j in range(len(TL)) if ST2[j]<=t+1e-6); lt=t-ST2[i]
    if i and lt<.3:
        j=i-1 if D[i-1]>0 else i-2; draw(j,c,t-ST2[j]); u=v.io(lt/.3); y=H+170-(H+430)*u; c.save(); c.move_to(-5,H+5); c.line_to(-5,y+60); WIPE(c,y); c.line_to(W+200,H+5); c.close_path(); c.clip(); c.new_path(); draw(i,c,lt); c.restore()
    else: draw(i,c,lt)
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; return cv2.subtract(cv2.add(a,v.GP),v.GN)
if __name__=="__main__":
    print([round(x,1) for x in D],round(TOT2,1))
    if sys.argv[1]=="still": cv2.imwrite(sys.argv[2],cv2.hconcat([cv2.resize(frame(ST2[i]+D[i]-.35),(360,640),interpolation=cv2.INTER_AREA) for i in range(len(D)) if D[i]>0]))
    elif sys.argv[1]=="r":
        p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 18 -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 p.mp4".split(),stdin=subprocess.PIPE)
        for n in range(round(TOT2*30)): p.stdin.write(frame(n/30).tobytes())
        p.stdin.close(); sys.exit(p.wait())
