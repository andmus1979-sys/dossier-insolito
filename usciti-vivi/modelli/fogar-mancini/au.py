import numpy as np, scipy.signal as S, scipy.io.wavfile as W, run as v
sr=48000; T=v.TOT2; KK=v.KK; n=int(T*sr); t=np.arange(n)/sr; r=np.random.default_rng(3); ST=v.ST2
def env(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
def bp(x,a,b): return S.sosfilt(S.butter(2,[a,b],'band',fs=sr,output='sos'),x)
out=np.zeros((n,2))
for ch in(0,1):
    n1=r.normal(0,1,n); wv=bp(n1,120,900); hiss=bp(r.normal(0,1,n),900,4200)
    l=(.5+.5*np.sin(2*np.pi*.23*t+ch*.8))**2; l2=(.5+.5*np.sin(2*np.pi*.31*t+1.7+ch))**3
    e1=env([(0,.8),(ST[2],.8),(ST[2]+1.1,1.2),(ST[3],1.2),(ST[4],.55),(ST[5]-.1,.6),(ST[5]+.2,1.7),(ST[6]-.1,1.6),(ST[6]+.3,.45),(ST[7],.8),(ST[8],.3),(ST[9],.4),(ST[10],.8),(T,.6)])
    out[:,ch]+=.26*e1*(wv*(.35+l)+hiss*.35*(.15+l2))
    out[:,ch]+=bp(r.normal(0,1,n),1200,6500)*.12*env([(0,0),(ST[5],0),(ST[5]+.2,1),(ST[6]-.1,1),(ST[6]+.2,0),(T,0)])
def add(t0,x,g=1,pan=0):
    i=int(t0*sr); x=x[:max(0,n-i)]; out[i:i+len(x),0]+=x*g*(1-pan*.5); out[i:i+len(x),1]+=x*g*(1+pan*.5)
def note(f,d,a=.01,dec=1.,h=(1,.4,.15)):
    q=np.arange(int(d*sr))/sr; return sum(k*np.sin(2*np.pi*f*(i+1)*q) for i,k in enumerate(h))*np.minimum(1,q/a)*np.exp(-q/dec)*np.minimum(1,(d-q)/.05)
def pad(f,t0,t1,g):
    d=t1-t0; q=np.arange(int(d*sr))/sr; e=np.minimum(1,q/1.2)*np.minimum(1,(d-q)/1.2)
    x=sum(np.sin(2*np.pi*f*m*q*(1+dt)+p)*k for m,k in((1,1),(2,.35),(3,.12)) for dt,p in((.0015,0),(-.0015,1))); add(t0,x*e,g)
A=ST+[T]
CH=[(0,2,(73.4,110,146.8,174.6)),(2,3,(65.4,98,130.8)),(3,4,(58.3,87.3,116.5,174.6)),(4,5,(73.4,110,164.8)),(5,6,(65.4,98,155.6)),(6,7,(87.3,130.8,174.6,220)),(7,9,(98,146.8,196,246.9,293.7)),(9,10,(73.4,110,146.8,174.6)),(10,11,(98,146.8,196,246.9))]
for a,b,f in CH:
    for x in f: pad(x,max(0,A[a]-.5),min(T,A[b]+.7),.035)
# battito: passi/cuore, 90 bpm
b=0
while b<T-2.5:
    if not (ST[2]+1.0<b<ST[3]+.3 or ST[8]<b<ST[9]):
        q=np.arange(int(.35*sr))/sr; k=np.sin(2*np.pi*(48*q+6*(1-np.exp(-q*30))))*np.exp(-q/.09); add(b,k,.32); add(b+.18,k,.14)
    b+=.84
# note corde pizzicate (re minore / sol maggiore)
D=[293.7,349.2,440,523.3,440,349.2]; G=[392,493.9,587.3,784,587.3,493.9]
i=0; b=.0
while b<T-2:
    inst=ST[2]+1<b<ST[3]
    sc=G if (ST[7]<b<ST[8] or b>ST[10]) else D
    if not inst: add(b,note(sc[i%6],1.6,.004,.45),.055,(-1)**i*.6)
    i+=1; b+=.42
for s in ST[1:]:
    q=np.arange(int(.6*sr))/sr; add(s-.12,bp(r.normal(0,1,len(q)),500,3800)*np.sin(np.pi*q/.6)**2,.22)
q=np.arange(int(2.2*sr))/sr; add(ST[2]+1.15,np.sin(2*np.pi*(38*q+7*(1-np.exp(-q*18))))*np.exp(-q/.4)*1.1+bp(r.normal(0,1,len(q)),150,2600)*np.exp(-q/.13),.85)
for k,(a0,f0) in enumerate(((.1,640),(.75,900),(2.0,560))):
    q=np.arange(int(.9*sr))/sr; add(ST[2]+a0,np.sin(2*np.pi*(f0*q+90*np.sin(q*3.2)))*np.sin(np.pi*q/.9)**2,.045,(-1)**k*.7)
for k in range(9): add(ST[3]+.3+k*.24,note(230+60*(k%4),.18,.01,.05,(1,)),.05,(-1)**k*.5)
q=np.arange(int(2.6*sr))/sr; add(ST[7]+.5,sum(np.sin(2*np.pi*f0*q)*g for f0,g in((87.3,1),(130.8,.8),(174.6,.5),(261.6,.2)))*np.minimum(1,q/.12)*np.minimum(1,(2.6-q)/.7),.13)
add(ST[8]+.2,note(146.8,3,.01,1.4),.16)
out/=np.abs(out).max(); out=np.tanh(out*1.5); f=np.minimum(1,(T-t)/1.2); out*=f[:,None]
W.write("a.wav",sr,(out/np.abs(out).max()*.8*32767).astype(np.int16))
