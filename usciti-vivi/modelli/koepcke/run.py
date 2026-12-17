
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
(v.s1,1.05,0,[[("Cade da",410,108,CREAM),("3.000 metri.",525,108,CREAM)],[("E si risveglia viva.",650,82,GOLD)]],None,0),
(v.s2,1.05,0,[[("Juliane Koepcke,",390,92,INK),("17 anni.",490,92,INK)],[("Vola la vigilia",620,76,hx("7A1F18")),("di Natale.",708,76,hx("7A1F18"))]],None,0),
(v.s3,1.1,0,[[("Un fulmine spezza",400,94,CREAM),("l’aereo in volo.",505,94,CREAM)]],None,.6),
(v.s4,1.1,0,[[("È l’unica",410,104,INK),("superstite.",520,104,INK)],[("Clavicola rotta.",650,80,hx("8E2A20"))]],None,.3),
(v.s5,1.0,0,[[("Il padre le ha insegnato:",405,72,CREAM)],[("“Segui l’acqua”.",520,108,GOLD)]],None,.3),
(v.s6,1.0,0,[[("Cammina.",410,100,CREAM),("Guada. Nuota.",520,100,GOLD)]],None,.8),
(v.s7,1.1,0,[[("Una barca.",410,104,INK),("Una capanna.",520,104,INK)],[("Vuota.",650,96,RD)]],None,.2),
(v.s8,1.15,0,[[("Arrivano",410,100,INK),("dei boscaioli.",515,100,INK)],[("È salva.",670,130,RD)]],None,.3),
(v.s9,1,0,[[("",0,1,INK)]],0,0),
(v.s10,1.0,0,[[("Diventa biologa.",400,96,CREAM)],[("E torna",520,104,GOLD),("nella giungla.",630,104,GOLD)]],None,.2),
(v.s11,1.0,0,[[("Tu avresti",395,94,CREAM),("seguito l’acqua",495,94,CREAM)],[("o aspettato aiuto?",595,94,INK)]],4.7,0)]
def WIPE(c,y):
    for k in range(7): x=k*180; c.curve_to(x+10,y-70-30*(k%2),x+150,y-80+20*(k%3),x+180,y+40+25*(k%2))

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
