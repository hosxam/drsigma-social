"""inside: the open left heart, the pocket, the clot, the glass figure, the neck and the brain"""
from scen import *
from scen import _xx,_yy,_BB
import trimesh
sys.path.insert(0,'/home/claude/px/mesh')
CM,CN=pk('cut_mid'),pk('cut_near')
AXP=np.array([(.0285,.5095),(.0350,.5118),(.0415,.5150),(.0485,.5165),(.0550,.5135),(.0578,.5068)]);RIP=np.array([.0052,.0044,.0060,.0076,.0070,.0044])
from scipy.interpolate import CubicSpline
_u=np.linspace(0,1,60);PAX=CubicSpline(np.linspace(0,1,6),AXP)(_u);PRR=CubicSpline(np.linspace(0,1,6),RIP)(_u)
def cellsprites(R,n=16):
    """red cells: dimpled discs at n tilts, drawn big and reduced"""
    o=[];S_=8
    for i in range(n):
        a=i*math.pi/n;ti=.42+.55*abs(math.sin(i*1.7));w=int(R*2+5);yy,xx=np.mgrid[0:w*S_,0:w*S_];c=w*S_/2;x,y=(xx-c)/S_/R,(yy-c)/S_/R;u=x*math.cos(a)+y*math.sin(a);v=(-x*math.sin(a)+y*math.cos(a))/ti;r=np.hypot(u,v);m=r<1
        dim=np.exp(-(r/.42)**2)*ti;nx=(u*math.cos(a)-v*math.sin(a));ny=(u*math.sin(a)+v*math.cos(a));lit=.50-.42*(nx*.55+ny*.75)*(r**1.4)+.35*(nx*.5+ny*.7)*dim*1.6-.22*dim;lit=np.where(r>.93,.25,lit)
        L=cv2.resize(lit.astype(np.float32),(w,w),interpolation=cv2.INTER_AREA);M_=cv2.resize(m.astype(np.float32),(w,w),interpolation=cv2.INTER_AREA)>.5
        o.append((L,M_))
    P={}
    for k,p in dict(red=hx('3a0510 6a0c18 a01a22 d03430 ee5a48 fc9478 ffd0b8'),dark=hx('1e0410 380818 540e20 721a2a 8e2c36 a84848 c47468'),far=hx('2c0612 480a18 641220 7e1c26 962a30 ac4040 c06054')).items():
        q=[]
        for L,M_ in o:
            h,w=L.shape;a=ramp(np.clip(L,0,.99),p,.5).astype(np.uint8);e=dil(M_)&~M_;a[e]=(26,3,12);q.append((a,M_|e))
        P[k]=q
    return P
class Cut:
    def __init__(s,D,R):
        s.D=D;s.im=D['im'].copy();v=D['V'];s.s=520/v['ext'];s.c=v['cen'];s.px=lambda q:np.stack([(np.asarray(q,float)[...,0]-s.c[0])*s.s+150,260-(np.asarray(q,float)[...,1]-s.c[1])*s.s],-1)
        bg=ramp(np.clip(.26+.10*nzf(H,W,22,4)+.30*np.exp(-(((_xx-205)/120)**2+((_yy-230)/170)**2)),0,.99),hx('0a0a1c 10122c 181c40 222a56 30406e'),.9).astype(np.uint8);k=~D['m'];s.im[k]=bg[k]
        x=(_xx+.5-150)/s.s+s.c[0];y=(260-_yy-.5)/s.s+s.c[1];P=np.stack([x,y],-1);d=np.full((H,W),9.)
        for a,r in zip(PAX,PRR):d=np.minimum(d,np.hypot(x-a[0],y-a[1])-r)
        for c,r in(((.0500,.5245),.0036),((.0605,.5165),.0040),((.0440,.5095),.0034),((.0530,.5060),.0034)):d=np.minimum(d,np.hypot(x-c[0],y-c[1])-r)
        la=D['kind']==2;s.la=la&(D['cut']<0);s.pouch=(d<0)&(D['cut']<0)&la&(x>.031);hole=(~D['m'])&(np.hypot(x-.0222,y-.5005)<.011)
        # the vein mouth at the back is full of blood
        hv=np.clip(.35+.12*nzf(H,W,3,6)-.25*np.hypot(x-.0222,y-.5005)/.006,0,.99);s.im[hole]=ramp(hv,hx('200410 380818 54101e 701a26 8a2a30'),.9).astype(np.uint8)[hole];s.la|=hole
        # blood in the chamber: deeper red, so the cells stand out
        q=s.la&(BB(H,W)<.62);s.im[q]=np.clip(s.im[q]*.50+np.array([74,8,20])*.5,0,255).astype(np.uint8)
        w=((D['kind']==2)|(D['cut']==2)|(D['cut']==5)).astype(float);w=gf(cv2.dilate(w,np.ones((9,9))),6);w*=np.clip((x+.012)/.010,0,1);s.w=np.clip(w*1.15,0,1);s.lv=gf(((D['kind']==0)|(D['cut']==0)).astype(float),7)*(1-s.w)
        s.C=s.px([.0190,.4930]);s.CL=s.px([.047,.466]);s.pc=s.px(PAX);s.pr=PRR*s.s;s.x,s.y=_xx,_yy;s.R=R;s.cs=cellsprites(R);s.cb=cellsprites(R*.72);k=s.s/3662.;s.k=k
        r=np.random.default_rng(5);s.pcell=[(r.uniform(.12,.97),r.uniform(-.80,.80),r.integers(16),r.uniform(0,6.28)) for _ in range(46)]+[(r.uniform(.84,1.),r.uniform(-.8,.8),r.integers(16),r.uniform(0,6.28)) for _ in range(12)]
        s.lum=s.la&~s.pouch
        A_=lambda *q:np.array([s.px(p) for p in q])
        s.str=[CubicSpline(np.linspace(0,1,len(p)),p)(np.linspace(0,1,60)) for p in(A_((.0222,.5005),(.018,.498),(.016,.486),(.026,.474),(.040,.468),(.052,.456)),A_((-.004,.5015),(.004,.496),(.012,.484),(.024,.472),(.038,.464),(.048,.453)),A_((.0222,.5005),(.027,.500),(.026,.488),(.032,.478),(.044,.472),(.055,.462)),A_((.006,.507),(.016,.5095),(.0245,.5075),(.0265,.497),(.027,.482),(.040,.468),(.052,.459)))]
        s.rc=[(r.integers(4),r.uniform(),r.uniform(-1,1),r.integers(16),r.uniform(.85,1.15)) for _ in range(58)]
    def pp(s,u,o):
        i=np.clip(u,0,1)*59;a=int(i);b=min(59,a+1);f=i-a;p=s.pc[a]*(1-f)+s.pc[b]*f;t=s.pc[min(59,a+1)]-s.pc[max(0,a-1)];t=t/np.linalg.norm(t);r=s.pr[a]*(1-f)+s.pr[b]*f;return p+np.array([-t[1],t[0]])*o*max(0,r-s.R*.9),t
    def river(s,im,t,sp=.42):
        for j,u,o,k,v in s.rc:
            q=(u+t*sp*v)%1;P=s.str[j];i=q*59;a=int(i);p=P[a]+(P[min(59,a+1)]-P[a])*(i-a);d=P[min(59,a+1)]-P[max(0,a-1)];d=d/(np.linalg.norm(d)+1e-6);w=(4+15*math.sin(math.pi*min(1,.12+q*.9)))*s.k;p=p+np.array([-d[1],d[0]])*o*w
            far=q<.12 or q>.93;b=(s.cb if far else s.cs)['far' if far else 'red'][int(k+t*5*v)%16];blit(im,*b,*p)
    def cells(s,im,t,flush=0.,still=1.,dark=0.,n=58,jig=0.):
        """flush: phase that carries the pocket cells out and new ones in; still 1 = parked"""
        for i,(u,o,k,ph) in enumerate(s.pcell[:n]):
            q=(u-flush*(.9+.2*math.sin(ph)))
            q=q%1.0 if flush else q
            q=max(.03,q);a=(1-still)*.05*math.sin(t*3.1+ph);p,_=s.pp(q+a*.4,np.clip(o+a*2,-1,1));p=p+jig*np.array([math.sin(t*31+ph),math.cos(t*27+ph*2)])
            c='dark' if (i*37%58)/58.<dark else 'red';blit(im,*s.cs[c][int(k+(1-still)*t*4)%16],*p)
    def tint(s,im,k,col=(34,6,26)):
        if k>0:q=s.pouch&(BB(H,W)<k);im[q]=(im[q]*.45+np.array(col)*.55).astype(np.uint8)
    def warp(s,im,t,shiver=0.,sq=0.,lv=0.):
        """whole picture is pulled about: the atrium shivers or squeezes, the ventricle beats"""
        dx=np.zeros((H,W));dy=np.zeros((H,W));k=s.k
        if shiver:
            a=1.75*shiver*math.sqrt(k);x,y=s.x/k,s.y/k;dx+=a*s.w*(np.sin(x*.16+y*.07-t*23)+.7*np.sin(y*.23-x*.09+t*31));dy+=a*s.w*(np.sin(y*.15-x*.06+t*27)+.7*np.sin(x*.21+t*19+y*.05))
        if sq:dx+=(s.x-s.C[0])*s.w*sq*.26;dy+=(s.y-s.C[1])*s.w*sq*.22
        if lv:dx+=(s.x-s.CL[0])*s.lv*lv*.10;dy+=(s.y-s.CL[1])*s.lv*lv*.10
        return cv2.remap(im,(s.x+dx).astype(np.float32),(s.y+dy).astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
    def pwarp(s,im,sq):
        """the pocket itself squeezes towards its own middle line"""
        if sq<=0:return im
        if not hasattr(s,'pw'):
            d=np.stack([np.hypot(s.x-a,s.y-b) for a,b in s.pc[12:]],0);j=d.argmin(0);q=s.pc[12:][j];r=s.pr[12:][j];w=np.exp(-np.clip(d.min(0)-r*1.35,0,None)/(9*s.k));s.pw=((s.x-q[...,0])*w,(s.y-q[...,1])*w)
        return cv2.remap(im,(s.x+s.pw[0]*sq).astype(np.float32),(s.y+s.pw[1]*sq).astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
MID=Cut(CM,3.6);NEAR=Cut(CN,6.4)
# ------------------------------------------------ fibrin threads and the clot
_fr=np.random.default_rng(9);FIB=[]
for i in range(17):
    u=_fr.uniform(.30,.92);o=_fr.uniform(-.8,.8);u2=np.clip(u+_fr.uniform(-.22,.22),.25,.97);o2=np.clip(-o+_fr.uniform(-.4,.4),-.9,.9);a,b=NEAR.pp(u,o)[0],NEAR.pp(u2,o2)[0];m=(a+b)/2+_fr.normal(0,7,2);q=np.linspace(0,1,14)[:,None];FIB.append((a*(1-q)**2+2*m*q*(1-q)+b*q*q,i/17))
def fibrin(im,k,fade=0.):
    for P,t0 in FIB:
        q=cl((k-t0*.8)/.2);n=int(q*14)
        if n<2 or fade>(1-t0)*.8+.2:continue
        p=[P[:n].round().astype(np.int32)];cv2.polylines(im,p,False,(60,20,20),3);cv2.polylines(im,p,False,(236,206,140),1)
def mkclot(S_=132,seed=4):
    r=np.random.default_rng(seed);yy,xx=np.mgrid[0:S_,0:S_].astype(float);c=S_/2;x,y=(xx-c)/c,(yy-c)/c;a=np.arctan2(y,x*.72);rad=np.hypot(x*.80,y*1.12);ed=.74*(1+.09*np.sin(a*3+1)+.07*np.sin(a*5+2.2)+.045*np.sin(a*9));m=rad<ed;h=np.sqrt(np.clip(1-(rad/ed)**2,0,1))*c*.62
    pts=[];h2=h.copy()
    for _ in range(3000):
        p=r.uniform(6,S_-6,2);rr=r.uniform(5.,8.5)
        if m[int(p[1]),int(p[0])] and all(math.hypot(p[0]-q[0],p[1]-q[1])>(rr+q[2])*.66 for q in pts):pts.append((p[0],p[1],rr))
    for px_,py_,rr in pts:
        d=np.hypot(xx-px_,yy-py_)/rr;b=np.sqrt(np.clip(1-d*d,0,1))*rr*.55;h2=np.maximum(h2,np.where(d<1,h[int(py_),int(px_)]+b,0))
    h2=np.where(m,h2,0);gy,gx=np.gradient(gf(h2,.7));n=1/np.sqrt(1+gx**2+gy**2);lit=np.clip((gx*.48+gy*.60+.64)*n,0,1);v=.08+.74*lit+.35*lit**14;v-=.10*np.clip((h-h2+3)/3,0,1)
    im=ramp(np.clip(v,0,.99),hx('1c0410 360815 540d1c 741622 92242a b03c36 cc5e4c e48c72 f8c4a8'),.8)
    for _ in range(15):
        a0=r.uniform(0,6.28);p0=np.array([c+math.cos(a0)*c*.62,c+math.sin(a0)*c*.46]);a1=a0+r.uniform(1.6,3.6);p2=np.array([c+math.cos(a1)*c*.62,c+math.sin(a1)*c*.46]);p1=(p0+p2)/2+r.normal(0,14,2);q=np.linspace(0,1,24)[:,None];P=[(p0*(1-q)**2+2*p1*q*(1-q)+p2*q*q).round().astype(np.int32)];cv2.polylines(im,P,False,(70,20,24),3);cv2.polylines(im,P,False,(238,206,146),1)
    im=np.clip(im,0,255).astype(np.uint8);e=m&~er(m,3);im[e]=(18,3,10);return im,m
CLOT=mkclot()
def clot(im,x,y,sc,rot=0.,sq=1.,hl=0.):
    a,m=CLOT;h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,1.)[:,:];B=np.array([[sc*sq,0,0],[0,sc/sq**.5,0]]);T_=np.array([[B[0,0],0,x-w/2*B[0,0]],[0,B[1,1],y-h/2*B[1,1]]]);M3=np.vstack([A,[0,0,1]]);F=(np.vstack([T_,[0,0,1]])@M3)[:2]
    s=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,F,s,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),F,s,flags=0)>0;e=dil(mm)&~mm;im[e]=(20,4,12) if hl<.5 else (255,214,120);im[mm]=aa[mm];return mm
CP=NEAR.pp(.68,-.02)[0]            # middle of the pocket
def clotroad(k):
    """near view: from the pocket through its neck into the chamber"""
    P=np.array([CP,NEAR.pp(.42,0)[0],NEAR.pp(.18,0)[0],NEAR.px([.026,.503]),NEAR.px([.0245,.490]),NEAR.px([.027,.474])]);return CubicSpline(np.linspace(0,1,6),P)(cl(k))
_mr=np.array([MID.px(p) for p in((.028,.508),(.024,.499),(.022,.487),(.030,.474),(.042,.467),(.050,.459))])
def midroad(k):return CubicSpline(np.linspace(0,1,6),_mr)(cl(k))
# ------------------------------------------------ thinner beads
_br=np.random.default_rng(8);BEAD=[(_br.uniform(.06,.96),_br.uniform(-.9,.9),_br.uniform(0,6.28),_br.uniform(0,.55)) for _ in range(34)]
def beads(im,t,k):
    for u,o,ph,d in BEAD:
        q=cl((k-d)/.45)
        if q<=0:continue
        p,_=NEAR.pp(lp(-.05,u,ss(q,0,1))+.012*math.sin(t*1.5+ph),o+.08*math.sin(t*1.9+ph*2));x,y=int(p[0]),int(p[1]);cv2.circle(im,(x,y),5,(6,40,44),-1);cv2.circle(im,(x,y),4,(34,170,146),-1);cv2.circle(im,(x-1,y-1),2,(122,246,206),-1);im[max(0,y-2),max(0,x-2)]=(240,255,250)
# ================================================================ glass figure
GL=pk('glass')
def _glass():
    h,w=GL['m'].shape;m=GL['m'];z=gf(np.where(m,GL['z'],GL['z'][m].min()),1.2);gy,gx=np.gradient(z);s=1040/.66;nz=1/np.sqrt(1+(gx**2+gy**2)*s**2);lx=np.clip((-gx*.6*s-gy*.7*s)*nz,-1,1);yy,xx=np.mgrid[0:h,0:w]
    bg=ramp(np.clip(.24+.10*nzf(h,w,40,4)+.38*np.exp(-(((xx/w-.5)/.42)**2+((yy/h-.45)/.34)**2)),0,.99),hx('08101c 0c1a2c 12283e 1a3a52 265068'),.9).astype(np.uint8)
    v=np.clip((1-nz)**1.2*.60+.16+.13*lx+.03*nzf(h,w,3,8),0,.99);g=ramp(v,hx('0a2030 0f3044 16455c 226078 388098 62a8b8 a4dcdc'),.9);im=bg;im[m]=g[m]
    e=m&~er(m,3);im[e]=(140,226,226);p=GL['pid'];j=m&((np.roll(p,1,0)!=p)|(np.roll(p,1,1)!=p));im[j]=(96,190,200)
    o=GL['om'];q=dil(o,3)&~o;im[q]=(8,14,26);im[o]=GL['o'][o];return im
GLI=_glass();_oh,_ow=GLI.shape[:2]
_hm=gf(np.isin(GL['opid'],[i for i,n in enumerate(GL['on']) if re_('ventric|septum|atrium|marginal|diagonal|coronary|descending_artery',n)]).astype(float),5) if 0 else None
import re
_hm=gf(np.isin(GL['opid'],[i for i,n in enumerate(GL['on']) if re.search('ventric|septum|marginal|diagonal|coronary|descending_artery',n)]).astype(float),5);_hc=np.array(GL['pts']['lv']);_gy,_gx2=np.mgrid[0:_oh,0:_ow].astype(np.float32)
_gp=GL['pts'];_v=GL
def gpt(q):q=np.asarray(q,float)+np.array([0,-.030]);return np.array([(q[0])*1040/.66+300,520-(q[1]-.565)*1040/.66])
GROAD=CubicSpline(np.linspace(0,1,9),np.array([gpt(p) for p in((.034,.470),(.018,.490),(.004,.505),(-.004,.522),(-.004,.542),(.001,.558),(.010,.572),(.014,.600),(.027,.655))]))
def glass(t,mark=None):
    b=beat(t);k=_hm*b*.10;im=cv2.remap(GLI,_gx2+((_gx2-_hc[0])*k).astype(np.float32),_gy+((_gy-_hc[1])*k).astype(np.float32),cv2.INTER_NEAREST)
    if mark is not None:
        P=GROAD(np.linspace(0,mark,40)).round().astype(np.int32);cv2.polylines(im,[P],False,(70,20,20),6);cv2.polylines(im,[P],False,(255,206,120),2);x,y=GROAD(mark);glow(im,x,y,13,(255,190,90),.8);clot(im,x,y,.14,-60,1.2,1.)
    return im
# ================================================================ neck and brain, her left side (face to the left)
NE=pk('near')
def _head():
    D=NE;S_=D['skin'];m=S_['m'];h,w=m.shape;s=D['s'];z=gf(np.where(m,S_['z'],S_['z'][m].min()),2.5);gy,gx=np.gradient(z);nz=1/np.sqrt(1+(gx**2+gy**2)*s**2);yy,xx=np.mgrid[0:h,0:w];lx=np.clip((-gx*.6*s-gy*.7*s)*nz,-1,1)
    bg=ramp(np.clip(.24+.10*nzf(h,w,40,4),0,.99),hx('08101c 0c1a2c 12283e 1a3a52 265068'),.9).astype(np.uint8);v=np.clip((1-nz)**1.2*.55+.14+.12*lx+.03*nzf(h,w,3,8),0,.99);g=ramp(v,hx('0a1e2e 0f2d42 16405a 205872 34748e 5c9cb0 9cd4d8'),.9);im=bg;im[m]=g[m];e=m&~er(m,3);im[e]=(140,226,226);p=S_['pid'];j=m&((np.roll(p,1,0)!=p)|(np.roll(p,1,1)!=p));im[j]=(96,190,200)
    q=D['lar']['m'];im[q]=np.clip(D['lar']['im'][q]*.34+np.array([18,50,72])*.66,0,255).astype(np.uint8);b=D['brain']['m'];k=dil(b,5)&~b;im[k]=(12,18,32);im[b]=D['brain']['im'][b];bb=im.copy();V=D['ves']['m'];k=dil(V,5)&~V;im[k]=(18,6,18);im[V]=D['ves']['im'][V];dd=edt(V);lum=dd>3.4;lm=ramp(np.clip(.30+.02*dd+.10*nzf(h,w,2,3),0,.99),hx('2a0612 4a0a1a 6e1220 921c28 b02c32'),.8).astype(np.uint8);im[lum]=lm[lum];return im,b,V
HD,HBm,HV=_head();PX=NE['px'];HH,HW=HD.shape[:2]
_j=int(np.argmin(np.hypot(*(PX['mca']-PX['arm'][0]).T)));ROAD=np.concatenate([PX['cca'][:-3],PX['ica'][2:-1],PX['mca'][2:_j],PX['arm'][1:]]);RL=np.r_[0,np.cumsum(np.hypot(*np.diff(ROAD,axis=0).T))]
def road(k):q=k*RL[-1];return np.array([np.interp(q,RL,ROAD[:,0]),np.interp(q,RL,ROAD[:,1])])
_na=RL[len(PX['cca'])-3+len(PX['ica'])-3+_j-2]/RL[-1];KST=_na+(1-_na)*.24         # it stops a little way up the branch to the arm area
ST=road(KST)
_arm=PX['arm'][int(len(PX['arm'])*.24):];_d=np.full((HH,HW),1e9);_hy,_hx=np.mgrid[0:HH,0:HW]
for a,b in np.concatenate([_arm[::4],PX['arm2'][::5]]):_d=np.minimum(_d,np.hypot(_hx-a,_hy-b))
_d=_d+5*nzf(HH,HW,9,5)
_hr=np.random.default_rng(3);HC=[]
for k_,nn in(('road',64),('eca',12),('b1',6),('b3',6),('b4',6),('b5',6),('b6',6),('b2',6)):
    P=ROAD if k_=='road' else PX[k_];L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(nn):HC.append((k_,P,L,_hr.uniform(),_hr.uniform(-1,1),_hr.integers(16)))
HS=cellsprites(4.2);HSs=cellsprites(2.6)
def head(t,k=None,dim=0.,stuck=False):
    im=HD.copy()
    if dim>0:
        m=HBm&~HV&(_d<62*dim);g=(im[m]@np.array([.3,.59,.11]))[:,None];im[m]=np.clip(g*np.array([.42,.46,.80])+np.array([6,8,30]),0,255).astype(np.uint8);e=HBm&~HV&(np.abs(_d-62*dim)<1.6);im[e]=(255,206,120)
        p=(np.char.equal(np.array(NE['ves']['names']+['']),'arm')|np.char.equal(np.array(NE['ves']['names']+['']),'arm2'))[NE['ves']['pid']]&HV;_=p&(_hy<ST[1]-6);im[_]=(im[_]*np.array([.50,.42,.66])).astype(np.uint8)
    for kn,P,L,u,o,j in HC:
        q=(u*L[-1]+t*230)%L[-1]
        if kn=='road' and stuck and q>KST*L[-1]-6:continue
        i=max(0,min(len(P)-2,int(np.searchsorted(L,q))-1));f=(q-L[i])/(L[i+1]-L[i]+1e-6);p=P[i]*(1-f)+P[i+1]*f;d=P[i+1]-P[i];d=d/(np.linalg.norm(d)+1e-6);big=(kn=='road' and q<L[-1]*.72);p=p+np.array([-d[1],d[0]])*o*(8 if big else 2.4);blit(im,*(HS if big else HSs)['red'][int(j+t*6)%16],*p)
    if k is not None:
        p=road(min(k,KST));q=road(min(k,KST)+.01);a=-math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]));sc=float(np.interp(k,[0,.55,.75,KST],[.23,.21,.16,.135]));clot(im,p[0],p[1],sc,a,1.25 if stuck else 1.1,1.)
    return im
