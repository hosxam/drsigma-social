"""side-on slice of his leg, wide: skin, fat, the thin sheet, muscle. embers creep along the sheet; vessels clot; tissue greys; nerves carry the pain"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/carpetfire']
from kit import *
import kit;_b0=kit._b;_BC={}
def _b(im,x,y,r,pal,line):
    r=round(r*2)/2;k=(r,pal.tobytes(),line)
    if k not in _BC:n=int(r+4);a=np.zeros((2*n+1,2*n+1,3),np.uint8);a[:]=(1,2,3);_b0(a,n,n,r,pal,line);_BC[k]=(a,(a!=np.array([1,2,3])).any(-1),n)
    a,m,n=_BC[k];x,y=int(round(x))-n,int(round(y))-n;h,w=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(w,x+2*n+1),min(h,y+2*n+1)
    if x1>x0 and y1>y0:q=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
WW,HH=560,520
Y,X=np.mgrid[0:HH,0:WW].astype(float);TL=np.tile(B8+.5,(HH//8+1,WW//8+1))[:HH,:WW]
n1,n2,n3,n4=noise(HH,WW,1.6,3),noise(HH,WW,5,4),noise(HH,WW,16,5),noise(HH,WW,2.6,6)
OL=(18,8,20);X0=280
SY=lambda x:132+5*np.sin(np.asarray(x)/83.+.6)+2.*np.sin(np.asarray(x)/29.)
DY=lambda x:SY(x)+34+3*np.sin(np.asarray(x)/21.+1)
FY=lambda x:300+5*np.sin(np.asarray(x)/60.)+2.5*np.sin(np.asarray(x)/23.+2)
FH=15
sy,dy,fy=SY(X),DY(X),FY(X)
EPI=hx('8a4a34 b46a4a d88e66 f0b48a fcd8b4');DER=hx('5a1e24 84363a ac5650 cc7a68 e6a088 f6c6ac fde4d0');FATP=hx('5a300c 8e5614 c08426 e2ac40 f4cc66 fce49a fff6cc')
FASP=hx('4a4a70 74789e 9ca2c0 bec4da d8deea eceff6 fafbfe ffffff');MUSP=hx('260612 4a0e1c 721a28 9a2c34 be4642 dc6c5a f09a80 ffc8aa')
def st_(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
def static():
    im=ramp(np.clip(.24+.08*n3+.34*np.exp(-((X-190)**2/2/150**2+(Y-20)**2/2/80**2)),0,.99),hx('070c22 0e1838 182852 263c72 3a5894 5a7cb8'),.9).astype(np.uint8)
    lay=np.zeros((HH,WW),np.uint8);d=Y-sy
    k=(d>=0)&(d<9);v=.78-.05*d+.06*n1+.10*(np.sin(X*.9+3*n2)>.6)*(d>4);im[k]=ramp(np.clip(v,0,.99),EPI,.7)[k]
    k=(d>=9)&(Y<dy);u=d-9;pap=9+2.6*np.sin(X*.42+n2);k2=(d>=pap-3)&(Y<dy);v=.66-.012*u+.09*np.sin(u*.85+2.2*np.sin(X/13.)+n2)+.06*n1;im[k2]=ramp(np.clip(v,0,.99),DER,.75)[k2];im[(np.abs(d-pap+3)<.8)]=(120,44,44)
    im[(np.abs(d)<1.1)]=OL;im[(d>1)&(d<2.6)]=(255,232,204);lay[(d>=0)&(Y<dy)]=1
    fat,_,gap=cells(HH,WW,25,19,FATP,(98,52,16),7,jit=.45,lw=1.1);k=(Y>=dy)&(Y<fy);sh=np.clip(.86+.20*np.exp(-((Y-dy-40)/40)**2)-.16*st_(Y,fy-26,fy),.5,1.08)[...,None];im[k]=np.clip(fat*sh,0,255).astype(np.uint8)[k];im[np.abs(Y-dy)<1]=(96,34,28);lay[k]=2
    k=(Y>=fy)&(Y<fy+FH);u=Y-fy;v=.62+.17*np.sin(u*1.2+.9*np.sin(X/17.))+.09*np.sin(X*.13+u*.5)+.05*n1+.16*np.exp(-((u-3)/2.6)**2)-.02*np.clip(u-9,0,9);im[k]=ramp(np.clip(v,0,.99),FASP,.7)[k];im[(np.abs(u)<1.)|(np.abs(u-FH)<1.)]=(40,30,64);lay[k]=3
    k=Y>=fy+FH;u=Y-fy-FH;bun=u+5*np.sin(X/61.)+3*np.sin(X/19.+u*.02);seam=np.abs(((bun/38.)%1)-.5)*2;v=.60+.13*np.sin(X*.55+bun*.16+n2*.6)*.7+.11*np.sin(bun*.75+.6*n2)+.05*n1-.34*np.exp(-((1-seam)/.10)**2)-.0011*u+.12*np.exp(-((seam-.5)/.22)**2);im[k]=ramp(np.clip(v,0,.99),MUSP,.75)[k];lay[k]=4
    r=np.random.default_rng(9)
    for i in range(16):                                     # leg hairs and sweat glands: tiny life on top
        x=int(16+i*35+r.uniform(-9,9));y0=float(SY(x));a=r.uniform(-.8,-.3);P=np.array([(x+q*13*math.sin(-a)*1.0+q*q*7,y0-q*17) for q in np.linspace(0,1,7)]).round().astype(np.int32);cv2.polylines(im,[P],False,(30,16,20),1);cv2.line(im,(x,int(y0)),(x-4,int(y0+17)),(110,46,40),2);cv2.circle(im,(x-4,int(y0+18)),2,(90,34,36),-1)
    return im,lay
BASE,LAY=static()
# grey copy: same structure, dusky violet grey
def _dead():
    g=(BASE@np.array([.32,.56,.12]))/255.;v=np.clip(g*.80+.02,0,.99);o=ramp(v,hx('14101e 28223a 403a54 5c566e 7a748a 9a94a4 bcb6c0'),.7).astype(np.uint8);k=LAY==3;o[k]=ramp(np.clip(g*.62,0,.99),hx('1c1020 38202c 5a3438 7c4c46 9c6a58'),.8).astype(np.uint8)[k];return o
DEAD=_dead()
EMB=hx('2a0410 6a0c10 b02410 e85414 ff8a1e ffc040 ffee92 fffbe0')
# ---------------------------------------------------------------- vessels and nerves
def tree(x,seed):
    r=np.random.default_rng(seed);f=float(FY(x));B=[bez([(x-16,f+236),(x+22,f+150),(x-14,f+70),(x,f+FH)],22)];tr=bez([(x,f+FH),(x+3,f-8),(x+r.uniform(-9,9),f-30),(x+r.uniform(-8,8),f-54)],14);B[0]=np.concatenate([B[0],tr[1:]]);p=tr[-1];o=[(B[0],5.2)]
    for s in(-1,1):
        x1=p[0]+s*r.uniform(17,26);yy=float(DY(x1));b=bez([p,(p[0]+s*6,p[1]-16),(x1-s*5,yy+34),(x1,yy+8)],14);o.append((b,3.6))
        for q in(-1,1):x2=x1+q*r.uniform(8,13);o.append((bez([b[-1],(x1+q*2,yy-3),(x2,yy-6),(x2+q*3,yy-17)],9),2.2))
    return o
VX=(38,116,204,292,372,452,528);VT_=[tree(x,i+20) for i,x in enumerate(VX)]
def plen(P):return np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
def at(P,L,s):s=np.clip(s,0,L[-1]);return np.interp(s,L,P[:,0]),np.interp(s,L,P[:,1])
def pl(im,P,c,w):cv2.polylines(im,[np.round(P).astype(np.int32)],False,c,max(1,int(round(w))))
def vessels(im,t,clot):
    """clot(x) 0 open .. 1 shut. red cells climb from below and stop at the plug"""
    for x,B in zip(VX,VT_):
        k=clot(x)
        for P,w in B:pl(im,P,OL,w+4.2)
        for j,(P,w) in enumerate(B):
            c0,c1=((206,46,56),(120,14,30));g=(98,84,112);g1=(44,34,58);a=k if j else 0.;q=lambda u,v:tuple(int(lp(m,n,a)) for m,n in zip(u,v));pl(im,P,q(c0,g),w+2);pl(im,P,q(c1,g1),w-.6)
            if w>3:pl(im,P-[w*.42,0],q((255,150,140),(150,138,160)),1)
        P,w=B[0];L=plen(P);yc=P[:,1];base=np.interp(float(FY(x))+4,yc[::-1],L[::-1])     # distance along at the sheet
        if k>0:                                              # lumpy dark clot in the trunk, above and below the sheet
            for i in range(int(3+10*k)):
                s=base-10+i*4.6*(.6+.4*k)-6*k;px,py=at(P,L,s);r=np.random.default_rng(i+int(x));cv2.circle(im,(int(px),int(py)),int(3+1.2*k),OL,-1)
            for i in range(int(3+10*k)):
                s=base-10+i*4.6*(.6+.4*k)-6*k;px,py=at(P,L,s);_b(im,px+(i%2)*1.2-.6,py,2.6+.9*k,hx('2a040e 5a0c1c 8a1a28 b03038 d8604e'),(50,6,20))
        n=17
        for i in range(n):                                  # cells
            u=(t*.26+i/n)%1;s=u*L[-1]
            if k>.35:
                lim=max(6,base-14*k);s=min(lim-(i%9)*5.5,u*lim*1.6) if i<12 else None
                if s is None or s<2:continue
            px,py=at(P,L,s);cv2.circle(im,(int(round(px)),int(round(py))),2,(255,96,84),-1);im[min(HH-1,int(py)-1),int(px)-1]=(255,214,196)
        if k<.6:
            for j in(1,4):
                Q,_=B[j];l=plen(Q);px,py=at(Q,l,((t*.5+j*.3)%1)*l[-1]);cv2.circle(im,(int(px),int(py)),1,(255,150,130),-1)
_nx=np.arange(-10,WW+12,6.);NMAIN=np.stack([_nx,FY(_nx)-13+4*np.sin(_nx/33.)],1)
NBR=[]
for i,x in enumerate((74,160,250,334,412,494)):
    y=float(np.interp(x,NMAIN[:,0],NMAIN[:,1]));yy=float(DY(x+14));NBR.append(bez([(x,y),(x+4,y-40),(x+26,yy+50),(x+12,yy-6)],22));NBR.append(bez([NBR[-1][13],(x+22,yy+44),(x+34,yy+20),(x+30,yy-8)],10))
def nerves(im,t,g=0.,numb=0.,hot=0.):
    """g glow, hot: sparks racing to the right (up to the brain)"""
    q=lambda a,b:tuple(int(lp(m,n,numb)) for m,n in zip(a,b));A,B_,C=q((196,132,20),(82,82,102)),q((255,214,74),(128,128,146)),q((255,250,190),(168,168,184))
    if g>0 and numb<.5:
        L=np.zeros((HH,WW),np.uint8)
        for P in[NMAIN]+NBR:cv2.polylines(L,[np.round(P).astype(np.int32)],False,1,13)
        k=(L>0)&(TL<.42*g);im[k]=np.clip(im[k]*.6+np.array([255,226,90])*.45,0,255).astype(np.uint8)
    for P in NBR:pl(im,P,OL,5);pl(im,P,A,3);pl(im,P-[1,0],B_,1)
    pl(im,NMAIN,OL,9);pl(im,NMAIN,A,7);pl(im,NMAIN,B_,4);pl(im,NMAIN-[0,1],C,1)
    if hot>0 and numb<.5:
        for P,n,sp in[(NMAIN,5,.34)]+[(b[::-1],1,.8) for b in NBR]:
            L=plen(P)
            for i in range(n):
                s=((t*sp+i/n+L[-1]*.013)%1)*L[-1];px,py=at(P,L,s);r=3 if n>1 else 2;cv2.circle(im,(int(px),int(py)),r+2,(255,150,30),-1);cv2.circle(im,(int(px),int(py)),r,(255,252,220),-1)
# ---------------------------------------------------------------- embers and bacteria
_N=noise(256,WW,(5,3.4),31) if 0 else noise(256,WW,4.2,31);_N=(_N-_N.min())/np.ptp(_N)
def fire(im,t,a,b,g=1.,flame=1.):
    """ember line from a to b along the sheet; slow glow, no flicker"""
    if b-a<4 or g<=0:return
    e=np.clip(np.minimum(X-a,b-X)/22.,0,1);fr=np.exp(-((X-a-9)/17.)**2)+np.exp(-((X-b+9)/17.)**2)     # hotter at the two fronts
    s=int(t*9)%256;s2=int(t*5)%256;yi=np.arange(HH)[:,None];na=_N[(yi+s)%256,(np.arange(WW)[None]+int(t*3))%WW];nb=_N[(yi*2+s2+90)%256,np.arange(WW)[None]]
    u=fy+FH*.5-Y;h=(22+24*fr*flame+30*(nb-.4))*flame*e**.6;up=np.where(u>0,np.clip(1-u/np.maximum(h,3),0,1),np.clip(1+u/11.,0,1))
    v=np.clip(up*(.40+.62*na+.26*fr)*e**.4,0,1)*g;k=v>.16+.20*TL;im[k]=ramp(np.clip(v*1.12-.02,0,.99),EMB,.8).astype(np.uint8)[k]
    r=np.random.default_rng(3)                              # sparks drifting up into the fat
    for i in range(26):
        q=(t*.35+r.uniform())%1;x=a+(b-a)*r.uniform()+6*math.sin(t*1.7+i);y=float(FY(x))-8-52*q*flame
        if q<.8:im[int(y):int(y)+2,int(np.clip(x,0,WW-3)):int(np.clip(x,0,WW-3))+2]=(255,200,90) if q<.4 else (230,96,30)
def glow(im,a,b,t,g=1.,amb=(.62,.62,.92)):
    """night outside, ember light from below: multiplies the whole slice"""
    xc=np.clip(X,a,b);d=np.hypot((X-xc)*.9,Y-fy-6);L=g*np.exp(-(d/74.)**1.4)*(1 if b-a>4 else 0);L=np.floor(L*8+TL*.9)/8;top=np.clip(1-(Y-sy)/90,0,1)*.24;m=np.array(amb)[None,None]+top[...,None]*np.array([1.,1.,.9])+L[...,None]*np.array([.92,.46,.10]);im[:]=np.clip(im*m,0,255).astype(np.uint8)
COC=hx('1a0838 3c1674 6a34b8 a070ea dcc0ff')
def chain(im,x,y,n,a,ph,t,r=3.4):
    pts=[];cx,cy=x,y
    for i in range(n):pts.append((cx,cy));an=a+.55*math.sin(ph+t*2.6+i*.75);cx-=math.cos(an)*r*1.75;cy-=math.sin(an)*r*1.75
    for px,py in pts:cv2.circle(im,(int(round(px)),int(round(py))),int(r+1.6),(14,4,30),-1)
    for px,py in pts:_b(im,px,py,r,COC,(24,8,52))
_r=np.random.default_rng(12);CH=[(_r.uniform(0,1),_r.uniform(-7,6),int(_r.integers(4,8)),_r.uniform(0,6),1 if i%2 else -1) for i in range(26)]
def bugs(im,t,a,b,n=26,sp=1.):
    """chains run along the sheet, both ways, leaders at the fronts"""
    if b-a<6:return
    for i,(u,dy_,m,ph,s) in enumerate(CH[:n]):
        if i<6:x=(b-4-(i//2)*19) if s>0 else (a+4+(i//2)*19)
        else:
            q=(u+t*.11*sp)%1;x=X0+(b-X0)*q if s>0 else X0-(X0-a)*q
        if a-6<x<b+6 and -20<x<WW+20:y=float(FY(x))+FH*.5+dy_+1.5*math.sin(t*3+ph);chain(im,x,y,m,0. if s>0 else math.pi,ph,t)
DN=noise(HH,WW,9,44)
def dead(im,t,a,b,p,skin=0.):
    """grey climbs from the sheet; p 0..1 ; skin 0..1 lets it reach the surface"""
    if p<=0:return None
    e=np.clip(np.minimum(X-a,b-X)/46.,0,1);H_=(e**.7)*(150*p)+13*DN*np.clip(p*3,0,1)-6;u=fy-Y;k=(u<H_)&(u>-FH-(9+5*DN)*p*e)&(e>0);lim=dy+3+3*DN if skin<=0 else dy+3+3*DN-60*skin*np.exp(-((X-X0)/72.)**4);k&=(Y>lim)&(Y>sy)
    ed=k&~(cv2.erode(k.astype(np.uint8),np.ones((5,5)))>0);k2=k&(TL<1.1);im[k2]=DEAD[k2];z=ed&(TL<.55);im[z]=(im[z]*.55+np.array([70,28,50])).clip(0,255).astype(np.uint8);return k
def patch(im,s=1.,x=X0):
    """the small pink patch on the skin"""
    d=np.abs(X-x)/(44+4*n2*.5);w=np.clip(1-d**2.4,0,1)*np.clip(1-(Y-sy)/26.,0,1);k=(Y>sy+1)&(w*.85*s>TL);im[k]=np.clip(im[k]*.55+np.array([232,60,74])*.46,0,255).astype(np.uint8)
def gas(im,t,q):
    r=np.random.default_rng(6)
    for i in range(int(20*q)):
        x=X0+r.uniform(-130,130);y=float(DY(x))+16+r.uniform(0,95);R=r.uniform(4,10)*ss(q,i/26,i/26+.2);y-=1.6*math.sin(t*1.8+i);x+=1.2*math.cos(t*1.4+i*2)
        if R>1.5:cv2.circle(im,(int(x),int(y)),int(R+1.5),(20,14,34),-1);cv2.circle(im,(int(x),int(y)),int(R),(92,120,160),-1);cv2.circle(im,(int(x+R*.15),int(y+R*.2)),max(1,int(R*.72)),(140,176,206),-1);cv2.circle(im,(int(x-R*.35),int(y-R*.35)),max(1,int(R*.28)),(244,252,255),-1)
def scene(t,a=X0,b=X0,clot=None,grey=0.,skin=0.,nerve=0.,hot=0.,numb=0.,g=1.,red=1.,gasq=0.,n=17,cut=None,amb=(.62,.62,.92),fl=1.,sp=1.):
    im=BASE.copy()
    k=dead(im,t,a,b,grey,skin)
    if red:patch(im,red)
    vessels(im,t,clot or (lambda x:0.));nerves(im,t,nerve,numb,hot)
    if gasq:gas(im,t,gasq)
    glow(im,a,b,t,g,amb)
    if nerve>0 and numb<.5:nerves(im,t,nerve*.8,numb,hot)
    fire(im,t,a,b,g,fl)
    if g>.05:bugs(im,t,a,b,n,sp)
    return im
def view2(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
if __name__=='__main__':
    import time;T=time.time();cz=lambda x:1. if abs(x-X0)<150 else 0.
    G=[scene(0),scene(1.,180,390),scene(2.,60,500),scene(3.,60,500,cz,.5),scene(4,20,540,cz,1.,0,1.,1.),scene(5,20,540,cz,1.,1.,0,0,0,1,1,1.)];print((time.time()-T)/6)
    cv2.imwrite('/home/claude/px/vid/carpetfire/t/s.png',np.concatenate([np.concatenate(G[:3],1),np.concatenate(G[3:],1)],0)[...,::-1])
