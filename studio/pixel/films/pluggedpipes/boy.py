from mh import *
from skimage.measure import marching_cubes
SK,LIP,MOU,TON,EYE,HAIR,SUIT,OUTL,BROW,TRIM=range(30,40)
PAL={SK:hx('4a1c18 7a3426 a85440 cc7656 e4966e f2b48c fccfa8 ffe4c6 fff4e2'),LIP:hx('5a1a20 8a3834 b85c50 d88070 eea490 fcc8b4'),MOU:hx('1a0208 34060e 560e18 7c1a24 a03038'),TON:hx('6a1a28 9a3442 c45a62 e08084 f4aaa6'),EYE:hx('2a1a20 5a4450 a08c92 d8ccca f6f0ea ffffff'),HAIR:hx('0c0606 1a0e0c 2c1812 42261a 5c3826 7c5238 a07250'),SUIT:hx('32061e 641444 962c60 c04a7e de6e98 f096b4 fac2d2 fde8f0'),OUTL:hx('1a060c 1a060c'),BROW:hx('4a2418 6a3824 8a5038 a86c50'),TRIM:hx('0c3430 16564e 27807270'[:20]+' 4aa898 86d0c0 c6ece2')}
PAL[TRIM]=hx('0c3430 16564e 278072 4aa898 86d0c0 c6ece2')
PALE={SK:hx('3c2828 645048 8c7468 b09a8c cab8a8 dfd0c2 eee4d8 f8f2ea ffffff'),LIP:hx('48202c 704450 98707a b8969c d4b8ba ecdad8')}
V0,F0,G0,SKL,WT,BN=loadmh()
KA=.42;SMI=.35
def _eye():
    F=[];g=''
    for l in open(M_+'mh.obj'):
        if l[:2]=='g ':g=l.split()[1]
        elif l[:2]=='f ' and g=='helper-l-eye':F+=[int(x.split('/')[0])-1 for x in l.split()[1:]]
    q=V0[np.unique(F)];c=(q.max(0)+q.min(0))/2;return np.abs(c),np.ptp(q[:,1])/2
EC,ER=_eye()
FB=F0[(G0=='body')|(G0=='helper-tongue')];TG=np.isin(np.arange(len(V0)),np.unique(F0[G0=='helper-tongue']))
def wts(n):
    w=np.zeros(len(V0));a=np.array(WT[n]);w[a[:,0].astype(int)]=a[:,1];return w
def ry(a):c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
g=lambda d,w:np.exp(-(d/w)**2)
def head(cry=0.,lid=0.,turn=0.,nod=0.,roll=0.):
    """cry 0..1 jaw and frown ; lid 0 open 1 closed"""
    V=V0.copy();jr=np.radians(25*cry)
    # jaw group
    J=np.array(BN['jaw'][0]);x,y,z=V0.T;ax=np.abs(x);dl=.0008+1.5*np.clip(ax-.232,0,1)+.35*np.clip(1.30-z,0,1)*(ax>.25);wj=ss(-(y-6.6075),-dl,dl)*ss(z,.25,1.0)*(1-.0*ax);wj=np.where(TG,1.,wj);R=ry(jr);Q=(V-J)@R.T+J;V=V+(Q-V)*wj[:,None]
    # lids
    for sd,s in(('L',1),('R',-1)):
        e=np.array(BN['orbicularis03.'+sd][0])
        for n,a in(('orbicularis03.',58),('orbicularis04.',-17)):
            w=np.clip(wts(n+sd),0,1);R=ry(np.radians(a*lid));Q=(V-e)@R.T+e;V=V+(Q-V)*w[:,None]
    x,y,z=V0.T;fr=ss(z,.7,1.2)
    # scream: brows down and in, cheeks up, mouth square and wide
    ax=np.abs(x);sx=np.sign(x)
    V[:,1]+=cry*fr*(-.035*g(ax-.30,.2)*g(y-7.45,.12)-.075*g(ax-.25,.09)*g(y-6.6,.13)+.065*g(ax-.42,.2)*g(y-7.02,.17));V[:,2]+=cry*fr*(.06*g(ax-.42,.18)*g(y-7.02,.15)+.035*g(ax-.09,.07)*g(y-7.46,.10));V[:,0]+=cry*fr*sx*(.075*g(ax-.24,.12)*g(y-6.66,.12)-.02*g(ax-.15,.1)*g(y-7.5,.1))
    # infant proportions
    x,y,z=V.T.copy();y1=np.interp(y,[5.2,5.9,6.05,6.45,6.66,6.93,7.29,7.6,8.0,8.5],[5.75,6.18,6.30,6.60,6.745,6.95,7.215,7.56,8.09,8.72])
    ax=np.abs(x);face=ss(z,.5,1.1);eyew=sum(g(np.hypot(x-s*.308,(y-7.29)*1.1),.27) for s in(1,-1))*face
    sc=np.interp(y,[5.4,6.0,6.4,6.8,7.2,7.6,8.1,8.5],[.72,.98,1.17,1.22,1.18,1.24,1.32,1.32]);x1=x*sc;z1=.1+(z-.1)*np.interp(y,[5.4,6.1,6.6,7.3,7.8,8.5],[.75,.93,.97,1.0,1.13,1.16])
    mid=g(x,.62)*face;x1=x1-(x*(sc-1.0))*mid*g(y-6.67,.20)*.95
    for s in(1,-1):
        k=g(np.hypot(x-s*.308,(y-7.29)),.26)*face;x1+=k*(x-s*.308)*.34;y1+=k*(y-7.29)*.62
    # short flat nose
    ns=g(x,.16)*face;z1-=ns*(.10*g(y-7.18,.17)+.085*g(y-6.94,.12));y1+=ns*.035*g(y-6.93,.08);x1+=.10*x*g(y-6.92,.08)*ns
    # cheeks and little chin
    for s in(1,-1):
        c=g(x-s*.47,.27)*g(y-6.76,.26)*ss(z,.45,1.0);z1+=.15*c;x1+=s*.11*c;y1-=.02*c
    z1-=.07*g(x,.25)*g(y-6.2,.16)*face;z1+=.07*g(y-7.9,.35)*ss(z,.5,1.2)
    V=V*(1-KA)+np.stack([x1,y1,z1],1)*KA;P=np.array([0,6.6,.1]);R=rot(turn,nod,roll);return (V-P)@R.T+P
def eyes(turn,nod,roll):
    P=np.array([0,6.6,.1]);R=rot(turn,nod,roll);o=[]
    for s in(1,-1):
        r_=ER*(1-KA)+.205*KA;m=trimesh.creation.icosphere(4,r_);c=np.array([s*EC[0],EC[1],EC[2]])*(1-KA)+np.array([s*.366,7.215,1.245])*KA;v=m.vertices*np.array([1,1,.94]);o.append(((v+c-P)@R.T+P,m.faces,m.vertices/r_))
    return o
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def body(p,ph=0.,amp=0.):
    """p 0 relaxed .. 1 knees drawn up. returns (V,F,suitmask) meshes"""
    lo=np.array([-2.5,.4,-1.1]);hi=np.array([2.5,6.9,2.9]);n=(118,150,92);G=[np.linspace(lo[i],hi[i],n[i],dtype=np.float32) for i in range(3)];x,y,z=np.meshgrid(*G,indexing='ij')
    def cap(a,b,r1,r2):
        a=np.array(a,np.float32);b=np.array(b,np.float32);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    L=lambda a,b:np.array(a)*(1-p)+np.array(b)*p
    d=smin(cap((-.32,5.45,.0),(.32,5.45,.0),.68,.68),cap((0,4.55,.16),(0,4.1,.18),.88,.92),.5);d=smin(d,cap((-.3,3.55,.05),(.3,3.55,.05),.66,.66),.45);s_=None;hand=[]
    for i,sd in enumerate((1,-1)):
        w=np.sin(ph*2*np.pi+i*2.4)*amp;w2=np.cos(ph*2*np.pi+i*1.7)*amp
        sh=np.array([sd*.78,5.72,.05]);el=L((1.50,5.02,.15),(1.55,5.05,.75));wr=L((1.72,5.88+.05*i,.45),(1.36,5.72,1.42));el=el*[sd,1,1]+[0,w*.10,0];wr=wr*[sd,1,1]+[w*.14,w2*.16,0]
        d=smin(d,cap(sh,el,.40,.33),.22);d=smin(d,cap(el,wr,.33,.25),.10)
        u=wr-el;u/=np.linalg.norm(u);hand.append((wr,u,sd))
        hp=np.array([sd*.42,3.42,.15]);kn=L((1.22,2.62,.75),(.80,4.28,1.62))*[sd,1,1]+[0,w*.18,w2*.1];an=L((.86,1.62,.30),(.50,3.12,1.95))*[sd,1,1]+[w2*.06,w*.22,0];ft=an+L((.10,-.32,.34),(.12,-.42,.42))*[sd,1,1]
        d=smin(d,cap(hp,kn,.50,.38),.20);d=smin(d,cap(kn,an,.37,.27),.07);d=smin(d,cap(an,ft,.27,.21),.10)
    d+=.012*np.sin(y*21+x*6+2*np.sin(x*4))*np.exp(-((z-.3)/2)**2)
    h=None
    for wr,u,sd in hand:
        c=wr+u*.36;f=np.array([-sd*.5,0,.87]);f-=u*(f@u);f/=np.linalg.norm(f);l=np.cross(u,f);q=cap(wr,wr+u*.2,.17,.19);q=smin(q,cap(c-l*.10,c+l*.10,.17,.17),.08)
        for j in range(4):
            a=c+l*(-.165+.11*j)+u*.17;b=a+f*.15+u*.02;e=b-u*.17+f*.03;q=np.minimum(q,np.minimum(cap(a,b,.075,.072),cap(b,e,.072,.062)))
        a=c+l*(.2 if sd>0 else -.2)-u*.05;q=smin(q,cap(a,a-l*(.24 if sd>0 else -.24)+f*.20+u*.03,.075,.062),.03);h=q if h is None else np.minimum(h,q)
    nk=cap((0,6.2,-.05),(0,6.7,.0),.42,.42);h=np.minimum(h,nk);o=[]
    for q in(d,h):V,F,_,_=marching_cubes(q,0.,spacing=tuple((hi-lo)/(np.array(n)-1)));o.append((V+lo,F))
    return o,hand
def scene(cry,lid,p,ph=0.,amp=0.,turn=0.,nod=0.,roll=0.):
    S=Scene();fl=np.array([1,-1,1]);(a,b),hand=body(p,ph,amp);S.add(a[0]*fl,a[1],np.c_[a[0],np.zeros(len(a[0]))],1);S.add(b[0]*fl,b[1],np.c_[b[0],np.zeros(len(b[0]))],2)
    V=head(cry,lid,turn,nod,roll);k=(V0[:,1]>5.55)&((np.abs(V0[:,0])<.55)|(V0[:,1]>6.15));f=FB[k[FB].all(1)];tg=TG[f].all(1);S.add(V*fl,f[~tg],np.c_[V0,np.zeros(len(V0))],3);S.add(V*fl,f[tg],np.c_[V0,np.zeros(len(V0))],4)
    for v,f,d in eyes(turn,nod,roll):S.add(v*fl,f,np.c_[d,np.zeros(len(d))],5)
    return S
def shade_(q,scale,gaze=(0,0),cry=0.,lid=0.):
    m,pt,A=q['m'],q['part'],q['A'];x,y,z=A[...,0],A[...,1],A[...,2];ax=np.abs(x);pid=np.full((H,W),255,np.uint8);n1=vn(A[...,:3],3.,3);n2=vn(A[...,:3],22.,5);n3=vn(A[...,:3],9.,7);ht=np.zeros((H,W));tin=np.zeros((H,W));pi=np.full((H,W),255);gl=np.full((H,W),.10)
    k=pt==1;pi[k]=SUIT;ht[k]=((.9*n3+.5*n1)*scale/55)[k];tr=k&(((ax<.045)&(y<5.9)&(y>3.4)&(z>.3)));sn=k&(np.hypot(x,((y+.2)%.42)-.21)<.045)&(z>.3)&(y>3.4);
    sx=(x*1.9+np.floor(y*1.9)%2*.5)%1-.5;sy=(y*1.9)%1-.5;st=k&(np.hypot(sx,sy)<.13)&~tr;pass
    k=pt==2;pi[k]=SK;tin[k]+=(.03*n1)[k]
    h=pt==3;pi[h]=SK;tin[h]+=(.025*n1)[h]
    # inside of the mouth, lips
    my=6.6075;u=np.clip(ax/.258,0,2);up=SMI*x*x+.125*np.clip(1-u**2.0,0,1)**.8*(1-.20*g(x,.035));lo=SMI*x*x-.105*np.clip(1-u**2.2,0,1)**.7;thr=np.where(y<6.53,1.455,1.50)-1.6*x*x;ins=h&(z<thr)&(ax<.255)&(y>6.40)&(y<6.97)&(z>.0);lp=h&~ins&(z>1.3)&(u<1)&(y-my<up)&(y-my>lo);pi[lp]=LIP;tin[lp]+=.05;gl[lp]=.3;pi[ins]=MOU;tin[ins]+=.02
    if cry<.05:sm=h&(np.abs(y-my-SMI*x*x)<.011)&(u<1.02)&(z>1.3);pi[sm]=OUTL
    k=pt==4;pi[k]=TON;tin[k]+=.05
    if lid>.8:cl_=h&(np.abs(ax-.308)<.185)&(z>1.)&(np.abs(y-(7.275+.55*(ax-.308)**2*(1 if cry<.4 else -1)))<.011);pi[cl_]=OUTL
    # brows, hair
    by=(7.535+.10*(ax-.10)-1.1*np.clip(ax-.30,0,1)**1.6)*(1-cry)+cry*(7.60-.34*(ax-.10)-.5*np.clip(ax-.36,0,1)**1.5);br=h&(z>.9)&(np.abs(y-by)<.030*(1-.4*(ax-.1)/.4))&(ax>.12)&(ax<.50)&(n2>-.35);pi[br]=BROW;tin[br]+=.22
    fw=h&(cry>.4)&(z>1.1)&(np.abs(ax-.045-.03*np.sin((y-7.4)*9))<.013)&(np.abs(y-7.47)<.10);tin[fw]-=.12;fw=h&(cry>.4)&(z>1.)&(np.abs(ax-.33-.35*(6.86-y))<.016)&(y>6.60)&(y<6.92);tin[fw]-=.12
    hl=7.93-.42*ss(ax,.45,.8)-.9*ss(-z,-.55,.1)+.02*np.sin(x*11);d=y-hl+.10*n3+.05*n2;ear=(ax>.80)&(y<7.45);hb=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];hr=h&~ear&(d>0)&(hb<.12+d*1.3);pi[hr]=HAIR;ht[h&(d>0)]+=(1.3*np.sin(x*34+y*9+n1*3)*scale/70)[h&(d>0)];tin[hr]+=.10
    # soft blush
    bl=g(ax-.45,.17)*g(y-6.88,.15)*(z>.8);tin[h]-=(.035*bl)[h]
    v=light(q['N'],q['ao'],ht,0,.20,.56)
    N=q['N'];sp=np.clip(N@HH,0,1);v+=gl*sp**30*.6
    # eyes : direction coords
    k=pt==5
    if k.any():
        gx,gy=gaze;r=np.hypot(x-gx,y-gy);pi[k]=EYE;v[k]=np.clip(.62+.25*q['ao']+.1*N[...,1],0,.97)[k];ir=k&(r<.56)&(z>0);v[ir]=0;pi[ir]=HAIR;v[ir]=(.30+.38*np.clip(-(y-gy)*1.6,-.4,1)+.12*np.sin(np.arctan2(y-gy,x-gx)*17))[ir];pu=k&(r<.27)&(z>0);v[pu]=0;pi[pu]=OUTL;li=ir&(r>.47);v[li]*=.4;hi=k&(np.hypot(x-gx+.20,y-gy-.22)<.13)&(z>0);pi[hi]=EYE;v[hi]=.99;up=k&(y>.42);v[up]*=.75
    if k.any() and lid>.8:
        pi[k]=SK;v[k]=(light(q['N'],q['ao'],None,0,.20,.56)-.10+.10*np.clip(y,-.6,.6))[k];ln=k&(np.abs(y+.16+.0*x-.28*x*x*(1 if cry<.4 else -1.2))<.075);pi[ln]=OUTL
    e=edges(q['P'],m,.10*scale);o=m&(pi!=255);pid[o]=pi[o];pid[e&~ins&(pt!=5)&~lp]=OUTL
    return dict(pid=pid,v=(np.clip(v+tin*(pt!=5),0,1)*255).astype(np.uint8),cheek=(np.where(h,bl,0)*255).astype(np.uint8))

RED,MSK,MSE,TEAR=41,42,43,44
PAL[EYE]=hx('4a1a22 8a4448 c07a78 e4aaa2 f6d0c6 ffeee6');PAL[RED]=hx('6a0e18 9c1c24 c83434 e45a50');PAL[MSK]=hx('0e3a4a 1a5a6c 2e7e90 4ea2b0 7cc4cc aee0e2 dcf4f4 ffffff');PAL[MSE]=hx('24404e 4a7280 8ab0bc');PAL[TEAR]=hx('7ab4dc c8e8fa ffffff')
def rest_n():
    m=trimesh.Trimesh(V0,FB,process=False);return np.asarray(m.vertex_normals)
NR=rest_n()
def hairmesh(V):
    x,y,z=V0.T;ax=np.abs(x);a=np.degrees(np.arctan2(ax,z-.05));hl=np.interp(a,[0,20,34,46,60,75,100,180],[7.86,7.84,7.80,7.68,7.34,7.34,7.12,6.85]);c=V0[FB].mean(1);ax_=np.abs(c[:,0]);aa=np.degrees(np.arctan2(ax_,c[:,2]-.05));k=(c[:,1]+.05*np.sin(c[:,0]*31)*(c[:,2]>.6)>np.interp(aa,[0,20,34,46,60,75,100,180],[7.86,7.84,7.80,7.68,7.34,7.34,7.12,6.85]))
    q=trimesh.Trimesh(V,FB,process=False);off=.05+.09*ss(y,7.0,7.9);P=V+np.asarray(q.vertex_normals)*off[:,None];f=FB[k];u,i=np.unique(f,return_inverse=True);m=trimesh.Trimesh(P[u],i.reshape(-1,3),process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=5);return m
def body2():
    lo=np.array([-2.4,.6,-1.3]);hi=np.array([2.4,6.9,1.6]);n=(130,170,80);G=[np.linspace(lo[i],hi[i],n[i],dtype=np.float32) for i in range(3)];x,y,z=np.meshgrid(*G,indexing='ij')
    def cap(a,b,r1,r2):
        a=np.array(a,np.float32);b=np.array(b,np.float32);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    d=smin(cap((-.55,5.25,0),(.55,5.25,0),.55,.55),cap((-.35,3.6,.05),(.35,3.6,.05),.72,.72),.5);d=smin(d,cap((-.38,4.9,.0),(-.38,2.2,.05),.66,.76),.3);d=smin(d,cap((.38,4.9,.0),(.38,2.2,.05),.66,.76),.3);d=smin(d,cap((-.38,2.,.05),(.38,2.,.05),.78,.78),.6);d=smin(d,cap((0,5.6,-.05),(0,6.,-.05),.62,.46),.25)
    for s in(1,-1):d=smin(d,smin(cap((s*1.02,5.28,0),(s*1.5,3.7,.05),.46,.40),cap((s*1.5,3.7,.05),(s*1.35,2.0,.5),.40,.34),.1),.14)
    d=smin(d,np.sqrt((np.hypot(x,(z+.02)*1.02)-.50)**2+(y-5.98-.10*z*-1)**2)-.13,.06)
    d+=.014*np.sin(y*9+x*5+2*np.sin(x*3))*np.exp(-((z-.3)/2)**2)
    h=cap((0,5.6,-.05),(0,6.7,.0),.43,.42);o=[]
    for q in(d,h):V,F,_,_=marching_cubes(q,0.,spacing=tuple((hi-lo)/(np.array(n)-1)));o.append((V+lo,F))
    return o,None
def girl(cry=0.,lid=0.,turn=0.,nod=0.,roll=0.,mask=False):
    S=Scene();fl=np.array([1,-1,1]);(a,b),hand=body2();S.add(a[0]*fl,a[1],np.c_[a[0],np.zeros(len(a[0]))],1)
    kb=b[0][:,1]>5.9;fb=b[1][kb[b[1]].all(1)&(np.abs(b[0][b[1]].mean(1)[:,0])<.6)];S.add(b[0]*fl,fb,np.c_[b[0],np.zeros(len(b[0]))],2)
    V=head(cry,lid,turn,nod,roll);k=(V0[:,1]>5.55)&((np.abs(V0[:,0])<.55)|(V0[:,1]>6.15));f=FB[k[FB].all(1)];tg=TG[f].all(1);S.add(V*fl,f[~tg],np.c_[V0,np.zeros(len(V0))],3);S.add(V*fl,f[tg],np.c_[V0,np.zeros(len(V0))],4)
    for v,f,d in eyes(turn,nod,roll):S.add(v*fl,f,np.c_[d,np.zeros(len(d))],5)
    m=hairmesh(V);h=np.asarray(m.vertices);S.add(h*fl,m.faces,np.c_[h,np.zeros(len(h))],6);P=np.array([0,6.6,.1]);R=rot(turn,nod,roll)
    for s in(1,-1):
        for (c,r) in():
            e=trimesh.creation.icosphere(3);v=e.vertices*np.array(r)+np.array(c)*[s,1,1];v=(v-P)@R.T+P;S.add(v*fl,e.faces,np.c_[v,np.zeros(len(v))],6 if r[0]>.165 else (7 if c[1]>7.6 else 6))
    if mask:
        q=V@R.T.T if 0 else (V-P)@R+P;ok=(V0[:,2]>.2)&(V0[:,1]>5.9)&(V0[:,1]<7.4)&~TG&np.isin(np.arange(len(V0)),np.unique(FB));vv=q[ok];U,Yv=np.linspace(-1,1,60),np.linspace(0,1,40);G=np.zeros((60,40,3));ys=lambda k:np.interp(k,[0,1],[6.30,7.03])
        for i,u in enumerate(U):
            for j,k in enumerate(Yv):
                yy=ys(k);xx=u*np.interp(k,[0,.3,.85,1],[.50,.66,.70,.58]);d_=np.hypot(vv[:,0]-xx,vv[:,1]-yy);n_=d_<.10;G[i,j]=(xx,yy,vv[n_,2].max() if n_.any() else vv[d_.argmin(),2])
        z_=gf(G[...,2],3.2,mode='nearest');G[...,2]=np.maximum(z_,gf(G[...,2],1.2,mode='nearest'))+.07+.05*(1-U[:,None]**2);r=G.copy();G=(G-P)@R.T+P;S.grid(G*fl,np.concatenate([r,np.zeros((60,40,1))],-1),8)
    return S
def shade2(S,scale,c,cry=0.,lid=0.,aon=16,gaze=(0,0)):
    q=S.cast(c=(c[0],-c[1],0),aon=aon,aol=.55*scale,scale=scale);S2=S;d=shade_(q,scale,gaze,cry,lid);pt,A=q['part'],q['A'];pid,v=d['pid'],d['v'].astype(float)/255;x,y,z=A[...,0],A[...,1],A[...,2];n=vn(np.stack([x*30,y*4,z*30],-1),1.,4);b=light(q['N'],q['ao'],np.where(pt==8,.006,.020)*scale*n,.25,.12,.56)
    k=pt==6;pid[k]=HAIR;v[k]=np.clip(b+.10*n+.02,0,.99)[k];k=pt==7;pid[k]=TRIM;v[k]=b[k]
    # bloodshot whites, sore lid rims, red nose
    sc=(pt==5)&(pid==EYE);ve=np.abs(vn(np.stack([x*2.2,y*7,z*2],-1),1.3,8))<.13;pass
    h=(pt==3)&(pid==SK);ax=np.abs(x);rim=h&False&(np.abs(ax-.308)<.215)&(np.abs(y-7.285)<.135)&(z>.9);d['rim']=(np.where(rim,1-np.clip(np.hypot((ax-.308)/.23,(y-7.285)/.15),0,1),0)*255).astype(np.uint8);nz=h&False&(z>1.45)&(np.hypot(x/.15,(y-6.95)/.10)<1);d['cheek']=np.maximum(d['cheek'],(nz*60).astype(np.uint8))
    k=pt==8;pl=np.abs(((y-6.32)/.155)%1-.5)<.10;pid[k]=MSK;v[k]=np.clip(b*1.08-.16*pl+.05,0,.99)[k];e=k&((np.abs(y-7.0)<.018));pid[e]=MSE;v[e]=.7;w=k&(np.abs(x)<.16)&(np.abs(y-6.985)<.030);pid[w]=EYE;v[w]=.9
    ed=edges(q['P'],q['m'],.10*scale)&np.isin(pt,(6,7,8));pid[ed]=OUTL;d['pid']=pid;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);d['mk']=pt==8;return d
def tint(d):
    im=color(d['pid'],d['v']/255.,PAL).astype(float);c=(d['cheek']/255.)[...,None]*.62;im=im*(1-c)+np.array([226,60,62])*c*(im.mean(-1,keepdims=True)/255*.6+.5);c=(d['rim']/255.)[...,None]*.75;im=im*(1-c)+np.array([200,50,56])*c;return np.clip(im,0,255).astype(np.uint8)

PAL[SUIT]=hx('0c1638 182a5e 28468c 3c68b4 5c90d2 8cb8e6 bcd8f4 e8f4fe');PAL[TRIM]=hx('7a3a0c b0601a dc8c2c f4b850 fcdc8c fff2c8');PAL[HAIR]=hx('080508 140d12 22161a 36221f 4e3226 6c4a34 90684a')
_sh=shade_
def shade_(q,scale,gaze=(0,0),cry=0.,lid=0.):
    d=_sh(q,scale,gaze,cry,lid);k=(q['part']==1);y=q['A'][...,1];x=q['A'][...,0];b=k&(((y+.05*np.sin(x*3))%.62)<.20)&(y<5.75);p=d['pid'];p[k]=SUIT;p[b]=TRIM;p[k&(np.hypot(x,(y-6.05)*1.1)<.62)&(y>5.5)]=OUTL if 0 else SUIT;return d
def tint2(d):
    im=color(d['pid'],d['v']/255.,PAL).astype(float);return im.astype(np.uint8)
if __name__=='__main__':
    B=dict(scale=74,c=(0,6.35));F=[(0,-.2,0,0,0),(0,.5,0,0,0),(0,1,0,0,0),(0,-.2,-12,3,2),(0,.5,-12,3,2),(0,1,-12,3,2)]
    if len(sys.argv)>1:F=F[3:4]
    o=[]
    for cry,l,a,n_,r in F:d=shade2(girl(cry,l,a,n_,r),cry=cry,lid=l,aon=16,**B);o.append(dict(im=tint2(d),m=d['pid']!=255));print(len(o),flush=True)
    if len(sys.argv)==1:pickle.dump(o,open(OUT+'a/boy.pkl','wb'))
    cv2.imwrite(OUT+'a/k.png',cv2.resize(np.concatenate([np.where(q['m'][...,None],q['im'],90) for q in o],1)[...,::-1].astype(np.uint8),None,fx=2,fy=2,interpolation=0))
