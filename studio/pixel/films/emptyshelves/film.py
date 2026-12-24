import sys;sys.path.insert(0,'/home/claude/px/vid/emptyshelves')
from kit import *
import functools
ME='/home/claude/px/vid/emptyshelves/'
C,DUR=cues('emptyshelves',dict(why=('so why',0,-.06),two=('shes two',0,-.10),every1=('and everyone',0,-.04),healthy=('healthy',0,-.05),visit=('visit the',0,-.10),where=('where blood',0,-.06),fac=('a factory',0,-.10),turn=('turning out',0,0),dayn=('day and',0,-.05),each=('and every',0,-.08),needs=('needs iron',0,-.02),hold=('to hold',0,0),now=('now watch',0,-.10),m1=('milk',1,-.02),m2=('milk',2,-.02),m3=('more milk',0,-.02),hard=('hardly any',0,-.02),dinner=('by dinner',0,-.10),full=('full',0,-.05),meat=('so the',0,-.06),back=('go back',0,-.10),live=('for a',0,-.10),lives=('lives off',0,-.05),bare0=('then the',0,-.06),bare=('bare',0,-.05),cells=('the cells',0,-.10),small=('small',0,-.10),pale=('pale',1,-.06),does=('so does',0,-.10),tired=('tired',0,-.32),cranky=('cranky',0,-.10),chew=('and chewing',0,-.08),multi=('a multivitamin',0,-.10),notn=('not enough',0,-.05),cut=('cut the',0,-.10),half=('to half',0,-.02),food=('food first',0,-.10),give=('and give',0,-.05),dose=('doze by',0,-.12),once=('once a',0,-.10),juice=('with a',0,-.04),weeks=('weeks later',0,-.04),cheeks=('her cheeks',0,-.10),count=('and her',0,-.06),normal=('normal',0,-.05),dont=('dont stop',0,-.10),still=('the shelves',1,-.05),least=('at least',0,-.06),check=('then check',0,-.10),bfull=('her bottle',0,-.10),bempty=('her shelves',0,-.06)),tail=1.25)
LOOP=C['bempty']+1.05
CUTS=['two','visit','where','fac','each','now','dinner','live','cells','does','tired','multi','cut','food','give','dose','once','weeks','cheeks','dont','check','bfull',LOOP]
L_=lambda n:pickle.load(open(ME+'a/%s.pkl'%n,'rb'))
CLOSE={**L_('g_close'),**L_('g_cup')};MED=L_('g_med');FACE=L_('g_face');STA=L_('g_stand')['a'];MUM=L_('mum');RM_=L_('room');FA=L_('fac');BIG=L_('big');DO=L_('dock');SP=L_('spong');PR=L_('prop');HAN=L_('hand')
CW,CH=400,560
sin,pi=math.sin,math.pi
GOLD=(255,206,84);RUST=(214,92,48);CRM=(246,241,226);REDL=(226,52,60);MINT=(40,170,140);BLUE=(74,136,232)
TB_=np.tile(B8+.5,(130,130))
BV=TB_[:VH,:VW]
# ------------------------------------------------ tools
def cam(im,cx,cy,z,shk=(0,0)):
    h,w=im.shape[:2];ww,hh=VW/z,VH/z;cx=cl(cx+shk[0],ww/2,w-ww/2);cy=cl(cy+shk[1],hh/2,h-hh/2);A=np.float32([[1/z,0,cx-ww/2],[0,1/z,cy-hh/2]]);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:((x-cx)*z+VW/2,(y-cy)*z+VH/2))
def blit(im,q,x,y,a=None,m=None,al=1.):
    a=q['im'] if a is None else a;m=q['m'] if m is None else m;x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];y0,y1,x0,x1=max(0,y),min(H_,y+h),max(0,x),min(W_,x+w)
    if y0>=y1 or x0>=x1:return
    u=(slice(y0-y,y1-y),slice(x0-x,x1-x));k=m[u]
    if al<1:k=k&(TB_[:k.shape[0],:k.shape[1]]<al)
    im[y0:y1,x0:x1][k]=a[u][k]
def zoomq(q,s,a=None):
    a=q['im'] if a is None else a;h,w=q['m'].shape;d=(max(1,int(w*s)),max(1,int(h*s)));return dict(im=cv2.resize(a,d,interpolation=0),m=cv2.resize(q['m'].astype(np.uint8),d,interpolation=0)>0)
def glow(v,x,y,R,col,al=.7):
    R=int(R);y0,y1,x0,x1=max(0,int(y)-R),min(v.shape[0],int(y)+R),max(0,int(x)-R),min(v.shape[1],int(x)+R)
    if y0>=y1 or x0>=x1:return
    Y,X=np.mgrid[y0:y1,x0:x1];d=np.hypot(X-x,Y-y)/R;b=TB_[y0%8:y0%8+y1-y0,x0%8:x0%8+x1-x0];l=np.floor(np.clip(1-d,0,1)**1.4*al*8+b)/8;q=v[y0:y1,x0:x1];q[:]=np.clip(q*(1-.30*l[...,None])+l[...,None]*np.array(col)*.62,0,255).astype(np.uint8)
def shadow(im,x,y,rx,ry,al=.45):
    x,y,rx,ry=int(x),int(y),max(2,int(rx)),max(2,int(ry));y0,y1,x0,x1=max(0,y-ry),min(im.shape[0],y+ry),max(0,x-rx),min(im.shape[1],x+rx)
    if y0>=y1 or x0>=x1:return
    Y,X=np.mgrid[y0:y1,x0:x1];k=((X-x)/rx)**2+((Y-y)/ry)**2<1-.45*TB_[y0:y1,x0:x1];q=im[y0:y1,x0:x1];q[k]=(q[k]*(1-al)).astype(np.uint8)
def dith(v,p):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(TB_[:h,:w]-.5)*.85),0,len(p)-1).astype(int)]
MILKP=hx('8c9cc4 b4c0dc d6deee eef2f8 fbfcfe ffffff');GLP=hx('24487e 3a669e 5a8cbe 86b4d8 b8d8ee ecf8ff')
def blinkk(t,p=3.1,o=0.):return (t+o)%p<.13
# ------------------------------------------------ her
HYB={}
def girl(q,pale=0.,level=None,t=0.):
    """rosy / pale mix: colour drains from the forehead down; level = how full the bottle is"""
    a=q['im'].copy();h,w=q['m'].shape
    if pale>0:
        d=np.clip((8.1-q['hy'].astype(np.float32))/2.4,0,1);k=q['sk']&(d*.75+.25*TB_[:h,:w]<pale*1.02);a[k]=q['pa'][k]
    if level is not None and 'gl' in q:
        g=q['gl'];wy=q['wy'].astype(np.float32);id_=id(q)
        if id_ not in HYB:HYB[id_]=np.sort(wy[g][::7])
        s=HYB[id_];L=s[int(cl(level)*(len(s)-1))]+.05*sin(t*9);lum=(q['im']@np.array([.3,.59,.11]))/255.;m=g&(wy<L);a[m]=dith(lum*1.06,MILKP)[m];m=g&(wy>=L);a[m]=dith(lum*.86,GLP)[m]
        ln=g&(np.abs(wy-L)<.035);a[ln]=(255,255,255);ln=g&(wy>L+.035)&(wy<L+.10);a[ln]=(170,200,232)
        ay=q['ay'].astype(np.float32);an=q['ang'].astype(np.float32);tk=g&(np.abs(((ay-1.2)/.30)%1-.5)>.44)&(np.abs(an-1.9)<.22)&(ay>1.25)&(ay<3.3);a[tk]=(60,110,190)
        r=np.random.default_rng(6);ys,xs=np.nonzero(g&(wy<L-.12))
        if len(ys)>50:
            for i in range(9):
                j=int((r.random()+t*r.uniform(.2,.5))%1*(len(ys)-1));y,x=ys[-j],xs[-j];cv2.circle(a,(int(x),int(y)),1+i%2,(206,218,238),1)
        hl=g&(np.abs(an+2.2)<.10);a[hl]=np.clip(a[hl].astype(int)+26,0,255)
    return a
def med(im,k,x=90,y=60,pale=1.,br=0,t=0.):
    q=MED[k];blit(im,q,x+q['o'][0],y+q['o'][1]+br,girl(q,pale))
def rnd(z=1.7,cx=215,cy=150):
    return None
_bg=RM_['bg'];_z=cv2.resize(_bg[20:350,110:390],(476,561),interpolation=0)
_f=cv2.blur(_z,(9,9)).astype(float);_n=np.floor((_f+ (np.tile(B8,(71,60))[:561,:476,None])*30)/20)*20;SOFT=np.clip(_n*.94,0,255).astype(np.uint8)[:560,:]
def closeup(t,k,pale,level=None,dx=0,dy=0,bgx=40):
    im=SOFT[:,bgx:bgx+380].copy();q=CLOSE[k];blit(im,q,q['o'][0]+dx,q['o'][1]+dy+40,girl(q,pale,level,t));return im
MOTES=np.random.default_rng(3).uniform(0,1,(22,4))
def motes(im,t,col=(255,250,220)):
    h,w=im.shape[:2]
    for a,b,c,d in MOTES:im[int((b*h-t*(6+10*c))%h),int((a*w+t*(4+8*d)+6*sin(t+a*9))%w)]=col
def kitchen(t,k,pale=1.,mum=None,mx=-34,my=44,items=(),night=0.,tdy=0,gx=90,pre=None):
    im=_bg.copy()
    if night:
        im=np.clip(im*(np.array([.62,.60,.86])),0,255).astype(np.uint8);w=im[96:240,254:376];
    glow(im,318,130,120,(255,240,190) if not night else (60,80,190),.45)
    b=1 if sin(t*2.4)>.2 else 0
    if mum:
        n=mum+('b' if blinkk(t,3.4,1.) else '');q=MUM[n];blit(im,q,mx+q['o'][0],my+q['o'][1]+(1 if sin(t*1.7)>0 else 0))
    if k:med(im,k,gx,60,pale,b if k not in('p0','p1') else 0,t)
    if pre:pre(im)
    tb=RM_['tb'];ys=88;blit(im,tb,0,278+tdy);im[508:560]=im[430:482]
    for f in items:f(im)
    motes(im,t);return im
# standing bottle with a live level
def bottle(im,x,y,frac,t,small=True,marks=False):
    q=PR['botS' if small else 'bot'];h,w=q['m'].shape;a=q['im'].copy();g=q['nm']=='gl';Y=q['Y'].astype(np.float32);L=1.72*frac+.012*sin(t*7);lum=(a@np.array([.3,.59,.11]))/255.;e=q['e'];xx=np.arange(w)[None]-w/2;Yl=Y+.03*(1-(xx/(w/2))**2)*-1
    m=g&(Yl<L);a[m]=dith(lum*1.02-.05,MILKP)[m];m=g&(Yl>=L);a[m]=dith(lum*.80,GLP)[m];ln=g&(np.abs(Yl-L)<.022);a[ln]=(255,255,255);a[e&g]=(24,18,40);x0,y0=int(x-w/2),int(y-h);shadow(im,x+w*.12,y-3,w*.62,7);blit(im,q,x0,y0,a)
    return (lambda Yv:y0+np.interp(-Yv,-Y[:,w//2][np.isfinite(Y[:,w//2])],np.arange(h)[np.isfinite(Y[:,w//2])])),x0,w
def prop(im,n,x,y,s=1.,sh=True):
    q=PR[n];h,w=q['m'].shape
    if s!=1:q=zoomq(q,s);h,w=q['m'].shape
    if sh:shadow(im,x+w*.10,y-3,w*.58,6)
    blit(im,q,x-w/2,y-h);return x-w/2,y-h,w,h
# ------------------------------------------------ red cells
RP=hx('30040c 5a0a16 8e141e ba2a2c dc4a3c f27658 fca888 ffdcc8');PP_=hx('5c3a48 865c66 b0848a d0a8a8 e6c8c4 f4e2dc fcf4ee ffffff')
@functools.lru_cache(700)
def rbc(r,tilt=0.,a=0.,pale=0.):
    n=int(2*r+5);y,x=np.mgrid[0:n,0:n]-(n-1)/2.;x=x/r;y=y/r;c,s=math.cos(a),math.sin(a);u=c*x+s*y;f=math.sqrt(1-.86*tilt*tilt);v=(-s*x+c*y)/f;rr=np.hypot(u,v);m=rr<1;hg=lambda q:np.sqrt(np.clip(1-q*q,0,1))*(.34+.9*np.clip(q,0,1)**2);e=.02;g=(hg(rr+e)-hg(rr-e))/(2*e);nx=-g*u/(rr+1e-6);ny=-g*v/(rr+1e-6)*f;nx,ny=c*nx-s*ny,s*nx+c*ny;l=np.clip((-.48*nx-.60*ny+.75)/np.sqrt(1+nx*nx+ny*ny),0,1);pal=RP*(1-.55*pale)+PP_*.55*pale;im=dith(.10+.80*l,pal)
    if pale>0:
        w=np.clip((.42+.40*pale-rr)/.22,0,1)*pale;k=m&(w>TB_[:n,:n]*.95);im[k]=dith(.30+.62*l,PP_)[k]
    h=np.hypot(x+.48,y+.50)<.10;im[h&m]=(255,236,226);ed=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));im[ed]=(24,4,14);return dict(im=im.astype(np.uint8),m=m)
def cell(im,x,y,r,tilt,a,pale=0.):q=rbc(int(r),round(cl(tilt)*8)/8,round((a%(2*pi))*8/pi)*pi/8,round(cl(pale)*6)/6);h,w=q['m'].shape;blit(im,q,x-w/2,y-h/2)
# ------------------------------------------------ factory
SL=FA['slots'];NB=len(SL)
_y,_x=np.mgrid[0:560,0:360].astype(float)
def light(im,k=1.,lamps=((205,58),)):
    pass
def _lm(x0,y0,w=.62,amb=.50):
    d=(_y-y0);c=np.clip(1-np.abs(_x-x0)/(26+np.maximum(d,0)*w),0,1)*(d>-6);return amb+(1.12-amb)*np.clip(c**.8*np.exp(-np.maximum(d,0)/620),0,1)
LMF=_lm(212,66,.70,.46);LMP=_lm(66,150,.5,.0)*.55;LMF=np.clip(LMF+LMP*.55,0,1.15)
_t=np.floor((LMF+ (np.tile(B8,(71,46))[:560,:360])*.10)*9)/9
FLIT=np.clip(FA['bg']*(_t[...,None]*np.array([1.06,.98,.90])+np.array([0,.0,.06])),0,255).astype(np.uint8)
BLIT=np.clip(FA['belt']['im']*(_t[...,None]*np.array([1.06,.98,.92])),0,255).astype(np.uint8)
BTOP=FA['belt']['top'];BXX=FA['belt']['X'][...,0].astype(np.float32)
def factory(t,nb,pale=0.,small=0.,speed=34.,drop=None,rate=1.,dim=1.,board=None,extra=None):
    """nb bricks on the shelves (float)"""
    im=FLIT.copy()
    if dim<1:im=np.clip(im*dim,0,255).astype(np.uint8)
    for i in range(int(math.ceil(nb))):
        x,y,j,r,c=SL[NB-1-i] if 0 else SL[i_ord[i]];f=1.
        if i==int(math.ceil(nb))-1 and nb%1:f=nb%1
        q=FA['bS'];h,w=q['m'].shape;blit(im,q,x-w/2,y-h/2-(1-f)*10)
    if extra:extra(im)
    k=BTOP&(np.mod(BXX*118-t*speed,22)<2);im[k]=(im[k]*.55).astype(np.uint8)
    n=9;sp=44.
    for i in range(n):
        x=78+((i*sp+t*speed)%(n*sp));y=389
        if x<104 and 0:continue
        R=15*(1-.36*small);shadow(im,x+3,y+7,R,4,.4);cell(im,x,y-1-R*.25,R,.62+.10*sin(i*2.1),i*.5,pale)
    pq=FA['press'];pu=(t*1.6*rate)%1;b=int(round(2.4*max(0,sin(pu*2*pi)))) if rate else 0;blit(im,pq,pq['o'][0],pq['o'][1]+b)
    a=t*2.2*rate;cx,cy=64,336+b;cv2.line(im,(cx,cy),(int(cx+10*math.cos(a)),int(cy+10*sin(a))),(180,30,30),2)
    if pu<.35 and rate:
        for i in range(4):cv2.circle(im,(int(28+i*4-8*pu*3),int(262-22*pu-i*5)),2+i%2,(170,180,220),1)
    if drop is not None:
        for q0 in drop:              # brick on its way from the shelf to the funnel
            d=t-q0
            if 0<d<.55:u=d/.55;x=lp(132,64,u);y=lp(232,236,u)-46*sin(pi*u);q=FA['bS'];h,w=q['m'].shape;blit(im,q,x-w/2,y-h/2)
    lampdraw(im,212,t)
    lx=212+2*sin(t*1.1);glow(im,lx,72,70,(255,226,150),.55);motes(im,t,(230,210,190))
    if board:board(im)
    return im
i_ord=sorted(range(NB),key=lambda i:(-SL[i][2],SL[i][3],SL[i][4]))      # fill bottom shelf first, lower layer first
def lampdraw(im,x,t):
    q=FA['lamp'];h,w=q['m'].shape;blit(im,q,x-w/2+2*sin(t*1.1),74-h+20)
# ------------------------------------------------ gauges
def hud(v,t,st,bl,t0,pulse=None):
    y=int(lp(-60,24,ss(t,t0,t0+.2)))
    if y<-50:return
    x,w,h=12,VW-24,50;v[max(0,y+3):y+h+3,x+3:x+w+3]=(4,4,14);v[max(0,y-1):y+h+1,x-1:x+w+1]=(10,8,24)
    if y<0:return
    v[y:y+h,x:x+w]=(26,28,66);v[y:y+2,x:x+w]=(92,110,190);v[y+25,x+4:x+w-4]=(48,54,110)
    for j,(n,f,col) in enumerate((('IRON STORES',st,(214,92,48)),('BLOOD',bl,(232,50,58)))):
        yy=y+13+j*24;low=f<.3;txt(v,(x+7,yy+1),n,VT(32),(255,170,150) if low else CRM,'lm');N=8;x0=x+158
        for i in range(N):
            X=x0+i*10;fi=cl(f*N-i)
            if j==0:
                v[yy-6:yy+7,X-3:X+6]=(12,10,28);v[yy-5:yy+6,X-2:X+5]=(52,48,92)
                if fi>.05:hh=max(1,int(11*fi));v[yy+6-hh:yy+6,X-2:X+5]=col;v[yy+6-hh:yy+7-hh,X-2:X+5]=(255,170,120)
            else:
                cv2.circle(v,(X+1,yy),5,(12,10,28),-1);cv2.circle(v,(X+1,yy),4,(58,40,80),-1)
                if fi>.05:cv2.circle(v,(X+1,yy),max(1,int(round(4*fi))),col,-1);v[yy-2:yy,X-1:X+1]=(255,176,160)
def bubble(v,x,y,s,q,side=-1):
    if q<=0:return
    k=ss(q,0,.14)*(1+.12*sin(min(q,.4)*16)*math.exp(-q*9));w=len(s)*14+18;h=36;w2,h2=int(w*k/2),int(h*k/2)
    if w2<8:return
    tx=x+side*w2*.55;T_=np.array([(tx-7*side,y+h2-3),(tx+5*side,y+h2-3),(tx+side*14,y+h2+13)],np.int32)
    for e,c in((3,(22,20,40)),(0,(255,255,255))):
        cv2.rectangle(v,(int(x-w2+6-e),int(y-h2-e)),(int(x+w2-6+e),int(y+h2+e)),c,-1);cv2.rectangle(v,(int(x-w2-e),int(y-h2+6-e)),(int(x+w2+e),int(y+h2-6+e)),c,-1);cv2.fillPoly(v,[T_],c)
        if e:cv2.polylines(v,[T_],True,c,5)
    if k>.8:txt(v,(int(x),int(y)+1),s,VT(32),(28,30,60),'mm')
# ------------------------------------------------ scenes
def hook(t):
    """she tips the huge bottle; the white level drops, the pink leaves her cheeks"""
    k='c0' if t<.22 else 'c1' if t<.32 else 'c2' if t<.42 else 'c3b' if .62<t<.78 or blinkk(t,1.7,.1) else 'c3'
    if t>C['why']+.35:k='c2' if t<C['why']+.55 or blinkk(t,1.9,.55) and 0 else 'c1'
    lv=lp(.97,.26,ss(t,.30,2.7));pl=ss(t,.75,2.6);im=closeup(t,k,pl,lv,dy=int(1.6*sin(t*8)) if .4<t<C['why']+.3 else 0);motes(im,t)
    v,p=cam(im,*keys(t,[(0,(186,316,1.0)),(.5,(180,312,1.03)),(1.8,(196,312,1.14)),(C['two'],(214,330,1.42))]),shk=(0,2.4*sin(t*44)*math.exp(-abs(t-.36)*7)))
    LB(v,t,.04,C['why']-.04,'A LITRE OF MILK','EVERY DAY',None,BLUE);LB(v,t,C['why'],C['two']-.03,'SO WHY IS SHE','SO PALE?',None,REDL);return v
def s_two(t):
    a=C['two'];h=C['healthy'];im=kitchen(t,'nb' if blinkk(t,2.3) else 'n',1.,'p',items=(lambda im:bottle(im,132,442,.42,t),))
    v,p=cam(im,*keys(t,[(a,(236,282,1.36)),(C['every1'],(222,276,1.22)),(C['visit'],(196,258,1.08))]))
    for i,(x,y,s) in enumerate(((186,44,'HEALTHY!'),(200,92,'HEALTHY!'))):bubble(v,x,y,s,t-C['every1']-.10-.42*i,1)
    LB(v,t,a+.02,C['every1']-.04,'SHE IS 2','',None,GOLD);LB(v,t,C['every1'],h+.0,'EVERYONE TELLS','HER MOTHER',None,GOLD)
    if t>h+.04:card(v,t-h-.04,'MILK IS','HEALTHY',340)
    return v
GH=hx('060a26 0c1a4a 16387c 2264ac 4a9ede a4e0fa')
def s_body(t):
    a=C['visit'];q=t-a;im=np.zeros((520,300,3),np.uint8);yy,xx=np.mgrid[0:520,0:300];im[:]=dith(.24+.16*np.exp(-(((xx-150)/90.)**2+((yy-300)/150.)**2))+.05*((yy//2%4)==0),hx('04061a 080c2a 0e143c 161e54 202c70'))
    b=STA;h,w=b['m'].shape;ox,oy=b['o'];lum=(b['im']@np.array([.3,.59,.11]))/255.;m=b['m'];ed=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);k=ss(q,.0,.22);al=1-k;g=dith(lum*.62+.12,GH);x=np.where(((TB_[:h,:w]<k)[...,None]),g,b['pa']).astype(np.uint8);x[ed]=(150,226,255);blit(im,b,ox,oy,x)
    f=STA['fem'];pu=.75+.25*sin(t*7)
    if q>.08:
        for fx in(b['mid'][0],):glow(im,fx,b['mid'][1],50,(255,170,90),.8*pu)
        im[f['m']]=f['im'][f['m']]
    mx,my=b['mid'];z=keys(t,[(a,(150,270,1.0)),(a+.30,(156,285,1.10)),(C['where']+.05,(mx,my,5.2))]);v,p=cam(im,*z);LB(v,t,a+.02,C['where']-.03,'THE MARROW','INSIDE HER BONES',None,GOLD);return v
def redflow(im,t,n,sp,r0,r1,seed=1,pale=0.,m=None):
    r=np.random.default_rng(seed);h,w=im.shape[:2]
    for i in range(n):
        R=r.uniform(r0,r1);x=(r.uniform(0,w+80)+t*sp*r.uniform(.7,1.3))%(w+80)-40;y=r.uniform(0,h)+10*sin(t*1.3+i);cell(im,x,y,R,.5+.45*sin(t*1.4+i*1.9),t*.6+i,pale)
_sm=noise(560,360,40,3);SPB=ramp(np.clip(.26+.30*_sm+.12*noise(560,360,9,4),0,.99) if _sm.shape==(560,360) else np.full((560,360),.3),hx('1c0208 38060e 5c0c16 84141e a82028'),.9) if 0 else None
def s_bone(t):
    a=C['where'];im=np.zeros((560,360,3),np.uint8);im[:]=REDBG;redflow(im,t,46,16,11,17,5);k=SP['m'];im[k]=SP['im'][k];v,p=cam(im,*keys(t,[(a,(180,280,1.02)),(C['fac'],(196,300,1.75))]));LB(v,t,a+.02,C['fac']-.03,'WHERE BLOOD','IS MADE',None,REDL);return v
_n1=np.stack([np.zeros(1)])
def _rb():
    r=np.random.default_rng(3);n=cv2.resize(r.random((15,10)).astype(np.float32),(360,560),interpolation=cv2.INTER_CUBIC);m=cv2.resize(r.random((70,45)).astype(np.float32),(360,560),interpolation=cv2.INTER_CUBIC);return dith(np.clip(.14+.36*n+.16*m,0,.99),hx('200208 3c0610 600c1a 861624 a82630'))
REDBG=_rb().astype(np.uint8)
def s_fac(t):
    a=C['fac'];dr=[a+.25+i*.62 for i in range(5)];im=factory(t,NB,drop=dr)
    v,p=cam(im,*keys(t,[(a,(196,150,1.42)),(C['turn']+.1,(150,300,1.16)),(C['each'],(188,330,1.34))]))
    LB(v,t,a+.02,C['turn']-.02,'A FACTORY','',None,GOLD);LB(v,t,C['turn'],C['dayn']-.03,'MAKING RED CELLS','',None,REDL);LB(v,t,C['dayn'],C['each']-.03,'DAY AND NIGHT','',None,GOLD);return v
SLOT4=[(-.34,-.30),(.36,-.26),(-.30,.36),(.34,.34)]
def s_cell(t):
    a=C['each'];q=t-a;im=REDBG[:, :].copy();redflow(im,t,16,22,10,18,9);cx,cy=180,262;R=96;dy=4*sin(t*1.8);glow(im,cx,cy,170,(255,120,90),.35);cell(im,cx,cy+dy,R*lp(.80,1,ss(q,0,.25)),.10,.3)
    for i,(u,w) in enumerate(SLOT4):
        d=t-C['needs']-.10*i+.25;x,y=cx+u*R*1.18,cy+dy+w*R*1.18
        cv2.circle(im,(int(x),int(y)),21,(132,18,30),-1);cv2.circle(im,(int(x),int(y)),21,(250,150,120),1)
        if d>0:
            k=ss(d,0,.28);s=zoomq(FA['bM'],lp(1.7,.62,k));h,wd=s['m'].shape;yy=lp(y-150,y,k);glow(im,x,yy,30,(255,150,80),.5+.2*sin(t*6+i));blit(im,s,x-wd/2,yy-h/2)
        e=t-C['hold']-.05-.11*i
        if e>0:k=ss(e,0,.34);sx=-1 if u<0 else 1;ang=math.atan2(w,u);X=lp(cx+math.cos(ang)*230,x+math.cos(ang)*30,k);Y=lp(cy+sin(ang)*230,y+sin(ang)*30,k)+1.5*sin(t*7+i);mol(im,X,Y,OX,11,ang+1.57+.2*sin(t*5))
    v,p=cam(im,*keys(t,[(a,(180,270,1.10)),(C['needs']+.2,(180,276,1.22)),(C['now'],(180,282,1.12))]));LB(v,t,a+.02,C['hold']-.03,'EVERY RED CELL','NEEDS IRON',None,RUST);LB(v,t,C['hold'],C['now']-.03,'TO HOLD','THE OXYGEN',None,BLUE);return v
_ld=np.clip(1.05-np.hypot((_x-180)/210,(_y-300)/300)*.62,.40,1.1);_ld=np.floor((_ld+np.tile(B8,(71,46))[:560,:360]*.10)*9)/9
DLIT=np.clip(DO['bg']*(_ld[...,None]*np.array([1.04,.98,.96])),0,255).astype(np.uint8)
def s_dock(t):
    a=C['now'];im=DLIT.copy();op=ss(t,a+.20,a+.75);M1,M2,M3=C['m1'],C['m2'],C['m3']
    # morning light behind the open door, then the shutter rolling up
    x0,x1,y0,y1=97,263,176,420
    q=DO['sh'];h,w=q['m'].shape;ox,oy=q['o'];g=im[y0-2:y1,x0:x1];glow(im,180,300,130,(255,226,160),.75*op);r=int(op*(h-14));
    if r<h:blit(im,dict(m=q['m'][r:]),ox,oy,q['im'][r:],q['m'][r:])
    txt(im,(180,122),'DELIVERIES',VT(32),(255,240,214),'mm')
    def crate(t0,xe,ye,s=1.,frm=(180,330)):
        d=t-t0
        if d<0:return
        k=ss(d,0,.26);z=lp(.55,1.,k);c=zoomq(DO['cr'],z) if z<.99 else DO['cr'];hh,ww=c['m'].shape;x=lp(frm[0],xe,k);y=lp(frm[1],ye,k)-26*sin(pi*k)*(1-k*.3)+(3*sin(d*34)*math.exp(-d*9) if d>.2 else 0);shadow(im,x+6,y+hh/2-4,ww*.55,9);blit(im,c,x-ww/2,y-hh/2)
    crate(M1-.20,120,418);crate(M2-.20,232,438);crate(M3-.16,172,322)
    hd=C['hard']
    if t>hd:
        im=np.clip(im*lp(1,.50,ss(t,hd,hd+.3)),0,255).astype(np.uint8)
        # everything holds; one small brick rolls out
        d=t-hd;k=ss(d,0,.55);x=lp(180,196,k);y=lp(330,496,k)-34*abs(sin(d*9))*math.exp(-d*4.2);s=zoomq(FA['bM'],lp(.5,.95,k));h_,w_=s['m'].shape;shadow(im,x+3,y+20,30,6);glow(im,x,y,60,(255,150,80),.55);blit(im,s,x-w_/2,y-h_/2)
    motes(im,t);sk=sum(3*math.exp(-(t-m)*12)*sin((t-m)*60) for m in(M1,M2,M3) if t>m)
    v,p=cam(im,*keys(t,[(a,(180,230,1.10)),(M1-.1,(180,300,1.06)),(M3+.2,(180,318,1.04)),(hd+.1,(182,330,1.10)),(C['dinner'],(196,400,1.55))]),shk=(0,sk))
    LB(v,t,a+.02,M1-.05,'WATCH','THE DELIVERIES',None,GOLD,40 if 0 else 366)
    if t>M1-.02:
        LB(v,t,M1,M3-.02,'MILK. MILK.','',None,BLUE,96);LB(v,t,M3,hd-.03,'MORE MILK','',None,BLUE,96)
    LB(v,t,hd,C['dinner']-.03,'HARDLY ANY IRON','',tuple(int(q) for q in p(196,480)) if t>hd+.5 else None,RUST,60);return v
def belly(im,t,k,x=90,y=60):
    """her stomach drawn on her top, filled with milk"""
    if k<=0:return
    ox,oy=x+112,y+236;h,w=66,64;Y,X=np.mgrid[0:h,0:w].astype(float)/.74;P=np.array([(52,2),(50,14),(54,30),(52,46),(40,60),(26,62),(14,56)],float);Rr=np.array([5,7,17,18,15,10,6],float);q=bez(P,40);rr=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,7),Rr);D=np.min(np.hypot(X[...,None]-q[:,0],Y[...,None]-q[:,1])-rr,-1);ar=TB_[:h,:w]<k;b=im[oy:oy+h,ox:ox+w];b[(D<5)&ar]=(50,14,28)
    l=np.clip(.62-.012*(X-30)-.010*(Y-30),0,.99);m=(D<3.4)&ar;b[m]=dith(l,hx('7a2030 b04450 d8707a f09c9c fcc8c0'))[m];n=(D<-.6)&ar;b[n]=dith(l*.5,hx('4a0c1c 7a2030 a03a48'))[n];L=lp(70,20,k)+1.2*np.sin(X*.3+t*7);m=n&(Y>L);b[m]=dith(l+.22,MILKP)[m];e=n&(np.abs(Y-L)<1.1);b[e]=(255,255,255)
def s_dinner(t):
    a=C['dinner'];b=C['back'];F=C['full'];k='no' if t>F-.12 else 'n';k='nob' if k=='no' and blinkk(t,2.2) else k;sl=ss(t,b,b+.62)
    def pl(im):
        q=HAN['pl'];
        if t<b-.28:prop(im,'pl',205,452,1.)
        else:
            h=ss(t,b-.28,b-.02);x=123+sl*330;y=374-10*sin(pi*sl)
            if t<b-.02:prop(im,'pl',205,452,1.)
            if t>=b-.02:qq=zoomq(q,.80);blit(im,qq,x,y)
            else:pass
    im=kitchen(t,k,1.,'w',items=(lambda im:bottle(im,126,408,.04,t),pl),night=1,pre=lambda im:belly(im,t,ss(t,F-.20,F+.25)))
    v,p=cam(im,*keys(t,[(a,(222,300,1.10)),(F,(232,322,1.34)),(C['meat'],(214,330,1.20)),(C['live'],(214,322,1.12))]))
    LB(v,t,a+.02,F-.06,'BY DINNER','',None,GOLD,30);LB(v,t,F-.04,C['meat']-.03,'SHE IS FULL','OF MILK',None,BLUE,30);LB(v,t,C['meat'],C['live']-.03,'MEAT AND LENTILS','GO BACK',None,RUST,30);return v
S0=C['lives']-.05;S1=C['bare']-.05
def stores(t):
    if t<S0:return 1.
    if t<C['weeks']:return 1-ss(t,S0-.4,S1+.35) if t<S1 else 0.
    return lp(.0,.40,ss(t,C['weeks'],C['dont']+.4)) if t<C['still']+.2 else lp(.40,1.,ss(t,C['still']+.2,C['check']-.1))
def blood(t):
    if t<C['cells']:return 1.
    if t<C['weeks']:return lp(1.,.30,ss(t,C['cells'],C['does']+.2))
    return lp(.30,1.,ss(t,C['weeks'],C['normal']+.1))
def s_live(t):
    a=C['live'];n=NB*stores(t);im=factory(t,n,drop=[S0+i*.36 for i in range(6)],dim=lp(1,.80,ss(t,C['bare0'],C['bare'])),rate=lp(1.3,.55,ss(t,C['bare0'],C['cells'])),speed=30)
    if t>C['bare0']:
        r=np.random.default_rng(7);d=t-C['bare0']
        for i in range(26):x=r.uniform(112,322);y=[106,152,199,245][i%4]-2-14*d*r.uniform(.3,1);k=int(1+2*r.random());(d<1.2*r.uniform(.5,1)) and cv2.circle(im,(int(x),int(y)),k,(120,96,110),1)
    v,p=cam(im,*keys(t,[(a,(180,290,1.08)),(C['lives'],(186,250,1.14)),(C['bare'],(214,176,1.34)),(C['cells'],(214,176,1.44))]))
    hud(v,t,stores(t),1.,a-.12);LB(v,t,C['lives']-.35,C['bare0']-.03,'LIVING OFF','ITS STORES',None,RUST);LB(v,t,C['bare0'],C['cells']-.03,'NOW THE SHELVES','ARE BARE',None,REDL);return v
_lb=np.clip(1.08-np.hypot((_x-170)/230,(_y-270)/330)*.66,.36,1.1);_lb=np.floor((_lb+np.tile(B8,(71,46))[:560,:360]*.10)*9)/9
GLIT=np.clip(BIG['bg']*(_lb[...,None]*np.array([1.04,.96,.92])),0,255).astype(np.uint8)
def s_cells(t):
    a=C['cells'];im=GLIT.copy();sp=74;k=BIG['top']&(np.mod(BIG['X'][...,0].astype(np.float32)*200-t*sp,36)<3);im[k]=(im[k]*.55).astype(np.uint8);gap=92;n=6;by=BIG['by']
    for i in range(-3,14):
        x=i*-gap+(t-a)*sp*1.35+250;           # later cells are smaller and paler
        g=cl((i)/3.);
        if -60<x<420:R=46*(1-.36*g);y=by-R*.62+1;shadow(im,x+6,by+4,R*.95,8,.5);cell(im,x,y,R,.42,.12*sin(i),g)
    glow(im,180,60,150,(255,220,150),.35);motes(im,t);v,p=cam(im,*keys(t,[(a,(196,286,1.10)),(C['small'],(170,286,1.24)),(C['does'],(166,288,1.36))]));hud(v,t,0.,blood(t),0);LB(v,t,a+.02,C['small']-.02,'THE CELLS','COME OUT',None,REDL);LB(v,t,C['small'],C['does']-.03,'SMALL','AND PALE',None,REDL);return v
def face(t,k,pale,z,dx=0,lab=None,warm=0.):
    im=SOFT[:,60:440].copy();q=FACE[k];blit(im,q,36+q['o'][0]+dx,30+q['o'][1]+(1 if sin(t*2.2)>.2 else 0),girl(q,pale))
    if warm:glow(im,70,80,170,(255,226,150),warm)
    motes(im,t);return cam(im,*z)
def s_does(t):
    a=C['does'];v,p=face(t,'tb' if blinkk(t,1.1,.35) else 't',1.,keys(t,[(a,(182,322,1.06)),(C['tired'],(182,346,1.20))]));hud(v,t,0.,blood(t),0);LB(v,t,a+.02,C['tired']-.02,'AND SO IS SHE','',None,REDL,86);return v
def s_signs(t):
    k=('tb' if (t*1.0)%1>.55 else 't') if t<C['cranky'] else ('k' if (t*3)%2<1 else 'k2') if t<C['chew'] else ('p0' if (t*5)%2<1 else 'p1');ch=t>C['chew']
    def bits(im):
        if ch:
            r=np.random.default_rng(3)
            for i in range(9):x,y=236+r.uniform(-60,70),r.uniform(376,412);cv2.fillPoly(im,[np.array([(x+r.uniform(-5,5),y+r.uniform(-3,3)) for _ in range(4)],np.int32)],(240,236,220) if i%2 else (214,206,186))
    im=kitchen(t,k,1.,'u' if t<C['chew'] else 'w',items=(bits,))
    a=C['tired'];v,p=cam(im,*keys(t,[(a,(236,280,1.24)),(C['cranky'],(236,276,1.34)),(C['chew'],(236,284,1.46)),(C['multi'],(236,300,1.62))]))
    LB(v,t,a+.02,C['cranky']-.03,'TIRED','',None,GOLD);LB(v,t,C['cranky'],C['chew']-.03,'CRANKY','',None,GOLD);LB(v,t,C['chew'],C['multi']-.03,'CHEWING PAPER','',None,REDL);return v
def tabletop(t,night=0):
    im=SOFT[:,20:420].copy();tb=zoomq(RM_['tb'],1.35);blit(im,tb,-60,290);return im
def s_vit(t):
    a=C['multi'];im=tabletop(t);q=PR['vit'];h,w=q['m'].shape;x0,y0=200-w//2,430-h+int(-18*abs(sin(min(1,(t-a)*3)*pi))*math.exp(-(t-a)*5));shadow(im,206,426,92,12)
    b=im[y0:y0+h,x0:x0+w];cols=np.arange(w);sidew=(np.abs(cols-w/2)<w*.485);rg=np.zeros((h,w),bool);rg[66:h-8]=sidew[None];g=rg&~q['m'];b[g]=(b[g]*.55+np.array([214,232,246])*.42).astype(np.uint8);blit(im,q,x0,y0);b[66:h-8,int(w*.03):int(w*.03)+2]=(30,30,50);b[66:h-8,int(w*.965):int(w*.965)+2]=(30,30,50);b[74:h-40,int(w*.10):int(w*.10)+3]=(255,255,255)
    txt(im,(200,y0+148),'MULTI',VT(32),(30,60,140),'mm');txt(im,(200,y0+172),'VITAMIN',VT(32),(30,60,140),'mm')
    n=C['notn']
    if t>n-.1:      # what it holds against what she needs
        d=t-n+.1;k=ss(d,0,.25);s=zoomq(FA['bM'],.34);hh,ww=s['m'].shape;blit(im,s,116-ww/2,lp(300,436,k)-hh);glow(im,116,430,22,(255,150,80),.4)
    motes(im,t);v,p=cam(im,*keys(t,[(a,(200,330,1.06)),(n,(200,340,1.14)),(C['cut'],(192,352,1.24))]));hud(v,t,0.,.30,0);LB(v,t,a+.02,n-.04,'A MULTIVITAMIN?','',None,GOLD)
    LB(v,t,n,C['cut']-.03,'NOT ENOUGH','IRON',None,REDL)
    if t>n+.02:x,y=p(200,330);cross(v,t-n-.02,int(x)-72,int(y)-62,144,130)
    return v
def s_cut(t):
    a=C['cut'];h=C['half'];f=lp(1.,.5,ss(t,h-.05,h+.45));im=tabletop(t);fy,x0,w=bottle(im,262,470,f*.97,t,False)
    for Yv,s,on in((1.67,'1 L',1),(.835,'1/2 L',t>h)):
        y=int(fy(Yv));cv2.line(im,(x0-26,y),(x0+16,y),(20,24,50),4);cv2.line(im,(x0-26,y),(x0+16,y),(255,206,84) if on else (240,240,250),2);txt(im,(x0-32,y),s,VT(32),(255,255,255),'rm') if 0 else (cv2.rectangle(im,(x0-32-len(s)*13-6,y-13),(x0-28,y+13),(18,22,50),-1),txt(im,(x0-33,y+1),s,VT(32),(255,226,130) if on else (236,240,252),'rm'))
    motes(im,t);v,p=cam(im,*keys(t,[(a,(214,310,1.06)),(h,(214,316,1.12)),(C['food'],(214,316,1.20))]));
    if t<h+.05:b=card(v,.5,'MILK IS','HEALTHY',352);cross(v,t-a-.10,*b)
    else:LB(v,t,h+.05,C['food']-.03,'HALF A LITRE','AT MOST',None,MINT)
    return v
def s_food(t):
    a=C['food'];q=t-a;k='e0' if q<.26 or q>.80 else 'e1';im=kitchen(t,k,lp(1,.8,ss(q,0,1)),'p',items=(lambda im:prop(im,'pl',282,440,1.),));v,p=cam(im,*keys(t,[(a,(214,300,1.12)),(C['give'],(222,312,1.24))]));LB(v,t,a+.02,C['give']-.03,'FOOD FIRST','',None,MINT);return v
def s_give(t):
    a=C['give'];q=t-a;im=tabletop(t);qb=PR['irn'];x,y,w,h=prop(im,'irn',100,424,1.2);txt(im,(100,int(y+h*.70)),'IRON',VT(48) if 0 else VT(32),(150,44,16),'mm');k=ss(q,.05,.45);s=HAN['sy'];g=girl;blit(im,s,lp(420,140,k),176+3*sin(t*2.4));motes(im,t)
    if q>.45:
        X,Y=lp(420,140,k)+2,176+3*sin(t*2.4)+118;u=(q*1.7)%1;cv2.circle(im,(int(X),int(Y+6+u*u*60)),3,(60,16,8),-1);cv2.circle(im,(int(X),int(Y+6+u*u*60)),2,(232,124,52),-1)
    v,p=cam(im,*keys(t,[(a,(186,306,1.04)),(C['dose'],(170,306,1.16))]));hud(v,t,0.,.30,0);LB(v,t,a+.02,C['dose']-.03,'AND GIVE','REAL IRON',None,RUST);return v
def s_dose(t):
    a=C['dose'];q=t-a;im=_bg.copy();im[388:]=np.clip(im[388:]*.9,0,255);fl=im[470:];fl[:]=dith(np.full(fl.shape[:2],.55)+.08*((np.mgrid[0:fl.shape[0],0:400][1]//40+np.mgrid[0:fl.shape[0],0:400][0]//22)%2),hx('24407c 3a5ea8 5a86cc 86b0e4 b8d4f4')) if 0 else fl
    glow(im,318,130,120,(255,240,190),.45);prop(im,'sca',200,512,1.15);b=STA;blit(im,b,50+b['o'][0],22+b['o'][1]+(1 if sin(t*2.4)>.2 else 0),girl(b,.8))
    # dial on a post beside her
    cx,cy,R=88,236,44;im[cy:500,cx-5:cx+6]=(16,20,44);im[cy:500,cx-3:cx+4]=(80,196,152);im[cy:500,cx-3:cx-1]=(176,230,208)
    for r_,c in((R+4,(16,20,44)),(R+2,(44,166,126)),(R-3,(16,20,44)),(R-4,(250,250,244))):cv2.circle(im,(cx,cy),r_,c,-1)
    for i in range(13):an=math.radians(150+i*20);r1=R-8;r2=R-(16 if i%3==0 else 12);cv2.line(im,(int(cx+r1*math.cos(an)),int(cy+r1*sin(an))),(int(cx+r2*math.cos(an)),int(cy+r2*sin(an))),(40,50,90),1)
    k=ss(q,.02,.35);an=math.radians(150+k*112+9*sin(q*22)*math.exp(-q*5)*k);cv2.line(im,(cx,cy),(int(cx+(R-14)*math.cos(an)),int(cy+(R-14)*sin(an))),(214,44,48),3);cv2.circle(im,(cx,cy),4,(16,20,44),-1);txt(im,(cx,cy+22),'KG',VT(32),(40,50,90),'mm') if 0 else txt(im,(cx,cy+20),'KG',SK,(40,50,90),'mm')
    v,p=cam(im,*keys(t,[(a,(166,300,1.08)),(C['once'],(162,296,1.18))]));LB(v,t,a+.02,C['once']-.02,'DOSED','BY WEIGHT',None,MINT);return v
def s_once(t):
    a=C['once'];j=C['juice'];im=tabletop(t);k=ss(t,a,a+.5)       # one sun crosses the window once
    sx,sy=lp(100,290,k),200-80*sin(pi*(.15+.7*k));glow(im,sx,sy,80,(255,226,130),.8);[cv2.line(im,(int(sx+31*math.cos(i*pi/5+t)),int(sy+31*sin(i*pi/5+t))),(int(sx+39*math.cos(i*pi/5+t)),int(sy+39*sin(i*pi/5+t))),(255,206,72),4) for i in range(10)];cv2.circle(im,(int(sx),int(sy)),27,(120,60,6),-1);cv2.circle(im,(int(sx),int(sy)),25,(255,206,72),-1);cv2.circle(im,(int(sx)-6,int(sy)-6),12,(255,240,170),-1);txt(im,(int(sx)+1,int(sy)+1),'1',VT(48),(120,60,6),'mm')
    x,y,w,h=prop(im,'irn',116,424,1.0);txt(im,(116,int(y+h*.70)),'IRON',VT(32),(150,44,16),'mm');d=t-j
    q=zoomq(PR['jui'],1.55);hh,ww=q['m'].shape;X0,Y0=205-ww//2,430-hh;shadow(im,211,426,ww*.6,8);blit(im,q,X0,Y0);f=ss(d,.05,.7)*.62
    if f>.02:
        g=cv2.resize((PR['jui']['nm']=='gl').astype(np.uint8),(ww,hh),interpolation=0)>0;yy=np.arange(hh)[:,None]*np.ones((1,ww));top=hh-8-f*(hh-22);ins=g&(yy>top)&(yy<hh-6);ins[:, :5]=False;ins[:,-5:]=False;lum=(q['im']@np.array([.3,.59,.11]))/255.;b=im[Y0:Y0+hh,X0:X0+ww];b[ins]=dith(lum*.82,hx('9c4408 cc6410 ec861c faa630 fec658 ffe08c'))[ins];e=g&(np.abs(yy-top)<1.5);b[e]=(255,226,140)
        if d<.72:cv2.line(im,(206,Y0-60),(206,int(Y0+top)),(120,50,4),7);cv2.line(im,(206,Y0-60),(206,int(Y0+top)),(250,160,40),5);cv2.line(im,(204,Y0-60),(204,int(Y0+top)),(255,220,130),1)
    k2=ss(d,-.05,.30)
    if d>-.05:o=PR['ora'];h_,w_=o['m'].shape;z=zoomq(o,.80);h_,w_=z['m'].shape;shadow(im,300,430,40,7);blit(im,z,lp(420,294,k2)-w_/2,432-h_-10*abs(sin(d*8))*math.exp(-d*5))
    motes(im,t);v,p=cam(im,*keys(t,[(a,(202,290,1.04)),(j,(204,300,1.08)),(C['weeks'],(212,316,1.20))]));LB(v,t,a+.02,j-.03,'ONCE A DAY','',None,GOLD);LB(v,t,j,C['weeks']-.03,'WITH A LITTLE','ORANGE JUICE',None,(236,134,28));return v
def s_weeks(t):
    a=C['weeks'];q=t-a;im=factory(t,NB*stores(t),drop=[a+.05+i*.22 for i in range(4)],rate=1.7,speed=60,pale=1-ss(q,.0,.45),small=1-ss(q,0,.45));v,p=cam(im,*keys(t,[(a,(160,320,1.30)),(C['cheeks'],(186,316,1.18))]));hud(v,t,stores(t),blood(t),0);LB(v,t,a+.02,C['cheeks']-.03,'WEEKS LATER','',None,GOLD);return v
def s_cheeks(t):
    a=C['cheeks'];v,p=face(t,'sb' if blinkk(t,1.6,.9) else 's',1-ss(t,a-.05,a+.75),keys(t,[(a,(182,344,1.18)),(C['dont'],(182,324,1.08))]),warm=.3);hud(v,t,stores(t),blood(t),0);LB(v,t,a+.02,C['count']-.03,'HER CHEEKS','ARE PINK',None,(240,110,120),86);LB(v,t,C['count'],C['dont']-.03,'BLOOD COUNT','NORMAL',None,REDL,86);return v
def s_dont(t):
    a=C['dont'];L0=C['least']
    def board(im):
        k=ss(t,L0-.05,L0+.15)
        if k<=0:return
        y=int(lp(-60,274,k)) if 0 else 268;x=136;w=164;h=66;hh=int(h*k);y0=y+(h-hh)//2
        for xx in(x+20,x+w-20):cv2.line(im,(xx,252),(xx,y0),(16,18,40),3)
        im[y0-3:y0+hh+3,x-3:x+w+3]=(12,10,28);im[y0:y0+hh,x:x+w]=(214,68,50);im[y0:y0+3,x:x+w]=(250,150,120)
        if k>.9:
            txt(im,(x+58,y+h//2),'MONTH',VT(32),(255,240,214),'mm');n=1 if t<L0+.42 else 2 if t<L0+.78 else 3;d=t-[L0,L0+.42,L0+.78][n-1];f=ss(d,0,.14);im[y+8:y+h-8,x+106:x+w-10]=(20,16,34);im[y+10:y+h-10,x+108:x+w-12]=(250,244,226);txt(im,(x+130,y+h//2),str(n),VT(48),(30,24,44),'mm');im[y+h//2,x+108:x+w-12]=(150,140,130)
            if f<1:c=int((h//2-10)*(1-f));im[y+10:y+10+c+2,x+108:x+w-12]=(200,192,176)
    im=factory(t,NB*stores(t),drop=[a+.3+i*.5 for i in range(6)],rate=1.3,speed=44,board=board);v,p=cam(im,*keys(t,[(a,(214,200,1.36)),(C['still'],(212,206,1.24)),(L0,(200,240,1.12)),(C['check'],(204,238,1.18))]))
    hud(v,t,stores(t),1.,0);LB(v,t,a+.02,C['still']-.02,"DON'T STOP",'',None,REDL);LB(v,t,C['still'],L0-.03,'SHELVES ARE','STILL FILLING',None,RUST);LB(v,t,L0,C['check']-.03,'AT LEAST','3 MONTHS',None,GOLD);return v
def s_check(t):
    a=C['check'];q=t-a;im=factory(t,NB,rate=1.,speed=40);x=np.clip(im*.62,0,255).astype(np.uint8);lx=lp(120,196,ss(q,.05,.95));Y=170;k=np.hypot(_x-lx,_y-Y)<62;x[k]=im[k];glow(x,lx,Y,66,(255,240,190),.35);cv2.circle(x,(int(lx),Y),63,(16,14,34),7);cv2.circle(x,(int(lx),Y),63,(250,206,90),4);cv2.line(x,(int(lx+46),Y+46),(int(lx+84),Y+88),(16,14,34),13);cv2.line(x,(int(lx+46),Y+46),(int(lx+84),Y+88),(214,68,50),9)
    s=zoomq(PR['tub'],.86);h,w=s['m'].shape;tx,ty=278,lp(620,160,ss(q,.10,.42));blit(x,s,tx-w/2,ty)
    v,p=cam(x,*keys(t,[(a,(190,260,1.10)),(C['bfull'],(196,266,1.18))]));hud(v,t,1.,1.,0);LB(v,t,a+.02,C['bfull']-.03,'THEN CHECK','HER IRON STORES',None,GOLD)
    if q>.42:X,Y=p(150,300);w=int(116*ss(q,.42,.54));X=int(X)-10;Y=int(Y);v[Y-15:Y+16,X-3:X+w+3]=(18,16,30);v[Y-12:Y+13,X:X+w]=(250,206,90);cv2.line(v,(X+w,Y),(int(p(258,0)[0]),Y),(250,206,90),2);q>.54 and txt(v,(X+w//2,Y+1),'FERRITIN',VT(32),(40,20,30),'mm')
    return v
def s_split(t):
    a=C['bfull'];b=C['bempty'];im=closeup(t,'c1',1.,.97);top,p=cam(im,*keys(t,[(a,(178,316,1.06)),(b,(166,320,1.14)),(LOOP,(164,322,1.18))]));
    k=ss(t,b-.02,b+.22)
    lb=lambda v:(LB(v,t,a+.02,LOOP-.03,'HER BOTTLE','WAS FULL',None,BLUE,30),v)[1]
    if k<=0:return lb(top)
    im=factory(t,0,dim=.86,rate=.4,speed=16,pale=1,small=1);bot,p=cam(im,212,220,lp(1.40,1.30,k));sp=int(lp(VH,236,k));v=top.copy()
    if k>0:o=68;of=int(lp(0,150,k));v[:sp]=top[of:of+sp];v[sp:]=bot[0+o:VH-sp+o];v[sp-3:sp+3]=(16,12,30);v[sp-1:sp+1]=(255,206,84)
    lb(v);LB(v,t,b+.06,LOOP-.03,'HER SHELVES','WERE EMPTY',None,REDL);return v
def s_end(t):
    a=LOOP;q=t-a;k='u0' if q<.32 else 'u1' if q<.44 else 'u2' if q<.60 else 'u3';im=closeup(t,k,0.);motes(im,t);v,p=cam(im,*keys(t,[(a,(196,320,1.20)),(DUR,(186,316,1.01))]));return v
ORD=[('two',hook),('visit',s_two),('where',s_body),('fac',s_bone),('each',s_fac),('now',s_cell),('dinner',s_dock),('live',s_dinner),('cells',s_live),('does',s_cells),('tired',s_does),('multi',s_signs),('cut',s_vit),('food',s_cut),('give',s_food),('dose',s_give),('once',s_dose),('weeks',s_once),('cheeks',s_weeks),('dont',s_cheeks),('check',s_dont),('bfull',s_check),(LOOP,s_split),(1e9,s_end)]
def frame(t):
    for e,f in ORD:
        if t<(C[e] if isinstance(e,str) else e):v=f(t);break
    return cuts(v.copy() if v.base is not None else v,t,C,CUTS)
if __name__=='__main__':main('emptyshelves',frame,DUR,sys.argv)
