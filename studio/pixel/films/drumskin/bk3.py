"""faces: crying close-up, the cold (daytime), very unwell, asleep from above, the ear outside, the swelling behind it, baby, on the scales"""
from bed import *
import bk1
DAY=lambda d:(lambda im:np.clip(im*np.array([1.04,1.0,.94])+np.array([8,6,0]),0,255).astype(np.uint8))(quiltpaint(d)['im'].astype(float))
def daywall(d,im):
    nm=np.array(d['names']+[''])[d['pid']];X=d['X'];p=nm=='pane';sk=hx('fff2cc ffe3a6 d8ecee a4d8f0 74c0ec');h,w=nm.shape;im[p]=sk[np.clip(((X[...,1]-.5)/.7*5+B5(h,w)).astype(int),0,4)][p];return im
FCAM=lambda P,ppm=560,yaw=-5,pit=4,off=(0,-.02,0):fcam(P,ppm,yaw,pit,off)
def face(P,cam,f,extra=(),lit=night,w=300,h=520):
    d=shot5(list(extra)+kid5(P,**{k:f[k] for k in f if k in('lid','sm','jaw','cry','frown')}),cam,w,h,f={k:f[k] for k in f if k in('lid','jaw','cry','red','gaze')},aon=AO);d['im']=np.ascontiguousarray(d['im']);(lidline(d['im'],P,cam,f.get('cry',0),w,h) if f.get('lid',0)>.7 else 0);return d
def NW(d):d['im']=np.clip(d['im']*np.array([.86,.86,1.02])+np.array([6,3,2]),0,255).astype(np.uint8);d['im'][~d['m']]=0;return d
def cry(o):
    H,_=bk1.poses();B=bwalls()+[pillow(),quilt(),fold()];c=FCAM(H)
    for n,p,f in(('c0',H,dict(cry=.40,jaw=.34,lid=.10,red=.75)),('c1',dict(H,neck=(8,0,-13)),dict(cry=.46,jaw=.44,lid=1.,red=.75)),('c2',dict(H,neck=(5,0,-10)),dict(cry=.42,jaw=.22,lid=.25,red=.75)),('c3',dict(H,neck=(3,0,-9)),dict(cry=.28,jaw=.0,lid=.08,red=.6)),('c4',dict(H,neck=(3,0,-9)),dict(cry=.28,jaw=.0,lid=1.,red=.6))):
        o[n]=night(quiltpaint(face(p,c,f,B)))['im']
def cold(o):
    N=dict(SITB,neck=(2,6,0),shL=(-12,0,-9),shR=(-12,0,9),elL=(-32,-24,0),elR=(-32,24,0));c=FCAM(N,520);B=bwalls()+[pillow(),quilt(),fold()]
    def nose(d):
        nm=np.array(d['names']+[''])[d['pid']];A=d['A'];k=(nm=='k_face')&(A[...,2]>1.2)&(np.hypot(A[...,0]/.17,(A[...,1]-6.92)/.12)<1);d['im'][k]=np.clip(d['im'][k]*np.array([1.05,.66,.62]),0,255);return d
    for n,p,f in(('k0',N,dict(lid=.15,frown=.4,red=.6)),('k1',dict(N,neck=(-10,6,0)),dict(lid=.8,jaw=.40,red=.6)),('k2',dict(N,neck=(26,6,0),waist=(12,0,0)),dict(lid=1.,jaw=.25,cry=.2,red=.7)),('k3',N,dict(lid=1.,frown=.4,red=.6))):
        d=nose(face(p,c,f,B));o[n]=daywall(d,DAY(d))
SLP=dict(SITB,rroot=(-88,0,0),root=(0,MT+.060,.30),hipL=(0,0,-4),hipR=(0,0,4),knL=(4,0,0),knR=(4,0,0),waist=(0,0,0),neck=(8,0,0),shL=(0,0,-6),shR=(0,0,6),elL=(-8,0,0),elR=(-8,0,0))
def lyc(ppm=360,off=(0,0,0)):return camera(0,66,ppm,(0+off[0],MT+.1+off[1],.08+off[2]))
def bodyq(x,z):return .185*math.exp(-(x/.27)**4)*min(1,max(.0,1.15-abs(z-.30)/.75))
def lying(P,f,cam,w=300,h=520,quil=.115):
    Bd=[bwalls()[0]]+matt()+[(rbox(-1.2,1.6,-.72,-.70,-.46,1.6,.01,2),None,Q['pine'],'wood','floor'),(cat(BX(-.42,.42,-.5,.18,-.46,-.40)),None,Q['pine'],'wood','head'),pillow(0,.002,-.20,-6)]+table(0)+lampm()+[(rbox(-1.1,-.50,-.70,-.685,-.2,1.4,.01,3),None,Q['aqua'],'cloth','rug')]
    q=quilt(quil,0.,legs=(),body=bodyq);fo=(lambda u,v:((v*2-1)*.41,MT+.055+bodyq((v*2-1)*.41,quil)+.028*math.sin(u*3.14)+.004*math.sin(v*40),quil-.05+.11*u));P_=Bd+[q,(grid(fo,14,80),None,Q['white'],'cloth','fold')]
    d=shot5(P_+kid5(P,**{k:f[k] for k in f if k in('lid','sm','jaw','cry','frown')}),cam,w,h,f={k:f[k] for k in f if k in('lid','jaw','cry','red','gaze')},aon=AO);d['im']=np.ascontiguousarray(d['im']);(lidline(d['im'],P,cam,f.get('cry',0),w,h) if f.get('lid',0)>.7 else 0);return d
def sleep(o):
    for n,p,f in(('s0',dict(SLP,neck=(8,16,6)),dict(lid=1.,sm=.7,red=.35)),):
        d=lying(p,f,lyc(400,(.06,0,.0)),360,560);o[n]=night(quiltpaint(d))['im']
    for n,p,f in(('u0',dict(SLP,neck=(8,14,4)),dict(lid=.38,frown=1.,red=1.)),('u1',dict(SLP,neck=(9,16,5)),dict(lid=1.,frown=1.,red=1.))):
        d=lying(p,f,lyc(620,(0,.02,-.20)),200,300);o[n]=NW(quiltpaint(d))['im']
SW=0.
_h2=K.head
def _hsw(cry,lid,*a):
    V=_h2(cry,lid,*a)
    if SW:
        x,y,z=K.V0.T;b=np.exp(-((y-7.0)/.24)**2-((z-.15)/.18)**2)*np.clip((x-.4)/.25,0,1);e=np.clip(EM*2.5,0,1)*(x>0);V[:,0]+=SW*(.42*b*(1-e)+.05*e);V[:,1]-=SW*.07*e;V[:,2]+=SW*.05*e
    return V
K.head=_hsw
def ears(o):
    global SW
    P=dict(SITB,neck=(0,0,0),waist=(0,0,0));e=tow(P,np.array([[.95,7.05,.35]]))[0]
    cam=camera(-84,4,1900,e+np.array([0,.004,.006]));d=face(P,cam,dict(lid=0.,red=.3));o['ear']=NW(d)['im'];o['earm']=d['m'];o['ew']=[proj(cam,tow(P,np.array([[.93,a,b]])))[0] for a,b in((7.08,.42),(7.0,.05))]
    cam=camera(-122,6,1250,e+np.array([-.015,-.0,-.01]))
    for i,s in enumerate((0,.35,.7,1.)):
        if T_ and i%3:continue
        SW=s;d=face(P,cam,dict(lid=0.,red=.3));nm=np.array(d['names']+[''])[d['pid']];A=d['A'];q=np.exp(-((A[...,1]-7.0)/.27)**2-((A[...,2]-.10)/.22)**2)*(A[...,0]>.5)*(nm=='k_face')*s;im=d['im'].astype(float);c=q[...,None]*.62;o['sw%d'%i]=np.clip(im*(1-c)+np.array([216,58,56])*c*(im.mean(-1,keepdims=True)/190+.25),0,255).astype(np.uint8);o['swm%d'%i]=d['m']
    SW=0.;o['swp']=proj(cam,tow(P,np.array([[.95,7.0,.10]])))[0]
def baby(o):
    K.KA=1.;c0=_c=None;P=dict(SITB,neck=(2,8,0));LK0=LK_[0];Q0=Q['pj'];Q['pj']=Q['grass']
    for n,f in(('b0',dict(lid=-.05,sm=.5,red=.5)),('b1',dict(lid=1.,sm=.5,red=.5))):d=face(P,FCAM(P,440),f,());d['im']=np.where(d['m'][...,None],d['im'],0);o[n]=d['im'].astype(np.uint8);o[n+'m']=d['m']
    Q['pj']=Q0;K.KA=.60
def scale_(o):
    """standing on the scales, daytime"""
    global HEM
    import boy5;boy5.HEM=True
    P=dict(sc=.60,sx=.86,rroot=(0,10,0),root=(0,.0,0),hipL=(0,0,-3),hipR=(0,0,3),neck=(16,0,0),waist=(2,0,0),shL=(2,0,-10),shR=(2,0,10),elL=(-14,0,0),elR=(-14,0,0));y=-.523
    S=[(rbox(-.20,.20,y-.05,y-.004,-.16,.22,.018,5),None,Q['coral'],'gloss','scale'),(BX(-.16,.16,y-.004,y-.001,-.12,.12),None,Q['steel'],'x','mat')]
    W_=[(BX(-1,1,-1.2,1,-.5,-.44),None,Q['mint'],'wall','wall2'),(BX(-1,1,y-.09,y-.05,-.44,1),None,Q['pine'],'wood','floor'),(BX(-1,1,y-.05,y+.03,-.44,-.42),None,Q['white'],'x','rail')]
    for n,f in(('w0',dict(lid=.35,gaze=(0,-.3),red=.45)),('w1',dict(lid=1.,red=.45))):
        d=shot5(S+W_+kid5(P,lid=f['lid']),camera(-10,9,330,(.07,-.05,0)),300,520,f=f,aon=AO);o[n]=DAY(d)
if __name__=='__main__':
    import geo
    for n in sys.argv[1:]:
        if n=='t':continue
        o={};globals()[n](o);print(n,round(time.time()-t0),flush=True)
        if T_:geo.show([(o[k],None) for k in o if isinstance(o[k],np.ndarray) and o[k].ndim==3],HERE+f't/f_{n}.png',1.5 and 2)
        else:W1('f_'+n,o)
