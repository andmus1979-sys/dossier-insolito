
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

from v import CREAM,INK,hx; SUN=v.O['sun']; RD=hx("9C2A1C")
TL=[
(v.s1,1.3,0,[[("L’acqua",410,108,CREAM),("sta finendo.",525,108,CREAM)],[("E davanti ha",660,76,INK),("tutto il Sahara.",748,76,INK)]],None,0),
(v.s2,1.2,0,[[("Mauro Prosperi,",390,92,INK),("38 anni.",490,92,INK)],[("Gara di 250 km",620,74,hx("7A1F18")),("nel deserto.",706,74,hx("7A1F18"))]],None,0),
(v.s3,2.0,0,[[("Una tempesta",400,100,CREAM),("di sabbia.",510,100,CREAM)],[("La pista sparisce.",640,88,SUN)]],None,.5),
(v.s4,1.7,0,[[("Passa un elicottero.",410,90,CREAM)],[("Non lo vede.",520,100,hx("FF9A6B"))]],None,.4),
(v.s5,1.5,0,[[[("Trova un santuario",410,90,INK),("abbandonato.",512,90,INK)]],[[("Beve urina.",410,96,RD)],[("Mangia pipistrelli.",515,96,RD)]]],None,.1),
(v.s6,1.3,2.75,[[("Nessuno arriva.",410,96,CREAM)],[("Riparte a piedi.",520,96,SUN)]],None,.1),
(v.s7,1.3,0,[[("",0,1,INK)]],0,0),
(v.s8,1.6,0,[[("Una bambina",410,96,INK),("con le capre.",515,96,INK)],[("È salvo.",670,124,RD)]],None,.1),
(v.s9,1.3,0,[[("Era in Algeria.",390,100,INK)],[("Oltre 200 km",510,84,RD),("fuori rotta.",605,84,RD)]],None,0),
(v.s10,1.25,0,[[[("Gli servono due anni",400,82,CREAM),("per riprendersi.",495,82,CREAM)]],[[("Poi torna a correrla.",400,84,CREAM)],[("Sei volte.",510,110,SUN)]]],None,0),
(v.s11,1.2,0,[[("Tu saresti rimasto",410,94,CREAM),("al riparo",515,94,CREAM)],[("o saresti ripartito?",620,94,INK)]],4.9,0)]
def WIPE(c,y): c.curve_to(300,y-110,480,y-60,620,y+40); c.curve_to(760,y+120,920,y+60,W+5,y-40)

NOANIM[id(TL[0][3])]=1
D=[ (d if d is not None else need(T)+x) for f,K,o,T,d,x in TL]; ST2=[sum(D[:i]) for i in range(len(D))]; TOT2=sum(D); KK=[q[1] for q in TL]
def draw(i,c,lt): f,K,o,T,_,_=TL[i]; CUR[0],CUR[1]=T,lt; f(c,o+lt*K)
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
