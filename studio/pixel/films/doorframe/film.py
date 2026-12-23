import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/doorframe')
from kit import *
import functools
HERE='/home/claude/px/vid/doorframe/';A_=HERE+'a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
_s=open('/home/claude/px/vid/eyebrow/facea.py').read().split("if __name__")[0].replace("LA='/home/claude/px/vid/eyebrow/assets_local/'","LA=HERE+'assets_local/'").replace("PAL=dict(A=","PAL=dict(C=dict(SK=hx('2c1010 4e2018 743524 9a4c32 b86845 d08860 e2a680 f0c2a0 f8dabe ffeede'),LIP=hx('3a0e14 6a2226 8c3c36 a85448 c07060 d8947e eeb8a2'),IR=hx('1c0e06 3c200e 5c3416 7e4c22 a06a34 c48e52 e0ba86'),BR=hx('08060a 120e10 201a1c 38302e 504642')),A=")
exec(_s.replace('def ld(n)','def ldf(n)').replace('d=ld(n+who)','d=ldf(n+who)'))
C,DUR=cues('doorframe',dict(chart=('but he reads',0,-.12),what=('what isnt',0,-.12),cover=('cover the',0,-.12),world=('thats his world',0,-.10),notic=('and he hasnt',0,-.05),go=('go in',0,-.08),two=('two cables',0,-.08),meet=('and here',0,-.05),half=('and half',0,-.05),wires=('the wires that',0,-.10),carry=('are the ones',0,0),both=('from both',0,-.05),under=('just underneath',0,-.12),size=('the size',0,-.05),pit=('the pituitary',0,-.05),him=('in him',0,-.10),push=('it pushes',0,-.08),above=('and right',0,-.10),edges=('the edges',0,-.08),left=('left and',0,-.05),right=('right',1,-.05),newg=('new glasses',0,-.12),they=('they sharpen',0,-.05),mid=('his middle',0,-.05),sit=('sit in',0,-.12),wig=('wiggle a',0,-.05),out=('out at',0,-.05),does=('does he',0,-.08),bothg=('both outer',0,-.12),scan=('scan the',0,-.12),prol=('and check',0,-.10),one=('because one',0,-.10),shr=('shrink with',0,-.05),fade=('if his',0,-.10),call=('call the',0,-.10),now=('now he',0,-.12)),tail=.85)
if '-c' in sys.argv:print(C,DUR)
BBv=np.tile(B8,(VH//8+1,VW//8+1))[:VH,:VW]
ORG=(255,158,40);ORL=(255,232,150);ORD=(120,56,16);CYN=(64,206,226);CYL=(206,252,255);CYD=(14,84,112);DEAD=(74,62,78);DEADL=(112,98,114)
def cam(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32)
    v=cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);return v,(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def pal_im(v,p,b=BBv):p=np.asarray(p);return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)].astype(np.uint8)
def paste(v,d,x,y,sc=1.,rot=0.,al=None):return put(v,d['im'],d['m'],x,y,sc,rot,al)
def dimm(v,k):v[:]=(v*k).astype(np.uint8)
# ================================================================ his hallway from outside
HALL=ld('hall');SEQ={k:ld(k) for k in('hook','last')}
_bg=HALL['bg'];_fr=HALL['fr'];_oy=np.indices((520,300))
def hallw(n,t,jolt=0):
    L=SEQ[n];i=min(len(L)-1,int(t*15));sl,a,m,z=L[i];fz=np.roll(_fr['z'],jolt,1) if jolt else _fr['z'];fi=np.roll(_fr['im'],jolt,1) if jolt else _fr['im'];fm=np.roll(_fr['m'],jolt,1) if jolt else _fr['m']
    im=_bg['im'].copy();Z=_bg['z'].copy();k=fm&(fz>Z);im[k]=fi[k];Z[k]=fz[k];k=m&(z>Z[sl]);r=im[sl];r[k]=a[k]
    # light from the window crawls on the floor and dust hangs in it
    q=np.random.default_rng(8)
    for j in range(26):
        x=(q.uniform(60,250)+6*math.sin(t*.7+j))%300;y=(q.uniform(60,400)-t*q.uniform(3,9))%430
        if _bg['z'][int(y),int(x)]<-1:im[int(y),int(x)]=(214,226,250)
    return im
HIT=(66,150)
def burst(v,p,q,n=11,R=46):
    if not 0<=q<.42:return
    for i in range(n):
        a=6.283*i/n+.3;r0=8+R*ss(q,0,.22);r1=r0+18*(1-ss(q,.06,.40))*(1+.5*(i%2));A=(int(p[0]+r0*math.cos(a)),int(p[1]+r0*math.sin(a)));B=(int(p[0]+r1*math.cos(a)),int(p[1]+r1*math.sin(a)));cv2.line(v,A,B,(40,10,20),4);cv2.line(v,A,B,(255,240,170) if i%2 else (255,120,60),2)
    r=np.random.default_rng(4)
    for i in range(24):
        a=r.uniform(0,6.28);s=r.uniform(20,120);x=int(p[0]+math.cos(a)*s*q*2);y=int(p[1]+math.sin(a)*s*q*2+160*q*q)
        if 0<x<VW-2 and 0<y<VH-2:v[y:y+2,x:x+2]=(255,250,236)
# ================================================================ through his eyes: a corridor, ray by ray
APR=hx('2a1014 4e2018 78381e a2562a c47436 dc9250 ecae70 f6c792 fbdcb2 feedd2');TEA=hx('04141c 08262e 0e3a44 16505c 206a74 34868c 52a2a2 7abeb8 a6d8ce ceece2');IVR=hx('2a2024 4a3a38 6c5646 8e745e ae9478 c8b096 dac8b0 e8dac8 f4ecde fffaf0');TRC=hx('1c0c10 3c1818 5e2a20 82402c a0563a b86e4c cc8864 dea482 ecc0a4 f6dcc8');INDG=hx('080a26 0e123c 161c56 202a74 2c3c92 3c52ae 5470c4 7692d6 9eb6e6 c6d8f4');NIG=hx('06050c 08070f 0b0913 0e0c18')
_py,_px=np.mgrid[0:VH,0:VW].astype(np.float32);_dx=(_px-134.5)/230.;_dy=-(_py-208)/230.;GAP=3.4;HW,HT,CX=.46,2.08,1.12
_nz=noise(256,256,5,3);_nf=noise(256,256,1.2,4);_nn=lambda a,b,k,N=_nz:N[(b*k).astype(int)&255,(a*k).astype(int)&255]
def pov(z0,sway=0.,board=None,bob=0.,lead=0.):
    """camera at height 1.62 walking down +z. returns rgb; board=callable to paint something at the end"""
    ey=1.62+bob;t=np.full((VH,VW),1e3,np.float32);dx,dy=_dx+lead,_dy;im=np.zeros((VH,VW,3),np.uint8);adx=np.maximum(np.abs(dx),1e-4);tw=(CX-np.sign(dx)*sway)/adx;tf=np.where(dy<0,ey/np.maximum(-dy,1e-4),1e3);tc=np.where(dy>0,(2.66-ey)/np.maximum(dy,1e-4),1e3);t=np.minimum(np.minimum(tw,tf),tc);mat=np.where(t==tw,0,np.where(t==tf,1,2))
    for k in range(int(z0//GAP),int(z0//GAP)+4):
        for zz,mm in((k*GAP+GAP-.0,3),(k*GAP+GAP+.16,5)):
            tt=zz-z0
            if tt<.05:continue
            x=sway+dx*tt;y=ey+dy*tt;op=(np.abs(x)<HW)&(y<HT)&(y>0);fr=(np.abs(x)<HW+.13)&(y<HT+.13)&(y>0)&~op;k_=(tt<t)&~op&(np.abs(x)<=CX)&(y>=0)&(y<=2.66)
            if mm==5:k_&=(np.abs(x)<HW+.13)&(y<HT+.13)
            t=np.where(k_,tt,t);mat=np.where(k_,np.where(fr,4 if mm==3 else 5,3),mat)
        # end of the corridor
    end=10.2;ke=t>end;t=np.where(ke,end,t);mat=np.where(ke,6,mat);x=sway+dx*t;y=ey+dy*t;z=z0+t;fog=np.exp(-t*.075);lum=np.zeros((VH,VW),np.float32)
    # walls (side and cross)
    k=(mat==0)|(mat==3);u=np.where(mat==0,z,x);da=y<.96;l=(.58+.05*_nn(u,y,60)+.03*_nn(u,y,170,_nf)+.10*(y/2.6))*np.where(mat==0,np.where(dx<0,.80,1.04),.90);lp_=np.exp(-((z%GAP-GAP/2)**2)/1.2)*.16*(y>1.2);v=(l+lp_)*(.42+.62*fog);a=pal_im(v,APR);im[k]=a[k]
    tu,tv=u/.16,y/.16;fu,fv=np.abs(tu-np.round(tu)),np.abs(tv-np.round(tv));dia=fu+fv;vt=(.60*np.where(mat==0,np.where(dx<0,.80,1.05),.92)+.03*_nn(u,y,90))*(.45+.6*fog);a=pal_im(vt,TEA);a2=pal_im(vt+.22,IVR);a3=pal_im(vt,INDG);kk=k&da;im[kk]=a[kk];q=kk&(dia<.30);im[q]=a2[q];q=kk&(dia<.13)|(kk&(dia>.86));im[q]=a3[q];q=kk&(np.minimum(fu,fv)<np.clip(.02+t*.006,0,.07));im[q]=(im[q]*.55).astype(np.uint8);q=k&(np.abs(y-.985)<.028);a=pal_im(vt+.25,IVR);im[q]=a[q]
    # pictures on the side walls
    zc=(z-.9)%GAP;q=(mat==0)&(np.abs(zc-.75)<.34)&(np.abs(y-1.62)<.27);a=pal_im(vt+.2,INDG);im[q]=a[q];q=(mat==0)&(np.abs(zc-.75)<.28)&(np.abs(y-1.62)<.21);a=pal_im(.45+.35*np.sin(zc*14)*np.sin(y*17)+.1*fog,hx('16505c 34868c e6a03c f4d68c fbf0d0'));im[q]=a[q]
    # floor stars, ceiling
    k=mat==1;tu,tv=x/.36,z/.36;fu,fv=np.abs(tu-np.round(tu)),np.abs(tv-np.round(tv));st=np.minimum(np.maximum(fu,fv),(fu+fv)*.72);vf=(.56+.04*_nn(x,z,70)+.20*np.exp(-((z%GAP-GAP/2)**2)/.9)*np.exp(-x*x*2))*(.40+.65*fog);a=pal_im(vf,TRC);im[k]=a[k];q=k&(st<.27);a=pal_im(vf+.18,IVR);im[q]=a[q];q=k&(st<.16);a=pal_im(vf,INDG);im[q]=a[q];q=k&((np.abs(fu-.5)<.02+t*.004)|(np.abs(fv-.5)<.02+t*.004));im[q]=(im[q]*.62).astype(np.uint8)
    k=mat==2;a=pal_im((.50+.03*_nn(x,z,60)+.30*np.exp(-((z%GAP-GAP/2)**2+x*x)/.25))*(.4+.7*fog),IVR);im[k]=a[k];q=k&(np.hypot(x,z%GAP-GAP/2)<.20);im[q]=(255,248,214)
    # frames
    k=mat==4;ex=np.where(np.abs(x)>HW,np.abs(x)-HW,y-HT);a=pal_im((.74+.14*np.sin(ex*48)*1.-.12*(x>0)+.03*_nn(x,y,90))*(.40+.66*fog),IVR);im[k]=a[k];q=k&((ex<.010+t*.003)|(ex>.12-t*.003));im[q]=(im[q]*.45).astype(np.uint8);k=mat==5;a=pal_im((.40+.02*_nn(x,y,90))*(.45+.6*fog),IVR);im[k]=a[k]
    k=mat==6;a=pal_im(.30+.55*np.clip(y/2.4,0,1),hx('f4c878 f8dc9c f6ecc8 d8eef0 a8dcf0 7cc4ea'));im[k]=a[k]
    if board:board(im,z0,sway,ey,lead)
    return im
def edges(v,dark,w=62,soft=20,t=0.,tone=None):
    """both outer sides of the picture go: dark 0..1"""
    if dark<=0:return
    lim=lp(150,w,dark);d=np.abs(_px-134.5)-lim-3*np.sin(_py*.045+t*1.3);k=(d/soft+.5)>(BBv+.5);n=pal_im(.25+.18*_nn(_px+t*9,_py,.6)+.0*_px,NIG);v[k]=n[k]
def ghostframe(v,z0,z1,sway=0.,ey=1.62,a=1.,col=(120,200,230),only=62):
    """dashed outline of the frame he cannot see"""
    tt=z1-z0
    if tt<.2:return
    P=[(-HW-.13,0),(-HW-.13,HT+.13),(HW+.13,HT+.13),(HW+.13,0)];Q=[(134.5+230*(x-sway)/tt,208-230*(y-ey)/tt) for x,y in P]
    for (x0,y0),(x1,y1) in zip(Q,Q[1:]):
        L=max(1,int(math.hypot(x1-x0,y1-y0)))
        for i in range(0,L,2):
            x,y=int(x0+(x1-x0)*i/L),int(y0+(y1-y0)*i/L)
            if 1<x<VW-2 and 1<y<VH-2 and abs(x-134.5)>only and (i//7)%2==0:v[y-1:y+1,x-1:x+1]=col
# ================================================================ the wires
XF=np.array([-1.,1,1])
NER=[(.0331,.8100,.0742),(.0305,.8103,.0665),(.0222,.8125,.0520),(.0128,.8145,.0400),(.0062,.8153,.0325),(.0040,.8155,.0290)];TRA=[(.0036,.8158,.0265),(.0068,.8166,.0205),(.0118,.8176,.0140),(.0180,.8188,.0060),(.0218,.8195,-.0030)]
def cr(P,n=60):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(d/d[-1],P)(np.linspace(0,1,n))
EC_=np.array([.0365,.8103,.0825])
def fib(cross,s,j):
    """one wire, for his LEFT eye when s=1 (x is his left). cross=1: from the INNER half of the retina, over to the other side; 0: from the OUTER half, stays"""
    o=(.24,.56,.88)[j];N=cr(NER,60);T=np.gradient(N,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);med=np.stack([T[:,2],0*T[:,0],-T[:,0]],1);med*=-np.sign(med[:,:1]);r=np.interp(np.linspace(0,1,60),[0,.1,.8,1],[.0011,.0020,.0023,.0025])
    ph0=np.radians((-98,-80,-60)[j] if cross else (98,72,44)[j]);ph=np.linspace(ph0,np.radians(-21),16);R=.0104 if cross else .0097;ret=np.stack([EC_[0]+R*np.sin(ph),np.full(16,EC_[1]),EC_[2]-R*np.cos(ph)],1);n=N+(1 if cross else -1)*med*(r*o)[:,None];n[:,1]+=r*.7;n=n[5:]
    Q=cr(TRA,40);T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);lat=np.stack([-T[:,2],0*T[:,0],T[:,0]],1);lat*=np.sign(lat[:,:1]);r=np.interp(np.linspace(0,1,40),[0,.2,1],[.0024,.0021,.0016])
    if cross:
        q=Q-lat*(r*(.24,.56,.88)[2-j])[:,None];q[:,1]+=r*.6;q=q*XF;a=n[n[:,2]>.0345];b=q[q[:,2]<.0195];zc=(.0266,.0282,.0299)[j];m=np.array([[0.,.8176,zc]]);K=np.concatenate([a[::4],m,b[::4]]);c=cr(K,110)
    else:
        q=Q+lat*(r*o)[:,None];q[:,1]+=r*.6;a=n[n[:,2]>.0355];b=q[q[:,2]<.0185];m=np.array([[.0040+.0011*j,.8172,.0275]]);K=np.concatenate([a[::4],m,b[::4]]);c=cr(K,110)
    p=np.concatenate([ret[:-1],c]);p=p if s>0 else p*XF;return p
FIB={(c,s,j):fib(c,s,j) for c in(0,1) for s in(1,-1) for j in range(3)}
def liftf(p,h):q=p.copy();q[:,1]+=h*np.exp(-(np.abs(p[:,0])/.0105)**2.6-(np.abs(p[:,2]-.0275)/.0115)**2.4);return q
def prj(view,p):q=(p-view['c'])@view['R'].T;return np.stack([q[:,0]*view['s']+view['w']/2,view['h']/2-q[:,1]*view['s']],1)
def wires(im,view,t,cross_on=1.,un_on=1.,dead=0.,wd=2,lift=0.,pulse=1.,sel=(0,1,2),speed=.55,reveal=1.,tail0=0):
    """draw all wires. dead 0..1: the crossing ones stop at the crossing"""
    for c in(0,1):
        on=cross_on if c else un_on
        if on<=0:continue
        for s in(1,-1):
            for j in sel:
                p=FIB[c,s,j];p=liftf(p,lift) if lift else p;q=np.round(prj(view,p)).astype(np.int32)[tail0:];n=len(q);e=max(2,int(n*reveal));q=q[:e]
                col,li,dk=(ORG,ORL,ORD) if c else (CYN,CYL,CYD)
                cv2.polylines(im,[q],False,(18,8,20),wd+2);iz=int(np.argmin(np.abs(p[tail0:,0])+(p[tail0:,2]>.034)*1+(p[tail0:,2]<.02)*1)) if c else n
                if c and dead>0:
                    k=max(2,int(lp(iz+2,iz-9,dead)));fl=dead<1 and (int(t*22+j)%2)
                    cv2.polylines(im,[q],False,col if fl else DEAD,wd);cv2.polylines(im,[q[:k]],False,lp(np.array(col),np.array((150,84,44)),dead).astype(int).tolist(),wd)
                    if wd>2:cv2.polylines(im,[q-[0,1]],False,DEADL,1)
                else:
                    cc=col if on>=1 else tuple(int(a) for a in lp(np.array((70,60,74)),np.array(col),on));cv2.polylines(im,[q],False,cc,wd)
                    if wd>2:cv2.polylines(im,[q-[0,1]],False,tuple(int(a*.6+b*.4) for a,b in zip(cc,li)),1)
                if pulse:
                    for i in range(3):
                        u=(t*speed+i/3+j*.11+(.05 if s>0 else 0))%1;m=int(u*(n-1))
                        if m>=e:continue
                        if c and dead>.3 and m>iz-6:
                            if m<iz+6:x,y=q[min(m,iz-6)];cv2.circle(im,(int(x),int(y)),wd+1,(150,60,40),1)
                            continue
                        a=q[max(0,m-4):m+1]
                        if len(a)>1:cv2.polylines(im,[a],False,li,wd)
                        cv2.circle(im,tuple(int(v) for v in q[m]),wd,(255,255,255),-1)
TOP=ld('top');BGT=bgd('070510 0d0a1c 161230 221a46 32265e',3,glow=(150,250,110))
def layer(im,d,al=None,k=1.):
    m=d['m'] if al is None else d['m']&(BM[:520,:300]<al)
    im[m]=d['im'][m] if k==1 else (d['im'][m]*k).astype(np.uint8)
def _mk(n):
    im=BGT.copy();layer(im,TOP[n+'_base'],k=.62);d=TOP[n+'_wir'];sh_=np.roll(np.roll(d['m'],5,0),4,1);im[sh_]=(im[sh_]*.55).astype(np.uint8);im2=im.copy();layer(im2,TOP[n+'_gl'],k=.8);w=im2.copy();layer(w,d);o=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;w[o&~d['m']]=(20,8,18);layer(w,TOP[n+'_eye']);return w
MAP,CLO=_mk('top'),_mk('clo');VT_,VC_=TOP['top_wir']['view'],TOP['clo_wir']['view']
def rim(im,view,k=1.):
    """colour the two halves of each retina: inner = orange, outer = blue"""
    for s in(1,-1):
        for a,b,col in((-100,-2,ORG),(2,100,CYN)):
            ph=np.radians(np.linspace(a,b,26));R=.0111;p=np.stack([(EC_[0]+R*np.sin(ph))*s,np.full(26,.8103),EC_[2]-R*np.cos(ph)],1);q=np.round(prj(view,p)).astype(np.int32);n=max(2,int(26*k));q=q[::-1][:n] if a<0 else q[:n];cv2.polylines(im,[q],False,(18,8,20),5);cv2.polylines(im,[q],False,col,3)
def beam(im,view,t,s,side,k,col,li):
    """light from the outer (side=1) or inner (side=-1) view, through the pupil, onto the opposite half of the retina"""
    pu=np.array([.0368,.8103,.0905]);d=np.array([side*math.sin(math.radians(50)),0,math.cos(math.radians(50))]);src=pu+d*.052;o=pu-EC_;dd=-d;b=o@dd;tt=-b+math.sqrt(b*b-(o@o)+.0108**2);hit=pu+dd*tt
    f=lambda p:prj(view,(p*np.array([s,1,1]))[None])[0]
    A,B,H=f(src),f(pu),f(hit)
    n=np.array([-(B-A)[1],(B-A)[0]]);n/=np.linalg.norm(n)+1e-9;w0=11*k;pg=np.array([A+n*w0,A-n*w0,B-n*1.5,B+n*1.5]);msk=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(msk,[pg.astype(np.int32)],1);h2=np.array([B+n*1.5,B-n*1.5,H-n*4,H+n*4]);cv2.fillPoly(msk,[h2.astype(np.int32)],1);m=(msk>0)&(BM[:im.shape[0],:im.shape[1]]<.55*k);im[m]=np.clip(im[m]*.35+np.array(col)*.75,0,255).astype(np.uint8)
    for i in range(5):
        u=(t*1.1+i/5)%1;p=A+(B-A)*u/.72 if u<.72 else B+(H-B)*(u-.72)/.28;cv2.circle(im,(int(p[0]),int(p[1])),2,li,-1);im[int(cl(p[1],0,im.shape[0]-1)),int(cl(p[0],0,im.shape[1]-1))]=(255,255,255)
    cv2.circle(im,(int(H[0]),int(H[1])),4+int(2*math.sin(t*9)),li,1);return A
# ================================================================ fields chart
def disc(v,cx,cy,r,s,dark,t,big):
    """one eye's view as HE sees it. s=-1 left eye (outer side = left), +1 right eye"""
    y0,y1,x0,x1=cy-r-2,cy+r+3,cx-r-2,cx+r+3;Y,X=np.mgrid[y0:y1,x0:x1];D=np.hypot(X-cx,Y-cy);R=v[y0:y1,x0:x1];b=BBv[y0:y1,x0:x1]+.5;ins=D<r;R[D<r+2.2]=(16,14,24);R[ins]=(250,244,226)
    if big:
        g=ins&((np.abs(D%(r/3.)-0)<.8)|(np.abs((X-cx))<.6)|(np.abs((Y-cy))<.6));R[g]=(196,186,176)
        dt=ins&((X-cx)%9==4)&((Y-cy)%9==4);R[dt]=(120,140,160)
    # the outer half goes, from the rim to the middle line
    o=(X-cx)*s;k=ins&(o>.5)&(o>r*(1-dark)-r*.10*(b-.5)*(dark<1));R[k]=np.where(((X+Y)%5==0)[...,None],np.array([44,36,58]),np.array([20,16,30]))[k];
    cv2.line(v,(cx-3,cy),(cx+3,cy),(220,40,50),1);cv2.line(v,(cx,cy-3),(cx,cy+3),(220,40,50),1)
def chart(v,cx,cy,r,dl,dr,t,big=True,gap=None,names=True):
    g=gap or r+8
    if big:
        x0,x1,y0,y1=cx-g-r-12,cx+g+r+12,cy-r-26,cy+r+12;v[y0+4:y1+4,x0+4:x1+4]=(8,6,14);v[y0-2:y1+2,x0-2:x1+2]=(14,14,24);v[y0:y1,x0:x1]=(24,40,52);v[y0:y0+2,x0:x1]=(90,214,200)
        txt(v,(cx-g,y0+11),'LEFT EYE',SK,(170,226,222),'mm');txt(v,(cx+g,y0+11),'RIGHT EYE',SK,(170,226,222),'mm')
    disc(v,cx-g,cy,r,-1,dl,t,big);disc(v,cx+g,cy,r,1,dr,t,big)
def hud(v,dl,dr,t,x=135,y=44):
    w,h=112,56;x0,y0=x-w//2,y-h//2;v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,6,10);v[y0-1:y0+h+1,x0-1:x0+w+1]=(10,10,16);v[y0:y0+h,x0:x0+w]=(16,30,40);v[y0:y0+2,x0:x0+w]=(224,60,70) if dl>.5 else (90,214,200)
    txt(v,(x,y0+8),'WHAT HE SEES',SK,(150,200,204),'mm');chart(v,x,y+7,17,dl,dr,t,big=False,gap=25)
# ================================================================ eye chart board
def board(v,x,y,sc,hi=None,tick=0,blur=0):
    rows=(('E',96),('F P',64),('T O Z',48),('L P E D',32),('P E C F D',32));w,h=int(150*sc),int(236*sc);I=np.zeros((236,150,3),np.uint8);I[:]=np.where((BM[:236,:150]>.5)[...,None],np.array([250,246,232]),np.array([242,236,216]));yy=10;Y_=[]
    for s,z in rows:
        q=(z*.62);txt(I,(68,int(yy+q*.55)),s,VT(z),(20,18,28),'mm');Y_.append(int(yy+q*1.05));yy+=q+12
    for i in range(tick):cv2.line(I,(12,Y_[i]),(138,Y_[i]),(20,150,110),2);cv2.polylines(I,[np.array([(131,Y_[i]-13),(135,Y_[i]-8),(144,Y_[i]-19)],np.int32)],False,(20,150,110),3)
    J=cv2.resize(I,(w,h),interpolation=0);x0,y0=int(x-w/2),int(y-h/2);f=max(2,int(5*sc));v[max(0,y0-f+4):y0+h+f+4,max(0,x0-f+4):x0+w+f+4]=(v[max(0,y0-f+4):y0+h+f+4,max(0,x0-f+4):x0+w+f+4]*.5).astype(np.uint8);v[max(0,y0-f):y0+h+f,max(0,x0-f):x0+w+f]=(30,38,96);a=max(0,-y0);v[max(0,y0):y0+h,x0:x0+w]=J[a:a+v[max(0,y0):y0+h].shape[0]]
# ================================================================ sections
SG={k:ld('sg_'+k) for k in('far','mid','near','far_mri')};PROF=ld('prof')
for S_ in SG.values():
    for f in S_['F']:f['yx']=np.nonzero(np.unpackbits(f['fl'],count=S_['h']*S_['w']).reshape(S_['h'],S_['w']));f['e']=f['fd'][f['yx']]
CLR=hx('08183e 0e3476 1a5cae 38a0e0 8adcff e2fbff')
def sect(n,g,t):
    S_=SG[n];f=S_['F'][int(round(cl(g)*12))];im=f['im'].copy()
    if 'mri' in n:return im
    ys,xs=f['yx'];a=_nz[(ys-int(t*7))&255,xs&255];b=_nf[(ys-int(t*12))&255,(xs+int(t*4))&255];v=.46+.10*a+.06*b-.20*f['e'];i=np.clip((np.clip(v,0,.99)*6+BM[ys%520,xs%300]*.8-.4).astype(int),0,5);im[ys,xs]=CLR[i];return im
def spx(n,z,y):S_=SG[n];return ((z-S_['z0'])*S_['S']-.5,(S_['yt']-y)*S_['S']-.5)
_gl=PROF['im'].mean(-1)/255.;_gp=pal_im(_gl[:480,:270]*0,hx('000000 000000'));PG=np.zeros((520,300,3),np.uint8);_c=hx('0a1c34 123252 1c4c74 2c6c98 4c94bc 86c4de');PG[:]=_c[np.clip(np.floor(_gl*6.2+(BM[:520,:300]-.5)*.8),0,5).astype(int)]
_ol=cv2.dilate(PROF['m'].astype(np.uint8),np.ones((3,3)))>0;_ol&=~PROF['m']
def headsec(g,t):
    """whole head: glass profile around the real section"""
    im=sect('far',g,t);S_=SG['far'];L=_LF;out=~L&PROF['m'];im[out]=PG[out];im[_ol&~L]=(130,216,240);return im
_sf=ld('sag_far');_LF=(_sf['cav']|_sf['can']|_sf['bone']|_sf['vb']|_sf['sp']|((_sf['ds']<.0152)&(_sf['Y']>.79)));del _sf
_yy,_xx=np.mgrid[0:520,0:300];_LF=_LF&~((~PROF['m'])&False)
def dots(im,n,g,t,dead,p=1.):
    """crossing wires cut end-on inside the crossing"""
    f=SG[n]['F'][int(round(cl(g)*12))];s=SG[n]['S'];r=max(1,int(.00062*s))
    for i in range(7):
        u=i/6;z=.0236+.0088*u;y=.8176-.0046*u+(.00055 if i%2 else -.00055);
        wz=f['lf']*math.exp(-(abs(z-.0272)/.0115)**2.2);tp=.8135+.0085*(lambda k:k*k*(3-2*k))(f['g']);Y0=y
        for _ in range(12):y=.5*y+.5*(Y0+wz*math.exp(-max(0,y-tp)/.012)*ss(y,.806,.8125+.003*f['g']))
        x_,y_=spx(n,z,y);c=ORG if dead<=0 or (dead<1 and int(t*20+i)%2) else DEAD
        cv2.circle(im,(int(x_),int(y_)),r+1,(40,12,10),-1);cv2.circle(im,(int(x_),int(y_)),r,c,-1);cv2.circle(im,(int(x_)-r//3,int(y_)-r//3),max(1,r//3),(255,244,200) if c==ORG else DEADL,-1)
OB=ld('obl')['F'];VO=OB[0]['view'];BGO=bgd('07060f 0e0b1f 181436 261d50 382b6c',7,glow=(120,210,90))
def obl(g,t,dead=0.,wd=3):
    i=int(round(cl(g)*12));f=OB[i];im=BGO.copy();k=f['m'];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,6,16);im[k]=f['im'][k];nm=f['names'];wl=np.isin(f['pid'],[nm.index(x) for x in nm if x=='wl'])&k
    im[wl]=(im[wl]*np.array([.80,.72,.74])).astype(np.uint8);w=im.copy();g_=i/12;h=.0078*(lambda q:q*q*(3-2*q))(cl((g_-.18)/.82));wires(w,VO,t,1,1,dead,wd,h,tail0=16);m=cv2.dilate(wl.astype(np.uint8),np.ones((3,3)))>0;im[m]=w[m];return im
# ================================================================ face, props
MANH=Man('head','C');MANE=Man('eyes','C');PR=ld('prop');FLY=ld('fly')
@functools.lru_cache(4)
def clinic(seed):
    im=np.zeros((VH,VW,3),np.uint8);n=_nn(_px,_py,.5);im[:]=pal_im(.46+.05*n+.16*np.exp(-((_px-60)**2+(_py-90)**2)/9000.),hx('0c2226 123438 1a4a4c 246260 347c76 4c968c 74b2a4'));return im
def facev(t,sc=1.,cy=230,gaze=(0,0),blink=False,worry=.3,brow=(.05,.05),bg=None,cx=135):
    f=MANH;o=.08 if blink else .95;a=f.face(open=(o,o),gaze=gaze,brow=brow,worry=worry);v=(clinic(0) if bg is None else bg).copy();c=np.zeros((520,420,3),np.uint8);A=np.float32([[sc,0,cx-210*sc],[0,sc,cy-230*sc]]);aa=cv2.warpAffine(a,A,(VW,VH),flags=0);m=cv2.warpAffine(f.m.astype(np.uint8),A,(VW,VH),flags=0)>0;s_=np.roll(m,(6,8),(0,1));s_[:7]=False;v[s_]=(v[s_]*.6).astype(np.uint8);v[m]=aa[m]
    def P(x,y):q=f.px(x,y);return int(q[0]*sc+cx-210*sc),int(q[1]*sc+cy-230*sc)
    return v,P
def finger(v,x,y,t,flip,sc=1.,wig=1.,tint=None):
    k=(.5-.5*math.cos(t*13))*wig;d=PR['fing'][int(round(k*5))];im,m=d['im'],d['m']
    if flip:im,m=im[:,::-1],m[:,::-1]
    put(v,im,m,x,y,sc,(4 if flip else -4)+3*math.sin(t*6.5)*wig)
blk=lambda t,a:any(0<=t-b<.12 for b in a)
def eyecard(v,P,s,k):
    """a black card slides in from the side and covers the outer half of one eye"""
    cx,cy=P(36.5*s,808.5);w,h=86,150;x0=int(lp(cx+s*150,cx+s*(w/2),k)-w/2);y0=cy-70;a,b=max(0,x0),min(VW,x0+w)
    if b<=a:return
    if k>0:q=slice(max(0,a+4),min(VW,b+4));v[y0+5:y0+h+5,q]=(v[y0+5:y0+h+5,q]*.55).astype(np.uint8)
    c=pal_im(.35+.10*_nn(_px,_py,2.,_nf)+.25*((_px-x0)/w<.06)+.18*((_py-y0)/h<.03),hx('0c0b14 14121e 1e1b2c 2c2840 403a58'));v[y0:y0+h,a:b]=c[y0:y0+h,a:b];cv2.rectangle(v,(x0,y0),(x0+w-1,y0+h-1),(4,4,8),2)
def specs(v,y,k=1.):
    """a pair of glasses held in front of the view"""
    for s in(-1,1):
        cx=135+s*66;cv2.ellipse(v,(cx,y),(58,47),0,0,360,(16,10,16),9);cv2.ellipse(v,(cx,y),(58,47),0,0,360,(196,136,52),5);cv2.ellipse(v,(cx-1,y-1),(58,47),0,190,280,(255,226,150),2);cv2.line(v,(cx-26,y-22),(cx-10,y-34),(236,250,255),2);cv2.line(v,(cx-20,y-14),(cx-2,y-28),(236,250,255),1)
    cv2.ellipse(v,(135,y-8),(10,8),0,180,360,(16,10,16),8);cv2.ellipse(v,(135,y-8),(10,8),0,180,360,(196,136,52),4)
def tickm(v,x,y,s=1.):
    p=np.array([(-12,0),(-3,9),(14,-11)])*s+np.array([x,y]);cv2.polylines(v,[p.astype(np.int32)],False,(8,30,24),9);cv2.polylines(v,[p.astype(np.int32)],False,(70,230,160),5)
def crossed(z,gz):return z
def frame(t):
    c=C;ptr=None
    if t<c['chart']:
        q=t-.30;im=hallw('hook',t,int(round(4*math.exp(-q*9)*math.sin(q*60))) if q>0 else 0);dx,dy=shake(q,9);k=ss(t,.0,.32);cx,cy,z=lp(118,112,k),lp(180,168,k),lp(1.12,1.34,k)-.10*ss(t,.7,1.7);v,p=cam(im,cx+dx,cy+dy,z);burst(v,p(*HIT),q)
        if 0<=q<.034:v[:]=255-(255-v)//2
        LB(v,t,.12,c['chart']+.02,'3RD DOOR FRAME','THIS WEEK',None,RED)
    elif t<c['what']:
        q=t-c['chart'];v=clinic(0).copy();k=1+int(min(4,q/.27));board(v,135,190+int(1.5*math.sin(t*2)),1.42+.05*q,tick=k)
        m=int((q*30))%60;yy=int(74+min(4,q/.27)*52);
        LB(v,t,c['chart']+.05,c['what']-.02,'HE READS THE','WHOLE EYE CHART',None,GRN)
    elif t<c['cover']:
        q=t-c['what'];z=.35+q*1.55;v=pov(z,.10*math.sin(q*4),bob=.02*math.sin(q*12));edges(v,ss(t,c['what']+.05,c['what']+.75),t=t)
        if q>.7:ghostframe(v,z,GAP,.10*math.sin(q*4),a=1)
        LB(v,t,c['what']+.06,c['cover'],"WHAT ISN'T",'HE SEEING?',None,RED)
    elif t<c['world']:
        q=t-c['cover'];v,P=facev(t,1.02+.04*q,232,blink=blk(t,(c['cover']+1.35,)),worry=.2);k=ss(t,c['cover']+.25,c['cover']+.85);eyecard(v,P,-1,k);eyecard(v,P,1,k)
        if k>=1:
            for s in(-1,1):x,y=P(36.5*s,808.5);cv2.line(v,(x,y-26),(x,y+26),(255,226,90),1)
        LB(v,t,c['cover']+.05,c['world']-.02,'COVER THE OUTER','EDGE OF EACH EYE',None,RED)
    elif t<c['go']:
        q=t-c['world'];z=1.9+q*1.5;sw=.12*math.sin(q*3);v=pov(z,sw,bob=.02*math.sin(q*11));edges(v,1,t=t);ghostframe(v,z,2*GAP,sw)
        zz=z if z<GAP else z
        LB(v,t,c['world']+.05,c['notic']-.02,"THAT'S HIS",'WORLD',None,RED);LB(v,t,c['notic']+.02,c['go']-.02,"AND HE HASN'T",'NOTICED',None,GOLD)
    elif t<c['two']+.02:
        q=(t-c['go'])/(c['two']-c['go']);f=FLY[int(cl(ss(q,.12,1.))*15)];im=BGT.copy();sk=1-ss(q,.0,.30);b=1-ss(q,.55,1.)
        if f['s'] and sk>0:layer(im,f['s'],sk)
        if f['b'] and q>.02:layer(im,f['b'],b*(1-.0*sk) if sk<=0 else min(b,1-sk+.02))
        w=f['w'];layer(im,w) if q>.12 else layer(im,w,ss(q,.0,.12));
        if q>.75:
            k=ss(q,.75,1.);m=BM[:520,:300]<k;im[m]=MAP[m]
        v,p=cam(im,150,lp(250,215,ss(q,.3,1)),lp(1.12,1.0,ss(q,.3,1)));LB(v,t,c['go']+.05,c['two']-.0,'GO IN BEHIND','THE EYES',None,GRN)
    elif t<c['half']-.0:
        q=t-c['two'];im=MAP.copy();rv=ss(t,c['two']+.1,c['two']+1.4);wires(im,VT_,t,.0,.0)
        W=im
        for s in(1,-1):
            for cc in(0,1):
                for j in(0,2):
                    p_=np.round(prj(VT_,FIB[cc,s,j])).astype(np.int32)
                    for i in range(3):
                        u=(t*.5+i/3+j*.1)%1;m=int(u*(len(p_)-1))
                        if u<rv*1.1:a=p_[max(0,m-7):m+1];cv2.polylines(W,[a],False,(255,226,140),2);cv2.circle(W,tuple(int(x) for x in p_[m]),2,(255,255,240),-1)
        z=lp(1.0,1.95,ss(t,c['meet']-.25,c['half']-.1));v,p=cam(im,150,lp(215,262,ss(t,c['meet']-.25,c['half']-.1)),z)
        if t>c['meet']:
            x,y=p(150,267);r=int(26+5*math.sin(t*9));cv2.circle(v,(x,y),r+1,(20,8,18),4);cv2.circle(v,(x,y),r,(255,226,90),2)
        LB(v,t,c['two']+.05,c['meet']-.03,'TWO CABLES','RUN BACK',None,GRN);LB(v,t,c['meet'],c['half']-.02,'HERE','THEY MEET',None,GOLD)
    elif t<c['wires']:
        im=CLO.copy();r_=ss(t,c['half']+.0,c['half']+.75);wires(im,VC_,t,1,.0 if t<c['half']+.75 else 1,0,4,reveal=max(.02,.35+.65*r_),speed=.7);v,p=cam(im,150,262,1.14+.12*ss(t,c['half'],c['wires']))
        LB(v,t,c['half']+.02,c['wires']-.02,'HALF THE WIRES','CROSS OVER',None,GOLD)
    elif t<c['under']:
        q=t-c['wires'];im=MAP.copy();rim(im,VT_,ss(t,c['wires']+.1,c['wires']+.6));wires(im,VT_,t,1,1,0,2,sel=(0,2),speed=.6)
        on=ss(t,c['carry']-.1,c['carry']+.3)
        if on>0:
            for s in(1,-1):beam(im,VT_,t,s,1,on,ORG,ORL)
        k=ss(t,c['carry']-.25,c['carry']+.35)*(1-ss(t,c['both']-.2,c['both']+.25));v,p=cam(im,lp(150,62,k),lp(214,128,k),lp(1.0,2.35,k));
        if t>c['both']:
            for s in(-1,1):
                x=135+s*(118+int(3*math.sin(t*12)));y=70;cv2.arrowedLine(v,(x,y-34),(x-s*18,y-10),(30,12,20),6,tipLength=.5);cv2.arrowedLine(v,(x,y-34),(x-s*18,y-10),ORL,3,tipLength=.5)
        LB(v,t,c['wires']+.05,c['both']-.02,'THEY CARRY','THE OUTER VIEW',None,GOLD);LB(v,t,c['both'],c['under']-.02,'FROM','BOTH SIDES',None,GOLD)
    elif t<c['him']:
        q=t-c['under'];z1=c['size']-.15
        if t<z1:
            im=headsec(0,t);k=ss(t,c['under']+.15,z1);a=spx('far',.0262,.806);v,p=cam(im,lp(150,a[0],k),lp(250,a[1],k),lp(1.12,2.1,k));ptr=p(*a)
        else:
            im=sect('near',0,t);dots(im,'near',0,t,0);k=ss(t,z1,z1+.9);a=spx('near',.0258,.8045);v,p=cam(im,lp(a[0],a[0]+6,k),lp(a[1]-60,a[1]-30,k),lp(1.12,1.42,k));ptr=p(*a)
            if c['size']<t<c['pit']+.55:   # a real pea for scale
                u=ss(t,c['size'],c['size']+.35);x,y=int(lp(320,226,u)),ptr[1]+int(4*math.sin(t*3));R=30;pea_(v,x,y,R)
        LB(v,t,c['under']+.05,c['size']-.05,'JUST UNDERNEATH','SITS A GLAND',(ptr[0],ptr[1]) if t<z1 else None,GRN,40);LB(v,t,c['size'],c['pit']-.02,'THE SIZE','OF A PEA',None,GRN);LB(v,t,c['pit'],c['him']-.02,'THE PITUITARY','',ptr,GRN)
    elif t<c['above']:
        g=.10+.30*ss(t,c['him']+.1,c['push'])+.60*ss(t,c['push'],c['above']-.05)+.012*math.sin(t*8);im=sect('near',g,t);dots(im,'near',g,t,ss(t,c['push']+.4,c['above']));a=spx('near',.0268,.8135);dx,dy=shake(t-c['push']-.35,3);v,p=cam(im,a[0]+dx,a[1]+6+dy,1.42);
        if t>c['push']:
            for i in(-1,1):x,y=p(a[0]+i*88,a[1]+20-10*((t*2)%1));arrow_(v,x,y)
        LB(v,t,c['him']+.05,c['push']-.02,'SOMETHING IS','GROWING ON IT',None,RED);LB(v,t,c['push'],c['above']-.02,'IT PUSHES UP','',None,RED)
    elif t<c['edges']:
        q=t-c['above'];g=.45+.55*ss(t,c['above']+.1,c['above']+1.0)+.012*math.sin(t*8);d=ss(t,c['above']+.7,c['edges']);im=obl(g,t,d);v,p=cam(im,lp(132,126,q),lp(236,226,q),1.28+.06*q);
        LB(v,t,c['above']+.05,c['edges']-.02,'RIGHT ABOVE IT:','THAT CROSSING',p(118,196),RED)
    elif t<c['newg']:
        q=t-c['edges'];im=CLO.copy();wires(im,VC_,t,1,1,1,4,speed=.7);g=TOP['clo_gl'];rr=30+3*math.sin(t*7);yy,xx=np.mgrid[0:520,0:300];gx,gy=150,int(260);m=(np.hypot(xx-gx,(yy-gy)*1.05)<rr*1.7)&(BM[:520,:300]<.38);im[m]=np.clip(im[m]*.5+np.array([210,40,90])*.5,0,255).astype(np.uint8)
        im=np.concatenate([im,im[::-1][:150]],0);v,p=cam(im,150,374,1.12);dl=ss(t,c['edges']+.25,c['edges']+1.1);
        chart(v,135,270,52,dl,dl,t)
        for s,cu in((-1,'left'),(1,'right')):
            if c[cu]<=t<c['newg'] and (int((t-c[cu])*10)%2==0 or t>c[cu]+.35):x=135+s*60+s*26;cv2.arrowedLine(v,(x+s*22,190),(x,216),(30,8,16),6,tipLength=.45);cv2.arrowedLine(v,(x+s*22,190),(x,216),(255,90,90),3,tipLength=.45)
        LB(v,t,c['edges']+.05,c['left']-.02,'THE EDGES','GO DARK',None,RED);LB(v,t,c['left'],c['newg']-.02,'LEFT','AND RIGHT',None,RED)
    elif t<c['sit']:
        q=t-c['newg'];sw=.02*math.sin(t*1.7);
        bl=1-ss(t,c['they'],c['they']+.5);v=pov(.25+.05*q,sw);a=v.copy();board(v,135,196,.70);
        if bl>.02:k=max(1,int(1+bl*4));r=v[90:305,70:200];h_,w_=r.shape[:2];r[:]=cv2.resize(cv2.resize(r,(w_//k,h_//k),interpolation=cv2.INTER_AREA),(w_,h_),interpolation=0)
        edges(v,1,t=t);y=int(lp(-60,196,ss(t,c['newg']+.1,c['newg']+.5)));specs(v,y)
        bx=card(v,q-.15,'HE NEEDS','NEW GLASSES',56) if c['newg']+.15<t<c['mid']-.05 else None
        if bx:cross(v,t-c['they']-.30,*bx)
        if t>c['mid']+.25:tickm(v,135,74,1.5)
        LB(v,t,c['mid'],c['sit']-.02,'HIS MIDDLE','IS PERFECT',None,GRN)
    elif t<c['bothg']:
        q=t-c['sit'];v,P=facev(t,lp(.96,.72,ss(t,c['sit']+.3,c['wig']+.2)),lp(240,276,ss(t,c['sit']+.3,c['wig']+.2)),blink=blk(t,(c['sit']+.5,c['out']+.45)),worry=.15);k=ss(t,c['wig']-.1,c['wig']+.3);sd=ss(t,c['does']-.05,c['does']+.25)
        finger(v,lp(330,240,k),402,t,True,.60);finger(v,lp(-60,30,sd),402,t+.2,False,.60)
        for x,on in((240,k),(30,sd)):
            if on>=1:
                for i in(0,1):r=int(13+11*((t*1.6+i*.5)%1));cv2.ellipse(v,(x,288),(r,r),0,200,340,(255,226,90),2)
        if t>c['wig']:hud(v,1,1,t)
        LB(v,t,c['sit']+.05,c['wig']-.02,'SIT IN FRONT','OF HIM',None,GRN);LB(v,t,c['wig'],c['out']-.0,'WIGGLE','A FINGER',None,GOLD,86);LB(v,t,c['out']+.02,c['does']-.02,'OUT','AT THE SIDE',None,GOLD,86);LB(v,t,c['does'],c['bothg']-.02,'DOES HE','SEE IT?',None,RED,86)
    elif t<c['scan']:
        v=pal_im(.45+.06*_nn(_px+t*4,_py,.5)+.25*np.exp(-((_px-135)**2+(_py-200)**2)/12000.),hx('0a0616 140c26 20143a 301e52 442c70'));u=1+.02*math.sin(t*5);chart(v,135,198,54,1,1,t);
        for s in(-1,1):cv2.ellipse(v,(135+s*62,198),(int(60*u),int(60*u)),0,0,360,(255,90,90) if int(t*6)%2 else (180,40,60),2)
        LB(v,t,c['bothg']+.05,c['scan']-.02,'BOTH OUTER','SIDES GONE?',None,RED)
    elif t<c['prol']:
        q=t-c['scan'];im=sect('far_mri',1,t);a=spx('far',.0268,.8135);sw=ss(t,c['scan']+.05,c['scan']+.55);n=int(300*sw);im[:,n:]=(im[:,n:]*.12).astype(np.uint8)
        if n<298:im[:,max(0,n-2):n+1]=(110,240,255)
        k=ss(t,c['scan']+.45,c['prol']);v,p=cam(im,lp(150,a[0],k),lp(230,a[1]+24,k),lp(1.12,1.85,k));txt(v,(12,30),'MRI',VT(32),(150,210,226))
        if t>c['scan']+.6:x,y=p(*a);r=int(34+4*math.sin(t*10));cv2.circle(v,(x,y),r+1,(8,8,14),4);cv2.circle(v,(x,y),r,(255,206,70),2)
        LB(v,t,c['scan']+.05,c['prol']-.02,'SCAN','THE PITUITARY',None,GRN)
    elif t<c['one']:
        q=t-c['prol'];v=pal_im(.42+.06*_nn(_px+t*5,_py,.5)+.30*np.exp(-((_px-120)**2+(_py-170)**2)/11000.),hx('180a1c 2a1230 421c44 62305a 884a70 b06a84'));u=ss(q,0,.3);y=int(lp(620,232,u)+3*math.sin(t*2.4));sh_=PR['tube'];paste(v,dict(im=(sh_['im']*0),m=sh_['m']),143,y+8,1.02,-6,.4);paste(v,sh_,135,y,1.02,-6+2*math.sin(t*2))
        r=np.random.default_rng(3)
        for i in range(8):b=(t*r.uniform(.25,.6)+r.uniform())%1;x=int(135+r.uniform(-15,15));yy=int(y-20-50*b);cv2.circle(v,(x,yy),1,(255,250,214),-1)
        LB(v,t,c['prol']+.05,c['one']-.02,'CHECK HIS','PROLACTIN',None,GOLD)
    elif t<c['fade']:
        g=1-.72*ss(t,c['shr']+.1,c['fade']-.15)+.010*math.sin(t*8);im=sect('near',g,t);dd=1-ss(t,c['shr']+.7,c['fade']-.1);dots(im,'near',g,t,dd if dd<.98 else 1);a=spx('near',.0268,.8135);v,p=cam(im,a[0]-10,a[1]+6,1.36);k=ss(t,c['one']+.25,c['one']+.8);x,y=int(lp(330,216,k)),int(lp(60,92,k)+4*math.sin(t*3));paste(v,PR['pill'],x+3,y+6,.62,0,.35);paste(v,PR['pill'],x,y,.62,-8+6*math.sin(t*2))
        if t>c['shr']-.2:
            for i in range(9):
                u=((t-c['shr'])*.9+i/9)%1;m_=p(a[0],a[1]);x2=lp(x-24,m_[0]+10,u);y2=lp(y+18,m_[1]-30,u)+12*math.sin(u*9+i);cv2.circle(v,(int(x2),int(y2)),3,(20,50,60),-1);cv2.circle(v,(int(x2),int(y2)),2,(170,250,230),-1)
        LB(v,t,c['one']+.05,c['shr']-.02,'ONE COMMON TYPE','CAN SHRINK',None,GRN);LB(v,t,c['shr'],c['fade']-.02,'WITH A TABLET','',None,GRN)
    elif t<c['now']:
        q=t-c['fade'];z=.9+.9*q;v=pov(z,.05*math.sin(q*3),bob=.015*math.sin(q*9));edges(v,1,lp(74,20,ss(t,c['fade']+.2,c['call']+.1)),16,t)
        if t>c['call']-.1:
            dimm(v,.55);u=ss(t,c['call']-.05,c['call']+.22);x=135+int(2*math.sin(t*70)*(int(t*5)%2));y=int(lp(620,206,u));sc=.86;paste(v,PR['phone'],x,y,sc)
            x0,x1,y0,y1=x-69,x+70,y-144,y+145
            if y1<VH-20:
                R=v[y0:y1,x0:x1];R[:]=pal_im(.4+.3*(np.arange(289)[:,None]/289.)*np.ones((1,139)),hx('0a2a30 0e3e42 145652 1c7064 2a8c78'),BBv[:289,:139]);xc=x;yc=y-62
                for i in range(3):r=int(26+30*((t*1.1+i/3)%1));cv2.circle(v,(xc,yc),r,(120,240,200),1)
                cv2.circle(v,(xc,yc),25,(240,248,244),-1);cv2.rectangle(v,(xc-4,yc-15),(xc+4,yc+15),(220,50,60),-1);cv2.rectangle(v,(xc-15,yc-4),(xc+15,yc+4),(220,50,60),-1)
                txt(v,(xc,y+6),'SURGEON',VT(32),(246,252,248),'mm');txt(v,(xc,y+30),'CALLING'+'.'*(1+int(t*4)%3),SK,(170,236,214),'mm');cv2.circle(v,(xc,y+92),20,(40,200,110),-1);cv2.ellipse(v,(xc,y+98),(11,10),0,200,340,(255,255,255),5)
        LB(v,t,c['fade']+.05,c['call']-.06,'SIGHT FADING','FAST?',None,RED);LB(v,t,c['call'],c['now']-.02,'CALL','THE SURGEON',None,RED)
    else:
        q=t-c['now'];im=hallw('last',q);k=ss(q,1.2,2.4);v,p=cam(im,lp(lp(206,186,ss(q,0,1.1)),142,k),lp(176,186,k),lp(1.45,1.12,k));LB(v,t,c['now']+.05,DUR-.12,'NOW HE TURNS','HIS HEAD',None,GRN)
    v=np.ascontiguousarray(v);return cuts(v,t,C,['chart','what','cover','world','go','half','wires','under','him','above','edges','newg','sit','bothg','scan','prol','one','fade','now'])
def arrow_(v,x,y):
    p=np.array([(x,y-20),(x-11,y-6),(x-4,y-6),(x-4,y+12),(x+4,y+12),(x+4,y-6),(x+11,y-6)],np.int32);cv2.polylines(v,[p],True,(40,10,10),4);cv2.fillPoly(v,[p],(255,206,70))
def pea_(v,x,y,R):
    Y,X=np.mgrid[-R-2:R+3,-R-2:R+3];x0,y0=x-R-2,y-R-2;a=max(0,-x0);b=min(2*R+5,VW-x0)
    if b<=a:return
    D=np.hypot(X,Y)/R;nzv=np.sqrt(np.clip(1-D*D,0,1));l=np.clip((-X*.48-Y*.60)/R+nzv*.64,0,1);u=.18+.62*l+.03*_nf[:2*R+5,:2*R+5]-.06*(np.hypot(X-R*.42,Y-R*.30)<R*.13);u+=.5*(np.hypot(X+R*.38,Y+R*.44)<R*.13);im=pal_im(u,hx('0c2408 183e0e 285e16 3c8020 58a030 7cbe48 a6d870 d2eea4 f8ffe4'),np.tile(B8,(12,12))[:2*R+5,:2*R+5]);r=v[y0:y0+2*R+5,x0+a:x0+b];m=(D<1)[:,a:b];r[(D<1.06)[:,a:b]]=(10,22,8);r[m]=im[:,a:b][m]
if __name__=='__main__':main('doorframe',frame,DUR,sys.argv)
