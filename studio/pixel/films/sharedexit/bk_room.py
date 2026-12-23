"""his room: ochre plaster, terracotta tiles, arched niche, dark wood bed seen from the side; the man (always clothed), about sixty-five"""
import time;t0=time.time()
from bedr import *
from geo import mix
which=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
OCH=hx('1e0c06 38180a 562a10 784018 9a5a22 b87630 d09244 e2ae62 f0c988 fae2b6 fff4de');TER=hx('1c0608 380e0e 581a16 7a2a20 9c402e b85a40 d07a58 e29c78 f0be9e fadcc6 fff2e6')
CRI=hx('1a0410 34081e 540e2c 761a3a 962a48 b44258 cc6270 e08a90 f0b2b2 fad6d2 fff0ee');CRM=hx('3a2a28 5a443c 7c6454 9e846c bea48a d6c0a6 e8d8c2 f4eada fcf6ee ffffff ffffff')
OLV=hx('0a1210 14221c 20362a 304c3a 44644c 5a7e60 749878 94b294 b6ccb2 d8e4d2 f2f8ee');GRYH=hx('2a262c 443f46 605a60 7c767a 98928f b2aca8 c8c4be dcd8d2 ececе6 f8f8f4 ffffff'.replace('ececе6','ecece6'))
WDK=hx('0a0406 1a0a0a 2c1410 422018 5a3022 744230 905a42 ac785a c69a7a dec0a4 f4e4d0');BRS=P2['brass']
WX=.98      # far wall at +x ; camera stands at -x
def pillow(cx,cy,cz,tilt,sx=.30,sz=.21,h=.072,seed=0.):
    def f(u,v):
        a=2*u-1;b=2*v-1;e=max(0,(1-abs(a)**5)*(1-abs(b)**4))**.55;return (a*sx,0.,b*sz),e
    n=44;V=[];F=[]
    for s in(1,-1):
        o=len(V)
        for i in range(n):
            for j in range(n):p,e=f(i/(n-1),j/(n-1));V.append((p[0],s*h*e+.004*math.sin(p[0]*46+p[2]*22+seed),p[2]))
        for i in range(n-1):
            for j in range(n-1):a=o+i*n+j;F+=[[a,a+1,a+n],[a+1,a+n+1,a+n]]
    V=np.array(V)@rot(tilt).T+np.array([cx,cy,cz]);return trimesh.Trimesh(V,np.array(F),process=False)
def shell_room():
    P=[(cat(*[BX(x,x+.292,FL_-.05,FL_,z,z+.292) for x in np.arange(-2.9,WX,.30) for z in np.arange(-3.4,2.1,.30)]),None,TER,'x','floor'),(BX(-2.9,WX,FL_-.08,FL_-.012,-3.4,2.1),None,WDK,'x','gap')]
    # wall with an arched niche (window) above the bed
    z0,z1,y0,y1=-.10,.62,.62,1.22;r=(z1-z0)/2;zc=(z0+z1)/2
    c=[BX(WX,WX+.08,FL_,3.2,-3.4,z0),BX(WX,WX+.08,FL_,3.2,z1,2.1),BX(WX,WX+.08,FL_,y0,z0,z1)];n=36
    for i in range(n):a=lp(z0,z1,i/n);b=lp(z0,z1,(i+1)/n);h=y1+math.sqrt(max(0,r*r-((a+b)/2-zc)**2));c.append(BX(WX,WX+.08,h,3.2,a,b))
    P.append((cat(*c),None,OCH,'wall','wall'));P.append((BX(WX+.16,WX+.17,y0-.1,y1+r+.1,z0-.1,z1+.1),None,CRM,'x','tsky'))
    pts=[(WX-.01,y0-.02,z1+.03)]+[(WX-.01,y1+(r+.03)*math.sin(q),zc+(r+.03)*math.cos(q)) for q in np.linspace(0,math.pi,34)]+[(WX-.01,y0-.02,z0-.03)]
    P.append((cat(*[cyl(p,q,.028,10) for p,q in zip(pts,pts[1:])],BX(WX-.09,WX+.06,y0-.07,y0-.02,z0-.08,z1+.08)),None,WDK,'wood3','win'))
    P.append((cat(cyl((WX+.04,y0,zc),(WX+.04,y1+r,zc),.012,8),*[cyl((WX+.04,y,z0),(WX+.04,y,z1),.010,8) for y in(y0+.2,y0+.4,y1)]),None,WDK,'x','lat'))
    # tile dado with a painted band
    P.append((cat(*[BX(WX-.02,WX,y,y+.142,z,z+.142) for y in np.arange(FL_+.02,.18,.15) for z in np.arange(-3.4,2.1,.15)]),None,CRI,'gloss','dado'));P.append((BX(WX-.012,WX,FL_,.22,-3.4,2.1),None,CRM,'x','grout'));P.append((BX(WX-.035,WX,.195,.235,-3.4,2.1),None,WDK,'x','rail'))
    # two framed pictures, a wall lamp
    for z,y,w,h in((1.02,.92,.17,.24),(-.98,1.20,.16,.20)):P.append((cat(BX(WX-.03,WX,y-h,y+h,z-w,z-w+.03),BX(WX-.03,WX,y-h,y+h,z+w-.03,z+w),BX(WX-.03,WX,y-h,y-h+.03,z-w,z+w),BX(WX-.03,WX,y+h-.03,y+h,z-w,z+w)),None,BRS,'gloss','frm'));P.append((BX(WX-.012,WX,y-h,y+h,z-w,z+w),None,OLV,'wall','pic'))
    lz=-.62;P.append((cat(cyl((WX,.80,lz),(WX-.16,.80,lz),.012,8),cyl((WX-.16,.80,lz),(WX-.16,.88,lz),.012,8),cyl((WX-.02,.80,lz),(WX,.80,lz),.06,24)),None,BRS,'gloss','lamp'));P.append((lathe([(.115,0),(.070,.17),(.001,.17)],36,None,(WX-.16,.87,lz)),None,CRM,'flatc','lshade'))
    # night table by the head: glass of water and a plain strip
    nx,nz=.72,-1.42;P.append((cat(rbox(nx-.2,nx+.2,-.15,-.11,nz-.22,nz+.22,.01,2),*[BX(nx+a-.018,nx+a+.018,FL_,-.13,nz+b-.018,nz+b+.018) for a in(-.16,.16) for b in(-.18,.18)]),None,WDK,'wood3','ntab'))
    P.append((lathe([(.030,0),(.038,.13),(.034,.13),(.028,.01),(.001,.01)],24,None,(nx-.06,-.11,nz+.02)),None,OLV,'gloss','glass'))
    # rug
    P.append((grid(lambda u,v:(lp(-1.45,-.62,u),FL_+.012+.003*np.sin(u*60)*np.sin(v*90),lp(-.75,.75,v)),40,60),None,CRI,'rug','rug'))
    return P
def bed_():
    W=W_;P=[(rbox(-W,W,MT-.17,MT,-1.04,1.04,.045,4),None,CRM,'x','matt')]
    P.append((cat(rbox(-W-.03,W+.03,MT-.28,MT-.15,-1.10,1.10,.012,2),rbox(-W-.05,W+.05,MT-.34,.46,-1.17,-1.10,.03,3),rbox(-W-.05,W+.05,MT-.34,.10,1.09,1.15,.03,3),*[BX(sx*(W+.01)-.035,sx*(W+.01)+.035,FL_,MT-.1,sz*1.10-.035,sz*1.10+.035) for sx in(-1,1) for sz in(-1,1)],*[ball((sx*(W+.0),.48,-1.135),(.05,.05,.05)) for sx in(-1,1)]),None,WDK,'wood3','frame'));return P
def quilt2(P,z0,seed=0.,br=0.):
    o=quilt(P,z0,seed,br);ms=cat(*[q[0] for q in o]);v=np.asarray(ms.vertices);f=np.asarray(ms.faces);z=v[f].mean(1)[:,2];b=(np.abs((z+3)%.30-.06)<.022)|(np.abs((z+3)%.30-.13)<.009);return [(trimesh.Trimesh(v,f[~b],process=False),None,CRI,'cloth','qa'),(trimesh.Trimesh(v,f[b],process=False),None,CRM,'cloth','qb')]
SKO=(P_['skin']*.60+P_['skindark']*.40).astype(np.uint8)
def him_(P,legs=True):
    p=[pose('h_skinc',P,SKO,'skin','skin'),pose('h_hair',P,GRYH,'hair','hair'),pose('h_brow',P,GRYH,'x','brow'),pose('b_tee',P,OLV,'cloth','tee')]
    return p+([pose('h_trou',P,OLV,'cloth','trou'),pose('h_boot',P,CRM,'x','sock')] if legs else [])
LY=dict(root=(0,.02,-.03),rroot=(-90,0,0),waist=(4,0,0),neck=(16,0,0),shL=(2,0,-10),shR=(2,0,10),elL=(-14,0,0),elR=(-14,0,0))
PR=dict(root=(0,.02,.02),rroot=(-88,0,0),waist=(50,0,0),neck=(4,0,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-34,0,0),elR=(-34,0,0),hipL=(-4,0,-3),hipR=(-4,0,3))
PR=dict(PR,neck=(16,0,0),elL=(-50,30,0),elR=(-50,-30,0),shL=(-6,0,-8),shR=(-6,0,8))
SE=dict(root=(-W_+.10,MT+.10,.16),rroot=(0,-90,0),hipL=(-86,0,-6),hipR=(-86,0,6),knL=(80,0,0),knR=(80,0,0),anL=(-6,0,0),anR=(-6,0,0),waist=(4,0,0),neck=(6,0,0))
CSD=camera(68,15,128,(0,.52,.0))
PLS_=[((.56,.84,-.62),1.25,.22),((WX+.10,1.2,.26),1.6,.12),((-1.6,1.9,.5),2.6,.35)]   # wall lamp, window, front fill
HIS=['skin','hair','brow','tee','trou','sock','qa','qb']
def lay(d,cam):
    e=d['e'];A=np.minimum(d['PL'][0]*1.5,1.5);B_=np.minimum(d['PL'][1]*1.3,1.2);F_=np.minimum(d['PL'][2]*1.25,1.2);nm=np.array(d['names']+['']);p=nm[d['pid']]
    v=.05+.66*d['v']+.26*np.minimum(.8*A+.7*F_,1.);a=pal_(d,v)*(np.array((.34,.34,.50))+q8(A)*np.array((.86,.54,.20))+q8(B_)*np.array((.12,.26,.46))+q8(F_)*np.array((.36,.32,.28)))
    a[e]=a[e]*.12+np.array([12,5,10]);k=p=='lshade';a[k]=np.array([255,214,120])*(.78+.22*d['v'][k][:,None])
    return dict(im=np.clip(a,0,255).astype(np.uint8),sky=(p=='tsky')|~d['m'],him=np.isin(p,HIS),Y=np.where(d['m'],d['X'][...,1],9).astype(np.float32))
def shot(ps,cam,o=1.,mouth=0.,brow=0.,gaze=0.,gy=0.,aon=12):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLS_);p=np.array(d['names']+[''])[d['pid']];paint(d,o,mouth,brow,gaze,gy)
    # grey the beard and hair paint
    k=d['ovm']&((p=='skin')|(p=='hair'))&(d['ovc'].max(-1)<70)&((d['A'][...,1]<.80)|(np.abs(d['A'][...,0])>.050)|(d['A'][...,1]>.838))&~((np.abs(d['A'][...,0])<.026)&(np.abs(d['A'][...,1]-.735)<.012));r_=np.random.default_rng(2);nz=gaussian_filter(r_.standard_normal(k.shape),(1.1,.5));nz/=nz.std();yr=d['A'][...,1];low=k&(yr<.715)&(r_.random(k.shape)<np.clip((.712-yr)/.022,0,1));d['ovm'][low]=False;k&=~low;d['ovc'][k]=GRYH[np.clip(1.2+7.*d['v']+1.0*nz,0,9).astype(int)[k]]
    k=p=='hair';d['ovm']|=k;d['ovc'][k]=GRYH[np.clip(1.2+7.*d['v']+1.3*nz,0,9).astype(int)[k]];return lay(d,cam)
PIL1=lambda:[pillow(0,MT+.06,-.84,0)]
PIL3=lambda:[pillow(0,MT+.075,-.66,0,sz=.33,h=.085),pillow(0,MT+.21,-.68,-16,sz=.30,h=.085,seed=2),pillow(0,MT+.36,-.66,-42,sz=.27,h=.08,seed=4)]
PLP=lambda L:[(m,None,CRM,'cloth','pil%d'%i) for i,m in enumerate(L)]
def sit(q,u=0.):
    # one knee swings freely; both hands rest on that thigh and slide a little
    P=dict(SE,knL=(80-46*q,0,0),anL=(-6+10*q,0,0),waist=(16,0,0),neck=(-4,6,0));f=poser(P);k=f(np.array([[.115,-.30,.085]],float),'h_trou')[0]
    P=hold(P,k+np.array([-.02,.035,.03+.03*u]),'L',dn=.4,down=(-1,-.3,-.2));return hold(P,f(np.array([[-.11,-.24,.10]],float),'h_trou')[0]+np.array([-.02,.03,0]),'R',dn=.4,down=(-1,-.4,.2))
if __name__=='__main__':
    base=shell_room()+bed_();o=[]
    def one(P,pil,z0,br=0.,seed=0.,cam=CSD,aon=12,**k):return shot(base+PLP(pil)+him_(P,z0 is None)+(quilt2(P,z0,seed,br) if z0 is not None else []),cam,aon=aon,**k)
    if 'test' in which:
        o=[one(LY,PIL1(),-.06,aon=5),one(PR,PIL3(),.10,aon=5,mouth=.7,brow=-1),one(sit(0),PIL3(),None,aon=5,gy=-.002)];print(time.time()-t0)
        cv2.imwrite(HERE+'t/r.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))

    sm=lambda q:q
    if 'wide' in which:
        L=[LY,mix(LY,PR,.35),mix(LY,PR,.75),PR,dict(PR,waist=(46,0,0),neck=(4,0,0))]
        for i,P in enumerate(L):o.append(one(P,PIL1() if i<1 else PIL3(),[-.06,.0,.06,.10,.10][i],br=1. if i==4 else 0,mouth=[0,.2,.25,.12,.28][i],brow=[0,-.5,-1,-1,-1][i],o=1.,aon=14));print(i,time.time()-t0,flush=True)
        for j,(q,u) in enumerate(((0,0),(.35,.4),(.75,1),(1,.6))):o.append(one(sit(q,u),PIL3(),None,mouth=.12,brow=.6,o=.8,aon=14));print(j,time.time()-t0,flush=True)
        pr=lambda P,v,n:proj(CSD,poser(P)(np.array([v],float),n))[0,:2].tolist()
        dump('wide',(o,dict(chest=pr(PR,(0,.44,.1),'b_tee'),chestl=pr(LY,(0,.44,.1),'b_tee'),knee=pr(sit(0),(.14,-.40,.05),'h_trou'),head=pr(PR,(0,.80,0),'h_hair'),lamp=proj(CSD,np.array([[WX-.16,.95,-.62]]))[0,:2].tolist(),win=proj(CSD,np.array([[WX+.1,.62,-.10],[WX+.1,1.58,.62]]))[:,:2].tolist(),R=CSD['R'],c=CSD['c'],ppm=CSD['ppm'])))

    CU=camera(38,6,470,(-.02,.50,-.36))
    if 'cut' in which or 'cu' in which:
        fr=[(.0,1.,0.),(.12,1.,.4),(.30,.95,1.)] ;fr=fr[2:] if 'cut' in which else fr+[(.12,.05,.4)]
        HP=dict(PR,waist=(49,0,0),neck=(17,-16,0));HP=hold(HP,poser(HP)(np.array([[-.03,.40,.235]],float),'b_tee')[0],'R',dn=.35,down=(.8,.5,.3));HP=hold(HP,np.array([.30,MT+.14,.10]),'L',dn=.3,down=(-.3,-.2,1))
        for mo,op,b in fr:o.append(one(dict(HP,waist=(50-2.*b,0,0),neck=(16+2*b,-16,0)),PIL3(),.10,br=b,cam=CU,mouth=mo,brow=-1.,o=op,gaze=-.0015,aon=6 if 'cut' in which else 16));print(time.time()-t0,flush=True)
        if 'cu' in which:dump('cu',o)
        cv2.imwrite(HERE+'t/cu.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
