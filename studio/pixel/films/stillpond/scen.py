"""stillpond: pictures"""
import sys;sys.path[:0]=['/home/claude/px/vid/stillpond','/home/claude/px']
from kit import *
import kit
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,map_coordinates
AD='/home/claude/px/vid/stillpond/a/';pk=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
def nzf(h,w,s,seed=0):g=gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
_BB=np.tile(B8+.5,(150,90));BB=lambda h,w:_BB[:h,:w]
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
er=lambda m,n=3:cv2.erode(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
MINT=(70,226,176);AMB=(255,190,70);HOT=(255,84,92);INK=(16,10,24);WATC=(96,214,214)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def glow(im,x,y,r,col,k=1.,m=None):
    x0,x1,y0,y1=[int(q) for q in(max(0,x-2.4*r),min(im.shape[1],x+2.4*r),max(0,y-2.4*r),min(im.shape[0],y+2.4*r))]
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.ogrid[y0:y1,x0:x1];f=np.exp(-((xx-x)**2+(yy-y)**2)/(2.*(r*.8)**2))*k;q=BB(y1,x1)[y0:y1,x0:x1]<f
    if m is not None:q&=m[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[q]=np.clip(s[q]*.45+np.array(col)*.62,0,255).astype(np.uint8)
def ring(v,x,y,t,col=AMB,r0=10,r1=34,sp=1.3):
    for j in range(2):
        p=(t*sp+j*.5)%1;r=int(lp(r0,r1,p));cv2.circle(v,(int(x),int(y)),r+1,(20,8,20),3);cv2.circle(v,(int(x),int(y)),r,col,2 if p<.5 else 1)
def blit(im,a,m,x,y):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0:return
    k=m[Y0-y0:Y1-y0,X0-x0:X1-x0];im[Y0:Y1,X0:X1][k]=a[Y0-y0:Y1-y0,X0-x0:X1-x0][k]
# ---------------------------------------------------------------- the irregular pulse: gaps in seconds, about 75 a minute, never fast
_r=np.random.default_rng(12);GAP=[.62,1.08,.70,1.22,.56,.92,.66,1.16,.78,.54,1.10,.84,.60,1.24,.72,.98]*6;BT=np.cumsum([.30]+GAP)
def beat(t,w=.22):
    """0..1 shape of the latest pulse"""
    i=np.searchsorted(BT,t)-1
    if i<0:return 0.
    q=t-BT[i];return math.exp(-q*9)*min(1,q*30+.2)
# ---------------------------------------------------------------- gauges
def panel(v,x,y,w,h,col=(150,150,176)):
    v[max(0,y+3):y+h+4,x+3:x+w+4]=(8,6,14);v[max(0,y-2):max(0,y+h+2),x-2:x+w+2]=INK
    if y+h>0:v[max(0,y-1):y+h+1,x-1:x+w+1]=col;v[max(0,y):y+h,x:x+w]=(16,24,40)
def pulsebox(v,t,t0,x=10,w=122,y1=28,col=HOT,slow=0.):
    y=int(lp(-44,y1,ss(t,t0,t0+.18)));h=36
    if y<-36:return
    panel(v,x,y,w,h)
    if y>0:txt(v,(x+6,y+4),'PULSE',SK,(190,196,220))
    sp=44.;yb=y+h-12;cv2.line(v,(x+4,yb),(x+w-5,yb),(52,60,90),1);
    for b in BT:
        X=x+w-12-(t-b)*sp
        if x+7<X<x+w-6 and b<=t:
            fr=t-b<.16;r=5 if fr else 3;cv2.circle(v,(int(X),yb),r+1,(40,8,20),-1);cv2.circle(v,(int(X),yb),r,(255,236,210) if fr else col,-1)
            if not fr:v[yb-1,int(X)-1]=(255,210,196)
def pouchbox(v,t,t0,k,x=140,w=120,y1=28):
    """ripple meter: k 1 = moving, 0 = still"""
    y=int(lp(-44,y1,ss(t,t0,t0+.18)));h=36
    if y<-36:return
    c=MINT if k>.5 else HOT;panel(v,x,y,w,h,c if k<.5 and int(t*2.2)%2 else (150,150,176))
    if y>0:
        txt(v,(x+6,y+4),'POUCH',SK,(190,196,220));xs=np.arange(x+5,x+44);a=5.5*k
        for j,cc in((2,(24,70,96)),(0,c)):P=np.stack([xs,y+h-12+j+a*np.sin(xs*.42-t*9)*np.sin(xs*.13+1+t*2)],1).round().astype(np.int32);cv2.polylines(v,[P],False,cc,2)
        txt(v,(x+w-5,y+h//2+3),'MOVES' if k>.5 else 'STILL',VT(32),c,'rm')
# ================================================================ courtyard
G=pk('garden');HER=pk('her');CUPS=pk('cup');FAL=pk('falaj');GI=G['im'].copy()
_yy,_xx=np.mgrid[0:H,0:W].astype(float)
WATP=hx('0a3a54 0e5670 15788c 26989e 4cb8b0 86d6c6 c8f0e2 f8fffa')
for _o in HER.values():                          # soften the shadow on her cheek and chin
    _a=_o['im'][:172].astype(float);_l=_a@np.array([.3,.59,.11]);_k=_o['m'][:172]&(_a[...,0]-_a[...,1]>16)&(_a[...,0]>_a[...,2]+16)&(_l>52)&(_l<165);_a[_k]=_a[_k]*.46+np.array([226,164,134])*.54;_o['im'][:172]=_a.astype(np.uint8)
def sky():
    v=np.clip(.18+.80*(_yy/200)+.05*nzf(H,W,(5,22),4),0,.99);a=ramp(v,hx('3a7ab4 5a9ac8 86b8d2 b4d0d0 dcdcc4 f6dcb0 fcd09a'),.9).astype(np.uint8);return a
_sk=sky();_u=~G['m'];GI[_u]=_sk[_u];_lo=_u&(_yy>300);GI[_lo]=(70,38,36)
def water(im,mask,t,flow,X,seed=3,cool=0.):
    """paint moving water: flow 1 = river, 0 = still"""
    x,z=X[...,0],X[...,2]
    if flow:
        s=x*9-t*7.0;v=.42+.20*np.sin(s+2.2*np.sin(z*21)+.9*np.sin(x*17-t*5))*np.cos(z*26+.8*np.sin(s*.7))+.10*np.sin(x*31-t*17+z*40)
        k=np.sin(x*13-t*11+3*np.sin(z*33))*np.sin(z*58+2*np.sin(x*8-t*6));v=v+.42*(k>.86)
    else:v=.30+.05*np.sin(x*9+z*13+.25*t)+.05*np.sin(z*22-.2*t+x*4)+.22*np.clip((z-1.0)*.8,-.4,.6)
    a=ramp(np.clip(v-cool,0,.99),WATP,.9);im[mask]=a[mask]
_gx=G['X'].astype(float);_fx=FAL['X'].astype(float)
def gpx(p):
    from math import cos,sin
    q=(np.asarray(p,float)-G['cam']['c'])@G['cam']['R'].T;s=G['cam']['ppm'];return np.array([q[...,0]*s+W/2,H/2-q[...,1]*s])
CUP0=np.array(HER['up0']['pt'][1]);FLY=gpx([.12,-.915,.16])
_dr=np.random.default_rng(7);DR=[(_dr.uniform(-1,1),_dr.uniform(.5,1.),_dr.uniform(1.4,3.4)) for _ in range(64)]
SHD=(np.hypot((_xx-gpx([-.18,-.915,.03])[0])/62,(_yy-gpx([-.18,-.915,.06])[1])/11)<1)&~G['leaf']
def leafsway(im,t):
    """fronds and leaves shift by whole pixels"""
    return im
_flk=G['leaf']|(np.char.startswith(np.array(G['names']+['']),'frond')[G['pid']]&G['m'])
_fy,_fx2=np.nonzero(_flk)
GB=GI.copy()                                    # what stands behind the leaves
_w=np.isin(np.array(G['names']+[''])[G['pid']],['wall'])&G['m']
_med=cv2.inpaint(GI,(dil(_flk,5)).astype(np.uint8),3,cv2.INPAINT_TELEA);GB[dil(_flk,3)]=_med[dil(_flk,3)]
def garden(t,ts=None,who=None,pour=0.,dry=0.):
    """ts = seconds since the cup slipped (None = in her hand)"""
    im=GB.copy()
    dx=np.round(1.3*np.sin(t*1.7+_fy*.021+_fx2*.013)).astype(int);X=np.clip(_fx2+dx,0,W-1);im[_fy,X]=GI[_fy,_fx2]
    water(im,G['river'],t,1,_gx);water(im,G['pond'],t,0,_gx)
    q=SHD&(BB(H,W)<.55);im[q]=(im[q]*np.array([.55,.5,.72])).astype(np.uint8)
    o=HER[who or 'up0']
    if ts is not None:puddle(im,ts)
    im[o['m']]=o['im'][o['m']];im[dil(o['m'])&~o['m']]=(30,14,34)
    if pour>0:stream(im,t,pour)
    if ts is not None:cupfall(im,ts)
    for i in range(16):                          # dust in the light
        x=(37*i*1.7+t*(5+i%5))%W;y=(61*i+9*math.sin(t*.8+i))%430;im[int(y),int(x)]=(255,246,214)
    return im
def stream(im,t,k):
    x0,y0=CUP0+np.array([13,-2]);x1,y1=gpx([.42,-.38,.12]);n=30
    for j in range(3):
        u=np.linspace(0,k,n);x=x0+(x1-x0)*u*(.92+.05*j);y=y0-6*u+(y1-y0+6)*u**2;P=np.stack([x+j*1.6+.8*np.sin(u*20-t*26+j),y],1).round().astype(np.int32);cv2.polylines(im,[P],False,((26,120,150),(120,214,216),(236,255,250))[j],(5,3,1)[j])
    if k>.95:
        for i in range(9):
            p=(t*2.6+i/9)%1;a=i*2.4;cv2.circle(im,(int(x1+math.cos(a)*16*p),int(y1-14*math.sin(math.pi*p)*(.5+.5*math.sin(i*3)))),1,(210,250,246),-1)
THIT=.40
def cupxy(q):
    if q<THIT:u=q/THIT;return CUP0+np.array([(FLY[0]-CUP0[0])*u,(FLY[1]-8-CUP0[1])*(u*.12+.88*u*u)]),q*30
    s=q-THIT;b=18*abs(math.sin(min(s,.44)/.44*2*math.pi))*math.exp(-s*4.5) if s<.44 else 0;r=ss(s,0,.7);return FLY+np.array([22*r,-7-b]),THIT*30+9*r+1.2*math.sin(s*9)*math.exp(-s*3)
def puddle(im,q):
    s=q-THIT
    if s<0:return
    k=ss(s,0,.5);cx,cy=FLY+np.array([4,3]);a=np.arctan2((_yy-cy)*3.4,_xx-cx);r=np.hypot(_xx-cx,(_yy-cy)*3.4)/(34*(.3+.7*k)*(1+.16*np.sin(a*3+1)+.10*np.sin(a*5)))
    ok=~G['leaf']&(_yy>FLY[1]-16);m=(r<1)&ok;im[m]=(im[m]*np.array([.56,.60,.72])).astype(np.uint8);e=(r<1)&(r>.88)&ok;im[e]=(120,86,96);g=m&(np.abs(_yy-cy+2+.12*(_xx-cx))<1)&(np.abs(_xx-cx+6)<13);im[g]=(226,240,240)
def cupfall(im,q):
    p,i=cupxy(q);a,m=CUPS[int(round(-i))%24]
    if q<THIT:
        for j in range(9):
            w=max(0,q-.02-j*.022)
            if w>0:x,y=cupxy(w)[0];x+=6*math.sin(j*2.3);y-=6+j*3.6;r=max(1,4-j//3);cv2.circle(im,(int(x),int(y)),r+1,(20,80,110),-1);cv2.circle(im,(int(x),int(y)),r,(130,220,222),-1)
    s=q-THIT
    if 0<=s<.55:
        for a_,v_,z in DR:
            x=FLY[0]+a_*210*s;y=FLY[1]-v_*330*s+800*s*s
            if y<FLY[1]+4:r=max(1,int(1+z*(1-1.4*s)));cv2.circle(im,(int(x),int(y)),r+1,(20,84,112),-1);cv2.circle(im,(int(x),int(y)),r,(150,228,226),-1)
    k=dil(m);c=np.zeros(m.shape+(3,),np.uint8);c[:]=(30,8,12);blit(im,c,k,*p);blit(im,a,m,*p)
FACE=pk('face')
_BK=cv2.GaussianBlur(GI,(0,0),7);_q=np.clip(np.round(_BK/255.*9+(BB(H,W)[...,None]-.5)*.9)/9,0,1)*255;BLUR=(_q*np.array([.72,.74,.86])).astype(np.uint8)
def face(t,worry=True):
    im=BLUR.copy();i=(2 if .55<(t%2.4)<1.2 else 0) if worry else 3
    if (t+.9)%2.1<.11:i=1 if worry else 4
    a,m=FACE[i];dy=int(round(1.2*math.sin(t*1.9)))+26;m=np.roll(m,dy,0);a=np.roll(a,dy,0);m[:dy]=False;im[dil(m)&~m]=(26,12,30);im[m]=a[m];return im
# ================================================================ water channel from above
_lr=np.random.default_rng(3);LEAVES=[(_lr.uniform(0,2.4),_lr.uniform(.40,.60),_lr.uniform(.42,.62),_lr.uniform(0,6),i%3) for i in range(13)]
def fpx(p):q=(np.asarray(p,float)-FAL['cam']['c'])@FAL['cam']['R'].T;s=FAL['cam']['ppm'];return np.array([q[...,0]*s+W/2,H/2-q[...,1]*s])
FALI=FAL['im'].copy();FALI[~FAL['m']]=(60,34,34)
def leaf(im,x,y,a,kind,s=1.,mask=None):
    c=[((46,20,10),(196,96,34),(250,176,84)),((10,34,22),(64,150,62),(172,222,110)),((60,8,40),(206,60,132),(252,168,206))][kind];n=12;u=np.linspace(0,1,n);w=np.sin(np.pi*u)**.8*4.6*s;L=15*s;d=np.array([math.cos(a),math.sin(a)*.75]);p=np.array([-d[1],d[0]]);P=np.concatenate([[x,y]+np.outer(u-.5,d)*L+np.outer(w,p),([x,y]+np.outer(u-.5,d)*L-np.outer(w,p))[::-1]]).round().astype(np.int32)
    L_=im.copy();cv2.fillPoly(L_,[P+[3,4]],(8,50,70));cv2.polylines(L_,[P],True,c[0],3);cv2.fillPoly(L_,[P],c[1]);e=(np.array([x,y])+d*L*.42).round().astype(int);b=(np.array([x,y])-d*L*.42).round().astype(int);cv2.line(L_,tuple(int(q) for q in b),tuple(int(q) for q in e),c[2],1)
    if mask is None:im[:]=L_
    else:im[mask]=L_[mask]
def falaj(t):
    im=FALI.copy();r=FAL['river'];p=FAL['pond'];water(im,r,t,1,_fx);water(im,p,t,0,_fx)
    k=(r|p)&~FAL['sh'];im[k]=(im[k]*np.array([.62,.66,.80])).astype(np.uint8)
    for x0,z,v,a,c in LEAVES:x=-1.0+(x0+t*v*2.1)%2.5;q=fpx([x,-.985,z+.02*math.sin(t*5+a)]);leaf(im,q[0],q[1],a+t*2.2,c,1.,r)
    for x,z,a,c in((.33,1.06,.5,2),(.50,.98,2.2,0),(.42,1.17,1.2,1)):q=fpx([x,-.985,z]);leaf(im,q[0],q[1],a+.05*math.sin(t*.6+a),c,1.15,p)
    return im
# ================================================================ wrist
WR=pk('wrist')
WBG=(lambda b:b)(BLUR[:, ::-1].copy())
def wrist(t,press=1.,ex=True):
    im=WBG.copy();h=WR['her'];b=beat(t);im[dil(h['m'])&~h['m']]=(26,12,30);im[h['m']]=h['im'][h['m']];px,py=h['pulse']
    # the artery lights up under the skin with each beat
    d=np.array([.27,-.96]);P=np.array([[px,py]+d*s for s in np.linspace(-62,34,30)]).round().astype(np.int32);q=np.zeros((H,W),np.uint8);cv2.polylines(q,[P],False,1,9);k=(q>0)&h['m']&(BB(H,W)<.30+.55*b);im[k]=np.clip(im[k]*.62+np.array([226,50,56])*.42,0,255).astype(np.uint8)
    if ex:
        e=WR['ex'][0];tp=np.mean(e['tips'],0);off=np.array([px+6,py-4])-tp+np.array([lp(150,0,press),lp(46,0,press)]);off=off+np.array([1.6,-2.2])*b*press;o=off.round().astype(int);m=np.zeros((H,W),bool);a=np.zeros_like(im);X0,Y0=max(0,o[0]),max(0,o[1]);X1,Y1=min(W,W+o[0]),min(H,H+o[1]);m[Y0:Y1,X0:X1]=e['m'][Y0-o[1]:Y1-o[1],X0-o[0]:X1-o[0]];a[Y0:Y1,X0:X1]=e['im'][Y0-o[1]:Y1-o[1],X0-o[0]:X1-o[0]]
        # the sprite ends at its right edge: carry the sleeve on to the border of the picture
        if o[0]<0:
            col=W+o[0]-1;m[:,col:]=m[:,col:col+1]|False;a[:,col:]=a[:,col:col+1]
        sh=np.roll(np.roll(m,7,0),5,1)&h['m']&~m;im[sh]=(im[sh]*.62).astype(np.uint8);im[dil(m)&~m]=(24,10,20);im[m]=a[m]
    return im,(px,py)
