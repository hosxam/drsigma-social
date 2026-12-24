"""beach from above, her face, the skin in section, clean-up versus attack, glass body, tests, match"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sunpieces']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/sunpieces/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
FC,BO,CE,PR,HN=pk('face'),pk('body'),pk('cells'),pk('props'),pk('hand')
X,Y=X_,Y_;u8=lambda a:np.clip(a,0,255).astype(np.uint8);RR=np.random.default_rng(5).random((900,6));GR=(20,150,138);OR=(240,130,30);VI=(130,84,230)
def dz(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
DZ=dz(H,W);DV=dz(VH,VW)
def paste(im,a,m,x,y,al=1.,tint=None):
    """top-left at x,y"""
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(dz(H_,W_)[y0:y1,x0:x1]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def spr(im,s,x,y,al=1.,tint=None):h,w=s.shape[:2];paste(im,s[...,:3],s[...,3]>0,x-w/2,y-h/2,al,tint)
def turn(s,rot,sc=1.):
    h,w=s.shape[:2];n=int(math.hypot(h,w)*sc)+3;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=n/2-w/2;A[1,2]+=n/2-h/2;return cv2.warpAffine(s,A,(n,n),flags=0)
def shadow(im,m,x,y,k=.62,col=(.50,.46,.60)):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]&(dz(H_,W_)[y0:y1,x0:x1]<k);z=im[y0:y1,x0:x1];z[q]=u8(z[q]*np.array(col))
def glow(im,x,y,r,k,col,mx=.6):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=B8[yy%8,xx%8]+.5<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mx)+np.array(col)*mx)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def ring(v,x,y,r,col,w=1):cv2.circle(v,(int(x),int(y)),max(1,int(r)),(20,8,24),w+2);cv2.circle(v,(int(x),int(y)),max(1,int(r)),col,w)
def iris(v,c,r,im2,col=(255,226,150)):
    d=np.hypot(X[:VH,:VW]-c[0],Y[:VH,:VW]-c[1]);v[d<r+4]=(24,10,26);v[d<r+3]=col;k=d<r;v[k]=im2[k]
# ================================================= her face, white tunic with sea stripes, the rash
STR=hx('0a3c48 14606c 268890 46aeb0 7cd0cc b4e8e0 e0f8f2')
def _dress(d,sc=1.):
    im=d['im'].copy();t=d['tun'];g=(im@np.array([.3,.59,.11]))/255.;im[t]=u8(im[t]*.93);y=d['P'][...,1].astype(float)+.004*np.sin(d['P'][...,0]*40);k=t&(((y/.040)%1)<.26);s=ramp(np.clip(g*.86,0,.99),STR,.8);im[k]=s[k];return im
for q_ in FC.values():q_['im']=_dress(q_)
BO['body']['im']=_dress(BO['body'])
for q_ in(*FC.values(),BO['body']):q_['P']=q_['P'].astype(float)
def _seg(x,y,pts,w):
    d=np.full(x.shape,9.)
    for (a,b),(c,e) in zip(pts,pts[1:]):vx,vy=c-a,e-b;q=np.clip(((x-a)*vx+(y-b)*vy)/(vx*vx+vy*vy),0,1);d=np.minimum(d,np.hypot(x-a-vx*q,y-b-vy*q))
    return np.exp(-(d/w)**2)
CXF=-.006;FOLD=lambda s:[(CXF+s*.0165,.7300),(CXF+s*.0225,.7215),(CXF+s*.0290,.7120),(CXF+s*.0335,.7010)]
def rashfield(d):
    """0..1 butterfly: both cheeks joined over the bridge; the nose-to-mouth creases and everything inside them stay clean"""
    P=d['P'];x,y,z=P[...,0]-CXF,P[...,1],P[...,2];ax=np.abs(x);n=noise(*x.shape,5,3)*.10+noise(*x.shape,2,4)*.05
    th=np.radians(14);u=(ax-.0400)*np.cos(th)+(y-.7365)*np.sin(th);v=-(ax-.0400)*np.sin(th)+(y-.7365)*np.cos(th)
    c=np.clip(1.35-np.hypot(u/.0225,v/.0140)*1.0+n,0,1);yc=np.interp(ax,[0,.012,.022,.040],[.7480,.7460,.7405,.7370]);b=np.clip(1.75-np.abs(y-yc)/.0068+n,0,1)*np.clip((.040-ax)/.010,0,1);f=np.maximum(c,b)
    fx=np.interp(y,[.700,.712,.7215,.730,.736],[.0335,.0290,.0225,.0165,.0060]);f=np.where(y<.736,f*np.clip((ax-fx-.0032)/.0035,0,1),f)
    for ex in(-.0365,.0365):f=f*np.clip((np.hypot((x-ex)/.0215,(y-.7655)/.0120)-1)/.18,0,1)
    return np.where(d['face']&(z>-.045),f,0)
for q_ in(*FC.values(),BO['body']):q_['rash']=rashfield(q_)
RP=hx('4a0c18 7c1624 a82632 c83a40 dc5452 e87068 f28e80 f8b0a0')
def her(k,t,eye=1.,worry=.3,gaze=(0,0),smile=0.,rash=0.,crease=0.,blink=True,d=None,lip=1.):
    d=FC[k] if d is None else d
    if blink and (t*.31+.6)%1<.045:eye=.06
    im=d['im'].copy();P=d['P']
    if rash>0 or crease>0:
        x,y=P[...,0],P[...,1];L=np.zeros(x.shape)
        for s in(-1,1):L=np.maximum(L,_seg(x,y,FOLD(s),.0011))
        L=L*d['face']*(P[...,2]>-.045)*.62*max(crease,.45*rash);im=u8(im*(1-L[...,None])+np.array([122,56,42])*L[...,None])
        g=(im@np.array([.3,.59,.11]))/255.;q=d['rash']*rash;m=np.clip(q*1.7,0,1)*.98>dz(*q.shape);w=ramp(np.clip(g*1.0-.02,0,.99),RP,.7);im[m]=u8(im[m]*.38+w[m]*.62)
    return paint(im,P,d['face'],eye,worry,gaze,lip,0.,smile),d['m']
def p2s(k,x,y):
    """face coordinates -> sprite pixel"""
    d=FC[k];e=np.where(d['face'],np.hypot(d['P'][...,0]-x,d['P'][...,1]-y),9);j=e.argmin();return j%e.shape[1],j//e.shape[1]
# ================================================= beach seen from above
def _sand(h,w,s=7):
    yy,xx=np.mgrid[0:h,0:w].astype(float);v=.60+.12*noise(h,w,26,s)+.09*noise(h,w,4,s+1)+.10*noise(h,w,1,s+2)+.07*np.sin(yy*.30+xx*.06+3*noise(h,w,24,s+3));return ramp(np.clip(v,0,.99),hx('8a5a34 b2804c cfa062 e4be7c f2d69a fae8b8 fff6da'),.9)
def _towel():
    im=_sand(H,W);r=np.random.default_rng(3)
    for i in range(26):
        x,y=r.integers(4,W-4),r.integers(4,H-4);c=[(250,236,220),(220,150,130),(150,120,110)][i%3];cv2.circle(im,(x+1,y+1),2,(130,88,54),-1);cv2.circle(im,(x,y),1+i%2,c,-1)
    a=math.radians(-4);u=(X-150)*math.cos(a)+(Y-300)*math.sin(a);v=-(X-150)*math.sin(a)+(Y-300)*math.cos(a);u=u+1.6*np.sin(v*.05);T=(np.abs(u)<132)&(v>-258);sh=(np.abs(u-7)<134)&(v>-250)&~T;im[sh]=u8(im[sh]*.62)
    f=.56+.10*np.sin(u*.05+v*.02+2*noise(H,W,34,8))+.06*np.sin(v*1.2)*np.sin(u*1.2)+.05*noise(H,W,2,9);A=ramp(np.clip(f,0,.99),hx('7a2430 a83c3e d05c4c ea8060 f8a880 fcccaa fff0dc'),.8);B_=ramp(np.clip(f+.14,0,.99),hx('8a7a68 b4a48c d8c8ae eee2ca faf4e4 fffdf6'),.8);st=((u+132)//24).astype(int)%2==0;im[T]=np.where(st[...,None],A,B_)[T];e=T&((np.abs(u)>129)|(v<-255));im[e]=(90,24,34);k=(v>-262)&(v<=-257)&(np.abs(u)<132)&(((u+200)//4).astype(int)%2==0);im[k]=(250,240,220);return im
TOW=_towel()
def _canopy(R=196):
    n=2*R+9;yy,xx=np.mgrid[0:n,0:n].astype(float);c=n/2;x,y=xx-c,yy-c;r=np.hypot(x,y);a=np.arctan2(y,x);k=8;s=((a+np.pi)/(2*np.pi)*k);f=s-np.floor(s);edge=R*(1-.055*np.sin(np.pi*f));m=r<edge;i=np.floor(s).astype(int)%2
    lit=.56+.24*(-x*.55-y*.72)/R-.26*np.abs(f-.5)*1.1+.10*np.cos(r/R*3)+.04*noise(n,n,3,4)+.05*np.sin(r*.9)*.4
    A=ramp(np.clip(lit,0,.99),hx('0a3a4a 10606c 188c92 34b4b0 6cd4c8 b0ece0 ecfef8'),.8);B_=ramp(np.clip(lit+.16,0,.99),hx('7a7a96 a4a6bc cccede e6e8f0 f8f8fc ffffff'),.8);im=np.where((i==0)[...,None],A,B_);q=m&(np.minimum(f,1-f)*r*2*np.pi/k<1.4);im[q]=(16,56,70);im[m&(edge-r<2.2)]=(14,40,56);im[m&(edge-r>=2.2)&(edge-r<6)&(i==0)]=(20,110,118);h=r<9;im[h]=(20,40,60);im[r<7]=(240,200,90);im[(r<4)&(x<0)]=(255,244,190);return u8(im),m
CAN=_canopy()
def beachtop(t,q,wob=0.,rash=0.):
    """q 0 umbrella up, she sleeps in the shade .. 1 tipped away, sun on her face"""
    im=TOW.copy();b=math.sin(t*1.9)
    a,m=her('top',t,0.,0.,rash=rash,blink=False);dy=66;m=m.copy();shadow(im,m,10,dy+12,.7);paste(im,a,m,0,dy)
    if b>0:                                      # chest rises by a pixel
        z=im[330:519].copy();im[329:518]=z
    # shade: an ellipse thrown to the lower right
    cx,cy=lp(118,-150,q)+3*wob,lp(196,-60,q)+3*wob;th=math.radians(-24-30*q+6*wob);u=(X-cx)*math.cos(th)+(Y-cy)*math.sin(th);v=-(X-cx)*math.sin(th)+(Y-cy)*math.cos(th);r=np.hypot(u/250.,v/lp(238,150,q));s=r<1
    e=(r>=1)&(r<1.012);L=u8(im*np.array([1.06,1.03,.92])+np.array([12,8,0]));D=u8(im*np.array([.50,.55,.80])+np.array([0,2,12]));im=np.where(s[...,None],D,L);im[e]=(255,250,214)
    # glints of heat on the sunlit part
    for i in range(46):
        x,y=int(RR[i,0]*W),int(RR[i,1]*H)
        if not s[y,x] and math.sin(t*3+RR[i,2]*20)>.75:im[y,max(0,x-1):x+2]=(255,255,244);im[max(0,y-1):y+2,x]=(255,255,244)
    # the canopy itself, near the camera
    ca,cm=CAN;ang=-14+t*0-58*q+7*wob;sx=lp(1,.52,q);n=cm.shape[0];A=cv2.getRotationMatrix2D((n/2,n/2),ang,1.);A[0]*=sx;kx,ky=lp(-16,-190,ss(q,0,1))+2*wob,lp(6,-150,q)+2*wob;A[0,2]+=kx-n/2*sx;A[1,2]+=ky-n/2;c2=cv2.warpAffine(ca,A,(W,H),flags=0);m2=cv2.warpAffine(cm.astype(np.uint8),A,(W,H),flags=0)>0;im[m2]=c2[m2];return im
# ================================================= rooms and wide beach
def _bg(kind):
    im=np.zeros((H,W,3));g=(Y/H)[...,None]
    if kind=='room':
        im[:]=np.array([92,132,150])*(1-g)+np.array([44,66,104])*g;k=(X>178)&(Y<236);s=np.clip(Y/236,0,1)[...,None];im[k]=(np.array([120,206,232])*(1-s)+np.array([232,240,220])*s)[k];im[k&(Y>150)]=(40,150,170);im[k&(Y>186)]=(232,204,146);fr=(236,240,240)
        for x in(178,262):im[(np.abs(X-x)<4)&(Y<240)]=fr
        for y in(92,236):im[(np.abs(Y-y)<4)&(X>174)]=fr
        im[(X<150)&(((X+4)//22).astype(int)%2==0)]*=.93
    else:                                       # quiet dusk violet
        im[:]=np.array([70,62,124])*(1-g)+np.array([30,24,66])*g;im+=(40*np.exp(-((X-70)**2+(Y-120)**2)/9000))[...,None]
    im=cv2.GaussianBlur(np.clip(im,0,255).astype(np.float32),(0,0),2.6);im*=1+.03*noise(H,W,9,4)[...,None];s=13.;return u8(np.floor(im/s+DZ[...,None])*s)
BG={k:_bg(k) for k in('room','dusk')}
def dust(im,t,n=22,col=(255,246,220)):
    for a,b,c_,d,e,_ in RR[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.3:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
def portrait(t,k='near',bg='room',dy=-2,**kw):
    im=BG[bg].copy();dust(im,t);a,m=her(k,t,**kw);b=int(round(1.2*math.sin(t*2)));y=dy+b;m=m.copy();o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros((H,W,3),np.uint8)+np.array([18,14,40],np.uint8),o,0,y);paste(im,a,m,0,y)
    if y<0:im[H+y:]=im[H+y-1:H+y]
    return im
def _sleeve(q):
    im=q['im'].copy();hm=q['m'];o=hx('0c1028 161e44 243262 364a82 4e66a0 6c86bc 90a8d2 b4c8e6 d6e4f4 f4faff').astype(int);p=im.astype(int);d=np.abs(p[:,:,None]-o[None,None]).sum(-1);i=d.argmin(-1);s=hm&(d.min(-1)<4);wp=hx('34325a 54547c 787aa0 9c9ebe bcbeda d2d4e8 e2e4f0 eef0f6 f8fafc ffffff');im[s]=wp[i][s];yy=np.mgrid[0:im.shape[0],0:im.shape[1]][0];sc=im.shape[0]/262.;k=s&((yy%int(16*sc))<4*sc);im[k]=STR[np.clip(i*7//10,0,6)][k];return im
for k_ in('raL','raR'):
    for q_ in HN[k_]:q_['im']=_sleeve(q_)
HN['raB']['im']=_sleeve(HN['raB'])
def hands(im,t,y0,k=2,trem=.5,sep=0):
    J=[]
    for sd in('R','L'):
        q=HN['ra'+sd][k];x=(-6-sep if sd=='R' else W-154+sep)+trem*math.sin(t*37+(sd=='R')*2);y=y0+trem*math.cos(t*41)+1.5*math.sin(t*2.1+(sd=='R'));shadow(im,q['m'],x+8,y+10,.6);paste(im,q['im'],q['m'],x,y);J+=[(x+q['jp'][f][j][0],y+q['jp'][f][j][1]) for f in(2,3,4,5) for j in(0,1)]
    return J
def ache(v,pts,t,k=1.,r=9):
    """soft slow pulses on sore joints"""
    for i,(x,y) in enumerate(pts):glow(v,x,y,r*(1.5+.25*math.sin(t*4+i)),.85*k,(255,96,50),.55)
    for i,(x,y) in enumerate(pts):
        u=(t*.9+i*.13)%1
        if k>.5 and u<.7:cv2.circle(v,(int(x),int(y)),int(r*(.6+u)),(255,206,120),1)
# ================================================= skin in section
TOPc=130+5*np.sin(np.arange(W)*.024+1)+2*np.sin(np.arange(W)*.09);DEJ=364+13*np.sin(np.arange(W)*2*np.pi/70+.9)+3*np.sin(np.arange(W)*.05)
P_COR=hx('6a3c2a 98604a c08a6a dcb08c f0d0ae fae8cc fff8e8');P_DER=hx('16082c 24103e 381a54 50286a 6c3a80 8c5498 b07cb4 d8b0d4')
CELLP=[]
for j_,y_ in enumerate((182,228,274,320)):
    for i_ in range(-1,7):CELLP.append((i_*55+(27 if j_%2 else 0)+3*math.sin(i_*7+j_),y_+2.5*math.sin(i_*2.1+j_*4),(i_*5+j_*3)%6))
def cidx(x,y):return min(range(len(CELLP)),key=lambda i:(CELLP[i][0]-x)**2+(CELLP[i][1]-y)**2)
DEAD=[cidx(150,182),cidx(82,228),cidx(222,232),cidx(118,274),cidx(196,276)]
VY=452;VR=27
def _sec():
    im=np.zeros((H,W,3),np.uint8);T=TOPc[None];D=DEJ[None];im[:]=ramp(np.clip(.30+.55*Y/150+.05*noise(H,W,20,3),0,.99),hx('0c5a86 1880aa 34a6c6 68c8da a8e4ea e4f8f2 fffcea'),.9)
    k=Y>T;im[k]=ramp(np.clip(.26+.06*noise(H,W,3,5),0,.99),hx('2a0a20 421430 5c2040 7a3050'),.9)[k]
    n=noise(H,W,30,6);v=.34+.16*np.sin(Y*.34+X*.07+4*n)+.06*np.sin(X*.5-Y*.2+3*n)+.05*noise(H,W,2,7);k=Y>D;im[k]=ramp(np.clip(v,0,.99),P_DER,.85)[k]
    for i,(x,y,s) in enumerate(CELLP):
        if i not in DEAD:spr(im,CE['h'][s],x,y)
    k=Y>D;kk=k&(Y>D);im[kk]=ramp(np.clip(v,0,.99),P_DER,.85)[kk]
    s=(Y-T)/24.;k=(s>=0)&(s<1);l=np.floor(s*4);u=(X+l*19+5*np.sin(l*3))/40.;fu=u-np.floor(u);fs=s*4-l;q=.76-.38*fs-.12*fu+.05*noise(H,W,2,8);q=np.where((fs>.78)|(fu<.04),.05,q);im[k]=ramp(np.clip(q,0,.99),P_COR,.7)[k];im[np.abs(Y-T)<1.4]=(64,28,30)
    b=np.abs(Y-D);im[b<2.8]=(26,6,40);im[b<1.2]=(255,206,190)
    # loops of small vessels rising to the border, then the vessel below
    for i in range(5):
        xs=int(cl(i*70+4,6,W-7));yy=float(DEJ[xs])
        for off,cc in((-6,((40,4,16),(178,34,44),(244,120,100))),(6,((12,8,48),(70,70,176),(140,150,232)))):
            p=bez([(xs+off*1.6,VY-VR),(xs+off*1.8,yy+50),(xs+off,yy+26),(xs,yy+14)],20);p=[p.round().astype(np.int32)]
            for w_,c_ in((9,cc[0]),(6,cc[1]),(2,cc[2])):cv2.polylines(im,p,False,c_,w_)
    w=VY+3*np.sin(X*.03);d=np.abs(Y-w);k=d<VR+7;im[k]=ramp(np.clip(.62-.30*(Y-w)/(VR+7)+.10*np.sin(X*.5)*(d>VR+2),0,.99),hx('3a0616 6a1024 a02234 cc4444 e87868 f8ae98 ffdcd0'),.7)[k];im[(d>=VR+7)&(d<VR+9)]=(26,3,16);im[(d<VR+1.5)&(d>=VR-.5)]=(60,6,20);k=d<VR-.5;im[k]=ramp(np.clip(.4+.25*(Y-w)/VR+.06*noise(H,W,3,9),0,.99),hx('2a0412 420a1c 5e1226 7e1e32'),.8)[k];return im
SEC=_sec();LAY=(Y>TOPc[None])
def section(t,beam=0.,die=0.,heat=0.,pieces=1.):
    im=SEC.copy()
    for i in range(26):
        a,b,c_,d,e,_=RR[300+i];x=(a*340+t*(60+30*c_))%340-20;M.spr(im,RB[0][int(i+t*4)%8],x,VY+(b-.5)*38+2*math.sin(t*3+i))
    for n,i in enumerate(DEAD):
        x,y,s=CELLP[i];q=ss(die,n*.10,.55+n*.11)
        if q<.02:spr(im,CE['h'][s],x,y)
        else:f=CE['d'][int(round(q*12))];spr(im,f,x+1.2*math.sin(t*23+n)*(0<q<.9),y+1.5*math.sin(t*2+n))
    if beam>0:
        for i in range(7):
            u=(t*1.25+i*.29)%1;x0=30+i*44+10*math.sin(i*5);L=lp(-60,[182,228,232,274,276,150,150][i],min(1,u*1.5));sx=.34
            for w_,cc,al in((9,(255,214,90),.42),(5,(255,240,160),.8),(2,(255,255,244),1.)):
                z=np.zeros((H,W),np.uint8);cv2.line(z,(int(x0-60*sx-20),-30),(int(x0+(L)*sx-20),int(L)),1,w_);k=(z>0)&(DZ<al*beam);im[k]=u8(im[k]*.3+np.array(cc)*.7)
            if u>.62 and i<5:glow(im,x0+L*sx-20,L,22*(1.6-u),.9*beam,(255,244,170),.7)
    if heat>0:
        for n,i in enumerate(DEAD):
            for j in range(7):a=j*.9+n;x=CELLP[i][0]+31*math.cos(a)+1.5*math.sin(t*2+j);y=CELLP[i][1]+25*math.sin(a);spr(im,CE['y'][12 if j%2 else 7.5][int(round(((90-math.degrees(a))%360)/22.5))%16],x,y,min(1,heat*2))
        burn(im,t,heat)
    return im
def burn(im,t,h):
    """the layer glows and swells with heat; slow, no flicker"""
    n=np.roll(HN1,int(t*22),0);v=h*(.62+.20*n)*np.clip((Y-TOPc[None]+24)/30,0,1)*np.clip((400-Y)/60,0,1);k=v>DZ;im[k]=u8(im[k]*.62+np.array([255,104,30])*.40);k=(v-.52)>DZ*.7;im[k]=u8(im[k]*.6+np.array([255,206,80])*.42)
    flames(im,t,np.arange(8,W,15),TOPc[np.arange(8,W,15)]+6,26+34*h,h)
    embers(im,t,h,lambda i:(RR[i,0]*W,TOPc[int(RR[i,0]*(W-1))]+100*RR[i,1]),120)
HN1=noise(H,W,9,31)
FL=hx('8a1408 c83410 f0641a ff9830 ffc850 fff09a fffde0')
def flames(im,t,xs,ys,hgt,k):
    if k<=0:return
    H_,W_=im.shape[:2]
    for i,(x,y) in enumerate(zip(xs,ys)):
        hh=hgt*(.7+.5*RR[i%900,3])*(.86+.14*math.sin(t*5.2+i*1.9))*k;w=hgt*.30
        if hh<4:continue
        x0,x1,y0,y1=max(0,int(x-w*1.6)),min(W_,int(x+w*1.6)),max(0,int(y-hh)),min(H_,int(y+3))
        if x1<=x0 or y1<=y0:continue
        yy,xx=np.mgrid[y0:y1,x0:x1];f=(y-yy)/hh;c=x+w*.45*np.sin(f*4.2-t*5+i*1.7)*f;r=np.abs(xx-c)/(w*np.sqrt(np.clip(f+.14,0,1))*(1.15-np.clip(f,0,1))**.9+.01);m=(r<1)&(f<1);v=np.clip(.98-.60*f-.55*r**1.6,0,.99);q=np.clip((v*7+(B8[yy%8,xx%8])*.9).astype(int),0,6);z=im[y0:y1,x0:x1];z[m]=FL[q][m]
def embers(im,t,k,src,rise=120,n=34,o=500):
    for i in range(n):
        u=(t*(.35+.35*RR[o+i,2])+RR[o+i,3])%1;x,y=src(o+i);x+=14*math.sin(u*6+i);y-=u*rise
        if RR[o+i,4]<k and 0<=int(y)<im.shape[0]-1 and 1<=int(x)<im.shape[1]-1:im[int(y):int(y)+2,int(x):int(x)+2]=(255,232,130) if u<.5 else (244,120,40)
# ================================================= close-up of one cell breaking
def _near():
    im=ramp(np.clip(.34+.10*noise(H,W,24,3)+.05*noise(H,W,3,4),0,.99),hx('220a2a 361440 502058 6e3070 8c4684'),.9)
    for i,(x,y,s) in enumerate(((-24,96,0),(320,70,1),(-30,410,2),(330,430,3),(146,556,4),(150,-34,5))):z=turn(CE['h'][s],8*(i-2),3.1);z[...,:3]=u8(z[...,:3]*np.array([.62,.55,.72]));spr(im,z,x,y)
    return im
NEAR=_near()
def onecell(t,q,beam=0.):
    im=NEAR.copy();f=CE['D'][int(round(cl(q)*24))];j=1.4*math.sin(t*31)*(.05<q<.6);glow(im,150,250,150,.35,(255,190,120),.35);spr(im,f,150+j,252+2*math.sin(t*2))
    if beam>0:
        k=(np.abs((X-150)-(Y-250)*.34)<34+3*np.sin(t*4))&(DZ<.42*beam);im[k]=u8(im[k]*.45+np.array([255,240,170])*.55)
    for i in range(18):a,b,c_,d,e,_=RR[700+i];x,y=int((a*W+9*math.sin(t+d*6))%W),int((b*H+t*8)%H);im[y,x]=(230,190,220)
    return im
# ================================================= the clean-up crew and the attack
def _mic(seed,pal,line):
    im=ramp(np.clip(.36+.13*noise(H,W,26,seed)+.05*noise(H,W,3,seed+1),0,.99),hx(pal),.9);n=noise(H,W,16,seed+2)
    for q in(-.8,0,.8):k=np.abs(n-q)<.045;im[k]=line
    return im
MA_=_mic(41,'062430 0a3646 104c5c 186474 28808c','32 0 0' and (52,140,146));MB_=_mic(51,'1c0830 2c0e44 40165a 582270 743488',(140,70,150))
BL=[(38+224*RR[600+i,0],44+430*(i+.5)/30,i%8,(9,14,14,9)[i%4]) for i in range(30)]
def bleb(im,x,y,i,r,t,al=1.,tint=None):spr(im,CE['b'][r][int(i+t*1.4)%8],x,y,al,tint)
def crew(t,q,rest=0.):
    """q 0..1: green cleaner cells roll across and swallow every piece"""
    im=MA_.copy();C_=[(lp(-60,400,cl(q*1.04)),.18,40,0),(lp(360,-90,cl(q*1.04-.05)),.50,40,3),(lp(-70,400,cl(q*1.10-.10)),.80,40,5)]
    for i,(x,y,k,r) in enumerate(BL):
        f=(y-44)/430;c=min(C_,key=lambda z:abs(z[1]-f));cy=c[1]*430+44;d=(c[0]-x) if c is not C_[1] else (x-c[0]);
        if d>26:continue
        p=ss(d,-46,20);yy=lp(y,cy,p*.9);xx=x;bleb(im,xx+2*math.sin(t*2+i),yy+2*math.cos(t*1.7+i),k,r,t,1-.0*p)
    for j,(x,f,s,o) in enumerate(C_):a=CE['c'][s][int(t*7+o)%8];y=f*430+44+7*math.sin(t*3+o);shadow(im,a[...,3]>0,x-a.shape[1]/2+6,y-a.shape[0]/2+9,.5);spr(im,a,x,y)
    if rest>0:
        for x,y,o in((lp(-70,92,rest),160,1),(lp(380,206,rest),206,4)):a=CE['c'][40][int(t*5+o)%8];y+=4*math.sin(t*2+o);shadow(im,a[...,3]>0,x-a.shape[1]/2+6,y-a.shape[0]/2+9,.5);spr(im,a,x,y)
    return im
CL_=[(92,150),(206,236),(104,352),(214,430)]
def attack(t,wait=1.,grab=0.,clump=0.,heat=0.,calm=0.):
    """gold antibodies: drift, lock on to the violet pieces, pull them into clumps"""
    im=MB_.copy()
    if heat>0:
        for x,y in CL_:glow(im,x,y,120*heat,.75*heat,(255,110,30),.5);glow(im,x,y,64*heat,.8*heat,(255,200,80),.5)
    P=[]
    for i,(x,y,k,r) in enumerate(BL[:24]):
        c=min(range(4),key=lambda j:(CL_[j][0]-x)**2+(CL_[j][1]-y)**2);a=i*2.4;R=16+15*((i*7)%5)/4;g=ss(clump,.03*(i%8),.62+.04*(i%8));xx=lp(x,CL_[c][0]+R*math.cos(a),g)+2.4*math.sin(t*1.8+i);yy=lp(y,CL_[c][1]+R*math.sin(a),g)+2.4*math.cos(t*1.5+i);P.append((xx,yy,k,r,i))
    if calm<1:
        for xx,yy,k,r,i in P:
            if RR[i,5]>calm:bleb(im,xx,yy,k,r,t)
    n=48
    for i in range(n):
        a,b,c_,d,e,f=RR[640+i];hx_,hy=(a*W+16*math.sin(t*.8+i)+t*6)%(W+30)-15,(b*H+13*math.cos(t*.9+i*2))%H;big=i%3==0;sc=22 if big and clump<.2 and i%2 else 12
        q=P[i%len(P)];an=i*2.399+.3*math.sin(t+i);rr=q[3]+(11 if sc==12 else 19);g=ss(grab,.45*d,.45*d+.5)*(1-ss(calm,0,1));tx,ty=q[0]+rr*math.cos(an),q[1]+rr*math.sin(an);x,y=lp(hx_,tx,g),lp(hy,ty,g)
        free=(t*40+i*37)%360;pt=math.degrees(-an)-90+180;ang=free if g<.05 else (free+((pt-free+180)%360-180)*g)      # arms point at the piece
        S_=CE['y'][sc];z=S_[int(round((ang-90+90)/22.5))%16];
        if wait>e*.9:spr(im,z,x,y)
    if heat>0:embers(im,t,heat,lambda i:(CL_[i%4][0]+40*(RR[i,0]-.5)*2,CL_[i%4][1]+20),90)
    return im
def specks(im,t,k):
    """the medicine: cool white specks spreading"""
    for i in range(int(90*k)):
        a,b,c_,d,e,_=RR[i];x=int((a*W+10*math.sin(t*1.3+d*9)+t*9)%(W-4))+1;y=int((b*H+t*(18+26*c_))%(H-4))+1;im[y-1:y+2,x-1:x+2]=(120,190,236);im[y-1:y+1,x-1:x+1]=(240,252,255)
# ================================================= alarm meter
def alarm(v,t,val,t0=None):
    y=22
    if t0 is not None:y=int(lp(-44,22,ss(t,t0,t0+.18)))
    x0,x1=14,256;h=34;a,b=max(0,y-2),max(0,y+h+2)
    if b<=0:return
    v[a:b,x0-2:x1+2]=(20,8,28);v[max(0,y):max(0,y+h),x0:x1]=(34,18,48);on=val>.55;c=(255,120,70) if on else (150,230,200);v[a:max(0,y),x0-2:x1+2]=c
    if y<4:return
    txt(v,(x0+8,y+17),'ALARM',VT(32),c,'lm');n=12
    for i in range(n):
        p=(i+.5)/n;x=x0+84+i*13;f=val>p;cc=((60,214,160),(250,200,70),(250,90,50))[0 if p<.4 else 1 if p<.7 else 2];v[y+8:y+26,x:x+10]=cc if f else (62,44,78)
        if f:v[y+8:y+11,x:x+10]=u8(np.array(cc)*.5+128)
# ================================================= glass body
_b=BO['body'];_g=(_b['im']@np.array([.3,.59,.11]))/255.;BH,BW=_b['m'].shape
GH=np.zeros((BH,BW,3),np.uint8);_yy,_xx=np.mgrid[0:BH,0:BW].astype(float);GH[:]=ramp(np.clip(.32+.28*np.exp(-((_xx-180)**2+(_yy-240)**2)/40000)+.05*noise(BH,BW,20,5),0,.99),hx('0c0826 140e38 1e164c 2a2064 3a2e7e'),.9)
_f=ramp(np.clip(_g*.62+.06,0,.99),hx('101a4e 182a6e 24428e 3460aa 4a84c4 74aede acd8f0'),.8);_k=_b['m'];GH[_k]=u8(GH[_k]*.42+_f[_k]*.58);_e=cv2.dilate(_k.astype(np.uint8),np.ones((3,3)))>0;GH[_e&~_k]=(130,220,250)
PATH=BO['path']
def ghost(t,k,lit=0.):
    """k: how far the glow has travelled from her face; lit: joints, kidneys and lung lining on"""
    im=GH.copy();q=BO['ves'];paste(im,u8(q['im']*np.array([.60,.62,.95])),q['m'],0,0)
    for o in('lung','kid'):q=BO[o];paste(im,q['im'],q['m'],0,0,1.,((60,90,190),.28*(1-lit)))
    def run(P,u):
        n=int(cl(u)*len(P))
        if n<2:return
        p=[P[:n].round().astype(np.int32)];z=np.zeros((BH,BW),np.uint8);cv2.polylines(z,p,False,1,11);m=(z>0)&(dz(BH,BW)<.5);im[m]=u8(im[m]*.4+np.array([255,120,40])*.6);cv2.polylines(im,p,False,(255,150,60),4);cv2.polylines(im,p,False,(255,238,160),2)
        if u<1:glow(im,*P[n-1],16,1.,(255,244,190),.85)
        for j in range(0,n,9):
            i=int((j+t*26)%n);x,y=P[i];cv2.circle(im,(int(x),int(y)),2,(150,96,240),-1)
    run(PATH['head'],k*4)
    for s in(0,1):run(PATH['arm%d'%s],k*1.6-.38);run(PATH['kid%d'%s],k*3-1.75)
    run(PATH['ao'],k*2-.5);r=ss(k,0,.2);glow(im,180,132,30,.7*r,(255,110,60),.5)
    if lit>0:
        for x,y in BO['kc']:glow(im,x,y,34+3*math.sin(t*3),.8*lit,(255,130,50),.5)
        m=BO['lung']['m'];d=(cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0)&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);d&=dz(BH,BW)<lit;im[d]=(255,190,90)
        for s in(-1,1):glow(im,180+s*146,512,40,.8*lit,(255,130,50),.5)
    return im
def organ_bg(t,seed=0):im=BGO.copy();dust(im,t,30,(170,190,255));return im
BGO=bgd('0c0826 140e38 1e164c 2a2064 3a2e7e',6,(150,230,110))
def kidneys(t,k):
    im=organ_bg(t);q=BO['kidc'];shadow(im,q['m'],10,40,.5);paste(im,q['im'],q['m'],0,28)
    for j,(x,y) in enumerate(q['kc']):
        glow(im,x,y+28,62+4*math.sin(t*3+j),.62*k,(255,120,40),.5)
        for i in range(9):     # antibody clumps reach them
            a=i*2.4;u=ss(k,.05*i,.4+.06*i);x1,y1=x+(18+16*RR[i,1])*math.cos(a),y+28+(24+22*RR[i,2])*math.sin(a);x0,y0=165,-20+i*9;xx,yy=lp(x0,x1,u),lp(y0,y1,u)
            if u>0:spr(im,CE['p'][5][i%8],xx,yy);spr(im,CE['y'][7.5][(i*5+int(t*3))%16],xx+6,yy-5)
    return im
def lungs(t,k):
    im=organ_bg(t);q=BO['lungc'];b=1.5*math.sin(t*2.6);shadow(im,q['m'],10,70+b,.5);paste(im,q['im'],q['m'],0,60+b);z=np.zeros((H,W),np.uint8);m0=np.isin(q['pid'],[i for i,n in enumerate(q['names']) if 'segment' in n]).astype(np.uint8);z[60+int(b):]=m0[:H-60-int(b)];o=(cv2.dilate(z,np.ones((9,9)))>0)&(cv2.erode(z,np.ones((3,3)))==0);ang=np.arctan2(Y-250,X-150)/6.2832+.5;w=o&((np.mod(ang+.25,1))<k*1.05);im[w]=ramp(np.clip(.55+.25*np.sin(X*.2+Y*.3+t*3)+.1*HN1,0,.99),hx('b83412 e86420 ff9a38 ffcc68 fff0b0'),.8)[w];g=(cv2.dilate(z,np.ones((19,19)))>0)&~(cv2.dilate(z,np.ones((9,9)))>0)&(DZ<.35*k);im[g]=u8(im[g]*.4+np.array([255,110,40])*.6);return im
def bighand(t,k):
    im=organ_bg(t);q=HN['raB'];b=1.2*math.sin(t*2);shadow(im,q['m'],14,46+b);paste(im,q['im'],q['m'],0,30+b);P=[(q['jp'][f][j][0],q['jp'][f][j][1]+30+b) for f in(2,3,4,5) for j in(0,1)];return im,P
# ================================================= palate: mouth looked at from below, teeth around it
def _palate():
    im=ramp(np.clip(.20+.06*noise(H,W,14,3),0,.99),hx('1c0614 300a1e 4a122a 681e38'),.9);cx,cy=150,300;u,v=(X-cx)/118.,(Y-cy)/170.;k=(np.hypot(u,np.where(v<0,v,v*.62))<1);rg=np.sin((Y-120)*.20+.9*np.cos((X-150)*.045)*3+1.2*np.sin(np.abs(X-150)*.05))*np.clip((250-Y)/70,0,1)*np.clip((Y-150)/20,0,1);f=.60-.24*np.abs(u)**2+.10*rg+.05*noise(H,W,9,5)-.12*np.exp(-((X-150)/2.4)**2)+.05*(-u);im[k]=ramp(np.clip(f,0,.99),hx('6a1e30 943446 b85060 d47078 e8969a f4b8b6 fcd8d2'),.8)[k];g=(np.hypot(u,np.where(v<0,v,v*.62))>.86)&k;im[g]=u8(im[g]*.82)
    for s in(-1,1):
        for i in range(8):
            a=math.radians((6,18.5,31,44,58,73,90,107)[i]);x=cx+s*114*math.sin(a);y=cy-164*math.cos(a);rx,ry=((13,17),(11,15),(12,17),(13,14),(14,15),(17,18),(18,18),(16,17))[i];M.blob(im,int(x),int(y),rx,ry,hx('8a7a6a b8a890 dccfb4 f0e6d0 faf6e8 ffffff'),(50,20,26),i+20*(s>0),rot=s*a)
            if i>3:cv2.line(im,(int(x-5),int(y)),(int(x+5),int(y)),(168,150,126),1)
    return im
PAL=_palate();ULC=[(118,268,13,10),(184,300,11,9)]
def palate(t,k):
    im=PAL.copy()
    for x,y,a,b in ULC:
        r=np.hypot((X-x)/a,(Y-y)/b)+.10*HN1;q=(r<2.1)&(DZ<k*(2.25-r));im[q]=u8(im[q]*.34+np.array([196,30,44])*.66);q=(r<1)&(DZ<k*1.4);im[q]=ramp(np.clip(.74-.2*(Y-y)/b,0,.99),hx('c08a6c dcb48e f0d8b4 faf0d8'),.6)[q]
    return im
# ================================================= lab
def _lab():
    im=bgd('0c2436 123448 1a485c 245e70 327888',7,(110,150,90));k=Y>386;im[k]=ramp(np.clip(.62-.004*(Y-386)+.05*noise(H,W,20,3),0,.99),hx('2a3c56 40587a 5a78a0 80a0c4 b0cce2 dceef6'),.9)[k];im[384:387]=(236,248,252);return im
LAB=_lab()
def lab(t):im=LAB.copy();dust(im,t,18,(180,226,240));return im
def prop(im,q,cx,by,sc=1.,refl=True,al=1.):
    """stands on the bench, bottom at by"""
    a,m=q;h,w=m.shape;ys=np.nonzero(m.any(1))[0];b=ys[-1]
    if refl:cv2.ellipse(im,(int(cx+6),int(by-1)),(int(w*.42),7),0,0,360,(40,60,90),-1)
    paste(im,a,m,cx-w/2,by-b,al)
def drops(im,x,y0,y1,t,col,n=3):
    for i in range(n):
        u=(t*2.2+i/n)%1;y=lp(y0,y1,u*u);cv2.ellipse(im,(int(x),int(y)),(3,5),0,0,360,(30,8,20),-1);cv2.ellipse(im,(int(x),int(y)),(2,4),0,0,360,col,-1)
def slip(v,t,t0,y,a,b,col):
    """result slip slides in"""
    u=ss(t,t0,t0+.18)
    if u<=0:return
    x=int(lp(280,102,u));w,h=156,86;x1=min(VW,x+w)
    if x>=VW-4:return
    z=v[y+5:y+h+5,min(VW,x+5):min(VW,x1+5)];z[:]=u8(z*.4);v[y-2:y+h+2,max(0,x-2):x1]=(18,22,38);v[y:y+h,x:x1]=(246,244,234);v[y:y+26,x:x1]=col
    if u>.95:txt(v,(x+w//2,y+13),'ANA TEST',VT(32),(255,255,250),'mm');txt(v,(x+w//2,y+56),a,VT(32),col,'mm');v[y+72:y+74,x+12:x+w-12]=(200,196,184)
# ================================================= wide beach, sunscreen, end fire
def _wide(dusk=False):
    hz=226;im=np.zeros((H,W,3),np.uint8);pal='241446 3c1e62 66307c a04a82 dc7078 f8a070 ffd488' if dusk else '1a86c4 34a2d6 62c0e4 98dcee ccf0f0 f6fae4 fff6d0';im[:]=ramp(np.clip(Y/hz*.95+.04*noise(H,W,34,3),0,.99),hx(pal),.9);k=Y>=hz;s=(Y-hz)/60;se=hx('14224e 1c3a6e 2c5a8c 4a80a4 88a8b0') if dusk else hx('0c6a96 1488ae 28a8c4 54c8d2 98e6de');im[k]=ramp(np.clip(.08+s*.75+.07*np.sin(X*.09+Y*.7)+.05*noise(H,W,10,4),0,.99),se,.8)[k];sh=290+6*np.sin(X*.04);sd=_sand(H,W,12);k=Y>=sh;im[k]=(u8(sd*np.array([.46,.36,.52])) if dusk else sd)[k];k=np.abs(Y-sh)<2.4;im[k]=(190,190,214) if dusk else (252,255,250);return im
WD=_wide();DK=_wide(True)
def waves(im,t,col=(232,252,250)):
    for i in range(44):
        a,b,c_,d,_,_=RR[i];x=int((a*W+12*math.sin(t*.9+i))%W);y=int(230+b*52);w=int(4+10*(y-226)/60)
        if math.sin(t*2.4+i*1.9)>0:im[y:y+1,x:min(W,x+w)]=col
def brolly(im,x,y,s=1.,tilt=0.):
    """umbrella from the side, planted"""
    n=300;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);c=150;cv2.line(q,(c,60),(c,290),(40,24,30),7);cv2.line(q,(c,60),(c,290),(226,196,150),4);cv2.line(q,(c-1,60),(c-1,290),(255,238,204),1);yy,xx=np.mgrid[0:n,0:n].astype(float);u=(xx-c)/120.;r=np.hypot(u,(yy-110)/82.);bot=110+7*np.abs(np.sin((xx-c)*np.pi/40));m=(r<1)&(yy<bot);g=np.floor((np.arcsin(np.clip(u/np.sqrt(np.clip(1-((yy-110)/82.)**2,.02,1)),-1,1))/np.pi+.5)*6).astype(int)%2;l=.80-.34*(u*.6+.4)-.12*r+.04*noise(n,n,3,3);A=ramp(np.clip(l,0,.99),hx('0a3a4a 10606c 188c92 34b4b0 6cd4c8 b0ece0 ecfef8'),.8);B_=ramp(np.clip(l+.15,0,.99),hx('7a7a96 a4a6bc cccede e6e8f0 f8f8fc ffffff'),.8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;q[o]=(14,40,56);q[m]=np.where((g==0)[...,None],A,B_)[m];z=np.dstack([q,((q!=(1,2,3)).any(-1)*255).astype(np.uint8)]);spr(im,turn(z,tilt,s),x,y)
def walk(t,smile=.9):
    """she stands in the shade, well"""
    im=WD.copy();waves(im,t);brolly(im,206,196,1.15,-8+1.2*math.sin(t*1.4));d=BO['body'];a,m=her(None,t,.9,0.,(0,0),smile,0.,d=d);s=.94;h=int(BH*s);w=int(BW*s);a=cv2.resize(a,(w,h),interpolation=0);m=cv2.resize(m.astype(np.uint8),(w,h),interpolation=0)>0;y=112+1.2*math.sin(t*1.8);x=150-w/2-22;shadow(im,m,x+16,y+8,.45);paste(im,a,m,x,y);k=(np.hypot((X-168)/170.,(Y-250)/330.)<1)&(DZ<.24);im[k]=u8(im[k]*np.array([.62,.66,.86]));return im
def sunscreen(t,q):
    im=WD.copy();im[:]=np.roll(im,-40,0);im[480:]=_S2;y=lp(-160,452,min(1,q*q*1.0))
    a,m=PR['sun'];h,w=m.shape;ex=ss(q,.96,1.);cv2.ellipse(im,(166,456),(int(70*(.4+.6*q)),10),0,0,360,(150,104,66),-1);paste(im,a,m,150-w/2,y-h+18);
    if ex>0:
        z=(Y>450+4*np.sin(X*.2))&(np.abs(X-150)<78)&(Y<474);im[z]=_sand(H,W,12)[z] if 0 else SD12[z]
    return im
_S2=_sand(40,W,14);SD12=_sand(H,W,12)
FY=360
def campfire(t,k):
    """a pile of gold antibodies burning on the dark beach"""
    im=DK.copy();waves(im,t,(150,150,190));glow(im,150,FY+6,190*k+1,.75*k,(255,120,40),.5);glow(im,150,FY-10,110*k+1,.8*k,(255,190,80),.5);flames(im,t,np.array([70,96,204,230,118,182,150]),np.array([FY+14]*7),lp(20,170,k),k)
    for x,y,a in((78,FY+20,82),(222,FY+20,-82),(150,FY+26,100),(112,FY+4,55),(190,FY+4,-55),(150,FY-6,20),(136,FY+34,-100),(176,FY+36,82)):spr(im,CE['Y'][a],x,y,1.,((255,150,40),.12*k))
    flames(im,t+3,np.array([60,104,150,196,240]),np.array([FY+58,FY+62,FY+64,FY+62,FY+58]),lp(8,58,k),k);embers(im,t,k,lambda i:(70+160*RR[i,0],FY-20),260,60);return im
def matchhead(t,q,lit):
    """a hard bar of sun reaches the match, it catches"""
    im=BG['dusk'].copy();dust(im,t);a,m=PR['match'];x0,y0=150,120;w=34;L=lp(-60,430,q);k=(np.abs((X-150)-(Y-196)*.55)<w)&(Y<L)&(DZ<.72);im[k]=u8(im[k]*.35+np.array([255,232,150])*.65);shadow(im,m,x0-40+10,y0+22+12);paste(im,a,m,x0-40,y0+22)
    if lit>0:
        P=np.argwhere(m);tx,ty=P[P[:,0].argmin()][1]+x0-40,P[P[:,0].argmin()][0]+y0+22;glow(im,tx,ty+6,130*lit+1,.75*lit,(255,150,50),.5);flames(im,t,np.array([tx-3,tx+4,tx]),np.array([ty+26,ty+26,ty+30]),lp(10,120,lit),lit)
    return im
