from world import *
OFF=130;TW=W+2*OFF;_ty,_tx=np.mgrid[0:H,0:TW].astype(float);_tx-=OFF     # tissue coordinates: x runs -130..430, the cut is at 150
CX=150.;Y0=126.
def _nz(s,seed,ax=1.):return noise(H,TW,s,seed,ax)
_n1,_n2,_n3=_nz(1.4,51),_nz(6,52),_nz(18,53)
SF=Y0+3*np.sin(_tx/23.)+1.6*np.sin(_tx/8.);DP=_ty-SF
def _tis():
    c=lambda sx,sy,pal,ln,sd,**k:cells(H,TW,sx,sy,hx(pal),ln,sd,**k)[0]
    epi=c(8,4.5,'4e2214 7a3c22 a45c34 c88250 e6ac78 f8d4a4',(60,24,16),1)
    d=np.sin(_tx*.09+_ty*.62+2.6*_n2)*.5+np.sin(_tx*.05-_ty*.30+2*_n3)*.5;der=ramp(np.clip(.54+.22*d+.06*_n1,0,.99),hx('7c3030 a44a44 c66a5c e08e7c f2b4a0 fcd8c6'),.8)
    fat=c(23,19,'8c4c1a b8762a daa040 ecc264 f8de94 fff4cc',(128,58,28),2,warp=3*_n2)
    pk=c(23,19,'9c4430 c46c4a e09870 eebc90 f8dab4 fff0dc',(140,54,44),2,warp=3*_n2);near=np.clip(1-np.abs(_tx-CX)/70,0,1);k=(np.tile(B8+.5,(66,71))[:H,:TW]<near*.9);fat[k]=pk[k]
    q=(_ty+3*_n2)/13.;b=np.abs(((q%1)-.5)*2);mus=ramp(np.clip(.64-.46*b**2.4+.09*np.sin(_tx*.8+np.floor(q)*2)*(b<.8)+.05*_n1,0,.99),hx('30080c 5a1218 842028 aa3834 cc5a48 e68a6c f6bc9c'),.8);mus[b>.94]=(44,8,14)
    im=mus;fz=150+4*np.sin(_tx/19.);k=DP<fz+9;im[k]=ramp(np.clip(.60+.16*np.sin(_tx*.5+_ty*1.4)+.05*_n1,0,.99),hx('8a7a70 b4a698 d6ccbc ece6d8 fcfaf0'),.7)[k];k=DP<fz;im[k]=fat[k];k=DP<44+3.5*np.sin(_tx/11.);im[k]=der[k];k=DP<13+2.6*np.sin(_tx/5.);im[k]=epi[k]
    for a,cc in((np.abs(DP-fz)<1.1,(92,44,30)),(np.abs(DP-fz-9)<1.1,(70,20,20)),(np.abs(DP-44-3.5*np.sin(_tx/11.))<1.1,(120,48,40)),(np.abs(DP-13-2.6*np.sin(_tx/5.))<.9,(110,44,38)),((DP>=0)&(DP<2),(255,226,184)),((DP<0)&(DP>-1.6),OL)):im[a]=cc
    return im
TEX=_tis()
# the crushed strip on the left wall
_r=(_ty-230)/50.;DEADK=(np.abs(_r)<1)&(_tx<CX)&(_tx>CX-(40*np.sqrt(np.clip(1-_r**2,0,1))**.7+3*np.sin(_ty/6.)+2*np.sin(_ty/2.7)))
DEAD=cells(H,TW,15,7,hx('2e2c2e 4a4846 66635c 827e72 9e9a8a bab6a4'),(30,26,30),14,warp=5*_n2,rot=.5)[0];_b=ramp(np.clip(.5+.16*_n2+.08*_n1,0,.99),hx('2e2c2e 4a4846 66635c 827e72'),.9);_z=np.tile(B8+.5,(66,71))[:H,:TW]<.28;DEAD[_z]=_b[_z]
_ed=cv2.dilate(DEADK.astype(np.uint8),np.ones((5,5)))>0;_ed&=~DEADK&(_tx<CX)
# vessels (tissue coordinates) : they stop short of the strip
V=[bez([(-60,470),(20,440),(58,400),(70,330)],60),bez([(70,334),(74,300),(64,258),(95,236)],40),bez([(70,330),(80,306),(90,284),(106,262)],26),bez([(68,276),(62,232),(76,200),(101,200)],36),
   bez([(360,474),(270,450),(226,410),(214,330)],60),bez([(214,334),(208,300),(214,270),(170,250)],40),bez([(214,330),(196,322),(186,318),(166,316)],26),bez([(212,280),(222,236),(204,206),(172,196)],40)]
R_=[6,4,3,3,6,4,3,3]
for P,r in zip(V,R_):
    Q=P+[OFF,0];poly(TEX,Q,(40,6,12),2*r+3);poly(TEX,Q,(142,22,34),2*r+1);poly(TEX,Q-[1,1],(204,48,50),max(2,r));poly(TEX,Q-[1,2],(255,142,118),1)
for P in(V[1],V[2],V[3]):x,y=P[-1];cv2.circle(TEX,(int(x+OFF),int(y)),5,(40,6,12),-1);cv2.circle(TEX,(int(x+OFF),int(y)),3,(92,14,24),-1)
TEX[DEADK]=DEAD[DEADK];TEX[_ed]=(96,20,26)
TEXC=TEX.copy();_k=np.zeros((H,TW),np.uint8)       # after the knife: pink living edge
_pk=ramp(np.clip(.60+.16*_n2+.06*_n1,0,.99),hx('8c2c34 b0444a cc5e60 e27c7a f09a92 fabcb0 ffe0d4'),.8);_e2=cv2.dilate(DEADK.astype(np.uint8),np.ones((15,15)))>0;_e2&=~DEADK&(np.tile(B8+.5,(66,71))[:H,:TW]<.8)&(_tx<CX);TEXC[_e2]=_pk[_e2]
yy=np.arange(H).astype(float)
def gap(o,p=0.):
    """half-width of the cut at every depth ; o open, p pressure of pus"""
    yb=350+62*p;s=np.clip((yy-Y0)/(yb-Y0),0,1);go=(70*np.sqrt(np.clip(1-s**2.4,0,1))*(.62+.38*(1-s))+3*np.sin(yy/9.)*(s<.97));t0=Y0+66-14*p;q=np.clip((yy-t0)/(yb-t0),0,1);gc=(25+30*p)*np.sin(np.pi*q**.85)**.75+(2+2*p)*np.sin(yy/7.)*(q>.05)*(q<.95);g=o*go+(1-o)*np.maximum(gc,0);g[yy>yb]=0;return np.where(yy<Y0-6,g[int(Y0)],g)
def _cav():
    v=.30+.07*N3+.05*N2;return ramp(np.clip(v,0,.99),hx('180608 2e0c10 481618 662420 86382c a85440'),.9),ramp(np.clip(v+.30-.0009*(Y_-Y0),0,.99),hx('2e0c10 5a1e1c 86382e b05c46 d48a68 f0bc94'),.9)
CAVD,CAVL=_cav()
_sky=ramp(np.clip(.56+.09*N3+.0010*(130-Y_)+.3*np.exp(-(((X_-80)/90)**2+((Y_-20)/70)**2)),0,.99),hx('5a3420 86532f b07c4a d4a86c f0d09a fdeccb'),.95)
_skn=ramp(np.clip(.42+.09*N3+.0010*(130-Y_),0,.99),hx('12242a 1c3a42 2e565c 4a7a7a 74a29a a8ccc0'),.95)
def base(o,p=0.,cutp=0.,cold=0.,light=0.):
    """returns canvas, cavity mask, gap ; cutp 0..1 knife has gone this far down the strip"""
    g=gap(o,p);G=g[:,None];xt=np.where(X_<CX,X_+G,X_-G);ix=np.clip(np.round(xt+OFF).astype(int),0,TW-1);iy=Y_.astype(int);ins=np.abs(X_-CX)<G
    im=(TEXC if cutp>0 else TEX)[iy,ix]
    if cutp>0:
        dk=DEADK[iy,ix]&(X_<CX);ycut=178+104*cutp;gone=dk&(Y_<ycut);keep=dk&~gone;ins=cv2.morphologyEx((ins|gone).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;im[keep]=TEX[iy,ix][keep]
    sk=Y_<SF[iy,ix]-1.6;ins&=~sk;cav=(CAVL if light>0 else CAVD);im[ins]=cav[ins]
    if 0<light<1:k=ins&(DM>light);im[k]=CAVD[k]
    im[sk]=(_skn if cold>.5 else _sky)[sk];op=ins&(Y_<Y0+8);
    e=cv2.dilate(ins.astype(np.uint8),np.ones((3,3)))>0;e&=~ins&~sk;im[e]=OL;e=cv2.dilate(ins.astype(np.uint8),np.ones((9,9)))>0;e&=~ins&~sk&(X_>CX)&(DM<.55);im[e]=np.clip(im[e]*1.12+14,0,255).astype(np.uint8)
    e=cv2.erode(ins.astype(np.uint8),np.ones((9,9)))==0;e&=ins&(X_<CX)&(DM<.6)&(Y_>Y0+4);im[e]=(im[e]*.6).astype(np.uint8)
    if o<.02:k=(np.abs(X_-CX-1.5*np.sin(Y_/5.))<1.0)&~ins&(Y_>Y0-1)&(Y_<Y0+70);im[k]=(84,18,20)
    return im,ins,g
def scr(g,x,y):
    """tissue point -> canvas"""
    G=g[int(cl(y,0,H-1))];return (x-G if x<CX else x+G),y
def vpos(g,i,u):P=V[i];n=len(P)-1;a=cl(u)*n;j=min(n-1,int(a));q=P[j]*(1-(a-j))+P[j+1]*(a-j);return scr(g,q[0],q[1])
WCP=hx('3a4470 6474a8 98a8d4 c8d4f0 f2f6ff');RCP=hx('5a0a12 98182a d0383a f0705e ffb49c');ABP=hx('064a5a 0c8a9c 34c8cc 90f0e4 eafff8');NUC=(70,50,130)
def wcell(im,x,y,r=5.5,t=0.,i=0):
    ball(im,x,y,r,WCP,(20,22,50));x,y=int(x),int(y)
    for dx,dy in((-2,0),(1,-1),(1,2)):
        if 2<x+dx<W-3 and 2<y+dy<H-3:im[y+dy-1:y+dy+1,x+dx-1:x+dx+1]=NUC
def bead(im,x,y,a=0.):
    """antibiotic: a small two-colour capsule"""
    c,s=math.cos(a)*4,math.sin(a)*4;poly(im,[(x-c,y-s),(x+c,y+s)],(4,30,44),7);poly(im,[(x-c,y-s),(x+c,y+s)],(240,250,246),4);poly(im,[(x,y),(x+c,y+s)],(20,176,196),4)
    x,y=int(x-c*.6),int(y-s*.6-1)
    if 0<=x<W and 0<=y<H:im[y,x]=(255,255,255)
def _rod(ang,pal,line,L=17,R=4.6):
    n=26;y,x=np.mgrid[0:n,0:n].astype(float);x-=n/2-.5;y-=n/2-.5;c,s=math.cos(ang),math.sin(ang);u=x*c+y*s;w=-x*s+y*c;a=np.clip(u,-(L/2-R),L/2-R);d=np.hypot(u-a,w)/R;nz=np.sqrt(np.clip(1-d*d,0,1));lx=(-(x-a*c)*.55-(y-a*s)*.75)/R;v=.16+.46*nz+.34*lx;im=np.zeros((n,n,3),np.uint8);m=d<1;b=np.tile(B8+.5,(4,4))[:n,:n];im[m]=pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+(b-.5)*.6),0,len(pal)-1).astype(int)][m];q=(np.abs(u)<.9)&m&(d<.85);im[q]=pal[1];o=(d>=1)&(d<1+1.5/R);im[o]=line;return im,m|o
RODS=[_rod(i*math.pi/16,hx('24084a 461284 7224b8 a44ce0 d08cf8 f4d8ff'),(18,4,34)) for i in range(16)];RODP=[_rod(i*math.pi/16,hx('3c3844 5e5a68 84808e aaa6b2 d0ccd6 f0eef4'),(24,20,30)) for i in range(16)]
def rod(im,x,y,ang,pale=0):
    a,m=(RODP if pale else RODS)[int(round(ang/(math.pi/16)))%16];h,w=m.shape;x0,y0=int(round(x))-w//2,int(round(y))-h//2;a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(w,W-x0),min(h,H-y0)
    if a1<=a0 or b1<=b0:return
    k=m[b0:b1,a0:a1];im[y0+b0:y0+b1,x0+a0:x0+a1][k]=a[b0:b1,a0:a1][k]
# bacteria : tissue coordinates on the strip, or (u,depth) inside the pocket
_r5=np.random.default_rng(17)
def _slots():
    o=[]
    for y in np.arange(190,274,9.):
        w=40*math.sqrt(max(0,1-((y-230)/50)**2))**.7
        for k in [k for k in range(4) if 5+k*12<w-3]:o.append(('t',CX-5-k*12+_r5.uniform(-2,2),y+_r5.uniform(-2.5,2.5)))
    for y in np.arange(214,404,10.):
        for u in(-.66,-.22,.22,.66):o.append(('c',u+_r5.uniform(-.1,.1),y+_r5.uniform(-3,3)))
    return o
_S=_slots();SEED=[i for i,s in enumerate(_S) if s[0]=='t'][::4][:7]
def _dist(i):
    s=_S[i];x=s[1] if s[0]=='t' else CX+s[1]*26;return min(math.hypot(x-(_S[j][1]),s[2]-_S[j][2]) for j in SEED)
ORD=SEED+sorted([i for i in range(len(_S)) if i not in SEED],key=_dist);NB=len(ORD)
def spos(g,s):
    if s[0]=='t':return scr(g,s[1],s[2])
    return CX+s[1]*max(0,g[int(s[2])]-5),s[2]
def germs(im,g,t,n,dead=0.,gone=lambda x,y,kind:False):
    """n (float) = how many are out ; dead fraction pale (only those in the pocket, near the living wall)"""
    r=np.random.default_rng(3);D=r.random(NB);A=r.uniform(0,3.14,NB)
    for k in range(min(NB,int(math.ceil(n)))):
        s=_S[ORD[k]];x,y=spos(g,s)
        if s[0]=='c' and g[int(s[2])]<9:continue
        q=cl(n-k)
        if k>=7 and q<1:pr=spos(g,_S[ORD[k//2]]);x,y=lp(pr[0],x,q),lp(pr[1],y,q)
        if gone(x,y,s[0]):continue
        x+=1.1*math.sin(t*4+k*1.7);y+=.9*math.sin(t*5+k*2.3);rod(im,x,y,A[k]+.22*math.sin(t*3+k),s[0]=='c' and D[k]<dead)
PUSP=hx('8a7a34 b4a650 d2c870 e6de94 f4f0bc fffce4')
def pus(im,ins,t,lv):
    """cream pus fills the pocket from the bottom ; lv = y of its top"""
    f=np.sin(X_/7.+t*2+N2)+np.sin(Y_/6.-t*3+N2*1.5);k=ins&(Y_>lv+2.*np.sin(X_/6.+t*5));im[k]=ramp(np.clip(.52+.13*f+.05*N1,0,.99),PUSP,.9)[k];e=k&(np.abs(Y_-lv-2.*np.sin(X_/6.+t*5))<1.5);im[e]=(255,252,226)
    r=np.random.default_rng(6)
    for i in range(9):
        q=(t*r.uniform(.5,.9)+r.random())%1;x,y=CX+r.uniform(-14,14),lp(400,lv+4,q)
        if 0<y<H and k[int(y),int(x)]:cv2.circle(im,(int(x),int(y)),int(2+2*q),(255,253,232),1)
SOI=[(6,341,6.,1),(16,334,5.2,2),(-4,335,4.2,3),(20,325,4.4,4),(10,328,3.6,5),(25,317,3.2,6),(1,327,3.,7),(28,309,2.6,8)]
def soil(im,g,t,p=0.,fr=0.,gone=0.,o=0.):
    for j,(dx,y,s,i) in enumerate(SOI):
        y=y+40*p*0;G=max(6,g[int(y)]-3);x=CX+max(-G,min(G,dx*(1+.35*o)))
        z=cl(gone*1.6-j*.075)
        if z>=1:continue
        if z>0:x+=70*z*(1 if j%2 else .6);y-=190*z-60*z*z
        grain(im,x,y,s,i+300)
    if gone<.3:
        G=g[322];poly(im,[(CX+4,322),(CX+min(G,24),306)],(20,10,4),4);poly(im,[(CX+4,322),(CX+min(G,24),306)],(196,160,84),2)      # a bit of straw
def stitch(im,g,k=1.):
    """one suture seen from the side"""
    if k<=0:return
    a=(CX-24,Y0-2);b=(CX+24,Y0-2);P=bez([a,(CX-24,Y0+66),(CX+24,Y0+66),b],30);n=max(2,int(30*k))
    poly(im,P[:n],(8,10,24),6);poly(im,P[:n],(66,92,170),3);poly(im,P[:n]-[1,1],(140,168,232),1)
    if k>=1:
        poly(im,[a,(CX,Y0-6),b],(8,10,24),6);poly(im,[a,(CX,Y0-6),b],(66,92,170),3);ball(im,CX-20,Y0-7,5,hx('1a2450 3a549c 6a8ad4 b0c8f8'),(8,10,24));poly(im,[(CX-20,Y0-8),(CX-32,Y0-20)],(8,10,24),4);poly(im,[(CX-20,Y0-8),(CX-32,Y0-20)],(86,114,196),2);poly(im,[(CX-20,Y0-8),(CX-14,Y0-24)],(8,10,24),4);poly(im,[(CX-20,Y0-8),(CX-14,Y0-24)],(86,114,196),2)
def riders(im,g,t,t0,kind,i,n=7,sp=.55):
    """cells or drug beads ride vessel i, then queue at its blind end"""
    u=(t-t0)*sp;P=V[i]
    for j in range(n):
        z=u-j*.15
        if z<0:continue
        en=1-.0*j;L=len(P)
        if z<1:x,y=vpos(g,i,z)
        else:
            q=j%4;w=min(1,(z-1)*3);x,y=vpos(g,i,1-(q*.10)*w);x+=1.8*math.sin(t*9+j*2)-(1.5*abs(math.sin(t*7+j)) if x<CX else 0);y+=((j//4)*7-3*(q%2)*2)*w
        (wcell(im,x,y,5.2,t,j) if kind=='w' else bead(im,x,y,.6+j+math.sin(t*5+j)*.3))
def flow(im,g,t):
    for i in(0,4,1,5,7,3):
        for j in range(6 if i in(0,4) else 4):
            z=(t*.42+j/(6. if i in(0,4) else 4.)+i*.13)%1;x,y=vpos(g,i,z);
            if -6<x<W+6 and y<H+6:ball(im,x,y,2.6 if i in(0,4) else 2.,RCP,(60,6,14))
def hud(v,t,t0,f,lab='BACTERIA'):
    """carved wooden board with a crate-like bar"""
    if t<t0:return
    y=int(lp(-50,26,ss(t,t0,t0+.2)));h=38;x0,x1=10,260
    if y<2:return
    v[y+4:y+h+4,x0+4:x1+4]=(10,6,4);v[y-2:y+h+2,x0-2:x1+2]=(18,8,4);w=WOOD[:h,:x1-x0];v[y:y+h,x0:x1]=w;v[y:y+2,x0:x1]=(196,140,84);v[y+h-2:y+h,x0:x1]=(60,30,14)
    txt(v,(x0+9,y+h//2+1),lab,VT(32),(20,8,4),'lm');txt(v,(x0+8,y+h//2),lab,VT(32),(255,238,200),'lm');n=12;bx=x0+122;cv2.rectangle(v,(bx-3,y+7),(bx+n*10+1,y+h-8),(20,10,8),-1)
    for i in range(n):
        q=cl(f*n-i);xx=bx+i*10
        if q>0:c=(150,70,220) if f<.55 else ((214,60,150) if f<.8 else (240,60,70));H_=int(20*1);v[y+9:y+9+H_,xx:xx+max(1,int(8*q))]=c;v[y+9:y+11,xx:xx+max(1,int(8*q))]=(246,220,255);v[y+26:y+29,xx:xx+max(1,int(8*q))]=tuple(int(a*.55) for a in c)
        else:v[y+9:y+29,xx:xx+8]=(52,30,24)
WOOD=TABLE[330:380,:].copy();WOOD=ramp(np.clip(.44+.12*np.sin(np.arange(260)[None]*.06+np.arange(60)[:,None]*.8+2*N2[:60,:260])+.05*N1[:60,:260],0,.99),hx('3a1c0c 5a3018 7a4524 9a6034 b87e4a'),.8)
