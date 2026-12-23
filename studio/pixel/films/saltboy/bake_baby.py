"""our newborn: infant head mesh, green sleepsuit; pose can go limp (arms fall to the mat, legs flop, head rolls)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/saltboy')
src=open('/home/claude/px/vid/saltboy/bb_src.py').read().split("if __name__=='__main__'")[0]
src=src.replace("sm=h&(np.abs(y-my)<.011)","sm=h&(np.abs(y-my-SMI*x*x)<.011)").replace("up=.125*","up=SMI*x*x+.125*").replace("lo=-.105*","lo=SMI*x*x-.105*")
q="wr=L((1.72,5.88+.05*i,.45),(1.36,5.72,1.42));";assert q in src
src=src.replace(q,q+"el=np.array(el)*(1-LIMP)+np.array([1.42,4.72,.02])*LIMP;wr=np.array(wr)*(1-LIMP)+np.array([1.98,3.78+.12*i,.10])*LIMP;")
q="kn=L((1.22,2.62,.75),(.80,4.28,1.62))*[sd,1,1]";assert q in src
src=src.replace(q,"kn=(np.array(L((1.22,2.62,.75),(.80,4.28,1.62)))*(1-LIMP)+np.array([1.36,2.66,.42])*LIMP)*[sd,1,1]")
q="V=head(cry,lid,turn,nod,roll);";assert q in src
src=src.replace(q,q+"V[:,1]-=.26;").replace("S.add(v*fl,f,np.c_[d","S.add((v-[0,.26,0])*fl,f,np.c_[d").replace("(y>3.4)&(z>.3)","(y>3.95)&(z>.3)")
SMI=.45;LIMP=0.
exec(src)
OUT='/home/claude/px/vid/saltboy/a/'
PAL[SUIT]=hx('06281c 0c4630 146a48 1f8e60 38b07c 66cc9c 9ee4c0 d8f8e4');PAL[TRIM]=hx('6a4a1c a07a34 d0a856 ecd08a fae8b8 fffae4')
RV=[np.eye(3)];_c=Scene.cast
def cast(s,**k):k['R']=RV[0];return _c(s,**k)
Scene.cast=cast
_e=edges;EF=[1.]
def edges(P,m,th):return _e(P,m,th*EF[0])
def collar(S):
    a=np.linspace(0,2*np.pi,49);b=np.linspace(0,2*np.pi,13);A,B=np.meshgrid(a,b,indexing='ij');r=.60+.15*np.cos(B);P=np.stack([r*np.cos(A)*1.04,-(6.02+.13*np.sin(B)-.10*np.sin(A)),r*np.sin(A)*.92-.02],-1);Q=np.zeros(P.shape[:2]+(4,));Q[...,0]=P[...,0]+2.;Q[...,1]=5.77+.02*np.sin(B);Q[...,2]=P[...,2];S.grid(P,Q,1);return S
def shot(a,scale,c,view=(0,0,0),gaze=(0,0),aon=10,limp=0.,smi=.45,cry=None):
    global LIMP,SMI
    LIMP=limp;SMI=smi;EF[0]=2.6 if view[0] else 1.;RV[0]=rot(*view);d=shade(collar(scene(*a)),scale,c,gaze=gaze,aon=aon,cry=(1. if a[0]>.4 else 0.) if cry is None else cry,lid=a[1]);d.pop('cheek');return d
W_=dict(scale=50,c=(0,4.9))
if __name__=='__main__':
    if 't' in sys.argv:
        o=[shot((0,0,0),**W_,smi=1.2,aon=6),shot((0,1,0,0,0,15,-4,10),**W_,limp=1.,smi=-.15,aon=6),shot((.13,1,0,0,0,13,-2,7),92,(0,6.6),limp=1.,smi=-.15,cry=.2,aon=6)]
        L=[]
        for d in o:im=color(d['pid'],d['v']/255.,PAL);im[d['pid']==255]=(200,150,150);L.append(im)
        cv2.imwrite(OUT+'../t/b.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=2,fy=2,interpolation=0));sys.exit()
    o={}
    # well: arms up, tiny wriggle, open / half / closed eyes, small smile
    o['well']=[shot((0,l,.05,i/4,.7,3*np.sin(i/4*6.283),0,0),**W_,smi=1.2,aon=14) for i in range(4) for l in(0,1)];print('well',flush=True)
    o['going']=[shot((0,l,0,0,0,15*k,-4*k,10*k),**W_,limp=k,smi=1.2-1.5*k,aon=14) for k,l in((.2,.55),(.5,.55),(.8,1),(1.,1))];print('going',flush=True)
    o['limp']=[shot((0,1,0,0,0,15,-4+.8*i,10),**W_,limp=1.,smi=-.15,aon=14) for i in range(2)];print('limp',flush=True)
    F=dict(scale=92,c=(0,6.6));o['face']=[shot((c,l,0,0,0,13,-2,7),**F,limp=1.,smi=-.15,aon=14,cry=.3 if c else 0) for c,l in((0,1),(0,.55),(.09,1),(.16,1))]
    o['faceW']=[shot((0,l,0,0,0,0,0,0),**F,smi=1.2,aon=14) for l in(0,.55,1)];print('face',flush=True)
    S=dict(scale=24,c=(0,5.2));o['cot']=[shot((0,1,0,0,0,g*8,0,g*5),**S,limp=.35,smi=.6,aon=14) for g in(-1,1)]
    o['PAL']=PAL;pickle.dump(o,open(OUT+'baby.pkl','wb'));print('ok')
