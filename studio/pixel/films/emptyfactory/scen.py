import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
from man import *
import thr as TH
from thr import shade,prep
pj=lambda c,X,w=W,h=H:(lambda q:(q[...,0]*c['ppm']+w/2,h/2-q[...,1]*c['ppm'],q[...,2]))((np.asarray(X,float)-c['c'])@c['R'].T)
TH_={k:prep({q:(v.astype(np.float32) if v.dtype==np.float16 else v) for q,v in d.items()}) for k,d in pk('thr').items()}
FA_,ST_,GA_,DE_,PR_,CE_=[pk(n) for n in('factory','street','gate','desk','props','cells')];DAY,PHO,BED,GLS=[pk(n) for n in('dayone','phone_','bed','glass')];NK=pk('neck');BO=pk('bone')
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,38))[:H,:W];INK=(14,8,22)
def ln(im,p,q,c,w=1):cv2.line(im,(int(round(p[0])),int(round(p[1]))),(int(round(q[0])),int(round(q[1]))),c,w)
def stamp(im,s,x,y,sc=1.,z=None,zb=None,al=1.,fl=False,rot=0.):
    """sprite dict or (im,m), centred; z tested against the scene depth"""
    a,m=(s['im'],s['m']) if isinstance(s,dict) else s
    if fl:a,m=a[:,::-1],m[:,::-1]
    if sc!=1. or rot:
        h,w=m.shape;n=int(math.hypot(h,w)*sc)+4 if rot else 0;hh,ww=(n,n) if rot else (max(1,int(round(h*sc))),max(1,int(round(w*sc))));A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=ww/2-w/2;A[1,2]+=hh/2-h/2;a=cv2.warpAffine(a,A,(ww,hh),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(ww,hh),flags=0)>0
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if a1<=a0 or b1<=b0:return
    S=(slice(y0+b0,y0+b1),slice(x0+a0,x0+a1));k=m[b0:b1,a0:a1].copy()
    if z is not None:k&=zb[S]<z
    if al<1:k&=TL[:k.shape[0],:k.shape[1]]<al
    r=im[S];r[k]=a[b0:b1,a0:a1][k]
def warp(im,tex,quad,mask=None):
    h,w=tex.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad));a=cv2.warpPerspective(tex,A,(im.shape[1],im.shape[0]),flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0
    if mask is not None:m&=mask
    im[m]=a[m]
def halo(im,x,y,r,c=(70,56,20),k=.6):
    x,y=int(x),int(y);a,b,e,f=max(0,x-r),max(0,y-r),min(W,x+r),min(H,y+r)
    if e<=a or f<=b:return
    g=1-np.hypot(X[b:f,a:e]-x,Y[b:f,a:e]-y)/r;q=TL[b:f,a:e]<g*k;s=im[b:f,a:e];s[q]=np.clip(s[q].astype(int)+c,0,255)
def motes(im,t,c=(255,232,180),n=18):
    for i in range(n):x=int((i*47+9*math.sin(t*.7+i)+t*6)%W);y=int((i*83-t*8)%H);im[y,x]=c
def tint(im,c,k):return np.clip(im*(1-k)+np.array(c)*k,0,255).astype(np.uint8)
def ring(v,x,y,r,c,w=2):cv2.circle(v,(int(x),int(y)),max(1,int(r)),INK,w+2);cv2.circle(v,(int(x),int(y)),max(1,int(r)),c,w)
NE=lambda r,i:CE_['ne'][r][int(i)%12]
def cocci(im,x,y,a,t,r=4,n=5,z=None,zb=None):
    """a chain of round bacteria"""
    for i in range(n):
        u=(i-(n-1)/2)*r*1.7;px,py=int(x+math.cos(a)*u-math.sin(a)*2.2*math.sin(i*1.1+t*5)),int(y+math.sin(a)*u+math.cos(a)*2.2*math.sin(i*1.1+t*5))
        if not(r+1<px<W-r-2 and r+1<py<H-r-2) or (z is not None and zb[py,px]>z):continue
        cv2.circle(im,(px,py),r+1,(24,10,44),-1);cv2.circle(im,(px,py),r,(150,84,206),-1);cv2.circle(im,(px-r//4,py-r//4),max(1,r//2),(204,150,244),-1);im[py-r//2,px-r//2]=(255,240,255)
def germ(im,x,y,i,t,r=15,z=None,zb=None,a=None):
    """one bacterium, a rod or a chain"""
    if i%3==2:cocci(im,x,y,(a or 0)+.35*math.sin(t*3+i),t+i,max(2,r//4),5,z,zb)
    else:stamp(im,CE_['ba'][r][int(round(((a or 0)+.28*math.sin(t*5+i*2))/(math.pi/8)))%16],x,y,z=z,zb=zb)
# ---------------------------------------------------------------- score
def hud(v,t,g,y=26,x=11):
    w,h=172,42;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(16,18,44);cc=(255,84,92) if g<.3 else (255,186,70) if g<.65 else (255,226,140);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+7),'GUARDS (NEUTROPHILS)',SK,(206,212,244));n=g*10
    for i in range(10):
        cx,cy=x+13+int(i*16.2),y+27;on=i<n-.01 or (i==0 and g>.02);cv2.circle(v,(cx,cy),7,(30,32,70),-1)
        if on:
            cv2.circle(v,(cx,cy),6,(250,214,222),-1)
            v[cy:cy+2,cx-4:cx-1]=v[cy-2:cy,cx-1:cx+2]=v[cy:cy+2,cx+2:cx+5]=(102,52,164)
            pass
        else:cv2.circle(v,(cx,cy),6,(58,60,104),1)
    if g<.3 and int(t*6)%2:cv2.rectangle(v,(x-1,y-1),(x+w,y+h),cc,1)
def hud2(v,t,g,y=26,x=11):
    w,h=140,40;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(16,18,44);cc=(255,110,70) if g>.75 else (255,206,90) if g>.6 else (110,226,170);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+7),'THYROID HORMONE',SK,(206,212,244));n=int(round(10*g))
    for i in range(10):
        a=x+6+i*13;v[y+20:y+34,a:a+11]=cc if i<n else (40,44,86)
        if i<n:v[y+20:y+22,a:a+11]=np.minimum(255,np.array(cc)+50)
# ---------------------------------------------------------------- the throat, seen over the tongue
def throat(t,red=0.,germs=0.,amb=.30,lx=0.):
    d=TH_[(0.,1.,(0.,.8,0.,-.8)[int(t*2.2)%4])];im=shade(d,t,lx+1.4*math.sin(t*2.1),1+math.sin(t*2.7),1.,32,(red,red),amb)
    if red>.5:q=(np.hypot((X-150)/150,(Y-215)/150)<1)&(TL<.20+.14*math.sin(t*9));im[q]=np.clip(im[q]*.72+np.array([210,24,30])*.30,0,255).astype(np.uint8)
    if germs>0:
        r=np.random.default_rng(5)
        for i in range(46):
            u=r.uniform();v_=r.uniform();x=150+(v_-.5)*(290-60*(1-u));y=300+190*u;s=9 if y<350 else 15
            if i>=30:x=150+(v_-.5)*250;y=130+170*u;s=9
            if r.uniform()<germs:germ(im,x+9*math.sin(t*1.3+i*2),y+4*math.sin(t*1.9+i),i,t,s,a=i*.9)
    return im
LZ=PR_['loz'];TNG_Y=404
def lozenge(im,x,y,i,sc=.62,sq=0.):
    a,m=LZ[i]['im'],LZ[i]['m']
    if sq:h,w=m.shape;A=np.float32([[1+.14*sq,0,-w*.07*sq],[0,1-.22*sq,h*.11*sq]]);a=cv2.warpAffine(a,A,(w,h),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(w,h),flags=0)>0
    stamp(im,(a,m),x,y,sc)
def wetsh(im,x,y,rx,ry):q=(np.hypot((X-x)/rx,(Y-y)/ry)<1)&(TL<.75);im[q]=(im[q]*.45).astype(np.uint8)
# ---------------------------------------------------------------- him
_o=PHO[0]['im'];OFF=cv2.resize(cv2.GaussianBlur(_o[0:140,24:105],(0,0),1.6),(W,H),interpolation=0);OFF=ramp(np.clip((OFF@np.array([.3,.59,.11]))/255.*1.25,0,.99),hx('0a0a24 141640 22245e 343480 4e46a0 8456a8 c87890 f8b070 ffe0a0'),.9).astype(np.uint8)
def him(t,o=0.,bulge=None,flush=0.,dy=0.,bg=None,dark=0.,**k):
    im=(OFF if bg is None else bg).copy();motes(im,t);f,m=face(t,o,**k);f=f.copy()
    if flush>0:
        M_=MN[0];b=np.tile(B8+.5,(f.shape[0]//8+1,f.shape[1]//8+1))[:f.shape[0],:f.shape[1]];g=.75*np.exp(-(((np.abs(M_.X)-36)/15)**2+((M_.Y-768)/15)**2))+.35*np.exp(-((M_.X/50)**2+((M_.Y-842)/16)**2));q=m&(b<flush*g);f[q]=np.clip(f[q]*.60+np.array([236,60,50])*.42,0,255).astype(np.uint8)
    if bulge is not None:
        M_=MN[0];cx=41*bulge;g=np.exp(-(((M_.X-cx)/13)**2+((M_.Y-750)/12)**2))*min(1,abs(bulge)*1.4);A=(M_.X-cx)*g*.62*M_.s/1000;B_=-(M_.Y-750)*g*.62*M_.s/1000;f=cv2.remap(f,(M_.xx-A).astype(np.float32),(M_.yy-B_).astype(np.float32),0);l=np.clip(g,0,1);b=np.tile(B8+.5,(f.shape[0]//8+1,f.shape[1]//8+1))[:f.shape[0],:f.shape[1]];kb=min(1,abs(bulge));rr=np.hypot((M_.X-cx)/17,(M_.Y-750)/15);sh=(-(M_.X-cx)*.45+(M_.Y-750)*.8)/14;fo=np.clip(1-rr*rr,0,1)**.7;q=m&(rr<1);f[q]=np.clip(f[q].astype(int)+np.round((sh*44+12)*fo*kb+(b-.5)*12*fo)[q][:,None].astype(int),0,255)
    ff=f[20:540,15:315];mm=m[20:540,15:315];dy=int(round(dy))
    if dy:ff=np.roll(ff,dy,0);mm=np.roll(mm,dy,0);
    if dy<0:ff[dy:]=ff[dy-1:dy];mm[dy:]=mm[dy-1:dy]
    if dy>0:ff[:dy]=ff[dy:dy+1];mm[:dy]=mm[dy:dy+1]
    e=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[e]=INK;im[mm]=ff[mm]
    if dark:im=(im*(1-dark)).astype(np.uint8)
    return im
# ---------------------------------------------------------------- desk and box
def ui(w,h,ph):
    a=np.zeros((h,w,3),np.uint8);yy=np.arange(h)[:,None]*np.ones((1,w));a[:]=ramp_(yy/h*.6+.2,hx('10163e 1a2660 2a3c8a 3e58b0 5c7ccc'));cv2.rectangle(a,(6,24),(w-7,h-52),(18,14,40),-1);cv2.rectangle(a,(7,25),(w-8,h-53),(246,240,224),-1);cx=w//2;cv2.circle(a,(cx,50),17,(216,50,60),-1);a[46:55,cx-11:cx+12]=(255,255,255);a[39:62,cx-4:cx+5]=(255,255,255)
    txt(a,(cx,86),'COME IN',VT(32),(24,18,40),'mm');txt(a,(cx,114),'TODAY',VT(32),(206,34,48),'mm')
    for i,c in((-1,(210,60,70)),(1,(60,190,120))):
        r=13+int(2*math.sin(ph*20)*(i>0));cv2.circle(a,(cx+i*30,h-26),r,(14,14,40),-1);cv2.circle(a,(cx+i*30,h-26),r-1,c,-1)
    return a
def ramp_(v,p):h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)].astype(np.uint8)
def phone_big(im,x,y,t,rot=0.):
    s=PR_['phoneb'];a=s['im'].copy();warp(a,ui(124,206,t),s['quad'],s['m']);m=s['m'];sh=np.zeros((H,W),bool);stamp(im,(np.zeros_like(a)+np.array([14,12,40],np.uint8),m),x+7,y+8,al=.7,rot=rot);stamp(im,(a,m),x,y,rot=rot)
def _lab(w,h,small=False):
    a=np.full((h,w,3),(244,246,250),np.uint8);txt(a,(w//2,int(h*.36)),'CARBIMAZOLE',VT(32),(24,22,60),'mm');a[int(h*.60):int(h*.60)+2,w//2-60:w//2+60]=(190,196,212);a[int(h*.74):int(h*.89)]=(226,64,62);return a
BX_=[]
for s in PR_['box']:
    a=s['im'].copy();i=[j for j,n in enumerate(s['names']) if n=='box'][0];q=np.zeros(s['m'].shape,np.uint8);cv2.fillPoly(q,[np.round(s['quad']).astype(np.int32)],1);m=s['m']&(q>0);t_=a.copy();warp(t_,_lab(212,86),s['quad'],m);k=(t_!=a).any(-1)&(t_.sum(-1)<560);a[k]=t_[k];BX_.append((a,s['m'],s['quad']))
def carton(im,x,y,op=0.,sc=1.,al=1.):a,m,_=BX_[int(round(cl(op)*3))];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;b=a.copy();b[o&~m]=INK;stamp(im,(np.zeros_like(b)+np.uint8(12),m),x+8,y+9,sc,al=.6*al);stamp(im,(b,o),x,y,sc,al=al)
DP=lambda x,y,z:pj(DE_['cam'],(x,y,z))[:2]
_bd=PR_['boxd'];BD=_bd['im'].copy();_w=_bd['quad'];BDM=_bd['m']
def shd(im,s,x,y,dx=6,dy=5):stamp(im,(np.zeros_like(s['im'])+np.array([16,14,48],np.uint8),s['m']),x+dx,y+dy,al=.62)
def desk(t,box=None,loz=None,tin=True):
    im=DE_['im'].copy();motes(im,t)
    for i in range(5):   # steam
        u=(t*.45+i/5)%1;x,y=DP(-.92,.36+.75*u,-1.0);x+=5*math.sin(u*7+i*2+t);q=(np.hypot(X-x,(Y-y)*.8)<3+7*u)&(TL<.34*(1-u));im[q]=np.clip(im[q].astype(int)+70,0,255)
    if tin:x,y=DP(-.42,0,.35);shd(im,PR_['tin'],x,y-14,8,6);stamp(im,PR_['tin'],x,y-14)
    if box is not None:
        x,y=DP(box,.2,1.02);s=dict(im=BD,m=BDM);shd(im,s,x,y,8,8);stamp(im,s,x,y)
        q=(_w-np.array([80,55]))+np.array([x,y]);z=np.zeros((40,124,3),np.uint8);
        if 0<x<W:a=im.copy();warp(a,_lab(140,56),q);k=(a.sum(-1)<420)&(np.abs(Y-y)<60);im[k]=a[k]
    return im
# ---------------------------------------------------------------- neck with the thyroid and its tap
NB=bgd('0a0a22 12133a 1e2054 2e3070 424690 5c62ae',11,(150,250,130)).astype(np.uint8);_n=NK['f'];NTH=np.isin(_n['pid'],[_n['names'].index(q) for q in('thy','tve','tar')])&_n['m'];GP=NK['pt']['isth'];LB_=(208,268)
def neck(t,over=0.,tap=None,flow=0.,calm=0.):
    im=NB.copy();motes(im,t,(120,130,200));a=_n['im'].copy();p=.5+.5*math.sin(t*(11 if over>.5 else 4))
    if over>0:g=NTH&(TL<(.30+.40*p)*over);a[g]=np.clip(a[g]*.55+np.array([255,150,30])*.55,0,255).astype(np.uint8)
    m=_n['m'];im[m]=a[m]
    if over>.05:e=(cv2.dilate(NTH.astype(np.uint8),np.ones((3,3)))>0)&~NTH;im[e]=np.array((255,190,70))*(.5+.5*p*over)
    if tap is not None:
        x,y=232,330;s=PR_['tap'][int(tap)%8];o=cv2.dilate(s['m'].astype(np.uint8),np.ones((3,3)))>0;b=s['im'].copy();b[o&~s['m']]=INK;stamp(im,(b,o),x,y);sx,sy=x+48,y+40
        n=int(26*flow)
        for i in range(26):
            if i>=n:continue
            u=(t*1.15+i/26*1.0+.37*(i%3))%1;r=2+(i%3);xx=sx+(i%5-2)*2.4*flow;yy=sy+4+150*u*u+30*u
            if 6<yy<H-8:cv2.circle(im,(int(xx),int(yy)),r+1,(90,44,4),-1);cv2.circle(im,(int(xx),int(yy)),r,(255,196,52),-1);im[int(yy)-1,int(xx)-1]=(255,250,210)
    return im
def beads(im,t,n,k=1.):
    """hormone drifting out of the gland"""
    for i in range(int(n)):
        u=(t*.55+i*.381)%1;a=i*2.4;x=GP[0]+math.cos(a)*(30+130*u);y=GP[1]-10+math.sin(a)*(20+170*u)
        if 6<x<W-7 and 6<y<H-7:cv2.circle(im,(int(x),int(y)),4,(90,44,4),-1);cv2.circle(im,(int(x),int(y)),3,(255,196,52),-1);im[int(y)-1,int(x)-1]=(255,250,210)
# ---------------------------------------------------------------- exactly one thousand people, one lit
def _crowd():
    pal=[((112,130,214),(66,78,150)),((140,116,216),(84,66,152)),((92,150,204),(52,92,146)),((166,128,206),(102,74,146))];r=np.random.default_rng(3);a=np.zeros((480,270,3),np.uint8);a[:]=ramp_(np.full((480,270),.3)+noise(480,270,30,2)*.08,hx('0a0a22 10112e 181a40'));P=[]
    for j in range(40):
        for i in range(25):
            x,y=10+i*10+5,20+j*11;P.append((x,y));c,d=pal[r.integers(4)];person(a,x,y,c,d,r.integers(2))
    assert len(P)==1000;return a,P
def person(a,x,y,c,d,hj=0):
    a[y+4:y+10,x-3:x+4]=d;a[y+4:y+9,x-2:x+3]=c;a[y:y+4,x-1:x+2]=c;a[y+1:y+3,x-2:x+3]=c
    if hj:a[y+3:y+5,x-2:x+3]=c
CRW,CPX=_crowd();ONE=CPX[17*25+13]
def crowd(t,k):
    """k 0 close on him .. 1 everybody"""
    a=CRW.copy();x,y=ONE
    for i in range(14):   # a few of them shift
        j=(int(t*7)*37+i*71)%1000;px,py=CPX[j];a[py+1:py+3,px-1:px+2]=np.minimum(255,a[py+1:py+3,px-1:px+2].astype(int)+26)
    p=.5+.5*math.sin(t*12);yy,xx=np.mgrid[0:480,0:270];g=np.hypot(xx-x,yy-y-4);q=(g<13+3*p)&(np.tile(B8+.5,(60,34))[:480,:270]<.6*(1-g/17));a[q]=np.clip(a[q].astype(int)+[130,80,10],0,255);person(a,x,y,(255,206,74),(200,110,20));z=lp(4.6,1.,k);w,h=270/z,480/z;x0=np.clip(x-w/2,0,270-w);y0=np.clip(y+4-h/2,0,480-h);A=np.float32([[z,0,-x0*z],[0,z,-y0*z]]);v=cv2.warpAffine(a,A,(270,480),flags=0);return v,((x-x0)*z,(y+4-y0)*z)
# ---------------------------------------------------------------- see-through (clothed) man, neck to hip
_g=GLS;_v=_g['v'];_h=_v.shape[0];GL_=np.zeros((_h,W,3),np.uint8);GL_[:]=ramp_(np.full((_h,W),.25)+noise(_h,W,34,4)*.07,hx('080a1e 0e1132 161a48 20265e'));_m=_g['m'];GL_[_m]=ramp_(np.clip(_v*.92-.05,0,.99),hx('0a1030 101c4a 183068 22488a 3068aa 4a8ec6 7ab6dc b6def0'))[_m];_e=(cv2.dilate(_m.astype(np.uint8),np.ones((3,3)))>0)&~_m;GL_[_e]=(120,214,250);GL_[_g['e']]=(56,110,160)
_k=_g['org']['m'];_q=_k&(np.tile(B8+.5,(_h//8+1,W//8+1))[:_h,:W]<.62);GL_[_q]=np.clip(_g['org']['im'][_q]*np.array([.55,.62,.95])*.85+np.array([8,22,60]),0,255).astype(np.uint8);_e=(cv2.dilate(_k.astype(np.uint8),np.ones((3,3)))>0)&~_k;GL_[_e]=(24,50,110)
for q in('lar','pel'):k=_g[q]['m'];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;GL_[o]=(10,14,40);GL_[k]=_g[q]['im'][k]
_s=.86/2.6;stamp(GL_,(_n['im'],NTH),150+0,_h/2-(.655-_g['cy'])*860,_s)
GY=lambda y:_h/2-(y-_g['cy'])*860
def glass(t,y0,pill=None,hit=0.):
    y0=int(np.clip(y0,0,_h-H));im=GL_[y0:y0+H].copy();motes(im,t,(120,200,240))
    if pill is not None:
        for i in range(9):
            q=max(0,pill-.018*i);x,y=path(q);y-=y0
            if i and 4<y<H-4:cv2.circle(im,(int(x),int(y)),max(1,5-i//2),(255,150-8*i,120),-1)
        x,y=path(pill);stamp(im,PR_['pill'][int(t*10)%4],x,y-y0)
    return im
def path(q):
    """swallowed, then carried down to the hip bone"""
    P=[(150,GY(.70)),(151,GY(.55)),(156,GY(.38)),(150,GY(.24)),(176,GY(.20)),(206,GY(.135))];u=cl(q,0,.9999)*(len(P)-1);j=int(u);f=u-j;return (lp(P[j][0],P[j+1][0],f),lp(P[j][1],P[j+1][1],f))
BBG=bgd('0a0a22 141538 22244e 343668 4c4e88',5,(150,200,140)).astype(np.uint8)
def bone(t):
    im=BBG.copy();motes(im,t,(130,140,200));m=BO['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=INK;im[m]=BO['im'][m];w=BO['win'];g=w&(TL<.16+.12*math.sin(t*9));im[g]=np.clip(im[g].astype(int)+[90,64,10],0,255)
    for i in range(7):
        x,y=158+44*math.cos(i*2.4+t*.6)*math.sqrt((i+.5)/7),196+34*math.sin(i*2.4+t*.6)*math.sqrt((i+.5)/7);stamp(im,NE(7,i+t*6),x,y)
    return im
# ---------------------------------------------------------------- factory
FY=(1.36,.26,-.84,-1.94);TX,TZ=1.26,.10;_L=[l.astype(np.int16) for l in FA_['L']];_FB=FA_['b'].astype(np.int16)
def factory(t,on=(1,1,1,1),bt=None,dens=(1,1,1,1)):
    """on: lamp level per floor; bt: belt clock per floor"""
    im=_FB.copy();bt=(t,)*4 if bt is None else bt
    for j in range(4):
        k=on[j]
        if k>0:im+=(_L[j]*k).astype(np.int16)
    im=np.clip(im,0,255).astype(np.uint8)
    for j in range(4):
        k=on[j];im[FA_['win'][j]]=(74,70,150) if k<.3 else (255,214,120);im[FA_['dial'][j]]=(90,90,130) if k<.3 else (250,240,214)
        if k>.3:im[FA_['bulb'][j]]=(255,248,206);[halo(im,*pj(FA_['cam'],(x,FY[j]+.74,.3))[:2],34,(90,60,14),.55*k) for x in(-.42,.44)]
        b=FA_['belt'][j]&((((FA_['X'][...,0]-bt[j]*.55)*7)%1)<.22);im[b]=np.clip(im[b].astype(int)+40,0,255)
        # dial needle
        x,y,_=pj(FA_['cam'],(-1.14,FY[j]+.34,.37));a=lp(2.6,.3,k)+.12*math.sin(t*17+j)*k;ln(im,(x,y),(x+5*math.cos(a),y-5*math.sin(a)),(200,30,40),1)
        # guards riding out, then falling into the vessel
        for i in range(8):
            u=((bt[j]*.55+i*.30)%2.4)/2.4;al=dens[j]
            if i/8>=al:continue
            if u<.78:xx=lp(-.70,1.0,u/.78);yy=FY[j]+.225+.10;zz=.2
            else:q=(u-.78)/.22;xx=lp(1.0,TX,min(1,q*2.4));yy=FY[j]+.325-1.05*q*q*1.2;zz=.12
            x,y,z=pj(FA_['cam'],(xx,yy,zz));stamp(im,NE(10,(i*5+(xx*9 if u<.78 else t*10))),x,y,z=z+.12,zb=FA_['z'])
    d=sum(on)/4
    for i in range(16):   # red cells in the vessel
        y=2.7-((t*.9+i*.37)%5.5);x,yy,z=pj(FA_['cam'],(TX+.12*math.sin(i*2.3),y,TZ));stamp(im,CE_['rb'][6][int(i+t*7)%12],x,yy,z=z+.1,zb=FA_['z'])
    motes(im,t);return im
# ---------------------------------------------------------------- streets
_SL=ST_['L'][0].astype(np.int16);_SB=ST_['b'].astype(np.int16)
def spos(i,t,sp=.5):
    """walkers keep to four lanes round the crossing"""
    lane=i%4;u=((t*sp+i*.618*7)%7.4)-3.7;return [(-.50,u),(u,.50),(.52,-u),(-u,-.50)][lane]
def street(t,lamps=1.,guards=1.,germs=0.,red=0.,red_cells=1.,n=14):
    im=np.clip(_SB+(_SL*lamps).astype(np.int16),0,255).astype(np.uint8);im[ST_['bulb']]=(255,248,206) if lamps>.4 else (96,92,130)
    if red>0:im=np.clip(im*np.array([1+.35*red,1-.30*red,1-.35*red]),0,255).astype(np.uint8)
    L=[]
    for i in range(int(20*red_cells)):
        u=((t*.9+i*.41*3)%9)-4.5;s=(i%5-2)*.13;x,z=(s,u) if i%2 else (u,s);L.append((x,.10,z,'r',i))
    r=np.random.default_rng(9);order=r.permutation(n)
    for i in range(n):
        g=guards*n-order[i]
        if g<=0:continue
        x,z=spos(i,t);L.append((x,.20,z,'g',i,min(1,g)))
    for i in range(int(germs)):x,z=spos(i,t+i*1.3,.62);r_=np.random.default_rng(i+40);L.append((x+r_.uniform(-.22,.22),.14,z+r_.uniform(-.22,.22),'b',i))
    L.sort(key=lambda q:q[0]+q[2])
    for q in L:
        x,y,z=pj(ST_['cam'],q[:3])
        if q[3]=='r':stamp(im,CE_['rb'][6][int(q[4]*3+t*5)%12],x,y,z=z+.15,zb=ST_['z'])
        elif q[3]=='g':halo(im,x,y+4,24,(110,96,50),.65*q[5]);stamp(im,NE(10,q[4]*3+t*7),x,y-3+1.6*abs(math.sin(t*8+q[4])),z=z+.25,zb=ST_['z'],al=q[5])
        else:germ(im,x,y,q[4],t,9,z+.2,ST_['z'],a=.5 if q[4]%2 else 2.6)
    motes(im,t);return im
# ---------------------------------------------------------------- the gate
_GB=GA_['b'].astype(np.int16);_GL=[l.astype(np.int16) for l in GA_['L']];SGN=GA_['sign'];WZ_=np.where(GA_['wall'],GA_['z'],-99.)
def gate(t,ghost=1.,walk=0.,lamp=1.,n=16):
    im=np.clip(_GB+(_GL[0]*lamp).astype(np.int16)+_GL[1],0,255).astype(np.uint8);im[GA_['bulb']]=(255,248,206) if lamp>.4 else (110,96,120);x,y=SGN.mean(0);txt(im,(int(x),int(y)+1),'THROAT',VT(32),(255,236,190),'mm')
    for s in(-1,1):halo(im,*pj(GA_['cam'],(s*1.10,.60,.5))[:2],40,(90,60,20),.5*lamp)
    G=[]
    for i in range(n):
        r=np.random.default_rng(i+3);q=walk*1.25-.05*i;xz=(r.uniform(-1.2,1.2),lp(2.2,.95,r.uniform()));tx=r.uniform(-.40,.40);k=cl(q);x=lp(xz[0],tx,min(1,k*1.8));z=lp(xz[1],-1.9,k);G.append((z,x,i,k))
    for z,x,i,k in sorted(G):px,py,pz=pj(GA_['cam'],(x+.03*math.sin(t*3+i),-.82+.03*abs(math.sin(t*7+i)),z));germ(im,px,py,i,t,15 if z>-.6 else 9,pz+.06,GA_['z'],a=1.2 if 0<k<1 else .4*i)
    if ghost!=0:
        for s in(-1,1):
            x,y,z=pj(GA_['cam'],(s*.36,-.62,.45));a=cl(ghost)
            if a>0:halo(im,x,y,34,(80,70,40),.5*a);stamp(im,NE(22,t*5+s),x,y+math.sin(t*4+s),al=a)
            if a<1:
                for j in range(20):
                    if (j+int(t*8))%2:b=j/20*2*math.pi;ln(im,(x+22*math.cos(b),y+22*math.sin(b)),(x+22*math.cos(b+.2),y+22*math.sin(b+.2)),(255,232,170),2)
    motes(im,t);return im
# ---------------------------------------------------------------- blood, close
PLB=bgd('16040e 26081a 3a0e24 521630 6e2240',9,(150,230,150)).astype(np.uint8)
def blood(t,n=22,seed=1):
    im=PLB.copy();r=np.random.default_rng(seed)
    for i in range(n):x=(r.uniform(0,360)+t*r.uniform(26,60))%360-30;y=r.uniform(0,520)+8*math.sin(t*2+i);stamp(im,CE_['rb'][(9,14)[i%2]][int(i*3+t*5)%12],x,y,al=.82 if i%2==0 else 1.)
    return im
def hero(t,eat=0.):
    """a guard takes a bacterium in; eat 0..1"""
    im=blood(t);x,y=150+math.sin(t*2)*4,248+math.sin(t*3)*3;k=eat
    for i in range(3):
        q=cl((k-.05-.26*i)/.34);sx,sy=[(228,150),(70,338),(226,340)][i];gx,gy=lp(sx,x+(10-10*i),ss(q,0,.8)),lp(sy,y+4*(i-1),ss(q,0,.8));
        if q<.62:germ(im,gx+4*math.sin(t*9+i),gy,i,t,24 if q<.4 else 15,a=1.1*i+.4)
        if .25<q<.62:   # an arm reaches out
            a=math.atan2(gy-y,gx-x);d=math.hypot(gx-x,gy-y);rr=np.linspace(40,min(d+6,96),9);[ (cv2.circle(im,(int(x+math.cos(a)*u),int(y+math.sin(a)*u)),int(24-9*j/8)+2,(16,4,20),-1)) for j,u in enumerate(rr)];[(cv2.circle(im,(int(x+math.cos(a)*u),int(y+math.sin(a)*u)),int(24-9*j/8),(236,184,196),-1)) for j,u in enumerate(rr)];
            if q<.62:germ(im,gx,gy,i,t,15,a=1.1*i+.4)
    s=1+.05*max(0,math.sin(k*3*2*math.pi));halo(im,x,y,100,(60,40,30),.5);stamp(im,NE(62,t*5),x,y,s)
    for i in range(3):
        q=cl((k-.05-.26*i)/.34)
        if q>=.62 and q<1:germ(im,x-30+22*i,y+30-6*i,i,t,9)
    return im
# ---------------------------------------------------------------- warning light, tube, film under the microscope, ward
WB=bgd('0a0a22 141538 20224c 2e3064 40427e',14,(150,210,120)).astype(np.uint8)
def beacon(t,cov):
    im=WB.copy();on=(1-ss(cov,.55,.95));p=.5+.5*math.sin(t*6);a=t*3.4;x,y=150,235
    if on>.05:
        th=np.arctan2(Y-y+20,X-x);w=np.abs(np.angle(np.exp(1j*(th-a))));w2=np.abs(np.angle(np.exp(1j*(th-a-math.pi))));q=(np.minimum(w,w2)<.34)&(TL<.75*on*np.clip(1.25-np.hypot(X-x,Y-y)/300,0,1));im[q]=np.clip(im[q]*.6+np.array([230,40,44])*.7,0,255).astype(np.uint8);halo(im,x,y-10,130,(150,20,24),.8*on*(.5+.5*p))
    s=PR_['beacon'];b=s['im'].copy();d=s['pid']==s['names'].index('dome')
    b[d]=np.clip(b[d]*(lp(.34,.85+.35*p,on)),0,255);o=cv2.dilate(s['m'].astype(np.uint8),np.ones((3,3)))>0;b[o&~s['m']]=INK;stamp(im,(b,o),x,y,1.25)
    if cov>0:
        q=PR_['para'][0];o=cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0;b=q['im'].copy();b[o&~q['m']]=INK;yy=lp(-110,y-12,ss(cov,0,.7));stamp(im,(b,o),x,yy,1.32,rot=30*(1-ss(cov,0,.7)))
    return im
def tube(t,q):
    """the blood tube drops into its rack"""
    im=cv2.GaussianBlur(ST_['b'],(0,0),3)[:, :].copy();im=ramp_(np.clip((im@np.array([.3,.59,.11]))/255.*1.6+.06,0,.99),hx('0a0a24 14163e 20245a 30367a 464e9a')).astype(np.uint8);im[404:]=ramp_(np.clip(.55-.3*(Y[404:]-404)/116+.03*noise(116,W,3,2),0,.99),hx('2a1406 5a300c 8e5414 c07e24 e6a840'));im[402:405]=INK
    R=PR_['rack'];T_=PR_['tube'];y=lp(-240,246,min(1,q/.55)**2)
    if q>.55:u=(q-.55)/.45;y=246-9*abs(math.sin(u*math.pi*2))*(1-u)
    o=cv2.dilate(T_['m'].astype(np.uint8),np.ones((3,3)))>0;b=T_['im'].copy();b[o&~T_['m']]=INK;stamp(im,(b,o),150,y);o=cv2.dilate(R['m'].astype(np.uint8),np.ones((3,3)))>0;b=R['im'].copy();b[o&~R['m']]=INK;stamp(im,(b,o),150,240)
    return im,y
def tag(im,x,y,s,col=(208,36,50),rot=0):
    a=np.zeros((46,112,3),np.uint8);a[:]=col;a[2:4,2:-2]=(255,150,140);cv2.rectangle(a,(0,0),(111,45),INK,2);txt(a,(56,24),s,VT(48),(255,248,236),'mm');stamp(im,(a,np.ones(a.shape[:2],bool)),x,y,rot=rot)
def micro(t,q):
    """a stained drop of blood: red cells, and nobody else"""
    im=np.zeros((H,W,3),np.uint8);im[:]=(10,10,28);d=np.hypot(X-150,Y-250);k=d<132;im[k]=ramp(np.clip(.8+.05*noise(H,W,12,3)-.25*(d/132)**4,0,.99),hx('c08a90 dcb0ae f0d2c8 fae8dc fff6ec'),.8)[k];r=np.random.default_rng(12);P=[]
    while len(P)<70:
        p=r.uniform((20,120),(280,380));g=[(98,200),(196,262),(122,322)]
        if all(np.hypot(*(p-u))>21 for u in P) and all(np.hypot(p[0]-a,p[1]-b)>34 for a,b in g):P.append(p)
        elif r.random()<.004:break
    for i,(x,y) in enumerate(P):
        if math.hypot(x-150,y-250)<150:stamp(im,CE_['rb'][9][(i*5)%4],x+1.2*math.sin(t*1.5+i),y+1.2*math.cos(t*1.3+i))
    for i,(x,y) in enumerate([(98,200),(196,262),(122,322)]):
        if q<1:stamp(im,NE(22,i*3+t*2),x,y,al=1-q)
        if q>.3:
            for j in range(18):
                if (j+int(t*7))%2:b=j/18*2*math.pi;ln(im,(x+22*math.cos(b),y+22*math.sin(b)),(x+22*math.cos(b+.25),y+22*math.sin(b+.25)),(200,40,70),2)
    im[~k]=(10,10,28);cv2.circle(im,(150,250),134,(60,64,120),4);cv2.circle(im,(150,250),138,(20,20,50),4);return im
BDI=np.clip(BED['f']*1.+BED['s']*.8,0,255).astype(np.uint8);BL=np.asarray(BED['line']);MCD=BED['mlcd']
def ward(t,abx=0.,g=0.):
    im=BDI.copy();q=BED['lcd'];w,h=88,54;s=np.zeros((h,w,3),np.uint8);s[:]=(8,20,40);xs=np.arange(3,w-3);yy=(h*.40-9*np.exp(-(((xs-t*46)%40-20)/2.)**2)+3*np.exp(-(((xs-t*46)%40-28)/4.)**2)).astype(int);cv2.polylines(s,[np.stack([xs,yy],1).astype(np.int32)],False,(110,240,170),1);yy=(h*.75+4*np.sin((xs-t*30)*.22)).astype(int);cv2.polylines(s,[np.stack([xs,yy],1).astype(np.int32)],False,(110,190,255),1);k=im.copy();warp(k,s,q);im[MCD]=k[MCD]
    bx,by=BED['bag']
    if abx>0:
        halo(im,bx,by,34,(30,70,90),.7*abx)
        for i in range(12):
            u=(t*.42+i/12)%1
            if u<abx*1.3:p=BL[int(u*39)];cv2.circle(im,(int(p[0]),int(p[1])),3,(10,40,80),-1);cv2.circle(im,(int(p[0]),int(p[1])),2,(110,226,255),-1)
    motes(im,t);return im
def dayone(t,k):
    d=DAY[int(round(cl(k)*2))];im=d['im'].copy();(x0,y0),(x1,y1)=[(int(a),int(b)) for a,b in d['cal']];h=(y1-y0);im[y0:y0+int(h*.30),x0:x1]=(206,40,52);im[y0+int(h*.30):y1,x0:x1]=(248,242,226);txt(im,((x0+min(x1,W))//2+0,y0+int(h*.15)+1),'DAY',VT(32),(255,246,236),'mm');txt(im,((x0+min(x1,W))//2,y0+int(h*.66)),'1',VT(48),(24,18,40),'mm');motes(im,t);return im,d
def phoneup(t,k):
    d=PHO[int(round(cl(k)*3))];im=d['im'].copy()
    for i in range(16):x,y=(i*53)%200+90,(i*37)%90+170;im[y,x]=(255,236,170) if math.sin(t*3+i*2)>0 else im[y,x]
    motes(im,t);return im
if __name__=='__main__':
    o=[throat(1,1.),throat(1,.3,1.),him(1.,.05,bulge=1.),him(1.,.1,flush=1.,worry=1.),desk(1,.45),neck(1,1.,0,1.),glass(1,560,1.),bone(1.),factory(1.),factory(1,(0,0,1,1),dens=(.2,.2,1,1)),street(1.),street(1.,.3,0,20,.6),gate(1.,1.),gate(1.,0,.5,.6),hero(1,.3),beacon(1,0),beacon(1,1),tube(1,1.)[0],micro(1,.5),ward(1,1.),dayone(1,1.)[0]]
    a=OFF.copy();phone_big(a,150,220,1.);o.append(a);a=desk(1);carton(a,150,240,1.);o.append(a);v,_=crowd(1,1.);a=np.zeros((H,W,3),np.uint8);a[20:500,15:285]=v;o.append(a)
    cv2.imwrite(D_+'t/scen.png',np.concatenate([np.concatenate(o[i:i+8],1) for i in(0,8,16)],0)[...,::-1])
