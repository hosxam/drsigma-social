"""baby stomach cut open from the front: gullet, stomach, pylorus (gate) on image left, first bends of the duodenum, bile duct below.
st(th,op,w,sq): th muscle thickness 0..1, op myotomy 0..1, w wave position on the stomach axis or None, sq overall squeeze"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
from scipy.interpolate import CubicSpline
OUT='/home/claude/px/vid/stuckgate/a/';X,Y=X_,Y_
def vt(pts,rs,mod=None,n=110):
    t=np.linspace(0,1,len(pts));u=np.linspace(0,1,n);P=CubicSpline(t,np.array(pts,float))(u);R=np.maximum(1.2,np.interp(u,t,rs) if len(rs)<4 else CubicSpline(t,np.array(rs,float))(u))
    if mod is not None:R=R*mod(u)
    b=np.full((H,W),1e9);U=np.zeros((H,W))
    for i,(p,r) in enumerate(zip(P,R)):d=np.hypot(X-p[0],Y-p[1])-r;k=d<b;b[k]=d[k];U[k]=u[i]
    return b,U,P,R
smin=lambda a,b,k:-k*np.log(np.exp(-np.clip(a/k,-40,40))+np.exp(-np.clip(b/k,-40,40)))
STP0=[(226,112),(240,150),(240,200),(222,248),(190,278),(162,284),(141,279)];STP1=[(226,112),(240,150),(240,200),(226,248),(204,276),(182,286),(166,284)];STR=[42,52,54,48,33,21,9]
CH=[(166,284),(136,277),(96,261)];DUP=[(94,260),(74,246),(50,252),(42,296),(42,360),(48,440),(62,540)];DUR_=[8,19,22,20,20,21,21]
ESP=[(186,-20),(188,40),(196,78),(212,104)];ESR=[11,11,10,12]
n1=noise(H,W,1.4,5);n2=noise(H,W,3,8);n3=noise(H,W,10,6);w15=noise(H,W,15,11);w6=noise(H,W,6,3)
MUS,_,_=cells(H,W,8,6.5,hx('5e0e1a 7c1a22 98262a b23a34 c85244'),(58,8,20),seed=9,jit=.5)
def dseg(x,y,a,b):
    a,b=np.array(a,float),np.array(b,float);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab),0,1);return np.hypot(x-a[0]-q*ab[0],y-a[1]-q*ab[1])
DS=dseg(X,Y,(158,283),(106,264))      # above the channel axis
BD=[(116,300),(114,340),(110,372),(92,390),(62,398)]
def backdrop():
    im=bgd('080a18 0e1226 161c38 20294c 2c3862',4,(150,240,150))
    ed=86-.10*X+9*np.sin(X/37.)-.0*Y;k=Y<ed;im[k]=ramp(np.clip(.36-.0020*(ed-Y)+.04*n1+.05*n3,0,.99),hx('14060a 2a0e12 461c1a 622a22 7e3c2e 9c5442'),.8)[k];im[np.abs(Y-ed)<1.3]=(6,3,8)
    a,_,_=cells(H,W,9,8,hx('7a5428 8e683a a27c4a b69058 caa86e'),(92,60,34),seed=5,jit=.45);k=(np.hypot((X-122)/74,(Y-352)/52)+.06*np.sin(X/9.+Y/13.)<1);im[k]=(a[k]*np.array([.70,.64,.60])).astype(np.uint8)
    for pts,r in(([(330,330),(270,322),(214,330),(180,352),(206,384),(270,376),(330,380)],19),([(330,420),(262,420),(200,428),(150,420),(116,436),(130,470),(200,466),(320,470)],19),([(330,512),(240,512),(160,512),(100,506),(80,540)],20)):
        d,u=polyd(X,Y,bez(pts,70));q=d/r;k=q<1;g=np.gradient(gf(np.minimum(d,40),1.5));v=.60-.42*q**2-.16*(g[1]*.6+g[0]*.8)*q+.07*np.sin(u*(150 if u.max()<3 else 1.6)+2*n3)+.03*n1;im[k]=ramp(np.clip(v*.86,0,.99),hx('1e0c1c 3a1628 5a2438 7c384a 9c5060 bc7078'),.8)[k];im[(q>.96)&(q<1.05)]=(10,4,12)
    return im
BG=backdrop()
def lat(U,P,R):
    n=len(P);q=np.linspace(0,1,n);cx,cy=np.interp(U,q,P[:,0]),np.interp(U,q,P[:,1]);tg=np.gradient(P,axis=0);tx,ty=np.interp(U,q,tg[:,0]),np.interp(U,q,tg[:,1]);return ((X-cx)*(-ty)+(Y-cy)*tx)/np.hypot(tx,ty)/np.interp(U,q,R)
def st(th=0.,op=0.,w=None,sq=0.):
    md=lambda u:(1-.16*sq)*(1-(0 if w is None else (.50*math.exp(-max(0,.12-w)*9))*np.exp(-((u-w)/.085)**2)))
    a_=np.array(STP0,float);b_=np.array(STP1,float);k_=th*(1-op);sto,Us,Ps,Rs=vt(a_+(b_-a_)*k_,STR,md);r=lerp3(9.5,1.2,th)+8.5*op;ch,Uc,Pc,Rc=vt(CH,[r+1.,r,r+.6]);duo,Ud,Pd,Rd=vt(DUP,[lerp3(8,3,k_)]+DUR_[1:]);eso,Ue,Pe,Re=vt(ESP,ESR,lambda u:1-.30*(1-sq)*np.exp(-((u-.86)/.12)**2))
    S=np.minimum(np.minimum(smin(sto,eso,3.),duo),ch);lum=S<0;reg=np.argmin(np.stack([sto,ch,duo,eso]),0);E=edt(~lum)
    base=np.where(reg==0,13.,np.where(reg==3,9.,10.));base=gf(base,6)
    al,pe=(X-133)*.94+(Y-274)*.34,-(X-133)*.34+(Y-274)*.94;up=pe<0      # muscle ring in long section: an olive round the channel
    ax=22+22*th;bu,bl=(13+27*th)*(1-op)+1e-3,13+27*th;q=np.sqrt((np.abs(al)/ax)**2.4+(np.abs(pe)/np.where(up,bu,bl))**2.4)**(1/1.2)**.5
    ell=(q-1)*np.where(up,bu,bl)*.9;ell=gf(ell,1.2);O=np.minimum(E-base,ell);solid=(~lum)&(O<0);big=np.where(ell<0,9,0)
    im=BG.copy()
    sh=np.roll(np.roll(O<0,8,0),5,1);im[sh]=(im[sh]*.42).astype(np.uint8)
    # bile duct, green, entering the far bowel past the gate
    _bz=bez(BD,20);d,_u=polyd(X,Y,_bz);_cx=np.interp(Y,_bz[:,1],_bz[:,0]);k=d<8;im[k]=ramp(np.clip(.80-.07*d-.03*(X-_cx),0,.99),hx('1c3a10 2c5c14 4a861c 78b02c b4d858 e8f6a4'),.7)[k];im[(d>=8)&(d<9.6)]=(10,16,8)
    ls=lat(Us,Ps,Rs);ld=lat(Ud,Pd,Rd);ph=ls*7.5*np.clip(np.interp(Us,np.linspace(0,1,110),Rs)/50,.4,1.1)+w15*.75+.16*w6+.4*np.sin(Us*15);hs=np.abs(np.sin(ph))**.55*6+.6*n2
    ring=np.clip((Ud-.22)/.08,0,1);pr=Ud*80+1.4*ld**2+.45*w6;hd=ring*np.abs(np.sin(pr))**.5*6+(1-ring)*1.2*n2+.7*n1
    def shd(h,fs):
        gy,gx=np.gradient(gf(h,.8));return .47+.17*-(gx*.8+gy)+fs-.32*np.clip(1-(-S)/16,0,1)+.05*n1+.10*np.exp(-((X-200)**2+(Y-150)**2)/(2*60**2)),gx+gy
    v,g=shd(hs,.17*(np.abs(np.sin(ph))**.6-.6));A=ramp(np.clip(v,0,.99),hx('30081a 5a1228 8a2236 b43a46 d65c5c ee8478 fcb09a ffdccc'),.8)
    v2,g2=shd(hd,.17*ring*(np.abs(np.sin(pr))**.6-.6));B=ramp(np.clip(v2,0,.99),hx('2c0a24 541640 80285a a84270 c86684 e08e9c f6bcbc ffe4dc'),.8)
    v3=.44+.12*np.sin((X-190)*1.1+.5*w6)-.03*np.abs(X-190)+.05*n1;D=ramp(np.clip(v3,0,.99),hx('30081a 5a1228 8a2236 b43a46 d65c5c ee8478 fcb09a'),.8)
    for i,q in((0,A),(1,A),(2,B),(3,D)):k=lum&(reg==i);im[k]=q[k]
    sp=(np.where(reg==2,g2,g)<-1.35)&lum&(np.random.default_rng(3).random((H,W))<.34);im[sp]=(255,238,222)
    cs,_=cv2.findContours(lum.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);arc=np.zeros((H,W));off=1.
    for q in cs:
        q=q[:,0]
        if len(q)<12:continue
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.stack([gf(q[:,0].astype(float),2,mode='wrap'),gf(q[:,1].astype(float),2,mode='wrap')],1),axis=0).T))];arc[q[:,1],q[:,0]]=s+off;off+=s[-1]+30
    _,ii=edt(arc==0,return_indices=True);AR=arc[ii[0],ii[1]];gyy,gxx=np.gradient(gf(np.where(lum,-1,E),3));gg=np.hypot(gxx,gyy)+1e-6;lt=-(gxx*.55+gyy*.83)/gg
    m1=np.full((H,W),4.6);m2=np.full((H,W),7.4);f=E
    v=np.where(f<m1,.70+.15*np.sin(AR*1.2)-.05*f,np.where(f<m2,.80+.08*n1,.42+.20*np.sin(AR*.55+E*1.4+n2)))+.20*lt
    for c,p1 in((solid&(f<m1)&(reg!=2),'5a1420 8c2a30 c04e46 e47e62 f8ae8a ffd8b8 fff4e4'),(solid&(f<m1)&(reg==2),'5e1230 943050 c8586c ea8a8c fcb8a8 ffdccc fff4ec'),(solid&(f>=m1)&(f<m2),'7a4a3c b07c62 d8a888 f0ccac fce8d0'),(solid&(f>=m2),'34060e 5a0e18 861e24 b03834 cc5c4c e68c74')):im[c]=ramp(np.clip(v,0,.99),hx(p1),.7)[c]
    mus=solid&(f>=m2)&(big>4)&(E>m2+.3);lt2=np.clip(.86+.30*lt+.05*n1,.5,1.35);z=np.clip(MUS*lt2[...,None]*1.04,0,255).astype(np.uint8);im[mus]=z[mus]
    for z in(m1,m2):im[solid&(np.abs(f-z)<.55)]=(84,20,28)
    im[solid&(O>-1.5)]=(255,214,190);im[(~lum)&(O>=0)&(O<1.6)]=(12,3,8);im[(~lum)&(E<1.3)]=(40,6,12);im[lum&(edt(lum)<1.8)&(reg!=1)]=(66,16,26)
    d,_=polyd(X,Y,np.array([(74,393),(56,401)]));k=(d<3.6)&(X>54)&~(lum&(X<56));im[k]=ramp(np.clip(.80-.12*d,0,.99),hx('1c3a10 2c5c14 4a861c 78b02c b4d858 e8f6a4'),.7)[k];im[(d>=3.6)&(d<5)&~lum&(X<76)]=(30,24,8)
    return dict(im=im,lum=lum,reg=reg.astype(np.uint8),mus=mus|(solid&(big>4)&False),Pc=Pc)
def lerp3(a,b,k):return a+(b-a)*k
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[st(0),st(1),st(1,0,.7),st(1,1)]
        cv2.imwrite(OUT+'../t/sec.png',cv2.resize(np.concatenate([q['im'] for q in L],1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
    else:
        o={};o['grow']=[st(i/7) for i in range(8)];print('g',flush=True)
        o['wave']=[st(1,0,.12+.86*i/11) for i in range(12)];o['ret']=[st(1,0,None,q) for q in(.33,.66,1.)];print('w',flush=True)
        o['op']=[st(1,i/6) for i in range(1,7)];o['owave']=[st(1,1,.12+.86*i/8) for i in range(9)]
        pickle.dump(o,open(OUT+'sec.pkl','wb'));print('ok')
