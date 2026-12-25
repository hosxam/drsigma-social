"""farend: a scaphoid is fed from its far end, a hairline crack cuts the pipe, and the day-one film is clean."""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/farend"]
from kit import *
import kit,paint as PT,facea as FA
V_='/home/claude/px/vid/farend/';pk=lambda n:pickle.load(open(V_+'a/'+n+'.pkl','rb'))
C,DUR=cues('farend',dict(xr=('and the',0,-.10),clean=('is clean',0,0),why=('so why',0,-.12),stick=('stick your',0,-.12),under=('under the',0,-.06),bone=('sits a',0,-.12),size=('the size',0,-.04),name=('the scaphoid',0,-.06),strange=('and it',0,-.08),most=('most of',0,-.12),runs=('and runs',0,-.04),armend=('so the',0,-.08),whatever=('gets whatever',0,0),falls=('now he',0,-.14),crack=('a crack',0,-.12),across=('across the',0,-.04),thin=('as thin',0,-.06),cut=('and the',1,-.06),half1=('one half',0,-.06),half2=('the other',0,-.08),die=('and that',0,-.06),day=('and the',2,.06),halves=('the halves',0,-.04),gap=('so theres',0,-.06),press=('but press',0,-.12),pulls=('he pulls',0,-.05),matters=('that matters',0,-.12),nofx=('no fracture',0,-.12),no=('no',2,-.02),treat=('treat it',0,-.12),splint=('a thumb',0,-.05),mri=('and an',0,-.10),said=('the picture',0,-.12),face=('his face',0,-.12)),tail=1.05)
c=C;LOOP=round(DUR-.46,3);HIT=.40;TL=np.tile(B8+.5,(90,80));TQ=TL[:H,:W]
TEAL=(20,150,138);AM=(226,150,30);BL=(60,120,214);COR=(214,66,80)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def kf(t,K_):return float(np.interp(t,[a for a,_ in K_],[b for _,b in K_]))
def blit(im,a,m,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=m.shape;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    s=(slice(y0-y,y1-y),slice(x0-x,x1-x));k=m[s]
    if al<1:k=k&(TQ[y0:y1,x0:x1]<al)
    im[y0:y1,x0:x1][k]=a[s][k]
def ring(im,x,y,r,cc,w=2):cv2.circle(im,(int(x),int(y)),int(r),(20,12,24),w+2);cv2.circle(im,(int(x),int(y)),int(r),cc,w)
def rampf(v,p,di=.8):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+PT.bb(h,w)*di),0,len(p)-1).astype(int)].astype(np.uint8)
# ------------------------------------------------ blood score, one tube for each end of the bone
FT_=[(0,10),(c['why']+.1,10),(c['stick'],10),(c['cut'],10),(DUR,10)]
AT_=[(0,8),(c['why']+.1,8),(c['why']+1.9,1),(c['stick'],1),(c['stick']+.01,7),(c['armend'],7),(c['whatever']+.4,5),(c['cut'],5),(c['cut']+.35,1.6),(c['half2'],1.6),(c['half2']+.7,.6),(c['die']+.5,0),(DUR,0)]
def tube(v,x,y,w,val,cc,t,ph):
    v[y:y+14,x:x+w]=(14,8,18);v[y+1:y+13,x+1:x+w-1]=(58,30,44);n=int((w-4)*val/10)
    if n>0:
        q=v[y+2:y+12,x+2:x+2+n];q[:]=cc;q[:3]=np.minimum(255,np.array(cc)+48);q[-2:]=(np.array(cc)*.66).astype(int);s=(np.arange(n)-int(t*34)+ph)%17<2;q[4:6][:,s]=(255,214,206)
    v[y+2:y+4,x+3:x+w-3:4]=np.minimum(255,v[y+2:y+4,x+3:x+w-3:4].astype(int)+30).astype(np.uint8)
def hud(v,t,t0):
    y=int(lp(-66,22,ss(t,t0,t0+.18)));x=12;w=VW-24;h=52;a,b=max(0,y),max(0,y+h)
    if b<=a:return
    v[a+3:b+3,x+3:x+w+3]=(v[a+3:b+3,x+3:x+w+3]*.4).astype(np.uint8);v[a:b,x:x+w]=(250,226,196);v[a+2:b-2,x+2:x+w-2]=(38,16,32)
    if y<0:return
    f,k=kf(t,FT_),kf(t,AT_);v[y+h-1:y+h+23,x+w-82:x+w]=(250,226,196);v[y+h-2:y+h+21,x+w-80:x+w-2]=(176,30,44);txt(v,(x+w-73,y+h-7),'BLOOD',VT(32),(255,238,216))
    for i,(nm,val) in enumerate((('THUMB END',f),('ARM END',k))):
        yy=y+4+i*24;txt(v,(x+8,yy-6),nm,VT(32),(255,238,216) if val>1.7 or int(t*2)%2 else (255,150,140));tube(v,x+134,yy+5,w-144,val,(222,52,58) if val>4 else (236,140,40) if val>1.7 else (150,150,170),t,i*7)
# ------------------------------------------------ street
FL_=pk('fall');FB=FL_['bg'];NF=len(FL_['f'])
def street(t,q):
    """q = seconds since the start of the stumble; hand meets the ground at q=.62"""
    i=13*(cl(q/.62)**1.25) if q<.62 else 13+7*ss(q,.62,1.25);f=FL_['f'][int(round(min(i,NF-1)))];im=FB.copy();sh=f['sh'];im[sh]=(im[sh]*.58).astype(np.uint8);x,y=f['o'];h,w=f['m'].shape;d=im[y:y+h,x:x+w];d[f['m']]=f['im'][f['m']]
    hx_,hy=f['hand'];z=q-.62
    if q<.62:
        for j in range(5):yy=int(hy-60+j*30+8*math.sin(j*9));xx=int(hx_+70+j*24-q*60);cv2.line(im,(xx,yy),(xx+26,yy-12),(236,250,246),2)
    if 0<=z<.8:
        r=np.random.default_rng(3)
        for j in range(30):
            a=r.uniform(-math.pi,0);s=r.uniform(20,110);px_,py=hx_+math.cos(a)*s*z*1.6,hy+6+math.sin(a)*s*.7*z+90*z*z
            if z<r.uniform(.35,.8):cv2.circle(im,(int(px_),int(py)),int(1+3*(1-z)),(246,232,214) if j%3 else (190,168,170),-1)
        for j in range(8):
            a=math.pi*(1.02+j*.137);r0,r1=16+60*z,30+72*z
            if z<.26:cv2.line(im,(int(hx_+r0*math.cos(a)),int(hy+4+r0*math.sin(a)*.8)),(int(hx_+r1*math.cos(a)),int(hy+4+r1*math.sin(a)*.8)),(255,236,120),3)
    for j in range(16):xx=(j*67+t*11)%340;yy=(j*97-t*7)%560;im[int(yy)%560,int(xx)%340]=(250,250,230)
    return im,(hx_,hy)
def vbig(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A_=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A_,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
SL=[PT.skin(o,sleeve=-.62) for o in pk('slam')];SLM=[o['m'] for o in pk('slam')]
# ------------------------------------------------ x-ray and light box
XR=pk('xray');XP=hx('04070a 08100f 0e1a19 162826 203936 2d4d48 3e645d 547d74 6f978c 8eb0a4 aec8bc ccdcd0 e4ece2 f8faf4')
XF,XN=rampf(XR['far'],XP),rampf(XR['near'],XP);BXY=(24,66,252,398)
def boxbg():
    im=rampf(np.clip(.42+.05*noise(H,W,30,4)+.10*(1-Y_/H),0,.99),hx('2a1406 4a260c 6e3c12 92561c b2722a cc9040 e0ac5c f0c680'));x0,y0,w,h=BXY
    for i in range(0,H,40):im[i:i+2]=(im[i:i+2]*.80).astype(np.uint8);o=20*((i//40)%2);im[i:i+40,o::40]=(im[i:i+40,o::40]*.80).astype(np.uint8)
    im[y0-12:y0+h+16,x0-10:x0+w+16]=(im[y0-12:y0+h+16,x0-10:x0+w+16]*.5).astype(np.uint8);im[y0-16:y0+h+10,x0-13:x0+w+13]=(36,30,44);im[y0-14:y0+h+8,x0-11:x0+w+11]=(176,180,192);im[y0-14:y0-11,x0-11:x0+w+11]=(232,236,240);im[y0-7:y0+h+2,x0-5:x0+w+5]=(36,30,44)
    g=.93+.05*noise(H,W,40,9);s=rampf(np.clip(g,0,.99),hx('b8d0d0 cfe2de e2f0ea f0f8f2 fcfffa'));im[y0-5:y0+h,x0-3:x0+w+3]=s[y0-5:y0+h,x0-3:x0+w+3]
    for x in(x0+34,x0+w-70):im[y0-12:y0+4,x:x+36]=(36,30,44);im[y0-10:y0+2,x+2:x+34]=(120,126,142);im[y0-10:y0-7,x+2:x+34]=(196,202,212)
    return im
BOXB=boxbg();FILM_=XF[62:62+376,18:18+232].copy();FILM_[:3]=FILM_[-3:]=(20,30,30);FILM_[:,:3]=FILM_[:,-3:]=(20,30,30);txt(FILM_,(12,344),'L',VT(32),(226,236,226))
def tick(im,x,y,q):
    if q<=0:return
    r=int(20*(1+.35*max(0,1-q/.16))*cl(q/.08));cv2.circle(im,(x+2,y+3),r+2,(14,20,20),-1);cv2.circle(im,(x,y),r+2,(14,30,24),-1);cv2.circle(im,(x,y),r,(34,168,104),-1);cv2.circle(im,(x,y),max(1,r-3),(52,196,124),2)
    if q>.08:
        k=cl((q-.08)/.14);P=[(x-10,y),(x-3,y+8),(x+11,y-8)];a=min(1,k*2);cv2.line(im,P[0],(int(lp(P[0][0],P[1][0],a)),int(lp(P[0][1],P[1][1],a))),(255,255,250),5)
        if k>.5:b=k*2-1;cv2.line(im,P[1],(int(lp(P[1][0],P[2][0],b)),int(lp(P[1][1],P[2][1],b))),(255,255,250),5)
def box(t,t0,tk=None,scan=None):
    im=BOXB.copy();q=t-t0;d=int(-420*(1-cl(q/.22))**2+ (7*math.exp(-(q-.22)*9)*math.sin((q-.22)*34) if q>.22 else 0));x=BXY[0]+10;y=BXY[1]+4+d;blit(im,FILM_,np.ones(FILM_.shape[:2],bool),x,y)
    j=int((t*62)%520);s=im[max(66,j-2):j+1,BXY[0]:BXY[0]+BXY[2]] if 70<j<460 else None
    if s is not None:s[:]=np.minimum(255,s.astype(int)+16).astype(np.uint8)
    if tk is not None:tick(im,226,404,t-tk)
    return im
_w=XR['P']['near'];_e=np.array(_w['PD'])-np.array(_w['PP']);_e/=np.linalg.norm(_e);NS=((X_-_w['WA'][0])*_e[0]+(Y_-_w['WA'][1])*_e[1]);NT_=(-(X_-_w['WA'][0])*_e[1]+(Y_-_w['WA'][1])*_e[0]);NCK=NS+3.*np.sin(NT_*.16)+1.5*np.sin(NT_*.45);SCN=XR['scn'];SCE=SCN&~(cv2.erode(SCN.astype(np.uint8),np.ones((3,3),np.uint8))>0)
def xnear(t):
    im=XN.copy();r=np.random.default_rng(int(t*12));k=r.integers(0,H*W,260);im.reshape(-1,3)[k]=np.minimum(255,im.reshape(-1,3)[k].astype(int)+14).astype(np.uint8);return im
# ------------------------------------------------ the hand on the couch
TH=[(PT.skin(o),o['m']) for o in pk('thumb')];NR=[(PT.skin(o),o['m']) for o in pk('near')];NRR=[(PT.skin(o,red=.16),o['m']) for o in pk('near')]
def couch():
    v=.50+.05*noise(H,W,34,2)+.03*noise(H,W,5,3)+.16*(1-Y_/H);v-=.07*(np.abs(((X_+.35*Y_)%86)-43)<1.2)+.05*(np.abs(((X_+.35*Y_)%86)-45.5)<1.2)*-1;im=rampf(np.clip(v,0,.99),hx('06201e 0a302c 10423c 18584e 226e62 308678 4a9e8e 70b8a8 9cd0c2'));return im
CO=couch();FARC=((2.75,2.7,-1.),25);HOL=(143,277)
def shadow(im,m,dx=9,dy=7,f=.55):s=np.zeros_like(m);s[dy:,dx:]=m[:-dy,:-dx];s&=~m;im[s]=(im[s]*f).astype(np.uint8)
def handfar(t,k):
    im=CO.copy();a,m=TH[int(round(cl(k)*7))];shadow(im,m);im[m]=a[m];return im
def handnear(t,p=0.,red=0.,dx=0,dy=0,rot=0.):
    im=CO.copy();a,m=(NRR if red>.3 else NR)[int(round(cl(p)*4))]
    if dx or dy or rot:
        A_=cv2.getRotationMatrix2D((150,520),rot,1.);A_[0,2]+=dx;A_[1,2]+=dy;a=cv2.warpAffine(a,A_,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A_,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0
    shadow(im,m);im[m]=a[m];return im
_p=pk('pull');PU,PUM=PT.skin(_p,red=.10),_p['m'];BN,CT=pk('bnear'),pk('cut')
INS=rampf(np.clip(.30+.07*noise(H,W,20,5)+.30*np.exp(-(((X_-130)/90)**2+((Y_-265)/110)**2)),0,.99),hx('0c0a1c 160f2c 22163e 301f52 3e2a66 4e387a'))
def bnear():
    im=INS.copy();m=NR[0][1];d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);g=np.exp(-d/7.)*m;k=g>TQ*.95;im[k]=np.clip(im[k]*.5+np.array([226,120,96])*.62,0,255).astype(np.uint8);im[~m]=CO[~m];im[m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0)]=(255,196,168)
    s=dil(BN['m'],3)&~BN['m'];im[s&m]=(14,8,24);im[BN['m']]=BN['im'][BN['m']];return im
BNI=bnear();SCI=BN['names'].index('scaphoid');SCM=BN['pid']==SCI
def smooth(P,n=70):
    P=np.array(P,float);Q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]);o=[]
    for i in range(1,len(Q)-2):
        u=np.linspace(0,1,14,endpoint=False)[:,None];a,b,c_,d=Q[i-1:i+3];o.append(.5*(2*b+(c_-a)*u+(2*a-5*b+4*c_-d)*u*u+(3*b-a-3*c_+d)*u**3))
    o=np.concatenate(o+[P[-1:]]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];s=np.linspace(0,L[-1],n);return np.stack([np.interp(s,L,o[:,j]) for j in(0,1)],1)
def vessel(im,P,w,f=1.,cc=((30,4,16),(150,22,34),(224,56,58),(255,150,130)),taper=0.):
    n=max(2,int(len(P)*f));Q_=np.round(P[:n]).astype(np.int32)
    for j,cl_ in enumerate(cc):
        dw=(4,0,-3,0)[j]
        for i in range(n-1):
            ww=w*(1-taper*i/len(P))+dw if j<3 else max(1,w*(1-taper*i/len(P))*.16)
            if ww<1:continue
            o=(0,0) if j<3 else (-round(w*.22),-round(w*.10));cv2.line(im,tuple(int(x) for x in Q_[i]+o),tuple(int(x) for x in Q_[i+1]+o),cl_,int(max(1,round(ww))))
def cell(im,x,y,r=3.,a=0.,cc=(238,78,74)):
    x,y=int(x),int(y);cv2.ellipse(im,(x,y),(int(r+1),int(max(1,r*.8+1))),a,0,360,(52,4,18),-1);cv2.ellipse(im,(x,y),(int(r),int(max(1,r*.8))),a,0,360,cc,-1)
    if r>=3 and 0<x<im.shape[1]-1 and 0<y<im.shape[0]-1:im[y,x]=(150,20,34);im[y-1,x-1]=(255,200,190)
def flow(im,P,t,n,sp,r=3.,w=3,seed=0,u0=0.,u1=1.,cc=(238,78,74)):
    rr=np.random.default_rng(seed)
    for i in range(n):
        u=(i/n+rr.uniform(0,.6/n)+t*sp)%1
        if not u0<=u<=u1:continue
        k=u*(len(P)-1);j=int(k);q=P[j]*(1-k+j)+P[min(j+1,len(P)-1)]*(k-j);o=rr.uniform(-w,w);cell(im,q[0]+o*.7,q[1]+o*.7,r,(t*120*sp+i*50)%180,cc)
ARN,BRN=smooth(CT['art_near']),smooth(CT['br_near'],24)
NUT=pk('nut');NUI=cv2.resize(NUT['im'],(164,164),interpolation=0);NUM_=cv2.resize(NUT['m'].astype(np.uint8),(164,164),interpolation=0)>0;NUI[dil(NUM_)&~NUM_]=(24,8,16);NUM_=dil(NUM_)
def scl_glow(im,m,cc,a):
    e=dil(m,5)&~m;k=e&(TQ<a);im[k]=cc
# ------------------------------------------------ inside the scaphoid
pq=lambda s,t:CT['w']+(CT['e']*s+CT['pe']*t)*CT['ppm']
R1=hx('4a1a16 7c342a a85c3a cc8c56 e6b67c f6d8a4 fdeccc fffaea');R2=hx('2c0610 500e1c 7c1a2a a82a36 cc4444 e6685c f69282');G1=hx('26262e 40404a 5e5e68 7e7e86 9c9ca2 b8b8bc d2d2d2 e8e8e6');G2=hx('0e0e16 1a1a24 2a2a34 3a3a46 4c4c58 60606c 767680')
TRK=smooth([pq(.66,.50),pq(.60,.26),pq(.40,.06),pq(.12,.0),pq(-.20,.02),pq(-.55,.0),pq(-.86,.03)],110);TW=int(np.argmin(np.linalg.norm(TRK-pq(0,0),axis=1)))
SB=[(1,smooth([pq(.52,.14),pq(.72,-.04),pq(1.0,-.06)],26)),(1,smooth([pq(.42,.07),pq(.44,-.14),pq(.62,-.30)],22)),(1,smooth([pq(.66,.02),pq(.88,.16),pq(1.05,.18)],22)),(0,smooth([pq(-.22,.02),pq(-.40,.17),pq(-.60,.30)],24)),(0,smooth([pq(-.34,.02),pq(-.52,-.16),pq(-.78,-.28)],24)),(0,smooth([pq(-.66,.01),pq(-.82,.17),pq(-.98,.20)],20))]
ARC=smooth(CT['art'],150);_ie=int(np.argmin(np.linalg.norm(ARC-CT['br'][0],axis=1)));BRC=smooth([ARC[_ie],(ARC[_ie]*.35+pq(.86,.80)*.65),pq(.76,.66),pq(.66,.50)],30)
def cutbase():
    im=rampf(np.clip(.34+.06*noise(H,W,24,8)+.30*np.exp(-(((X_-130)/110)**2+((Y_-255)/130)**2)),0,.99),hx('08061a 0e0a28 170f38 22164a 30205e 402e74'));s=dil(CT['m'],3)&~CT['m'];im[s]=(8,6,18);k=CT['m'];im[k]=(CT['im'][k]*np.array([.62,.72,.86])).astype(np.uint8);sm=CT['sm'];v=(CT['im']@np.array([.3,.59,.11]))/255.;im[sm]=CT['im'][sm];return im
CB=cutbase();K_=CT['D']<0;BNK=CT['bn'];_v=lambda p1,p2:np.where(BNK[...,None],rampf(CT['vb'],p1),rampf(CT['mr'],p2)).astype(np.uint8)
LIVE=_v(R1,R2);DEAD=_v(G1,G2);LIVE[CT['fat']&K_]=(246,190,104);DEAD[CT['fat']&K_]=(124,120,124);CKF=CT['ck'];SAX=CT['s'];VC=CB.copy();SMK=CT['sm']
NZ=noise(H,W,3,21)
def inside(t,grey=0.,crack=0.,cut=0.,draw=1.,entry=0.,gap=0.):
    """grey 0..1 arm half fades in steps, from the crack towards the arm; crack 0..1 runs across; cut 0..1 vessel parted"""
    im=CB.copy();prox=CKF<0;g=math.floor(grey*6+1e-6)/6;D_=LIVE.copy()
    if g>0:
        k=prox&((TQ*.8+.10*NZ)<g*1.05-.05);D_[k]=DEAD[k]
        o=SMK&~K_&(SAX<0)&((TQ*.8)<g);gg=(im[o]@np.array([.3,.59,.11]))[:,None];im[o]=np.clip(gg*np.array([.92,.92,1.0]),0,255).astype(np.uint8)
    im[K_]=D_[K_]
    # vessels inside the bone
    dead=((14,14,22),(70,66,80),(104,100,114),(136,132,146));full=1.
    n=len(TRK);lv=max(2,int(n*draw));
    if cut<=0:
        vessel(im,TRK[:lv],10,taper=.45)
        for sd,P in SB:
            if draw>.55 if sd else draw>.95:vessel(im,P,6,taper=.5)
    else:
        a=TW-int(3+2*cut);b=TW+int(3+3*cut);vessel(im,TRK[:a],10,taper=.1)
        if g<.5:vessel(im,TRK[b:],7,cc=((30,4,16),(120,24,40),(168,52,64),(206,120,120)),taper=.3)
        else:vessel(im,TRK[b:],6,cc=dead,taper=.3)
        for sd,P in SB:vessel(im,P,6 if sd else 5,cc=((30,4,16),(150,22,34),(224,56,58),(255,150,130)) if sd else (dead if g>=.5 else ((30,4,16),(120,24,40),(168,52,64),(206,120,120))),taper=.5)
    vessel(im,ARC,17);vessel(im,BRC,12,taper=.15)
    flow(im,ARC,t,22,.30,3.6,4,1);flow(im,BRC,t,5,.8,3.,2,2)
    lim=draw if cut<=0 else (TW-7)/n
    u=np.arange(26)
    for i in range(26):
        z=(i/26+t*.42)%1;z=z**.86
        if z>lim or (z>.45 and i%2) or (z>.75 and i%3):continue
        q=TRK[int(z*(n-1))];cell(im,q[0]+((i*7)%5-2)*.8,q[1]+((i*3)%5-2)*.8,3.2 if z<.5 else 2.6,(i*37+t*200)%180)
    for j,(sd,P) in enumerate(SB):
        if (sd and draw>.6) or (not sd and draw>.97 and cut<=0):flow(im,P,t,3,.7,2.,1,j+5)
    if crack>0:
        T_=CT['t'];lo,hi=T_[K_&(np.abs(SAX)<.1)].min(),T_[K_&(np.abs(SAX)<.1)].max();fr=(T_-lo)/(hi-lo);f=1-fr
        wd=.013+.010*gap;k=SMK&(np.abs(CKF)<wd)&(f<crack);im[dil(k,3)&SMK&(np.abs(CKF)<wd+.022)&(f<crack)]=(im[dil(k,3)&SMK&(np.abs(CKF)<wd+.022)&(f<crack)]*.62).astype(np.uint8);im[k]=(6,2,8);h_=np.roll(k,(-1,-1),(0,1))&~k&SMK;im[h_&(TQ<.6)]=(255,244,220)
        if cut>0:      # blood waits at the broken end
            q=TRK[TW-6];p_=.5+.5*math.sin(t*7)
            for i in range(6):a=i*1.05+math.sin(t*5+i)*.3;cell(im,q[0]+(3+i%3*2.4)*math.cos(a),q[1]+(3+i%3*2.4)*math.sin(a)*.9,3.)
    if entry>0:
        x,y=BRC[-1];
        ring(im,x,y,13+5*((t*1.3)%1),(255,226,110),2)
    return im
def dust(im,t,m,cc=(236,232,226)):
    r=np.random.default_rng(8)
    for i in range(20):
        p=(t*.28+r.random())%1;x=pq(-.7,0)[0]+r.uniform(-60,40);y=pq(-.7,0)[1]+r.uniform(-30,30)+p*70
        if p<.85:im[int(cl(y,0,H-1)),int(cl(x,0,W-1))]=cc
# ------------------------------------------------ his face
FA.PAL['C']=FA.PAL['A'];MAN=FA.Man('head','C')
WALLF=rampf(np.clip(.44+.05*noise(520,420,30,4) ,0,.99),hx('2a1406 4a260c 6e3c12 92561c b2722a cc9040 e0ac5c f0c680'))
for _i in range(0,520,40):WALLF[_i:_i+2]=(WALLF[_i:_i+2]*.82).astype(np.uint8);WALLF[_i:_i+40,(20*((_i//40)%2))::40]=(WALLF[_i:_i+40,(20*((_i//40)%2))::40]*.82).astype(np.uint8)
_FC={}
def face_(t,pain):
    """pain 0..1 : eyes squeeze, brow drops, teeth show"""
    p=round(pain*5)/5;tw=round(.5+.5*math.sin(t*9)) if p>.7 else 0;key=(p,tw,int(t*3)%7==0 and p<.3)
    if key not in _FC:
        o=lp(1.,.16,p) if not key[2] else .05;r=MAN.face(open=(o,max(.05,o-.05*p)),brow=(-.78*p,-.70*p),worry=1.1*p,mouth=(.50+.10*tw)*p);im=(r[0] if isinstance(r,tuple) else r).copy()
        if p>.3:
            s=lambda a,b,cc,w=1:cv2.line(im,tuple(int(q) for q in MAN.px(*a)),tuple(int(q) for q in MAN.px(*b)),cc,w)
            for sd in(-1,1):
                s((5.5*sd,833),(4*sd,816),(120,52,40),2);s((5.5*sd+1.4,833),(4*sd+1.4,816),(244,176,130))
                for j in range(3):s((55*sd,811-j*5),((63+j%2*2)*sd,815-j*8),(126,58,42))
                s((20*sd,762),(35*sd,734),(120,52,40),2);s((22*sd,763),(37*sd,735),(240,168,124));s((26*sd,794),(46*sd,790),(150,74,52))
        a=WALLF.copy();m=MAN.m;sh=np.zeros_like(m);sh[8:,12:]=m[:-8,:-12];a[sh&~m]=(a[sh&~m]*.6).astype(np.uint8);a[m]=im[m];_FC[key]=a
    return _FC[key]
def pains(v,x,y,t,n=5,r=36):
    for i in range(n):
        a=-math.pi*(.12+.76*i/(n-1));k=.5+.5*math.sin(t*16+i*2);r0=r+4*k;r1=r0+13+7*k;p,q=(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a)));cv2.line(v,p,q,(60,10,20),6);cv2.line(v,p,q,(255,214,70),3)
# ------------------------------------------------ examiner, splint, scan
_f=pk('fist')[0];FI,FM=PT.skin(_f,glove=True),_f['m'];TIP=(52,166)
SP=pk('splint');SHN,SHM=PT.skin(SP['hand']),SP['hand']['m'];_yy=SP['y']
MR=pk('mri');GR=hx('020204 0a0a0e 141418 202026 2e2e34 3e3e46 505058 64646e 7c7c86 9696a0 b2b2ba ceced4 eaeaee ffffff')
def mri(t,q):
    g=np.clip(MR['v']+.66*MR['oed']*ss(q,.18,.5),0,.97);im=rampf(g,GR,.7);y=int(lp(90,470,cl(q/.42)));
    if q<.42:im[y:]=(im[y:]*.12).astype(np.uint8);im[y:y+3]=(120,240,220)
    if q>.30:k=MR['line'];im[k&(TQ<cl((q-.30)/.2))]=(255,255,255)
    # the round bore of the scanner frames the picture
    d=np.hypot((X_-150)/1.0,(Y_-262)/1.32);R=129.;b=d>R;v=np.clip(.80-.0105*(d-R)-.14*((X_-150)+(Y_-262))/300,.05,.98);im[b]=rampf(v,hx('2c3242 444c60 626c82 848ea2 a8b0c0 c8ced8 e2e6ea f6f8f8'))[b];im[(d>R)&(d<R+4)]=(20,24,38);im[(d>R+11)&(d<R+14)]=(54,190,196)
    a=(np.degrees(np.arctan2(Y_-262,X_-150))-t*150)%360;im[(d>R+11)&(d<R+14)&(a<46)]=(230,255,250);return im
def frame(t):
    if t>=LOOP:
        q=(t-LOOP)*(.22/.46);im,h=street(t,q);v,p=vbig(im,190,250,1.2);LBE(v,t);return cuts(v,t,C,[LOOP])
    if t<c['xr']:
        q=t+.22
        if t<.78:im,h=street(t,q);sx,sy=shake(t-HIT,7);cx,cy,z=keys(t,[(0,(190,250,1.2)),(HIT,(175,290,1.25)),(.72,(120,370,1.75))]);v,p=vbig(im,cx+sx,cy+sy,z)
        else:im,h=street(t,q);v,p=vbig(im,lp(104,100,ss(t,.78,1.1)),392,2.1);
        LB(v,t,.10,c['xr'],'HE FELL','ON HIS HAND',None,COR,34)
        return cuts(v,t,C,['xr',.78])
    if t<c['why']:
        im=box(t,c['xr'],c['clean']+.02);v,p=view(im,150,262,lp(1.11,1.18,ss(t,c['xr'],c['why'])));LB(v,t,c['xr']+.12,c['why']-.02,'HIS X-RAY','IS CLEAN',None,TEAL)
    elif t<c['stick']:
        im=xnear(t);k=ss(t,c['why']+.1,c['why']+.45);pr=ss(t,c['why']+.7,c['stick']-.35);g=(XR['near']*1.0);sc=SCN&(TQ<.95*k);L_=rampf(np.clip(g*1.25,0,.99),hx('30040e 5c0c1a 8c1826 ba2c34 dc4c46 f0806a fcb49a ffe0cc'));A_=rampf(np.clip(g*1.1,0,.99),hx('14141e 26262f 3c3c46 565660 73737c 92929a b4b4ba d6d6da'));im[sc]=L_[sc];arm=sc&(NS<0);stp=math.floor(pr*7)/7;o=arm&(TQ*.8+.1<stp*1.1);im[o]=A_[o];im[SCE&(TQ<k)]=(255,236,214)
        if pr>.05:
            for i in range(8):u=(t*1.1+i/8)%1;x,y=np.array(_w['WA'])+_e*(-10+58*u);cell(im,x+((i*5)%9-4)*2,y+((i*7)%9-4)*2,3.2)
        a,b=_w['WA'];cx,cy,z=keys(t,[(c['why'],(150,250,1.12)),(c['why']+.9,(a,b+18,1.9)),(c['stick'],(a-4,b+18,2.1))]);v,p=view(im,cx,cy,z);hud(v,t,c['why']+.05);q=np.array(_w['WA'])-_e*34;LB(v,t,c['why']+.12,c['stick']-.03,'WHY IS THIS PIECE','LOSING BLOOD?',p(*q),COR)
    elif t<c['under']:
        k=ss(t,c['stick']+.12,c['stick']+.62);im=handfar(t,k+.0);v,p=view(im,160,lp(262,250,k),lp(1.12,1.2,k));LB(v,t,c['stick']+.05,c['under']-.03,'STICK YOUR','THUMB OUT',None,TEAL)
    elif t<c['strange']:
        u=c['under'];k=ss(t,c['bone']-.05,c['bone']+.45);im=handnear(t)
        if k>0:
            d=np.hypot(X_-HOL[0],(Y_-HOL[1])*.8)+8*NZ;o=d<k*330;im[o]=BNI[o];e=(d>=k*330)&(d<k*330+5)
            if k<1:im[e]=(255,230,150)
            pu=.5+.5*math.sin(t*5);scl_glow(im,SCM,(255,214,110),(.4+.6*pu)*k)
        else:
            q=ss(t,u+.12,u+.4);ring(im,HOL[0]-2,HOL[1]-6,lp(70,34,q)+2*math.sin(t*7),(255,226,90),3)
        ns=ss(t,c['size']-.02,c['size']+.32)*(1-ss(t,c['name']+.0,c['name']+.3))
        if ns>0:blit(im,NUI,NUM_,lp(310,134,ns),lp(330,200,ns)+2*math.sin(t*4))
        cx,cy,z=keys(t,[(u,(140,250,1.12)),(c['bone']-.1,(142,272,1.5)),(c['bone']+.5,(138,268,1.35)),(c['size'],(138,268,1.35)),(c['size']+.4,(166,262,1.22)),(c['name'],(166,262,1.24)),(c['name']+.4,(140,262,1.75)),(c['strange'],(140,262,1.8))]);v,p=view(im,cx,cy,z);sp_=BN['c']['scaphoid'] if isinstance(BN['c'],dict) else (134,262)
        LB(v,t,u+.10,c['bone']-.06,'THIS SMALL','HOLLOW',p(*HOL),AM);LB(v,t,c['bone']+.04,c['size']-.04,'A BONE SITS','UNDER IT',p(*sp_),AM);LB(v,t,c['size']+.04,c['name']-.04,'THE SIZE','OF A CASHEW',None,AM);LB(v,t,c['name']+.02,c['strange']-.03,'THE SCAPHOID','',p(*sp_),COR)
    elif t<c['most']:
        im=BNI.copy();a=c['strange'];k=ss(t,a+.05,a+1.0);k2=ss(t,a+.85,a+1.25);pu=.5+.5*math.sin(t*5);scl_glow(im,SCM,(255,214,110),.4+.6*pu)
        N_=int(len(ARN)*k);
        if k2>0:vessel(im,BRN,7,max(.1,k2),taper=.2)
        if N_>2:vessel(im,ARN,11,k);flow(im,ARN,t,26,.42,2.8,3,3,0,k)
        if k2>=1:flow(im,BRN,t,4,1.1,2.4,1,4)
        cx,cy,z=keys(t,[(a,(150,330,1.15)),(a+1.0,(160,262,1.45)),(c['most'],(166,250,2.0))]);v,p=view(im,cx,cy,z);LB(v,t,a+.08,c['most']-.03,'A STRANGE','SUPPLY LINE',p(*ARN[min(len(ARN)-1,max(8,int(len(ARN)*.60)))]),COR)
    elif t<c['falls'] or c['crack']<=t<c['day']:
        if t<c['falls']:
            a=c['most'];draw=lp(.02,.30,ss(t,a+.6,a+1.5)) if t<c['runs'] else lp(.30,1.,ss(t,c['runs']-.05,c['runs']+.85));im=inside(t,draw=draw,entry=1 if t<c['runs'] else 0)
            if t>c['runs']:
                for i in range(3):
                    u=(t*.9+i/3)%1;s=lp(.35,-.75,u);q=pq(s,-.62);d_=-CT['e'];w=CT['pe'];P=np.array([q+d_*13,q-d_*7+w*12,q-d_*1,q-d_*7-w*12]).astype(np.int32);cv2.fillPoly(im,[P],(255,226,110));cv2.polylines(im,[P],True,(40,14,24),1)
            E=pq(.72,.4);PR=pq(-.62,0);cx,cy,z=keys(t,[(a,(168,235,1.12)),(a+.9,(E[0]-14,E[1]+6,1.62)),(c['runs'],(E[0]-18,E[1]+10,1.66)),(c['runs']+.9,(128,262,1.32)),(c['armend'],(124,266,1.32)),(c['armend']+.7,(PR[0]+24,PR[1]-10,1.75)),(c['falls'],(PR[0]+26,PR[1]-10,1.85))]);v,p=view(im,cx,cy,z);hud(v,t,a+.05)
            LB(v,t,a+.10,c['runs']-.05,'BLOOD COMES IN','AT THE THUMB END',p(*BRC[-1]),COR);LB(v,t,c['runs']+.03,c['armend']-.05,'THEN IT RUNS','BACKWARDS',None,AM);LB(v,t,c['armend']+.05,c['falls']-.04,'THE ARM END GETS','WHAT IS LEFT',p(*pq(-.70,.10)),BL)
        else:
            ck=ss(t,c['crack']+.08,c['across']+.42);ct=ss(t,c['cut']+.05,c['cut']+.35);g=0.
            if t>c['half2']:g=lp(.0,.5,cl((t-c['half2']-.05)/.9))
            if t>c['die']:g=lp(.5,1.,cl((t-c['die'])/.62))
            im=inside(t,grey=g,crack=ck,cut=ct if t>c['cut'] else 0,gap=0)
            if g>.6:dust(im,t,None)
            sx,sy=shake(t-c['crack']-.08,4);WAp=pq(0,0);D1,P1_=pq(.62,.0),pq(-.62,0)
            cx,cy,z=keys(t,[(c['crack'],(130,255,1.3)),(c['across'],(WAp[0],WAp[1]+6,1.5)),(c['thin'],(WAp[0],WAp[1]+8,1.7)),(c['cut'],(WAp[0]+4,WAp[1]+10,2.5)),(c['cut']+.8,(WAp[0]+4,WAp[1]+10,2.4)),(c['half1']+.5,(D1[0]-4,D1[1]+20,1.6)),(c['half2'],(D1[0]-6,D1[1]+20,1.6)),(c['half2']+.5,(P1_[0]+26,P1_[1]-6,1.6)),(c['day'],(P1_[0]+28,P1_[1]-10,1.72))]);v,p=view(im,cx+sx,cy+sy,z);hud(v,t,c['crack']-.2)
            LB(v,t,c['crack']+.04,c['thin']-.03,'A CRACK ACROSS','THE MIDDLE',p(*pq(-.02,-.2)) if t>c['across']-.1 else None,COR);LB(v,t,c['thin']+.03,c['cut']-.03,'THIN AS A HAIR','',None,AM);LB(v,t,c['cut']+.04,c['half1']-.03,'THE PIPE','IS CUT',p(*TRK[TW]),COR);LB(v,t,c['half1']+.03,c['half2']-.03,'THIS HALF','STILL GETS BLOOD',p(*pq(.62,-.1)),TEAL);LB(v,t,c['half2']+.03,c['die']-.03,'THE OTHER HALF','WAITS',p(*pq(-.62,.12)),AM);LB(v,t,c['die']+.03,c['day']-.02,'THAT PIECE','CAN DIE',p(*pq(-.62,.12)),COR)
    elif t<c['crack']:
        q=(t-c['falls'])*.80+.05;im,h=street(t,q);hit=c['falls']+(.57/.80);sx,sy=shake(t-hit,7);cx,cy,z=keys(t,[(c['falls'],(190,270,1.3)),(hit,(150,340,1.6)),(c['crack'],(110,388,2.1))]);v,p=vbig(im,cx+sx,cy+sy,z);hud(v,t,0);LB(v,t,c['falls']+.06,c['crack']-.03,'NOW HE FALLS','',None,COR,366)
    elif t<c['press']:
        im=xnear(t);a,b=_w['WA'];h1=ss(t,c['halves']+.05,c['halves']+.35)*(1-ss(t,c['gap']+.05,c['gap']+.4))
        if h1>0:
            for k_,cc in((SCN&(NS>=0),(236,92,84)),(SCN&(NS<0),(150,150,186))):k=k_&(TQ<.62*h1);im[k]=np.clip(im[k]*.55+np.array(cc)*.5,0,255).astype(np.uint8)
            im[SCE&(TQ<h1)]=(255,240,220);k=SCN&(np.abs(NCK)<.8)&(TQ<h1);im[k]=(20,4,12)
        if t>c['gap']:
            r=30+2*math.sin(t*6);q=ss(t,c['gap']+.05,c['gap']+.3);ring(im,a,b,lp(90,r,q),(255,214,80),3)
        cx,cy,z=keys(t,[(c['day'],(150,262,1.12)),(c['day']+1.6,(150,255,1.3)),(c['halves']+.3,(a,b+18,1.9)),(c['press'],(a,b+18,2.15))]);v,p=view(im,cx,cy,z);hud(v,t,0)
        LB(v,t,c['day']+.08,c['halves']-.04,'X-RAY','ON DAY ONE',None,TEAL);LB(v,t,c['halves']+.03,c['gap']-.04,'THE HALVES MAY','NOT HAVE MOVED',p(a,b),AM);LB(v,t,c['gap']+.03,c['press']-.03,'SO THERE IS','NO GAP TO SEE',None,COR)
    elif t<c['matters']:
        a=c['press'];pu=c['pulls'];pr=ss(t,a+.45,a+.85);y=ss(t,pu+.02,pu+.22);w_=math.exp(-(t-pu-.2)*4)*math.sin((t-pu)*26) if t>pu+.2 else 0
        ox,oy=0,0
        if t<pu+.02:im=handnear(t,pr,1. if pr>.6 else 0)
        else:ox,oy=-104*y+9*w_,96*y+7*w_;im=CO.copy();m_=np.zeros((H,W),bool);blit(im,(PU*.55).astype(np.uint8),PUM,ox-130+9,oy-150+7,.7);blit(im,PU,PUM,ox-130,oy-150)
        ap=ss(t,a+.05,a+.5);x=lp(330,HOL[0]-4,ap)-3*pr+lp(0,74,ss(t,pu+.1,pu+.5));yy=HOL[1]-4+lp(-60,0,ap)-lp(0,14,ss(t,pu+.1,pu+.5));sh=np.zeros((H,W),bool);blit(im,FI,FM,x-TIP[0],yy-TIP[1])
        if t>pu:
            f=face_(t,ss(t,pu,pu+.15));k=ss(t,pu+.05,pu+.25)
        sx,sy=shake(t-pu,6);cx,cy,z=keys(t,[(a,(150,262,1.12)),(a+.8,(160,290,1.4)),(pu,(160,290,1.45)),(pu+.3,(150,280,1.15)),(c['matters'],(150,280,1.13))]);v,p=view(im,cx+sx,cy+sy,z)
        if t>pu+.04:
            X0=int(lp(VW+10,VW-128,k));w=116;hh=128;y0=80;xf=f[88:88+int(hh*2.05),92:92+int(w*2.05)];xf=cv2.resize(f[96:96+300,78:78+272],(w,hh),interpolation=0)
            if X0<VW:
                e=min(VW,X0+w);v[y0-3:y0+hh+6,max(0,X0-3):min(VW,e+5)]=(20,14,28);v[y0-2:y0+hh+2,max(0,X0-2):min(VW,e+2)]=(250,240,220);v[y0:y0+hh,X0:e]=xf[:,:e-X0]
        LB(v,t,a+.08,pu-.03,'PRESS INTO','THAT HOLLOW',p(HOL[0],HOL[1]-20) if t<a+.4 else None,AM);LB(v,t,pu+.04,c['matters']-.03,'HE PULLS','HIS HAND AWAY',None,COR)
        if t>pu:pains(v,*p(HOL[0]+ox,HOL[1]+oy),t,5,26)
    elif t<c['nofx']:
        a=c['matters'];k=ss(t,a+.15,a+.75);sy=int(lp(240,150,k));f=face_(t,1.);z=lp(1.0,1.06,ss(t,a,c['nofx']));A_=np.array([[1/z,0,210-135/z],[0,1/z,lp(196,152,k)]],np.float32);bot=cv2.warpAffine(f,A_,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP);v=bot.copy();v[sy:]=bot[:VH-sy];tp,_=view(box(t,a-3,a-3),150,252,1.12);o=int(lp(100,150,k));tp=(tp*lp(1,.62,k)).astype(np.uint8);v[:sy]=tp[o:o+sy];v[sy-3:sy+4]=(20,14,28);v[sy-1:sy+2]=(255,214,80);LB(v,t,a+.08,c['nofx']-.03,'THAT MATTERS MORE','THAN THE PICTURE',None,COR,34)
    elif t<c['treat']:
        a=c['nofx'];im=box(t,a-3,a-3);v,p=view(im,150,lp(262,256,ss(t,a,c['treat'])),lp(1.12,1.2,ss(t,a,c['treat'])));v=(v*.80).astype(np.uint8);b=card(v,t-a-.06,'NO FRACTURE?','GO HOME?',196)
        if t>c['no']:cross(v,t-c['no'],*b)
    elif t<c['mri']:
        a=c['treat'];im=CO.copy();shadow(im,SHM);im[SHM]=SHN[SHM];k=lp(-9.5,11.5,ss(t,a+.45,c['splint']+.62));m=SP['m']&(_yy+.10*SP['x']<k);s=np.zeros_like(m);s[6:,8:]=m[:-6,:-8];im[s&~m&~SHM]=(im[s&~m&~SHM]*.8).astype(np.uint8);im[m]=SP['im'][m];e=m&(_yy+.10*SP['x']>k-.35);im[e&(TQ<.7)]=(255,250,220)
        cx,cy,z=keys(t,[(a,(150,300,1.15)),(c['splint'],(140,270,1.12)),(c['splint']+.7,(160,200,1.3)),(c['mri'],(160,200,1.34))]);v,p=view(im,cx,cy,z);hud(v,t,0);LB(v,t,a+.08,c['splint']-.03,'TREAT IT','AS BROKEN',None,COR);LB(v,t,c['splint']+.03,c['mri']-.02,'A THUMB SPLINT','',None,TEAL)
    elif t<c['said']:
        a=c['mri'];im=mri(t,t-a);x,y=MR['WA'];cx,cy,z=keys(t,[(a,(150,262,1.12)),(a+.5,(154,262,1.12)),(c['said'],(x-10,y+20,1.62))]);v,p=view(im,cx,cy,z);hud(v,t,0);LB(v,t,a+.06,c['said']-.03,'AND AN','EARLY MRI',p(x-2,y) if t>a+.4 else None,TEAL)
    elif t<c['face']:
        a=c['said'];im=box(t,a-3,a-3);v,p=view(im,150,262,lp(1.11,1.17,ss(t,a,c['face'])));LB(v,t,a+.08,c['face']-.03,'THE PICTURE','SAID NOTHING',None,TEAL)
    else:
        a=c['face'];f=face_(t,ss(t,a+.12,a+.42));z=lp(1.16,1.34,ss(t,a,LOOP));cx,cy=210+1.6*math.sin(t*31)*ss(t,a+.2,a+.5),282;A_=np.array([[1/z,0,cx-135/z],[0,1/z,cy-VH/2/z]],np.float32);v=cv2.warpAffine(f,A_,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP);LB(v,t,a+.08,LOOP-.05,'HIS FACE SAID','EVERYTHING',None,COR)
    return cuts(v,t,C,['xr','why','stick','under','strange','most','falls','crack','day','press','matters','nofx','treat','mri','said','face',LOOP])
def LBE(v,t):pass
if __name__=='__main__':main('farend',frame,DUR,sys.argv)
