"""the cot, ray traced together with the girl"""
from tod import *
SHE,PIL,WOOD,MAT,MET,BLK,TOY,TOYB=50,51,52,53,54,55,56,57
PAL.update({SHE:hx('1e2450 343e78 5260a0 7888c2 a0b0dc c4d0ee e0e8fa f8fbff'),PIL:hx('2c2a56 4a4a82 7274ac 9a9ed0 c0c6ea dee2f8 f4f6ff ffffff'),WOOD:hx('3a1c10 643420 925234 bc7a50 dca276 f2c8a0 fee6c8 fff6e6'),MAT:hx('10283a 1c4256 2c6076 428294 64a4b0 90c4ca bee0e0'),MET:hx('1c2430 3a4656 647486 94a4b4 c2ced8 e8eef2 ffffff'),BLK:hx('200e3c 381c62 56308a 784cb0 9c72ce c09ee4 e0ccf4'),TOY:hx('4a3428 7a5a46 a88468 ceac8c e8ceb0 f8e8d4 fffaf0'),TOYB:hx('0c0608 1a0e12')})
def sbox(c,s,r=.2,n=5,nz=0.,seed=0,sub_=0):
    """rounded cushion/box"""
    e=trimesh.creation.icosphere(sub_ or 5);v=np.asarray(e.vertices);q=np.sign(v)*np.abs(v)**(2/n);q/=np.maximum(1e-9,(np.abs(q)**n).sum(1,keepdims=True)**(1/n));v=q*np.array(s)
    if nz:v=v*(1+nz*(vn(q*1.0+9,2.2,seed)[:,None]*.6+vn(q+9,5.,seed+1)[:,None]*.4))
    return v+np.array(c),e.faces
def addw(S,v,f,mid,A=None):S.add(np.asarray(v)*np.array([1,-1,1]),f,np.c_[v,np.zeros(len(v))] if A is None else A,mid)
def tubew(S,a,b,r,mid,k=12):
    n=14;C=np.array(a)[None]*(1-np.linspace(0,1,n)[:,None])+np.array(b)[None]*np.linspace(0,1,n)[:,None];S.tube(C*np.array([1,-1,1]),r,mid,k=k)
ZF=1.75
def cot(S,toy=True,rails=True,pillow=True):
    # sheet over the mattress: a grid with folds, front edge rolls over
    nx,nz=190,80;X=np.linspace(-9.2,6.6,nx);u=np.linspace(0,1,nz);prof_z=np.interp(u,[0,.62,.70,.76,.80,1],[-2.9,ZF-.30,ZF-.05,ZF+.05,ZF+.06,ZF+.02]);prof_y=np.interp(u,[0,.62,.70,.76,.80,1],[0,0,-.06,-.22,-.40,-1.45]);from scipy.ndimage import gaussian_filter1d as g1;prof_z=g1(prof_z,2);prof_y=g1(prof_y,2)
    G=np.zeros((nx,nz,3));G[...,0]=X[:,None];G[...,1]=prof_y;G[...,2]=prof_z;P=np.stack([G[...,0],G[...,2]*1.+G[...,1],0*G[...,0]],-1);top=np.clip(1-(u-.55)/.1,0,1)
    f=.10*vn(P+20,.55,3)+.05*vn(P+20,1.5,5)+.045*np.sin(P[...,0]*2.1+2.5*vn(P+20,.6,7)+P[...,1]*1.3)*vn(P+30,.5,9);G[...,1]+=f*top;G[...,2]+=(f*.6+.05*np.sin(G[...,0]*4+3*vn(P+20,.7,8)))*(1-top)
    G[...,1]-=.16*np.exp(-((G[...,0]+1)/3.6)**2-((G[...,2])/1.3)**2);S.grid(G*np.array([1,-1,1]),np.concatenate([G,np.zeros((nx,nz,1))],-1),SHE)
    v,f=sbox((-1.3,-1.02,-.6),(8.1,.62,2.05),n=9);addw(S,v,f,MAT)
    if pillow:v,f=sbox((-6.7,.30,-.35),(1.75,.52,1.75),n=3.4,nz=.05,seed=4);addw(S,v,f,PIL)
    if rails:
        v,f=sbox((-1.3,-1.95,ZF-.05),(8.5,.30,.16),n=8);addw(S,v,f,WOOD);v,f=sbox((-1.3,3.9,-3.15),(8.5,.24,.20),n=8);addw(S,v,f,WOOD);v,f=sbox((-1.3,-1.6,-3.15),(8.5,.24,.20),n=8);addw(S,v,f,WOOD)
        for x in np.arange(-8.6,6.8,1.18):tubew(S,(x,-1.6,-3.15),(x,3.8,-3.15),.15,WOOD)
        for x in(-9.6,7.0):
            for z in(ZF-.1,-3.15):v,f=sbox((x,-1.6,z),(.26,6.0 if z<0 else 4.6,.26),n=8);addw(S,v,f,WOOD)
            for y in(4.0 if x<0 else 3.0,-1.9):v,f=sbox((x,y,-.7),(.2,.26,2.3),n=8);addw(S,v,f,WOOD)
            for z in np.arange(-2.4,1.4,.8):tubew(S,(x,-1.9,z),(x,4. if x<0 else 3.,z),.13,WOOD)
    if toy:rabbit(S,(3.1,.0,-1.9))
def rabbit(S,o):
    o=np.array(o,float)
    for c,s,m in(((0,.75,0),(.62,.72,.55),TOY),((0,1.75,.06),(.52,.48,.46),TOY),((-.24,2.65,-.02),(.15,.62,.12),TOY),((.30,2.55,-.02),(.15,.62,.12),TOY),((-.45,.32,.45),(.26,.24,.42),TOY),((.45,.32,.45),(.26,.24,.42),TOY),((-.62,.95,.2),(.18,.42,.2),TOY),((.62,.95,.2),(.18,.42,.2),TOY),((-.18,1.84,.47),(.055,.065,.05),TOYB),((.18,1.84,.47),(.055,.065,.05),TOYB),((0,1.66,.52),(.07,.05,.05),TOYB)):
        v,f=sbox(o+np.array(c),s,n=2.1,sub_=4);
        if c[1]>2.4:v[:,0]+=(v[:,1]-o[1]-2.1)*(-.25 if c[0]<0 else .45)
        addw(S,v,f,m)
def shadeC(q,scale,lid=0.,**k):
    d=shadeT(q,scale,lid,**k);pt=q['part'];A=q['A'];x,y,z=A[...,0],A[...,1],A[...,2];Pw=np.stack([x,y,z],-1);n1=vn(Pw+40,1.2,3);n2=vn(Pw+40,5.,5);n3=vn(Pw+40,16.,6);v=d['v'].astype(float)/255;pid=d['pid']
    b=light(q['N'],q['ao'],scale*(.012*n2+.005*n3),.05,.20,.54);bw=light(q['N'],q['ao'],.012*scale*np.sin(vn(Pw*np.array([.25,2.5,2.5])+40,1.6,8)*9),.22,.18,.55);bt=light(q['N'],q['ao'],.03*scale*n3,.02,.22,.52)
    for m,bb in((SHE,b),(PIL,b),(WOOD,bw),(MAT,b),(MET,bw),(BLK,bt),(TOY,bt),(TOYB,bw)):k_=pt==m;pid[k_]=m;v[k_]=bb[k_]
    # small printed stars on the sheet
    sx=(x*.9+.5*(np.floor(z*.9)%2))%1-.5;sz=(z*.9)%1-.5;s=(pt==SHE)&(np.abs(sx)*np.abs(sz)<.0016)&(np.hypot(sx,sz)<.17)&(y>-.3);pid[s]=BLK;v[s]=np.clip(v[s]*.75,0,1)
    e=edges(q['P'],q['m'],.16*scale)&(pt>50);e|=edges(q['P'],q['m'],.45*scale)&(pt==SHE);pid[e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);return d
ML=lie();wd=lambda *a:ML.T@nrm(a)
def slerpd(a,b,k):return nrm(nrm(a)*(1-k)+nrm(b)*k)
AK=[dict(ua=(.62,-.34,.62),la=(.93,-.10,.26),h=(.72,-.42,.55),d=(.35,.85,.30)),
    dict(ua=(.50,-.30,.82),la=(.72,-.30,.62),h=(.5,-.62,.55),d=(.5,.55,.6)),
    dict(ua=(.24,-.40,.90),la=(.30,-.93,.22),h=(.35,-.92,.15),d=(.25,.12,.95)),
    dict(ua=(.16,-.44,.88),la=(-.16,-.98,.10),h=(-.30,-.95,.0),d=(.05,.02,1)),
    dict(ua=(.18,-.43,.89),la=(.06,-1,.10),h=(.08,-1,.03),d=(.12,.05,1))]
def armp(u):
    """0 on the edge .. 4 hanging"""
    i=int(min(3,np.floor(u)));k=u-i;a,b=AK[i],AK[i+1];return {n:slerpd(a[n],b[n],k) for n in a}
def bedpose(u=0.,head_=(-58,4,0),curl=20,legs=0.):
    a=armp(u);P=dict(uaR=wd(*a['ua']),laR=wd(*a['la']),haR=(wd(*a['h']),wd(*a['d'])),uaL=wd(.55,.25,-.75),laL=wd(.75,.40,.55),haL=(wd(.75,.15,.62),wd(.1,.95,-.2)),curlL=16,curlR=curl,head=head_,ulR=wd(.92,.30,.22),llR=wd(.93,-.33,.10),ulL=wd(.90,.34,-.28),llL=wd(.93,-.36,-.10),ftR=(wd(.42,.80,.42),wd(-.85,.45,.1)),ftL=(wd(.45,.82,-.30),wd(-.85,.45,-.1)),toeR=-6,toeL=-6)
    return P
TB_=(0,.98,-.10)
RV=rot(-6,20)
def setdim(w,h):kid0.W=w;kid0.H=h
def shot(S,scale,c,w=300,h=520,R=RV,aon=12,**k):
    setdim(w,h);q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=w,h=h,aon=aon,aol=1.0*scale,scale=scale);d=shadeC(q,scale,**k);return shadeA(d,q,scale),q
if __name__=='__main__':
    import time;t=time.time();o=[]
    for u,l in((0,.5),(4,.5)):
        S,I=build(bedpose(u),lid=l,M=ML,T=TB_);cot(S);d,q=shot(S,34,(-1.2,.6,0),460,520,lid=l);im=tintT(d,.7 if u else 0);im[d['pid']==255]=(40,90,96);o.append(im);print(time.time()-t,flush=True)
    cv2.imwrite('a/t2.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
