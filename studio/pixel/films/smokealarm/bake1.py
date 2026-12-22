from room import *
t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
SITH=dict(SIT,shR=(-38.4,0,4.9),elR=(-84.4,94.8,0),twR=-45.)
CW=camera(-24,17,160,(.15,.38,-.25));CM=camera(-16,9,345,(.015,.56,-.3));CL_=camera(-19,-5,205,(.03,.93,-.5))
PLS=[((-.62,1.16,-.45),1.15,.2),(tuple(LA),1.5,.12),(tuple(LPOS+np.array([-.05,.12,.12])),.80,.2),((-.35,1.45,.55),1.25,.12)]
ST=attic()+bed()+alarm(AC,SN)
def sky(d,L):
    k=np.array(d['names']+[''])[d['pid']]=='sky'
    if not k.any():return
    X=d['X'];u=(X[...,0]-wx0)/(wx1-wx0);v=(X[...,1]-wy0)/(wy1-wy0);b=BBt(*u.shape);s=hx('0a1030 12205a 1e3a86 3a62b0');L['n'][k]=s[np.clip((v*-3+3.2+b*.9).astype(int),0,3)][k].astype(np.uint8)
    for i in range(16):
        r=np.random.default_rng(i);k2=k&(np.hypot((u-r.uniform(0,1))*.38,(v-r.uniform(0,1))*.7)<.010);L['n'][k2]=(230,238,255)
    mo=k&(np.hypot((u-.30)*.38,(v-.66)*.70)<.085);mc=np.hypot((u-.40)*.38,(v-.70)*.70)<.075;L['n'][mo&~mc]=(250,246,220);L['r'][k]=0;L['l'][k]=0
def shot(P,z0,cam,arms=False,seed=0.,br=0.,aon=12,**f):
    d=render(ST+quilt(P,z0,seed,br,arms)+him(P),cam,aon=aon,aol=.35,edge=.03 if cam['ppm']<250 else .02,pls=PLS);paint(d,**f);d['PL'][1]=d['PL'][1]+.75*d['PL'].pop(3);L=lights(d);sky(d,L)
    nm=np.array(d['names']+['']);p=nm[d['pid']];L['al']=np.char.startswith(p,'al_');L['lens']=p=='al_lens';L['man']=np.isin(p,['skin','hair','brow','tee','trou']);L.pop('names')
    L['pt']={k:tuple(float(a) for a in proj(cam,np.array(q))[:2]) for k,q in dict(al=AC+SN*.06,lens=AC+SN*.05).items()}
    f_=poser(P);g=lambda q,n:tuple(float(a) for a in proj(cam,f_(np.array([q],float),n))[0,:2]);L['pt'].update(chest=g((.0,.46,.12),'x'),head=g((0,.80,.06),'h_hair'),mouth=g((0,.735,.10),'h_hair'),heart=g((.02,.47,.12),'x'));L.pop('z');return L
br=lambda i,n:.5-.5*math.cos(2*math.pi*i/n)
SH=lambda k:dict(SITH,waist=(60+5*k,0,0),neck=(4-8*k,0,0),shL=(8-4*k,0,-14-3*k))      # one panting breath
JO=[(0,LYP),(.42,dict(SITH,waist=(40,0,0),rroot=(-84,0,0),neck=(26,0,0),shR=(-30,0,10),elR=(-70,60,0),shL=(24,0,-26),elL=(-30,0,0))),(.75,dict(SITH,waist=(72,0,0),neck=(-14,0,0))),(1,SH(0))]
B={}
B['lie']=lambda:[shot(LYP,-.33,CW,True,br=k,o=0) for k in(0,.5,1)]
B['jolt']=lambda:[shot(seq(JO,q),lp(-.33,.02,min(1,q/.7)),CW,q<.3,seed=q*2,o=(0 if q<.2 else 1.5),mouth=.8*(q>.4),brow=1) for q in(.2,.38,.56,.75,.88)]
B['sit']=lambda:[shot(SH(k),.02,CW,seed=2,o=1.4,mouth=.7*k,brow=1) for k in(0,.33,.66,1)]
B['look']=lambda:[shot(dict(SITH,neck=(2,a,0),waist=(60,a*.10,0)),.02,CW,seed=2,o=1.,mouth=.1) for a in(-52,-26,0,26,52)]
B['mid']=lambda:[shot(SH(k),.02,CM,seed=2,o=1.35,mouth=.15+.7*k,brow=1,gaze=g) for k,g in((0,0),(.33,0),(.66,0),(1,0))]
B['midl']=lambda:[shot(dict(SITH,neck=(2,a,0),waist=(60,a*.10,0)),.02,CM,seed=2,o=1.1,mouth=.1,gaze=np.sign(a)*.002) for a in(-48,-24,0,24,48)]
B['low']=lambda:[shot(SH(k),.02,CL_,seed=2,o=1.3,mouth=.6*k,brow=1) for k in(0,.33,.66,1)]
if __name__=='__main__':
    for k in(sys.argv[1:] or B):
        o=B[k]();dump(k,o);cv2.imwrite(f'/tmp/sm/{k}.png',np.concatenate([np.clip(a['n']*(.45 if i%2 else 1.)+a['r']*(i%2),0,255) for i,a in enumerate(o)],1)[...,::-1])
