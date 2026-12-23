import sys;sys.path.insert(0,'/home/claude/px/vid/tubebug')
from kit import *
import functools,cplan as cp
ME='/home/claude/px/vid/tubebug/'
C,DUR=cues('tubebug',dict(half=('half his',0,-.05),same=('same thing',0,0),why=('so why',0,-.07),surg=('surgeon',0,-.03),every=('every brain',0,-.07),his=('his cant',0,-.04),last=('so last',0,-.07),got=('he got',0,0),thin=('a thin',0,-.03),frm=('from his',0,0),belly=('belly',0,0),look=('now look',0,-.07),germs=('germs love',0,-.07),few=('a few',0,-.07),oper=('operation',0,0),stick=('they stick',0,-.06),slime=('and they',0,-.03),anti=('where antibiotics',0,-.04),reach=('reach them',0,0),if_=('and if',0,-.06),blocked=('blocked',0,-.04),fluid=('the fluid',0,-.03),nowh=('nowhere',0,0),but=('but the',0,-.07),press=('the pressure',0,-.03),some=('sometimes',0,-.03),sudden=('suddenly',0,-.12),out=('from the',0,-.07),vom=('he vomits',0,-.02),hurts=('his head',0,-.05),quiet=('then he',0,-.05),sleepy=('sleepy',0,0),so=('so for',0,-.07),isnt=('it isnt',0,-.04),virus=('virus',0,.0),until=('until somebody',0,-.07),tube=('tube',2,0),hosp=('hospital',0,-.07),today=('today',1,0),nocl=('no clinic',0,-.05),slot=('slot',0,.1),nofev=('and no',0,-.07),clear=('doesnt clear',0,0),end=('half his',1,-.07),only=('only one',0,-.05),shunt=('shunt',1,0)),tail=1.0)
CUTS=['why','every','last','look','germs','few','stick','if_','but','out','so','until','hosp','nofev','end']
L_=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
KD,HD,BD,MC,SF,HO,CK=[L_(n) for n in('class','head','body','macro','sofa','hosp','check')]
CYN=np.array([110,240,255.]);CB=(40,170,220);GR=(150,190,30);PUR=(140,80,210);AMB=(236,150,40)
_SY,_SX=np.mgrid[0:VH,0:VW].astype(float);BTs=np.tile(B8+.5,(VH//8+1,VW//8+1))[:VH,:VW];BT=np.tile(B8+.5,(66,38))[:H,:W]
HV=heave_=None
def ramp2(v,p):p=hx(p);h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.85),0,len(p)-1).astype(int)].astype(np.uint8)
def glow(v,x,y,R,col,al=.8):
    R=int(R);y0,y1,x0,x1=max(0,int(y)-R),min(v.shape[0],int(y)+R),max(0,int(x)-R),min(v.shape[1],int(x)+R)
    if y0>=y1 or x0>=x1:return
    q=v[y0:y1,x0:x1];yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/R;l=np.floor(np.clip(1-d,0,1)**1.6*al*7+BT[:R*2+2,:R*2+2][:y1-y0,:x1-x0])/7 if R*2<300 else np.clip(1-d,0,1)*al;q[:]=np.clip(q*(1+.5*l[...,None])+l[...,None]*np.array(col)*.8,0,255).astype(np.uint8)
def stick(im,q,dx=0,dy=0):
    x,y=q['o'];h,w=q['m'].shape;x+=int(dx);y+=int(dy);a,b,c,d=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w)
    if a<b and c<d:u=(slice(a-y,b-y),slice(c-x,d-x));m=q['m'][u];im[a:b,c:d][m]=q['im'][u][m]
def tubeline(v,P,t,a=0.,b=1.,w=3,al=1.,col=CYN,flow=1.,plug=None,bad=0.):
    """glowing tube on the screen between fractions a..b. flow = beads running down; plug = fraction where it is shut"""
    n=len(P);i0,i1=int(a*(n-1)),int(b*(n-1))+1;q=np.round(P[i0:i1]).astype(np.int32)
    if len(q)<2 or al<=0:return
    m=np.zeros((VH,VW),np.uint8);cv2.polylines(m,[q],False,1,w+8);d=cv2.distanceTransform(1-0*m-(cv2.polylines(np.zeros((VH,VW),np.uint8),[q],False,1,1)),cv2.DIST_L2,3);l=np.floor(np.clip(1-d/(w*1.5+5),0,1)*al*4+BTs)/4*.55*(m>0);v[:]=np.clip(v*(1-l[...,None])+np.array(col)*l[...,None],0,255).astype(np.uint8)
    if al>.5 or int(t*30)%2:
        cv2.polylines(v,[q],False,(6,30,64),w+2);cv2.polylines(v,[q],False,tuple(int(c*.72) for c in col),w)
        if w>=3:cv2.polylines(v,[q],False,tuple(int(min(255,c*1.0+30)) for c in col),max(1,w-2))
        if bad>0:
            k=int(i0+(i1-i0)*0)
            for j in range(i0,i1-1):
                f=j/(n-1);z=bad-abs(f-.42)*2.2
                if z>0 and (j*7%10)/10<z*1.6:cv2.line(v,tuple(np.round(P[j]).astype(int)),tuple(np.round(P[j+1]).astype(int)),(196,214,60) if j%3 else (120,150,30),w)
        if flow>0:
            for j in range(26):
                f=(j/26+t*.22*flow)%1
                if plug is not None and f>plug:continue
                if a<=f<=b:
                    x,y=P[int(f*(n-1))];x,y=int(x),int(y)
                    if 2<x<VW-3 and 2<y<VH-3:v[max(0,y-1):y+1+(w>3),max(0,x-1):x+1+(w>3)]=(250,255,255)
# ---------------------------------------------------------------- classroom
from math import radians
def _R(yaw,pitch):y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
_RR=_R(cp.CY,cp.CP)
def wpx(X):q=(np.asarray(X,float)-np.array(cp.CEN))@_RR.T;return q[...,0]*cp.P0+150,260-q[...,1]*cp.P0
C0={s:wpx(cp.pos(*s)+np.array([0,.12,.1])) for s in cp.SEATS};BOY=(0,1)
_r=np.random.default_rng(3);PHS={s:float(_r.uniform(0,9)) for s in cp.SEATS}
@functools.lru_cache(3000)
def spr(L,i,st,sq):
    q=KD[L,i,st];s=sq/48;h,w=q['m'].shape;z=(max(1,int(round(w*s))),max(1,int(round(h*s))));rz=lambda a:cv2.resize(a.astype(np.uint8),z,interpolation=0);return rz(q['im']),rz(q['m'])>0,rz(q['k'])>0
def sickst(s,t):
    """how far the child is folded over: everything starts within the first half second, and lets go again at the very end"""
    p=PHS[s];d=(p%1)*.05 if s!=BOY else .0;q=t-d
    if t>DUR-.34:return ('s1','s0','s0','s0')[min(3,int((t-DUR+.34)/.10))]
    if q<.05:return 's0'
    if q<.10:return 's1'
    if q<.16:return 's2'
    if q<.75:return 's3'
    u=(t*.55+p)%1.6
    return 's3' if u<.35 else 's2' if u<.62 else 's1' if u<1.3 else 's2'
def okst(s,t):
    if t>DUR-.30 or t<.22:return 'd' if s[0]%2 else 'f'
    u=(t*.5+PHS[s])%4
    if (t+PHS[s])%2.9<.12:return 'fb'
    n=[k for k in((s[0],s[1]-1),(s[0],s[1]+1)) if k in cp.SICK]
    if n and u<2.6:return 'l' if n[0][1]<s[1] else 'r'
    return 'd' if u<3.2 else 'f'
def room(t,cam,line=0.,ring=0.,dim=1.,t2=None):
    cx,cy,z=cam;L=1 if z<1.35 else 2;A=np.float32([[z/L,0,VW/2-cx*z],[0,z/L,VH/2-cy*z]]);v=cv2.warpAffine(KD['room'][L],A,(VW,VH),flags=0);p=lambda x,y:((x-cx)*z+VW/2,(y-cy)*z+VH/2);sq=max(1,int(round(z/L*48)));T=None
    for s in cp.SEATS:
        i=cp.LOOK[s];sk=s in cp.SICK;st=sickst(s,t) if sk else okst(s,t);im,m,k=spr(L,i,st,sq);q=KD[L,i,st];e=sq/48;X,Y=p(*C0[s]);bob=(1 if math.sin(t*2.6+PHS[s])>.3 else 0) if z>1.6 and not(t<.3 or t>DUR-.3) else 0;x0=int(round(X+(q['o'][0]-q['wh'][0]/2)*e));y0=int(round(Y+(q['o'][1]-q['wh'][1]/2)*e));h,b=m.shape;a0,a1,b0,b1=max(0,y0),min(VH,y0+h),max(0,x0),min(VW,x0+b)
        if a0<a1 and b0<b1:
            u=(slice(a0-y0,a1-y0),slice(b0-x0,b1-x0));v[a0:a1,b0:b1][m[u]]=im[u][m[u]]
            if sk and ring>.02 and s!=BOY:
                kk=np.zeros((VH,VW),np.uint8);kk[a0:a1,b0:b1]=k[u];d=cv2.distanceTransform(1-kk,cv2.DIST_L2,3);g=np.floor(np.clip(1-d/(4+3*z),0,1)*(kk==0)*ring*3+BTs)/3*.8;v[:]=np.clip(v*(1-g[...,None])+np.array([255,214,70])*g[...,None],0,255).astype(np.uint8);v[(d>0)&(d<1.6)&(BTs<ring)]=(255,240,150)
        if s==BOY:T=q['tube']*e+np.array([X-q['wh'][0]/2*e,Y-q['wh'][1]/2*e])
    if dim!=1:v=(v*dim).astype(np.uint8)
    if line>0:tubeline(v,T,t,0,min(1,line),max(2,int(round(1.5*z))),1.,flow=1.2)
    return v,p
def soft(a,k=.8):l=cv2.resize(cv2.resize(a,(38,65),interpolation=cv2.INTER_AREA),(W,H),interpolation=1)*k;return (np.floor(l/16+BT[...,None]*.95)*16).clip(0,255).astype(np.uint8)
SOFT=soft(KD['room'][1][40:300,20:170],.92)
def boyclose(t,a):
    im=SOFT.copy();u=t-a;st='s0b' if .55<u%1.7<.66 else 's0';q=KD[3,0,st];dx,dy=-74,18+1.4*math.sin(t*2.3);stick(im,q,dx,dy);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(C['every'],(150,206,1.30))]));P=q['tube']+np.array([dx,dy]);z=keys(t,[(a,(0,0,1.12)),(C['every'],(0,0,1.30))])[2]
    x0,y0=p(0,0);tubeline(v,P*z+np.array([x0,y0]),t,0,1,5,1.,flow=1.);return v
# ---------------------------------------------------------------- pressure column
def plevel(t):
    c=C
    if t<c['blocked']:return .20+.015*math.sin(t*6)
    if t<c['press']:return lp(.20,.42,ss(t,c['blocked'],c['press']))+.015*math.sin(t*6)
    if t<c['some']:return lp(.42,.60,ss(t,c['press'],c['some']))+.02*math.sin(t*8)
    q=t-c['sudden']
    if q<0:return .60+.02*math.sin(t*9)
    return min(.99,lp(.60,.95,ss(q,0,.16))+.03*math.sin(t*22)*math.exp(-q*1.2)+.012*math.sin(t*9))
def gauge(v,t,t0):
    if t<t0:return
    k=1-(1-cl((t-t0)/.18))**3;x=int(lp(290,238,k));y0,y1=66,236;l=plevel(t);col=(80,226,170) if l<.35 else (255,186,60) if l<.66 else (255,74,80)
    w=VT(32);bx=int(lp(290,156,k));v[31:60,min(VW,bx+3):VW]=(6,8,18)
    if bx<VW:v[28:56,bx:264]=(14,20,44);v[28:30,bx:264]=col;txt(v,(bx+54,43),'PRESSURE',w,(255,255,255) if l>.9 and int(t*8)%2 else col,'mm')
    X=slice(x,min(VW,x+22))
    if x>=VW:return
    v[y0-6:y1+8,max(0,x-5):x+27]=(10,14,32);v[y0-5:y0-4,x-4:x+26]=(70,90,140);v[y0:y1,X]=(24,32,60);h=int((y1-y0)*l);yy=np.arange(y0,y1);sf=y1-h
    pal=ramp2(np.tile(np.linspace(.95,.25,22),(y1-sf,1)),{(80,226,170):'0a4a3c 128468 2cc496 7cf0c4 d8fff0',(255,186,60):'5a3406 a06410 e09a28 ffcc60 fff2c0'}.get(col,'5a0a1a a01428 e03440 ff7070 ffd8d0'));v[sf:y1,X]=pal[:,:VW-x];v[sf:sf+2,X]=(255,255,255);v[y0:y1,x+3:x+5]=np.clip(v[y0:y1,x+3:x+5].astype(int)+60,0,255)
    for j in range(9):yq=y0+int((y1-y0)*j/8);v[yq:yq+1,x-4:x-1 if j%2 else x+3]=(190,206,236)
    for j in range(6):yb=y1-int(((t*(.5+.13*j)+j*.21)%1)*h)-2;xb=x+3+(j*5)%17;v[yb:yb+2,xb:xb+2]=(255,255,255)
# ---------------------------------------------------------------- glass body
def backdrop(p1,seed,gx=150,gy=230):return ramp2(.30+.10*noise(H,W,34,seed)+.05*noise(H,W,2,seed+1)+.36*np.exp(-(((X_-gx)/120)**2+((Y_-gy)/170)**2)),p1)
BB=backdrop('0a0618 140c2a 201440 301e5a 432c74 5a3e90',7)
def bcomp(k,vi):
    d=BD[k];im=cv2.resize(BB,(W*k,H*k),interpolation=0).copy();s,m,e=d['skin'];im[m]=s[m];a,m2=d['org'];b=np.tile(B8+.5,(H*k//8+1,W*k//8+1))[:H*k,:W*k];cen=np.array(np.nonzero(m2)).mean(1);im[m2]=a[m2]
    o=cv2.dilate(m2.astype(np.uint8),np.ones((3,3)))>0;im[o&~m2]=(170,226,255);a,m3=d['skull'];im[m3]=a[m3];bm=d['bm'][vi];im[bm]=d['br'][vi][bm];a,vm=d['v'][vi];im[vm]=a[vm];e=e.copy();e[int(H*k*.86):,int(W*k*.40):int(W*k*.62)]=False;im[e&~m3&~m2]=s[e&~m3&~m2];return im
BO={(k,i):bcomp(k,i) for k in(1,2) for i in(0,1)}
def bview(cam,t,vi=0):
    cx,cy,z=cam;k=1 if z<1.3 else 2;A=np.float32([[z/k,0,VW/2-cx*z],[0,z/k,VH/2-cy*z]]);v=cv2.warpAffine(BO[k,vi],A,(VW,VH),flags=0);P=(BD[1]['tube']-np.array([cx,cy]))*z+np.array([VW/2,VH/2]);r=np.random.default_rng(2)
    for i in range(26):
        x=(r.uniform(0,VW)+8*math.sin(t+i));y=(r.uniform(0,VH)-t*r.uniform(5,14))%VH
        if 0<=x<VW-1 and math.sin(t*2+i)>-.2:v[int(y),int(x)]=np.clip(v[int(y),int(x)].astype(int)+70,0,255)
    return v,P,lambda x,y:((x-cx)*z+VW/2,(y-cy)*z+VH/2)
BT_=BD[1]['tube'];fx=lambda f:BT_[int(f*(len(BT_)-1))]
def drips(v,P,t,on=1.):
    x,y=P[-1]
    if not(4<x<VW-4 and 4<y<VH-34):return
    for j in range(5):
        u=(t*1.5+j/5)%1
        if u<on:X=int(x-3*u*6);Y=int(y+u*26);r=3 if u<.7 else 2;cv2.circle(v,(X,Y),r+1,(6,40,90),-1);cv2.circle(v,(X,Y),r,(110,220,250),-1);v[max(0,Y-1),max(0,X-1)]=(255,255,255)
def calend(v,t,t0,y1=30,x=14):
    """wall calendar that flips back one month"""
    if t<t0:return
    y=int(lp(-90,y1,ss(t,t0,t0+.16)));w,h=92,74;a=max(0,y)
    if y+h<4:return
    v[a+3:y+h+3,x+3:x+w+3]=(8,6,18);v[a:y+h,x-1:x+w+1]=(20,14,30);v[a:y+h-1,x:x+w]=(250,246,232)
    if y>=0:
        v[y:y+24,x:x+w]=(206,44,60);txt(v,(x+w//2,y+13),'LAST',VT(32),(255,255,255),'mm');txt(v,(x+w//2,y+48),'MONTH',VT(32),(40,30,54),'mm')
        for j in(16,w-16):v[y-5:y+5,x+j-1:x+j+2]=(180,190,206)
        q=(t-t0-.15)/.3
        if 0<q<1:hh=int((h-24)*(1-q));v[y+24:y+24+hh,x:x+w]=(232,226,208);txt(v,(x+w//2,y+24+hh//2),'NOW',VT(32),(150,140,150),'mm') if hh>24 else None
# ---------------------------------------------------------------- his head, close
BH=backdrop('12061a 200c30 34164c 4c226c 683490 8850b0',11,150,220);HT=HD['tube']
def hcomp(i):
    im=BH.copy();s,m,e=HD['skin'];im[m]=s[m];a,m3=HD['skull'];im[m3]=a[m3];bm=HD['bm'][i];im[bm]=HD['br'][i][bm];v,vm=HD['v'][i]
    d=cv2.distanceTransform(1-vm.astype(np.uint8),cv2.DIST_L2,3);k=bm&~vm;l=np.floor(np.clip(1-d/26,0,1)*4+BT)/4*.42;im[k]=(im*(1-l[...,None]))[k].astype(np.uint8);o=k&(d<1.6);im[o]=(24,40,96);im[vm]=v[vm];ee=e&~m3&~bm;im[ee]=s[ee];return im
HC=[hcomp(i) for i in range(11)];_q=[np.argwhere(HD['v'][i][1]&(Y_<330)) for i in range(11)]
VC=np.argwhere(HD['v'][3][1]).mean(0)[::-1]
def head(t,k,cam,tube=1.,flow=1.,plug=None,bad=0.,make=1.,arrows=0.):
    i=int(np.clip(round(k*10),0,10));im=HC[i].copy();pts=_q[i];r=np.random.default_rng(5)
    for j in range(int(34*make)):         # new fluid beads out from the lining
        u=(t*.9+r.uniform())%1;y,x=pts[int(r.integers(len(pts)))];X=x+(VC[0]-x)*u*.45;Y=y+(VC[1]-y)*u*.45;R=1+int(2.6*math.sin(math.pi*min(1,u*1.4)))
        if u<.86:cv2.circle(im,(int(X),int(Y)),R+1,(6,70,130),-1);cv2.circle(im,(int(X),int(Y)),R,(196,250,255),-1);im[int(Y)-R//2,int(X)-R//2]=255
    if arrows>0:
        s=HD['skull'][1]
        for j,a in enumerate((-2.75,-2.1,-1.5,-.95,-.35,.45,2.6)):
            u=(t*2.2+j*.2)%1;d0=lp(56,78,u);X,Y=VC[0]-6+d0*1.05*math.cos(a),VC[1]-4+d0*.95*math.sin(a);c,s_=math.cos(a),math.sin(a);f=lambda p,q:(int(X+p*c-q*s_),int(Y+p*s_+q*c));P=np.array([f(9,0),f(1,8),f(1,3),f(-8,3),f(-8,-3),f(1,-3),f(1,-8)],np.int32);cv2.fillPoly(im,[P],(255,206,70));cv2.polylines(im,[P],True,(50,16,20),1)
    v,p=view(im,*cam)
    if tube>0:
        x0,y0=p(0,0);x1,_=p(100,0);z=(x1-x0)/100;P=HT*z+np.array([x0,y0]);tubeline(v,P,t,0,tube,5,1.,flow=flow,plug=plug,bad=bad)
        if plug is not None:x,y=P[int(plug*(len(P)-1))];blob(v,x,y,t,1.)
    return v,p
_bl=np.random.default_rng(9);BLB=[(_bl.uniform(-1,1),_bl.uniform(-1,1),_bl.uniform(.45,1.)) for _ in range(13)]
def blob(v,x,y,t,s):
    """slime plug with germs in it, sitting on the tube"""
    for k,c in((2,(46,60,10)),(0,(150,172,40)),(-2,(196,216,78))):
        for a,b,r in BLB:cv2.circle(v,(int(x+a*7*s),int(y+b*13*s)),max(1,int(6.5*s*r)+k),c,-1)
    for j,(a,b,r) in enumerate(BLB[:7]):
        X,Y=int(x+a*6*s),int(y+b*12*s);R=max(1,int(2.6*s));cv2.circle(v,(X,Y),R+1,(90,20,70),-1);cv2.circle(v,(X,Y),R,(226,74,164),-1)
        if 1<X<VW-1 and 1<Y<VH-1:v[Y-1,X-1]=(255,210,234)
# ---------------------------------------------------------------- flying down the inside of the tube
TUN=hx('04182c 08304e 0e4c72 1a7098 3098ba 5cbcd2 98dce6 d4f6f8 ffffff')
def tunnel(t,a):
    q=t-a;cx=135+26*math.sin(t*1.7);cy=205+20*math.cos(t*1.3);dx,dy=_SX-cx,_SY-cy;r=np.hypot(dx,dy)+1;an=np.arctan2(dy,dx);z=78/r+q*(2.2+2.5*q);bend=.25*np.sin(z*1.3);sh=np.clip(r/230,0,1)**.62;rib=.10*(np.abs((z*1.5)%1-.5)<.09)-.07*(np.abs((z*1.5+.14)%1-.5)<.07);gl=.22*np.exp(-((((an+2.2+bend+np.pi)%(2*np.pi))-np.pi)/.22)**2)+.12*np.exp(-((((an-.7+bend+np.pi)%(2*np.pi))-np.pi)/.35)**2);st=.022*np.sin(an*5+z*1.4)+.02*np.sin(an*31+2*np.sin(z*2))*np.sin(z*5)
    b=np.tile(B8,(61,35))[:VH,:VW];v=TUN[np.clip(np.floor(np.clip(.02+.66*sh+(rib+gl+st)*sh,0,.99)*9+b*.85),0,8).astype(int)].astype(np.uint8);rn=np.random.default_rng(3)
    for j in range(30):         # clear fluid beads streaming past
        d=(rn.uniform()-q*(.8+.5*q)*.9)%1;R=8+215*(1-d)**2.4;aa=rn.uniform(0,6.28);X,Y=cx+R*math.cos(aa),cy+R*math.sin(aa);s=int(1+7*(1-d)**3);
        if -8<X<VW+8 and -8<Y<VH+8:cv2.circle(v,(int(X),int(Y)),s+1,(8,60,104),-1);cv2.circle(v,(int(X),int(Y)),s,(150,232,248),-1);cv2.circle(v,(int(X-s*.3),int(Y-s*.3)),max(0,s//3),(255,255,255),-1)
    for j,(aa,o) in enumerate(((2.2,.0),(.5,.12),(-1.0,.22))):          # and something is sitting on the wall ahead
        g=cl((q-o)/1.25);R=lp(16,150,g**2.2);X,Y=cx+R*math.cos(aa),cy+R*math.sin(aa);f=MC['free'][(j*3+int(t*5))%8];sc=lp(.10,1.35,g**2);h=int(80*sc)
        if h>3:
            im=cv2.resize(f['im'],(h,h),interpolation=0);m=cv2.resize(f['m'].astype(np.uint8),(h,h),interpolation=0)>0;stick(v,dict(o=(int(X-h/2),int(Y-h/2)),im=im,m=m))
    return v
# ---------------------------------------------------------------- on the wall of the tube
def fat():
    c=np.full((H,W),.0);r=np.random.default_rng(8);p=r.uniform(-20,540,(230,2));p[:,0]*=.62;d=np.sort(np.stack([np.hypot(X_-a,Y_-b) for a,b in p]),0);e=d[1]-d[0];v=.30+.35*np.clip(e/18,0,1)-.25*(e<2.2)+.06*noise(H,W,3,4);return ramp2(v,'1c0620 340c30 54183c 7c2c44 a44c50 c87864 e4a484')
FAT=(fat()*.62).astype(np.uint8);PT=MC['pts'];AX=MC['axis']
def mbase():
    a=FAT.copy();im,m=MC['bg'];o=cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0;a[o]=(a[o]*.4).astype(np.uint8);a[m]=(im[m]*np.array([.62,.72,.86])).astype(np.uint8);return a
MB=mbase();MIN=cv2.erode(((MC['bg'][0].astype(int)[...,2]-MC['bg'][0].astype(int)[...,0]>14)&MC['bg'][1]).astype(np.uint8),np.ones((5,5)))>0
AXU=(AX[-1]-AX[0])/np.linalg.norm(AX[-1]-AX[0]);AXN=np.array([-AXU[1],AXU[0]])
def fluid(im,t,n=60,sp=1.,al=1.):
    r=np.random.default_rng(6);c=AX[len(AX)//2]
    for j in range(n):
        s=(r.uniform()+t*sp*r.uniform(.35,.6))%1;w=r.uniform(-104,104);p=c+AXU*(s-.5)*760+AXN*(w+4*math.sin(t*3+j));x,y=int(p[0]),int(p[1])
        if 3<x<W-3 and 3<y<H-3 and MIN[y,x]:
            if j%3==0:cv2.circle(im,(x,y),3,(20,110,160),-1);cv2.circle(im,(x,y),2,(190,244,255),-1);im[y-1,x-1]=255
            else:
                e=(int(x-AXU[0]*9),int(y-AXU[1]*9));cv2.line(im,(x,y),e,(150,222,240),1)
def mac(t,gi,si,sp=1.,pre=None):
    im=MB.copy();fluid(im,t,sp=sp)
    if gi>=0:a,m=MC['g'][gi];sh=np.roll(np.roll(m,5,0),3,1)&~m&MIN;im[sh]=(im[sh]*.62).astype(np.uint8);im[m]=a[m]
    if si>=0 and MC['s'][min(11,si)] is not None:
        a,m=MC['s'][min(11,si)];sh=np.roll(np.roll(m,6,0),4,1)&~m&MIN;im[sh]=(im[sh]*.66).astype(np.uint8);sp_=a.sum(-1)>660;k=m&((BT<.60)|sp_);im[k]=(a[k]*np.array([.92,.94,.80])).astype(np.uint8);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(84,104,16)
    return im
def freeg(im,x,y,t,s=1.,j=0):
    f=MC['free'][int(t*7+j)%8];h=int(80*s);stick(im,dict(o=(int(x-h/2),int(y-h/2)),im=cv2.resize(f['im'],(h,h),interpolation=0),m=cv2.resize(f['m'].astype(np.uint8),(h,h),interpolation=0)>0))
def bead(im,x,y,r=6):
    x,y=int(x),int(y);cv2.circle(im,(x,y),r+1,(70,30,6),-1);cv2.circle(im,(x,y),r,(240,150,40),-1);cv2.circle(im,(x-1,y-1),max(1,r-2),(255,196,90),-1);im[max(0,y-r//2-1):max(0,y-r//2+1),max(0,x-r//2-1):max(0,x-r//2+1)]=255
SM=MC['s'][11][1];SD=cv2.distanceTransform(SM.astype(np.uint8),cv2.DIST_L2,3)
_rb=np.random.default_rng(21);BEADS=[]
_e=np.argwhere(SM&(SD>3)&(SD<7)&(Y_>120)&(Y_<430)&(X_>20)&(X_<280))
for j in range(26):
    y,x=_e[int(_rb.integers(len(_e)))];gy,gx=np.gradient(SD);n=-np.array([gx[y,x],gy[y,x]]);n/=np.linalg.norm(n)+1e-6;BEADS.append((float(x),float(y),n,_rb.uniform(-.7,.7),j*.062))
def antibio(im,t,a):
    hits=[]
    for x,y,n,w,d in BEADS:
        th=a+.12+d;q=t-th;c,s=math.cos(w),math.sin(w);inn=np.array([n[0]*c-n[1]*s,n[0]*s+n[1]*c]);out=np.array([n[0]*c+n[1]*s,-n[0]*s+n[1]*c])
        if -.30<q<0:p=np.array([x,y])+inn*(-q)*420;bead(im,*p)
        elif 0<=q<.55:p=np.array([x,y])+out*q*190*(1-.5*q)+np.array([0,60*q*q]);bead(im,*p,r=6 if q<.35 else 4)
        if 0<=q<.16:cv2.circle(im,(int(x),int(y)),int(4+90*q),(255,250,190),2 if q<.08 else 1)
# ---------------------------------------------------------------- the operation, one month ago
def glovehand():
    g=(HA@np.array([.3,.59,.11]))/255.;return hx('0a1434 10285c 184486 2462ac 387ecc 5a9cde 8cc0ee c4e2f8')[np.clip((g*8.4).astype(int),0,7)].astype(np.uint8)
GH=glovehand();_ys,_xs=np.nonzero(HMk);print('hand',GH.shape,_xs.min(),_xs.max(),_ys.min(),_ys.max())
OPB=None
def opbg():
    n=noise(H,W,46,3);f=np.sin(X_/19+3*noise(H,W,60,5)+Y_/60);v=.40+.10*n+.10*f+.04*noise(H,W,2,6)+.34*np.exp(-(((X_-150)/120)**2+((Y_-250)/120)**2))-.22*np.clip((150-Y_)/90,0,1);return ramp2(v,'04201e 083a36 0e5a52 187e70 2ea08c 5cc0a8 98dcc4 d0f2e2')
OPB=opbg()
def operation(t,a):
    im=OPB.copy();q=t-a
    for j,(x,y,r) in enumerate(((60,40,34),(150,24,46),(240,40,34))):        # theatre lamp
        cv2.circle(im,(x,y),r+4,(20,30,44),-1);cv2.circle(im,(x,y),r+2,(150,166,182),-1);cv2.circle(im,(x,y),r-3,(255,252,226),-1)
        for k in range(6):cv2.circle(im,(int(x+(r-14)*math.cos(k*1.05+.3)),int(y+(r-14)*math.sin(k*1.05+.3))),5,(255,226,150),-1)
    for sx,dx,dy in((1,0,0),(-1,0,30)):           # two gloved hands
        h,w=HMk.shape;s=.98;d=2*math.sin(t*2.2+sx);A=np.float32([[sx*s,0,(dx if sx>0 else 300+dx-126*0)],[0,s,150+dy+d]]);A[0,2]=152 if sx>0 else 148
        g=cv2.warpAffine(GH,A,(W,H),flags=0);m=cv2.warpAffine(HMk.astype(np.uint8),A,(W,H),flags=0)>0;b=np.roll(np.roll(m,10,0),5,1);im[b]=(im[b]*.55).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,16,44);im[m]=g[m]
    X=bez([(-20,300+3*math.sin(t*2)),(60,292),(110,250),(150,262),(200,276),(240,240),(320,246)],90);P=[np.round(X).astype(np.int32)];cv2.polylines(im,[P[0]+np.array([5,9],np.int32)],False,(4,24,40),17);cv2.polylines(im,P,False,(16,60,90),19);cv2.polylines(im,P,False,(96,190,214),15);cv2.polylines(im,P,False,(176,232,240),9);cv2.polylines(im,[P[0]-np.array([1,3],np.int32)],False,(250,255,255),2)
    r=np.random.default_rng(4);tg=[X[int(i)] for i in(33,39,45,51,57)]             # a few land on the plastic
    k=C['oper']-a
    for j,p in enumerate(tg):
        u=cl((q-.25-j*.16)/.55);x=lp(p[0]+(-60+32*j),p[0],u);y=lp(60,p[1]-3,u*u)+0
        if q>.25+j*.16:
            s=.22 if u<1 else .26+.05*math.sin(t*6+j);freeg(im,x+(5*math.sin(t*9+j) if u<1 else 0),y,t if u<1 else j*.3,s,j)
    return im
# ---------------------------------------------------------------- scan, sick at home, hospital
def scanbar(v,y,t):
    y=int(y)
    if 0<y<VH-2:
        k=np.clip(1-np.abs(_SY-y)/26,0,1)*(_SY<=y);l=np.floor(k*4+BTs)/4*.45;v[:]=np.clip(v*(1-l[...,None])+np.array([90,255,200])*l[...,None],0,255).astype(np.uint8);v[y:y+2]=(200,255,236)
def tick(v,x,y,q,s=1.):
    if q<0:return
    k=cl(q/.16);p=[(x-9*s,y),(x-2*s,y+8*s),(x+12*s,y-10*s)];p=[tuple(int(c) for c in a) for a in p];a=min(1,k*2);b=max(0,k*2-1)
    for th,c in((8,(6,50,40)),(4,(60,226,150))):
        cv2.line(v,p[0],(int(lp(p[0][0],p[1][0],a)),int(lp(p[0][1],p[1][1],a))),c,th)
        if b>0:cv2.line(v,p[1],(int(lp(p[1][0],p[2][0],b)),int(lp(p[1][1],p[2][1],b))),c,th)
def home(t):
    c=C;im=SF['bg'].copy();r=np.random.default_rng(1)
    if t<c['hurts']:
        q=t-c['vom'];w=(t-c['out'])*1.9
        if q<0:st='v0' if math.sin(w*2)<.75 else 'v1'
        else:st=('v1','v2','v2','v2','v1','v2')[min(5,int(q/.12))]
        dy=2*math.sin(t*3) if q<0 else 4*abs(math.sin(q*12))*math.exp(-q*2)
    elif t<c['quiet']:st='h1' if ((t-c['hurts'])*2.4)%1<.5 else 'h0';dy=0
    else:
        q=t-c['quiet'];st='q0' if q<.55 else 'q1' if q<1.0 else ('q2' if (t*.8)%1<.5 else 'q3');dy=0
    stick(im,SF[st],0,dy);return im
def hospital(t):
    c=C;a=c['hosp'];q=t-a;j=min(3,int(ss(q,.15,.75)*3.99));w=int(q*5)%4 if q<1.7 else 0;im=HO['bg%d'%j].copy()
    s=HO['sign'];x0,y0=s[0];x1,y1=s[1];txt(im,(int((x0+x1)/2),int((y0+y1)/2)-1),'EMERGENCY',VT(48),(255,255,255),'mm')
    dy=-10*ss(q,0,1.7);z=1;stick(im,HO['m%d'%w],0,dy);b=HO['b%d'%w];stick(im,b,0,dy);P=b['tube']+np.array([0,dy]);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(c['nofev'],(150,240,1.20))]));o0=np.array(p(0,0));zz=keys(t,[(a,(0,0,1.12)),(c['nofev'],(0,0,1.34))])[2]
    return v
def check(t):
    c=C;a=c['nofev'];u=t-a;b=1 if u%1.9>1.78 else 0;im=CK['bg'].copy();n=2 if (u*1.3)%1>.5 and not b else 0;st='b%d'%(b if b else n);stick(im,CK[st]);k=keys(t,[(a,(150,244,1.12)),(c['end'],(150,226,1.22))]);S=CK['s%d'%n];stick(im,S);v,p=view(im,*k);o0=np.array(p(0,0));tubeline(v,CK[st]['tube']*k[2]+o0,t,0,1,3,1.,flow=0,bad=.9);return v
def thermo(v,t,t0):
    """thermometer chip reading normal"""
    y=int(lp(-60,30,ss(t,t0,t0+.16)));x,w,h=112,146,46
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(8,10,20);v[y-1:y+h+1,x-1:x+w+1]=(20,26,44);v[y:y+h,x:x+w]=(238,242,246);v[y+5:y+h-5,x+34:x+w-5]=(20,60,56);cv2.line(v,(x+10,y+36),(x+24,y+10),(120,130,150),7);cv2.line(v,(x+10,y+36),(x+24,y+10),(210,224,236),4);cv2.circle(v,(x+10,y+36),4,(230,60,70),-1);txt(v,(x+88,y+24),'NORMAL',VT(32),(120,255,190),'mm')
# ---------------------------------------------------------------- film
def frame(t):
    c=C;sx=sy=0
    if t<c['why']:
        b=C0[BOY];cam=keys(t,[(0,(150,292,1.12)),(.14,(150,292,1.12)),(.48,(b[0],b[1]-4,2.05)),(c['half']-.12,(b[0],b[1]-8,2.15)),(c['half']+.40,(150,262,1.14)),(c['why'],(150,252,1.24))]);v,p=room(t,cam,ss(t,.12,.46)*1.0,ring=.95*ss(t,c['half']+.25,c['half']+.6)*(.75+.25*math.sin(t*9)));q=t-.12;p_=p(b[0]-3,b[1]-34);(glow(v,p_[0],p_[1],60+260*q,(120,240,255),1.-q/.4) if 0<q<.4 else None);LB(v,t,.16,c['half']-.04,'A FEVER','AND VOMITING',None,RED);LB(v,t,c['half'],c['why']-.04,'HALF HIS CLASS','HAS THE SAME',None,AMB)
    elif t<c['every']:v=boyclose(t,c['why']);LB(v,t,c['why']+.02,c['surg']-.05,'SO WHY DOES','THIS BOY',None,PUR);LB(v,t,c['surg'],c['every']-.04,'NEED A SURGEON','TODAY?',None,RED)
    elif t<c['last']:
        a=c['every'];k=lp(.05,.5,ss(t,c['his'],c['last']));v,p=head(t,k,keys(t,[(a,(150,250,1.12)),(c['last'],(152,226,1.34))]),tube=0,arrows=1. if t>c['his']+.25 else 0);LB(v,t,a+.02,c['his']-.04,'EVERY BRAIN','MAKES FLUID',None,CB);LB(v,t,c['his'],c['last']-.04,"HIS CAN'T",'DRAIN IT',None,RED)
    elif t<c['look']:
        a=c['last'];g0=c['got']+.1;f=lp(0,.30,ss(t,g0,c['thin']+.25)) if t<c['frm'] else .3;f=max(f,lp(.30,1.,ss(t,c['frm'],c['belly']+.12)));hd=(fx(.16)[0]+26,fx(.16)[1]+2,2.3);bl=(fx(.93)[0]-8,fx(.93)[1]+12,2.1)
        cam=keys(t,[(a,(150,262,1.12)),(g0,(150,258,1.14)),(c['thin']+.2,hd),(c['frm']+.05,hd),(c['belly']+.05,bl),(c['look'],(bl[0],bl[1],2.3))]);v,P,p=bview(cam,t,0);tubeline(v,P,t,0,f,max(3,int(2.2*cam[2])),1.,flow=1. if f>.05 else 0)
        if f>=.99:drips(v,P,t)
        elif t>g0:x,y=P[int(f*(len(P)-1))];glow(v,x,y,22,(120,240,255),.9)
        calend(v,t,a+.10,262,12) if t<c['thin']-.08 else None
        LB(v,t,a+.02,c['thin']-.04,'SO HE GOT','A SHUNT',None,CB);LB(v,t,c['thin'],c['frm']-.04,'A THIN TUBE','UNDER THE SKIN',None,CB);LB(v,t,c['frm'],c['look']-.04,'FROM BRAIN','TO BELLY',None,CB,366 if t<c['belly']-.2 or 1 else 40)
    elif t<c['germs']:v=tunnel(t,c['look']);LB(v,t,c['look']+.02,c['germs']-.04,'NOW LOOK','INSIDE IT',None,CB)
    elif t<c['few']:
        a=c['germs'];q=t-a;g=0 if q>.5 else -1;im=mac(t,1 if q>.85 else g,-1)
        for j in range(6):
            d=.10+j*.14;u=cl((q-d)/.42);e=PT[j%5];x,y=e[0]-AXU[0]*230*(1-u)+30*math.sin(j)*(1-u),e[1]-AXU[1]*230*(1-u)-60*(1-u)**2
            if u<1 and q>d-.3:freeg(im,x,y,t,.75,j)
        v,p=view(im,*keys(t,[(a,(150,260,1.12)),(c['few'],(140,280,1.32))]));LB(v,t,a+.02,c['few']-.04,'GERMS LOVE','PLASTIC',None,(220,60,150),40)
    elif t<c['stick']:v,p=view(operation(t,c['few']),*keys(t,[(c['few'],(150,250,1.12)),(c['stick'],(160,262,1.36))]));LB(v,t,c['few']+.02,c['oper']-.32,'A FEW','CAN GET ON',None,(220,60,150));LB(v,t,c['oper']-.28,c['stick']-.04,'DURING THE','OPERATION',None,GRN)
    elif t<c['if_']:
        a=c['stick'];gi=1+int(np.clip((t-a)/.17,0,4));si=int(12*ss(t,c['slime']+.05,c['anti']+.05))-1;im=mac(t,gi,si,sp=lp(1,.35,ss(t,c['slime'],c['anti'])))
        if t>c['anti']:antibio(im,t,c['anti'])
        v,p=view(im,*keys(t,[(a,(140,262,1.45)),(c['anti'],(146,268,1.20)),(c['if_'],(146,268,1.12))]));LB(v,t,a+.02,c['slime']-.04,'THEY STICK','',None,(220,60,150),40);LB(v,t,c['slime'],c['anti']-.04,'COVERED','IN SLIME',None,GR,40);LB(v,t,c['anti'],c['if_']-.04,'ANTIBIOTICS','STRUGGLE TO REACH',None,AMB,40)
    elif t<c['but']:
        a=c['if_'];b=c['blocked'];bad=.95*ss(t,a+.15,b);nk=fx(.42);bl=(fx(.86)[0]-4,fx(.86)[1]-20,1.7);cam=keys(t,[(a,(nk[0]+20,nk[1],2.2)),(b-.05,(nk[0]+16,nk[1],2.35)),(c['fluid']+.1,(nk[0]+16,nk[1],2.35)),(c['nowh']-.02,(bl[0],bl[1],1.7)),(c['but'],(150,240,1.2))]);v,P,p=bview(cam,t,0 if t<c['nowh'] else 1);on=t<b;tubeline(v,P,t,0,1,max(3,int(2.2*cam[2])),1.,flow=1. if on else .55,plug=None if on else .42,bad=bad)
        if not on:x,y=P[int(.42*(len(P)-1))];blob(v,x,y,t,min(1.,.35*cam[2])*ss(t,b,b+.12)+.2)
        drips(v,P,t,1. if on else max(0,1-(t-b)*1.2));gauge(v,t,a+.1);sx,sy=shake(t-b,5);LB(v,t,a+.02,c['fluid']-.04,"IF IT'S INFECTED",'OR BLOCKED',None,GR);LB(v,t,c['fluid'],c['but']-.04,'THE FLUID HAS','NOWHERE TO GO',None,CB)
    elif t<c['out']:
        a=c['but'];l=plevel(t);k=np.clip((l-.2)/.72,0,1);cam=keys(t,[(a,(146,246,1.14)),(c['sudden'],(140,232,1.26)),(c['sudden']+.12,(140,222,1.50)),(c['out'],(140,222,1.56))]);v,p=head(t,k,cam,1.,flow=.35,plug=.31,bad=.8,make=1.,arrows=1. if t>c['press'] else 0);gauge(v,t,0);q=t-c['sudden'];sx,sy=shake(q,9)
        if q>0:edge(v,(200,24,40))
        LB(v,t,a+.02,c['press']-.04,'THE BRAIN KEEPS','MAKING IT',None,CB);LB(v,t,c['press'],c['some']-.04,'THE PRESSURE','CLIMBS',None,AMB);LB(v,t,c['some'],c['out']-.04,'SOMETIMES','VERY SUDDENLY',None,RED)
    elif t<c['so']:
        im=home(t);a=c['out'];h=c['hurts'];q=c['quiet'];cam=keys(t,[(a,(150,250,1.12)),(c['vom'],(150,246,1.22)),(h-.01,(150,246,1.30))]) if t<h else keys(t,[(h,(150,214,1.62)),(q-.01,(150,214,1.72))]) if t<q else keys(t,[(q,(152,216,1.40)),(c['so'],(168,206,1.66))]);v,p=view(im,*cam)
        if h<t<q:
            X,Y=p(150,150);u=(t-h)*2.4
            for j in range(3):R=int(46+13*j+7*math.sin(u*6.28));cv2.ellipse(v,(X,Y+14),(R,int(R*.86)),0,205,335,(255,90,80) if (j+int(u*2))%2 else (255,206,90),3)
        if t>q:e=1-.34*ss(t,q+.5,c['so']);v=(v*np.array([e,e,min(1,e*1.10)])).astype(np.uint8)
        gauge(v,t,0);LB(v,t,a+.02,c['vom']-.04,'LOOKS LIKE ANY','TUMMY BUG',None,AMB);LB(v,t,c['vom'],h-.04,'HE VOMITS','',None,AMB);LB(v,t,h,q-.04,'HIS HEAD HURTS','',None,RED);LB(v,t,q,c['so']-.04,'THEN HE GOES','QUIET AND SLEEPY',None,PUR)
    elif t<c['until']:
        a=c['so'];im=CK['bg'].copy();u=t-a;st='b1' if u%1.7>1.58 else 'b0';stick(im,CK[st]);k=keys(t,[(a,(200,258,1.62)),(c['until'],(206,262,1.80))]);v,p=view(im,*k);tubeline(v,CK[st]['tube']*k[2]+np.array(p(0,0)),t,0,1,4,1.,flow=0.,bad=.9);LB(v,t,a+.02,c['isnt']-.04,'FOR HIM THE RULE','IS DIFFERENT',None,PUR)
        if t>=c['isnt']:b=card(v,t-c['isnt'],"IT'S JUST","A VIRUS",290);cross(v,t-c['virus']-.02,*b);sx,sy=shake(t-c['virus']-.12,5)
    elif t<c['hosp']:
        a=c['until'];v,P,p=bview(keys(t,[(a,(150,232,1.14)),(c['hosp'],(150,232,1.20))]),t,1);f=ss(t,a+.05,c['tube']+.12);tubeline(v,P,t,0,1,4,1.,flow=0,bad=.9);x,y=P[int(.42*(len(P)-1))];blob(v,x,y,t,.75);yy=lp(40,410,f);scanbar(v,yy,t)
        for j,fq in enumerate((.10,.42,.95)):
            x,y=P[int(fq*(len(P)-1))]
            if yy>y:
                k=yy-y;R=int(max(16,34-k*.6));cv2.circle(v,(int(x),int(y)),R,(10,40,50),4);cv2.circle(v,(int(x),int(y)),R,(255,90,80) if j==1 else (120,255,200),2)
        LB(v,t,a+.02,c['hosp']-.04,'UNTIL SOMEBODY','CHECKS THE TUBE',None,CB)
    elif t<c['nofev']:
        v=hospital(t);a=c['hosp'];LB(v,t,a+.02,c['nocl']-.04,'HOSPITAL','TODAY',None,RED)
        if t>=c['nocl']:b=card(v,t-c['nocl'],'CLINIC SLOT','NEXT WEEK',300);cross(v,t-c['slot']-.1,*b);sx,sy=shake(t-c['slot']-.2,5)
    elif t<c['end']:v=check(t);a=c['nofev'];thermo(v,t,a+.05);LB(v,t,a+.02,c['clear']-.04,'EVEN WITH','NO FEVER',None,AMB);LB(v,t,c['clear'],c['end']-.04,"THAT DOESN'T",'CLEAR HIM',None,RED)
    else:
        a=c['end'];b=C0[BOY];o=c['only'];e=c['shunt']+.30;cam=keys(t,[(a,(150,250,1.24)),(o-.05,(150,256,1.16)),(o+.45,(b[0],b[1]-6,2.05)),(e,(b[0],b[1]-8,2.15)),(DUR-.06,(150,292,1.12)),(DUR+1,(150,292,1.12))]);v,p=room(t,cam,ss(t,o+.05,o+.55)*(1-ss(t,DUR-.30,DUR-.12)),ring=.95*ss(t,a+.05,a+.3)*(1-ss(t,o-.1,o+.2)));LB(v,t,a+.02,o-.04,'HALF HIS CLASS','HAS A BUG',None,AMB);LB(v,t,o,DUR-.42,'ONLY ONE','HAS A SHUNT',None,CB)
    if sx or sy:v=np.roll(v,(int(sy),int(sx)),(0,1))
    return cuts(v,t,C,CUTS)
if __name__=='__main__':main('tubebug',frame,DUR,sys.argv)
