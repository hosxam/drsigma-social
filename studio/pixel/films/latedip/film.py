"""Early, variable, late: the paper of the heart trace is the clock. Everything (wall, vessels, tank, heart, lines) is driven by one paper time, see model.py"""
import sys;sys.path.insert(0,'/home/claude/px/vid/latedip')
from kit import *
import kit,model as Q
from common import arr,tick,ring,spline,rope,TEAL,GOL,HOT
from facepe import paint
D_='/home/claude/px/vid/latedip/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'));X,Y=X_,Y_;RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(16,14,22)
C,DUR=cues('latedip',dict(only=('and only now',0,-.06),slow=('slow down',0,-.05),why=('why is late',0,-.08),three=('take three',0,-.08),one=('one squeeze',0,-.05),first=('in the first',0,-.08),press=('presses on',0,-.05),nerve=('and a nerve',0,-.05),slows=('slows his',0,0),down=('down together',0,-.08),up=('up together',0,-.04),rest=('if the rest',0,-.08),harm=('harmless',0,-.05),second=('in the second',0,-.08),pinch=('pinched',0,-.05),sharp=('a sharp',0,-.05),drop=('drop then',0,-.02),quick=('a quick',0,-.04),recov=('recovery common',0,.0),common=('common and',0,-.08),brief=('if its brief',0,-.05),third=('now the third',0,-.08),comes=('the squeeze comes',0,-.05),peaks=('it peaks',0,-.05),fades=('it fades',0,-.05),then=('and then his',0,-.05),sinks=('sinks',0,-.02),heres=('heres why',0,-.08),each=('each squeeze',0,-.05),cuts_=('cuts the',0,-.03),briefly=('briefly',0,0),most=('most babies',0,-.08),he=('he doesnt',0,-.06),time=('by the time',0,-.08),low=('low the',0,0),leav=('the squeeze is already',0,-.03),gone=('leaving',0,0),so=('so dont',0,-.08),deep=('deep ask',0,0),when=('ask when',0,-.08),late=('is it late',0,-.08),stop=('stop the',0,-.08),off=('get her',0,-.08),back=('off her back',0,0),call=('call the',0,-.08),line=('and if the',0,-.08),flat=('gone flat',0,-.02),born=('he may',0,-.08),over=('the squeeze is over his',0,-.08),his=('his heart should',0,-.04),now=('by now',0,0)),1.10)
WB=pk('womb');MC=pk('micro');PLM=pk('plmesh');SCU=pk('sculpt');RM=pk('room');RUN=pk('run')
RCOL=(222,40,62);LCOL=((36,176,120),(56,120,226),(214,44,92))
# ---------------------------------------------------------------- paper time: (kind, film time -> paper time, variability(paper time))
c=C;one=lambda x:1.35+0*np.asarray(x,float)
def flatv(x):return 1.35*(1-Q.rc(x,58,74))+.10
SCN=[(0.,c['only'],'late',[(0,8),(.70,26),(c['only'],31)],one),
 (c['only'],c['why'],'late',[(c['only'],28),(c['slow'],46),(c['why'],66)],one),
 (c['why'],c['three'],'late',[(c['why'],66),(c['three'],92)],one),
 (c['three'],c['first'],'mix',[(c['three'],-62),(c['one'],-30),(c['first'],2)],one),
 (c['first'],c['down'],'early',[(c['first'],-44),(c['press'],-24),(c['slows'],-6),(c['down'],2)],one),
 (c['down'],c['second'],'early',[(c['down'],100),(c['up'],130),(c['rest'],160),(c['second'],212)],one),
 (c['second'],c['common'],'var',[(c['second'],-46),(c['pinch'],-22),(c['drop'],-14),(c['quick'],2),(c['common'],24)],one),
 (c['common'],c['third'],'var',[(c['common'],262),(c['third'],310)],one),
 (c['third'],c['heres'],'late',[(c['third'],-46),(c['comes'],-28),(c['peaks'],-3),(c['fades'],10),(c['then'],27),(c['sinks'],40),(c['heres'],58)],one),
 (c['heres'],c['most'],'late',[(c['heres'],-44),(c['each'],-30),(c['cuts_']+.5,-3),(c['briefly'],14),(c['most'],29)],one),
 (c['most'],c['time'],'late',[(c['most'],-24),(c['he'],20),(c['time'],50)],one),
 (c['time'],c['so'],'late',[(c['time'],-14),(c['low'],19),(c['gone'],28),(c['so'],50)],one),
 (c['so'],c['when'],'mix',[(c['so'],40),(c['when'],96)],one),
 (c['when'],c['stop'],'late',[(c['when'],58),(c['stop'],84)],one),
 (c['stop'],c['line'],'late',[(c['stop'],84),(c['line'],150)],one),
 (c['line'],c['born'],'late',[(c['line'],56),(c['flat'],112),(c['born'],186)],flatv),
 (c['born'],c['over'],'late',[(c['born'],186),(c['over'],200)],flatv),
 (c['over'],DUR+1,'late',[(c['over'],12),(c['his'],29),(c['now']+.2,58),(DUR-.72,66),(DUR,138)],one)]
def clock(t):
    for a,b,k,L,v in SCN:
        if t<b:break
    return float(np.interp(t,[p[0] for p in L],[p[1] for p in L])),k,v
def fh(x,k,v):return 140+Q.wig(x,1.)*v(x)-Q.dip(x,k)
_ts=np.arange(0,DUR+.1,1/200.);_rt=np.array([2.2*(float(fh(np.array(clock(t)[0]),clock(t)[1] if clock(t)[1]!='mix' else 'late',clock(t)[2]))/140.)**3 for t in _ts]);_ph=np.r_[0,np.cumsum(_rt)/200.]
def beat(t):return float(np.interp(t,_ts,_ph[:-1]))
_r=np.random.default_rng(5);MOT=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(3,11),_r.uniform(0,6.3),int(_r.integers(3))) for _ in range(46)]
def motes(im,t,c=((90,90,130),(130,130,170),(60,60,96)),m=None):
    for x,y,s,p,k in MOT:
        yy=int((y-t*s)%H);xx=int(x+5*math.sin(t*.7+p))%W
        if m is None or m[yy,xx]:im[yy:yy+1+k//2,xx:xx+1+k//2]=c[k]
def cp(im,s,dx=0,dy=0):
    a,m=s;dx,dy=int(round(dx)),int(round(dy));h,w=m.shape;x0,x1=max(0,dx),min(im.shape[1],dx+w);y0,y1=max(0,dy),min(im.shape[0],dy+h)
    if x1>x0 and y1>y0:cv2.copyTo(a[y0-dy:y1-dy,x0-dx:x1-dx],m[y0-dy:y1-dy,x0-dx:x1-dx].astype(np.uint8),im[y0:y1,x0:x1])
# ---------------------------------------------------------------- the paper
INK=(28,30,74);INK2=(120,24,70);GRID=(242,176,160);GR2=(228,134,124);PAP=(252,240,216)
_n=noise(H,W+60,2.2,4)
def lines(im,T,kind,v,x0,x1,yh,yb,sx,sy,hh,col=HOT,lw=2,fill=True,part=(1,1)):
    """both pens on im. the newest paper is at x1. yh = height of a heart rate of 140, yb = foot of the hills, sy pixels per beat, hh height of a hill"""
    xs=np.arange(x0,x1);tt=T-(x1-1-xs)/sx;h=yb-hh*(Q.hill(tt)+.010*np.sin(tt*1.3)+.03);f=yh-sy*(fh(tt,kind,v)-140);b=yh+0*xs
    if fill and part[1]:
        for i,x in enumerate(xs):
            y=int(h[i]);k=np.arange(max(0,y),int(yb));q=k[((k+x)%2==0)]
            im[q,x]=(236,130,150)
    if fill and part[0]:
        d=Q.dip(tt,kind)
        for i in np.nonzero(d>2.5)[0]:x=xs[i];a,e=sorted((int(yh),int(f[i])));k=np.arange(a,e);im[k[(k+x)%2==0],x]=col
    for on,y,cc in((part[1],h,INK2),(part[0],f,INK)):
        if on:P=[np.stack([xs,np.clip(y,1,im.shape[0]-2)],1).round().astype(np.int32)];cv2.polylines(im,P,False,cc,lw)
    return (lambda s:x1-1-(T-s)*sx),float(f[-1]),float(h[-1])
def dashv(v,x,y0,y1,c,t=0,w=2,s=8):
    x=int(x)
    for y in range(int(y0),int(y1),s):v[y:min(int(y1),y+s-3),x:x+w]=c
def grid(p,T,sx,g=9):
    h,w=p.shape[:2];p[:]=PAP;o=int(round(T*sx))
    p[::g]=GRID;p[::g*5]=GR2;x=np.arange(w)[(np.arange(w)+o)%g==0];p[:,x]=GRID;x=np.arange(w)[(np.arange(w)+o)%(g*5)==0];p[:,x]=GR2
def strip(v,t,T,kind,vv,q=1.,y=266,h=94,x=12,w=246,peak=False,gap=False,col=HOT,ghost=False,only=None):
    y=int(lp(490,y,q))
    if y>478:return None
    h1=min(h,479-y);v[y+4:y+h1+4,x+4:x+w+4]=(4,4,8);v[y-3:min(479,y+h1+3),x-3:x+w+3]=OL;b=np.zeros((h,w,3),np.uint8);grid(b,T,2.,9);b[:2]=(255,252,240)
    yh,yb=30,h-6;f,a,z=lines(b,T,kind,vv,0,w-16,yh,yb,2.,.92,34,col);n=int(np.floor((T-0)/Q.P))
    for k in range(n-1,n+1):
        xp=f(k*Q.P)
        if peak and 0<=xp<w-16:
            dashv(b,xp,4,h-2,(226,120,20),w=2)
            if gap:
                xe=f(min(T,k*Q.P+Q.LNA))
                if xe-xp>8:yy=yb-24;b[yy-4:yy+5,int(xp)+2:int(xe)]=RCOL;b[yy-1:yy+1,int(xp)+4:int(xe)-2]=(255,220,210)
    if ghost:b[yh:yh+2,0:w-16:1][:, (np.arange(w-16)//5)%2==0]=(20,150,96)
    b[:,w-16:]=(70,78,104);b[:,w-16:w-14]=OL;b[:,w-13:w-11]=(150,160,190)
    for yy,cc in((a,INK),(z,INK2)):yy=int(np.clip(yy,3,h-4));cv2.line(b,(w-15,yy),(w-1,yy),OL,5);cv2.line(b,(w-15,yy),(w-1,yy),(216,224,238),2);cv2.circle(b,(w-18,yy),4,OL,-1);cv2.circle(b,(w-18,yy),3,cc,-1);b[yy-1,w-19]=(255,255,255)
    b[3:13,3:70]=(255,250,234);txt(b,(5,3),"BABY'S HEART",SK,INK);b[h-13:h-3,3:44]=(255,250,234);txt(b,(5,h-13),"SQUEEZE",SK,INK2);v[y:y+h1,x:x+w]=b[:h1];return lambda s:(x+f(s),y)
HX=232
def paper(t,T,kind,vv,sx=2.4,sy=2.1,yh=176,yb=408,hh=104,col=HOT,part=(1,1),peak=True,fill=True):
    """the whole paper, big, seen from above, coming out of the machine on the right"""
    im=np.zeros((H,W,3),np.uint8);grid(im,T,sx,14);sh=_n[:, :W]>1.25;im[sh]=(im[sh]*.965).astype(np.uint8)
    for y in(40,484):
        for i in range(-1,14):x=int(i*24-(T*sx)%24);cv2.circle(im,(x,y),5,(196,150,130),-1);cv2.circle(im,(x+1,y+1),4,(30,24,34),-1)
    f,a,z=lines(im,T,kind,vv,0,HX,yh,yb,sx,sy,hh,col,3,fill,part);n=int(np.floor(T/Q.P))
    if peak:
        for k in range(n-2,n+1):
            xp=f(k*Q.P)
            if 0<=xp<HX:dashv(im,xp,yh-42,yb+4,(226,120,20),w=2,s=10)
    # machine: shaded steel lip, slot, two pens
    sd=np.clip((X-(HX-34))/34,0,1);k=(X<HX+12)&(RIM<sd*.55)&(X>HX-34);im[k]=(im[k]*.62).astype(np.uint8);k=X>=HX+12;u=X-HX-12;g=ramp(np.clip(.60-.007*u+.20*np.exp(-((u-6)/3.)**2)+.02*nz_,0,.99),hx('10202a 1e3842 34565e 54807e 80aaa0 b4d2c4 e8f6ea'),.8);im[k]=g[k];im[:,HX+11:HX+14]=OL
    for y in range(20,H,60):cv2.circle(im,(HX+42,y),5,OL,-1);cv2.circle(im,(HX+42,y),4,(150,186,178),-1);cv2.line(im,(HX+39,y-2),(HX+45,y+2),(50,80,80),1)
    for yy,cc in((a,INK),(z,INK2)):
        y=int(yy);s=[(3,4,(40,30,40),9),(0,0,OL,11),(0,0,(196,206,222),7)]
        for dx,dy,cq,wd in s:cv2.line(im,(HX+4+dx,y+dy),(W+4,y+dy-10),cq,wd)
        cv2.line(im,(HX+4,y-2),(W,y-12),(250,252,255),2);P=np.array([(HX-2,y),(HX+12,y-6),(HX+14,y+6)]);cv2.polylines(im,[P],True,OL,3);cv2.fillPoly(im,[P],cc);cv2.circle(im,(HX-2,y),2,cc,-1)
    return im,f,a,z
nz_=noise(H,W,1.6,8)
# ---------------------------------------------------------------- inside
def _hb():
    o=[]
    for i in range(0,24,2):
        a,m=HB[i];a=a[110:340,34:258];m=m[110:340,34:258]&(((X[:230,:224]-114)/112.)**2+((Y[:230,:224]-112)/110.)**2<1);o.append((a,m))
    return o
_HB=_hb();_hc={}
def heartat(im,t,x,y,h,dim=0.,rot=176):
    i=int((beat(t)%1)*12)%12;key=(i,h,round(dim,1))
    if key not in _hc:
        a,m=_HB[i];s=h/215.;M_=cv2.getRotationMatrix2D((112,112),rot,s);n=int(h*1.25);M_[0,2]+=n/2-112;M_[1,2]+=n/2-112;b=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.38/s),M_,(n,n),flags=1);k=cv2.warpAffine(m.astype(np.uint8)*255,M_,(n,n),flags=1)>120;b=np.clip(b*1.18+14,0,255);g=(b@np.array([.3,.59,.11]))[...,None];b=(b*(1-.75*dim)+(g*np.array([.62,.60,1.05]))*.75*dim).clip(0,255).astype(np.uint8);b=np.pad(b,((3,3),(3,3),(0,0)));k=np.pad(k,3);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0);o2=(cv2.dilate(k.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))>0);b[o2]=np.where(k[o2][:,None],b[o2],np.where(o[o2][:,None],np.array([40,6,18]),np.array([255,232,170]) if dim<.5 else np.array([170,150,220])));_hc[key]=(b,o2)
    b,k=_hc[key];p=beat(t)%1;r=int(h*.62+p*h*.62)
    if p<.8:cv2.circle(im,(int(x),int(y)),r,(255,214,120) if dim<.5 else (150,130,210),2 if p<.35 else 1)
    cp(im,(b,k),x-k.shape[1]/2,y-k.shape[0]/2)
def womb(t,n,sq,dim=0.,hh=30,rp=None,pinch=0.,red=0.,cord=True,bg=0):
    """n = 'far0'..'far2','head','belly'"""
    d=WB[n];w=d['w'];f=d['f'];im=WB['bg'][bg].copy();motes(im,t);cp(im,w['back']);b=im.copy();bob=1.2*math.sin(t*1.6);i=int(t*2.1)%4
    if cord and rp is not None:P,r,dk=rp;rope(b,P,r,t*(34*(1-pinch)+1),dusk=dk,pinch=(62,236,16,.74*pinch) if n=='belly' else None)
    cp(b,f['im'][i],0,bob);cv2.copyTo(b,w['back'][1].astype(np.uint8),im);j=int(round(cl(sq)*6));cp(im,w['wall'][j])
    if sq>.3:
        g=w['wall'][j][1];q=((t*1.2)%1)*330;k=g&(RIM<.5*sq*np.exp(-((Y-q)/40.)**2));im[k]=np.minimum(255,im[k].astype(int)+[60,40,24]).astype(np.uint8)
    x,y=f['chest'];heartat(im,t,x,y+bob,hh,dim);return im
ROPE2=spline([(135,163),(118,186),(96,170),(92,130),(120,98),(158,92),(176,98)],20)          # cord of the third baby
def inward(im,q,L,c=GOL):
    for x,y,dx,dy in L:arr(im,x+dx*9*q,y+dy*9*q,dx,dy,.62+.45*q,c)
def dep(T,k):return cl(float(Q.dip(np.array(T),k))/26.)
TKA=hx('04283c 085070 0c80a0 20b0cc 60dcec b4f6fa f4ffff')
def tank(v,t,k,x=216,y=44,w=38,h=150,title=True,q=1.,low=None):
    """oxygen in reserve"""
    x=int(lp(290,x,q))
    if x>262:return
    h_=h-12;hot=k<Q.LINE;yl=int(y+h-6-h_*k);jx=int(1.6*math.sin(t*60)) if hot else 0;x+=jx;x2=min(269,x+w)
    v[y+4:y+h+4,x+3:x2]=(6,6,12);v[y-9:y-1,x+8:min(269,x+w-8)]=OL;v[y-8:y,x+10:min(269,x+w-10)]=(170,184,206);v[y-3:y+h+3,x-3:min(269,x+w+3)]=OL;v[y:y+h,x:x2]=(24,34,52)
    yy,xx=np.mgrid[max(y+2,yl):y+h-3,x+3:min(268,x+w-3)]
    if yy.size:
        wv=1.6*np.sin(xx/5.+t*5);g=np.clip(.62-.012*(xx-x)+.06*np.sin(yy/7.-t*4+xx/9.)-.0012*(yy-yl),0,.99);pal=TKA if not hot else hx('38040e 700c1c b0202c e44840 ff8a6c ffd0b0');b=ramp1(g,pal,yy,xx);k2=yy>=yl+wv+1;s=v[max(y+2,yl):y+h-3,x+3:min(268,x+w-3)];s[k2]=b[k2];e=np.abs(yy-yl-wv-2)<1.2;s[e]=(236,255,255) if not hot else (255,220,200)
        for i in range(7):
            by=y+h-8-((t*26*(.6+.1*i)+i*23)%max(8,(y+h-10-yl)));bx=x+7+(i*11)%(w-14);
            if by>yl+5:cv2.circle(v,(int(bx),int(by)),2,(190,248,255) if not hot else (255,190,170),1)
    v[y+4:y+h-8,x+4:x+6]=(210,240,250);yr=int(y+h-6-h_*Q.LINE)
    for i in range(0,w,6):v[yr-1:yr+1,x+i:min(269,x+i+4)]=(255,214,80)
    if hot and int(t*6)%2:cv2.rectangle(v,(x-4,y-4),(min(268,x+w+3),y+h+3),HOT,2)
    if title:
        tx=x+w//2;s='O2' ;xx0=max(0,tx-13);yq=y+h//2-14;[txt(v,(tx+a,yq+b),s,VT(32),OL,'mm') for a in(-2,0,2) for b in(-2,0,2)];txt(v,(tx,yq),s,VT(32),(246,252,255),'mm')
        q0=y+h+6;x0=min(268-50,x+w//2-25);v[q0:q0+25,x0:x0+50]=OL;txt(v,(x0+25,q0+7),'OXYGEN',SK,(190,240,250),'mm');txt(v,(x0+25,q0+18),'RESERVE',SK,(190,240,250),'mm')
def ramp1(v,p,yy,xx):b=B8[yy%8,xx%8];return p[np.clip(np.floor(v*len(p)+b*.8),0,len(p)-1).astype(int)].astype(np.uint8)
# ---------------------------------------------------------------- micro: mother's blood reaches the placenta, or not
_pool=[ramp(np.clip(.40+.10*np.sin(X/9.+k)+.10*np.sin(Y/6.+X/21.+k),0,.99),hx('3c0410 640c1c 981826 c83038 ec5c4c'),.85).astype(np.uint8) for k in np.linspace(0,6.28,6,endpoint=False)];_poolb=[np.clip(a*np.array([.44,.40,.95])+np.array([6,4,26]),0,255).astype(np.uint8) for a in _pool]
def cell(im,x,y,r,a,d=0.):
    x,y=int(x),int(y);r2=max(2,int(r*(.6+.4*abs(math.cos(a)))));c=((226,40,52),(150,14,34),(255,180,160)) if d<.5 else ((128,60,130),(80,26,90),(200,160,214));cv2.ellipse(im,(x,y),(int(r)+1,r2+1),math.degrees(a),0,360,(40,4,16),-1);cv2.ellipse(im,(x,y),(int(r),r2),math.degrees(a),0,360,c[0],-1);cv2.ellipse(im,(x,y),(max(1,int(r*.45)),max(1,int(r2*.45))),math.degrees(a),0,360,c[1],-1)
    if 1<=y<H-1 and 2<x<W-1:im[y-1,x-2]=c[2]
_fl=None
def flow(t):
    """how far the blood has run by film time t: it stops while the wall is tight"""
    global _fl
    if _fl is None:g=np.arange(c['heres']-1,c['most']+1,.02);_fl=(g,np.cumsum([1.9*(1-.97*min(1,1.25*float(Q.hill(np.array(clock(z)[0]))))) for z in g])*.02)
    return float(np.interp(t,*_fl))
def micro(t,sq):
    im=(_pool[int(t*8)%6]).copy();du=ss(sq,.25,.9);k=RIM<du;im[k]=_poolb[int(t*8)%6][k];F=flow(t);r=np.random.default_rng(3)
    for i in range(64):                                    # her red cells drifting in the pool
        x0,y0,s=r.uniform(112,240),r.uniform(20,500),r.uniform(.4,1.1);x=112+((x0-112+F*s*62)%132);cell(im,x,y0+7*math.sin(x/17.+i),4.6,i+F*3,du if r.random()<.8 else 0)
    cp(im,MC['tree']);j=int(round(cl(sq)*7));a,m=MC['mus'][j];cp(im,(a,m));rr=12.5-9.8*sq
    for i,y0 in enumerate(MC['AY']):
        for n in range(6):x=-14+((n*24+F*66+i*9)%142);y=y0+7*math.sin(x/16.+i*1.7);cell(im,x,y,max(2.2,min(5.4,rr*.55)),n+F*4)
    for i in range(26):                                    # oxygen crossing to the baby's side
        s=r.uniform(.5,1.);u=(F*s*.55+r.random())%1;x=lp(150,262,u);y=r.uniform(40,480)+6*math.sin(u*9+i)
        if r.random()<1-.85*du:cv2.circle(im,(int(x),int(y)),3,(6,40,60),-1);cv2.circle(im,(int(x),int(y)),2,(120,236,250),-1)
    return im
# ---------------------------------------------------------------- the room
def rain(im,t,g):
    for i in range(46):
        x=30+(i*37)%116;y=44+((i*53+t*(170+i%5*30))%162);yy=int(y);k=g[yy:yy+7,int(x)];im[yy:yy+7,int(x)][k]=(196,214,230)
    for i in range(10):x=int(34+(i*29)%110);y=int(46+((i*61+t*(9+i%4*6))%154));im[y:y+3,x:x+2][g[y:y+3,x:x+2]]=(230,240,248)
def room(t,on='back',tilt=0.,dy=66,mach=True):
    im=RM['wall'].copy();rain(im,t,RM['glass'])
    if mach:
        d=SCU['mach'];a,m=mini['mach'];ox,oy=132,168;cp(im,(a,m),ox,oy);T,k,vv=clock(t);s=mini['scr'];xs=np.arange(ox+36,ox+110);tt=T-(xs[-1]-xs)*2.;yy=oy+12-(fh(tt,'late',vv)-140)*.22;P=[np.stack([xs,yy],1).round().astype(np.int32)];cv2.polylines(im,P,False,(110,255,170),1)
        for i in range(46):                                 # paper falling out of the slot
            y=oy+52+i;w0=3*math.sin(i/9.+t*2);x0=int(ox+24+w0-i*.12);x1=x0+52;im[y,x0-1:x1+1]=OL;im[y,x0:x1]=PAP if (i+int(t*30))%7 else GRID;im[y,int(x0+16+4*math.sin((i-t*30)/5.))]=INK;im[y,int(x0+38-7*max(0,math.sin((i-t*30)/8.)))]=INK2
    d=SCU[on][int(round(1+math.sin(t*1.9)))];cp(im,(d['im'],d['m']),0,dy)
    for i,(x,y) in enumerate(d['disc']):                    # leads from the two belts to the machine
        P=bez([(x+3,y+dy-3),(x+30,y+dy-70-16*i),(176,y+dy-50),(182+i*8,222)],24).round().astype(np.int32);cv2.polylines(im,[P],False,OL,4);cv2.polylines(im,[P],False,(214,84,110) if i else (90,200,226),2)
    return im
def _mini():
    d=SCU['mach'];s=.88;a=cv2.resize(d['im'][156:366,66:220],None,fx=s,fy=s,interpolation=0);m=cv2.resize(d['m'][156:366,66:220].astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0;return dict(mach=(a,m),scr=None)
mini=_mini();_fc={};FB=(cv2.resize(RM['wall'][30:290,20:170],(W,H),interpolation=0)*.55).astype(np.uint8);FG=cv2.resize(RM['glass'][30:290,20:170].astype(np.uint8),(W,H),interpolation=0)>0
def face(t,worry=.5,smile=-.2,gaze=(0,0),eye=.92):
    e=.08 if (t%2.1)>1.98 else eye;key=(round(smile,1),round(worry,1),round(gaze[0],1),round(gaze[1],1),e);F_=RM['face']
    if key not in _fc:_fc[key]=paint(F_['im'],F_['P'],F_['face'],e,key[1],(key[2],key[3]),1.,0.,key[0],0.,.12)
    im=FB.copy();rr=np.random.default_rng(2)
    for i in range(40):x=int(rr.uniform(0,W));y=int((rr.uniform(0,H)+t*rr.uniform(260,420))%H);k=FG[y:y+12,x:x+2];im[y:y+12,x:x+2][k]=(150,170,186)
    dy=round(1.5*math.sin(t*1.8));A=np.float32([[1,0,0],[0,1,dy]]);m=cv2.warpAffine(F_['m'].astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(_fc[key],A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);im[cv2.dilate(m,np.ones((3,3)))>0]=OL;cv2.copyTo(a,m,im);return im
def pumpsc(t,q):
    """oxytocin running, then stopped by a gloved finger"""
    im=FB.copy();off=q>.34;d=SCU['pump'];pr=ss(q,.24,.34)*(1-ss(q,.44,.6));cp(im,(d['im'],d['m']),-22,-16)
    x0,y0=62,160;s=im
    if not off:
        for i in range(3):a=int((t*2.2+i)%3*22);cv2.fillPoly(s,[np.array([(x0+16+a,y0+36),(x0+30+a,y0+46),(x0+16+a,y0+56)],np.int32)],(96,250,160))
    else:cv2.rectangle(s,(x0+20,y0+42),(x0+44,y0+62),(255,84,84),-1);cv2.rectangle(s,(x0+20,y0+42),(x0+44,y0+44),(255,180,170),-1)
    s[y0+12:y0+28,x0+6:x0+96]=(10,30,26);txt(s,(x0+10,y0+8),'RUNNING' if not off else 'STOPPED',VT(32),(96,250,160) if not off else (255,110,104))
    # bag above, running into the line
    bx0,bx1,by1=146,270,112;k=(X>bx0)&(X<bx1)&(Y<by1-np.clip(np.abs(X-208)-44,0,99)*1.1);o=(cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0);im[o]=OL;im[k]=ramp(np.clip(.66-.0034*(X-bx0)+.05*np.sin(Y/9+X/14+t*2),0,.99),hx('145878 2484a8 58b4d0 98dcea d4f6fa ffffff'),.8)[k];im[50:86,153:263]=(248,248,240);im[50:53,153:263]=(200,60,110);txt(im,(208,69),'OXYTOCIN',VT(32),(30,24,50),'mm')
    cv2.line(im,(208,112),(211,160),OL,8);cv2.line(im,(208,112),(211,160),(150,216,236),4)
    if not off:
        for i in range(12):y=int(110+((t*120+i*36)%400));x=int(208-(y-104)*.045+3);im[min(H-1,y):min(H,y+9),x-1:x+2]=(240,253,255)
    a,m=RM['point'];tip=(94,28);sc=1.05;A=cv2.getRotationMatrix2D(tip,-46+4*pr,sc);dd=lp(150,0,ss(q,-.04,.24))+70*ss(q,.62,.95);A=cv2.getRotationMatrix2D(tip,52,sc);A[0,2]+=126+dd*.6-tip[0];A[1,2]+=316+dd-3*pr-tip[1];aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0);sh=np.roll(mm,(7,5),(0,1))>0;im[sh]=(im[sh]*.55).astype(np.uint8);im[cv2.dilate(mm,np.ones((3,3)))>0]=OL;cv2.copyTo(aa,mm,im)
    if off and q<.7:r=int(40+260*(q-.34));cv2.circle(im,(112,318),r,(255,120,110),3)
    return im
def runsc(t,q):
    """corridor: the senior comes running"""
    im=np.zeros((H,W,3),np.uint8);vx,vy=70,236;dx,dy=X-vx,Y-vy;s=np.maximum(np.abs(dx)/150.,np.abs(dy)/235.)+1e-3;z=1/s+t*3.2;wl=np.abs(dx)/150.>np.abs(dy)/235.
    v=np.where(wl,.42+.10*(np.floor(z*2)%2)-.12*(dx>0),np.where(dy>0,.40+.16*((np.floor(z*2)+np.floor(dx/(s*60)))%2),.62+.3*((z*1.0)%1<.35)))*np.clip(.35+s*1.0,0,1.05);p1=ramp(np.clip(v,0,.99),hx('06201c 0e3a30 1c5a48 348068 5caa8a 98d2b0 dcf4dc'),.9);p2=ramp(np.clip(v,0,.99),hx('10141e 24303c 44586a 748c9c acc0c8 e4eef0 ffffff'),.9);im[:]=np.where(wl[...,None],p1,p2);k=s<.16;im[k]=(250,244,214)
    k=wl&(np.abs(dy)/235.<s*.12)&(np.abs(dy)/235.>s*.06);im[k]=(im[k]*.6+np.array([90,40,30])).clip(0,255).astype(np.uint8)
    a,m=RUN[int(t*13)%8];sc=lp(.90,1.24,ss(q,0,.8));A=np.float32([[sc,0,lp(214,140,ss(q,-.1,.45))-122*sc],[0,sc,lp(424,474,ss(q,0,.8))-318*sc]]);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0);aa=cv2.warpAffine(a,A,(W,H),flags=0);sx=int(140);cv2.ellipse(im,(sx,int(lp(424,474,ss(q,0,.8)))),(70,9),0,0,360,(20,28,36),-1);im[cv2.dilate(mm,np.ones((3,3)))>0]=OL;cv2.copyTo(aa,mm,im)
    for i in range(12):y=int(90+(i*67+int(t*30)*31)%330);x=int(210+(i*41)%60);im[y:y+2,x:x+36]=(240,250,240)
    return im
_COTB=None
def cotsc(t,q):
    """theatre: the lights come on over a warm, empty cot"""
    global _COTB
    if _COTB is None:
        v=.34+.05*nz_*.3+.30*np.exp(-(((X-150)/130)**2+((Y-230)/170)**2));b=ramp(np.clip(v,0,.99),hx('061c22 0c343a 185256 2e7a78 58a69c 94d0be d6f2e0'),.95);k=((X%38<1)|(Y%26<1))&(Y<410);b[k]=(b[k]*.8).astype(np.uint8);k=Y>=410;f=ramp(np.clip(.46+.10*np.exp(-((X-150)/90)**2)-.0016*(Y-410),0,.99),hx('10202c 203a48 3c6070 64909a 9cc4c4 d8f0e8'),.9);b[k]=f[k];b[407:411]=OL;_COTB=b.astype(np.uint8)
    im=_COTB.copy();L=[ss(q,.02+.16*i,.08+.16*i) for i in range(3)]
    im=(im*(.34+.66*sum(L)/3)).astype(np.uint8)
    for i,x in enumerate((52,150,248)):
        im[0:26,x-3:x+4]=OL;im[0:25,x-1:x+2]=(170,184,196);cv2.ellipse(im,(x,40),(38,17),0,0,360,OL,-1);cv2.ellipse(im,(x,39),(36,15),0,0,360,(208,220,228) if L[i]>.5 else (84,100,112),-1)
        for a in(-20,0,20):cv2.ellipse(im,(x+a,43),(8,6),0,0,360,(255,252,222) if L[i]>.5 else (44,60,72),-1)
        if L[i]>.5:k=(Y>52)&(np.abs(X-x-(150-x)*np.clip((Y-52)/330.,0,1))<30+(Y-52)*.14)&(RIM<.20*(1-(Y-52)/440.))&(Y<430);im[k]=np.minimum(255,im[k].astype(int)+[64,62,40]).astype(np.uint8)
    d=SCU['cot'];sc=1.18;x=lp(330,150,ss(q,-.1,.42));A=np.float32([[sc,0,x-150*sc],[0,sc,268-260*sc]]);aa=cv2.warpAffine(d['im'],A,(W,H),flags=0);mm=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0);k=mm>0;cv2.ellipse(im,(int(x),452),(76,9),0,0,360,(14,30,38),-1);im[(cv2.dilate(mm,np.ones((3,3)))>0)&~k]=OL;f=.45+.55*sum(L)/3;im[k]=(aa[k]*f).astype(np.uint8)
    g=ss(q,.40,.62);lx,ly=d['lamp'];lx,ly=x+(lx-150)*sc,268+(ly-260)*sc;bx,by=d['bed'];bx,by=x+(bx-150)*sc,268+(by-260)*sc;u=np.clip((Y-ly)/(by-ly),0,1);k=(Y>ly)&(Y<by+8)&(np.abs(X-lp(lx,bx,u))<34+34*u)&(RIM<g*.42*(.75+.25*np.sin(Y/6.-t*9)));im[k]=np.minimum(255,im[k].astype(int)+[110,56,8]).astype(np.uint8)
    if g>0:cv2.line(im,(int(lx-30),int(ly)),(int(lx+30),int(ly)),(255,170,60),4);cv2.line(im,(int(lx-28),int(ly)),(int(lx+28),int(ly)),(255,244,190),1)
    return im
# ---------------------------------------------------------------- three lanes
_tl={}
def tile(i,j,h=126):
    if (i,j,h) not in _tl:
        d=WB['far%d'%i];im=WB['bg'][0].copy();cp(im,d['w']['back']);cp(im,d['f']['im'][0]);cp(im,d['w']['wall'][j]);a=im[40:292,52:236];w=int(184*h/252);_tl[(i,j,h)]=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    return _tl[(i,j,h)]
def lanes(t,T,vv,q,lit=None,recap=False):
    v=np.zeros((VH,VW,3),np.uint8);v[:]=WB['bg'][0][:VH,:VW]//2+8;sq=float(Q.hill(np.array(T)));K=('early','var','late')
    for i in range(3):
        u=ss(q,i*.14-.05,i*.14+.16);y=24+i*116;ox=int(lp(-280,0,u))
        if ox<-260:continue
        fr=np.zeros((110,254,3),np.uint8);fr[:]=OL;fr[2:108,2:252]=tuple(int(z*.5) for z in LCOL[i]);a=tile(i,int(round(sq*6)),102);w=a.shape[1];fr[4:106,4:4+w]=a;p=fr[4:106,8+w:250];grid(p,T,1.7,9);pw=p.shape[1];f,_,_=lines(p,T,K[i],vv,0,pw-6,34,96,1.7,.80,30,LCOL[i]);n=int(np.floor(T/Q.P))
        for k in(n-1,n):
            xp=f(k*Q.P)
            if 0<=xp<pw-6:dashv(p,xp,3,100,(226,120,20))
        p[:,pw-6:]=(70,78,104);cx,cy=4+int((WB['far%d'%i]['f']['chest'][0]-52)*102/252.),4+int((WB['far%d'%i]['f']['chest'][1]-40)*102/252.);b=beat(t+i*.13)%1;cv2.circle(fr,(cx,cy),6 if b<.3 else 5,(60,6,20),-1);cv2.circle(fr,(cx,cy),5 if b<.3 else 3,(255,70,84),-1);fr[cy-2,cx-1]=(255,230,220)
        fr[4:32,4:24]=OL;fr[5:30,5:22]=LCOL[i];txt(fr,(14,17),str(i+1),VT(32),(255,255,246),'mm')
        if lit is not None and lit!=i:fr=(fr*.45).astype(np.uint8)
        x0=8+ox;s0=max(0,-x0);v[y:y+110,max(0,x0):x0+254]=fr[:,s0:s0+254-max(0,0)][:, :x0+254-max(0,x0)]
    return v
LIN_=lambda t,L:float(np.interp(t,[a for a,_ in L],[b for _,b in L]))
# ---------------------------------------------------------------- the film
def frame(t):
    t=float(t);T,kind,vv=clock(t);sq=float(Q.hill(np.array(T)));z=lambda K:keys(t,K);dk=dep(T,'late') if kind=='late' else 0
    if t<c['only'] or t>=c['over']:                                      # his womb lets go / waits for the next one
        fin=t>=c['over'];sh=shake(t-.24,5) if not fin else shake(t-c['his'],0);im=womb(t,'far2',sq,dk,34,(ROPE2,4.,dk*.9))
        im_=im;inward(im,sq,[(70,96,.8,.6),(54,176,1,0),(222,204,-1,0),(214,84,-.7,.7)] if sq>.12 else [])
        if fin:v,p=view(im,*z([(c['over'],(166,214,1.28)),(c['his'],(168,222,1.18)),(c['now'],(170,208,1.34)),(DUR-.7,(160,216,1.22)),(DUR,(146,222,1.17))]))
        else:v,p=view(im,*[a+b for a,b in zip(z([(0,(146,222,1.17)),(c['only'],(146,214,1.26))]),(*sh,0))])
        strip(v,t,T,kind,vv,peak=fin,ghost=fin and t>c['his'],gap=False)
        if fin:tank(v,t,float(Q.oxy(np.array(T))),q=ss(t,c['over'],c['over']+.2)*(1-ss(t,DUR-.8,DUR-.6)))
        if not fin:LB(v,t,.06,c['only']-.04,'THE SQUEEZE','IS OVER',None,RED,376)
        else:LB(v,t,c['over']+.04,c['his']-.03,'THE SQUEEZE','IS OVER',None,RED);LB(v,t,c['his'],DUR-.45,'HIS HEART SHOULD','BE BACK BY NOW',None,GRN)
    elif t<c['why']:                                                     # big paper: only now
        a=c['only'];im,f,ay,zy=paper(t,T,'late',vv);xp=f(0)
        if t>c['slow']-.35:
            k=ss(t,c['slow']-.35,c['slow']+.05);x0,x1=xp+3,lp(xp+3,f(Q.LNA) if T>Q.LNA else HX-4,k);y=330;cv2.line(im,(int(x0),y),(int(x1),y),OL,9);cv2.line(im,(int(x0),y),(int(x1),y),RCOL,5);[cv2.line(im,(int(x),y-9),(int(x),y+9),RCOL,4) for x in(x0,x1)]
        v,p=view(im,*z([(a,(150,330,1.35)),(a+.5,(168,250,1.30)),(c['slow'],(172,232,1.22)),(c['why'],(166,250,1.12))]))
        if t>c['slow']-.1:ring(v,p(min(f(Q.LNA),HX-6),ay if T<Q.LNA else 236),lp(70,42,ss(t,c['slow']-.1,c['slow']+.12)),t,HOT)
        LB(v,t,a+.05,c['why']-.05,'ONLY NOW HIS','HEART SLOWS',None,RED,26)
    elif t<c['three']:                                                   # her face: the question
        a=c['why'];im=face(t,.7,-.4,(lp(0,.42,ss(t,a+.35,a+.6)),0));v,p=view(im,*z([(a,(150,236,1.14)),(c['three'],(150,226,1.32))]));LB(v,t,a+.05,c['three']-.05,'WHY IS LATE','WORSE THAN EARLY?',None,GOLD)
    elif t<c['first']:                                                   # three babies, one squeeze
        a=c['three'];v=lanes(t,T,vv,t-a);LB(v,t,a+.06,c['one']-.03,'THREE BABIES','',None,GOLD,378);LB(v,t,c['one'],c['first']-.05,'ONE SQUEEZE','',None,RED,378)
    elif t<c['down']:                                                    # 1: the head
        a=c['first'];im=womb(t,'head',sq,.6*dep(T,'early'),46);f=WB['head']['f'];on=ss(t,c['nerve']-.05,c['nerve']+.2)
        if t>c['nerve']-.35:                                             # brain and the nerve to the heart, seen through him
            B_=BRN;x,y=f['skull'];k0=ss(t,c['nerve']-.35,c['nerve']);cp2(im,B_,x-66,y-30+1.2*math.sin(t*1.6),k0*.85)
            P=bez([(x-13,y-9),(x+7,y-20),(f['neck'][0]+8,f['neck'][1]-4),(f['neck'][0]+4,f['neck'][1]-24),(f['chest'][0]+12,f['chest'][1]+10)],40)
            n=max(2,int(40*on));cv2.polylines(im,[P[:n].round().astype(np.int32)],False,(60,30,4),7);cv2.polylines(im,[P[:n].round().astype(np.int32)],False,(255,206,60),4);cv2.polylines(im,[P[:n].round().astype(np.int32)-1],False,(255,248,190),1)
            if on>.9:
                for i in range(3):q=((t*2.3+i/3)%1);x_,y_=P[int(q*39)];cv2.circle(im,(int(x_),int(y_)),6,(255,150,30),-1);cv2.circle(im,(int(x_),int(y_)),4,(255,255,220),-1)
            heartat(im,t,f['chest'][0],f['chest'][1]+1.2*math.sin(t*1.6),46,.6*dep(T,'early'))
        inward(im,sq,[(92,282,.85,-.5),(238,272,-.85,-.55),(74,226,1,-.05),(252,214,-1,.0)] if sq>.05 else [])
        v,p=view(im,*z([(a,(156,300,1.12)),(c['press'],(152,306,1.12)),(c['nerve'],(160,304,1.18)),(c['down'],(164,304,1.30))]));strip(v,t,T,kind,vv,peak=True,col=LCOL[0],q=ss(t,a-.05,a+.2))
        LB(v,t,a+.05,c['press']-.03,'BABY 1','',None,GRN);LB(v,t,c['press'],c['nerve']-.03,'THE WOMB PRESSES','ON HIS HEAD',None,RED);LB(v,t,c['nerve'],c['down']-.04,'A NERVE SLOWS','HIS HEART',None,GOLD)
    elif t<c['second']:                                                  # 1 on paper: a mirror
        a=c['down'];im,f,ay,zy=paper(t,T,'early',vv,col=LCOL[0],sx=2.0);xp=f(130)
        k=ss(t,c['rest']-.02,c['rest']+.42)
        if k>0:                                                          # the hill turned over fits the dip exactly
            g=np.arange(-30,31);xs=xp+g*2.0;h_=Q.hill(g);base=lp(400,176,k);am=lp(-104,2.1*24,k);ys=base+am*h_;P=[np.stack([xs,ys],1).round().astype(np.int32)];cv2.polylines(im,P,False,OL,7);cv2.polylines(im,P,False,(255,176,40),4)
        if t<c['rest']:
            for s_,x in((-1,f(130-27)),(1,f(130+27))):
                if x<HX-4 and (s_<0 or t>c['up']):dashv(im,x,150,420,(24,140,96),w=2,s=9);arr(im,x-s_*22,(236 if s_<0 else 214)+4*math.sin(t*14),0,-s_,1.15,LCOL[0])
        v,p=view(im,*z([(a,(168,256,1.20)),(c['up'],(166,262,1.16)),(c['rest']+.3,(150,250,1.14)),(c['harm'],(170,214,1.3)),(c['second'],(170,220,1.24))]))
        if t>c['rest']+.45:                                              # steady, wiggly rest of the line
            x0,x1=p(max(6,f(168)),0)[0],p(HX-6,0)[0];y=p(0,206)[1]
            if x1-x0>12:cv2.line(v,(x0,y),(x1,y),OL,6);cv2.line(v,(x0,y),(x1,y),LCOL[0],3);[cv2.line(v,(x,y-7),(x,y+1),LCOL[0],3) for x in(x0,x1)];tick(v,(x0+x1)//2-10,y+14,(t-c['harm'])/.14,TEAL,1.7)
        LB(v,t,a+.02,c['up']-.02,'DOWN TOGETHER','',None,GRN,26);LB(v,t,c['up'],c['rest']-.03,'UP TOGETHER','',None,GRN,26);LB(v,t,c['rest'],c['harm']-.03,'IF THE REST OF','THE TRACE IS GOOD',None,GRN,26);LB(v,t,c['harm'],c['second']-.05,'HARMLESS','',None,GRN,26)
    elif t<c['common']:                                                  # 2: the cord
        a=c['second'];pn=ss(T,-27,-21)*(1-ss(T,4,10));d=dep(T,'var');im=womb(t,'belly',max(.0,sq),.7*pn,40,(ROPE1(t),8.4,.9*pn),pinch=pn)
        v,p=view(im,*z([(a,(146,300,1.14)),(c['pinch'],(116,296,1.36)),(c['drop'],(118,298,1.38)),(c['common'],(146,304,1.14))]))
        if pn>.3:x,y=p(62,236);w=4*math.sin(t*16);arr(v,x-15+w,y,1,0,1.25,HOT);arr(v,x+17-w,y,-1,0,1.25,HOT)
        strip(v,t,T,kind,vv,peak=False,col=LCOL[1],q=ss(t,a-.05,a+.2));LB(v,t,a+.05,c['pinch']-.45,'BABY 2','',None,BLU);LB(v,t,c['pinch']-.42,c['sharp']-.02,'THE CORD','GETS PINCHED',None,RED);LB(v,t,c['sharp'],c['quick']-.12,'A SHARP DROP','',None,RED);LB(v,t,c['quick']-.1,c['common']-.05,'A QUICK','RECOVERY',None,GRN)
    elif t<c['third']:                                                   # 2 on paper: every one different
        a=c['common'];im,f,ay,zy=paper(t,T,'var',vv,col=LCOL[1],sx=.80,sy=1.75,peak=False);
        for n in(0,1,2):
            cc,dd,ll=Q.VAR[n];x0,x1=f(n*130+cc-ll/2),f(n*130+cc+ll/2);q=ss(t,c['brief']+.05*n,c['brief']+.16+.05*n)
            if q>0 and x1<HX-2:
                y=152;m=(x0+x1)/2;e=(x1-x0)/2+3;[cv2.line(im,(int(m-e*q),y),(int(m+e*q),y),w_,th) for w_,th in((OL,7),((250,176,40),4))];[cv2.line(im,(int(m+s*e*q),y-8),(int(m+s*e*q),y+8),w_,th) for s in(-1,1) for w_,th in((OL,6),((250,176,40),3))]
        v,p=view(im,*z([(a,(150,250,1.12)),(c['brief'],(140,232,1.22)),(c['third'],(136,226,1.30))]));LB(v,t,a+.04,c['brief']-.03,'COMMON,','AND OFTEN FINE',None,BLU,26);LB(v,t,c['brief'],c['third']-.05,"IF IT'S BRIEF",'',None,GOLD,26)
    elif t<c['heres']:                                                   # 3: late
        a=c['third'];im=womb(t,'far2',sq,dk,36,(ROPE2,4.,dk*.9))
        if sq>.05:inward(im,sq,[(70,96,.8,.6),(54,176,1,0),(222,204,-1,0),(214,84,-.7,.7)])
        v,p=view(im,*z([(a,(158,206,1.30)),(c['comes'],(168,222,1.17)),(c['fades'],(168,222,1.18)),(c['then'],(168,214,1.26)),(c['heres'],(172,204,1.44))]));strip(v,t,T,kind,vv,peak=True,gap=t>c['then'],q=ss(t,a-.05,a+.2));tank(v,t,float(Q.oxy(np.array(T))),q=ss(t,a,a+.25))
        if t>c['then']+.1:x,y=p(*WB['far2']['f']['chest']);ring(v,(x,y),46,t,HOT)
        LB(v,t,a+.05,c['comes']-.03,'BABY 3','',None,RED);LB(v,t,c['comes'],c['peaks']-.03,'THE SQUEEZE','COMES',None,RED);LB(v,t,c['peaks'],c['fades']-.03,'IT PEAKS','',None,GOLD);LB(v,t,c['fades'],c['then']-.03,'IT FADES','',None,GRN);LB(v,t,c['then'],c['heres']-.05,'THEN HIS HEART','SINKS',None,RED)
    elif t<c['each']+.22:                                                # why: the placenta
        a=c['heres'];im=WB['bg'][1].copy();motes(im,t,((190,110,120),(230,160,160),(120,60,70)));s=(1+.02*math.sin(t*5));A=PLM[0];x,y=150+2*math.sin(t*2),216;put(im,(A[0]*0+8).astype(np.uint8),A[1],x+9,y+12,1.05*s,-14,.5);put(im,A[0],A[1],x,y,1.05*s,-14)
        for i in range(3):r=int(70+((t*.9+i/3)%1)*110);cv2.circle(im,(150,216),r,(255,170,150),1)
        v,p=view(im,*z([(a,(150,236,1.12)),(a+.35,(150,232,1.2)),(c['each']+.22,(178,190,2.1))]));LB(v,t,a+.05,c['each']+.18,"HERE'S WHY:",'THE PLACENTA',None,GOLD)
    elif t<c['most']:                                                    # wall squeezes her vessels shut
        a=c['each'];im=micro(t,sq);inward(im,sq,[]);v,p=view(im,*z([(a+.2,(96,214,1.5)),(c['cuts_']+.4,(110,226,1.24)),(c['briefly'],(150,250,1.12)),(c['most'],(150,240,1.16))]))
        if sq>.35:
            for y in(MC['AY'][1],MC['AY'][2]):x,yy=p(66,y);w=5*sq;arr(v,x,yy-20+w,0,1,.95,HOT);arr(v,x,yy+20-w,0,-1,.95,HOT)
        strip(v,t,T,kind,vv,y=300,h=58,x=12,peak=True,only='toco') if 0 else tocostrip(v,T)
        LB(v,t,a+.24,c['cuts_']-.02,'EACH SQUEEZE','',None,RED);LB(v,t,c['cuts_'],c['briefly']-.02,'CUTS THE BLOOD','TO THE PLACENTA',None,RED);LB(v,t,c['briefly'],c['most']-.05,'BRIEFLY','',None,GRN)
    elif t<c['time']:                                                    # two tanks
        a=c['most'];b=c['he'];on=ss(t,b-.06,b+.1);v=np.zeros((VH,VW,3),np.uint8);im=WB['bg'][0][:VH,:VW]//2+6;v[:]=im
        for i,x0,base,L in((0,10,1.,1.),(2,139,.62,on)):
            fr=np.zeros((214,121,3),np.uint8);fr[:]=OL;a_=tile(i,int(round(sq*6)),190);w=a_.shape[1];s=(w-117)//2;fr[2:212,2:119]=WB['bg'][0][100:310,60:177];fr[12:202,2:119]=a_[:,s:s+117];ch=WB['far%d'%i]['f']['chest'];hx_,hy_=(ch[0]-52)*190/252.-s+2,(ch[1]-40)*190/252.+12;heartat(fr,t,hx_,hy_,26,dk if i==2 else 0);fr[:3]=LCOL[i];ox=int(lp(150,0,ss(t,a-.05,a+.15))) if i else int(lp(-150,0,ss(t,a-.08,a+.12)));x=x0+ox;q0,q1=max(0,x),min(270,x+121);fr=(fr*(.42+.58*L)).astype(np.uint8) if L<1 else fr
            if q1>q0:v[26:240,q0:q1]=fr[:,q0-x:q1-x]
            if 0<=x and x+121<=270:tank(v,t+i,float(Q.oxy(np.array(T),base)),x+36,258,50,92,False);[txt(v,(x+61+dx,302+dy),'O2',VT(32),OL,'mm') for dx in(-2,0,2) for dy in(-2,0,2)];txt(v,(x+61,302),'O2',VT(32),(246,252,255),'mm')
            if i==0:tick(v,x0+92,204,(t-a-.8)/.14,TEAL,1.3)
        if on>0:cv2.rectangle(v,(138,25),(260,240),HOT if int(t*6)%2 else (130,30,50),2)
        LB(v,t,a+.05,b-.04,'MOST BABIES HAVE','OXYGEN TO SPARE',None,GRN);LB(v,t,b,c['time']-.05,"HE DOESN'T",'',None,RED)
    elif t<c['so']:                                                      # runs low as the squeeze leaves
        a=c['time'];im=womb(t,'far2',sq,dk,36,(ROPE2,4.,dk*.9))
        if sq>.05:inward(im,sq,[(70,96,.8,.6),(54,176,1,0),(222,204,-1,0),(214,84,-.7,.7)])
        v,p=view(im,*z([(a,(168,222,1.18)),(c['low'],(170,214,1.26)),(c['so'],(172,206,1.40))]));strip(v,t,T,kind,vv,peak=True,gap=t>c['gone'],q=1);k=float(Q.oxy(np.array(T)));tank(v,t,k)
        if k<Q.LINE and t<c['gone']+.3:ring(v,(233,168),34,t,HOT)
        LB(v,t,a+.05,c['leav']-.03,'BY THE TIME HE','RUNS LOW...',None,RED);LB(v,t,c['leav'],c['so']-.05,'...THE SQUEEZE IS','ALREADY LEAVING',None,GOLD)
    elif t<c['when']:                                                    # not all the same
        a=c['so'];v=lanes(t,T,vv,9);B=card(v,t-a-.05,'ALL DIPS','ARE THE SAME',160);cross(v,t-c['deep']+.30,*B);LB(v,t,a+.05,c['when']-.04,"DON'T ONLY ASK",'HOW DEEP',None,RED,378)
    elif t<c['stop']:                                                    # when
        a=c['when'];im,f,ay,zy=paper(t,T,'late',vv,sx=2.0);xp=f(0);xn=f(Q.LNA);k=ss(t,a+.05,a+.42);y=318
        x1=lp(xp+3,xn,k);[cv2.line(im,(int(xp+3),y),(int(x1),y),w_,th) for w_,th in((OL,11),(RCOL,7))];P=np.array([(x1+6,y),(x1-10,y-12),(x1-10,y+12)],np.int32);cv2.polylines(im,[P],True,OL,4);cv2.fillPoly(im,[P],RCOL)
        if k>.9:dashv(im,xn,236,y,RCOL,w=2)
        v,p=view(im,*z([(a,(140,290,1.40)),(c['late'],(128,256,1.24)),(c['stop'],(120,250,1.32))]))
        if t>c['late']+.1:ring(v,p(xn,206),46,t,HOT)
        LB(v,t,a+.04,c['late']-.04,'ASK WHEN','',None,GOLD,26);LB(v,t,c['late'],c['stop']-.05,'IS IT LATE?','',None,RED,26)
    elif t<c['off']:
        a=c['stop'];sh=shake(t-a-.34,4);v,p=view(pumpsc(t,t-a),*[x+y for x,y in zip(z([(a,(158,238,1.12)),(a+.4,(154,254,1.18)),(c['off'],(160,240,1.13))]),(*sh,0))]);LB(v,t,a+.05,c['off']-.05,'STOP THE','OXYTOCIN',None,RED,380)
    elif t<c['call']:                                                    # off her back
        a=c['off'];b=a+.46;on='back' if t<b else 'side';im=room(t,on);q=t-b
        v,p=view(im,*z([(a,(140,276,1.14)),(b,(134,292,1.28)),(c['call'],(140,286,1.18))]))
        if t<b:x,y=p(122,300);k=ss(t,a+.12,a+.4);P=np.array([(x+math.cos(s)*46,y+22-math.sin(s)*34) for s in np.linspace(2.6,2.6-2.2*max(.05,k),20)]).round().astype(np.int32);cv2.polylines(v,[P],False,OL,9);cv2.polylines(v,[P],False,TEAL,5);d=(P[-1]-P[-4]).astype(float);arr(v,*(P[-1]+d*1.2),*(d+1e-3),1.1,TEAL)
        else:tick(v,34,232,(q-.05)/.14,TEAL,1.8)
        if -.08<q<.12:v[:]=mosaic(v,1-abs(q)/.12)
        LB(v,t,a+.04,c['call']-.05,'GET HER OFF','HER BACK',None,GRN,380)
    elif t<c['line']:
        a=c['call'];v,p=view(runsc(t,t-a),*z([(a,(150,250,1.12)),(c['line'],(144,244,1.2))]));LB(v,t,a+.04,c['line']-.05,'CALL THE SENIOR','',None,RED,26)
    elif t<c['born']:                                                    # between the dips: gone flat
        a=c['line'];im,f,ay,zy=paper(t,T,'late',vv,sx=1.15,sy=1.9,hh=88);x0,x1=max(4,f(90)),min(HX-4,f(150));v,p=view(im,*z([(a,(150,250,1.12)),(c['flat'],(156,226,1.22)),(c['born'],(150,222,1.26))]))
        if x1-x0>10:
            X0,y0=p(x0,150);X1,y1=p(x1,202);cv2.rectangle(v,(X0,y0),(X1,y1),OL,5);cv2.rectangle(v,(X0,y0),(X1,y1),HOT if t>c['flat'] and int(t*8)%2 else GOL,2)
        LB(v,t,a+.05,c['flat']-.05,'THE LINE BETWEEN','THE DIPS',None,GOLD,26);LB(v,t,c['flat'],c['born']-.05,'HAS GONE FLAT','',None,RED,26)
    else:
        a=c['born'];v,p=view(cotsc(t,t-a),*z([(a,(150,226,1.12)),(c['over'],(150,262,1.26))]));LB(v,t,a+.05,c['over']-.05,'HE MAY NEED','TO BE BORN SOON',None,RED)
    return cuts(v,t,c,['only','why','three','first','down','second','common','third','heres',c['each']+.22,'most','time','so','when','stop','off','call','line','born','over'])
def tocostrip(v,T,y=296,h=62,x=12,w=246):
    v[y+4:y+h+4,x+4:x+w+4]=(4,4,8);v[y-3:y+h+3,x-3:x+w+3]=OL;b=v[y:y+h,x:x+w];grid(b,T,3.,9);f,_,z=lines(b,T,'none',one,0,w-14,20,h-6,3.,.9,44,part=(0,1));xp=f(0)
    if 0<=xp<w-14:dashv(b,xp,2,h-2,(226,120,20))
    b[:,w-14:]=(70,78,104);z=int(z);cv2.circle(b,(w-16,z),4,OL,-1);cv2.circle(b,(w-16,z),3,INK2,-1);b[3:13,3:44]=(255,250,234);txt(b,(5,3),'SQUEEZE',SK,INK2)
def cp2(im,s,x,y,al):
    a,m=s;h,w=m.shape;x,y=int(round(x)),int(round(y));q=m&(RIM[:h,:w]<al);cv2.copyTo(a,q.astype(np.uint8),im[y:y+h,x:x+w])
def _brn():
    d=asset('brain_side');s=.40;a,m=d['im'][15:205,25:240],d['m'][15:205,25:240];n=100;A=cv2.getRotationMatrix2D((107,95),172,s);A[0,2]+=n/2-107;A[1,2]+=n/2-95;return cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.8),A,(n,n),flags=1),cv2.warpAffine(m.astype(np.uint8)*255,A,(n,n),flags=1)>128
BRN=_brn()
def ROPE1(t):s=1.5*math.sin(t*1.7);return spline([(145,262),(118,292),(84,282+s),(62,236),(66,186+s),(96,140-s),(150,112),(198,118)],24)
if __name__=='__main__':main('latedip',frame,DUR,sys.argv)
