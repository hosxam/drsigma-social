"""First he gave up steak. Then bread. Now it's only soup: food sticking in order = the food pipe is closing."""
import sys;sys.path[:0]=['/home/claude/px/vid/steaksoup','/home/claude/px']
from scen import *
from oldman import Man
import kit
C,DUR=cues('steaksoup',dict(summer=('by summer',0,0),bread=('bread',0,0),now=('now its',0,-.10),soup=('soup',0,0),nobody=('and nobody',0,-.08),thinks=('he thinks',0,-.10),chews=('so he',0,-.05),come=('come down',0,-.10),soft=('its a',0,-.12),stretch=('and it',0,-.04),piece=('a piece',0,-.06),arr=('arrives',0,0),walls=('the walls',0,-.05),slides=('and it',1,0),here=('but here',0,-.10),grow=('something is',0,-.06),part=('and this',0,-.05),stop=('stopped',0,0),big=('the biggest',0,-.10),stick=('stick first',0,0),small=('then the',0,-.06),bst=('and bread',0,-.04),liq=('then only',0,-.10),order=('that order',0,-.10),sol=('solids first',0,-.06),late=('liquids later',0,-.05),means=('means the',0,0),both=('both were',0,-.12),muscle=('think of',0,-.05),belt=('look at',0,-.14),two=('two new',0,-.06),isnt=('he isnt',0,-.10),tab=('dont try',0,-.06),think=('think cancer',0,-.10),until=('until a',0,-.03),cam=('camera',0,0),book=('and book',0,-.08),sees=('the camera',0,-.10),takes=('and takes',0,-.05),piece2=('tiny piece',0,0),bar=('a barium',0,-.10),cant=('cant do',0,-.05),ask=('so ask',0,-.10),ans=('the answer',0,-.10),l1=('steak',2,-.03),l2=('bread',2,-.03),l3=('soup',1,-.08)),tail=1.05)
c=C;END=c['l3']+.62
SIDE=pk('side');TUN=pk('tun');SEC=pk('sec');BUST=Man('bust');HEAD=Man('head');J=json.load(open('/home/claude/px/vid/steaksoup/J.json'));TT0=J['t0']
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def arrow(v,x,y,dx,dy,k=1.,col=(255,226,110)):
    """small chunky arrow with its tip at x,y"""
    L=math.hypot(dx,dy);ux,uy=dx/L,dy/L;b=(x-dx*k,y-dy*k);p=[(x,y),(x-ux*9-uy*7,y-uy*9+ux*7),(x-ux*9+uy*7,y-uy*9-ux*7)]
    for th,g,cc in((7,3,(20,10,16)),(3,0,col)):
        cv2.line(v,(int(b[0]),int(b[1])),(int(x-ux*8),int(y-uy*8)),cc,th);q=np.round(p).astype(np.int32);cv2.fillPoly(v,[q],cc)
        if g:cv2.polylines(v,[q],True,cc,g)
# ------------------------------------------------ side glass
def _glass():
    sk=SIDE['skin'];m=sk['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];bg=ramp(np.clip(.28+.08*noise(h,w,26,4)+.32*np.exp(-(((xx-200)/150.)**2+((yy-330)/260.)**2)),0,.99),hx('08070f 100d1e 1a1630 262044 342c5a'),.9).astype(np.uint8)
    l=cv2.GaussianBlur(((sk['im']@np.array([.3,.59,.11]))/255).astype(np.float32),(0,0),2.);d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);rim=np.clip(1-d/13,0,1);v=.05+.36*l+.42*rim**1.5+.025*noise(h,w,3,3);im=bg.copy();g=ramp(np.clip(v,0,.99),hx('0c1230 141e48 1e3064 2c4a84 4070a8 64a0c8 a0dcec'),.85);im[m]=g[m];im[m&(d<1.6)]=(150,226,240)
    for k,a,t in(('lung',.40,(40,30,80)),('heart',.42,(40,20,60))):
        q=SIDE[k]['m'];im[q]=np.clip(im[q]*.42+SIDE[k]['im'][q]*np.array([.9,.75,.95])*a,0,255).astype(np.uint8);e=q&~er(q);im[e]=np.clip(im[e]*.6+np.array([110,90,150])*.4,0,255).astype(np.uint8)
    return im
GL0=_glass()
def _organs():
    im=GL0.copy();q=SIDE['eso']['m'];s=np.roll(np.roll(q,5,0),4,1)&~q;im[s]=(im[s]*.5).astype(np.uint8);im[q]=np.clip(SIDE['eso']['im'][q]*np.array([1.,.86,.84]),0,255).astype(np.uint8);q=SIDE['air']['m'];im[q]=np.clip(SIDE['air']['im'][q]*np.array([.62,.80,.90]),0,255).astype(np.uint8);return im
GL1=_organs();RDP=SIDE['road'];RLL=np.r_[0,np.cumsum(np.hypot(*np.diff(RDP,axis=0).T))]
def road(u):d=cl(u)*RLL[-1];return np.interp(d,RLL,RDP[:,0]),np.interp(d,RLL,RDP[:,1])
def sidev(t,u,s=26):
    im=GL1.copy();x,y=road(u);em=SIDE['eso']['m'];yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]]
    d=np.hypot((xx-x)/1.,(yy-y)/1.35);k=(d<s*.86)
    if y>255:
        k2=(np.hypot(xx-x,(yy-y)/1.5)<s*.62);im[dil(k2)]=(30,6,14);im[k2]=ramp(np.clip(.66-.02*(xx-x)-.008*(yy-y),0,.99),hx('5c1a30 8c3044 b84e5c d87678 ee9f98 fac8b8'),.8)[k2]
    b=np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];g=(d<s*1.7)&(b<.5*(1-d/(s*1.7)))&~em;im[g]=np.clip(im[g]*.5+np.array([255,200,130])*.5,0,255).astype(np.uint8);chunk(im,'steak',int(t*7),x,y,s);return im,(x,y)
MINI=cv2.resize(GL1[20:720,10:410],(52,91),interpolation=cv2.INTER_AREA)
def mini(v,t,t0,u):
    x0,y0=206,int(lp(-110,26,ss(t,t0,t0+.2)))
    if y0<0:return
    v[y0+3:y0+97,x0+3:x0+61]=(6,6,10);v[y0-3:y0+94,x0-3:x0+55]=(120,190,210);v[y0-2:y0+93,x0-2:x0+54]=(10,10,20);v[y0:y0+91,x0:x0+52]=MINI;x,y=road(u);x=int(x0+(x-10)*.13);y=int(y0+(y-20)*.13);r=5+int(1.6*math.sin(t*8));cv2.circle(v,(x,y),r,(255,230,130),1);cv2.circle(v,(x,y),2,(255,250,220),-1)
# ------------------------------------------------ the ride
def pcx(z):return .16*math.sin(.55*z),.12*math.sin(.47*z+.8)
def proj(z,cz):
    ox,oy=pcx(cz);a,b=pcx(z+cz);tx,ty=pcx(cz+2.2);return 150+215*((a-ox)/z-(tx-ox)/2.2),245+215*((b-oy)/z-(ty-oy)/2.2),215/z
def ride(t):
    q=(t-TT0)*12;i=int(cl(q,0,len(TUN['ride'])-1));im=TUN['ride'][i].copy();s=t-TT0
    r=np.random.default_rng(4)                       # wet glints and spit running along the wall
    for j in range(22):
        z=(r.uniform()+(-s*r.uniform(.25,.4)))%1;z=.6+z*4;a=r.uniform(0,6.28);x,y,sc=proj(z,TUN['adv'][i]);R=.80-.12*z;px,py=int(x+R*sc*math.cos(a)),int(y+R*sc*math.sin(a))
        if 0<=px<W-3 and 0<=py<H-3:n=2 if z<2 else 1;im[py:py+n,px:px+n+1]=(255,240,232)
    if s>J['arr']-.02:
        zl=np.interp(q,range(len(TUN['zl'])),TUN['zl']);x,y,sc=proj(max(.3,zl),TUN['adv'][i])
        big=lp(.86,.60,ss(s,J['arr'],J['arr']+.6));wob=(math.sin(t*9)*3,math.cos(t*7)*2);D=sc*2*big*1.12
        e=((X_-x-4)/(D*.60))**2+((Y_-y-D*.14)/(D*.56))**2;k=BM<(1.25-e)*1.5;im[k]=(im[k]*.55).astype(np.uint8);chunk(im,'steak',int(t*3.2 if s<J['slide'] else t*7),x+wob[0],y+wob[1],min(420,D),cl(1.25-.13*zl,.35,1.))
        if J['slide']<s:         # juice drops left behind
            for j in range(5):z=zl-.3-.35*j-.1*math.sin(j*3);
    return im
# ------------------------------------------------ the narrow place, seen from above
QS=TUN['qs']
def hole(t,q,items=(),liquid=None,light=1.):
    i=int(np.argmin(np.abs(QS-q)));im,zb=TUN['hole'][i];im=im.copy();HX_,HY_,_=proj(2.75,.6);rp=215*q/2.75
    sh=(np.sin(np.hypot(X_-150,Y_-245)*.11+t*3.2)>.93)&(zb<1.6)&(BM<.5);im[sh]=np.minimum(255,im[sh].astype(int)+26)
    if liquid is not None:                           # soup runs down the lower wall and through the hole
        f=liquid;yb=lp(H+30,HY_,ss(f,0,.35));wt=np.clip((Y_-HY_)/(H-HY_),0,1);ce=HX_+4+(168-HX_)*wt+8*np.sin(Y_*.035-t*5)*wt;hw=rp*.62+62*wt**1.15+1.5*np.sin(Y_*.12-t*11);k=(np.abs(X_-ce)<hw)&(Y_>max(HY_-2,lp(HY_,HY_,1)));k&=(Y_>HY_+(H-HY_)*(1-cl(f/.35)) if False else (Y_<H))&(Y_>lp(H,HY_-2,cl(f/.32)))
        u_=(X_-ce)/np.maximum(hw,1);v=.56+.05*np.sin(30*np.log(.2+wt)-t*16+u_*2)+.10*np.sin(u_*9+1.5*np.sin(6*wt-t*9))+.14*(ce-X_)/np.maximum(hw,1)*.8+.10*np.exp(-((X_-ce+hw*.45)/np.maximum(hw*.10,1))**2)-.18*(1-wt)**2;im[dil(k)]=(92,28,8);a=ramp(np.clip(v,0,.99),hx('7a2806 b04c0c dc7418 f49a30 ffbe58 ffe09a fff4cc'),.8);im[k]=a[k]
        r=np.random.default_rng(6)
        for j in range(9):
            z=(r.uniform()+t*.9)%1;yy=lp(H,HY_+4,z**.6);w_=(yy-HY_)/(H-HY_);xx=HX_+4+(168-HX_)*w_+r.uniform(-.6,.6)*(62*w_**1.15);s=1+int(4*w_)
            if f>.4 and 0<yy<H-6:im[int(yy):int(yy)+s,int(xx):int(xx)+s+2]=((60,132,60),(214,70,30))[j%2]
        for j in range(8):                           # small splash at the rim
            if f<.32:break
            u=(t*2.6+j*.125)%1;a_=j*2.4;x=HX_+math.cos(a_)*rp*(.8+1.3*u);y=HY_+math.sin(a_)*rp*.8-16*u*(1-u)*2;im[int(y):int(y)+2,int(x):int(x)+2]=(255,206,110)
    for kd,x,y,s,rot in items:
        e=((X_-x-2)/(s*.60))**2+((Y_-y-s*.12)/(s*.56))**2;k=BM<(1.2-e)*1.6;im[k]=(im[k]*.5).astype(np.uint8);chunk(im,kd,rot,x,y,s)
    return im,(HX_,HY_,rp)
def fall(t,t0,s1,q,hold=.34):
    """bite drops from the camera to the narrow place and jams with a jolt"""
    u=cl((t-t0)/hold);u=u**1.4;z=lp(.55,2.2,u);x,y,sc=proj(z,.6);s=lp(330,s1,(1-(.55/z))/(1-.25));w=max(0,t-t0-hold);j=math.exp(-w*5)*math.sin(w*42)*5 if w>0 else 0;return x+3+j*.6+1.2*math.sin(t*6),y+lp(-10,4,u)+j+1.0*math.cos(t*5),s
# ------------------------------------------------ lengthwise cut
SW=470;RCB=RB[0]
rg=np.random.default_rng(4);CE=[(rg.uniform(382,466),rg.uniform(0,560),int(rg.integers(8)),rg.uniform(.8,1.25)) for _ in range(40)]
def seca(fr,t):
    im=fr[0].copy()
    for x,y,k,sp in CE:M.spr(im,RCB[int(k+t*2)%8],x+1.5*math.sin(t*2+y),(y+t*150*sp+12*math.sin(t*12))%560-20)
    br=math.sin(t*2.2)
    for i in range(24):
        y=int((i*41+t*70*(1 if br>0 else -1)+i*i*7)%540-10);x=4+(i*37)%74;L=5+(i%4)*3
        if 0<y<H-L:im[y:y+L,x]=(150,206,226)
    return im
SX=232;GY=292
def drops(im,t,fr,y0=None,y1=520,n=14,sp=150,col=((180,86,16),(255,196,92))):
    G=fr[1]
    for i in range(n):
        y=(i*37.7+t*sp*(1+.2*(i%3)))%520
        if y0 is not None and not(y0<y<y1):continue
        yi=int(cl(y,0,519));x=SX+((G[1][yi]-G[0][yi])/2)+math.sin(i*2.1)*max(0,min(G[0][yi],G[1][yi])-4);cv2.ellipse(im,(int(x),int(y)),(3,5),0,0,360,(120,44,10),-1);cv2.ellipse(im,(int(x),int(y)),(2,4),0,0,360,(244,150,40),-1);im[max(0,int(y)-2):int(y)+1,max(0,int(x)-1)]=(255,226,150)
def soupcol(im,t,fr,y0,y1,wv=2.):
    """soup standing in the tunnel between y0 and y1"""
    G=fr[1];yy,xx=np.mgrid[0:H,0:SW].astype(np.float32);k=(xx>SX-G[0][:,None]+1)&(xx<SX+G[1][:,None]-1)&(yy>y0+wv*np.sin(xx*.16+t*4))&(yy<y1);v=.52+.12*np.sin(yy*.05+xx*.07-t*1.6)+.08*np.sin(xx*.21+t)-.006*(xx-SX);a=ramp(np.clip(v,0,.99),hx('7a2806 b04c0c dc7418 f49a30 ffbe58 ffe09a'),.8);im[k]=a[k];s=k&(yy<y0+wv*np.sin(xx*.16+t*4)+2.5);im[s]=(255,236,176);r=np.random.default_rng(3)
    for j in range(26):
        y=r.uniform(y0+8,min(y1,510));x=SX+r.uniform(-30,30)+2*math.sin(t*2+j)
        if 0<int(y)<H-3 and k[int(y),int(x)]:im[int(y):int(y)+2,int(x):int(x)+3]=((60,132,60),(214,70,30),(255,226,150))[j%3]
def scope(im,y,t,x0=SX):
    yy,xx=np.mgrid[0:H,0:SW].astype(np.float32);b=np.tile(B8+.5,(66,60))[:H,:SW];k=(yy>y+4)&(np.abs(xx-x0)<6+(yy-y)*.36)&(yy<y+150)&(b<.60*np.clip(1-(yy-y)/150,0,1));im[k]=np.clip(im[k]*.72+np.array([255,250,214])*.44,0,255).astype(np.uint8);cx=x0+1.5*np.sin(yy*.02+t);u=(xx-cx)/12;k=(np.abs(u)<1)&(yy<y);v=.42-.30*u+.35*np.exp(-((u+.45)/.16)**2)-.12*(np.abs(((yy-y)%13)-6)<1);a=ramp(np.clip(v,0,.99),hx('08080e 14141e 22222e 343444 505064 7c7c92 b4b4c8'),.7);im[dil(k)&(yy<y)]=(6,6,10);im[k]=a[k];k=(np.abs(u)<1.1)&(yy>=y-9)&(yy<y+3);a=ramp(np.clip(.62-.3*u,0,.99),hx('20222c 4a5060 7c8698 b0bcca e6eef6'),.7);im[k]=a[k]
    for o in(-7,0,7):cv2.circle(im,(int(x0+o),int(y+2)),2,(255,255,230) if o else (40,60,110),-1)
# ------------------------------------------------ what the camera sees
def camview(t):
    q=t-c['sees'];dv=ss(q,0,1.1);im,(hx_,hy_,rp)=hole(t,.24);z=lp(1.0,1.42,dv);A=cv2.getRotationMatrix2D((hx_,hy_),3*math.sin(t*1.3),z);A[0,2]+=150-hx_+3*math.sin(t*2.1);A[1,2]+=232-hy_+3*math.cos(t*1.7);im=cv2.warpAffine(im,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);im=np.clip(im*np.array([1.12,1.08,1.05])+6,0,255).astype(np.uint8)
    tk=c['takes'];g=ss(t,tk-.35,tk+.18);bite=tk+.30;cl_=ss(t,bite-.12,bite);pull=ss(t,bite+.12,bite+.75);tx,ty=lp(lp(300,176,g),262,pull),lp(lp(470,276,g),410,pull);gx,gy=176,276
    if t>bite:                                       # a clean little nick
        k=((X_-gx+2)/7.)**2+((Y_-gy+4)/5.)**2+.12*np.sin(X_*1.3+Y_)<1;im[k]=(206,120,116);k=((X_-gx+3)/5.)**2+((Y_-gy+5)/3.)**2<1;im[k]=(168,72,78)
    J_=Image.fromarray(im);d=ImageDraw.Draw(J_);x0,y0=tx+110,ty+190
    if g>0:
        for w,cc in((17,(10,12,18)),(13,(70,86,110)),(9,(110,150,190)),(3,(214,234,248))):d.line((x0,y0,tx+14,ty+24),fill=cc,width=w)
        op=lp(15,4,cl_)
        for s in(-1,1):
            p=[(tx+13,ty+22),(tx+s*op*.86+4,ty+6),(tx+s*op*.6-2,ty-8)]
            for w,cc in((11,(10,12,18)),(8,(150,162,178)),(3,(244,250,255))):d.line(p,fill=cc,width=w,joint='curve')
            for j in range(3):a=(j+1)/4;xx,yy=lp(p[1][0],p[2][0],a)-s*3,lp(p[1][1],p[2][1],a);d.rectangle((xx-1,yy-1,xx+1,yy+1),fill=(236,242,248))
    im=np.array(J_)
    if t>bite:M.blob(im,tx-1,ty-5,6.5,5.5,hx('7a4450 a86e70 cc9890 e4bcaa f2d8c4 fcf0e0'),(60,20,34),3)
    R=np.hypot(X_-150,Y_-232);k=R>119;im[k]=(5,6,10);k=(R>116)&(R<=119);im[k]=(72,84,104);k=(R<=116)&(R>86)&(BM<(R-86)/38);im[k]=(im[k]*.5).astype(np.uint8);k=(np.hypot((X_-104)/1.4,(Y_-160))<7)&(BM<.6);im[k]=(255,246,232)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1'
    if int(t*2)%2:d.ellipse((36,94,44,102),fill=(232,40,50))
    d.text((50,98),'CAMERA',font=VT(32),fill=(190,214,220),anchor='lm');return np.array(I)
# ------------------------------------------------ people
def person(M_,bg,y0,t,dx=0,**k):
    a=M_.draw(**k);m=M_.m;h,w=m.shape;br=int(round(1.4*math.sin(t*2.1)));im=bg.copy();x0=(w-W)//2-int(dx);q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);sy=max(0,-(y0+br));dy=max(0,y0+br);n=min(h-sy,H-dy);q[dy:dy+n]=m[sy:sy+n,x0:x0+W];p[dy:dy+n]=a[sy:sy+n,x0:x0+W]
    if y0+h<H:q[dy+n:]=q[dy+n-1];p[dy+n:]=p[dy+n-1]
    s=np.roll(np.roll(q,9,1),7,0)&~q;im[s]=(im[s]*.55).astype(np.uint8);im[dil(q)]=(22,8,14);im[q]=p[q];return im
def blink(t):return 0. if (t*.37+.31)%1>.96 else 1.
def chew(t):p=t*1.55;return max(0,math.sin(2*math.pi*p))**.8,math.sin(math.pi*p)*.9
def frontbowl(im,t,y=430):
    d=FD['soup'];a=cv2.resize(d['im'],None,fx=1.0,fy=1.0);k=Y_>y-6;v=.70+.03*noise(H,W,2,3)-.18*((np.abs((X_%30)-15)<2)|(np.abs(((Y_-y)%26)-13)<2));z=ramp(np.clip(v,0,.99),hx('5a3420 966038 c89c64 e6c694 f6e4c0 fff8e4'),.8);im[k]=z[k];im[np.abs(Y_-y+6)<1]=(40,18,20);q=((X_-156)/104)**2+((Y_-y-30)/52)**2<1;q&=Y_>y;im[q]=(im[q]*.6).astype(np.uint8);paste(im,d['im'],d['m'],150,y);steam(im,t,150,y-40,.55,90)
def frame(t):
    if t<c['nobody']:                                # ---------------- his table through the year
        tb,ts=c['summer']+.02,c['now']+.05;k=0 if t<tb+.12 else 1 if t<ts+.12 else 2
        q=t-.40;jy=-9*math.exp(-q*9)*abs(math.sin(q*26)) if q>0 else 0;L=[]
        o1=ss(t,tb,tb+.20);o2=ss(t,ts,ts+.20)
        if o1<1:L.append(('steak',PX-330*o1,PY+jy))
        if 0<o1 and o2<1:L.append(('bread',PX+330*(1-o1)-330*o2,PY))
        if o2>0:L.append(('soup',PX+330*(1-o2),PY))
        im=table(t,k,L)
        if t<tb+.1:                                  # the fork stops, the bite drops back
            up=ss(t,-.10,.20);sh=1.6*math.sin(t*55)*(.20<t<.55);w=ss(t,.80,1.55);tx,ty=lp(124,112,up)+sh+w*250,lp(268,148,up)+sh+w*230+4*ss(t,.3,.6)
            if t<.24:chunk(im,'steak',0,tx-3,ty+3,56);hand(im,'fork',tx+8,ty);
            else:
                hand(im,'fork',tx+8,ty);f=cl((t-.24)/.16);b=t-.40;cy=lp(151,262,f*f) if b<0 else 262-13*math.exp(-b*8)*abs(math.sin(b*20));cx=109+(8*(1-math.exp(-b*6)) if b>0 else 0);chunk(im,'steak',0 if b<0 else min(2,int(b*14)) if b<.3 else 2,cx-330*o1,cy+(jy if b>0 else 0),56)
                if 0<b<.28:
                    for i in range(12):a=-math.pi*(i+.5)/12;r=70*b/.28;x,y=cx+math.cos(a)*r*1.2,264+math.sin(a)*r*.7+90*b*b*4;im[int(y):int(y)+3,int(x):int(x)+3]=(110,48,20) if i%2 else (250,220,170)
        if t>c['soup']-.05:                          # the spoon goes in
            u=ss(t,c['soup']-.05,c['soup']+.30);hand(im,'spoon',lp(330,150,u),lp(420,258,u)+3*math.sin(t*6))
        dx,dy=shake(t-.40,5);v,p=view(im,*keys(t,[(0,(150+dx,226+dy,1.22)),(.4,(148+dx,232+dy,1.26)),(tb,(150+dx,240+dy,1.13)),(ts,(150,238,1.18)),(c['nobody'],(150,246,1.30))]))
        LB(v,t,.06,tb-.02,'HE GAVE UP','STEAK');LB(v,t,tb+.06,ts-.02,'THEN BREAD','',None,GOLD);LB(v,t,ts+.06,c['nobody']-.03,'NOW IT\'S','ONLY SOUP')
    elif t<c['thinks']:                              # ---------------- him
        a=c['nobody'];im=WALL.copy();clock(im,52,96,34,4.1);look=ss(t,a+.45,a+.7);im=person(BUST,im,6,t,0,gaze=(0,lp(-3.2,0,look)),open=(lp(.55,1,look)*blink(t),)*2,worry=.5*look,brow=(.15*look,.15*look));frontbowl(im,t,462)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['thinks'],(150,214,1.42))]));LB(v,t,a+.05,c['thinks']-.03,'NOBODY ASKED','HIM WHY',None,RED,376)
    elif t<c['come']:                                # ---------------- chews longer
        a=c['thinks'];im=WALL.copy();h=3+(t-a)*lp(.5,3.6,ss(t,c['chews']-.1,c['chews']+.5));clock(im,38,62,30,h);ch,sd=chew(t)
        im=person(HEAD,im,-84,t,-22,chew=ch,side=sd,gaze=(1.6*math.sin(t*1.1),0),open=(blink(t)*.95,)*2,worry=.3)
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['chews'],(146,230,1.16)),(c['come']-.3,(160,236,1.26)),(c['come'],(170,262,1.9))]));LB(v,t,a+.05,c['chews']-.03,'HE THINKS','IT\'S HIS AGE',None,BLU);LB(v,t,c['chews'],c['come']-.05,'SO HE CHEWS','LONGER',None,GOLD)
    elif t<TT0:                                      # ---------------- down through the glass man
        a=c['come'];u=keys(t,[(a,(.02,)),(a+.35,(.20,)),(TT0,(.62,))])[0];im,(x,y)=sidev(t,u);z=keys(t,[(a,(1.15,)),(a+.5,(1.3,)),(TT0-.25,(1.65,)),(TT0,(3.4,))])[0];v,p=viewL(im,lp(200,x,.75),y+lp(40,0,ss(t,TT0-.3,TT0)),z);LB(v,t,a+.05,TT0-.05,'COME DOWN','HIS FOOD PIPE')
    elif t<c['here']:                                # ---------------- the ride
        im=ride(t);s=t-TT0;v,p=view(im,*keys(t,[(TT0,(150,245,1.12)),(c['stretch'],(150,245,1.16)),(c['piece'],(150,245,1.12)),(c['walls']+.3,(150,247,1.24)),(c['here'],(150,245,1.42))]))
        mini(v,t,TT0+.05,lp(.42,.70,(t-TT0)/(c['here']-TT0)));LB(v,t,TT0+.06,c['stretch']-.03,'IT\'S A SOFT','TUNNEL');LB(v,t,c['stretch'],c['piece']-.02,'IT STRETCHES','',None,GRN);LB(v,t,c['piece'],c['walls']-.03,'A PIECE OF','STEAK ARRIVES',None,GOLD);LB(v,t,c['walls'],c['slides']-.03,'THE WALLS OPEN','',None,GRN);LB(v,t,c['slides'],c['here']-.04,'IT SLIDES','THROUGH',None,GRN)
        tw=c['walls'] if t>c['walls'] else c['stretch']+.10
        if c['walls']<t<c['slides']+.1 or c['stretch']+.1<t<c['piece']-.05:
            k=ss(t,tw,tw+.35)
            for a_ in(0,.5,1,1.5):
                a=a_*math.pi+.78;x,y=p(150,245);R=lp(62,104,k);arrow(v,int(x+R*math.cos(a)),int(y+R*math.sin(a)),24*math.cos(a),24*math.sin(a))
    elif t<c['big']:                                 # ---------------- but here
        a=c['here'];tb=c['part']-.05;te=c['stop']+.05
        if t<tb:g=ss(t,c['grow']-.1,c['part']-.15);fr=SEC['grow'][int(round(g*12))];im=seca(fr,t)
        else:
            u=cl((t-tb)/(te-tb));yb=lp(-50,206,u*u*(3-2*u)*.4+u*.6);i=int(np.argmin(np.abs(SEC['by']-yb)));fr=SEC['bol'][i];im=seca(fr,t);w=t-te;j=5*math.exp(-w*6)*math.sin(w*34) if w>0 else 0;chunk(im,'steak',0,SX+1,yb-2+j,88)
        dx,dy=shake(t-te,5);v,p=viewL(im,*keys(t,[(a,(218+dx,250+dy,1.16)),(c['grow'],(236+dx,280+dy,1.5)),(tb-.1,(240+dx,286+dy,1.62)),(tb+.3,(232+dx,236+dy,1.36)),(c['big'],(234+dx,250+dy,1.5))]))
        if t>c['grow']:LB(v,t,c['grow'],c['part']-.03,'SOMETHING GROWS','IN THE WALL',p(SX+30,GY-4))
        LB(v,t,c['part'],c['big']-.03,'THIS PART WON\'T','STRETCH',p(SX+26,GY-6))
        if t>te:
            k=ss(t,te,te+.2);x,y=p(SX-46,206);arrow(v,x-6-5*math.sin(t*9),y,-20,0,k,(120,240,170));edge(v,(150,24,40)) if int(t*5)%2 else None
    elif t<c['order']:                               # ---------------- the hole, seen from above
        a=c['big'];s2=c['small'];s3=c['liq'];cr=dict(steak=c['stick'],bread=c['bst']+.32)
        q=.62 if t<s2 else lp(.62,.36,ss(t,s2+.05,s2+.75)) if t<s3 else .16;it=[];lq=None
        if t<s2:x,y,s=fall(t,a+.10,130,q);it=[('steak',x,y,s,0 if t>a+.4 else int(t*12))]
        elif t<s3 and t>c['bst']-.02:x,y,s=fall(t,c['bst'],92,q,.30);it=[('bread',x,y,s,0 if t>c['bst']+.3 else int(t*12))]
        elif t>=s3:lq=(t-s3-.12)/.9 if t>s3+.12 else None
        im,(hx_,hy_,rp)=hole(t,q,it,lq);j=[t-a-.44,t-c['bst']-.30];dx,dy=[sum(z) for z in zip(*[shake(z,6) for z in j])]
        v,p=view(im,*keys(t,[(a,(150+dx,246+dy,1.14)),(s2,(150+dx,246+dy,1.30)),(s2+.7,(150+dx,248+dy,1.5)),(s3,(150+dx,248+dy,1.44)),(c['order'],(152,262,1.30))]));dn=dict(soup=s3+.55)
        hud(v,t,a+.05,q/.72,cr,ok=dn);LB(v,t,a+.05,s2-.03,'BIG PIECES','STICK FIRST');LB(v,t,s2,c['bst']-.03,'THE HOLE','GETS SMALLER',p(hx_+rp*.4,hy_+rp*.5));LB(v,t,c['bst'],s3-.03,'NOW BREAD','STICKS',None,GOLD);LB(v,t,s3+.05,c['order']-.03,'ONLY LIQUID','GETS PAST',None,GRN)
        if s2+.1<t<c['bst']:
            for a_ in range(4):aa=a_*math.pi/2+.78;x,y=p(hx_,hy_);R=rp*1.5+12+5*math.sin(t*10);arrow(v,int(x+R*math.cos(aa)),int(y+R*math.sin(aa)),-20*math.cos(aa),-20*math.sin(aa))
    elif t<c['both']:                                # ---------------- the order is the clue
        a=c['order'];g=ss(t,c['sol'],c['means']+.7);fr=SEC['stuck'][int(round(g*12))];im=seca(fr,t);chunk(im,'steak',0,SX+1,204+1.2*math.sin(t*5),88);drops(im,t,fr,238,520,12)
        v,p=viewL(im,*keys(t,[(a,(232,262,1.28)),(c['sol'],(232,262,1.34)),(c['means'],(234,282,1.62)),(c['both'],(234,288,1.9))]));hud(v,t,a-1,lp(.5,.08,g),dict(steak=c['sol']+.05,bread=c['sol']+.32,soup=c['late']+.1));LB(v,t,a+.05,c['sol']-.03,'THAT ORDER','IS THE CLUE',None,GOLD);LB(v,t,c['sol'],c['means']-.03,'SOLIDS FIRST','LIQUIDS LATER');LB(v,t,c['means'],c['both']-.03,'THE TUNNEL','IS CLOSING')
        if t>c['means']:
            for s in(-1,1):x,y=p(SX+s*(10+3*math.sin(t*9)),GY);arrow(v,x+s*8,y,-s*30,0)
            if int(t*5)%2:edge(v,(170,26,44))
    elif t<c['belt']:                                # ---------------- if both, from the first day: the muscle
        a=c['both'];fr=SEC['lazy'][int(t*3)%8];im=seca(fr,t);f=ss(t,a-.1,a+.5);soupcol(im,t,fr,lp(420,214,f),600);chunk(im,'steak',0,SX-10,lp(120,286,f)+3*math.sin(t*2),62);chunk(im,'bread',1,SX+13,lp(60,232,f)+3*math.sin(t*2.4+1),52);chunk(im,'bread',4,SX-14,lp(180,352,f)+2*math.sin(t*1.8+2),50)
        v,p=viewL(im,*keys(t,[(a,(236,250,1.14)),(c['muscle'],(232,262,1.24)),(c['belt'],(262,270,1.62))]));hud(v,t,a-1,None,dict(steak=a+.25,bread=a+.32,soup=a+.39),'DAY 1');LB(v,t,a+.12,c['muscle']-.03,'BOTH HARD FROM','THE FIRST DAY?',None,BLU);LB(v,t,c['muscle'],c['belt']-.03,'THINK OF','THE MUSCLE',p(SX+72,262),BLU)
        if t>c['muscle']:
            mk=(X_[:,:1]*0+1)
    elif t<c['isnt']:                                # ---------------- the belt
        a=c['belt'];h1,h2=c['two']-.02,c['two']+.24;n1=cl((t-h1)/.1);n2=cl((t-h2)/.1);im,f=belt(t,ss(t,h2+.22,h2+.55),n1,n2)
        for j,h in enumerate((h1,h2)):
            q=(t-h+.13)/.38
            if 0<q<1:awl(im,*f(j),q)
        dx,dy=shake(t-h1,5);ex,ey=shake(t-h2,5);v,p=view(im,*keys(t,[(a,(150+dx+ex,250+dy+ey,1.12)),(h1,(190+dx+ex,280+dy+ey,1.5)),(h2+.2,(196+dx+ex,284+dy+ey,1.6)),(c['isnt'],(176,284,1.5))]));LB(v,t,a+.06,h1-.03,'LOOK AT','HIS BELT',None,GOLD);LB(v,t,h1+.02,c['isnt']-.03,'TWO NEW HOLES','')
    elif t<c['think']:                               # ---------------- not that, not that
        a=c['isnt'];b=c['tab'];im=table(t,2,[('soup',PX,PY)]);s=math.sin(t*4.4);hand(im,'spoon',176+10*s,262-26*max(0,math.sin(t*2.2))**2+4*s)
        if t>b+.02:
            f=cl((t-b-.02)/.18);w=t-b-.20;y=lp(-60,378,f*f)-(12*math.exp(-w*9)*abs(math.sin(w*24)) if w>0 else 0);blister(im,84,y,lp(60,-14,f),1.05)
        dx,dy=shake(t-b-.2,4);v,p=view(im,*keys(t,[(a,(150+dx,262+dy,1.12)),(c['think'],(148+dx,288+dy,1.26))]));q=t-a-.05
        B=card(v,q,"HE'S EATING",'TOO FAST',34);cross(v,t-c['isnt']-.42,*B)
        if t>b:B=card(v,t-b,'TRY TABLETS','FIRST',122);cross(v,t-b-.34,*B)
    elif t<c['book']:                                # ---------------- think cancer
        a=c['think'];b=c['until'];fr=SEC['close'][int(round(lp(9,12,ss(t,a,b))))];im=seca(fr,t);pu=.5+.5*math.sin(t*9);yy,xx=np.mgrid[0:H,0:SW];d=np.hypot((xx-SX)/62.,(yy-GY)/78.);bb=np.tile(B8+.5,(66,60))[:H,:SW];k=(d<1.25)&(d>.80)&(bb<.55*pu*(1-ss(t,b,b+.4)));im[k]=np.clip(im[k]*.5+np.array([255,70,60])*.55,0,255).astype(np.uint8)
        if t>b-.1:scope(im,lp(-40,206,ss(t,b-.1,c['cam']+.30)),t)
        v,p=viewL(im,*keys(t,[(a,(234,290,1.85)),(b,(234,284,1.7)),(c['cam']+.2,(234,236,1.36)),(c['book'],(234,250,1.5))]))
        LB(v,t,a+.05,b-.02,'THINK CANCER','',p(SX+24,GY-12));LB(v,t,b,c['book']-.03,'UNTIL A CAMERA','SAYS IT ISN\'T',None,GRN)
        if t<b and int(t*6)%2:edge(v,(190,28,46))
    elif t<c['sees']:                                # ---------------- book it now
        a=c['book'];im=slip(t,t-a);dx,dy=shake(t-a-.36,7);v,p=view(im,*keys(t,[(a,(150+dx,240+dy,1.14)),(c['sees'],(152+dx,238+dy,1.2))]));LB(v,t,a+.16,c['sees']-.02,'BOOK IT NOW','')
    elif t<c['bar']:                                 # ---------------- the camera
        im=camview(t);v,p=view(im,150,240,1.10);LB(v,t,c['sees']+.05,c['takes']-.03,'THE CAMERA','SEES IT',None,GRN);LB(v,t,c['takes'],c['bar']-.03,'AND TAKES','A TINY PIECE',None,GRN)
    elif t<c['ask']:                                 # ---------------- barium
        a=c['bar'];im,(x,y)=barium(t,ss(t,a+.05,a+.62));im=im.copy();yb=int((t*90)%(H+60))-30;k=np.abs(Y_-yb)<12;im[k]=np.clip(im[k].astype(int)+9,0,255).astype(np.uint8);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['cant'],(152,248,1.4)),(c['ask'],(152,250,1.55))]));LB(v,t,a+.05,c['cant']-.02,'A BARIUM X-RAY','',None,BLU);LB(v,t,c['cant'],c['ask']-.03,'CAN\'T TAKE','A PIECE',p(x+4,y))
    elif t<c['ans']:                                 # ---------------- ask him
        a=c['ask'];im=WALL.copy();clock(im,52,96,34,4.4);sp=ss(t,a+.75,a+.95)*max(0,math.sin((t-a)*16))*.42;im=person(BUST,im,6,t,0,gaze=(0,0),open=(blink(t+.6),)*2,brow=(.35*ss(t,a+.2,a+.5),)*2,worry=.35,mouth=sp);frontbowl(im,t,462);v,p=view(im,*keys(t,[(a,(150,214,1.36)),(c['ans'],(150,196,1.62))]));LB(v,t,a+.05,c['ans']-.03,'ASK WHAT HE\'S','STOPPED EATING',None,GRN,376)
    elif t<END:                                      # ---------------- the list
        a=c['ans'];im=notepad(t,(c['l1'],c['l2'],c['l3']),c['l3']+.22,a+.28);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['l1'],(150,234,1.16)),(END,(150,238,1.22))]));LB(v,t,a+.05,c['l1']-.06,'THE ANSWER','IS A LIST',None,GOLD)
    else:                                            # ---------------- back at the first plate
        q=t-END;u=ss(q,.0,DUR-END);im=table(t,0,[('steak',PX,PY)]);tx,ty=lp(200,124,u),lp(330,268,u);chunk(im,'steak',0,121,271,56);hand(im,'fork',tx+8,ty);v,p=view(im,*keys(t,[(END,(150,232,1.12)),(DUR,(150,226,1.22))]))
    return cuts(v,t,C,[c['summer']+.12,c['now']+.15,'nobody','thinks','come','here','big','small','liq','order','both','belt','isnt','think','book','sees','bar','ask','ans',END])
if __name__=='__main__':main('steaksoup',frame,DUR,sys.argv)
