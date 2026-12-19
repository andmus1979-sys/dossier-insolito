import sys,os; N=sys.argv[1]; os.environ['UV']=N
import numpy as np, scipy.signal as S, scipy.io.wavfile as W, run
A_=dict(run.v.AU); HK=getattr(run.v,'HOOK',0)
if HK:
    for k in('maj','still','sea'):
        if k in A_: A_[k]=tuple(i+1 for i in A_[k])
    A_['boom']=(A_['boom'][0]+1,A_['boom'][1]); A_['hits']=[(i+1,o,ty) for i,o,ty in A_['hits']]
    if 'rumble' in A_: A_['rumble']+=1
sr=48000; T=run.TOT2; n=int(T*sr); t=np.arange(n)/sr; r=np.random.default_rng(len(N)+ord(N[0])); ST=run.ST2; A=ST+[T]
def bp(x,a,b): return S.sosfilt(S.butter(2,[a,b],'band',fs=sr,output='sos'),x)
def gate(ks,f=.4):
    e=np.zeros(n)
    for k in ks: e=np.maximum(e,np.clip(np.minimum((t-A[k])/f+.5,(A[k+1]-t)/f+.5),0,1))
    return e
out=np.zeros((n,2)); amb=A_['amb']; maj=A_['maj']; still=A_['still']
for ch in(0,1):
    l=(.5+.5*np.sin(2*np.pi*.17*t+ch*.9))**2; l2=(.5+.5*np.sin(2*np.pi*.29*t+1.7+ch))**2; w=r.normal(0,1,n)
    if amb=='cave': x=bp(w,50,260)*(.35+.25*l)*1.2+bp(w,900,3000)*.05*l2
    elif amb=='hum': x=bp(w,90,420)*.4+.02*np.sin(2*np.pi*98*t)+.014*np.sin(2*np.pi*196.5*t+ch)
    else: x=(bp(w,280,900)*(.2+.8*l)+bp(w,900,2600)*.3*l2)*.9
    out[:,ch]+=.2*x
    if 'sea' in A_: s=bp(r.normal(0,1,n),150,1800); out[:,ch]+=.3*s*(.3+l)*gate(A_['sea'])
def add(t0,x,g=1,pan=0):
    i=int(t0*sr); x=x[:max(0,n-i)]; out[i:i+len(x),0]+=x*g*(1-pan*.5); out[i:i+len(x),1]+=x*g*(1+pan*.5)
def note(f,d,a=.01,dec=1.,h=(1,.4,.15)):
    q=np.arange(int(d*sr))/sr; return sum(k*np.sin(2*np.pi*f*(i+1)*q) for i,k in enumerate(h))*np.minimum(1,q/a)*np.exp(-q/dec)*np.minimum(1,(d-q)/.05)
def pad(f,t0,t1,g):
    d=t1-t0; q=np.arange(int(d*sr))/sr; e=np.minimum(1,q/1.1)*np.minimum(1,(d-q)/1.1)
    add(t0,e*sum(np.sin(2*np.pi*f*m*q*(1+dt)+p)*k for m,k in((1,1),(2,.35),(3,.12)) for dt,p in((.0015,0),(-.0015,1))),g)
tr={'m33':1.0,'a13':2**(2/12),'s16':2**(-2/12),'an72':2**(1/12),'ok13':2**(-3/12),'ada23':2**(3/12),'th18':2**(-1/12),'pl42':2**(4/12),'js85':2**(-4/12)}.get(N,1.0); mi=[(73.4,110,146.8,174.6),(58.3,87.3,116.5,174.6),(65.4,98,130.8,155.6),(73.4,110,164.8)]; ma=[(87.3,130.8,174.6,220),(98,146.8,196,246.9),(73.4,110,146.8,185)]
a=0;m=0
while a<11:
    b=min(11,a+1 if a in maj or a+1 in maj else a+2); C_=ma[m%3] if a in maj else mi[m%4]; m+=1
    for f in C_: pad(f*tr,max(0,A[a]-.5),min(T,A[b]+.7),.034)
    a=b
q=np.arange(int(.35*sr))/sr; kick=np.sin(2*np.pi*(48*q+6*(1-np.exp(-q*30))))*np.exp(-q/.09); b=0
bk,bt=A_['boom']; B=ST[bk]+bt; quiet=lambda x: B-.3<x<B+1.5 or any(A[k]<x<A[k+1] for k in still)
step={'m33':.42,'a13':.375,'s16':.46,'an72':.43,'ok13':.48,'ada23':.45,'th18':.44,'pl42':.47,'js85':.43}.get(N,.45); i=0
D=np.array([293.7,349.2,440,523.3,440,349.2])*tr; G=np.array([349.2,440,523.3,698.5,523.3,440])*tr
while b<T-2:
    if not quiet(b):
        if i%2==0: add(b,kick,.32); add(b+step*.43,kick,.13)
        g=any(A[k]<=b<A[k+1] for k in maj); add(b,note((G if g else D)[i%6],1.6,.004,.42),.055,(-1)**i*.6)
    elif i%2==0 and not(B-.3<b<B+1.5): add(b,note(D[(i//2)%6]/2,2,.01,.9),.05)
    i+=1; b+=step
for s in ST[1:]: q=np.arange(int(.6*sr))/sr; add(s-.12,bp(r.normal(0,1,len(q)),500,3800)*np.sin(np.pi*q/.6)**2,.2)
q=np.arange(int(2.6*sr))/sr; add(B,np.sin(2*np.pi*(38*q+7*(1-np.exp(-q*18))))*np.exp(-q/.45)*1.1+bp(r.normal(0,1,len(q)),90,1600)*np.exp(-q/.28),A_.get('bg',.8))
if N not in('a13','ada23'):
    for k in range(14): z=np.arange(int(.12*sr))/sr; add(B+.1+r.uniform(0,1.5),bp(r.normal(0,1,len(z)),300,2600)*np.exp(-z/.02),.5*r.uniform(.3,1),r.uniform(-1,1))
if 'rumble' in A_: d=A[A_['rumble']+1]-A[A_['rumble']]; z=np.arange(int(d*sr))/sr; add(A[A_['rumble']],bp(r.normal(0,1,len(z)),40,700)*np.minimum(1,np.maximum(0,z-.25)/.4)*np.minimum(1,(d-z)/.5),.75)
for k,o,typ in A_['hits']:
    if typ=='tap': 
        for j in range(6): z=np.arange(int(.3*sr))/sr; add(A[k]+o+j*.28,(np.sin(2*np.pi*740*z)+.6*np.sin(2*np.pi*1710*z))*np.exp(-z/.05),.16)
    if typ=='beep':
        for j in range(2): z=np.arange(int(.14*sr))/sr; add(A[k]+o+j*.9,np.sin(2*np.pi*(1318 if j else 988)*z)*np.sin(np.pi*z/.14)**.5,.05,.4-.8*j)
    if typ=='horn': z=np.arange(int(2.2*sr))/sr; add(A[k]+o,sum(np.sin(2*np.pi*f*z)*g for f,g in((98,1),(146.8,.8),(196,.5),(294,.2)))*np.minimum(1,z/.12)*np.minimum(1,(2.2-z)/.6),.12)
if HK:
    q=np.arange(int(1.6*sr))/sr; add(0,np.sin(2*np.pi*(36*q+8*(1-np.exp(-q*20))))*np.exp(-q/.5)+bp(r.normal(0,1,len(q)),80,2400)*np.exp(-q/.12)*.8,.9)
out/=np.abs(out).max(); out=np.tanh(out*1.5); out*=np.minimum(1,(T-t)/1.2)[:,None]
W.write(f"{N}.wav",sr,(out/np.abs(out).max()*.8*32767).astype(np.int16))
