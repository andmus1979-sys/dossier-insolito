import numpy as np,wave
from scipy.signal import butter,sosfilt
R=48000;T=22.7;n=int(R*T);t=np.arange(n)/R;g=np.random.default_rng(7)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
ch=np.zeros((2,n))
def add(t0,s,a,pan=0):
    i=int(t0*R);m=min(len(s),n-i)
    if m>0:ch[0,i:i+m]+=s[:m]*a*(1-.5*pan);ch[1,i:i+m]+=s[:m]*a*(1+.5*pan)
def pl(f,d=.7,br=.5):
    N=int(R/f);b=g.uniform(-1,1,N);b=np.convolve(b,np.ones(5)/5,'same');k=int(d*R);o=np.zeros(k);o[:N]=b
    for i in range(N,k,N):
        m=min(N,k-i);p=o[i-N:i];q=.5*(p+np.roll(p,1))*.985;o[i:i+m]=q[:m]
    return o/abs(o).max()*np.minimum(1,(k-np.arange(k))/2000)
def wh(d,c):
    k=int(d*R);q=bp(g.standard_normal(k),c*.6,c*1.6);q/=q.std();return q*np.sin(np.pi*np.arange(k)/k)**2
def popp(f=500):
    k=np.arange(int(.13*R))/R;return np.sin(6.28*(f*k+f*2.2*k*k*3))*np.exp(-k*28)
def th(f=70,d=.5):
    k=np.arange(int(d*R))/R;return np.sin(6.28*(f*k+f*.9*(1-np.exp(-k*30))/30))*np.exp(-k*8)
def gl(f0,f1,d):
    k=np.arange(int(d*R))/R;f=f0+(f1-f0)*k/d;return np.sin(6.28*np.cumsum(f)/R+2.5*np.sin(6.28*6*k)*.4)*np.sin(np.pi*k/d)**.6

def bip(f=1420,dd=.13):
    k=np.arange(int(dd*R))/R;return (np.sin(6.2832*f*k)+.25*np.sin(6.2832*2*f*k))*np.minimum(1,k*200)*np.minimum(1,(dd-k)*60)
def eco(a,s,v,p=0):
    for m in range(4):add(a+m*.24,s,v*.42**m,p*(-1)**m)
def pad(fs,dd):
    k=np.arange(int(dd*R))/R;e=np.minimum(1,k/.6)*np.minimum(1,(dd-k)/.6);return sum(np.sin(6.2832*f*(1+.0015*z)*k+z)for f in fs for z in(-1,0,1))*e/(3*len(fs))*(1+.2*np.sin(6.28*.4*k))
def tum(f=62,dd=.3):
    k=np.arange(int(dd*R))/R;return np.sin(6.2832*(f*k+f*(1-np.exp(-k*35))/35))*np.exp(-k*11)
def camp(f,dd=1.5):
    k=np.arange(int(dd*R))/R;return sum(a*np.sin(6.2832*f*m*k)*np.exp(-k*q)for m,a,q in((1,1,2.6),(2.76,.45,4.5),(5.4,.2,8)))*np.minimum(1,k*300)

A_=[(110,164.8,261.6,329.6),(87.3,130.8,220,349.2),(98,146.8,246.9,293.7),(82.4,164.8,207.7,329.6)]
bt=.388;x=2.7;i=0
while x<18.6:
    f=A_[int((x-2.7)//3.1)%4];add(x,tum(66 if i%2==0 else 92,.22),.42 if i%2==0 else .18);add(x,pl(f[[0,2,3,2][i%4]]*2,.5),.26,.4*(-1)**i);add(x+bt/2,pl(f[[2,3,1,3][i%4]]*2,.3),.13,-.3*(-1)**i);i+=1;x+=bt
add(0,pad(A_[0],2.9),.34);add(.1,gl(900,300,.5),.12)
for m,f in enumerate((440,523,659)):add(.5+m*.14,camp(f*2,.8),.10)
for a in(.38,.78):add(a,popp(420),.35)
for a in(2.75,5.55,8.55,11.85,15.05,18.6):add(a,wh(.4,1000),.12)
for a in(3.1,5.9,8.9,12.2,10.45,14.3,15.35):add(a,popp(520),.28)
add(3.0,gl(900,520,1.6),.12,.3);add(6.05,gl(260,620,.9),.16,-.3)
for a in(9.5,9.9,10.3,13.1,13.85):add(a,th(62,.5),.75);add(a,bp(g.standard_normal(4000),200,3000)*np.exp(-np.arange(4000)/900),.22)
for f in(110,220,277.2,329.6,440):add(18.7,pl(f,1.9),.2)
for a in(18.95,19.15,19.25,19.4):add(a,popp(600),.24)
add(20.43,popp(900),.5);add(20.43,th(90,.3),.4)
for m,f in enumerate((440,554.4,659.3,880)):add(20.5+m*.09,camp(f*2,1.6),.2,.3*(-1)**m);add(20.5,pl(f,2.1),.22)
for i in range(9):add(15.55+i*.06,popp(500+i*45),.16,.4*(-1)**i)
add(16.5,wh(.35,1500),.12)
for i in range(4):add(16.8+i*.16,popp(620+i*80),.24)
s=np.tanh(ch.T*1.5);s/=abs(s).max()/.89;s[-9600:]*=np.linspace(1,0,9600)[:,None]
w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((s*32767).astype('<i2').tobytes())
