"""Waters break, feet first. A foot is a bad cork: the cord slides past, the baby leans on it, the heart slows. Glove on, lift him off."""
import sys;sys.path.insert(0,'/home/claude/px/vid/loosecork')
from kit import *
import kit
from facepe import paint
_b=kit._b;A_='/home/claude/px/vid/loosecork/a/';pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
X,Y=X_,Y_;RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(22,14,30)
C,DUR=cues('loosecork',dict(mid=('and the midwife',0,-.08),glove=('shes already',0,-.08),what=('what is',0,-.08),most=('most babies',0,-.08),cork=('and a head',0,-.08),noth=('nothing gets',0,-.08),this=('but this',0,-.08),bot=('bottom first',0,-.08),foot=('with one foot',0,-.08),br=('thats a',0,-.06),terr=('and a foot',0,-.08),so=('so when',0,-.08),rush=('rushes out',0,-.06),carry=('it can carry',0,-.02),cord=('the cord',0,-.05),slide=('it slides',0,-.05),past=('past the',0,-.05),now=('now the baby',0,-.08),drops=('drops and',0,-.04),lean=('leans on',0,-.05),his=('and that cord',0,-.08),pin=('its pinched',0,-.06),bones=('and her bones',0,-.05),heart=('his heart',0,-.08),slows=('slows down',0,-.05),wait=('wait for',0,-.08),each=('each one',0,-.05),harder=('it harder',0,-.05),ask=('ask her',0,-.08),chk=('and check',0,-.06),right=('right now',0,-.04),soft=('a soft',0,-.08),puls=('often',0,-.04),thats=('thats the cord',0,-.05),call=('then you',0,-.08),keep=('keep that',0,-.08),lift=('and lift',0,-.05),off=('off the cord',0,-.04),knees=('get her',0,-.08),chest=('chest down',0,-.05),cs=('and go',0,-.08),none=('nothing there',0,-.08),beat=('heartbeat steady',0,-.06),good=('good now',0,-.05),smile=('now the midwife',0,-.08)),1.35)
LOOP=DUR-.42
WB=pk('womb');PP=pk('people');RM=pk('room');MI=pk('misc');HN=pk('hands')
TEAL=(60,214,190);GOL=(255,196,84);HOT=(255,86,96)
SP=lambda a:(a[...,:3].copy(),a[...,3]>0)
NEAR=[dict(cav=SP(d['cav']),wall=SP(d['wall'])) for d in WB['near']];FAR=[dict(cav=SP(d['cav']),wall=SP(d['wall']),bag=SP(d['bag'])) for d in WB['far']]
NBG,FBG,BG=WB['nbg'],WB['fbg'],WB['bg'];FF=[(d['im'],d['m']) for d in WB['FF']];NF=[(d['im'],d['m']) for d in WB['NF']];HD=[SP(a) for a in WB['HD']]
_in=NEAR[0]['cav'][1]|NEAR[0]['wall'][1]|(Y>306);HNh=[(a[...,:3].copy(),(a[...,3]>0)&_in) for a in WB['HN']];del WB
_r=np.random.default_rng(5);MOT=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(3,11),_r.uniform(0,6.3),int(_r.integers(3))) for _ in range(46)]
WAT=hx('0a2c5c 124a84 1e6eac 3496cc 62bce2 a4e0f4 f2ffff')
# ---------------------------------------------------------------- timelines
def slow(T):
    """0 steady .. 1 slow, deeper with each squeeze"""
    c=C;T=np.asarray(T,float);S=lambda a,b:(lambda k:k*k*(3-2*k))(np.clip((T-a)/(b-a),0,1));k=.30*S(c['pin'],c['pin']+.7)+.55*S(c['heart']+.1,c['slows']+.5);q=np.where((T>c['wait'])&(T<c['ask']),np.clip(np.sin(np.pi*(((T-c['wait']-.1)/1.35)%1)),0,1)**1.4*.22,0)
    return np.clip(k+q,0,1.1)*(1-S(c['lift']+.45,c['knees']+.5))
_ts=np.arange(0,DUR+2,1/30);_fl=np.array([1-.3*ss(x,C['lean'],C['lean']+.4)-.7*ss(x,C['pin'],C['pin']+.35)+ss(x,C['lift']+.35,C['off']+.3) for x in _ts]);_ph=np.cumsum(np.clip(_fl,0,1))*46/30;_hb=np.cumsum(2.3-1.35*slow(_ts))/30
flow=lambda t:float(np.interp(t,_ts,_fl));phase=lambda t:float(np.interp(t,_ts,_ph));hbt=lambda t:float(np.interp(t,_ts,_hb))
def cont(t,a,T=1.35):return max(0,math.sin(math.pi*(((t-a)/T)%1)))**1.4 if t>=a else 0.
# ---------------------------------------------------------------- instruments
_hp=lambda s,x,y:np.array([(x+s*math.sin(a)**3,y-s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in np.linspace(0,6.28,26)]).round().astype(np.int32)
_tn=[noise(1,3000,s,k)[0] for s,k in((3,5),(12,6))]
def trace(v,t,q=1.,big=0.):
    """the baby's heartbeat on a strip: high and steady, or down"""
    if q<=0:return
    x,w=26,VW-52;h=int(50+16*big);y=int(lp(-80,26,q));L=float(slow(t));bad=L>.45;c1=(255,96,104) if bad else (120,250,210);fr=HOT if bad else TEAL
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);p=v[y:y+h,x:x+w];p[:]=(34,14,30) if bad else (12,26,40);g=(64,26,46) if bad else (22,48,64);o=int(t*30)%10
    p[16::8,40:]=g
    for i in range(40+(10-o)%10,w,10):p[14:,i]=g
    v[y:y+2,x:x+w]=fr;txt(v,(x+44,y+5),"BABY'S HEART",SK,(236,220,226));b=hbt(t)%1;s=12+4.5*math.exp(-b*6);cv2.fillPoly(v,[_hp(s+2,x+20,y+h//2)],(10,6,14));cv2.fillPoly(v,[_hp(s,x+20,y+h//2)],(240,60,84) if not bad else (186,44,84));cv2.circle(v,(x+16,y+h//2-5),2,(255,196,200),-1)
    i=np.arange(w-46);T=t-(w-46-i)/30.;n=(T*30).astype(int)%3000;yy=y+21-2.2*_tn[0][n]-1.6*_tn[1][n]+(slow(T) if t<C['none'] else 0)*(h-29);c=np.stack([x+42+i,np.clip(yy,y+15,y+h-3)],1).round().astype(np.int32);cv2.polylines(v,[c],False,tuple(int(k*.4) for k in c1),4);cv2.polylines(v,[c],False,c1,2);cv2.circle(v,tuple(int(k) for k in c[-1]),3,(255,255,250),-1)
def arr(v,x,y,dx,dy,s=1.,c=GOL):
    n=math.hypot(dx,dy);u=np.array([dx,dy])/n;w=np.array([-u[1],u[0]]);p=np.array([x,y],float);q=[p,p-u*9*s+w*8*s,p-u*9*s+w*3.2*s,p-u*24*s+w*3.2*s,p-u*24*s-w*3.2*s,p-u*9*s-w*3.2*s,p-u*9*s-w*8*s];q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,True,OL,4);cv2.fillPoly(v,q,c)
def tick(v,x,y,q,c=TEAL,s=1.):
    if q<=0:return
    P=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w,cc in((9,OL),(5,c)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
def ring(v,p,r,t,c=GOL,ry=None):
    r=r+2.5*math.sin(t*11);x,y=int(p[0]),int(p[1]);ax=(int(r),int((ry or r)+2.5*math.sin(t*11)));cv2.ellipse(v,(x,y),ax,0,0,360,OL,5);cv2.ellipse(v,(x,y),ax,0,0,360,c,2)
# ---------------------------------------------------------------- the cord: a twisted rope with blood beads in it
_CB=hx('4a2438 7a4a62 a87488 cca0a4 e6c6bc f6e2d2 fffaf0');_CD=hx('2c1c3c 4c3a62 706088 948aa8 b4b0c4 d4d2de f0f0f6')
def spline(P,n=60):
    P=np.array(P,float);Q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]);o=[]
    for i in range(1,len(Q)-2):
        u=np.linspace(0,1,n,endpoint=False)[:,None];a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.concatenate(o+[P[-1:]])
def rope(im,P,r,ph,pinch=None,dusk=0.,a=0.,b=1.,shift=0.,no=None):
    """P dense points; pinch=(x,y,half length,amount) flattens it there; a..b part of the length"""
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=s[-1];S=np.arange(a*L,b*L,.5);x=np.interp(S,s,P[:,0]);y=np.interp(S,s,P[:,1]);dx=np.gradient(x);dy=np.gradient(y);n=np.hypot(dx,dy)+1e-9;nx,ny=-dy/n,dx/n;R=np.full(len(S),float(r))
    if pinch:R*=1-pinch[3]*np.exp(-(((x-pinch[0])**2+(y-pinch[1])**2)/pinch[2]**2))
    m=int(math.ceil((r+1.8)*2.4));w=np.linspace(-1,1,2*m+1);RR=(R+1.7)[:,None];off=w[None]*RR;u=off/R[:,None];px=np.rint(x[:,None]+nx[:,None]*off).astype(int);py=np.rint(y[:,None]+ny[:,None]*off).astype(int)
    k=(px>=0)&(px<W)&(py>=0)&(py<H)
    if no is not None:k&=~no[np.clip(py,0,H-1),np.clip(px,0,W-1)]
    uc=np.clip(u,-1,1);th=np.arcsin(uc);zz=np.sqrt(1-uc**2);S2=(S+shift)[:,None];K=1/(r*1.05);phi=S2*K+th
    lit=(nx[:,None]*uc*-.55+ny[:,None]*uc*-.62+zz*.62);v=.30+.62*np.clip(lit,-.3,1)+.10*np.sin(phi*1.)
    pal=_CB if dusk<.5 else _CD;d=RIM[py%H,px%W];c=pal[np.clip((v*len(pal)+(d-.5)*.8).astype(int),0,len(pal)-1)].astype(float)
    ve=np.cos(phi)>.80;c[ve]=(np.array([66,92,190])*(.55+.6*np.clip(v,0,1))[...,None])[ve];ar_=np.cos(phi-2.3)>.93;c[ar_]=(np.array([222,58,70] if dusk<.5 else [120,60,110])*(.55+.6*np.clip(v,0,1))[...,None])[ar_]
    if r>7:                                               # the window: red beads running through
        g=np.abs(uc)<.46;c[g]=np.array([86,12,30] if dusk<.5 else [50,20,56]);c[(np.abs(uc)>.38)&g]=(44,6,22);sp=max(6.,r*1.25);q=((S2-ph*r/7.)%sp)-sp/2;bd=(q**2+(off)**2)<(max(1.7,.37*r))**2*np.minimum(1,(R/r)[:,None]**2);c[bd]=np.array([232,52,56] if dusk<.5 else [128,50,104]);hl=((q+.12*r)**2+(off+.10*r)**2)<(.14*r)**2;c[hl&bd]=np.array([255,170,150] if dusk<.5 else [190,130,180])
    c[np.abs(u)>1]=(30,8,28);im[py[k],px[k]]=np.clip(c,0,255).astype(np.uint8)[k]
def ncord(L,dy=0.,t=0.,sway=1.):
    """near view: from the placenta down the left wall, round the loop (lowest point y=L), back up behind the leg"""
    s=1.6*math.sin(t*2.1)*sway;f=lambda a:lp(110,L,a);return spline([(62,10),(74,70),(82,f(.30)),(88,f(.55)),(95+s*.3,f(.80)),(104+s,L-14),(119+s,L),(134+s,L-16),(143,L-62),(152,L-120),(172,150)],24)
def fcord(L,t=0.):
    s=1.1*math.sin(t*2.1);f=lambda a:lp(200,L,a);return spline([(106,102),(72,150),(59,f(.05)),(66,f(.38)),(92,f(.68)),(118+s*.3,f(.90)),(127+s,L-5),(136+s,L),(145+s,L-12),(149,L-60),(150,290)],22)
# ---------------------------------------------------------------- the womb
def cp(im,s,dx=0,dy=0):
    a,m=s;dx,dy=int(round(dx)),int(round(dy))
    if dx or dy:
        A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    cv2.copyTo(a,m.astype(np.uint8),im)
def motes(im,t,m=None):
    for x,y,s,p,k in MOT:
        yy=int((y-t*s)%H);xx=int(x+5*math.sin(t*.7+p))%W
        if m is None or m[yy,xx]:im[yy:yy+1+k//2,xx:xx+1+k//2]=((130,110,220),(190,176,250),(84,70,170))[k]
def glow(im,m,q,t,y0=30,span=400):
    if q<=0:return
    f=((t*1.1)%1)*span+y0;w=np.exp(-((Y-f)/46.)**2)*.7+.45;k=m&(RIM<q*w);im[k]=np.minimum(255,im[k].astype(int)+[60,40,20]).astype(np.uint8)
def fluid(im,m,t,lev):
    """clear waters inside: a cool tint below the level"""
    k=m&(Y>lev)&(RIM<.46+.10*np.sin(Y/9+t*3+X/23));im[k]=(im[k]*.45+np.array([40,104,170])*.55).astype(np.uint8);e=m&(np.abs(Y-lev-2*np.sin(X/11+t*6))<1.2);im[e]=(170,226,246)
def spray(im,t,q,xo,yo,ro,k=1.,n=150,seed=8):
    """waters rushing down through the opening"""
    r=np.random.default_rng(seed)
    for i in range(n):
        T0=r.uniform(.45,.95);u=((q/T0+r.uniform())%1);on=q-u*T0;x=xo+r.uniform(-1,1)*ro*(1+.12*u);y=yo-46+30*u+210*u*u*k;R=r.uniform(1.4,4.2)
        if on>0 and on<k*1.5 and y<H+4:cv2.circle(im,(int(x),int(y)),int(R)+1,(10,30,74),-1);cv2.circle(im,(int(x),int(y)),int(R),tuple(int(z) for z in WAT[2+i%4]),-1);im[int(np.clip(y-1,0,H-1)),int(np.clip(x-1,0,W-1))]=(242,255,255)
def farv(t,dy=0.,sq=0.,L=None,wat=None,bag=False,pin=0.,baby=None,hrt=False):
    im=FBG.copy();motes(im,t);d=FAR[int(round(cl(sq)*6))];cp(im,d['cav']);dk=1-flow(t)
    if wat is not None:fluid(im,d['cav'][1],t,wat)
    if L:P=fcord(L,t);rope(im,P,6.,phase(t),None,dk)
    f=(baby or FF)[int(t*2.4)%len(baby or FF)];cp(im,f,0,dy+2*sq)
    if hrt:
        b=hbt(t)%1;s=8+4*math.exp(-b*6);x,y=134,int(204+dy);k=(np.hypot(X-x,Y-y)<s*1.9+8*(1-math.exp(-b*3)))&(RIM<.40*math.exp(-b*2.5)+.12);im[k]=(255,120,120);cv2.fillPoly(im,[_hp(s+2,x,y)],(60,6,20));cv2.fillPoly(im,[_hp(s,x,y)],(236,48,66) if slow(t)<.45 else (160,44,96));cv2.circle(im,(x-3,y-4),1,(255,210,210),-1)
    if L and L>400:rope(im,P,6.,phase(t),(105,396,15,.62*pin),dk,.28,.66)
    if bag:cp(im,FAR[0]['bag'],0,1.4*math.sin(t*3))
    cp(im,d['wall']);glow(im,d['wall'][1],sq*.8,t);return im
def nearv(t,dy=0.,sq=0.,L=None,pin=0.,baby=None,hand=None,bab_dx=6,wat=None,pr=8.,order=0):
    """hand=(kind,tip x,tip y,scale,rot)"""
    im=NBG.copy();motes(im,t,Y<250);d=NEAR[int(round(cl(sq)*6))];cp(im,d['cav']);dk=1-flow(t)
    if wat is not None:fluid(im,d['cav'][1],t,wat)
    if L:P=ncord(L,dy,t);rope(im,P,pr,phase(t),None,dk,0. if L<270 else .60,1.)
    f=(baby or NF);f=f[int(t*2.4)%len(f)];bx,by=int(round(bab_dx if baby is None else 0)),int(round(dy+2*sq));cp(im,f,bx,by)
    if hand and not order:glv(im,*hand)
    if L and L>=270:A=np.float32([[1,0,bx],[0,1,by]]);bm=cv2.warpAffine(f[1].astype(np.uint8),A,(W,H),flags=0)>0;rope(im,P,pr,phase(t),(92,298,22,.66*pin),dk,0.,.56);rope(im,P,pr,phase(t),None,dk,.56,1.,0.,bm)
    if hand and order:glv(im,*hand)
    cp(im,d['wall']);glow(im,d['wall'][1]&(Y<318),sq,t);return im
def glv(im,kind,x,y,sc=.80,rot=0.):
    """gloved hand from below; the point between the two fingertips lands on x,y"""
    d=HN[kind];a,m=d['im'],d['m'];tx,ty=(123,14) if kind=='two' else (119,45);h,w=m.shape;A=cv2.getRotationMatrix2D((tx,ty),rot,sc);A[0,2]+=x-tx;A[1,2]+=y-ty;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)
    o=(cv2.dilate(mm,np.ones((3,3)))>0)&(mm==0);im[o]=(6,26,34);cv2.copyTo(aa,mm,im)
# ---------------------------------------------------------------- squeeze, close up: bone on the left, baby on the right
def _cu():
    rr=np.hypot((X-338)/1.0,(Y-262)/1.25);n=noise(H,W,7,4);v=.98-.62*np.clip(rr/196,0,1)**2.2-.10*(Y-120)/400+.02*n;b=ramp(np.clip(v,0,.99),hx('3c1426 682638 924246 b65e54 d2806c e69c84 f2b69a fad0b4 ffe4ce fff2e4'),.8);m=rr<196;b[m&(rr>193.5)]=(34,10,22)
    bg=ramp(np.clip(.26+.08*noise(H,W,22,5)+.10*np.sin(Y/17+noise(H,W,30,6)*2),0,.99),hx('100414 220a22 3a1230 561c3e 782a4a a03e54'),.9).astype(np.uint8);q=noise(H,W,5,8);ex=62+5*np.sin(Y/47.)+9*np.cos((Y-262)/90.);k=X<ex;d=ex-X;r=X/70.
    vb=np.where(d<13,.84-.030*d+.02*n,np.where(q>.15,.26+.05*q,.64+.03*n));bn=ramp(np.clip(vb,0,.99),hx('3a2a2c 6a4e44 987658 c09c74 dcc094 f0dcb4 fbf0d6 fffcf0'),.8);bg[k]=bn[k];bg[k&(np.abs(d-13)<1)]=(110,70,60);bg[np.abs(d)<1.6]=(26,8,26)
    w=(X>=ex)&(X<ex+26);u=(X-ex)/26;vw=.60-.30*u+.10*np.sin(Y/3.1+u*3+n)+.05*np.sin(Y/11.);wl=ramp(np.clip(vw,0,.99),hx('30101e 5a2036 863650 ae5468 cc7a86 e4a0a2 f4c4be fce0d6 fff2ea'),.8);bg[w]=wl[w];bg[np.abs(X-ex-26)<1.4]=(30,8,24);return bg,b.astype(np.uint8),m,ex
CUB,CUS,CUM,CUX=_cu()
def closeup(t,k):
    """k 0 open .. 1 pinched flat"""
    im=CUB.copy();motes(im,t,X>100);P=spline([(150+6*math.sin(t*1.7),-20),(lp(146,134,k),90),(lp(140,102,k),200),(lp(140,100,k),262),(lp(140,102,k),324),(lp(148,134,k),430),(152+6*math.sin(t*1.5+1),545)],40)
    rope(im,P,27.,phase(t)*1.0,(100,262,92,.80*k),1-flow(t));cp(im,(CUS,CUM),lp(74,-33,k));return im
# ---------------------------------------------------------------- people
_sc={}
def standing(im,i,x,y,sc=.68):
    key=(i,sc)
    if key not in _sc:
        a,m=PP['mid'][i];h,w=m.shape;s=(int(w*sc),int(h*sc));b=cv2.resize(a,s,interpolation=0);k=cv2.resize(m.astype(np.uint8),s,interpolation=0)>0;b=np.pad(b,((2,2),(2,2),(0,0)));k=np.pad(k,2);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;b[o]=OL;hh=k.shape[0];q=k.copy();q[:hh-20]=False;b[q]=(b[q]*.16+np.array([14,18,40])).astype(np.uint8);_sc[key]=(b,k|o)
    b,k=_sc[key];h,w=k.shape;x0,y0=int(x-w/2),int(y-h);xa,xb=max(0,x0),min(W,x0+w);ya,yb=max(0,y0),min(H,y0+h)
    if xb>xa:s=b[ya-y0:yb-y0,xa-x0:xb-x0];q=k[ya-y0:yb-y0,xa-x0:xb-x0];im[ya:yb,xa:xb][q]=s[q]
def scene(t,i=5,x=236,bed=True):
    im=RM['wall'].copy()
    for j in range(10):a,b,s,p,k=MOT[j];xx=int(100+(a*.5+t*s)%130);yy=int(70+(b*.5+t*s*.5)%180);im[yy,xx]=np.minimum(255,im[yy,xx].astype(int)+60)
    for j in range(6):yy=184+j*5;xx=int(100+(j*37+t*14*(1+j%3))%98);im[yy,xx:xx+7]=(196,240,246)
    if i is not None:standing(im,i,x,438+int(round(.7*math.sin(t*1.9))))
    if bed:f,m=RM['bed'][int(round(1+math.sin(t*1.8)))];cv2.copyTo(f,m.astype(np.uint8),im)
    return im
def splash(im,T):
    """waters: pour off the end of the mattress, hit the floor at .2 s"""
    x0,y0,y1=226,420,470;p=ss(T,.16,1.3)
    if T>.18:
        e=((X-x0+6)/(18+66*p))**2+((Y-y1)/(3+9.5*p))**2+.10*np.sin(X/5+Y/3);k=e<1;v=.40+.16*np.sin(X/8-T*9)-.02*(Y-y1)+.25*(np.abs(e-.55-.2*math.sin(T*8))<.08);im[(e<1.22)&~k]=(26,22,60);im[k]=ramp(np.clip(v,0,.99),WAT,.9)[k]
    top=y0+(max(0,T-.95)*170);bt=min(y1,y0+16+T*T*900+T*70);
    if top<y1:
        wd=lambda y:9-3*(y-y0)/50+1.5*np.sin(y/4.-T*30);k=(Y>top)&(Y<bt)&(np.abs(X-x0-2*np.sin(Y/7-T*20))<wd(Y));o=(Y>top-1)&(Y<bt+1.5)&(np.abs(X-x0-2*np.sin(Y/7-T*20))<wd(Y)+1.7);im[o]=(14,40,92);u=(X-x0)/9.;im[k]=ramp(np.clip(.62-.25*u+.18*np.sin(Y/3.-T*50+X),0,.99),WAT,.9)[k]
    if T>.18:
        r=np.random.default_rng(3)
        for i in range(95):
            s0=.18+(0 if i<48 else r.uniform(0,.75));g=T-s0;vx=r.uniform(-120,120);vy=r.uniform(60,230 if i<48 else 130);x=x0+vx*g;y=y1-vy*g+430*g*g;R=r.uniform(1.2,4.0 if i<48 else 2.6)
            if g>0 and y<y1+6*r.uniform(-1,1):cv2.circle(im,(int(x),int(y)),int(R)+1,(14,40,92),-1);cv2.circle(im,(int(x),int(y)),int(R),tuple(int(z) for z in WAT[3+i%4]),-1)
_fc={};d_=PP['face'][0];SKT=dict(mum=np.array([1.1,1.16,1.2]),mid=np.array([.92,.88,.88]));FB=cv2.resize(RM['wall'][40:300,56:206],(W,H),interpolation=0);FB=(FB*.66).astype(np.uint8)
def face(t,kind,smile=0.,worry=0.,gaze=(0,0),eye=.92,dx=0,dy=0):
    e=.08 if (t%2.3)>2.18 else eye;key=(kind,round(smile,1),round(worry,1),round(gaze[0],1),round(gaze[1],1),e)
    if key not in _fc:q=paint(d_['ims'][kind],d_['P'],d_['face'],e,worry,(key[3],key[4]),1.,0.,smile,0.,.2);fm=d_['face'];q[fm]=np.clip(q[fm]*SKT[kind],0,255);_fc[key]=q
    im=FB.copy();A=np.float32([[1,0,round(dx)],[0,1,round(dy+1.5*math.sin(t*1.8))]]);m=cv2.warpAffine(d_['m'].astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(_fc[key],A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);im[cv2.dilate(m,np.ones((3,3)))>0]=OL;cv2.copyTo(a,m,im);return im
# ---------------------------------------------------------------- putting on the glove
def warp(im,a,m,A):aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0);im[(cv2.dilate(mm,np.ones((3,3)))>0)&(mm==0)]=OL;cv2.copyTo(aa,mm,im);return mm>0
def gloving(t,k,st):
    """k: how far the glove is on, st: how far the cuff is stretched"""
    im=FB.copy();d=HN['open'];S=1.12;ox,oy=150-125*S,128+3*math.sin(t*2);A=np.float32([[S,0,ox],[0,S,oy]]);ye=lp(20,262,k);yy=(Y-oy)/S;a=np.where((yy[...,None]<ye),0,0);sk=cv2.warpAffine(d['skin'],A,(W,H),flags=0);gl=cv2.warpAffine(d['glove'],A,(W,H),flags=0);mm=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)
    im[(cv2.dilate(mm,np.ones((3,3)))>0)&(mm==0)]=OL;wv=ye+2.5*np.sin(X/7.+t*8);c=np.where((yy<wv)[...,None],gl,sk);cv2.copyTo(c,mm,im)
    row=int(np.clip(oy+ye*S,0,H-1));xs=np.nonzero(mm[row])[0]
    if len(xs):
        x0,x1=xs[0],xs[-1];cx=(x0+x1)//2;hw=(x1-x0)/2+4;px,py=cx+hw*.4+58*st,row+8+44*st
        if st>.02:q=np.array([(x0-3,row-6),(x1+3,row-10),(px+5,py-4),(px-7,py+9),(x0-2,row+5)],np.int32);cv2.fillPoly(im,[q],(28,154,134));cv2.polylines(im,[q],True,(4,40,46),2);[cv2.line(im,(int(lp(x0,x1,u)),row-4),(int(px-1),int(py+1)),(120,226,204),1) for u in(.35,.6,.85)]
        else:cv2.ellipse(im,(int(cx),row),(int(hw)+1,8),0,0,360,(4,40,46),-1);cv2.ellipse(im,(int(cx),row),(int(hw)-1,6),0,0,360,(44,170,148),-1);cv2.ellipse(im,(int(cx),row-2),(int(hw)-4,3),0,180,330,(188,240,222),1)
        p=HN['pinch'];s2=2.1;tx,ty=p['tip'];A=cv2.getRotationMatrix2D((tx,ty),-18,s2);A[0,2]+=px+1-tx;A[1,2]+=py+2-ty
        if t<C['what']-.30:warp(im,p['im'],p['m'],A)
    return im
# ---------------------------------------------------------------- the bottle
def bottle(t,kind,q):
    im=BG.copy();motes(im,t);B=MI['bot'];m=B['m'];lev=30 if kind=='cork' else 30+58*q;sl=3*math.sin(t*5)*(X-150)/90;k=m&(Y>lev+sl);im[m]=B['air'][m];im[k]=B['wat'][k]
    for i in range(12):                                     # bubbles
        u=(t*(.5 if kind=='cork' else 1.1)+i/12)%1;x=150+(60*math.sin(i*2.3))*(1-u*.0)*min(1,.35+u);y=lp(300,lev+6,u)
        if y>lev+6:cv2.circle(im,(int(x),int(y)),2+i%3,(190,234,248),1)
    im[m&(np.abs(Y-lev-sl)<1.3)]=(240,255,255)
    if kind=='cork':
        a,cm=MI['cork'];dy=int(lp(70,0,ss(q,0,.22)));cp(im,(a,cm),0,dy);g=m&(np.abs(np.abs(X-150)-35)<3)&(Y>300);im[g]=B['air'][g]
    else:
        a,cm=NF[int(t*2.4)%4];dy=lp(-90,8,ss(q,-.05,.16));A=np.float32([[.92,0,16+1.2*math.sin(t*3)],[0,.92,24+dy]]);aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=(cv2.warpAffine(cm.astype(np.uint8),A,(W,H),flags=0)>0)&(np.abs(X-150)<np.interp(Y,[0,254,300],[98,72,34]));cv2.copyTo(aa,mm.astype(np.uint8),im);r=np.random.default_rng(4)
        for i in range(150):                                # past the foot on both sides
            T0=r.uniform(.4,.8);u=(q/T0+r.uniform())%1;sd=(-1,1)[i%2];x=150+sd*(r.uniform(19,33)+max(0,u-.45)*r.uniform(-8,26));y=300+110*u+130*u*u;R=r.uniform(1.2,3.8)
            if q>.12:cv2.circle(im,(int(x),int(y)),int(R)+1,(10,30,74),-1);cv2.circle(im,(int(x),int(y)),int(R),tuple(int(z) for z in WAT[2+i%5]),-1)
        g=m&(np.abs(np.abs(X-150)-36)<1.6)&(Y>296);im[g]=B['air'][g]
    im[B['e']]=OL;im[B['g']]=(255,255,255);im[m&B['rim']&(RIM<.35)]=(200,226,244);return im
# ---------------------------------------------------------------- call for help, knees and chest, theatre
BUTT=pickle.load(open('/home/claude/px/vid/pph/assets_local/props.pkl','rb'))['but']
_bt=[SP(a) if a.shape[2]==4 else (a,a.sum(-1)>0) for a in ([b for b in BUTT] if hasattr(BUTT[0],'ndim') else [np.dstack([b[0],b[1]*255]).astype(np.uint8) for b in BUTT])]
def callb(t,q):
    im=(FB*.8).astype(np.uint8);p=cl((q-.16)/.08)*(1-.5*ss(q,.5,.7));b=_bt[0] if p<.4 else _bt[-1]
    if q>.22:
        for i in range(3):
            r=((q-.22)*1.3+i/3)%1;cv2.circle(im,(150,232),int(70+130*r),(255,150,110),3 if r<.5 else 1)
    a,m=b;h,w=m.shape;x0,y0=150-w//2,238-h//2;xa,ya=max(0,x0),max(0,y0);s=im[ya:y0+h,xa:x0+w];mm=m[ya-y0:,xa-x0:][:s.shape[0],:s.shape[1]];s[mm]=a[ya-y0:,xa-x0:][:s.shape[0],:s.shape[1]][mm]
    d=HN['point'];tx,ty=d['tip'];A=cv2.getRotationMatrix2D((float(tx),float(ty)),-34,1.15);dd=lp(110,0,ss(q,-.05,.17))+5*(1-p);A[0,2]+=152+dd*.8-tx;A[1,2]+=226+dd-ty;warp(im,d['im'],d['m'],A)
    if q>.2 and int(q*7)%2==0:im[:]=np.clip(im.astype(int)+[34,-6,-6],0,255)
    return im
def kneel(t):
    im=RM['wall'].copy();y=360                              # bed seen from the side
    for x in(40,262):cv2.rectangle(im,(x-1,y+44),(x+9,y+92),OL,-1);cv2.rectangle(im,(x,y+44),(x+7,y+91),(150,160,186),-1);cv2.circle(im,(x+4,y+95),8,OL,-1);cv2.circle(im,(x+4,y+95),6,(76,80,110),-1)
    cv2.rectangle(im,(4,y+30),(296,y+46),OL,-1);cv2.rectangle(im,(5,y+31),(295,y+45),(126,138,170),-1);im[y+32:y+35,5:296]=(204,214,232);k=(X>8)&(X<292)&(Y>y)&(Y<y+30);im[(X>6)&(X<294)&(Y>y-2)&(Y<y+31)]=OL;im[k]=ramp(np.clip(.82-.016*(Y-y)+.05*np.sin(X/9+Y/5),0,.99),hx('4a5078 6e76a0 98a2c4 c0c8de e0e6f2 fafcff'),.7)[k]
    a,m=MI['kneel'][int(round(1+math.sin(t*1.9)))];A=np.float32([[.82,0,30],[0,.82,y+2-.82*305]]);warp(im,a,m,A);return im
def doors(t,q):
    im=MI['hall'].copy();x0,x1,y0,y1=38,262,120,440;o=ss(q,.30,.85);im[y0-7:y1,x0-7:x1+7]=OL;im[y0-5:y1,x0-5:x1+5]=(200,210,226);im[y0:y1,x0:x1]=MI['thea'][y0-52:y1-52,x0:x1];w=int(112*(1-.80*o));L=MI['leaf']
    l=cv2.resize(L,(max(4,w),320),interpolation=0);l=(l*(1-.35*o)).astype(np.uint8);im[y0:y1,x0:x0+l.shape[1]]=l[:,::-1];im[y0:y1,x1-l.shape[1]:x1]=l
    im[80:114,84:216]=OL;im[82:112,86:214]=(206,34,56);im[82:84,86:214]=(255,140,140);txt(im,(150,98),'THEATRE',VT(32),(255,244,230),'mm')
    f,m=RM['bed'][int(round(1+math.sin(t*9)))];cp(im,(f,m),lp(-250,-4,ss(q,-.15,1.25)),14+round(abs(math.sin(t*16))));return im
# ---------------------------------------------------------------- the film
NC=(150,318,1.20)
def frame(t):
    c=C;t=float(t);LO,HI=262,398;PINY=34
    if t<c['mid'] or t>=LOOP:                               # the hook: her waters
        T=t if t<LOOP else 0.;im=scene(T,5 if T<.34 else 2);splash(im,T);dx,dy=shake(T-.2,6);v,p=view(im,*[a+b for a,b in zip(keys(T,[(0,(166,308,1.16)),(.5,(172,312,1.2)),(c['mid'],(178,318,1.3))]),(dx,dy,0))])
        if t<LOOP:LB(v,t,.16,c['mid']-.04,'HER WATERS','JUST BROKE',None,BLU,40)
    elif t<c['glove']:                                      # she isn't smiling
        a=c['mid'];k=ss(t,a+.05,a+.3);im=face(t,'mid',-.3,.25*k,(lp(-.4,0,k),lp(.0,-.02,k)),dx=lp(-26,0,k));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['glove'],(150,236,1.34))]));LB(v,t,a+.1,c['glove']-.05,'THE MIDWIFE','ISN\'T SMILING')
    elif t<c['what']:                                       # glove
        a=c['glove'];e=c['what'];k=ss(t,a-.12,a+.75);s=ss(t,a+.75,e-.32)
        if t>e-.30:q=t-e+.30;s=max(0,math.exp(-q*22)*math.cos(q*60))*.5
        dx,dy=shake(t-e+.30,7);v,p=view(gloving(t,k,s),*[x+y for x,y in zip(keys(t,[(a,(150,270,1.12)),(e,(154,300,1.24))]),(dx,dy,0))]);LB(v,t,a+.05,e-.05,'GLOVE GOING ON','',None,GRN,26)
    elif t<c['most']:
        a=c['what'];im=face(t+.4,'mid',-.3,.5,(.1*math.sin(t*3),-.05));d=HN['open'];sc=.86;A=np.float32([[sc,0,122],[0,sc,lp(420,292,ss(t,a-.05,a+.2))+3*math.sin(t*4)]]);warp(im,d['glove'],d['m'],A);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['most'],(150,240,1.32))]));LB(v,t,a+.05,c['most']-.05,'WHAT IS SHE','AFRAID OF?',None,RED,40)
    elif t<c['cork']:                                       # head first
        a=c['most'];im=farv(t,0,0,None,58,True,baby=HD);v,p=view(im,*keys(t,[(a,(150,216,1.14)),(a+.7,(150,280,1.14)),(c['cork'],(150,318,1.24))]));trace(v,t,ss(t,a,a+.2));LB(v,t,a+.05,c['cork']-.05,'MOST BABIES COME','HEAD FIRST',None,GRN)
    elif t<c['noth']:
        a=c['cork'];q=t-a;dx,dy=shake(q-.2,5);v,p=view(bottle(t,'cork',q),*[x+y for x,y in zip(keys(t,[(a,(150,250,1.12)),(c['noth'],(150,300,1.28))]),(dx,dy,0))]);LB(v,t,a+.05,c['noth']-.05,'A HEAD IS','A GOOD CORK',None,GRN,30)
    elif t<c['this']:
        a=c['noth'];im=nearv(t,0,.3*cont(t,a,1.1),None,baby=HNh,wat=20);v,p=view(im,*keys(t,[(a,(150,270,1.14)),(c['this'],(150,290,1.24))]));trace(v,t);LB(v,t,a+.05,c['this']-.05,'NOTHING','GETS PAST',None,GRN);tick(v,206,318,(t-a-.35)/.12,TEAL,1.5)
    elif t<c['bot']:                                        # upside down
        a=c['this'];q=ss(t,a,a+.5);im=farv(t,0,0,330,58,True);R=cv2.getRotationMatrix2D((150,230),180*(1-q),1.);v,p=view(im,*keys(t,[(a,(150,250,1.10)),(c['bot'],(150,212,1.22))]));
        if q<1:v=cv2.warpAffine(v,cv2.getRotationMatrix2D((VW/2,VH/2),-180*(1-q),1+.55*math.sin(math.pi*q)),(VW,VH),flags=0,borderMode=cv2.BORDER_REFLECT)
        trace(v,t);LB(v,t,a+.25,c['bot']-.05,'THIS BABY IS','UPSIDE DOWN')
    elif t<c['br']:
        a=c['bot'];b=c['foot'];im=farv(t,0,0,330,58,True);v,p=view(im,*keys(t,[(a,(150,230,1.2)),(a+.35,(140,300,1.55)),(b,(140,300,1.6)),(b+.3,(158,352,1.6)),(c['br'],(158,356,1.68))]));trace(v,t);LB(v,t,a+.05,b-.04,'BOTTOM FIRST','');LB(v,t,b,c['br']-.05,'ONE FOOT','HANGING LOW')
        if t<b:ring(v,p(122,316),52,t)
        else:ring(v,p(164,398),36,t,HOT)
    elif t<c['terr']:
        a=c['br'];im=farv(t,0,0,330,58,True);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(c['terr'],(150,254,1.18))]));trace(v,t);LB(v,t,a+.05,c['terr']-.05,"THAT'S A BREECH",'')
    elif t<c['so']:
        a=c['terr'];q=t-a;v,p=view(bottle(t,'foot',q),*keys(t,[(a,(150,250,1.12)),(c['so'],(150,300,1.28))]));LB(v,t,a+.05,c['so']-.05,'A FOOT IS A','TERRIBLE CORK',None,RED,30)
    elif t<c['cord']:                                       # the waters rush out
        a=c['so'];z=c['rush'];q=t-z;lev=lp(58,400,ss(t,z,c['cord']+.1));L=lp(330,372,ss(t,z,c['cord']));dx,dy=shake(q,5);im=farv(t,0,0,L,lev if lev<396 else None,t<z);spray(im,t,q,150,412,27) if q>0 else None
        v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,268,1.12)),(z,(150,290,1.2)),(c['cord'],(150,300,1.30))]),(dx,dy,0))]);trace(v,t);LB(v,t,a+.05,c['carry']-.02,'WHEN THE WATERS','RUSH OUT',None,BLU);LB(v,t,c['carry'],c['cord']-.05,'THEY CAN CARRY','SOMETHING',None,GOLD)
    elif t<c['now']:                                        # the cord slides past the foot
        a=c['cord'];L=lp(LO+18,HI,.18*ss(t,a,c['slide'])+.82*ss(t,c['slide'],c['past']+.35));im=nearv(t,0,0,L);q=t-a;spray(im,t,q+.5,150,322,44,lp(1,.5,ss(q,0,1.4)),int(lp(120,26,ss(q,0,1.2))),9)
        v,p=view(im,*keys(t,[(a,(140,262,1.5)),(c['slide'],(140,280,1.45)),(c['past'],(144,320,1.32)),(c['now'],(144,320,1.32))]));trace(v,t);LB(v,t,a+.02,c['slide']-.03,'THE CORD','',None,GOLD);LB(v,t,c['slide'],c['now']-.05,'IT SLIDES DOWN','PAST THE FOOT',None,GOLD)
        if t<c['slide']:ring(v,p(100,L-12),30,t)
        elif t<c['past']+.3:arr(v,*p(119,L+22+4*math.sin(t*12)),0,1,1.)
    elif t<c['his']:                                        # he drops and leans on it
        a=c['now'];dy=PINY*(.12*ss(t,a,c['drops'])+.62*ss(t,c['drops'],c['drops']+.3)+.26*ss(t,c['lean'],c['lean']+.35));im=nearv(t,dy,.15,HI,ss(t,c['lean'],c['lean']+.4));sx,sy=shake(t-c['lean']-.2,6);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,300,1.18)),(c['drops'],(150,306,1.2)),(c['his'],(128,306,1.44))]),(sx,sy,0))]);trace(v,t);LB(v,t,a+.05,c['lean']-.04,'NOW THE BABY','DROPS');LB(v,t,c['lean'],c['his']-.05,'AND LEANS ON IT','')
        if t<c['lean']:arr(v,*p(118,250+dy+5*math.sin(t*12)),0,1,1.2)
        elif t>c['lean']+.3:ring(v,p(92,298),24,t,HOT)
    elif t<c['heart']:                                      # air supply, pinched
        a=c['his'];b=c['pin'];k=.12+.88*ss(t,b,b+.40)+(.03*math.sin(t*14) if t>b+.4 else 0);im=closeup(t,k);dx,dy=shake(t-b-.28,7);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(136,190,1.35)),(b,(140,270,1.25)),(c['bones'],(132,262,1.18)),(c['heart'],(126,262,1.24))]),(dx,dy,0))]);trace(v,t);LB(v,t,a+.05,b-.04,"HIS AIR SUPPLY",'',None,GOLD);LB(v,t,b,c['bones']-.04,'PINCHED BETWEEN','HIS BODY...');LB(v,t,c['bones'],c['heart']-.04,'...AND HER BONES','')
        if t>b+.35:
            w=3*math.sin(t*11);arr(v,*p(176-w,262),-1,0,1.3,HOT)
            if t>c['bones']:arr(v,*p(66+w,262),1,0,1.3,HOT)
            if int(t*5)%2:edge(v,(224,30,50))
    elif t<c['wait']:                                       # the heart slows
        a=c['heart'];im=farv(t,42,.1,462,pin=1,hrt=True);v,p=view(im,*keys(t,[(a,(146,250,1.12)),(c['wait'],(142,214,1.42))]));trace(v,t,1,ss(t,a,a+.3));LB(v,t,a+.05,c['wait']-.05,'HIS HEART','SLOWS DOWN')
        if int(t*4)%2:edge(v,(224,30,50))
    elif t<c['ask']:                                        # waiting makes it worse
        a=c['wait'];s=cont(t,a+.1);im=nearv(t,PINY+4*s,s,HI,1.+.22*s);v,p=view(im,*keys(t,[(a,(150,290,1.16)),(c['each'],(150,296,1.2)),(c['ask'],(130,300,1.42))]));trace(v,t,1,1)
        if t<c['each']+.75:z=card(v,t-a-.02,'WAIT FOR THE','CONTRACTIONS?',108);cross(v,t-c['each']+.02,*z)
        LB(v,t,c['each'],c['ask']-.05,'EACH ONE','SQUEEZES HARDER')
        if s>.15:
            for x,y,dx,dy in((60,196,1,.4),(240,196,-1,.4),(76,262,1,.5),(224,262,-1,.5))[2 if t<c['each']+.75 else 0:]:arr(v,*p(x+dx*10*s,y+dy*10*s),dx,dy,1.+.5*s,HOT)
        if int(t*5)%2:edge(v,(224,30,50))
    elif t<c['chk']:                                        # ask her
        a=c['ask'];v,p=view(face(t,'mum',.1,.35,(-.25,.05)),*keys(t,[(a,(150,256,1.2)),(c['chk'],(150,250,1.26))]));trace(v,t);LB(v,t,a+.03,c['chk']-.03,'ASK HER','',None,GRN)
    elif t<c['soft']:                                       # check with your hand
        a=c['chk'];y=lp(520,412,ss(t,a-.05,c['right']+.35));im=nearv(t,PINY,0,HI,1,hand=('two',118,y,.80));v,p=view(im,*keys(t,[(a,(150,306,1.2)),(c['right'],NC),(c['soft'],(146,322,1.3))]));trace(v,t);LB(v,t,a+.05,c['right']-.03,'CHECK WITH','YOUR HAND',None,GRN,88);LB(v,t,c['right'],c['soft']-.05,'RIGHT NOW','',None,RED,88)
    elif t<c['call']:                                       # a soft loop, pulsing
        a=c['soft'];b=c['thats'];w=max(0,math.sin((t-a)*5));y=lp(412,392,ss(t,a,a+.3))-3*w;im=nearv(t,PINY,0,HI-3*w,1,hand=('hook',117,y,.80));v,p=view(im,*keys(t,[(a,(140,330,1.4)),(b,(130,372,1.62)),(c['call'],(130,372,1.74))])) ;trace(v,t);u=((t-a)*1.5)%1
        r=int(14+26*u);q=p(118,HI-8)
        if t>c['puls']-.1:cv2.circle(v,(int(q[0]),int(q[1])),r,(255,150,140) if u<.6 else (150,70,110),2 if u<.5 else 1)
        LB(v,t,a+.05,c['puls']-.03,'A SOFT LOOP','',None,GOLD,88);LB(v,t,c['puls'],b-.03,'OFTEN PULSING','',None,GOLD,88);LB(v,t,b,c['call']-.05,"THAT'S THE CORD",'',None,RED,88)
    elif t<c['keep']:
        a=c['call'];q=t-a;dx,dy=shake(q-.2,6);v,p=view(callb(t,q),*[x+y for x,y in zip(keys(t,[(a,(150,250,1.14)),(c['keep'],(150,244,1.22))]),(dx,dy,0))]);trace(v,t);LB(v,t,a+.05,c['keep']-.05,'CALL FOR HELP','')
    elif t<c['knees']:                                      # hand stays, lift him off
        a=c['keep'];b=c['lift'];k=ss(t,b,c['off']+.1);dy=lp(PINY,-20,k);y=lp(356,300,ss(t,a-.1,a+.35))-lp(0,PINY+20,k) if t<b else 300-(PINY+20)*k;im=nearv(t,dy,0,HI,1-ss(t,b,b+.35),hand=('two',134,y-4,.80),order=1);v,p=view(im,*keys(t,[(a,(150,310,1.2)),(b,(146,306,1.26)),(c['knees'],(146,280,1.24))]));trace(v,t)
        LB(v,t,a+.05,b-.04,'KEEP THAT HAND','THERE',None,GRN);LB(v,t,b,c['off']-.03,'LIFT THE BABY UP','',None,GRN);LB(v,t,c['off'],c['knees']-.04,'OFF THE CORD','',None,GRN)
        if t>b:u=(t*1.8)%1;[arr(v,*p(x,258-26*u-20*k),0,-1,1.2) for x in(70,226)]
    elif t<c['cs']:                                         # knees, chest down
        a=c['knees'];b=c['chest'];im=kneel(t);v,p=view(im,*keys(t,[(a,(156,292,1.18)),(b,(150,294,1.12)),(c['cs'],(144,298,1.17))]));trace(v,t);LB(v,t,a+.05,b-.03,'ON HER KNEES','',None,GRN);LB(v,t,b,c['cs']-.05,'CHEST DOWN','',None,GRN)
        if t<b:arr(v,*p(206,192+4*math.sin(t*11)),0,-1,1.3)
        else:arr(v,*p(104,262+4*math.sin(t*11)),0,1,1.3)
    elif t<c['none']:
        a=c['cs'];q=t-a;v,p=view(doors(t,q),*keys(t,[(a,(150,262,1.12)),(c['none'],(150,268,1.17))]));trace(v,t) if 0 else None;LB(v,t,a+.05,c['none']-.05,'GO FOR A','CAESAREAN',None,RED)
    elif t<c['smile']:                                      # nothing there, heart steady
        a=c['none'];b=c['beat'];g=c['good']
        if t<b:im=nearv(t,0,0,236,0,hand=('two',116,lp(330,470,ss(t,a+.45,b+.1)),.80));v,p=view(im,*keys(t,[(a,(146,300,1.3)),(b,(150,306,1.2))]));trace(v,t);LB(v,t,a+.05,b-.04,'NOTHING THERE','',None,GRN)
        else:im=farv(t,0,0,330,hrt=True);v,p=view(im,*keys(t,[(b,(146,240,1.2)),(c['smile'],(142,222,1.4))]));trace(v,t,1,ss(t,b,b+.2));LB(v,t,b,g-.04,'HEARTBEAT','STEADY',None,GRN);LB(v,t,g,c['smile']-.05,'GOOD','',None,GRN);tick(v,204,300,(t-g)/.12,TEAL,1.7)
    else:                                                   # now she can smile
        a=c['smile'];k=ss(t,a+.2,a+.75);im=face(t+.3,'mid',lp(-.3,1.2,k),.2*(1-k),(0,lp(-.1,.02,k)),eye=lp(.92,.74,k));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(LOOP,(150,240,1.24))]));LB(v,t,a+.05,LOOP-.05,'NOW THE MIDWIFE','CAN SMILE',None,GRN)
    return cuts(v,t,C,['mid','glove','what','most','cork','noth','this','bot','br','terr','so','cord','now','his','heart','wait','ask','chk','soft','call','keep','knees','cs','none','beat','smile',LOOP])
if __name__=='__main__':main('loosecork',frame,DUR,sys.argv)
