"""her hallway in the afternoon sun: runner rug, arch, console. She comes from the right, her slipper catches the edge, she goes down on one hand. Always clothed, scarf on."""
import time;t0=time.time()
from bedr import *
import bedr
from body import rot
WAL=hx('3a1a12 5a2c1c 7c4428 9c6038 b87c4c d09866 e2b282 eecb9e f6deba fbeed6 fffaf0')
DAD=hx('0c1c1a 14302c 1e4640 2a5c52 387264 4c8a78 68a28e 88b8a4 aaccba cce0d2 eaf4ec')
TIL=hx('2c100c 48201a 663226 844634 a05c44 b87458 cc8e70 dcaa8c eac6aa f4dec8 fcf2e4')
WOO=hx('160a08 2a1410 42201a 5c3020 784228 945832 ae7244 c48e60 d8ac82 e8caa8 f8e8d2')
PET=hx('04121a 082030 0c3044 124258 1a566c 286c80 408496 609cac 88b6c2 b6d2da e2eef2')
ROS=hx('3a121c 5a2230 7c3646 9c4e5c b86a74 ce888e dea6a8 ecc2c0 f6dcd8 fdf0ec ffffff')
SLP=hx('2a0a0e 4a1218 6e1c22 922a2c b03e38 ca5846 de785c ec9a7c f6bca2 fcdcca fff4ea')
CRE=hx('3a2c28 5a463c 7c6454 9e846c bea48a d6c0a6 e8d8c2 f4eada fcf6ee ffffff ffffff')
MUS_=hx('2c1604 4c2a08 70420e 965e16 ba7c20 d89a30 eeb84c f8d074 fce4a2 fff2cc fffbec');STK=hx('1c1418 2c2026 40303a 56424c 6c5660 846c76 9c868e b4a0a6 ccbcc0 e2d6d8 f4eeee')
SKO=hx('2c100e 4c2218 70382a 94543e b47456 cc9070 e0ac8a eec8a6 f8e0c4 fff2e2 ffffff')
Z=-.80;SC_=.95;FY=-.915;RY=FY+.012;RX=(-1.9,.42);RZ=(-.42,.40)
RP=[hx(s) for s in('2a0408 4a0810 700e1a 941826 b42a32 cc4640 de6c58 ec9478','060a1e 0c1434 16224e 223468 344a82 4c669c 6e86b4 98aacb','4a2604 70400a 9a5e14 be7e22 daa038 eebe5c f8d88c feeec0','3a2c28 645044 8e7662 b49c82 d0ba9c e6d6ba f4ead6 fffaf0')]
def rugpat(x,z,x1=RX[1],zc=0.,hw=.41):
    """woven pattern: navy border with gold line, red field, medallions. returns palette index map"""
    d=np.minimum(hw-np.abs(z-zc),x1-x);o=np.zeros(x.shape,int);u=((x1-x-.62)/.56);f=np.abs((u-np.floor(u)-.5)*.56);r=f/.24+np.abs(z-zc)/.27;st=np.abs(((x*22)%1)-.5)+np.abs(((z*22)%1)-.5)
    o[(r<1.)]=1;o[(r<1.)&(r>.86)]=2;o[(r<.62)&(r>.50)]=3;o[(r<.34)]=0;o[(r<.16)]=2;o[(r>1.18)&(st<.22)]=2
    o[d<.125]=1;q=np.abs(((x+z)*15)%1-.5)+np.abs(((x-z)*15)%1-.5);o[(d<.105)&(d>.035)&(q<.36)]=3;o[(d<.125)&(d>.112)]=2;o[(d<.030)]=0;o[(d<.012)]=3;return o
def rug(curl=.10,buck=0.,catch=0.):
    """runner; near edge (x1) curls up; buck = ridge pushed ahead of the toe"""
    def f(u,v):
        x=lp(RX[0],RX[1],u);z=lp(RZ[0],RZ[1],v);q=max(0,x-(RX[1]-.16))/.16;y=RY+curl*.55*q*q*(.75+.25*math.cos(v*5))+.0035*math.sin(x*31+z*9)
        for c,w,h in((.02,.085,.085),(-.24,.10,.055),(-.52,.11,.03)):y+=buck*h*math.exp(-((x-c-.05*math.sin(v*4+c*9))/w)**2)*(.8+.2*math.sin(v*6+c*20))
        return (x-buck*.12*sm_(x,-.9,.42),y,z)
    m=grid(f,190,46);r=np.array([(lp(RX[0],RX[1],i/189),0,lp(RZ[0],RZ[1],j/45)) for i in range(190) for j in range(46)]);r[:,1]=(np.asarray(m.vertices)[:,1]);return (m,r,RP[0]*1.,'rugx','rug')
sm_=lambda x,a,b:(lambda k:k*k*(3-2*k))(min(1,max(0,(x-a)/(b-a))))
def hall(rg=None):
    P=[(BX(-3.2,3.2,FY-.05,FY,Z-1.0,3.6),None,TIL,'ftile','floor')];a0,a1,ah=-1.10,-.42,.55;H2=2.6
    th=np.linspace(np.pi,0,40);ar=[(a0+(a1-a0)/2+(a1-a0)/2*np.cos(q),ah+.36*np.sin(q)) for q in th]
    V=[];F=[]
    for x,y in ar:V+=[[x,y,Z],[x,H2,Z],[x,y,Z-.16]]
    for i in range(39):
        a=3*i;F+=[[a,a+3,a+1],[a+1,a+3,a+4],[a,a+2,a+3],[a+3,a+2,a+5]]
    P.append((cat(BX(-2.6,a0,.02,H2,Z-.16,Z),BX(a1,2.6,.02,H2,Z-.16,Z),BX(a0-.0,a0+.001,.02,ah,Z-.16,Z),BX(a1-.001,a1,.02,ah,Z-.16,Z),trimesh.Trimesh(np.array(V),np.array(F),process=False)),None,WAL,'wall','wall'))
    P.append((cat(BX(-2.6,a0,FY,.02,Z-.16,Z),BX(a1,2.6,FY,.02,Z-.16,Z)),None,DAD,'wall','dado'));P.append((cat(BX(-2.6,a0,.0,.05,Z,Z+.02),BX(a1,2.6,.0,.05,Z,Z+.02),BX(-2.6,a0,FY,FY+.11,Z,Z+.018),BX(a1,2.6,FY,FY+.11,Z,Z+.018),*[BX(x,x+.022,FY+.11,.0,Z,Z+.010) for x in np.arange(-.30,2.6,.24)]),None,CRE,'x','trim'))
    # sunlit room behind the arch
    P.append((BX(-2.6,1.0,FY,2.6,Z-1.0,Z-.95),None,WAL,'wall','far'));P.append((cat(BX(-1.02,-.98,.10,1.05,Z-.95,Z-.93),BX(-.62,-.58,.10,1.05,Z-.95,Z-.93),BX(-1.02,-.58,.10,.14,Z-.95,Z-.93),BX(-1.02,-.58,1.01,1.05,Z-.95,Z-.93),BX(-1.02,-.58,.56,.59,Z-.95,Z-.93),BX(-.81,-.79,.10,1.05,Z-.95,Z-.93)),None,CRE,'x','fwin'));P.append((BX(-1.0,-.6,.12,1.03,Z-.95,Z-.945),None,CRE,'flatc','sky'))
    # console, plant, frame
    cx=.70;P.append((cat(rbox(cx-.40,cx+.40,-.10,-.06,Z+.01,Z+.27,.01,2),rbox(cx-.36,cx+.36,-.22,-.10,Z+.02,Z+.25,.008,2),*[BX(cx+a-.02,cx+a+.02,FY,-.2,Z+b-.02,Z+b+.02) for a in(-.34,.34) for b in(.05,.22)]),None,WOO,'wood3','console'));P.append((cat(ball((cx-.16,-.16,Z+.26),.014),ball((cx+.16,-.16,Z+.26),.014)),None,P2['brass'],'gloss','knob'))
    P.append((lathe([(.001,0),(.055,0),(.085,.07),(.075,.15),(.045,.18),(.052,.20),(.001,.19)],28,None,(cx-.20,-.06,Z+.14)),None,PET,'gloss','vase'));r=np.random.default_rng(5);lv=[]
    for i in range(17):
        a=r.uniform(0,6.28);L=r.uniform(.24,.46);b=r.uniform(.15,.6)
        def f(u,v,a=a,L=L,b=b):s=(v-.5)*.075*np.sin(np.pi*min(1,u*.93+.07));q=u*L;return (cx-.20+b*q*np.cos(a)*1.1-s*np.sin(a),.12+q*(1-.4*b*u),max(Z+.02,Z+.14+b*q*np.sin(a)*.6+s*np.cos(a)))
        lv.append(grid(f,10,4))
    P.append((cat(*lv),None,P2['leaf'],'x','leaf'));P.append((cat(BX(cx-.05,cx+.33,.42,.95,Z,Z+.03)),None,P2['brass'],'gloss','frame'));P.append((BX(cx-.02,cx+.30,.45,.92,Z+.03,Z+.033),None,PET,'x','pic'))
    P.append(rug() if rg is None else rg);return P
# ---------------------------------------------------------------- her
_b=RAW['h_boot'];RAW['s_sock']=shell(lambda c:(c[:,1]<-.765),.005,6)
RAW['s_slip']=shell(lambda c:(c[:,1]<-.80)&((c[:,1]<-.878)|((c[:,2]>.022+.0*c[:,0])&(c[:,1]<-.80))),.0155,5)
def _trim():
    v=np.asarray(SKN.vertices);o=[]
    for s in(-1,1):
        k=(np.abs(v[:,2]-.022)<.007)&(v[:,1]<-.80)&(v[:,0]*s>0);q=v[k];c=q.mean(0);a=np.arctan2(q[:,1]-c[1],q[:,0]-c[0]);P=[]
        for t in np.linspace(-.35,np.pi+.35,26):
            j=np.argsort(np.abs(np.angle(np.exp(1j*(a-t)))))[:6];r=np.hypot(q[j,0]-c[0],q[j,1]-c[1]).max()+.017;P.append((c[0]+r*np.cos(t),max(-.905,c[1]+r*np.sin(t)),.022))
        P=gaussian_filter(np.array(P),(1.2,0),mode='nearest');o+=[ball(tuple(p),(.0125,.0125,.0135)) for p in P]
    return cat(*o)
RAW['s_trim']=_trim()
def handbend(v,deg,side):
    """bend the hand back at the wrist in the rest pose"""
    if not deg:return v
    s=1 if side=='L' else -1;sel=(v[:,0]*s>.05)&(v[:,1]<.13);ax=np.array([.11*s,-.24,0]);ax/=np.linalg.norm(ax);el=np.array([.295*s,.31,-.03]);u=(v-el)@ax;H_=v[sel&(u>.27)];q=H_-H_.mean(0);_,_,Vt=np.linalg.svd(q,full_matrices=False);mid=Vt[1];mid=mid*np.sign(mid[2]) if abs(mid[2])>.3 else mid;w=el+ax*.245;w=w+0;k=ss_(u,.225,.275)[:,None]*sel[:,None];a=np.radians(deg)*s;K=np.array([[0,-mid[2],mid[1]],[mid[2],0,-mid[0]],[-mid[1],mid[0],0]]);R=np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K;return v*(1-k)+((v-w)@R.T+w)*k
def joints(P):
    f=poser(P);c=lambda *p:f(np.array(p,float),'x');kn=c((.14,-.415,0),(-.14,-.415,0));an=c((.17,-.83,-.03),(-.17,-.83,-.03));up=c((0,.34,-.01),(0,.12,-.01),(0,-.02,-.015));return up,kn,an
def dress(P,ph=0.,flare=1.,hem=96):
    """long dress as one loft: chest, waist, hips, both knees, both ankles; it rests on the floor"""
    up,kn,an=joints(P);R0=rot(*P.get('rroot',(0,0,0)));lat=R0@np.array([1.,0,0]);kc,ac=kn.mean(0),an.mean(0);Pt=np.array([up[0],up[1],up[2],(up[2]+kc)/2,kc,(kc+ac)/2,ac+(ac-kc)*.04]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pt,axis=0),axis=1))];s=np.linspace(0,L[-1],96);C=gaussian_filter(np.stack([np.interp(s,L,Pt[:,i]) for i in range(3)],1),(2.4,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);nrm=np.cross(lat,T);nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)+1e-9
    u=s/L[-1];q=L/L[-1];kd=(kn[0]-kn[1])/2;ad=(an[0]-an[1])/2;i=lambda *v:np.interp(u,q,v);sk=np.stack([i(0,0,0,.45*abs(kd@nrm[70]),abs(kd@nrm[70]),.5*abs((kd+ad)@nrm[80]),abs(ad@nrm[90]))],0)[0];rx=i(.165,.155,.178,.198,.212,.232,.262)*.93;rz=i(.120,.118,.138,.142,.150,.165,.195)*.95+sk*.75;th=np.linspace(0,2*np.pi,110,endpoint=False);Rg=[]
    for j in range(hem):
        w=sm_(u[j],.28,.95);f=(.015*np.sin(th*8+u[j]*5+ph)+.009*np.sin(th*15-u[j]*8+ph*.6))*w*flare;Rg.append(C[j]+lat*((rx[j]+f)*np.sin(th))[:,None]+nrm[j]*((rz[j]+f)*np.cos(th))[:,None])
    m=loft(Rg);v=np.asarray(m.vertices).copy();lo=FY+.016;b=v[:,1]<lo;v[b,1]=lo+.003*np.sin(v[b,0]*60);return trimesh.Trimesh(v,m.faces,process=False),v
def her(P,ph=0.,bend=0.,shoes=True):
    P=dict(dict(sc=SC_,sx=.86),**P);f=poser(P);R=[pose('f_skin',P,SKO,'skin','fskin'),pose('f_hijab',P,ROS,'cloth','hijab')]
    m=RAW['h_skinc'];c=m.triangles_center;q=trimesh.Trimesh(m.vertices,m.faces[isarm(c)&(c[:,1]<.13)],process=False);q.remove_unreferenced_vertices();v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(f(handbend(v,bend,'L'),'h_skinc'),q.faces,process=False),v,SKO,'skin','hand'))
    R.append(armcut('m_slv',P,PET,'cloth',lambda c:c[:,1]>-9));m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(f(v,'b_tee'),m.faces,process=False),v,PET,'cloth','top'))
    def bib(u,v):
        a=(u-.5)*math.radians(330);sd=abs(math.sin(a));y=lp(.648,.415+.035*sd+.010*math.sin(u*37),v);g=v**.7;Y_=[.36,.42,.48,.53,.57,.60,.63,.65];rx=np.interp(y,Y_,[.296,.298,.298,.296,.280,.225,.140,.092])*.93;rz=np.interp(y,Y_,[.190,.190,.188,.178,.158,.132,.110,.098]);q=.80;w=(.010*math.sin(a*7+y*22)+.006*math.sin(a*15-y*30))*g;return ((rx+w)*math.copysign(sd**q,math.sin(a)),y,(rz+w)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.015)
    b=grid(bib,150,44);bv=np.asarray(b.vertices,float);Z0=(0,0,0);R.append((trimesh.Trimesh(poser(dict(P,shL=Z0,shR=Z0,elL=Z0,elR=Z0))(bv,'b_tee'),b.faces,process=False),bv,ROS,'cloth','bib'));m_,v=dress(P,ph,hem=P.get('hem',96));R+=[(m_,v,PET,'cloth','robe'),pose('s_sock',P,STK,'cloth','sock'),pose('s_slip',P,MUS_,'cloth','shoe'),pose('s_trim',P,CRE,'cloth','trim_')];return R
def ground(P):
    """drop her so the lowest slipper stands on the floor"""
    P=dict(dict(sc=SC_,sx=.86),**P);r=np.array(P.get('root',(0,0,0)),float);v=np.asarray(RAW['s_slip'].vertices,float);k=joints(P)[1][:,1].min()-.065;lo=min(poser(P)(v,'s_slip')[:,1].min(),k);r[1]+=FY+.012-lo;return dict(P,root=tuple(r))
PLS=[((-.8,.75,Z-.5),1.5,.25),((-1.3,1.7,2.0),2.2,.35),((1.2,.9,2.2),2.0,.4)]
CW=camera(14,12,158,(-.02,-.06,-.05));CC=camera(16,14,190,(-.30,-.28,.0));CE=camera(14,8,172,(-.05,.06,-.05))
def lay(d):
    e=d['e'];A,B_,F_=d['PL'][0]*1.5,d['PL'][1]*1.5,d['PL'][2]*1.2;nm=np.array(d['names']+['']);p=nm[d['pid']]
    lit=(np.array((.40,.38,.46))+q8(np.minimum(A,1.2))*np.array((.85,.60,.30))+q8(np.minimum(B_,1.2))*np.array((.66,.55,.38))+q8(np.minimum(F_,1.1))*np.array((.20,.22,.30)));L_=np.minimum(.6*A+.9*B_+.5*F_,1.4);v=.05+.68*d['v']+.22*np.minimum(L_,1);a=pal_(d,v)*lit
    k=p=='rug'
    if k.any():
        ix=rugpat(d['A'][...,0],d['A'][...,2]);pl=np.stack(RP);h,w=k.shape;wv=.03*(((d['A'][...,0]*150).astype(int)+(d['A'][...,2]*150).astype(int))%2);b=pl[ix,np.clip(np.floor(np.clip(v+wv-.04,0,.99)*8+BBt(h,w)*.8),0,7).astype(int)]*lit;a[k]=b[k]
    sb=(np.abs((d['X'][...,0]*.9+d['X'][...,2]*.5+3)%.62-.31)<.20)&(p=='floor')&(BBt(*k.shape)+.5<.55)&(d['X'][...,0]<.2);a[sb]*=1.22      # window light on the tiles
    n0=np.isin(p,['top','m_slv'])&(d['A'][...,1]>.455);i=[j for j,n in enumerate(d['names']) if n=='bib']
    if i and n0.any():
        q=dict(d,pid=np.where(n0,i[0],d['pid']));q.pop('ovm',None);b=pal_(q,v)*lit;a[n0]=b[n0];z=np.isin(p,['bib'])|n0;e=e&~(n0&np.roll(z,1,0)&np.roll(z,-1,0)&np.roll(z,1,1)&np.roll(z,-1,1))
    a[e]=a[e]*.14+np.array([10,5,10]);k=p=='pic'
    if k.any():
        x_,y_=(d['A'][...,0]-.68)/.32,(d['A'][...,1]-.45)/.47;c=np.zeros(k.shape+(3,));c[:]=(240,196,120);c[y_>.72]=(196,220,214);c[(np.hypot((x_-.66)*.68,y_-.70)<.10)]=(255,244,206);g=.44+.10*np.sin(x_*7+1);c[y_<g]=(206,120,66);c[y_<g-.14+.05*np.sin(x_*11)]=(150,66,48);c[y_<.16+.03*np.sin(x_*9)]=(44,92,96);a[k]=(c*(.62+.35*d['v'][...,None]))[k]
    k=p=='sky';a[k]=(255,244,214);k=np.isin(p,['fskin','hand']);a[k]=np.clip(a[k]*1.08+6,0,250);k&=e;a[k]=(40,14,16);return dict(im=np.clip(a,0,255).astype(np.uint8),her=np.isin(p,['fskin','hijab','hand','m_slv','top','bib','robe','shoe','sock','trim_']))
def shot(P,cam=CW,rg=None,e=1.,mouth=0.,brow=-.6,aon=11,ph=0.,bend=0.,extra=()):
    d=render(hall(rg)+(her(P,ph,bend) if P else [])+list(extra),cam,aon=aon,aol=.3,edge=.02,pls=PLS)
    if P:paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False)
    return lay(d)
BEND=70
R9=lambda lean:(lean,-90,0)
def tilt(P,lean):return dict(P,rroot_lean=lean)
# poser applies x, then y, then z: forward lean about her own x axis comes first, so (lean,-90,0) is right
W1=dict(rroot=R9(3),hipL=(-20,0,0),hipR=(16,0,0),knL=(6,0,0),knR=(22,0,0),anL=(-4,0,0),anR=(16,0,0),shL=(16,0,-12),shR=(-16,0,12),elL=(-18,0,0),elR=(-22,0,0),neck=(6,0,0),root=(.62,0,0))
T1=dict(W1,rroot=R9(17),hipL=(8,0,0),hipR=(2,0,0),knL=(24,0,0),knR=(10,0,0),anL=(24,0,0),anR=(4,0,0),shL=(-34,0,-20),shR=(-10,0,26),elL=(-40,0,0),elR=(-40,0,0),neck=(-6,0,0),root=(.42,0,0))
F1=dict(T1,rroot=R9(38),hipL=(-6,0,0),hipR=(-34,0,0),knL=(40,0,0),knR=(52,0,0),anL=(26,0,0),anR=(6,0,0),waist=(6,0,0),shL=(-84,0,-12),shR=(-50,0,26),elL=(-26,0,0),elR=(-50,0,0),neck=(-20,0,0),root=(.24,0,0))
K1=dict(rroot=R9(48),hipL=(-36,0,-2),hipR=(-40,0,2),knL=(88,0,0),knR=(88,0,0),anL=(46,0,0),anR=(46,0,0),waist=(30,0,0),neck=(-40,0,0),shL=(-88,0,-8),shR=(-60,0,20),elL=(-10,0,0),elR=(-46,0,0),root=(.10,0,0))
S1=dict(rroot=R9(2),hipL=(-36,0,-2),hipR=(-36,0,2),knL=(122,0,0),knR=(122,0,0),anL=(46,0,0),anR=(46,0,0),waist=(12,0,0),neck=(24,0,4),shL=(-30,0,-4),shR=(-40,0,8),elL=(-80,0,0),elR=(-80,0,0),root=(.16,0,0))

def hands(P,pl,pr,dl=(0,-1,.2),dr=(0,-1,.2)):
    P=dict(dict(sc=SC_,sx=.86),**P)
    if pl is not None:P=hold(P,np.array(pl,float),'L',.4,dl)
    if pr is not None:P=hold(P,np.array(pr,float),'R',.4,dr)
    return P
OUTL=OUTR=None
TH=lambda s,y0=.20,sw=0.:dict(rroot=R9(0),hipL=(0,0,-2),hipR=(0,0,2),shL=(s[0],0,-10),shR=(s[1],0,10),elL=(s[2],0,0),elR=(s[3],0,0),neck=(2,0,0),root=(0,0,0))
if __name__=='__main__':
    w=sys.argv[1]
    if w=='pose':
        k=ground(K1);k=hands(k,(-.60,FY+.075,.12),(-.36,FY+.16,-.16),(-1,-.25,.1),(-.8,-.6,0))
        c=ground(S1);f=poser(c)(np.array([[0,.27,.21]]),'x')[0];c=hands(c,f+[-.02,.0,.03],f+[-.035,-.045,.05],(-.45,.1,-1.),(-.3,.15,1.))
        c2=dict(c,waist=(17,0,2),neck=(30,0,6));pickle.dump(dict(k=k,c=c,c2=c2),open(A_+'pose.pkl','wb'));o=[shot(p,b_,rg=rug(.05,1.),bend=z,aon=6)['im'] for p,b_,z in((k,CW,70),(k,CW,-70),(c,CW,0),(c2,CC,0))];cv2.imwrite(HERE+'t/h.png',np.concatenate(o,1)[...,::-1])
    if w=='fall':
        PO=pickle.load(open(A_+'pose.pkl','rb'));KF=[(0,ground(W1)),(.16,ground(T1)),(.52,ground(F1)),(1.,PO['k'])];o=[]
        for i in range(18):
            q=i/17;P=seq(KF,q)
            if q<1:P=ground(P)
            o.append(shot(P,rg=rug(lp(.10,.05,q),min(1,q*1.7)),bend=BEND*sm_(q,.2,.9),e=1.,mouth=.5*sm_(q,.1,.3),brow=1.,aon=11)['im']);print(i,time.time()-t0,flush=True)
        c=[shot(mix(PO['c'],PO['c2'],.5-.5*math.cos(2*math.pi*i/6)),CC,rg=rug(.05,1.),e=.55,mouth=.12,brow=-1.,aon=12)['im'] for i in range(6)];pickle.dump(dict(fall=o,cradle=c),open(A_+'fall.pkl','wb'));cv2.imwrite(HERE+'t/h.png',np.concatenate([o[i] for i in(0,4,9,13,17)]+c[:1],1)[...,::-1])

    MC=camera(18,17,500,(.44,FY+.17,.12))
    def macro(q,dx=0.,foot=True):
        k=sm_(q,.12,1.);P=mix(dict(W1,rroot=R9(2),hipL=(-14,0,0),knL=(8,0,0),anL=(4,0,0),hipR=(20,0,0),knR=(26,0,0),anR=(24,0,0)),dict(T1,rroot=R9(13),hipL=(2,0,0),knL=(18,0,0),anL=(16,0,0),hipR=(14,0,0),knR=(30,0,0),anR=(20,0,0)),k);P['root']=(.7,0,0);P=ground(P);v=np.asarray(RAW['s_slip'].vertices,float);tx=poser(P)(v[v[:,0]>0],'s_slip')[:,0].min();r=list(P['root']);r[0]+=lp(.435,.375,sm_(q,0,.2))-.115*k+dx-tx;P['root']=tuple(r);P['hem']=87
        return shot(P if foot else None,MC,rug(.19+.05*sm_(q,.1,.3),.95*k),aon=9)['im']
    if w=='macro':
        o=[macro(i/11) for i in range(12)];print(time.time()-t0,flush=True);n=[macro(0,.42*(1-i/5)**1.3) for i in range(5)];pickle.dump(dict(m=o,come=n,none=macro(0,0,False)),open(A_+'macro.pkl','wb'));cv2.imwrite(HERE+'t/m.png',np.concatenate([o[0],o[4],o[8],o[11],n[0],n[3]],1)[...,::-1])
    if w=='roll':
        RC=camera(16,20,215,(-.12,FY+.33,.0));o=[]
        def rolled(k):
            x1=lp(RX[1],-.72,k);Lr=RX[1]-x1;r0=.028;th=.0105;R_=math.sqrt(r0*r0+Lr*th/math.pi)
            def f(u,v):
                s=u*(RX[1]-RX[0]);z=lp(RZ[0],RZ[1],v);x=RX[0]+s
                if x<=x1:return (x,RY+.003*math.sin(x*31+z*9),z)
                e=x-x1;rr=math.sqrt(max(r0*r0,R_*R_-e*th/math.pi));a=(R_-rr)/th*2*math.pi if Lr>0 else 0;return (x1+rr*math.sin(a),RY+R_-rr*math.cos(a),z)
            n=700;m=grid(f,n,30);r=np.array([(lp(RX[0],RX[1],i/(n-1)),0,lp(RZ[0],RZ[1],j/29)) for i in range(n) for j in range(30)]);return (m,r,RP[0]*1.,'rugx','rug')
        for i in range(12):o.append(shot(None,RC,rolled((i/11)),aon=9)['im'])
        pickle.dump(o,open(A_+'roll.pkl','wb'));cv2.imwrite(HERE+'t/ro.png',np.concatenate([o[0],o[4],o[8],o[11]],1)[...,::-1])
    if w=='exer':
        o=[]
        for i in range(8):
            k=.5-.5*math.cos(2*math.pi*i/8);P=ground(dict(rroot=(0,-38,0),hipL=(0,0,-3),hipR=(0,0,3),shL=(lp(6,-8,k),0,-16),shR=(lp(6,-8,k),0,16),elL=(lp(-20,-122,k),0,0),elR=(lp(-20,-122,k),0,0),neck=(2,0,0),root=(-.16,0,0)));f=poser(P);X=[];lat=rot(0,-38,0)@np.array([1.,0,0])
            for s in(-1,1):
                H_=bedr._c*np.array([s*np.sign(bedr._c[:,0].mean()),1,1]);h=f(H_,'h_skinc').mean(0);X+=[cyl(h-lat*.075,h+lat*.075,.013),cyl(h-lat*.125,h-lat*.065,.046,20),cyl(h+lat*.065,h+lat*.125,.046,20)]
            o.append(shot(P,CE,rug(.0,0),e=.8,brow=-.5,mouth=.0,aon=10,extra=[(cat(*X),None,MUS_,'gloss','bell')])['im'])
        pickle.dump(o,open(A_+'exer.pkl','wb'));cv2.imwrite(HERE+'t/ex.png',np.concatenate([o[0],o[2],o[4]],1)[...,::-1])
    if w=='mtest':
        MC=camera(18,16,520,(.36,FY+.15,.12));W0=ground(dict(W1,root=(.50,0,0)));o=[shot(W0,MC,rug(.10,0),aon=8)['im'],shot(ground(dict(T1,root=(.42,0,0))),MC,rug(.10,.5),aon=8)['im'],shot(ground(W1),CW,rug(.10,0),aon=8)['im']];cv2.imwrite(HERE+'t/m.png',np.concatenate(o,1)[...,::-1])
