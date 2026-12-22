"""5 cm for four hours. We go down to the door: it softens and thins before it opens. Look again in two hours."""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowdoor')
from kit import *
import kit
from facepe import paint
_b=kit._b;A_='/home/claude/px/vid/slowdoor/a/';pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
X,Y=X_,Y_;RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(22,14,30)
C,DUR=cues('slowdoor',dict(four=('four hours',0,-.02),still=('still five',0,-.03),why=('so why',0,-.08),go=('go down',0,-.08),lab=('when labor',0,-.08),long=('long thick',0,-.04),thick=('thick and',0,-.04),closed=('closed before',0,-.04),bef=('before it',0,-.08),soft=('soften and',0,-.05),thin=('thin out',0,-.05),real=('thats real',0,-.05),num=('and the number',0,-.08),then=('then the',0,-.08),pull=('they pull',0,-.06),head=('around the',0,-.05),fast=('thats the fast',0,-.06),same=('and it doesnt',0,-.08),flat=('so one flat',0,-.08),oper=('operate if',0,-.06),well=('if mother',0,-.08),bab=('baby are',0,-.05),look=('its a reason',0,-.06),two=('in two hours',0,-.06),sq=('is the womb',0,-.08),lie=('how is',0,-.08),room=('is there room',0,-.08),less=('less than',0,-.07),delay=('now its',0,-.06),sen=('a senior',0,-.08),exam=('examines her',0,-.08),brk=('they may',0,-.08),drip=('or start',0,-.08),stre=('strengthen the',0,-.06),cs=('a caesarean',0,-.08),ifall=('if at',0,-.05),pas=('two hours pass',0,-.08),sev=('seven cen',0,-.04) if 0 else ('seven centimeters',0,-.04),door=('the door was',0,-.08),ready=('it was getting',0,-.08)),1.25)
LOOP=DUR-.50
D_=pk('door');PP=pk('people');RM=pk('room');MI=pk('misc')
TEAL=(60,214,190);GOL=(255,196,84);HOT=(255,86,96)
def L_(a):return (a[...,:3],a[...,3]>0)
NEAR=[dict(cav=L_(d['cav']),wall=L_(d['wall']),bag=L_(d['bag']),os=d['os'],d=d['d'],lip=d['lip'],ro=d['ro']) for d in D_['near']];FAR=[dict(cav=L_(d['cav']),wall=L_(d['wall']),bag=L_(d['bag']),os=d['os'],d=d['d']) for d in D_['far']]
HEAD=[L_(a) for a in D_['head']];FET=[L_(a) for a in D_['fet']];del D_
_r=np.random.default_rng(5);MOT=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(3,11),_r.uniform(0,6.3),int(_r.integers(3))) for _ in range(46)]
# ---------------------------------------------------------------- instruments
def dial(v,cx,cy,r,val,hot=None,num=True,zone=None):
    """round gauge, 0 to 10 cm, sweep 270 degrees"""
    cx,cy,r=int(cx),int(cy),int(r)
    if cy+r<4:return
    A=lambda q:math.radians(135+27*q);P=lambda q,k:(int(round(cx+math.cos(A(q))*r*k)),int(round(cy+math.sin(A(q))*r*k)))
    cv2.circle(v,(cx+3,cy+4),r+2,(8,6,14),-1);cv2.circle(v,(cx,cy),r+2,OL,-1);cv2.circle(v,(cx,cy),r,(120,134,150),-1);cv2.ellipse(v,(cx,cy),(r-1,r-1),0,170,280,(226,234,240),max(1,r//16));f=int(r*.88);cv2.circle(v,(cx,cy),f+1,OL,-1)
    y0,y1,x0,x1=max(0,cy-f),min(VH,cy+f+1),max(0,cx-f),min(VW,cx+f+1);k=np.hypot(X[y0:y1,x0:x1]-cx,Y[y0:y1,x0:x1]-cy)<=f;v[y0:y1,x0:x1][k]=CREAM[y0:y1,x0:x1][k]
    if zone:cv2.ellipse(v,(cx,cy),(int(r*.70),int(r*.70)),0,135+27*zone[0],135+27*zone[1],zone[2],max(3,int(r*.13)))
    for i in range(11):cv2.line(v,P(i,.84),P(i,.66 if i%5==0 else .74),(40,30,50),2 if r>40 or i%5==0 else 1)
    if r>=90:
        for i in(0,5,10):x,y=P(i,.50);txt(v,(x,y),str(i),VT(32),(40,30,50),'mm')
    if r>=90:txt(v,(cx,cy+int(r*.62)),'CM',VT(32),(120,60,70),'mm')
    c=hot or (206,36,56);a=P(val,.76);b=P(val,-.20);cv2.line(v,b,a,(60,8,20),max(3,r//11));cv2.line(v,b,a,c,max(1,r//18));cv2.circle(v,(cx,cy),max(3,r//9),OL,-1);cv2.circle(v,(cx,cy),max(2,r//12),(230,190,90),-1)
def ctag(v,cx,y,val):
    x,y=int(cx)-29,int(y);w,h=58,26
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=OL;v[y:y+h,x:x+w]=(122,20,40);v[y:y+2,x:x+w]=(255,130,130);txt(v,(x+w//2,y+14),f'{int(val+.12)} CM',VT(32),(255,240,226),'mm')
def clock(v,cx,cy,r,h,fast=0):
    cx,cy,r=int(cx),int(cy),int(r);P=lambda a,k:(int(round(cx+math.sin(a)*r*k)),int(round(cy-math.cos(a)*r*k)))
    cv2.circle(v,(cx+3,cy+4),r+2,(8,6,14),-1);cv2.circle(v,(cx,cy),r+2,OL,-1);cv2.circle(v,(cx,cy),r,(34,120,116),-1);cv2.ellipse(v,(cx,cy),(r-1,r-1),0,170,280,(140,226,206),max(1,r//16));f=int(r*.86);cv2.circle(v,(cx,cy),f+1,OL,-1);y0,y1,x0,x1=max(0,cy-f),min(VH,cy+f+1),max(0,cx-f),min(VW,cx+f+1);k=np.hypot(X[y0:y1,x0:x1]-cx,Y[y0:y1,x0:x1]-cy)<=f;v[y0:y1,x0:x1][k]=CREAM[y0:y1,x0:x1][k]
    for i in range(12):a=i*math.pi/6;cv2.line(v,P(a,.80),P(a,.62 if i%3==0 else .72),(40,30,50),2 if i%3==0 and r>30 else 1)
    m=h*2*math.pi
    if fast:cv2.ellipse(v,(cx,cy),(int(r*.6),int(r*.6)),0,math.degrees(m)-160,math.degrees(m)-90,(150,190,190),max(2,r//8))
    cv2.line(v,(cx,cy),P(m/12,.46),(24,18,34),max(2,r//9));cv2.line(v,(cx,cy),P(m,.70),(24,18,34),max(1,r//14));cv2.circle(v,(cx,cy),max(2,r//10),(206,36,56),-1)
_hp=lambda s,x,y:np.array([(x+s*math.sin(a)**3,y-s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in np.linspace(0,6.28,26)]).round().astype(np.int32)
_tn=[noise(1,900,s,k)[0] for s,k in((3,5),(12,6))]
def trace(v,t,x=72,y=28,w=130,h=48):
    """steady heartbeat of the baby on paper"""
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);p=v[y:y+h,x:x+w];p[:]=(12,26,32);p[18::7,:]=(18,46,50);o=int(t*22)%9
    for i in range(8-o if o<9 else 0,w,9):p[17:,max(0,i)]=(18,46,50)
    v[y:y+2,x:x+w]=TEAL;txt(v,(x+22,y+5),'BABY HEART',SK,(150,220,210));b=(t*2.35)%1;s=6+2.2*math.exp(-b*7);cv2.fillPoly(v,[_hp(s,x+11,y+10)],(250,80,100))
    i=np.arange(w-6);T=(t*22-(w-6-i)).astype(int)%900;yy=y+31-2.3*_tn[0][T]-1.7*_tn[1][T];c=np.stack([x+3+i,np.clip(yy,y+18,y+h-3)],1).round().astype(np.int32);cv2.polylines(v,[c],False,(16,90,84),3);cv2.polylines(v,[c],False,(120,250,210),1);cv2.circle(v,tuple(int(q) for q in c[-1]),2,(230,255,246),-1)
def hours(t):
    c=C;a=2+4*ss(t,c['four']-.1,c['still']-.02)
    if t>=c['lab']:a=6+(t-c['lab'])*.10
    if c['lab']<=t<c['flat']:a=9+3.2*ss(t,c['lab'],c['then'])+1.6*ss(t,c['then'],c['same'])
    if t>=c['flat']:a=6+2*ss(t,c['two']+.02,c['sq']-.12)
    if t>=c['pas']:a=6+2*ss(t,c['pas']+.05,c['sev']-.06)
    if t>=LOOP:a=2
    return a
def cm(t):
    c=C
    if t>=LOOP:return 0.
    if t<c['go']:q=t-.30;return 5*ss(t,.06,.28)+(.45*math.exp(-q*9)*math.sin(q*46) if q>0 else 0)
    if t<c['lab']:return 5.
    if t<c['bef']:return .4
    if t<c['then']:return .4+1.6*ss(t,c['bef']+.6,c['then'])
    if t<c['pull']:return 2.+.2*ss(t,c['then'],c['pull'])
    if t<c['flat']:return 2.2+5.0*ss(t,c['pull'],c['fast']+.1)+1.4*ss(t,c['fast'],c['same'])
    if t<c['less']:return 5.
    if t<c['pas']:return 5.+.4*ss(t,c['less']+.2,c['less']+1.0)
    if t>=c['ready']:return NEAR[int(round(4.*ss(t,c['ready']+.02,LOOP-.2)*10))]['d']
    q=t-c['sev'];return 5+2*ss(t,c['sev']-.04,c['sev']+.16)+(.4*math.exp(-q*8)*math.sin(q*42) if q>0 else 0)
def hud(v,t,k=0.,big=None):
    """k 1: large, over the hook; 0: tucked at the top"""
    val=cm(t);h=hours(t);f=(C['four']-.1<t<C['still']) or (C['two']<t<C['sq']-.1) or (C['pas']<t<C['sev'])
    if k<.7:trace(v,t,y=int(lp(28,-60,ss(k,0,.7))))
    dy=0
    if t<.24:dy=int(-190*(1-ss(t,-.12,.20)))
    if t>=LOOP:dy=-190
    dial(v,lp(37,72,k),lp(52,88,k)+dy,lp(29,56,k),val);ctag(v,lp(37,72,k),lp(82,132,k)+dy,val);clock(v,lp(235,205,k),lp(52,80,k),lp(27,46,k),h,f)
def arr(v,x,y,dx,dy,s=1.,c=GOL):
    """pixel arrow, tip at x,y"""
    n=math.hypot(dx,dy);u=np.array([dx,dy])/n;w=np.array([-u[1],u[0]]);p=np.array([x,y],float);q=[p,p-u*9*s+w*8*s,p-u*9*s+w*3.2*s,p-u*24*s+w*3.2*s,p-u*24*s-w*3.2*s,p-u*9*s-w*3.2*s,p-u*9*s-w*8*s];q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,True,OL,4);cv2.fillPoly(v,q,c)
def tick(v,x,y,q,c=TEAL,s=1.):
    if q<=0:return
    P=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w,cc in((8,OL),(4,c)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
def bracket(v,a,b,c=GOL,q=1.):
    a=np.array(a,float);b=np.array(b,float);m=(a+b)/2;a=m+(a-m)*q;b=m+(b-m)*q;n=np.array([-(b-a)[1],(b-a)[0]]);n=n/(np.hypot(*n)+1e-6)*6
    for w,cc in((5,OL),(2,c)):
        for p,r in((a,b),(a-n,a+n),(b-n,b+n)):cv2.line(v,tuple(int(i) for i in p.round()),tuple(int(i) for i in r.round()),cc,w)
# ---------------------------------------------------------------- the womb and its door
def paste(im,s,dx=0,dy=0):
    a,m=s
    if dx or dy:
        A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    cv2.copyTo(a,m.astype(np.uint8),im)
def motes(im,t):
    for x,y,s,p,k in MOT:
        yy=int((y-t*s)%H);xx=int(x+5*math.sin(t*.7+p))%W;im[yy:yy+1+k//2,xx:xx+1+k//2]=((70,170,150),(120,214,190),(44,120,108))[k]
def glow(im,m,q,t,y0=60,span=330):
    """a wave of tightening that runs down the muscle"""
    if q<=0:return
    f=((t*1.1)%1)*span+y0;w=np.exp(-((Y-f)/46.)**2)*.7+.45;k=m&(RIM<q*w);im[k]=np.minimum(255,im[k].astype(int)+[56,34,18]).astype(np.uint8)
def near(t,u,sq=0.,bag=True,dy=0.):
    im=BG.copy();motes(im,t);d=NEAR[int(round(cl(u/5)*50))];paste(im,d['cav'])
    for i in range(16):
        x,y,s,p,k=MOT[i];yy=int(120+(y*.4+t*s*.6)%200);xx=int(44+(x*.7+4*math.sin(t+p))%212)
        if d['cav'][1][yy,xx]:im[yy,xx]=(226,150,140)
    b=.5+.5*math.sin(t*2.2);paste(im,HEAD[int(round(b*2))],0,int(round(dy+4*sq)))
    if bag:paste(im,d['bag'],0,int(round(1.4*math.sin(t*3)+1.5*sq)) if d['d']>1.5 else 0)
    paste(im,d['wall']);glow(im,d['wall'][1]&(Y<322),sq,t);return im,d
def far(t,sq=0.,dim=None):
    im=BG.copy();motes(im,t);d=FAR[int(round(cl(sq)*6))];paste(im,d['cav']);paste(im,FET[int(t*2.6)%6],0,int(round(3*sq)));paste(im,d['bag'],0,int(round(sq*2)));paste(im,d['wall']);glow(im,d['wall'][1],sq*.8,t,30,400);return im,d
BG=ramp(np.clip(.26+.10*noise(H,W,30,2,3)+.05*noise(H,W,8,3,4)+.26*np.exp(-(((X-60)/120)**2+((Y-90)/170)**2))+.12*np.exp(-(((X-150)/120)**2+((Y-430)/60)**2)),0,.99),hx('04100f 08201f 0e3433 16504c 226e66 3a9084 6cb4a2'),.95).astype(np.uint8)
def cont(t,a,T=1.3):return max(0,math.sin(math.pi*(((t-a)/T)%1)))**1.4 if t>=a else 0.
# ---------------------------------------------------------------- people
_sc={}
def standing(im,who,i,x,y,sc=.80,night=0.):
    key=(who,i,round(sc,3))
    if key not in _sc:
        a,m=PP[who][i];h,w=m.shape;s=(int(w*sc),int(h*sc));b=cv2.resize(a,s,interpolation=0);k=cv2.resize(m.astype(np.uint8),s,interpolation=0)>0;b=np.pad(b,((2,2),(2,2),(0,0)));k=np.pad(k,2);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;b[o]=OL;hh=k.shape[0];q=k.copy();q[:hh-int(23*sc/.8)]=False;b[q]=(b[q]*.16+np.array([14,18,40])).astype(np.uint8);_sc[key]=(b,k|o)
    b,k=_sc[key];h,w=k.shape;x0,y0=int(x-w/2),int(y-h);xa,xb=max(0,x0),min(W,x0+w);ya,yb=max(0,y0),min(H,y0+h)
    if xb<=xa:return
    s=b[ya-y0:yb-y0,xa-x0:xb-x0];q=k[ya-y0:yb-y0,xa-x0:xb-x0]
    if night>0:s=np.clip(s*(1-night*np.array([.28,.28,.08])),0,255).astype(np.uint8)
    im[ya:yb,xa:xb][q]=s[q]
def scene(t,day,mid=(236,5),doc=None):
    im=RM['wall_night'].copy() if day<=0 else RM['wall_day'].copy()
    if 0<day<1:im=np.clip(RM['wall_night']*(1-day)+RM['wall_day']*day,0,255).astype(np.uint8)
    n=1-day
    if day<.5:                                               # stars blink
        for i in range(5):im[60+i*13,110+(i*37)%90]=(255,255,255) if int(t*4+i)%3 else (60,70,130)
    for i in range(10):x,y,s,p,k=MOT[i];xx=int(100+(x*.5+t*s)%150);yy=int(70+(y*.5+t*s*.5)%180);im[yy,xx]=np.minimum(255,im[yy,xx].astype(int)+50)
    if mid:standing(im,'mid',mid[1],mid[0],438+int(round(.7*math.sin(t*1.9))),.68,n)
    if doc:standing(im,'doc',doc[1],doc[0],440+doc[2],.72,n)
    b=int(round(1+math.sin(t*1.8)));f,m=RM['bed_night' if day<.5 else 'bed_day'][b]
    if 0<day<1:f=np.clip(RM['bed_night'][b][0]*(1-day)+RM['bed_day'][b][0]*day,0,255).astype(np.uint8)
    cv2.copyTo(f,m.astype(np.uint8),im);return im
_fc={}
FB=cv2.resize(RM['wall_day'][30:290,60:210],(W,H),interpolation=0);FB=(FB*.72).astype(np.uint8)
_fk={};d_=PP['face'][0];SKT=dict(gold=np.array([1.,1.,1.]),rose=np.array([1.08,1.14,1.18]),emer=np.array([.74,.68,.66]))
def face(t,kind='gold',smile=.35,worry=0.,gaze=(0,0),eye=.92,bg=None):
    e=.08 if (t%2.1)>1.98 else eye;key=(kind,round(smile,1),round(worry,1),round(gaze[0],1),round(gaze[1],1),e)
    if key not in _fc:d=PP['face'][0];_fc[key]=paint(d['ims'][kind],d['P'],d['face'],e,worry,(key[3],key[4]),1.,0.,smile,0.,.25)
    if key not in _fk:_fk[key]=1;q=_fc[key].copy();fm=d_['face'];q[fm]=np.clip(q[fm]*SKT[kind],0,255);_fc[key]=q
    d=PP['face'][0];im=(FB if bg is None else bg).copy();dy=int(round(1.5*math.sin(t*1.8)));m=np.roll(d['m'],dy,0).astype(np.uint8);im[cv2.dilate(m,np.ones((3,3)))>0]=OL;cv2.copyTo(np.roll(_fc[key],dy,0),m,im);return im
# ---------------------------------------------------------------- paper chart
def chart(t,pts,q,col=(206,36,56)):
    im=MI['chart'].copy();x0,x1,y0,y1=62,276,165,345;PT=[(x0+h*(x1-x0)/8,y1-c*(y1-y0)/10) for h,c in pts]
    for s,y in(('10',y0),('5',(y0+y1)//2),('0',y1)):txt(im,(x0-8,y),s,VT(32),(34,40,60),'rm')
    txt(im,(x0+56,y0-18),'CM',VT(32),(34,40,60),'lm');txt(im,(x1-32,y1+18),'HOURS',VT(32),(34,40,60),'rm')
    n=(len(PT)-1)*cl(q);P=[p for i,p in enumerate(PT) if i<=n];i=int(n)
    if i<len(PT)-1:P.append(tuple(lp(PT[i][j],PT[i+1][j],n-i) for j in(0,1)))
    A=[np.array(P).round().astype(np.int32)];cv2.polylines(im,A,False,(90,14,30),5);cv2.polylines(im,A,False,col,3)
    for j,p in enumerate(PT):
        if j<=n:x,y=int(p[0]),int(p[1]);[cv2.line(im,(x-4,y+a),(x+4,y-a),(34,20,44),3) for a in(-4,4)]
    tip=P[-1]
    # pencil that draws the line
    if q<1:
        a=np.array(tip);u=np.array([.55,-.83]);w=np.array([.83,.55])
        for d0,d1,r0,r1,c in((0,9,0,4,(60,44,50)),(7,20,4,8,(238,206,160)),(20,96,8,8,(236,170,40)),(96,104,8,8,(190,200,210)),(104,116,8,8,(230,110,120))):
            z=[np.array([a+u*d0-w*r0,a+u*d0+w*r0,a+u*d1+w*r1,a+u*d1-w*r1]).round().astype(np.int32)];cv2.fillPoly(im,z,c);cv2.polylines(im,z,True,OL,1)
        z=[np.array([a+u*20-w*8,a+u*20-w*3,a+u*96-w*3,a+u*96-w*8]).round().astype(np.int32)];cv2.fillPoly(im,z,(255,220,110))
    return im,tip
# ---------------------------------------------------------------- pelvis
def pelvis(t,q):
    im=BG.copy();motes(im,t);a,m,f=RM['pel'];oy=130;A=np.zeros((H,W,3),np.uint8);M_=np.zeros((H,W),np.uint8);F_=M_.copy();A[oy:oy+300]=a;M_[oy:oy+300]=m;F_[oy:oy+300]=f;im[cv2.dilate(M_,np.ones((3,3)))>0]=OL;cv2.copyTo(A,M_,im)
    s=FET[int(t*2.2)%6];paste(im,s,0,int(lp(-168,-92,q)+2*math.sin(t*2)));k=F_>0;im[cv2.dilate(F_,np.ones((3,3)))>0]=OL;im[k]=A[k];return im
def tile(v,i,on,x=226,y0=92):
    """three questions, three small signs"""
    y=y0+i*40;c=GOL if on else (74,110,112);v[y+2:y+36,x+2:x+36]=(6,6,10);v[y-1:y+33,x-1:x+33]=OL;v[y:y+32,x:x+32]=(18,64,66) if on else (12,30,34);v[y:y+2,x:x+32]=c;w=(255,244,220) if on else (110,140,140);cx,cy=x+16,y+17
    if i==0:
        cv2.circle(v,(cx,cy),5,w,1)
        for a in range(4):b=a*math.pi/2+math.pi/4;dx,dy=math.cos(b),math.sin(b);cv2.line(v,(int(cx+dx*14),int(cy+dy*14)),(int(cx+dx*8),int(cy+dy*8)),c if on else w,2)
    elif i==1:cv2.circle(v,(cx-2,cy+6),6,w,-1);cv2.ellipse(v,(cx+1,cy-4),(6,8),25,0,360,w,-1);cv2.circle(v,(cx+1,cy+6),1,(18,64,66),-1)
    else:cv2.ellipse(v,(cx,cy),(12,9),0,0,360,w,3);cv2.arrowedLine(v,(cx,cy-13),(cx,cy+12),c if on else w,2,tipLength=.35)
# ---------------------------------------------------------------- queue of steps
STEPS=['LOOK AGAIN','SENIOR DOCTOR','BREAK WATERS','START A DRIP']
def queue(v,t,a):
    for i,s in enumerate(STEPS):
        y=114+i*36;q=ss(t,a-.05+i*.06,a+.10+i*.06);x=int(lp(-230,24,q))
        if x<-200:continue
        xa=max(0,x);v[y+3:y+36,max(0,x+3):x+225]=(8,6,14);v[y-1:y+34,xa:x+223]=OL;v[y:y+33,xa:x+222]=CREAM[y:y+33,xa:x+222];v[y:y+33,xa:max(xa,x+28)]=(20,150,138);txt(v,(x+36,y+17),s,VT(32),(22,18,30),'lm');tick(v,x+5,y+13,(t-a-.12-i*.06)/.1,(236,255,246),.9)
    q=ss(t,a+.35,a+.7);y=290
    for j in range(4):
        yy=262+j*7
        if q>j/4:v[yy:yy+3,133:137]=(190,200,210)
    if q>0:
        k=BM[y:y+36,24:246]<q*.75;v[y:y+36,24:246][k]=(74,78,100);c=(200,206,222)
        for x in range(24,246,10):v[y:y+2,x:x+6]=c;v[y+34:y+36,x:x+6]=c
        for yy in range(y,y+36,10):v[yy:yy+6,24:26]=c;v[yy:yy+6,244:246]=c
        txt(v,(135,y+18),'CAESAREAN',VT(32),c,'mm')
# ---------------------------------------------------------------- the film
CAM0=(150,268,1.12);DR=(150,318,1.42)
def frame(t):
    c=C;t=float(t);XM=c['exam']+.18
    if t<c['why'] or t>=LOOP:                              # the hook: five, still five
        T=t if t<LOOP else 0.;day=ss(T,c['four']+.1,c['still']);im=scene(t,day);dx,dy=shake(T-.21,6);v,p=view(im,*[a+b for a,b in zip(keys(T,[(0,CAM0),(.9,(152,268,1.16)),(c['still'],(150,270,1.22)),(c['why'],(146,268,1.32))]),(dx,dy,0))]);hud(v,t if t<LOOP else LOOP,1.)
        if t<LOOP:
            LB(v,t,.05,c['four']-.03,'5 CENTIMETRES','');LB(v,t,c['four'],c['still']-.03,'4 HOURS LATER','',None,GOLD);LB(v,t,c['still'],c['why']-.05,'STILL 5','')
            if t>c['still']+.05:
                r=int(62+4*math.sin(t*12));cv2.circle(v,(72,88),r,(120,8,30),4);cv2.circle(v,(72,88),r,HOT,2);ctag(v,72,132,5)
            if .2<t<.27:v[:]=np.clip(v.astype(int)+40,0,255)
    elif t<c['go']:                                        # her calm face
        a=c['why'];im=face(t,'gold',.4,.25*(1-ss(t,a,a+.6)),(.18*math.sin(t*1.6),.05));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['go'],(150,250,1.28))]));hud(v,t,1-ss(t,a,a+.22));LB(v,t,a+.05,c['go']-.05,"SO WHY ISN'T",'SHE STUCK?')
    elif t<c['lab']:                                       # down to the door
        a=c['go'];m=a+.52
        if t<m:v,p=view(scene(t,1.),*keys(t,[(a,(150,268,1.3)),(m,(182,316,3.6))]));hud(v,t);k=ss(t,a+.2,m)
        else:im,d=far(t);v,p=view(im,*keys(t,[(m,(150,200,1.14)),(m+.35,(150,240,1.14)),(c['lab'],(150,398,2.5))]));hud(v,t)
        if t>m:LB(v,t,m+.05,c['lab']-.05,'THE DOOR','OF THE WOMB',p(150,414) if t>c['lab']-.45 else None,GRN)
    elif t<c['bef']:                                       # long, thick, closed
        a=c['lab'];im,d=near(t,0);v,p=view(im,*keys(t,[(a,(150,240,1.2)),(a+.7,(150,300,1.34)),(c['bef'],(150,322,1.52))]));hud(v,t);n,h_,z=c['long'],c['thick'],c['closed']
        LB(v,t,a+.05,n-.04,'WHEN LABOUR','STARTS',None,GRN);LB(v,t,n,h_-.03,'THE DOOR IS','LONG',None,GOLD);LB(v,t,h_,z-.03,'THICK','',None,GOLD);LB(v,t,z,c['bef']-.05,'AND CLOSED','',None,RED)
        if t>n:bracket(v,p(192,332),p(192,392),q=ss(t,n,n+.15),c=GOL if t<h_ else (150,130,90))
        if t>h_:bracket(v,p(151,404) if 0 else p(116,398),p(147,398),q=ss(t,h_,h_+.15),c=GOL if t<z else (150,130,90))
        if t>z:x,y=p(150,372);b=4*abs(math.sin(t*9));arr(v,x-6-b,y,1,0,.9,HOT);arr(v,x+6+b,y,-1,0,.9,HOT)
    elif t<c['num']:                                       # soften, thin out
        a=c['bef'];u=1.0*ss(t,c['soft']-.05,c['thin']-.05)+1.0*ss(t,c['thin']-.02,c['real']+.75);s=.55*cont(t,a+.1,1.0);im,d=near(t,u,s);v,p=view(im,*keys(t,[(a,(150,318,1.46)),(c['soft'],(150,338,1.80)),(c['thin'],(150,334,1.72)),(c['num'],(150,314,1.42))]));hud(v,t)
        if u>.05:                                          # where it used to be
            P=[p(q+15.5*(1 if q>150 else -1)*.0,y) for q,y in((116,334),(116,388),(124,394),(138,394),(146,388))];g=int(t*9)%2
            for sd in(1,-1):
                pts=np.array([(150+sd*dx,y) for dx,y in((34,338),(34,384),(28,393),(10,393),(4,386))],float);q=np.concatenate([np.linspace(pts[i],pts[i+1],5)[:-1] for i in range(4)])
                for j,(x,y) in enumerate(q):
                    if (j+g)%2 and u>1.02:xx,yy=p(x,y);v[yy-1:yy+1,xx-1:xx+2]=(150,220,206)
        LB(v,t,a+.05,c['soft']-.05,'BEFORE IT OPENS','',None,GRN);LB(v,t,c['soft'],c['thin']-.03,'IT SOFTENS','',None,(220,100,130));LB(v,t,c['thin'],c['real']-.04,'IT THINS OUT','',None,(220,100,130));LB(v,t,c['real'],c['num']-.05,"THAT'S","REAL WORK",None,GOLD)
        if t>c['real']:
            q=(t-c['real'])
            for sd in(-1,1):x,y=p(150+sd*46,374-22*((q*1.6)%1));arr(v,x,y,0,-1,.9)
    elif t<c['then']:                                      # the chart hardly moves
        a=c['num'];im,tip=chart(t,[(0,.6),(1,.9),(2,1.),(3,1.4),(4,1.5),(5,2.)],ss(t,a,c['then']-.25));v,p=view(im,*keys(t,[(a,(146,262,1.11)),(c['then'],(142,266,1.20))]));hud(v,t);LB(v,t,a+.05,c['then']-.05,'THE NUMBER','HARDLY MOVES',None,GOLD)
    elif t<c['pull']:                                      # contractions
        a=c['then'];s=cont(t,a+.12,.88);im,d=far(t,s);v,p=view(im,*keys(t,[(a,(150,270,1.10)),(c['pull'],(150,262,1.18))]));hud(v,t);LB(v,t,a+.05,c['pull']-.05,'NOW THE WOMB','FINDS ITS RHYTHM',None,GRN)
        if s>.15:
            for x,y,dx,dy in((94,172,.8,.6),(212,164,-.8,.6),(66,250,1,.1),(236,250,-1,.1)):q=p(x+dx*8*s,y+dy*8*s);arr(v,*q,dx,dy,1.)
    elif t<c['same']:                                      # the door is drawn up round the head
        a=c['pull'];u=2.05+2.0*ss(t,a,c['fast'])+.95*ss(t,c['fast'],c['same']-.1);s=.35+.65*cont(t,a,.8);im,d=near(t,u,s,dy=6*ss(t,a,c['same']));v,p=view(im,*keys(t,[(a,(150,300,1.40)),(c['head'],(150,284,1.32)),(c['fast'],(150,270,1.30)),(c['same'],(150,276,1.46))]));hud(v,t)
        LB(v,t,a+.05,c['head']-.03,'IT PULLS','THE DOOR UP',None,GRN);LB(v,t,c['head'],c['fast']-.04,'AROUND THE',"BABY'S HEAD",None,GOLD);LB(v,t,c['fast'],c['same']-.05,'THE FAST PART','')
        q=(t*1.9)%1
        for i in(0,1):
            lx,ly=d['lip'][i];sd=(-1,1)[i];arr(v,*p(lx+sd*24,ly-4-26*q),sd*.45,-1,1.)
    elif t<c['flat']:                                      # not the same number for every woman
        a=c['same'];v=(BG[20:20+VH,15:15+VW]*.8).astype(np.uint8);trace(v,t)
        for i,(kd,n) in enumerate((('rose',4),('gold',5),('emer',6))):
            x=4+i*89;q=ss(t,a-.03+i*.07,a+.12+i*.07);y=int(lp(-150,100,q))
            if y<-120:continue
            f=face(t+i*.7,kd,.35,0,(.1*math.sin(t*1.3+i),0));f=f[68:348,38:262];f=f[::1];s=cv2.resize(f,(84,105),interpolation=cv2.INTER_AREA);ya=max(0,y);v[max(0,y-2):y+107,x-2:x+86]=OL;v[ya:y+105,x:x+84]=s[ya-y:]
            T0=a+.55+i*.28;w=.5+(t-a)*.35;val=n-.8+.8*ss(t,a+.1,T0)+(9.3-n)*ss(t,T0,T0+.75);dial(v,x+42,252,38,val,zone=(n,9.6,(74,196,170)) if t>T0-.1 else None)
            if t>T0-.1:
                z=ss(t,T0-.1,T0+.03);yy=int(lp(340,300,z));v[yy+2:yy+36,x+23:x+65]=(6,6,10);v[yy-1:yy+33,x+20:x+64]=OL;v[yy:yy+32,x+21:x+63]=(18,64,66);v[yy:yy+2,x+21:x+63]=GOL;txt(v,(x+42,yy+17),str(n),VT(32),GOL,'mm')
        LB(v,t,a+.05,c['flat']-.05,'EVERY WOMAN','SPEEDS UP LATER' if 0 else 'IS DIFFERENT',None,GRN)
    elif t<c['well']:                                      # one flat line
        a=c['flat'];im,tip=chart(t,[(0,5),(1,5),(2,5),(3,5),(4,5)],ss(t,a+.05,a+.75));v,p=view(im,*keys(t,[(a,(146,262,1.11)),(a+.8,(140,262,1.20)),(c['well'],(138,262,1.23))]));hud(v,t);LB(v,t,a+.05,c['well']-.05,"ONE FLAT LINE",'',None,GOLD)
        if t>a+.85:z=card(v,t-a-.85,'CAESAREAN','NOW',262);cross(v,t-c['oper']+.02,*z)
    elif t<c['look']:                                      # mother well, baby well
        a=c['well'];v1,_=view(face(t,'gold',.75),150,226,1.12+.03*ss(t,a,c['look']));im,d=far(t);v2,_=view(im,150,330,1.25);v=np.zeros_like(v1);o=int(lp(240,0,ss(t,a-.02,a+.16)));v[:262]=v1[30:292];v[262:]=(20,14,30);k=ss(t,a+.02,a+.22);n=VH-266;o=int(n*(1-k));v[266+o:]=v2[166:166+n-o];v[266:]=(v[266:]*(.45+.55*ss(t,c['bab']-.1,c['bab']+.05))).astype(np.uint8);hud(v,t);tick(v,222,226,(t-a-.35)/.12,TEAL,1.4);tick(v,222,330,(t-c['bab']-.05)/.12,TEAL,1.4);LB(v,t,a+.05,c['look']-.05,'MOTHER AND BABY','ARE WELL',None,GRN)
    elif t<c['sq']:                                        # look again in two hours
        a=c['look'];b=c['two'];im=scene(t,1.);k=ss(t,b-.06,b+.14);v,p=view(im,*keys(t,[(a,(146,274,1.18)),(c['sq'],(144,272,1.28))]));v=(v*(1-.35*k)).astype(np.uint8)
        hud(v,t) if k<=0 else (trace(v,t),dial(v,37,52,29,5),ctag(v,37,82,5),clock(v,lp(235,135,k),lp(52,206,k),lp(27,92,k),hours(t),b<t<c['sq']-.12))
        LB(v,t,a+.05,b-.03,"IT'S A REASON",'TO LOOK AGAIN',None,GRN);LB(v,t,b,c['sq']-.05,'IN 2 HOURS','',None,GRN)
    elif t<c['less']:                                      # three questions
        i=0 if t<c['lie'] else 1 if t<c['room'] else 2
        if i==0:
            a=c['sq'];s=cont(t,a+.1,.75);im,d=far(t,s);v,p=view(im,*keys(t,[(a,(150,214,1.3)),(c['lie'],(150,218,1.14))]))
            if s>.1:
                for x,y,dx,dy in((94,176,.8,.6),(206,170,-.8,.6),(74,240,1,.1),(150,110,0,1)):arr(v,*p(x+dx*10*s,y+dy*10*s),dx,dy,1.1)
            hud(v,t);LB(v,t,a+.05,c['lie']-.05,'IS IT SQUEEZING','HARD ENOUGH?',None,GOLD)
        elif i==1:
            a=c['lie'];im,d=far(t);v,p=view(im,*keys(t,[(a,(150,250,1.2)),(c['room'],(156,304,1.62))]));hud(v,t);LB(v,t,a+.05,c['room']-.05,'HOW IS THE','BABY LYING?',None,GOLD)
        else:
            a=c['room'];v,p=view(pelvis(t,ss(t,a-.2,c['less'])),*keys(t,[(a,(150,250,1.14)),(c['less'],(150,270,1.2))]));hud(v,t);LB(v,t,a+.03,c['less']-.04,'IS THERE ROOM?','',None,GOLD)
        [tile(v,j,j==i) for j in range(3)]
    elif t<c['sen']:                                       # less than one more
        a=c['less'];z=c['delay'];v=(BG[20:20+VH,15:15+VW]*.9).astype(np.uint8);trace(v,t);clock(v,235,52,27,hours(t));q=ss(t,a-.05,a+.15);dx,dy=shake(t-z-.12,8);val=cm(t)+.06*math.sin(t*17)*(t>a+.6);dial(v,lp(37,135,q)+dx,lp(52,214,q)+dy,lp(29,116,q),val,zone=(5,6,(240,80,90)));LB(v,t,a+.05,z-.04,'LESS THAN','1 CM MORE?',None,RED)
        if t>z:
            u=ss(t,z,z+.12);x,y,w,h=33,334,204,52;hh=int(h*u);v[y+4:y+hh+4,x+4:x+w+4]=(8,6,14);v[y-2:y+hh+2,x-2:x+w+2]=OL;v[y:y+hh,x:x+w]=(214,34,54);v[y+3:y+5,x+3:x+w-3]=(255,140,140) if hh>8 else (214,34,54)
            if u>.9:txt(v,(x+w//2,y+27),'DELAY',VT(48),(255,244,236),'mm')
            if int(t*6)%2:edge(v,(224,30,50))
    elif t<c['brk']:                                       # senior doctor
        a=c['sen'];b=XM
        if t<b:q=ss(t,a-.1,b);x=lp(330,196,q);bob=int(round(-2*abs(math.sin((t-a)*11))*(1-ss(t,b-.2,b))));v,p=view(scene(t,1.,None,(x,5,bob)),*keys(t,[(a,(158,276,1.2)),(b,(172,262,1.46))]));hud(v,t);LB(v,t,a+.05,c['brk']-.05,'A SENIOR DOCTOR','EXAMINES HER',None,GRN)
        else:
            im=MI['belly'].copy();q=(t-b);px=7*math.sin(q*5);pr=max(0,math.sin(q*7));ha,hm=MI['rub'];put(im,(ha*0+30).astype(np.uint8),hm,176+px,296+10,.86,0,.45);put(im,ha,hm,168+px,290+4*pr+int(60*(1-ss(t,b-.05,b+.15))),.86*(1-.02*pr));v,p=view(im,*keys(t,[(b,(150,262,1.14)),(c['brk'],(154,262,1.26))]));hud(v,t);LB(v,t,a+.05,c['brk']-.05,'A SENIOR DOCTOR','EXAMINES HER',None,GRN)
    elif t<c['drip']:                                      # the waters
        a=c['brk'];z=a+.42;im,d=near(t,3.,.3,bag=t<z);xo,yo=d['os'];q=t-z;yb=yo+20
        yt=lp(H+20,yb-3,ss(t,a-.05,z-.02))+(max(0,q)*150 if q>.08 else 0)      # slim hook, comes from below
        P=np.array([(xo+18,yt),(xo+26,yt+34),(xo+36,yt+160)]).round().astype(np.int32)
        for w,cc in((9,OL),(6,(214,224,232)),(2,(255,255,255))):cv2.polylines(im,[P],False,cc,w)
        cv2.circle(im,(int(xo+15),int(yt+2)),3,(214,224,232),-1)
        if q>0:
            r=np.random.default_rng(8)
            for i in range(130):
                s0=r.uniform(0,.42);vx=r.uniform(-26,26);x0=xo+r.uniform(-40,40)*(1-s0);g=q-s0;R=r.uniform(1.6,4.6)
                if g>0:x,y=x0+vx*g,yo+2+40*g+430*g*g;_b(im,x,y,R,hx('163454 28587c 4484a4 74b0c4 b0dce0 f2ffff'),(8,30,50)) if y<H+4 else 0
        dx,dy=shake(q,5);v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(150,330,1.7)),(z,(150,338,1.8)),(c['drip'],(150,350,1.5))]),(dx,dy,0))]);hud(v,t);LB(v,t,a+.03,c['drip']-.04,'MAY BREAK','THE WATERS',None,BLU)
    elif t<c['cs']:                                        # the drip
        a=c['drip'];b=c['stre']
        if t<b:
            im=MI['bag'].copy();q=((t-a)*2.2)%1;y=290+46*q*q;_b(im,150,y,4,hx('163454 28587c 4484a4 74b0c4 b0dce0 f2ffff'),(8,30,50));txt(im,(146,152),'OXYTOCIN',SK,(20,50,90),'mm')
            for i in range(3):yy=int(376+((t*60+i*48)%140));im[yy:yy+6,149:152]=(250,255,255)
            rr=int(14*(1-q));cv2.ellipse(im,(150,339),(max(1,int(18*((q+.3)%1))),2),0,0,360,(255,255,255),1);v,p=view(im,*keys(t,[(a,(150,214,1.16)),(b,(150,250,1.26))]));hud(v,t);LB(v,t,a+.05,b-.03,'OR START','A DRIP',None,BLU)
        else:
            s=cont(t,b,.72);im,d=far(t,s);v,p=view(im,*keys(t,[(b,(150,240,1.28)),(c['cs'],(150,250,1.14))]));hud(v,t)
            if s>.1:
                for x,y,dx,dy in((94,172,.8,.6),(212,164,-.8,.6),(66,250,1,.1),(236,250,-1,.1)):arr(v,*p(x+dx*14*s,y+dy*14*s),dx,dy,1.+.7*s)
            LB(v,t,b,c['cs']-.05,'STRONGER','CONTRACTIONS',None,GRN)
    elif t<c['pas']:                                       # caesarean is last in the queue
        a=c['cs'];v,p=view(scene(t,1.),*keys(t,[(a,(150,250,1.3)),(c['pas'],(150,250,1.4))]));v=(v*.42).astype(np.uint8);queue(v,t,a);hud(v,t);LB(v,t,a+.75,c['pas']-.05,'LATER,','IF AT ALL',None,GOLD)
    elif t<c['door']:                                      # two hours pass: seven
        a=c['pas'];b=c['sev'];k=ss(t,a-.05,a+.16);dx,dy=shake(t-b-.10,6)
        if t<b:im=scene(t,1.);v,p=view(im,*keys(t,[(a,(150,268,1.14)),(b,(146,270,1.26))]))
        else:v,p=view(face(t+.9,'gold',.8,0,(0,.05)),*keys(t,[(b,(150+dx,210+dy,1.14)),(c['door'],(150,206,1.20))]))
        hud(v,t,k);LB(v,t,a+.05,b-.03,'2 HOURS PASS','',None,GOLD);LB(v,t,b,c['door']-.05,'7 CENTIMETRES','',None,GRN)
        if t>b+.1:r=int(62+4*math.sin(t*12));cv2.circle(v,(72,88),r,OL,4);cv2.circle(v,(72,88),r,TEAL,2);ctag(v,72,132,7)
    else:                                                  # never stuck, getting ready
        a=c['door'];b=c['ready']
        if t<b:u=4.;s=.4*cont(t,a,1.2)
        else:u=4.*ss(t,b+.02,LOOP-.2);s=.5
        im,d=near(t,u,s,dy=4*u/4);v,p=view(im,*keys(t,[(a,(150,290,1.7)),(b,(150,272,1.4)),(b+.05,(150,318,1.45)),(LOOP,(150,276,1.40))]));hud(v,t);LB(v,t,a+.05,b-.04,'THE DOOR WAS','NEVER STUCK',None,GRN);LB(v,t,b,LOOP-.08,'IT WAS','GETTING READY',None,GRN)
    return cuts(v,t,C,['why','go',c['go']+.52,'lab','bef','num','then','pull','same','flat','well','look','sq','lie','room','less','sen',C['exam']+.18,'brk','drip','stre','cs','pas','sev','door','ready',LOOP])
if __name__=='__main__':main('slowdoor',frame,DUR,sys.argv)
