import sys;sys.path[:0]=['/home/claude/px/vid/cleanskin','/home/claude/px']
from kit import *
import kit
from kit import _b
Q='/home/claude/px/vid/cleanskin/';ld=lambda n:pickle.load(open(Q+'a/'+n+'.pkl','rb'))
BEL,HND,MAN,ORG=ld('bell'),ld('hand'),ld('man'),ld('org')
X,Y=X_,Y_;BB=np.tile(B8+.5,(100,38))[:H,:W];INK=(24,14,30);n1,n2,n6,n20=[noise(H,W,s,i+60) for i,s in enumerate((1,2,6,20))]
AMB=(240,160,30);RED=(226,60,60);BLU=(60,130,220);GRN=(40,160,120);PNK=(236,110,130)
TEE=hx('0a1c3c 102c5c 184082 2458a8 3672c8 5490de 7aaeec a4caf4 cae2fa e8f4fe');GLD=hx('5a2c04 8c4c0c c07c18 eaa82c fcd050 ffee9c fffbe0')
rp=lambda v,p,d=.8:ramp(np.clip(v,0,.99),hx(p) if isinstance(p,str) else p,d).astype(np.uint8)
def dim(im,m,k=.6):im[m]=(im[m]*k).astype(np.uint8)
def warp(m,x,y,sc,rot,s):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;return cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
def shadow(im,m,x,y,sc=1.,rot=0.,off=9,k=.68):
    mm=warp(m,x+off*.7,y+off,sc,rot,(im.shape[1],im.shape[0]))&(np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]<.85);dim(im,mm,k)
def pt(m,x,y,sc,rot,p):
    h,w=m.shape;a=math.radians(rot);dx,dy=(p[0]-w/2)*sc,(p[1]-h/2)*sc;return np.array([x+dx*math.cos(a)+dy*math.sin(a),y-dx*math.sin(a)+dy*math.cos(a)])
def outline(im,m,c=INK):e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=c
def bell(im,x,y,sz,t,k=1.,ph=0.,wave=True,f=2.1):
    """x,y = ring at the top. k = how hard it rings"""
    s='big' if sz>110 else ('mid' if sz>34 else 'tiny');q=math.sin((t*f+ph)*2*math.pi)*k;d=BEL[s][int(round(4+4*q))];h=d['m'].shape[0];sc=sz/h;put(im,d['im'],d['m'],x,y+sz*.13+0,sc)if s!='tiny' else put(im,d['im'],d['m'],x,y+sz*.13,sc)
    if wave and k>.3 and sz>34:
        for i in range(2):
            u=((t*f*1.0+ph)*1.+i*.5)%1;r=sz*(.42+.34*u)
            for a0,a1 in((-28,28),(152,208)):cv2.ellipse(im,(int(x),int(y+sz*.25)),(int(r),int(r)),0,a0,a1,(255,240,170) if u<.55 else (236,170,60),2 if u<.4 else 1)
def dot(im,x,y,r=3):
    x,y=int(x),int(y)
    if -6<x<im.shape[1]+6 and -6<y<im.shape[0]+6:cv2.circle(im,(x,y),r+1,(96,44,4),-1);cv2.circle(im,(x,y),r,(250,190,50),-1);cv2.circle(im,(x-1,y-1),max(0,r-2),(255,248,200),-1)
# ------------------------------------------------ his forearm on a pale cloth
_f=.05*np.sin(X*.03+Y*.012+1.3*np.sin(Y*.014))+.04*np.sin(X*.011-Y*.03);CLO=rp(.60+_f+.02*n2+.03*n20-.16*((np.abs((X+.35*Y)%46-23)<5))+.10*((np.abs((Y-.35*X)%46-23)<2)),'3c7484 5a98a4 7cb6bc 9ed0d0 bee4e0 daf2ec f0fbf6')
A_=HND['arm'];AX=dict(x=170,y=290,sc=1.06,rot=27);CX=dict(sc=.86,rot=22);TIPS=[(69,112),(71,69),(99,45),(140,37)]
def clawpos(u):
    """u 0..1 : the pull, from the far edge back toward him"""
    return 266+64*u,300-26*u
ARMM=warp(A_['m'],AX['x'],AX['y'],AX['sc'],AX['rot'],(W,H));ARMS=(cv2.erode(ARMM.astype(np.uint8),np.ones((5,5)))>0)
def tip(i,u):x,y=clawpos(u);return pt(HND['claw'][0]['m'],x,y,CX['sc'],CX['rot'],TIPS[i])
def scr(im,m,a,b,al=1.,w=3):
    z=np.zeros(im.shape[:2],np.uint8);z2=z.copy();a=tuple(int(q) for q in a);b=tuple(int(q) for q in b);cv2.line(z2,a,b,1,w+3);cv2.line(z,a,b,1,w);bb=BB[:im.shape[0],:im.shape[1]]
    k=(z2>0)&m&(bb<.62*al);im[k]=(im[k]*.72+np.array([232,120,112])*.28).astype(np.uint8);k=(z>0)&m&(bb<1.02*al);im[k]=(im[k]*.34+np.array([246,142,136])*.66).astype(np.uint8);k=np.roll(z>0,-1,0)&~(z>0)&m&(bb<.5*al);im[k]=np.minimum(255,im[k].astype(int)+26).astype(np.uint8)
OLD=[((38,82),.75),((-40,-62),.7),((74,150),.6)]
def fore(t,g=1.,claw=None,away=0.,old=3,cream=0.,tube=None,lift=0.):
    """g: how far the fresh lines have grown; claw: pull position 0..1 or None"""
    im=CLO.copy();shadow(im,A_['m'],AX['x'],AX['y'],AX['sc'],AX['rot'],15,.62);put(im,A_['im'],A_['m'],AX['x'],AX['y'],AX['sc'],AX['rot'])
    for (dx,dy),al in OLD[:old]:
        for i in range(4):
            if i==3 and dy<0:continue
            scr(im,ARMS,tip(i,.05)+(dx,dy),tip(i,.92)+(dx,dy),al)
    if g>0:
        for i in range(4):scr(im,ARMS,tip(i,0),tip(i,0)+(tip(i,1)-tip(i,0))*g,1.)
    if cream>0:
        P=bez([(118,196),(150,214),(136,240),(172,254),(158,280),(194,298)],40);P=P[:max(2,int(40*cream))]
        for r,c in((12,(92,70,90)),(10,(176,196,214)),(8,(226,236,244)),(4,(255,255,255))):
            for x,y in P[::2]:cv2.circle(im,(int(x-(r<9)*2),int(y-(r<9)*2+(r>11)*3)),r,c,-1)
        if tube is not None:
            p=P[-1];d=ORG['cream'];x,y=p[0]+58+160*tube,p[1]-118-110*tube+1.5*math.sin(t*28)*(cream<1);shadow(im,d['m'],x,y,.86,154,16);m=put(im,d['im'],d['m'],x,y,.86,154)
    if claw is not None and away<1:
        x,y=clawpos(claw);x+=230*away;y+=-120*away-10*lift;c=HND['claw'][int(round(cl(claw)*3))];shadow(im,c['m'],x,y,CX['sc'],CX['rot'],9+16*away+10*lift,.6);put(im,c['im'],c['m'],x,y,CX['sc'],CX['rot'])
    return im
def lens(v,x,y,r,src=None,z=2.2,cx=0,cy=0,hand=True):
    """brass loupe on the frame v. src: picture shown inside, centred on cx,cy"""
    x,y,r=int(x),int(y),int(r)
    if r<4:return
    if hand:
        a=math.radians(52);p0=(int(x+r*math.cos(a)),int(y+r*math.sin(a)));p1=(int(x+(r+74)*math.cos(a)),int(y+(r+74)*math.sin(a)))
        for w,c in((19,INK),(15,(70,34,24)),(9,(128,62,38)),(3,(206,122,78))):cv2.line(v,p0,p1,c,w)
    yy,xx=np.mgrid[0:v.shape[0],0:v.shape[1]];d=np.hypot(xx-x,yy-y);m=d<r
    if src is not None:
        k=1/z;a=src[np.clip((cy+(yy-y)*k).astype(int),0,src.shape[0]-1),np.clip((cx+(xx-x)*k).astype(int),0,src.shape[1]-1)];v[m]=a[m]
    k=m&(np.hypot(xx-x+r*.42,yy-y+r*.46)<r*.20)&(kit.BM[:v.shape[0],:v.shape[1]]<.45);v[k]=np.minimum(255,v[k].astype(int)+60).astype(np.uint8)
    for rr,c,w in((r+4,INK,8),(r+4,(150,86,18),5),(r+4,(236,176,64),3),(r+5,(255,236,160),1)):cv2.circle(v,(x,y),rr,c,w)
# clear skin seen close : pores, fine creases, a few hairs, nothing else
def _skin():
    c,i,g=cells(H,W,13,10,hx('a86844 bc7c56 cc8e68 d89e78 e2ac88 eabc9a f2ccae'),(196,130,96),seed=4,jit=.44,lw=.35,tone=.10+.03*n20);r=np.random.default_rng(8);im=c.astype(np.uint8)
    for _ in range(90):
        x,y=r.uniform(0,W),r.uniform(0,H);cv2.circle(im,(int(x),int(y)),2,(150,88,60),-1);cv2.circle(im,(int(x)+1,int(y)+1),1,(236,190,156),-1)
        if r.random()<.5:cv2.polylines(im,[bez([(x,y),(x+10,y+12),(x+16,y+34)],8).astype(np.int32)],False,(70,40,34),1)
    return im
SKN_=_skin()
SM=MAN['sh']
def shoulder(t,g):
    """where the sleeve ends"""
    im=ROOMB.copy();shadow(im,SM['m'],150,262,1.,0,14);put(im,SM['im'],SM['m'],150,262);m=np.roll(SM['sk'],12,0) if SM['sk'].shape==(500,300) else SM['sk'];M_=np.zeros((H,W),bool);h=SM['sk'].shape[0];M_[262-h//2:262-h//2+h]=SM['sk'];M_[:300]=False
    for j,(x,y,L,al) in enumerate(((122,352,104,1.),(172,366,78,.75))):
        for i in range(4 if j==0 else 3):
            q=cl(g*1.6-j*.4-i*.08)
            if q>0:scr(im,M_,(x+i*15,y+i*3),(x+i*15-10*q,y+i*3+L*q),al)
    return im
# ------------------------------------------------ the room : pale aqua panelling, sun, a coral curtain
def _room():
    p='2c6c74 3e868a 58a09e 78b8b0 9ad0c4 bce4d8 dcf4ea';im=rp(.60+.03*n20+.015*n2-.00035*(Y-100)-.20*((X%50)<2)+.10*(((X-2)%50)<2),p);k=Y>330;im[k]=rp(.86+.02*n2+.02*n20-.0006*(Y-330)-.25*(((X%50)<4)|((Y>350)&(Y<354))),'5a7c80 86a4a4 b0c8c4 d4e4de eef8f2 fcfffa')[k];im[np.abs(Y-332)<3]=(250,255,250);im[np.abs(Y-337)<1.5]=(92,130,130)
    # window at the right, sun falls left
    w=(X>206)&(Y>40)&(Y<250);im[w]=rp(.45+.002*(250-Y)+.04*n20,'8cc8e8 b0dcf2 d2eefa f2fcff')[w];k=w&(Y>196+8*np.sin(X*.07));im[k]=rp(.5+.12*n6+.03*n2,'2c7a4c 4c9c5c 78bc70 a8d88c')[k]
    for a,b,c,d in((200,38,208,252),(200,38,300,46),(200,246,300,254),(250,40,255,250),(206,140,300,145)):k=(X>=a)&(X<c)&(Y>=b)&(Y<d);im[k]=(248,252,246);outline(im,k,(96,130,136))
    k=(X>268+5*np.sin(Y*.03))&(Y>24)&(Y<330);im[k]=rp(.55+.26*np.sin(X*.42+.9*np.sin(Y*.02))+.03*n2,'8c2c34 bc4844 e06c58 f49478 ffc0a0')[k]
    q=(X*.9+Y*.55);k=(((q>150)&(q<236))|((q>250)&(q<316)))&(Y>70)&(Y<330)&(X<196)&(BB<.42);im[k]=np.minimum(255,im[k].astype(int)+30).astype(np.uint8);return im
ROOM=_room();ROOMB=np.clip(cv2.resize(cv2.resize(ROOM,(75,130),interpolation=3),(W,H),interpolation=0).astype(int)+(BB[...,None]*10-5).astype(int),0,255).astype(np.uint8)
def marks(im,L,m,al=1.,dy=0):
    for a,b,c,d in L:scr(im,m,(a,b+dy),(c,d+dy),al,2)
def person(t,mode='scr',ph=0.):
    im=ROOM.copy()
    if mode=='scr':d=MAN['scr'][int(round(1-math.cos((t+ph)*2*math.pi*2.3)))]
    else:d=MAN['still']
    y=290+1.2*math.sin(t*2.1)
    shadow(im,d['m'],150,y,1.,0,14,.72);put(im,d['im'],d['m'],150,y);M_=np.zeros((H,W),bool);a=int(y)-d['sk'].shape[0]//2;M_[a:a+480]=d['sk'][:H-a]
    for i in range(4):scr(im,M_&(Y>345),(238+i*8,346+i*2),(246+i*8,386+i*2),.9,2)
    return im
# ------------------------------------------------ map of his back : clothed figure in cool glass
def glassy(d,p='0c2438 163c58 24587c 3a7ca0 5ca2c0 8cc8da c4eaf0 f4ffff'):
    g=(d['im']@np.array([.3,.59,.11]))/255.;b=np.tile(B8+.5,(d['m'].shape[0]//8+1,d['m'].shape[1]//8+1))[:d['m'].shape[0],:d['m'].shape[1]];P=hx(p);a=P[np.clip((g*.95*len(P)+b*.8).astype(int),0,len(P)-1)].astype(np.uint8);return dict(im=a,m=d['m'])
GBK,GFR=glassy(MAN['back']),glassy(MAN['front'])
PLT=rp(.56+.05*n20+.015*n2+.20*np.exp(-(((X-130)/130)**2+((Y-210)/170)**2))-.10*((X%30<1)|(Y%30<1)),'4a2c54 6c4470 8e608a b080a2 d0a4ba e8c8d0 faeae8')
def _s(x,y,n,dx,dy,sx=8,sy=0):return [(x+i*sx,y+i*sy,x+i*sx+dx,y+i*sy+dy) for i in range(n)]
RB=[_s(50,300,4,-8,44,6,2),_s(228,306,4,8,44,6,-2),_s(56,150,4,10,34),_s(218,150,4,-10,34),_s(132,128,4,4,26),_s(92,336,4,6,34),_s(182,336,4,-6,34)]
def back(t,q):
    im=PLT.copy();shadow(im,GBK['m'],150,268,1.,0,12,.72);put(im,GBK['im'],GBK['m'],150,268);m=warp(GBK['m'],150,268,1.,0,(W,H))
    for j,L in enumerate(RB):
        k=cl(q*2.2-j*.17)
        for i,(a,b,c,d) in enumerate(L):
            z=cl(k*1.4-i*.1)
            if z>0:cv2.line(im,(a,b+18),(int(a+(c-a)*z),int(b+18+(d-b)*z)),(150,40,70),3);cv2.line(im,(a,b+18),(int(a+(c-a)*z),int(b+18+(d-b)*z)),(255,170,176),2)
    if q>.55:
        for i in range(18):
            if (i+int(t*6))%3:a=i*20;cv2.ellipse(im,(150,262),(34,46),0,a,a+14,(255,240,170),2)
    return im
# ------------------------------------------------ skin, cut open. bells hang on the itch nerves
SH=780
def _sec():
    yy,xx=np.mgrid[0:SH,0:W].astype(float);b=np.tile(B8+.5,(SH//8+1,W//8+1))[:SH,:W];n=noise(SH,W,2,3);nn=noise(SH,W,20,4);S_=96+3*np.sin(xx*.03+1)+1.5*np.sin(xx*.09);D=292+22*np.sin(xx*.062+.6)+4*np.sin(xx*.15);im=rp(.45+.0035*yy+.05*nn,'a8dce4 c4ecee def8f4 f4fffa')
    c,_,_=cells(SH,W,44,8.5,hx('8a5a44 b88464 d8a884 eec8a4 fae2c4 fff4e2'),(120,70,60),seed=3,jit=.4,lw=.7,warp=5*np.sin(xx*.03),tone=.14+.03*nn);k=yy>S_;im[k]=c[k]
    c,_,_=cells(SH,W,27,22,hx('7a2c3c a84850 cc6c64 e4907c f2b298 fcd2b8 ffeadb'),(90,24,48),seed=9,nuc=None,jit=.4,lw=1.,tone=.04-.0008*(yy-140));k=yy>S_+44;im[k]=c[k]
    r=np.random.default_rng(3)
    for gy in range(154,300,20):
        for gx in range(8,W,25):
            x,y=gx+r.uniform(-4,4)+(gy//20%2)*12,gy+r.uniform(-3,3)
            if y<D[0,int(cl(x/W)*(W-1))]-12:cv2.ellipse(im,(int(x),int(y)),(6,5),20,0,360,(70,20,60),-1);cv2.ellipse(im,(int(x),int(y)),(5,4),20,0,360,(130,56,110),-1);im[int(y)-2:int(y),int(x)-3:int(x)]=(206,140,180)
    w=9*np.sin(xx*.02+1)+5*np.sin(xx*.05+yy*.02);v=.40+.13*np.sin((yy+w)*.36+2.6*nn)+.05*n+.05*nn;k=yy>D;im[k]=rp(v,'101a3c 1a2a58 283e78 3c5a98 5a7cb6 86a6d2')[k];e=np.abs(yy-D)<2;im[e]=(255,220,196);im[np.abs(yy-D-3)<1.2]=(16,16,44);im[np.abs(yy-S_)<1.2]=(110,60,50);return im,S_[0]
SEC,SURF=_sec()
VA,VB=580,694;_r=np.random.default_rng(5);RBCS=[(_r.uniform(0,W+44),_r.uniform(16,96),int(_r.integers(8)),_r.uniform(56,96),_r.uniform(1.2,1.7)) for _ in range(26)]
HK=[(62,352),(152,384),(242,346)]
def _nerve(i):
    x,y=HK[i];s=1 if i<2 else -1;return np.concatenate([bez([(x+40*s,SH+10),(x+30*s,650),(x+44*s,520),(x+38*s,430),(x+40*s,y+20)],30),bez([(x+40*s,y+20),(x+40*s,y-26),(x+4*s,y-30),(x,y-4)],14)])
NRV=[_nerve(i) for i in range(3)]
for i,P in enumerate(NRV):
    x,y=HK[i];s=1 if i<2 else -1
    for a,b in((30,60),(-16,54),(8,72)):
        z=bez([(x+20*s,y-24),(x+a*.6,y-44),(x+a,y-24-b)],14).astype(np.int32)
        for w_,c in((5,INK),(3,(222,176,96)),(1,(255,240,190))):cv2.polylines(SEC,[z],False,c,w_)
    for w_,c in((13,INK),(10,(150,96,40)),(7,(226,180,100)),(3,(255,242,200))):cv2.polylines(SEC,[P.astype(np.int32)],False,c,w_)
def section(t,cy,ringk=0.,flow=0.,rise=0.,cream=0.):
    """tall cut; returns 520-high crop and its top"""
    y0=int(cl(round(cy-H/2),0,SH-H));im=SEC[y0:y0+H].copy();yy=Y+y0;w=4*np.sin(X*.035+1);k=(yy>VA+w)&(yy<VB+w)
    if k.any():
        im[k]=rp(.42+.12*np.cos((yy-(VA+VB)/2-w)/60*1.4)+.05*n6+.03*n2,'2c0414 5c0c24 8c1a34 b83244 dc5a58 f08c78',.9)[k]
        for s,e in((-1,VA),(1,VB)):
            d=(yy-e-w)*s;q=(d>0)&(d<13);im[q]=rp(.62+.24*np.sin(X*.24+1.5*(s>0))-.02*d,'5c1c3c 9c3c58 d06c78 f0a098 ffd4c0')[q];im[np.abs(d)<1.4]=INK;im[np.abs(d-13)<1.2]=INK
        for x,y,j,v_,s in RBCS:
            x=(x+t*v_)%(W+44)-22;a=VA+y+3*math.sin(t*1.7+x*.03)-y0
            if -20<a<H+20:q=kit.RB[0][(j+int(t*3))%8];M.spr(im,cv2.resize(q,None,fx=s,fy=s,interpolation=0),x,a)
    for i in range(int(22*flow)):x=(i*53+t*(70+i%5*9))%(W+40)-20;dot(im,x,VA+14+(i*37)%84+4*math.sin(t*2+i)-y0,4)
    if cream>0:
        a=SURF-(15+3*np.sin(np.arange(W)*.05+1)+2*np.sin(np.arange(W)*.13))*cream;k=(yy>a[None])&(yy<SURF[None]);im[k]=rp(.70+.10*np.sin(X*.12+Y*.3)+.03*n2,'8ca4bc b8ccdc dce8f0 f4fafc ffffff')[k];im[np.abs(yy-a[None])<1]=(96,116,140)
    if rise>0:
        for i in range(24):
            u=(t*.34+i*.618)%1;b=i%3;x1,y1=HK[b][0]+(i%5-2)*17,HK[b][1]+34
            if u<rise:x=lp(20+(i*47)%260,x1,ss(u,0,.7))+7*math.sin(u*9+i);dot(im,x,lp(VA+20,y1-70,u)-y0,4)
    for i,(x,y) in enumerate(HK):
        if -90<y-y0<H+20:
            if ringk>0:
                P=NRV[i][::-1]
                for r in range(3):
                    j=int(((t*.9+i*.17+r/3)%1)*(len(P)-5));p=(P[j:j+4]-np.array([0,y0])).astype(np.int32);cv2.polylines(im,[p],False,(255,120,80),7);cv2.polylines(im,[p],False,(255,255,235),3)
            bell(im,x,y-y0,84,t,ringk if ringk>0 else .06,i*.21)
    return im,y0
def bigbell(t,k):
    v=.42+.10*np.sin(Y*.05+1.2*np.sin(X*.02+t*2))+.06*n6+.02*n2-.14*((Y-260)/260)**2;im=rp(v,'2c0414 5c0c24 8c1a34 b83244 dc5a58 f08c78',.9)
    for x,y,j,v_,s in RBCS:
        for o in(0,1,2):
            xx=(x+o*120+t*v_*2)%(W+60)-30;yy=(y-16)*2.0+o*170+6*math.sin(t*2+x)
            q=kit.RB[0][(j+o+int(t*3))%8]
            if (j+o)%2:M.spr(im,cv2.resize(q,None,fx=s*1.35,fy=s*1.35,interpolation=0),xx,yy)
    P=np.concatenate([bez([(306,-20),(270,30),(220,60),(170,60)],16),bez([(170,60),(150,62),(150,100),(150,134)],8)]).astype(np.int32)
    for w_,c in((19,INK),(15,(150,96,40)),(10,(226,180,100)),(4,(255,242,200))):cv2.polylines(im,[P],False,c,w_)
    bell(im,150,132,268,t,k,.0,False,1.9)
    for r in range(3):
        u=(t*1.9+r/3)%1
        for a0,a1 in((-30,30),(150,210)):cv2.ellipse(im,(150,226),(int(112+70*u),)*2,0,a0,a1,(255,240,170) if u<.5 else (250,170,90),3 if u<.4 else 1)
    for i in range(20):x=(i*71+t*(120+i%5*14))%(W+60)-30;dot(im,x,60+(i*89)%400+8*math.sin(t*3+i),6 if i%3 else 8)
    return im
# ------------------------------------------------ through the shirt to the liver
TOR,LIV,LPX=MAN['tor'],MAN['liv'],MAN['lpix']
LCY,LCX=[float(q.mean()) for q in np.nonzero(LIV['m'])];LCY+=4
def torso(t,go,win):
    im=ROOMB.copy();shadow(im,TOR['m'],150,270,1.,0,12,.72);put(im,TOR['im'],TOR['m'],150,270);dy=20;x,y=LCX,LCY+dy;P=bez([(262,250),(250,214),(214,196),(166,206),(152,250),(142,262),(x+8,y-6)],50)
    if win>0:
        d=np.hypot(X-x,Y-y);R=64*win;k=d<R;im[k]=rp(.30+.05*n20+.02*n2+.22*np.exp(-(d/50)**2),'1c0c30 34184c 502c68 744888 9c6ca8')[k];m=warp(LIV['m'],150,270,1.,0,(W,H))&k;put_=np.zeros_like(im);put(put_,LIV['im'],LIV['m'],150,270);im[m]=put_[m]
        for r_,c in((R+3,INK),(R+1,(236,176,64)),(R,(255,236,160))):cv2.circle(im,(int(x),int(y)),int(r_),c,2)
    n=int(len(P)*go)
    if n>1:
        for w_,c in((7,(90,8,24)),(4,(226,60,60)),(1,(255,190,160))):cv2.polylines(im,[P[:n].astype(np.int32)],False,c,w_)
        for i in range(5):u=(n-1)-((t*30+i*7)%max(1,n-1));dot(im,*P[int(cl(u,0,n-1))],2)
        dot(im,*P[n-1],5)
    return im,(x,y)
MINT=rp(.60+.05*n20+.015*n2+.22*np.exp(-(((X-140)/130)**2+((Y-200)/170)**2)),'4c9490 70b0a8 94cabe b8e0d2 d8f2e6 f0fcf4')
F_=ORG['far'];_gl=lambda d:glassy(d,'4c2030 74384a 9c5866 c08088 dcaaac f0d0cc fff0ea');LG,OG=_gl(F_['liv']),_gl(F_['org'])
def over(im,d,al=None,k=None):
    m=d['m'] if al is None else d['m']&(BB<al)
    if k is not None:m=m&k
    im[m]=d['im'][m]
def along(P,u):P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return np.interp(cl(u)*l[-1],l,P[:,0]),np.interp(cl(u)*l[-1],l,P[:,1])
def organs(t,gl,show,blk=0.):
    """his liver from the front, gold pipes shine through"""
    im=MINT.copy();du,gb=(F_['duct'],F_['gb']) if blk<.6 else (F_['ductB'],F_['gbB']);m=F_['liv']['m']|F_['org']['m']|gb['m'];dim(im,np.roll(np.roll(m,10,0),8,1)&~m,.72)
    over(im,F_['liv']);over(im,F_['org']);over(im,LG,gl);over(im,OG,gl*.8)
    d=np.hypot(X-190,Y-150);q=du['m']&(d<show*330);outline(im,q,(120,60,10));im[q]=du['im'][q];over(im,gb,None,d<show*330)
    if show>.5 and blk<.6:
        for i,(P,r) in enumerate(F_['p']['tree']):
            if len(P)>2:dot(im,*along(P[::-1],(t*.8+i*.37)%1),1)
        for i in range(8):dot(im,*along(F_['p']['cb'],(i/8+t*.55)%1),3)
    if blk>0:
        x,y=along(F_['p']['cb'],.86);plug(im,x,y,18,10,blk,t)
    return im
def plug(im,x,y,w,h,q,t):
    """a stopper slams across the pipe"""
    x=x+70*(1-min(1,q*1.6))**2;k=(np.abs(X-x)<w)&(np.abs(Y-y)<h);im[k]=rp(.55-.022*(Y-y)*10/h-.10*((X-x+w)%12<2)+.03*n2,'0c0a18 201c34 3a3654 5e5a7c 8c8aac c4c4dc')[k];outline(im,k,(10,6,16));k=(np.abs(X-x)<w-3)&(np.abs(Y-y)<2);im[k]=(236,70,70)
# ------------------------------------------------ behind the block : pipe, liver cells, river of blood on top
def _tree():
    T=[([(150,560),(150,470),(148,400),(150,352)],19)]
    for s in(-1,1):
        T.append(([(150,356),(150+22*s,326),(150+58*s,306),(150+72*s,268)],13))
        for a,b in((30,1),(-34,2)):
            T.append(([(150+72*s,272),(150+(72+a*.7)*s,240),(150+(72+a)*s,206),(150+(72+a)*s,150)],7.5))
    T.append(([(150,352),(150,300),(150,240),(150,150)],7.5));return T
def _over():
    d=np.full((H,W),99.)
    for P,r in _tree():e,_=polyd(X,Y,bez(P,24));d=np.minimum(d,e-r)
    c,i,g=cells(H,W,40,34,hx('3c0f14 642024 8c3630 b05440 cc7858 e4a07c f4c8a4'),(44,10,20),seed=11,jit=.36,lw=1.2,tone=.03+.03*n20);im=c.astype(np.uint8);n=i.max()+1;cnt=np.maximum(1,np.bincount(i.ravel(),minlength=n));cx=np.bincount(i.ravel(),X.ravel(),n)/cnt;cy=np.bincount(i.ravel(),Y.ravel(),n)/cnt
    for j in range(n):
        if cnt[j]>300:
            x,y=int(cx[j]),int(cy[j])
            if d[min(H-1,y),min(W-1,x)]>9:cv2.circle(im,(x,y),8,(40,14,50),-1);cv2.circle(im,(x,y),7,(96,50,120),-1);cv2.circle(im,(x-2,y-2),3,(176,124,190),-1)
    k=(d<6)&(d>=0);im[k]=rp(.72-.07*d+.12*np.sin(X*.35+Y*.35),'7c4a2c b47c4c dcae78 f6d8a8 fff2d4')[k];im[np.abs(d-6)<.9]=INK;im[np.abs(d)<.9]=INK;return im,d
OVR,OD=_over();RY=104
def overflow(t,lev,spill,blk=1.):
    """lev = height of the gold in the pipe (world y)"""
    im=OVR.copy();k=OD<-.5;im[k]=rp(.30+.05*n6+.02*n2,'5a3c34 7c5a4a a07c64 c4a488')[k];s=lev+2.5*np.sin(X*.12+t*6);k=(OD<-.5)&(Y>s);im[k]=rp(.55+.10*np.sin(X*.2+Y*.05-t*5)+.06*n6-.012*np.maximum(0,OD+7),GLD)[k];k&=(np.abs(Y-s)<2.2);im[k]=(255,250,206)
    w=4*np.sin(X*.04+t*1.5);r=Y<RY+w;im[r]=rp(.44+.14*np.cos((Y-50)/52.*1.3)+.05*n6+.03*n2,'2c0414 5c0c24 8c1a34 b83244 dc5a58 f08c78',.9)[r];d=Y-RY-w;q=(d>=0)&(d<11);gap=OD<1.5;im[q]=rp(.62+.24*np.sin(X*.24)-.02*d,'5c1c3c 9c3c58 d06c78 f0a098 ffd4c0')[q];im[np.abs(d)<1.3]=INK;im[np.abs(d-11)<1.1]=INK
    for x,y,j,v_,s_ in RBCS:x=(x+t*v_*1.3)%(W+44)-22;qq=kit.RB[0][(j+int(t*3))%8];M.spr(im,cv2.resize(qq,None,fx=s_,fy=s_,interpolation=0),x,y-6+3*math.sin(t*2+x*.03))
    if spill>0:
        T5=[48-0,108-20+0,150,212,252];T5=[150+72*a+b for a,b in((-1,-30),(-1,34),(1,-34),(1,30))]+[150]
        for i in range(int(46*spill)):
            u=(t*.9+i*.618)%1;x0=T5[i%5]+(i%3-1)*3;x=x0+190*max(0,u-.3)**1.4;y=lp(168,96,min(1,u/.3)) if u<.3 else 96-22-(i*29)%58*min(1,(u-.3)*3);dot(im,x,y,4)
    for i in range(16):
        y=560-((t*40+i*37)%430)
        if y>lev+8:dot(im,150+10*math.sin(i*2+t),y,2) if y>352 else None
    if blk>0:plug(im,150,462,31,15,blk,t)
    return im
# ------------------------------------------------ all over his body
BP=[(83,196),(218,196),(104,118),(196,118),(150,150),(150,214),(126,316),(176,316),(122,408),(180,408)]
def allover(t,q):
    im=PLT.copy();shadow(im,GFR['m'],150,262,1.,0,10,.72);put(im,GFR['im'],GFR['m'],150,262)
    for j,(x,y) in enumerate(BP):   # red threads from the heart outward
        cv2.polylines(im,[bez([(150,140),((150+x)/2,(150+y)/2-6),(x,y+4)],12).astype(np.int32)],False,(200,50,70),2)
    for i in range(30):
        b=BP[i%10];u=(t*.8+i*.37)%1
        if q>u*.6:P=bez([(150,140),((150+b[0])/2,(150+b[1])/2-6),(b[0],b[1]+4)],12);dot(im,*P[int(u*11)],2)
    for j,(x,y) in enumerate(BP):
        k=ss(q,.05+j*.07,.2+j*.07)
        if k>0:bell(im,x,y-6,38*k+2,t,1.,j*.13)
    return im

# ------------------------------------------------ the bell board
def _cell(lit):
    im=rp(.62+.03*n2+.03*n20-.26*((X%60)<2)+.10*(((X-2)%60)<3)+.02*np.sin(Y*.09+4*n20),'5c7484 88a2ae b0c6cc d2e2e2 eaf4f0 fcfffa');k=(np.abs(X-150)<112)&(Y>188)&(Y<372)|((np.hypot((X-150)/112.,(Y-190)/46.)<1)&(Y<=190));o=cv2.dilate(k.astype(np.uint8),np.ones((13,13)))>0
    im[o&~k]=rp(.55+.02*n2-.0016*(Y-250)-.0012*(X-150)+.05*np.sin(Y*.7),'4a200c 7a3c18 a86030 cc8850 e8b480')[o&~k];outline(im,o);im[k]=rp((.40 if lit else .22)+.05*n20+.02*n2+(.34 if lit else .12)*np.exp(-(((X-150)/80)**2+((Y-270)/80)**2))-.18*(Y<200),'0c1030 182254 283c80 4060a8 6c90cc a8c8ec')[k];outline(im,o&~k&(cv2.erode(o.astype(np.uint8),np.ones((3,3)))==0));return im
NICHE=(np.abs(X-150)<112)&(Y>188)&(Y<372)|((np.hypot((X-150)/112.,(Y-190)/46.)<1)&(Y<=190))
CELLB=[_cell(0),_cell(1)]
NAMES=['LIVER','KIDNEYS','THYROID','LOW IRON','BLOOD DISEASE','NEW TABLET']
def _item(im,i,t):
    b=1+.02*math.sin(t*4)
    if i==0:
        m=F_['liv']['m']|F_['gb']['m'];a=F_['liv']['im'].copy();a[F_['gb']['m']]=F_['gb']['im'][F_['gb']['m']];put(im,a,m,152,318,.62*b)
    if i==1:
        d=ORG['kid']
        if 'c' not in d:
            h,w=d['m'].shape;x=np.arange(w)[None]*300/w;m=d['m']&(x>112*1.);_n,l=cv2.connectedComponents(m.astype(np.uint8));z=np.bincount(l.ravel());z[0]=0;d['c']=(l==z.argmax());ys,xs=np.nonzero(d['c']);d['o']=(xs.mean()-w/2,ys.mean()-h/2)
        for s in(1,-1):a,m=(d['im'],d['c']) if s>0 else (d['im'][:,::-1],d['c'][:,::-1]);sc=.60*b;x0=150+52*s;y0=272-(4 if s>0 else -4);put(im,a,m,x0-d['o'][0]*s*sc,y0-d['o'][1]*sc,sc)
    if i==2:put(im,ORG['thy']['im'],ORG['thy']['m'],150,276,196./ORG['thy']['m'].shape[0]*b)
    if i in(3,4):
        q=np.hypot(X-150,Y-274);k=q<80;im[k]=rp(.42+.08*n20+.03*n2,'2c0414 5c0c24 8c1a34 b83244 dc5a58' if i==4 else '5c3440 8c5460 b88088 d8a8a8 f0d0c8')[k];C=im.copy();r=np.random.default_rng(4)
        for j in range(8 if i==3 else 34):
            x=70+((r.uniform(0,160)+t*(16 if i==3 else 9))%160);y=200+r.uniform(0,148);z=kit.RB[0][int(r.integers(3) if i==4 else j%2)];s=r.uniform(1.5,1.9) if i==4 else 1.35;z=cv2.resize(z,None,fx=s,fy=s,interpolation=0)
            if i==3:z=z.copy();z[...,:3]=np.clip(z[...,:3]*.45+np.array([134,100,104]),0,255).astype(np.uint8)
            M.spr(C,z,x,y)
        im[k]=C[k]
        for a,c,w in((82,INK,5),(82,(236,176,64),3)):cv2.circle(im,(150,274),a,c,w)
    if i==5:put(im,ORG['tab']['im'],ORG['tab']['m'],150,280+3*math.sin(t*3),.98)
def cell(i,t,ring):
    im=CELLB[int(ring>.3)].copy();z=im.copy();_item(im,i,t);im[~NICHE]=z[~NICHE];bell(im,150,104,86,t,ring,i*.23)
    P=bez([(150,82),(130,78),(150,90),(170,82),(150,106)],20).astype(np.int32)
    for w_,c in((7,INK),(5,(96,104,120)),(2,(220,228,236))):cv2.polylines(im,[P],False,c,w_)
    im[76:82,96:204]=(96,104,120);cv2.rectangle(im,(95,75),(204,82),INK,1);n=NAMES[i];w=len(n)*13+18;x0=150-w//2;im[388:424,x0+3:x0+w+3]=(im[388:424,x0+3:x0+w+3]*.6).astype(np.uint8);cv2.rectangle(im,(x0,384),(x0+w,420),INK,-1);k=(X>=x0+2)&(X<=x0+w-2)&(Y>=386)&(Y<=418);im[k]=rp(.62-.012*(Y-402)+.02*n2,'7a4410 a8661a cf8c28 ecb040 fcd060 ffe688')[k];txt(im,(151,403),n,VT(32),(40,18,8),'mm');return im
def board(t,on):
    """all six at half size"""
    o=CELLB[0].copy();o[:]=o[430:431,100:101]
    for i in range(6):a=cell(i,t,1. if on(i) else .04)[60:434];a=cv2.resize(a,(130,142),interpolation=cv2.INTER_AREA);x,y=20+(i%2)*130,62+(i//2)*146;o[y:y+142,x:x+130]=a
    return o
# ------------------------------------------------ one tube of blood, five answers
TBG=rp(.60+.04*n20+.02*n2+.16*np.exp(-(((X-90)/120)**2+((Y-190)/170)**2)),'6c4a7c 8c6a9c b090bc d0b6d6 e8d6e8 f8eef6')
TESTS=['BLOOD COUNT','LIVER','KIDNEYS','THYROID','IRON']
def tube(t,fill,n):
    im=TBG.copy();x0,x1,y0,y1=34,94,118,396;cx=64;r=30;k=(X>x0+8)&(X<x1+16)&(Y>y0+10)&(Y<y1+8)&(BB<.8);dim(im,k,.75);tb=(np.abs(X-cx)<r)&(Y>y0)&(Y<y1-r)|((np.hypot(X-cx,Y-(y1-r))<r)&(Y>=y1-r));u=(X-cx)/r;im[tb]=rp(.66-.16*u+.03*n2,'5c7ca0 88a8c8 b8d4e6 dceef6 f8fdff')[tb];lv=lp(y1,168,fill)+3*np.sin(X*.12+t*6)*(1.2-fill);k=tb&(Y>lv)&(np.abs(u)<.9);im[k]=rp(.50-.20*u+.05*n6+.03*n2,'2a0410 4c0818 780f22 a41c2e c83440 e65c58')[k];q=k&(np.abs(Y-lv)<2);im[q]=(246,130,116)
    if fill>0 and fill<1:q=(np.abs(X-cx)<3)&(Y>y0)&(Y<lv);im[q]=(190,34,50)
    k=tb&(np.abs(u+.6)<.09)&(Y>y0+20)&(Y<y1-34);im[k]=(255,255,255);outline(im,tb);cp=(np.abs(X-cx)<r+6)&(Y>y0-30)&(Y<y0+14);im[cp]=rp(.60-.24*u+.12*np.sin(X*.9)*(Y<y0),'5a2c84 7c48ac a06ccc c49ce4 e8d0f8')[cp];outline(im,cp)
    return im
def ticks(v,p,t,n):
    for i,s in enumerate(TESTS):
        x,y=78,96+i*46;on=n>i;w=184;v[y+3:y+37,x+3:x+w+3]=(v[y+3:y+37,x+3:x+w+3]*.6).astype(np.uint8);v[y-1:y+35,x-1:x+w+1]=INK;v[y:y+34,x:x+w]=(250,246,232) if on else (222,212,224);txt(v,(x+7,y+17),s,VT(32),(30,20,40) if on else (120,104,130),'lm')
        if on:
            k=cl((n-i)*3);P=np.array([(x+w-25,y+17),(x+w-19,y+25),(x+w-8,y+8)],float);P=bez(P,8) if 0 else P
            for c,ww in((INK,7),((40,180,110),4)):cv2.polylines(v,[P[:3 if k>.5 else 2].astype(np.int32)],False,c,ww)
# ------------------------------------------------ red flags
def _pil():
    im=rp(.50+.10*np.sin(X*.03+Y*.05+2*n20)+.04*n6+.02*n2,'101a44 1c2c64 304884 4c68a4 7490c4');px=(X-150)/122.;py=(Y-262)/98.;k=(np.abs(px)**3.4+np.abs(py)**3.4)<1;dim(im,np.roll(np.roll(k,16,0),9,1)&~k,.55);hd=np.exp(-(((X-150)/62)**2+((Y-262)/54)**2)*1.2);v=.74-.12*px*.8-.14*py-.30*hd+.10*np.sin(np.arctan2(py,px)*9+3*n20)*np.clip(np.hypot(px,py)-.45,0,1)+.03*n2;im[k]=rp(v,'3c4c80 5c70a4 8494c4 acbade d0daf0 eef4fc')[k];outline(im,k);d=hd+.10*n20+.05*n6;w=k&(d>.52);im[w]=(im[w]*np.array([.62,.72,.86])).astype(np.uint8);e=k&(np.abs(d-.52)<.022);im[e]=(120,140,190);return im
PILL=_pil()
def pillow(t):
    im=PILL.copy()
    for i in range(16):
        a=i*2.4;r=16+(i*17)%38;x,y=150+r*1.2*math.cos(a),262+r*math.sin(a)
        if (t*1.3+i*.37)%1<.8:cv2.circle(im,(int(x),int(y)),3,(60,90,150),-1);cv2.circle(im,(int(x),int(y)),2,(190,226,250),-1);im[int(y)-1,int(x)-1]=(255,255,255)
    return im
sys.path.append('/home/claude/px/vid/leaningpipe')
_c=pickle.load(open(Q+'a/lp.pkl','rb')) if os.path.exists(Q+'a/lp.pkl') else None
if _c is None:
    import scen as LP
    b=LP.BLT;g=(b@np.array([.3,.59,.11]))/255.;m=(Y<250)[...,None];LP.BLT[:]=np.where(m,rp(g*1.0-.06,TEE),rp(g*1.9,'14181c 2e363e 505c68 7c8a98 b6c0c8'))
    _c=dict(belt=[LP.belt(0,p/12.,0)[0] for p in range(13)],eye={(y,b,g):LP.MP['eyes','P'].draw(yel=y/12.,open=(1.02*o,o),gaze=(g*.35,.1)).copy() for y in range(0,13,3) for b,o in((0,1.),(1,.5),(2,.05)) for g in(-1,0,1)});pickle.dump(_c,open(Q+'a/lp.pkl','wb'))
def belt(t,q):return _c['belt'][int(round(12*cl(q)))].copy()
def eye(t,y):
    b=(t+.5)%2.6;b=2 if b<.06 else (1 if b<.12 else 0);return _c['eye'][(int(round(cl(y)*4))*3,b,int(round(1.2*math.sin(t*1.8))))].copy()
PBG=rp(.60+.04*n20+.02*n2+.2*np.exp(-(((X-150)/110)**2+((Y-190)/160)**2)),'2c6c74 4a9098 74b4b4 a4d4cc d0ece2 f0fcf4')
def her(t):
    im=PBG.copy();d=ORG['her'][1 if t%2.3<.10 else 0];y=300+1.2*math.sin(t*2);shadow(im,d['m'],192,y,1.05,0,12,.72);put(im,d['im'],d['m'],192,y,1.05);return im
def banner(v,q,s,y,col,big=True,x=None):
    if q<=0:return
    k=1+.5*(1-min(1,q/.10));w=int((len(s)*(20 if big else 13)+26));h=int((46 if big else 32)*min(1,q/.06+.2));x=(VW-w)//2 if x is None else x;v[y+4:y+h+4,x+4:x+w+4]=(v[y+4:y+h+4,x+4:x+w+4]*.5).astype(np.uint8);v[y-3:y+h+3,x-3:x+w+3]=INK;v[y-1:y+h+1,x-1:x+w+1]=(255,244,220);v[y+1:y+h-1,x+1:x+w-1]=col
    if q>.06:txt(v,(x+w//2,y+h//2+1),s,VT(48 if big else 32),(255,255,250),'mm')
# ------------------------------------------------ score : five bells
_bt=BEL['tiny'];_bg=[dict(im=np.clip((d['im']@np.array([.3,.59,.11]))[...,None]*np.array([.42,.44,.56])+20,0,255).astype(np.uint8),m=d['m']) for d in _bt]
def hud(v,t,n,q=1.):
    x,y,w,h=10,int(lp(-50,24,q)),186,34
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(v[y+3:y+h+3,x+3:x+w+3]*.5).astype(np.uint8);v[y-2:y+h+2,x-2:x+w+2]=INK;v[y:y+h,x:x+w]=(52,26,60);v[y:y+2,x:x+w]=(250,190,80);txt(v,(x+8,y+18),'ITCH',VT(32),(255,226,150),'lm')
    for i in range(5):
        on=n>i+.5;d=(_bt if on else _bg)[int(round(4+(2.2*math.sin((t*2.4+i*.23)*2*math.pi) if on else 0)))];put(v,d['im'],d['m'],x+76+i*24,y+18,1.)
