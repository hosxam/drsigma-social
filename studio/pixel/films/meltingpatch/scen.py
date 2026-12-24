"""inside the artery, the patch, the crowd, the balance, the box: everything that moves"""
import sys;sys.path.insert(0,'/home/claude/px/vid/meltingpatch')
from hrtx import *
from scipy.spatial import Delaunay
VP='/home/claude/px/vid/meltingpatch/'
RIMV=np.tile(B8+.5,(VH//8+1,VW//8+1))[:VH,:VW]
OLI=(24,6,14)
# ---------------------------------------------------------------- scissors and beads
def scissors(im,x,y,ang,op,sc=1.,awake=1.,sh=True):
    """ang radians: way the blades point; op half opening in radians"""
    a=awake;mixc=lambda c,g:tuple(int(g[i]+(c[i]-g[i])*a) for i in range(3));BL=[mixc(c,g) for c,g in(((120,138,176),(52,56,84)),((206,220,238),(92,98,130)),((255,255,255),(128,134,164)))];HD=[mixc(c,g) for c,g in(((6,84,96),(40,42,68)),((36,196,190),(74,80,112)),((178,255,236),(112,118,150)))]
    ca=lambda p,t:np.stack([p[:,0]*math.cos(t)-p[:,1]*math.sin(t),p[:,0]*math.sin(t)+p[:,1]*math.cos(t)],1)*sc+[x,y]
    P=lambda q:np.round(q).astype(np.int32)
    if abs(x-150)>240 or abs(y-260)>330:return
    for s in(-1,1):
        t=ang+s*op;bl=np.array([(-3,s*3.2),(5,s*4.8),(20,s*3.8),(34,-s*.6),(5,-s*1.4),(-3,-s*2.6)],float);ar=np.array([(0,s*2.6),(-15,-s*4.2),(-18,-s*8.),(-14,-s*9),(1,-s*2.2)],float);c=ca(np.array([(-24.,-s*10.)]),t)[0];e=ca(np.array([(5,-s*.4),(32,-s*.2)],float),t);r=8.2*sc
        for w in(1,0):
            if w:
                cv2.polylines(im,[P(ca(bl,t))],True,OLI,3);cv2.fillPoly(im,[P(ca(bl,t))],OLI);cv2.polylines(im,[P(ca(ar,t))],True,OLI,3);cv2.circle(im,tuple(P(c)),int(r+2.5),OLI,-1)
            else:
                cv2.fillPoly(im,[P(ca(bl,t))],BL[1]);cv2.line(im,tuple(P(e[0])),tuple(P(e[1])),BL[2],1);cv2.fillPoly(im,[P(ca(ar,t))],HD[1]);cv2.circle(im,tuple(P(c)),int(r+.5),HD[1],-1);cv2.ellipse(im,tuple(P(c)),(int(r),int(r)),0,170,300,HD[2],1);cv2.ellipse(im,tuple(P(c)),(int(r),int(r)),0,0,120,HD[0],1)
                cv2.circle(im,tuple(P(c)),int(r-3),OLI,-1);cv2.circle(im,tuple(P(c)),int(max(1,r-4)),(56,12,30),-1)
    q=P(np.array([x,y]));cv2.circle(im,tuple(q),max(2,int(3*sc)),OLI,-1);im[max(0,q[1]-1):q[1]+1,max(0,q[0]-1):q[0]+1]=BL[2]
DRG=[ball(r,'06124a 1a35a8 3a6cf0 6fb0ff c0e8ff ffffff',(4,8,40)) for r in(3.4,4.4,5.4)]
THB=[ball(r,'4a2402 9a5a08 dc9a1c ffd050 fff0a8 ffffff',(50,20,4)) for r in(3.6,4.6,5.4)]
RCD=RB[1];RCO=RB[0]
def thread(im,a,b,bow,cut=0.,w=3,dim=0.):
    """one fibrin thread; cut 0 whole .. 1 gone"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;n=np.array([-d[1],d[0]]);u=np.linspace(0,1,13)[:,None];C=a+d*u+n*bow*4*u*(1-u);c=[(92,40,30),(int(238-60*dim),int(208-70*dim),int(146-40*dim)),(255,int(246-50*dim),int(206-50*dim))]
    seg=[C] if cut<=0 else []
    if 0<cut<1:
        k=.5*(1-cut**.6);L=a+d*(u*k)+n*(bow*4*u*k*(1-u*k)+.22*cut*np.sin(u*5)*u);R=b-d*(u*k)+n*(bow*4*u*k*(1-u*k)-.22*cut*np.sin(u*5)*u);seg=[L,R]
    for S_ in seg:
        P=[np.round(S_).astype(np.int32)];cv2.polylines(im,P,False,c[0],w+2);cv2.polylines(im,P,False,c[1],w)
        if w>2:cv2.polylines(im,[P[0]-[0,1]],False,c[2],1)
# ---------------------------------------------------------------- the artery with the big clot
def _artery(hw=112):
    wv=5*np.sin(Y/47.)+3*np.sin(Y/21.+1);dv=np.abs(X-150-wv)-hw;im=musc(9,.2,'140612 281024 421a3a 60284e 7e3a62 9c5278 ba7090').astype(np.uint8);k=dv<=46;w=wall(np.clip(dv,0,99),Y*1.02+3*np.sin(Y/9),3);im[k]=w[k];k=dv<=0
    l=ramp(np.clip(.60-.50*np.abs((X-150-wv)/hw)**2.2+.06*noise(H,W,3,9)+.10*noise(H,W,22,3),0,.99),hx('0c0210 1a0618 2c0c22 42142c 5a1e36 742a40'),.9);im[k]=l[k];return im.astype(np.uint8)
ARTB=_artery()
CC=np.array([150.,262.]);RR=np.array([100.,112.])
def _net(seed,n,cc,rr,md):
    r=np.random.default_rng(seed);P=[]
    while len(P)<n:
        a,q=r.uniform(0,6.283),r.uniform(0,1)**.5;p=np.array([math.cos(a)*q,math.sin(a)*q])
        if all(np.hypot(*((p-z)*rr))>md for z in P):P.append(p)
        md*=.9985
    P=np.array(P);E=set()
    for t in Delaunay(P*rr).simplices:
        for i in range(3):E.add(tuple(sorted((int(t[i]),int(t[(i+1)%3])))))
    E=[e for e in E if np.hypot(*((P[e[0]]-P[e[1]])*rr))<md*2.6];return P,E,r
CLT=hx('1c0408 380810 5a0e18 801822 a02a2c bc443c d26652')
_t0,_,_=cells(H,W,11,10,CLT,(30,4,12),8,jit=.45);_cn=noise(H,W,5,21);_cn2=noise(H,W,11,22);CBT=np.where((RIM<.62)[...,None],_t0,ramp(np.clip(.40+.12*_cn+.10*_cn2,0,.99),CLT,.8)).astype(np.uint8)
class Clot:
    def __init__(s,seed=5,n=38,nc=118,cc=CC,rr=RR,md=30,cmd=15):
        s.cc,s.rr=np.array(cc,float),np.array(rr,float);s.P,s.E,r=_net(seed,n,s.cc,s.rr,md);s.Er=np.array([np.hypot(*(.5*(s.P[a]+s.P[b]))) for a,b in s.E]);s.bow=r.uniform(-.10,.10,len(s.E));s.fr=r.random(len(s.E))<.6
        C=[];m=cmd
        while len(C)<nc:
            a,q=r.uniform(0,6.283),r.uniform(0,1)**.5*1.05;p=np.array([math.cos(a)*q,math.sin(a)*q])
            if all(np.hypot(*((p-z)*s.rr))>m for z in C):C.append(p)
            m*=.9992
        s.C=np.array(C);s.Cr=np.hypot(*s.C.T);s.Ck=r.integers(0,8,nc);s.Cv=r.uniform(.8,1.25,nc);s.Cs=r.uniform(-1,1,nc);s.o=np.argsort(-s.Er)
    def plan(s,t0,t1,keep=.42,nsc=7,home=None):
        """who cuts what and when; keep = radius of the core that stays"""
        s.t0,s.t1,s.keep,s.nsc=t0,t1,keep,nsc;L=[i for i in s.o if s.Er[i]>keep];s.tc=np.full(len(s.E),1e9)
        for k,i in enumerate(L):s.tc[i]=t0+(t1-t0)*(k+.5)/len(L)
        s.job=[[] for _ in range(nsc)];pos=[None]*nsc
        for k,i in enumerate(L):
            m=s.mid(i);f=[j for j in range(nsc) if len(s.job[j])<=k//nsc];j=min(f,key=lambda j:0 if pos[j] is None else np.hypot(*(pos[j]-m)));s.job[j].append(i);pos[j]=m
        s.tr=np.where(s.Cr>keep+.04,t0+.10+(t1-t0)*np.clip((1.05-s.Cr)/(1.01-keep),0,1),1e9);return s
    def mid(s,i):a,b=s.E[i];return s.cc+.5*(s.P[a]+s.P[b])*s.rr
    def draw(s,im,t,sh=1.,beat=0.,grow=0.,flow=95.,dimc=0.,jig=1.,right=0.):
        """sh = size of what is left"""
        fr=lp(1.,s.keep,cl((t-s.t0)/(s.t1-s.t0+1e-6))) if s.t1<1e8 else 1.
        if fr>.06:
            D=np.hypot((X-s.cc[0])/s.rr[0],(Y-s.cc[1])/s.rr[1])/sh+.07*_cn2+.03*_cn+.02*math.sin(t*2.2);o=D<fr*1.05+.05;im[o]=(22,4,14);o=D<fr*1.05;L_=(X-s.cc[0])/s.rr[0]*.6+(Y-s.cc[1])/s.rr[1]*.8;im[o]=np.clip(CBT*(1.05-.38*np.clip(L_/sh,-1,1))[...,None],0,255).astype(np.uint8)[o]
        w=lambda p,i=0:s.cc+p*s.rr*sh*(1+.012*math.sin(t*2.6+i))+np.array([1.2*math.sin(t*1.7+i),1.4*math.sin(t*2.1+i*1.3)])*jig
        for f in(0,1):
            for j in range(len(s.C)):
                if (j%3==0)!=(f==0) and f==0:continue
                if f==1 and j%3==0:continue
                q=t-s.tr[j];p=w(s.C[j],j)
                if q>0:
                    if q>3:continue
                    v=q**1.35;p=p+np.array([s.Cs[j]*26*min(1,q*1.3)+right*flow*v*.8,-flow*s.Cv[j]*v*(1-right)])
                M.spr(im,(RCO if q>.12 or j%3 else RCD)[int(s.Ck[j]+(t*2.4 if q>0 else 0))%8],*p)
            for i,(a,b) in enumerate(s.E):
                if s.fr[i]!=bool(f):continue
                c=cl((t-s.tc[i])/.34) if t>s.tc[i] else 0
                if c<1:thread(im,w(s.P[a],a),w(s.P[b],b),s.bow[i],c,3 if f else 2,.35*(1-f))
        for a in range(len(s.P)):
            live=[i for i,e in enumerate(s.E) if a in e and t<s.tc[i]+.1]
            if live:p=w(s.P[a],a).round().astype(int);cv2.circle(im,tuple(p),3,(92,40,30),-1);cv2.circle(im,tuple(p),2,(250,226,170),-1)
    def snippers(s,im,t,home,wake,sc=.95,leave=None):
        for j,J in enumerate(s.job):
            h=np.array(home[j%len(home)],float);aw=ss(t,wake[j%len(wake)],wake[j%len(wake)]+.16);T_=[wake[j%len(wake)]+.10]+[s.tc[i] for i in J];Q=[h]+[s.mid(i) for i in J];A=[1.2*j]
            for i in J:
                a,b=s.E[i];d=(s.P[b]-s.P[a])*s.rr;g=math.atan2(d[1],d[0])+math.pi/2;g=min((g+k*math.pi for k in(-2,-1,0,1,2)),key=lambda q:abs(q-A[-1]));A.append(g)
            k=int(np.searchsorted(T_,t))
            if k==0:p,g=h+np.array([3*math.sin(t*1.6+j),4*math.sin(t*1.3+2*j)]),A[0]+.25*math.sin(t*1.1+j);op=.06+.30*aw
            elif k<len(T_):
                u=ss(t,T_[k-1],T_[k]-.03);p=Q[k-1]*(1-u)+Q[k]*u;g=lp(A[k-1],A[k],u);op=.50*math.sin(math.pi*cl((t-T_[k-1])/(T_[k]-T_[k-1]+1e-6)))**.6+.05
            else:
                q=t-T_[-1];p=Q[-1]+np.array([(j%3-1)*22*q,-(60 if leave is None else leave)*q**1.4]);g=A[-1]+.5*q;op=.10+.10*math.sin(t*5+j)
            scissors(im,p[0]-6*math.cos(g),p[1]-6*math.sin(g),g,op,sc,aw)
_r=np.random.default_rng(3);FC=[(_r.uniform(-1,1),_r.uniform(0,1),int(_r.integers(8)),_r.uniform(.8,1.25),_r.uniform(0,6.3)) for _ in range(150)]
def stream(im,t,n,sprs,v=110.,x0=150,hw=100,block=None,off=0,spin=2.,y0=560,y1=-30):
    """things carried up the vessel; block = (centre, radii) they have to pass round"""
    for i in range(n):
        u,p,k,vv,ph=FC[(i+off)%150];y=y0-((p*(y0-y1)+v*vv*t)%(y0-y1));x=x0+u*hw+3*math.sin(t*1.5+ph)
        if block is not None:
            c,r=block;d=(y-c[1])/r[1]
            if abs(d)<1:
                e=r[0]*math.sqrt(1-d*d)+6;q=x-c[0]
                if abs(q)<e:x=c[0]+math.copysign(min(e,hw+4),q if abs(q)>1 else 1)
        M.spr(im,sprs[int(k+t*spin*vv)%len(sprs)],x,y)
def arrive(im,t,ta,n,B,tgt,src=(150,600),spread=90,dur=.7,gap=.03,hold=True):
    """beads that fly in and stick to the targets"""
    for i in range(n):
        q=(t-ta-gap*i)/dur
        if q<=0:continue
        g=tgt[i%len(tgt)];u,_,k,_,ph=FC[i%150];s=np.array([src[0]+u*spread,src[1]]);e=1-(1-min(1,q))**2.2;p=s*(1-e)+np.array(g)*e+np.array([14*math.sin(3.1*e+ph)*(1-e),0])
        if q<1 or hold:M.spr(im,B[i%3],p[0],p[1]+(1.2*math.sin(t*3+ph) if q>=1 else 0))
BIG=Clot()
HOME=[(58,430),(96,462),(140,436),(178,470),(222,440),(250,398),(48,378),(118,500),(210,498)]
# ---------------------------------------------------------------- small vessel with a patched tear
GY0,GY1=222,300
def _small(brain):
    ed=182+5*np.sin(Y/33.)+2.5*np.sin(Y/13.+2);lf=26+4*np.sin(Y/29.+1);r=np.random.default_rng(4)
    if brain:T_=cells(H,W,21,19,hx('3a1c34 5a3050 7e4a68 a2687e c48c96 dcb0ae f2d8cc'),(42,16,38),14,nuc=(3.6,3,[(70,34,96),(110,60,140),(160,110,190)],.55))[0]
    else:T_=cells(H,W,24,20,hx('10222c 1a3642 26505a 366e74 4e8e8e 74b0a8 aad4c6'),(8,18,28),11,nuc=(4,3,[(24,40,84),(44,72,130),(90,126,184)],.55))[0]
    im=T_.astype(np.uint8);d=X-ed;INT=hx('6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6');k=(d>0)&(d<30);p=((Y+3*np.sin(Y/9))/27)%1;n=noise(H,W,2,5)
    c=ramp(np.clip(.72+.22*np.cos((p-.5)*6.283)+.03*n-.05*d,0,.99),INT,.6);k1=k&(d<11);im[k1]=c[k1];nu=k1&(np.abs(p-.5)<.2)&(np.abs(d-6)<2.4);im[nu]=(96,40,104);im[nu&(d<5.6)]=(158,88,156);im[k1&(p<.06)]=(96,20,40);im[(d>0)&(d<1.8)]=(255,226,214)
    k2=k&(d>=11);v=.5+.26*np.sin(d*1.1+1.6*np.sin(Y*.06))+.07*n;m=ramp(np.clip(v,0,.99),hx('2c0612 541020 821e2c ae363c d25c54 f09078'),.7);im[k2]=m[k2];im[(np.abs(d-11)<1)]=(58,10,28);im[np.abs(d-30)<1.1]=(26,6,20)
    L=d<=0;l=ramp(np.clip(.62-.5*np.abs((X-104)/82)**2.2+.05*noise(H,W,3,9),0,.99),hx('16040a 300810 50101a 741a24 942a2e'),.9);im[L]=l[L];q=X<lf;dl=lf-X;c=ramp(np.clip(.72+.22*np.cos((p-.2)*6.283)-.05*dl,0,.99),INT,.6);im[q]=c[q];im[q&(dl<1.8)]=(255,226,214);im[q&(dl>13)]=ramp(np.clip(.5+.26*np.sin(dl*1.1),0,.99),hx('2c0612 541020 821e2c ae363c d25c54 f09078'),.7)[q&(dl>13)]
    # the tear, ragged
    g=(np.abs(Y-(GY0+GY1)/2-2*np.sin(X/3.)-1.5*np.sin(X/1.7))<(GY1-GY0)/2-6*np.clip((d)/30,0,1))&(d>-1)&(d<36);gl=ramp(np.clip(.34+.05*n,0,.99),hx('16040a 300810 50101a 741a24'),.9);im[g]=gl[g];e=(cv2.dilate(g.astype(np.uint8),np.ones((5,5)))>0)&~g&(d>0)&(d<32);im[e]=(255,196,170)
    return im.astype(np.uint8)
SMB=[_small(0),_small(1)]
PLG=dict(cc=(196,261),rr=(40,50))
def plug(seed):return Clot(seed,17,40,PLG['cc'],PLG['rr'],17,11)
BLM=noise(H,W,9,17)*.5+noise(H,W,3,18)*.25
def bloom(im,q,c=(236,262),R=120.,k=.86):
    """soft red stain in tissue"""
    if q<=0:return
    d=np.hypot((X-c[0])*1.0,(Y-c[1])*.80)+22*BLM;v=np.clip((R*q-d)/(26+18*q),0,1)*k;m=(RIM<v)&(X>205)
    im[m]=np.clip(im[m]*np.array([.62,.18,.22])+(np.array([70,2,12])+BLM[...,None]*np.array([34,6,10]))[m],0,255).astype(np.uint8)
def patchscene(t,P,brain=0,tl=1e9,ts=1e9,travel=1.,sciss=True,home=((70,470),(120,500),(60,60)),wake=(0,0,0),drug=None):
    """tl: the patch lets go"""
    im=SMB[brain].copy();q=t-tl;bloom(im,ss(q,-.1,1.3)*.95 if q>0 else 0);stream(im,t,34,RCO,96*travel,104,62)
    if drug is not None:stream(im,t,int(16*ss(t,drug,drug+.5)),DRG,120,104,58,off=60)
    if q>0:                                                   # blood runs out of the hole
        for i in range(26):
            u,p,k,v,ph=FC[i+30];s=(q*1.7*v-p*.7)
            if s<0:continue
            s=s%1.0 if s<4 else 0;x=150+s*130;y=261+u*(16+44*max(0,s-.35))+3*math.sin(ph+t*3);M.spr(im,RCO[int(k+t*2)%8],x,y) if s<.93 else None
    cc=P.cc.copy()
    if q>0:P.cc=cc+np.array([-46*ss(q,0,.5),-150*q**1.7]);
    if q<1.8:P.draw(im,t,1.,flow=70,jig=.6)
    P.cc=cc
    if sciss:P.snippers(im,t,home,wake,.80,leave=90)
    return im
# ---------------------------------------------------------------- crowd: 1,000 + 1,000 people, counted
NC,NR=50,20;assert NC*NR==1000
_c=np.random.default_rng(21);HB_L=[]
while len(HB_L)<20:
    i=int(_c.integers(1000));r,c=divmod(i,50)
    if 1<=r<=18 and 1<=c<=48 and all(abs(r-j//50)>=3 or abs(c-j%50)>=4 for j in HB_L):HB_L.append(i)
HITA=[13*50+17,6*50+36];HITB=sorted(HB_L,key=lambda i:i%50)
assert len(set(HITA))==2 and len(set(HITB))==20
PER=np.array([[0,1,1,0],[0,1,1,0],[1,1,1,1],[1,1,1,1]],bool)
PL9=np.array([[int(a) for a in r] for r in('01110','01110','01110','00000','11111','11111','01110','01010','01010')],np.uint8)
def crowd(v,t,x0,y0,hits,nlit,acc=(255,70,84),base=0.):
    """one panel; every person drawn; returns how many are lit"""
    lit=set(hits[:nlit]);p=np.zeros((NR*5,NC*5,3),np.uint8);p[:]=(12,24,30);cnt=0;tot=0
    for i in range(1000):
        r,c=divmod(i,NC);s=.5+.5*math.sin(t*1.6+c*.21+r*.4);b=(np.array([84,156,152])*(.78+.22*s)).astype(int);tot+=1
        if i in lit:continue
        p[r*5:r*5+4,c*5:c*5+4][PER]=b;p[r*5:r*5+2,c*5+1:c*5+3]=np.minimum(255,b+42)
    assert tot==1000;v[y0-3:y0+103,x0-3:x0+253]=(26,44,52);v[y0-1:y0+101,x0-1:x0+251]=(12,24,30);v[y0:y0+100,x0:x0+250]=p
    for i in lit:
        r,c=divmod(i,NC);x,y=x0+c*5,y0+r*5;cnt+=1;yy,xx=y-3,x-1;v[yy-2:yy+11,xx-3:xx+9]=(12,24,30);o=np.zeros((13,10),np.uint8);o[2:11,2:7]=PL9;k=cv2.dilate(o,np.ones((3,3)))>0;z=v[yy-2:yy+11,xx-2:xx+8];z[k]=(8,12,18);z[o>0]=(255,88,96);z[2:4,3:5]=(255,176,160);z[6,2:5]=(255,150,150)
    assert cnt==nlit;return cnt
# ---------------------------------------------------------------- glass man
OG=pk('org');_g=OG['pan'];_pq=(_g['im'].sum(-1)<150)&_g['m'];_yy=np.arange(60)[:,None]*np.ones((1,130));_g['im'][_pq]=ramp(np.clip(.25+.5*np.abs(np.arange(130)-60)/70.*np.ones((60,1)),0,.99),hx('3a1a08 5e300c 844a12 aa681c cc8a2c'),.8)[_pq];GBG=ramp(np.clip(.30+.10*noise(H,W,24,8)+.30*np.exp(-((X-150)**2+(Y-230)**2)/26000),0,.99),hx('0a0614 160c26 26163c 3a2256 523072'),.9).astype(np.uint8)
GP='120a26 201440 36225e 523688 7650b0 a078d0 d0b0f0'
def _lay(im,o,k=1.,tint=(30,16,54)):m=o['m'];im[m]=(o['im'][m]*k+np.array(tint)*(1-k)).astype(np.uint8)
def _man():
    im=glass(OG['sk']['z'],OG['sk']['m'],GBG,GP,520.);_lay(im,OG['lung'],.62);_lay(im,OG['brain'],.85);_lay(im,OG['hr'],.85);_lay(im,OG['art'],1.);return im
SHO=OG['sk']['m']&(Y>418+3*np.sin(X/13.));_sv=ramp(np.clip(.42+.16*np.sin(X/7.+3*np.sin(Y/40.))+.10*noise(H,W,7,5)-.18*np.abs(X-150)/110.,0,.99),hx('0c0a24 18163e 26245c 363680 4c4ca4 6c6cc4'),.8)
def shorts(im):im[SHO]=_sv[SHO];e=SHO&~(cv2.erode(SHO.astype(np.uint8),np.ones((3,3)))>0);im[e]=(150,140,220);b=SHO&(Y<426+3*np.sin(X/13.));im[b]=(108,104,196);return im
MANG=shorts(_man())
WY=OG['way'];sm2=lambda *n:sm_(np.concatenate([WY[k] if f else WY[k][::-1] for k,f in n]),200,2.)
WAYS_=[sm2(('aoc',1)),sm2(('carL',1),('mcaL',1)),sm2(('carR',1),('mcaR',1)),sm2(('armL',1)),sm2(('armR',1)),sm2(('iliL',1)),sm2(('iliR',1)),sm2(('renL',1)),sm2(('renR',1)),sm2(('smaL',1)),sm2(('carL',1),('acaL',1)),sm2(('carR',1),('acaR',1))]
DS=[ball(r,'06124a 1a35a8 3a6cf0 6fb0ff c0e8ff ffffff',(4,8,40)) for r in(1.6,2.1,2.7)]
def glassman(t,q,hot=0.):
    """q seconds since the drug left the heart"""
    im=MANG.copy()
    for w,(P,s0,d) in enumerate(zip(WAYS_,(0,.12,.12,.14,.14,.55,.55,.40,.40,.42,.14,.14),(.7,.75,.75,.85,.85,.8,.8,.35,.35,.4,.7,.7))):
        n=26 if w in(0,3,4,5,6) else 18
        for i in range(n):
            u=(q-s0)/d-i*.055
            if u<=0:continue
            u=u%1.4 if u<30 else 0
            if u<1:p=P[int(u*199)];M.spr(im,DS[(i+w)%3],p[0]+1.2*math.sin(i*2.4),p[1]+1.2*math.sin(i*1.7))
    return shorts(im)
TEARS=[(124,60),(178,56),(38,250),(262,250),(176,200),(118,292),(186,292),(116,430),(186,440),(156,330)]
def _head():
    im=glass(OG['hsk']['z'],OG['hsk']['m'],GBG,GP,300.);im=im.copy();_lay(im,OG['hart'],.9);_lay(im,OG['hbr'],1.);return im
HEADG=_head();HSP=OG['hspot'];HBM=OG['hbr']['m']
def headbleed(t,q):
    im=HEADG.copy()
    if q>0:
        d=np.hypot(X-HSP[0],(Y-HSP[1])*1.1)+9*BLM;R=8+46*q;v=np.clip((R-d)/(8+10*q),0,1)*.92;m=(RIM<v)&HBM;g=(im@np.array([.3,.59,.11]))[...,None];im[m]=np.clip(g*np.array([.66,.11,.16])+np.array([52,0,10])+BLM[...,None]*np.array([26,4,8]),0,255).astype(np.uint8)[m]
        for j in(0,.5):
            r=((t*.9+j)%1);cv2.circle(im,(int(HSP[0]),int(HSP[1])),int(R+4+r*22),(255,int(150-80*r),int(140-70*r)),1)
    return im
# ---------------------------------------------------------------- lungs with the clot
LU=pk('lungs');CLO=pk('clot');LBG=ramp(np.clip(.30+.10*noise(H,W,22,6)+.30*np.exp(-((X-150)**2+(Y-255)**2)/20000),0,.99),hx('0a0614 160c26 26163c 3a2256'),.9).astype(np.uint8);LCL=(118,262)
def lungscene(t,glow=1.,dead=1.):
    im=LBG.copy();b=.5-.5*math.cos(t*2.1);sc=1+.024*b;A=np.float32([[sc,0,150-150*sc],[0,sc,190-190*sc]]);f=lambda a:cv2.warpAffine(a,A,(W,H),flags=0)
    d=RIM<dead*np.clip(1.6-np.hypot((X-88)/58.,(Y-300)/72.)*1.05,0,1)*2.2;a=(LU['lung']['im']*.70).astype(np.uint8);s=(LU['sick']['im']*.62).astype(np.uint8);a[d]=s[d];q=LU['tree']['im'].copy();q[d]=(LU['treedead']['im'][d]*.9).astype(np.uint8);k=LU['tree']['m'];a[k]=q[k];m=f((LU['lung']['m']|k).astype(np.uint8))>0;a=f(a);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,8,18);im[m]=a[m]
    clotsp(im,LCL[0],LCL[1],30,24,t*0+3,glow);return im
def clotsp(v,x,y,s,rot,k,glow=0.):
    a,m=CLO[int(k)%16];sc=s/150.;d=np.hypot(np.arange(v.shape[1])[None]-x,np.arange(v.shape[0])[:,None]-y);R_=RIM[:v.shape[0],:v.shape[1]]
    if glow>0:q=R_<glow*.75*np.exp(-(d/min(60,s*.85))**2);v[q]=(v[q]*.45+np.array([255,150,90])*.55).astype(np.uint8)
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;S_=(v.shape[1],v.shape[0]);mm=cv2.warpAffine(m.astype(np.uint8),A,S_,flags=0)>0;aa=cv2.warpAffine(a,A,S_,flags=0);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;v[o]=(255,214,170) if glow>.3 else (14,2,8);v[mm]=aa[mm]
# ---------------------------------------------------------------- the right ventricle balloons
def rvheart(t,dil,hr=1.55,lf=.9,rs=1.):
    im=cutheart(t,.0,.92,lf,rs,1.,1.,travel=t*(1.-.65*dil),hr=hr);c=(146.,322.);d=np.hypot((X-c[0])/126.,(Y-c[1])/118.);w=np.clip(1-d**2,0,1)**1.0;k=1-.42*dil*w;gx=c[0]+(X-c[0])*k;gy=c[1]+(Y-c[1])*k;return cv2.remap(im,gx.astype(np.float32),gy.astype(np.float32),0)
# ---------------------------------------------------------------- the balance
SBG=ramp(np.clip(.34+.10*noise(H,W,26,4)+.34*np.exp(-((X-150)**2+(Y-200)**2)/22000)-.12*(Y/H),0,.99),hx('081210 0e2420 183a32 265648 3a7660 5c987a'),.9).astype(np.uint8)
SCL=(150,330)
def balance(t,tilt):
    """tilt -1 brain side down .. +1 clot side down"""
    im=SBG.copy();im[SCL[1]+64:]=(im[SCL[1]+64:]*.55).astype(np.uint8);d=OG['stand'];put(im,d['im'],d['m'],150,250,1.);a=math.radians(15*tilt+.8*math.sin(t*3));px,py=150,132;L=80;E_=[]
    for s in(-1,1):E_.append((px+s*L*math.cos(a),py+s*L*math.sin(a)))
    p=np.array([(px-L*math.cos(a),py-L*math.sin(a)),(px,py-7),(px+L*math.cos(a),py+L*math.sin(a)),(px,py+5)]).round().astype(np.int32);cv2.fillPoly(im,[p],(204,140,44));cv2.polylines(im,[p],True,OLI,2);cv2.line(im,tuple(p[0]),tuple(p[1]),(255,226,140),1);cv2.circle(im,(px,py-1),7,OLI,-1);cv2.circle(im,(px,py-1),5,(244,200,104),-1);im[py-4:py-2,px-3:px]=(255,250,220)
    for j,(x,y) in enumerate(E_):
        yy=y+112;sw=1.5*math.sin(t*2.2+j)
        for s in(-1,1):cv2.line(im,(int(x),int(y)),(int(x+s*47+sw),int(yy)),OLI,3);cv2.line(im,(int(x),int(y)),(int(x+s*47+sw),int(yy)),(236,190,96),1)
        cv2.circle(im,(int(x),int(y)),4,OLI,-1);cv2.circle(im,(int(x),int(y)),2,(255,230,150),-1);d=OG['pan'];put(im,d['im'],d['m'],x+sw,yy+6,1.0)
        if j==0:
            d=OG['sbr'];put(im,d['im'],d['m'],x+sw,yy-37,.92);bx,by=int(x+sw-2),int(yy-44);k=(np.hypot(X-bx,Y-by)+4*BLM<13);k&=RIM<.9;im[k]=(170,22,36);cv2.circle(im,(bx,by),16,(255,170,150),1)
        else:clotsp(im,x+sw,yy-38,82,58,3,.0)
    return im
# ---------------------------------------------------------------- the box on the wall
BX_=pk('box');HN=pk('hand')
def quad(im,q,src,al=1.):
    h,w=src.shape[:2];Hm=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(q));o=cv2.warpPerspective(src,Hm,(W,H),flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8),Hm,(W,H),flags=0)>0
    if al<1:m&=RIM<al
    im[m]=o[m];return m
def _cart():
    a=np.zeros((108,92,3),np.uint8);a[:]=(232,234,242);a[:,:][(RIM[:108,:92]<.12)]=(214,218,232);a[0:20]=(42,68,190);a[88:]=(42,68,190);a[84:87]=(140,170,250);a[21:23]=(140,170,250);txt(a,(46,38),'CLOT',VT(32),(26,24,54),'mm');txt(a,(46,64),'DRUG',VT(32),(26,24,54),'mm')
    for x in(12,30,48,66,84):a[8:12,x-2:x+2]=(190,214,255)
    return a
CRT=_cart();FULL=BX_['full'].copy();quad(FULL,BX_['cq'],CRT);EMPT=BX_['full'].copy();_m=BX_['cart'][1];EMPT[_m]=BX_['empty'][_m]
def lcd(t,bp,ok):
    a=np.zeros((54,104,3),np.uint8);a[:]=(6,20,22);a[::6]=(9,30,32);cc=(80,246,170) if ok else (255,84,92);txt(a,(4,3),'BLOOD PRESSURE',SK,tuple(int(c*.75) for c in cc));xs=np.arange(4,50);am=cl((bp-50)/80.,.12,1);ph=(t-(50-xs)*.02)*1.4%1;yy=(46-24*am*np.exp(-((ph-.25)/.13)**2)-10*am*np.exp(-((ph-.52)/.12)**2)).astype(int);cv2.polylines(a,[np.stack([xs,yy],1).astype(np.int32)],False,cc,1);txt(a,(100,33),str(int(round(bp))),VT(32),cc,'rm');return a
def boxscene(t,bp=130.,ok=True,door=0.,latch=0.,cart=True,glow=0.):
    im=(FULL if cart else EMPT).copy();quad(im,BX_['lq'],lcd(t,bp,ok));a,m=BX_['latch'][int(round(latch*4))]
    # lamp by the latch
    im[m]=a[m]
    i=cl(door)*(len(BX_['door'])-1);a,m,q=BX_['door'][int(round(i))];q=q.astype(np.float32);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[q.round().astype(np.int32)],1);k=k>0;g=((X*.8+Y+26*math.sin(t*.7)+q[0,0]*3)%150);s=k&(g<26);s2=k&(g>34)&(g<40);im[k]=np.clip(im[k]*.90+np.array([10,20,22]),0,255).astype(np.uint8);r=(s&(RIM<.42))|(s2&(RIM<.42));im[r]=np.clip(im[r]*.6+np.array([110,124,122]),0,255).astype(np.uint8);im[m]=a[m]
    lx,ly=int(BX_['lat'][0]),int(BX_['lat'][1]);cc=(255,70,80) if not latch>.5 else (90,250,170);cv2.circle(im,(lx+27,ly-28),4,(20,10,16),-1);cv2.circle(im,(lx+27,ly-28),3,cc,-1);im[ly-30,lx+26]=(255,255,255);return im
def handat(im,kind,x,y,rot=0.,sc=1.,shadow=True,carry=None):
    """fingertip lands on x,y"""
    d=HN[kind];a,m=d['im'],d['m'];h,w=m.shape;an=math.radians(rot);ox,oy=(d['tip'][0]-w/2)*sc,(d['tip'][1]-h/2)*sc;ox,oy=ox*math.cos(an)+oy*math.sin(an),-ox*math.sin(an)+oy*math.cos(an);cx,cy=x-ox,y-oy
    if shadow:
        z=np.zeros((H,W),np.uint8);zz=np.dstack([z,z,z]);k=put(zz,a,m,cx+12,cy+20,sc,rot);im[k]=(im[k]*.62).astype(np.uint8)
    if carry is not None:put(im,carry[0],carry[1],cx+carry[2],cy+carry[3],carry[4],carry[5])
    put(im,a*0+np.array([18,6,26],np.uint8),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,cx,cy,sc,rot);put(im,a,m,cx,cy,sc,rot)
MN=pk('man')
def mans(t,kind,q=0.,talk=True):
    if kind=='mid':return MN['mid'][[0,1,2,1,3,2,0,1][int(t*7.5)%8] if talk else [0,0,1,0][int(t*2)%4]*0]['im'].copy()
    if kind=='wide':return MN['wide'][int(t*1.6)%2]['im'].copy()
    if kind=='fall':return MN['fall'][int(cl(q)*6.99)]['im'].copy()
    return MN['low'][[0,1,2,1][int(t*3.2)%4]]['im'].copy()
MCH=MN['mid'][0]['chest']
def xray(im,t,c,r):
    """the clot seen through his shirt"""
    r=int(r)
    if r<4:return
    k=np.hypot(X-c[0],Y-c[1])<r;L=lungscene(t,1.);A=np.float32([[1.9,0,LCL[0]+14-1.9*c[0]],[0,1.9,LCL[1]-16-1.9*c[1]]]);z=cv2.warpAffine(L,A,(W,H),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP);im[k]=z[k];cv2.circle(im,(int(c[0]),int(c[1])),r,OLI,4);cv2.circle(im,(int(c[0]),int(c[1])),r,(236,190,96),2)
if __name__=='__main__':
    import time;T0=time.time();o=[]
    def T(f):
        q=time.time();r=f();print(round((time.time()-q)*1000),end=' ',flush=True);o.append(r[:520]);return r
    BIG.plan(0,2.3)
    def A(t,**k):im=ARTB.copy();stream(im,t,40,RCO,60,block=(CC,RR));BIG.draw(im,t,**k);BIG.snippers(im,t,HOME,[-.6]*9);arrive(im,t,-1.,20,DRG,HOME);return im
    T(lambda:A(-.9));T(lambda:A(.8));T(lambda:A(1.9,sh=.9))
    p=plug(3).plan(0,1.,0.,3);T(lambda:patchscene(-.5,p,0,1.05));T(lambda:patchscene(.7,p,0,1.05));T(lambda:patchscene(2.4,p,1,1.05))
    T(lambda:glassman(0,1.4));T(lambda:headbleed(0,.7));T(lambda:lungscene(0));T(lambda:rvheart(0,0));T(lambda:rvheart(.2,1.));T(lambda:balance(0,.8))
    def B(kind,door,l,**k):im=boxscene(0,130,not l,door,l);handat(im,kind,196,340,**k);return im
    T(lambda:B('reach',0,0,rot=14));T(lambda:B('open',.5,1.,rot=14));T(lambda:B('grab',1.,1.,rot=0));T(lambda:(lambda im:(xray(im,0,MCH,52),im)[1])(mans(0,'mid')))
    v=np.zeros((VH,VW,3),np.uint8);crowd(v,0,10,90,HITA,2);crowd(v,0,10,226,HITB,20);o.append(cv2.copyMakeBorder(v,0,40,0,30,cv2.BORDER_CONSTANT))
    while len(o)%6:o.append(o[0]*0)
    cv2.imwrite(VP+'t/sc.png',np.concatenate([np.concatenate(o[i:i+6],1) for i in range(0,len(o),6)],0)[...,::-1]);print(time.time()-T0)
