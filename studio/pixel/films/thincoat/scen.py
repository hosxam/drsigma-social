"""drawing for thincoat: courtyard, stomach, the coat on the stomach wall, the little machine, knee, bag"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/thincoat']
from kit import *
import kit
from functools import lru_cache
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
from facepe import paint as fpaint
HERE='/home/claude/px/vid/thincoat/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
_s=open(HERE+'face0.py').read();_g={'np':np,'B8':B8};exec(_s[_s.index('def seg('):_s.index("def glasses(")],_g);age_=_g['age']
YD={k:pk('y_'+k) for k in('bg_w','bg_m','pill0_m','belly_m','calm_w','both_w')};FC,PR,KN,STO,WL,HP_,MEAT,PIN=pk('face'),pk('prop'),pk('knee'),pk('sto'),pk('wall'),pk('hp'),pk('meat'),pickle.load(open(HERE+'k/a/pin.pkl','rb'))
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;u8=lambda a:np.clip(a,0,255).astype(np.uint8);RR=np.random.default_rng(7).random((400,6));INK=(22,16,34)
ACD=hx('10240a 2c5410 57921a 8cc92c c8f05c f2ffc0');GOL=hx('4a2404 8c4c0a c8801c f4b83c ffe07c fffbd8');GRW=hx('5a6c94 90a8c8 c8daec f0f8ff ffffff')
CKN,CST=(232,92,72),(26,150,150)          # the two address colours
def dil(m,n=3):return cv2.dilate(m.astype(np.uint8),np.ones((n,n)))>0
def paste(im,a,m,x,y,al=1.,tint=None,ol=None):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2]
    if ol is not None:e=np.pad(m,1);e=dil(e);paste(im,np.broadcast_to(np.array(ol,np.uint8),e.shape+(3,)),e,x-1,y-1,al)
    x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*np.array(tint))
    im[y0:y1,x0:x1][q]=b[q]
@lru_cache(4000)
def _rs(n,i,s,ang):
    d=PR[n];d=d[i] if isinstance(d,list) else d;return rotz(d['im'],d['m'],ang,s)
def rotz(a,m,ang,s=1.):
    if abs(ang)<.5:sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));return cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
    h,w=m.shape;n=int(math.hypot(h,w)*s)+4;A=cv2.getRotationMatrix2D((w/2,h/2),ang,s);A[0,2]+=n/2-w/2;A[1,2]+=n/2-h/2;return cv2.warpAffine(a,A,(n,n),flags=0),cv2.warpAffine(m.astype(np.uint8),A,(n,n),flags=0)>0
def prop(im,n,x,y,s=1.,ang=0.,i=0,al=1.,tint=None,ol=INK,sh=0.):
    a,m=_rs(n,i,round(s,2),round(ang/3)*3)
    if sh>0:shadow(im,m,x-m.shape[1]/2+7,y-m.shape[0]/2+10,sh)
    paste(im,a,m,x-m.shape[1]/2,y-m.shape[0]/2,al,tint,ol)
def shadow(im,m,x,y,k=.6,f=.5):
    z=np.zeros(im.shape[:2]+(3,),np.uint8);paste(z,np.ones(m.shape+(3,),np.uint8),m,x,y);q=(z[...,0]>0)&(DZ[:im.shape[0],:im.shape[1]]<k);im[q]=u8(im[q]*f)
def glow(im,x,y,r,k,col=(255,206,96)):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    d=np.hypot(X_[:y1-y0,:x1-x0]+x0-x,Y_[:y1-y0,:x1-x0]+y0-y)/r;z=im[y0:y1,x0:x1].astype(float);q=np.floor((k*np.clip(1-d,0,1)**1.6)*10+DZ[:y1-y0,:x1-x0])/10;im[y0:y1,x0:x1]=u8(z+q[...,None]*np.array(col)*.8)
def bl(im,x,y,r,p,l=INK):
    if -r<x<im.shape[1]+r and -r<y<im.shape[0]+r:M.blob(im,x,y,r,r,p,l) if im.shape[:2]==(H,W) else cv2.circle(im,(int(x),int(y)),int(r),tuple(int(q) for q in p[3]),-1)
# ------------------------------------------------ a messenger: a small ring with two tails that run like legs, carrying a slip
def _cour(ph):
    n=34;a=np.zeros((n,n,3),np.uint8);k=np.zeros((n,n),np.uint8);cx,cy=16,12
    def leg(s,col,th):
        q=ph*2*math.pi+(0 if s>0 else math.pi);kx=cx+4.5*math.sin(q);ky=cy+12;fx=kx+4*math.sin(q-.9)-1.5;fy=cy+18-2.5*max(0,math.cos(q))
        P=[np.array([(cx+s*1.5,cy+5),(kx,ky),(fx,fy),(fx+3.5,fy)],np.int32)]
        for A,c in((a,col),(k,1)):cv2.polylines(A,P,False,c,th)
    for s in(-1,1):leg(s,INK,5)
    leg(-1,(176,104,26),2);leg(1,(250,196,80),2)
    for A,c in((a,INK),(k,1)):cv2.circle(A,(cx,cy),9,c,-1)
    yy,xx=np.mgrid[0:n,0:n];r=np.hypot(xx-cx,yy-cy);q_=r<=7.6;v=.62-.045*((xx-cx)+(yy-cy))-.03*r*.5;a[q_]=ramp(np.clip(v,0,.99),GOL[1:],.5)[q_];cv2.circle(a,(cx-3,cy-1),1,INK,-1);cv2.circle(a,(cx+3,cy-1),1,INK,-1);a[cy+3,cx-2:cx+3]=(120,56,14)
    P=[np.array([(cx-8,cy-4),(cx-6,cy-10),(cx+5,cy-10),(cx+8,cy-4)],np.int32)]
    for A,c in((a,INK),(k,1)):cv2.polylines(A,P,True,c,3);cv2.fillPoly(A,P,c)
    cv2.fillPoly(a,P,(44,96,190));cv2.line(a,(cx-6,cy-8),(cx+4,cy-8),(120,176,240),1);cv2.line(a,(cx-8,cy-4),(cx+10,cy-4),(20,40,100),2)
    cv2.rectangle(a,(23,12),(32,20),INK,-1);cv2.rectangle(k,(23,12),(32,20),1,-1);cv2.rectangle(a,(24,13),(31,19),(250,246,232),-1);a[15,25:31]=(80,120,190);a[17,25:29]=(80,120,190);return a,k>0
COU=[_cour(i/8) for i in range(8)]
@lru_cache(400)
def _cs(i,s,f):a,m=COU[i];a,m=rotz(a,m,0,s);return (a[:,::-1],m[:,::-1]) if f else (a,m)
def courier(im,x,y,t,s=1.,flip=False,al=1.,i0=0):
    a,m=_cs(int(t*13+i0)%8,round(s,1),flip);paste(im,a,m,x-m.shape[1]/2,y-m.shape[0]/2+1.2*math.sin(t*26+i0),al)
def path(P,u):
    P=np.asarray(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];q=u*d[-1];return np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])
# ------------------------------------------------ courtyard
def _blur(a,s=7,g=1.):z=cv2.GaussianBlur(a.astype(np.float32),(0,0),s)*g;return u8(np.floor(z/14+DZ[...,None])*14)
BLM,BLW=_blur(YD['bg_m']['im']),_blur(YD['bg_w']['im'])
def petals(im,t,n=9):
    for a,b,c,d,e,f in RR[:n]:
        u=(t*(.10+.08*c)+b)%1;x=a*W*1.1+26*math.sin(t*1.3+d*6)-30*u;y=-10+u*(H+20);w=2+2*abs(math.sin(t*3+e*6))
        cv2.ellipse(im,(int(x),int(y)),(4,int(w)),(t*70+f*360)%360,0,360,(92,10,66),-1);cv2.ellipse(im,(int(x),int(y)),(3,max(1,int(w)-1)),(t*70+f*360)%360,0,360,(244,124,194),-1)
@lru_cache(300)
def _fp(k,o,worry,gx,gy,smile):
    d=YD[k];f=d['f'];a,b,c,e=f['o'];sub=d['im'][a:b,c:e].copy();A=f['A'].astype(float);q0=sub.copy();q=fpaint(sub.copy(),A,f['k'],max(o,.06),worry,(gx,gy),1.,0.,smile);li=d['lit'][a:b,c:e];ch=(np.abs(q.astype(int)-q0).sum(-1)>0)
    q[ch&~li]=u8(q[ch&~li]*np.array([.80,.74,.90]));ls=f['k']&(np.abs(A[...,0]+.0075)<.036)&(np.abs(A[...,1]-.6985)<.02)&ch;q[ls]=u8(q[ls]*.6+q0[ls]*.4);q1=q.copy();q=age_(q,A,f['k']);j=q.sum(-1)<q1.sum(-1);q[j]=u8(q1*.5+q*.5)[j];return q
def yard(t,k,o=.8,worry=0.,gaze=(0,0),smile=0.,pet=True):
    d=YD[k];im=d['im'].copy()
    if d['f'] is not None:
        bk=(t*.31+.45)%1<.04;a,b,c,e=d['f']['o'];im[a:b,c:e]=np.where(d['f']['k'][...,None],_fp(k,.06 if bk else round(o,1),round(worry,1),round(gaze[0],1),round(gaze[1],1),round(smile,1)),im[a:b,c:e])
    if pet:petals(im,t)
    return im
@lru_cache(300)
def _fbig(k,o,worry,gx,gy,sw,smile,mo):
    q=FC[k];a=fpaint(q['im'],q['P'],q['face'],o,worry,(gx,gy),1.,sw,smile)
    if mo>0:
        x=q['P'][...,0]+.0075;y=q['P'][...,1]-.6975;m=q['face']&((x/.0165)**2+(y/(.0025+.009*mo))**2<1);a[m]=(58,12,24)
    return age_(a,q['P'],q['face'])
FPT={k:tuple(float(v) for v in apix(dict(view=FC[k]['view']),(-.0075,.698,.07))) for k in FC}
def bigface(t,k='F',o=.7,worry=0.,gaze=(0,0),smile=0.,mo=0.,bg=None,dy=0):
    bk=(t*.29+.35)%1<.035;im=(BLM if bg is None else bg).copy();petals(im,t+3,7);a=_fbig(k,.06 if bk else round(o,1),round(worry,1),round(gaze[0],1),round(gaze[1],1),0.,round(smile,1),round(mo,1));m=FC[k]['m'];d=int(round(dy+1.2*math.sin(t*2.2)));paste(im,a,m,0,d,ol=INK);return im,(FPT[k][0],FPT[k][1]+d)
PT_={k:((np.array(v['jp'][1][3])+np.array(v['jp'][2][3]))/2) for k,v in PIN.items()}
def pinch(im,k,x,y,tab=1.,ti=0,s=1.,sh=0.):
    """fingertips at x,y with the tablet between them"""
    q=PIN[k];a,m=rotz(q['im'],q['m'],0,s);p=PT_[k]*s
    if sh:shadow(im,m,x-p[0]+9,y-p[1]+9,sh)
    if tab>0:prop(im,'tab',x,y,tab,0,ti)
    paste(im,a,m,x-p[0],y-p[1],ol=INK)
# ------------------------------------------------ address tags (drawn on the finished frame)
def tag(v,x,y,s,col,k=1.,ang=0.,dim=0.,src=None):
    """luggage label; x,y = its hole; src = where the string starts"""
    if k<=0:return
    w=int(VT(32).getlength(s))+34;h=36;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),np.uint8);P=np.array([(12,0),(w-1,0),(w-1,h-1),(12,h-1),(0,h-12),(0,11)],np.int32);cv2.fillPoly(m,[P],1);a[:]=(250,244,226);a[h-7:]=col;a[:4]=col;cv2.polylines(a,[P],True,INK,2);cv2.circle(a,(11,h//2),6,col,-1);cv2.circle(a,(11,h//2),3,INK,-1);txt(a,(24,h//2),s,VT(32),INK,'lm')
    if dim>0:a=u8(a*(1-dim)+np.array([96,92,120])*dim*(a.mean(-1,keepdims=True)/255.))
    kk=k*(1+.22*math.sin(math.pi*min(1,k))*(k<1));aa,mm=rotz(a,m>0,ang,max(.08,kk));q=math.radians(ang);ox=(11-w/2)*kk;ox,oy=ox*math.cos(q),-ox*math.sin(q)
    if src:
        for c,th in((INK,4),((236,214,160) if dim<.3 else (130,126,140),2)):cv2.line(v,(int(src[0]),int(src[1])),(int(x),int(y)),c,th)
        cv2.circle(v,(int(src[0]),int(src[1])),5,INK,-1);cv2.circle(v,(int(src[0]),int(src[1])),3,col,-1)
    n=mm.shape;px,py=x-ox-n[1]/2,y-oy-n[0]/2;e=np.zeros(v.shape[:2]+(1,),bool)
    z=np.zeros(v.shape,np.uint8);paste(z,np.ones(n+(3,),np.uint8),mm,px+4,py+4);z=z[...,0]>0;v[z]=v[z]//3;paste(v,aa,mm,px,py)
def pulse(v,x,y,t,col,r0=8,r1=30,n=2,k=1.):
    for i in range(n):
        q=(t*.9+i/n)%1;r=int(lp(r0,r1,q));cv2.circle(v,(int(x),int(y)),r,INK,3 if q<.6 else 1);cv2.circle(v,(int(x),int(y)),r,col,2 if q<.6 else 1)
# ------------------------------------------------ stomach cut open
SG=hx('16300a 2c5410 4c8416 78b424 b0dc48 e4f890');_n1=noise(H,W,9,4)
def stomach(t,meat=None,lv=224):
    """meat 0..1 = how far it is eaten away; None = no meat"""
    im=STO['im'].copy();yl=lv+2.4*np.sin(X/13.+t*2.6)+1.2*np.sin(X/6.-t*3.4);k=STO['lum']&(Y>yl);v=.40+.12*np.sin(X/19.+1.6*np.sin(Y/21.+t*.9)+t*.6)+.10*np.sin(Y/12.-t*.8+np.sin(X/16.))+.05*_n1-.05*np.clip((Y-yl)/60,0,1);im[k]=u8(im[k]*.22+ramp(np.clip(v,0,.99),SG,.8)[k]*.80);e=k&(Y<yl+2.4);im[e]=(238,255,176)
    r=RR
    for j in range(16):
        u=(t*(.5+.6*r[j,1])+r[j,0])%1;x=118+r[j,2]*120+4*math.sin(t*3+j);y=lp(305,lv+4,u)
        if STO['lum'][int(y),int(cl(x,0,W-1))]:bl(im,x,y,2+2*r[j,3],ACD)
    if meat is not None:
        q=meat;u=cl(q/.16);x=186+4*math.sin(t*3);y=lp(40,lv+18,u*u) if u<1 else lv+18+6*math.sin(t*2.4)+16*cl((q-.16)*1.2);z=MEAT[int(t*9)%12];s=max(.0,.80*(1-cl((q-.30)/.62)**1.2))
        if u>=1:
            f=cl((q-.16)*9)
            for j in range(int(10*(1-f))):a=j/10*math.pi;cv2.circle(im,(int(x+math.cos(a)*(10+50*f)),int(lv-math.sin(a)*46*math.sin(f*math.pi)*(.5+.5*RR[j,3]))),2,(214,246,110),-1)
        if s>.06:
            a,m=rotz(z[...,:3].copy(),z[...,3]>0,0,s);
            if q>.3:
                w=noise(m.shape[0],m.shape[1],3,5);m=m&(w>lp(-3,.9,cl((q-.30)/.6)));a=u8(a*.7+np.array([150,190,60])*.3*cl((q-.3)*3)+0)
            paste(im,a,m,x-m.shape[1]/2,y-m.shape[0]/2,ol=(30,14,10))
        if q>.22:
            for j in range(26):
                p=(t*(1.2+RR[j,1])+RR[j,0])%1;xx=x+(RR[j,2]-.5)*70*(1-.4*p);yy=y+14-52*p
                if yy>lv-2:bl(im,xx,yy,1.6+2.6*RR[j,3]*(1-p*.4),GRW if j%3 else ACD)
    return im
SB=np.where(STO['lum'],0,1);_c0,_=cv2.findContours(STO['lum'].astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);SC=max(_c0,key=len)[:,0]
def rimglow(im,t,k):
    """light runs along the stomach's own wall"""
    d=STO['din'];q=((np.arctan2(Y-190,X-170)/6.283+1-t*.55)%1);m=(~STO['lum'])&(np.abs(STO['S'])<20)&(DZ<k*(.35+.65*(q>.72)));im[m]=u8(im[m]*.55+np.array([255,226,140])*.5)
# ------------------------------------------------ the wall and its coat
SF=WL['SF'][0].astype(float);xs=np.arange(W);MU=WL['mu'];CX=152.
LB_=[]
for i in range(1):
    v=.24+.10*noise(H,W,30,3)+.06*noise(H,W,11,8)+.18*np.exp(-((Y-60)**2/(2*70**2)));LB_=ramp(np.clip(v,0,.99),hx('0c0a1e 18122e 261c46 382a60 4e3e7c'),.9)
_pn=gf(np.random.default_rng(12).standard_normal(W),9,mode='wrap');_pn/=np.abs(_pn).max();_wn=noise(H,W,14,31)
GR_=np.random.default_rng(21).random((90,4))
HZF=np.clip((215-Y)/130.,0,1)
def coat(th,t):
    """thickness along x"""
    f=1-th/104.;return th*(1+.10*np.sin(xs/26.+t*.7)+.05*np.sin(xs/11.-t*1.1))+20*f*_pn*(th>4)-th*.9*f*np.exp(-((xs-CX)/34.)**2)
def wall(t,th=104,q=0.,rate=1.,mach=None,on=1.,cou=1.,acid=1.,germ=0.,seed=0,lift=0,plug=0.):
    """th coat thickness, q ulcer 0..1, mach = show the two machines, on = running, acid = how strong"""
    i=int(round(q*19));z,op,lj=(WL['im'],WL['lum'],WL['lum']) if q<=0 else WL['st'][i];T=coat(th,t)
    if q>0:sh_=np.clip((np.abs(xs-CX)-(6+44*q**.7))/26.,0,1);T=T*lp(1,sh_*sh_*(3-2*sh_),min(1,q*5))
    top=SF-T
    im=LB_.copy();hz=(DZ<(.16*acid+.05*np.sin(X/21.+t+np.sin(Y/17.-t*.7)))*HZF);im[hz]=(66,110,40)
    sh=int(t*5)%W;mu=np.roll(MU,sh,1);dep=Y-top[None];thk=T[None]>1.5;k=op&(dep>0)&thk
    if q>.12:k&=lj&~((np.abs(X-CX)<8+42*q**.7)&(Y>SF[None]-4))
    im[k]=mu[k];e=k&(dep<2.6);im[e]=(255,255,255);e=k&(dep>=2.6)&(dep<8)&(DZ<.6);im[e]=(226,244,254);e=op&~k&(dil(k));im[e]=(30,50,110)
    im[~op]=z[~op]
    for a,b,c,d in GR_[:int(66*min(1,th/104.))]:
        x=(a*W+t*5)%W;ix=int(x)%W;y=lp(top[ix]+8,SF[ix]-6,b)+2.5*math.sin(t*1.3+c*6)
        if T[ix]>16:bl(im,x,y,2.6+1.5*d,GRW,(60,84,140))
    ev=[]
    n=int(round(13*rate))
    for j in range(n):
        a,b,c,d,e_,f=RR[j+20];P=1.25+.55*b;ph=t/P+a;cyc=int(ph);u=ph-cyc;x0=18+((c+cyc*.381)%1)*(W-36)
        if q>0 or th<40:x0=lp(x0,CX+(x0-CX)*.24,.8*(j%2))
        ix=int(cl(x0,0,W-1));bare=T[ix]<=5;yy=top[ix] if not bare else (np.nonzero(~op[:,ix])[0][0] if (~op[:,ix]).any() else SF[ix]);R=4.6+2.2*d;yy-=R*.8
        if u<.55:g=u/.55;y=lp(-12,yy,g*g);bl(im,x0,y,R,ACD,(8,24,6));im[int(cl(y-R-6,0,H-1)):int(cl(y-R,0,H-1)),ix]=(120,190,60)
        else:
            g=(u-.55)/.45;s=1 if d>.5 else -1
            if not bare:
                bl(im,x0+s*26*g,yy-44*math.sin(math.pi*min(1,g*.62)),R*(1-.65*g),ACD,(8,24,6));r=int(4+20*g)
                if g<.6:cv2.ellipse(im,(ix,int(yy+R)),(r,max(2,r//3)),0,0,360,(255,255,255),1)
                for w in range(3):bl(im,x0+(w-1)*7*g*2,yy-16*g-3*w,2.2*(1-g)+.8,GRW,(60,84,140))
            else:
                if g<.7:
                    glow(im,x0,yy+R,22*(1-g)+8,.8*(1-g),(255,90,60));bl(im,x0,yy+R*.3,R*(1-g),ACD,(8,24,6))
                    for w in range(4):cv2.circle(im,(int(x0+(w-1.5)*12*g),int(yy-20*math.sin(math.pi*g)-w*2)),1,(200,240,90),-1)
    if mach is not None and mach>0:
        for w,(mx,my) in enumerate(MPOS):
            dd=np.hypot((X-mx)/50.,(Y-my)/38.);r=dd<mach;o=(dd<mach*1.07)&~r;im[o]=(46,8,34);im[r]=ramp(np.clip(.30+.40*np.clip(-(X-mx+Y-my)/90.,-1,1)*-1+.05*_n1,0,.99),hx('200a34 38145a 54247e 7a3ca4'),.8)[r]
            if mach>.9:machine(im,mx,my,t+w*.2,.52,on,plug)
        if cou>0:
            for j in range(10):
                w=j%2;mx,my=MPOS[w];p=(t*.42+j/10*1.0+.05*w)%1;x1=mx+(RR[j,4]-.5)*110;P=[(mx-10,my+2),(mx+(RR[j,2]-.5)*70,my-34),(x1,SF[int(cl(x1,0,W-1))]-10),(x1+18*(RR[j,1]-.5),SF[int(cl(x1,0,W-1))]-24-60*RR[j,3])];x,y=path(P,p)
                if p<.92 and j<10*cou:courier(im,x,y,t,.8,RR[j,1]<.5,1 if p<.8 else .5,j)
                elif j<10*cou:glow(im,x,y,16,.6,(255,230,140))
    if germ>0:
        for j,(gx,gy,sc) in enumerate(((104,0,'m'),(206,1,'m'),(150,2,'m'),(58,3,'s'),(250,4,'s'))):
            if j>=germ*5:break
            x=gx+7*math.sin(t*1.4+j*2);y=SF[gx]-30-13*(j%3)+5*math.sin(t*2.1+j);S=HP_[sc][int(j*3+2+round(math.sin(t+j)))%16][int(t*12+j)%8];paste(im,S[...,:3],S[...,3]>0,x-S.shape[1]/2,y-S.shape[0]/2)
    return im
MPOS=((82,350),(222,354))
# ------------------------------------------------ the machine that makes the messengers
def machine(im,x,y,t,s=1.,on=1.,plug=0.,puff=None):
    """plug 0..1: the tablet flies into the port and jams it"""
    i=int(t*16)%6 if on>.5 else 2;j=(0,1.5*math.sin(t*40)*(on>.5)*s)[1]
    d=PR['mac'][i];h,w=d['m'].shape;prop(im,'mac',x,y+j*.4,s,0,i,sh=.6 if s>.8 else 0);px,py=[(a-b/2)*s for a,b in zip(PR['mpt']['port'],(w,h))];lx,ly=[(a-b/2)*s for a,b in zip(PR['mpt']['lamp'],(w,h))];px+=x;py+=y;lx+=x;ly+=y
    if on>.5:glow(im,px,py,30*s,.55+.12*math.sin(t*7),(255,190,80));bl(im,lx,ly,5.5*s,hx('0a3a1a 1c8a3c 48d870 b0ffb8 ffffff'));glow(im,lx,ly,22*s,.45,(90,255,130))
    else:bl(im,lx,ly,5.5*s,hx('28080c 5a1218 8c2428 b84a48 e09088'))
    if plug>0:
        q=min(1,plug);prop(im,'tab',px,py,PR['mpt']['r']*s*.0171*lp(2.4,1.12,q),0,0)
    return px,py
def _mbg(kind):
    if kind=='st':a,_,_=cells(H,W,30,9,hx('2a0c34 46184c 6a2c62 8e4678 b46c92 d69cb0'),(34,8,36),seed=3,jit=.46,nuc=(6,4.6,hx('2a0c3c 502462 84509a'),.6),tone=.07*noise(H,W,12,6))
    else:a,_,_=cells(H,W,34,9,hx('4a1a0c 74301a a2502c cc7a48 eaa874 fad4a8'),(60,18,10),seed=8,jit=.5,nuc=(6,4.6,hx('5a1c14 90382a c8705a'),.6),tone=.07*noise(H,W,12,9))
    v=np.clip(1.05-np.hypot((X-150)/210,(Y-250)/300)**2*.8,.25,1);return u8(np.floor(a*v[...,None]*.80/6+DZ[...,None])*6)
MBG={k:_mbg(k) for k in('st','kn')}
def mroom(t,kind='st',s=1.25,x=150,y=262,on=1.,plug=0.,cou=1.,rate=1.,stopt=999.):
    im=MBG[kind].copy();
    for j in range(16):
        a,b,c,d,e,f=RR[j+60];cv2.circle(im,(int((a*W+t*7*(c-.3))%W),int((b*H-t*9*d)%H)),1+int(c>.6),(255,214,190),-1)
    px,py=machine(im,x,y,t,s,on,0.)
    for j in range(9):
        p=(t*.55*rate+j/9)%1;a=RR[j,2];P=[(px,py),(px-30+60*a,py+46),(x+(a-.5)*330,y+130*(1 if j%3 else -1)+(-60 if j%3==0 else 0)),(x+(a-.5)*560,y+(230 if j%3 else -270))];born=t-p/(.55*rate)
        if cou>0 and born<stopt:X1,Y1=path(P,p);courier(im,X1,Y1,t,lp(.7,1.9,min(1,p*1.8))*s/1.25,a<.5,1.,j)
    if plug>0:prop(im,'tab',px,py if plug>=1 else lp(-60,py,plug*plug),PR['mpt']['r']*s*.0171*(1.12+1.0*(1-min(1,plug))),0,0,sh=.4 if plug<1 else 0)
    return im,(px,py)
# ------------------------------------------------ the knee, real bones, from the side
KBG=bgd('180a1e 2a1030 421a44 602a58 803e68',9,(150,200,120));KBG[::24]=u8(KBG[::24]*1.10+3);KBG[:,::24]=u8(KBG[:,::24]*1.10+3)
SWH=hx('5a0a1c 921c2c c83c3c ec6a50 fc9c78 ffd0ac')
@lru_cache(80)
def _knee(i,sw):
    f=KN[i];im=KBG.copy();m=f['s']['m'];s=sw/10.;j=f['p'];el=np.hypot((X-j[0]-14)/1.15,(Y-j[1]-6))-(46+22*s);sd=np.where(m,-edt(m),edt(~m));k=14.;h=np.clip(.5+.5*(sd-el)/k,0,1);u=sd*(1-h)+el*h-k*h*(1-h) if s>0 else sd;m2=(u<0)&((X>j[0]-70)|m)|m
    g=f['s']['im']@np.array([.3,.55,.15])/255.;base=np.where(m,g*.62+.06,.40+.012*np.clip(-u,0,16)-.15);im[m2]=u8(im[m2]*.30+ramp(np.clip(base,0,.99),hx('3a1838 5c2a50 844468 ac6880 d090a0 f0c0c4'),.8)[m2]*.72);r=dil(m2)&~(cv2.erode(m2.astype(np.uint8),np.ones((3,3)))>0);im[r]=(255,196,190)
    if s>0:   # the swollen lining in front of the joint
        d=np.hypot((X-j[0]-10)/1.35,(Y-j[1]-14));d2=np.hypot(X-f['j'][0]-16,Y-f['j'][1]+2);w=np.minimum(d/(38+20*s),d2/(30+18*s));q=m2&(w<1);v=.30+.50*(1-w)+.05*_n1;z=ramp(np.clip(v,0,.99),SWH,.8);q&=DZ<(.35+.65*s);im[q]=z[q]
    b=f['b'];im[dil(b['m'])]=(20,8,26);im[b['m']]=b['im'][b['m']];return im
def knee(t,i=0,sw=0.,cou=0.,on=1.,mach=1.,plug=0.):
    im=_knee(int(i),int(round(cl(sw)*10))).copy();x,y=KN[int(i)]['p'];jx,jy=KN[int(i)]['j']
    if sw>.15:
        for w in range(2):
            q=(t*.7+w/2)%1;cv2.circle(im,(int(x+16),int(y+14)),int(26+70*q),(255,int(170-90*q),90),2 if q<.5 else 1) if q<.85 else None
    if mach>0:
        mx,my=222,372;dd=np.hypot((X-mx)/54.,(Y-my)/46.);r=dd<mach;o=(dd<mach*1.06)&~r;im[o]=(255,196,190);im[r]=MBG['kn'][r]
        if mach>.9:
            for c,th in((INK,5),((255,196,190),2)):cv2.line(im,(int(mx-22),int(my-44)),(int(jx+34),int(jy+22)),c,th)
            machine(im,mx,my,t,.56,on,plug)
        if cou>0:
            for j in range(9):
                p=(t*.5+j/9)%1;a=RR[j,2];P=[(mx-8,my+4),(mx-34-10*a,my-60),(jx+44+18*a,jy+20),(x+(a-.4)*70,y-10+38*RR[j,3])];X1,Y1=path(P,p)
                if j<9*cou:courier(im,X1,Y1,t,.8,True,1 if p<.85 else .5,j)
    return im
# ------------------------------------------------ handbag, boxes, breath bag
def _box(n,s):
    d=PR[n];a=d['im'].copy();cx,cy=d['c'];txt(a,(int(cx),int(cy)-10),s,VT(32),INK,'mm');txt(a,(int(cx),int(cy)+9),'TABLETS',SK,(96,92,120),'mm');d['im']=a
for n,s in(('ibu','IBUPROFEN'),('nap','NAPROXEN'),('asp','ASPIRIN')):_box(n,s)
def bench(dark=1.):
    im=BLW.copy();k=Y>386;v=.55+.16*np.sin(X/40.+Y/5.)+.05*noise(H,W,3,6)-.18*(np.mod(Y-386,34)<3)+.12*(np.mod(Y-386,34)<6);im[k]=ramp(np.clip(v,0,.99),hx('053432 0a4a47 11625d 1c7c75 2f988e 4db2a5 78cabb'),.8)[k];im[(Y>384)&(Y<387)]=INK;return u8(im*dark)
BNC=bench()
def handbag(t,ks,y=346,jig=0.):
    """ks = how far each box is out (0..1)"""
    im=BNC.copy();petals(im,t+5,6);j=1.6*math.sin(t*30)*jig;sh=((X-152)/140.)**2+((Y-458)/16.)**2<1;im[sh]=u8(im[sh]*.5)
    prop(im,'bagB',150,y+j,1.06)
    for (n,ox,yy,an),k in zip((('ibu',-8,82,-3),('nap',8,148,3),('asp',-4,215,0)),ks):
        if k>0:prop(im,n,150+ox,lp(y+30,yy,k)-10*math.sin(math.pi*min(1,k))+1.0*math.sin(t*2+ox),1.,an,ol=INK)
    prop(im,'bagF',150,y+j,1.06);return im
def boxes(t,which,al=1.,bg=None):
    im=(BNC if bg is None else bg).copy();petals(im,t+5,6)
    for n,x,y,s,an in which:prop(im,n,x,y+1.2*math.sin(t*2.1+x),s,an,sh=.6)
    return im
def breath(t,f):
    im=u8(BLM*np.array([.62,.72,.86]));petals(im,t+9,6);d=PR['bb'];h,w=d['m'].shape;sx=lp(.52,1.16,f)*(1+.012*math.sin(t*20)*(f<1));a=cv2.resize(d['im'],(int(w*sx),int(h*1.16)),interpolation=0);m=cv2.resize(d['m'].astype(np.uint8),(int(w*sx),int(h*1.16)),interpolation=0)>0
    nk=int(h*1.16*.302);A2=cv2.resize(d['im'],(int(w*1.16),int(h*1.16)),interpolation=0);M2=cv2.resize(d['m'].astype(np.uint8),(int(w*1.16),int(h*1.16)),interpolation=0)>0;x,y=150,262;shadow(im,m,x-m.shape[1]/2+9,y-m.shape[0]/2+12,.6);b=m.copy();b[:nk]=False;paste(im,a,b,x-m.shape[1]/2,y-m.shape[0]/2,ol=INK);c=M2.copy();c[nk+3:]=False;paste(im,A2,c,x-M2.shape[1]/2,y-M2.shape[0]/2,ol=INK)
    if f>.02:
        for j in range(14):
            p=(t*1.6+j/14)%1;xx=x+(RR[j,2]-.5)*(60 if p<.35 else 14);yy=lp(20,y-60,p)
            if p<.36:bl(im,x+(RR[j,2]-.5)*70*(1-p/.36),yy,3.4,GRW,(80,110,160))
    k=(np.abs(X-x)<54*sx/1.16)&(np.abs(Y-y-52)<20);im[dil(k)]=INK;im[k]=(248,244,230);return im
def gauge(v,t,t0,name,val,col,y,note=None):
    u=ss(t,t0,t0+.2);x=int(lp(-250,14,u));w,h=242,30
    if x<-240:return
    x0=max(0,x);v[y+3:y+h+3,x0+3:x+w+3]=(6,6,12);v[y:y+h,x0:x+w]=(16,16,36);v[y:y+2,x0:x+w]=col
    if x>=0:
        txt(v,(x+7,y+h//2+1),name,VT(32),(236,240,250),'lm')
        for i in range(12):
            a=x+76+i*13;f=cl(val*12-i);v[y+8:y+h-6,a:a+11]=(40,42,66)
            if f>.05:hh=int(round((h-14)*f));v[y+h-6-hh:y+h-6,a:a+11]=col;v[y+h-6-hh:y+h-6-hh+2,a:a+11]=u8(np.array(col)*.5+128)
