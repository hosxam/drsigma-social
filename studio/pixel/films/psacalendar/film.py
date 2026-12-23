"""One raised PSA, four stories behind it, and why the calendar comes before the needle."""
import sys;sys.path.insert(0,'/home/claude/px/vid/psacalendar')
from kit import *
import kit
import tissue as TS
from manp import Him
NM='psacalendar';HERE=TS.HERE;pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
C,DUR=cues(NM,dict(why=('so why',0,-.06),reach=('reaching',0,.0),cal=('calendar',0,.0),ndl=('and not',0,.05),man=('hes 61',0,-.06),sure=('and hes',0,-.05),come=('come into',0,-.08),cells=('its cells',0,-.08),most=('most of',0,-.06),leak=('a little',0,-.06),num=('and thats',0,-.05),what=('what makes',0,-.08),canc=('cancer can',0,-.07),inf=('but so',0,-.05),big=('so can a',0,-.07),grow=('grown big',0,.0),bike=('so can yesterdays',0,-.07),four=('four different',0,-.08),one=('one number',0,-.05),cant=('the test',0,-.07),mild=('so if',0,-.07),smooth=('and the gland',0,-.06),dont=('dont start',0,-.10),treat=('treat an',0,-.10),weeks=('and give',0,-.06),two=('two days',0,-.07),then=('then test',0,-.08),still=('still high',0,-.07),uro=('now he',0,-.08),mri=('and the mri',0,-.06),pic=('because the',0,-.05),need=('the needle',0,-.05),hard=('a hard',0,-.02),refer=('refer him',0,-.05),last=('one high',0,-.08),ask=('ask it',0,-.06)),1.0)
LOOP=DUR-.36
DK=pk('desk');HN=pk('hand');AN=pk('anat');RIDE=pk('ride');MRI=pk('mri');WALK=pk('walk');T_=TS.load();MAN=Him('bust')
LINE=.50;HI=.66                                             # the gauge: the line, and where his result sits (just over it)
GN,RD=(38,190,140),(236,64,70)
def viewf(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32)
    return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:((x-cx+a/2)*z,(y-cy+b/2)*z))
def warp(v,a,quad,m=None,edge=None):
    """paste picture a on a quad (screen px, tl tr br bl)"""
    h,w=a.shape[:2];q=np.asarray(quad,np.float32);M_=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),q);s=(v.shape[1],v.shape[0]);g=cv2.warpPerspective(a,M_,s,flags=cv2.INTER_NEAREST);k=cv2.warpPerspective(np.full((h,w),255,np.uint8) if m is None else m.astype(np.uint8)*255,M_,s,flags=0)>0;v[k]=g[k]
    if edge is not None:cv2.polylines(v,[q.round().astype(np.int32)],True,edge,1)
    return k
def shadowq(v,quad,dx=5,dy=6,k=.5):m=np.zeros(v.shape[:2],np.uint8);cv2.fillPoly(m,[(np.asarray(quad)+[dx,dy]).round().astype(np.int32)],1);m=m>0;v[m]=(v[m]*k).astype(np.uint8)
def putx(v,a,m,x,y,sc,rot=0,anchor=None):
    """sprite with its anchor pixel placed at x,y"""
    h,w=m.shape;ax,ay=anchor if anchor is not None else(w/2,h/2);A=cv2.getRotationMatrix2D((float(ax),float(ay)),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;s=(v.shape[1],v.shape[0]);g=cv2.warpAffine(a,A,s,flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0;v[k]=g[k];return k
# ---------------------------------------------------------------- the PSA gauge
def bar(v,x,y,w,h,q,t,big=False):
    """two zones and a line: no invented values"""
    lx=x+int(w*LINE);v[y-2:y+h+2,x-2:x+w+2]=(8,8,14);v[y:y+h,x:lx]=(16,58,52);v[y:y+h,lx:x+w]=(72,20,30);n=int(w*cl(q))
    if n>0:
        over=q>LINE;p=.88+.12*math.sin(t*9) if over else 1.;g=np.clip((np.arange(h)/h),0,1);k=np.where(g<.28,1.30,np.where(g>.75,.70,1.))[:,None,None]*p;v[y:y+h,x:x+n]=np.clip(np.array(RD if over else GN)*k,0,255).astype(np.uint8)
        v[y:y+h,x+7:x+n:8]=(v[y:y+h,x+7:x+n:8]*.62).astype(np.uint8);v[y:y+h,x+max(0,n-2):x+n]=(255,244,220)
    v[y-5:y+h+5,lx-1:lx+1]=(250,240,214)
def hud(v,t,q,y=24,al=1.):
    if al<=0:return
    x,w,h=12,246,36;P=np.zeros((VH+60,VW,3),np.uint8);P[60:]=v;y=60+int(lp(-46,y,cl(al)));P[y+3:y+h+3,x+3:x+w+3]=(6,6,10);P[y-1:y+h+1,x-1:x+w+1]=(8,8,14);P[y:y+h,x:x+w]=(26,22,30);P[y:y+2,x:x+w]=(RD if q>LINE else GN);txt(P,(x+8,y+h//2+1),'PSA',VT(32),(255,222,140),'lm');bar(P,x+58,y+11,176,15,q,t);v[:]=P[60:]
# ---------------------------------------------------------------- lab sheet and calendar pages
PAPER=hx('8a8078 b0a89c ccc4b4 e0d9c8 eee8d8 f7f2e6 fdfaf2')
def paper(h,w,s=1):yy,xx=np.mgrid[0:h,0:w];return ramp(np.clip(.82+.05*noise(h,w,2,s)+.05*noise(h,w,20,s+1)-.10*xx/w-.08*yy/h,0,.99),PAPER,.7).astype(np.uint8)
_SP=paper(270,216,3)
def _base():
    a=_SP.copy();a[:46]=ramp(np.clip(.55+.05*noise(46,216,3,4)-.004*np.arange(46)[:,None],0,.99),hx('0e2a34 164250 205e6e 2e7e8c 4aa0a8'),.8);txt(a,(108,23),'PROSTATE TEST',VT(32),(255,246,226),'mm');r=np.random.default_rng(2)
    for i,y in enumerate(range(152,246,18)):
        x=16
        while x<196-(i%3)*30:l=int(r.integers(14,38));a[y:y+5,x:x+l]=(168,160,156);x+=l+7
    a[60:62,14:202]=(150,142,136);return a
SHB=_base()
def sheet(q,t,tag=''):
    if q<0:a=SHB.copy();bar(a,18,84,180,34,.46+.24*math.sin(t*7),t);h,w=QM.shape;a[132:132+h,150:150+w][QM>0]=(206,36,52);return a
    a=SHB.copy();bar(a,18,84,180,34,q,t)
    if q>LINE+.02:txt(a,(174,138),'HIGH',VT(32),(206,36,52),'mm')
    if tag:txt(a,(54,138),tag,VT(32),(50,44,60),'mm')
    return a
HDR=['1c5a5a 2a8480 44aca0 7cd0c0','6a1c24 a83036 d8544a f48c70','6a4210 a8701c dca038 f8d078','3a2258 5c3a88 8860ba b890de','1c3c6a 2c5c9c 4a86cc 84b4ea','4a5a1c 74882c a2b84a d0de88']
def page(i,ticks=0,xs=()):
    """a month with empty squares: ticks = squares ticked off, xs = squares crossed"""
    h,w=186,240;a=paper(h,w,11+i%3);a[:34]=ramp(np.clip(.60+.06*noise(34,w,3,2)-.008*np.arange(34)[:,None],0,.99),hx(HDR[i%6]),.8);a[34:36]=(40,30,40)
    for r in range(5):
        for c in range(7):
            k=r*7+c;x,y=12+c*31,44+r*27;a[y:y+23,x:x+27]=(252,248,238) if c<5 else (232,224,212);cv2.rectangle(a,(x,y),(x+27,y+23),(170,158,150),1);a[y+4:y+7,x+4:x+9]=(186,176,170)
            if k<ticks:P=[(x+6,y+12),(x+11,y+18),(x+22,y+5)];cv2.polylines(a,[np.array(P,np.int32)],False,(24,140,110),3)
            if k in xs:cv2.line(a,(x+4,y+3),(x+23,y+20),(214,38,54),3);cv2.line(a,(x+23,y+3),(x+4,y+20),(214,38,54),3)
    a[:2]=a[-2:]=(60,48,52);a[:,:2]=a[:,-2:]=(60,48,52);return a
BACK=(paper(186,240,31)*.80).astype(np.uint8)
def flip(v,p,Q,i,f,ticks=0):
    """page i leaves (f 0..1) and page i+1 is under it"""
    N=len(Q)-1;s=lambda q:np.array([p(*k) for k in q]);warp(v,page(i+1),s(Q[0]),edge=(30,20,26))
    if f<=0:warp(v,page(i,ticks),s(Q[0]),edge=(30,20,26));return
    if f>=1:return
    u=f**1.3*(N-7);j=int(u);q=Q[j]*(1-(u-j))+Q[j+1]*(u-j);qs=s(q);e1,e2=qs[1]-qs[0],qs[3]-qs[0];front=e1[0]*e2[1]-e1[1]*e2[0]>0
    if j<9:shadowq(v,s(Q[0]),0,0,1-.35*(1-f));
    warp(v,page(i,ticks) if front else BACK,qs,edge=(30,20,26))
# ---------------------------------------------------------------- the desk
PJ=HN['pinch']['J'];PINCH=((np.array(PJ[2][3])+np.array(PJ[1][3]))/2)
def rings(v,p,close=False):pass
def desk(t,cx,cy,z,s1=None,s2=None,f=0.,tray=0.,ti=0,tb=0.,lift=0.,ry=None):
    """s1,s2 = (slide 0..1, bar level) of the first and second sheet; f = page flip; tray = pushed 0..1"""
    v,p=viewf(DK['bg'],cx,cy,z)
    flip(v,p,DK['pq'],ti,f)
    ym=v.shape[0]
    for k,s,off,tg in((0,s1,(0,0),''),(1,s2,(12,16),'')):
        if s is None or s[0]<=0:continue
        q=DK['sheet']+np.array(off);c=q.mean(0);u=1-s[0];an=math.radians((-26 if k==0 else 20)*u+(0 if k==0 else 4));R=np.array([[math.cos(an),-math.sin(an)],[math.sin(an),math.cos(an)]]);q=(q-c)@R.T*(1+.25*u)+c+np.array([(-210 if k==0 else 230)*u,60*u]);qs=np.array([p(*i) for i in q]);shadowq(v,qs,4+26*u,5+30*u,.5);warp(v,sheet(s[1],t),qs,edge=(40,30,40))
    a,m=DK['tray'];ys,xs=np.nonzero(m);d=150*tray;k=putx(v,(a*.0).astype(np.uint8),m,*p(150+d+4,260+5+d*.13),z) if 0 else None
    x,y=p(150+d,260+d*.13);h_,w_=m.shape;A=np.float32([[z,0,x-w_/2*z+5],[0,z,y-h_/2*z+6]]);sh=cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0;v[sh]=(v[sh]*.55).astype(np.uint8);putx(v,a,m,x,y,z)
    return v,p
def handp(v,x,y,sc,rot=0):d=HN['pinch'];putx(v,d['im'],d['m'],x,y,sc,rot,PINCH)
def hook(t):
    c=C;s=ss(t,-.15,.18);q=.12+(HI-.12)*ss(t,.24,.46)
    cx,cy,z=keys(t,[(0,(98,292,1.92)),(c['why']-.35,(104,286,1.98)),(c['reach'],(154,206,1.30)),(c['ndl'],(158,226,1.34)),(c['man'],(166,232,1.44))])
    f=ss(t,c['cal']-.02,c['cal']+.50);tr=ss(t,c['ndl']+.20,c['ndl']+.62);q_=t-.20;dx,dy=shake(q_,6)
    v,p=desk(t,cx+dx/z,cy+dy/z,z,(s,q),None,f,tr)
    # the doctor's hand: first to the page, then to the tray
    a=ss(t,c['why']+.10,c['cal']-.06);Q=DK['pq'];j=min(17,f**1.3*17);k=int(j);bq=Q[k]*(1-(j-k))+Q[k+1]*(j-k);cr=bq[2]
    if t<c['cal']+.40:
        e=ss(t,c['cal']+.26,c['cal']+.40);X,Y=lp(330,cr[0]-6,a)+140*e,lp(430,cr[1]-3,a)+110*e;handp(v,*p(X,Y),.62*z)
    if t>c['ndl']-.10:
        a=ss(t,c['ndl']-.10,c['ndl']+.20);e=ss(t,c['ndl']+.62,c['ndl']+.86);X=lp(30,158,a)+150*tr;Y=lp(560,318,a)+20*tr+240*e;d=HN['open'];g=p(X,Y);putx(v,d['im'],d['m'],g[0],g[1],.62*z,8,(130,150))
    if t>.24:edge(v,(150,20,36)) if .24<t<.9 and int(t*14)%2 else None
    return v,p
# ---------------------------------------------------------------- gold beads and blood
def _bead(r):
    s=2*r+5;a=np.zeros((s,s,3),np.uint8);M.blob(a,s//2,s//2,r,r,hx('6a3806 a8640c dc9a20 fccc4c ffec9c fffbe0'),(46,20,6));return a,a.sum(-1)>0
BD=[_bead(r) for r in(3,4,5)]
def bead(im,x,y,k=1):
    a,m=BD[k];h=a.shape[0];x0,y0=int(round(x))-h//2,int(round(y))-h//2;x1,y1=max(0,x0),max(0,y0);x2,y2=min(im.shape[1],x0+h),min(im.shape[0],y0+h)
    if x2>x1 and y2>y1:mm=m[y1-y0:y2-y0,x1-x0:x2-x0];im[y1:y2,x1:x2][mm]=a[y1-y0:y2-y0,x1-x0:x2-x0][mm]
RS=[[cv2.resize(q,(s,s),interpolation=0) for q in RB[0]] for s in(17,20)] if isinstance(RB[0],(list,tuple)) else None
_r=np.random.default_rng(4);CEL=[(_r.uniform(0,340),_r.uniform(-19,19),_r.uniform(.8,1.2),int(_r.integers(8)),int(_r.integers(2))) for _ in range(34)]
FLOW=62.
def blood(im,t,y0=0):
    for x,d,s,k,z in CEL:X=(x+t*FLOW*s)%340-20;M.spr(im,RS[z][int(k+t*4)%8],X,float(TS.VY(X))+d*.86+y0)
LK_=[(_r.uniform(20,280),_r.uniform(0,1),_r.uniform(-14,14),_r.uniform(.8,1.25)) for _ in range(64)]
def leaks(im,t,rate,srcy=None,src=None,y0=0,spd=.62,n=64):
    """beads that slip through the wall and go off with the blood. rate 0..1 = how many"""
    for i,(x,ph,d,s) in enumerate(LK_[:n]):
        if i/n>=rate:continue
        u=(t*spd*s*.55+ph)%1
        if src is not None:sx,sy=src[i%len(src)][:2]
        else:sx,sy=x,srcy if srcy is not None else 240
        ye=float(TS.VY(x))+d+y0
        if u<.52:k=u/.52;k2=k*k*(3-2*k);X=lp(sx,x,k2)+5*math.sin(k*9+i);Y=lp(sy,ye,k**1.2)
        else:X=x+(u-.52)*330;Y=float(TS.VY(X))+d*.9+y0
        bead(im,X,Y,1)
def home(im,t,L,n=9,jit=1.,sel=None):
    r=np.random.default_rng(9)
    for i,(cx,cy,a,b) in enumerate(L):
        for j in range(max(2,int(n*a*b/900))):
            q,w,ph=r.uniform(0,6.28),r.uniform(0,.78)**.6,r.uniform(0,6.28)
            if sel is not None and sel<r.uniform(0,1):continue
            bead(im,cx+a*.80*w*math.cos(q+.25*math.sin(t*.9+ph))+1.5*jit*math.sin(t*3+ph),cy+b*.80*w*math.sin(q+.25*math.sin(t*.9+ph))+1.5*jit*math.cos(t*2.6+ph),int(j%3==0)+int(j%5==0))
SRC=[a for a in T_['norm']['L'] if 180<a[1]<260]+[a for a in T_['norm']['L'] if 100<a[1]<150]
def inside(t):
    c=C;k=T_['norm'];im=k['im'].copy();g=ss(t,c['cells']+.05,c['cells']+1.1);home(im,t,k['L'],17,sel=g)
    if t<c['most']:                                            # each cell drops its protein into the hollow
        cx,cy,a,b=k['L'][1]
        for i in range(16):
            u=((t-c['cells'])*1.5+i*.37)%1.6
            if u<1:th=i*2.4;bead(im,cx+(a+8)*(1-.62*u)*math.cos(th),cy+(b+8)*(1-.62*u)*math.sin(th),1 if u>.25 else 0)
    blood(im,t);r=.16*ss(t,c['leak']-.02,c['leak']+.4)
    if r>0:leaks(im,t-c['leak'],r,src=SRC)
    return im
# ---------------------------------------------------------------- four stories, one vessel
def bact(im,x,y,a,s=1.,dead=0.):
    dx,dy=5*s*math.cos(a),5*s*math.sin(a);p,q=(int(x-dx),int(y-dy)),(int(x+dx),int(y+dy))
    for w,cc in((int(8*s),(8,26,16)),(int(6*s),(48,148,66) if dead<.5 else (92,96,92)),(max(1,int(2*s)),(170,240,130) if dead<.5 else (170,170,166))):cv2.line(im,p,q,cc,max(1,w))
    if dead<.5:
        for j in range(3):cv2.line(im,(int(x-dx-j),int(y-dy+j*2-2)),(int(x-dx*2-3*math.sin(a+j)),int(y-dy*2+3*math.cos(a*3+j))),(70,170,90),1)
def _wbc():
    a=np.zeros((37,37,3),np.uint8);M.blob(a,18,18,14,14,hx('3a4a7a 6478a8 98aed0 c8d8ea f0f6fc'),(14,16,40))
    for x,y in((13,15),(20,13),(22,21),(14,22)):M.blob(a,x,y,5,5,hx('2a1450 4a2a80 7450b0 a480d8'),(20,8,40))
    return a,a.sum(-1)>0
WB=_wbc();_q=np.random.default_rng(6);BC=[(_q.uniform(0,300),_q.uniform(0,284),_q.uniform(0,6.28)) for _ in range(44)];WC=[(_q.uniform(20,280),_q.uniform(20,270),_q.uniform(0,6.28)) for _ in range(9)]
def infect(t,rate,cure=0.):
    k=T_['infect'];im=k['im'].copy();home(im,t,k['L'],5)
    if cure>0:n=T_['norm']['im'];m=RIM_<cure*1.1-.05;im[m]=n[m]
    for i,(x,y,a) in enumerate(BC):
        d=cl(cure*2.2-i/44*1.1)
        if d>=1:continue
        bact(im,x+7*math.sin(t*1.7+a),y+6*math.cos(t*1.4+a*2),a+.5*math.sin(t*2+i),1-.4*d,d)
    for x,y,a in WC:
        if cure<.75:X,Y=x+12*math.sin(t*.9+a),y+10*math.cos(t*.8+a);h=18;x0,y0=int(X)-h,int(Y)-h;aa,mm=WB;xs=slice(max(0,x0),min(W,x0+37));ys=slice(max(0,y0),min(H,y0+37));q=mm[ys.start-y0:ys.stop-y0,xs.start-x0:xs.stop-x0];im[ys,xs][q]=aa[ys.start-y0:ys.stop-y0,xs.start-x0:xs.stop-x0][q]
    blood(im,t);leaks(im,t,rate,src=k['L'][3:5]+k['L'][:3]);return im
RIM_=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
def cancer(t,rate):
    k=T_['cancer'];im=k['im'].copy();s=1+.012*math.sin(t*3.2);home(im,t,k['L'],2,.6);blood(im,t);leaks(im,t+.3,rate,src=[a for a in k['L'] if a[1]<280][::3])
    r=60+16*math.sin(t*3);d=np.hypot(X_-150,Y_-170);e=(np.abs(d-r-30)<1.2)&(RIM_<.7);im[e]=(255,190,180);return im
_ob=bgd('140a1c 201228 301c38 46284a',5,(150,150,90));ANBG=ramp(np.clip(.34+.10*noise(H,W,24,8)+.34*np.exp(-(((X_-150)/110)**2+((Y_-200)/150)**2)),0,.99),hx('10081a 1c1028 2c1a3a 42284e 5e3a62'),.9).astype(np.uint8)
STRIP=T_['norm']['im'][278:].copy()
def withvessel(im):im[278:]=STRIP;im[276:279]=(20,4,16);return im
def grown(t,g,rate):
    """the isolated gland swells smoothly under the bladder"""
    im=ANBG.copy();i=int(round(cl(g)*8));a,m=AN['grow'][i];s=1.0;x,y=150,142;ms=np.zeros((H,W),bool);put(im,(a*0+np.array([10,4,14],np.uint8)).astype(np.uint8),m,x+5,y+6,s,al=.6);put(im,a,m,x,y,s);withvessel(im);blood(im,t)
    leaks(im,t+.7,rate,src=[(118,206),(150,226),(180,214),(135,232)]);return im
def _road():
    y=Y_;x=X_;n=noise(H,W,30,5);im=ramp(np.clip(.15+.75*np.clip(y/190,0,1)+.05*n,0,.99),hx('2a6aa8 4a90c4 7cb8d8 b4dce4 f4e8c8 fcd8a0'),.95).astype(np.uint8);d=np.hypot(x-70,y-62);im[d<20]=(255,250,220);im[(d>=20)&(d<23)]=(255,232,170)
    return im
ROADB=_road();_pw=700
def _far():
    a=np.zeros((130,_pw,4),np.uint8);r=np.random.default_rng(8);x=0
    while x<_pw:
        w=int(r.integers(16,38));h=int(r.integers(18,88));c=np.array([(110,140,176),(126,152,182),(96,126,166)][int(r.integers(3))]);a[130-h:,x:x+w,:3]=c;a[130-h:,x:x+w,3]=1;a[130-h:,x:x+2,:3]=c+30
        for yy in range(134-h,128,6):a[yy:yy+2,x+4:x+w-3:5,:3]=(190,214,226)
        x+=w+int(r.integers(0,14))
    return a
FAR=_far()
def _palm():
    a=np.zeros((190,130,4),np.uint8);p=bez([(60,190),(66,130),(58,90),(64,52)],20).astype(np.int32)
    for w,c in((11,(40,20,16)),(8,(140,92,58)),(3,(190,138,92))):cv2.polylines(a,[p],False,(*c,1),w)
    for i in range(20,186,7):cv2.line(a,(56,i),(70,i-2),(84,50,34,1),1) if a[i,63,3] else None
    for j,an in enumerate(np.linspace(-2.9,-.25,9)):
        q=bez([(64,52),(64+34*math.cos(an),52+44*math.sin(an)),(64+62*math.cos(an),58+34*math.sin(an)+18)],16)
        for i in range(2,16):
            L=16*math.sin(math.pi*i/17)+3
            for s in(-1,1):cv2.line(a,tuple(int(k) for k in q[i]),(int(q[i][0]+s*L*.35+4*math.cos(an)),int(q[i][1]+L)),((22,84,46) if (i+j)%3 else (54,140,70))+(1,),2)
        cv2.polylines(a,[q.astype(np.int32)],False,(16,60,36,1),2)
    return a
PALM=_palm()
def pasteA(im,a,x,y):
    h,w=a.shape[:2];x,y=int(x),int(y);x0,y0,x1,y1=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1>x0 and y1>y0:q=a[y0-y:y1-y,x0-x:x1-x];k=q[...,3]>0;im[y0:y1,x0:x1][k]=q[...,:3][k]
def biking(t,rate,drip=True):
    im=ROADB.copy();s=t*150
    x=int(s*.12)%_pw;f=np.concatenate([FAR,FAR],1)[:,x:x+W];pasteA(im,f,0,58)
    im[186:214]=ramp(np.clip(.5+.25*np.sin(X_*.4+Y_*2.2+t*5)[186:214]+.1*noise(H,W,3,2)[186:214],0,.99),hx('1a6a90 2a8cac 50b0c4 8cd4d8'),.8);im[214:218]=(236,226,200)
    for i in range(3):pasteA(im,PALM,((i*170-s*.55)%510)-140,44)
    g=ramp(np.clip(.52+.07*noise(H,W,2,4)[218:285]-.004*(Y_[218:285]-218),0,.99),hx('5a3a44 805660 a67a78 c8a090 e4c8ac'),.8);im[218:285]=g;im[232:235]=(250,236,204)
    for i in range(6):X=int((i*64-s)%384)-60;cv2.line(im,(max(0,X),262),(max(0,X+34),262),(250,236,204),3)
    d=RIDE[int(t*13)%12];y=250-(int(t*13)%12 in(2,3,8,9));cv2.ellipse(im,(132,264),(88,6),0,0,360,(70,44,56),-1);put(im,d['im'],d['m'],132,y-78,.62)
    for i in range(7):
        y_=70+i*24+(i*37)%11;X=int((i*83-t*420)%360)-30;cv2.line(im,(X,y_),(X+22,y_),(255,255,246),1)
    withvessel(im)
    # the gland itself, isolated, in a round window
    cx,cy,r=225,122,36;pr=1+.05*max(0,math.sin(t*13*2*math.pi/6));a,m=AN['grow'][0];L=ANBG.copy();put(L,a,m,cx+18,cy-26,.62*pr);D=np.hypot(X_-cx,Y_-cy);im[D<r+4]=(14,10,20);im[D<r+2.5]=(255,226,150);k=D<r;im[k]=L[k]
    cv2.line(im,(198,142),(112,166),(14,10,20),3);cv2.line(im,(198,142),(112,166),(255,226,150),1);cv2.circle(im,(112,166),3,(255,226,150),-1)
    blood(im,t);leaks(im,t+.45,rate,src=[(226,156),(234,158),(230,154)]);return im
def lvl(t):
    """the same rise four times"""
    c=C
    if t<c['num']:return .06
    if t<c['what']:return lp(.06,HI,ss(t,c['num'],c['num']+.35))
    for a,b in(('canc','inf'),('inf','big'),('big','bike'),('bike','four')):
        if c[a]<=t<c[b]:return lp(.30,HI,ss(t,c[a]+.25,c[a]+.95 if a!='big' else c['grow']+.45))
    return HI+.008*math.sin(t*7)
def story(k,t,rate=.62):
    c=C
    if k=='canc':return cancer(t,rate)
    if k=='inf':return infect(t,rate)
    if k=='big':return grown(t,ss(t,c['grow']-.75,c['grow']+.55),rate)
    return biking(t,rate)
NAMES=[('canc','CANCER',(236,92,120)),('inf','INFECTION',(240,120,70)),('big','BIG GLAND',(240,170,60)),('bike','BIKE RIDE',(70,170,220))]
CROPS=dict(canc=(85,90),inf=(85,84),big=(88,130),bike=(150,82))
def _qm():
    s=np.zeros((26,18,3),np.uint8);txt(s,(9,13),'?',VT(32),(255,255,255),'mm');return cv2.resize((s[...,0]>0).astype(np.uint8),None,fx=2,fy=2,interpolation=0)
QM=_qm()
def qmark(v,x,y):
    h,w=QM.shape;m=np.zeros(v.shape[:2],np.uint8);m[y-h//2:y-h//2+h,x-w//2:x-w//2+w]=QM;o=cv2.dilate(m,np.ones((5,5)))>0;v[o]=(20,12,24);v[m>0]=(255,232,140)
def tiles(t):
    """four doors, one vessel"""
    c=C;v=np.zeros((VH,VW,3),np.uint8);v[:]=ANBG[20:500,15:285];S_=T_['norm']['im'].copy();blood(S_,t);leaks(S_,t,.85,srcy=286,n=64);v[288:]=S_[278:278+VH-288,15:285];v[286:289]=(20,4,16)
    for i,(k,n,col) in enumerate(NAMES):
        q=ss(t,c['four']-.02+i*.06,c['four']+.16+i*.06)
        if q<=0:continue
        x,y=(10 if i%2==0 else 139),(66 if i<2 else 178);w,h=121,106;im=story(k,t,.7);cx,cy=CROPS[k];s=im[cy:cy+h,cx:cx+w];hh=max(2,int(h*q));y0=y+(h-hh)//2;v[y0-2:y0+hh+2,x-2:x+w+2]=(12,8,16);v[y0:y0+hh,x:x+w]=s[(h-hh)//2:(h-hh)//2+hh]
        if q>=1:
            v[y:y+2,x:x+w]=col;b=v[y+h-20:y+h,x:x+w];b[:]=(14,10,20);b[:2]=col;txt(v,(x+w//2,y+h-8),n,VT(32),(255,244,222),'mm')
    for i in range(34):                                      # everything drains the same way
        u=(t*1.1+i*.137)%1;x=[70,200,132,138][i%4]+8*math.sin(i*3);bead(v,x,lp(290,302,u),1) if i%4<2 else None
    return v
# ---------------------------------------------------------------- the man, the cut-away
_mb=ramp(np.clip(.36+.09*noise(H,W,26,3)+.25*np.exp(-((X_-60)**2+(Y_-110)**2)/14000)-.12*(np.abs((X_%64)-32)<1.2),0,.99),hx('1a1410 30241c 4c3a2c 6c543e 907454 b49872'),.9).astype(np.uint8)
def face(t):
    c=C;q=ss(t,c['sure']-.1,c['sure']+.35);bl=.08 if (t%2.3)<.10 or .30<t-c['sure']<.40 else 1.
    a=MAN.draw(open=(bl*lp(1,1.12,q),)*2,gaze=(-1.2*(1-q)+.8*math.sin(t*3)*q,-2.*(1-q)),brow=(.35*q,.35*q),worry=lp(.45,1.,q));m=MAN.m;im=_mb.copy();h,w=m.shape;cx=(w-W)//2;y0=int(8+1.2*math.sin(t*3.1));s=slice(0,min(H-y0,h));aa=a[s,cx:cx+W];mm=m[s,cx:cx+W];sh=np.roll(mm,9,1);p=im[y0:y0+aa.shape[0]];p[sh]=(p[sh]*.6).astype(np.uint8);p[mm]=aa[mm];return im
def _slab():
    """soft tissue block the organs sit in: a clean cut-away, no body around it"""
    im=ramp(np.clip(.30+.11*noise(H,W,24,8)+.42*np.exp(-(((X_-140)/120)**2+((Y_-250)/170)**2)),0,.99),hx('0c0e20 141a32 20294a 2e3a62 44527e'),.9).astype(np.uint8);b=AN['bone'];put(im,b['im'],b['m'],150,260,al=.94,tint=((30,40,74),.30));return im
SLAB=_slab();PCX,PCY=AN['pc'];BLX,BLY=AN['bl']
def cutaway(t,glow=0.):
    im=SLAB.copy();o=AN['org'];put(im,(o['im']*0+np.array([8,8,22],np.uint8)).astype(np.uint8),o['m'],155,267,al=.7);put(im,o['im'],o['m'],150,260)
    if glow>0:
        d=np.hypot(X_-PCX,Y_-PCY)
        for j in range(2):u=(t*1.3+j*.5)%1;e=(np.abs(d-24-26*u)<1.1)&(RIM_<glow*(1.1-u));im[e]=(255,214,120)
    return im
def close(t,kind,q=1.,sheen=None):
    im=ANBG.copy();dy=math.sin(t*2)*1.2
    a,b=AN['norm'],AN[kind];put(im,(a['im']*0+np.array([10,4,14],np.uint8)).astype(np.uint8),a['m'],157,268+dy,al=.6)
    if q<1 or kind=='norm':put(im,a['im'],a['m'],150,260+dy)
    if kind!='norm':put(im,b['im'],b['m'],150,260+dy,al=q)
    if sheen is not None and 0<sheen<1:
        o=a;g=o['pid']==o['names'].index('pro');g=np.roll(g,int(round(dy)),0);u=(X_+Y_*.6);x=lp(120,420,sheen);k=g&(np.abs(u-x)<13)&(RIM_<.75);im[k]=np.minimum(255,im[k].astype(int)+[70,70,60]).astype(np.uint8);k=g&(np.abs(u-x-20)<4)&(RIM_<.6);im[k]=np.minimum(255,im[k].astype(int)+60).astype(np.uint8)
    return im
def needle(v,x,y,an,L=250,w=1.):
    """biopsy needle; tip at x,y; an = direction it points to (deg)"""
    a=math.radians(an);u=np.array([math.cos(a),math.sin(a)]);n=np.array([-u[1],u[0]]);T0=np.array([x,y],float);P=lambda d,s:(T0-u*d+n*s)
    def poly(d0,d1,s0,s1,c,ol=(16,16,28)):
        q=np.array([P(d0,-s0),P(d1,-s1),P(d1,s1),P(d0,s0)]).round().astype(np.int32);cv2.fillPoly(v,[q],c);cv2.polylines(v,[q],True,ol,1)
    poly(0,7,0,2.4*w,(236,242,248));poly(7,L*.42,2.4*w,2.4*w,(170,184,202));cv2.line(v,tuple(P(8,-1).astype(int)),tuple(P(L*.42,-1).astype(int)),(250,252,255),1)
    poly(L*.42,L*.48,6*w,8*w,(120,134,156));poly(L*.48,L,13*w,13*w,(232,224,204));q=np.array([P(L*.48,-11*w),P(L,-11*w),P(L,-6*w),P(L*.48,-6*w)]).round().astype(np.int32);cv2.fillPoly(v,[q],(255,252,240))
    for d in(.58,.66,.74):poly(L*d,L*(d+.03),15*w,15*w,(206,54,58))
# ---------------------------------------------------------------- waiting
def calclose(t):
    c=C;q=t-c['weeks'];u=max(0,q-.10)/.185;i=int(u);f=u-i;z=keys(t,[(c['weeks'],(1.12,)),(c['two'],(1.24,))])[0];v,p=viewf(DK['cbg'],150,232,z)
    n=min(35,int((f if i<5 else 1)*35));i=min(i,5);flip(v,p,DK['cq'],i,(f if i<5 else 0),35);return v
_wal=ramp(np.clip(.52+.05*noise(H,W,2,3)+.08*noise(H,W,30,9)-.0007*(Y_-120)+.16*np.exp(-(((X_-80)/110)**2+((Y_-110)/120)**2)),0,.99),hx('1c2a34 2c4350 42606c 62858c 8caaaa bccfc6'),.8).astype(np.uint8)
def _wall():
    im=_wal.copy();k=(Y_>404);im[k]=ramp(np.clip(.5+.07*noise(H,W,3,2)-.12*((Y_-404)/110)+.10*np.sin(X_/3.+2*noise(H,W,16,3)),0,.99),hx('2a1a18 4a2e26 6e4838 946850 b88c6c'),.8)[k];im[396:404]=(224,214,196);im[402:404]=(60,48,46)
    d=RIDE[12];A=np.float32([[.92,0,150-150*.92+14],[0,.92,262-260*.92+38]]);s=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[s]=(im[s]*.6).astype(np.uint8);put(im,d['im'],d['m'],150,292,.92);return im
WALL=_wall()
def parked(t):
    c=C;q=t-c['two'];im=WALL;v,p=viewf(im,150,250,1.13+.04*q);xs=[k for k,a in((15,.14),(16,.34)) if q>a];s=.62;w,h=240*.80,186*.80;x,y=VW/2-w/2,34;qd=np.array([(x,y),(x+w,y),(x+w,y+h),(x,y+h)]);shadowq(v,qd,5,7,.55);warp(v,page(1,0,xs),qd,edge=(20,14,20))
    for i in range(7):X=int(x+16+i*(w-32)/6);cv2.ellipse(v,(X,int(y)),(3,6),0,0,360,(40,34,40),3);cv2.ellipse(v,(X,int(y)),(3,6),0,0,360,(226,196,110),1)
    for k,a in((15,.14),(16,.34)):
        if a<=q<a+.16:cx,cy=x+(12+(k%7)*31+14)*.8,y+(44+(k//7)*27+12)*.8;cv2.circle(v,(int(cx),int(cy)),int(10+90*(q-a)),(255,230,150),2)
    return v
def tube(v,cx,y0,y1,lv,t,hot,w=50):
    """a blood tube, gold beads inside = the number"""
    x0,x1=int(cx-w//2),int(cx+w//2);h=y1-y0;yy,xx=np.mgrid[0:VH,0:VW];b=y1-w//2;ins=((yy>=y0)&(yy<=b)&(np.abs(xx-cx)<w/2))|((np.hypot(xx-cx,yy-b)<w/2)&(yy>b));o=cv2.dilate(ins.astype(np.uint8),np.ones((5,5)))>0;v[o]=(10,8,16);u=(xx-cx)/(w/2);g=.52-.32*u-.25*np.abs(u)**3+.55*np.exp(-((u+.55)/.13)**2)
    a=ramp(np.clip(g*.8,0,.99),hx('2a3a4c 4a6076 7a94aa b0c6d4 e2eef4'),.7);v[ins]=a[ins];top=y0+26;k=ins&(yy>top);a=ramp(np.clip(g,0,.99),hx('2a040c 560a18 8a1420 b82c30 e06050 fcb0a0'),.7);v[k]=a[k];v[(yy>=top)&(yy<top+2)&ins]=(250,130,110)
    r=np.random.default_rng(5);Y=y1-(y1-top)*lv
    for i in range(110):
        x,q=cx+r.uniform(-.76,.76)*w/2,r.uniform(0,1);y=y1-10-(y1-top-14)*q
        if q<lv and (y<b or math.hypot(x-cx,y-b)<w/2-6):bead(v,x+math.sin(t*2+i),y+1.5*math.sin(t*2.4+i*2),1)
    if x0<6 or x1>VW-6:return
    cp=ramp(np.clip(g[max(0,y0-24):y0+8]*.9,0,.99),hx('3a2008 7a4a10 b87c20 e8b040 ffe08c'),.7);q=v[max(0,y0-24):y0+8,x0-5:x1+5];q[:]=cp[:,x0-5:x1+5];q[:2]=q[-2:]=(20,10,8);q[:,:2]=q[:,-2:]=(20,10,8);q[:,6::7]=(q[:,6::7]*.75).astype(np.uint8)
def again(t):
    """same blood test, second time: two ways it can go"""
    c=C;q=t-c['then'];v=np.zeros((VH,VW,3),np.uint8);L_=ramp(np.clip(.42+.10*noise(H,W,24,3)+.3*np.exp(-(((X_-80)/70)**2+((Y_-200)/130)**2)),0,.99),hx('06201e 0c3430 144e46 206e60 3a9480'),.9);R_=ramp(np.clip(.42+.10*noise(H,W,24,4)+.3*np.exp(-(((X_-215)/70)**2+((Y_-200)/130)**2)),0,.99),hx('220610 400c1a 641626 8c2634 b84848'),.9);sp=int(lp(135,34,ss(t,c['still']-.05,c['still']+.20)));sp=max(sp,0)
    v[:]=R_[20:500,15:285];v[:,:sp]=L_[20:500,15:15+sp];y0,y1=74,340;ly=int(lp(y1,y0+26,LINE));lv=lp(HI+.06,.24,ss(t,c['then']+.30,c['then']+.72));k=ss(t,c['still']-.05,c['still']+.20)
    a=int(lp(-90,0,ss(q,0,.18)));tube(v,int(lp(68,-40,k)),y0+a if a==0 else y0,y1,lv,t,False);tube(v,int(lp(202,152,k)),y0,y1,HI+.06+.01*math.sin(t*8),t,True)
    for x in range(0,VW,12):v[ly-1:ly+1,x:x+7]=(255,244,214)
    v[:,max(0,sp-1):sp+1]=(12,8,14)
    if q>.62 and k<.2:txt(v,(68,46-8),'NORMAL',VT(32),(150,250,210),'mm');txt(v,(202,46-8),'HIGH',VT(32),(255,170,160),'mm')
    if k>.5 and int(t*7)%2:edge(v,(214,40,54))
    return v
# ---------------------------------------------------------------- urologist, scanner, picture
def door(t):
    c=C;q=cl((t-c['uro'])/(c['mri']-c['uro']-.05));im=WALK[int(q*15.99)].copy();P=np.array(PLQ);v,p=viewf(im,*keys(t,[(c['uro'],(130,236,1.12)),(c['mri'],(136,240,1.15))])[0:3]);
    x0,y0=p(*P[0]);x1,y1=p(*P[2]);s=np.zeros((22,120,3),np.uint8);txt(s,(60,11),'UROLOGIST',VT(32),(255,255,255),'mm');k=s.sum(-1)>0;pl=np.zeros((22,120,3),np.uint8);pl[k]=(64,30,14);h=(x1-x0)*.93
    X=(x0+x1)/2;Y=(y0+y1)/2;w=120*(h/120);hh=22*(h/120);sl=(p(*P[1])[1]-p(*P[0])[1])/2*.93
    nm=man_mask(im);warp2=np.array([(X-w/2,Y-hh/2-sl),(X+w/2,Y-hh/2+sl),(X+w/2,Y+hh/2+sl),(X-w/2,Y+hh/2-sl)]);b=v.copy();kk=warp(b,pl,warp2,k);gold=(b!=v).any(-1)&(v[...,0]>v[...,2].astype(int)+55)&(v[...,0]>95);v[gold]=b[gold];return v
def man_mask(im):return None
PLQ=[(16,142),(144,146),(143,183),(16,180)]
def scanroom(t):
    c=C;q=cl((t-c['mri'])/(c['pic']-c['mri']));im=MRI[int(round(ss(q,0,.8)*8))].copy();cx,cy=145,241
    for j in range(3):a=t*6+j*2.09;x,y=cx+76*math.cos(a),cy+84*math.sin(a);cv2.circle(im,(int(x),int(y)),4,(220,255,255),-1);cv2.circle(im,(int(x),int(y)),7,(90,210,240),1)
    return im
def _mrimg():
    """painted axial slice through the prostate, bright-fluid look: front at the top, rectum behind"""
    n=noise(H,W,1.3,3);n2=noise(H,W,6,4);n3=noise(H,W,18,5);g=np.zeros((H,W));cx,cy=150.,232.;x,y=X_-cx,Y_-cy;E=lambda a,b,rx,ry,p=2.:(np.abs((x-a)/rx)**p+np.abs((y-b)/ry)**p)**(1/p)
    body=E(0,4,146,122,2.5);g=np.where(body<1,.74+.05*n2,0);k=body<.86-.02*n3;g=np.where(k,.40+.10*n2,g);g=np.where(np.abs(body-.86+.02*n3)<.012,.16,g)
    for s in(-1,1):
        d=E(s*92,-16,27,27);g=np.where(d<1.22,.12,g);g=np.where(d<1.08,.62+.05*n2,g)                                   # hip bones
        d=E(s*62,8,15,46,2.6);g=np.where(d+.05*n3<1,.20+.05*n2,g);d=E(s*40,-52,34,13);g=np.where(d<1.12,.08,g);g=np.where(d<.92,.50+.05*n2,g)   # inner wall muscle, pubic bones
        d=E(s*72,84,58,24,2.4);g=np.where(d+.04*n3<1,.22+.07*np.sin((x*s-y)*.35),g)                                       # buttock muscle
    d=E(0,-50,6,14);g=np.where(d<1,.18,g);d=E(0,2,48,38,2.3);g=np.where(d<1.12,.66+.06*n2,g)
    P=E(0,4,40,31,2.3);g=np.where(P<1.05,.06,g);g=np.where(P<1,.84+.04*n2,g);T=E(0,-4,30,22,2.2);w=np.sin(np.hypot(x-10,y+4)*.9+2*n2)*.10;g=np.where(T<1.05,.10,g);g=np.where(T<1,.38+w+.08*n2,g);g=np.where(E(0,2,4,5)<1,.80,g)
    R=E(0,54,20,17);g=np.where(R<1.18,.30,g);g=np.where(R<1,.60,g);g=np.where(E(1,53,13,10)+.05*n3<1,.05,g)
    L=E(-23,19,8.2,6.2)+.05*n2;g=np.where(L<1,.13,g);g=np.clip(g+.045*n,0,.99);im=ramp(g,hx('04060a 10151c 222a34 3a444e 566270 78848e 9ca8ae c4ccce eaf0ee'),.9).astype(np.uint8);return im
MRIM=_mrimg();LES=(150-23,232+19)
def picture(t):
    c=C;q=t-c['pic'];im=(MRIM*np.array([.16,.26,.36])).astype(np.uint8);yy=int(lp(150,H,ss(q,-.08,.36)));im[:yy]=MRIM[:yy]
    if yy<400:im[yy-3:yy]=(170,240,255)
    return im
LINEUP=(math.cos(math.radians(-116)),math.sin(math.radians(-116)))
def lineup(t):
    """the target is lit first, only then does the needle come in along the line"""
    c=C;q=t-c['need'];im=close(t,'norm');v,p=viewf(im,*keys(t,[(c['need'],(168,292,1.14)),(c['hard'],(172,300,1.34))])[0:3]);T0=(180,298)
    x,y=p(*T0);k=np.zeros((VH,VW),np.uint8);g=v.astype(float)@np.array([.3,.59,.11]);v[:]=np.clip(np.stack([g*.55,g*.75,g*.95],-1)+v*.28,0,255).astype(np.uint8);an=-94.;u=np.array([math.cos(math.radians(an)),math.sin(math.radians(an))]);far=np.array([x,y])-u*260
    for i in range(0,26):
        a=np.array([x,y])-u*(i*10+14);b=a-u*5;cv2.line(v,tuple(a.astype(int)),tuple(b.astype(int)),(120,250,220),1)
    d=lp(250,10,ss(q,.16,.58));needle(v,x-u[0]*d,y-u[1]*d,an,230);r=9+2*math.sin(t*9);cv2.circle(v,(int(x),int(y)),6,(255,240,150),-1);cv2.circle(v,(int(x),int(y)),6,(120,40,30),1)
    for rr,cc in((r+6,(20,30,40)),(r+5,(120,250,220))):cv2.circle(v,(int(x),int(y)),int(rr),cc,1)
    for a in range(4):e=a*math.pi/2;cv2.line(v,(int(x+(r+3)*math.cos(e)),int(y+(r+3)*math.sin(e))),(int(x+(r+11)*math.cos(e)),int(y+(r+11)*math.sin(e))),(120,250,220),2)
    return v
def tick(v,x,y,q,c=(60,226,160)):
    if q<=0:return
    P=np.array([(x,y+8),(x+9,y+18),(x+27,y-6)],np.int32)
    for w,cc in((9,(8,20,22)),(5,c)):
        cv2.line(v,tuple(int(a) for a in P[0]),tuple(int(a) for a in P[1]),cc,w)
        if q>.5:cv2.line(v,tuple(int(a) for a in P[1]),tuple(int(a) for a in P[2]),cc,w)
# ---------------------------------------------------------------- the film
def frame(t):
    c=C
    if t<c['man']:
        v,p=hook(t);LB(v,t,.02,c['why']-.06,'PROSTATE TEST','CAME BACK HIGH',None,RED);LB(v,t,c['why'],c['man']-.04,'WHY A CALENDAR','AND NOT A NEEDLE?',None,GOLD)
    elif t<c['come']:
        q=(t-c['man'])/(c['come']-c['man']);v,p=viewf(face(t),150,lp(206,196,q),lp(1.14,1.42,q));LB(v,t,c['man'],c['sure']-.03,"HE'S 61",'',None,BLU);LB(v,t,c['sure'],c['come']-.03,"HE'S SURE","IT'S CANCER",None,RED)
    elif t<c['cells']:
        q=t-c['come'];z=keys(t,[(c['come'],(1.12,)),(c['come']+.42,(1.7,)),(c['cells'],(5.6,))])[0];w=ss(t,c['come'],c['come']+.5);im=cutaway(t,1);v,p=viewf(im,lp(140,PCX,w),lp(250,PCY,w),z)
        if q<.62:
            for s,(x,y),(a,b) in(('BLADDER',(BLX,BLY),(24,60)),('PROSTATE',(PCX,PCY),(150,330))):
                X,Y=p(x,y);w_=len(s)*13+12;cv2.line(v,(int(X),int(Y)),(a+w_//2,b+11),(255,244,214),1);v[b-1:b+24,a-1:a+w_+1]=(10,10,18);v[b:b+23,a:a+w_]=(30,34,58);txt(v,(a+w_//2,b+12),s,VT(32),(255,236,190),'mm')
        LB(v,t,c['come'],c['cells']-.04,'COME INTO','THE GLAND',None,GOLD)
    elif t<c['what']:
        cx,cy,z=keys(t,[(c['cells'],(160,92,2.5)),(c['cells']+1.2,(158,100,1.9)),(c['most'],(150,130,1.45)),(c['leak'],(150,170,1.3)),(c['leak']+.5,(150,262,1.55)),(c['num']+.2,(150,262,1.32)),(c['what'],(150,250,1.18))]);v,p=viewf(inside(t),cx,cy,z);hud(v,t,lvl(t),al=ss(t,c['num']-.10,c['num']+.10))
        LB(v,t,c['cells'],c['most']-.04,'ITS CELLS MAKE','A PROTEIN: PSA',None,GOLD);LB(v,t,c['most'],c['leak']-.04,'MOST OF IT','STAYS HOME',None,GOLD);LB(v,t,c['leak'],c['num']-.03,'A LITTLE SEEPS','INTO THE BLOOD',None,RED);LB(v,t,c['num'],c['what']-.03,"THAT'S",'THE NUMBER',None,GOLD)
    elif t<c['canc']:
        im=inside(t);leaks(im,t-c['leak'],.16+.3*ss(t,c['what'],c['canc']),src=SRC);v,p=viewf(im,*keys(t,[(c['what'],(150,250,1.18)),(c['canc'],(150,268,1.42))])[0:3]);hud(v,t,HI);LB(v,t,c['what'],c['canc']-.03,'WHAT MAKES','MORE OF IT SEEP?',None,RED)
    elif t<c['four']:
        for i,(k,n,col) in enumerate(NAMES):
            e=c[NAMES[i+1][0]] if i<3 else c['four']
            if t<e:break
        q=(t-c[k])/(e-c[k]);im=story(k,t,.15+.65*ss(t,c[k]+.1,c[k]+.9));v,p=viewf(im,150,lp(214,222,q) if k!='bike' else 218,lp(1.12,1.22 if k!='bike' else 1.10,q));hud(v,t,lvl(t))
        s={'canc':('1. CANCER',''),'inf':('2. AN INFECTION',''),'big':('3. A GLAND','GROWN BIG'),'bike':('4. A LONG','BIKE RIDE')}[k];s={'canc':('CANCER CAN',''),'inf':('SO CAN','AN INFECTION'),'big':('SO CAN A GLAND','GROWN BIG'),'bike':("YESTERDAY'S",'LONG BIKE RIDE')}[k];LB(v,t,c[k],e-.03,*s,None,col)
    elif t<c['mild']:
        v=tiles(t);hud(v,t,HI+.01*math.sin(t*9))
        if t>=c['cant']:
            q=t-c['cant']
            for i in range(4):x,y=(10 if i%2==0 else 139),(66 if i<2 else 178);k=int(q*9)%4==i;cv2.rectangle(v,(x-2,y-2),(x+122,y+107),(255,236,150) if k else (12,8,16),2);qmark(v,x+60,y+42) if (k or q>.8) else None
        LB(v,t,c['four'],c['one']-.03,'FOUR DIFFERENT','STORIES',None,GOLD);LB(v,t,c['one'],c['cant']-.03,'ONE NUMBER','',None,RED);LB(v,t,c['cant'],c['mild']-.03,"THE TEST CAN'T",'TELL YOU WHICH',None,RED)
    elif t<c['treat']:
        sh=(t-c['smooth']-.25)/.75;cx,cy,z=keys(t,[(c['mild'],(150,236,1.12)),(c['smooth'],(150,250,1.2)),(c['smooth']+.5,(150,262,1.5)),(c['dont'],(152,262,1.5)),(c['dont']+.3,(150,246,1.14)),(c['treat'],(150,246,1.18))]);v,p=viewf(close(t,'norm',sheen=sh),cx,cy,z);hud(v,t,HI)
        if t<c['smooth']:
            X=12+58+int(176*HI);k=int(4*math.sin(t*12));cv2.fillPoly(v,[np.array([(X,64+k),(X-8,78+k),(X+8,78+k)],np.int32)],(255,236,150));cv2.polylines(v,[np.array([(X,64+k),(X-8,78+k),(X+8,78+k)],np.int32)],True,(20,12,20),1)
        if c['smooth']+.55<t<c['dont']:x,y=p(168,300);tick(v,int(x)-10,int(y),(t-c['smooth']-.55)/.2)
        if t>=c['dont']:
            q=t-c['dont'];d=lp(210,6,ss(q,-.05,.32))+lp(0,260,ss(q,.95,1.28));x,y=p(208,286);a=math.radians(-160);needle(v,x-math.cos(a)*d*.8,y-math.sin(a)*d*.8,-160,210)
            if q>.12:b=card(v,q-.12,'BIOPSY','NOW',72);cross(v,q-.62,*b)
        LB(v,t,c['mild'],c['smooth']-.03,'ONLY MILDLY','RAISED',None,GOLD);LB(v,t,c['smooth'],c['dont']-.03,'AND THE GLAND','FEELS SMOOTH',None,GRN);LB(v,t,c['dont'],c['treat']-.03,"DON'T START",'WITH A NEEDLE',None,RED)
    elif t<c['weeks']:
        q=(t-c['treat']);cu=ss(q,.30,1.45);im=infect(t,.55*(1-cu)+.08,cu)
        for i in range(30):
            u=(q*1.3-(i%10)*.06-.05);
            if 0<u<1.4:x=(i*47)%300;y=lp(-20,60+(i*61)%230,ss(u,0,.7));al=u<1.2;(cv2.rectangle(im,(int(x)-5,int(y)-3),(int(x)+5,int(y)+3),(6,40,52),-1),cv2.rectangle(im,(int(x)-4,int(y)-2),(int(x),int(y)+2),(240,250,252),-1),cv2.rectangle(im,(int(x),int(y)-2),(int(x)+4,int(y)+2),(40,200,210),-1)) if al else None
        v,p=viewf(im,150,200,1.16+.08*q);hud(v,t,HI);LB(v,t,c['treat'],c['weeks']-.03,'TREAT INFECTION','IF HE HAS ONE',None,GRN)
    elif t<c['two']:v=calclose(t);LB(v,t,c['weeks'],c['two']-.03,'GIVE IT WEEKS','TO SETTLE',None,GOLD)
    elif t<c['then']:v=parked(t);LB(v,t,c['two'],c['then']-.03,'TWO DAYS','OFF THE BIKE',None,BLU)
    elif t<c['uro']:v=again(t);LB(v,t,c['then'],c['still']-.03,'THEN','TEST AGAIN',None,GOLD);LB(v,t,c['still'],c['uro']-.03,'STILL HIGH?','',None,RED)
    elif t<c['mri']:v=door(t);LB(v,t,c['uro'],c['mri']-.03,'NOW HE SEES','THE UROLOGIST',None,GRN)
    elif t<c['pic']:v,p=viewf(scanroom(t),*keys(t,[(c['mri'],(150,250,1.12)),(c['pic'],(148,246,1.4))])[0:3]);LB(v,t,c['mri'],c['pic']-.03,'THE MRI','COMES FIRST',None,BLU)
    elif t<c['need']:
        q=t-c['pic'];v,p=viewf(picture(t),*keys(t,[(c['pic'],(150,236,1.12)),(c['pic']+.35,(148,238,1.2)),(c['need'],(136,246,1.9))])[0:3])
        if q>.40:
            x,y=p(*LES);r=11*(VW/270)*1.5+3*math.sin(t*10)+60*(1-ss(q,.40,.62))
            for w,cc in((4,(20,10,14)),(2,(255,214,90))):cv2.circle(v,(int(x),int(y)),int(r),cc,w)
        LB(v,t,c['pic'],c['need']-.03,'THE PICTURE','SHOWS THE SPOT',None,GOLD)
    elif t<c['hard']:v=lineup(t);LB(v,t,c['need'],c['hard']-.03,'NOW THE NEEDLE','KNOWS WHERE TO GO',None,GRN,28)
    elif t<c['last']:
        q=ss(t,c['hard']+.05,c['hard']+.40);cx,cy,z=keys(t,[(c['hard'],(150,250,1.16)),(c['refer'],(150,276,1.62)),(c['last'],(150,268,1.40))]);dx,dy=shake(t-c['refer'],6);v,p=viewf(close(t,'lump',q),cx+dx/z,cy+dy/z,z)
        for i,(x,y) in enumerate(((112,262),(176,270),(140,312),(192,300))):
            u=(t*1.5+i*.23)%1
            if q>.8:X,Y=p(x,y);cv2.circle(v,(int(X),int(Y)),int(5+16*u),(255,120,100) if u<.7 else (160,50,60),1)
        if t>=c['refer']:edge(v,(224,40,54)) if int(t*8)%3 else None
        LB(v,t,c['hard'],c['refer']-.03,'A HARD,','LUMPY GLAND?',None,RED);LB(v,t,c['refer'],c['last']-.03,'REFER HIM NOW','',None,RED)
    else:
        q=t-c['last'];s2=ss(t,c['ask']+.02,c['ask']+.24);out=ss(t,LOOP,DUR-.02);cx,cy,z=keys(t,[(c['last'],(110,284,1.62)),(c['ask'],(106,284,1.74)),(LOOP,(110,290,1.70)),(DUR,(98,292,1.92))]);dx,dy=shake(t-c['ask']-.22,6)
        if out>0:                                             # both papers leave: the desk is ready for the first one again
            v,p=desk(t,cx,cy,z,(1-out,HI),(1-out,-1),0,1-out,0)
        else:v,p=desk(t,cx+dx/z,cy+dy/z,z,(1,HI),(s2,-1) if t>c['ask'] else None,0,1.,1)
        if .18<q<c['ask']-c['last']:
            x,y=p(206,170);k=ss(q,.75,.95)
        LB(v,t,c['last'],c['ask']-.03,'ONE HIGH NUMBER','IS A QUESTION',None,GOLD);LB(v,t,c['ask'],DUR-.10,'ASK IT TWICE','',None,GRN)
    return cuts(v,t,c,['man','come','cells','canc','inf','big','bike','four','mild','treat','weeks','two','then','uro','mri','pic','need','hard','last'])
if __name__=='__main__':main(NM,frame,DUR,sys.argv)
