"""The envelope and the letter. A blood test reads DNA that fell off the placenta, never the baby itself. One slider all the way: SCREEN or ANSWER."""
import sys;sys.path[:0]=['/home/claude/px/vid/wrapping','/home/claude/px/vid/loosetile','/home/claude/px']
from kit import *
import kit
from common import arr,ring,rope,spline
from props import u8,rgba,OL,A_,ld,BLD
P=pickle.load(open(A_+'props.pkl','rb'));MC=ld('latedip/a/micro');WO=ld('twodates/a/womb');_t=ld('coveredexit/a/props')['tubes'][0];TB=rgba(_t[0],_t[1]>0)
X,Y=X_,Y_;BM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];GO=(255,196,72);MINT=(64,214,178);HOT=(255,104,84);ICE=(120,190,255);INK=(18,12,28)
C,DUR=cues('wrapping',dict(high=('high chance',0,-.04),her=('her baby',0,-.06),exc=('its an excellent',0,-.08),so=('so why',0,-.08),follow=('follow the',0,-.08),arm=('back to',0,-.02),flo=('floating',0,-.10),dna=('dna',0,-.05),most=('most are',0,-.06),some=('some come',0,-.08),lab=('the lab',0,-.08),few=('a few',0,-.06),c21=('21',0,-.02),flag=('flag',0,-.20),where=('but where',0,-.08),notb=('not from',0,-.08),plac=('from the placenta',0,-.08),usual=('usually',0,-.08),match=('match',0,0),now=('now and',0,-.08),extra=('extra',0,-.05),andb=('and the baby',0,-.05),doesnt=('doesnt',0,-.02),read=('so the test',0,-.08),nob=('nobody',0,-.06),run=('run it',0,-.08),youd=('youd only',0,-.06),twice=('twice',0,-.04),talk=('first talk',0,-.08),scan=('then a',0,-.08),want=('and if',0,-.08),needle=('theres a needle',0,-.08),early=('early on',0,-.08),samp=('it samples',0,-.02),wk=('from 15',0,-.08),water=('the water',0,-.05),risk=('the risk',0,-.08),real=('but its',0,-.05),choice=('so its',0,-.08),nyes=('high chance',1,-.08),yes=('yes',1,-.05),its=('its an envelope',0,-.08),name=('with her',0,-.05)),tail=1.05)
c=C;LOOP=DUR-.46
def LB(v,t,a,b,s1,s2='',ptr=None,acc=GRN,y=366):label(v,t,a,b,s1,s2,26,y,ptr,acc)
_r=np.random.default_rng(7)
def sp(im,s,x,y,sc=1.,rot=0.,al=None,tint=None):return put(im,s[...,:3],s[...,3]>0,x,y,sc,rot,al,tint)
def shad(im,s,x,y,sc=1.,rot=0.,lift=0.,k_=.42):
    m=s[...,3]>0;d=4+30*lift;A=cv2.getRotationMatrix2D((s.shape[1]/2,s.shape[0]/2),rot,sc);A[0,2]+=x+d-s.shape[1]/2;A[1,2]+=y+d*1.2-s.shape[0]/2;q=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;q&=BM<.86-.4*lift;im[q]=u8(im[q]*k_)
def tick(v,x,y,q,s=1.6,col=MINT):
    if q<=0:return
    p=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w,cc in((10,OL),(5,col)):
        cv2.line(v,p[0],p[1],cc,w)
        if q>.5:cv2.line(v,p[1],p[2],cc,w)
def tag(v,x,y,s,col,k=1.):
    if k<=0:return
    w=len(s)*13+14;h=max(3,int(28*k));x=int(x-w/2);y0=int(y-h/2);v[y0+3:y0+h+3,x+3:x+w+3]=(8,6,14);v[y0-2:y0+h+2,x-2:x+w+2]=INK;v[y0:y0+h,x:x+w]=col
    if k>.9:txt(v,(x+w//2,y+1),s,VT(32),(20,14,30),'mm')
# ---------------------------------------------------------------- the score: SCREEN ... ANSWER
def level(t):
    b=.05*math.sin(t*2.2)*.3
    if t<c['samp']:return .06+b
    if t<c['nyes']:return lp(lp(.06,.80,ss(t,c['samp']+.1,c['samp']+.8)),1.,ss(t,c['water'],c['water']+.7))
    return lp(1.,.06,ss(t,c['nyes']+.05,c['nyes']+.5))+b
def hud(v,t):
    x0,y0,w,h=10,24,250,32;q=level(t);v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,6,12);v[y0-2:y0+h+2,x0-2:x0+w+2]=INK;v[y0:y0+h,x0:x0+w]=(38,26,58);v[y0:y0+2,x0:x0+w]=(150,110,200)
    on=q>.6;txt(v,(x0+7,y0+17),'SCREEN',VT(32),(255,206,110) if not on else (128,112,150),'lm');txt(v,(x0+w-7,y0+17),'ANSWER',VT(32),(110,240,200) if on else (128,112,150),'rm')
    a,b=x0+90,x0+w-90;v[y0+14:y0+20,a:b]=(14,10,26);k=int(lp(a+6,b-6,cl(q)));v[y0+15:y0+19,a+1:k]=(250,180,70) if not on else (70,214,178);v[y0+6:y0+28,k-6:k+7]=INK;v[y0+7:y0+27,k-5:k+6]=(250,240,220);v[y0+7:y0+27,k+3:k+6]=(196,176,170);v[y0+12:y0+22,k-1:k+1]=(120,96,120)
# ---------------------------------------------------------------- the desk
def _hv(im,x,y):sp(im,TB,x,y,1.,0)
def desk(t):
    im=P['table'].copy();k=(BM<.34)&(np.sin((X+Y*.7)/46+.25*math.sin(t*.8))>.45);im[k]=u8(im[k]*1.22+np.array([10,6,2]))          # window light moving on the wood
    for i in range(16):
        x=(i*61+t*(3+i%4))%W;y=(i*97-t*(5+i%5*2))%H;im[int(y),int(x)]=(236,206,160)
    return im
ENV=P['front']
def _st():
    a=P['front'].copy();q=a[...,:3].copy();s=P['hi'];put(q,s[...,:3],s[...,3]>0,112,100,1.,0);a[...,:3]=q;return a
ENVS=_st()
def envl(im,t,x,y,sc,rot,lift=0.,st=True):s=ENVS if st else ENV;shad(im,s,x,y,sc,rot,lift);sp(im,s,x,y,sc,rot)
def tubes(im,t,x,y,rot=78):s=TB;shad(im,s,x,y,.86,rot,.05);sp(im,s,x,y,.86,rot)
def hook(t):
    im=desk(t);tubes(im,t,150,116)
    if t>=LOOP:
        u=ss(t,LOOP,DUR-.03);envl(im,t,150+30*u,256-340*u,1.05+.35*u,-4-26*u,u,True);return im
    k=1-cl((t+.05)/.27)**2;envl(im,t,150+30*k,256-340*k,1.05+.35*k,-4-26*k,k,t>c['high']+.12);q=t-c['high']
    if 0<=q<.14:s=P['hi'];sp(im,s,152,284,1.05*(.92+.9*(1-q/.14)),-4,.35+.65*q/.14)
    r=ss(t,1.75,2.5);d=ss(t,2.75,3.2)
    if r>0:
        a=P['arm'][0 if t<2.62 else 1];x=lp(-210,8,r)-22*d+1.2*math.sin(t*5);y=372+1.5*math.sin(t*3);shad(im,a,x,y,1.,14,.35);sp(im,a,x,y,1.,14)
    return im
def s_hook(t):
    q=t-.22;sh=shake(q,6) if q>=0 else (0,0);q2=t-c['high']-.13;sh=(sh[0]+shake(q2,4)[0],sh[1]+shake(q2,4)[1]) if q2>=0 else sh;v,_=view(hook(t),*[a+b for a,b in zip(keys(t,[(0,(150,244,1.12)),(1.7,(150,250,1.16)),(c['exc'],(150,262,1.26))]),(sh[0],sh[1],0))])
    LB(v,t,.12,c['high']-.02,'A BLOOD TEST','SAYS',None,GRN);LB(v,t,c['high']+.02,c['exc']-.03,'HIGH CHANCE OF','DOWN SYNDROME',None,GOLD,64);return v
def tubeclose(t):
    a=c['exc'];im=desk(t);im=u8(im*.55);s=TB;y=250+2*math.sin(t*2);z=1.75;shad(im,s,150,y,z,-8,.2);m=sp(im,s,150,y,z,-8);g=((X-Y*.35)-((t-a)*330-120));k=m&(np.abs(g)<9)&(BM<.6);im[k]=u8(im[k]*.5+128)
    for i in range(12):
        x=126+(i*29)%50;yy=352-((t*26+i*37)%60);kk=m&(np.hypot(X-x,Y-yy)<1.6);im[kk]=(255,150,130)
    v,_=view(im,*keys(t,[(a,(150,240,1.12)),(c['so'],(150,250,1.24))]));LB(v,t,a+.04,c['so']-.02,"IT'S AN",'EXCELLENT TEST',None,GRN);return v
FB=u8(cv2.resize(cv2.resize(P['ppl']['clin'][0][10:240,70:230],(30,52),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)*.78)
def face(t,key,dy=8,bg=None):
    f=P['ppl']['face'];key='blink' if (t%2.7)>2.56 else key;im=(FB if bg is None else bg).copy();m=P['ppl']['m'];d=dy+int(round(1.6*math.sin(t*2)));mm=np.roll(m,d,0);mm[:max(0,d)]=False;o=(cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0)&~mm;im[o]=OL;im[mm]=np.roll(f[key],d,0)[mm];return im
def s_face(t):
    a=c['so'];v,_=view(face(t,'ask'),*keys(t,[(a,(150,236,1.12)),(c['follow'],(150,216,1.30))]));LB(v,t,a+.04,c['follow']-.02,"SO WHY ISN'T","THAT A YES?",None,RED);return v
# ---------------------------------------------------------------- back up the tubing, into her arm
LINE=spline([(236,318),(236,286),(212,262),(176,270),(146,306),(106,322),(84,290),(104,240),(126,200)],70)
def s_follow(t):
    a=c['follow'];im=desk(t);im=u8(im*.8);s=TB;shad(im,s,236,404,.9,0,.1);A=P['arm'][1];y=170+1*math.sin(t*2);shad(im,A,150,y,1.25,0,.12)
    m=sp(im,A,150,y,1.25,0);L=[LINE.round().astype(np.int32)];cv2.polylines(im,[L[0]+np.array([4,6])],False,(24,12,20),5)
    for w,cc in((8,OL),(6,(214,224,236)),(3,(172,24,44))):cv2.polylines(im,L,False,cc,w)
    n=len(LINE)
    for i in range(14):                                    # the blood runs backwards: from the tube to her arm
        u=(i/14+(t-a)*.9)%1;x,yy=LINE[int(u*(n-1))];cv2.circle(im,(int(x),int(yy)),2,(255,150,140),-1)
    sp(im,s,236,404,.9,0);nx,ny=126,192                     # butterfly needle, lying flat under a clear dressing
    cv2.fillPoly(im,[np.array([(nx-4,ny-8),(nx-26,ny-4),(nx-26,ny+8),(nx-4,ny+6)],np.int32)],(70,150,230));cv2.fillPoly(im,[np.array([(nx+4,ny-8),(nx+26,ny-4),(nx+26,ny+8),(nx+4,ny+6)],np.int32)],(50,120,206))
    for sg in(-1,1):cv2.polylines(im,[np.array([(nx+sg*4,ny-8),(nx+sg*26,ny-4),(nx+sg*26,ny+8),(nx+sg*4,ny+6)],np.int32)],True,OL,1)
    cv2.line(im,(nx,ny+8),(nx,ny-12),OL,7);cv2.line(im,(nx,ny+8),(nx,ny-12),(226,232,240),4);cv2.line(im,(nx,ny-12),(nx-2,ny-28),OL,3);cv2.line(im,(nx,ny-12),(nx-2,ny-28),(220,228,238),1)
    d=(np.abs(X-nx)<34)&(np.abs(Y-ny+8)<24);k=d&(BM<.28);im[k]=u8(im[k]*.5+np.array([236,244,250])*.5)
    q=t-a;v,_=view(im,*keys(t,[(a,(225,390,1.8)),(a+.40,(190,300,1.5)),(c['arm']+.15,(134,214,1.45)),(c['arm']+.62,(130,196,1.6)),(c['flo']+.02,(126,166,5.2))]));LB(v,t,a+.05,c['arm']-.02,'FOLLOW THE TUBE','',None,GRN);LB(v,t,c['arm']+.02,c['flo']-.04,'BACK TO HER ARM','',None,GRN);return v
# ---------------------------------------------------------------- the stream
VE,VM=P['vein'];RC=[(_r.uniform(0,340),_r.uniform(86,392),_r.uniform(46,84),_r.integers(8),_r.integers(2),_r.uniform(0,6)) for _ in range(34)]
SC=[('g' if i in(2,7,11) else 'b',(i*83+25)%340,104+(i*67)%270,_r.uniform(34,50),_r.integers(8)) for i in range(13)]
def cells_(im,t,dr=1.,dim=0.):
    for x,y,s,k,l,p in RC:
        xx=(x+dr*s*t)%340-20;M.spr(im,RB[l][int(k+t*1.4+p)%8 if l==0 else k%len(RB[1])],xx,y+3*math.sin(t*1.6+p))
def stream(t,gold=1.,blue=1.,dr=1.,T=None):
    T=t if T is None else T;im=VE.copy();sh=int(T*40*dr)%W;z=np.roll(VE,sh,1);k=VM&np.roll(VM,sh,1);im[k]=z[k];cells_(im,T,dr);pos=[]
    for i,(g,x,y,s,r) in enumerate(SC):
        xx=(x+dr*s*T)%360-30;yy=y+5*math.sin(T*1.1+i);q=P['dna'][g][int(r+T*(1.1 if i%2 else -1.1))%8];al=gold if g=='g' else blue
        if al>0:sp(im,q,xx,yy,1.25,0,None if al>=1 else al)
        pos.append((g,xx,yy))
    return im,pos
def s_stream(t):
    a=c['flo'];im,pos=stream(t);
    if t<c['most']:
        k=ss(t,a+.75,a+1.15);x=lp(-90,150,ss(t,a+.45,a+1.2))+(t-a)*4;q=P['big']['b'][int(t*7)%12];shad(im,q,x,236,1.35,0,.3);sp(im,q,x,236+3*math.sin(t*2),1.35)
    v,p=view(im,*keys(t,[(a,(150,238,1.5)),(a+.5,(150,240,1.14)),(c['most'],(150,240,1.2)),(c['some'],(150,240,1.12)),(c['lab'],(150,240,1.24))]))
    if c['some']<=t:
        for g,x,y in pos:
            if g=='g' and 20<x<280:ring(v,p(x,y),26,(t-c['some'])/.3,GO)
    LB(v,t,a+.05,c['dna']-.02,'IN HER BLOOD','',None,RED);LB(v,t,c['dna'],c['most']-.02,'SCRAPS OF DNA','',None,BLU);LB(v,t,c['most'],c['some']-.02,'MOST ARE HERS','',None,BLU);LB(v,t,c['some'],c['lab']-.02,'SOME COME FROM','THE PREGNANCY',None,GOLD);return v
# ---------------------------------------------------------------- the lab counts
CX=(66,122,178,234);CN=('19','20','21','22');NB=9;YB=340
def s_lab(t):
    a=c['lab'];im=P['lab'].copy();b0=c['few'];b1=c['c21']+.05
    for j,x in enumerate(CX):
        im[104:YB+8,x-24:x+25]=OL;w=im[106:YB+6,x-22:x+23];w[:]=u8(np.array([14,26,40])+18*noise(YB-100,45,9,j)[...,None]*.4);w[:,:2]=(92,130,156);w[:,-2:]=(40,66,90);im[YB+6:YB+12,x-26:x+27]=(150,176,194);im[YB+11:YB+13,x-26:x+27]=OL
        r=np.random.default_rng(j+3);n=NB+(3 if j==2 else 0)
        for i in range(n):
            t0=a+.10+i*.10+.02*j if i<NB else b0+.10+(i-NB)*.36;q=(t-t0)/.22
            if q<=0:continue
            g='g' if i>=NB or i in(3+j%2,9) else 'b';s=P['br'][g][(i+j)%4];y=lp(96,YB-1-i*15-6,min(1,q)**1.6);sp(im,s,x,y,1.,0)
    ye=YB+1-NB*15-3
    if t>b0-.05:
        for x in range(36,266,10):im[ye-1:ye+2,x:x+6]=OL;im[ye:ye+1,x:x+6]=(250,240,220)
    f=ss(t,c['flag'],c['flag']+.28);x=CX[2]
    for j,xx in enumerate(CX):
        hot=j==2 and t>c['c21'];im[YB+14:YB+36,xx-20:xx+21]=OL;im[YB+15:YB+35,xx-19:xx+20]=(250,190,70) if hot else (210,222,230)
        txt(im,(xx,YB+26),CN[j],VT(32),(20,14,30),'mm')
    if f>0:
        yt=int(lp(205,142,f));top=YB+1-(NB+3)*15-6;im[yt:top,x-2:x+3]=OL;im[yt:top,x-1:x+2]=(226,232,240);yy,xx=np.mgrid[0:34,0:52];wv=2.5*np.sin(xx/8.-t*8)*(xx/52.);k=(yy+wv>4)&(yy+wv<30);z=ramp(np.clip(.60+.16*np.sin(xx/8.-t*8+1),0,.99),hx('7a2c08 c05c10 f09428 ffc868'),.7);w=im[yt:yt+34,x+3:x+55];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;w[e]=OL;w[k]=z[k]
    v,p=view(im,*keys(t,[(a,(150,270,1.12)),(b0,(150,270,1.14)),(c['c21'],(170,276,1.21)),(c['where'],(172,278,1.24))]));LB(v,t,a+.05,b0-.02,'THE LAB','COUNTS THEM',None,BLU);LB(v,t,b0+.02,c['c21']-.02,'A FEW TOO MANY','',None,GOLD);LB(v,t,c['c21'],c['flag']+.02,'CHROMOSOME 21','',None,GOLD);LB(v,t,c['flag']+.06,c['where']-.02,'IT RAISES A FLAG','',None,GOLD);return v
# ---------------------------------------------------------------- the womb: a clean cut-away
def babe(im,t,sc=1.,al=None,tint=None,rot=0.):
    f=P['babe'][int(t*5)%8];cx,cy=196,158;d=1.2*math.sin(t*1.6);r=math.radians(rot);a,b=(150-cx)*sc,(260-cy)*sc;sp(im,f,cx+a*math.cos(r)-b*math.sin(r),cy+a*math.sin(r)+b*math.cos(r)+d,sc,-rot,al,tint)
MO=[(_r.uniform(0,6.3),_r.uniform(0,1),_r.uniform(0,6)) for _ in range(30)]
def womb(t,sc=1.,rot=0.):
    im=WO['womb'].copy()
    for a,b,g in MO:r=math.sqrt(b)*.8;x=int(150+118*r*math.cos(a)+5*math.sin(t+g));y=int(252+78*r*math.sin(a)+3*math.cos(t*.8+g));im[y,x:x+2]=(214,180,226)
    babe(im,t,sc,rot=rot);return im
INS=(((X-150)/120)**2+((Y-256)/92)**2<1)
def flake(im,x,y,i,t,sc=.72):sp(im,P['dna']['g'][int(i+t*2.2)%8],x,y,sc)
def s_where(t):
    a=c['where'];b=c['notb'];im,pos=stream(t,1.,1-.72*ss(t,a,a+.4),-1.,60-(t-a)*2.6);v,p=view(im,*keys(t,[(a,(150,240,1.24)),(b,(210,236,1.55))]));
    for g,x,y in pos:
        if g=='g' and 20<x<280:ring(v,p(x,y),30,1.,GO)
    LB(v,t,a+.05,b-.02,'WHERE DID THESE','FALL FROM?',None,GOLD);return v
def s_notb(t):
    a=c['notb'];im=womb(t);k=ss(t,a+.05,a+.4);z=(~INS)&(BM<.45*k);im[z]=u8(im[z]*.5);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['plac'],(146,250,1.34))]));LB(v,t,a+.04,c['plac']-.02,'NOT FROM','THE BABY',None,BLU);return v
_pv=.40+.10*noise(H,W,18,5)+.07*noise(H,W,5,6);POOL=[ramp(np.clip(np.roll(_pv,j*5,0),0,.99),BLD,.95).astype(np.uint8) for j in range(4)]
def cp(im,s,dx=0):a,m=s[:2];cv2.copyTo(a,m.astype(np.uint8),im)
def micro(t):
    """her blood on the left bathes the placenta on the right; scraps come off the placenta's surface"""
    im=POOL[int(t*5)%4].copy();r=np.random.default_rng(3)
    for i in range(26):x=104+((r.uniform(0,150)+t*r.uniform(10,20))%150);y=(r.uniform(0,H)-t*r.uniform(14,34))%H;M.spr(im,RB[0][int(i+t*2)%8],x,y+4*math.sin(t+i))
    cp(im,MC['tree']);cp(im,MC['mus'][0]);r=np.random.default_rng(8)
    for i in range(20):                                    # flakes: loosen at the tips, drift into her blood, leave by her vessels
        u=(t*r.uniform(.30,.46)+r.uniform())%1;y0=20+(i*27)%480;x0=r.uniform(138,158);s=r.uniform(-1,1);x=x0-(x0-96)*ss(u,.12,.8)-90*max(0,u-.72)/.28;y=y0+s*26*ss(u,.15,.8);g=ss(u,0,.14);flake(im,x,y,i,t,.45+.35*g)
    return im
def s_plac(t):
    a=c['plac'];q=t-a
    if q<.30:im=womb(t);v,p=view(im,*keys(t,[(a,(146,250,1.34)),(a+.30,(160,150,3.6))]));ring(v,p(166,158),30*(1+q*2),q/.12,GO)
    else:v,p=view(micro(t),*keys(t,[(a+.30,(176,250,1.75)),(c['usual'],(160,250,1.18))]))
    LB(v,t,a+.05,c['usual']-.02,'FROM THE','PLACENTA',None,GOLD);return v
# ---------------------------------------------------------------- do they match?
LBG=np.zeros((VH,VW,3),np.uint8);_m=POOL[0].copy();cp(_m,MC['tree']);_a,_=view(_m,205,250,1.45);LBG[:,:135]=u8(_a[:,60:195]*.62)
def s_match(t):
    a=c['usual'];n=c['now'];v=LBG.copy();w=womb(t,1.);b,_=view(w,150,322,1.12);v[:,135:]=u8(b[:,68:203]*.72);v[:,132:138]=INK;v[:,134:136]=(250,206,96)
    k=ss(t,a-.05,a+.25);go=ss(t,c['andb'],c['andb']+.45);bob=2*math.sin(t*2)
    for x,cel,lead in((68,'cellp',(68,96)),(202,'cellb',(202,96))):
        y=int(250+(1 if x<99 else -1)*bob);cv2.line(v,lead,(x,y-40),OL,5);cv2.line(v,lead,(x,y-40),(250,240,220),2);z=P[cel];im=np.zeros((H,W,3),np.uint8);
        q=np.zeros((VH,VW),bool);put(v,z[...,:3],z[...,3]>0,x,y,.35+.65*k)
        if k>.9:
            for i,(dx,dy,r) in enumerate(((-29,-6,-6),(0,8,3),(29,-6,7))):
                s=P['chr']['g' if i==2 else 't'];al=None
                if i==2 and x>99 and go>0:
                    if go>=1:continue
                    al=1-go
                if i==2 and x<99 and t>c['extra']:g=t-c['extra'];cv2.circle(v,(x+dx,y+dy),int(27+2*math.sin(t*6)),OL,5);cv2.circle(v,(x+dx,y+dy),int(27+2*math.sin(t*6)),GO,2)
                put(v,s[...,:3],s[...,3]>0,x+dx,y+dy+1.5*math.sin(t*3+i),.86,r+3*math.sin(t*1.7+i),al)
    [tag(v,x_,y+80,'21',(236,226,206),k) for x_ in(68,202)];tag(v,68,84,'PLACENTA',(250,200,110),ss(t,a,a+.15));tag(v,202,84,'BABY',(170,206,255),ss(t,a+.08,a+.23));y=332
    if t>c['match']-.05 and t<c['now']+.1:tick(v,118,y-18,(t-c['match']+.05)/.16,1.8)
    if t>c['andb']+.2:
        kk=ss(t,c['andb']+.2,c['andb']+.35);
        for w_,cc in((12,OL),(6,GO)):
            for dy in(-7,7):cv2.line(v,(int(135-20*kk),y+dy-10),(int(135+20*kk),y+dy-10),cc,w_)
            cv2.line(v,(int(135+12*kk),y-10-17),(int(135-12*kk),y-10+17),cc,w_)
    LB(v,t,a+.05,n-.03,'USUALLY','THE TWO MATCH',None,GRN);LB(v,t,n,c['extra']-.03,'NOW AND THEN','',None,GOLD);LB(v,t,c['extra'],c['andb']-.02,'PLACENTA CARRIES','AN EXTRA ONE',None,GOLD);LB(v,t,c['andb'],c['read']-.02,'THE BABY',"DOESN'T",None,BLU);return v
# ---------------------------------------------------------------- the envelope is the placenta, the letter is the baby
def beam(im,m,x):
    g=X-x;k=m&(np.abs(g)<26)&(BM<np.clip(1-np.abs(g)/26,0,1)*.8);im[k]=u8(im[k]*.55+np.array([255,214,110])*.45);k=m&(np.abs(g)<1.6);im[k]=(255,250,220)
def reader(im,x,y):
    """a small hand-held reader above the paper: head with a lit slot"""
    x=int(x);y=int(y);cv2.rectangle(im,(x-22,y-64),(x+22,y),OL,-1);cv2.rectangle(im,(x-20,y-62),(x+20,y-2),(56,70,104),-1);cv2.rectangle(im,(x-20,y-62),(x-14,y-2),(96,116,160),-1);cv2.rectangle(im,(x-12,y-54),(x+14,y-32),(10,18,30),-1);cv2.rectangle(im,(x-12,y-10),(x+14,y-5),(255,226,130),-1)
def s_read(t):
    a=c['read'];n=c['nob'];im=desk(t);q=t-a
    if t<n:
        shad(im,ENVS,150,250,1.08,0,.05);m=sp(im,ENVS,150,250,1.08,0);x=lp(24,280,ss(q,.12,1.25));beam(im,m,x);reader(im,x,166)
    else:
        j=ss(t,n+.40,n+.95);y=250;B=P['back'];shad(im,B,150,y,1.08,0,.05);sp(im,B,150,y,1.08,0);z=im.copy()      # sealed: the letter only shows through the paper
        if j>0:
            L=P['letter'];w=im.copy();m=sp(w,L,150,y,1.06,0);k=m&(BM<.74*j);im[k]=u8(w[k]*np.array([1.,.95,.90]));e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0)&(BM<j);im[e]=(120,84,120)
        s_=np.hypot(X-150,Y-(y-79+88))<20;im[s_]=z[s_]
    v,p=view(im,*keys(t,[(a,(150,240,1.12)),(n,(150,244,1.14)),(c['run'],(150,226,1.3))]));LB(v,t,a+.05,n-.02,'THE TEST READ','THE ENVELOPE',None,GOLD)
    if t>=n:
        if t>n+.6:(lambda e:(cv2.line(v,(72,104),e,OL,5),cv2.line(v,(72,104),e,(250,200,110),2)))(tuple(int(z) for z in p(66,180)));tag(v,72,96,'PLACENTA',(250,200,110),ss(t,n+.55,n+.68));tag(v,212,96,'BABY',(170,206,255),ss(t,n+.80,n+.93));(lambda e:(cv2.line(v,(212,110),e,OL,5),cv2.line(v,(212,110),e,(170,206,255),2)) if t>n+.9 else 0)(tuple(int(z) for z in p(206,214)))
        LB(v,t,n+.02,c['run']-.02,'NOBODY OPENED','THE LETTER',None,BLU)
    return v
def s_run(t):
    a=c['run'];q=t-a;im=desk(t);shad(im,ENVS,150,226,1.08,0,.05);m=sp(im,ENVS,150,226,1.08,0);x=lp(24,280,ss(q,.05,.75)) if q<.95 else lp(280,24,ss(q,.95,1.75));beam(im,m,x);reader(im,x,142);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['talk'],(150,250,1.17))]))
    B=card(v,q-.06,'RUN THE TEST','AGAIN?',288);cross(v,t-c['twice']+.25,*B);LB(v,t,c['youd'],c['talk']-.02,'SAME ENVELOPE','READ TWICE',None,RED);return v
# ---------------------------------------------------------------- talk, scan, needle
def s_talk(t):
    a=c['talk'];im=P['ppl']['clin'][(0,1,2,1)[int(t*2.4)%4]];z=im.copy();z[485:]=z[440:475]if 0 else z[484:485];v,_=view(z,*keys(t,[(a,(150,262,1.11)),(c['scan'],(150,256,1.19))]));LB(v,t,a+.04,c['scan']-.02,'FIRST, TALK','',None,GRN);return v
def s_scan(t):
    a=c['scan'];im=WO['us'][int(t*8)%8].copy();y=int(lp(120,420,((t-a)*1.0)%1));k=(np.abs(Y-y)<2)&(im.sum(-1)>30);im[k]=u8(im[k]*.6+np.array([60,200,180])*.5);v,_=view(im,*keys(t,[(a,(150,240,1.12)),(c['want'],(150,254,1.32))]));LB(v,t,a+.04,c['want']-.02,'THEN A','CAREFUL SCAN',None,GRN);return v
def s_want(t):
    a=c['want'];v,_=view(face(t,'calm'),*keys(t,[(a,(150,230,1.20)),(c['needle'],(150,240,1.10))]));LB(v,t,a+.04,c['needle']-.02,'WANTS TO','BE CERTAIN?',None,GOLD);return v
SH=62
def low(im,d=SH):return np.roll(im,int(d),0)
def ndl(im,t,tip,ang,k,s,vis=None):
    """needle with its syringe: tip at `tip`, coming down at angle ang; k 0 away .. 1 there"""
    S=P['syr'][s];h,w=S.shape[:2];r=math.radians(ang);d=(1-k)*150;tx,ty=tip[0]+math.cos(r)*d,tip[1]-math.sin(r)*d;ln=w/2-4;sp(im,S,tx+math.cos(r)*ln,ty-math.sin(r)*ln,1.,ang)
def s_needle(t):
    a=c['needle'];im=low(womb(t,.74),110);ndl(im,t,(166,lp(150,184,ss(t,a-.1,c['early']))),70,ss(t,a-.25,a+.30),0);v,p=view(im,*keys(t,[(a,(160,226,1.12)),(c['early'],(166,216,1.16))]));LB(v,t,a+.05,c['early']-.02,"THERE'S A NEEDLE",'',None,GOLD);return v
def s_early(t):
    a=c['early'];b=c['samp'];d=lp(110,SH,ss(t,a,b+.3));im=low(womb(t,.74),d);k=ss(t,a-.02,b+.1);tip=(lp(166,141,k),lp(74,160,k)+int(d))
    ndl(im,t,tip,70,1.,0 if t<b+.25 else 3 if t<b+.6 else 4)
    if t>b+.1:
        for i in range(5):                                 # a few pieces of placenta drawn up
            u=((t-b)*1.1+i/5)%1;x=tip[0]+math.cos(math.radians(70))*u*70;y=tip[1]-math.sin(math.radians(70))*u*70;cv2.circle(im,(int(x),int(y)),3,OL,-1);cv2.circle(im,(int(x),int(y)),2,(255,150,140),-1)
    v,p=view(im,*keys(t,[(a,(166,216,1.16)),(b+.2,(160,206,1.45)),(c['wk'],(158,208,1.52))]))
    if t>b+.15:ring(v,p(*tip),22,(t-b-.15)/.3,GO)
    LB(v,t,a+.05,b-.02,'EARLY ON','',None,GOLD);LB(v,t,b,c['wk']-.02,'IT SAMPLES','THE PLACENTA',None,GOLD);return v
def amnio(t):
    b=c['water'];im=low(womb(t,.82,8));k=ss(t,c['wk']-.05,b-.05);tip=(lp(274,254,k),lp(120,206+SH,k));ndl(im,t,tip,78,1.,0 if t<b+.2 else 1 if t<b+.75 else 2)
    if t>b:
        for i in range(6):
            u=(t*.9+i/6)%1;an=2.2+i*.7;r=26*(1-u);x=tip[0]+math.cos(an)*r;y=tip[1]+math.sin(an)*r*.7;im[int(y)-1:int(y)+1,int(x)-1:int(x)+1]=(255,226,140)
    return im,tip
def s_amn(t):
    a=c['wk'];b=c['water'];im,tip=amnio(t);v,p=view(im,*keys(t,[(a,(170,232,1.13)),(b,(184,228,1.28)),(c['risk'],(190,232,1.36))]))
    if t>b+.1:ring(v,p(*tip),18,(t-b-.1)/.3,ICE)
    LB(v,t,a+.05,b-.02,'FROM 15 WEEKS','',None,BLU);LB(v,t,b,c['risk']-.02,'THE WATER','AROUND THE BABY',None,BLU);return v
def _pearl(r,pal):return P_ball(r,pal)
def _dots():
    z=np.zeros((H,W,3),np.uint8);z[:]=bgd('140c26 1e1438 2c1e50 3c2c68 50407e',4,(150,200,130));o=[]
    for j in range(25):
        for i in range(20):o.append((32+i*12.4,84+j*12.4))
    for x,y in o:cv2.circle(z,(int(x),int(y)),4,OL,-1);cv2.circle(z,(int(x),int(y)),3,(120,104,170),-1);z[int(y)-2:int(y),int(x)-2:int(x)]=(196,184,232)
    return z,o
DOT,DP=_dots()
def s_risk(t):
    a=c['risk'];b=c['real'];im=DOT.copy();n=(t*16)%60
    for x,y in DP:
        if abs((x+y*.7)/9.-n)<1.:im[int(y)-2:int(y)+2,int(x)-2:int(x)+2]=(170,156,214)
    k=ss(t,b-.05,b+.2);x,y=DP[253];rr=int(lp(4,8,k)+(1.2*math.sin(t*5) if k>0 else 0))
    if k>0:cv2.circle(im,(int(x),int(y)),rr+2,OL,-1);cv2.circle(im,(int(x),int(y)),rr,(250,176,60),-1);cv2.circle(im,(int(x)-2,int(y)-2),2,(255,246,210),-1)
    v,p=view(im,*keys(t,[(a,(150,232,1.12)),(b,(150,234,1.14)),(c['choice'],(188,232,1.7))]))
    if k>0:ring(v,p(x,y),26,(t-b)/.25,GO)
    LB(v,t,a+.05,b-.03,'THE RISK','IS SMALL',None,GRN);LB(v,t,b,c['choice']-.02,"BUT IT'S REAL",'',None,GOLD);return v
def s_choice(t):
    a=c['choice'];v,_=view(face(t,'soft',4),*keys(t,[(a,(150,236,1.10)),(c['nyes'],(150,232,1.17))]));k=ss(t,a+.10,a+.24);j=ss(t,a+.22,a+.36);tag(v,72,322,'TEST',(250,214,140),k);tag(v,198,322,'NO TEST',(250,214,140),j);LB(v,t,a+.05,c['nyes']-.02,"IT'S HER CHOICE",'',None,GRN);return v
def s_end(t):
    a=c['nyes'];im=desk(t);tubes(im,t,150,116);envl(im,t,150,256,1.05,-4)
    if t>=LOOP:im=hook(t)
    r=ss(t,c['its'],c['its']+.7)*(1-ss(t,LOOP-.35,LOOP));
    if r>0:A=P['arm'][1];x=lp(-210,4,r);shad(im,A,x,366,1.,14,.10);sp(im,A,x,366+math.sin(t*3),1.,14)
    v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['its'],(150,240,1.2)),(c['name']+.2,(128,262,1.46)),(LOOP-.30,(128,262,1.46)),(DUR,(150,244,1.12))]))
    if t<c['its']+.05:B=card(v,t-a-.02,'HIGH CHANCE','MEANS YES',348);cross(v,t-c['yes']+.12,*B)
    LB(v,t,c['its']+.05,c['name']-.02,"IT'S AN ENVELOPE",'',None,GOLD,64);LB(v,t,c['name'],LOOP-.03,'WITH HER NAME','ON IT',None,GRN,64);return v
SEQ=[('exc',s_hook),('so',tubeclose),('follow',s_face),('flo',s_follow),('lab',s_stream),('where',s_lab),('notb',s_where),('plac',s_notb),('usual',s_plac),('read',s_match),('run',s_read),('talk',s_run),('scan',s_talk),('want',s_scan),('needle',s_want),('early',s_needle),('wk',s_early),('risk',s_amn),('choice',s_risk),('nyes',s_choice)]
def frame(t):
    t=float(t)
    for k,f in SEQ:
        if t<c[k]:v=f(t);break
    else:v=s_end(t)
    v=cuts(v,t,C,[k for k,_ in SEQ if k not in('flo','plac','early')]);hud(v,t);return v
if __name__=='__main__':main('wrapping',frame,DUR,sys.argv)
