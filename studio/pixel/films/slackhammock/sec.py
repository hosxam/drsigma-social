"""live painted section, millimetres: u to the right (her back), w up, 0,0 = the neck of the bladder. bladder, pipe, the muscle hammock cut through, pubic bone"""
from kit import *
HERE='/home/claude/px/vid/slackhammock/'
URI=hx('3a1602 6e3204 a65a08 d6880e f0b024 fed048 ffe680 fff6c4 ffffff');WAL=hx('240816 481028 74203c a03a50 c45c62 e0847c f4b09c fed6c0 fff0e4');MUC=hx('5a1a30 8a3048 b85064 dc7c84 f4aca6 fcd4c8 fff0e8')
HAM=hx('28030c 520a14 84121e b2222c d43a3a ec5e4e fa8a6c ffb898 ffe0cc');BON=hx('3a2c30 64524a 8e7862 b49c7a d2bc98 e8d8b8 f8efd8 ffffff');BG=hx('0c0a20 14122e 1e1a40 2a2454 382f6a 4a3e80');BLU_=hx('06224a 0c4a8c 1c86d0 6cc4f4 c4ecff ffffff')
T8=np.tile(B8,(66,38))[:H,:W].astype(np.float32);F4=np.float32
def q_(v,p,d=.8):return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+T8*d),0,len(p)-1).astype(int)].astype(np.uint8)
def sm_(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
S=3.9;OX,OY=146.,262.
U=((X_-OX)/S).astype(F4);Wm=((OY-Y_)/S).astype(F4);N1,N4,N20,N60=[noise(H,W,a,b).astype(F4) for a,b in((1.2,3),(5,4),(22,5),(60,6))]
def px(u,w):return OX+u*S,OY-w*S
def _bg():
    v=.26+.10*N20+.12*N60+.30*np.exp(-((U/36)**2+((Wm-4)/50)**2));im=q_(v,BG,.9);f=np.sin((U*.7+Wm*.5)*1.0+3*N20)+.4*N4;k=f>1.1;im[k]=np.minimum(255,im[k].astype(int)+[16,12,24]).astype(np.uint8);return im
BG0=_bg()
def edt(m):return cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3)/S
def smo(m,s):return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)>.5
_yy=np.linspace(-1,1,10)
PEND=-43.
def cx(w):return -.0035*np.clip(-w,0,99)**2*.6
def band(u,g,ti):
    """middle line of the hammock; g 0..1 sag, ti 0..1 tight"""
    a=-15.+4.2*ti+.16*(u)-.10*ti*u*0;return a+.0038*(u-4)**2*(1-.3*ti)-g*(11.5-.0075*(u-6)**2).clip(0) if not np.isscalar(u) else a+.0038*(u-4)**2*(1-.3*ti)-g*max(0,11.5-.0075*(u-6)**2)
def bone(im,dy=0):
    """pubic bone, cut: hard shell, spongy middle"""
    a=math.radians(-34);x,y=U+34,Wm+2;p,q=x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a);e=(np.abs(p/20)**2.5+np.abs(q/9.5)**2.5)**(1/2.5);k=e<1.06;im[k]=(24,8,18);m=e<1.;im[m]=q_(.74-.12*q/9+.05*N1-.10*(p/20),BON)[m];s=e<.80;h=np.sin(p*2.1+2.2*N4)*np.sin(q*2.4+2*N20)+.3*N1;im[s]=q_(np.where(h>.05,.62,.30)+.05*N1-.05*q/9,BON*np.array([1.,.88,.84]))[s]
def draw(t,push=0.,g=0.,ti=0.,op=0.,q=0.,urine=0.,drop=None,fat=1.,calm=0.,beads=None,wave=None,dim=0.,glow=0.):
    """push 0..1 pressed bladder | g sag | ti tight | op pipe open 0..1 | q bladder squeezes | urine 0..1 front in the pipe | drop 0.. falling | fat hammock thickness"""
    im=BG0.copy();dn=-3.4*push-4.5*g;breathe=.35*math.sin(t*2.1)
    th=(4.6+1.9*ti-1.5*g)*fat;L=band(U,g,ti)+.4*math.sin(t*1.7)*(1-ti);d=(Wm-L)/np.sqrt(1+(.16+.0076*(U-4))**2);sway=np.sin(d*2.5+.35*np.sin(U*.24)+.5*N4)
    # far half of the hammock, behind the pipe
    k=np.abs(d+1.6)<th*1.02;im[k&(np.abs(d+1.6)>th*.90)]=(18,2,10);k=np.abs(d+1.6)<th*.90;im[k]=q_(.20+.07*sway+.05*d/th,HAM)[k]
    # pipe
    c=cx(Wm);x=U-c;ax=np.abs(x);w0=dn;lo=Wm<w0+7;cl_=np.exp(-((d)/(th*1.1))**2);wob=.28*np.sin(Wm*.9+t*5)*op
    hw=op*(2.5+wob)*(1-.25*(Wm<-34));fun=np.clip((Wm-w0+1)/8,0,1)**1.6*6.0*(.25+.75*op);hw=np.where(Wm>w0-1,np.maximum(hw,fun),hw);wt=3.3-.9*ti*cl_;ed=hw+wt
    fade=np.clip((Wm-PEND)/5,0,1);pm=lo&(Wm>PEND)&(T8+.5<fade+.02);k=pm&(ax<ed+1.2/S);im[k]=(30,6,16);k=pm&(ax<ed);im[k]=q_(.50-.17*x/5.5+.13*np.sin(Wm*2.0+.6*N4)+.05*N1,WAL)[k]
    k=pm&(ax<hw+1.0);im[k]=q_(.64-.06*x+.09*np.sin(Wm*1.2),MUC)[k];k=pm&(ax<hw);im[k]=(38,8,24);k=pm&(hw<.35)&(ax<.32+.0*x);im[k]=(70,16,36)
    if urine>0:
        f=lp(w0+4,PEND,cl(urine));k=lo&(Wm>f)&(ax<np.maximum(hw,.0))&(Wm>PEND);im[k]=q_(.60-.10*x/np.maximum(hw,.5)+.12*np.sin(Wm*.8+t*20+1.2*N4),URI)[k];k=k&(np.sin(Wm*.7+t*24)>.75)&(np.abs(ax-hw*.4)<.3);im[k]=(255,250,210)
    # bladder
    r=1-.17*q;cy=31*r+dn;RX=33*r*(1+.05*push)+breathe*(1-q);RY=30*r*(1-.14*push);an=np.arctan2((Wm-cy)/RY,(U-1.5)/RX);lump=1+.018*q*np.sin(an*9+t*7);e=np.hypot((U-1.5)/RX,(Wm-cy)/RY)/lump
    fn=(np.abs(x)<2.6+.55*np.clip(Wm-w0,0,20)**1.12+1.1*op)&(Wm>w0-1.5)&(Wm<cy);o=smo((e<1)|fn,2.2);wl=3.3+3.2*q-.35*push
    inn=smo((e<1-wl/31.)|((np.abs(x)<np.maximum(.0,.55*np.clip(Wm-w0-2.5,0,20)**1.12+2.2*op-.6*q))&(Wm>w0+(1.5 if op>.1 else 4))&(Wm<cy)),1.8)&o
    sh=np.roll(np.roll(o,8,0),5,1)&~o;im[sh]=(im[sh]*.5).astype(np.uint8);ol=cv2.dilate(o.astype(np.uint8),np.ones((3,3)))>0;im[ol&~o&(Wm>w0-1)]=(24,3,14)
    wa=o&~inn;do=edt(o);di=edt(~inn);li=np.clip(-(np.cos(an)*.55)+np.sin(an)*.83,-1,1);fib=np.sin(an*(30+20*q)+3.6*di+1.6*N4);v=.40+.14*fib+.07*N1+.15*li-.05*(di-1.5)+.10*q*math.sin(t*8);W2=WAL if calm<=0 else (WAL*(1-.35*calm)+np.array([120,150,220])*.35*calm).astype(int);im[wa]=q_(v,W2)[wa]
    k=wa&(di<1.0);im[k]=q_(.64+.10*np.sin(an*50)+.10*li,MUC)[k];k=wa&(do<.7)&(li>.0);im[k]=(255,206,190)
    dd=edt(inn);rip=np.sin(U*.42+t*3.2)*.8;lev=cy+RY*.50-2*q+rip*.6;v=.40+.012*(Wm-cy)+.05*N20+.03*N4-.20*np.clip(1-dd/2.2,0,1)+.10*np.exp(-(((U+13)/9)**2+((Wm-cy-6)/10)**2));k=inn;im[k]=q_(v,URI,.9)[k];k=inn&(Wm>lev);im[k]=q_(.24+.10*N20+.05*li,WAL)[k];k=inn&(np.abs(Wm-lev)<.55);im[k]=(255,246,190);k=inn&(dd<1.2/S);im[k]=(84,26,16)
    if push>.05:                              # pressed: the urine leans on the neck
        k=inn&(np.sin((Wm-cy-.014*U*U)*.55+t*16)>1-.30*push)&(np.abs(U)<20-.02*(Wm-cy-6)**2+3*N4)&(Wm<lev);im[k]=np.minimum(255,im[k].astype(int)+[40,40,20]).astype(np.uint8)
    # near half of the hammock: two ends that hug the pipe
    ph=ed-1.0*ti*1.0;bul=1+.16*ti*np.exp(-((ax-ed)/6)**2);tt=th*bul;near=(ax>ph)&(U>-36)
    rd=np.clip(1-(ax-ph)/3.2,0,1);tt=tt*np.sqrt(np.clip(1-rd**2*.75,0,1));k=near&(np.abs(d)<tt+1.3/S);im[k]=(22,2,10);k=near&(np.abs(d)<tt);v=.50+.19*d/th+.15*sway+.05*N1-.18*np.clip((np.abs(d)/tt-.75)/.25,0,1)+.10*glow+.03*np.sin(U*1.7+N4)+.06*ti*math.sin(t*22);im[k]=q_(v,HAM)[k];k=near&(np.abs(d-tt*.62)<.35)&(np.sin(U*.8+N20*3)>-.2);im[k]=(255,226,204)
    k=near&(np.abs(d)<tt)&(ax<ph+1.1);im[k]=q_(.80+.1*N1,HAM)[k]
    bone(im)
    if drop is not None and drop>0:
        ex,ey=px(float(cx(np.float64(PEND))),PEND+2);z=drop
        if z<1:drip(im,ex,ey+3*z*S*.6,1.0+4.6*z,0)
        else:y=ey+8+150*(z-1)**1.8;drip(im,ex,y,5.6,1)
    if wave is not None:waves(im,wave)
    if beads is not None:bead(im,t,beads,RX,RY,cy)
    if dim>0:im[:]=(im*(1-dim)).astype(np.uint8)
    return im
def drip(im,x,y,r,f):
    y0,y1,x0,x1=int(y-3*r)-2,int(y+r)+4,int(x-r)-3,int(x+r)+4
    if y1>=H or y0<0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=(yy-y)/r;w=np.where(d<0,np.clip(1+d/2.3,0,1)**1.4,np.sqrt(np.clip(1-d*d,0,1)));a=np.abs(xx-x)/r;s=im[y0:y1,x0:x1];k=(a<w+1.6/r*(w>0))&(d<1+1.6/r);s[k]=(60,24,4);k=(a<w)&(d<1);v=.62-.22*((xx-x)/r-d*.4);s[k]=URI[np.clip((v*9).astype(int),0,8)][k];k=np.hypot(xx-x+r*.35,yy-y+r*.1)<max(.9,r*.24);s[k]=(255,255,240)
def waves(im,q):
    """a laugh: pressure fronts that come down from above"""
    for i in range(4):
        z=q-i*.14
        if 0<z<1:
            R=150+z*250;d=np.hypot(U*S*.8,Y_+140);a=.80*math.sin(math.pi*min(1,z*1.05));k=(np.abs(d-R)<5.5-i)&(T8+.5<a)&(np.abs(U)<34);im[k]=np.clip(im[k]*.35+np.array([255,214,110])*.65,0,255).astype(np.uint8);k=(np.abs(d-R-6)<1.5)&(T8+.5<a*.8)&(np.abs(U)<34);im[k]=(255,250,214)
_B=np.random.default_rng(6).uniform(0,1,(26,4))
def bead(im,t,z,RX,RY,cy):
    """tablet beads: z 0..1 they fly in, sit on the wall"""
    for i,(a,b,c_,d) in enumerate(_B):
        k=ss(z,b*.45,b*.45+.5)
        if k<=0:continue
        an=-.5+a*4.1;tx,ty=1.5+(RX-1.4)*math.cos(an),cy+(RY-1.4)*math.sin(an);sx,sy=tx*2.3+10*(c_-.5),ty+26*(d-.3)+18;x,y=px(lp(sx,tx,k),lp(sy,ty,k));kit_b(im,x+math.sin(t*4+i)*.8,y+math.cos(t*3+i)*.8,4.4)
import kit
def kit_b(im,x,y,r):kit._b(im,x,y,r,BLU_,(6,10,40))
if __name__=='__main__':
    import time;draw(0.);t0=time.time();A=[dict(),dict(push=1,ti=1,wave=.7),dict(push=1,g=1,op=1,urine=.8,wave=.6,drop=.8),dict(q=1,op=.8,urine=1),dict(beads=1,calm=1),dict(fat=1.5,ti=1)];R=[draw(1.3,**a) for a in A];print((time.time()-t0)/6);cv2.imwrite(HERE+'t/sec.png',np.concatenate(R,1)[...,::-1])
