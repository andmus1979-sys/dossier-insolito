import numpy as np,wave
from scipy.signal import butter,sosfilt
R=48000;T=21.4;n=int(R*T);t=np.arange(n)/R;g=np.random.default_rng(7)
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
bt=.388;x=0.0;i=0
while x<13.0:
    f=A_[int(x//3.3)%4];add(x,tum(66 if i%2==0 else 92,.22),.42 if i%2==0 else .18);add(x,pl(f[[0,2,3,2][i%4]]*2,.5),.24,.4*(-1)**i);i+=1;x+=bt
add(0.05,th(55,.7),.9);add(0.05,bp(g.standard_normal(5000),200,3000)*np.exp(-np.arange(5000)/1200),.3)
add(.9,popp(600),.3);add(1.4,camp(1046,.9),.22)
for a in(3.2,6.5,9.8,13.0):add(a,wh(.4,1000),.12)
add(3.6,th(80,.5),.6);add(3.9,camp(880,.8),.2)
add(7.1,popp(1500),.35);add(7.15,th(120,.12),.3)
for k in range(14):add(11.3+k*.12+0.03*((k*7)%3),bp(g.standard_normal(600),2000,8000)*np.exp(-np.arange(600)/90),.35)
add(11.1,th(62,.6),.8);add(11.1,bp(g.standard_normal(4000),200,3000)*np.exp(-np.arange(4000)/900),.25)
add(13.2,pad((65.4,98,155.6,196),3.4),.36)
for a in(13.5,13.7):add(a,th(50,.7),.6)
add(14.9,popp(700),.3)
add(16.6,wh(.5,800),.14);add(16.7,pad((73.4,110,146.8,174.6),4.6),.32)
for k in range(10):add(16.8+k*.45,popp(1200),.05)
add(17.6,gl(500,700,1.6),.1);add(18.8,popp(900),.45);add(18.85,th(90,.3),.35)
for m,f in enumerate((440,554.4,659.3,880)):add(18.9+m*.09,camp(f*2,1.6),.18,.3*(-1)**m)
s=np.tanh(ch.T*1.5);s/=abs(s).max()/.89;s[-9600:]*=np.linspace(1,0,9600)[:,None]
w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((s*32767).astype('<i2').tobytes())
