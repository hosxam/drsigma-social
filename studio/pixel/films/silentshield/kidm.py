from mh import *
from skimage.measure import marching_cubes
SK,LIP,MOU,TON,EYE,HAIR,SUIT,OUTL,BROW,TRIM=range(30,40)
PAL={SK:hx('4a1c18 7a3426 a85440 cc7656 e4966e f2b48c fccfa8 ffe4c6 fff4e2'),LIP:hx('5a1a20 8a3834 b85c50 d88070 eea490 fcc8b4'),MOU:hx('1a0208 34060e 560e18 7c1a24 a03038'),TON:hx('6a1a28 9a3442 c45a62 e08084 f4aaa6'),EYE:hx('2a1a20 5a4450 a08c92 d8ccca f6f0ea ffffff'),HAIR:hx('0c0606 1a0e0c 2c1812 42261a 5c3826 7c5238 a07250'),SUIT:hx('32061e 641444 962c60 c04a7e de6e98 f096b4 fac2d2 fde8f0'),OUTL:hx('1a060c 1a060c'),BROW:hx('4a2418 6a3824 8a5038 a86c50'),TRIM:hx('0c3430 16564e 27807270'[:20]+' 4aa898 86d0c0 c6ece2')}
PAL[TRIM]=hx('0c3430 16564e 278072 4aa898 86d0c0 c6ece2')
PALE={SK:hx('3c2828 645048 8c7468 b09a8c cab8a8 dfd0c2 eee4d8 f8f2ea ffffff'),LIP:hx('48202c 704450 98707a b8969c d4b8ba ecdad8')}
V0,F0,G0,SKL,WT,BN=loadmh()
KA=.56
JAW=0.;SMILE=0.;WHO='boy'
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
    V=V0.copy();jr=np.radians(25*cry+29*JAW)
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
    V[:,1]+=JAW*fr*(.045*g(ax,.22)*g(y-6.68,.09));V[:,2]-=JAW*fr*.05*g(ax-.36,.14)*g(y-6.62,.2);V[:,0]-=JAW*fr*sx*.045*g(ax-.25,.10)*g(y-6.60,.14)
    V[:,1]+=SMILE*fr*(.095*g(ax-.27,.10)*g(y-6.6075,.13)+.05*g(ax-.42,.18)*g(y-6.95,.17));V[:,2]+=SMILE*fr*(.05*g(ax-.42,.16)*g(y-6.95,.15)-.02*g(ax-.27,.08)*g(y-6.6,.1));V[:,0]+=SMILE*fr*sx*.075*g(ax-.24,.11)*g(y-6.61,.13)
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
    sx=(x*1.9+np.floor(y*1.9)%2*.5)%1-.5;sy=(y*1.9)%1-.5;st=k&(np.hypot(sx,sy)<.13)&~tr;tin[st]+=(.20 if WHO=='girl' else 0.);bz=k&(((y+.04*np.sin(x*3))%.74)<.24)&(y<5.7);pi[bz&(WHO=='boy')]=TRIM;pass
    k=pt==2;pi[k]=SK;tin[k]+=(.03*n1)[k]
    h=pt==3;pi[h]=SK;tin[h]+=(.025*n1)[h]
    # inside of the mouth, lips
    my=6.6075;u=np.clip(ax/.258,0,2);up=.125*np.clip(1-u**2.0,0,1)**.8*(1-.20*g(x,.035));lo=-.105*np.clip(1-u**2.2,0,1)**.7;thr=np.where(y<6.53,1.455,1.50)-1.6*x*x;ins=h&(z<thr)&(ax<.255)&(y>6.40)&(y<6.97)&(z>.0);lp=h&~ins&(z>1.3)&(u<1)&(y-my<up)&(y-my>lo);pi[lp]=LIP;tin[lp]+=.05;gl[lp]=.3;pi[ins]=MOU;tin[ins]+=.02
    if cry<.05:sm=h&(np.abs(y-my)<.011)&(u<1.02)&(z>1.3);pi[sm]=OUTL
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
HL=dict(boy=([0,20,34,46,60,75,100,180],[7.92,7.90,7.82,7.66,7.30,7.24,7.02,6.78]),girl=([0,20,34,46,60,75,100,180],[7.70,7.72,7.74,7.60,7.25,7.20,6.98,6.80]))
def hairmesh(V):
    x,y,z=V0.T;c=V0[FB].mean(1);aa=np.degrees(np.arctan2(np.abs(c[:,0]),c[:,2]-.05));k=c[:,1]+.018*np.sin(c[:,0]*27)*(c[:,2]>.5)>np.interp(aa,*HL[WHO])
    q=trimesh.Trimesh(V,FB,process=False);cu=vn(V0,7.,3)+.6*vn(V0,13.,4);off=(.07+.12*ss(y,7.1,8.0)+.065*cu) if WHO=='boy' else (.08+.06*ss(y,7.1,8.0));P=V+np.asarray(q.vertex_normals)*off[:,None];f=FB[k];u,i=np.unique(f,return_inverse=True);m=trimesh.Trimesh(P[u],i.reshape(-1,3),process=False);m=m.subdivide()
    if WHO=='boy':w=np.asarray(m.vertices);m=trimesh.Trimesh(w+np.asarray(m.vertex_normals)*(.030*vn(w,11.,8))[:,None],m.faces,process=False)
    trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=2 if WHO=='boy' else 5);return m
def girl(cry=0.,lid=0.,turn=0.,nod=0.,roll=0.,mask=False):
    S=Scene();fl=np.array([1,-1,1]);(a,b),hand=body(0);S.add(a[0]*fl,a[1],np.c_[a[0],np.zeros(len(a[0]))],1)
    kb=b[0][:,1]>5.9;fb=b[1][kb[b[1]].all(1)&(np.abs(b[0][b[1]].mean(1)[:,0])<.6)];S.add(b[0]*fl,fb,np.c_[b[0],np.zeros(len(b[0]))],2)
    V=head(cry,lid,turn,nod,roll);k=(V0[:,1]>5.55)&((np.abs(V0[:,0])<.55)|(V0[:,1]>6.15));f=FB[k[FB].all(1)];tg=TG[f].all(1);S.add(V*fl,f[~tg],np.c_[V0,np.zeros(len(V0))],3);S.add(V*fl,f[tg],np.c_[V0,np.zeros(len(V0))],4)
    for v,f,d in eyes(turn,nod,roll):S.add(v*fl,f,np.c_[d,np.zeros(len(d))],5)
    m=hairmesh(V);h=np.asarray(m.vertices);S.add(h*fl,m.faces,np.c_[h,np.zeros(len(h))],6);P=np.array([0,6.6,.1]);R=rot(turn,nod,roll)
    for s in(1,-1):
        for (c,r) in(() if WHO=='boy' else (((1.02,7.72,-.05),(.16,.20,.20)),((1.24,7.52,-.02),(.24,.30,.26)),((1.33,7.12,.02),(.24,.32,.25)),((1.30,6.72,.05),(.17,.26,.18)))):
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
    sc=(pt==5)&(pid==EYE);ve=np.abs(vn(np.stack([x*2.2,y*7,z*2],-1),1.3,8))<.13;pid[sc&ve&(np.hypot(x,y)>.5)]=RED
    h=(pt==3)&(pid==SK);ax=np.abs(x);rim=h&(np.abs(ax-.308)<.215)&(np.abs(y-7.285)<.135)&(z>.9);d['rim']=(np.where(rim,1-np.clip(np.hypot((ax-.308)/.23,(y-7.285)/.15),0,1),0)*255).astype(np.uint8);nz=h&(z>1.45)&(np.hypot(x/.15,(y-6.95)/.10)<1);d['cheek']=np.maximum(d['cheek'],(nz*60).astype(np.uint8))
    k=pt==8;pl=np.abs(((y-6.32)/.155)%1-.5)<.10;pid[k]=MSK;v[k]=np.clip(b*1.08-.16*pl+.05,0,.99)[k];e=k&((np.abs(y-7.0)<.018));pid[e]=MSE;v[e]=.7;w=k&(np.abs(x)<.16)&(np.abs(y-6.985)<.030);pid[w]=EYE;v[w]=.9
    ed=edges(q['P'],q['m'],.10*scale)&np.isin(pt,(6,7,8));pid[ed]=OUTL;d['pid']=pid;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);d['mk']=pt==8;d['ry']=np.where((pt==3)|(pt==2),y,-9).astype(np.float32);d['rn']=(vn(A[...,:3],5.2,21)+.45*vn(A[...,:3],11.,22)).astype(np.float32);return d
def tint(d):
    im=color(d['pid'],d['v']/255.,PAL).astype(float);c=(d['cheek']/255.)[...,None]*.62;im=im*(1-c)+np.array([226,60,62])*c*(im.mean(-1,keepdims=True)/255*.6+.5);c=(d['rim']/255.)[...,None]*.75;im=im*(1-c)+np.array([200,50,56])*c;return np.clip(im,0,255).astype(np.uint8)

SUITS=dict(boy=hx('3a1c04 6a360a 9c5a12 cc841e eaac38 f8cc62 fee49a fff6d6'),girl=hx('0a2c34 125058 1e7a80 36a29e 62c4b8 98dece ccf0e4 f0fcf6'));TRIMS=dict(boy=hx('04283a 0a4a5e 187488 34a0ac 78ccc8 c8f0e6'),girl=hx('6a0c24 a01c3c d43c58 f06c7c fca4a8 ffdcd8'));HAIRS=dict(boy=hx('070508 100b0d 1c1214 2c1c1c 40291f 5a3a2a 7a5440'),girl=hx('100608 200c0c 361612 50241a 703626 965036 c07a56'))
LIPV=dict(u=None)
def lipix(V,scale,c):
    """screen place of the inner lip edge: upper mid, lower mid, corners"""
    f=lambda v:np.stack([(v[...,0]-c[0])*scale+W/2,H/2-(v[...,1]-c[1])*scale],-1);x,y,z=V0.T;k=(~TG)&(z>1.30)
    def near(px,py,up):
        d=np.hypot(x-px,(y-py)*1.5)+np.where(k&((y>6.6075) if up else (y<6.6075)),0,9);return f(V[d.argmin()])
    n=9;xs=np.linspace(-.225,.225,n);return np.array([near(a,6.625,True) for a in xs]),np.array([near(a,6.59,False) for a in xs])
def face_(who,jaw=0.,cry=0.,lid=0.,turn=0.,nod=0.,roll=0.,mask=False,gaze=(0,0),scale=118,c=(0,6.92),aon=16):
    global JAW,WHO;JAW=jaw;WHO=who;PAL[SUIT]=SUITS[who];PAL[TRIM]=TRIMS[who];PAL[HAIR]=HAIRS[who]
    S=girl(cry,lid,turn,nod,roll,mask);d=shade2(S,scale,c,cry,lid,aon,gaze);V=head(cry,lid,turn,nod,roll);u,l=lipix(V,scale,c);im=tint(d);return dict(im=im,ins=np.isin(d['pid'],(MOU,TON)),blk=d['pid']==OUTL,m=d['pid']!=255,mk=d['mk'],ry=d['ry'],rn=d['rn'],up=u,lo=l,skin=(d['pid']==SK)|(d['pid']==LIP))
TT=hx('6a5a58 a89a90 d8cec0 f4eee2 ffffff');TNG=hx('4a0c1c 7c2036 a83a4e cc5c68 e8848a f8b4b0');GUM=hx('5a1020 8a2434 b84450 dc6c70 f49c98');CHK=hx('2a0410 4c0a1a 761628 a02638 c83e4a e66460 f89488');THR=hx('0c0208 1c0410 340818 501020 701a2c')
_b=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];Yp,Xp=np.mgrid[0:H,0:W].astype(float)
def q_(v,p):return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(_b-.5)*.85),0,len(p)-1).astype(int)]
def mouth(d,jaw):
    """paint the inside: tongue flat, small milk teeth, red cheek lining each side ; returns grains (x,y) on the lining"""
    I=d['ins'].copy()
    if I.sum()<60:d['gr']=[];return d
    I=cv2.morphologyEx(I.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
    q=cv2.morphologyEx((I|d['blk']).astype(np.uint8),cv2.MORPH_OPEN,np.ones((4,4)));cc,lb=cv2.connectedComponents(q);yy,xx=np.nonzero(I);I=lb==lb[int(np.median(yy)),int(np.median(xx))]
    im=d['im'].astype(float);ys,xs=np.nonzero(I);cx=(xs.min()+xs.max())/2;w=(xs.max()-xs.min())/2+.5;tp=np.full(W,np.nan);bt=np.full(W,np.nan)
    for x in range(xs.min(),xs.max()+1):
        k=np.flatnonzero(I[:,x])
        if len(k):tp[x]=k[0];bt[x]=k[-1]
    ok=~np.isnan(tp);t=np.interp(np.arange(W),np.flatnonzero(ok),gf(tp[ok],2));b=np.interp(np.arange(W),np.flatnonzero(ok),gf(bt[ok],2));h=(b-t).max();u=(Xp-cx)/w;v=(Yp-t.min())/h;T=Yp-t[None];B=b[None]-Yp;n=vn(np.stack([Xp/w*3,Yp/w*3,0*Xp],-1),1.,3);n2=vn(np.stack([Xp/w*9,Yp/w*9,0*Xp],-1),1.,5)
    # cheek lining both sides, throat in the middle
    c=.30+.50*np.clip(np.abs(u)*1.15-.18,0,1)-.10*u+.06*n+.04*n2;im[I]=q_(c,CHK)[I];r=np.hypot(u/.44,(v-.40)/.36);k=I&(r<1);im[k]=q_(.15+.75*r**2+.05*n,THR)[k]
    k=I&(np.abs(r-1.02)<.10);im[k]=q_(.62-.2*u+.05*n,CHK)[k]                                      # arches
    k=I&(np.hypot(u/.075,(v-.26)/.17)<1);im[k]=q_(.70-1.6*u-.4*(v-.2),CHK)[k]                    # uvula
    # tongue
    ty=.60+.42*np.abs(u/.80)**2.4+.02*n;k=I&(np.abs(u)<.80)&(v>ty);g=.86-.42*u*0-.30*np.abs(u+.12)**1.3-.30*np.clip(v-ty-.10,0,1)-.35*np.exp(-((v-ty)/.035)**2)-.20*np.exp(-(u/.035)**2)*(v>ty+.05)+.07*n2+.05*n;im[k]=q_(g,TNG)[k];e=k&(v<ty+.030);im[e]=(60,8,22);s_=k&(np.hypot((u+.30)/.16,(v-ty-.12)/.035)<1);im[s_]=(255,206,200)
    # teeth: ten little uppers, ten lowers, gum line behind
    al=np.arcsin(np.clip(u,-1,1))
    for up in(1,0):
        D=T if up else B;arc=np.sqrt(np.clip(1-u*u,0,1));g0=(.045*h*arc if up else .03*h*arc);L=((.155 if up else .115)*h*np.clip(arc,.35,1));k=I&(np.abs(u)<.97)&(D<g0+L);im[k&(D<g0)]=q_(.55+.1*n,GUM)[k&(D<g0)];
        a=al/(.262);j=np.floor(a);f=np.abs(a-j-.5);rd=L*(1-.30*np.clip(f*2,0,1)**3.);tk=k&(D>=g0)&(D<g0+rd);sh=.95-.30*np.abs(u)**1.5-.10*u-.8*np.clip(f-.38,0,1)-.25*(D-g0)/np.maximum(L,1)*(not up);im[tk]=q_(sh,TT)[tk];gp=k&(D>=g0)&(f>.455);im[gp]=(92,40,48);e=I&(D>=g0+rd)&(D<g0+rd+1.6)&(np.abs(u)<.97)&~tk;im[e]=(44,6,18)
    r=np.random.default_rng(5);G=[]
    for i in range(26):
        a=r.uniform(.60,.90);y=r.uniform(.26,.62);x=cx+a*w;yy=t.min()+y*h
        if I[int(yy),int(x)] and I[int(yy),min(W-1,int(x)+2)]:G.append((x,yy))
    e=I&~(np.roll(I,1,0)&np.roll(I,-1,0)&np.roll(I,1,1)&np.roll(I,-1,1));im[e]=(40,6,16)
    d['im']=im.clip(0,255).astype(np.uint8);d['ins']=I;d['gr']=G;return d
def one(who,jaw=0.,**k):return mouth(face_(who,jaw,**k),jaw)
NEAR=dict(scale=205,c=(0,6.88))
if __name__=='__main__':
    if len(sys.argv)>1:
        o=[one('boy',1,lid=-.15,nod=-5,aon=6),one('boy',1,lid=-.15,nod=-5,aon=6,**NEAR),one('girl',.6,lid=-.15,nod=-5,aon=6,**NEAR),one('boy',.0,lid=-.15,aon=6,**NEAR)]
        for q in o:
            q['im'][~q['m']]=(40,60,90)
            for x,y in q['gr']:q['im'][int(y),int(x)]=(255,255,255)
        cv2.imwrite(OUT+'st.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
    else:
        import time;t=time.time();D={}
        J=[0,.2,.45,.7,.9,1.]
        P0_=OUT+'a/kids.pkl'
        if os.path.exists(P0_):D=pickle.load(open(P0_,'rb'))
        for w in(() if D else ('boy','girl')):
            D[w+'N']=[one(w,j,lid=-.15,nod=-5*j,**NEAR) for j in J];print(w,time.time()-t,flush=True)
            F=[(0,0,-.15,0,0,0,0),(0,0,.45,0,0,0,0),(0,0,1,0,0,0,0),(0,0,-.15,14,2,0,0)]
            D[w]=[one(w,a,cry=b,lid=c_,turn=e,nod=f,roll=g_,mask=bool(m_)) for a,b,c_,e,f,g_,m_ in F]
            D[w+'O']=[one(w,j,lid=-.15,nod=-5*j) for j in J]
        C_=[(.25,0,.2,3,2,0,0),(.45,0,.8,5,7,2,0),(.65,0,1,5,11,3,0),(.5,0,1,3,8,1,0),(.25,0,.7,1,4,0,0)]
        D['boyC']=[one('boy',a,cry=b,lid=c_,turn=e,nod=f,roll=g_) for a,b,c_,e,f,g_,m_ in C_];print(time.time()-t,flush=True)
        D['boyM']=[one('boy',0,lid=c_,mask=True) for c_ in(-.15,.5,1)]
        for v in D.values():
            for q in v:q.pop('up',0);q.pop('lo',0);q.pop('blk',0)
        pickle.dump(D,open(OUT+'a/kids.pkl','wb'));print(time.time()-t)
        for v in D.values():
            for q in v:q['im'][~q['m']]=(40,60,90)
        cv2.imwrite(OUT+'st.png',cv2.resize(np.concatenate([D['boyC'][2]['im'],D['boyM'][0]['im'],D['girl'][3]['im'],D['girl'][2]['im'],D['boyN'][2]['im']],1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
