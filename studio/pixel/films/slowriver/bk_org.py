"""from the front at true scale: two real kidneys, two thin tubes, bladder, womb (small -> grown), pelvis and spine as pale terrain"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowriver')
from geo import *
import pickle,time;t0=time.time();A_=HERE_='/home/claude/px/vid/slowriver/a/'
from scipy.interpolate import CubicSpline
ss1=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def spl(p,n=90):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def tube(P,r,n=16):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
KID=hx('240a14 4a121e 76202a a0362e c25038 da704a ee9468 f8b890 fed8bc fff0e2 ffffff');URP=hx('3a1a14 6a3426 96543c be7a58 dca078 eec098 f8dab8 feeed8 fffaee ffffff ffffff');BLD=hx('220a2a 421646 662664 8c3c80 ae5898 c87aae dc9cc2 ecbed6 f8dce8 fff2f6 ffffff')
UTR=hx('30061a 580c2a 86183c b02c50 d04a68 e67084 f49aa4 fcc0c2 fee0dc fff4f0 ffffff');TER=hx('0a2622 0e302a 143c34 1a4a3e 22584a 2c6858 387a68 488c7a 5c9e8c 74b2a0 94c8b8')
# uterus: from its true place and size to grown
U0=np.concatenate([np.asarray(m.vertices) for n,m in O._load('uterus')]);cv=np.concatenate([np.asarray(m.vertices) for n,m in O._load('uterus') if 'cervix' in n]).mean(0);fu=np.concatenate([np.asarray(m.vertices) for n,m in O._load('uterus') if 'fundus' in n]).mean(0)
ax=fu-cv;L0=np.linalg.norm(ax);ax/=L0;print('uterus axis',ax,L0,'cervix',cv)
sx=np.cross(ax,[0,0,1.]);sx/=np.linalg.norm(sx);sx*=np.sign(sx[0]);dz=np.cross(sx,ax)
_a=(U0-cv)@ax;_r=np.hypot((U0-cv)@sx,(U0-cv)@dz);T0,T1=_a.min(),_a.max();_bn=np.linspace(T0,T1,26);_ix=np.clip(np.digitize(_a,_bn)-1,0,24)
_ca=np.array([np.median(np.c_[(U0-cv)@sx,(U0-cv)@dz][_ix==i],0) if (_ix==i).any() else [0,0] for i in range(25)]);_bc=(_bn[1:]+_bn[:-1])/2
_ca=gaussian_filter(_ca,(1.5,0))
def womb(g):
    """g 0..1; the long axis swings upright, the body swells into an egg, the neck stays; every point keeps its place on the real surface"""
    up=np.array([0,1.,.16]);up/=np.linalg.norm(up);s2=np.array([1.,0,0]);d2=np.cross(s2,up)
    def f(v):
        q=np.asarray(v)-cv;a=q@ax;b=q@sx;c=q@dz;u=np.clip((a-T0)/(T1-T0),0,1);c0=np.stack([np.interp(a,_bc,_ca[:,i]) for i in(0,1)],1);b1,c1=b-c0[:,0],c-c0[:,1];ph=np.arctan2(c1/.80,b1/1.15);rr=np.hypot(b1,c1);
        S0=np.array([lp(-.006,.0,g),.020,-.052])+np.outer(a*(1+.4*g),up)+np.outer(b,s2)+np.outer(c,d2)
        w=np.clip(rr/(.35*_r.max()),0,1)**.35;th=np.pi*(1-u);z=.5-.5*np.cos(np.pi*(1-u)*1.0);hh=u;R=.060*np.sqrt(np.clip(1-((hh-.60)/np.where(hh>.60,.40,.62))**2,0,1));R=np.maximum(R,.016*(hh<.55));e=np.array([0,.020,-.040])+np.outer(hh*.172,up)+np.outer(.030*ss1(hh,.1,.6),[0,0,1.])+np.outer(R*np.cos(ph)*w,s2)+np.outer(R*np.sin(ph)*w,d2)
        k=ss1(g,0,1.);return S0*(1-k)+e*k
    return f
def ureter(side,rl=0.,g=0.):
    """rl relaxed 0..1, g womb 0..1"""
    if side=='L':P=[(.060,.302,-.022),(.049,.288,-.012),(.044,.25,-.006),(.039,.20,.002),(.040,.150,-.002),(.049,.105,-.022),(.050,.062,-.034),(.024,.036,-.012)]
    else:P=[(-.054,.290,-.002),(-.046,.276,.002),(-.041,.24,.004),(-.037,.20,.006),(-.038,.150,.0),(-.049,.105,-.022),(-.050,.062,-.034),(-.024,.036,-.012)]
    P=spl(P,120);y=P[:,1];s=1 if side=='L' else -1
    bow=np.exp(-((y-.100)/.040)**2)*(.013*g);P[:,0]+=s*bow;wig=rl*.0045*np.sin((y-.10)*62)*ss1(y,.10,.15)*ss1(y,.29,.25);P[:,0]+=s*wig
    r=.0029+0*y;ab=ss1(y,.098,.125);w=(.0042 if side=='R' else .0033);r=r+rl*(.0016+w*ab*(.35+.65*g))
    pin=np.exp(-((y-.098)/.012)**2)*g*(.62 if side=='R' else .45);r=r*(1-pin);r=r+.0055*(1+.35*rl*g)*ss1(y,.276,.300)
    return P,r
import re as _re
CF=dict(cen=(.004,.178,0),ext=.455,yaw=0,pitch=0,aol=.03)
def vert(y):
    m=O.trimesh.creation.cylinder(radius=.0235,height=.026,sections=30) if hasattr(O,'trimesh') else trimesh.creation.cylinder(radius=.0235,height=.026,sections=30);v=np.asarray(m.vertices)[:,[0,2,1]]*[1.05,1,.85];v[:,0]*=1+.10*(np.abs(v[:,1])/.013)**2;p=[trimesh.Trimesh(v+[0,y,-.075],m.faces[:,::-1],process=False)]
    for s in(1,-1):p.append(tube(spl([(s*.016,y+.002,-.082),(s*.032,y+.005,-.090),(s*.052,y+.007,-.092)],12),np.linspace(.0065,.0035,12),10))
    return cat(*p)
def disc(y):
    m=trimesh.creation.cylinder(radius=.0222,height=.010,sections=30);v=np.asarray(m.vertices)[:,[0,2,1]]*[1.05,1,.85];return trimesh.Trimesh(v+[0,y,-.077],m.faces[:,::-1],process=False)
O._C['spn']=[('spn',cat(*[vert(y) for y in np.arange(.150,.46,.0335)]+[disc(y) for y in np.arange(.16675,.44,.0335)]))]
def shot(rl,g,w=300,h=520,aon=16,back=False,**k):
    A,ra=ureter('L',rl,g);B,rb_=ureter('R',rl,g);O._C['ul']=[('ul',tube(A,ra))];O._C['ur']=[('ur',tube(B,rb_))];c=dict(CF,**k);wf=womb(g)
    d=sprite([('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe'),('ul','.',URP,'tube'),('ur','.',URP,'tube'),('bladder','.',BLD,'lobe'),('uterus','.',UTR,'lobe',wf)],w,h,aon=aon,**c)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o=dict(im=d['im'],m=d['m'],s=d['view']['s']);o['wb']=np.char.startswith(p,'VH_F');o['bl']=np.isin(p,[n for n in d['names'] if 'bladder' in n or 'ureteral' in n]);o['kd']=np.char.find(p,'capsule')>=0
    for n,P,r in(('L',A,ra),('R',B,rb_)):x,y=d['pix'](P);xi,yi=np.clip(x.round().astype(int),0,w-1),np.clip(y.round().astype(int),0,h-1);o['u'+n]=np.stack([x,y,r*d['view']['s'],(p[yi,xi]==('ul' if n=='L' else 'ur')).astype(float)],1)
    print(rl,g,round(time.time()-t0,1),flush=True);return o
def terr(w=300,h=520,aon=12,**k):
    d=sprite([('spn','.',TER,'bone'),('pelvis','compact|sacrum|coccyx',TER,'bone')],w,h,aon=aon,**dict(CF,**k),outline=(6,24,22));return dict(im=d['im'],m=d['m'])
if __name__=='__main__':
    if 'q' in sys.argv:o=dict(ter=terr(aon=4),n=shot(0,0,aon=5),r=shot(1,0,aon=5),g=shot(1,1,aon=5))
    else:
        o=dict(ter=terr(),rel=[shot(r,0) for r in(0,.25,.5,.75,1)],gro=[shot(1,g) for g in np.linspace(0,1,9)]);o['terB']=terr(600,1040);o['big']=shot(0,0,600,1040);o['bigR']=shot(1,1,600,1040);pickle.dump(o,open(A_+'org.pkl','wb'));o['n'],o['r'],o['g']=o['rel'][0],o['rel'][4],o['gro'][8]
    L=[]
    for k in 'nrg':
        a=np.zeros((520,300,3),np.uint8)+np.array([10,34,32],np.uint8);t=o['ter'];a[t['m']]=t['im'][t['m']];d=o[k];a[d['m']]=d['im'][d['m']];L.append(a)
    cv2.imwrite('/home/claude/px/vid/slowriver/t/org.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
