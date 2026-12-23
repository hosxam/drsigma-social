import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/cherrylid')
from kit import *
import kit;_b=kit._b
A_='/home/claude/px/vid/cherrylid/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
C,DUR=cues('cherrylid',dict(lean=('leaning forward',0,-.10),drool=('drooling',0,-.06),still=('and sitting',0,-.04),why=('why must',0,-.06),back=('at the back',0,-.08),lid=('theres a',0,-.08),when=('when you',0,-.08),swal=('swallow',0,0),cov=('it covers',0,-.03),norm=('normally',0,-.10),leaf=('leaf',0,-.10),hers=('hers is',0,-.08),now=('now its',0,-.05),red=('red and',0,0),fat=('fat as',0,-.12),cherry=('cherry',0,-.02),top=('its sitting',0,-.06),all=('all she',0,-.05),slit=('slit',0,0),so=('so her body',0,-.06),fwd=('lean forward',0,-.04),chin=('chin out',0,-.05),open=('mouth open',0,-.05),hurts=('swallowing hurts',0,-.08),spit=('so the spit',0,-.06),push=('now push',0,-.06),down=('push down',0,0),cry=('or make',0,-.05),close=('and the slit',0,-.06),shut=('close',0,0),d1=('dont say',0,-.10),wide=('wide',0,0),d2=('dont lay',0,-.06),flat=('flat',0,0),d3=('dont send',0,-.06),ray=('ray',0,-.05),this=('this is',0,-.07),sus=('you can suspect',0,-.06),leave=('leave her',0,-.06),bring=('and bring',0,-.06),anti=('antibiotics come',0,-.08),safe=('safe',0,-.36),bark=('a barking',0,-.08),drink=('and shes still',0,-.05),croup=('more like',0,-.07),home=('at home',0,-.08),call=('call an',0,-.06),keep=('and keep',0,-.06),end=('shes sitting still',0,-.06),reason=('for a reason',0,0)),tail=1.0)
c=C;TEAL=(20,150,138);SAND=(214,150,60);CHER=(214,34,48)
RM,PR,CL,PF,TM,CR,HO,EN,SE,FI,HE,HN=[ld(n) for n in('rooms','pairs','close','prof','team','croup','home','endo','sect','film','hero','hands')]
PH=pickle.load(open('/home/claude/px/vid/whitesand/a/phone.pkl','rb'));BAG=pickle.load(open('/home/claude/px/vid/dammedkidney/a/bag.pkl','rb'))
BY8=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
pp=lambda t,sp,n:(lambda i:i if i<n else 2*n-2-i)(int(t*sp)%(2*n-2))
br=lambda t,n=3:int(round((n-1)*(.5-.5*math.cos(t*4.2))))          # quick shallow breathing
def paste(im,q,dx=0,dy=0):
    x,y=q['o'];x+=int(round(dx));y+=int(round(dy));m=q['m'];h_,w_=m.shape;ya,yb,xa,xb=max(0,y),min(H,y+h_),max(0,x),min(W,x+w_)
    if ya>=yb or xa>=xb:return
    s=(slice(ya-y,yb-y),slice(xa-x,xb-x));D=(slice(ya,yb),slice(xa,xb));k=m[s];im[D][k]=q['im'][s][k]
def stick3(im,zb,q):
    x,y=q['o'];h_,w_=q['m'].shape;D=(slice(y,y+h_),slice(x,x+w_));k=q['m']&(q['z']>zb[D]);im[D][k]=q['im'][k];zb[D][k]=q['z'][k]
def motes(im,t,n=26,col=(255,226,170),seed=5):
    r=np.random.default_rng(seed)
    for i in range(n):x=int((r.uniform(0,W)+t*r.uniform(-6,9))%W);y=int((r.uniform(0,H)-t*r.uniform(3,12))%H);a=math.sin(t*r.uniform(1,3)+i);im[y,x]=col if a>0 else im[y,x]
# ---- mouth place of every close frame
def mpos(q):ys,xs=np.nonzero(q['ins']);return q['o'][0]+(xs.min()+xs.max())/2,q['o'][1]+ys.max()
def drool(im,t,x,y,per=.95,L=46,on=1.):
    """a string of spit from the lower lip, then it drops"""
    p=(t/per)%1;n=int(L*min(1,p/.72)**1.4*on);x=int(x);y=int(y)
    for j in range(n+5):
        w_=2 if j<5 or j>n else 1;xx=int(x+1.2*math.sin(j*.16+t*3));im[min(H-1,y+j),max(0,xx-w_):xx+w_+1]=(150,206,218);im[min(H-1,y+j),xx]=(226,246,250)
    if p<.72:e=y+n+4;cv2.circle(im,(x,e),4,(60,110,130),-1);cv2.circle(im,(x,e),3,(176,226,234),-1);im[max(0,e-2):e,x-1]=255
    else:e=int(y+L+5+520*(p-.72)**2*per*per*2.2);cv2.circle(im,(x,e),4,(60,110,130),-1);cv2.circle(im,(x,e),3,(176,226,234),-1) if e<H else None
# ---- the score
def air(t):
    k=lambda *p:float(np.interp(t,[a for a,_ in p],[b for _,b in p]));e=c
    return k((0,.10),(e['when'],1.),(e['cov']+.02,1.),(e['cov']+.24,0.),(e['cov']+.95,0.),(e['cov']+1.18,1.),(e['now'],1.),(e['red'],.72),(e['fat'],.45),(e['cherry'],.22),(e['top'],.14),(e['all'],.10),(e['fwd'],.06),(e['fwd']+.5,.09),(e['chin'],.09),(e['chin']+.3,.13),(e['open'],.13),(e['open']+.3,.17),(e['push']+.2,.17),(e['down']+.7,.05),(e['cry'],.09),(e['cry']+.8,.05),(e['close'],.09),(e['shut'],0.),(e['shut']+.36,0.),(e['d1'],.17),(e['d1']+.2,.17),(e['d2'],.17),(e['flat']+.1,.03),(e['d3'],.05),(e['d3']+.2,.17),(e['safe'],.17),(e['safe']+.3,1.),(e['home'],1.),(e['home']+.01,.17),(DUR,.17))
def gauge(v,t,t0=None):
    t0=c['when'] if t0 is None else t0
    if t<t0:return
    a=air(t);x,w,h=18,234,34;y=int(lp(-44,26,ss(t,t0,t0+.15)))
    if y<2:return
    lo=a<.25;co=(255,255,255) if not lo or int(t*7)%2 or a>.12 else (255,150,150);bd=(120,200,230) if not lo else (226,44,60);v[y+3:y+h+3,x+3:x+w+3]=(8,6,14);v[y-1:y+h+1,x-1:x+w+1]=(10,8,18);v[y:y+h,x:x+w]=(14,16,30);v[y:y+2,x:x+w]=bd;txt(v,(x+8,y+h//2+2),'AIR',VT(32),(226,240,250),'lm');bx,bw=x+58,w-68;v[y+12:y+25,bx:bx+bw]=(38,40,62);n=int(bw*a+.5)
    if n>0:v[y+12:y+25,bx:bx+n]=co;v[y+22:y+25,bx:bx+n]=(178,204,226) if not lo else (238,170,170)
# ---- hands
_F=HN['grab'];FM=_F['m'].copy();FM[:, 146:]=False;FM[:106]=False;FM[204:]=False
def stickhand(im,x,y,rot=38.,sc=.95,grab=0.,gy=0.):
    """tip of the wooden stick lands on x,y ; grab 0..1 brings the catching hand up"""
    d=HN['stick'];an=math.radians(rot);R=lambda p:((p[0]-150)*sc*math.cos(an)+(p[1]-170)*sc*math.sin(an),-(p[0]-150)*sc*math.sin(an)+(p[1]-170)*sc*math.cos(an));tx,ty=R(d['tip']);cx,cy=x-tx,y-ty;wx,wy=R((196,190));gx,gy_=cx+wx,cy+wy;s2=sc*1.12;ro=rot-90-4;a2=math.radians(ro);g0=((132-150)*s2,(136-170)*s2);ox,oy=g0[0]*math.cos(a2)+g0[1]*math.sin(a2),-g0[0]*math.sin(a2)+g0[1]*math.cos(a2)
    hx_,hy=gx-ox+60*(1-grab),gy_-oy+260*(1-grab)
    if grab>0:put(im,_F['im'],_F['m'],hx_,hy,s2,ro)
    put(im,d['im'],d['m'],cx,cy,sc,rot)
    if grab>.9:put(im,_F['im'],FM,hx_,hy,s2,ro)
    return gx,gy_
DXH=-62
def hook(t,tip,grab=0.,i=None,dr=True,rot=38):
    im=RM['H']['im'].copy();motes(im,t);q=CL['H'][br(t) if i is None else i];dy=1.2*math.sin(t*4.2);paste(im,q,DXH,dy);mx,my=mpos(q);mx+=DXH
    if dr:drool(im,t+.35,mx-4,my+6+dy)
    g=stickhand(im,mx+tip[0],my-6+tip[1],rot,.80,grab);return im,(mx,my),g
def burst(im,x,y,k,n=9,col=(255,240,190)):
    if 0<=k<1:
        for j in range(n):a=j*6.283/n+.3;r0,r1=18+46*k,26+64*k;cv2.line(im,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))),col,2)
def close(t,i=None,dr=1,per=.95,L=46,cry=0):
    im=RM['C']['im'].copy();motes(im,t);q=CL['C'][(3 if (t*.41)%1>.95 else br(t)) if i is None else i];dy=1.2*math.sin(t*4.2)+(math.sin(t*40)*.8 if cry else 0);paste(im,q,0,dy);x,y=mpos(q)
    if dr:drool(im,t,x-6,y+5+dy,per,L)
    if cry:
        for s,ex in((-1,152),(1,199)):
            for j in range(2):u=(t*1.3+j*.5+s*.2)%1;cv2.circle(im,(int(ex+s*3*u),int(232+dy+44*u)),2,(190,232,244),-1)
    return im
def med(t):
    im=RM['M']['im'].copy();motes(im,t);paste(im,PR['M'][3 if (t*.37)%1>.95 else br(t)],0,0);return im
def wide(t,ex=(),bg=None):
    bg=RM['R'] if bg is None else bg;im=bg['im'].copy();zb=bg['z'].copy()
    for q in ex:stick3(im,zb,q)
    stick3(im,zb,PR['R'][br(t)]);motes(im,t);return im
def trans(q,x,z):   # move a walker: x,z in metres (camera yaw -6 pitch 11, 150 px/m)
    y_,p_=math.radians(-6),math.radians(11);X=math.cos(y_)*x+math.sin(y_)*z;Z=-math.sin(y_)*x+math.cos(y_)*z;return dict(im=q['im'],m=q['m'],z=q['z']+Z*math.cos(p_),o=(q['o'][0]+int(round(X*150)),q['o'][1]+int(round(Z*math.sin(p_)*150))))
def clipz(q):
    """keep a moved sprite inside the canvas"""
    x,y=q['o'];h_,w_=q['m'].shape;a,b,e,d=max(0,-y),min(h_,H-y),max(0,-x),min(w_,W-x)
    if a>=b or e>=d:return None
    return dict(im=q['im'][a:b,e:d],m=q['m'][a:b,e:d],z=q['z'][a:b,e:d],o=(x+e,y+a))
def prof(t,i,gl=True):
    im=RM['P']['im'].copy();motes(im,t);paste(im,PF[i],0,math.sin(t*4.2)*1.0);return im
# ---- anatomy, alive
SH=(H,W)
_h=lambda q:np.unpackbits(q['air'])[:H*W].reshape(SH)>0
def flow(im,ok,P,t,n,sp=1.,jit=7.,col=(150,214,246),seed=3,r0=1):
    """air as short bright streaks along a path, only where there is air"""
    P=np.array(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];r=np.random.default_rng(seed)
    for i in range(n):
        u=(r.uniform()+t*sp*r.uniform(.8,1.2))%1;j=r.normal(0,jit);pts=[]
        for d in(0,.018,.036):
            s=min(1,u+d)*L[-1];x,y=np.interp(s,L,P[:,0]),np.interp(s,L,P[:,1]);pts.append((int(x+j*.8),int(y+j*.5)))
        for (x,y),k in zip(pts,(.35,.6,1.)):
            if 2<=x<W-2 and 2<=y<H-2 and ok[y,x]:im[y-r0+1:y+r0,x]=im[y-r0+1:y+r0,x]*(1-k)+np.array(col)*k;im[y,x-r0+1:x+r0]=im[y,x-r0+1:x+r0]*(1-k)+np.array(col)*k;im[y,x]=np.array(col)*k+im[y,x]*(1-k)
def upx(sc,cz,cy):return lambda z,y:((z-cz)*sc+W/2,H/2-(y-cy)*sc)
PA_,PB_=upx(190.,.75,6.28),upx(400.,.40,6.17)
WAY=[(1.56,6.62),(1.30,6.80),(.90,6.84),(.56,6.70),(.30,6.52),(.195,6.30),(.19,6.12),(.25,6.02),(.31,5.90),(.32,5.80),(.28,5.55),(.20,5.2),(.14,4.8)]
def sect(t,kind,k,ab,n=26,sp=.55):
    L=SE[kind+ab];q=L[int(round(cl(k)*(len(L)-1)))];im=q['im'].copy();f=PA_ if ab=='A' else PB_;flow(im,_h(q),[f(*p) for p in WAY],t,n,sp,5 if ab=='A' else 10,r0=1 if ab=='A' else 2);return im,q
def endo(t,kind,k,n=30,pul=True):
    L=EN[kind];q=L[int(round(cl(k)*(len(L)-1)))];im=q['im'].copy();h_=q['hole']
    if n and h_ is not None and h_.sum()>30:
        ys,xs=np.nonzero(h_);cx,cy=xs.mean(),ys.mean();r=np.random.default_rng(6);w_=(np.ptp(xs)+8)/2;hh=(np.ptp(ys)+6)/2
        for i in range(n):
            u=(r.uniform()+t*1.1)%1;a=r.uniform(0,6.283);d=(1-u)**1.4*1.7;x,y=int(cx+math.cos(a)*w_*d),int(cy-10*(1-u)+math.sin(a)*hh*d)
            if 2<x<W-2 and 2<y<H-2 and not q['lid'][y,x]:b=cl(u*3)*.9;im[y,x]=im[y,x]*(1-b)+np.array([190,232,255])*b;im[y-1,x]=im[y-1,x]*(1-b*.5)+np.array([120,190,240])*b*.5
    if pul:                    # wet light creeping over the lining
        s=np.sin(t*3+X_/19+Y_/27)>.93;k_=s&(BY8<.35);im[k_]=np.clip(im[k_]*1.16+8,0,255)
    return im,q
HBG=bgd('06141e 0a2430 123a46 1e5662',12,(150,200,120));HBR=bgd('14060e 280a16 421222 62202e',13,(150,200,120))
def hero(t,q,red=0,green=None):
    im=(HBR if red else HBG).copy();motes(im,t,22,(120,190,200) if not red else (240,140,130));m=q['m'];s=np.roll(np.roll(m,7,0),6,1)&~m;im[s]=(im[s]*.55).astype(np.uint8);im[m]=q['im'][m]
    if green is not None:
        g,k=green
        if k>0:
            ys=np.nonzero(q['lid'])[0];y1=lp(ys.max(),ys.min()-2,k);w_=g['lid']&(Y_>y1);im[w_]=g['im'][w_];e=g['lid']&(np.abs(Y_-y1)<1.5)&(k<.98);im[e]=(236,255,200)
    return im
def stem(im,x,y,k):
    """cherry stalk and leaf, so that nobody misses the fruit"""
    if k<=0:return
    P=bez([(x,y+6),(x+4,y-26*k),(x+26*k,y-62*k)],14)
    for th,co in((7,(16,20,8)),(4,(70,110,34)),(1,(150,190,80))):cv2.polylines(im,[np.round(P).astype(np.int32)],False,co,th)
    if k>.6:
        g=(k-.6)/.4;a=np.array([x+26*k,y-62*k]);n=24;u=np.linspace(0,1,n);L=np.stack([a[0]-46*g*u,a[1]+10*g*u+13*g*np.sin(np.pi*u)],1);R=np.stack([a[0]-46*g*u,a[1]+10*g*u-9*g*np.sin(np.pi*u)],1);Q=[np.round(np.r_[L,R[::-1]]).astype(np.int32)];cv2.fillPoly(im,Q,(46,130,48));cv2.polylines(im,Q,True,(10,26,12),2);cv2.line(im,tuple(int(v) for v in a),(int(a[0]-42*g),int(a[1]+10*g)),(160,214,110),1)
def whatif(v,t,a):
    """this is only imagined: cold tint and a moving frame"""
    v=np.clip(v.astype(float)*np.array([.74,.86,1.16])+np.array([0,4,14]),0,255).astype(np.uint8);o=int(t*40)%16
    for i in range(-o,VW,16):v[2:5,max(0,i):max(0,i+9)]=(210,236,255);v[VH-5:VH-2,max(0,i):max(0,i+9)]=(210,236,255)
    for i in range(-o,VH,16):v[max(0,i):max(0,i+9),2:5]=(210,236,255);v[max(0,i):max(0,i+9),VW-5:VW-2]=(210,236,255)
    return v
def lying(im):
    """she is on her back: face up"""
    return np.ascontiguousarray(np.rot90(im,1))
LB_=np.zeros((H,W,3),np.uint8)
def flatv(t,k):
    im,q=sect(t,'bk',k,'A');r=lying(im)               # 300 high, 520 wide
    o=np.zeros((H,W,3),np.uint8);o[:]=bgd_flat;y0=56;o[y0:y0+300]=r[:,128:428];return o
bgd_flat=bgd('0c0a20 14122e 1e1c44 2c2a5a',4)
def doorpov(v,t,k):
    """we stand in the doorway"""
    w_=int(lp(64,20,k));top=int(lp(56,16,k));fr=np.zeros((VH,VW),bool);fr[:, :w_]=True;fr[:, VW-w_:]=True;fr[:top]=True;x=np.arange(VW)[None]+0*np.arange(VH)[:,None];d=np.minimum(np.minimum(x,VW-1-x)-w_,np.arange(VH)[:,None]-top);n=BY8[:VH,:VW];p=hx('0a1418 12242a 1c363e 2a4c54 3e6a70 6a9a9a');val=np.clip(.95+d/46.,0,.99);im=p[np.clip((val*6+n*.9-.4).astype(int),0,5)];v[fr]=im[fr];e=fr&(d>=-2);v[e]=(8,8,14);e=fr&(d<-2)&(d>=-5);v[e]=(170,206,200);sh=(~fr)&(np.minimum(np.minimum(x-w_,VW-w_-x),np.arange(VH)[:,None]-top)<7)&(n<.6);v[sh]=(v[sh]*.6).astype(np.uint8);return v
BBG=bgd('08101e 101e32 1a304c 284868',9,(150,240,130))
def bag(t):
    a=c['anti'];on=ss(t,c['safe'],c['safe']+.25);im=BBG.copy();motes(im,t,16,(150,190,220));sw=2.*math.sin(t*2.3);b=BAG['im'].copy();lx,ly=BAG['lab'];txt(b,(int(lx)+2,int(ly)-12),'ANTI-',VT(32),(14,96,92),'mm');txt(b,(int(lx)+2,int(ly)+14),'BIOTIC',VT(32),(14,96,92),'mm')
    if on<1:g=(b@np.array([.3,.59,.11]))[...,None]*np.array([.52,.56,.70]);b=np.clip(b*on+g*(1-on),0,255).astype(np.uint8)
    y=int(lp(330,300,ss(t,a,a+.3)));q=np.zeros((H,W,3),np.uint8);m=put(q,b,BAG['m'],150,y,1.0,sw);s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=q[m]
    if on>.5:
        cx,cy=150+(BAG['cham'][0]-150),y+(BAG['cham'][1]-260)
        for j in range(3):u=(t*2.2+j/3)%1;_b(im,cx+3-sw,cy-22+42*u*u,3.6,hx('045048 0c9c84 48e0bc c8fff0'),(2,24,28))
    return im
def steps(v,t):
    """1 airway, 2 antibiotics"""
    a=c['anti'];s=c['safe'];k=ss(t,a+.05,a+.2);x0,y0,w,h_=18,int(lp(-60,68,k)),234,46
    if y0<0:return
    v[y0+3:y0+h_+3,x0+3:x0+w+3]=(8,6,14);v[y0-1:y0+h_+1,x0-1:x0+w+1]=(10,8,18);v[y0:y0+h_,x0:x0+w]=(16,30,40);ok=t>s;txt(v,(x0+46,y0+h_//2+1),'AIRWAY SAFE',VT(32),(120,240,180) if ok else (150,170,190),'lm');b=(x0+10,y0+10);cv2.rectangle(v,b,(b[0]+26,b[1]+26),(190,210,220),2)
    if ok:
        q=cl((t-s)/.14);P=[(b[0]+4,b[1]+12),(b[0]+11,b[1]+21),(b[0]+30,b[1]-6)]
        cv2.line(v,P[0],P[1],(70,230,140),4);e=(int(lp(P[1][0],P[2][0],q)),int(lp(P[1][1],P[2][1],q)));cv2.line(v,P[1],e,(70,230,140),4)
CBG=bgd('3a2408 6a4414 a06c24 cc943c',21,(150,230,140))
def croup(t):
    im=CBG.copy();motes(im,t,18,(255,240,190));b=c['bark']
    if t<c['drink']:
        q=[(t-b-.18)/.42,(t-b-.60)/.36];i=0
        for u in q:
            if 0<=u<1:i=[1,2,2,3,4][int(u*5)]
        paste(im,CR['cough'][i])
        for u in q:
            if 0<=u<1:
                for j in range(3):r=int(30+80*u+18*j);cv2.ellipse(im,(150,308),(r,int(r*.8)),0,20,160,(255,246,210) if j%2==0 else (120,60,20),2)
    else:
        u=t-c['drink'];i=0 if u<.18 else 1 if u<.30 else 2+int((u*3.2)%2);paste(im,CR['drink'][i],0,0)
    return im
def homes(t,fl=0.):
    bg=HO;im=wide(t,(),bg)
    if fl>0:
        s=(t*2.6)%1;co=np.array([60,110,255.]) if s<.5 else np.array([255,60,60.]);w_=HO['win'];g=np.clip(1.2-np.hypot(X_-88,(Y_-170)*.8)/230,0,1)*fl*(.55+.45*abs(math.sin(t*16)));k=np.floor(g*5+BY8*.9)/5;im=np.clip(im+(co-im*.3)*k[...,None]*.42,0,255).astype(np.uint8);im[w_]=np.clip(im[w_]*.6+co*.55*fl,0,255).astype(np.uint8)
    return im
PBG=bgd('10182c 1a2844 2a4064 406088',21,(150,240,120));_N=noise(H,W,30,2)
def phone(t):
    a=c['call'];im=PBG.copy();im[330:]=ramp(np.clip(.5+.05*np.sin(X_*.3+6*_N)-.0012*(Y_-330),0,.99),hx('2a1410 4c281c 74402a 9c5e3c c08456 e0ae7c'),.8)[330:];im[328:331]=(18,10,18);k=ss(t,a+.02,a+.26);b=PH['base'];m=np.roll(b[1],80,0);f=np.roll(b[0],80,0);s=np.roll(np.roll(m,7,0),8,1);im[s]=(im[s]*.5).astype(np.uint8);im[m]=f[m];sc=np.roll(PH['scr'],80,0)
    if t>a+.15:g=sc&((X_.astype(int)//3+int(t*14))%4!=0);im[g]=(190,255,220)
    h=PH['hs'];put(im,h[0],h[1],150-10*k,164+96*(1-k)+1.5*math.sin(t*9),1.,-24*k)
    if t>a+.2:
        for j in range(3):q=((t-a)*1.5+j/3)%1;cv2.ellipse(im,(96,196),(int(20+70*q),int(20+70*q)),0,-150,-30,(255,226,160) if q<.6 else (190,140,130),2)
        s_=(t*2.6)%1;co=np.array([60,110,255.]) if s_<.5 else np.array([255,60,60.]);g=np.clip((300-Y_)/420,0,1)*.5;kk=(BY8<g);im[kk]=np.clip(im[kk]*.72+co*.28,0,255)
    return np.ascontiguousarray(im)
def rewind(v,t):
    r=np.random.default_rng(int(t*30))
    for i in range(7):y=int(r.uniform(0,VH-12));h_=int(r.integers(3,11));v[y:y+h_]=np.roll(v[y:y+h_],int(r.integers(-26,26)),1);v[y]=(230,240,255)
    for i in range(2):x=104+i*30;cv2.fillPoly(v,[np.array([(x+26,210),(x+26,250),(x,230)])],(20,14,26));cv2.fillPoly(v,[np.array([(x+23,215),(x+23,245),(x+4,230)])],(255,255,255))
    return v
kv=lambda t,K,s=(0,0):[a+b for a,b in zip(keys(t,K),(s[0],s[1],0))]
def frame(t):
    t=float(t);e=c
    if t<e['lean']:
        j=ss(t,-.10,.36);g=ss(t,.16,.38);q=t-.38;rc=8*math.exp(-max(0,q)*5)*(q>0);im,(mx,my),h_=hook(t,(lp(74,14,j)+rc+1.2*math.sin(t*50)*(q>0),lp(52,6,j)+rc*.6),g,0 if t<.5 else None)
        burst(im,h_[0],h_[1],q/.22);v,p=view(im,*kv(t,[(0,(150,296,1.20)),(.38,(164,304,1.34)),(e['lean'],(166,300,1.42))],shake(q,9)));LB(v,t,.04,e['lean']-.04,"SHE'S FOUR",'',None,CHER,52)
    elif t<e['drool']:
        a=e['lean'];im=wide(t);v,p=view(im,*kv(t,[(a,(180,262,1.16)),(e['drool'],(206,268,1.75))]));LB(v,t,a+.03,e['drool']-.04,"SHE'S LEANING",'FORWARD',None,CHER)
    elif t<e['still']:
        a=e['drool'];im=close(t-a+.42,per=.8);v,p=view(im,*kv(t,[(a,(182,250,1.5)),(e['still'],(184,262,1.72))]));LB(v,t,a+.03,e['still']-.04,'DROOLING','',None,CHER)
    elif t<e['why']:
        a=e['still'];im=med(t);v,p=view(im,*kv(t,[(a,(150,240,1.13)),(e['why'],(188,232,1.62))]));LB(v,t,a+.03,e['why']-.04,'AND SITTING','VERY STILL',None,CHER)
    elif t<e['back']:
        a=e['why'];u=.5-.5*math.cos((t-a)*5.2);im,_,_=hook(t,(lp(22,10,u)+math.sin(t*47),lp(12,3,u)+math.sin(t*39)*.8),1.,None);v,p=view(im,*kv(t,[(a,(158,296,1.20)),(e['back'],(164,302,1.40))]));LB(v,t,a+.03,e['back']-.05,'WHY MUST NOBODY','LOOK IN THERE?',None,CHER,40)
    elif t<e['lid']:
        a=e['back'];z=a+.40
        if t<z:im=prof(t,11);v,p=view(im,*kv(t,[(a,(170,200,1.3)),(z,(214,232,3.4))]))
        else:im,_=sect(t,'fold',0,'A');v,p=view(im,*kv(t,[(z,(190,190,1.35)),(e['lid'],(112,268,1.85))]))
        LB(v,t,a+.03,e['lid']-.04,'AT THE BACK','OF THE TONGUE',p(*PA_(.53,6.36)) if t>z+.12 else None,TEAL)
    elif t<e['when']:
        a=e['lid'];k=lp(.27,.80,ss(t,a,e['when']+.1));im,q=endo(t,'fly',k,n=0);ys,xs=np.nonzero(q['lid']);v,p=view(im,*kv(t,[(a,(150,226,1.36)),(e['when'],(150,220,1.55))]));LB(v,t,a+.03,e['when']-.04,'A SMALL LID','',p(xs.mean(),ys.max()-26),TEAL)
    elif t<e['norm']:
        a=e['when'];s=e['cov'];k=ss(t,s-.22,s+.06)*(1-ss(t,s+.92,s+1.2));im,q=sect(t,'fold',k,'B',34 if k<.3 else 0);u=cl((t-e['swal']-.02)/1.25)
        if 0<u<1:            # a mouthful goes over the lid, down the food pipe
            P=np.array([PB_(*z) for z in((.86,6.92),(.62,6.74),(.40,6.50),(.24,6.28),(.165,6.10),(.165,5.95),(.15,5.70),(.10,5.45))]);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];x,y=np.interp(u*L[-1],L,P[:,0]),np.interp(u*L[-1],L,P[:,1]);kit._b(im,x,y,15 if u<.74 else 11,hx('5a3a10 9a6a24 d0a04a f0d08a fff2cc'),(30,16,6))
        v,p=view(im,*kv(t,[(a,(140,226,1.14)),(s,(128,296,1.30)),(e['norm'],(128,302,1.36))]));LB(v,t,a+.03,s-.04,'WHEN YOU SWALLOW','',None,TEAL);LB(v,t,s,e['norm']-.04,'IT COVERS','THE WINDPIPE',p(*PB_(.32,5.93)) if t>s+.2 else None,TEAL)
    elif t<e['hers']:
        a=e['norm'];k=ss(t,a-.2,e['hers']+.2);i=int(round(k*13));l=e['leaf'];im=hero(t,HE['leaf'][i],0,(HE['green'][i],ss(t,l-.32,l+.02)));v,p=view(im,*kv(t,[(a,(150,250,1.14)),(l,(146,206,1.45)),(e['hers'],(146,196,1.62))]));LB(v,t,a+.03,e['hers']-.04,'NORMALLY: THIN','AS A LEAF',None,(60,150,70))
    elif t<e['fat']:
        a=e['hers'];n_=e['now'];k=lp(0,.12,ss(t,a+.3,n_))+lp(0,.42,ss(t,n_,e['fat']));k+=.012*math.sin(t*9);im,q=endo(t,'sw',k);v,p=view(im,*kv(t,[(a,(150,214,1.30)),(n_,(150,216,1.40)),(e['fat'],(150,222,1.55))]))
        if t<n_:edge(v,(190,30,44)) if int(t*6)%2 else None
        LB(v,t,a+.03,n_-.04,'HERS IS','INFECTED',None,CHER);LB(v,t,n_,e['fat']-.03,"NOW IT'S RED",'',None,CHER)
    elif t<e['top']:
        a=e['fat'];k=lp(.35,1,ss(t,a,e['cherry']+.04));q=HE['red'][int(round(k*8))];im=hero(t,q,1);ys,xs=np.nonzero(q['lid']);pop=ss(t,e['cherry']-.04,e['cherry']+.10);stem(im,xs.mean()-6,ys.min(),pop*(1+.12*math.sin(t*20)*math.exp(-max(0,t-e['cherry'])*6)));v,p=view(im,*kv(t,[(a,(150,206,1.34)),(e['top'],(150,156,1.55))],shake(t-e['cherry'],4)));LB(v,t,a+.02,e['top']-.04,'AND FAT','AS A CHERRY',None,CHER)
    elif t<e['so']:
        a=e['top'];b=e['all'];im,q=endo(t,'sw',1.0-.02*(math.sin(t*5)>0),34);v,p=view(im,*kv(t,[(a,(150,226,1.16)),(b,(150,214,1.45)),(b+.5,(150,186,2.5)),(e['so'],(150,184,2.75))]));LB(v,t,a+.03,b-.04,'RIGHT ON TOP','OF HER AIRWAY',None,CHER)
        if t>b+.35:x0,y0=p(125,170);x1,y1=p(175,197);k=(255,255,255) if int(t*6)%2 else (255,214,120);[cv2.line(v,q0,q1,cc,th) for cc,th in(((30,4,10),5),(k,2)) for X,sx in((int(x0),1),(int(x1),-1)) for Yq,sy in((int(y0),1),(int(y1),-1)) for q0,q1 in(((X,Yq),(X+14*sx,Yq)),((X,Yq),(X,Yq+14*sy)))]
        LB(v,t,b,e['so']-.04,'ALL SHE HAS LEFT','IS A SLIT',None,CHER)
    elif t<e['hurts']:
        a=e['so'];f=e['fwd'];h_=e['chin'];o=e['open'];g=lambda x:ss(t,x,x+.32);i=int(round(5*g(f)+4*g(h_)+3*g(o)));i=i if i<12 else 12+pp(t,5,3);im=prof(t,i)
        if i>=11:drool(im,t,*MP[i],.9,34)
        v,p=view(im,*kv(t,[(a,(140,236,1.13)),(f,(148,232,1.24)),(h_,(160,236,1.40)),(h_+.3,(182,222,1.62)),(o,(182,222,1.66)),(o+.3,(200,230,1.95)),(e['hurts'],(200,230,2.0))]))
        LB(v,t,a+.03,f-.05,'HER BODY FOUND','WHAT WORKS',None,TEAL);LB(v,t,f,h_-.05,'LEAN FORWARD','',None,TEAL);LB(v,t,h_,o-.05,'CHIN OUT','',None,TEAL);LB(v,t,o,e['hurts']-.04,'MOUTH OPEN','',None,TEAL)
    elif t<e['spit']:
        a=e['hurts'];im,q=sect(t,'sw',1,'B',22,.35);u=t-a
        for j in range(3):
            w_=(u*1.7+j/3)%1;x,y=PB_(.315,6.185);cv2.circle(im,(int(x),int(y)),int(50+44*w_),(255,120,110) if w_<.6 else (150,40,50),2)
        for j in range(26):             # spit pools above it
            r=np.random.default_rng(j);x,y=PB_(.20+r.uniform(-.03,.32),6.33+r.uniform(-.02,.05)+.006*math.sin(t*5+j));cv2.circle(im,(int(x),int(y)),int(r.integers(2,6)),(120,184,204),-1);cv2.circle(im,(int(x)-1,int(y)-1),1,(236,250,252),-1)
        v,p=view(im,*kv(t,[(a,(130,250,1.3)),(e['spit'],(130,240,1.5))],shake(u-.05,5)));LB(v,t,a+.03,e['spit']-.04,'SWALLOWING HURTS','',None,CHER)
    elif t<e['push']:
        a=e['spit'];im=close(t-a+.35,per=.62,L=60);v,p=view(im,*kv(t,[(a,(184,262,2.1)),(e['push'],(178,268,1.45))]));LB(v,t,a+.03,e['push']-.04,'SO THE SPIT','JUST RUNS',None,(70,150,190))
    elif t<e['d1']:
        a=e['push'];b=e['cry'];z=e['close'];s=e['shut'];rw=s+.36
        if t<b:
            k=ss(t,e['down']-.05,e['down']+.55);im,q=sect(t,'pr',k,'A',26 if k<.5 else 10);x,y=PA_(1.02,lp(6.86,6.60,k));xx=lp(90,0,ss(t,a,a+.18))
            P=np.array([(x-34,y+1),(x-30,y-5),(330,y-26),(330,y-14),(x-26,y+6)])+np.array([xx,0]);Q=[np.round(P).astype(np.int32)];cv2.fillPoly(im,Q,(226,184,120));cv2.polylines(im,Q,True,(40,22,12),2);cv2.line(im,tuple(int(q_) for q_ in P[1]+[3,2]),tuple(int(q_) for q_ in P[2]+[0,3]),(255,232,186),2)
            v,p=view(im,*kv(t,[(a,(136,230,1.14)),(e['down']+.1,(118,246,1.30)),(b,(100,266,1.62))]))
        elif t<z:im=close(t,5+int(t*5)%2,0,cry=1);v,p=view(im,*kv(t,[(b,(182,232,1.4)),(z,(184,236,1.62))]))
        else:
            k=ss(t,z+.05,s) if t<rw else 1-ss(t,rw,e['d1']-.05);im,q=endo(t,'pu',k,26 if k<.6 else 0);v,p=view(im,*kv(t,[(z,(150,214,1.45)),(s,(150,200,1.7)),(rw,(150,200,1.75)),(e['d1'],(150,214,1.4))],shake(t-s,6)))
            if s<t<rw and int(t*12)%2:edge(v,(220,24,40))
        if t>rw:v=rewind(v,t)
        else:v=whatif(v,t,a)
        LB(v,t,a+.03,b-.04,'PUSH DOWN','HER TONGUE...',None,CHER);LB(v,t,b,z-.04,'OR MAKE HER CRY','',None,CHER);LB(v,t,z,rw-.02,'AND THE SLIT','CAN CLOSE',None,CHER)
    elif t<e['this']:
        a=e['d1'];b=e['d2'];d=e['d3']
        if t<b:
            u=ss(t,a,a+.5);im,_,_=hook(t,(lp(80,30,u),lp(56,18,u)),0.,None);v,p=view(im,*kv(t,[(a,(150,280,1.2)),(b,(150,284,1.3))]));B=card(v,t-a,'SAY','"OPEN WIDE"',340);cross(v,t-e['wide']-.02,*B)
        elif t<d:im=flatv(t,ss(t,b+.05,e['flat']+.1));v,p=view(im,*kv(t,[(b,(150,236,1.13)),(d,(150,244,1.26))]));B=card(v,t-b,'LAY HER','FLAT',340);cross(v,t-e['flat']-.02,*B)
        else:
            im=FI['im'].copy();s=((t-d)*520)%700;k=np.abs(Y_-s)<3;im[k]=np.clip(im[k]*1.3+50,0,255);v,p=view(im,*kv(t,[(d,(150,230,1.14)),(e['this'],(130,262,1.32))]));B=card(v,t-d,'SEND HER','FOR AN X-RAY',340);cross(v,t-e['ray']-.02,*B)
    elif t<e['sus']:
        a=e['this'];im,q=endo(t,'sw',1.,34);v,p=view(im,*kv(t,[(a,(150,214,1.95)),(a+.3,(150,220,1.34)),(e['sus'],(150,214,1.5))],shake(t-a-.2,5)));LB(v,t,a+.03,e['sus']-.04,'THIS IS','EPIGLOTTITIS',None,CHER)
    elif t<e['leave']:
        a=e['sus'];im=wide(t);v,p=view(im,*kv(t,[(a,(186,262,1.12)),(e['leave'],(200,264,1.32))]));v=doorpov(v,t,ss(t,a-.1,e['leave']+.2));LB(v,t,a+.03,e['leave']-.04,'SUSPECT IT FROM','THE DOORWAY',None,TEAL)
    elif t<e['bring']:
        a=e['leave'];im=med(t);v,p=view(im,*kv(t,[(a,(150,250,1.13)),(e['bring'],(166,236,1.36))]));LB(v,t,a+.03,e['bring']-.04,'LEAVE HER ON',"HER MOTHER'S LAP",None,TEAL)
    elif t<e['anti']:
        a=e['bring'];u=cl((t-a)/1.0);d=(1-u)
        if u<1:i=int(t*9)%8;ex=[trans(TM['b'][(i+4)%8],-.10*d,-.80*d),trans(TM['a'][i],-.12*d,-.95*d)]
        else:j=pp(t,2,2);ex=[TM['bs'][j],TM['as_'][j]]
        im=wide(t,[q for q in map(clipz,ex) if q]);v,p=view(im,*kv(t,[(a,(138,240,1.11)),(e['anti'],(156,246,1.15))]));LB(v,t,a+.03,e['anti']-.04,'THE AIRWAY TEAM','COMES TO HER',None,TEAL)
    elif t<e['bark']:
        a=e['anti'];im=bag(t);v,p=view(im,*kv(t,[(a,(150,262,1.12)),(e['bark'],(150,266,1.2))]));steps(v,t);LB(v,t,a+.03,e['bark']-.04,'ANTIBIOTICS COME','AFTER THAT',None,TEAL)
    elif t<e['home']:
        a=e['bark'];b=e['drink'];d=e['croup'];im=croup(t);s=shake(t-a-.2,6) if t<a+.58 else shake(t-a-.62,6);v,p=view(im,*kv(t,[(a,(150,240,1.14)),(b,(150,244,1.24)),(d,(150,232,1.34)),(e['home'],(150,232,1.44))],s if t<b else (0,0)));LB(v,t,a+.03,b-.04,'A BARKING COUGH','',None,SAND);LB(v,t,b,d-.04,'STILL DRINKING','',None,SAND);LB(v,t,d,e['home']-.04,'MORE LIKE','CROUP',None,SAND)
    elif t<e['call']:
        a=e['home'];im=homes(t);v,p=view(im,*kv(t,[(a,(150,250,1.12)),(e['call'],(164,250,1.2))]));LB(v,t,a+.03,e['call']-.03,'AT HOME?','',None,GOLD)
    elif t<e['keep']:
        a=e['call'];im=phone(t);v,p=view(im,*kv(t,[(a,(150,262,1.11)),(e['keep'],(146,240,1.16))]));LB(v,t,a+.03,e['keep']-.04,'CALL AN','AMBULANCE',None,CHER)
    elif t<e['end']:
        a=e['keep'];im=homes(t,ss(t,a-.1,a+.2));v,p=view(im,*kv(t,[(a,(186,262,1.35)),(e['end'],(206,266,1.75))]));LB(v,t,a+.03,e['end']-.04,'KEEP HER','UPRIGHT',None,TEAL)
    else:
        a=e['end'];z=DUR-.62
        if t<a+.72:im=med(t);v,p=view(im,*kv(t,[(a,(172,236,1.35)),(a+.72,(196,226,1.9))]))
        else:
            u=ss(t,z,DUR+.10);im,_,_=hook(t,(lp(190,74,u),lp(120,52,u)),0.,None);v,p=view(im,*kv(t,[(a+.72,(126,270,1.5)),(DUR,(150,296,1.20))]))
        LB(v,t,a+.03,DUR-.16,'SHE SITS STILL','FOR A REASON',None,CHER,366 if t<a+.72 else 366)
    if not(e['anti']<=t<e['safe']-9) and not(e['bark']<=t<e['home']):gauge(v,t)
    return cuts(v,t,C,['lean','drool','still','why','back',e['back']+.40,'lid','when','norm','hers','fat','top','so','hurts','spit','push','cry','close','d1','d2','d3','this','sus','leave','bring','anti','bark','drink','home','call','keep','end',e['end']+.72])
MP={i:(221,239) for i in range(11,15)}
if __name__=='__main__':main('cherrylid',frame,DUR,sys.argv)
