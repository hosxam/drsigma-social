import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sharedexit']
from kit import *
from secgeo import *
Q='/home/claude/px/vid/sharedexit/'
Y,X=np.mgrid[0:TH,0:TW].astype(float);n1,n2,n4,n12,n40=[noise(TH,TW,s,i+3) for i,s in enumerate((1,2,4,12,40))]
INK=(16,5,22);BB=np.tile(B8+.5,(TH//8+1,TW//8+1))[:TH,:TW]
R_=lambda v,p,d=.8:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(BB-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
WAL=hx('3a0c26 621a3a 8c3050 b44e66 d47680 eca29c fac8b8 ffe8dc');GUT=hx('5a1038 8a2450 b84068 dc6480 f28e98 fcb8b0 ffdccc');LUM=hx('12041e 200a2e 341240 4c1c52 682a62 883c70')
BIL=hx('10240a 1e420c 366a10 5a9418 86ba24 b4da3c dcf26c f6fcb4');JUI=hx('062a3c 0a4a5e 107486 1ea0ac 44c8c8 84e4dc c4f8ec f4fffa')
FAT=hx('03181e 062a32 0c424a 145e64 227e80 3ca09a 6cc4b6 aee4d4')
def cl2(sx,sy,pal,edge,seed,w,**k):return cells(TH,TW,sx,sy,pal,edge,seed,warp=w,**k)
FC,_,_=cl2(34,30,FAT,(2,14,24),9,n12*5,jit=.45,lw=1.4)
OK=hx('5a2410 8a3e1c b8602e da8848 f0ac6a fccc90 ffe6bc fff6e0');HOT=hx('3c040c 6c0a14 a0161c cc2c28 ec5038 fc8058 ffb488 ffe0c0')
AC,ai,ag=cl2(12,11,OK,(74,26,22),5,n4*2,jit=.46,lw=.9);AH,_,_=cl2(12,11,HOT,(50,4,16),5,n4*2,jit=.46,lw=.9)
LO,li,lg=cl2(62,54,OK,(1,1,1),33,n12*7,jit=.44,lw=2.2);lob=(LO.sum(-1)<=3)            # borders of the big lobules
lt=np.random.default_rng(2).uniform(.80,1.14,4000)[np.abs(li).astype(int)%4000][...,None]
_k=(~lob).astype(np.uint8);ld=cv2.distanceTransform(_k,cv2.DIST_L2,5)
_g=np.stack(np.gradient(cv2.GaussianBlur(np.minimum(ld,16).astype(np.float32),(0,0),2)),-1);bev=np.clip(1+.34*(_g[...,0]+_g[...,1]),.62,1.35)[...,None]
def dist(P,R):
    b=np.full(X.shape,1e9);ix=np.zeros(X.shape,int)
    for i in range(len(P)):
        r=R[i]+46;y0,y1,x0,x1=[int(v) for v in(max(0,P[i,1]-r),min(TH,P[i,1]+r),max(0,P[i,0]-r),min(TW,P[i,0]+r))]
        if y1<=y0 or x1<=x0:continue
        s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X[s]-P[i,0],Y[s]-P[i,1])-R[i];k=d<b[s];b[s][k]=d[k];ix[s][k]=i
    return b,ix
# bowel: signed distance to its wall (negative = inside the bowel)
WL=spl([(40,-60),(58,60),(66,180),(74,290),(92,380),(124,462),(188,532),(290,574),(400,590),(500,596)],240)
WD,WI=dist(WL,np.zeros(240));_p=np.concatenate([WL,[(500,900),(-200,900),(-200,-60)]]).astype(np.int32);ins=np.zeros((TH,TW),np.uint8);cv2.fillPoly(ins,[_p],1);ins=ins>0
_m=cv2.distanceTransform(ins.astype(np.uint8),cv2.DIST_L2,5);_o=cv2.distanceTransform((~ins).astype(np.uint8),cv2.DIST_L2,5);DW=np.where(ins,-_m,_o)
_q=np.clip((X-236)/90,0,1);top=168+10*np.sin((X-90)*.05)-88*_q*_q*(3-2*_q)+5*n12;head=(Y>top)&(DW>17)
def shade(im,k,f):im[k]=(im[k]*f).astype(np.uint8)
def lining(im,d,ix,ph,wt,ser=1.):
    k=(d<wt+3)&(d>=0);im[k]=INK;k=(d<wt+1.4)&(d>=0);im[k]=R_(.52+.15*np.sin(d*2.4+n4*.7)+.07*np.sin(ix*1.3+ph)+.05*n1-.0008*(X-160),WAL)[k]
    e=2.6+1.0*np.sin(ix*1.7+ph);k=(d<e+.9)&(d>=0);im[k]=(58,14,30);k=(d<e)&(d>=0);im[k]=R_(.72+.10*n1+.14*np.sin(ix*1.7+ph),GUT)[k]
def hollow(P,R,ix):ux=(X-P[ix,0])/np.maximum(R[ix],2);uy=(Y-P[ix,1])/np.maximum(R[ix],2);return ux,uy,np.sqrt(1-np.clip(ux*ux+uy*uy,0,1))
def frame(d,hot):
    im=FC.copy();im=np.clip(im*np.clip(1+.12*n40-.0006*(Y-200),.7,1.2)[...,None],0,255).astype(np.uint8)
    # portal shadow under the gland's upper edge, the gland itself
    k=np.roll(np.roll(head,9,0),6,1)&~head&(DW>17);shade(im,k,.45)
    G=np.clip((AH if hot else AC)*lt*bev*(1.06 if hot else 1.),0,255).astype(np.uint8);im[head]=G[head]
    gap=head&(ld<(1.6 if not hot else 1.0));im[gap]=(60,10,20) if hot else (70,26,34);k=head&(ld>=1.6)&(ld<3.4)&(BB<.7);im[k]=np.minimum(255,im[k].astype(int)+26).astype(np.uint8)
    e=(cv2.dilate(head.astype(np.uint8),np.ones((5,5)))>0)&~head&(DW>14);im[e]=INK
    # bowel wall and inside
    wt=17;k=(DW<wt+3)&(DW>=0);im[k]=INK;k=(DW<wt+1)&(DW>=0);im[k]=R_(.50+.15*np.sin(DW*1.25+n4*.6)+.05*n1+.05*np.sin(WI*.9),WAL)[k]
    fo=6+13*np.abs(np.sin(WI*.17+.3*np.sin(WI*.05)))**2.2;k=(DW<0)&(DW>-fo-2);im[k]=(54,10,40);k=(DW<0)&(DW>-fo);im[k]=R_(.62+.10*n1+.20*np.sin(WI*.34+.6)-.016*(DW+8)*-1,GUT)[k];k=k&(np.sin(WI*3.2+DW*.2)>.72);shade(im,k,.80)
    k=ins&(DW<=-fo-2);rp=np.sin((X+Y)*.07+1.4*np.sin(Y*.035)+n12*.5);im[k]=R_(.36+.14*rp+.05*n2+.0016*(DW+60),LUM)[k]
    # the two pipes, the short shared pipe, side branches
    Rc,Rp,Rh=rcb(d),rpd(d),rch(d);dc,ic=dist(CB,Rc);dp,ip=dist(PD,Rp);dh,ih=dist(CH,Rh);S=[]
    for i,e,r in SIDE:P=sidep(i,e);S.append((P,np.linspace(r,r*.45,26)*(1+.8*d)))
    ds=np.full(X.shape,1e9);iS=np.zeros(X.shape,int);PS=np.concatenate([p for p,_ in S]);RS=np.concatenate([r for _,r in S]);ds,iS=dist(PS,RS)
    lining(im,ds,iS,2.,3.5)
    # little hill of the door, standing in the bowel
    hill=np.hypot((X-140)*.95,(Y-446))-25;hill=np.where(((X-CH[-1][0])*(CH[-1]-CH[-5])[0]+(Y-CH[-1][1])*(CH[-1]-CH[-5])[1]>0),9e9,hill);k=(hill<2.5)&(DW<6);im[k]=INK;k=(hill<0)&(DW<8);im[k]=R_(.60-.010*((X-138)+(Y-440))+.06*n1+.10*np.sin(hill*1.1),GUT)[k]
    dm=np.minimum(np.minimum(dc,dp+1.5),dh);im_=im
    lining(im,dp,ip,1.,6.);u_=CH[-1]-CH[-5];u_/=np.hypot(*u_);out=((X-CH[-1][0])*u_[0]+(Y-CH[-1][1])*u_[1]>-1.);dh=np.where(out,1e9,dh)
    q=im.copy();lining(q,np.minimum(dc,dh),np.where(dc<dh,ic,ih+200),0.,9.);k=(np.minimum(dc,dh)<12)&(dp>=0)&(ds>=0);im[k]=q[k]
    # lumens. juice from the right, bile from above, both in the short pipe
    k=ds<0;im[k]=R_(.42+.05*n2,JUI)[k]
    ux,uy,nz=hollow(PD,Rp,ip);k=dp<0;im[k]=R_(.16+.52*np.clip(ux*.35+uy*.45+nz*.55,0,1)+.03*n2+.03*np.sin(ip*.9+2*n12),JUI)[k]
    ux,uy,nz=hollow(CB,Rc,ic);vb=.14+.55*np.clip(ux*.42+uy*.30+nz*.58,0,1)+.03*n2+.03*np.sin(ic*.9+2*n12);k=dc<0;im[k]=R_(vb,BIL)[k]
    ux,uy,nz=hollow(CH,Rh,ih);vh=.14+.55*np.clip(ux*.42+uy*.30+nz*.58,0,1)+.03*n2;k=(dh<0);mx=(BB<np.clip(.5+((X-CH[ih,0])*.9+(Y-CH[ih,1])*.2)/36+.10*np.sin(ih*.5+n12),0,1));im[k]=np.where(mx[...,None],R_(vh,JUI),R_(vh,BIL))[k]
    # red rim of the door ring muscle
    k=(np.abs(hill+4)<1.2)&(DW<2)&(dh>1);shade(im,k,.7)
    return im,np.minimum(np.minimum(dc,dp),np.minimum(dh,ds))<11
def field():
    """0..1 order in which the gland is reached by the trouble: from the pancreas pipe outward"""
    dp,ip=dist(PD,rpd(0));f=np.clip(np.where(dp>1e8,60,dp)/60.,0,1);d2=np.min(np.stack([np.hypot(X-x,Y-y) for x,y in PD[::6]]),0);return np.clip(d2/230.+.10*np.random.default_rng(6).random(4000)[np.abs(li).astype(int)%4000]*1.0+.03*n4,0,1)
if __name__=='__main__':
    L=[];
    for i in range(6 if len(sys.argv)<2 else 2):
        d=i/5. if len(sys.argv)<2 else i;a,m=frame(d,0);b,_=frame(d,1);L.append((a,b))
    if len(sys.argv)<2:pickle.dump(dict(L=L,f=field().astype(np.float32),head=head,li=np.abs(li).astype(np.int32),ins=ins,DW=DW.astype(np.float32)),open(Q+'a/sec.pkl','wb'))
    cv2.imwrite(Q+'t/sec.png',cv2.resize(np.concatenate([L[0][0],L[-1][1]],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
