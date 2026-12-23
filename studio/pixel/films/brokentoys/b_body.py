import sys;sys.path.insert(0,'/home/claude/px/vid/brokentoys')
from boy import *
sys.path.insert(0,'/home/claude/px/vid/brokentoys');import boy,cot,kid as K,time
import legs                                   # ankle bumps, child sized legs
K.WHO='girl'
PAL.update({HOOD:hx('4a2404 7a4208 b0660e dc8c1c f6b338 fcd05e fee49a fff6d6'),HTR:hx('0a2c34 125058 1e7a80 36a29e 62c4b8 98dece ccf0e4 f0fcf6'),SHO:hx('0a2c34 104650 1a666c 2e8a88 50aca2 7eccbe b2e6d8 e2f8f0')})
PAL[HAIR]=hx('080406 120a0c 221214 36201e 50302a 70483a 966a52')
PAL[SK]=PAL[SK]*.75+hx('5a3226 8a4a38 b87258 d89878 eeb896 f8d0b0 fde2c8 fff0dc fffaf0')*.25
def hb(V):
    m=K.hairmesh(V);o=[m]
    for s in(1,-1):
        for c,r in(((.66,8.36,.02),(.15,.17,.17)),((.86,8.62,.0),(.34,.33,.33))):e=trimesh.creation.icosphere(3);o.append(trimesh.Trimesh(e.vertices*np.array(r)+np.array(c)*[s,1,1],e.faces,process=False))
    return trimesh.util.concatenate(o)
boy.hairb=hb
import tod
_sc=boy.scb
def scb(b,l=1.,r=1.):
    s=b.split('.')[0]
    if s.startswith('upperleg'):l_,r_=.60,.70
    elif s.startswith('lowerleg'):l_,r_=.62,.74
    elif s.startswith('upperarm'):l_,r_=.66,.70
    elif s.startswith('lowerarm'):l_,r_=.68,.74
    elif s.startswith(('spine','root')):return np.diag([.80,.74,.84])
    elif s.startswith(('foot','toe','wrist','metac','finger')):return np.eye(3)*.72
    else:return _sc(b,l,r)
    d=DIRS[b][:,None];return r_*np.eye(3)+(l_-r_)*(d@d.T)
boy.scb=scb;boy.HSC=tod.HSC=1.22
KN=None
def femur(I,sd='L'):
    global KN
    if KN is None:KN={k:v for k,v in __import__('organ').load('hra/knee.glb')}
    m=KN['VH_M_femur_L'];v=np.asarray(m.vertices);v=v-[(.07+.181)/2,.0,-.016];hc=np.array([.095-.1255,.030,.0]);kc=np.array([.142-.1255,-.405,.0])   # head centre, knee centre
    a,b=I['HD']['upperleg01.'+sd],I['HD']['lowerleg01.'+sd];s=np.linalg.norm(b-a)/np.linalg.norm(kc-hc);R=align(kc-hc,b-a);q=(v-hc)*s*np.array([1.15,1,1.15]);q=q@R.T+a
    if sd=='R':pass
    return q,np.asarray(m.faces),s
P=dict(STAND);P.update(ulL=(.055,-1,.02),llL=(.0,-1,-.04),ulR=(-.055,-1,.02),llR=(.0,-1,-.04))
if __name__=='__main__':
    sys.path.insert(0,'/home/claude/px/mesh');q=len(sys.argv)>1;A_=6 if q else 14;t=time.time();o={};fr=[]
    R=rot(-16,4);c=(0,1.75,0);SC_=36
    for i,l in enumerate((0.,1.)):
        S,I=kid(P,lid=l,smile=.35);d,_=shotB(S,SC_,c,R=R,aon=A_,lid=l,smile=.35);o['st%d'%i]=rgb(d);print(time.time()-t,flush=True)
    v,f,s=femur(I);S2=Scene();S2.add(v*[1,-1,1],f,np.c_[v,np.zeros(len(v))],1);setdim(300,520);b=S2.cast(R=R,c=(c[0],-c[1],c[2]),w=300,h=520,aon=A_,aol=SC_,scale=SC_);o['fem']=dict(m=b['m'],v=light(b['N'],b['ao'],None,.2,.2,.6).astype(np.float32))
    # lower legs close, shorts at the top
    SL=88;S,I=kid(P,parts='legs',ln=2);kn=I['HD']['lowerleg01.L'];cl=(0,kn[1]-1.2,0);RL=rot(-10,6);d,qq=shotB(S,SL,cl,R=RL,aon=A_);a=rgb(d);a['x']=qq['A'][...,0].astype(np.float16);a['y']=qq['A'][...,1].astype(np.float16);a['part']=qq['part'].astype(np.int8);o['legs']=a;print('y',a['y'][qq['part']==9].min(),a['y'][qq['part']==9].max(),time.time()-t)
    if not q:pickle.dump(o,open('/home/claude/px/vid/brokentoys/a/body.pkl','wb'))
    r=[]
    for k in('st0','legs'):x=o[k]['im'].copy();x[~o[k]['m']]=(70,120,125);r.append(x)
    x=r[0].copy()//3;k=o['fem']['m'];x[k]=(o['fem']['v'][k][:,None]*np.array([255,240,200])).clip(0,255);r.append(x.astype(np.uint8));cv2.imwrite('/home/claude/px/vid/brokentoys/p2.png',cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
