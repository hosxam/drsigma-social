"""the cut: bile pipe standing upright, stone at its foot, small door into the gut on the left. 420 x 780, screen left = her right"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.interpolate import CubicSpline
Q='/home/claude/px/vid/greenflood/';TW,TH=420,780
Y,X=np.mgrid[0:TH,0:TW].astype(float);n1,n2,n4,n12,n40=[noise(TH,TW,s,i+13) for i,s in enumerate((1,2,4,12,40))];INK=(12,5,20);BB=np.tile(B8+.5,(TH//8+1,TW//8+1))[:TH,:TW]
R_=lambda v,p,d=.8:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(BB-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
def spl(P,n):P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return CubicSpline(l/l[-1],P)(np.linspace(0,1,n))
N=240;CL=spl([(262,-40),(257,80),(262,220),(256,360),(242,470),(218,548),(184,592),(151,618)],N);U=np.linspace(0,1,N);US=.815;DOOR=CL[-1]
def rad(d,op=0.):
    r=np.interp(U,[0,.3,.6,.78,.86,.93,1.],[21,20,20,21,17,10,7.5]);g=np.interp(U,[0,.70,US,US+.05,1],[1.,1.,.55,0,0]);return r*(1+.85*d*g)+op*np.interp(U,[.78,.88,1.],[0,8,13])
WAL=hx('3a0c26 621a3a 8c3050 b44e66 d47680 eca29c fac8b8 ffe8dc');GUT=hx('4a0c30 7c1c44 ac3458 d25670 ea828a f8b0a8 ffd8cc');LUM=hx('0e0618 1a0c28 2a143a 3c1e4c 502c5e 684078')
LIVP=hx('22060c 460e14 6e1a1c 962c26 b84634 d06a4e e2927a f4c0aa');PANC=hx('40160c 6c2a14 9a4a20 c06e32 dc964e eebc7a f8dcaa fff2d6');FIB=hx('08121e 0e1e2e 162e42 204258 2e586e 427286 6292a0 90b6bc');FATP=hx('5a3c14 8a6420 b88e36 dab458 f0d484 fcecb4')
def cl2(sx,sy,p,e,s,w,**k):return cells(TH,TW,sx,sy,p,e,s,warp=w,**k)
LC,lx_,_=cl2(15,14,LIVP,(30,6,12),4,n4*2,jit=.45,lw=1.);AC,ai,_=cl2(12,11,PANC,(70,26,18),5,n4*2,jit=.46,lw=.9);LO,li,_=cl2(64,56,PANC,(1,1,1),33,n12*7,jit=.44,lw=2.2);lob=LO.sum(-1)<=3;ld=cv2.distanceTransform((~lob).astype(np.uint8),cv2.DIST_L2,5)
_g=np.stack(np.gradient(cv2.GaussianBlur(np.minimum(ld,16).astype(np.float32),(0,0),2)),-1);bev=np.clip(1+.34*(_g[...,0]+_g[...,1]),.6,1.35)[...,None]
def dist(P,R,pad=52):
    b=np.full(X.shape,1e9);ix=np.zeros(X.shape,int)
    for i in range(len(P)):
        r=R[i]+pad;y0,y1,x0,x1=[int(v) for v in(max(0,P[i,1]-r),min(TH,P[i,1]+r),max(0,P[i,0]-r),min(TW,P[i,0]+r))]
        if y1<=y0 or x1<=x0:continue
        s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X[s]-P[i,0],Y[s]-P[i,1])-R[i];k=d<b[s];b[s][k]=d[k];ix[s][k]=i
    return b,ix
WL=spl([(-60,322),(30,330),(100,366),(142,430),(158,520),(160,620),(152,710),(138,840)],420);_p=np.concatenate([WL,[(-300,840),(-300,322)]]).astype(np.int32);ins=np.zeros((TH,TW),np.uint8);cv2.fillPoly(ins,[_p],1);ins=ins>0
WD,WI=dist(WL,np.zeros(420),70);DW=np.where(ins,-WD,WD)
PD=spl([(470,430),(390,452),(320,500),(262,556),(206,584)],100);RP=np.linspace(11,7,100);CYS=spl([(-70,262),(-20,236),(34,206),(78,176),(112,160),(146,186),(182,204),(214,178),(240,186),(258,214)],120);RC=np.interp(np.linspace(0,1,120),[0,.2,.36,.5,.62,1],[44,40,31,17,10,8.5])*(1+.07*np.sin(np.arange(120)*.6))
def shade(im,k,f):im[k]=(im[k]*f).astype(np.uint8)
def lining(im,d,ix,ph,wt):
    k=(d<wt+3)&(d>=0);im[k]=INK;k=(d<wt+1.4)&(d>=0);im[k]=R_(.52+.15*np.sin(d*2.2+n4*.7)+.06*np.sin(ix*1.3+ph)+.05*n1-.0008*(X-200),WAL)[k];e=3.2+1.1*np.sin(ix*1.5+ph);k=(d<e+.9)&(d>=0);im[k]=(58,14,30);k=(d<e)&(d>=0);im[k]=R_(.74+.10*n1+.14*np.sin(ix*1.5+ph),GUT)[k]
def hollow(P,R,ix):ux=(X-P[ix,0])/np.maximum(R[ix],2);uy=(Y-P[ix,1])/np.maximum(R[ix],2);return .15+.52*np.clip(ux*.48+uy*.10+np.sqrt(1-np.clip(ux*ux+uy*uy,0,1))*.62,0,1)+.03*n2+.02*np.sin(ix*.7+2*n12)
def tissue():
    s=np.sin(X*.22+2.6*n12+.02*Y)+.55*np.sin(X*.47+Y*.03+3.4*n12);im=R_(.40+.13*s+.05*n2-.0003*(X-200),FIB)              # strands of soft tissue
    r=np.random.default_rng(8)
    for i in range(150):       # small yolk-yellow fat drops caught in the strands
        x,y,q=r.uniform(0,TW),r.uniform(110,520),r.uniform(4,10);d=np.hypot(X-x,(Y-y)*1.05)
        if q<6 or n12[int(y),int(x)]>.0:im[d<q+1.2]=INK;k=d<q;im[k]=R_(.62-.05*((X-x)+(Y-y))/q*3+.04*n1,FATP)[k]
    lv=(Y<104+16*np.sin(X*.018+.6)+5*n12);k=np.roll(np.roll(lv,9,0),5,1)&~lv;shade(im,k,.42);im[lv]=LC[lv];e=cv2.dilate(lv.astype(np.uint8),np.ones((5,5)))>0;im[e&~lv]=INK;k=lv&(cv2.erode(lv.astype(np.uint8),np.ones((7,7)))==0)&(Y>60);im[k]=np.minimum(255,im[k]*1.2+12).astype(np.uint8)
    top=398+12*np.sin((X-90)*.045)-60*np.clip((X-300)/110,0,1)+6*n12;head=(Y>top)&(DW>17);k=np.roll(np.roll(head,9,0),6,1)&~head&(DW>17);shade(im,k,.42)
    lt=np.random.default_rng(2).uniform(.80,1.14,4000)[np.abs(li).astype(int)%4000][...,None];G=np.clip(AC*lt*bev,0,255).astype(np.uint8);im[head]=G[head];im[head&(ld<1.6)]=(70,24,30);e=(cv2.dilate(head.astype(np.uint8),np.ones((5,5)))>0)&~head&(DW>14);im[e]=INK
    wt=18;k=(DW<wt+3)&(DW>=0);im[k]=INK;k=(DW<wt+1)&(DW>=0);im[k]=R_(.48+.15*np.sin(DW*1.2+n4*.6)+.05*n1+.05*np.sin(WI*.9),WAL)[k]
    k=ins;im[k]=R_(.30+.10*np.sin((X*.5+Y)*.07+1.4*np.sin(Y*.035)+n12*.6)+.05*n2,LUM)[k]                                     # inside of the gut, back wall
    for lay,(a,fq,ph,dk) in enumerate(((27,.36,1.5,.55),(19,.42,0.,1.))):          # two rows of finger-like villi
        fo=a*np.abs(np.sin(WI*fq+ph+.25*n4))**.55+2;k=ins&(DW>-fo-2);im[k]=(44,8,34);k=ins&(DW>-fo);im[k]=np.clip(R_(.44+.30*np.abs(np.sin(WI*fq+ph+.4))+.10*n1-.010*(DW+10),GUT)[k]*dk,0,255).astype(np.uint8)
    return im
def frame(base,d,op=0.):
    im=base.copy();R=rad(d,op);dc,ic=dist(CL,R);dp,ip=dist(PD,RP);dy,iy=dist(CYS,RC*(1+.35*d));hill=np.hypot((X-166)*.80,(Y-612)*.92)-30
    k=(hill<2.5)&(DW<10)&(X<172);im[k]=INK;k=(hill<0)&(DW<12)&(X<172);im[k]=R_(.62-.009*((X-150)+(Y-606))+.06*n1+.10*np.sin(hill*1.1),GUT)[k]
    u=DOOR-CL[-7];u/=np.hypot(*u);out=((X-DOOR[0])*u[0]+(Y-DOOR[1])*u[1]>-1.);dc=np.where(out,1e9,dc)
    lining(im,dp,ip,1.,6.);q=im.copy();lining(q,np.minimum(dc,dy),np.where(dc<dy,ic,iy),0.,9.);k=(np.minimum(dc,dy)<12)&(dp>=0);im[k]=q[k];k=(dp<0);im[k]=R_(hollow(PD,RP,ip)+.10,hx('2a2044 463868 6a5a92 9486b8 bcb2d6 e2dcf0 f8f6fc'))[k]
    m=(dc<0)|(dy<0);V=np.where(dc<0,hollow(CL,R,ic),hollow(CYS,RC,iy));UU=np.where(dc<0,ic/(N-1.),.30);return dict(im=im,m=m,V=V.astype(np.float32),U=UU.astype(np.float32),R=R)
if __name__=='__main__':
    B=tissue();L=[frame(B,i/5.) for i in range(6)];O_=[frame(B,.55,.5),frame(B,.40,1.),frame(B,.0,1.)]
    G=pickle.load(open('/home/claude/px/vid/dammedkidney/a/sect.pkl','rb'));ge=[(a[...,[0,2,1]] if 0 else a,m) for a,m in G['germ']]
    st=pickle.load(open('/home/claude/px/vid/dammedkidney/a/stone.pkl','rb'));print(type(st),st.keys() if isinstance(st,dict) else len(st),G.keys(),[a.shape for a in ge[0]])
    pickle.dump(dict(L=L,O=O_,CL=CL,US=US,germ=ge,rbc=G['rbc'],DOOR=DOOR,ins=ins,PD=PD),open(Q+'a/sec.pkl','wb'))
    P0=hx('0a2410 14461a 247024 48a02c 80c83c b6e45c e2f698 fbffdc')
    def sh(f):i=f['im'].copy();i[f['m']]=R_(f['V'],P0)[f['m']];return i
    cv2.imwrite(Q+'t/sec.png',np.concatenate([sh(L[0]),sh(L[5]),sh(O_[1])],1)[...,::-1])
