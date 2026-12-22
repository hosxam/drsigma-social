import sys;sys.path[:0]=['/home/claude/px/vid/pylori','/home/claude/px']
from kit import *
import kit
from manface import Man
from bake_hp import center
AD='/home/claude/px/vid/pylori/assets_local/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
HPS=_l('hp');ST_=_l('sto');WA=_l('wall');MEAT=_l('meat');MN=_l('man')
C,DUR=cues('pylori',dict(so=('so how',0,-.05),drop=('drop a',0,-.08),gone=('its gone',0,-.03),drop2=('drop another',0,-.05),gone2=('gone',1,-.04),now=('now watch',0,-.08),weapon=('it carries',0,-.05),urea=('it takes',0,-.08),turns=('and turns',0,-.05),amm=('and ammonia',0,-.05),kills=('kills',0,-.03),swims=('so it',0,-.08),cloud=('inside its',0,-.05),drills=('it drills',0,-.08),down=('down to',0,-.05),where=('where the',0,-.05),stays=('and it',0,-.05),years=('for years',0,-.05),
 feel=('you dont',0,-.08),but=('but your',0,-.08),thin=('the slime',1,-.05),acid=('the acid',1,-.05),day=('and one',0,-.05),hole=('a hole',0,-.05),ulcer=('thats an',0,-.05),stress=('it isnt',0,-.08),spicy=('and it',1,-.05),usual=('the usual',0,-.04),pain=('or your',0,-.10),block=('so dont',0,-.08),find=('find it',0,-.08),he=('he breathes',0,-.08),ifs=('if its',0,-.05),kill=('kill it',0,-.08),four=('four',0,-.05),tog=('together',0,-.10),test=('then test',0,-.08),month=('a month',0,-.05),feel2=('because',0,-.08),same=('isnt the',1,-.05),end=('your stomach',1,-.08),just=('it just',0,-.05)),tail=1.05)
c=C;AC=WA['ac'];MU=WA['mu'];SF=WA['SF'];SFX=SF[0];BM3=BM[...,None];TIL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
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
# ------------------------------------------------ the man and his lens
MF=Man(MN['front']);MP=MN['prof'];ROOM=bgd('161018 241a24 352834 4c3a44 68525a',8,(80,120,130))
for x0 in(12,196):
    k=(X_>x0)&(X_<x0+92)&(Y_>24)&(Y_<150);ROOM[k]=ramp(np.clip(.35+.30*(1-(Y_-24)/126)+.05*noise(H,W,7,5),0,.99),hx('182c40 24465c 386a7c 5c949c 94c0b8 d4e8cc'),.8)[k];k2=(X_>x0-5)&(X_<x0+97)&(Y_>19)&(Y_<155)&~k;ROOM[k2]=(96,66,48);k2=k&((np.abs(X_-x0-46)<2)|(np.abs(Y_-86)<2));ROOM[k2]=(96,66,48)
LX,LY,LR=160,366,74
LENS=np.hypot(X_-LX,Y_-LY)
def man(t,smile=0.,lens=1.,germ=1.,meatfree=True,gz=(0,0),brow=0.,red=0.):
    im=ROOM.copy();bk=(.02<(t*.31)%1<.055);f=MF.face(open=(.08,.08) if bk else (.95-.2*smile,.95-.2*smile),gaze=gz,smile=smile,brow=brow,pup=(1.6,1.6));dy=int(round(1.0+math.sin(t*2.4)))
    m=np.zeros((H,W),bool);m[dy:]=MF.m[:H-dy];fi=np.zeros_like(im);fi[dy:]=f[:H-dy];s=np.roll(np.roll(m,7,0),5,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,6,12);im[m]=fi[m]
    if lens>0:
        R=LR*lens;S=stomach(t,205,.8,germ,24);A=np.float32([[1/.74,0,132-LX/.74],[0,1/.74,240-LY/.74]]);z=cv2.warpAffine(S,A,(W,H),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP);k=LENS<R;im[k]=z[k];q=LENS-R
        im[(q>=0)&(q<8)]=ramp(np.clip(.55-.45*((X_-LX)+(Y_-LY))/(2*LR),0,.99),hx('1c2430 3c4c5c 6c8494 a4bcc6 e0f0f4'),.7)[(q>=0)&(q<8)];im[((q>=8)&(q<9.6))|((q>=-1.5)&(q<0))]=(10,8,14);k=(q<-4)&(q>-7)&((X_-LX)+(Y_-LY)<-LR*.8);im[k]=(240,252,255)
        if red>0:
            gx,gy=LX+(HX-132)*.74,LY+(HY-240)*.74;r=int(26+3*math.sin(t*9));cv2.circle(im,(int(gx),int(gy)),r+1,(60,4,14),4);cv2.circle(im,(int(gx),int(gy)),r+1,(255,60,70),2)
    return im
# ------------------------------------------------ table with a hot bowl, and papers
def table():
    v=.42+.10*np.sin(Y_/3.1+2.4*noise(H,W,13,2,3.)+np.sin(X_/60)*2)+.05*noise(H,W,1.2,3,4.)-.0006*(Y_-200);p=np.floor((Y_+6)/74);v+=.05*np.sin(p*7.1);im=ramp(np.clip(v,0,.99),hx('1c0e10 36191a 562a24 7a4230 9c6040 c08658'),.8);im[((Y_+6)%74)<1.6]=(20,8,10);return im
TAB=table()
def hf(im,k,hgt,pal,g=.5,sc=1.,sp__=.4,off=.10):
    """shade a height field inside mask"""
    gy,gx=np.gradient(hgt*sc);n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);L=np.array([-.5,-.6,.62]);L/=np.linalg.norm(L);Hv=L+np.array([0,0,1]);Hv/=np.linalg.norm(Hv);v=off+g*np.clip(n@L,0,1)+sp__*np.clip(n@Hv,0,1)**22;im[k]=ramp(np.clip(v,0,.99),pal,.7)[k]
def bowlscene():
    im=TAB.copy();x,y=150,296;d=np.hypot((X_-x)/112,(Y_-y)/92)
    s=np.hypot((X_-x-12)/118,(Y_-y-16)/98)<1;im[s]=(im[s]*.38).astype(np.uint8);k=d<1;hf(im,k,np.where(d<1,-26*np.abs(d-.9)**1.*2,0),hx('0c2030 1a3c52 2c6078 4c8ca0 88bec4 cceae6 ffffff'),.62);im[(d>=1)&(d<1.02)]=(6,10,18)
    k=(np.abs(d-.95)<.018);im[k]=(236,250,246);q=d<.80;v=.45+.12*noise(H,W,7,3)+.06*noise(H,W,1.4,4)+.15*np.exp(-((X_-120)**2+(Y_-262)**2)/1800);im[q]=ramp(np.clip(v,0,.99),hx('4a0806 7c140a b02c10 dc5418 f8882c ffc060'),.8)[q];im[(d>=.80)&(d<.825)]=(50,8,8)
    r=np.random.default_rng(6)
    for i in range(46):
        a,u=r.uniform(0,6.28),r.uniform(0,.7)**.7*.8;bl(im,x+math.cos(a)*112*u,y+math.sin(a)*92*u,r.uniform(1.8,5),hx('9c3008 d86414 ffa434 ffe08c fffbe0') if i%2 else hx('6c1808 a83010 e06028 ffa060 ffe0b0'),(80,14,6))
    for (x0,y0,a,L) in((112,272,.5,34),(178,316,-.6,38),(168,262,2.6,30),(126,330,.1,30)):
        P=bez([(x0-math.cos(a)*L,y0-math.sin(a)*L),(x0+math.sin(a)*13,y0-math.cos(a)*13),(x0+math.cos(a)*L,y0+math.sin(a)*L)],16);dd,u=polyd(X_,Y_,P);R=8.5*(1-u)**.55+.8;k=dd<R;im[(dd<R+1.6)]=(44,2,6);hf(im,k,np.sqrt(np.clip(R*R-dd*dd,0,None)),hx('5c040a 960c14 cc1c1c f04030 ff8a68 ffe0d0'),.7);P2=[P[0],P[0]-(P[3]-P[0])*.9+np.array([0,-4])];dd,_=polyd(X_,Y_,P2);im[dd<4]=(12,36,8);im[dd<2.6]=(70,150,40)
    for i in range(9):
        a=i*2.3;xx,yy=x+math.cos(a)*56,y+math.sin(a)*44;k=(np.hypot((X_-xx)/5.5,(Y_-yy)/3.4)<1);im[k]=(66,150,46);k=np.hypot((X_-xx+1)/3,(Y_-yy+1)/1.5)<1;im[k]=(150,220,90)
    return im
BOWL=bowlscene()
def steam(im,t,x,y,n=16,h=170):
    for i in range(n):
        q=(t*.42+i/n)%1;xx=x+(i*37%90-45)+16*math.sin(q*6+i);yy=y-q*h;R=6+17*q;x0,x1,y0,y1=int(max(0,xx-R)),int(min(W,xx+R)),int(max(0,yy-R)),int(min(H,yy+R));s=(slice(y0,y1),slice(x0,x1))
        if x1>x0 and y1>y0:d=np.hypot(X_[s]-xx,Y_[s]-yy)/R;k=TIL[s]<.42*(1-q)*np.clip(1.25-d,0,1);im[s][k]=(im[s][k]*.45+np.array([255,246,232])*.55).astype(np.uint8)
def tablet(im,x,y,R=15,sq=.62,pal=hx('6a7078 98a0a8 c4ccd0 e6eaea fafaf6 ffffff'),score=True):
    x,y=float(x),float(y);s=np.hypot((X_-x-5)/R,(Y_-y-R*.55)/(R*sq))<1;im[s]=(im[s]*.45).astype(np.uint8);T=R*.36;k=(np.hypot((X_-x)/R,(Y_-y-T)/(R*sq))<1)|((np.abs(X_-x)<R)&(Y_>y)&(Y_<y+T));im[cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0]=(20,16,26);im[k]=ramp(np.clip(.55-.35*(X_-x)/R,0,.99),pal,.7)[k];d=np.hypot((X_-x)/R,(Y_-y)/(R*sq));k=d<1;im[k]=ramp(np.clip(.80-.14*(X_-x)/R-.12*(Y_-y)/R-.25*(d>.86)*((X_-x)+(Y_-y)>0),0,.99),pal,.7)[k]
    if score:k=(d<.8)&(np.abs((X_-x)+(Y_-y)*1.1)<1.2);im[k]=pal[1]
def capsule(im,x,y,L,R,a,p1,p2):
    ca,sa=math.cos(a),math.sin(a);u=(X_-x)*ca+(Y_-y)*sa;w=-(X_-x)*sa+(Y_-y)*ca;d=np.hypot(np.maximum(np.abs(u)-L,0),w);s=np.roll(np.roll(d<R,6,0),4,1);im[s]=(im[s]*.45).astype(np.uint8);im[d<R+1.6]=(16,12,20);h_=np.sqrt(np.clip(R*R-d*d,0,None));k=(d<R)&(u<0);hf(im,k,h_,p1,.66);k=(d<R)&(u>=0);hf(im,k,h_,p2,.66);im[(d<R)&(np.abs(u)<.8)]=(30,20,30)
def boxscene():
    im=TAB.copy()[:, ::-1].copy();x0,y0,x1,y1=34,54,266,196;I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(16,12,20)
    d.polygon([(x0+10,y0+14),(x1+16,y0+14),(x1+16,y1+16),(x0+10,y1+16)],fill=(24,10,12));d.polygon([(x0,y0),(x1,y0),(x1+10,y0-12),(x0+12,y0-12)],fill=(236,240,240),outline=ol);d.polygon([(x1,y0),(x1+10,y0-12),(x1+10,y1-10),(x1,y1)],fill=(130,34,36),outline=ol);d.rectangle((x0,y0,x1,y1),fill=(248,246,236),outline=ol);im=np.array(I)
    k=(X_>x0)&(X_<x1)&(Y_>y0)&(Y_<y1);v=.86-.10*(X_-x0)/232-.08*(Y_-y0)/142+.02*noise(H,W,2,3);im[k]=ramp(np.clip(v,0,.99),hx('8c8c90 b4b4b4 d6d4cc f0eee2 fcfaf2'),.8)[k];k=(X_>x0)&(X_<x1)&(Y_>y0+92)&(Y_<y1);im[k]=ramp(np.clip(.6-.2*(X_-x0)/232,0,.99),hx('7c1418 a81e20 d03430 ec5c48'),.8)[k];k=(X_>x0)&(X_<x1)&(np.abs(Y_-(y0+92))<1.5);im[k]=(255,190,60)
    txt(im,(x0+14,y0+12),'IBUPROFEN',VT(48),(150,20,28));txt(im,(x0+15,y0+58),'TABLETS',VT(32),(60,50,60));txt(im,(x0+14,y0+104),'PAINKILLER',VT(32),(255,244,224))
    for i in range(3):cv2.circle(im,(x1-26,y0+78-i*14),4,(224,60,60),-1)
    return im
BOX=boxscene();TP=[(66,250),(122,240),(182,252),(236,240),(92,292),(150,286),(212,298),(258,290),(48,322),(116,330),(178,334)]
_bx=None
def tablets(t,t0):
    im=BOX.copy()
    for i,(x,y) in enumerate(TP):
        q=(t-t0-.02-i*.05)/.22
        if q>0:tablet(im,x,lp(y-120,y,min(1,q)**1.6)-(5*math.sin(min(1,(q-1)/.6)*math.pi) if 1<q<1.6 else 0),20)
    return im
# ------------------------------------------------ four medicines
CLB=bgd('0a1420 10202e 18303e 224456 346074',14,(80,190,120))
WHT=hx('5a646e 8c98a2 bcc8ce e2eaec fafcfa ffffff');YL=hx('6a4a06 a87c0c dcb020 f8dc58 fff6b4 ffffff');OR=hx('5c2004 963c08 d0640e f69430 ffcc80 fff4dc');PK=hx('5a1430 8c2450 c44478 ec78a0 fcb8cc fff0f4');BLP=hx('0c2050 183c8c 2c68c8 5c9cee a8d0fc f0f8ff');GRP=hx('0c3a24 146a40 24a062 5cd08c a8f0c0 f0fff4')
def fourbg():
    L=[];im=CLB.copy();L.append(im.copy())
    for i in range(4):
        y=92+i*66;x=78
        z=CLB.copy()
        if i==0:capsule(z,x,y,14,13,-.35,PK,WHT)
        if i==1:tablet(z,x,y-4,24,.66,PK,False)
        if i==2:capsule(z,x,y,14,13,-.35,OR,YL)
        if i==3:tablet(z,x,y-4,24,.66,WHT,True)
        L.append(z[y-32:y+32,x-46:x+46].copy());L[-1]=(L[-1],np.any(z[y-32:y+32,x-46:x+46]!=CLB[y-32:y+32,x-46:x+46],axis=-1))
    return L
FB=fourbg();NMS=['ACID BLOCKER','BISMUTH','TETRACYCLINE','METRONIDAZOLE'];NC=[(250,150,184),(255,140,170),(255,190,90),(226,238,240)]
def fourmed(t,t0,tj):
    im=FB[0].copy()
    for i in range(4):
        q=ss(t,t0+i*.16,t0+i*.16+.16);
        if q<=0:continue
        a,k=FB[i+1];y=92+i*66;xx=int(lp(-60,64,q));z=np.dstack([a,(k*255).astype(np.uint8)]);sp(im,z,xx,y+2*math.sin(t*4+i))
    return im
# ------------------------------------------------ breath test
BAGP=hx('2a3038 4c5862 78868e a6b4b8 d0dcdc f0f6f2 ffffff');KL=bgd('0e2430 16384a 205066 306c80 4c8e9c 7cb4b8',21,(190,150,120))
for i in range(3):
    k=(X_>150+i*50)&(X_<192+i*50)&(Y_>40)&(Y_<96);KL[k]=ramp(np.clip(.7-.003*(Y_-40)+.04*noise(H,W,2,4),0,.99),hx('6a5a54 a08c7c d0bca4 f0e2c8'),.7)[k];e=(X_>149+i*50)&(X_<193+i*50)&(Y_>39)&(Y_<97)&~k;KL[e]=(10,20,26)
PMx,PMy=250-300+178,0
def breath(t,t0,f):
    """f bag fullness 0..1"""
    im=KL.copy();dx=-88;dy=52+int(round(1.4*math.sin(t*2.2)));a,m=MP['im'],MP['m'];fi=np.zeros_like(im);mm=np.zeros((H,W),bool);fi[dy:,:W+dx]=a[:H-dy,-dx:];mm[dy:,:W+dx]=m[:H-dy,-dx:]
    o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,6,10);im[mm]=fi[mm]
    ex,ey=226+dx,182+dy   # brow, closed lash, lip line in the profile
    P=np.round(bez([(ex-15,ey-7),(ex-2,ey-16),(ex+9,ey-10)],10)).astype(np.int32);cv2.polylines(im,[P],False,(30,28,36),4);P=np.round(bez([(ex-7,ey+15),(ex,ey+19),(ex+6,ey+15)],8)).astype(np.int32);cv2.polylines(im,[P],False,(50,16,18),2)
    mx,my=246+dx,254+dy
    # tube
    P=bez([(mx-5,my),(mx+18,my+1),(mx+34,my+4),(mx+44,my+22)],20);d,u=polyd(X_,Y_,P);k=d<8;im[d<9.5]=(12,14,20);im[k]=ramp(np.clip(.75-d/8*.4+.15*(u*20%1<.3),0,.99),hx('3c7088 6ca4b8 a8d4de e4f8fa'),.7)[k];k=(np.abs(X_-mx+1)<6)&(np.abs(Y_-my)<13);im[k]=(20,20,28);k=(np.abs(X_-mx+1)<4.6)&(np.abs(Y_-my)<11.6);im[k]=ramp(np.clip(.8-.04*(X_-mx),0,.99),WHT,.6)[k]
    # bag
    bx,by=mx+50,my+84;hw,hh=lp(17,47,f),66;wob=1+.02*math.sin(t*22)*(f<.98);X1=(X_-bx)/(hw*wob);Y1=(Y_-by)/hh;d=(np.abs(X1)**3.4+np.abs(Y1)**3.4)**(1/3.4);s=np.roll(np.roll(d<1,9,0),6,1);im[s]=(im[s]*.5).astype(np.uint8);hg=np.sqrt(np.clip(1-d**2.4,0,1))*lp(6,34,f)+(1-f*.75)*3.4*np.sin(X_/5+2*np.sin(Y_/17))+1.2*noise(H,W,5,5)*(1.2-f);k=d<1;hf(im,k,hg,BAGP,.60,.8,.5,.14);im[(d>=1)&(d<1.045)]=(14,14,22)
    k=(np.abs(X_-bx)<13)&(np.abs(Y_-by+hh-1)<7);im[k]=(18,40,90);k=(np.abs(X_-bx)<11.5)&(np.abs(Y_-by+hh-1)<5.5);im[k]=(60,130,220)
    if f>.45:
        w=min(30,hw-10);k=(np.abs(X_-bx)<w)&(np.abs(Y_-by-8)<21);im[k]=(248,246,236);k=(np.abs(X_-bx)<w)&(np.abs(Y_-by+10)<3);im[k]=(178,70,210)
        if f>.8:txt(im,(int(bx),int(by+3)),'BREATH',SK,(40,30,50),'mm');txt(im,(int(bx),int(by+17)),'TEST',SK,(40,30,50),'mm')
    for i in range(12):
        q=(t*1.7+i/12)%1
        if f<.99 and t>t0+.12:
            j=q*19;p=P[int(j)] if j<19 else P[-1];bl(im,p[0],p[1],2.4,PAL_,(30,60,80))
    return im,(bx,by)
# ------------------------------------------------ calendar
def calendar(t,t0,t1):
    im=CLB.copy();x0,y0,x1,y1=52,60,248,300;k=(X_>x0+9)&(X_<x1+9)&(Y_>y0+11)&(Y_<y1+11);im[k]=(im[k]*.4).astype(np.uint8)
    n=cl((t-t0-.12)/max(.2,t1-t0-.12))*30;I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(18,14,22);d.rectangle((x0,y0,x1,y1),fill=(246,241,226),outline=ol);d.rectangle((x0,y0,x1,y0+44),fill=(206,48,52),outline=ol);d.rectangle((x0+1,y0+1,x1-1,y0+4),fill=(250,130,110))
    for i in range(6):xx=x0+20+i*31;d.rectangle((xx-3,y0-12,xx+3,y0+10),fill=(190,200,210),outline=ol)
    for i in range(30):
        a,b=x0+13+(i%6)*30,y0+56+(i//6)*36;d.rectangle((a,b,a+24,b+29),fill=(232,224,202) if i>=n else (196,226,206),outline=(150,138,126));
        if i<n-.3:d.line((a+5,b+15,a+10,b+22,a+19,b+7),fill=(24,130,90),width=3)
    im=np.array(I);txt(im,(150,y0+24),'AFTER TREATMENT',SK,(255,240,230),'mm')
    if n>=30:cv2.rectangle(im,(x0+13+150-3,y0+56+144-3),(x0+13+150+27,y0+56+144+32),(255,170,40),3)
    return im
# ------------------------------------------------ the urease shot
HB_=None
def ureashot(t):
    a=c['urea'];im=pool(t,-40).copy();ph=int(t*7)%12;bx,by=158,214;R=lp(0,1,ss(t,c['turns']+.15,c['turns']+.9));K_=ss(t,c['amm'],c['kills']+.3);Rr=lp(0,128,R)+18*K_
    hbeads(im,t,34,3,-10,(bx,by,Rr) if Rr>20 else None,1.5)
    if Rr>10:cloud(im,bx,by,Rr,t,.92,1.,0)
    sp(im,HPS['hw'][ph],bx-22,by)
    # enzyme sites inside
    x_,y_,s_=center(96,24,ph/12*2*math.pi,2.);ca,sa=math.cos(-.16),math.sin(-.16);sites=[]
    for u in(.24,.42,.60,.78):
        i=int(u*40);x=bx+x_[i]*ca-y_[i]*sa;y=by+x_[i]*sa+y_[i]*ca;sites.append((x,y))
        for j in range(3):q=j*2.09+t*2;bl(im,x+4.4*math.cos(q),y+4.4*math.sin(q),4.2,hx('0c4a34 189a64 40e09c b8ffd8 f4fff8'),(4,24,16))
    for i in range(22):   # urea goes in, ammonia comes out
        r=np.random.default_rng(i);q=((t-a)*.95+i/22);
        if q<(i/22)*.4:continue
        q%=1;x1,y1=sites[i%4];an=-math.pi/2+(-1 if i%2 else 1)*r.uniform(.05,1.0)+(math.pi if i%5==4 else 0);x0,y0=x1+math.cos(an)*165,y1+math.sin(an)*165
        if q<.5:
            u=q/.5;x,y=lp(x0,x1,u),lp(y0,y1,u);bl(im,x-3,y,3.4,URP,(50,14,2));bl(im,x+3,y+1,3.4,URP,(50,14,2));bl(im,x,y-3.6,2.6,hx('6a0c10 b8242c f86058 ffb0a0 fff0e8'),(50,4,8))
        elif t>c['turns']-.25:
            u=(q-.5)/.5;an2=r.uniform(0,6.28)
            for w in(0,math.pi*.8):bl(im,x1+math.cos(an2+w)*Rr*u*.95,y1+math.sin(an2+w)*Rr*.85*u,3.8,NHP,(6,16,60))
    if t>c['amm']-.1:   # acid meets ammonia at the rim
        r=np.random.default_rng(5)
        for i in range(34):
            an=r.uniform(0,6.28);q=((t-c['amm'])*1.5+r.uniform())%1;d=lp(230,Rr,min(1,q/.6));x,y=bx+math.cos(an)*d,by+math.sin(an)*d*.92
            if q<.6:bl(im,x,y,4.4,ACP)
            else:u=(q-.6)/.4;bl(im,x,y-8*u,4.4*(1-.5*u),PAL_,(60,90,100));cv2.circle(im,(int(x),int(y)),int(4+10*u),(255,255,255) if u<.4 else (190,226,240),1)
    return im,(bx,by),sites
# ------------------------------------------------ the film
def lbl(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b,s1,s2,ptr,acc,y)
def frame(t):
    t=float(t)
    if t<c['drop']:   # meat hits the acid and is gone; something is swimming in the corner
        im=stomach(t,198,1+2.5*math.exp(-abs(t-.3)*3),1,26,meat=(-.30,.13));q=t-.13;dx,dy=shake(q,6);z=keys(t,[(0,(164,206,1.13)),(c['so']-.1,(162,208,1.16)),(c['so']+.55,(128,250,1.95)),(c['drop'],(118,260,2.25))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        lbl(v,t,.02,c['so']-.04,'YOUR STOMACH CAN','DISSOLVE MEAT',None,LIME);lbl(v,t,c['so'],c['drop']-.05,'SO HOW IS THIS','LIVING IN IT?',None,VIO)
    elif t<c['now']:  # two ordinary germs
        a=c['drop'];im=pool(t);dropgerm(im,t,a+.02,'rod',112,140,c['gone']+.18);dropgerm(im,t,c['drop2']+.02,'coc',192,140,c['gone2']+.12);hbeads(im,t,30)
        v,p=view(im,*keys(t,[(a,(130,176,1.45)),(c['gone'],(118,196,1.55)),(c['drop2'],(150,184,1.42)),(c['gone2'],(182,196,1.55)),(c['now'],(176,190,1.5))]))
        lbl(v,t,a+.05,c['gone']-.03,'DROP A GERM','IN HERE',None,LIME);lbl(v,t,c['gone'],c['drop2']-.04,"IT'S GONE",'',None,RED);lbl(v,t,c['drop2'],c['gone2']-.03,'DROP ANOTHER','',None,LIME);lbl(v,t,c['gone2'],c['now']-.04,'GONE','',None,RED)
    elif t<c['urea']: # this one does not dissolve
        a=c['now'];im=pool(t);h=a+.26;q=t-h;x=150+4*math.sin(t*2);y=lp(10,140,((t-a)/.26)**1.4) if q<0 else 146+84*ss(q,0,.8)+3*math.sin(t*3);R=78*ss(t,c['weapon']+.15,c['weapon']+.75);hbeads(im,t,40,9,140,(x,y,R) if R>5 else None)
        if q>.1:cloud(im,x,y,R,t,.72,1.,14)
        an=1.0*(1-ss(t,h,h+.7))-.12;sp(im,hps(an,t,'m',9),x,y,1,.35*(math.sin(t*44)>.3)*(0<q)*(R<30));splash(im,150,140,q,30,170,3)
        if 0<q and R<60:fizz(im,x,y,t,h,.9,20,30,44,8)
        v,p=view(im,*keys(t,[(a,(150,176,1.3)),(h+.6,(150,214,1.45)),(c['weapon'],(150,222,1.5)),(c['urea'],(150,230,1.72))]));lbl(v,t,a+.06,c['weapon']-.04,'WATCH THIS ONE','H. PYLORI',None,VIO);lbl(v,t,c['weapon'],c['urea']-.05,'IT CARRIES ITS','OWN WEAPON',None,BLU)
    elif t<c['swims']: # urea in, ammonia out, acid neutralised
        a=c['urea'];im,(bx,by),S_=ureashot(t);v,p=view(im,*keys(t,[(a,(166,214,1.9)),(a+.5,(162,214,1.36)),(c['amm'],(158,214,1.26)),(c['swims'],(156,214,1.13))]))
        lbl(v,t,a+.06,c['turns']-.04,'IT TAKES UREA','',None,(240,138,28));lbl(v,t,c['turns'],c['amm']-.05,'TURNS IT INTO','AMMONIA',None,BLU);lbl(v,t,c['amm'],c['swims']-.05,'AMMONIA','KILLS ACID',None,BLU)
        if t<c['turns']:tag(v,VW/2,34,'UREA IN',(255,190,90))
        elif t<c['amm']:tag(v,VW/2,34,'AMMONIA OUT',(140,214,255))
        else:tag(v,VW/2,34,'ACID CANCELLED',(214,238,240))
    elif t<c['drills']: # swimming in its cloud
        a=c['swims'];q=t-a;ro=q*150;im=pool(t,-40,ro);x=lp(96,176,ss(t,a,c['drills']));y=220+16*math.sin(q*2.6);R=66;hbeads(im,t,46,14,-10,(x,y,R),1.25,190);cloud(im,x,y,R,t,.74,1.,16);sp(im,hps(.35*math.cos(q*2.6),t,'m',13),x-4,y);r=np.random.default_rng(3)
        for i in range(16):
            u=(q*1.2+i/16)%1;an=r.uniform(-1.3,1.3);xx,yy=x+R*1.02*math.cos(an)-50*u,y+R*.75*math.sin(an)-14*u;bl(im,xx,yy,3.2*(1-u*.6),PAL_,(60,90,100))
        v,p=view(im,*keys(t,[(a,(110,216,1.35)),(c['cloud'],(150,216,1.42)),(c['drills'],(166,220,1.6))]));lbl(v,t,a+.06,c['drills']-.05,'IT SWIMS INSIDE','ITS OWN CLOUD',None,BLU)
    elif t<c['feel']:  # drill through mucus and stay
        a=c['drills'];L=c['down']+.45-a;im,mt=wall(t);
        def pos(u):u=cl(u);return 78+34*(1-u)**1.4+6*math.sin(u*26)*(1-u*.7),lp(70,212,u)
        u=cl((t-a)/L)**.9;k=[pos(z) for z in np.linspace(0,u,40)];k=[z for z in k if z[1]>mt[int(cl(z[0],0,W-1))]]
        if len(k)>2:
            d,_=polyd(X_,Y_,k);f=.55*(1-ss(t,c['stays'],c['stays']+1.));w=(d<7.5)&(Y_>mt[None])&WA['lum'];z=w&(TIL<f+.2);im[z]=(im[z]*.45+np.array([10,50,70])*.5).astype(np.uint8);z=w&(d>6)&(TIL<f+.2);im[z]=(190,250,240)
        bounce(im,t,mt,18);col=t>=c['stays']-.05;x,y=pos(u)
        if not col:
            cloud(im,x,y,20,t,.8,.8,4);gx=pos(u+.03);an=math.atan2(gx[1]-y+.01,gx[0]-x) if u<.97 else lp(1.2,.4,ss(t,a+L,a+L+.3));sp(im,hps(an,t,'s',15),x,y)
        else:colony(im,t,11,(c['stays']+.25,c['feel']-c['stays']-.45))
        v,p=view(im,*keys(t,[(a,(130,120,1.7)),(a+L*.5,(104,170,1.8)),(a+L,(96,206,1.7)),(c['where'],(110,196,1.35)),(c['stays'],(140,206,1.18)),(c['feel'],(148,214,1.13))]));gauge(v,t,a+.1,1.)
        lbl(v,t,a+.06,c['down']-.04,'IT DRILLS','THROUGH THE SLIME',None,(40,150,140));lbl(v,t,c['down'],c['where']-.04,'DOWN TO','THE WALL',None,VIO);lbl(v,t,c['where'],c['stays']-.04,'THE ACID CAN\'T','REACH IT HERE',None,LIME);lbl(v,t,c['stays'],c['feel']-.05,'IT STAYS THERE','FOR YEARS' if t>c['years'] or 1 else '',None,VIO)
        if t>c['stays']+.1:
            n=1+int((t-c['stays']-.1)*7);y=70;w=74;x=VW-w-14;v[y+3:y+59,x+3:x+w+3]=(8,8,12);v[y-1:y+57,x-1:x+w+1]=(18,14,22);v[y:y+56,x:x+w]=(246,241,226);v[y:y+18,x:x+w]=(206,48,52);txt(v,(x+w//2,y+9),'YEAR',SK,(255,240,230),'mm');fl=((t-c['stays']-.1)*7)%1;txt(v,(x+w//2,y+37),str(n),VT(32),(22,18,30),'mm')
            if fl<.4:yy=int(lp(y+18,y+54,fl/.4));v[yy:yy+3,x:x+w]=(150,140,130)
    elif t<c['but']:  # he feels nothing
        a=c['feel'];im=man(t,.35,ss(t,a+.05,a+.3));v,p=view(im,*keys(t,[(a,(150,238,1.10)),(c['but'],(151,244,1.14))]));lbl(v,t,a+.05,c['but']-.05,"YOU DON'T",'FEEL IT',None,(40,150,140),190)
    elif t<c['stress']: # the slime thins, the acid gets in
        a=c['but'];th=ss(t,c['thin']-.2,c['thin']+.95);m=lp(1,.16,th);sg=lp(0,.42,ss(t,c['acid']+.05,c['day']))+.58*ss(t,c['day']+.1,c['hole']+.3);im,mt=wall(t,m,sg,th);colony(im,t,11,None,None,sg,14,th)
        if t>c['acid']-.2:
            r=np.random.default_rng(8)
            for i in range(30):
                q=(t*r.uniform(.9,1.5)+r.uniform())%1;j=int(sg*19);pf=118*max(.02,sg)**1.15;x=CX+r.normal(0,20+14*sg);y=lp(90,218+pf*math.exp(-abs((x-CX)/(16+50*sg**.7+1))**3)-6,q**1.2);bl(im,x,y,3.6,ACP)
            fizz(im,CX,222+90*sg,t,c['acid'],c['stress']-c['acid'],60,30+16*sg,50,4)
        q=t-c['hole'];dx,dy=shake(q,5);z=keys(t,[(a,(100,206,1.5)),(c['thin'],(130,206,1.25)),(c['thin']+.8,(150,204,1.2)),(c['acid']+.5,(152,232,1.5)),(c['day'],(152,240,1.5)),(c['ulcer'],(152,262,1.13)),(c['stress'],(152,262,1.17))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);gauge(v,t,a-1,m if t<c['acid'] else m*(1-ss(t,c['acid'],c['acid']+.5)))
        lbl(v,t,a+.05,c['thin']-.04,'BUT YOUR','WALL DOES',None,RED);lbl(v,t,c['thin'],c['acid']-.04,'THE SLIME','GETS THIN',None,(40,150,140));lbl(v,t,c['acid'],c['day']-.04,'THE ACID','GETS IN',None,LIME);lbl(v,t,c['day'],c['ulcer']-.04,'ONE DAY',"THERE'S A HOLE",None,RED);lbl(v,t,c['ulcer'],c['stress']-.05,"THAT'S AN ULCER",'',p(CX,334),RED)
        if t>c['hole']:edge(v,(200,30,40)) if q<.35 else 0
    elif t<c['usual']: # wrong answers
        a=c['stress'];im=BOWL.copy();steam(im,t,150,270);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['usual'],(150,256,1.22))]));b=card(v,t-a-.05,"IT'S JUST",'STRESS',40);cross(v,t-a-.55,*b)
        if t>c['spicy']:b=card(v,t-c['spicy'],"IT'S THE",'SPICY FOOD',132);cross(v,t-c['spicy']-.62,*b)
    elif t<c['pain']:  # cause 1
        a=c['usual'];im=np.roll(MU,int(t*12),1).copy();k=TIL<.35;im[k]=(im[k]*.6).astype(np.uint8);cloud(im,158,216,118,t,.9,1.,18);sp(im,HPS['h'][int(t*8)%12],136,216+3*math.sin(t*3));v,p=view(im,*keys(t,[(a,(160,216,1.5)),(a+.5,(158,216,1.18)),(c['pain'],(158,216,1.13))]));lbl(v,t,a+.05,c['pain']-.05,'USUAL REASONS:','THIS GERM',None,VIO);tag(v,VW/2,36,'H. PYLORI',(236,170,250))
    elif t<c['block']: # cause 2
        a=c['pain'];im=tablets(t,a);v,p=view(im,*keys(t,[(a,(150,212,1.3)),(a+.45,(150,214,1.12)),(c['block'],(150,216,1.16))]));lbl(v,t,a+.05,c['block']-.05,'OR YOUR','PAINKILLERS',None,RED)
    elif t<c['he']:    # blocking acid leaves the germ
        a=c['block'];k=ss(t,a+.1,a+1.0);im=stomach(t,lp(198,246,k),1,1,lp(26,23,k),lp(1,.25,k));z=keys(t,[(a,(160,212,1.13)),(c['find']-.05,(150,220,1.18)),(c['find']+.35,(116,262,2.3)),(c['he'],(114,262,2.4))]);v,p=view(im,*z)
        if t<c['find']+.1 and t>a:
            q=ss(t,a,a+.25)
            for i in range(9):bl(im,0,0,1,ACP)
        if t>c['find']+.05:
            q=ss(t,c['find']+.05,c['find']+.3);x,y=p(HX,HY);R=int(lp(150,82,q));cv2.circle(v,(x,y),R+3,(10,8,14),9);cv2.circle(v,(x,y),R+3,(150,170,184),6);cv2.circle(v,(x,y),R+1,(236,248,252),1)
            for s1,s2 in((-1,0),(1,0),(0,-1),(0,1)):cv2.line(v,(x+s1*(R-14),y+s2*(R-14)),(x+s1*(R-2),y+s2*(R-2)),(255,70,80),3)
        lbl(v,t,a+.05,c['find']-.04,"DON'T JUST",'BLOCK THE ACID',None,LIME);lbl(v,t,c['find'],c['he']-.05,'FIND IT','',None,VIO)
    elif t<c['kill']:  # breath test
        a=c['he'];f=lp(.0,1,ss(t,a+.2,c['ifs']-.1));im,(bx,by)=breath(t,a,f);v,p=view(im,*keys(t,[(a,(140,250,1.12)),(c['ifs']-.1,(152,262,1.18)),(c['kill'],(166,284,1.28))]));lbl(v,t,a+.05,c['ifs']-.04,'HE BREATHES','INTO A BAG',None,BLU,34);lbl(v,t,c['ifs'],c['kill']-.04,"IF IT'S THERE",'',None,RED,84)
        if t>c['ifs']:stat(v,t,c['ifs'],'YES','H. PYLORI',(255,84,92),134,36)
    elif t<c['tog']:   # four medicines
        a=c['kill'];im=fourmed(t,a+.04,c['tog']);v,p=view(im,150,214,1.12)
        for i in range(4):
            if t>a+.14+i*.16:
                x,y=p(102,92+i*66);n=int((t-a-.14-i*.16)*60);txt(v,(x,y-15),NMS[i][:n],VT(32),NC[i],'la',(6,8,14))
        lbl(v,t,a+.05,c['four']-.03,'KILL IT','',None,RED);lbl(v,t,c['four'],c['tog']-.03,'FOUR MEDICINES','TOGETHER',None,(40,150,140))
    elif t<c['test']:  # together they clear the colony
        a=c['tog'];sg=1.;im,mt=wall(t,.35,sg,1.,.45);colony(im,t,11,None,a+.10,sg,thin=1.);yf=60+(t-a)*560
        for i,p_ in enumerate((PK,GRP,YL,WHT)):
            d=yf-i*24-Y_+7*np.sin(X_/19+t*5+i);op=WA['st'][19][1];k=op&(d>0)&(d<24)&(TIL<.8*(1-d/24)+.1);im[k]=(im[k]*.3+p_[3]*.7).astype(np.uint8);k=op&(d>0)&(d<2.5);im[k]=p_[4]
        r=np.random.default_rng(2)
        for i in range(44):
            x=r.uniform(20,280);y=yf-r.uniform(0,110)
            if y<SFX[int(x)]-3:bl(im,x,y,3.4,(PK,GRP,YL,WHT)[i%4],(20,20,30))
        v,p=view(im,*keys(t,[(a,(150,210,1.13)),(c['test'],(150,212,1.2))]));lbl(v,t,a+.02,c['test']-.05,'TOGETHER','',None,(40,150,140))
    elif t<c['feel2']: # test again
        a=c['test'];im=calendar(t,a,c['month']+.35);v,p=view(im,*keys(t,[(a,(150,196,1.12)),(c['feel2'],(150,200,1.18))]));lbl(v,t,a+.05,c['feel2']-.05,'TEST AGAIN','A MONTH LATER',None,BLU)
    elif t<c['end']:   # better is not gone
        a=c['feel2'];s=1.5*ss(t,a+.1,a+.45)*(1-.8*ss(t,c['same']+.15,c['same']+.5));L=ss(t,c['same']-.12,c['same']+.12);im=man(t,s,L,1.,gz=(0,-1.6 if t>c['same']+.2 else 0),brow=.6*(t>c['same']+.2),red=L if t>c['same']+.2 else 0)
        v,p=view(im,*keys(t,[(a,(150,130,1.75)),(c['same']-.15,(150,140,1.6)),(c['same']+.25,(154,340,1.25)),(c['end'],(150,350,1.42))]));lbl(v,t,a+.05,c['same']-.04,'FEELING BETTER','',None,(40,150,140));lbl(v,t,c['same'],c['end']-.05,"ISN'T THE SAME",'AS GONE',None,RED)
    else:              # loop
        a=c['end'];me=DUR-.30;h2=a+.42;im=stomach(t,198,1+2*math.exp(-abs(t-h2-.1)*3),1,26,meat=(me,me+.43) if t>me-.1 else (a-.05,h2));v,p=view(im,*keys(t,[(a,(164,206,1.13)),(c['just']-.15,(162,208,1.15)),(c['just']+.35,(120,258,2.1)),(DUR-.42,(118,260,2.2)),(DUR-.02,(164,206,1.13))]));lbl(v,t,a+.05,c['just']-.04,'IT CAN','DISSOLVE MEAT',None,LIME);lbl(v,t,c['just'],DUR-.12,"IT JUST CAN'T",'DISSOLVE THIS',None,VIO)
    return cuts(v,t,C,['drop','now','urea','swims','drills','feel','but','stress','usual','pain','block','he','kill','tog','test','feel2','end'])
if __name__=='__main__':main('pylori',frame,DUR,sys.argv)
