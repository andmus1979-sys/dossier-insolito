import numpy as np,wave
from scipy.signal import butter,sosfilt
R=48000;T=26.2;n=int(R*T);t=np.arange(n)/R;g=np.random.default_rng(7)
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
A_=[(110,164.8,261.6,329.6),(87.3,130.8,220,349.2),(98,146.8,246.9,293.7),(82.4,164.8,207.7,329.6)]
for m in range(7):
    a=m*3.35
    if a<19.6:add(a,pad(A_[m%4],3.9),.30)

wv=bp(g.standard_normal(n),250,900);wv/=wv.std();wv*=.035*(1+.7*np.sin(6.28*.23*t))*(t<19.7);ch+=wv
def camp(f,dd=1.5):
    k=np.arange(int(dd*R))/R;return sum(a*np.sin(6.2832*f*m*k)*np.exp(-k*q)for m,a,q in((1,1,2.6),(2.76,.45,4.5),(5.4,.2,8)))*np.minimum(1,k*300)
def theremin(a,dd,f0,f1,v):
    k=np.arange(int(dd*R))/R;f=f0+(f1-f0)*(.5-.5*np.cos(np.pi*k/dd))+6*np.sin(6.28*5.5*k);add(a,np.sin(6.2832*np.cumsum(f)/R)*np.minimum(1,k*3)*np.minimum(1,(dd-k)*3),v,.2)
bt=60/100;x=0.;i=0
while x<19.6:
    f=A_[int(x//3.35)%4]
    if i%4==0:add(x,tum(),.36)
    add(x,camp(f[[0,2,3,2][i%4]]*4,1.1),.10,.45*(-1)**i)
    if 6.8<x<10:add(x+bt/2,pl(f[(i+1)%4]*2,.4),.22,-.3)
    i+=1;x+=bt
theremin(.5,2.4,440,660,.10);theremin(4,2.4,660,523,.08);theremin(10.6,2.4,523,698,.07)
def clic():
    k=int(.07*R);return bp(g.standard_normal(k),1500,6000)*np.exp(-np.arange(k)/500)
for a in(7.35,8.9):add(a,clic(),.5);add(a+.09,clic(),.3)
add(4.1,th(80,.5),.6);add(4.7,camp(1046,.9),.25);add(14.6,th(52,.8),.9);add(14.6,bp(g.standard_normal(5000),200,3000)*np.exp(-np.arange(5000)/1200),.25)
for a in(4.4,11.0,15.4,17.7):add(a,popp(420),.35)
add(17.0,popp(900),.22)
for a in(3.3,6.7,10,13.3,16.4,19.7,22.9):add(a,wh(.5,900),.11)
for a in(.25,3.65,7.1,13.65,16.8):add(a,popp(380),.28)
add(21.25,th(48,1.2),1.0);k=int(.12*R);add(21.25,bp(g.standard_normal(k),200,3000)*np.exp(-np.arange(k)/1500),.35)
for f in(110,220,261.6,329.6,440):add(23.3,pl(f,2.6),.26)
add(23.3,th(60,.9),.6);add(23.55,popp(600),.3);add(23.75,popp(760),.25);add(24.35,camp(1320),.2)
s=np.tanh(ch.T*1.5);s/=abs(s).max()/.89;s[-9600:]*=np.linspace(1,0,9600)[:,None]
w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((s*32767).astype('<i2').tobytes())
