from mh import *
from skimage.measure import marching_cubes
SK,LIP,MOU,TON,EYE,HAIR,SUIT,OUTL,BROW,TRIM=range(30,40)
PAL={SK:hx('4a1c18 7a3426 a85440 cc7656 e4966e f2b48c fccfa8 ffe4c6 fff4e2'),LIP:hx('5a1420 8a2832 b84a50 d87070 ee9a92 fcc4b8'),MOU:hx('1a0208 34060e 560e18 7c1a24 a03038'),TON:hx('6a1a28 9a3442 c45a62 e08084 f4aaa6'),EYE:hx('2a1a20 5a4450 a08c92 d8ccca f6f0ea ffffff'),HAIR:hx('140a08 24120c 3a2014 54301e 70442c 8e5e3e'),SUIT:hx('3a2a1a 6e5226 a47e34 d0a84c eccb70 f8e29a fef2c6 fffbea'),OUTL:hx('1a060c 1a060c'),BROW:hx('4a2418 6a3824 8a5038 a86c50'),TRIM:hx('0c3430 16564e 27807270'[:20]+' 4aa898 86d0c0 c6ece2')}
PAL[TRIM]=hx('0c3430 16564e 278072 4aa898 86d0c0 c6ece2')
PALE={SK:hx('3c2828 645048 8c7468 b09a8c cab8a8 dfd0c2 eee4d8 f8f2ea ffffff'),LIP:hx('48202c 704450 98707a b8969c d4b8ba ecdad8')}
V0,F0,G0,SKL,WT,BN=loadmh()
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
    V=np.stack([x1,y1,z1],1);P=np.array([0,6.6,.1]);R=rot(turn,nod,roll);return (V-P)@R.T+P
def eyes(turn,nod,roll):
    P=np.array([0,6.6,.1]);R=rot(turn,nod,roll);o=[]
    for s in(1,-1):
        m=trimesh.creation.icosphere(4,.205);c=np.array([s*.366,7.215,1.245]);v=m.vertices*np.array([1,1,.92]);o.append(((v+c-P)@R.T+P,m.faces,m.vertices/.205))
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
def shade(S,scale,c,gaze=(0,0),aon=16,cry=0.,lid=0.):
    q=S.cast(c=(c[0],-c[1],0),aon=aon,aol=.55*scale,scale=scale);m,pt,A=q['m'],q['part'],q['A'];x,y,z=A[...,0],A[...,1],A[...,2];ax=np.abs(x);pid=np.full((H,W),255,np.uint8);n1=vn(A[...,:3],3.,3);n2=vn(A[...,:3],22.,5);n3=vn(A[...,:3],9.,7);ht=np.zeros((H,W));tin=np.zeros((H,W));pi=np.full((H,W),255);gl=np.full((H,W),.10)
    k=pt==1;pi[k]=SUIT;ht[k]=((.9*n3+.5*n1)*scale/55)[k];tr=k&(((ax<.045)&(y<5.9)&(y>3.4)&(z>.3)));pi[tr]=TRIM;sn=k&(np.hypot(x,((y+.2)%.42)-.21)<.045)&(z>.3)&(y>3.4);
    sx=(x*1.9+np.floor(y*1.9)%2*.5)%1-.5;sy=(y*1.9)%1-.5;st=k&(np.hypot(sx,sy)<.13)&~tr;pi[st]=TRIM;tin[st]+=.12;pi[sn]=EYE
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
WIDE=dict(scale=53,c=(0,4.95));CLOSE=dict(scale=112,c=(0,6.75))
if __name__=='__main__':
    if sys.argv[1]=='t':
        o=[]
        for a,cf in(((0,0,0),WIDE),((1,1,1,.2,1,4),WIDE),((0,0,0),CLOSE),((1,1,1,.2,1,4),CLOSE)):
            d=shade(scene(*a),**cf,aon=10,cry=a[0],lid=a[1]);im=color(d['pid'],d['v']/255.,PAL);im[d['pid']==255]=(120,140,160);o.append(im)
        cv2.imwrite('/tmp/sb/b.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:
        o=dict(cw=[],cc=[],tw=[],calmw=[],calmc=[])
        LD=1
        for i in range(8):
            f=i/8;j=.5+.5*np.sin(f*2*np.pi);S=scene(.72+.28*j,1,1,f,1.,5*np.sin(f*2*np.pi),-3+3*np.cos(f*2*np.pi),4*np.sin(f*2*np.pi+1));o['cw'].append(shade(S,**WIDE,cry=1,lid=LD));o['cc'].append(shade(S,**CLOSE,cry=1,lid=1));print(i,flush=True)
        for i in range(6):f=(i+1)/7;LD=float(ss(f,0,.5));S=scene(.75*ss(f,.0,.6),float(ss(f,0,.5)),f,f*.3,f*.6);o['tw'].append(shade(S,**WIDE,cry=float(ss(f,0,.6)),lid=LD))
        for l,gz in((0,(0,0)),(0,(.22,.0)),(.55,(0,0)),(1,(0,0))):
            S=scene(0,l,0,0,0,gz[0]*30,0,0);o['calmw'].append(shade(S,**WIDE,gaze=gz,lid=l));o['calmc'].append(shade(S,**CLOSE,gaze=gz,lid=l))
        pickle.dump(o,open(OUT+'baby.pkl','wb'));print('ok')
