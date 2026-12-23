import sys;sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from ride import *
from concurrent.futures import ProcessPoolExecutor
A=sys.argv[1:];t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def cut(d):
    ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=d['im'][a:b,c:e],m=d['m'][a:b,c:e],o=(int(c),int(a)))
def walk(p):
    """legs of a four-beat walk, phase p"""
    F=lambda q:(lambda s,l:(4+22*s,2-34*l,1,30-34*l+10*s))(math.sin(6.283*q),max(0,math.cos(6.283*q))**1.5);Hn=lambda q:(lambda s,l:(24+17*s,-42+13*s-16*l,3+15*s-22*l,34-24*l))(math.sin(6.283*q),max(0,math.cos(6.283*q))**1.5)
    return dict(fl=F(p),fr=F(p+.5),hl=Hn(p+.25),hr=Hn(p+.75))
STAND_=dict(fl=(4,2,1,34),fr=(1,0,1,32),hl=(24,-42,3,34),hr=(18,-44,-2,32))
def hparam(t):
    """walks into the picture, props to a halt with its head up as she tips, then stands quietly"""
    k=ss_(np.array(t),.05,.55);w=walk(.05+.9*min(t,.6));o={q:tuple(np.array(w[q])*(1-k)+np.array(STAND_[q])*k) for q in w};u=float(ss_(np.array(t),.08,.40)*(1-ss_(np.array(t),1.0,2.6)))
    return dict(o,neck=6+13*u-16*float(ss_(np.array(t),1.5,3.0)),head=-4+4*u-10*float(ss_(np.array(t),1.5,3.0)),bob=.012*math.sin(t*9)*(1-k),tail=1.4*math.sin(t*4.2),rein=1.,stir=(1.6*math.sin((t-.4)*7)*math.exp(-(t-.4)*1.5) if t>.4 else 0.))
def one(t):
    o,_=HS.build(**hparam(t));P=fallpose(t)
    if t>1.3:P=dict(P,waist=tuple(np.array(P['waist'])+[1.5*math.sin(t*5),0,0]))
    d=shot(turn(o)+rider(P),CF,aon=9);print(round(t,2),round(time.time()-t0),flush=True);return cut(d)
CM=camera(0,8,400,(.03,.46,0));CS=camera(0,8,620,(.11,.56,0))
UP=dict(SG)
def med(a):
    P,cam,f=a;d=shot(rider(P,hat=False,skirt=True),cam,aon=12,faces=(('fskin',f),));print('m',round(time.time()-t0),flush=True);o=dict(im=d['im'],m=d['m'],sh=tuple(float(q) for q in proj(cam,onP(P,SHP)[None])[0,:2]),ri=tuple(float(q) for q in proj(cam,onP(P,(.150,.30,.03))[None])[0,:2]));return o
def mixp_(a,b,k):
    z=lambda i,o:o if np.isscalar(o) else np.array(o,float);R={}
    for i in set(a)|set(b):
        x=a.get(i,b.get(i));sc=np.isscalar(x);u=a.get(i,0. if sc else (0,0,0));w=b.get(i,0. if sc else (0,0,0));R[i]=float(u*(1-k)+w*k) if sc else tuple(np.array(u,float)*(1-k)+np.array(w,float)*k)
    return R
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex:
        if 'fall' in A:
            T=list(np.arange(0,1.31,.05))+list(np.arange(1.4,3.3,.1));o=list(ex.map(one,T));dump('fall',dict(T=T,f=o))
        if 'med' in A:
            C=pickle.load(open(A_+'clutch.pkl','rb'));C['fiR']=-30.;C=dict(C,neck=(3,24,-12));PN=dict(brow=-1.,mouth=.38,o=.6,gaze=.0035);J=[]
            for k in(0.,.35,.7,1.):J.append((mixp_(SG,C,k),CM,dict(PN,o=1-.45*k,mouth=.1+.28*k)))
            J.append((dict(C,waist=(15,0,-3)),CM,dict(PN,o=.2,mouth=.5)));J.append((dict(C,waist=(13,0,-3),neck=(0,4,-8)),CM,dict(PN,o=1.,mouth=.15,gaze=0.)))
            J+=[(J[-1][0],CM,dict(J[-1][2],o=.1))];o=list(ex.map(med,J));dump('med',o)
        if 'arm' in A:
            B=dict(SG,neck=(0,24,-6));J=[(dict(B,shL=(-14-10*k,0,-14+42*k),elL=(-34+10*k,0,0)),CS,dict(brow=-.4,mouth=.05,o=1.,gaze=.003)) for k in np.linspace(0,1,8)];o=list(ex.map(med,J));dump('arm',o)
