"""His cancer is in the food pipe. The wire to his voice box runs through his chest."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/longwire']
from scen import *
from scen import _r
C,DUR=cues('longwire',dict(nob=('nobody touched',0,-.08),so=('so where',0,-.08),voi=('voice go',0,.0),box=('your voice',0,-.10),exp=('youd expect',0,-.10),down=('straight down',0,-.10),doesnt=('it doesnt',0,-.05),left=('on the',0,-.05),past=('runs right',0,-.05),into=('into the',0,-.08),hook=('it hooks',0,-.10),big=('biggest',0,-.10),climb=('and then',0,-.05),pipe=('and it',0,-.08),beside=('right beside',0,-.05),look=('now look',0,-.10),reach=('it has',0,-.05),swell=('they swell',0,-.05),sq=('squeeze the',0,-.10),stop=('the signal',0,-.08),cord=('one vocal',0,-.10),still=('hangs still',0,-.05),other=('and the',0,-.05),meet=('to meet',0,-.05),air=('air leaks',0,-.06),whis=('all thats',0,-.10),lar=('you could',0,-.05),but=('but food',0,-.04),lose=('hes losing',0,-.05),now=('and now',0,-.05),means=('it means',0,-.10),near=('probably',0,-.05),scan=('so scan',0,-.10),again=('again before',0,.0),bef=('plans an',0,-.22),op=('operation',0,-.05),his=('his voice',1,-.10),line=('the line',0,-.10),dead=('dead in',0,-.05)),tail=1.0)
c=C;END=DUR-.40
MAP,SML,HK,BX,TOR=[Set(pk(n),g,s) for n,g,s in(('map',(190,820,150),3),('small',(150,390,80),4),('hook',(150,330,150),6),('box',(150,240,130),7),('tor',(165,250,90),8))]
ND=pk('node');NS=[]
for b,w in ND['st']:
    q=dusk(*b['m'].shape,9,(170,260,150));q[b['m']]=b['im'][b['m']];NS.append((q,b['z'],w,b['pid'],b['ids']))
class _N:road=ND['road']
LX=pk('lx');XT=pk('x')
def add(a,b):return [i+j for i,j in zip(a,b)]
def pp(S,p,n):return p(*S.pts[n])
# ---------------------------------------------------------------- him
def mouthk(t,t0,d=.5):q=t-t0;return cl(q/.07)*(1-ss(q,d,d+.25)) if q>=0 else 0.
PIPE=dusk(300,230,5,(150,180,80));PIPE[XT['pipe']['m']]=XT['pipe']['im'][XT['pipe']['m']]
def hook(t,loop=False):
    n,s,v_=c['nob'],c['so'],c['voi'];mo=max(mouthk(t,.0,.75) if t<n else 0,.75*mouthk(t,s+.05,.9));
    if t<.07 and not loop:mo=.5+.5*t/.07
    im=person(t,mo,worry=.3+.6*ss(t,s,s+.3),brow=(.35,.35) if t<n else (.15,.15))
    voice(im,*MOU,t,.02,1.,.30,250);voice(im,*MOU,t,.24,.85,.24,220);voice(im,*MOU,t,s+.18,.40,.13,170);voice(im,*MOU,t,v_+.10,.26,.10,120)
    dx,dy=shake(t-.33,3);z=keys(t,[(0,(190,250,1.26)),(.55,(190,258,1.18)),(.92,(190,352,1.24)),(n-.10,(190,362,1.30)),(n+.28,(190,300,1.75)),(s,(190,296,1.85)),(s+.3,(190,244,1.34)),(c['box'],(190,238,1.5))]);v,p=viewL(im,*add(z,(dx,dy,0)))
    k=ss(t,.80,1.0)*(1-ss(t,n-.06,n+.10))
    if k>0:
        x,y=p(190,434);tx,ty=XT['pipe']['tum'];y=min(y,300);lens(v,PIPE,x,y,58,tx-14,ty+4,k,.78+.05*math.sin(t*4));
        if k>.9:ring(v,x+8,y-4,30,t,CORAL)
    if n<t<s+.05:x,y=p(190,316);ring(v,x,y,44,t,(120,240,200));tick(v,x+50,y-36,t-n-.42,1.3)
    gauge(v,t,1-.82*ss(t,.26,.62)-.10*ss(t,v_,v_+.3));LB(v,t,.03,n-.04,'THE CANCER IS IN','HIS FOOD PIPE');LB(v,t,n+.02,s-.04,'NOBODY TOUCHED','HIS THROAT',None,TEAL);LB(v,t,s,c['box']-.03,'SO WHERE DID','HIS VOICE GO?');return v
# ---------------------------------------------------------------- the box and its wire
def rings_(v,x,y,t,k=1.):
    for i in range(3):
        q=(t*1.5+i/3)%1;r=int(20+90*q);a=np.linspace(-2.5,-.64,30);rr=r+3*np.sin(a*14+t*20);P=[np.stack([x+rr*np.cos(a),y+rr*np.sin(a)*.8],1).astype(np.int32)]
        for w,cc in((6,(30,10,30)),(3,(255,214,130) if q<.65 else (170,110,110))):cv2.polylines(v,P,False,cc,w)
def boxs(t):
    a=c['box'];ps=[.86+.14*((t*1.35+i/2)%1) for i in range(2)];im=scene_(BX,t,ps,None,'b',.0042,wid=.007,R=30);v,p=viewL(im,*keys(t,[(a,(160,280,.93)),(a+.9,(180,300,1.05)),(c['exp'],(200,310,1.22))]));x,y=pp(BX,p,'end')
    f=max(0,1-((t*1.35*2)%1)*3);ring(v,x,y,20+8*f,t,MINT);rings_(v,*p(118,60),t);gauge(v,t,1.);LB(v,t,a+.02,c['exp']-.04,'YOUR VOICE BOX','IS RUN BY A WIRE',None,(200,120,60));return v
def dash(im,P,k,t,col,brk=0.):
    P=np.array(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=int(L[-1]*k/9)
    for i in range(n):
        s=np.array([np.interp(i*9+o,L,P[:,j]) for o in(0,5) for j in(0,1)]).reshape(2,2)
        if brk>0:s=s+np.array([(PR_[i%90,0]-.5)*70,(PR_[i%90,1]-.2)*60+160*brk])*brk
        for w,cc in((6,(30,10,30)),(3,col)):cv2.line(im,tuple(s[0].astype(int)),tuple(s[1].astype(int)),cc,w)
def expect(t):
    a,d,n=c['exp'],c['down'],c['doesnt'];S=SML;im=S.base['b'].copy();k=ss(t,d-.30,d+.55);br=max(0,t-n-.12);sx,sy=at(S,0);ex,ey=S.pts['box'];show=t>n+.30
    if show:im=scene_(S,t,[(t-n-.3)*1.1],None,'b',.0085,wid=.03,R=14)
    if br<.8:dash(im,[(sx-10,sy),(sx-34,sy+30),(ex+2,ey-30)],k,t,(255,240,190),br)
    halo(im,sx,sy,24,(255,220,150),.5+.3*math.sin(t*7));v,p=viewL(im,*keys(t,[(a,(150,160,1.3)),(d+.3,(150,200,1.24)),(n,(150,216,1.24)),(c['left'],(150,270,1.12))]))
    if k>=1 and br<=0:arrow(v,*p(ex+2,ey-22),0,14)
    x,y=p(ex+3,ey-62)
    if t>n:cross(v,t-n,x-26,y-26,52,52) if t<n+.42 else None
    gauge(v,t,1.);LB(v,t,a+.02,n-.02,"YOU'D EXPECT IT",'STRAIGHT DOWN',None,(200,120,60));LB(v,t,n,c['left']-.02,"IT DOESN'T",'');return v
# ---------------------------------------------------------------- follow it
UB=.375                                                    # level of the voice box
def ulead(t):return keys(t,[(c['left'],(.10,)),(c['past'],(.24,)),(c['into']-.1,(.46,)),(c['hook'],(.60,))])[0]
def follow(t):
    a,b,i=c['left'],c['past'],c['into'];u=ulead(t);S=MAP;im=scene_(S,t,[u]+[u-.16*k for k in(1,2) if u-.16*k>0],None,'b',.0062,wid=.016,R=26);x,y=at(S,u);bx,by=S.pts['box'];w=np.exp(-((u-.36)/.07)**2);v,p=viewL(im,lp(x-22,(x+bx)/2,w),y+30,lp(1.55,1.45,w)-.1*ss(t,i,i+.6))
    if b+.25<t<i+.0:x1,y1=p(bx,by);ring(v,x1,y1,40,t,(120,220,240))
    if t<b:arrow(v,p(x+44,y)[0],p(x,y)[1]+10,0,34)
    gauge(v,t,1.);LB(v,t,a+.02,b-.03,'ON THE LEFT','',None,(200,120,60));LB(v,t,b,i-.03,'IT RUNS PAST','THE VOICE BOX',None,(200,120,60));LB(v,t,i,c['hook']-.04,'INTO THE CHEST','',None,(200,120,60));return v
def under(t):
    a,g,b=c['hook'],c['big'],c['climb'];S=HK;u=keys(t,[(a,(.56,)),(a+.55,(.640,)),(b-.2,(.735,)),(b,(.76,))])[0];be=max(0,math.sin(t*7.5))**4;im=scene_(S,t,[u,u-.10,u-.2],None,'b',.0042,hl=(0,(255,200,140),.55*be*ss(t,g,g+.2)+.0),wid=.010,R=30)
    x,y=at(S,u);v,p=viewL(im,*keys(t,[(a,(200,300,1.2)),(a+.55,(200,404,1.55)),(b-.3,(190,408,1.75)),(b,(176,370,1.6))]))
    if t<b:x,y=p(*S.pts['hook']);ring(v,x,y-8,34,t,MINT)
    gauge(v,t,1.);LB(v,t,a+.02,g-.03,'IT HOOKS UNDER','',None,(200,120,60));LB(v,t,g,b-.04,'THE BIGGEST','ARTERY IN YOU' if 0 else 'ARTERY',p(158,322),RED);return v
def climb(t):
    a,b=c['climb'],c['pipe'];S=MAP;u=keys(t,[(a,(.735,)),(b-.35,(.985,)),(b,(1.,))])[0];im=scene_(S,t,[u,u-.12,u-.24],None,'b',.0062,wid=.016,R=26);x,y=at(S,u);v,p=viewL(im,x-6,y+10,keys(t,[(a,(2.0,)),(b,(1.7,))])[0]);X,Y=p(x+30,y)
    arrow(v,min(X,240),Y-22,0,-30,MINT);gauge(v,t,1.);LB(v,t,a+.02,b-.04,'THEN IT CLIMBS','ALL THE WAY UP',None,(200,120,60));return v
def pipe(t):
    a,b=c['pipe'],c['beside'];S=HK;ps=[.70+.30*((t*.9+i/3)%1) for i in range(3)];im=scene_(S,t,ps,None,'b',.0042,hl=(3,(255,200,150),.22+.30*(.5+.5*math.sin(t*9))),wid=.010,R=24)
    # a mouthful slides down the food pipe
    v,p=viewL(im,*keys(t,[(a,(170,250,1.35)),(b,(190,190,1.7)),(c['look'],(196,180,1.9))]));x,y=p(222,170);gauge(v,t,1.);arrow(v,x+4,y,-34,0);LB(v,t,a+.02,c['look']-.04,'RIGHT BESIDE','THE FOOD PIPE',None,(200,90,80));return v
# ---------------------------------------------------------------- the glands
def gs(t):return keys(t,[(c['reach']+.15,(0,)),(c['swell']-.10,(5.2,)),(c['swell'],(5.2,)),(c['swell']+.45,(9,)),(c['sq'],(9.5,)),(c['sq']+.55,(13,))])[0]
UP=.848
def node_(t,i=None,dead=False,tint=0.):
    i=int(round(gs(t))) if i is None else i;q,z,w,pid,ids=NS[i];im=q.copy();thr=.5+.5*math.sin(t*6)
    if t<c['swell']+.2 or tint:k=(pid==ids[0])&(BB9[:im.shape[0],:im.shape[1]]<max(tint,.10+.22*thr))&(np.hypot(_NY-ND['pts']['tum'][1],0*_NX)<66);im[k]=u8(im[k]*.6+np.array([255,120,110])*.45)
    st=c['stop'];ps=[.62+.40*((t*.62+j/4)%1) for j in range(4)]
    if t>c['sq']+.25 or dead:ps=[p for p in ps if p<UP]
    dk=(UP,1.01) if (t>st or dead) else None
    if not dead and c['sq']<t<st+.0:                       # stutter: signals get through less and less
        pass
    for p in ps:halo(im,*at(_N,p),26,MINT,.5)
    rope(im,w,z,t,ps,dk,.0042,.008);
    if t>c['sq']+.25 or dead:
        x,y=at(_N,UP);e=(t*2.6)%1
        for j in range(7):a=PR_[j,0]*6.28+int(t*2.6);r=6+26*e;cv2.line(im,(int(x+r*math.cos(a)),int(y+r*math.sin(a))),(int(x+(r+6)*math.cos(a)),int(y+(r+6)*math.sin(a))),(255,214,120) if e<.6 else (190,90,90),2)
    motes(im,t);return im
_NY,_NX=np.mgrid[0:560,0:330].astype(float)
def spreadp(im,t,t0,t1):
    """crumbs of the growth drift into the glands"""
    if t<t0:return
    a=np.array(ND['pts']['tum'])+(-8,-20)
    for j in range(26):
        q=((t-t0)*1.0+PR_[j,0])%1
        if t-t0<PR_[j,0]*.6:continue
        b=ND['nod'][j%4];m=(a+b)/2+np.array([22*(PR_[j,1]-.5),-20]);s=a+(PR_[j,2:4]-.5)*26;p=s*(1-q)**2+2*m*q*(1-q)+b*q*q;x,y=int(p[0]),int(p[1]);im[y-3:y+3,x-3:x+3]=(50,12,46);im[y-2:y+2,x-2:x+2]=(255,196,176);im[y-2:y,x-2:x]=(255,244,226)
def glands(t):
    a,r,s,q,e=c['look'],c['reach'],c['swell'],c['sq'],c['stop'];im=node_(t)
    if r<t<s+.2:spreadp(im,t,r+.02,s)
    dx,dy=shake(t-q-.12,4);dx+=.8*math.sin(t*50)*(q<t<e);z=keys(t,[(a,(196,350,1.6)),(r,(210,330,2.1)),(r+.5,(160,260,1.5)),(s,(150,240,1.6)),(q,(136,220,1.9)),(e,(128,206,2.15)),(e+.75,(116,110,1.75))]);v,p=viewL(im,*add(z,(dx,dy,0)))
    if q+.1<t<e+.1:
        for j,(u,sd) in enumerate(((.872,1),(.822,1),(.862,-1),(.812,-1))):x,y=p(*ND['nod'][[3,1,2,0][j]]);o=5*math.sin(t*14);arrow(v,x-sd*4+sd*o,y,-sd*24,0)
    gauge(v,t,1-.92*ss(t,e,e+.45));L=ND['pts']['tum'];LB(v,t,a+.02,r-.03,'NOW LOOK AT','THE CANCER',p(L[0]+50,L[1]+16));LB(v,t,r,s-.03,'IT HAS REACHED','THE GLANDS',None,(170,50,140));LB(v,t,s,q-.03,'THEY SWELL','',None,(170,50,140));LB(v,t,q,e-.03,'THEY SQUEEZE','THE WIRE');LB(v,t,e,c['cord']-.04,'THE SIGNAL','STOPS');return v
# ---------------------------------------------------------------- one cord hangs still
def airs(im,t,g,n=34,k=1.):
    a,b,c_=g['a'],g['b'],g['c'];cx,cy=(a[0]*.36+b[0]*.32+c_[0]*.32),(a[1]*.36+b[1]*.32+c_[1]*.32)
    for j in range(int(n*k)):
        q=(t*1.25+PR_[j,0])%1;an=PR_[j,1]*6.28;r=6+150*q**1.6;x=cx+(PR_[j,2]-.5)*26+r*math.cos(an);y=cy+(PR_[j,3]-.5)*44+r*math.sin(an);s=int(2+4*q);x,y=int(x),int(y)
        if 3<x<326-s and 3<y<556-s:
            cl_=(226,250,255) if q<.6 else (150,196,216);cv2.circle(im,(x,y),s+1,(40,20,60),1);cv2.circle(im,(x,y),s,cl_,1);im[y-1:y+1,x-s//2:x-s//2+2]=(255,255,255)
def cords(t):
    a,s,o,m,r=c['cord'],c['still'],c['other'],c['meet'],c['air'];x=.5+.5*math.cos((t-a)*(9 if t<o else 7));
    if t>m:x=.12+.12*math.sin(t*22)
    g=LX['bad'][int(round(x*8))];im=g['im'].copy();L=g['c'];A=g['a']
    # the still cord turns grey
    k=np.zeros(im.shape[:2],np.uint8);cv2.line(k,(int(A[0]+5),int(A[1]-3)),(int(L[0]+8),int(L[1]-4)),1,24);yy=(k>0)&~g['gap']&(BB9[:560,:330]<.9*ss(t,s-.15,s+.15)+.0);lum=(im@np.array([.3,.59,.11]))[...,None];im[yy]=u8(lum*np.array([.62,.60,.82]))[yy]
    if t>m-.1:airs(im,t,g,40,ss(t,m-.1,r+.3))
    dx=1.2*math.sin(t*60)*(t>r);v,p=viewL(im,*keys(t,[(a,(165,290,1.0)),(s,(176,312,1.35)),(o,(170,318,1.5)),(r,(166,318,1.62)),(c['whis'],(165,300,1.25))]));v=np.roll(v,int(dx),1);gauge(v,t,.10)
    if o-.0<t<m+.4:x_,y_=p((g['b'][0]+A[0])/2-34,(g['b'][1]+A[1])/2);arrow(v,x_+8*(1-x),y_,24,0)
    LB(v,t,a+.02,o-.04,'ONE VOCAL CORD','HANGS STILL',p((L[0]+A[0])/2+8,(L[1]+A[1])/2),(110,110,150));LB(v,t,o,r-.03,'THE OTHER HAS','NOTHING TO MEET',None,(200,120,60));LB(v,t,r,c['whis']-.04,'AIR LEAKS','BETWEEN THEM',None,BLU);return v
def whisper(t):
    a=c['whis'];im=person(t,.32+.12*math.sin(t*13),worry=.8,brow=(.25,.25),gaze=(0,-1))
    for j in range(4):voice(im,*MOU,t,a+.02+.26*j,.22,.16,120)
    v,p=viewL(im,*keys(t,[(a,(190,226,1.42)),(c['lar'],(190,232,1.66))]));gauge(v,t,.10);LB(v,t,a+.02,c['lar']-.04,"ALL THAT'S LEFT",'IS A WHISPER');return v
# ---------------------------------------------------------------- it isn't that
def lary(t):
    a,b=c['lar'],c['but'];im=PLK.copy();u=ss(t,a-.02,a+.18);honey(im,96,lp(620,330,u)+3*math.sin(math.pi*u),1.25);
    if u>.9:clock(im,212,318,38,(t-a)*1.1)
    v,p=view(im,*keys(t,[(a,(150,262,1.16)),(b,(150,258,1.1)),(b+.3,(150,258,1.1))]));z=card(v,t-a-.02,'YOU COULD CALL IT','LARYNGITIS',96);cross(v,t-b+.28,*z);return v
def scale_(R,t,q):
    """bathroom dial, needle going down"""
    n=2*R+20;im=np.zeros((n,n,3),np.uint8);im[:]=(24,70,92);cv2.circle(im,(n//2,n//2),R+6,(30,16,44),-1);cv2.circle(im,(n//2,n//2),R-4,(250,240,222),-1);cx=cy=n//2
    for i in range(25):
        a=math.radians(-130+i*260/24);r0=R-9;r1=R-(20 if i%4==0 else 14);cv2.line(im,(int(cx+r0*math.sin(a)),int(cy-r0*math.cos(a))),(int(cx+r1*math.sin(a)),int(cy-r1*math.cos(a))),(70,40,70),2 if i%4==0 else 1)
    a=math.radians(lp(70,-50,q)+3*math.sin(t*18)*(1-q));cv2.line(im,(cx,cy),(int(cx+(R-16)*math.sin(a)),int(cy-(R-16)*math.cos(a))),(226,50,70),4);cv2.circle(im,(cx,cy),6,(60,24,50),-1);cv2.arrowedLine(im,(cx,cy+14),(cx,cy+34),(226,50,70),4,tipLength=.5);return im
def three(t):
    b,l,n=c['but'],c['lose'],c['now'];im=PLK[20:500,15:285].copy();T0=[b,l,n];Y=[92,214,336]
    for i,(t0,y) in enumerate(zip(T0,Y)):
        k=ss(t,t0,t0+.18)
        if i==0:
            g=XT['stuck'][min(12,int(5+(t-b)*3))].copy();by=int(200+2*math.sin(t*6));cv2.ellipse(g,(232,by),(24,20),8,0,360,(40,16,20),-1);cv2.ellipse(g,(232,by),(22,18),8,0,360,(206,140,70),-1);cv2.ellipse(g,(226,by-6),(10,6),8,0,360,(246,204,130),-1);src,sx,sy,z=g,232,244,.62
        elif i==1:src=scale_(56,t,ss(t,l+.1,l+.75));sx=sy=66;z=.95
        else:
            src=person(t,.35+.25*math.sin(t*12),worry=.8,brow=(.25,.25));
            for j in range(5):voice(src,*MOU,t,n+.10+.3*j,.24,.14,110)
            sx,sy,z=190,246,1.02
        if k>0:lens(im,src,78,y,52,sx,sy,k,z)
        else:cv2.circle(im,(78,y),55,(10,20,36),-1);cv2.circle(im,(78,y),55,(60,104,120),2)
        if k>0:
            s1,s2=(('FOOD','STICKS'),('LOSING','WEIGHT'),('AND NOW','HOARSE'))[i];w=int(108*k);im[y-27:y+33,146:146+w+4]=(8,14,26);im[y-30:y+30,142:142+w]=(246,240,224);im[y-30:y-27,142:142+w]=CORAL
            if k>.9:txt(im,(150,y-13),s1,VT(32),(22,18,30),'lm');txt(im,(150,y+14),s2,VT(32),(70,40,70),'lm')
    z=1+.025*ss(t,b,c['means']);return cv2.warpAffine(im,np.float32([[z,0,135-135*z],[0,z,214-214*z]]),(VW,VH),flags=0)
def spread(t):
    a,b=c['means'],c['near'];im=node_(t,13,True,.35);spreadp(im,t,a-.8,b);v,p=viewL(im,*keys(t,[(a,(190,330,1.9)),(b,(150,250,1.35)),(c['scan'],(146,240,1.2))]))
    for i,(x,y) in enumerate(ND['nod']):
        q=t-b-.10-i*.16
        if q>0:X,Y=p(x+(6 if i%2 else -4),y);ring(v,X,Y,20+18*max(0,1-q*4),t+i*.2,(255,120,200))
    gauge(v,t,.10);LB(v,t,a+.02,b-.03,'IT MEANS','THE CANCER HAS');LB(v,t,b,c['scan']-.04,'PROBABLY','SPREAD NEARBY');return v
# ---------------------------------------------------------------- scan again
CTP=hx('02060e 081a2c 10344e 1e5878 3a86a4 74bccc c0ecec ffffff')
CTI=ramp_((TOR.base['bs' if 'bs' in TOR.base else 'b']@np.array([.4,.45,.15]))/255*1.05,CTP)
_q,_z,_w,_p,_i=NS[13];CTN=ramp_((_q@np.array([.4,.45,.15]))/255*1.05,CTP)
for j in _i[1:]:_k=_p==j;CTN[_k]=ramp_((_q@np.array([.4,.45,.15]))/255*1.25+.12,hx('4a0628 8c1444 d83468 ff7a88 ffc4b0 fff4e0'))[_k]
def gantry(im,y,front,t):
    cx=165;rx,ry=150,44
    a0,a1=(0,180) if front else (180,360)
    for d,(w,col) in enumerate(((34,(16,20,40)),(30,(196,214,226)),(22,(232,240,244)),(8,(150,176,196)))):cv2.ellipse(im,(cx,int(y+(0 if d<3 else 6))),(rx,ry),0,a0,a1,col,w)
    if front:
        cv2.ellipse(im,(cx,int(y+10)),(rx-10,ry-4),0,10,170,(110,255,240),3)
        for i in range(7):a=math.radians(20+i*23+(t*60)%23);cv2.circle(im,(int(cx+rx*math.cos(a)),int(y+ry*math.sin(a)-6)),3,(255,140,90) if i%2 else (90,220,200),-1)
TB_=TOR.base['b'].copy();TB_[372:]=TOR.bg[372:];CTI[372:]=ramp_((TOR.bg@np.array([.4,.45,.15]))/255*1.05,CTP)[372:];NM=ND['nod'].mean(0)
def scan(t):
    a,b=c['scan'],c['bef'];S=TOR;gy=keys(t,[(a,(196,)),(b+.15,(345,))])[0];im=S.bg.copy();gantry(im,gy,False,t);bd=S.d['g']['m']|S.d['b']['m'];full=TB_.copy();rope(full,S.d['w'],S.d['b']['z'],t,(),(UP,1.01),.012,.02);yy=np.mgrid[0:S.h,0:S.w][0]
    k=bd&(yy<gy+20)&(yy>196);full[k]=CTI[k];im[bd]=full[bd];l=bd&(np.abs(yy-gy-20)<3);im[l]=(150,255,240);gantry(im,gy,True,t);v,p=viewL(im,*keys(t,[(a,(165,270,1.0)),(b,(165,282,1.16))]))
    q=ss(t,a+.42,a+.62)
    if q>0:
        lens(v,CTN,176,256,84,NM[0]+6,NM[1],q,1.0);
        for i,(x,y) in enumerate(ND['nod']):
            if t>a+.70+i*.08:ring(v,176+cl(x-NM[0]-6,-62,62),256+cl(y-NM[1],-62,62),13,t+i*.2,(255,230,120))
    LB(v,t,a+.02,b-.04,'SO SCAN HIM','AGAIN',None,TEAL);return v
PLN=sheetp();cv2.circle(PLN,(148,220),2,(0,0,0),-1)
def _plan():
    m=TOR.d['g']['m'];g=cv2.resize(m.astype(np.uint8),None,fx=.62,fy=.62,interpolation=0)>0;e=g&~(cv2.erode(g.astype(np.uint8),np.ones((3,3)))>0);h,w=g.shape;y0,x0=40,148-w//2;s=np.zeros((H,W),bool);sg=np.zeros((H,W),bool);s[y0:y0+h,x0:x0+w]=e;sg[y0:y0+h,x0:x0+w]=g;cl_=(Y_>122)&(Y_<318)&(X_>44)&(X_<252);PLN[sg&cl_&(BB9[:H,:W]<.4)]=(196,216,214);PLN[s&cl_]=(34,110,114)
    P=[(148+math.sin(i*.4)*2,150+i*9) for i in range(18)];[cv2.line(PLN,(148,154+i*15),(148,162+i*15),(214,60,74),3) for i in range(11)]
_plan()
def plan(t):
    a,o=c['bef'],c['op'];im=PLN.copy();q=t-o+.12
    if q>0:
        s=lp(2.3,1.,ss(q,0,.12));mk=np.zeros((120,300),np.uint8);cv2.rectangle(mk,(52,24),(248,96),255,6);txt3=np.zeros((120,300,3),np.uint8);txt(txt3,(150,61),'ON HOLD',VT(48),(255,255,255),'mm');mk|=txt3[...,0];A=cv2.getRotationMatrix2D((150,60),11,s*1.05);A[:,2]+=(0,176);z=cv2.warpAffine(mk,A,(W,H),flags=0)>127;z&=(noise(H,W,1.1,9)>-1.6) if s<=1.01 else z;im[cv2.dilate(z.astype(np.uint8),np.ones((3,3)))>0]=(250,236,214);im[z]=(214,40,60)
    dx,dy=shake(q-.12,7);u=ss(t,a-.02,a+.2);v,p=view(im,*add(keys(t,[(a,(150,236,1.32)),(o,(150,252,1.14)),(c['his'],(150,256,1.12))]),(dx,dy,0)));LB(v,t,a+.02,c['his']-.04,'BEFORE ANYONE','PLANS TO OPERATE',None,TEAL);return v
# ---------------------------------------------------------------- the line went dead
def last(t):
    a,l,d=c['his'],c['line'],c['dead']
    if t>=END:
        w=t-END;im=person(t,.0+.5*ss(w,.25,.40),worry=.3,brow=(.35,.35));z=keys(t,[(END,(190,340,1.30)),(DUR-.03,(190,250,1.26))]);v,p=viewL(im,*z);gauge(v,t,lp(.08,1.,ss(w,.0,.32)));return v
    mo=.55*mouthk(t,a+.05,.55);im=person(t,mo,worry=.8,brow=(.2,.2));voice(im,*MOU,t,a+.10,.26,.12,120);voice(im,*MOU,t,a+.42,.2,.10,100);v,p=viewL(im,*keys(t,[(a,(190,250,1.4)),(a+.5,(190,304,1.85)),(l-.05,(190,306,1.9)),(l+.40,(190,356,1.30)),(END,(190,340,1.30))]))
    if a+.35<t<l:x,y=p(190,316);ring(v,x,y,42,t,(120,240,200));tick(v,x+48,y-36,t-a-.62,1.2)
    k=ss(t,l+.10,l+.36)*(1-ss(t,END-.12,END))
    if k>0:x,y=p(190,434);lens(v,node_(t,13,True),x,min(y,282),76,140,216,k,1.05)
    gauge(v,t,.08);LB(v,t,a+.02,l-.04,"IT DIDN'T FAIL",'IN HIS THROAT',None,TEAL);LB(v,t,l,END,'THE LINE WENT','DEAD IN HIS CHEST');return v
SEQ=[('box',hook),('exp',boxs),('left',expect),('hook',follow),('climb',under),('pipe',climb),('look',pipe),('cord',glands),('whis',cords),('lar',whisper),('but',lary),('means',three),('scan',spread),('bef',scan),('his',plan)]
def frame(t):
    t=float(t)
    for k,f in SEQ:
        if t<c[k]+(.17 if k=='but' else 0):v=f(t);break
    else:v=last(t)
    return cuts(v,t,C,['box','exp','left','hook','climb','pipe','look','cord','whis','lar',c['but']+.17,'means','scan','bef','his'])
if __name__=='__main__':main('longwire',frame,DUR,sys.argv)
