import sys;sys.path.insert(0,'/home/claude/px/vid/loanedshield');sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,functools
from facepe_q import paint as paintf
from facep import paint as paintm
D_='/home/claude/px/vid/loanedshield/';AD=D_+'a/';pk=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
BMF=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;RN=np.random.default_rng(11).random((260,5))
MIC=pk('mic');SYR=pk('syr');BBY=pk('baby');ORG=pk('org');RHC=pk('rhc');HER=pk('her');MOM=pk('mom')[0];PPL=pk('ppl')
n1,n2,n3=noise(H,W,5,3),noise(H,W,2,4),noise(H,W,24,5)
VIR=(150,200,50);SLV=(150,190,240);GLD=(240,176,44);AMB=(226,150,30)
def rl(v,p,d=.8):p=hx(p) if isinstance(p,str) else p;return p[np.clip((np.clip(v,0,.99)*len(p)+np.tile(B8,(v.shape[0]//8+1,v.shape[1]//8+1))[:v.shape[0],:v.shape[1]]*d).astype(int),0,len(p)-1)].astype(np.uint8)
def sp(im,s,x,y,al=1.,white=0.,sc=1.,tint=None):
    if sc!=1.:s=cv2.resize(s,None,fx=sc,fy=sc,interpolation=0)
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,W-x0),min(h,H-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e];c=q[...,:3]
    if al<1:k=k&(BMF[y0+b:y0+d,x0+a:x0+e]<al)
    if white>0:c=(c*(1-white)+np.array([255,250,240])*white).astype(np.uint8)
    if tint is not None:c=(c*(1-tint[1])+np.array(tint[0])*tint[1]).astype(np.uint8)
    T[k]=c[k]
def blend(im,m,rgb,a):im[m]=np.clip(im[m]*(1-a)+np.array(rgb)*a,0,255).astype(np.uint8)
def halo(im,x,y,r,col,al=.6):k=(np.hypot(X-x,Y-y)<r)&(BMF<al*np.clip(1.25-np.hypot(X-x,Y-y)/r,0,1));blend(im,k,col,.55)
def shadow(im,m,dx=8,dy=9,f=.5):
    o=cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=0)>0;o&=~m;im[o]=(im[o]*f).astype(np.uint8)
def spm(im,s,x,y,rot=0.,sc=1.,sh=None):
    """sprite dict/rgba on the canvas with a cast shadow"""
    a,m=(s['im'],s['m']) if isinstance(s,dict) else (s[...,:3],s[...,3]>0);h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    if sh:shadow(im,m,*sh)
    im[m]=a[m];return A
def virus(im,t,x,y,r=11.5,ph=0.,al=1.,tint=None):L=MIC['v'][r];sp(im,L[int(t*3+ph)%8],x,y,al,tint=tint)
def yy(im,k,sc,x,y,deg,al=1.,wh=0.):sp(im,MIC['y'+k][sc][int(round(deg/22.5))%16],x,y,al,wh)
def guard(im,t,x,y,sc,awake=1,ph=0.,al=1.):L=MIC['G'][(awake,sc)];sp(im,L[int(t*(6 if awake else 1.6)+ph)%8],x,y,al)
def rbc(im,k,t,x,y,ph=0.):sp(im,RHC[k][int(t*4+ph)%12],x,y)
# ------------------------------------------------ the warmer: quilt seen from above, amber heat falling on it
def _ward():
    q=.42+.035*n1+.05*np.sin(X/21+Y/33+n3*.7)
    a=((X+Y*.62)/46)%1;b=((X-Y*.62)/46)%1;s=np.minimum(np.minimum(a,1-a),np.minimum(b,1-b));q+=.16*np.clip(s*4,0,1)-.10+.10*np.where((a<.5)^(b<.5),.3,-.3)
    d=np.hypot((X-150)/150,(Y-190)/250);pal=hx('0a1030 141c4a 212e68 324486 4a60a2 6a82ba 92a8d2 c0d0ea ecf4fc');im=rl(q-.20*d,pal).astype(float);g=np.clip(1.15-d,0,1)
    im=im*(1-.16*g[...,None])+np.array([255,150,70])*.34*g[...,None]
    r=np.random.default_rng(8)
    for j in range(9):
        for i in range(6):                     # crescent moons sewn in the quilt
            x,y=int(i*56+28*(j%2)-6),int(j*62+22);k=(np.hypot(X-x,Y-y)<7)&(np.hypot(X-x-3.4,Y-y+2)>6);im[k]=im[k]*.4+np.array([255,226,170])*.6
    for x0,fl in((0,1),(284,-1)):              # clear plastic walls
        k=(X>=x0)&(X<x0+16);im[k]=im[k]*.55+np.array([170,214,232])*.42;e=(X==(x0+15 if fl>0 else x0));im[e]=(18,24,44);e=(X==x0+4)&(Y%60<44);im[e]=(244,252,255)
    return np.clip(im,0,255).astype(np.uint8),g
WARD,WG=_ward()
def motes(im,t,n=22,col=(255,222,160)):
    for i in range(n):a,b,c,d,e=RN[i];x=int((a*W+t*7*(1+e))%W);y=int((b*H-t*9*(1+d)+6*math.sin(t+c*6))%H);im[y,x]=col
WR=62
def window(im,cx,cy,t,k,mode='liver',vn=0,sit=0.,R0=None):
    """round window in the blanket: his own liver"""
    R=(R0 or WR)*k
    if R<3:return
    r=np.hypot(X-cx,Y-cy);m=r<R;bg=rl(.24+.10*n3+.32*np.exp(-(r/46)**2),'0c0616 200a26 3a1238 5a1e48 7e3058 a84e68').astype(np.uint8);im[m]=bg[m]
    for i in range(5):y=cy-56+i*24;q=m&(np.abs(Y-y-.004*(X-cx)**2)<3.5)&(BMF<.30)&(Y<cy);im[q]=(150,100,140)
    a=ORG['mini'];tmp=im.copy();put(tmp,a['im'],a['m'],cx-6,cy+8,1.12*min(1,k*1.1))
    for i in range(vn):
        A=RN[i+60];an=A[0]*6.283+t*.25;q=cl(sit*1.5-.5*A[1]);x=lp(cx+math.cos(an)*52,cx-22+38*A[2],q);y=lp(cy+math.sin(an)*50,cy-10+26*A[3],q);virus(tmp,t,x,y,7,A[4]*8)
    im[m]=tmp[m];e=np.abs(r-R)<2.6;im[e]=(20,12,34);e=np.abs(r-R)<1.4;im[e]=(255,226,170)
def pose(t,kind='swad'):return BBY[kind][int((t*.62)%1*8)]
SWX=.90
def ward(t,sy=1.,win=0.,vn=0,sit=0.,clink=99.,glow=1.,tilt=0.):
    """hook place. sy 0..1 syringes slid in; clink = seconds since they touched the cot"""
    im=WARD.copy();b=pose(t);A=spm(im,b,146,262,0,SWX,(10,11,.5));q=lambda p:tuple(A@np.array([p[0],p[1],1.]));f=1+.05*math.sin(t*2.6)
    k=(BMF<.10*f)&(WG>.55);blend(im,k,(255,190,110),.5)
    if sy>0:
        j=3.2*math.exp(-clink*9)*math.sin(clink*60) if clink>=0 else 0
        for nm,x0,x1,s in(('su',-60,54,-1),('gu',360,247,1)):spm(im,SYR[nm],lp(x0,x1,sy)+j*s,306+1.2*math.sin(t*2.2+s),s*(5+9*(1-sy))+tilt*s,1.12,(6,7,.55))
        if 0<=clink<.22:
            for x in(68,234):
                for a in range(6):an=a*1.047+.3;r0,r1=6+90*clink,12+130*clink;cv2.line(im,(int(x+math.cos(an)*r0),int(196+math.sin(an)*r0)),(int(x+math.cos(an)*r1),int(196+math.sin(an)*r1)),(255,250,220),1)
    if win>0:x,y=q(b['belly']);window(im,x,y,t,win,vn=vn,sit=sit)
    motes(im,t);return im,q(b['belly']),q(b['face'])
def bigbaby(t):
    im=WARD.copy();b=BBY['big'][int((t*.62)%1*8)];spm(im,b,150,262,0,1.,(10,11,.5));motes(im,t);return im
# ------------------------------------------------ mother
def recol(d,mats,pid=None):
    im=d['im'].copy();v=(im@np.array([.3,.59,.11]))/255.
    for k,p,g in mats:im[k]=rl(v*g,p)[k]
    return im
def _herc():
    f=HER['face'];im=f['im'].astype(float);m=f['m'];r,g,b=im[...,0],im[...,1],im[...,2];v=(im@np.array([.3,.59,.11]))/255.;hj=m&(b>r*1.02);dr=m&~hj&~f['face']&(Y>330);o=f['im'].copy()
    o[hj]=rl(v*1.12,'0c2622 143e38 1e5a50 307a6a 4e9a84 7ab8a0 acd6c0 dcf0e0 f8fef8')[hj];o[dr]=rl(v*1.0,'2a1430 482250 68346c 8a4e88 aa70a2 c898be e4c4dc f8ecf6')[dr];return o
HERI=_herc()
def _room():
    v=.30+.06*n3+.25*np.exp(-(((X-250)/90)**2+((Y-120)/120)**2))+.018*np.sin(X/2.2);im=rl(v,'140c22 241638 38244e 503464 6e4a7a 926a8e b890a4 e0c0c0').astype(float)
    w=(X>18)&(X<112)&(Y>28)&(Y<196);sky=rl(np.clip(.18+.0036*(Y-28)+.04*n3,0,.99),'0a1030 16205a 2c3480 5a4a9a 9a62a0 d8868c f8b880 ffe0a8');im[w]=sky[w]
    for x,h,s in((18,60,1),(36,86,2),(52,46,3),(66,104,4),(84,66,5),(98,52,6)):
        k=(X>=x)&(X<x+15)&(Y>196-h*.8)&(Y<196);im[k]=(20,16,46);k&=((X-x)%5<2)&((Y+s*2)%8<3)&(np.random.default_rng(s).random((H//8+1,W//5+1)).repeat(8,0).repeat(5,1)[:H,:W]<.45);im[k]=(255,214,120)
    e=((np.abs(X-65)<2)&(Y>28)&(Y<196))|((X>12)&(X<118)&(Y>22)&(Y<202)&~w);im[e]=np.array([206,196,214])*(.85+.03*n2[e])[:,None];return np.clip(im,0,255).astype(np.uint8)
ROOM=_room()
@functools.lru_cache(40)
def _hf(o,s):f=HER['face'];return paintf(HERI,f['P'],f['face'],o,.12,(0,0),1.,0.,s,0.,.16)
def mface(t):
    im=ROOM.copy();o=.1 if (t+.9)%2.6<.12 else .80;f=HER['face'];put(im,_hf(o,.62),f['m'],156,268+1.4*math.sin(t*2.1),1.);motes(im,t,14);return im
def _mrec():
    p=MOM['pid'];return recol(MOM,[(p==1,'0c2622 143e38 1e5a50 307a6a 4e9a84 7ab8a0 acd6c0 dcf0e0 f8fef8',1.10),(p==2,'2a1430 482250 68346c 8a4e88 aa70a2 c898be e4c4dc f8ecf6',.98)])
MOMI=_mrec();_fb=[int(v) for v in (lambda ys,xs:(ys.min()-2,ys.max()+3,xs.min()-2,xs.max()+3))(*np.nonzero(MOM['face']))]
@functools.lru_cache(20)
def _mo(o):
    z=(slice(_fb[0],_fb[1]),slice(_fb[2],_fb[3]));f=MOM['face'][z];r=MOMI.copy();r[z]=np.where(f[...,None],paintm(np.clip(MOMI[z]*1.10+6,0,255),MOM['P'][z],f,o=o,worry=-.1,smile=1.,gaze=(.3,-.3)),MOMI[z]);return r
def _mh():
    h,w=HMk.shape;yy_,xx=np.mgrid[0:h,0:w].astype(float);al=(xx-150)*.80+(yy_-150)*.52;im=rl((HA@np.array([.3,.59,.11]))/255.*.98-.04,'3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e');m=HMk.copy();s=(cv2.dilate(HMk.astype(np.uint8),np.ones((25,25)))>0)&(al>58);nr=(xx-150)*-.52+(yy_-150)*.80
    v=.50+.13*np.sin(al/5.2+.05*nr*nr/9)+.06*np.sin(al/2.6+1)-.25*np.exp(-(al-58)/5);im[s]=rl(v,'2a1430 482250 68346c 8a4e88 aa70a2 c898be e4c4dc')[s];m|=s;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(34,8,30);return np.dstack([im,(m|o)*255]).astype(np.uint8)
MH=_mh()
def pair(t,s=0.,g=0.):
    """mother leaning over him; s,g = silver and gold shield strength in front of his blanket"""
    im=ROOM.copy();a=_mo(.05 if (t+1.3)%3.1<.12 else .5);A=cv2.getRotationMatrix2D((250,420),0,1.);A[0,2]+=62;A[1,2]+=-54+1.2*math.sin(t*2.1);aa=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=2);m=(cv2.warpAffine(MOM['m'].astype(np.uint8),A,(W,H),flags=0,borderMode=2)>0)&(X>66)
    shadow(im,m,-7,6,.6);im[m]=aa[m];b=pose(t);A=spm(im,b,116,372,14,.98,(8,8,.55))
    spm(im,MH,262,432+1.5*math.sin(t*2.1),-14,.62,(6,6,.6));x,y=A@np.array([*b['belly'],1.]);motes(im,t,14);return im,(x,y)
# ------------------------------------------------ shields
@functools.lru_cache(200)
def shield(h,kind,prog=20,heat=0):
    """heater shield, bevel lit from the upper left, an antibody embossed on it. prog 0..20 = built from the point up"""
    w=int(h*.84)|1;n=h+8;yy_,xx=np.mgrid[0:n,0:w+8].astype(float);u=(xx-(w+8)/2)/(w/2);v=(yy_-4)/h;hw=np.where(v<.42,1-.03*(v/.42),.97*np.sqrt(np.clip(1-((v-.42)/.58)**1.9,0,1)));top=.05*np.abs(np.sin(u*3.14))-.0
    m=(np.abs(u)<hw)&(v>top)&(v<1);d=cv2.distanceTransform(np.pad(m,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]/h
    Yd=np.minimum(np.minimum(polyd(u*.42,v,[(0,.52),(-.17,.27)])[0],polyd(u*.42,v,[(0,.52),(.17,.27)])[0]),polyd(u*.42,v,[(0,.50),(0,.80)])[0])
    ht=.05*np.clip(d/.055,0,1)-.045*np.clip((d-.075)/.03,0,1)+.05*np.sqrt(np.clip(d,0,.4))+.055*np.sqrt(np.clip(1-(Yd/.052)**2,0,1));ht=gaussian_filter(ht,max(.4,h/170));gy,gx=np.gradient(ht*h);nz=1/np.sqrt(1+gx**2+gy**2);L=(gx*.52*1+gy*.60*1+.62)*nz
    val=.12+.72*np.clip(L,0,1.25)+.10*(1-v)+.02*noise(n,w+8,1.5,3)+.10*np.exp(-((u+.35+v*.5)/.10)**2);p=dict(g='3c1c02 6e3c04 a86808 dc9a18 fcc83c ffe686 fffadc ffffff',s='121a32 28385a 465e84 6e8ab2 9cb8d8 c8dcf0 eaf4fe ffffff')[kind];im=rl(val,p,.7).astype(float)
    if prog<20:
        c=1.02-prog/20*1.04+.02*np.sin(u*9)+.015*np.sin(u*23);k=v>c;e=m&(np.abs(v-c-.02)<.03);full=m;m=m&k;im[e&m]=(255,250,206);e=m&(v-c<.12)&(BMFs(n,w+8)<.6);im[e]=im[e]*.5+np.array([255,150,50])*.5
    o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(22,12,26);return np.dstack([np.clip(im,0,255),(m|o)*255]).astype(np.uint8)
def BMFs(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def ghost(im,h,x,y,al=.6,col=(255,214,110)):
    s=shield(h,'g')[...,3]>0;e=s&~(cv2.erode(s.astype(np.uint8),np.ones((3,3)))>0);z=np.dstack([np.full(s.shape+(3,),col,np.uint8),(e&((np.add.outer(np.arange(s.shape[0]),np.arange(s.shape[1]))%6)<4))*255]).astype(np.uint8);sp(im,z,x,y,al)
# ------------------------------------------------ blood
def _lum(pal,seed):
    v=.34+.07*noise(H,W,7,seed,5.)+.06*noise(H,W,2.5,seed+1,6.)+.10*np.sin(Y/46+.5*n3);return rl(v,pal)
HB_=_lum('14040f 2a0818 460e24 661a30 86283c a83e4a',3);HISB=_lum('1c0408 3c0a10 60121a 861e24 ac3432 cc5444',7)
HISB_D=_lum('0a0a1c 141430 221e44 342a58 4a3a6c 665282',9)
def _wall():
    """tissue between her blood and his"""
    y0=222+4*np.sin(X/31)+2*np.sin(X/13+1);y1=300+4*np.sin(X/27+2);im=cells(H,W,24,17,hx('2a0a24 4a163a 702850 944068 b86080 dc8ea0 f8c4c4'),(24,6,24),5,nuc=(5,3.4,[(40,18,90),(74,42,140),(130,96,200)],.8))[0].astype(np.uint8);m=(Y>y0)&(Y<y1)
    for yy0,s in((y0,1),(y1,-1)):
        d=(Y-yy0)*s;k=(d>-1)&(d<8);im[k]=rl(.62+.22*np.cos(X/3.2)-.03*d,'6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6')[k];im[np.abs(d+1)<1]=(26,6,20);im[np.abs(d-8.5)<.9]=(60,10,36)
    gate=np.exp(-((X-150)/17.)**2);return im,m,gate
WALLI,WALLM,GATE=_wall()
def blood(t,n=7):
    """a vein in the mother: big cells rolling by, viruses among them"""
    im=np.roll(HB_,int(t*26)%W,1).copy()
    for i in range(34):
        a,b,c,d,e=RN[i];z='herm' if e<.55 else 'herl';v=30+40*e;rbc(im,z,t,(a*(W+80)+t*v)%(W+80)-40,20+b*(H-40)+4*math.sin(t*1.3+c*6),c*12)
    for i in range(n):
        a,b,c,d,e=RN[i+40];virus(im,t,((i/n+.12*a)*(W+90)+t*46)%(W+90)-45,110+(i*97%260)+8*math.sin(t*1.7+c*6),(11.5,18)[i%2],c*8)
    return im
def cutvirus(t,k=0.):
    """k 0 whole, 1 opened"""
    im=np.roll(HB_,int(t*26)%W,1);im=(cv2.resize(cv2.resize(im,(38,65),interpolation=2),(W,H),interpolation=0)*.62).astype(np.uint8)
    for i in range(9):a,b,c,d,e=RN[i+80];virus(im,t,(a*(W+60)+t*(16+20*e))%(W+60)-30,30+b*440,11.5,c*8,1,((40,10,30),.45))
    y=226+5*math.sin(t*2);halo(im,150,y,128,(196,230,90),.55);i=int(t*4)%8;a=MIC['V'][i]
    sp(im,a,150,y,1,sc=1.22);sp(im,MIC['VC'][i],150,y,k,sc=1.22) if k>0 else None;return im
def cross_over(t,q):
    """her blood above, his below. q 0..1: a few viruses slip through"""
    im=np.roll(HB_,int(t*30)%W,1).copy();lo=np.roll(HISB,int(t*18)%W,1);k=Y>262;im[k]=lo[k]
    for i in range(20):a,b,c,d,e=RN[i];rbc(im,'herm' if e<.5 else 'herl',t,(a*(W+80)+t*(34+40*e))%(W+80)-40,16+b*188,c*12)
    for i in range(17):a,b,c,d,e=RN[i+30];rbc(im,'hispm' if e<.6 else 'hisps',t,(a*(W+60)+t*(18+20*e))%(W+60)-30,318+b*180,c*12)
    for i in range(6):a,b,c,d,e=RN[i+50];virus(im,t,((i/6+.1*a)*(W+60)+t*40)%(W+60)-30,46+(i*67%150),11.5,c*8)
    op=ss(q,0,.18);m=WALLM&(np.abs(X-150)>17*op+3*np.sin(Y/6.)*op);im[m]=WALLI[m];e=WALLM&~m&(np.abs(np.abs(X-150)-17*op)<4);im[e]=(255,206,190)
    for i in range(4):
        u=cl((q-.14-.17*i)/.40)
        if u<=0:continue
        x=150+(18*math.sin(u*5+i*2))*(1-abs(2*u-1)) + (lp(0,(-70,52,-26,86)[i],ss(u,.55,1)));y=lp(176,(392,372,430,418)[i],u)+3*math.sin(t*3+i);virus(im,t,x,y,11.5,i*2);
    return im
# ------------------------------------------------ grown body, made of glass
def _glass():
    d=ORG['skin'];v=(d['im']@np.array([.3,.59,.11]))/255.;m=d['m'];gx=np.abs(np.gradient(v)[0])+np.abs(np.gradient(v)[1]);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)),iterations=2)>0);ed=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
    q=rl(.10+.36*v+.34*np.exp(-ed/9),'060c20 0c1c3c 14345e 205284 327aac 58a8cc 9cd8e8 e0fafc');bg=rl(.26+.10*n3+.22*np.exp(-(((X-150)/120)**2+((Y-240)/190)**2)),'070814 0e1024 181a38 26264e 383466 504a80');bg[m]=q[m];bg[e]=(170,236,248);return bg
GLASS=_glass();LVA=ORG['inner'];_ly,_lx=np.nonzero(LVA['m']);LCX,LCY=float(_lx.mean()),float(_ly.mean())
def adult(t,q):
    """q 0..1: guards chase the virus out"""
    im=GLASS.copy();im[LVA['m']]=LVA['im'][LVA['m']]
    if q>.8:halo(im,LCX,LCY,60,(120,255,190),.5*ss(q,.8,1))
    for i in range(9):
        an=i*.698+.4;r=lp(13+14*RN[i][0],150,ss(q,.30+.05*(i%5),.95));x=LCX+math.cos(an)*r;y=LCY+math.sin(an)*r*.9;virus(im,t*2,x,y,7,i)
    for i in range(5):
        an=i*1.257+.5;r=(lp(120,50,ss(q,0,.32)) if q<.4 else lp(50,74,ss(q,.4,1)))*(.8+.42*RN[i+9][1]);guard(im,t+i,LCX+math.cos(an)*r,LCY+math.sin(an)*r*.9,20,1,i)
    return im
def sleepers(t,q):
    """his own guards have never seen an enemy: they do not stir while the virus drifts by"""
    im=np.roll(HISB_D,int(t*8)%W,1).copy()
    for i in range(14):a,b,c,d,e=RN[i+90];rbc(im,'hisps',t*.5,(a*(W+40)+t*9)%(W+40)-20,b*H,c*12)
    for x,y,s,p in((52,96,34,0),(250,140,34,3),(92,250,62,1),(262,330,34,5),(40,420,34,2)):guard(im,t,x+2*math.sin(t*.8+p),y+3*math.sin(t*.9+p),s,0,p)
    x,y=lp(320,112,q),lp(150,352,q)+6*math.sin(t*3);x,y=[lp(a,b,q) for a,b in((330,60),(110,360))];x+=40*math.sin(q*3.1);virus(im,t,x,y,30,0);virus(im,t,x+62,y-54,18,3);virus(im,t,x+20,y+66,18,5);return im
# ------------------------------------------------ the liver, close, with shields in front of it
LB_=rl(.24+.09*n3+.03*n1+.30*np.exp(-(((X-150)/120)**2+((Y-230)/130)**2)),'0a0616 180a26 2c1238 46204c 663458 8c5066 b87a78')
LX,LY=150,236
def liver(t,hit=0.):
    im=LB_.copy();a=ORG['liver'];put(im,a['im'],a['m'],LX,LY,1.02*(1+.008*math.sin(t*3)));return im
SEAT=[(112,166),(152,196),(84,214),(196,190),(128,232),(70,270),(226,166),(98,186)]
def invaded(t,q):
    im=liver(t)
    for i,(x,y) in enumerate(SEAT):
        u=cl((q-.07*i)/.45);an=-.4+i*.8;x0,y0=x+math.cos(an)*230,y-abs(math.sin(an))*200-60;s=ss(u,0,1);xx,yy_=lp(x0,x,s),lp(y0,y,s)
        if u>=1:halo(im,x,y,22+3*math.sin(t*5+i),(190,240,80),.55)
        virus(im,t if u<1 else i,xx,yy_+(0 if u>=1 else 0),18,i,1)
    return im
def attack(im,t,t0,R=118,n=7):
    """viruses fly at the shield and bounce off it"""
    for i in range(n):
        a,b,c,d,e=RN[i+120];u=((t-t0)*.95+i/n)%1;an=-2.9+i*2.65/n*1.0+.2*a;f=lp(255,R,u/.55) if u<.55 else lp(R,280,(u-.55)/.45);an2=an+(.28*(u-.55)/.45*(1 if i%2 else -1) if u>.55 else 0);x,y=LX+math.cos(an2)*f,LY+math.sin(an2)*f*1.0;virus(im,t*2,x,y,11.5,i)
        if .53<u<.64:q=(u-.53)/.11;px,py=LX+math.cos(an)*(R-8),LY+math.sin(an)*(R-8);cv2.circle(im,(int(px),int(py)),int(4+12*q),(255,255,236),1)
def donors(t,q):
    """three grown-ups give ready-made antibodies; they run down into one vial"""
    im=ROOM.copy();im=(im*.55).astype(np.uint8);k=Y>300;im[k]=rl(.30+.07*n1+.0006*(Y-300),'140c22 241638 38244e 503464 6e4a7a')[k]
    for j,(d,cc,x) in enumerate(DON):A=spm(im,d,x,176+1.5*math.sin(t*2+j*2),0,.44,None)
    for i in range(30):
        j=i%3;u=(t*.8+RN[i][0])%1;x0=(58,150,242)[j]+14*(RN[i][1]-.5);x=lp(x0,150,ss(u,.15,.8));y=lp(246,392,u);yy(im,'s',7.5 if i%4 else 12,x+5*math.sin(t*3+i),y,int(t*90+i*50)%360)
    I=Image.fromarray(im);dd=ImageDraw.Draw(I);dd.rounded_rectangle((112,382,188,482),9,fill=(120,164,190),outline=(14,18,36),width=3);dd.rectangle((122,366,178,386),fill=(196,208,222),outline=(14,18,36),width=2);lv=int(lp(462,404,cl(q)));dd.rectangle((116,lv,184,477),fill=(120,150,206));im[:]=np.array(I)
    for i in range(16):x=122+RN[i][2]*56;y=lv+8+RN[i][3]*max(4,470-lv-8);yy(im,'s',12,x,y+math.sin(t*3+i),int(i*50+t*20)%360)
    im[390:474,117:120]=(236,248,255);return im
def _bust(d,mt):
    f=d['face'];im=paintf(d['im'],d['P'],f,.92,-.1,(0,0),1.,0.,.9,0.,.1);return dict(im=im,m=d['m'])
_dn=pk('don');DON=[(_bust(PPL['A'],0),0,50),(_bust(_dn['O'],0),0,250),(_dn['M'],0,150)]
# ------------------------------------------------ cots
def _cot(on):
    """one cot from above: wood frame, sheet"""
    h,w=112,64;yy_,xx=np.mgrid[0:h,0:w].astype(float);im=rl(.50+.12*np.sin(yy_/2.2+np.sin(xx/9)*2)-.2*(xx/w),'3a1c10 6a381c 9a5c30 c88850 ecb880 fce0b8');e=(xx>5)&(xx<w-6)&(yy_>6)&(yy_<h-7);sh=.55+.08*np.sin(xx/6+yy_/9)-.15*(xx/w)
    im[e]=rl(sh,'5a2a08 8c4a10 c4761c eca038 fcc868 ffe8a8' if on else '1c3a50 2c5a72 447e92 6ca4b0 a0c8ce d4ecec')[e];im[(xx<1)|(xx>w-2)|(yy_<1)|(yy_>h-2)]=(26,12,14);b=e&((xx<7)|(yy_<9));im[b]=(im[b]*.6).astype(np.uint8);return im
COT=[_cot(0),_cot(1)]
COT=[cv2.resize(q,(52,92),interpolation=0) for q in COT];CP=[(63+58*i,62) for i in range(4)]+[(92+58*i,161) for i in range(3)]+[(92+58*i,260) for i in range(3)]
def cots(t,n):
    im=rl(.24+.05*n1+.05*np.sin(X/9.)*(np.abs((Y/26)%1-.5)<.46)-.12*(np.abs((Y%26)-13)>12),'100c20 1c1632 2c2448 40345e 584876')
    for i,(x,y) in enumerate(CP):
        on=i<n and i!=9;c=COT[1 if on else 0];h,w=c.shape[:2];y0,x0=y-h//2,x-w//2;im[y0+6:y0+h+6,x0+6:x0+w+6]=(im[y0+6:y0+h+6,x0+6:x0+w+6]*.45).astype(np.uint8);im[y0:y0+h,x0:x0+w]=c;b=BBY['cot'][i%4];sp(im,np.dstack([b['im'],b['m']*255]).astype(np.uint8),x,y+3+(1 if (t*.6+i*.3)%1<.5 else 0),sc=.84)
        if on:halo(im,x,y,44,(255,170,50),.28+.06*math.sin(t*5+i));virus(im,t,x+13,y+24,7,i)
    return im
# ------------------------------------------------ vaccine and its lesson
def bigsyr(t,k,q,bob=1.):
    """k 'g' vaccine | 's' antibodies, q 0..1 pressed. gentle: only a bead leaves the tip"""
    im=rl(.20+.08*n3+.42*np.exp(-(((X-150)/130)**2+((Y-190)/130)**2)),'0c0a20 181636 2a2252 443070 684888 9a6c9c d4a0a8' if k=='g' else '081024 101e40 1c3462 305488 4e7cac 7eaacc bcdcec')
    for i in range(26):
        a,b,c,d,e=RN[i+150];x=(a*W+t*8*(1+c))%W;y=(b*H-t*16*(1+d))%H
        if k=='g':sp(im,MIC['p'][7][int(t*3+i)%8],x,y,.55)
        else:yy(im,'s',12 if i%3 else 7.5,x,y,int(i*40+t*30)%360,.6)
    s=SYR[k][min(7,int(q*7.99))];sgn=1 if k=='g' else -1;spm(im,s,150+sgn*34,176+2.5*math.sin(t*2.2),0,1.,(8,10,.5));tx,ty=(150-sgn*96,176+70)
    for i in range(12):
        u=q*1.5-.09*i
        if 0<u:
            x=tx+sgn*(-8+(i*17+8*math.sin(i*2))*min(1,u));y=ty+8+130*min(1,u)*(.35+.65*RN[i][0])+3*math.sin(t*2+i)
            if k=='g':sp(im,MIC['p'][13][int(t*3+i)%8],x,y)
            else:yy(im,'s',22 if i%2 else 12,x,y,int(i*70+t*40)%360)
    return im
def teach(t,q):
    """one harmless piece meets a guard; q>=.62 it wakes"""
    im=np.roll(HISB,int(t*10)%W,1).copy();im=(im*.8).astype(np.uint8)
    for i in range(12):a,b,c,d,e=RN[i+90];rbc(im,'hisps',t*.6,(a*(W+40)+t*12)%(W+40)-20,b*H,c*12)
    w=q>.62;d=.0 if not w else 5*math.exp(-(q-.62)*14)*math.sin(q*90);guard(im,t,150+d,268,62,int(w),0);guard(im,t,38,120,34,0,3);guard(im,t,262,430,34,0,1)
    u=ss(q,0,.60);x,y=lp(300,196,u),lp(40,176,u)+4*math.sin(t*3)*(1-u);halo(im,x,y,34,(255,150,190),.55);sp(im,MIC['p'][26][int(t*3)%8 if u<1 else 2],x,y)
    if w:
        z=(q-.62)/.38
        for j in(0,.4):
            r=(z-j)*170
            if r>6:cv2.circle(im,(150,268),int(r),(255,232,150),2 if r<90 else 1)
    return im
def forge(t,q,pr):
    """the woken guard makes gold antibodies; they lock together into a shield. pr 0..1 built"""
    im=np.roll(HISB,int(t*10)%W,1).copy();im=(im*.62).astype(np.uint8);sx,sy=150,282;guard(im,t,64,96,62,1,0);guard(im,t,246,92,34,1,3)
    halo(im,sx,sy,120,(255,180,60),.35);ghost(im,170,sx,sy,.8)
    sp(im,shield(170,'g',int(cl(pr)*20)),sx,sy);c=sy-85+170*(1.02-cl(pr)*1.04)
    for i in range(26):
        u=(t*1.15+RN[i+20][0])%1;x0,y0=(84,118) if i%3 else (244,112);tx=sx+(RN[i+20][1]-.5)*96;x=lp(x0,tx,u);y=lp(y0,max(208,c),u*u) if pr<1 else 0
        if pr<1:yy(im,'g',12 if i%2 else 7.5,x,y,int(i*47+t*160)%360)
    if pr<1:
        for i in range(6):
            a=RN[i+int(t*12)%40];cv2.line(im,(int(sx+(a[0]-.5)*110),int(c)),(int(sx+(a[0]-.5)*150),int(c-6-16*a[1])),(255,244,190),1)
    return im
# ------------------------------------------------ both thighs
def thighs(t,q,pl=0.):
    """asleep in a romper. q 0..1 needles come near, press, leave; pl plasters"""
    im=WARD.copy();b=pose(t,'romp');A=spm(im,b,150,256,0,.84,(9,10,.5));P=[tuple(A@np.array([*b[k],1.])) for k in('tl','tr')]
    for (x,y),k,s in zip(P,('ss','gs'),(-1,1)):
        if pl>0:
            r=int(9*min(1,pl*1.2));cc=(214,230,250) if s<0 else (252,214,120);cv2.circle(im,(int(x),int(y)),r+1,(40,20,34),-1);cv2.circle(im,(int(x),int(y)),r,cc,-1)
            if r>7:cv2.circle(im,(int(x)-1,int(y)-1),4,(255,255,255),-1)
        d=lp(70,0,ss(q,0,.40)) if q<.76 else lp(0,170,ss(q,.78,1.));f=int(cl((q-.42)/.26)*7.99)
        if q<1:tx,ty=x+s*(4+d),y-d*.42;spm(im,SYR[k][min(7,f)],tx+s*68,ty-30,0,1.,(5,6,.6))
    motes(im,t);return im,P
if __name__=='__main__':
    import time
    w=sys.argv[1];t0=time.time();F=dict(ward=lambda:[ward(.1,.5)[0],ward(.4,1,clink=.05)[0],ward(1,0,1,5,.5)[0],bigbaby(0)],mom=lambda:[mface(.5),pair(.4)[0]],blood=lambda:[blood(1),cutvirus(1,0),cutvirus(1,1),cross_over(1,.55)],body=lambda:[adult(1,.2),adult(1,.7),sleepers(1,.5),cots(1,7)],liv=lambda:[invaded(1,.8),bigsyr(1,'g',.6),bigsyr(1,'s',.5),teach(1,.4),teach(1,.8),forge(1,1,.5)],don=lambda:[donors(1,.5)],th=lambda:[thighs(1,.6)[0],thighs(1,1,1)[0]])[w]()
    print(time.time()-t0);cv2.imwrite(D_+f'w/s_{w}.png',np.concatenate(F,1)[...,::-1])
    if w=='don':cv2.imwrite(D_+'w/s_don.png',np.concatenate([donors(1,.5)],1)[...,::-1])
