import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;import film4 as G;R=G.R;D=G.DUR;N=int(D*sr);v,_=sf.read('vo4.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];rng=np.random.default_rng(3);fx=np.zeros((N,2));A=np.zeros((N,2))
T=lambda d:np.arange(int(d*sr))/sr;bp=lambda a,l,h:sosfilt(butter(2,[l,h],'band',fs=sr,output='sos'),a)
def add(t,a,g,p=0.,b=fx,raw=0):
    if not raw:
        t=G.new(t)
        if t is None:return
    i=int(max(0,t)*sr);a=a[:max(0,N-i)];b[i:i+len(a),0]+=a*g*min(1,1-p);b[i:i+len(a),1]+=a*g*min(1,1+p)
def rev(a,d=.5,m=.25):
    n=int(d*sr);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/sr*9);ir/=np.sqrt((ir**2).sum());w=np.fft.irfft(np.fft.rfft(a,len(a)+n)*np.fft.rfft(ir,len(a)+n));return np.pad(a,(0,n))+m*w[:len(a)+n]
def whoosh(d=.4,l=300,h=3500,up=1):t=T(d);n=rng.standard_normal(len(t));k=t/d if up else 1-t/d;return (bp(n,l,1200)*(1-k)+bp(n,1200,h)*k)*np.sin(np.pi*t/d)**2
def key():t=T(.022);return bp(rng.standard_normal(len(t)),1800,6000)*np.exp(-t*220)
def snap():t=T(.05);return bp(rng.standard_normal(len(t)),700,3000)*np.exp(-t*90)
def beep(f=960,d=.1):t=T(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t,d-t)*250)
def drop(f=500):t=T(.13);return np.sin(2*np.pi*(f*t+1900*t*t))*np.exp(-t*24)*np.minimum(1,t*400)
def ting(fs=(880,1320)):t=T(.8);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(6+i*2)) for i,f in enumerate(fs))/len(fs)
def thud():t=T(.16);return np.sin(2*np.pi*(150*t-180*t*t))*np.exp(-t*26)+.3*bp(rng.standard_normal(len(t)),200,900)*np.exp(-t*50)
def shimmer(d=.32):t=T(d);x=rng.standard_normal(len(t));return np.repeat(x[::14],14)[:len(t)]*np.sin(np.pi*t/d)**2
def servo(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*(180+25*np.sin(2*np.pi*3*t))*t)),300,1400)*np.minimum(1,np.minimum(t,d-t)*12)
# labels type-on
import re
for m in re.finditer(r"label\(v,t,([\d.]+),([\d.]+),'([^']*)','([^']*)'",open('film3.py').read().replace("(v,t,.12","(v,t,6.29")):
    a=float(m[1]);n=len(m[3])+len(m[4])//2;add(a,snap(),.32,-.2)
    for i in range(0,min(n,26),2):add(a+.12+i/52,key(),.13+.04*rng.random(),-.3+.02*i)
for c in(11.55,22.8,24.6,25.75,30.5,32.0,37.05,50.3,52.2):add(c-.2,whoosh(.4),.34);add(c-.12,shimmer(.28),.035)
add(2.1,whoosh(.5,300,2200),.14);add(3.9,whoosh(.5,300,2200),.14);add(6.3,whoosh(.5),.2);add(10.95,whoosh(.65,400,6000),.4)
# monitor beeps
for t in np.arange(.55,4.9,.588):add(t,beep(),.05,.2)
t=T(1.);0 and add(4.95,np.sin(2*np.pi*740*t)*(np.sin(2*np.pi*6*t)>0)*np.minimum(1,(1-t)*20),.05,.2)
add(6.8,ting((660,990)),.10);
for i in range(9):add(10.2+i*.08,beep(500+rng.integers(900),.035),.05)
for i in range(3):add(11.0+i*.12,beep(1400,.04),.07)
for i in range(6):add(12.9+i*.35,rev(drop(420+60*(i%4))),.09,-.4+.16*i)
add(15.5,rev(ting((988,1482))),.16);add(15.7,servo(1.5),.05);add(17.42,whoosh(.5,300,2500,0),.22);add(17.8,rev(ting((440,466))),.09)
for i in range(16):add(20.45+i*.12,rev(drop(380+35*(i*5%8)),.3),.14,.45)
for i in range(18):add(23.0+i*.14,drop(620+40*(i*3%7)),.09,(-1)**i*.5)
for i in range(6):t=T(.25);add(24.7+i*.17,bp(rng.standard_normal(len(t)),900,3500)*np.sin(np.pi*t/.25)**2,.06)
add(28.0,rev(whoosh(.8,250,1500,0),.8,.6),.3);add(28.65,rev(ting((392,415)),.9,.5),.10)
add(30.7,snap(),.6);add(30.75,servo(1.2),.12);add(32.4,rev(ting((988,1482))),.16);add(32.5,servo(2.9),.075,-.2)
for i in range(4):add(33.4+i*.42,rev(whoosh(.35,500,3000)),.18,-.3);add(33.75+i*.42,rev(drop(300)),.2,-.3)
for i in range(7):add(33.3+i*.36,beep(1000-i*85,.07),.075)
for i in range(5):add(35.8+i*.24,beep(1180,.09),.09)
for t in(37.12,37.36):add(t,thud(),.42);add(t+.09,thud(),.2)
for i in range(13):add(37.55+i*.1+rng.uniform(0,.03),thud(),.16+.1*rng.random())
t=T(1.25);add(37.5,np.sin(2*np.pi*880*t)*(.6+.4*np.sin(2*np.pi*9*t))*np.minimum(1,(t[-1]-t)*15),.055)
t=T(.75);n=rng.standard_normal(len(t));ph=2*np.pi*np.cumsum(500+900*(t/.75)+160*np.sin(2*np.pi*14*t))/sr;add(G.B_/R-.3,(bp(n,900,5000)*.6+np.sin(ph)*.25)*np.sin(np.pi*t/.75)**.6,.13,raw=1)
k0=G.K0/R
def typ(t0,n):
    add(t0,snap(),.32,raw=1)
    for i in range(0,n,2):add(t0+.12+i/52,key(),.15,raw=1)
add(k0,whoosh(.35),.25,raw=1);typ(k0+.08,18)
for d in(1.12,1.3):add(k0+d/R,whoosh(.16,900,6000),.5,raw=1);add(k0+d/R+.06,snap(),.9,raw=1);add(k0+d/R+.06,thud(),.4,raw=1)
add(k0+1.2/R,beep(196,.22),.12,raw=1);add(G.K1/R-.12,whoosh(.3),.25,raw=1)
# hook
add(.02,thud(),.4,raw=1);add(.12,thud(),.2,raw=1);add(.36,rev(thud(),.4,.5),.6,raw=1);add(.3,whoosh(.35,400,5000),.3,raw=1);typ(.55,20)
for i in range(13):add(.5+i*.115+rng.uniform(0,.03),thud(),.15+.09*rng.random(),raw=1)
t=T(1.6);add(.46,np.sin(2*np.pi*880*t)*(.6+.4*np.sin(2*np.pi*9*t))*np.minimum(1,(t[-1]-t)*15)*np.minimum(1,t*40),.045,raw=1)
for a,f in((40.35,(784,1175)),(41.35,(880,1320)),(46.1,(784,988,1175)),(47.8,(988,1319,1568))):add(a,rev(ting(f)),.14)
for i in range(18):add(40.5+i*.55,drop(700+(i%3)*60),.05,.4)
add(42.45,beep(420,.14),.10);add(44.6,beep(330,.12),.13);add(44.78,beep(330,.12),.13)
for i in range(4):add(45.95+i*.3,beep(620+i*110,.05),.08)
add(47.75,snap(),.6);add(47.8,servo(2.3),.07)
for t in np.arange(50.45,52.2,.588):add(t,thud(),.34);add(t+.02,beep(),.045)
add(52.4,rev(ting((784,1175))),.13);add(53.55,whoosh(.7,300,2500),.16)
for t in np.arange(G.K1/R+(52.25-40.15)/R,D-.1,.588):add(t,thud(),.3,raw=1)
# ambience: room air vs fluid
q=np.arange(N)/sr;fl=np.zeros(N)
for a,b in((G.D_/R,G.new(30.5)),(G.new(32),G.K0/R)):fl+=np.clip((q-a)*6,0,1)*np.clip((b-q)*6,0,1)
nz=rng.standard_normal(N);A[:,0]+=bp(nz,220,700)*.010*(1-fl)+bp(nz,250,800)*.026*fl*(.7+.3*np.sin(2*np.pi*1.5*q));A[:,1]+=bp(np.roll(nz,900),220,700)*.010*(1-fl)+bp(np.roll(nz,1300),250,800)*.026*fl*(.7+.3*np.sin(2*np.pi*1.5*q+.4))
e=np.convolve(np.abs(v),np.ones(3600)/3600,'same');dk=1-.45*np.clip(e/.07,0,1);v=v/np.abs(v).max()*.8
m=v[:,None]+fx*dk[:,None]*.9+A;m/=max(1,np.abs(m).max()/.95);sf.write('mix4.wav',m,sr)
