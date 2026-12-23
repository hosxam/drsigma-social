"""boy sprites, school nurse's room, clinic with the doctor, glass boy with kidneys"""
from boy import *
import place as PL
T_='t' in sys.argv;AO=5 if T_ else 16
def W1(n,o):
    if not T_:pickle.dump(o,open(A_+n+'.pkl','wb'));
    print(n,round(time.time()-t0,1),flush=True)
def show_(L,n,bg=None):
    o=[]
    for q in L:
        a=np.full((520,300,3),(110,150,190),np.uint8) if bg is None else bg.copy()
        for s in (q if isinstance(q,list) else [q]):paste(a,s)
        o.append(a)
    cv2.imwrite(HERE+f't/{n}.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
OP=-.22
def hook():
    P=dict(STP,neck=(10,0,0),waist=(9,0,0));cam=fcam(P,980,-4,3,(0,-.075,0));o={}
    for n,(p,k) in dict(d0=(P,dict(gaze=(0,-.30),puff=.55,lid=OP,frown=.4)),d1=(dict(P,neck=(12,0,4)),dict(gaze=(0,-.30),puff=.55,lid=OP,frown=.4)),db=(P,dict(puff=.55,lid=1.,frown=.4)),u0=(dict(P,neck=(0,0,-5)),dict(puff=.55,lid=OP,frown=.7)),ub=(dict(P,neck=(0,0,-5)),dict(puff=.55,lid=1.,frown=.7)),s0=(dict(P,neck=(0,0,2)),dict(sm=1.,lid=OP)),sb=(dict(P,neck=(0,0,2)),dict(sm=1.,lid=1.)),s1=(dict(P,neck=(1,5,-3)),dict(sm=1.,lid=OP))).items():
        o[n]=grab(eyem(bshot(p,cam,aon=AO,**k)),('ey',))
    lashes(o['db'],o['d0']);lashes(o['ub'],o['u0']);lashes(o['sb'],o['s0']);[q.pop('ey') for q in o.values()];W1('hook',o);show_([o[k] for k in('d0','d1','db','u0','ub','s0','s1')],'hook')
def face():
    P=dict(STP,neck=(2,0,0));cam=fcam(P,1560,-5,2,(0,-.01,0));o={}
    for i,p in enumerate((0,.25,.5,.75,1.)):o['p%d'%i]=grab(eyem(bshot(P,cam,puff=p,lid=OP+.18*p,frown=.5*p,aon=AO)),('ey',))
    o['b0']=grab(bshot(P,cam,puff=0,lid=1.,aon=AO));o['b1']=grab(bshot(P,cam,puff=1,lid=1.,frown=.5,aon=AO));lashes(o['b0'],o['p0']);lashes(o['b1'],o['p2']);[q.pop('ey',0) for q in o.values()];W1('face',o);show_([o[k] for k in('p0','p2','p4','b0','b1')],'face')
Q['tile']=hx('123a6a 1c5088 2a6aa6 3e86c0 5aa0d4 7ab8e2 9accec b8def4 d2ecfa e8f6fd ffffff')
RAW['cuff']=shell(lambda c:isarm(c)&(c[:,0]>0)&(c[:,1]>.335)&(c[:,1]<.455),.030,3)
ZW=-1.05
def tilewall(d,im,nm,x=None):
    X=d['X'];k=nm=='wall';b=np.tile(B8+.5,(66,38))[:520,:300];s=.17;u,v=X[...,0]/s,X[...,1]/s;fu,fv=u-np.floor(u),v-np.floor(v);r=np.random.default_rng(4).uniform(-.06,.06,(64,64))[np.floor(v).astype(int)%64,np.floor(u).astype(int)%64]
    t=.60+r+.12*(X[...,1]-.2)-.10*(X[...,0]+.2)-.26*(1-d['ac']);t=np.where((fu<.09)|(fv>.92),t+.12,t);t=np.where((fu>.92)|(fv<.08),t-.13,t);p=Q['tile'];im[k]=p[np.clip((t*11+(b-.5)*.9).astype(int),0,10)][k]
    red=k&(np.floor(v)==0);p=Q['kit'];im[red]=p[np.clip(((t-.05)*11+(b-.5)*.9).astype(int),0,10)][red];g=k&((fu<.035)|(fv<.035));im[g]=(228,242,250);return im
def roomp():
    P=[(BX(-2,2,-.95,1.9,ZW-.06,ZW),None,Q['tile'],'x','wall'),(BX(-2,2,-1.,-.95,ZW,2.4),None,Q['cream'],'floor','floor')]
    P.append((cat(BX(-1.2,-.28,.92,.955,ZW,ZW+.20),BX(-1.1,-1.06,.78,.92,ZW,ZW+.14),BX(-.42,-.38,.78,.92,ZW,ZW+.14)),None,Q['birch'],'wood','shelf'))
    P.append((cat(*[cyl((x,.955,ZW+.10),(x,.955+h,ZW+.10),r,24) for x,h,r in((-.92,.17,.060),(-.74,.13,.055))]),None,Q['white'],'gloss','jar'));P.append((cat(*[cyl((x,.955+h,ZW+.10),(x,.975+h,ZW+.10),r+.006,24) for x,h,r in((-.92,.17,.060),(-.74,.13,.055))]),None,Q['red'],'gloss','lid'));P.append((ball((-.50,1.045,ZW+.10),(.09,.09,.09)),None,Q['white'],'gloss','fball'))
    P.append((cat(BX(.20,1.0,.62,.66,ZW,ZW+.09),BX(.20,.24,.62,1.45,ZW,ZW+.04),BX(.96,1.0,.62,1.45,ZW,ZW+.04),BX(.20,1.0,1.41,1.45,ZW,ZW+.04),BX(.58,.62,.62,1.45,ZW,ZW+.03)),None,Q['white'],'x','wfr'));P.append((BX(.24,.96,.66,1.41,ZW,ZW+.004),None,Q['sky'],'x','pane'));return P
def finish(d):
    im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];im=tilewall(d,im,nm);X=d['X'];b=np.tile(B8+.5,(66,38))[:520,:300]
    m=nm=='pane';u=(X[...,1]-.66)/.75;sk=hx('fff6d8 ffe9b0 cfeaf4 9ad4f0 6cbcec');im[m]=sk[np.clip((u*5+(b-.5)).astype(int),0,4)][m];h=m&(u<.26+.06*np.sin(X[...,0]*19)+.03*np.sin(X[...,0]*47));p=hx('1c6a3c 2e8c48 58b058 94d06c');im[h]=p[np.clip((u*12+(b-.5)).astype(int),0,3)][h]
    k=nm=='fball';A=X-np.array([-.50,1.045,ZW+.10]);A/=np.linalg.norm(A,axis=-1,keepdims=True)+1e-6;ic=np.array([(0,0,1),(.9,0,.45),(-.9,0,.45),(.3,.85,.45),(-.3,.85,.45),(.5,-.75,.45),(-.5,-.75,.45)]);ic/=np.linalg.norm(ic,axis=1,keepdims=True);q=(A@ic.T).max(-1)>.93;im[k&q]=(30,34,56)
    im[~d['m']]=(20,40,70);return im.clip(0,255).astype(np.uint8)
def dface(d):return KH.mface(PL.coat(d),.85,.2,(-.3,-.12))
def shb(P):
    m=cat(*[ball((q*.172,.548,-.028),(.074,.092,.080)) for q in(-1,1)],*[ball((q*.205,.475,-.028),(.062,.080,.066)) for q in(-1,1)]);v=np.asarray(m.vertices);P=dict(dict(sc=.95,sx=.86),**P);return (trimesh.Trimesh(poser(P)(v,'m_slv'),m.faces,process=False),v,Q['coat'],'cloth','m_slv')
CAM=camera(-6,8,300,(-.08,.22,-.3))
def clinic():
    o={};P=roomp();P+=[(rbox(-1.1,.36,-.50,-.36,-.95,-.42,.05,4),None,Q['red'],'gloss','couch'),(BX(-1.06,.32,-.62,-.50,-.92,-.46),None,Q['steel'],'gloss','cl')]
    e=render(P,CAM,aon=AO,aol=.3,edge=.02,line=(16,30,60));o['bg']=finish(e)
    G=dict(SITC,sc=.62,root=(-.36,-.36+.055,-.52),rroot=(0,18,0),neck=(-6,14,0),waist=(2,0,0),shL=(-26,0,-26),shR=(-30,0,8),elL=(-30,-10,0),elR=(-50,30,0),twL=60)
    for n,dn,l,sm in(('g0',0,OP,0.),('g1',1.5,OP,0.),('gb',0,1.,0.),('gs',0,OP,1.),('gsb',0,1.,1.)):
        p=dict(G,neck=(-6+dn,14,0));cf=(lambda m:(trimesh.Trimesh(poser(dict(G,**p))(np.asarray(m.vertices),'h_skinc'),m.faces,process=False),np.asarray(m.vertices),Q['navy'],'cloth','cuff'))(RAW['cuff'])
        d=bshot(p,CAM,[cf],puff=.5*(1-sm),lid=l,sm=sm,gaze=(.2,.1),aon=AO);q=grab(eyem(d),('ey',))
        if l>=1:lashes(q,o['g0'] if n=='gb' else o['gs'])
        o[n]=q
    f=poser(G);o['cuffp']=proj(CAM,f(np.array([[.255,.39,.02]]*2),'h_skinc'))[0,:2]
    W0=dict(root=(.26,-.02,-.50),rroot=(0,-34,0),waist=(12,0,0),neck=(8,-6,0),shL=(-16,0,-6),shR=(-6,0,14),elL=(-62,-34,0),elR=(-46,10,0),twL=60,twR=-60)
    for n,dn in(('w0',0),('w1',1.)):
        W_=dict(W0,neck=(8+dn*2,0,0),shR=(-6-4*dn,0,14));d=render(PL.woman(W_,'plum')+[shb(W_)],CAM,aon=AO,aol=.25,line=(20,6,16));o[n]=grab(dface(d))
    W1('clinic',o);show_([[o['g0'],o['w0']],[o['gs'],o['w1']]],'clinic',o['bg'])
CAMR=camera(-3,5,560,(.0,.62,-.3))
def room():
    d=render(roomp(),camera(-4,4,330,(-.18,.95,-.3)),aon=AO,aol=.3,edge=.02,line=(16,30,60));o=dict(bg=finish(d));W1('room',o);cv2.imwrite(HERE+'t/room.png',o['bg'][...,::-1])
GH=hx('04122a 0a2450 123e74 1e6098 3490c0 66c0e2 b4ecfa f4ffff')
def glassy(d):
    g=(d['im']@np.array([.3,.59,.11]))/255.;b=np.tile(B8,(66,38))[:520,:300];im=GH[np.clip(np.floor(np.clip(g*.50+.04,0,.99)*8+b*.9),0,7).astype(int)].astype(np.uint8);im[d['e']]=(130,226,250);m=d['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(170,244,255);return im
def ghost():
    import organ as O;os.chdir('/home/claude/px/mesh');P=dict(STP,neck=(-4,0,0),waist=(0,0,0),shL=(4,0,-6),shR=(4,0,6));P1=ks0(P);f=poser(P1);cam=camera(0,2,520,tuple(f(np.array([[0,.50,.03]]*2),'h_shirt')[0]));o={}
    d=shot(boy(P,OP),cam,i=0,f=dict(lid=OP),aon=AO);o['g']=grab(dict(d,im=glassy(d)));o['real']=grab(paintb(d))
    KD=hx('2a0610 4e0e1a 741c26 9a2e34 b8463f d06650 e48a6c f2ae90 fad0b8 ffeadc ffffff')
    L=[]
    for fn,rx,pal,st in(('k1.glb','capsule',KD,'x'),('kr.glb','capsule',KD,'x')):
        for n,m in O.load(fn):
            if re.search(rx,n):v=np.asarray(m.vertices);L.append((trimesh.Trimesh(f(v,'h_shirt'),m.faces,process=False),v,pal,st,'kid'));o.setdefault('kc',[]).append(proj(cam,f(np.array([v.mean(0)]*2),'h_shirt'))[0,:2])
    k=render(L,cam,aon=AO,aol=.05,edge=.01);o['k']=grab(k)
    path=np.array([(0,.665,.03),(.004,.60,.02),(.010,.52,.03),(.012,.46,.02),(.012,.40,-.02),(.012,.33,-.02),(.03,.315,-.02),(.060,.305,-.02)]);o['path']=proj(cam,f(path,'h_shirt'))[:,:2];path[-2:,0]*=-1;path[-2:,1]-=.02;o['path2']=proj(cam,f(path,'h_shirt'))[:,:2]
    print(o['kc'],o['path']);W1('ghost',o);show_([o['real'],[o['g'],o['k']]],'ghost',np.full((520,300,3),(8,14,40),np.uint8))
def ks0(P):P=dict(dict(sc=.60,sx=.86),**P);P.pop('hs',0);return P
import re
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
