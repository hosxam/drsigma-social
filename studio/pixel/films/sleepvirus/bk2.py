"""clinic: she stands and asks, she kneels to his height, brain wave test; the glass head with his brain; the night bed"""
from bk1 import *
import place as PL,re



def shb(P):
    m=cat(*[ball((q*.172,.548,-.028),(.074,.092,.080)) for q in(-1,1)],*[ball((q*.205,.475,-.028),(.062,.080,.066)) for q in(-1,1)]);v=np.asarray(m.vertices);P=dict(dict(sc=.95,sx=.86),**P);return (trimesh.Trimesh(poser(P)(v,'m_slv'),m.faces,process=False),v,Q['coat'],'cloth','m_slv')
ZC=-1.02
def croom():
    P=[(BX(-2,2,FL-.05,FL,ZC-.1,2.6),None,Q['lilac'],'floor','floor'),(BX(-2,2,-.12,2.4,ZC-.06,ZC),None,Q['lilac'],'wall','wall'),(BX(-2,2,FL,-.12,ZC-.06,ZC),None,Q['rosewood'],'wall','dado'),(cat(BX(-2,2,-.14,-.09,ZC,ZC+.03),BX(-2,2,FL,FL+.08,ZC,ZC+.02)),None,Q['white'],'x','rail')]
    P+=[(cat(BX(-1.05,-.35,.42,.46,ZC,ZC+.09),BX(-1.05,-1.01,.42,1.2,ZC,ZC+.04),BX(-.39,-.35,.42,1.2,ZC,ZC+.04),BX(-1.05,-.35,1.16,1.2,ZC,ZC+.04),BX(-.715,-.685,.42,1.2,ZC,ZC+.03)),None,Q['white'],'x','wfr'),(BX(-1.01,-.39,.46,1.16,ZC,ZC+.005),None,Q['sky'],'x','pane')]
    P+=[(cyl((.30,.98,ZC),(.30,.98,ZC+.05),.13,40),None,Q['rosewood'],'x','clock'),(cyl((.30,.98,ZC+.05),(.30,.98,ZC+.053),.108,40),None,Q['white'],'flatc','cface'),(cat(cyl((.30,.98,ZC+.06),(.30,1.05,ZC+.06),.007),cyl((.30,.98,ZC+.06),(.35,.96,ZC+.06),.007)),None,Q['ink'],'x','hands')]
    r=np.random.default_rng(3);lv=[]
    for i in range(16):
        a=r.uniform(0,6.28);L_=r.uniform(.25,.5);b=r.uniform(.06,.2);w_=.022
        def fn(u,v,a=a,L_=L_,b=b,w_=w_):q=u*L_;rr=b*u**1.6;s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (.98+rr*np.cos(a)-s*np.sin(a),FL+.34+q,-.82+rr*np.sin(a)*.6+s*np.cos(a))
        lv.append(grid(fn,12,4))
    P+=[(cat(*lv),None,Q['leaf'],'gloss','leafs'),(cyl((.98,FL,-.82),(.98,FL+.36,-.82),.12,30),None,Q['must'],'x','pot')];return P
def cfin(d):
    im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];X=d['X'];b=np.tile(B8+.5,(66,38))[:520,:300];m=nm=='pane';u=(X[...,1]-.46)/.70;sk=hx('ffe9c0 ffd09a f6a890 c890b4 8c86c8');im[m]=sk[np.clip((u*5+(b-.5)).astype(int),0,4)][m];t=m&(u<.26+.05*np.sin(X[...,0]*23)+.03*np.sin(X[...,0]*61));p=hx('3a2c60 54407c 745a98');im[t]=p[np.clip((u*8+(b-.5)).astype(int),0,2)][t];im[~d['m']]=(24,16,40);return im.clip(0,255).astype(np.uint8)
CAM=camera(-6,8,262,(.02,.10,-.3))
SY=-.42
def stool():return [(cat(cyl((-.36,SY-.045,-.42),(-.36,SY,-.42),.17,40)),None,Q['must'],'cloth','stool'),(cat(cyl((-.36,FL,-.42),(-.36,SY-.04,-.42),.028),cyl((-.36,FL,-.42),(-.36,FL+.03,-.42),.15,30)),None,Q['steel'],'gloss','sleg')]
G0=dict(SITC,sc=.62,root=(-.36,SY+.055,-.42),rroot=(0,24,0),neck=(-6,10,0),waist=(2,0,0),shL=(-26,0,-10),shR=(-30,0,8),elL=(-46,-26,0),elR=(-50,30,0))
ELS=[(0,8.6,.0),(-.55,8.45,.1),(.55,8.45,.1),(-.35,8.25,.95),(.35,8.25,.95),(0,8.0,1.35),(-.95,8.0,.35),(.95,8.0,.35),(-1.05,7.6,-.2),(1.05,7.6,-.2),(-.6,7.95,1.05),(.6,7.95,1.05)]
def cap(P):
    """soft cap band and electrodes on the scalp"""
    who='boy';m=[p for p in headp(P,who,hair=HRS[1],skin=SKS[1]) if p[4]=='k_hair'][0];h=m[1];n=np.asarray(trimesh.Trimesh(h,m[0].faces,process=False).vertex_normals);o=[];pts=[]
    f=h[m[0].faces].mean(1);a=np.degrees(np.arctan2(np.abs(f[:,0]),f[:,2]-.05));k=(f[:,1]>7.55)
    v=h+n*.06;q=trimesh.Trimesh(tow(P,v),m[0].faces[k],process=False);o.append((q,v,Q['sky'],'cloth','eegcap'))
    for i,e in enumerate(ELS):
        j=((h-np.array(e))**2).sum(1).argmin();c=h[j]+n[j]*.10;b=trimesh.creation.icosphere(2);v=b.vertices*np.array([.13,.13,.13])+c;o.append((trimesh.Trimesh(tow(P,v),b.faces,process=False),v,Q['white'],'gloss','elec'));pts.append(tow(P,np.array([c+n[j]*.14]))[0])
    return o,np.array(pts)
def clinic():
    o={};o['bg']=cfin(render(croom(),CAM,aon=AO,aol=.3,edge=.02,line=(26,16,50)))
    def g(p,ex=(),**k):return grab(eyem(bshot(dict(G0,**p),CAM,stool()+list(ex),aon=AO,**k)),('ey',))
    o['g0']=g({},lid=OP,gaze=(.2,.1));o['gb']=lashes(g({},lid=1.),o['g0']);o['g1']=g(dict(neck=(-4,14,2)),lid=OP,gaze=(.2,.1));o['gs']=g({},lid=OP,sm=1.,gaze=(.2,.1));o['gsb']=lashes(g({},lid=1.,sm=1.),o['gs'])
    W0=dict(root=(.33,-.02,-.46),rroot=(0,-38,0),waist=(10,0,0),neck=(8,-4,0),shL=(-16,0,-6),shR=(-8,0,14),elL=(-62,-34,0),elR=(-52,10,0),twL=60,twR=-60)
    KN=dict(W0,root=(.28,-.555,-.42),waist=(8,0,0),neck=(0,-4,0),shR=(-50,0,10),elR=(-30,6,0),shL=(-26,0,-6),elL=(-70,-40,0))
    pool=[(trimesh.Trimesh(np.asarray(m.vertices),m.faces,process=False),None,Q['coat'],'cloth','pool') for m in(ball((.34,FL+.02,-.50),(.36,.10,.30)),ball((.44,FL+.05,-.62),(.24,.14,.22)))]
    fl=[(BX(-2,2,FL-1.2,FL,ZC-.1,2.6),None,Q['ink'],'x','flo')]
    for n,W_,ex in(('w0',W0,[]),('w1',dict(W0,neck=(10,-4,0),shR=(-14,0,14)),[]),('k0',KN,pool),('k1',dict(KN,neck=(5,-4,1)),pool)):
        d=render(PL.woman(W_,'rosewood')+[shb(W_)]+ex+(fl if ex else []),CAM,aon=AO,aol=.25,line=(20,6,16));d=KH.mface(PL.coat(d),.85,.2,(-.3,-.05));nm=np.array(d['names']+[''])[d['pid']];d['m']=d['m']&(nm!='flo');o[n]=grab(d)
    W1('clinic',o);show_([[o['g0'],o['w0']],[o['gs'],o['k0']],[o['g1'],o['k1']]],'clinic',o['bg'])
CAME=camera(-8,6,560,(-.36,.145,-.36))
def eeg():
    P=dict(G0,neck=(-2,4,0),rroot=(0,12,0));o={};o['bg']=cfin(render(croom(),CAME,aon=AO,aol=.3,edge=.02,line=(26,16,50)));c,pts=cap(P);o['pts']=proj(CAME,pts)[:,:2]
    f=lambda **k:grab(eyem(paintb(shot(boy(P,k.get('lid',OP),1.)+c,CAME,i=0,f=dict(lid=k.get('lid',OP),gaze=k.get('gaze',(0,.05)),red=.3),aon=AO,edge=.012),sm=1.)),('ey',))
    o['e']=f();o['eb']=lashes(f(lid=1.),o['e']);o['el']=f(gaze=(.25,.05));[o[k].pop('ey',0) for k in('e','eb','el')];W1('eeg',o);show_([o['e'],o['eb']],'eeg',o['bg'])
STB=dict(sc=.60,sx=.86,root=(0,0,0),waist=(0,0,0),neck=(4,0,0),shL=(2,0,-12),shR=(2,0,12),elL=(-14,0,0),elR=(-14,0,0))
h2k=lambda X:np.stack([X[...,0]*10.5,8.50+(X[...,1]-.911)*10.2,.52+X[...,2]*10.5],-1)
GP=hx('0a1030 101a48 182a66 22408a 3060ae 4688d0 6cb2ea a0d8fa d8f4ff')
def head():
    vi,vo,VF=pickle.load(open('/home/claude/px/vid/fullbox/a/vault.pkl','rb'));W_=lambda X:tow(STB,h2k(np.asarray(X)));mk=lambda v,f:trimesh.Trimesh(W_(v),f,process=False);B=[]
    for n,m in load('hra/brain.glb'):
        N=n.lower()
        if re.search('ventric|aqueduct|atrium',N) or not re.search('gyr|lobul|cuneus|pole|cort|hemisphere|verm|opercul|planum|pons|medulla|peduncle',N):continue
        B.append(trimesh.Trimesh(m.vertices,m.faces,process=False))
    BR=cat(*B);o={};c=W_(np.array([[0,.815,.018]]))[0]
    for k in(1,2):
        cam=camera(-62,5,1050*k,tuple(c+np.array([0,-.012,0])));w,h=300*k,520*k;d=shot(boy(STB,OP),cam,w=w,h=h,i=0,f=dict(lid=OP),aon=max(3,AO//2),edge=.012);N=d['N'];f=np.clip(1-N[...,2],0,1)**1.6;l=np.clip(N@np.array([-.55,.6,.3]),0,1);v=.10+.62*f+.30*l*(.3+f);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=GP[np.clip(np.floor(np.clip(v,0,.999)*9+b*.8),0,8).astype(int)];gr=(d['im'].astype(float)@np.array([.3,.59,.11]))[...,None]/255;g=np.clip(g*.80+gr*np.array([50,96,150])*.55,0,255);g[d['e']]=(150,222,255);o['skin%d'%k]=(g.astype(np.uint8),d['m'],d['e'])
        R=cam['R'];CB=W_(np.array([[0,.835,0]]));zc=(W_(((vo+vi)/2)[VF].mean(1))-CB)@R.T;ff=VF[zc[:,2]<.004];e=render([(mk(vo,ff),None,Q_bone,'x','o'),(mk(vi,ff[:,::-1]),None,Q_bone,'x','i')],cam,w,h,aon=AO,aol=.05,edge=.01);a=e['im'];sil=lambda v:render([(mk(v,VF),None,Q_bone,'x','o')],cam,w,h,aon=1)['m'];rim=sil(vo)&~sil(vi);yy,xx=np.mgrid[0:h,0:w].astype(float);n=vn(np.stack([xx/3/k,yy/3/k,0*xx],-1),1.,4);v=.70-.10*(yy-yy[rim].mean())/np.ptp(yy[rim])-.25*(n>.38);a[rim]=Q_bone[np.clip(np.floor(np.clip(v,0,.99)*11+b*.8),0,10).astype(int)][rim];ed=rim&~(cv2.erode(rim.astype(np.uint8),np.ones((3,3)))>0);a[ed]=(60,36,30);o['skull%d'%k]=(a,e['m']|rim)
        e=render([(mk(np.asarray(BR.vertices),BR.faces),None,Q['pinkb'],'x','b')],cam,w,h,aon=AO,aol=.02,edge=.0016,line=(30,8,40));o['br%d'%k]=(e['im'],e['m']);ys,xs=np.nonzero(e['m']);o['bc%d'%k]=(xs.mean(),ys.mean())
    W1('head',o);bg=np.full((1040,600,3),(10,8,28),np.uint8)
    s,m,e=o['skin2'];bg[m]=s[m];a,m=o['skull2'];bg[m]=a[m];a,m=o['br2'];bg[m]=a[m];bg[e]=s[e];cv2.imwrite(HERE+'t/head.png',bg[...,::-1])
from organ import P_ as _P
Q_bone=_P['bone']
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
