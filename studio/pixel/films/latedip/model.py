"""one truth for the whole film: contraction and fetal heart rate against paper time (seconds; 0 = peak of the contraction, contractions every P seconds)"""
import numpy as np
P=130.;HW=30.                                    # 4 to 5 contractions in ten minutes at most; each lasts 60 s
def rc(x,a,b):x=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return .5-.5*np.cos(np.pi*x)
def hill(x):
    x=np.asarray(x,float);q=(x+P/2)%P-P/2;return np.where(np.abs(q)<HW,(.5+.5*np.cos(np.pi*np.clip(q/HW,-1,1))),0.)**1.05
_r=np.random.default_rng(11);_f=_r.uniform(1/22.,1/6.5,14);_p=_r.uniform(0,6.28,14);_a=_r.uniform(.5,1.,14)
def wig(x,amp=1.35):x=np.asarray(x,float)[...,None];return amp*2.1*(np.sin(2*np.pi*_f*x+_p)*_a).sum(-1)/2.2
VAR=[(-7,50,26),(5,34,22),(-13,58,34),(1,42,28)]                # start of fall relative to the peak -13.., depth, length: each one different, all under 60 s
LON,LNA,LRE=22.,52.,90.                          # late: starts, is lowest, is back (seconds after the peak)
def dip(x,kind):
    x=np.asarray(x,float);n=np.floor((x+P/2)/P).astype(int);q=(x+P/2)%P-P/2;o=np.zeros_like(x)
    if kind=='early':return 24*hill(x)
    if kind=='late':
        for k in(0,1):y=q+k*P;o=o+27*rc(y,LON,LNA)*(1-rc(y,LNA+3,LRE))
        return o
    if kind=='var':
        for i,(c,d,l) in enumerate(VAR):
            k=(n%4)==i;y=q-c+l/2;w=rc(y,0,5)*(1-rc(y,l-8,l))*d-7*np.exp(-((y+5)/3.2)**2)-6*np.exp(-((y-l-5)/3.6)**2);o=np.where(k,w,o)
        return o
    return o
def fhr(x,kind="none",amp=1.35):return 140.+wig(x,amp)-dip(x,kind)
def oxy(x,base=.62):                             # what is left in the tank: falls while the squeeze holds the blood back, comes back slowly
    q=(np.asarray(x,float)+P/2)%P-P/2;q=np.where(q<-20,q+P,q);return base-.42*rc(q,-20,LNA)*(1-rc(q,LNA,104))
LINE=.34
if __name__=='__main__':
    x=np.arange(-60,130,.5);h=hill(x);assert x[h.argmax()]==0
    for k in('early','late'):
        d=dip(x,k);on=x[np.nonzero(d>.05*d.max())[0][0]];off=x[np.nonzero(d>.05*d.max())[0][-1]];print(k,'on',on,'low',x[d.argmax()],'back',off,'depth',d.max())
    print('squeeze',x[h>.05][0],x[h>.05][-1]);z=np.arange(-60,4*P-60,.25)
    for i in range(4):
        q=z[(z>i*P-60)&(z<i*P+60)];d=dip(q,'var');b=q[d>4];w=np.diff(b[:1]);print('var',i,'start',b[0]-i*P,'len',b[-1]-b[0],'depth',d.max(),'fall s',q[d>.9*d.max()][0]-b[0])
    q=oxy(x);print('tank crosses line at',x[(q<LINE)][0],'low at',x[q.argmin()],'healthy min',oxy(x,1.).min());w=wig(np.arange(0,600,.5));print('wiggle p-p',np.ptp(w),np.percentile(w,95)-np.percentile(w,5))
