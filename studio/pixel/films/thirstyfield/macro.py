"""His smallest blood vessels, close up: a ladder of capillaries lying on the retina. Real relief, blood cells drawn in tube coordinates."""
from eng import *
from scipy.ndimage import gaussian_filter as GF
M_=960
TIS=hx('1a0612 34101e 581c26 80302a a84c30 cc6e3c e89650 f8be74 fee2a8')
WAL=hx('3a0c1c 6a1c2c 9c343c c45650 e07e6c f2a68c fcceb4 fff0e2')
RBCp=hx('3c0410 6e0814 a0121c cc2a26 ea5238 fa8a60 ffc8a0');GRYp=hx('1a1620 302a38 4a4252 685e70 887e8e aaa0aa ccc4c8 ece6e6')
ART=(190.,);A_=dict()
def path(kind,y0=0.):
    q=np.linspace(0,1,90)
    if kind=='a':return np.stack([170+26*np.sin(q*7+.5)+14*np.sin(q*15),-60+q*1080],1)
    if kind=='v':return np.stack([800+24*np.sin(q*6+2)+10*np.sin(q*17),1020-q*1080],1)
    return np.stack([150+q*680,y0+34*np.sin(q*6.2+y0*.013)+13*np.sin(q*14+y0)],1)
TU=[('a',0,36),('v',0,42),('c',210,17),('c',470,18),('c',730,17),('c',930,15),('c',30,14)]
P_=[path(k,y) for k,y,_ in TU]
def at(i,q):p=P_[i];j=q*(len(p)-1);a=int(min(j,len(p)-2));return p[a]*(1-j+a)+p[a+1]*(j-a)
BUL=[(2,.42,-1,33),(2,.63,1,24),(3,.40,1,31),(4,.24,-1,20)]
def bake():
    N=M_;Y,X=np.mgrid[0:N,0:N].astype(np.float32);b=tileb(N,N).astype(np.float32);ns=lambda s,q:noise(N,N,s,q).astype(np.float32);n1,n5,n20=ns(1.5,1),ns(5,2),ns(26,3)
    r=np.random.default_rng(5);G=22;ng=N//G+2;px=np.arange(ng)[None]*G+r.uniform(-8,8,(ng,ng));py=np.arange(ng)[:,None]*G+r.uniform(-8,8,(ng,ng));gi,gj=(X/G).astype(int),(Y/G).astype(int);d1=np.full((N,N),1e9);d2=d1.copy();cid=np.zeros((N,N),int)
    for a in(-1,0,1,2):
        for c in(-1,0,1,2):i,j=np.clip(gi+a,0,ng-1),np.clip(gj+c,0,ng-1);q=np.hypot(X-px[j,i],Y-py[j,i]);m=q<d1;d2=np.where(m,d1,np.minimum(d2,q));cid=np.where(m,j*ng+i,cid);d1=np.where(m,q,d1)
    cell=np.sqrt(np.clip(1-(d1/13.5)**2,0,1))*6;base=(8*n20+cell+.6*n5).astype(np.float32);tone=r.uniform(-.09,.09,ng*ng+9)[cid]
    z0=np.zeros((N,N),np.float32);tid=np.zeros((N,N),np.uint8);S=np.zeros((N,N),np.float32);U=np.zeros((N,N),np.float32)
    for i,(k,y,rad) in enumerate(TU):
        d,t=polyd(X,Y,P_[i]);L_=np.hypot(*np.diff(P_[i],axis=0).T).sum();rr=rad*(1+.05*np.sin(t*L_*.09));z=np.sqrt(np.clip(1-(d/rr)**2,0,1))*rr*1.25+np.where(d<rr,4,0);m=z>z0
        j=np.clip((t*(len(P_[i])-1)).astype(int),0,len(P_[i])-2);T_=np.diff(P_[i],axis=0)[j];sg=np.sign(T_[...,0]*(Y-P_[i][j][...,1])-T_[...,1]*(X-P_[i][j][...,0]));z0[m]=z[m];tid[m]=i+1;S[m]=(t*L_)[m];U[m]=(sg*d/rr)[m]
    z0=GF(z0,.8);dl=[]
    for (i,q,sd,R) in BUL:
        p=at(i,q);p2=at(i,q+.01);n=np.array([-(p2-p)[1],(p2-p)[0]]);n/=np.linalg.norm(n);c=p+n*sd*(TU[i][2]*.72);dd=np.hypot(X-c[0],Y-c[1])*(1+.05*n20);z=np.sqrt(np.clip(1-(dd/R)**2,0,1))*R*1.28;dl.append(np.clip(GF(z,.8)-z0,0,99).astype(np.float32))
    # the third vessel pinches shut
    q=np.clip(1-np.abs(X-at(4,.52)[0])/300,0,1);pin=-(z0*(tid==5)*(.35+.50*np.clip(1-np.abs(X-at(4,.40)[0])/46,0,1))*np.clip(q*4,0,1)).astype(np.float32);dl.append(pin)
    H0=(base+z0).astype(np.float32);sh=lambda h:np.clip(shade(h,k=.62),0,1).astype(np.float32);s0=sh(H0);s1=sh(H0+sum(dl));ao=np.clip((H0-GF(H0,9))*.018,-.30,.12)
    ti=qr(.08+.60*s0+ao+tone+.03*n1,TIS,b);nuc=(d1<4.2);ti=np.where(nuc[...,None],qr(.18+.5*s0,hx('1c0820 3a1238 5e2450 8a3e64 b8607a e09a98'),b),ti)
    ti2=qr(.06+.55*s0+ao+tone+.03*n1,GRYp,b)
    lk=at(3,.40);fl=(np.hypot((X-lk[0]),(Y-lk[1]-36)*1.05)/200+.05*n20+.02*n5).astype(np.float32)
    pickle.dump(dict(H0=H0,dl=dl,tid=tid,S=S,U=U,s0=s0,s1=s1,ti=ti.astype(np.uint8),ti2=ti2.astype(np.uint8),fl=fl,b=b,n5=n5,dead=np.clip(np.hypot((X-at(4,.55)[0])*.62,Y-760)/250+.06*n20,0,9).astype(np.float32)),open(AD+'macro.pkl','wb'))
if __name__=='__main__' and len(sys.argv)>1:bake();sys.exit()
K=pickle.load(open(AD+'macro.pkl','rb'));_=lambda k:K[k].reshape(-1) if K[k].ndim==2 else K[k].reshape(-1,3)
TI,TI2,TID,SS_,UU,S0,S1,FL_,DEAD,N5=[_(k) for k in('ti','ti2','tid','S','U','s0','s1','fl','dead','n5')];DL=[d.reshape(-1) for d in K['dl']];H0=K['H0']
VEL=np.array([0,-70,80,95,95,95,80,80.])
def scene(t,cam,bul=0.,leak=0.,shut=0.,weak=0.,ret=False):
    """bul: outpouchings 0..1 ; leak: 0..1 yellow fluid ; shut: 0..1 third vessel closes ; weak: wall damage"""
    h=H0
    if bul>0 or shut>0:h=H0+bul*(K['dl'][0]+K['dl'][1]+K['dl'][2]+K['dl'][3])+shut*K['dl'][4]
    ix,ds=march(h,None,0,130.,cam,1800.);i=np.maximum(ix,0);sk=ix<0;id_=TID[i];tube=id_>0;kd=max(bul,shut);s=S0[i]*(1-kd)+S1[i]*kd;u=UU[i];S=SS_[i];c=TI[i]
    if shut>0:
        m=(DEAD[i]<shut*1.0);c=np.where(m[...,None],(TI2[i]*np.array([.62,.58,.66])).astype(np.uint8),c)
    # tube wall
    w=qr(.06+.74*s-.10*(np.abs(np.sin(S*.055+.6*u))>.985)-.05*(N5[i]>1),WAL,BV)
    if weak>0:m=(N5[i]+.5*np.sin(S*.13)>1.7-1.6*weak)&(BV<.8);w=np.where(m[...,None],qr(.10+.6*s,hx('24101a 482028 744038 a06a4c c89868 e8c890'),BV),w)
    # blood cells in tube coordinates: discs that roll along
    v=VEL[id_];dead=(id_==5)&(shut>.02);big=(id_==1)|(id_==2);sp=np.where(big,26.,30.);lane=np.where(big,np.floor((u+1)*1.5),0);off=np.where(big,lane*9.+id_*7,id_*5.);x=S-v*t*np.where(dead,1-shut,1)+off;ce=np.floor(x/sp);fx=(x/sp-ce-.5)*sp;uy=np.where(big,(u+1)*1.5-lane-.5,u*.62);wob=.10*np.sin(ce*2.4+t*3);rx=np.where(big,10.5,10.5);e=(fx/rx)**2+((uy-wob)/.40)**2;edge=np.abs(u)<.93
    ce_=qr(np.clip(.18+.50*s+.14*(e>.42)-.10*(e<.25)-.20*(e>.86),0,.99),RBCp,BV);pl=qr(.30+.62*s,hx('4a1020 7e2430 b2443e dc7050 f4a274 fed0a0'),BV);inn=np.where((e<1)[...,None],ce_,pl);w=np.where((edge&(BV<.93)&(np.abs(u)<.80))[...,None],inn,w)
    gl=(s>.90)&tube&(BV<.6);w[gl]=(255,236,220)
    if shut>0:
        m=dead&(BV<shut*1.3);w=np.where(m[...,None],qr(.16+.80*s-.10*(np.abs(np.sin(S*.16))>.93),hx('2c2430 4e4450 746874 9c9096 c0b6b4 dcd4cc f2ece2 ffffff'),BV),w)
    c=np.where(tube[...,None],w,c)
    if bul>0:                                           # thin-walled red pouches
        for j in range(4):
            m=(DL[j][i]*bul>1.2)
            if not m.any():continue
            y_,x_=i//M_,i%M_;q=np.sin(x_*.42+3*np.sin(y_*.11+t*2))*np.sin(y_*.42+3*np.sin(x_*.11-t*1.7));c=np.where(m[...,None],qr(.10+.70*s+.12*(q>.35),RBCp,BV),c)
    if leak>0:
        f=FL_[i];m=(f<leak)&~sk&~(tube&(BV<.55));a=qr(.34+.42*s+.07*np.sin(f*60-t*6)+.03*N5[i],hx('3a2406 6e480c a87614 dca420 f6cc48 fee88c fffbd0'),BV);k=m&(BV<.86);c=np.where(k[...,None],a,c);k=m&(leak-f<.016);c[k]=(255,250,206)
    c=c.astype(np.uint8);k=(BV<np.clip((ds-620)/700,0,.8));c[k]=(30,8,22);c[sk]=qr(.18+.10*np.sin(np.arange(VH)[:,None]*.02+t*0)+0*ds,hx('0c0410 1a0818 2c0e22 40142a'),BV)[sk]
    return (c,h) if ret else c
def cube(v,x,y,r,a,b):
    """sugar crystal: a small turning cube with white faces"""
    if not(-20<x<VW+20 and -20<y<VH+20) or r<1.5:return
    C=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float);ca,sa,cb,sb=math.cos(a),math.sin(a),math.cos(b),math.sin(b);R=np.array([[ca,0,sa],[sa*sb,cb,-ca*sb],[-sa*cb,sb,ca*cb]]);Q=C@R.T*r;P=np.round(Q[:,:2]+[x,y]).astype(np.int32)
    for f,n in(((0,1,2,3),(0,0,-1)),((4,5,6,7),(0,0,1)),((0,1,5,4),(0,-1,0)),((3,2,6,7),(0,1,0)),((0,3,7,4),(-1,0,0)),((1,2,6,5),(1,0,0))):
        nn=R@np.array(n,float)
        if nn[2]>0:g=cl(.62-.35*nn[0]-.45*nn[1]+.1*nn[2]);cv2.fillPoly(v,[P[list(f)]],tuple(int(lp(p,q,g)) for p,q in zip((120,150,200),(255,255,255))));cv2.polylines(v,[P[list(f)]],True,(40,44,86),1)
if __name__=='__main__':
    import time
