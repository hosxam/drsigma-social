"""the sixty guests: who they are, what they ate, who is sick; and how a tiny guest is drawn"""
from kit import *
import functools
HERE='/home/claude/px/vid/guestlist/'
SKN=[hx(s) for s in('3a1a14 6a3426 9c5a3c c88458 e8b080 ffdcb4','2a120e 4e281c 7a4630 a4684a c89068 ecc09a','20100c 3c2018 5e3626 845038 aa7050 d09c78')]
CLO=[hx(s) for s in('5a5e78 8c90a6 b8bccc d8dbe4 f0f2f6 ffffff','2c1038 4c1e5e 6e3484 9050a6 b67ccc dcb0ea','0a2a34 124650 206a72 368e92 64b4b2 a4dcd6','4a1026 741e40 a03860 c65c82 e48cac f8c4d6','0e1838 1c2c60 304a8e 4c6cb4 7a98d4 b4ccf0','0c0c14 191924 292938 3e3e50 5c5c70 8c8ca0','2e3a4a 4c5c70 74889c 9cb0c0 c4d2dc eef6fa','3a1614 662822 94423a c0665a e09484 f8ccbc')]
HAIRP=hx('08060a 140e12 241a1c 382a2a 54423e 786460');GLD=hx('3a2408 6a4412 9c701e c8983a e8c468 fbe8a8')
AMBP=hx('3c1402 7a3404 b85a08 ee8c14 ffc040 fff0a0');DIMP=hx('08121a 0c1c24 122830 1a363e 24464c 30585c')
# ------------------------------------------------ the numbers of the lesson, checked
N=60;TAB=np.repeat(np.arange(6),10);SEAT_=np.tile(np.arange(10),6)
_sk=[9,8,7,5,2,1];_order=[[0,3,6,9,1,4,7,2,5,8],[5,8,1,4,7,0,3,9,2,6],[2,7,4,9,0,5,1,8,3,6],[1,6,9,3,8,0,5,2,7,4],[4,9,0,1,2,3,5,6,7,8],[7,0,1,2,3,4,5,6,8,9]]
SICK=np.zeros(N,bool)
for k in range(6):
    for j in _order[k][:_sk[k]]:SICK[k*10+j]=True
_r=np.random.default_rng(318);_S=np.flatnonzero(SICK);_W=np.flatnonzero(~SICK)
SALAD=np.zeros(N,bool);SALAD[_S]=True;SALAD[[_S[13],_S[29]]]=False;SALAD[_r.permutation(_W)[:10]]=True
CHICK=np.zeros(N,bool);a_=_r.permutation(np.flatnonzero(SICK&SALAD));CHICK[a_[:23]]=True;CHICK[_S[13]]=True;b_=_r.permutation(np.flatnonzero(~SICK&SALAD));CHICK[b_[:7]]=True;d_=_r.permutation(np.flatnonzero(~SICK&~SALAD));CHICK[d_[:14]]=True
RICE=_r.uniform(size=N)<.7
assert N==60 and SICK.sum()==32 and (~SICK).sum()==28
assert SALAD.sum()==40 and (SALAD&SICK).sum()==30 and (~SALAD).sum()==20 and (~SALAD&SICK).sum()==2
assert CHICK.sum()==45 and (CHICK&SICK).sum()==24 and (~CHICK).sum()==15 and (~CHICK&SICK).sum()==8 and 24*15==8*45      # just as sick on both sides
assert (CHICK&SICK).sum()>16 and (CHICK&~SICK).sum()==21
# (kind, cloth, head, skin, size): kind 1 kandura+ghutra, 2 dress+hijab, 4 boy in kandura
_L=[(1,0,0,0,1.),(2,1,3,0,.94),(1,0,6,1,1.),(2,2,6,1,.94),(1,6,0,0,.98),(2,3,1,0,.95),(4,0,0,0,.72),(2,4,2,2,.94),(1,0,0,2,1.),(2,5,5,0,.95),(2,7,6,1,.76),(1,0,7,0,.98),(2,2,4,0,.95),(4,6,0,1,.68)]
LOOK=[_L[i] for i in _r.integers(0,len(_L),N)];LOOK[0]=_L[0]
def _cap(X,Y,a,b,r):
    ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay;u=np.clip(((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy+1e-9),0,1);return np.hypot(X-ax-u*dx,Y-ay-u*dy)/r,u
@functools.lru_cache(30000)
def person(look,h,ph=0,tint='',arm=0,back=False):
    """RGBA sprite, feet at the bottom centre. ph 0,1 idle 2..5 walk; arm 2 holds the belly"""
    kind,cl_,hd_,sk,size=look;h=max(8,int(round(h*size)));P=1.0/h;w=(int(round(h*.62))|1)+4;hh=h+4;yy,xx=np.mgrid[0:hh,0:w];X=(xx-w//2)*P;Y=(yy-hh+2.5)*P
    im=np.zeros((hh,w,4),np.uint8);lum=np.zeros((hh,w));b=(np.tile(B8,(hh//8+1,w//8+1))[:hh,:w]*(.9 if h>26 else .35))
    def pt(m,v,p):
        if not m.any():return
        e=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0;o=e&~m;im[o,:3]=(10,14,16);im[o,3]=255;lum[o]=0
        q=np.clip(np.floor(np.clip(v,0,.99)*6+b),0,5).astype(int);im[m,:3]=p[q[m]];im[m,3]=255;lum[m]=np.clip(v,0,.99)[m]
    sick=arm==2;bob=(.012 if ph==1 else 0) if ph<2 else (.02 if ph in(3,5) else 0);dn=.055+.012*ph if sick else 0.;Yb=Y+bob-dn;sw={2:1,3:0,4:-1,5:0}.get(ph,0)*.075;C_=CLO[cl_];S_=SKN[sk]
    for s in(-1,1):d,_=_cap(X,Y,(s*.07,-.06),(s*.07+s*sw*.3,-.02-abs(sw)*(s*sw>0)*.5),.05);pt(d<1,.25+0*X,HAIRP)
    hw=np.interp(Yb,[-.76,-.68,-.4,-.05],[.09,.15,.155,.20]);m=(np.abs(X)<hw)&(Yb>-.76)&(Y<-.045);v=.66-1.7*X-.14*(Yb+.4)+(.10*np.sin(X*52+Yb*6) if h>24 else 0)*(Yb>-.45);pt(m,v,C_)
    if kind==2:
        k=m&(Y>-.11)&((np.sin(X*70)>-.2)|(h<40));im[k,:3]=GLD[np.clip((v*6).astype(int),1,5)][k]
        if not back:k=m&(np.abs(X-.01)<max(P*.6,.014))&(Yb>-.6);im[k,:3]=GLD[4];lum[k]=.7
    elif not back and h>22:k=m&(np.abs(X-.01)<P*.6)&(Yb>-.66)&(Yb<-.40);im[k,:3]=C_[1];lum[k]=.3
    for s in(-1,1):
        if sick:a,e,hd=(s*.145,-.68),(s*.20,-.52),(s*.035,-.46)
        elif arm==1:a,e,hd=(s*.14,-.68),(s*.22,-.53),(s*.27,-.64)
        else:a,e,hd=(s*.145,-.68),(s*.185,-.54),(s*.18,-.40-.04*(s*sw>0)*(sw!=0))
        a,e,hd=[(p[0],p[1]-bob+dn) for p in(a,e,hd)];v=.62-2.*(X-e[0])-(.16 if s>0 else 0)
        for p,q in((a,e),(e,hd)):d,_=_cap(X,Y,p,q,.044);pt(d<1,v,C_)
        if not(sick and back):d,_=_cap(X,Y,hd,(hd[0],hd[1]+.015),.036);pt(d<1,.62+0*X,S_)
    hy=-.865-bob+dn*1.5;hx_=(.02 if ph==1 else 0);U=(X-hx_)/.112;V=(Y-hy)/.125;r=np.hypot(U,V);Yh=Y-hy-.865
    if kind==4:
        d,_=_cap(X,Y,(0,hy+.125),(0,hy+.165),.05);pt(d<1,.40+0*X,S_);pt(r<1.1,.66-.24*U-.10*V,S_);k=(r<1.18)&((V<-.38)|((np.abs(U)>.78)&(V<.05))|back);pt(k,.42-.25*U-.35*V-.2,HAIRP)
    elif kind==1:
        Hj=CLO[hd_];k=(np.hypot(U/1.18,V/1.12)<1)|((np.abs(X-hx_)<np.interp(Yh,[-.87,-.66],[.13,.165]))&(Yh>-.87)&(Yh<-.655));pt(k,.76-.22*U-.15*V+(.08*np.sin(X*70) if h>24 else 0),Hj)
        if not back:k=(np.hypot(U/.66,(V-.14)/.74)<1);pt(k,.62-.24*U,S_)
        k=(np.abs(V+.62)<max(.10,P*4.4))&(np.abs(U)<1.0);im[k,:3]=(14,12,18);lum[k]=.05
    else:
        Hj=CLO[hd_];k=(np.hypot(U/1.20,V/1.14)<1)|((np.abs(X-hx_)<np.interp(Yh,[-.86,-.62],[.13,.185]))&(Yh>-.86)&(Yh<-.62));pt(k,.68-.26*U-.18*V+(.08*np.sin(r*13) if h>30 else 0),Hj)
        if not back:k=(np.hypot(U/.68,(V-.06)/.76)<1);pt(k,.64-.24*U-.05*V,S_)
    if not back and h<44:                       # tiny faces: a clean patch of skin and two separate eyes, nothing in the middle
        fy=int(round((hy+.012)/P+hh-2.5));fx=w//2;tl=S_[4];ro=1 if h<34 else 2
        im[fy-1:fy+3,fx-ro:fx+ro+1,:3]=tl;im[fy-1:fy+3,fx-ro:fx+ro+1,3]=255;lum[fy-1:fy+3,fx-ro:fx+ro+1]=.74;im[fy+2,fx-ro:fx+ro+1,:3]=S_[3];lum[fy+2,fx-ro:fx+ro+1]=.55
        if h>=24:
            for s in(-1,1):im[fy,fx+s*ro,:3]=(16,8,14);lum[fy,fx+s*ro]=.02
    if not back and h>=44:
        if h>=24:
            for s in(-1,1):
                k=(np.abs(X-hx_-s*.042)<max(P*.6,.012))&(np.abs(Y-hy-.012)<(max(P*.9,.017) if not sick else P*.55));im[k,:3]=(16,8,14);lum[k]=.05
                if h>=54:k=(np.abs(X-hx_-s*.042)<.028)&(np.abs(Y-hy+.030-(.012 if sick else 0))<P*.6);im[k,:3]=(40,22,22);lum[k]=.1
        if h>=30:k=(np.abs(X-hx_)<.026)&(np.abs(Y-hy-.066+(0 if sick else .012)*(np.abs(X-hx_)>.014))<P*.6);im[k,:3]=(110,44,40);lum[k]=.2
        if kind==1 and h>=40:k=(np.hypot(U/.66,(V-.14)/.74)<1)&(V>.42)&(np.abs(Y-hy-.066)>P);im[k,:3]=(im[k,:3]*.5).astype(np.uint8);lum[k]*=.6
    if tint:
        p={'a':AMBP,'d':DIMP}[tint];a=im[...,3]>0;q=np.clip(np.floor(np.clip(lum*1.02+(.10 if tint=='a' else 0),0,.99)*6+b),0,5).astype(int);c=p[q].astype(float);mix=.16 if tint=='a' else .10;im[a,:3]=(c*(1-mix)+im[...,:3]*mix)[a]
    return im
def paste(v,s,x,y):
    h,w=s.shape[:2];x0=x-w//2;y0=y-h+2;a,b,c,d=max(0,y0),min(v.shape[0],y0+h),max(0,x0),min(v.shape[1],x0+w)
    if a>=b or c>=d:return
    q=s[a-y0:b-y0,c-x0:d-x0];m=q[...,3]>0;v[a:b,c:d][m]=q[...,:3][m]
_SY,_SX=np.mgrid[0:VH,0:VW].astype(float);_BT=np.tile(B8,(VH//8+1,VW//8+1))[:VH,:VW];BTs=_BT+.5
@functools.lru_cache(400)
def shmask(h):a,b=max(2,int(h*.30)),max(1,int(h*.10));Y,X=np.mgrid[-b:b+1,-a:a+1];return (X/(a+.3))**2+(Y/(b+.3))**2<1
def shadow(v,x,y,h):
    m=shmask(h);b,a=m.shape;x0,y0=x-a//2+int(h*.13),y-b//2+int(h*.02);c,d,e,f=max(0,y0),min(VH,y0+b),max(0,x0),min(VW,x0+a)
    if c>=d or e>=f:return
    q=v[c:d,e:f];k=m[c-y0:d-y0,e-x0:f-x0];q[k]=(q[k]*.42).astype(np.uint8)
def halo(v,x,y,R,col,al=.6):
    R=int(R);y=int(y-R*.38);y0,y1,x0,x1=max(0,y-R),min(VH,y+R),max(0,x-R),min(VW,x+R)
    if y0>=y1 or x0>=x1:return
    q=v[y0:y1,x0:x1];d=np.hypot((_SX[y0:y1,x0:x1]-x)/R,(_SY[y0:y1,x0:x1]-y)/R);k=BTs[y0:y1,x0:x1]<al*(1-d)*1.7;q[k]=np.clip(q[k]*.8+np.array(col)*.62,0,255).astype(np.uint8)
# ------------------------------------------------ places in the hall (world = screen at zoom 1)
TX=np.array([70,200,70,200,70,200.]);TY=np.array([130,130,224,224,318,318.]);AN=np.radians(18+36*SEAT_)
HX=TX[TAB]+45*np.cos(AN);HY=TY[TAB]+25*np.sin(AN)-1;FRONT=np.sin(AN)>.45
def rooms(ate,cl,cr,rowL,rowR,sortsick):
    """floor spots for everyone: left room = ate it"""
    x=np.zeros(N);y=np.zeros(N)
    for side,cx,nc,nr in((True,68,cl,rowL),(False,202,cr,rowR)):
        ids=np.flatnonzero(ate==side);assert len(ids)==nc*nr;dx=26 if nc>=4 else 32
        if sortsick:
            s=list(ids[SICK[ids]]);w=list(ids[~SICK[ids]]);slots=[(r,c) for r in range(nr) for c in range(nc)]
            sl=[(r,c) for r,c in slots if c<3] if nc==4 else [(3,0),(6,1)];assert len(sl)==len(s);rest=[q for q in slots if q not in sl];pl=dict(zip(s,sl));pl.update(zip(w,rest))
        else:
            q=np.random.default_rng(5).permutation(ids);pl={i:(j//nc,j%nc) for j,i in enumerate(q)}
        for i,(r,c) in pl.items():x[i]=cx+(c-(nc-1)/2)*dx;y[i]=lp(120,346,r/(nr-1))
    return x,y
CXp,CYp=rooms(CHICK,5,3,9,5,False);SXp,SYp=rooms(SALAD,4,2,10,10,True)
assert ((CXp<135)==CHICK).all() and ((SXp<135)==SALAD).all()
if __name__=='__main__':
    v=np.zeros((VH,VW,3),np.uint8)+np.array([20,70,60],np.uint8)
    for i in range(24):paste(v,person(LOOK[i],56 if i<12 else 40,i%2,'a' if i%5==4 else '',2 if i%5==4 else 0,i%7==6),22+(i%6)*44,70+(i//6)*66)
    for i in range(40):paste(v,person(LOOK[i],27,i%2,'a' if SICK[i] else '',2 if SICK[i] else 0,bool(FRONT[i])),16+(i%20)*13,350+(i//20)*34)
    cv2.imwrite('/tmp/gl/f.png',cv2.resize(v[...,::-1],None,fx=3,fy=3,interpolation=0))
