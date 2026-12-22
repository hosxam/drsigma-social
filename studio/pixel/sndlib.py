import json,sys,re,subprocess
NM=None
def load(nm,film):
    g=globals();g['NM']=nm;exec(HEAD,g);labels(film)
HEAD=r'''import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;D=json.load(open(f'q_{NM}.json'))['dur'];C=json.load(open(f'q_{NM}.json'))['c'];N=int(D*sr);v,_=sf.read(f'/home/claude/tts/vo_{NM}.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];rng=np.random.default_rng(3);fx=np.zeros((N,2));A=np.zeros((N,2))
T=lambda d:np.arange(int(d*sr))/sr;bp=lambda a,l,h:sosfilt(butter(2,[l,h],'band',fs=sr,output='sos'),a)
def add(t,a,g,p=0.,b=fx):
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
'''

def labels(film):
    # record label times by running the real frames' label() calls once
    import importlib;m=(sys.path.insert(0,f'/home/claude/px/vid/{NM}'),importlib.import_module(film))[1];seen={}
    import film3
    def rec(v,t,a,b,s1,s2,*r):
        if a<=t<=b:seen[(round(a,3),s1,s2)]=1
    m.label=rec;m.LB.__globals__['label']=rec
    for i in range(0,int(D*10)):m.frame(i/10)
    for (a,s1,s2) in seen:
        n=len(s1)+len(s2)//2;add(a,snap(),.30,-.2)
        for i in range(0,min(n,26),2):add(a+.12+i/52,key(),.12+.04*rng.random(),-.3+.02*i)
def cut(t):add(t-.2,whoosh(.4),.30);add(t-.12,shimmer(.28),.035)
def zap():t=T(.5);n=rng.standard_normal(len(t));return (np.sign(np.sin(2*np.pi*(95+20*np.sin(40*t))*t))*.35*np.exp(-t*11)+bp(n,1500,9000)*np.exp(-t*16)*1.1+np.sin(2*np.pi*(70*t-40*t*t))*np.exp(-t*12)*.9)
def tone_(f,d):t=T(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t,d-t)*30)
def breath(d=1.,up=1):t=T(d);n=rng.standard_normal(len(t));return bp(n,500,2600)*np.sin(np.pi*t/d)**1.5
def hiss(d):t=T(d);return bp(rng.standard_normal(len(t)),2500,8000)*np.minimum(1,np.minimum(t*3,(d-t)*3))
def done(out,wet=()):
    q=np.arange(N)/sr;fl=np.zeros(N)
    for a,b in wet:fl+=np.clip((q-a)*6,0,1)*np.clip((b-q)*6,0,1)
    nz=rng.standard_normal(N);A[:,0]+=bp(nz,220,700)*.010*(1-fl)+bp(nz,250,800)*.026*fl*(.7+.3*np.sin(2*np.pi*1.5*q));A[:,1]+=bp(np.roll(nz,900),220,700)*.010*(1-fl)+bp(np.roll(nz,1300),250,800)*.026*fl*(.7+.3*np.sin(2*np.pi*1.5*q+.4))
    e=np.convolve(np.abs(v),np.ones(3600)/3600,'same');dk=1-.45*np.clip(e/.07,0,1);w=v/np.abs(v).max()*.8;m=w[:,None]+fx*dk[:,None]*.9+A;m/=max(1,np.abs(m).max()/.95);sf.write(f'mx_{NM}.wav',m,sr);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'mx_{NM}.wav','-af','loudnorm=I=-14:TP=-1.5','-ar','48000',out],check=True)
