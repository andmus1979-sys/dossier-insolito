import numpy as np, scipy.signal as S, scipy.io.wavfile as W, run as v
sr=48000; T=v.TOT2; KK=v.KK; n=int(T*sr); t=np.arange(n)/sr; r=np.random.default_rng(3); ST=v.ST2
def env(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
def bp(x,a,b): return S.sosfilt(S.butter(2,[a,b],'band',fs=sr,output='sos'),x)
out=np.zeros((n,2))
for ch in(0,1):
    w=r.normal(0,1,n); lo=bp(w,120,420); hi=bp(w,500,1500)
    l=.5+.3*np.sin(2*np.pi*.13*t+ch)+.2*np.sin(2*np.pi*.31*t+ch*2)
    st=env([(0,.25),(ST[2],.3),(ST[2]+1.500/KK[2],1.5),(ST[2]+3.900/KK[2],1.5),(ST[2]+5.000/KK[2],.12),(ST[3]+1.001/KK[3],.16),(ST[7],.2),(T-1,.2),(T,0)])
    out[:,ch]+=.30*st*(lo*l*1.4+hi*l*.55*np.clip(st,0,1))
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
    if not (ST[3]-2.599/KK[2]<b<ST[3]+0.300/KK[3]):
        q=np.arange(int(.35*sr))/sr; k=np.sin(2*np.pi*(48*q+6*(1-np.exp(-q*30))))*np.exp(-q/.09); add(b,k,.32); add(b+.18,k,.14)
    b+=.84
# note corde pizzicate (re minore / sol maggiore)
D=[293.7,349.2,440,523.3,440,349.2]; G=[392,493.9,587.3,784,587.3,493.9]
i=0; b=.0
while b<T-2:
    inst=ST[2]<b<ST[3]
    sc=G if (ST[7]+2.300/KK[7]<b<ST[9] or b>ST[9]+3.101/KK[9]) else D
    if not inst: add(b,note(sc[i%6],1.6,.004,.45),.055,(-1)**i*.6)
    i+=1; b+=.42
# fruscio di sabbia sulle transizioni
for s in ST[1:]:
    q=np.arange(int(.55*sr))/sr; add(s-.1,bp(r.normal(0,1,len(q)),900,4200)*np.sin(np.pi*q/.55)**2,.16)
# razzo, elicottero, acqua
q=np.arange(int(1.6*sr))/sr; add(ST[3]+1.200/KK[3],bp(r.normal(0,1,len(q)),1500,6000)*np.exp(-q/.4),.16)
q=np.arange(int(5*sr))/sr; add(ST[3]+0.101/KK[3],bp(r.normal(0,1,len(q)),60,300)*(np.maximum(0,np.sin(2*np.pi*11*q))**3)*np.exp(-((q-1.6)/.87)**2),.9)
add(ST[7]+2.400/KK[7],note(98,3,.01,1.2),.22)
out/=np.abs(out).max(); out=np.tanh(out*1.5); f=np.minimum(1,(T-t)/1.2); out*=f[:,None]
W.write("a.wav",sr,(out/np.abs(out).max()*.8*32767).astype(np.int16))
