"""copied from the pylori film: germ, acid, cloud and stomach wall drawing"""
import sys;sys.path[:0]=['/home/claude/px']
from kit import *
AD='/home/claude/px/vid/pylori/assets_local/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
HPS=_l('hp');ST_=_l('sto');WA=_l('wall')
AC=WA['ac'];MU=WA['mu'];SF=WA['SF'];SFX=SF[0];BM3=BM[...,None];TIL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
ACP=hx('2c4a04 5c8c0c 96cc1c d0f450 fbffc8');NHP=hx('0c2a6c 1c5cc0 3c98f0 9cdcff f4fdff');URP=hx('5a2004 a84c08 f08a1c ffc460 fff2cc');PAL_=hx('58707c 8ca8b0 c0d6d8 e6f2f0 ffffff');BUB=hx('5c8a14 a4d42c e0fa88 fbffe0 ffffff');CLP=hx('0c2c70 1c5cba 4aa0ee a8e0ff f0fcff')
VIO=(178,70,210);LIME=(120,170,20)
def bl(im,x,y,r,p,l=(10,22,8)):
    x,y=int(round(x)),int(round(y));q=int(r+3);h,w=im.shape[:2];x0,y0,x1,y1=max(0,x-q),max(0,y-q),min(w,x+q+1),min(h,y+q+1)
    if x1-x0>1 and y1-y0>1:M.blob(im[y0:y1,x0:x1],x-x0,y-y0,r,r,p,l)
def sp(im,s,x,y,al=1.,white=0.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];Hh,Ww=im.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);c_,d=min(w,Ww-x0),min(h,Hh-y0)
    if c_<=a or d<=b:return
    q=s[b:d,a:c_];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+c_]
    if al<1:k=k&(TIL[y0+b:y0+d,x0+a:x0+c_]<al)
    T[k]=q[...,:3][k] if white<=0 else (q[...,:3][k]*(1-white)+np.array([240,255,220])*white).astype(np.uint8)
def rs(s,k):return cv2.resize(s,(max(2,int(s.shape[1]*k)),max(2,int(s.shape[0]*k))),interpolation=0)
_ns={}
def eaten(s,k,seed=1):
    """acid eats a sprite: k 0..1"""
    if k<=0:return s
    h,w=s.shape[:2];key=(h,w,seed)
    if key not in _ns:
        z=noise(h,w,h/22,seed)*.22+noise(h,w,1.2,seed+1)*.07;d=np.hypot((np.arange(w)-w/2)[None]/w,(np.arange(h)-h/2)[:,None]/h);z=z-d*1.5;_ns[key]=(np.argsort(np.argsort(z.ravel()))/z.size).reshape(h,w)
    z=_ns[key];m=s[...,3]>0;rk=np.interp(z,np.sort(z[m])[::max(1,m.sum()//60)],np.linspace(0,1,len(np.sort(z[m])[::max(1,m.sum()//60)])));o=s.copy();o[m&(rk<k*1.02),3]=0;e=m&(rk>=k*1.02)&(rk<k*1.02+.09);o[e,:3]=(236,255,150);e=m&(rk>=k*1.02+.09)&(rk<k*1.02+.17);o[e,:3]=(70,60,14);return o
def hps(a,t,k='s',sp_=9.,ph=0):return HPS[k][int(round(a/(2*math.pi)*16))%16][int(t*sp_+ph)%8]
CN=noise(H,W,9,44)
def cloud(im,x,y,R,t,ry=.8,al=1.,beads=10):
    """the ammonia cloud"""
    if R<2:return
    x0,x1,y0,y1=int(max(0,x-R*1.4)),int(min(W,x+R*1.4)),int(max(0,y-R*1.4)),int(min(H,y+R*1.4))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-x,(Y_[s]-y)/ry)/R+.07*np.roll(CN,int(t*14),1)[s]+.03*np.sin(np.arctan2(Y_[s]-y,X_[s]-x)*7+t*3);T=im[s];b=TIL[s]
    v=.36+.34*d+.10*np.sin(d*13-t*7);z=ramp_(np.clip(v,0,.99),CLP,b);k=(d<1)&(b<al*(.62+.36*(d>.86)));T[k]=(T[k]*.22+z[k]*.78).astype(np.uint8);k=(np.abs(d-1)<.030)&(b<al);T[k]=(236,252,255);k=(d>1.03)&(d<1.18)&(b<.34*al);T[k]=(150,214,255)
    for i in range(beads):
        a=i*2.4+t*(.5+.13*(i%3));q=.35+.5*((i*.37+t*.21)%1);bl(im,x+math.cos(a)*R*q,y+math.sin(a)*R*q*ry,1.7+R*.018,NHP,(8,20,70))
def ramp_(v,p,b):return p[np.clip(np.floor(v*len(p)+(b-.5)*.8),0,len(p)-1).astype(int)]
def tag(v,x,y,s,col,bg=(12,16,22)):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+12;x=int(cl(x-w/2,4,VW-w-4));y=int(y);v[y+3:y+31,x+3:x+w+3]=(6,6,10);v[y-1:y+29,x-1:x+w+1]=col;v[y:y+28,x:x+w]=bg;txt(v,(x+6,y-1),s,VT(32),col)
def fizz(im,x,y,t,t0,dur,n=26,sx=30,rise=70,seed=0):
    r=np.random.default_rng(seed)
    for i in range(n):
        q=(t-t0-r.uniform(0,dur*.75))/r.uniform(.3,.7);a,b=r.normal(0,sx*.55),r.normal(0,sx*.35);R=r.uniform(1.4,4.6)
        if 0<q<1:bl(im,x+a+4*math.sin(q*9+i),y+b-rise*q,R*(.6+.5*q),BUB,(40,70,6))
def splash(im,x,y,q,n=26,v=150,seed=2,wm=999):
    if not 0<=q<.75:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-2.75,-.4);u=r.uniform(.45,1.)*v;xx=x+math.cos(a)*u*q+r.normal(0,8);yy=y+math.sin(a)*u*1.25*q+330*q*q
        if yy<y+6:bl(im,xx,yy,r.uniform(1.6,4.2),ACP,(34,60,4))
    for s_ in(-1,1):
        w=int(min(wm,12+130*q));cv2.ellipse(im,(int(x),int(y)),(w,int(4+7*q)),0,0,360,(240,255,150),1 if q>.2 else 2)
# ------------------------------------------------ the cut-open stomach
SI,SL,SD=ST_['im'],ST_['lum'],ST_['din'];PL=SL&(X_>47)&(Y_>100);HX,HY=112,264
def surf(t,lv,amp=1.):return lv+amp*(2.2*np.sin(X_[0]/13+t*4.2)+1.5*np.sin(X_[0]/7-t*5.3))
def stomach(t,lv=198.,amp=1.,germ=1.,R=26.,strong=1.,meat=None,bg=None):
    """meat=(t_enter,t_hit)"""
    im=(SI if bg is None else bg).copy();A=AC[int(t*9)%12];s=surf(t,lv,amp);d=Y_-s[None];k=PL&(d>0);im[k]=(im[k]*(.22+.48*(1-strong))+A[k]*(.80-.48*(1-strong))).astype(np.uint8)
    e=PL&(np.abs(d+4)<5.5)&(np.abs(d+4)>=3.5-2.5*((X_//3+int(t*12))%5==0));im[k&(d<2.2)]=(238,255,140);e=PL&(d<=0)&(d>-7)&(TIL<.5);im[e]=(im[e]*.4+np.array([190,230,60])*.6).astype(np.uint8)
    r=np.random.default_rng(12)
    for i in range(26):
        x=r.uniform(60,268);y1=r.uniform(lv+20,312);y=y1-((t*r.uniform(16,40)+r.uniform(0,90))%max(20,y1-lv));iy,ix=int(y),int(x)
        if PL[iy,ix] and SD[iy,ix]>5:bl(im,x,y,1.3+(i%3)*.6,BUB,(60,96,10))
    if meat is not None:
        t0,th=meat;q=t-th
        if t>=t0:
            if q<0:
                u=(t-t0)/(th-t0);x,y=lp(148,186,u**.8),lp(66,lv-8,u*u*.8+.2*u);sp(im,rs(MEAT[int(t*16)%12],lp(.5,.92,cl(u*1.6))),x,y)
            elif q<1.3:
                x,y=186+4*q,lv+6+54*min(1,q*1.5)**.6;fizz(im,x,y,t,th,1.0,54,30,60);
                if q<1.0:sp(im,rs(eaten(MEAT[int(4+q*7)%12],cl((q-.04)/.86)),.92),x,y)
                fizz(im,x,y,t,th+.03,.8,30,22,74,5);splash(im,190,lv,q,wm=62)
    if germ>0:
        x,y=HX+5*math.sin(t*1.5),HY+3*math.sin(t*2.1);cloud(im,x,y,R,t,.78,germ);sp(im,hps(.12*math.sin(t*1.3)-.1,t),x-3,y,germ)
    return im
# ------------------------------------------------ inside the pool
_w=noise(H,W,20,31)*1.6+.4*noise(H,W,6,3);_p=X_/15+_w+.9*np.sin(Y_/60);_h=np.abs(np.sin(_p))**.55*6+.6*noise(H,W,2,7);_gy,_gx=np.gradient(_h);RUG=ramp(np.clip(.40-.17*(_gx*.9+_gy*.8)+.16*(np.abs(np.sin(_p))**.6-.6)-.0009*(Y_-120)+.05*noise(H,W,1.3,2),0,.99),hx('200808 42100f 6c2018 9a3a26 c25e3e e08a60 f6bc90'),.8)
def mirr(a,o):o=int(o)%(2*W);return np.concatenate([a,a[:,::-1],a],1)[:,o:o+W].copy()
def pool(t,lv=140.,roll=0):
    im=mirr(RUG,roll*.4) if roll else RUG.copy();A=mirr(AC[int(t*9)%12],roll) if roll else AC[int(t*9)%12];s=surf(t,lv,1.5);d=Y_-s[None];k=d>0;im[k]=(im[k]*.13+A[k]*.87).astype(np.uint8);im[k&(d<3)]=(240,255,150);k=(d<=0)&(d>-12)&(TIL<.6);im[k]=(im[k]*.45+np.array([196,232,64])*.55).astype(np.uint8)
    k=(d<=-12)&(TIL<.35*np.clip(1+d/130,0,1));im[k]=(im[k]*.6+np.array([150,190,30])*.4).astype(np.uint8);return im
def hbeads(im,t,n=26,seed=9,lv=140,avoid=None,sc=1.,vx=0.):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform(0,W)+t*r.uniform(-9,9)-vx*t)%W;y=lv+16+(r.uniform(0,H-lv)+t*r.uniform(8,24))%(H-lv-20);p=ACP;R=(2.6+(i%3)*.9)*sc
        if avoid is not None:
            d=math.hypot(x-avoid[0],(y-avoid[1])/.8)
            if d<avoid[2]*.93:continue
            if d<avoid[2]*1.22:p=PAL_
        bl(im,x,y,R,p)
def dropgerm(im,t,t0,kind,x,lv,tg):
    """falls, hits, is eaten"""
    h=t0+.24;q=t-h
    if t<t0:return
    S=HPS[kind][int(t*5)%8 if q<0 else int(1+q*3)%8][int(t*8)%6]
    if q<0:sp(im,S,x,lp(20,lv,((t-t0)/.24)**1.4))
    elif q<1.6:
        y=lv+8+62*min(1,q*1.5)**.6;ed=tg-h+.12;k=cl((q-.12)/max(.3,ed-.12));fizz(im,x,y,t,h+.05,ed,46,22,60,int(x));
        if k<1:sp(im,eaten(S,k,7),x,y,1,.25*(math.sin(t*50)>0)*(k>.1))
        splash(im,x,lv,q,20,130,int(x))
# ------------------------------------------------ the wall
CX=152.
def wall(t,m=1.,st=0.,patch=0.,strong=1.):
    j=int(round(cl(st)*19));z,op=WA['st'][j] if st>0 else (WA['im'],WA['lum']);x=X_[0];loc=1-patch*np.exp(-np.abs((x-CX)/78)**4);mt=SFX-3-m*loc*98+(2.6*np.sin(x/17+t*1.6)+1.4*np.sin(x/7-t*2.2))*min(1,m*2+.3)
    hole=np.exp(-np.abs((x-CX)/72)**6)*(st>.05);im=AC[int(t*9)%12].copy()
    if strong<1:g=(im@np.array([.3,.59,.11]))[...,None];im=(im*strong+(g*np.array([.62,.82,.9])*.7)*(1-strong)).astype(np.uint8)
    d=Y_-mt[None];k=op&(d>0)&~((hole[None]+(TIL-.5)*.75>.42)&(m*loc[None]<.2));dx=int(6*math.sin(t*.7));mu=np.roll(MU,dx,1);im[k]=mu[k];e=k&(d<2.6);im[e]=(232,255,246);e=k&(d>=2.6)&(d<5)&(TIL<.6);im[e]=(150,232,214);e=op&(d<=0)&(d>-7)&(TIL<.45*(1-np.clip(hole*1.6,0,1))[None]);im[e]=(238,255,150)
    im[~op]=z[~op];return im,mt
COL=[(78,213,1,.0),(34,211,9,.12),(232,211,14,.26),(122,208,7,.38),(274,208,2,.46),(190,209,10,.55),(56,180,13,.66),(252,179,6,.74),(102,178,2,.83),(212,178,11,.90),(150,184,9,.98)]
def colony(im,t,n=11,grow=None,die=None,st=0.,R=15,thin=0.):
    w=(16+50*st**.7) if st>0 else 0
    for i,(x,y,a,g) in enumerate(COL[:n]):
        al=1.
        if grow is not None:al=ss(t,grow[0]+g*grow[1],grow[0]+g*grow[1]+.2) if i else 1.
        if i>4:al=min(al,1-ss(thin,.1+.05*(i-4),.35+.08*(i-4)))
        if i in(3,):al=min(al,1-ss(st,.0,.12))
        if al<=0:continue
        if w:x=min(x,CX-w-(20 if i==0 else 58)) if x<CX else max(x,CX+w+(22 if i==2 else 60))
        S=hps(a/16*2*math.pi+.22*math.sin(t*1.4+i),t,'s',8,i*3)
        x+=1.5*math.sin(t*1.9+i*2);y+=1.2*math.sin(t*2.3+i)
        if die is not None:
            k=cl((t-die-i*.018)/.36)
            if k>=1:continue
            if k>0:S=eaten(S,k,3)
        else:cloud(im,x,y,R,t+i,.7,.55*al,int(3.4*al))
        sp(im,S,x,y,al)
def gauge(v,t,t0,val,nm='MUCUS SHIELD'):
    if t<t0:return
    y=int(lp(-40,28,ss(t,t0,t0+.18)));x0,x1=36,234
    if y<4:return
    e=val<.25;cc=(255,84,70) if e else (90,224,200);v[y-2:y+33,x0-2:x1+2]=(8,8,14);v[y-1:y+32,x0-1:x1+1]=(120,140,140);v[y:y+31,x0:x1]=(12,26,30);txt(v,(x0+8,y+5),nm,SK,(170,214,206))
    if e and int(t*5)%2==0:txt(v,(x1-7,y+5),'THIN',SK,(255,120,100),'ra')
    n=23;f=val*n
    for i in range(n):xx=x0+7+i*8;v[y+17:y+26,xx:xx+6]=cc if i<f-.01 else (36,52,56);v[y+17:y+19,xx:xx+6]=tuple(min(255,q+40) for q in cc) if i<f-.01 else (28,42,46)
def bounce(im,t,mt,n=16,seed=4):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(24,276);q=(t*r.uniform(1.0,1.5)+r.uniform())%1;y1=mt[int(x)]-4
        if q<.55:y=lp(y1-90,y1,(q/.55)**1.3);X0=x
        else:u=(q-.55)/.45;y=y1-46*math.sin(u*math.pi*.6);X0=x+(18 if i%2 else -18)*u
        bl(im,X0,y,3.6,ACP);
        if .55<=q<.66:cv2.ellipse(im,(int(x),int(y1+4)),(int(4+60*(q-.55)),3),0,0,360,(250,255,240),1)
def table():
    v=.42+.10*np.sin(Y_/3.1+2.4*noise(H,W,13,2,3.)+np.sin(X_/60)*2)+.05*noise(H,W,1.2,3,4.)-.0006*(Y_-200);p=np.floor((Y_+6)/74);v+=.05*np.sin(p*7.1);im=ramp(np.clip(v,0,.99),hx('1c0e10 36191a 562a24 7a4230 9c6040 c08658'),.8);im[((Y_+6)%74)<1.6]=(20,8,10);return im
TAB=table()
def hf(im,k,hgt,pal,g=.5,sc=1.,sp__=.4,off=.10):
    """shade a height field inside mask"""
    gy,gx=np.gradient(hgt*sc);n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);L=np.array([-.5,-.6,.62]);L/=np.linalg.norm(L);Hv=L+np.array([0,0,1]);Hv/=np.linalg.norm(Hv);v=off+g*np.clip(n@L,0,1)+sp__*np.clip(n@Hv,0,1)**22;im[k]=ramp(np.clip(v,0,.99),pal,.7)[k]
def tablet(im,x,y,R=15,sq=.62,pal=hx('6a7078 98a0a8 c4ccd0 e6eaea fafaf6 ffffff'),score=True):
    x,y=float(x),float(y);s=np.hypot((X_-x-5)/R,(Y_-y-R*.55)/(R*sq))<1;im[s]=(im[s]*.45).astype(np.uint8);T=R*.36;k=(np.hypot((X_-x)/R,(Y_-y-T)/(R*sq))<1)|((np.abs(X_-x)<R)&(Y_>y)&(Y_<y+T));im[cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0]=(20,16,26);im[k]=ramp(np.clip(.55-.35*(X_-x)/R,0,.99),pal,.7)[k];d=np.hypot((X_-x)/R,(Y_-y)/(R*sq));k=d<1;im[k]=ramp(np.clip(.80-.14*(X_-x)/R-.12*(Y_-y)/R-.25*(d>.86)*((X_-x)+(Y_-y)>0),0,.99),pal,.7)[k]
    if score:k=(d<.8)&(np.abs((X_-x)+(Y_-y)*1.1)<1.2);im[k]=pal[1]
