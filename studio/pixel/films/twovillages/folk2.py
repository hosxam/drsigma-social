"""tiny people of the plaza: drawn from shapes at any height, cached. Counts live here and are asserted."""
from kit import *
import functools
SKN=[hx(s) for s in('3a1a14 6a3426 9c5a3c c88458 e8b080 ffdcb4','2a120e 4e281c 7a4630 a4684a c89068 ecc09a','20100c 3c2018 5e3626 845038 aa7050 d09c78')]
CLO=[hx(s) for s in('0c1230 182250 283a78 4058a4 6a86cc a4bcf0','0a2024 123a40 1e5a60 348086 5cacae 9cdcd8','24262e 40444e 646a76 8e96a2 bcc4ce eceff4','141420 22222f 343444 4c4c60 70708a a0a0bc','1c1238 302058 4a3480 6a50a8 9478d0 c8b0f4','10241a 1c4030 2c6048 468666 72b08c b0e0c0','3c3e48 7a7e8a a8aeb8 d0d6dc eef2f4 ffffff','28202a 443848 665668 8c7a8e b4a4b6 dcd0de')]
HAIR=hx('08060a 140e12 241a1c 382a2a 54423e 786460')
REDP=hx('2c0210 6a0818 a81424 dc2c34 ff6250 ffc4a0');AMBP=hx('2c1604 6c3c08 a86810 e09a1c ffcc4c fff4b4');DIMP=hx('0a101e 101a2c 18263c 22344e 2e4462 3c5678');GRNP=hx('04201c 0a443a 12705c 24a07c 62d4a0 c8ffd8')
# (kind,cloth,legs,skin)  kinds: 0 shirt+trousers 1 kandura+ghutra 2 abaya+hijab 3 tunic+trousers+hijab
PALE=hx('1c2438 4a5a76 8296b0 b4c4d4 dce6ee ffffff')
LOOK=[(0,0,3,0),(1,6,6,1),(2,3,3,0),(3,4,2,1),(0,2,0,1),(0,5,3,2),(2,0,0,1),(3,1,3,0),(1,6,6,0),(0,1,2,0),(2,7,7,1),(3,2,4,2),(0,6,3,1),(2,4,4,2)]
NL=len(LOOK);HER=NL
LOOK.append((3,4,6,0))
def _cap(X,Y,a,b,r):
    ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay;u=np.clip(((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy+1e-9),0,1);return np.hypot(X-ax-u*dx,Y-ay-u*dy)/r,u
@functools.lru_cache(20000)
def person(look,h,ph=0,tint='',arm=0):
    """RGBA sprite. ph 0,1 idle; 2..5 walk. arm 1: shrug. feet at the bottom row centre"""
    kind,cl_,lg,sk=LOOK[look];P=1.0/h;w=int(round(h*.62))|1;w+=4;hh=h+4+(h//8 if arm==2 else 0);yy,xx=np.mgrid[0:hh,0:w];X=(xx-w//2)*P;Y=(yy-hh+2.5)*P
    im=np.zeros((hh,w,4),np.uint8);lum=np.zeros((hh,w));b=(np.tile(B8,(hh//8+1,w//8+1))[:hh,:w]*(.9 if h>26 else 0))
    def pt(m,v,p):
        if not m.any():return
        e=cv2.dilate(m.astype(np.uint8),np.ones((3,3) if h>20 else (1,3),np.uint8))>0
        if h>14:o=e&~m;im[o,:3]=(12,8,20);im[o,3]=255;lum[o]=0
        q=np.clip(np.floor(np.clip(v,0,.99)*6+b),0,5).astype(int);im[m,:3]=p[q[m]];im[m,3]=255;lum[m]=np.clip(v,0,.99)[m]
    bob=(.012 if ph==1 else 0) if ph<2 else (.02 if ph in(3,5) else 0);Yb=Y+bob
    sw={2:1,3:0,4:-1,5:0}.get(ph,0)*.075;robe=kind in(1,2);C_=CLO[cl_];L_=CLO[lg];S_=SKN[sk]
    L=lambda x,y,k=.5:k-.30*x-.22*y
    if robe:
        for s in(-1,1):d,_=_cap(X,Y,(s*.07,-.06),(s*.07+s*sw*.3,-.02-abs(sw)*(s*sw>0)*.5),.05);pt(d<1,.25+0*X,HAIR)
        hw=np.interp(Yb,[-.76,-.68,-.4,-.05],[.09,.15,.155,.20]);m=(np.abs(X)<hw)&(Yb>-.76)&(Y<-.045);v=.62-1.7*X-.14*(Yb+.4)+(.10*np.sin(X*52+Yb*6) if h>24 else 0)*(Yb>-.45);pt(m,v,C_)
        if kind==2 and h>24:k=m&(np.abs(X-.01)<P*.6)&(Yb>-.6);im[k,:3]=C_[1];lum[k]=.2
    else:
        for s in(-1,1):
            f=(s*.075+s*0+sw*s*.0,-.03-max(0,s*sw)*.9);d,u=_cap(X,Y,(s*.065,-.40),f,.060);pt(d<1,.56-2.4*(X-s*.07)-.18*u-(.12 if s>0 else 0),L_);d,_=_cap(X,Y,(f[0]-.015,f[1]+.01),(f[0]+.015,f[1]+.01),.045);pt(d<1,.30+0*X,HAIR)
        lo=-.28 if kind==3 else -.38;hw=np.interp(Yb,[-.76,-.68,-.45,-.28],[.09,.15,.135,.17]);m=(np.abs(X)<hw)&(Yb>-.76)&(Yb<lo);v=.64-1.8*X-.25*(Yb+.55)+(.07*np.sin(X*44+Yb*9) if h>24 else 0);pt(m,v,C_)
    for s in(-1,1):         # arms
        if arm==1:a,e,hd=(s*.14,-.68),(s*.22,-.53),(s*.27,-.64)
        elif arm==2 and s>0:a,e,hd=(.14,-.69),(.225,-.80),(.20,-.97)
        else:a,e,hd=(s*.145,-.68),(s*.185,-.54),(s*.18+s*0,-.40-.04*(s*sw>0)*(sw!=0))
        a,e,hd=[(p[0],p[1]-bob) for p in(a,e,hd)];v=.60-2.*(X-e[0])-(.16 if s>0 else 0)
        for p,q in((a,e),(e,hd)):d,_=_cap(X,Y,p,q,.044);pt(d<1,v,C_)
        d,_=_cap(X,Y,hd,(hd[0],hd[1]+.015),.036);pt(d<1,.62+0*X,S_)
    hy=-.865-bob;hx_=.0+(.02 if ph==1 else 0);U=(X-hx_)/.112;V=(Y-hy)/.125;r=np.hypot(U,V)
    if kind==0:
        d,_=_cap(X,Y,(0,-.74-bob),(0,-.70-bob),.05);pt(d<1,.40+0*X,S_);pt(r<1,.66-.24*U-.10*V,S_);k=(r<1.10)&((V<-.38+.25*U*U*0)|((np.abs(U)>.78)&(V<.05)));pt(k,.42-.25*U-.35*V-.35,HAIR)
    elif kind==1:
        k=(np.hypot(U/1.18,V/1.12)<1)|((np.abs(X-hx_)<np.interp(Yb,[-.87,-.66],[.13,.165]))&(Yb>-.87)&(Yb<-.655));pt(k,.76-.22*U-.15*V+(.08*np.sin(X*70) if h>24 else 0),CLO[6]);k=(np.hypot(U/.66,(V-.14)/.74)<1);pt(k,.62-.24*U,S_);k=(np.abs(V+.62)<max(.10,P*4.4))&(np.abs(U)<1.0);im[k,:3]=(14,12,18);lum[k]=.05
    else:
        Hj=CLO[(cl_+4)%8] if kind==3 and look!=HER else C_;k=(np.hypot(U/1.20,V/1.14)<1)|((np.abs(X-hx_)<np.interp(Yb,[-.86,-.67],[.13,.15]))&(Yb>-.86)&(Yb<-.665));pt(k,.66-.26*U-.18*V+(.08*np.sin(r*13) if h>30 else 0),Hj);k=(np.hypot(U/.68,(V-.06)/.76)<1);pt(k,.64-.24*U-.05*V,S_)
    if h>=30:                # faces
        for s in(-1,1):
            k=(np.abs(X-hx_-s*.042)<max(P*.6,.012))&(np.abs(Y-hy-.012)<max(P*.9,.017));im[k,:3]=(16,8,14);lum[k]=.05
            if h>=54:k=(np.abs(X-hx_-s*.042)<.028)&(np.abs(Y-hy+.030-(.012 if arm else 0))<P*.6);im[k,:3]=(40,22,22);lum[k]=.1
        k=(np.abs(X-hx_)<.026)&(np.abs(Y-hy-.066)<P*.6);im[k,:3]=(110,44,40);lum[k]=.2
    if tint:
        p={'r':REDP,'a':AMBP,'d':DIMP,'g':GRNP,'p':PALE}[tint];a=im[...,3]>0;q=np.clip(np.floor(np.clip(lum*1.02+{'d':0,'p':.0}.get(tint,.06),0,.99)*6+b),0,5).astype(int);c=p[q].astype(float);mix={'d':0.,'p':.30}.get(tint,.12);im[a,:3]=(c*(1-mix)+im[...,:3]*mix)[a]
    return im
def paste(v,s,x,y):
    """feet of sprite s at x,y"""
    h,w=s.shape[:2];x0=x-w//2;y0=y-h+2;a,b,c,d=max(0,y0),min(v.shape[0],y0+h),max(0,x0),min(v.shape[1],x0+w)
    if a>=b or c>=d:return
    q=s[a-y0:b-y0,c-x0:d-x0];m=q[...,3]>0;v[a:b,c:d][m]=q[...,:3][m]
@functools.lru_cache(600)
def flag(n,k):
    """positive tag: small card with a plus. k: w white, r red, a amber"""
    n|=1;im=np.zeros((n+2,n+2,4),np.uint8);im[...,3]=255;im[...,:3]=(12,8,20);bg,fg={'w':((250,246,232),(200,24,44)),'r':((235,40,52),(255,255,255)),'a':((255,196,54),(60,26,4))}[k];im[1:-1,1:-1,:3]=bg
    if n>8:im[1,1:-1,:3]=np.clip(np.array(bg)+40,0,255);im[-2,1:-1,:3]=(np.array(bg)*.7)
    c=n//2+1;t=n//9;l=max(t+1,int(n*.34));im[c-t:c+t+1,c-l:c+l+1,:3]=fg;im[c-l:c+l+1,c-t:c+t+1,:3]=fg;return im
def flagat(v,x,y,h,k,pop=1.):
    s=flag(max(3,int(h*.40*pop)),k);paste(v,s,x,y-int(h*1.02)-1)
_SY,_SX=np.mgrid[0:VH,0:VW].astype(float);_BT=np.tile(B8,(VH//8+1,VW//8+1))[:VH,:VW];BTs=_BT+.5
@functools.lru_cache(400)
def shmask(h):
    a,b=max(2,int(h*.30)),max(1,int(h*.10));Y,X=np.mgrid[-b:b+1,-a:a+1];return (X/(a+.3))**2+(Y/(b+.3))**2<1
def shadow(v,x,y,h):
    m=shmask(h);b,a=m.shape;x0,y0=x-b*0-a//2+int(h*.13),y-b//2+int(h*.02);c,d,e,f=max(0,y0),min(VH,y0+b),max(0,x0),min(VW,x0+a)
    if c>=d or e>=f:return
    q=v[c:d,e:f];k=m[c-y0:d-y0,e-x0:f-x0];q[k]=(q[k]*.42).astype(np.uint8)
def halo(v,x,y,R,col,al=.6):
    R=int(R);y=int(y-R*.38);y0,y1,x0,x1=max(0,y-R),min(VH,y+R),max(0,x-R),min(VW,x+R)
    if y0>=y1 or x0>=x1:return
    q=v[y0:y1,x0:x1];d=np.hypot((_SX[y0:y1,x0:x1]-x)/R,(_SY[y0:y1,x0:x1]-y)/R);k=BTs[y0:y1,x0:x1]<al*(1-d)*1.7;q[k]=np.clip(q[k]*.8+np.array(col)*.62,0,255).astype(np.uint8)
def gantry(v,t,p,ys,z,col):
    """walk-through scanner that spans the plaza"""
    x0,y0=p(2,ys);x1,_=p(268,ys);H_=int(19*z);x0=max(-30,x0);x1=min(VW+30,x1);a,b=max(0,y0-H_),min(VH,max(0,y0))
    if b>a:
        q=v[a:b];yy=(np.arange(a,b)-(y0-H_))/H_;al=.20+.16*np.sin(yy*math.pi)+.16*((np.arange(a,b)+int(t*60))%6<2);k=BTs[a:b]<al[:,None];k[:,:max(0,x0)]=False;k[:,max(0,x1):]=False;q[k]=np.clip(q[k]*.35+np.array(col)*.75,0,255).astype(np.uint8)
    g0,g1=max(0,y0-1),min(VH,y0+int(9*z))
    if g1>g0:q=v[g0:g1];k=BTs[g0:g1]<(.75*(1-(np.arange(g0,g1)-y0)/(9*z)))[:,None];q[k]=np.clip(q[k]*.5+np.array(col)*.45,0,255).astype(np.uint8)
    th=max(3,int(3.4*z))
    for y,c in((y0-H_,1),(y0,0)):
        if -th<y<VH+th:
            if c:cv2.rectangle(v,(x0,y-th),(x1,y),(12,10,24),-1);cv2.rectangle(v,(x0,y-th+1),(x1,y-1),(150,164,190),-1);cv2.line(v,(x0,y-th+1),(x1,y-th+1),(236,244,252),1);cv2.line(v,(x0,y),(x1,y),(255,255,255) if int(t*20)%2 else col,1)
            else:cv2.line(v,(x0,y),(x1,y),tuple(int(q) for q in col),max(1,int(z*.8)));cv2.line(v,(x0,y),(x1,y),(240,255,255),1)
    w=max(4,int(5*z))
    for x in(x0,x1):
        cv2.rectangle(v,(x-w//2-1,y0-H_-th-2),(x+w//2+1,y0+3),(12,10,24),-1);cv2.rectangle(v,(x-w//2,y0-H_-th-1),(x+w//2,y0+2),(104,118,148),-1);cv2.line(v,(x-w//2,y0-H_-th-1),(x-w//2,y0+2),(216,228,240),1);cv2.rectangle(v,(x-1,y0-H_+4),(x+1,y0-H_+8),(80,255,170),-1)
