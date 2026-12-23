"""The antibiotic bursts the germs. The steroid keeps the bursting quiet."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/quietburst']
from scen import *
import kit
C,DUR=cues('quietburst',dict(why=('so why',0,-.06),calms=('calms his',0,-.04),he=('hes',0,-.08),fever=('fever',0,-.05),neck=('a stiff',0,-.06),light=('and light',0,-.06),men=('bacterial',0,-.08),go=('go into',0,-.08),fl=('of fluid',0,-.04),wraps=('that wraps',0,-.04),abx=('the antibiotic',0,-.10),works=('and it',0,-.05),germs=('the germs',0,-.08),but=('but everyone',0,-.10),wall=('bits of',0,-.06),pois=('bits of',1,-.06),body=('and his',0,-.08),over=('and overreacts',0,-.03),ves=('the vessels',0,-.10),brain=('the brain',1,-.10),skull=('inside a',0,-.05),mid=('and in',0,-.10),nerve=('is the',0,-.05),surv=('he could',0,-.10),wake=('and wake',0,-.06),so=('so as',0,-.10),send=('you send',0,-.06),dex=('dexamethasone',0,-.10),first=('with the',0,-.04),wont=('wont a',0,-.10),here=('here',0,-.10),ster=('the steroid',0,-.08),never=('but never',0,-.10),hour=('within',0,-.10),test=('and before',0,-.10),hear=('test his',0,-.05),die=('the germs',1,-.10),let=('just let',0,-.08)),tail=1.25)
c=C;LOOP=DUR-.42
RD=(236,60,70);GR=(24,170,120);AM=(240,160,40);VI=(150,80,220);BL_=(60,130,240)
def L_(v,t,a,b,s1,s2='',ptr=None,acc=RD,y=366,d=.05,o=.03):LB(v,t,(c[a] if isinstance(a,str) else a)+o,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
SW=lambda t:float(np.interp(t,[c['germs'],c['but'],c['body'],c['over'],c['ves']+.4,c['brain'],c['skull'],c['mid'],c['surv'],c['wake'],c['so'],c['send'],c['here'],c['ster'],c['never'],c['test']],[.1,.2,.3,.45,.6,.72,.95,1.,1.,.9,.9,.1,.1,.2,.2,.1]))
HRG=lambda t:float(np.interp(t,[c['germs'],c['body'],c['ves'],c['skull'],c['mid'],c['nerve']+.2,c['surv'],c['wake'],c['wake']+.5,c['so'],c['send'],c['test'],DUR],[1,.95,.85,.6,.5,.35,.12,.10,.0,.0,.95,.95,1]))
def hd(v,t,q=1.):hud(v,t,SW(t),HRG(t),q)
def add3(a,b):return [x+y for x,y in zip(a,b)]
def wv(p):return (cl(p[0]),)
HG=(196,112,-.55)                                         # the glass pair of the first frame
HGS=[(40,150,.5),(92,96,-.3),(270,206,1.1),(30,60,.9),(150,40,.2),(262,40,-.7),(120,176,-.9),(226,240,.4),(64,214,.1),(286,120,.7),(180,196,-.2),(20,250,1.3)]
def toxspray(im,x,y,q,n=26,sp=1.,al=1.,seed=4,soft=0.):
    if q<0:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(0,6.3);d=r.uniform(20,120)*sp*(1-math.exp(-q*lp(3.6,1.2,soft)));u=r.uniform(1.0,1.9)
        if q<u:blit(im,*(TOX if soft<.5 else PRL[:2]+[TOX[0]])[i%3],x+math.cos(a)*d,y+math.sin(a)*d*.9+18*q*q,al*cl((u-q)/.5))
# ---------------------------------------------------------------- hook
BT=.16
def hook(t,back=False):
    T=t;im,m=hookbg(t if not back else t-DUR);x,y,r=HG
    n=0 if back else int(12*ss(t,.45,c['why']-.3)*1.001)
    for i,(gx,gy,gr) in enumerate(HGS[:n]):
        q=cl((t-.45-i*.10)/.3);GM_.draw(im,gx+2*math.sin(t*2+i),gy+2*math.cos(t*1.6+i),gr+.2*math.sin(t+i),sc=.4+.6*q)
    if back:GB_.draw(im,lp(330,x,ss(t,LOOP,DUR-.02)),lp(40,y,ss(t,LOOP,DUR-.02)),r)
    elif t<BT:GB_.draw(im,x+(1.5 if int(t*30)%2 else -1.5),y,r,sc=1+.10*t/BT)
    else:
        q=t-BT;toxspray(im,x,y,q,34,1.25);GB_.burst(im,x,y,r,q,0,1.7,2.2,34);R=26+330*(1-math.exp(-q*3.2))
        if q<.6:ring(im,x,y,R,(236,255,244),3 if q<.25 else 2);ring(im,x,y,R*.86,(150,240,206),1)
    dx,dy=shake(t-BT,6) if not back and t>BT else (0,0)
    v,p=view(im,*add3(keys(t if not back else 0,[(0,(182,150,1.30)),(.5,(176,170,1.26)),(c['why'],(150,240,1.11))]),(dx,dy,0)))
    if not back:LB(v,t,.10,c['why']-.05,'BACTERIA GROWING','AROUND HIS BRAIN',None,VI)
    return v
def why(t):
    """the question: his own white cells are made calm while the germs are still there"""
    a=c['why'];b=c['calms'];hot=.55*(1-ss(t,b+.0,b+.9));cx=(220,372,lp(1.12,1.24,(t-a)/(c['he']-a)));im=world(t,cx,hot,0,0,.35*ss(t,b,b+1.),vess=False);cortex(im,t)
    for i,(x,y,r) in enumerate(((112,250,.4),(318,236,-.6),(136,420,1.),(300,430,.2),(214,214,-.3))):GM_.draw(im,x+4*math.sin(t*1.6+i),y+4*math.cos(t*1.3+i),r+.3*math.sin(t+i))
    for i,(x,y) in enumerate(((160,318),(236,296),(300,336),(204,384),(262,398))):
        k=ss(t,b+.02+i*.13,b+.42+i*.13);j=(1-k)*1.8;X,Y=x+j*math.sin(t*37+i),y+3*math.sin(t*2+i)+j*math.cos(t*31+i);blit(im,*WC[1],X,Y);blit(im,*WC[0],X,Y,k) if k>0 else None
        q=cl((t-a-.25-i*.13)/(b+.10-a-.25));yy=lp(130,Y-26,q)
        if q<1 and q>0:blit(im,*PRL[3],X,yy);ring(im,X,yy,17,(170,214,255),1)
        elif q>=1:
            u=t-b-.10-i*.13
            if 0<u<.6:ring(im,X,Y,30+50*u,(150,200,255),2)
    v,p=cam(im,*cx);L_(v,t,'why','calms','WHY GIVE HIM','THIS DRUG?',None,BL_);L_(v,t,'calms','he','IT CALMS HIS','IMMUNE SYSTEM',None,BL_);return v
# ---------------------------------------------------------------- him
def him(t):
    a=c['he'];n=c['neck'];l=c['light']
    if t<n:
        im=room(t,.18);man(im,MB,t,x=152,open=(eyel(t,.62),)*2,worry=.75,brow=(-.05,-.05),gaze=(1.2*math.sin(t*1.7),-.6),flush=ss(t,c['fever']-.1,c['fever']+.4),sweat=1,y=300,dy=2*math.sin(t*3));lamp(im,.3);v,p=view(im,*keys(t,[(a,(150,256,1.10)),(n,(152,230,1.26))]));L_(v,t,'he','fever',"HE'S 19",'',None,AM);L_(v,t,'fever','neck','FEVER');return v
    if t<l:
        q=t-n;k=ss(q,.05,.26);ch=9*k*(1+.25*math.sin(q*36)*math.exp(-max(0,q-.26)*5))-4*ss(q,.6,.85);im=room(t,.18);man(im,MA,t,open=(.40-.2*k,)*2,worry=1.,brow=(-.2,-.2),flush=1.,sweat=1,y=276,chin=ch);v,p=view(im,*keys(t,[(n,(150,286,1.18)),(l,(150,300,1.32))]))
        for sg in(-1,1):
            for j in range(3):
                x,y=p(150+sg*(66+12*j),372);h=int(16+6*math.sin(t*15+j));P=np.array([(x-sg*4,y-h),(x+sg*3,y-h//2),(x-sg*3,y),(x+sg*3,y+h//2),(x-sg*4,y+h)],np.int32)
                if q>.2:cv2.polylines(v,[P],False,(60,10,24),5);cv2.polylines(v,[P],False,(255,214,110) if j%2==0 else (255,96,80),2)
        L_(v,t,'neck','light','STIFF NECK','',None,RD);return v
    on=.18+.82*ss(t,l+.02,l+.62);k=ss(t,l+.30,l+.72);im=room(t,on);man(im,MB,t,x=158,y=292,open=(lp(.6,.10,ss(t,l+.1,l+.5)),)*2,worry=1.,brow=(-.35,-.35),flush=1.,sweat=1,dy=3*k,dx=5*k,lit=(1.05,1.0,.92))
    h,w=ARM['m'].shape;x,y=lp(170,-34,k),lp(150,22,k)+1.5*math.sin(t*3);a_,m=ARM['im'],ARM['m'];sd=np.zeros((H,W),np.uint8);blit(im,(ARM['im']*0+20).astype(np.uint8),ARM['m'],158+x-2,292+y+12,.45);blit(im,a_,m,158+x,292+y);lamp(im,on);v,p=view(im,*keys(t,[(l,(150,256,1.12)),(c['men'],(136,226,1.26))]));L_(v,t,'light','men','LIGHT HURTS','HIS EYES',None,AM);return v
# ---------------------------------------------------------------- the name, the fluid
def inside(t):
    a=c['men'];b=c['go'];g=ss(t,a+.2,a+.7);im=head(t,0,0,int(44*ss(t,a+.15,b)),.35+.35*g*(.5+.5*math.sin(t*5)));v,p=cam(im,*keys(t,[(a,(212,262,1.02)),(b,(212,236,1.14)),(c['fl'],(206,150,1.9)),(c['fl']+.28,(204,126,3.4))]))
    L_(v,t,'men','go','BACTERIAL','MENINGITIS',None,VI);L_(v,t,'go',c['fl']+.18,'GO INTO','THIS THIN LAYER',p(204,133),GR);return v
def germset(im,t,alive=lambda i:True,n=16,G_=None,dy=0,cl_=None):
    for i,(x,y,r) in enumerate(GP[:n]):
        if alive(i):(G_ or GM_).draw(im,x+4*math.sin(t*1.5+i),y+4*math.cos(t*1.2+i*2)+dy,r+.3*math.sin(t*.9+i))
def sea(t):
    a=c['fl']+.28;b=c['abx'];cx=keys(t,[(a,(220,190,1.5)),(a+.5,(220,236,1.14)),(b,(228,346,1.12))]);im=world(t,cx,0,0,0);germset(im,t);cortex(im,t,0,math.sin(t*8));v,p=cam(im,*cx);L_(v,t,a,'wraps','A LAYER','OF FLUID',None,GR);L_(v,t,'wraps','abx','IT WRAPS','THE BRAIN',p(214,CY0+20),GR);return v
# order in which the germs go
POP=[5,6,9,10,7,11,1,2,0,3,8,12,4,14,13,15]
PT={g:c['works']+.18+.03*0+(.0 if k<2 else .55+.17*(k-2))+(0 if k<2 else 0) for k,g in enumerate(POP)};PT[POP[1]]=c['works']+.48
def pops(im,t,PT_,soft=0.,life=1.5):
    for i,(x,y,r) in enumerate(GP):
        q=t-PT_.get(i,99);X,Y,R_=x+4*math.sin(min(t,PT_.get(i,99))*1.5+i),y+4*math.cos(min(t,PT_.get(i,99))*1.2+i*2),r
        if q<0:GM_.draw(im,X+(1.2*math.sin(t*50) if q>-.18 else 0),Y,R_+.0,sc=1+.12*cl(1+q/.18) if q>-.18 else 1.)
        else:
            GM_.burst(im,X,Y,R_,q,soft,life if soft<.5 else 2.4,3.0,24);toxspray(im,X,Y,q,int(lp(9,3,soft)),.42,1,i,soft)
            if q<.32 and soft<.5:ring(im,X,Y,18+90*q,(246,255,236),2)
            elif q<.7 and soft>=.5:ring(im,X,Y,16+30*q,(150,200,250),1)
def abx(t):
    """drug keys leave the vessel and lock on; then the walls give way"""
    a=c['abx'];w=c['works'];g=c['germs'];b=c['but'];cx=keys(t,[(a,(214,262,1.16)),(w,(206,330,1.32)),(g,(216,336,1.20)),(b,(224,350,1.12))]);hot=.16*ss(t,g,b);im=world(t,cx,hot,0,0);cortex(im,t,.05*ss(t,g,b),math.sin(t*8));pops(im,t,PT)
    r=np.random.default_rng(8)
    for i in range(46):
        tg=i%16;x,y,_=GP[tg];q=cl((t-a-.05-r.uniform(0,.75))/r.uniform(.55,.95));an=r.uniform(0,6.3);x0=x+r.uniform(-50,50);xx=lp(x0,x+17*math.cos(an),q);yy=lp(VY+r.uniform(-18,18),y+14*math.sin(an),q)
        if q>0 and t<PT[tg]+.03:blit(im,*DRT,xx,yy)
    v,p=cam(im,*cx);hd(v,t,ss(t,g,g+.18)) if t>=g else None
    L_(v,t,'abx','works','THE ANTIBIOTIC','ARRIVES',None,GR);L_(v,t,'works','germs','AND IT WORKS','',None,GR);L_(v,t,'germs','but','GERMS BURST','ONE BY ONE',None,VI);return v
# ---------------------------------------------------------------- what spills
def spill(t):
    a=c['but'];b=c['body'];q=t-a-.10;hot=lp(.16,.40,ss(t,a,b));im=np.zeros((H,W,3),np.uint8);fluid(im,(0,0,W,H),t,hot,None,0,.40);x,y=150,226
    for i,(gx,gy,gr) in enumerate(((36,120,.4),(268,96,-.5),(270,410,1.),(30,400,-.2))):
        u=t-a-.7-i*.42
        if u<0:GM_.draw(im,gx,gy,gr+.2*math.sin(t+i))
        else:GM_.burst(im,gx,gy,gr,u,0,2.6,3.2,8);toxspray(im,gx,gy,u,8,.5,1,i)
    if q<0:GB_.draw(im,x,y,.5,sc=1.08)
    else:
        # slow, so each piece can be read
        sq=.62*(1-math.exp(-q*1.5));r=np.random.default_rng(12)
        for i in range(60):
            an=r.uniform(0,6.3);d=r.uniform(8,150)*(1-math.exp(-q*r.uniform(.8,1.8)));k=TOX[int(r.integers(3))];blitr(im,*k,x+math.cos(an)*d,y+math.sin(an)*d+6*math.sin(t*2+i),0,1.35+.2*math.sin(t*6+i))
        GB_.burst(im,x,y,.5,sq,0,9.,3.4,10)
        if q<.5:ring(im,x,y,40+300*q,(246,255,236),2)
    v,p=view(im,*keys(t,[(a,(150,232,1.32)),(a+.5,(150,240,1.12)),(c['wall'],(150,240,1.12)),(c['pois'],(150,232,1.24)),(b,(150,236,1.4))]));hd(v,t)
    s=GB_.sh[3];L_(v,t,'but','wall','BUT EVERY ONE','SPILLS',None,VI);L_(v,t,'wall','pois','BITS OF WALL','',None,VI);L_(v,t,'pois','body','BITS OF POISON','',None,(255,120,60))
    e=lambda q_:1-math.exp(-q_*5.5)
    if c['wall']+.1<t<c['pois']:
        sq=.62*(1-math.exp(-q*1.5))
        for j in range(3):
            if 1:s=sorted(GB_.sh,key=lambda z:math.hypot(z[2],z[3])*z[5])[j];co,si=math.cos(.5),math.sin(.5);k=1+3.4*e(sq)*s[5];X,Y=p(x+(s[2]*co-s[3]*si)*k,y+(s[2]*si+s[3]*co)*k+10*sq*sq*.6*s[5]);ring(v,X,Y,25+2*math.sin(t*9),(30,8,50),4);ring(v,X,Y,25+2*math.sin(t*9),(232,196,255),2)
    return v
CELLP=[(-40,300,74),(-50,392,130),(-34,190,96),(480,330,330),(490,404,372),(476,196,318),(150,130,168),(300,130,262),(90,130,60),(380,130,396)]
CELLY=[330,410,190,316,400,186,316,330,346,352]
def anger(t):
    """white cells find the wreckage"""
    a=c['body'];o=c['over'];b=c['ves'];cx=keys(t,[(a,(220,330,1.12)),(o,(220,336,1.18)),(b,(220,330,1.30))]);hot=lp(.35,.9,ss(t,o-.15,b));im=world(t,cx,hot,0,.0,0);cortex(im,t,lp(.05,.25,ss(t,o,b)),math.sin(t*9),ss(t,o,b));r=np.random.default_rng(5)
    for i in range(40):x,y=r.uniform(10,430),r.uniform(160,440);blit(im,*TOX[i%3],x+5*math.sin(t*1.4+i),y+4*math.cos(t*1.7+i))
    for i in range(18):
        x,y=r.uniform(20,420),r.uniform(170,430);s=GM_.sh[i%len(GM_.sh)];blitr(im,s[0],s[1],x+4*math.sin(t+i),y+3*math.cos(t*1.3+i),i*50+t*20)
    for i,(x0,y0,x1) in enumerate(CELLP):
        q=ss(t,a+.05*i,a+.8+.06*i);k=ss(t,o-.05+.05*i,o+.35+.05*i);j=2.2*k;X,Y=lp(x0,x1,q)+j*math.sin(t*43+i),lp(y0,CELLY[i],q)+j*math.cos(t*39+i);blit(im,*WC[0],X,Y)
        if k>0:
            blit(im,*WC[1],X,Y,k)
            for w in range(5):
                u=(t*1.3+w/5+i*.13)%1;an=w*1.26+i;blit(im,*TOX[0],X+math.cos(an)*(26+44*u),Y+math.sin(an)*(26+44*u),k*(1-u))
    v,p=cam(im,*cx);hd(v,t);L_(v,t,'body','over','HIS BODY SEES','THE WRECKAGE',None,AM);L_(v,t,'over','ves','AND OVERREACTS','');return v
def vessels(t):
    a=c['ves'];b=c['brain'];g=ss(t,a+.08,a+.55);cx=keys(t,[(a,(180,VY+4,1.5)),(b,(210,VY+24,1.7))]);im=world(t,cx,.95,0,g);leak(im,t,g)
    for i,(x,y) in enumerate(((120,320),(260,328),(330,180),(70,180))):blit(im,*WC[1],x+2*math.sin(t*39+i),y+2*math.cos(t*35+i))
    v,p=cam(im,*cx);hd(v,t);L_(v,t,'ves','brain','THE VESSELS','LEAK',None,AM);return v
def swell(t):
    a=c['brain'];s=c['skull'];b=c['mid'];k=ss(t,a+.05,b-.5);im=head(t,1,k,0,.9);jx=1.1*math.sin(t*41)*ss(t,s+.3,b-.3);v,p=cam(im,*add3(keys(t,[(a,(216,236,1.12)),(s,(214,224,1.2)),(b,(224,170,1.62))]),(jx,0,0)))
    cxx,cyy=HBC
    for an in(-2.75,-2.2,-1.57,-.95,-.35):R=(74+20*k);x,y=p(cxx+1.12*R*math.cos(an),cyy+.80*R*math.sin(an));arrow(v,x,y,an,t,s=1.05)
    hd(v,t);L_(v,t,'brain','skull','THE BRAIN','SWELLS');L_(v,t,'skull','mid','INSIDE A SKULL',"THAT CAN'T",None,AM);return v
# ---------------------------------------------------------------- the nerve
def nerv(t):
    a=c['mid'];n=c['nerve'];b=c['surv'];sk=lp(.0,.85,ss(t,a+.3,b));fl=.55+.45*math.cos((t-a)*2*math.pi*.9);im=nerve(t,1.,HRG(t)*1.5*fl+.05,sk,0);earpulse(im,t,HRG(t)*fl);r=np.random.default_rng(3)
    for i in range(16):x,y=r.uniform(768,850),r.uniform(20,500);blit(im,*(TOX[2] if i%4 else WS[1]),x+4*math.sin(t*2+i),y+5*math.cos(t*1.6+i))
    v,p=cam(im,*keys(t,[(a,(856,300,1.12)),(n-.15,(800,372,1.26)),(n+.35,(752,392,1.62)),(b,(668,344,1.18))]));hd(v,t)
    L_(v,t,'mid','nerve','IN THE MIDDLE','OF THAT FIRE',None,AM);L_(v,t,'nerve','surv','THE NERVE THAT','CARRIES SOUND',p(*NPT[52]) if t<n+.9 else p(*NPT[30]),AM);return v
def arcs(im,t,side,k,broken):
    """sound coming to one ear"""
    for j in range(4):
        q=(t*1.1+j/4)%1;x=lp(-6 if side<0 else 306,50 if side<0 else 250,q);col=(255,214,84) if broken<.5 else (124,140,156);r=int(34-10*q);y=226+(0 if broken<.5 else int(26*q*broken));al=1-broken*q
        if al>.25:
            a0,a1=(-52,52) if side<0 else (128,232);cv2.ellipse(im,(int(x),int(y)),(r,int(r*1.5)),0,a0,a1,(24,34,60),7);cv2.ellipse(im,(int(x),int(y)),(r,int(r*1.5)),0,a0,a1 if broken<.5 else a0+(a1-a0)*al,col,3)
def silence(t):
    a=c['surv'];w=c['wake'];b=c['so'];k=ss(t,w+.1,w+.7);im=MORN.copy();arcs(im,t,-1,1,k);arcs(im,t,1,1,k);man(im,MB,t,open=(eyel(t,lp(.62,.95,k)),)*2,worry=.35+.65*k,brow=(.0+.25*k,)*2,gaze=(3.0*math.sin((t-w)*2.6)*k,0),y=318,lit=np.array([.96,1.,1.04]));v,p=view(im,*keys(t,[(a,(150,250,1.10)),(w,(150,246,1.12)),(b,(150,238,1.22))]))
    if k>0:g=(v@np.array([.3,.59,.11]))[...,None]*np.array([.90,.98,1.12]);v=np.clip(v*(1-.7*k)+g*.7*k,0,255).astype(np.uint8)
    hd(v,t);L_(v,t,'surv','wake','HE COULD SURVIVE','ALL THIS',None,GR);L_(v,t,'wake','so','AND WAKE UP','TO SILENCE');return v
# ---------------------------------------------------------------- again, with the calm
def rewind(t):
    """time runs back to the moment the walls crack; then the pearls arrive"""
    a=c['so'];s=c['send'];b=c['dex'];u=cl((t-a)/(s-a-.25));T=lp(c['but']-.05,c['works']+.12,u*u*(3-2*u));back=t<s-.22;cx=keys(t,[(a,(220,340,1.12)),(s,(214,330,1.18)),(b,(218,330,1.26))]);k=ss(t,s,s+.7)
    im=world(T if back else t,cx,(1-u)*.8,0,.6*(1-u),.45*k);cortex(im,t,.25*(1-u),math.sin(t*7));pops(im,T,PT) if back else pops(im,c['works']+.12+.0*(t-s),PT)
    if t>s-.1:
        r=np.random.default_rng(6)
        for i in range(44):
            q=(t-s+.1-r.uniform(0,.5))/r.uniform(.7,1.2);x=r.uniform(10,430);y0=r.uniform(-20,20)+VY;y1=r.uniform(290,430) if i%4 else r.uniform(150,200)
            if q>0:blit(im,*PRL[1+i%2],x+6*math.sin(t*2+i),lp(y0,y1,1-math.exp(-2.2*q)))
    v,p=cam(im,*cx)
    if back:
        for i in range(4):y=int((i*131-t*520)%VH);h=9+(i%3)*5;v[y:y+h]=np.roll(v[y:y+h],(14 if i%2 else -11),1);v[y:y+1]=(v[y:y+1]*.4+130).astype(np.uint8)
        P=[np.array([(x+22,112),(x,128),(x+22,144)],np.int32) for x in(98,126)];[(cv2.fillPoly(v,[q_+3],(10,6,20)),cv2.fillPoly(v,[q_],(255,240,210)),cv2.polylines(v,[q_],True,(20,12,34),2)) for q_ in P]
    hd(v,t);L_(v,t,'so','send','AS THE BURSTING','STARTS',None,VI);L_(v,t,'send','dex','SEND IN','THE CALM',None,BL_);return v
def dose(t):
    a=c['dex'];f=c['first'];b=c['wont'];xa=lp(260,0,ss(t,a-.02,a+.25));xd=lp(260,0,ss(t,a+.04,a+.34));p_=ss(t,f+.05,b-.15);im=syringes(t,p_,p_,xa,xd,0,(ss(t,f,f+.4),)*2)
    k=ss(t,f+.10,f+.35)
    if k>0:   # one bracket: the same moment
        for c_,w in(((14,12,26),9),((255,214,90),5)):x=262;h=int(81*k);cv2.line(im,(x,262-h),(x,262+h),c_,w);[cv2.line(im,(x-14,262+s*h),(x,262+s*h),c_,w) for s in(-1,1)]
        x0=112;im[238:288,x0+4:252]=(im[238:288,x0+4:252]*.6).astype(np.uint8);im[236:286,x0:248]=(14,12,26);im[238:284,x0+2:246]=(255,214,90);txt(im,(180,248),'FIRST',VT(32),(30,14,30),'mm');txt(im,(180,270),'DOSE',VT(32),(30,14,30),'mm')
    v,p=view(im,*keys(t,[(a,(150,250,1.10)),(f,(150,256,1.10)),(b,(150,262,1.13))]));L_(v,t,'dex','first','DEXAMETHASONE','',None,BL_,40);L_(v,t,'first','wont','WITH THE FIRST','ANTIBIOTIC DOSE',None,AM);return v
PT2={g:c['here']+.30+.13*k for k,g in enumerate(POP)}
def fear(t):
    """the tempting thought, crossed out; then the germs die and the pieces fall like snow"""
    a=c['wont'];h=c['here'];s=c['ster'];b=c['never'];cx=keys(t,[(a,(220,346,1.12)),(h,(220,338,1.16)),(h+.5,(214,344,1.26)),(s,(220,350,1.2)),(b,(220,384,1.14))]);im=world(t,cx,0,0,0,.42);cortex(im,t,0,math.sin(t*7));r=np.random.default_rng(6);pops(im,t,PT2,1.)
    for i in range(34):x,y=r.uniform(10,430),r.uniform(160,440);blit(im,*PRL[i%3],x+6*math.sin(t*1.3+i),y+5*math.cos(t*1.1+i))
    for i in range(30):   # the antibiotic does the killing
        tg=i%16;x,y,_=GP[tg];an=i*2.4;q=ss(t,h-.45+.13*POP.index(tg)*.9,h+.15+.13*POP.index(tg))
        if q>0 and t<PT2[tg]+.03:blit(im,*DRT,lp(x+40*math.cos(an),x+16*math.cos(an),q),lp(VY,y+13*math.sin(an),q))
    for i,(x,y) in enumerate(((60,372),(238,362),(386,376))):blit(im,*WC[0],x+3*math.sin(t+i),y+4*math.cos(t*1.2+i))
    v,p=cam(im,*cx);hd(v,t)
    if t<h+.95:
        q=t-a;z=card(v,q,'STEROIDS MAKE','IT WORSE?',196) 
        if z:cross(v,t-h-.02,*z)
    L_(v,t,h+.05,'ster','THE ANTIBIOTIC','DOES THE KILLING',None,GR);L_(v,t,'ster','never','STEROID LIMITS','THE DAMAGE',None,BL_);return v
def nodelay(t):
    a=c['never'];b=c['hour'];q=t-a;pa=ss(t,a+.55,b-.1);pd=0;im=syringes(t,pa,0,0,lp(0,150,ss(t,a+.02,a+.45))+3*math.sin(t*3),0,(ss(t,a+.5,a+.9),0));v,p=view(im,*keys(t,[(a,(150,262,1.13)),(b,(140,216,1.22))]));z=card(v,q-.12,'WAIT FOR','THE STEROID?',278) if t<b else None
    if z and q>1.0:cross(v,q-1.0,*z)
    L_(v,t,'never','hour',"DON'T DELAY",'THE ANTIBIOTIC');return v
def hour(t):
    a=c['hour'];b=c['test'];im=TRAY.copy();v,p=view(im,150,250,1.12+.05*(t-a));k=ss(t,a,a+.6);clockf(v,135,196,int(lp(70,94,ss(t,a-.05,a+.18))),52*k,k*52/60);L_(v,t,'hour','test','WITHIN THE HOUR','',None,GR,330);return v
def booth(t):
    a=c['test'];b=c['hear'];e=c['die'];im=BOOTH.copy();be=[b+.05,b+.45,b+.85] if 0 else [a+.55,b+.12,b+.55];sd=[-1,1,-1]
    for t0,s in zip(be,sd):
        for j in range(3):
            q=(t-t0-j*.09)/.5
            if 0<q<1:x=150+s*(126-0);cv2.ellipse(im,(150+s*84,228),(int(18+40*q),int(26+54*q)),0,-60 if s>0 else 120,60 if s>0 else 240,(30,10,34),6);cv2.ellipse(im,(150+s*84,228),(int(18+40*q),int(26+54*q)),0,-60 if s>0 else 120,60 if s>0 else 240,(255,220,96),3)
    hit=max([ss(t,q+.10,q+.22)*(1-ss(t,q+.40,q+.55)) for q in be]);man(im,MB,t,open=(eyel(t,.85),)*2,worry=.0,smile=.45+.4*hit,gaze=(0,.4),y=318,brow=(.12*hit,)*2);blit(im,PH['im'],PH['m'],150,318)
    v,p=view(im,*keys(t,[(a,(150,250,1.10)),(e,(150,240,1.20))]));hd(v,t);L_(v,t,'test','hear','BEFORE HOME','',None,GR);L_(v,t,'hear','die','TEST HIS HEARING','',None,GR);return v
def quiet(t):
    """the last pair dies softly beside a calm brain"""
    a=c['die'];l=c['let'];im,m=hookbg(t-DUR);
    ov=im.copy();x,y,r=150,118,-.55;q=t-l-.10
    for i in range(20):
        rr=np.random.default_rng(i);blit(im,*PRL[i%3],rr.uniform(10,290)+5*math.sin(t*1.2+i),(rr.uniform(0,230)+t*14)%240,.95)
    for i,(gx,gy,gr) in enumerate(HGS[:9]):
        u=t-a-.25-i*.10
        if u<0:GM_.draw(im,gx,gy,gr)
        else:GM_.burst(im,gx,gy,gr,u,1.,2.0,1.);toxspray(im,gx,gy,u,2,.3,1,i,1.)
    if q<0:GB_.draw(im,x,y,r+.05*math.sin(t*2))
    else:GB_.burst(im,x,y,r,q,1.,LOOP-l+.25,1.);[ring(im,x,y,30+26*q+k*9,(150,204,250),1) for k in range(2) if q<.9]
    v,p=view(im,*keys(t,[(a,(150,240,1.11)),(l,(150,200,1.18)),(LOOP,(182,150,1.30))]));L_(v,t,'die','let','THE GERMS','HAVE TO DIE',None,VI);L_(v,t,'let',LOOP+.02,'LET THEM DIE','QUIETLY',None,BL_);return v
S_=[('why',hook),('he',why),('men',him),(c['fl']+.28,inside),('abx',sea),('but',abx),('body',spill),('ves',anger),('brain',vessels),('mid',swell),('surv',nerv),('so',silence),('dex',rewind),('wont',dose),('never',fear),('hour',nodelay),('test',hour),('die',booth),(LOOP,quiet)]
CT=['why','he','neck','light','men',c['fl']+.28,'abx','but','body','ves','brain','mid','surv','so','dex','wont','never','hour','test','die',LOOP]
def frame(t):
    t=float(t)
    for e,f in S_:
        if t<(c[e] if isinstance(e,str) else e):v=f(t);break
    else:v=hook(t,True)
    return cuts(v,t,C,CT)
if __name__=='__main__':main('quietburst',frame,DUR,sys.argv)
