import sys;sys.path[:0]=['/home/claude/px/vid/honeycrust','/home/claude/px']
from kit import *
import kit,wallart as WA
D_='/home/claude/px/vid/honeycrust/';A_=D_+'a/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
WD,HK,FC,NR,GS,FT,TU=[pk(n) for n in('wide','hook','faces','near','ghost','feet','tube')]
_LP=pickle.load(open('/home/claude/px/vid/latebill/a/prop.pkl','rb'));RBC,CAP,WB=_LP['rbc'],_LP['cap'],_LP['wb'][90]
X,Y=X_,Y_;TL=np.tile(B8+.5,(140,60));INK=(24,10,20);dclip=lambda a:np.clip(a,0,255).astype(np.uint8)
def rp(v,p,d=.85):
    h,w=v.shape;n=len(p);return p[np.clip(np.floor(np.clip(v,0,.999)*n+(TL[:h,:w]-.5)*d),0,n-1).astype(int)].astype(np.uint8)
def vw(im,cx,cy,z):
    h,w=im.shape[:2];xs=np.clip((cx+(np.arange(VW)+.5-VW/2)/z).astype(int),0,w-1);ys=np.clip((cy+(np.arange(VH)+.5-VH/2)/z).astype(int),0,h-1);return im[ys][:,xs].copy(),lambda x,y:(int((x-cx)*z+VW/2),int((y-cy)*z+VH/2))
def paste(im,q,dx=0,dy=0,al=1.,key='im',tint=None):
    x,y=q['o'][0]+int(round(dx)),q['o'][1]+int(round(dy));h,w=q['m'].shape;y0,y1,x0,x1=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w)
    if y1>y0 and x1>x0:
        m=q['m'][y0-y:y1-y,x0-x:x1-x]
        if al<1:m=m&(TL[y0:y1,x0:x1]<al)
        a=q[key][y0-y:y1-y,x0-x:x1-x][m];im[y0:y1,x0:x1][m]=a if tint is None else dclip(a*np.array(tint))
    return im
def girl(im,q,cr=1.,dx=0,dy=0,only=None):
    """face with cr of her crusts left (dithered healing)"""
    paste(im,q,dx,dy,key='ci' if cr>=1 else 'im')
    if 0<cr<1:
        x,y=q['o'][0]+int(round(dx)),q['o'][1]+int(round(dy));h,w=q['m'].shape;y0,y1,x0,x1=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w);s=(slice(y0-y,y1-y),slice(x0-x,x1-x));k=(q['cm'][s]>0)&q['m'][s];g=im[y0:y1,x0:x1];c=q['ci'][s]
        e=k&(TL[y0:y1,x0:x1]<cr*1.25-.2);hal=k&(q['cm'][s]==1);g[hal]=dclip(g[hal]*(1-cr)+c[hal]*cr);e&=~hal;g[e]=c[e]
    return im
def st(im,q,x,y,sx=1.,sy=None,al=1.,rot=0.,tint=None,line=None):
    sy=sx if sy is None else sy;a,m=q['im'],q['m']
    if rot:
        h,w=m.shape;n=int(math.hypot(h,w))+2;M=cv2.getRotationMatrix2D((w/2,h/2),rot,1.);M[0,2]+=n/2-w/2;M[1,2]+=n/2-h/2;a=cv2.warpAffine(a,M,(n,n),flags=0);m=cv2.warpAffine(m.astype(np.uint8),M,(n,n),flags=0)>0
    if sx!=1 or sy!=1:
        h,w=m.shape;s=(max(1,int(w*sx)),max(1,int(h*sy)));a=cv2.resize(a,s,interpolation=0);m=cv2.resize(m.astype(np.uint8),s,interpolation=0)>0
    if line is not None:a=np.pad(a,((2,2),(2,2),(0,0)));m=np.pad(m,2);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;a=a.copy();a[o&~m]=line;m=o
    h,w=m.shape;return paste(im,dict(im=a,m=m,o=(int(round(x-w/2)),int(round(y-h/2)))),al=al,tint=tint)
near=lambda D,s:D[min(D,key=lambda q:abs(q-s))]
def rbc(im,x,y,j,s=26,**k):L=near(RBC,s);st(im,L[int(j)%len(L)],x,y,**k)
def halo(im,x,y,r,col,a=.5):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)),max(0,int(y-r)),min(im.shape[0],int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)*a;w=im[y0:y1,x0:x1];k=TL[y0:y1,x0:x1]<d;w[k]=dclip(w[k]*.35+np.array(col)*.65)
def shadow(im,cx,cy,rx,ry,a=.6):
    y0,y1,x0,x1=max(0,int(cy-ry)),min(im.shape[0],int(cy+ry)),max(0,int(cx-rx)),min(im.shape[1],int(cx+rx))
    if y1<=y0 or x1<=x0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];k=TL[y0:y1,x0:x1]<np.clip(1.4-1.4*np.hypot((xx-cx)/rx,(yy-cy)/ry),0,1)*a;w=im[y0:y1,x0:x1];w[k]=dclip(w[k]*.55)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    k=ss(q,0,.16)*(1+.25*math.exp(-q*9));P=[(x+int(a*s*k),y+int(b*s*k)) for a,b in((-13,0),(-4,10),(15,-13))]
    for w,c in((10,(10,30,24)),(6,(40,200,120)),(2,(190,255,214))):cv2.polylines(v,[np.array(P,np.int32)],False,c,max(1,int(w*min(1,s+.1))))
def balls(pal,line,sizes):
    o={}
    for r in sizes:
        n=2*r+7;a=np.zeros((n,n,3),np.uint8);a[:]=(255,0,255);M.blob(a,n//2,n//2,r,r,pal,line);m=~((a[...,0]==255)&(a[...,1]==0)&(a[...,2]==255));a[~m]=0;o[r]=dict(im=a,m=m)
    return o
STA=balls(hx('7a3a04 b8660a e89a18 ffc83c ffe87c fffbd8'),(60,20,30),(4,5,6,7,8,9,11));DRG=balls(hx('0a4a78 1886c0 48c0ee a4ecff ffffff'),(6,24,52),(2,3,4,5,6,8))
def staph(im,x,y,r=6,**k):st(im,near(STA,r),x,y,**k)
def drug(im,x,y,r=4,**k):st(im,near(DRG,r),x,y,**k)
def spark(im,x,y,s,c=(255,252,220)):
    x,y,s=int(x),int(y),int(s)
    if s>0:cv2.line(im,(x-s,y),(x+s,y),c,1);cv2.line(im,(x,y-s),(x,y+s),c,1);im[max(0,y-1):y+2,max(0,x-1):x+2]=(255,255,255)
# ------------------------------------------------ backdrops
N1=noise(H,W,1.6,5);N2=noise(H,W,9,6);N3=noise(H,W,3,7)
def _mint(w=W):
    x=np.mgrid[0:H,0:w][1];u=x/26.;sr=np.floor(u+.5)%2;yy=np.mgrid[0:H,0:w][0]/26.;dot=(sr==1)&(np.hypot(u-np.round(u),yy-np.round(yy))<.14);v=.64+.05*sr+.12*dot-.0006*(x-150)-.00035*np.mgrid[0:H,0:w][0];return rp(v,hx('123a34 1c5448 2a705e 3c8c76 56a68e 74bea4 94d2b8 b2e2ca ccefdc e4f8ec f6fdf8'))
MINT=_mint()
def _soft(im):b=cv2.GaussianBlur(im.astype(float),(0,0),2.);b=np.floor(b/12+TL[:H,:im.shape[1],None]*.9)*12;return dclip(b)
_mm=MINT.copy();[WA.wax(_mm,WA.circ(*p),c,7) for p,c in(((44,120,30,30,0,400),WA.RED),((262,96,34,26,20,380),WA.BLU),((30,330,22,40,0,380),WA.PUR),((276,340,26,30,0,390),WA.ORG))]
ROOM=_soft(_mm)
NAVY=rp(.34+.05*N2+.30*np.exp(-((X-150)**2+(Y-240)**2)/2/130**2),hx('120a34 1a1048 261a62 362880 4a3aa0'))
# ------------------------------------------------ the wall scenes
def pjw(cam,w=300):
    R,c,ppm=cam['R'],cam['c'],cam['ppm']
    def f(q):q=np.c_[np.asarray(q,float),np.full(len(q),-.225)];r=(q-c)@R.T;return np.stack([r[:,0]*ppm+w/2,H/2-r[:,1]*ppm],1)
    return f
PW,PH=pjw(WD['cam']),pjw(HK['cam'],400);SUNC=(236,78,36)
def hookim(t,i,n=70,face=None,cr=1.,jit=True):
    im=HK['bg'].copy();WA.wax(im,PH(WA.SUN[:max(2,int(n))]),SUNC,8)
    if face is None:
        q=HK['s'][i];d=PH(WA.SUN[[min(259,int(n)),70]]) if i==0 and jit else np.zeros((2,2));dd=np.clip(d[0]-d[1],-7,7)
    else:q=HK['f'][face];dd=(0,1.2*math.sin(t*4))
    sh=dict(q,im=q['im']*0);x,y=q['o'];k=q['m'];h,w=k.shape;y1=min(H,y+10+h);x1=min(400,x+14+w);r=im[y+10:y1,x+14:x1];kk=k[:y1-y-10,:x1-x-14];r[kk]=dclip(r[kk]*.62)
    girl(im,q,cr,dd[0],dd[1]);return im,q
def wideim(t,n):
    im=WD['bg'].copy();n=int(min(259,max(2,n)));WA.wax(im,PW(WA.SUN[:n]),SUNC,4)
    a=2.4+n/259*2*np.pi*3.2;q=WD['d'][int(round((a%(2*np.pi))/(2*np.pi)*10))%10];p=PW(WA.SUN[n:n+1] if n<259 else WA.SUN[-1:])[0];d=np.clip(p-q['tip'],-9,9);x,y=q['o'];h,w=q['m'].shape;r=im[y+4:y+4+h,x+6:x+6+w];kk=q['m'][:r.shape[0],:r.shape[1]]&(Y[y+4:y+4+r.shape[0],x+6:x+6+r.shape[1]]<420);r[kk]=dclip(r[kk]*.72);girl(im,q,1,d[0],d[1]*.6);return im,p
# ------------------------------------------------ skin, cut open
CP=X[0]*0;S0=212+4*np.sin(X[0]/23.)+2.5*np.sin(X[0]/9.+1);RT=13;EP=58
def _skin():
    d=Y-S0[None];peg=EP+9*np.sin(X/13.+.5)+5*np.sin(X/5.7+N2);im=rp(.50+.05*N2+.03*N1-.0007*(Y-260),hx('3c1428 5c2238 82344a a84e5a c87070 e29a8c f4c4ae'))
    r=np.random.default_rng(8)
    for i in range(170):
        x0,y0=r.uniform(-50,W),r.uniform(285,H);L=r.uniform(40,110);a=r.uniform(-.25,.25);q=[np.round(bez([(x0,y0),(x0+L*.3,y0+L*a+r.uniform(-9,9)),(x0+L*.7,y0+L*a+r.uniform(-9,9)),(x0+L,y0+L*a*1.2)],10)).astype(np.int32)];cv2.polylines(im,q,False,(104,42,60),3);cv2.polylines(im,q,False,[(224,150,140),(240,178,160),(206,124,122)][i%3],1 if i%4 else 2)
    e=(d>=0)&(d<peg);c,_,_=cells(H,W,15,13,hx('7a3048 a24a58 c86c6a e49486 f6bca6 fedcc8'),(92,26,48),6,nuc=(4,3,[(70,20,60),(120,48,104),(176,96,150)],.8));im[e]=c[e]
    k=e&(d>peg-13);c2,_,_=cells(H,W,9,15,hx('5c1c46 80305c a84c76 cc7094 e89ab4'),(64,14,44),9,nuc=(3,4,[(50,14,54),(98,40,100),(150,84,140)],.8));im[k]=c2[k];k=(np.abs(d-peg)<1.6)&(d>0);im[k]=(70,14,40)
    k=(d>=RT)&(d<RT+10);c3,_,_=cells(H,W,20,6,hx('9c5048 c47860 e2a07e f6c8a0 fee6c8'),(120,50,50),4,nuc=None);im[k]=c3[k];return im,d>=0,peg
SKB,SKM,PEG=_skin()
def _roof():
    c,_,_=cells(24,W,26,4.5,hx('a8744c cc9864 e6bc88 f8dcae fff2d4'),(140,84,56),3,nuc=None);return c
ROOF=_roof()
CAPL=[bez([(x-16,360),(x-15,318),(x-9+b,282),(x+b,276),(x+10+b,284),(x+15,318),(x+17,362)],36) for x,b in((44,4),(150,0),(252,-5))]
_cd=[polyd(X,Y,p) for p in CAPL];CD=np.min([d for d,_ in _cd],0);_k=CD<10.5;SKB[_k&SKM]=(70,8,26);_k=CD<9
SKB[_k]=rp(.75-.06*CD,hx('5a0a1c 841426 b0202e d63a3c f06a58'))[_k]
_y=np.abs(Y-374-5*np.sin(X/30));_k=(_y<17);SKB[_k]=(70,8,26);_k=_y<15;SKB[_k]=rp(.85-.045*_y,hx('5a0a1c 841426 b0202e d63a3c f06a58'))[_k]
AIR=rp(.62-.0016*Y+.06*N2+.20*np.exp(-((X-70)**2+(Y-60)**2)/2/90**2),hx('0e3a3c 185450 287266 3e927e 5eb096 88ceb2 b8e8d2'))
rs=np.random.default_rng(12);ST0=[]
_tr=0
while len(ST0)<26 and _tr<4000:
    _tr+=1
    a,b=rs.uniform(72,228),rs.uniform(0,1)
    if all(math.hypot(a-q[0],(b-q[1])*26)>11 for q in ST0):ST0.append((a,b))
prof=lambda x:np.clip(1-np.abs((x-150)/92.)**2.4,0,1)
HON=hx('3a1204 6a2a06 9c4a0a cc7410 eca020 fac850 ffe898 fffbe0')
_lump=np.interp(np.arange(W),np.linspace(0,W-1,26),np.random.default_rng(2).uniform(.62,1.12,26))
def skin(t,enter=1.,lift=0.,burst=0.,dry=0.,kill=0.,oint=0.,flow=1.,meds=0,climb=None,glow=0.):
    im=AIR.copy();d=Y-S0[None];im[SKM]=SKB[SKM];h=74*lift*(1-.93*burst);p=prof(X[0]);yr=S0-h*p;R_=Y-yr[None];tw=1.2*np.sin(X[0]/17+t*5)*lift*(1-burst);R_=R_-tw[None]
    gap=SKM*0+((Y>yr[None]+tw[None]+RT-1)&(d<RT-1))
    if h>1:
        g=gap>0;fl=rp(.66+.05*N3+.16*np.exp(-((X-112)**2+(Y-170)**2)/2/20**2)-.0022*(Y-150)+.03*np.sin(X/9+t*3),hx('8a7a30 b8a44a dcc870 f2e4a0 fdf7cc ffffff'));im[g]=fl[g]
    # roof
    op=26*ss(burst,0,.5);side=np.abs(X-150)>op if burst>0 else np.ones_like(X,bool);k=(R_>=0)&(R_<RT)&side
    if dry<1:
        yy=np.clip(R_,0,23).astype(int);im[k]=ROOF[yy,X.astype(int)][k];e=(((np.abs(R_)<1.1)|(np.abs(R_-RT)<.9)*(h>2))&side);im[e]=(96,44,40)
    # germs
    n=len(ST0)
    for i,(x,b) in enumerate(ST0):
        q=ss(enter,i/n*.62,i/n*.62+.38);xi=int(x);tb=S0[xi]+RT+4;tt=yr[xi]+RT+8;ty=lp(tb,tt+5,b*lift*(1-burst)) if h>1 else tb+(b*7)
        if dry>0:ty=lp(ty,S0[xi]+4-13*b,ss(dry,0,.7))
        if q<=0:continue
        x1=lp(150+(i%5-2)*5,x,ss(q,.45,1));y1=lp(S0[150]-120-6*(i%4),ty,ss(q,0,.55)) if q<1 else ty
        a=1-ss(kill,i/n*.7,i/n*.7+.3)
        if a<=0:continue
        if glow>0:halo(im,x1,y1,17,(255,240,120),glow)
        staph(im,x1+1.3*math.sin(t*5+i*2),y1+1.1*math.cos(t*4.4+i),6 if i%3 else 7,al=a)
    # honey crust
    if dry>0:
        w=np.clip(1-((X[0]-150)/88.)**4,0,1);c=30*dry*w**.6*_lump;v=Y-(S0-c)[None];b=(v>=0)&(d<5+4*w[None])&(w[None]>.02);z=.58-.010*v+.13*N3+.06*N1+.22*np.exp(-((v-4)/3.)**2)-.0016*(X-150);g=dclip(im*.0+rp(z,HON));tr=b&((TL[:H,:W]<.50+.5*dry)&(TL[:H,:W]>.0));msk=tr.copy()
        # keep germs visible low in the crust
        ger=np.zeros((H,W),bool)
        im2=im.copy();im[msk]=g[msk];o=(np.abs(v)<1.2)&(w[None]>.02);im[o]=(92,36,8)
        for i,(x,bb) in enumerate(ST0):
            a=1-ss(kill,i/n*.7,i/n*.7+.3)
            if a>0 and dry>.35:
                yy=S0[int(x)]+3-13*bb
                if glow>0:halo(im,x,yy,17,(255,246,150),glow)
                staph(im,x+1.0*math.sin(t*5+i*2),yy+.8*math.cos(t*4.4+i),6 if i%3 else 7,al=a)
    # ointment: glossy white layer
    if oint>0:
        w=np.clip(1-((X[0]-150)/(20+104*ss(oint,.1,1)))**4,0,1);c=(30*dry*np.clip(1-((X[0]-150)/88.)**4,0,1)**.6*_lump+20+10*(1-oint))*(w>0)*np.clip(w*3,0,1);drop=-150*(1-ss(oint,0,.16));v=Y-(S0-c)[None]-drop;cb=30*dry*np.clip(1-((X[0]-150)/88.)**4,0,1)**.6*_lump;b=(v>=0)&(Y<(S0-cb)[None]+drop+2)&(w[None]>0);z=.80-.012*v+.05*N3-.0012*(X-150)+.4*np.exp(-((v-4)/2.2)**2)*(np.sin(X/21)>-.2);im[b]=rp(z,hx('5a8c94 8cbcc0 b8dcdc dcf2ee f4fdfa ffffff'))[b];o=(np.abs(v)<1.2)&(w[None]>0);im[o]=(30,76,84)
        if oint>.3:
            for i in range(26):
                u=((t*.9+i*.137)%1);x=70+(i*37)%160;y0=S0[int(x)]-cb[int(x)]-6;drug(im,x+3*math.sin(t*3+i),lp(y0,S0[int(x)]+12,u),3+(i%3),al=1-ss(u,.8,1))
    # blood below
    for i in range(int(16*flow)):x=(i*41+t*62)%340-20;rbc(im,x,374+5*math.sin(x/30)+5*math.sin(i*2.),i+int(t*4+i),18)
    for j,pp in enumerate(CAPL):
        for i in range(4):u=(t*.32+i/4+j*.13)%1;q=pp[int(u*35)];rbc(im,q[0],q[1],i+int(t*5),18,sx=.8)
    for i in range(meds):x=(i*53+t*78)%340-20;drug(im,x,370+7*math.sin(i*1.9)+5*math.sin(x/30),4)
    if climb is not None:
        u=climb;P=np.concatenate([CAPL[1][:19],[(150,268),(149,250),(150,232)]]);j=u*(len(P)-1);a=min(len(P)-2,int(j));q=P[a]*(1-(j-a))+P[a+1]*(j-a);halo(im,q[0],q[1],24,(150,240,255),.8);drug(im,q[0],q[1],6)
    return im
def spray(im,q):
    r=np.random.default_rng(5)
    if q<0 or q>.9:return
    for i in range(30):
        a=r.uniform(-2.7,-.44);v=r.uniform(90,240);x=150+math.cos(a)*v*q;y=S0[150]-60+math.sin(a)*v*q+330*q*q
        if y<S0[int(cl(x,0,299))]:cv2.circle(im,(int(x),int(y)),3+(i%3==0),(110,92,30),-1);cv2.circle(im,(int(x),int(y)),2+(i%3==0),(246,234,160),-1);im[int(cl(y-1,0,H-1)),int(cl(x-1,0,W-1))]=(255,255,255)
def bracket(v,x,y0,y1,c,name,side=1):
    y0,y1=int(y0),int(y1)
    for w,cc in((6,INK),(3,c)):cv2.line(v,(x,y0),(x,y1),cc,w);cv2.line(v,(x-6,y0),(x+6,y0),cc,w);cv2.line(v,(x-6,y1),(x+6,y1),cc,w)
def paper(im,x0,y0,th,t):
    """cut edge of a sheet of drawing paper, seen as close as the skin"""
    x0,y0=int(x0),int(y0);xx=np.arange(W);k=(X<x0)&(Y>=y0+2*np.sin(X/14))&(Y<y0+th+2*np.sin(X/14+1));sh=np.roll(np.roll(k,9,0),7,1)&~k;im[sh]=dclip(im[sh]*.6);im[k]=rp(.70+.09*np.sin(Y/2.6+N2*3+X/40)+.06*N3-.0022*(Y-y0),hx('9a9484 bcb6a4 d8d2c0 ece8da f9f6ec ffffff'))[k];o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=(60,52,48);w=k&(Y<y0+7+2*np.sin(X/14))&(N1>-.9);im[w]=(222,60,60);(txt(im,(x0-62,y0+th//2+2),'PAPER',VT(32),(60,50,60),'mm') if x0>70 else None)
# ------------------------------------------------ glass girl, foot, vessel, gut
GW,GHH=GS['w'],GS['h'];_yy,_xx=np.mgrid[0:GHH,0:GW]
GBG=rp(.30+.30*np.exp(-((_xx-170)**2+(_yy-330)**2)/2/200**2)+.03*noise(GHH,GW,8,3),hx('0c0628 140a3a 1e1254 2a1e70 3c2e8e'))
paste(GBG,GS['g']);[paste(GBG,GS[k]) for k in('liver','colon','sb','sto')];paste(GBG,GS['cr'])
GP=GS['path']
def along(P,u):u=cl(u)*(len(P)-1);i=min(len(P)-2,int(u));return P[i]*(1-(u-i))+P[i+1]*(u-i)
def swallow(t,u,melt):
    im=GBG.copy();x,y=along(GP,u);a=along(GP,min(1,u+.02))-along(GP,max(0,u-.02));ang=math.degrees(math.atan2(-a[1],a[0]))
    halo(im,x,y,34,(190,240,255),.7)
    if melt<1:st(im,CAP[2] if u>.12 else CAP[0],x,y,.30+.0*u,al=1-melt,line=INK)
    if melt>0:
        c=GS['stoc']
        for i in range(24):r=26*melt*math.sqrt((i+.5)/24);g=i*2.4+t;drug(im,c[0]-4+r*.62*math.cos(g),c[1]+8+r*1.2*math.sin(g),3)
    return im,(x,y)
fo=dict(FT);FBG=NAVY.copy();paste(FBG,fo)
_tr=bez([(128,-8),(140,60),(136,150),(128,250)],24);TOE=[(100,434),(137,440),(166,426),(194,406),(218,388)];FV=[np.concatenate([_tr,bez([(128,250),(lp(128,x,.35),300),(lp(128,x,.9),345),(x,y-8)],16)]) for x,y in TOE]
for w,c in((7,(90,10,34)),(4,(206,40,56)),(1,(255,140,120))):
    for p in FV:cv2.polylines(FBG,[p.astype(np.int32)],False,c,w)
def foot(t,k):
    im=FBG.copy()
    for j,p in enumerate(FV):
        for i in range(5):
            u=k*1.7-i*.13-j*.03
            if u>0:u=min(u,1-.02*i) if u>1 else u;q=along(p,u);halo(im,q[0],q[1],11,(150,230,255),.6);drug(im,q[0]+((i%2)*4-2 if u>.95 else 0),q[1],4)
    return im
def _ves():
    im=rp(.42+.10*N2-.10*np.abs(Y-250)/160+.05*N1,hx('16020a 2a0410 440818 621020 80182a 9c2836'))
    for s in(-1,1):
        d=(Y-(250+s*(150+8*np.sin(X/40+s))))*s;k=d>-3;im[k]=(30,4,12);k=d>0;im[k]=rp(.72-.012*d+.05*N1,hx('3a0a14 6a1822 983234 c25248 e07c62 f6aa86 fdd6b4'))[k];k=(d>13)&(d<16);im[k]=(60,14,26);k=d>=16;im[k]=rp(.5-.004*d+.16*np.sin(d/3+N2)+.04*N1,hx('4a0c1a 7a1e28 a83a38 cc5e4e e68a6e'))[k]
        for cx in range(20,300,64):q=np.hypot((X-cx-s*14)/15,(d-6)/4.4);k=q<1;im[k]=rp(.6-.3*(X-cx)/15,hx('2a0c44 4a2070 7440a0 a470c8'))[k]
    return im
VES=_ves()
def blood(t,k):
    im=VES.copy();r=np.random.default_rng(6)
    for j in range(20):x=(r.uniform(0,420)+t*(150+r.uniform(-30,60)))%420-60;y=122+r.uniform(0,256)+4*math.sin(t*3+j);rbc(im,x,y,j+int(t*5+j*.7),58 if j%4==0 else 38)
    for j in range(int(26*k)):x=(r.uniform(0,380)+t*(175+r.uniform(-20,40)))%380-40;y=130+r.uniform(0,240)+6*math.sin(t*4+j*2);drug(im,x,y,(6,5,8)[j%3])
    return im
_src=open('/home/claude/px/vid/cdiff/film.py').read();CA='/home/claude/px/vid/cdiff/assets_local/'
G=pickle.load(open(CA+'gut.pkl','rb'));BG=pickle.load(open(CA+'bugs.pkl','rb'));_X,_Y=X,Y
def bl(im,x,y,r,p,l=(14,8,24)):st(im,near(DRG,int(r)),x,y)
exec(_src[_src.index('def sp2('):_src.index('# ------------------------------------------------ the gut room')]);exec(_src[_src.index("LUM=G['lum']"):_src.index('def debris(')])
_w=(BM<.0)
def gut(t,a,n):
    im=RH.copy();f=lambda x,y:a+.55+(y-60)/330.+((x*7+y*3)%11)*.05 if (x*13+y*7)%10<1.2 else 99
    bugs(im,t,die=f,push=(140,40));r=np.random.default_rng(7)
    for i in range(n):
        x=r.uniform(24,254);q=t-a-r.uniform(-.2,.9)
        if q<0:continue
        y=62+(q*r.uniform(120,210))%250;iy,ix=int(y),int(x)
        if LUM[iy,ix] and DIN[iy,ix]>3:drug(im,x+3*math.sin(t*3+i),y,4+(i%3))
    return im
# ------------------------------------------------ hands under the tap
SOAP=hx('8ea8c8 b8cee4 dcebf6 f6fcff ffffff');SB=balls(SOAP,(120,146,176),(3,4,5,6,7,8))
def _sink():
    u=X/30.;w=Y/30.;fu,fw=u-np.floor(u),w-np.floor(w);r=np.random.default_rng(3).uniform(-.05,.05,(40,40))[np.floor(w).astype(int)%40,np.floor(u).astype(int)%40];v=.62+r-.0008*(Y-100)-.0006*(X-150);v=np.where((fu<.07)|(fw>.93),v+.10,v);v=np.where((fu>.93)|(fw<.07),v-.13,v);im=rp(v,hx('3a2a6a 54429a 7462c0 9684dc b6a8ee d4ccf8 eeeafe'))
    e=((X-150)/150)**2+((Y-430)/62)**2;k=e<1.12;im[k]=(40,30,80);k=e<1.08;im[k]=rp(.85-.0010*X+.05*N3,hx('8a86ac b4b2ce d8d8e8 f0f0f8 ffffff'))[k];k=e<.86;im[k]=rp(.30+.45*((Y-380)/90)+.05*N2,hx('5a5890 8482b4 aeaed0 d4d6ea f2f4fc'))[k]
    ch=hx('242c44 465470 7c8ca8 b2c0d4 dee8f2 ffffff')
    for pts,rad in(([(228,-10),(228,60),(210,84),(150,84),(150,104)],14),):
        d,_=polyd(X,Y,bez(pts[:2],4).tolist()+bez([pts[1],(228,86),(200,84)],8).tolist()+bez([(200,84),(150,82),(150,112)],8).tolist());k=d<rad;v=.5+.4*np.cos(d/rad*2.4+.6)+.12*np.sin(X/7);im[(d<rad+2)]=INK;im[k]=rp(np.clip(v,0,.99),ch)[k]
    k=(np.abs(Y-112)<6)&(np.abs(X-150)<17);im[k]=(40,48,66);return im
SINK=_sink();HL,HLm=HA[:,::-1].copy(),HMk[:,::-1].copy()
def hput(im,a,m,x,y,sc,rot):
    A=cv2.getRotationMatrix2D((150,150),rot,sc);A[0,2]+=x-150;A[1,2]+=y-150;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,7,0),4,1)&~mm;im[s]=dclip(im[s]*.62);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,18,18);im[mm]=aa[mm]
def water(im,t,y0,y1,w=11):
    k=(Y>y0)&(Y<y1)&(np.abs(X-150-1.2*np.sin(Y/9-t*16))<w);v=.52+.30*np.sin((X-150)/2.6+np.sin(Y/14-t*20)*1.3)+.12*np.sin(Y/5-t*34);b=rp(np.clip(v,0,.99),hx('3c90cc 6cb8e8 a4dcfa dcf6ff ffffff'));im[k]=dclip(im[k]*.25+b[k]*.75)
def wash(t,a):
    im=SINK.copy();water(im,t,116,246);w=math.sin(t*9)*8;w2=math.cos(t*9)*3;hput(im,HL,HLm,82-w,322+w2,.92,-6);water(im,t,116,238,9);hput(im,HA,HMk,206+w,286-w2,.92,4);r=np.random.default_rng(9)
    for i in range(58):
        x=152+r.normal(0,42)+w*.6*(1 if i%2 else -1);y=268+r.normal(0,22);rad=r.uniform(3,8)*ss(t,a+i*.006,a+.25+i*.006)
        if rad>2:st(im,near(SB,int(rad)),x,y)
    for i in range(12):
        q=(t*1.25+i*.137)%1;x=118+(i*31)%74+4*math.sin(i+q*6);y=lp(276,424,q**1.4);x=lp(x,150,cl((q-.55)/.45)**1.5);cv2.line(im,(int(x),int(y-14)),(int(x),int(y)),(150,214,246),3);staph(im,x,y,5+(i%2),al=1 if q<.9 else .5)
    return im
# ------------------------------------------------ weak defences
def _tis():a,_,_=cells(H,W,44,34,hx('24103c 361a56 4e2874 6a3c94 8a5cb4 b08ad4'),(20,8,34),seed=5,nuc=(9,6,[(30,12,60),(70,36,120),(120,80,180)],.85));return a
TIS=_tis()
def weak(t,k):
    im=TIS.copy();r=np.random.default_rng(3)
    for i in range(3):
        x,y=((78,190),(214,236),(120,330))[i];g=1-ss(k,.05+i*.12,.65+i*.1)*.8;sh=.92*(1-.22*(1-g));shadow(im,x+7,y+10,42*sh,38*sh,.7);q=dict(WB[i]);gr=(q['im']@np.array([.3,.59,.11]))[...,None];q['im']=dclip(q['im']*g+gr*(1-g)*.62);st(im,q,x,y,sh)
        for dx,dy in((-13,-5),(3,-11),(13,5)):cv2.ellipse(im,(int(x+dx*sh),int(y+dy*sh)),(int(11*sh),int(8*sh)),30,0,360,(48,24,92),-1);cv2.ellipse(im,(int(x+dx*sh)-1,int(y+dy*sh)-1),(int(8*sh),int(6*sh)),30,0,360,(118,84,176) if g>.5 else (104,96,120),-1)
    for i in range(46):
        x,y=r.uniform(10,290),r.uniform(120,410);q=ss(k,i/46*.6,i/46*.6+.3);a=r.uniform(0,6.28)
        if q>0:staph(im,lp(x+170*math.cos(a),x,q)+2*math.sin(t*4+i),lp(y+170*math.sin(a),y,q)+2*math.cos(t*3.6+i),(6,8,9)[i%3])
    return im
def blister(im,x,y,rx,ry,t,k=1.):
    rx*=k;ry*=k
    if rx<3:return
    y0,y1,x0,x1=int(max(0,y-ry*1.7)),int(min(H,y+ry*1.7)),int(max(0,x-rx*1.7)),int(min(W,x+rx*1.7));yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);u,v=(xx-x)/rx,(yy-y)/ry;r=np.hypot(u,v);w=im[y0:y1,x0:x1];T=TL[y0:y1,x0:x1]
    a=(np.clip((1.6-r)/.6,0,1)*.42)[...,None]*((r<1.6)&(r>=1))[...,None];w[:]=dclip(w*(1-a)+np.array([214,74,66])*a);n=np.sqrt(np.clip(1-r*r,0,1));L=np.clip(-.48*u-.60*v+.64*n,0,1);k_=r<1;z=np.clip(.42+.42*L-.10*n+.25*np.clip(v,0,1)*r,0,.99);p=hx('9a5a2c c08a4a dcb470 f0d69a fcefc8 ffffff');c=p[np.clip(np.floor(z*6+(T-.5)*.8),0,5).astype(int)];w[k_]=dclip(w[k_]*.28+c[k_]*.72);o=(r<1.0)&(r>1-1.6/rx);w[o]=(140,62,40);h=np.hypot((u+.36)/.24,(v+.42)/.15)<1;w[h]=(255,255,250);h=np.hypot((u-.46)/.09,(v-.42)/.07)<1;w[h]=(255,250,226)
# ------------------------------------------------ score, cards
def hud(v,t,val,x=16,y=24):
    w,h=238,36;v[y+4:y+h+4,x+4:x+w+4]=dclip(v[y+4:y+h+4,x+4:x+w+4]*.35);v[y-2:y+h+2,x-2:x+w+2]=(16,10,34);v[y:y+h,x:x+w]=(34,24,74);v[y:y+2,x:x+w]=(150,130,230);txt(v,(x+8,y+h//2+1),'ON TARGET',VT(32),(236,230,255),'lm')
    n=8;f=val*n
    for i in range(n):
        xx=x+134+i*12.4;xx=int(xx);v[y+9:y+h-9,xx:xx+10]=(66,54,110)
        q=cl(f-i)
        if q>0:v[y+9:y+h-9,xx:xx+max(2,int(10*q))]=(60,214,140) if val>.5 else (255,190,60)
def checklist(v,t,rows,x=20,y=22):
    """rows: [(time,text)] a growing list, nothing crossed out"""
    n=sum(1 for a,_ in rows if t>=a);w=230;h=34+24*n;v[y+4:y+h+4,x+4:x+w+4]=dclip(v[y+4:y+h+4,x+4:x+w+4]*.4);v[y-2:y+h+2,x-2:x+w+2]=(24,18,40);v[y:y+h,x:x+w]=(250,244,226);v[y:y+26,x:x+w]=(44,112,214);txt(v,(x+w//2,y+14),'SWALLOW ONE IF',VT(32),(255,252,240),'mm')
    for i,(a,s) in enumerate(rows):
        if t>=a:
            yy=y+43+24*i;tick(v,x+20,yy-1,t-a,.55);
            if t>a+.05:txt(v,(x+42,yy),s,VT(32),(30,22,50),'lm')
def days(v,k,x=15,y=26):
    w,h=240,100;v[y+5:y+h+5,x+5:x+w+5]=dclip(v[y+5:y+h+5,x+5:x+w+5]*.4);v[y-2:y+h+2,x-2:x+w+2]=(24,20,44);v[y:y+h,x:x+w]=(250,244,226);v[y:y+24,x:x+w]=(44,112,214);txt(v,(x+w//2,y+13),'7 TO 10 DAYS',VT(32),(255,252,240),'mm')
    for i in range(10):
        cx,cy=x+7+(i%5)*46,y+29+(i//5)*35;on=i<k;g=i>=6;v[cy:cy+32,cx:cx+42]=(24,120,76) if g else (110,100,120);v[cy+2:cy+30,cx+2:cx+40]=((120,226,166) if g else (255,222,130)) if on else ((206,232,212) if g else (232,222,204));txt(v,(cx+22,cy+17),str(i+1),VT(32),(30,24,50) if on else (150,146,150),'mm')
def tubep(im,x,y,s=1.,rot=0.,sq=0):st(im,TU['s' if sq else 't'],x,y,s,rot=rot,line=INK)
def therm(v,x,y,q):
    """thermometer with a tick, no number"""
    k=ss(q,0,.14);w,h=64,120;yy=int(lp(-130,y,k));
    if yy<0:return
    v[yy+4:yy+h+4,x+4:x+w+4]=dclip(v[yy+4:yy+h+4,x+4:x+w+4]*.45);v[yy-2:yy+h+2,x-2:x+w+2]=(24,18,40);v[yy:yy+h,x:x+w]=(250,244,226);cx=x+22
    for r,c in((9,(24,18,40)),(7,(214,232,244))):cv2.line(v,(cx,yy+18),(cx,yy+88),c,2*r)
    cv2.circle(v,(cx,yy+94),14,(24,18,40),-1);cv2.circle(v,(cx,yy+94),12,(214,232,244),-1);cv2.circle(v,(cx,yy+94),9,(226,48,60),-1);cv2.line(v,(cx,yy+94),(cx,yy+66),(226,48,60),6);cv2.circle(v,(cx-3,yy+91),2,(255,190,180),-1)
    for i in range(6):cv2.line(v,(cx+10,yy+20+i*11),(cx+15,yy+20+i*11),(60,50,80),1)
    tick(v,x+47,yy+34,q-.3,.8)
