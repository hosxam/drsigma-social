"""clinic people: boy in a soft cap, his sister, nurse in hijab, couch, drip. Each layer rendered alone with z, merged in the film"""
from clinic import *
Q.update(apr=hx('3a160e 5a2614 7e3a1c a25428 c0703a d68c52 e6a870 f0c092 f7d6b2 fce9d0 fff8ec'),clay=hx('24100e 3a1a16 562a20 74402e 925a40 ae7656 c69272 d8ae90 e8c8ae f4e0ce fcf4ea'),
 sage=hx('0c1e14 163020 244630 366044 4c7a5a 689472 86ac8c a6c4a8 c4dac4 e0ecdc f6faf2'),berry=hx('2c0618 4a0c28 6e163a 942650 b63c68 d05a80 e27e9a efa2b4 f8c4ce fde0e4 fff6f6'),denim=hx('080e22 101a38 1a2a54 283e72 385490 4e6eaa 6a8abf 8aa6d0 aec2e0 d0dcee f0f6fc'),
 plumn=hx('140a22 221238 341e54 4a2e72 624290 7c5cac 987cc2 b49ed4 cec0e4 e6def2 f8f4fc'),cap=hx('06242a 0c3a40 14545a 1e7276 309092 4eaca8 74c4bc 9cd8cc c2eadf e2f6ee fafffc'))
SK_BOY=hx('4a2420 743e30 9c6248 c08862 dca880 eec4a0 f8dabc fdecd6 fff8ee')      # a little paler
_of=lambda v:.017+.022*(1-ss_(v[:,1],.02,.14))*(np.abs(v[:,0])<.19)
RAW['k_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>-.045)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),_of,6)
RAW['k_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.475))|(tors(c)&(c[:,1]>-.045)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),_of,6)
_cc={}
def capmesh(V,lam=8):
    x,y,z=K.V0.T;c=K.V0[K.FB].mean(1);aa=np.degrees(np.arctan2(np.abs(c[:,0]),c[:,2]-.05));hl=np.interp(aa,[0,35,60,85,120,180],[7.76,7.74,7.58,7.36,7.02,6.86]);k=(c[:,1]>hl)&(c[:,1]>6.7)
    q=trimesh.Trimesh(V,K.FB,process=False);P=V+np.asarray(q.vertex_normals)*(.085+.05*K.ss(y,7.6,8.2))[:,None];f=K.FB[k];u,i=np.unique(f,return_inverse=True);m=trimesh.Trimesh(P[u],i.reshape(-1,3),process=False).subdivide();trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=lam)
    # rolled brim along the hem
    w=np.asarray(m.vertices);A=[]
    for a in np.linspace(-np.pi,np.pi,64,endpoint=False):
        an=np.arctan2(w[:,0],w[:,2]-.05);d=np.abs(np.angle(np.exp(1j*(an-a))));s=np.flatnonzero(d<.09);A.append(w[s[w[s,1].argmin()]])
    A=np.array(A);
    for _ in range(3):A=(np.roll(A,1,0)+A+np.roll(A,-1,0))/3
    cen=A.mean(0);R=A-cen;R/=np.linalg.norm(R,axis=1,keepdims=True)
    A=A+R*.03+np.array([0,.06,0]);b=cat(*[cyl(p,q,.088,10) for p,q in zip(A,np.roll(A,-1,0))],*[trimesh.Trimesh(trimesh.creation.icosphere(2,.088).vertices+p,trimesh.creation.icosphere(2,.088).faces,process=False) for p in A]);return m,b
def head_(P,cap=False,skin=SKC,hair=HRC,tie=None,**f):
    o=khead(P,hair=hair,tie=TIE if tie is None else tie,skin=skin,**f)
    if cap:
        o=[q for q in o if q[4] not in('k_hair','k_tie')];V=K.head(f.get('cry',0),f.get('lid',0),0,0,0);m,b=capmesh(V);o+=[(trimesh.Trimesh(toworld(P,m.vertices),m.faces,process=False),np.asarray(m.vertices)*.12,Q['cap'],'cloth','cap'),(trimesh.Trimesh(toworld(P,b.vertices),b.faces,process=False),np.asarray(b.vertices)*.12,Q['cap'][2:],'cloth','brim')]
    return o
F_=lambda f:{k:v for k,v in f.items() if k in('cry','lid','jaw','smile')}
def boy(P,f,tee=False):
    P1=ks(P);return [pose('k_body',P1,SK_BOY,'skin','skin'),pose('h_boot',P1,Q['white'],'x'),pose('k_tee' if tee else 'k_shirt',P1,Q['denim'],'cloth','h_shirt'),pose('h_trou',P1,Q['sage'],'cloth')]+head_(P,True,SK_BOY,**F_(f))
def sis(P,f):
    P1=ks(P);return [pose('k_body',P1,SKC,'skin','skin'),pose('h_boot',P1,Q['white'],'x'),pose('k_tee',P1,Q['berry'],'cloth','h_shirt'),pose('h_trou',P1,Q['denim'],'cloth')]+head_(P,tie=Q['must'],**F_(f))
def plaster(q,d,side=1,y0=.440):
    """small sticking plaster on the outside of the upper arm, from rest coordinates"""
    nm=np.array(d['names']+['']);A=d['A'];s=(nm[d['pid']]=='skin')&(A[...,0]*side>.14);x,y,z=A[...,0]*side,A[...,1],A[...,2];xc=.243;k=s&(np.abs(y-y0)<.017)&(np.abs(x-xc)<.030)&(z>-.02);k2=k&(np.abs(x-xc)<.011);im=q['im'];v=im.mean(-1)/255.;p=hx('8a5638 b87c54 dca67a f2cba2 fde6c8 fff6e8');im[k]=p[np.clip((v*7).astype(int),0,5)][k];im[k2]=(255,250,240)
    e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(96,52,40);return k
import car as _car,khead as _kh
def one(ps,cam,f=None,P=None,aon=18,skin=None,dad=False):
    """like car.go but keeps the skin palette and returns alpha"""
    old=_kh.SKC
    if skin is not None:_kh.SKC=skin
    d=render(ps,cam,edge=.02 if cam['ppm']<500 else .008,aon=aon,aol=.25)
    if f is not None:
        d=paintk(d,**{k:v for k,v in f.items() if k not in('smile','up')})
        if cam['ppm']>300 and f.get('jaw',0)>.12:d=mth(d)
        if f.get('lid',0)>.8:lids(d,P,cam,1)
    _kh.SKC=old;q=dict(im=d['im'].copy(),m=d['m'],z=d['z'].astype(np.float32));return q,d
def nurse(P,ph=None,hands='glove'):return woman(P,'plumn','coat',hands,ph)
def nface(d):return faceit(d,who='fskin')
def room3():
    """apricot room: couch, dado, window, growth chart, round clock"""
    zb=-.75;w=(-.86,-.18,.62,1.42);P=[(BX(-1.8,1.8,-.72,-.66,-1.2,1.8),None,Q['clay'],'floor','floor')]
    P.append((cat(BX(-1.8,w[0],-.02,2.2,zb-.08,zb),BX(w[1],1.8,-.02,2.2,zb-.08,zb),BX(w[0],w[1],-.02,w[2],zb-.08,zb),BX(w[0],w[1],w[3],2.2,zb-.08,zb)),None,Q['apr'],'wall','wall'));P.append((BX(-1.8,1.8,-.7,-.02,zb-.08,zb),None,Q['sage'],'wall','dado'));P.append((BX(-1.8,1.8,-.045,.005,zb,zb+.02),None,Q['cream'],'x','rail'))
    P.append((cat(BX(w[0]-.04,w[0],w[2]-.04,w[3]+.04,zb-.03,zb+.02),BX(w[1],w[1]+.04,w[2]-.04,w[3]+.04,zb-.03,zb+.02),BX(w[0],w[1],w[2]-.05,w[2],zb-.03,zb+.05),BX(w[0],w[1],w[3],w[3]+.04,zb-.03,zb+.02),BX((w[0]+w[1])/2-.012,(w[0]+w[1])/2+.012,w[2],w[3],zb-.03,zb)),None,Q['cream'],'x','win'))
    return P
def couch(x0=-.95,x1=.42):
    return [(rbox(x0,x1,-.17,-.075,-.34,.30,.045,5),None,Q['cap'],'cloth','pad'),(cat(rbox(x0+.03,x1-.03,-.24,-.17,-.32,.27,.02,3),*[cyl((x,-.70,z),(x,-.2,z),.02) for x in(x0+.08,x1-.08) for z in(-.26,.2)]),None,Q['steel'],'gloss','frame')]
SITK=dict(SITB,hipL=(-84,0,-6),hipR=(-84,0,6),knL=(80,0,0),knR=(80,0,0),waist=(-4,0,0),neck=(4,0,0),shL=(-16,0,-7),shR=(-16,0,7),elL=(-52,-26,0),elR=(-52,26,0),twL=60,twR=-60)
WC_=camera(6,7,186,(-.02,.36,0));CB=camera(-10,3,620,(0,.30,0))
LTI=lambda q,amb:dict(im=np.clip(q['im']*np.array(amb),0,255).astype(np.uint8),m=q['m'],z=q['z'])
AMB3=(1.,.97,.95)
def crp(q):ys,xs=np.nonzero(q['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=q['im'][a:b,c:e],m=q['m'][a:b,c:e],z=q['z'][a:b,c:e],o=(c,a))
OK=dict(lid=-.33,jaw=0.,smile=.85,gaze=(.05,.02),red=.45);CALM=dict(lid=-.2,jaw=0.,smile=.10,gaze=(.12,.16),red=.12)
NST=dict(rroot=(0,-34,0),root=(.50,.20,-.12),shL=(-6,0,-6),shR=(-10,0,6),elL=(-14,0,0),elR=(-92,0,0),neck=(8,-14,0))
BP=dict(SITK,root=(-.16,-.03,-.02),rroot=(0,10,0),neck=(2,12,0));SP_=dict(SITK,root=(-.54,-.03,-.02),rroot=(0,14,0),sc=.54)
DRP=dict(SITK,root=(-.10,-.03,-.02),rroot=(0,14,0),neck=(4,-4,2),shR=(-12,0,-16),elR=(-34,20,0));DC=camera(8,6,330,(-.25,.35,0))
def drip3(P):
    """bag on a pole, line down to a small dressing on his forearm"""
    x,z=-.52,-.30;o=[(cat(cyl((x,-.70,z),(x,1.06,z),.012),cyl((x-.10,1.06,z),(x+.10,1.06,z),.009)),None,Q['steel'],'gloss','pole'),(rbox(x-.095,x+.095,.70,1.02,z-.02,z+.05,.03,4),None,Q['must'],'gloss','bag'),(BX(x-.06,x+.06,.78,.92,z+.046,z+.054),None,Q['white'],'x','lab'),(cyl((x,.60,z+.01),(x,.68,z+.01),.020),None,Q['pad'],'gloss','cham')]
    f=poser(ks(P));q=lambda y:f(np.array([[-(.355-.030*(y-.05)/.1),y,.0]]*2),'h_skinc')[0];a,b=q(.075),q(.125);o.append((cyl(a,b,.029,18),None,Q['linen'],'cloth','band'));c=(a+b)/2+np.array([0,.02,.02]);p=bez3([np.array([x,.60,z+.01]),np.array([x,.10,z+.10]),np.array([-.52,-.02,.18]),c]);o.append((cat(*[cyl(u,v,.0065,8) for u,v in zip(p[:-1],p[1:])]),None,Q['white'],'gloss','line'));return o
def merge(L,cam,aon=18):
    """list of (parts, face, pose, skin, kind) -> one flattened picture"""
    im=np.zeros((520,300,3),np.uint8);z=np.full((520,300),-9.);M=np.zeros((520,300),bool)
    for ps,f,P,sk,kd in L:
        q,d=one(ps,cam,f,P,aon,sk)
        if kd=='n':q['im']=nface(d)['im'].copy()
        if kd=='s':plaster(q,d)
        k=q['m']&(q['z']>z);im[k]=q['im'][k];z[k]=q['z'][k];M|=k
    return im,M
if __name__=='__main__' and sys.argv[1]=='t':
    PS=dict(SITK,neck=(4,-8,4));o=[merge([(sis(PS,OK),OK,PS,None,'s')],CB,8)]
    o.append(merge([(room3()+couch(),None,None,None,'r'),(boy(BP,CALM),CALM,BP,SK_BOY,'b'),(sis(SP_,OK),OK,SP_,None,'x'),(nurse(NST),None,None,None,'n')],WC_,8))
    o.append(merge([(room3()+couch()+drip3(DRP),None,None,None,'r'),(boy(DRP,CALM),CALM,DRP,SK_BOY,'b')],DC,8))
    show(o,'/home/claude/px/vid/sparring/ref/p1.png',1.5)

if __name__=='__main__' and sys.argv[1]=='go':
    O={};A=18;nz=lambda q:crp(q)
    E=lambda f,l,**k:dict(f,lid=l,**k)
    bg,d=one(room3()+couch(),WC_,aon=A);O['wbg']=dict(im=bg['im'],m=bg['m'],z=bg['z']);print('bg',flush=True)
    BU=dict(BP,neck=(-10,14,0));O['wboy']=[nz(one(boy(P,f),WC_,f,P,A,SK_BOY)[0]) for P,f in((BP,CALM),(BU,CALM),(BU,E(CALM,1.)))]
    O['wsis']=[nz(one(sis(SP_,f),WC_,f,SP_,A)[0]) for f in(OK,E(OK,1.))]
    q,d=one(nurse(NST),WC_,aon=A);q['im']=nface(d)['im'].copy();O['wnur']=nz(q);O['nhand']=proj(WC_,hand(NST,-1))[:2];print('wide',flush=True)
    def rot3(f,n):return [f(i) for i in range(n)]
    O['sis']=[];
    for i,(y,r,l) in enumerate(((-8,4,-.33),(-4,1,-.33),(2,-3,-.33),(-4,1,1.))):
        P=dict(SITK,neck=(4,y,r));f=E(OK,l);q,d=one(sis(P,f),CB,f,P,A);plaster(q,d);O['sis'].append(nz(q))
    O['splas']=proj(CB,poser(ks(SITK))(np.array([[.243,.44,.03]]*2),'h_skinc')[0])[:2];print('sis',O['splas'],flush=True)
    O['boy']=[]
    for i,(p,y,l,sm,g) in enumerate(((4,0,-.2,.10,(0,.0)),(-6,6,-.2,.10,(.12,.2)),(-6,6,1.,.10,(0,0)),(3,-2,-.33,.80,(.05,.02)),(3,3,-.33,.85,(.05,.02)),(3,0,1.,.80,(0,0)))):
        P=dict(SITK,neck=(p,y,0));f=dict(lid=l,jaw=0.,smile=sm,gaze=g,red=.12 if i<3 else .3);q,d=one(boy(P,f,True),CB,f,P,A,SK_BOY);O.setdefault('boyp',[]).append(None)
        if i>=3:
            q2=dict(im=q['im'].copy(),m=q['m'],z=q['z']);plaster(q2,d);O['boyp'][i]=nz(q2)
        O['boy'].append(nz(q))
    print('boy',flush=True)
    O['drip']=[merge([(room3()+couch(-1.3,.6)+drip3(DRP),None,None,None,'r'),(boy(DRP,f),f,DRP,SK_BOY,'b')],DC,A) for f in(CALM,E(CALM,1.))]
    dump('ppl',O);show([(O['drip'][0][0],O['drip'][0][1])],'/home/claude/px/vid/sparring/ref/p2.png',1.5)
