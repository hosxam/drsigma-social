"""The womb is empty and the hormone climbs: a few placenta cells stayed behind, and the number counts their heads."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/headcount']
from kit import *
import kit
from facepe import paint
AD='/home/claude/px/vid/headcount/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
CE,VE,WO,BG_,SC,WA,FA,SE,GL,BB=[_l(n) for n in('cell','ves','womb','bag','scan','wall','face','seat','glass','baby')]
C,DUR=cues('headcount',dict(womb=('the womb is',0,-.06),why=('so why',0,-.08),never=('it was never',0,-.08),nobaby=('no baby',0,-.10),just=('just placenta',0,-.06),wild=('growing wild',0,-.08),bunch=('like a bunch',0,-.02),mole=('a mole',0,-.06),two=('two months',0,-.10),rem=('removed',0,-.10),now=('now placenta',0,-.10),inv=('built to',0,0),dig=('they dig',0,-.08),find=('and find',0,-.06),norm=('normally they',0,-.10),stop=('to stop',0,0),after=('after a mole',0,-.10),stay=('can stay',0,-.06),may=('they may not',0,-.08),see=('you may not',0,-.10),each=('but each',0,-.10),so=('so that number',0,-.08),head=('a head',0,-.02),fall=('falling',0,-.08),dying=('theyre dying',0,0),stuck=('stuck for',0,-.04),climb=('or climbing',0,-.02),grow=('theyre growing',0,-.02),left=('just leftovers',0,-.10),no=('no',1,-.02),reach=('these cells',0,-.10),lungs=('the lungs',0,0),liver=('liver',0,-.04),brain=('brain',0,-.04),test=('so test',0,-.10),look=('then look',0,-.10),gtn=('its called',0,-.10),low=('at low',0,-.08),one=('one chemotherapy',0,-.06),start=('start',0,0),kids=('and she can',0,-.10),keep=('after a mole',1,-.10),count=('keep counting',0,0),empty=('an empty',0,-.10),isnt=('isnt the',0,-.03),num=('a number',0,-.08)),1.45)
c=C;LOOP=DUR-.42;BM=np.tile(B8+.5,(66,38))[:H,:W];_X,_Y=X_,Y_;MINT=(70,214,170);VIO=(168,112,240);AMB=(255,190,64);RN=np.random.default_rng(11).random((120,4))
OLV=hx('0e0c08 1a170c 2a2611 3d3718 524a20 6b602b');BG=bgd('0e0c08 1a170c 2a2611 3d3718 524a20 6b602b',5,(150,230,120))
def sp(im,s,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BM[y0+b:y0+d,x0+a:x0+e]<al)
    T[k]=q[...,:3][k]
rsz=lambda s,k:cv2.resize(s,(max(1,int(round(s.shape[1]*k))),max(1,int(round(s.shape[0]*k)))),interpolation=0)
def put4(im,s,x,y,sc=1.,rot=0.,al=None):return put(im,s[...,:3],s[...,3]>0,x,y,sc,rot,al)
def glow(im,x,y,r,col=(255,214,110),a=.9):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(_X[s]-x,_Y[s]-y)/r;k=BM[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.45+np.array(col)*.55).astype(np.uint8)
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),(10,8,18),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def motes(im,t,n=24,col=(170,150,90)):
    for i in range(n):a,b,e,f=RN[(i*7+3)%120];x=int((a*W+t*7*(1+e))%W);y=int(b*510+5*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=col
def bead(im,x,y,r=3):M.blob(im,x,y,r,r,hx('6a3204 b06c0c eca828 ffd868 fff6c4'),(44,18,4))
def tick(im,x,y,s=1.,col=MINT):p=[np.array([(x-6*s,y),(x-1*s,y+5*s),(x+8*s,y-7*s)],np.int32)];cv2.polylines(im,p,False,(8,20,18),int(6*s));cv2.polylines(im,p,False,col,max(2,int(3*s)))
dim=lambda im,k:(im*k).astype(np.uint8)
def redge(v,t):return edge(v,(224,30,50)) if int(t*5)%2==0 else v
def tag(v,x,y,s,col,on=1.):
    if on<=0:return
    w=len(s)*13+12;h=max(2,int(26*on));v[y-h//2+2:y+h//2+2,x+2:x+w+2]=(8,8,12);v[y-h//2-1:y+h//2+1,x-1:x+w+1]=(18,16,24);v[y-h//2:y+h//2,x:x+w]=(246,241,226);v[y-h//2:y+h//2,x:x+4]=col
    if on>.9:txt(v,(x+w//2+2,y),s,VT(32),(22,18,30),'mm')
# ---------------------------------------------------------------- recorder: paper, ink, brass pen
def recorder(im,box,t,f,span,band=False,marks=(),speed=None,rate=1.):
    """paper runs left under a fixed pen; f(T) 0..1 is the ink height at time T"""
    x0,y0,x1,y1=box;w,h=x1-x0,y1-y0;px=x1-34;L=px-x0;k=L/span;sh=int(round(t*k*rate));g=(_X[y0:y1,x0:x1].astype(int)-x0+sh);yy=_Y[y0:y1,x0:x1].astype(int)-y0
    v=.80+.05*(BM[y0:y1,x0:x1]-.5)-.10*(_X[y0:y1,x0:x1]-x0)/w*0;P=np.empty((h,w,3),np.uint8);P[:]=(244,234,206);P[(BM[y0:y1,x0:x1]<.25)]=(236,224,192);gy=(yy%16==4);gx=(g%16==0);P[gx|gy]=(222,190,160);P[(g%64==0)|(yy%64==4)]=(206,150,128)
    B0,B1=int(h*.80),int(h*.90)
    if band:q=(yy>=B0)&(yy<=B1);P[q&(BM[y0:y1,x0:x1]<.55)]=(150,214,176);P[(yy==B0)|(yy==B1)]=(40,140,104)
    for e in(range(5),range(h-6,h)):                      # sprocket margins
        pass
    P[:9]=(226,212,178);P[-9:]=(226,212,178);hole=((g%14)<6);P[2:7][hole[2:7]]=(30,24,30);P[-7:-2][hole[-7:-2]]=(30,24,30)
    im[y0:y1,x0:x1]=P;Y0=lambda lv:y0+h*(.86-.70*lv)
    for (T,kind) in marks:
        x=px-(t-T)*k
        if x0<x<px:
            if kind=='wk':cv2.line(im,(int(x),int(y0+h*.18)),(int(x),int(y0+h*.90)),(196,60,60),1)
    xs=np.arange(x0,px+1);ys=[Y0(f(t-(px-x)/k)) for x in xs];p=[np.stack([xs,np.round(ys)],1).astype(np.int32)];cv2.polylines(im,p,False,(196,160,206),6);cv2.polylines(im,p,False,(70,20,120),3);cv2.polylines(im,p,False,(130,60,200),1)
    y=Y0(f(t));e=(px+1,int(y));cv2.line(im,(x1-6,int(y)-15),e,(40,24,8),7);cv2.line(im,(x1-6,int(y)-15),e,(196,140,44),4);cv2.line(im,(x1-6,int(y)-17),(e[0],e[1]-2),(255,224,130),1);cv2.circle(im,e,4,(30,14,40),-1);cv2.circle(im,e,2,(160,90,230),-1)
    im[y0:y1,x1-10:x1]=(44,40,50);im[y0:y1,x1-8:x1-3]=(196,190,196);im[y0:y1,x1-7:x1-5]=(250,248,250);yy=int(cl(y,y0+18,y1-10));im[yy-24:yy-4,x1-14:x1+1]=(50,28,8);im[yy-22:yy-6,x1-12:x1-1]=(214,158,54);im[yy-22:yy-20,x1-12:x1-1]=(255,230,150)
    im[y0:y0+3,x0:x1]=(P[:3]*.55).astype(np.uint8);return px,y,k
def screw(im,x,y):cv2.circle(im,(x,y),4,(20,16,14),-1);cv2.circle(im,(x,y),3,(200,160,80),-1);cv2.line(im,(x-2,y+1),(x+2,y-1),(80,50,20),1)
def _mach():
    n=noise(H,W,2,4)*.03+noise(H,W,30,8)*.05;im=ramp(np.clip(.52-.0006*_Y+n,0,.99),hx('04181c 08282e 0e3c42 185258 26696c 3c8482 62a49c'),.8);im[:, :3]=(4,14,18);im[:,-3:]=(4,14,18)
    for (x0,y0,x1,y1) in((40,46,262,196),(40,214,262,492)):im[y0-8:y1+8,x0-8:x1+8]=(6,22,26);im[y0-6:y1+6,x0-6:x1+6]=(20,64,68);im[y1+5:y1+8,x0-8:x1+8]=(110,180,170);im[y0-3:y1+3,x0-3:x1+3]=(6,8,12)
    for x in(33,269):
        for y in(205,36,508):screw(im,x,y)
    return im
MA=_mach();_sr=slice(214,492);_sc=[a[92:92+278,38:260] for a in SC['im']]
def sweep(im,t,x0=0,y0=0):
    a=-.80+1.6*((t*.60)%1);A,R=SC['A'],SC['R'];return SC['sec']&(A>a-.09)&(A<a)
def machine(t,f,span=2.6,band=False,rate=1.):
    im=MA.copy();recorder(im,(40,46,262,196),t,f,span,band);txt(im,(48,68),'HORMONE',VT(32),(150,70,60),'lm') if not band else None;s=_sc[int(t*9)%6].copy();k=sweep(im,t)[92:370,38:260];s[k]=np.clip(s[k].astype(int)+np.array([26,60,50]),0,255);s[int(t*70)%278]=np.clip(s[int(t*70)%278].astype(int)+20,0,255);im[_sr,40:262]=s;return im
def h0(T):
    """hook: rest, then the pen snaps up at 0.3 s and keeps climbing"""
    if T<.28:return .035+.010*math.sin(T*19)
    return .035+.40*ss(T,.28,.38)+.08*math.exp(-(T-.38)*9)*math.sin((T-.38)*46)*(T>.38)+.52*ss(T,.5,3.9)+.012*math.sin(T*23)
# ---------------------------------------------------------------- opened womb
CAVN=[w['cav'] for w in WO]
def wimg(k):
    i=int(round(cl(k)*8));w=WO[i];im=BG.copy();m=w['im'][...,3]>0;s=np.roll(np.roll(m,8,0),6,1)&~m;im[s]=(im[s]*.45).astype(np.uint8);im[m]=w['im'][m][:,:3];return im,w
def _pack(n,seed,rx,ry,rr):
    r=np.random.default_rng(seed);P=[]
    for i in range(6000):
        if len(P)>=n:break
        a=r.uniform(0,6.283);q=math.sqrt(r.uniform(0,1));j=r.choice(len(rr),p=rr/np.sum(rr));R=VE['R'][j];x,y=q*math.cos(a)*(rx-R*.4),q*math.sin(a)*(ry-R*.4)
        if all(math.hypot(x-b[0],y-b[1])>.66*(R+b[3]) for b in P):P.append((x,y,j,R,r.uniform()))
    return sorted(P,key=lambda p:p[4])
GP=_pack(190,3,84,74,np.array([.3,.8,1.6,1.8,1.4,.8,.2,0,0]))
def grapes(im,t,w,g,suck=None):
    """vesicles inside the cavity; g 0..1 how far grown; suck = 0..1 streaming out through the tip"""
    cx,cy=w['c'];lay=im.copy();N=len(GP)
    for i,(x,y,j,R,z) in enumerate(GP):
        o=(i*37%N)/N;a=cl((g*1.25-o)/.25)
        if a<=0:continue
        X,Y=cx+x+1.0*math.sin(t*2+i),cy+y+1.2*math.sin(t*2.4+i*2);s=VE['v'][0][j]
        if suck is not None:
            tip=(150,cy+26);b=cl((suck*1.35-o)/.35);
            if b>=1:continue
            u=b*b;X,Y=lp(X,tip[0],u)+10*math.sin(b*7+i)*(1-b)*b,lp(Y,tip[1],u);a=1-.7*b
        if a<1:s=rsz(s,max(.2,a))
        sp(lay,s,X,Y)
    k=w['cav'];im[k]=lay[k]
def cannula(im,t,y1,on=1.):
    """thin suction tube, light at its tip"""
    y1=int(y1);x=150;glow(im,x,y1,60+5*math.sin(t*9),(255,240,200),.85);im[y1:,x-7:x+8]=(16,24,34)
    for d,cc in((-6,(86,110,128)),(-5,(150,178,192)),(-4,(214,232,238)),(-3,(250,255,255)),(-2,(196,216,226)),(-1,(150,176,190)),(0,(128,154,172)),(1,(110,136,156)),(2,(96,120,142)),(3,(80,104,126)),(4,(66,88,110)),(5,(54,74,96)),(6,(44,60,80))):im[y1:,x+d]=cc
    cv2.ellipse(im,(x,y1),(7,4),0,0,360,(16,24,34),-1);cv2.ellipse(im,(x,y1),(5,2),0,0,360,(255,250,226),-1)
    for i in range(9):y=int(y1+((t*260+i*47)%(H-y1)));R=3+i%3;cv2.circle(im,(x,y),R,(238,196,200),-1);im[max(0,y-2):y,x-2:x]=(255,255,255)
# ---------------------------------------------------------------- the cluster close up
def _bunch():
    r=np.random.default_rng(8);P=[]
    for row in range(13):
        y=112+row*24;hw=(100*math.sin(math.pi*min(1,(row+2.2)/15.2))**.75)*(1 if row<8 else 1-.10*(row-8));n=max(1,int(hw*2/30))
        for i in range(n):P.append((150+(i-(n-1)/2)*30+r.uniform(-7,7)+(row%2)*9-4,y+r.uniform(-6,6),int(r.choice([5,6,7,8],p=[.14,.30,.34,.22])),r.uniform()))
    return sorted(P,key=lambda p:p[3]*60+p[1]*.25)
BU=_bunch();LEAF=None
STB=cv2.GaussianBlur((WA['im'][0:110].astype(np.float32)),(0,0),2).astype(np.uint8)
CLB=bgd('12040c 220a18 361026 4e1a34 682844',9,(130,200,130));CLG=bgd('0a1206 14200a 223410 344c18 4c6a24',9,(130,200,130))
def stalks(im,kind,g):
    r=np.random.default_rng(3);a,b=((60,14,36),(214,120,126)) if kind==0 else ((34,24,8),(150,120,50))
    for (x,y,j,z) in BU[::2]:
        q=bez([(150,40),(150+(x-150)*.2,y*.6),(x,y-4)],12);q=q[:max(2,int(12*cl(g*1.6)))];q=[np.round(q).astype(np.int32)];cv2.polylines(im,q,False,a,6);cv2.polylines(im,q,False,b,3)
def cluster(t,g,kind=0):
    im=(CLB if kind==0 else CLG).copy();motes(im,t,30,(214,130,150) if kind==0 else (150,180,80));stalks(im,kind,g);n=len(BU)
    for i,(x,y,j,z) in enumerate(BU):
        o=(i*29%n)/n*.8;a=cl((g-o)/.2)
        if a<=0:continue
        a=a*(1+.18*math.sin(min(1,a)*math.pi));s=VE['v'][kind][j];X,Y=x+1.6*math.sin(t*2.2+i),y+1.8*math.sin(t*2.7+i*1.7);R=VE['R'][j]*a;k=(int(X+R*.25),int(Y+R*.35));cv2.circle(im,k,int(R),(26,4,18) if kind==0 else (8,16,4),-1);sp(im,s if a==1 else rsz(s,a),X,Y)
    if kind==1:
        for sg,L in((1,96),(-1,74)):                       # vine leaf and stem
            p=[];q=np.linspace(0,1,40);
            for u in q:p.append((150+sg*(8+L*u),62-44*math.sin(math.pi*u)**.8*(1+.18*math.sin(u*34))-18*u))
            for u in q[::-1]:p.append((150+sg*(8+L*u),62+34*math.sin(math.pi*u)**.8*(1+.18*math.sin(u*30))-18*u))
            p=[np.array(p,np.int32)];cv2.fillPoly(im,p,(70,122,40));cv2.polylines(im,p,True,(16,34,10),2);cv2.line(im,(150+sg*8,62),(150+sg*(L-6),46),(170,204,96),2)
            for i in range(1,5):xx=150+sg*(8+L*i/5);yy=62-18*i/5;cv2.line(im,(int(xx),int(yy)),(int(xx+sg*12),int(yy-20)),(140,182,76),1);cv2.line(im,(int(xx),int(yy)),(int(xx+sg*12),int(yy+14)),(140,182,76),1)
        cv2.line(im,(150,24),(150,86),(50,32,10),9);cv2.line(im,(149,24),(149,86),(156,112,48),5)
    return im
# ---------------------------------------------------------------- the wall under the lining
_rb=[(RN[i%120][0]*340,RN[i%120][1],RN[i%120][2],i) for i in range(34)]
def wallb(t,spd=62):
    im=WA['im'].copy();lay=im.copy()
    for x,b,e,i in _rb:X=(x+t*spd*(.7+.6*e))%340-20;yy=int(cl(X,0,W-1));a,d=WA['a'][yy],WA['b'][yy];M.spr(lay,RB[i%4==0][int(t*6+i)%8],X,lp(a+10,d-10,b)+1.6*math.sin(t*2+i))
    k=WA['lum'];im[k]=lay[k]
    for i in range(16):a,b,e,f=RN[i+60];y=int(b*84);x=int((a*W+t*6*(1+e))%W);im[y,x]=(150,84,110)
    return im
TOPL=WA['top'];ty=lambda x:float(TOPL[int(cl(x,0,W-1))])
PA=[[(52,40),(50,ty(50)+2),(58,160),(44,205),(70,252),(66,308)],[(112,30),(116,ty(116)),(112,150),(132,196),(118,246),(128,310)],[(170,44),(168,ty(168)),(186,156),(172,212),(190,256),(182,304)],[(226,34),(226,ty(226)),(218,164),(240,206),(228,258),(242,304)],[(276,46),(274,ty(274)),(284,170),(266,226),(280,304)]]
PA=[bez(p,60) for p in PA]
def pos(p,u):u=cl(u)*(len(p)-1);i=min(len(p)-2,int(u));f=u-i;return p[i][0]*(1-f)+p[i+1][0]*f,p[i][1]*(1-f)+p[i+1][1]*f
TN=np.clip(.5+.30*noise(H,W,3,33)+.35*(BM-.5),0,1)
def trail(im,p,u,u0=.22):
    n=len(p);q=p[int(u0*n):max(int(u0*n)+2,int(u*n))]
    if u>u0:
        q=[np.round(q).astype(np.int32)];m=np.zeros((H,W),np.uint8);cv2.polylines(m,q,False,1,15);cv2.polylines(m,q,False,2,8);z=TN;k=(m>0)&(z<.80);im[k]=(im[k]*.46+np.array([44,10,58])*.54).astype(np.uint8);k=(m>1)&(z<.52);im[k]=(im[k]*.5+np.array([140,70,190])*.28).astype(np.uint8)
def crawl(im,i,t,x,y,sz='sml',calm=0.):s=CE['rnd'] if calm>.5 and sz=='sml' else CE[sz][int(t*(11 if calm==0 else 4)+i*3)%len(CE[sz])];cv2.ellipse(im,(int(x+3),int(y+6)),(int(s.shape[0]*.22),int(s.shape[0]*.18)),0,0,360,(40,8,34),-1);sp(im,s,x,y+1.2*math.sin(t*5+i))
def stopline(im,t,k,col=MINT,brk=0.):
    ln=lambda x:int(WA['a'][int(cl(x,0,W-1))]+9)
    for x in range(-20,W+20,18):
        if (x+20)/340>k:break
        xx=int(x+(t*14)%18)-9
        if brk and abs(xx-104)<46*brk:continue
        y,z=ln(xx),ln(xx+10);cv2.line(im,(xx,y),(xx+10,z),(6,22,20),8);cv2.line(im,(xx,y),(xx+10,z),col,4);cv2.line(im,(xx,y-1),(xx+10,z-1),(220,255,240),1)
# ---------------------------------------------------------------- the head count: chart on top, cells below, same number
FB=dim(np.roll(WA['im'],-20,0),.40);FB[:]=np.clip(FB+np.array([4,0,14]),0,255)
SL=[(52,282),(91,276),(130,284),(169,277),(208,284),(247,278),(66,328),(105,322),(144,330),(183,323),(222,330),(254,322),(80,376),(120,370),(160,378),(200,370),(240,376)];MD=[rsz(q,.84) for q in CE['mid']]
NMAX=12.
def lv(T):
    """living cells at time T (0..12): one curve for the ink and for the crowd"""
    a=c['so']+.20;b=c['fall']-.05
    if T<b:return 10*cl((T-a)/(b-.25-a))
    if T<c['stuck']:return lp(10,4,ss(T,b,c['stuck']-.12))
    if T<c['climb']-.05:return 4.
    return lp(4,12,ss(T,c['climb']-.05,c['left']-.10))
def inkh(T):return lv(T)/NMAX*.92 if T>c['so']-9 else 0
def crowd(im,t,n,grow=False,calm=False):
    for i,(x,y) in enumerate(SL):
        a=cl(n-i)
        if a<=0:continue
        if a<1:
            if grow:sp(im,rsz(CE['rmid'],.4+.6*a),x-(1-a)*20,y);glow(im,x,y,20,(210,160,255),.5*(1-a))
            else:sp(im,CE['dead'][2 if a<.4 else 1 if a<.7 else 0],x,y+3*(1-a),.35+.65*a)
        else:sp(im,MD[int(t*7+i*2)%12],x+1.2*math.sin(t*2+i),y+1.5*math.sin(t*2.6+i*2))
def countsc(t):
    im=FB.copy();motes(im,t,20,(150,90,150));n=lv(t);up=t>c['climb']-.05;crowd(im,t,n if t>=c['fall']-.05 else math.floor(n+1e-6),up)
    im[34:228]=MA[34:228];x0,y0,x1,y1=40,52,262,210;im[y0-8:y1+8,x0-8:x1+8]=(6,22,26);im[y0-6:y1+6,x0-6:x1+6]=(20,64,68);im[y0-3:y1+3,x0-3:x1+3]=(6,8,12);im[226:230]=(4,12,14)
    w=[(c['stuck']+(c['climb']-c['stuck'])*q,'wk') for q in(.02,.34,.66,.98)] if t>c['stuck'] else [];px,py,k=recorder(im,(x0,y0,x1,y1),t,inkh,5.6,False,w);txt(im,(48,76),'HORMONE',VT(32),(150,70,60),'lm') if t<c['fall'] else None
    if t>c['stuck']+.5:
        X0,X1=[px-(t-(c['stuck']+(c['climb']-c['stuck'])*q))*k for q in(.02,.98)];X1=min(X1,px);X0=max(x0+4,X0)
        if X1-X0>30:y=88;cv2.line(im,(int(X0),y),(int(X1),y),(150,30,40),2);txt(im,(int(min(px-46,(X0+X1)/2)),y-14),'3 WEEKS',VT(32),(150,30,40),'mm')
    if t<c['fall']:
        j=int(math.floor(n+1e-6))-1
        if 0<=j<12:x,y=SL[j];ring(im,x,y,24,AMB,2);u=((t*7)%1);bead(im,lp(x,px,u),lp(y-14,py,u),3)
        for q in range(max(0,j)):x,y=SL[q];ring(im,x,y,20,(140,96,200),1)
    return im,(px,py)
# ---------------------------------------------------------------- glass body
def _glass():
    h=GL['her'];im=BG.copy();a=h['im'].astype(float);g=(a@np.array([.3,.59,.11]))/255;q=ramp(np.clip(.08+.62*g,0,.99),hx('0a1a22 0e2a34 164250 22606c 3c868c 70b4b0 b8e2d4'),.8);m=h['m'];k=m&(BM<.80);im[k]=q[k];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(150,240,226);return im
GB=_glass();OC={k:GL[k]['c'] for k in('lung','liver','brain')}
SPOT=dict(lung=[(120,268),(178,254),(184,296),(126,300)],liver=[(118,330),(142,322)],brain=[(140,100),(160,116)])
def bodysc(t,on,paths=(),dots=1.):
    im=GB.copy();motes(im,t)
    for q,u in paths:
        if u>0:pt=[np.round(q[:max(2,int(len(q)*u))]).astype(np.int32)];cv2.polylines(im,pt,False,(60,10,20),8);cv2.polylines(im,pt,False,(214,60,70),5);cv2.polylines(im,pt,False,(255,150,140),1)
    for n in('lung','liver','brain'):
        o=GL[n];m=o['m'];a=on.get(n,0);k=m&(BM<(.30+.70*a));f=.34+.72*a;im[k]=np.clip(o['im'][k]*f,0,255).astype(np.uint8)
        if a>.05:
            e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(196,150,255)
            for i,(x,y) in enumerate(SPOT[n]):
                z=cl(a*2-.5-i*.2)*dots
                if z>0:glow(im,x,y,17+3*math.sin(t*7+i),(190,120,255),.8*z);sp(im,CE['tin'][int(t*8+i)%6],x,y)
    return im
# ---------------------------------------------------------------- small pieces
def face(t,bg,eye=.92,worry=0.,gaze=(0,0),smile=0.,sc=1.,dx=0,dy=0):
    if (t*.43+.3)%1>.955:eye=.1
    d=FA;a=paint(d['im'],d['P'],d['face'],eye,worry,gaze,1.,0,smile);im=bg;put(im,a,d['m'],150+dx,262+dy+1.6*math.sin(t*2.1),sc);return im
def seat(t,look,f,span,band,ticks=0):
    i=(2 if look else 0)+(1 if (t*.45+.2)%1>.95 else 0);im=SE['her'][i].copy();s=np.zeros((H,W,3),np.uint8);s[:]=(6,12,14);s[4:176,2:220]=0;recorder(s,(2,4,220,176),t,f,span,band)
    for q in range(ticks):tick(s,28+34*q,46,1.3,(20,140,100))
    A=cv2.getPerspectiveTransform(np.float32([(0,0),(222,0),(222,180),(0,180)]),np.float32(SE['scr']));w=cv2.warpPerspective(s,A,(W,H),flags=0);k=cv2.warpPerspective(np.full((180,222),255,np.uint8),A,(W,H),flags=0)[:H,:W]
    k=cv2.warpPerspective(np.pad(np.full((180,222),255,np.uint8),((0,H-180),(0,W-222))),A,(W,H),flags=0)>0;im[k]=w[k];return im
def scanbig(t):
    im=SC['im'][int(t*9)%6].copy();k=sweep(im,t);im[k]=np.clip(im[k].astype(int)+np.array([24,56,46]),0,255);return im
def dashring(im,cx,cy,rx,ry,rot,t,col=AMB):
    for i in range(0,360,18):cv2.ellipse(im,(cx,cy),(rx,ry),rot,i+t*40,i+9+t*40,(16,12,8),4);cv2.ellipse(im,(cx,cy),(rx,ry),rot,i+t*40,i+9+t*40,col,2)
def lens(im,x,y,r):
    a=(x+r*.72,y+r*.72);cv2.line(im,(int(a[0]),int(a[1])),(int(x+r*1.5),int(y+r*1.5)),(30,16,6),13);cv2.line(im,(int(a[0]),int(a[1])),(int(x+r*1.5),int(y+r*1.5)),(206,140,50),8);cv2.circle(im,(int(x),int(y)),int(r)+2,(30,16,6),6);cv2.circle(im,(int(x),int(y)),int(r)+2,(250,200,96),3)
BIGB=dim(cv2.resize(WA['im'][150:290,60:141],(W,H),interpolation=0),.36)
def bigcell(t):
    """one cell, close: hormone leaves it as amber beads"""
    im=BIGB.copy();glow(im,132,236,150,(120,60,190),.7)
    for i in range(30):
        a,b,e,f=RN[i];u=(t*(.55+.3*b)+a)%1;an=-.9+1.8*e;r=48+190*u;x,y=132+math.cos(an)*r,236+math.sin(an)*r*.8-20*u
        if t-c['each']>u*.9:bead(im,x,y,3 if i%3 else 5)
    s=CE['big'][int(t*8)%12];put4(im,s,132,236+2*math.sin(t*3),1.12);return im
BLUR=dim(cv2.GaussianBlur(SE['her'][0],(0,0),5),.55)
def drip(t):
    a=c['low'];im=BLUR.copy();k=ss(t,a,a+.28);y=lp(-150,150,k)+5*math.sin((t-a)*9)*math.exp(-(t-a)*3);im[0:int(y-118),148:152]=(180,196,206);put4(im,BG_,150,y,.94,2.2*math.sin((t-a)*7)*math.exp(-(t-a)*2));x=150;yy=int(y+126)
    if yy<H-10:
        im[yy:yy+46,x-15:x+16]=(14,24,36);im[yy+2:yy+44,x-13:x+14]=(150,190,204);im[yy+2:yy+44,x-13:x-9]=(236,250,252);im[yy+26:yy+44,x-13:x+14]=(236,190,62);im[yy+26:yy+28,x-13:x+14]=(255,240,170);d=(t*2.4)%1;q=int(yy+5+22*d*d);cv2.circle(im,(x,q),3,(250,206,80),-1);im[q-2:q,x-1:x]=(255,255,230);im[yy+46:,x-3:x+4]=(14,24,36);im[yy+46:,x-2:x+3]=(226,184,70);im[yy+46:,x-1]=(255,244,190)
    return im
def porthole(im,cx,cy,r,src):k=(_X-cx)**2+(_Y-cy)**2<r*r;im[k]=src[k];cv2.circle(im,(cx,cy),r+3,(20,14,10),3);cv2.circle(im,(cx,cy),r,(236,190,90),3);cv2.circle(im,(cx,cy),r+5,(20,14,10),1)
def hud(v,t,f,n,y=24):
    x,w,h=12,246,46;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(16,24,24);v[y:y+2,x:x+w]=VIO;txt(v,(x+8,y+7),'HORMONE',SK,(190,200,170));txt(v,(x+112,y+7),'CELLS LEFT',SK,(190,200,170))
    xs=np.arange(x+8,x+98);p=[np.stack([xs,[int(y+40-22*f(t-(x+98-q)/90*2.4)) for q in xs]],1).astype(np.int32)];cv2.polylines(v,p,False,(80,44,120),4);cv2.polylines(v,p,False,(208,160,255),2);v[y+6:y+h-5,x+104]=(60,70,66)
    for i in range(10):sp(v,CE['icon'] if i<n else CE['ghost'],x+118+i*13,y+29,1. if i<n else .45)
def ribbon(im,t,y,k,tear=0.):
    """chequered finish tape"""
    for sg in(-1,1):
        e=int(150*k)
        for x in range(0,e):
            X=150+sg*(149-x) if sg>0 else x;X=x if sg<0 else W-1-x;yy=int(y+9*math.sin(x/30.+t*3)+tear*((x/150.)**3)*110);q=np.arange(36)
            if tear and x>150-18*tear-3*((x*7)%3):continue
            cc=((X//12+q//12)%2)[:,None]*np.array([226,222,214])+np.array([20,18,26]);a,b=max(0,yy-18),min(H,yy+18);im[a:b,X]=cc[a-yy+18:b-yy+18];im[a:a+1,X]=(8,8,12);im[b-1:b,X]=(8,8,12)
def flag(im,x,y,t,s=1.):
    im[int(y-86*s):int(y),int(x)-2:int(x)+2]=(60,40,20);im[int(y-86*s):int(y),int(x)-1:int(x)]=(230,190,110)
    for i in range(int(58*s)):
        o=3.5*math.sin(i/9.-t*9)*(i/58.);
        for j in range(int(38*s)):
            X,Y=int(x+2+i),int(y-84*s+j+o)
            if 0<=X<W and 0<=Y<H:im[Y,X]=(240,236,226) if (int(i/(9.7*s))+int(j/(9.6*s)))%2 else (24,20,30)
def flat(T):return .05+.006*math.sin(T*17)
def chartfull(t,f,span,band=False,rate=1.):
    im=MA.copy();x0,y0,x1,y1=40,40,262,470;im[y0-8:y1+8,x0-8:x1+8]=(6,22,26);px,py,k=recorder(im,(x0,y0,x1,y1),t,f,span,band,(),None,rate);return im,(px,py,k)
_tl=lambda T:.90*math.exp(-((T-.62)/.30)**2)*1.0+.05+.45*ss(T,1.7,2.4)      # huge at the mole, gone, climbing now
# ================================================================
def frame(t):
    t=float(t)
    if t>=LOOP:
        q=t-DUR;im=machine(q,h0);v,p=view(im,150,262,1.12);return cuts(v,t,C,[LOOP])
    if t<c['why']:
        im=machine(t,h0);b=c['womb'];dx,dy=shake(t-.30,6);v,p=view(im,*[u+w for u,w in zip(keys(t,[(0,(150,262,1.12)),(.6,(150,250,1.16)),(b,(150,258,1.16)),(b+.35,(148,318,1.34)),(c['why'],(148,322,1.42))]),(dx,dy,0))])
        if t<b:LB(v,t,.06,b-.03,'THE PREGNANCY','IS GONE',None,GRN)
        else:LB(v,t,b,c['why']-.03,'THE WOMB','IS EMPTY',None,GRN)
    elif t<c['never']:
        a=c['why'];im=seat(t,t>a+.55,h0,3.4,False);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(a+.55,(136,226,1.20)),(c['never'],(122,200,1.32))]));LB(v,t,a+.04,c['never']-.04,'SO WHY IS HER','HORMONE CLIMBING?',None,RED)
    elif t<c['nobaby']:
        a=c['never'];b=a+.62
        if t<b:
            q=(t-a)/.62;T=lp(2.4,.95,ss(q,0,1));im,_=chartfull(T,_tl,1.5);v,p=view(im,150,256,1.12)
            for i in range(2):x=94+i*34;pp=[np.array([(x+22,198),(x,222),(x+22,246)],np.int32)];cv2.fillPoly(v,pp,(224,60,70));cv2.polylines(v,pp,True,(50,10,16),2)
        else:
            im,w=wimg(1);motes(im,t);grapes(im,t,w,.30+.10*(t-b));v,p=view(im,*keys(t,[(b,(150,250,1.10)),(c['nobaby'],(150,214,1.34))]))
        LB(v,t,a+.05,c['nobaby']-.03,'IT WAS NEVER A','NORMAL PREGNANCY',None,RED);v=cuts(v,t,C,[b])
    elif t<c['wild']:
        a=c['nobaby'];b=c['just'];im,w=wimg(1);motes(im,t);grapes(im,t,w,lp(.38,.92,ss(t,b-.1,c['wild'])));
        if t<b:dashring(im,150,int(w['c'][1]),46,56,0,t)
        v,p=view(im,*keys(t,[(a,(150,204,1.42)),(b,(150,204,1.62)),(c['wild'],(150,204,1.95))]));LB(v,t,a+.02,b-.02,'NO BABY','',None,RED);LB(v,t,b,c['wild']-.02,'JUST PLACENTA','',None,GOLD)
    elif t<c['two']:
        a=c['wild'];b=c['bunch'];m=c['mole'];k=1 if b+.10<t<m-.02 else 0;g=lp(.12,1.,ss(t,a-.1,b+.05));im=cluster(t,g,k);s=1+.02*math.sin(t*3);v,p=view(im,*keys(t,[(a,(150,214,1.62)),(b,(150,250,1.14)),(m,(150,250,1.20)),(c['two'],(150,240,1.36))]))
        LB(v,t,a+.02,b,'GROWING WILD','',None,RED);LB(v,t,b+.08,m-.04,'LIKE A BUNCH','OF GRAPES',None,GRN);LB(v,t,m,c['two']-.04,'A MOLE','MOLAR PREGNANCY',None,RED);v=cuts(v,t,C,[b+.10,m-.02])
    elif t<c['now']:
        a=c['two'];b=c['now'];q=ss(t,a+.30,b-.16);im,w=wimg(1-ss(t,a+.45,b-.12));motes(im,t);grapes(im,t,w,1.,q);cannula(im,t,lp(520,w['c'][1]+22,ss(t,a-.05,a+.28)));v,p=view(im,*keys(t,[(a,(150,236,1.16)),(b,(150,250,1.26))]));LB(v,t,a+.04,b-.05,'TWO MONTHS AGO','IT WAS REMOVED',None,GRN)
    elif t<c['after']:
        a=c['now'];d,f,n=c['dig'],c['find'],c['norm'];im=wallb(t);ps=[]
        calm=ss(t,n+.15,n+.6)
        for i,pp in enumerate(PA):
            u=.16*ss(t,a-.3+i*.12,a+.5+i*.12)+.10*ss(t,c['inv'],d)+lp(0,.44,ss(t,d+i*.05,f+i*.04))+lp(0,.30,ss(t,f-.05,n-.05));ps.append((i,pp,u))
        for i,pp,u in ps:trail(im,pp,u)
        if t>n+.1:stopline(im,t,ss(t,n+.1,n+.75))
        for i,pp,u in ps:
            x,y=pos(pp,u);
            if t>f+.35 and t<n:glow(im,x,y+8,30,(255,110,110),.5)
            crawl(im,i,t,x,y-(3*abs(math.sin((t-n)*9))*math.exp(-(t-n)*4) if t>n else 0),'sml' if t<f+9 else 'sml',calm)
        v,p=view(im,*keys(t,[(a,(150,150,1.55)),(c['inv'],(140,150,1.62)),(d,(128,170,1.75)),(f,(128,252,1.72)),(n-.05,(128,300,1.66)),(n+.5,(150,318,1.18)),(c['after'],(150,316,1.24))]))
        LB(v,t,a+.05,d-.04,'PLACENTA CELLS','ARE BUILT TO DIG',None,GOLD);LB(v,t,d,f-.03,'INTO THE WOMB','',None,RED,30);LB(v,t,f,n-.03,'TO FIND','HER BLOOD',None,RED,30);LB(v,t,n+.02,c['after']-.05,'NORMALLY','THEY STOP',None,GRN,30)
    elif t<c['may']:
        a=c['after'];b=c['stay']
        if t<b:
            im,w=wimg(0);motes(im,t);
            for i,(x,y) in enumerate(((118,206),(125,226),(121,214))):glow(im,x,y,13+3*math.sin(t*8+i),(180,110,255),.9*ss(t,a+.2,a+.6));sp(im,CE['icon'],x,y,ss(t,a+.2,a+.5))
            v,p=view(im,*keys(t,[(a,(150,250,1.16)),(b,(122,214,2.7))]))
        else:
            im=wallb(t);k=ss(t,b,b+.4)
            for i,(x,y) in enumerate(((88,120),(74,108),(103,108))):glow(im,x,y,26,(170,100,240),.6*k);crawl(im,i,t,x,y,'sml',1.)
            v,p=view(im,*keys(t,[(b,(90,118,2.7)),(c['may'],(96,130,2.0))]))
        LB(v,t,a+.05,c['may']-.05,'A FEW CAN','STAY BEHIND',None,RED)
    elif t<c['see']:
        a=c['may'];b=c['see'];im=wallb(t);u=ss(t,a,b-.12);P3=[bez([(88,120),(96,170),(84,230),(102,290),(104,354)],60),bez([(74,108),(52,170),(66,236),(48,308)],60),bez([(103,108),(140,160),(128,226),(160,306)],60)]
        stopline(im,t,1.,(230,70,80),ss(t,a+.45,a+.8))
        for i,pp in enumerate(P3):trail(im,pp,u*(1 if i==0 else .9),0.02)
        for i,pp in enumerate(P3):crawl(im,i,t,*pos(pp,u*(1 if i==0 else .9)),'sml')
        v,p=view(im,*keys(t,[(a,(100,160,1.75)),(b,(118,290,1.46))]));v=redge(v,t);LB(v,t,a+.04,b-.04,'THEY MAY','NOT STOP',None,RED,30)
    elif t<c['each']:
        a=c['see'];b=c['each'];im=scanbig(t);x,y=lp(236,96,ss(t,a+.25,a+.85)),lp(330,262,ss(t,a+.25,a+.85))+3*math.sin(t*3);r=40;k=ss(t,a+.8,a+1.0)
        if k>0:
            q=(_X-x)**2+(_Y-y)**2<r*r;z=np.roll(np.roll(FB,int(y-200),0),int(x-150),1);m=q&(BM<k);im[m]=np.clip(z[m]*1.6,0,255).astype(np.uint8)
            for i,(dx,dy) in enumerate(((-14,-6),(13,-10),(2,15))):sp(im,CE['sml'][int(t*8+i*3)%12],x+dx,y+dy,k)
        lens(im,x,y,r);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(b,(128,250,1.42))]));LB(v,t,a+.05,b-.05,'A SCAN','MAY MISS THEM',None,RED)
    elif t<c['so']:
        a=c['each'];im=bigcell(t);v,p=view(im,*keys(t,[(a,(140,240,1.36)),(c['so'],(156,246,1.12))]));LB(v,t,a+.05,c['so']-.05,'EACH ONE MAKES','THE HORMONE',None,GOLD)
    elif t<c['left']:
        im,(px,py)=countsc(t);b=c['fall'];v,p=view(im,*keys(t,[(c['so'],(150,262,1.12)),(b,(150,256,1.14)),(c['stuck'],(150,256,1.13)),(c['climb'],(150,256,1.14)),(c['left'],(150,254,1.16))]))
        LB(v,t,c['so']+.05,b-.03,'THAT NUMBER IS','A HEAD COUNT',None,GOLD,374);LB(v,t,b,c['stuck']-.03,'FALLING?',"THEY'RE DYING OUT",None,GRN,374);LB(v,t,c['stuck'],c['climb']-.03,'STUCK FOR','THREE WEEKS?',None,GOLD,374);LB(v,t,c['climb'],c['left']-.04,'OR CLIMBING?',"THEY'RE GROWING",None,RED,374)
        if t>c['climb']+.3:v=redge(v,t)
    elif t<c['reach']:
        a=c['left'];n=c['no'];im=face(t,BLUR.copy(),.92,.45,(.02,0) if t<n else (-.12,0));v,p=view(im,*keys(t,[(a,(150,214,1.16)),(n,(150,214,1.22)),(c['reach'],(150,218,1.32))]));z=card(v,t-a-.03,'JUST LEFTOVERS','OF MISCARRIAGE?',330) if t>a+.03 else None
        if z:cross(v,t-n,*z)
        if t>n:v=redge(v,t)
    elif t<c['test']:
        a=c['reach'];b=a+.62
        if t<b:
            q=t-a;im=wallb(t,120);u=ss(q,.0,.34);x=lp(120,132,u)+max(0,q-.30)*230;y=lp(300,362,u);trail(im,bez([(92,200),(108,250),(120,300)],30),1.,0.);
            for i,(xx,yy) in enumerate(((92,212),(142,236))):crawl(im,i,t,xx,yy)
            glow(im,x,y,34,(200,140,255),.7);sp(im,CE['mid'][int(t*12)%12],x,y);v,p=view(im,*keys(t,[(a,(130,300,1.8)),(b,(162,346,1.7))]))
        else:
            on={'lung':ss(t,c['lungs'],c['lungs']+.22),'liver':ss(t,c['liver'],c['liver']+.22),'brain':ss(t,c['brain'],c['brain']+.22)};u=ss(t,b-.05,c['lungs']+.05);q=bez([(150,520),(151,420),(150,340),(152,286)],40);im=bodysc(t,on,[(q,u),(bez([(152,286),(166,230),(140,170),(150,120)],30),ss(t,c['brain']-.30,c['brain']+.02)),(bez([(151,360),(140,350),(128,336)],12),ss(t,c['liver']-.2,c['liver']))])
            if u<1:h=q[min(39,int(39*u))];glow(im,*h,22,(200,140,255),.9);sp(im,CE['sml'][int(t*9)%12],*h)
            v,p=view(im,*keys(t,[(b,(150,320,1.42)),(c['lungs'],(150,290,1.28)),(c['liver']+.1,(150,268,1.14)),(c['test'],(150,264,1.13))]))
            for n,s,o in(('lungs','LUNGS',(196,262)),('liver','LIVER',(170,344)),('brain','BRAIN',(192,104))):x,y=p(*o);tag(v,min(x,184),y,s,VIO,ss(t,c[n]+.02,c[n]+.14))
        LB(v,t,a+.04,c['test']-.05,'THESE CELLS','CAN TRAVEL',None,RED);v=cuts(v,t,C,[b])
    elif t<c['look']:
        a=c['test'];b=c['look'];im=scanbig(t);x,y=SC['womb'];k=ss(t,a+1.02,a+1.10);dashring(im,int(x)-6,int(y)+3,int(110-10*math.sin(t*5)),60,-14,t,MINT if k else AMB)
        v,p=view(im,*keys(t,[(a,(150,236,1.12)),(b,(148,246,1.30))]));LB(v,t,a+.05,b-.05,'FIRST TEST FOR A','NEW PREGNANCY',None,GRN)
        if k:
            s=1+.6*(1-ss(t,a+1.02,a+1.16));w,h=int(140*s),int(40*s);y0=int(96-h/2);x0=135-w//2;v[y0:y0+h,x0:x0+w]=(16,110,86);v[y0+3:y0+h-3,x0+3:x0+w-3]=(240,250,238);txt(v,(122,96),'NONE',VT(48),(16,110,86),'mm');tick(v,176,96,1.5,(20,150,110))
    elif t<c['gtn']:
        a=c['look'];b=c['gtn'];y=lp(60,430,((t-a)/(b-a)));on={n:ss(y,yy-20,yy+10) for n,yy in(('brain',110),('lung',260),('liver',330))};im=bodysc(t,on);k=(np.abs(_Y-y)<16)&(BM<.5*(1-np.abs(_Y-y)/16)+.05);im[k]=np.clip(im[k]*.6+np.array([60,170,150]),0,255).astype(np.uint8);cv2.ellipse(im,(150,int(y)),(142,17),0,0,360,(8,30,30),6);cv2.ellipse(im,(150,int(y)),(142,17),0,0,360,(140,250,226),3)
        v,p=view(im,150,250,1.14);LB(v,t,a+.04,b-.03,'THEN LOOK','FOR THEM',None,GRN)
    elif t<c['low']:
        a=c['gtn'];q=t-a;im=FB.copy();crowd(im,t,14);im=dim(im,.8);glow(im,150,170,150,(130,70,210),.5);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['low'],(150,240,1.18))]));k=ss(q,.02,.16);h=int(190*k);v[128-h//2+4:128+h//2+4,18:258]=(6,4,12);v[128-h//2:128+h//2,14:254]=(18,14,26);v[131-h//2:125+h//2,17:251]=(92,44,164) if h>8 else (18,14,26)
        if k>.95:
            f=ImageFont.truetype('/home/claude/px/vt.ttf',96);txt(v,(136,74),'GTN',f,(255,250,240),'mm',(24,8,50))
            for i,s in enumerate(('GESTATIONAL','TROPHOBLASTIC','NEOPLASIA')):txt(v,(136,128+i*28),s,VT(32),(236,214,255),'mm')
    elif t<c['kids']:
        a=c['low'];b=c['one'];e=c['kids'];n=lp(10,0,cl((t-b-.35)/(e-b-.62)));im=drip(t);src=FB.copy();cx,cy=208,300
        for i in range(10):
            an=i*2.4;r=9+13.*math.sqrt(i);x,y=cx+math.cos(an)*r*1.05,cy+math.sin(an)*r*1.05;q=cl(n-i)
            if q>=1:sp(src,CE['rnd'],x,y+math.sin(t*3+i))
            elif q>0:sp(src,CE['dead'][2 if q<.4 else 1],x,y,.3+.7*q)
        for i in range(12):aa,bb,ee,f=RN[i+20];u=(t*.9*(1+ee)+aa)%1;x,y=cx-60+120*u,cy-46+92*bb+4*math.sin(t*4+i);bead(src,x,y,2) if t>b+.1 else 0
        k=ss(t,b-.05,b+.2)
        if k>.05:porthole(im,cx,cy,int(58*k),src)
        v,p=view(im,*keys(t,[(a,(150,214,1.14)),(b,(150,240,1.13)),(b+.4,(156,250,1.12)),(e,(156,252,1.13))]));LB(v,t,a+.05,b-.03,'AT LOW RISK','',None,GRN);LB(v,t,b,e-.05,'ONE CHEMO DRUG','IS THE USUAL START',None,GRN,384)
        if t>b-.1:hud(v,t,lambda T:cl((T-b-.35)/(e-b-.62))*-.9+.95,int(math.ceil(n-1e-6)),int(lp(-60,22,ss(t,b-.1,b+.1))))
    elif t<c['keep']:
        a=c['kids'];im=BB['im'][1 if (t-a)%1.3>1.15 else 0].copy()
        for i in range(16):b,e,f,g=RN[i+50];x=int((b*200+t*8)%200);y=int(20+e*300+5*math.sin(t+g*6));im[y,x]=(255,250,220)
        v,p=view(im,*keys(t,[(a,(140,232,1.14)),(c['keep'],(136,236,1.30))]));LB(v,t,a+.05,c['keep']-.05,'SHE CAN STILL','HAVE CHILDREN',None,GRN)
    elif t<c['empty']:
        a=c['keep'];im=seat(t,True,flat,3.2,True,int(cl((t-a-.25)/.2,0,5)));v,p=view(im,*keys(t,[(a,(122,206,1.24)),(c['empty'],(88,170,1.62))]));LB(v,t,a+.05,c['empty']-.05,'AFTER A MOLE','KEEP COUNTING',None,GRN)
    elif t<c['num']:
        a=c['empty'];b=c['isnt'];im,w=wimg(0);motes(im,t);dx,dy=shake(t-b-.05,5);ribbon(im,t,250,ss(t,a+.1,a+.45),ss(t,b+.05,b+.45));v,p=view(im,*[u+z for u,z in zip(keys(t,[(a,(150,254,1.34)),(b,(150,254,1.24)),(c['num'],(150,258,1.16))]),(dx,dy,0))]);LB(v,t,a+.05,c['num']-.05,'AN EMPTY WOMB',"ISN'T THE FINISH",None,RED)
        if t>b:v=redge(v,t)
    else:
        a=c['num'];im=machine(t,flat,2.6,True);txt(im,(48,146),'NORMAL',VT(32),(24,110,82),'lm');n=int(cl((t-a-.05)/.17,0,6))
        for i in range(n):q=t-a-.05-.17*(i+1);X=62+i*24;tick(im,X,84-4*abs(math.sin(q*10))*math.exp(-q*5),1.15,(20,140,100));im[98:100,X-8:X+9]=(150,120,96)
        if t>a+1.05:flag(im,190,168,t,.9*ss(t,a+1.05,a+1.2)+.01)
        v,p=view(im,*keys(t,[(a,(150,214,1.20)),(LOOP,(150,262,1.12))]));LB(v,t,a+.05,LOOP-.06,'A NUMBER THAT','STAYS NORMAL IS',None,GRN)
    return cuts(v,t,C,['why','never','nobaby','wild','two','now','after','stay','may','see','each','so','left','reach','test','look','gtn','low','kids','keep','empty','num'])
if __name__=='__main__':main('headcount',frame,DUR,sys.argv)
