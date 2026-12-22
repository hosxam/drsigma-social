import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit;from kit import _b
sys.path.insert(0,'/home/claude/px/vid/heatstroke')
from scen import *
A=lambda n:pickle.load(open(HERE+f'a_{n}.pkl','rb'))
C,DUR=cues('heatstroke',json.load(open(HERE+'cues.json')),tail=1.15)
c=C;TILE=np.tile(B8+.5,(66,38))[:H,:W]
# ---------- baked layers
def cache(f,fn):
    p=HERE+f
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
SITE,SHADE,TUB,AMB=cache('c_bg.pkl',lambda:(site(),site(True),tub(),ambulance()))
FALL,KNEEL,KNEELB,STAND,HEADH,FACE,TUBM,SIT,GHOST,GHELM,BRAIN,LIVER,HELM,VEST=[A(n) for n in('fall','kneel','kneelb','stand','headh','face','tubm','sit','ghost','ghosth','brain','liver','helm','vest')]
def _mus():
    o=M.MEM;M.MEM=-120;r=(M.interior(M.MUS),M.interior(M.MUSD,line=(16,8,20)));M.MEM=o;return r
MU=cache('c_mus.pkl',_mus)
def field(s,seed):n=noise(H,W,s,seed);return np.argsort(np.argsort(n.ravel())).reshape(H,W)/(H*W)
FD=field(11,5)*.85+field(3,9)*.15
def tn(a,col,k):return np.clip(a*(1-k)+np.array(col)*k,0,255).astype(np.uint8)
# ---------- instrument: the thermometer (always on screen)
def temp(t):
    for a,b,x,y in((-1,.12,38.4,38.4),(.12,.75,38.4,41),(.75,c['fever'],41,41),(c['fever'],c['up']-.1,37,37),(c['up']-.1,c['up']+.7,37,39.6),(c['up']+.7,c['down']-.15,39.6,39.6),(c['down']-.15,c['down']+.55,39.6,37.2),(c['down']+.55,c['fine'],37.2,37),(c['fine'],c['been'],41,41),(c['been'],c['nothing']-.3,39.2,41),(c['nothing']-.3,c['cold']+.5,41,41),(c['cold']+.5,c['notub'],41,40.3),(c['notub'],c['fan'],40.6,40.5),(c['fan'],c['stop'],40.5,40.0),(c['stop'],c['stop']+.85,40.4,39),(c['stop']+.85,c['dry'],39,39),(c['dry'],c['ice']+.25,41,41),(c['ice']+.25,DUR,41,39.4)):
        if a<=t<b:return lp(x,y,ss(t,a,b))
    return 39.4
def thermo(v,t,T,x=231,y=52,num=True,hot=None,stop=0.,big=1):
    """glass tube with 39 40 41 ticks; big=2 for the close shot"""
    w,h=34,250;b=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);yy,xx=np.mgrid[0:h,0:w];cx=22;top,bot=36,214
    g=((np.abs(xx-cx)<8)&(yy>top)&(yy<bot))|((xx-cx)**2+(yy-top)**2<64)|((xx-cx)**2+(yy-bot-10)**2<121);o=cv2.dilate(g.astype(np.uint8),np.ones((3,3)))>0
    b[o]=(16,16,26);b[g]=(196,214,224);b[g&(xx<cx-4)]=(246,252,255);b[g&(xx>cx+4)]=(132,152,172);i=((np.abs(xx-cx)<4)&(yy>top)&(yy<bot+6))|((xx-cx)**2+(yy-bot-10)**2<64);b[i]=(44,40,56)
    Y=lambda q:bot-6-(q-36.)*(bot-top-10)/5.8;hotc=T>40.05 if hot is None else hot;pal=((150,10,26),(236,40,48),(255,150,130)) if hotc else ((176,60,10),(246,140,30),(255,216,140)) if T>38 else ((10,96,110),(30,180,170),(170,246,226))
    k=i&(yy>=Y(T));b[k]=pal[1];b[k&(xx<cx-1)]=pal[2];b[k&(xx>cx+1)]=pal[0];m|=o
    if num:
        for q in(39,40,41):
            r=int(Y(q));b[r,cx-13:cx-7]=(250,246,232);b[r+1,cx-13:cx-7]=(16,16,26);m[r:r+2,cx-13:cx-7]=True
    if big>1:b=b.repeat(2,0).repeat(2,1);m=m.repeat(2,0).repeat(2,1);h*=2;w*=2;v=v
    yc=max(0,-y);y1=min(VH,y+h);x1=min(VW,x+w);q=m[yc:y1-y,:x1-x];v[y+yc:y1,x:x1][q]=b[yc:y1-y,:x1-x][q]
    if num:
        for q in(39,40,41):
            xx_,yy_=x+(cx-24)*big+(0 if big==1 else 2),y+int(Y(q))*big;v[yy_-5:yy_+6,xx_-2:xx_+12]=(16,16,26);txt(v,(xx_,yy_-5),str(q),SK,(255,250,236),'la')
        s=f'{int(T+.3)}°';W2=44;x0,y0=(x-14,y-22) if big==1 else (x+48,36);hs=hotc and int(t*6)%2;v[y0-2:y0+30,x0-2:x0+W2+2]=(16,16,26);v[y0:y0+28,x0:x0+W2]=(12,26,32);v[y0:y0+2,x0:x0+W2]=pal[1];txt(v,(x0+W2//2+1,y0+15),s,VT(32),(255,214,210) if hs else (255,90,90) if hotc else (255,196,90),'mm')
    return x+cx*big,y+int(Y(T))*big,(lambda q:y+int(Y(q))*big)
# ---------- small things
def shadow(im,x,y,rx,ry,k=.55):
    q=(((X_-x)/rx)**2+((Y_-y)/ry)**2<1)&(TILE<.8);im[q]=(im[q]*k).astype(np.uint8)
def haze(im,t):
    s=(1.6*np.sin(np.arange(H)/5.+t*9)*np.clip((np.arange(H)-200)/90,0,1)*np.clip((372-np.arange(H))/40,0,1)).round().astype(int);x=(np.arange(W)[None]+s[:,None])%W;return im[np.arange(H)[:,None],x]
def dust(im,t,x,y,n=16,seed=1):
    if not 0<=t<.9:return
    r=np.random.default_rng(seed)
    for i in range(n):
        s=1 if i%2 else -1;q=t/.9;px=x+s*(10+r.uniform(20,90)*q**.6);py=y-r.uniform(2,34)*q**.5;rr=(4+12*q)*r.uniform(.6,1.1);k=((X_-px)**2+((Y_-py)*1.4)**2<rr*rr)&(TILE<.75*(1-q));im[k]=(im[k]*.3+np.array([236,200,142])*.7).astype(np.uint8)
def drop(im,x,y,r=3,col=((20,60,96),(120,200,236),(244,254,255))):
    x,y=int(x),int(y);p=np.array([(x,y-int(r*1.9)),(x-r,y),(x-r//2-1,y+r-1),(x+r//2+1,y+r-1),(x+r,y)],np.int32);cv2.fillPoly(im,[p],col[1]);cv2.polylines(im,[p],True,col[0],1);im[max(0,y-1):y+1,max(0,x-r//2):max(0,x-r//2)+1]=col[2]
def sweat(im,t,pts,seed=2,L=60,big=0):
    r=np.random.default_rng(seed)
    for i,(x,y) in enumerate(pts):
        q=(t*r.uniform(.35,.6)+r.uniform())%1;X=lambda z:x+1.2*math.sin(z/7)
        if q<.4:rr=1+int(q/.4*2.4);yy=y
        else:
            rr=3;yy=y+L*((q-.4)/.6)**1.7
            if big:
                for z in range(int(y),int(yy)-4):
                    if 0<z<H and 1<X(z)<W-3:x1=int(X(z));im[z,x1-1:x1+2]=np.clip(im[z,x1-1:x1+2]*1.12+np.array([22,24,26]),0,255);im[z,x1+2]=(im[z,x1+2]*.8).astype(np.uint8)
        drop(im,X(yy),yy,rr+(1+i%2 if big else 0))
def embers(im,t,n=26,seed=3,y0=520,col=((255,120,30),(255,214,110))):
    r=np.random.default_rng(seed)
    for i in range(n):
        q=(t*r.uniform(.25,.6)+r.uniform())%1;x=r.uniform(0,W)+9*math.sin(t*2+i);y=lp(y0,-10,q);s=1+i%2
        if x>1 and y>1:im[int(y):int(y)+s+1,int(x):int(x)+s+1]=col[i%2]
def burn(im,al,dd,m,k):
    """tissue dies along a glowing front, 0<=k<=1"""
    k=k*1.12-.05;im[m]=al[m];q=m&(FD<k);im[q]=dd[q];e=m&(np.abs(FD-k)<.020);im[e]=(255,120,30);e=m&(np.abs(FD-k)<.008);im[e]=(255,240,160)
def full(im,d,x=150,y=240,**k):
    return put(im,d['im'],d['m'],x,y,**k)
def cyc(L,t,f=5.):return L[int(t*f)%len(L)]
HY=np.array(json.load(open(HERE+'hyp.json')))       # hypothalamus, body metres
GX,GY=0,0
HP2=apix(BRAIN[0],HY);HPX=(float(HP2[0])+GX,float(HP2[1])+GY);DX,DY=136,322
def headscene(t,hot=0.,helm=False,dead=0.):
    im=bgd2(hot).copy();g=GHOST[0];gm=np.roll(np.roll(g['m'],GY,0),GX,1);gi=np.roll(np.roll(g['im'],GY,0),GX,1)
    l=(gi@np.array([.3,.59,.11]))/255.;p=hx('0a1226 122042 1c3262 2a4a84 3e68a4 5c8cc0 88b4da') if hot<.5 else hx('260a10 42121a 641c20 8a2c28 ae4632 ce6a44 eca070');k=gm;im[k]=ramp(np.clip(l*.95-.05,0,.99),p,.9)[k]
    ol=cv2.dilate(gm.astype(np.uint8),np.ones((3,3)))>0;ol&=~gm;im[ol]=(120,190,230) if hot<.5 else (255,150,80)
    a,b=BRAIN;bm=np.roll(np.roll(a['m'],GY,0),GX,1);R=lambda z:np.roll(np.roll(z,GY,0),GX,1);im[cv2.dilate(bm.astype(np.uint8),np.ones((3,3)))>0]=(16,6,16)
    burn(im,R(a['im']),R(b['im']),bm,dead) if dead>0 else im.__setitem__(bm,R(a['im'])[bm])
    if helm:
        q=GHELM[0];hm=R(q['m']);hi=R(q['im']);k=hm&~bm&(TILE<.55);im[k]=hi[k];o=hm&~(cv2.erode(hm.astype(np.uint8),np.ones((5,5)))>0);im[o]=(250,206,60)
    return im
_bg={}
def bgd2(hot):
    k=round(hot,1)
    if k not in _bg:_bg[k]=bgd('0a0e18 101726 182236 22304a' if hot<.5 else '16060a 280a10 3e1014 5a1c18',3,(130,170,120))
    return _bg[k]
def wire(im,t,col=(255,196,70),on=True):
    P=bez([HPX,(HPX[0]+6,HPX[1]+34),(DX-10,DY-110),(DX,DY-72)],26);q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,(14,10,20),5);cv2.polylines(im,q,False,(150,120,60),2)
    r=int(5+2*math.sin(t*9));cv2.circle(im,(int(HPX[0]),int(HPX[1])),r+4,(20,8,12),2);cv2.circle(im,(int(HPX[0]),int(HPX[1])),r+2,col,1);cv2.circle(im,(int(HPX[0]),int(HPX[1])),4,col,-1);cv2.circle(im,(int(HPX[0])-1,int(HPX[1])-1),1,(255,255,240),-1)
    if on:
        for j in range(4):
            u=((t*1.6+j/4)%1)*25;i=int(u);p=P[i]*(1-u+i)+P[min(25,i+1)]*(u-i);cv2.circle(im,(int(p[0]),int(p[1])),3,(40,16,8),-1);cv2.circle(im,(int(p[0]),int(p[1])),2,(255,240,170),-1)
BODY=[(150,120),(138,170),(168,165),(150,210),(134,250),(166,262),(146,320),(166,350)]
def heatrays(im,t,k=1.):
    r=np.random.default_rng(6)
    for i in range(int(34*k)):
        q=(t*r.uniform(.9,1.4)+r.uniform())%1;bx,by=BODY[i%8];sx,sy=226+r.uniform(-14,14),86+r.uniform(-10,14);x,y=lp(sx,bx,q),lp(sy,by,q);a=math.atan2(by-sy,bx-sx);u,w=math.cos(a),math.sin(a);s=5+3*q
        for z,cc in((3.4,(150,40,10)),(0,(255,132,30) if i%3 else (255,214,90))):
            pts=np.array([(x-u*s*2-w*(2.4+z*.4),y-w*s*2+u*(2.4+z*.4)),(x+u*(s+z*.6),y+w*(s+z*.6)),(x-u*s*2+w*(2.4+z*.4),y-w*s*2-u*(2.4+z*.4))]);cv2.fillPoly(im,[pts.astype(np.int32)],cc)
def coolout(im,t,n=5):
    for i in range(n):
        q=(t*.45+i/n)%1;x=118-34*q+5*math.sin(t*3+i);y=lp(200+(i*37)%90,150+(i*37)%90-20,q)
        k=((X_-x)**2+(Y_-y)**2<(3+4*q)**2)&(TILE<.7*(1-q));im[k]=(120,206,240)
WX,WY,WR,WQ=150,306,131,41
def water(im,t,calm=1.,seed=0):
    """surface inside the tub"""
    U,V=(X_-WX)/WR,(Y_-WY)/WQ;d=U*U+V*V;k=d<1;r=np.hypot((X_-150)/1.0,(Y_-292)*3.);v=.40+.13*np.sin(r/6.5-t*6)*np.exp(-r/95)*1.5+.07*np.sin(X_/9+t*2.2+np.sin(Y_/3.))+.10*V-.12*U+.05*noise_c(2)
    im[k]=ramp(np.clip(v,0,.99),hx('0e3a5e 175480 2474a4 3b98c4 66bcdc 9cdcee dcf6fc'),.8)[k]
CUB=[(52,296,13,.2),(80,318,17,-.3),(112,331,15,.5),(150,337,18,-.1),(190,331,16,.35),(222,318,15,-.4),(249,298,13,.1),(66,283,9,.6),(236,284,10,-.5),(100,300,10,.9),(206,299,11,.2)]
def tubscene(t,t0,drop_=True,cubes=1.):
    im=SHADE.copy();(b,bm),(f,fm)=TUB;im[bm]=b[bm];water(im,t);q=t-t0;dy=0
    if drop_:dy=int(-190*(1-ss(q,.0,.32))) ;dy+=int(10*math.exp(-6*max(0,q-.32))*math.sin(max(0,q-.32)*22)) if q>.32 else 0
    d=cyc(TUBM,t,5);J=im.copy();y=266+dy;m=full(J,d,150,y);yn=lambda x:293+7*np.sqrt(np.clip(1-((x-150)/92)**2,0,1))
    wl=yn(X_)+1.5*np.sin(X_/8+t*4);ab=m&(Y_<wl);un=m&(Y_>=wl)&(((X_-WX)/WR)**2+((Y_-WY)/WQ)**2<1)&(TILE<.30);im[ab]=J[ab];im[un]=(J[un]*.55+np.array([20,80,120])*.45).astype(np.uint8)
    if q>.25 or not drop_:
        e=m&(np.abs(Y_-wl)<1.3);im[e]=(226,248,255);k=(np.abs(((X_-150)/98)**2+((Y_-298)/20)**2-1-.12*math.sin(t*5))<.05)&(Y_>296);im[k]=(190,234,248)
    for i,(x,yy,s,r) in enumerate(CUB):
        tt=q-.36-.05*i if drop_ else 9
        if tt<0:continue
        fy=0 if tt>.28 else -(1-(tt/.28)**2)*260;ice(im,x+3*math.sin(t*1.3+i),yy+2*math.sin(t*2.4+i*1.7)+fy,s,r+.12*math.sin(t*1.7+i),i%5)
    fm2=fm;im[fm2]=f[fm2]
    if drop_ and .22<q<1.1:
        r=np.random.default_rng(3);u=q-.22
        for i in range(44):
            a=r.uniform(-2.7,-.45);s=r.uniform(130,330);x=150+(60*(1 if i%2 else -1))*r.random()+math.cos(a)*s*u;yy=296+math.sin(a)*s*u+520*u*u;drop(im,x,yy,2+i%3)
    r=np.random.default_rng(12)
    for i in range(16):                 # cold mist rolling over the rim
        p=(t*r.uniform(.12,.25)+r.uniform())%1;x=r.uniform(20,280)+14*math.sin(t+i);yy=lp(318,262,p);rr=5+11*p;k=((X_-x)**2+((Y_-yy)*1.8)**2<rr*rr)&(TILE<.42*math.sin(math.pi*p));im[k]=(im[k]*.35+np.array([226,244,252])*.65).astype(np.uint8)
    return im
KCD=None
def kidneyscene(t,k):
    global KCD
    if KCD is None:g=(KC.astype(float)@np.array([.3,.59,.11]))[...,None]*np.array([.84,.72,.86]);KCD=np.clip(g*1.15+10,0,255).astype(np.uint8)
    im=KC.copy();U,V=(X_-150)/112.,(Y_-252)/180.;m=(KC.max(-1)>0)&(X_>42)&(X_<248)&(Y_>74)&(Y_<430)&((KC[...,0].astype(int)-KC[...,2])>14);m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;burn(im,KC,KCD,m,k)
    for j in range(12):
        i=j%8;P=[KF(KD['tips'][i]),KF(KD['maj'][i]),KF(KD['pv'])]+[KF(p) for p in KD['ur'][::3]]
        if j/12>k:flow(im,P,((t*.9+j*.17)%1.9)*230)
    return im
def musclescene(t,k):
    a,b=MU;s=int(3*math.sin(t*9)*(1-k));a=np.roll(a,s,1);b=np.roll(b,s,1);im=a.copy();burn(im,a,b,np.ones((H,W),bool),k*.8)
    # torn fibres: dark gaps with frayed ends, myoglobin-red beads drifting out
    y=(Y_+5*np.sin(X_/40)+3*np.sin(X_/17+2)+X_*.16);row=np.floor(y/15).astype(int);r=np.random.default_rng(8);cx=r.uniform(20,280,99)[row%99];w=(r.uniform(3,17,99)*(r.random(99)<.72))[row%99]*ss(k,.25,.9);fr=2.2*np.sin(y*2.1)+1.5*np.sin(y*4.3+row);g=(np.abs(X_-cx)+fr<w)&(w>1);im[g]=(26,6,18);e=(np.abs(X_-cx)+fr>=w)&(np.abs(X_-cx)+fr<w+2.2)&(w>1);im[e]=(255,206,180)
    for i in range(22):
        q=(t*r.uniform(.35,.7)+r.uniform())%1;j=r.integers(4,30);x0=r.uniform(20,280)
        if r.random()<k*1.3:_b(im,x0+26*math.sin(i+q*3),lp(470,30,(q+j/40)%1),2.6,hx('4a0a10 8c1a1e d23a34 ff8a70'),(24,4,10))
    return im
def liverscene(t,k):
    im=(CH*.75).astype(np.uint8);a,b=LIVER;f=lambda z:np.roll(z,84,0);m=f(a['m']);m[:84]=False;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,4,8);burn(im,f(a['im']),f(b['im']),m,k);return im
# organ status row
def thumbs():
    o=[]
    for n,(d,bx,) in enumerate(((BRAIN,(24,120,232,330)),(None,None),(LIVER,(0,40,300,320)),(None,None))):
        r=[]
        for j in(0,1):
            z=np.zeros((34,40,3),np.uint8);z[:]=(14,30,38) if j==0 else (16,14,22)
            if n==1:q=cv2.resize(MU[j][100:236,100:260],(36,30),interpolation=cv2.INTER_AREA);z[2:32,2:38]=q
            else:
                if n==3:a,m,_=S.BK['ks'];a=a if j==0 else grey(a,1.)//2;s=.29
                else:a,m=d[j]['im'],d[j]['m'];ys,xs=np.nonzero(m);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];s=min(36/a.shape[1],30/a.shape[0])
                w,h=max(1,int(a.shape[1]*s)),max(1,int(a.shape[0]*s));q=cv2.resize((a*m[...,None]).astype(np.uint8),(w,h),interpolation=cv2.INTER_AREA);mm=cv2.resize(m.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)>.5;y,x=(34-h)//2,(40-w)//2;z[y:y+h,x:x+w][mm]=q[mm]
            r.append(z)
        o.append(r)
    return o
TH=thumbs()
def status(v,t,ts):
    for i,(a,t0) in enumerate(zip(TH,ts)):
        x,y=14+i*48,28;d=t>t0+.55;n=t>=t0 and not d;col=(255,60,70) if n and int(t*10)%2 else (224,60,70) if d else (90,220,170);v[y+3:y+39,x+3:x+45]=(6,6,10);v[y-2:y+36,x-2:x+42]=(14,12,20);v[y-1:y+35,x-1:x+41]=col;v[y:y+34,x:x+40]=a[1 if d or (n and int(t*10)%2) else 0]
        if d:cv2.line(v,(x+4,y+4),(x+35,y+29),(60,6,16),5);cv2.line(v,(x+4,y+4),(x+35,y+29),(226,34,52),3)
SW_=[(108,128),(150,122),(190,130),(232,140),(96,180),(82,214),(120,236),(205,232),(236,220),(138,300),(100,268),(230,262),(170,146),(214,170),(60,470),(180,440),(240,470),(120,420)]
FBG=None
def facescene(t,hot=.16):
    global FBG
    if FBG is None:FBG=cv2.resize(SITE[60:330,90:300],(W,H),interpolation=0)
    im=FBG.copy();flare(im,t,232,70,34);d=FACE[0];dy=int(round(2*math.sin(t*3)));full(im,d,150,262+dy,tint=((255,60,30),hot+.04*math.sin(t*4)))
    sweat(im,t,[(x,y+dy) for x,y in SW_],2,60,1);sweat(im,t+.4,[(x+9,y+16+dy) for x,y in SW_[::2]],5,46,1);return im
def card2(v,q,a,b,y,x=8,w=214,h=74):
    hh=max(3,int(h*ss(q,0,.13)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if q>.12:txt(v,(x+w//2+1,y+20),a,VT(32),(22,18,30),'mm');txt(v,(x+w//2+1,y+50),b,VT(32),(22,18,30),'mm')
    return x,y,w,h
def sway(v,t,k):
    """double vision"""
    if k<=0:return v
    s=int(round(6*k*math.sin(t*3.1)));z=np.roll(v,s,1);m=(BM[:VH,:VW]<.45);o=v.copy();o[m]=z[m];return o
def hookframe(t):
    q=t-.06;im=haze(SITE,t);flare(im,t,226,86);i=int(cl(q/1.02,0,.999)*22);d=FALL[i] if q<1.02 else cyc(KNEEL,t,5);hit=.80;h=t-hit;dx,dy=shake(h,7);shadow(im,160,440,62+30*ss(t,.4,.9),9);full(im,d,150,240,tint=((255,70,20),.10+.05*math.sin(t*5)));dust(im,h,165,440)
    v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,245,1.10)),(.55,(150,245,1.10)),(1.35,(168,226,1.62)),(c['why'],(170,222,1.72))]),(dx,dy,0))]);return v,p
def frame(t):
    if t<c['why']:                       # he drops
        v,p=hookframe(t);LB(v,t,.62,c['why']-.05,'41°C','AND CONFUSED');
        if t>.45 and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['fever']:                   # tablet bounces off the helmet
        a=c['why'];im=haze(cv2.resize(SITE[40:360,60:300],(W,H),interpolation=0),t);flare(im,t,250,60,30);full(im,cyc(HEADH,t,4),150,300,tint=((255,60,20),.12+.04*math.sin(t*5)));sweat(im,t,[(96,262),(120,300),(170,330),(210,330),(226,300),(110,340),(200,372)])
        for t0,sg in((a+.22,1),(a+1.12,-1)):
            q=t-t0
            if 0<=q<.30:tablet(im,150+sg*8,lp(-40,66,(q/.30)**2),28,.6,q*6*sg)
            elif q>=.30:u=q-.30;tablet(im,158 if sg>0 else 142,66,28,.6,0) if False else tablet(im,150+sg*8+sg*190*u,66-250*u+620*u*u,28,.35+.4*abs(math.cos(u*9)),1.8*sg+u*8*sg)
        h=max((t-t0-.30 for t0 in(a+.22,a+1.12) if t>=t0+.30),default=9);h=min([t-t0-.30 for t0 in(a+.22,a+1.12) if t>=t0+.30] or [9]);dx,dy=shake(h,4);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,250,1.10)),(c['fever'],(156,232,1.24))]),(dx,dy,0))]);v=sway(v,t,.8);LB(v,t,a+.02,c['fever']-.05,'WHY WON\'T','PARACETAMOL WORK?')
    elif t<c['fine']:                    # a fever: the brain turns its dial up, the tablet turns it down
        a,u,b,d=c['fever'],c['up'],c['para'],c['down'];hot=ss(t,u,u+.6)*(1-ss(t,d,d+.5));im=headscene(t,hot);ang=lp(NRM,HI,ss(t,u-.12,u+.5));ang=lp(ang,NRM,ss(t,d-.15,d+.45));pr=0
        k=ss(t,a+.45,a+.7);wire(im,t,on=k>0) if k>0 else None
        if hot>.1:embers(im,t,int(26*hot))
        if t>=b:x=lp(-50,DX-66,ss(t,b,b+.35));pr=ss(t,d-.25,d-.05);tablet(im,x+8*pr,DY+6,30,.8,-.3+.25*pr) if False else None
        if k>0:dial(im,DX,DY,ang+(2.5*math.sin(t*40) if u<t<b else 0),.80*k)
        if t>=b:x=lp(-50,DX-74,ss(t,b,b+.35));tablet(im,x+10*pr,DY+2,30,.86,-.4+1.3*pr)
        v,p=view(im,*keys(t,[(a,(130,170,1.35)),(a+.5,(136,190,1.3)),(u-.3,(146,268,1.10)),(u+.5,(146,284,1.22)),(b,(146,284,1.22)),(d,(140,290,1.25)),(c['fine'],(140,288,1.22))]))
        if t>a+.7:pass
        LB(v,t,a+.08,u-.32,'A FEVER','STARTS IN HERE',p(*HPX),GOLD);LB(v,t,u-.22,b-.05,'THE BRAIN','TURNS HEAT UP');LB(v,t,b+.05,c['fine']-.05,'PARACETAMOL','TURNS IT DOWN',None,GRN)
    elif t<c['been']:                    # his dial is fine
        a=c['fine'];im=headscene(t,1.,True);wire(im,t);dial(im,DX,DY,NRM+1.2*math.sin(t*7),.80);v,p=view(im,*keys(t,[(a,(140,250,1.10)),(c['been'],(138,300,1.42))]));n=math.radians(NRM);LB(v,t,a+.05,c['been']-.05,'HIS THERMOSTAT','IS FINE',None,GRN)
        if int(t*5)%2:q=p(DX+math.cos(n)*66,DY+8+math.sin(n)*66);cv2.circle(v,q,13,(12,60,36),3);cv2.circle(v,q,13,(90,250,150),1)
    elif t<c['nothing']:                 # the sun pours heat in
        a=c['been'];b=c['heat'];k=ss(t,a+.3,b+.4);im=haze(SITE,t);flare(im,t,226,86,26+int(6*k));shadow(im,158,440,56,9);full(im,cyc(STAND,t,5),150,240,tint=((255,84,30),.04+.16*k+.05*math.sin(t*8)));heatrays(im,t,.35+.65*k);coolout(im,t);sweat(im,t,[(158,88),(150,96),(176,190),(118,210),(140,180)],4,30);v,p=view(im,*keys(t,[(a,(206,110,1.9)),(a+.9,(160,240,1.12)),(b+.2,(158,240,1.12)),(c['nothing'],(158,200,1.45))]));LB(v,t,a+.1,b-.05,'WORKING','IN THE SUN',None,GOLD);LB(v,t,b,c['nothing']-.05,'HEAT COMES IN','FASTER THAN OUT')
    elif t<c['wait']:                    # tablet pushes, nothing moves
        a=c['nothing'];im=headscene(t,1.,True);wire(im,t);T0=[a+.35+.52*i for i in range(4)];h=min([t-x for x in T0 if t>=x] or [9]);dial(im,DX,DY,NRM+(7*math.exp(-h*8)*math.sin(h*60) if h<1 else 0)+math.sin(t*7),.80);x=DX-64-34*min(1,h/.26)*(1-ss(h,.34,.52)) if h<.52 else DX-98;x=lp(-60,x,ss(t,a,a+.3));tablet(im,x,DY+2,30,.86,-.4+.5*math.exp(-h*7));dx,dy=shake(h,3)
        for x0 in T0:
            q=t-x0
            if 0<=q<.2:
                for j in range(6):g=j*1.05+.4;r=10+70*q;cv2.line(im,(int(DX-62+math.cos(g)*r),int(DY+math.sin(g)*r)),(int(DX-62+math.cos(g)*(r+7)),int(DY+math.sin(g)*(r+7))),(255,250,220),2)
        v,p=view(im,140+dx,292+dy,1.28);LB(v,t,a+.1,c['wait']-.05,'NOTHING','TO TURN DOWN')
    elif t<c['brain']:                   # the tempting answer
        a=c['wait'];im=haze(SITE,t);flare(im,t,226,86);shadow(im,160,440,90,9);full(im,cyc(KNEEL,t,5),150,240,tint=((255,84,30),.16+.05*math.sin(t*7)));v,p=view(im,*keys(t,[(a,(160,262,1.20)),(c['brain'],(164,262,1.34))]));v=(v*.55).astype(np.uint8);x=card2(v,t-a-.02,'GIVE PARACETAMOL','AND WAIT',96);cross(v,t-c['forit']-.05,*x)
    elif t<c['cool']:                    # organs go dark
        ts=[c['brain'],c['musc'],c['liver'],c['kid']];i=sum(t>=x for x in ts)-1;a=ts[i];e=(ts+[c['cool']])[i+1];k=cl((t-a-.12)/max(.5,min(1.1,e-a-.25)))
        if i==0:im=headscene(t,1.,True,k);embers(im,t);v,p=view(im,*keys(t,[(a,(128,190,1.35)),(e,(124,178,1.62))]))
        elif i==1:im=musclescene(t,k);embers(im,t,14);v,p=view(im,*keys(t,[(a,(150,262,1.15)),(e,(140,250,1.5))]))
        elif i==2:im=liverscene(t,k);embers(im,t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(e,(146,256,1.28))]))
        else:im=kidneyscene(t,k);embers(im,t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(e,(150,250,1.25))]))
        status(v,t,ts);s=[('HIS BRAIN','IS FAILING'),('HIS MUSCLES','BREAK DOWN'),('THEN','HIS LIVER'),('THEN','HIS KIDNEYS')][i];LB(v,t,a+.02,e-.05,*s);edge(v,(224,30,50)) if int(t*5)%2==0 else 0
    elif t<c['cold']:                    # cool here, clothes off
        a=c['cool'];r=c['right'];o=c['clothes'];im=SHADE.copy();am,mm=AMB;x=int(lp(330,206,ss(t,a-.1,a+.5)))+(int(round(math.sin(t*30)*.6)));put(im,am,mm,x,286)
        fl=int(t*8)%2;cv2.circle(im,(x-6+(14 if fl else -10),232),6,(90,150,255) if fl else (255,90,90),-1);cv2.circle(im,(x-6+(14 if fl else -10),232),2,(255,255,255),-1)
        u=t-o-.12;shadow(im,140,440,82,9);full(im,cyc(KNEEL if u<0 else KNEELB,t,5),128,240,tint=((255,84,30),.08+.04*math.sin(t*6)))
        # bucket of ice in the foreground
        for i,(xx,yy,s_) in enumerate(((236,430,17),(262,438,20),(214,446,13),(246,410,14))):ice(im,xx,yy,s_,.3*i-.3,i)
        if u>=0:put(im,HELM[0]['im'],HELM[0]['m'],150+210*u,130-330*u+520*u*u,1.*1.0,-260*u);put(im,VEST[0]['im'],VEST[0]['m'],136-190*u,206-300*u+480*u*u,1.,300*u)
        v,p=view(im,*keys(t,[(a,(170,262,1.10)),(r+.1,(170,262,1.12)),(o-.25,(196,270,1.36)),(o+.12,(134,232,1.36)),(c['cold'],(136,232,1.50))]));LB(v,t,a+.05,r-.05,'COOL HIM','FIRST',None,CY);LB(v,t,r,o-.05,'RIGHT HERE','THEN AMBULANCE',None,CY);LB(v,t,o,c['cold']-.05,'CLOTHES OFF','',None,CY)
    elif t<c['notub']:
        a=c['cold'];im=tubscene(t,a+.12);h=t-a-.42;dx,dy=shake(h,6);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,250,1.10)),(a+.6,(150,250,1.10)),(c['notub'],(150,232,1.42))]),(dx,dy,0))]);LB(v,t,a+.10,c['notub']-.05,'COLD WATER','UP TO THE NECK',None,CY)
    elif t<c['stop']:                    # spray and fan
        a=c['notub'];f=c['fan'];s_=c['spray'];im=SHADE.copy();shadow(im,120,424,96,10)
        k=(X_>18)&(X_<116)&(Y_>338)&(Y_<424);im[k]=ramp(np.clip(.60+.06*noise_c(3)-.16*(X_>96)+.16*(Y_<345)-.0016*(Y_-338),0,.99),CONC,.8)[k];cv2.rectangle(im,(18,338),(116,424),(40,34,40),1)
        full(im,cyc(SIT,t,4),130,218,sc=1.,tint=((255,56,16),.14*(1-ss(t,f,c['stop'])))) if False else put(im,cyc(SIT,t,4)['im'],cyc(SIT,t,4)['m'],140,272,1.12,tint=((255,84,30),.10*(1-ss(t,f,c['stop']))))
        fx=int(lp(120,0,ss(t,f-.15,f+.15)));J=im.copy() if fx else im
        if t>f-.15:
            q=im.copy();fan(q,t,ss(t,f,f+.5)+.2);m=(q!=im).any(-1);m2=np.roll(m,fx,1);m2[:,:fx]=False;im[m2]=np.roll(q,fx,1)[m2]
            for i in range(18):             # wind
                w=(t*1.9+i*.137)%1;x=int(lp(214,-30,w));y=150+(i*53)%220+int(5*math.sin(x/16+i));L=16+i%4*7
                if ss(t,f+.1,f+.5)>.5:cv2.line(im,(x,y),(x+L,y-1),(214,242,252),1);cv2.line(im,(x+4,y+1),(x+L-3,y),(120,186,214),1)
        if t>s_-.1:
            I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(20,24,38);d.line([(-10,90),(24,92),(56,106)],fill=ol,width=11);d.line([(-10,89),(24,91),(56,105)],fill=(40,150,90),width=7);d.line([(-10,87),(24,89),(55,103)],fill=(140,230,160));d.polygon([(52,96),(70,104),(62,120),(46,110)],fill=(230,170,40),outline=ol);im[:]=np.array(I);r=np.random.default_rng(4)
            for i in range(110):
                w=(t*r.uniform(1.3,2.1)+r.uniform())%1;an=r.uniform(.12,1.25);sp=r.uniform(120,250);x=66+math.cos(an)*sp*w;y=112+math.sin(an)*sp*w+60*w*w
                if i%3==0:drop(im,x,y,1+i%2)
                elif x>1 and y>1:im[int(y):int(y)+2,int(x):int(x)+2]=(200,238,252) if i%2 else (130,204,236)
            sweat(im,t*1.6,[(100,190),(120,210),(92,226),(134,186),(150,300),(112,166),(180,300),(118,250),(88,254)],7,46)
        v,p=view(im,*keys(t,[(a,(130,250,1.45)),(s_,(130,240,1.22)),(f,(150,262,1.10)),(c['stop'],(150,262,1.16))]));LB(v,t,a,s_-.05,'NO TUB?','',None,CY);LB(v,t,s_,c['stop']-.05,'SPRAY HIM','ADD A FAN',None,CY)
    elif t<c['dry']:                     # stop at 39
        a=c['stop'];im=tubscene(t,0,False);v,p=view(im,*keys(t,[(a,(196,232,1.30)),(c['dry'],(200,226,1.42))]));v=(v*.62).astype(np.uint8);s=a+.85;h=t-s;dx=int(shake(h,5)[0]);T=temp(t);_,_,YQ=thermo(v,t,T,150+dx,-58,True,big=2)
        if t>=s-.02:
            y=YQ(39);w=int(130*ss(t,s-.02,s+.08));x9=164+int(100*ss(t,s-.02,s+.08));v[y-2:y+5,164:x9]=(60,6,16);v[y-1:y+3,164:x9]=(226,34,52);v[y-1,164:x9]=(255,150,150)
            if w>120:v[y-36:y-6,202:264]=(16,16,26);v[y-34:y-8,204:262]=(226,34,52);txt(v,(234,y-20),'STOP',VT(32),(255,250,240),'mm')
        LB(v,t,a+.05,c['dry']-.05,'STOP AT 39°C','DON\'T OVERSHOOT',None,CY)
    elif t<c['forty']:                   # sweat does not rule it out
        a=c['dry'];s=c['still'];im=facescene(t);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(s-.1,(150,240,1.2)),(s+.4,(156,214,1.75)),(c['forty'],(156,220,1.85))]))
        if t<s-.03:w=(v*.6).astype(np.uint8);v[:]=w;x=card2(v,t-a-.02,'WAIT FOR','DRY SKIN',340);cross(v,t-a-.80,*x)
        LB(v,t,s,c['forty']-.05,'STILL SWEATING?','STILL COUNTS')
    elif t<c['last']:                    # rule
        a,b,e=c['forty'],c['conf2'],c['thats'];im=facescene(t);v,p=view(im,150,240,1.2);v=(v*.34).astype(np.uint8)
        for y0,t0,n in((34,a,0),(150,b,1)):
            if t<t0:continue
            u=ss(t,t0,t0+.14);hh=max(2,int(100*u));y=y0+(100-hh)//2;v[y-2:y+hh+2,14:210]=(150,164,172);v[y:y+hh,16:208]=(8,20,28)
            if u<.95:continue
            v[y0:y0+100:10,16:208]=(12,34,42);v[y0:y0+100,16:208:10]=(12,34,42)
            if n==0:txt(v,(26,y0+3),'OVER',VT(32),(200,214,220));txt(v,(26,y0+27),'40°C',VT(48),(255,96,90))
            else:txt(v,(26,y0+3),'AND',VT(32),(200,214,220));txt(v,(26,y0+27),'CONFUSED',VT(48),(255,196,80))
            if n==0:
                z=cl((t-t0-.1)/.5);v[y0+80:y0+92,28:196]=(30,46,54);w=int(168*min(1,.72+.28*z)*z) ;v[y0+80:y0+92,28:28+w]=(255,150,50);v[y0+80:y0+92,28+128:max(28+128,28+w)]=(255,60,60);v[y0+76:y0+96,28+127:28+129]=(255,250,240)
            else:
                z=np.array([(28+i,y0+86+int(4*math.sin(i*.12+t*8)+4*math.sin(i*.31-t*11))) for i in range(168)],np.int32);cv2.polylines(v,[z],False,(120,80,20),3);cv2.polylines(v,[z],False,(255,196,80),1)
        if t>e:
            k=ss(t,e,e+.12);hh=max(3,int(76*k));y=276+(76-hh)//2;v[y+4:y+hh+4,18:214]=(10,8,14);v[y-3:y+hh+3,11:213]=(60,6,16);v[y:y+hh,14:210]=(214,34,50);v[y:y+2,14:210]=(255,140,140)
            if k>.95:
                txt(v,(112,276+22),"THAT'S",VT(32),(255,220,214),'mm');n=int((t-e)*30);txt(v,(112,276+52),'HEAT STROKE'[:n],VT(32) if False else VT(32),(255,255,250),'mm',(90,6,18))
    elif t<c['forget']:
        a=c['last'];im=haze(SITE,t);flare(im,t,226,86);shadow(im,160,440,90,9);full(im,cyc(KNEEL,t,5),150,240,tint=((255,84,30),.14+.06*math.sin(t*7)));v,p=view(im,*keys(t,[(a,(168,214,1.75)),(c['forget'],(166,232,1.5))]));LB(v,t,a+.04,c['forget']-.05,'41°C','')
        if int(t*6)%2==0:edge(v,(224,30,50))
    else:                                # ice beats tablet, then loop
        a=c['forget'];i=c['ice']+.30;im=SHADE.copy();im=np.roll(im,-40,0);im[-40:]=SHADE[-40:][::-1];h=t-i;dx,dy=shake(h,10);k=(Y_>330);im[k]=ramp(np.clip(.62+.06*noise_c(4)-.0016*(Y_-330)+.2*(Y_<338),0,.99),CONC,.8)[k];im[(Y_>=328)&(Y_<330)]=(40,34,40)
        shadow(im,152,352,80,16)
        if h<0:tablet(im,150,316+2*math.sin(t*5),58,.62,.10*math.sin(t*4))
        if t>i-.24:
            y=lp(-120,280,min(1,(t-i+.24)/.24)**2) if h<0 else 280-26*abs(math.sin(min(h,.36)/.36*math.pi))*math.exp(-3*h);ice(im,154,y,74,.06*math.exp(-3*max(0,h))*math.sin(h*20),1)
        if 0<=h<1.2:tablet(im,120-210*h,300-560*h+620*h*h,56,.3+.55*abs(math.cos(h*9)),-6*h)
        if 0<=h<.8:
            r=np.random.default_rng(9)
            for j in range(34):g=r.uniform(-3.1,-.05);s=r.uniform(120,380);x=150+math.cos(g)*s*h;y=340+math.sin(g)*s*h+560*h*h;ice(im,x,y,r.uniform(3,9),h*9+j,j%5)
        if h>.1:
            for j,(x,y,s) in enumerate(((58,384,20),(238,392,22),(96,412,14),(206,420,15))):
                q=h-.1-.05*j
                if q>0:ice(im,x,lp(-60,y,min(1,q/.2)**2),s,.3*j,j)
        v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,270,1.12)),(i,(150,278,1.22)),(DUR,(150,268,1.12))]),(dx,dy,0))]);LB(v,t,a+.02,c['ice']-.05,'FORGET','THE TABLET');LB(v,t,c['ice'],DUR-.30,'GET THE ICE','',None,CY)
        if t>DUR-.26:
            w=(t-DUR+.26)/.26;v2,_=hookframe(0.);v=mosaic(v if w<.4 else v2,1-abs(2*w-1))
    if not(c['stop']<=t<c['dry']):thermo(v,t,temp(t) if t<DUR-.15 else 38.4,num=not(c['fever']<=t<c['fine']))
    return cuts(v,t,C,['why','fever','fine','been','nothing','wait','brain','musc','liver','kid','cool','cold','notub','stop','dry','forty','last','forget'])
if __name__=='__main__':main('heatstroke',frame,DUR,sys.argv)
