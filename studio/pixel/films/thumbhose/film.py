import sys;sys.path[:0]=['/home/claude/px/vid/thumbhose','/home/claude/px']
from scen import *
import scen
C,DUR=cues('thumbhose',dict(every=('every doctor',0,-.02),same=('the same',0,-.04),whoosh0=('loud whoosh',0,-.02),today=('today',0,-.03),whisper=('its a',0,-.02),why=('so why',0,-.08),
  he=('hes 78',0,-.09),door=('the door',0,-.05),stiff=('gone stiff',0,-.10),chalky=('and chalky',0,.02),beat=('with every',0,-.08),forced=('is forced',0,-.06),slit=('a slit',0,-.04),fast=('fast rough',0,-.08),noise=('makes noise',0,-.03),thats=('thats the',0,-.05),doctors=('doctors call',0,-.10),
  but=('but the',0,-.08),narrow=('a narrow',0,-.04),strong=('and a strong',0,-.02),years=('for years',1,-.08),now=('now its',0,-.05),each=('and each',0,-.07),less=('less blood less',0,-.06),less2=('less noise',0,-.04),didnt=('the door didnt',0,-.09),heal=('didnt heal',0,0.),push=('the push',0,-.08),weak=('got weak',0,-.04),
  ears=('so your',0,-.08),cant=('cant grade',0,-.02),ultra=('an ultrasound',0,-.09),can=('can it',0,-.02),meas=('it measures',0,-.08),speed=('fast the',0,-.05),small=('how small',0,-.05),stairs=('and ask',0,-.09),breath=('out of',1,-.06),pain=('chest pain',0,-.07),faint=('nearly fainted',0,-.07),
  dont=('then dont',0,-.09),tread=('treadmill',0,0.),very=('a very',0,-.09),sym=('with symptoms',0,-.05),needs=('needs replacing',0,-.08),loud=('the loud',0,-.09),this=('this one',0,-.08),whis=('whispering',0,-.02),lean=('lean in',0,-.09)),tail=1.0)
c=C
PER=.82;T0=.17
PH=lambda t:((t-T0)/PER)%1
fe_=lambda t:(lambda p:math.sin(math.pi*p/.40) if p<.40 else 0.)(PH(t))
sqz=lambda t:(lambda p:ss(p,0,.24)*(1-ss(p,.40,.66)))(PH(t))
_i=lambda t,K:float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def loud(t):return _i(t,[(0,1),(c['today'],1),(c['today']+.42,.10),(c['he']+1.9,.10),(c['stiff']+.2,.8),(c['years'],.8),(c['years']+.9,1.),(c['now'],1.),(c['each'],.55),(c['less2']+.3,.10),(c['loud']-.1,.10),(c['loud']-.02,1.),(c['this'],1.),(c['this']+.4,.10)])
def push(t):return _i(t,[(0,.8),(c['years'],.8),(c['years']+.9,1.),(c['now'],1.),(c['each']+.25,.42),(c['less2']+.2,.26),(c['loud']-.1,.26),(c['loud']-.02,1.),(c['this'],1.),(c['this']+.4,.26)])
_T=np.arange(0,DUR+2,.01);_Q=np.cumsum([(max(fe_(x),0.)*.95+.05)*push(x) for x in _T])*.01*2.1;QQ=lambda t:float(np.interp(t,_T,_Q))
TIRED=lambda t:_i(t,[(c['now']-.05,0),(c['now']+.55,1.)])
def landed(t,ts):return ss(t,ts-.17,ts)
COL=[(196,52,66),(44,150,120),(60,96,190)]
LAND=[T0,c['every']+.12,c['same']+.16]
def hook(t):
    """three visits, three stethoscopes, one sound"""
    k=max([i for i,b in enumerate(LAND) if t>=b-.17] or [0]);b=LAND[k];u=landed(t,b);if_=t<b;L=loud(t);p=PH(t);bt=max(0,t-(T0+math.floor((t-T0)/PER)*PER)) if t>T0 else 0
    j=2.4*L*math.exp(-bt*9)*math.sin(bt*50) if t>T0 else 0;im=chestim(t,j);x=lp(AREA[0]+110,AREA[0],u);y=lp(AREA[1]-120,AREA[1],u)+j
    if t>T0+.02:rings(im,AREA[0],AREA[1]+j,bt,L,AMB if L>.35 else (246,232,196),5,wob=L)
    ST_(im,x,y,COL[k],u);return im
def ears(t):
    p=max(0,t-(T0+math.floor((t-T0)/PER)*PER));im=chestim(t);rings(im,*AREA,p,.12,(246,232,196),1);ST_(im,*AREA,COL[1],1.);return im
def heartsc(t,big):
    L=loud(t);p=PH(t);im=BGI.copy();i=int(p*16) if L>.4 else int(16*(.0+.12*math.sin(math.pi*min(1,p*2))))%16;bt=p*PER;s=1.+.05*L*math.exp(-bt*7)*math.sin(min(bt*18,3.14));rings(im,132,190,bt,L,AMB if L>.35 else (214,226,206),5,wob=L);heartat(im,i,150,262,s*1.0,ss(t,c['this'],c['this']+.35)*.72);return im
def climbim(k,i):return CL[k][i]['im'].copy()
def frame(t):
    t=float(t);fe=fe_(t);Q=QQ(t);P=push(t);p=PH(t);hud=True;name='SOUND' if t<c['doctors'] else 'MURMUR';y0=24;hh=40
    if t<c['why']:
        im=hook(t);z=1+.0*t;L=loud(t);sh=shake(t-T0,7) if t<T0+.4 else (0,0);cam=keys(t,[(0,(146,232,1.12)),(c['every'],(142,226,1.18)),(c['today'],(138,222,1.28)),(c['why'],(134,214,1.62))]);v,q=view(im,cam[0]+sh[0],cam[1]+sh[1],cam[2])
        LB(v,t,.02,c['whoosh0']-.45,'FOR YEARS','EVERY DOCTOR');LB(v,t,c['whoosh0']-.40,c['today']-.04,'THE SAME','LOUD WHOOSH',None,GOLD);LB(v,t,c['today']+.02,c['why']-.05,'TODAY',"IT'S A WHISPER",None,BLU);hh=52
    elif t<c['he']:
        a=c['why'];im=CLIN.copy();d=DOC_.face(open=(blink(t,2.7,.4),)*2,brow=(.1,.1),worry=.7,gaze=(-3.,-1.),smile=-.25);bust(im,DOC_,d,238,276,.74);h=HIM_.draw(open=(blink(t,2.3,1.2)*.95,)*2,brow=(.35,.35),worry=.9,gaze=(2.6*ss(t,a+.5,a+.7),0),smile=-.35);bust(im,HIM_,h,96,318+int(1.4*math.sin(t*4)),.92)
        v,q=view(im,*keys(t,[(a,(150,236,1.12)),(c['he'],(142,214,1.24))]));LB(v,t,a+.02,c['he']-.05,'SO WHY IS NOBODY','SMILING?')
    elif t<c['stiff']:
        a=c['he'];im=ghost(t,p,0.);b=c['door'];v,q=view(im,*keys(t,[(a,(152,232,1.12)),(b,(154,228,1.35)),(c['stiff']-.25,(149,217,3.0)),(c['stiff'],(148,214,4.4))]))
        if t>b:x,y=q(*ROOT_);r=int(11+7*ss(t,b,c['stiff'])+2*math.sin(t*9));cv2.circle(v,(int(x),int(y)),r,(40,8,14),6);cv2.circle(v,(int(x),int(y)),r,(255,236,170),3);LB(v,t,a+.02,b-.04,"HE'S 78",'',None,GOLD)
        LB(v,t,b,c['stiff']-.04,'THE DOOR OUT','OF HIS HEART',q(*ROOT_),RED)
    elif t<c['beat']:
        a=c['stiff'];g=ss(t,a+.10,c['chalky']+.35);i=int(round(g*10));im=enface('grow',i,.5 if i<6 else .0,t*1.2,2,i<6);v,q=view(im,*keys(t,[(a,(150,262,1.14)),(c['beat'],(150,252,1.42))]));LB(v,t,a+.05,c['chalky']-.04,'IT WENT STIFF','');LB(v,t,c['chalky'],c['beat']-.04,'IT WENT STIFF','AND CHALKY',q(120,330),GOLD)
    elif t<c['forced']:
        a=c['beat'];im=mid(t,p,Q,.42*sqz(t)*P,fe,P,.10);v,q=view(im,*keys(t,[(a,(140,270,1.10)),(c['forced']-.25,(138,264,1.16)),(c['forced'],(126,210,2.1))]));LB(v,t,a+.05,c['forced']-.05,'WITH EVERY BEAT','')
    elif t<c['doctors']:
        a=c['forced'];im=near(t,p,Q,fe,P);b=c['fast'];v,q=view(im,*keys(t,[(a,(148,286,1.5)),(c['slit']+.3,(148,276,1.9)),(b-.12,(148,274,1.94)),(b+.4,(158,186,1.42)),(c['thats'],(160,180,1.3)),(c['doctors'],(162,176,1.16))]))
        LB(v,t,a+.05,b-.06,'BLOOD IS FORCED','THROUGH A SLIT',q(*NSL) if t<b-.15 else None,GOLD);LB(v,t,b,c['thats']-.04,'FAST ROUGH BLOOD','MAKES NOISE');LB(v,t,c['thats'],c['doctors']-.05,"THAT'S",'THE WHOOSH',None,GOLD)
        if t>c['noise']:
            bt=p*PER;yy=q(170,170)
            for i in range(3):
                r=(bt-i*.12)*300
                if 8<r<150:
                    for s in(200,-20):cv2.ellipse(v,(int(yy[0]),int(yy[1])),(int(r),int(r)),0,s-34,s+34,(70,20,10),6);cv2.ellipse(v,(int(yy[0]),int(yy[1])),(int(r),int(r)),0,s-34,s+34,AMB,3)
    elif t<c['but']:
        a=c['doctors'];im=ghost(t,p);bt=p*PER;rings(im,146,212,bt,.55,AMB,4,wob=.8);ST_(im,*AREA,COL[1],1.,.8);v,q=view(im,*keys(t,[(a,(146,216,1.7)),(c['but'],(146,222,1.45))]));LB(v,t,a+.04,c['but']-.05,'DOCTORS CALL IT','A MURMUR',None,GOLD)
    elif t<c['years']:
        a=c['but'];n,s=c['narrow'],c['strong'];w=_i(t,[(a,.55),(s,.55),(s+.55,1.)]);v,q=view(hose(t,w),*keys(t,[(a,(150,250,1.12)),(n-.05,(150,246,1.16)),(n+.3,(160,226,1.75)),(s-.02,(160,226,1.8)),(s+.3,(124,240,1.36)),(c['years'],(130,236,1.28))]))
        LB(v,t,a+.03,n-.05,'THE NOISE NEEDS','TWO THINGS');LB(v,t,n,s-.03,'1. A NARROW DOOR','',None,GOLD);LB(v,t,s,c['years']-.05,'2. A STRONG PUSH','',None,GRN)
    elif t<c['each']:
        a=c['years'];n=c['now'];th=.10+.14*ss(t,a+.1,a+1.2);tr=TIRED(t);am=lp(.42*P,.40*P*.55,tr);im=mid(t,p,Q,am*sqz(t)-.10*tr,fe,P,th,tr);v,q=view(im,*keys(t,[(a,(142,268,1.10)),(n-.1,(150,276,1.15)),(n+.3,(150,276,1.17)),(c['each'],(146,268,1.13))]));LB(v,t,a+.03,n-.05,'FOR YEARS','IT PUSHED HARDER',None,GRN);LB(v,t,n,c['each']-.05,"NOW IT'S",'WORN OUT')
        if t<n:calendar(v,t,a+.05,194,284)
    elif t<c['didnt']:
        a=c['each'];b=c['less'];im=near(t,p,Q,fe*.9,P,1.);v,q=view(im,*keys(t,[(a,(148,264,1.55)),(b-.1,(150,252,1.45)),(b+.35,(158,196,1.32)),(c['didnt'],(158,194,1.24))]));LB(v,t,a+.03,b-.05,'EACH BEAT SENDS','LESS BLOOD');LB(v,t,b,c['less2']-.03,'LESS BLOOD','',None,BLU);LB(v,t,c['less2'],c['didnt']-.05,'LESS BLOOD','LESS NOISE',None,BLU)
    elif t<c['push']:
        a=c['didnt'];i=0 if fe<.05 else 1+min(2,int(fe*2.99));im=enface('beat',i,fe*.6,Q,3);v,q=view(im,*keys(t,[(a,(150,250,1.3)),(c['push'],(150,262,1.7))]));k=ss(t,a+.12,a+.34)
        for s in(-1,1):
            x,y=q(147+s*lp(26,5.5,k),302);x,y=int(x),int(y);cv2.line(v,(x,y-24),(x,y+24),(40,10,16),6);cv2.line(v,(x,y-24),(x,y+24),(255,236,120),3);cv2.line(v,(x,y),(x+s*26,y),(40,10,16),6);cv2.line(v,(x,y),(x+s*26,y),(255,236,120),3)
        LB(v,t,a+.03,c['push']-.05,'THE DOOR',"DIDN'T HEAL")
    elif t<c['ears']:
        a=c['push'];w=_i(t,[(a,.9),(a+.12,.9),(a+.5,.22)]);v,q=view(hose(t,w),*keys(t,[(a,(130,240,1.26)),(c['ears'],(140,236,1.4))]));LB(v,t,a+.02,c['ears']-.05,'THE PUSH','GOT WEAK')
    elif t<c['ultra']:
        a=c['ears'];v,q=view(ears(t),*keys(t,[(a,(134,216,1.5)),(c['ultra'],(130,212,1.66))]));z=card(v,t-a-.02,'QUIET MEANS','MILD',262);cross(v,t-c['cant']-.03,*z);LB(v,t,a+.05,c['ultra']-.05,'YOUR EARS',"CAN'T GRADE THIS")
    elif t<c['meas']:
        a=c['ultra'];im=chestim(t);k=ss(t,a+.02,a+.30);probe(im,lp(300,172,k),lp(150,286,k),lp(120,148,k))
        if k>=1:
            for i in range(3):
                r=((t-a-.3)*120-i*20);
                if 6<r<96:cv2.ellipse(im,(172,282),(int(r),int(r)),0,30,150,(20,60,60),5);cv2.ellipse(im,(172,282),(int(r),int(r)),0,30,150,(150,240,226),3)
        v,q=view(im,*keys(t,[(a,(150,250,1.14)),(c['meas'],(162,262,1.45))]));LB(v,t,a+.04,c['meas']-.05,'AN ULTRASOUND','CAN',None,GRN)
    elif t<c['stairs']:
        a=c['meas'];s=c['small'];im=echo(t,.95 if t>=s else fe*.9+.1*(fe>0),Q,ss(t,s+.05,s+.4));v,q=view(im,*keys(t,[(a,(150,250,1.12)),(s-.05,(154,236,1.24)),(s+.35,(150,262,2.0)),(c['stairs'],(150,262,2.1))]));LB(v,t,a+.04,s-.05,'IT MEASURES','HOW FAST IT GOES',None,BLU);LB(v,t,s,c['stairs']-.05,'AND HOW SMALL','THE GAP IS',None,GOLD)
        if t<s:dial(v,t,cl(ss(t,c['speed']-.15,c['speed']+.4)*(.74+.10*fe),0,1),214,108,38)
        hud=False
    elif t<c['dont']:
        a=c['stairs'];b,g,f=c['breath'],c['pain'],c['faint'];hud=False
        if t<b-.28:im=climbim('climb',int((t-a)*20)%16)
        elif t<b+.05:im=climbim('slow',min(5,int((t-b+.28)*18)))
        elif t<g:im=climbim('tired',int((t-b)*9)%6)
        elif t<f:n=int((t-g)*16);im=climbim('pain',n if n<5 else 4+(n//3)%3)
        else:im=climbim('faint',min(6,int((t-f)*11)))
        k,i=('tired',0) if t<g else ('pain',4);
        if g<=t<f:
            x,y=CL['pain'][4]['pts']['chest'];r=20+5*math.sin(t*10);kk=(np.hypot(X_-x,Y_-y)<r)&(TL<.5);im[kk]=np.clip(im[kk]*.45+np.array([255,50,50])*.55,0,255).astype(np.uint8)
        v,q=view(im,*keys(t,[(a,(150,250,1.12)),(b,(156,238,1.18)),(b+.4,(176,206,1.5)),(g,(176,204,1.56)),(f,(180,208,1.6)),(c['dont'],(186,214,1.5))]))
        if t>=f:                                                 # his sight closes in
            q_=ss(t,f+.05,c['dont']-.1);yy,xx=np.mgrid[0:VH,0:VW];kk=(np.hypot((xx-135)/1.0,(yy-200)/1.35)>lp(260,128,q_)+22*TLS);v[kk]=(v[kk]*.25).astype(np.uint8)
        LB(v,t,a+.03,b-.05,'ASK ABOUT','THE STAIRS',None,GRN);LB(v,t,b,g-.04,'OUT OF BREATH?','');LB(v,t,g,f-.04,'CHEST PAIN?','');LB(v,t,f,c['dont']-.05,'NEARLY FAINTED?','')
    elif t<c['very']:
        a=c['dont'];v,q=view(treadmill(t),*keys(t,[(a,(160,262,1.10)),(c['very'],(160,266,1.16))]));z=(58,150,176,214);cross(v,t-c['tread']+.05,*z);LB(v,t,a+.03,c['very']-.05,"DON'T PUT HIM",'ON A TREADMILL',None,RED,44);hud=False
    elif t<c['loud']:
        a=c['very'];n=c['needs']
        if t<n:i=0 if fe<.05 else 1+min(2,int(fe*2.99));im=enface('beat',i,fe*.5,Q,3);v,q=view(im,*keys(t,[(a,(150,252,1.26)),(n,(150,254,1.42))]));LB(v,t,a+.03,c['sym']-.04,'VERY TIGHT VALVE','');LB(v,t,c['sym'],n-.04,'VERY TIGHT VALVE','+ SYMPTOMS')
        else:
            u=t-n;k=ss(u,.16,.52);i=int(round(4*k)) ;im=enface('new',i,1. if k>.3 else 0.,t*1.3,2,True);v,q=view(im,*keys(t,[(n,(150,252,1.55)),(n+.25,(150,252,1.30)),(c['loud'],(150,256,1.36))]));LB(v,t,n,c['loud']-.05,'IT NEEDS','REPLACING',None,GRN)
        hud=False
    elif t<c['lean']:
        a=c['loud'];b=c['this'];v,q=view(heartsc(t,1),*keys(t,[(a,(150,246,1.12)),(b,(150,240,1.2)),(b+.4,(150,236,1.26)),(c['lean'],(148,220,1.42))]));LB(v,t,a+.03,b-.05,'THE LOUD HEART','WAS FIGHTING',None,GOLD);LB(v,t,b,c['lean']-.05,'THIS ONE','IS WHISPERING',None,BLU)
    else:
        a=c['lean'];e=DUR;im=chestim(t);k=ss(t,a+.02,a+.75);k2=1-(1-k)**2*1.;x=lp(AREA[0]+200,AREA[0]+66,k2)+44*ss(t,e-.32,e);y=lp(AREA[1]-200,AREA[1]-62,k2)-58*ss(t,e-.32,e)+2*math.sin(t*7);p_=max(0,p*PER)
        if t<e-.25:rings(im,*AREA,p_,.10,(246,232,196),1)
        ST_(im,x,y,COL[0],0.);v,q=view(im,*keys(t,[(a,(140,214,1.5)),(e-.35,(142,226,1.30)),(e,(146,232,1.12))]));LB(v,t,a+.03,e-.10,'LEAN IN','',None,GOLD);hh=52
    if hud:
        if t<c['why']:y0=24;a0=0
        else:a0=None
        if c['but']<=t:hh=40
        if not(c['but']<=t<c['years'] or c['push']<=t<c['ears']):paper(v,t,loud,PH,y0,hh,name)
        if c['narrow']<=t<c['ears'] :
            yy=72 if not(c['but']<=t<c['years'] or c['push']<=t<c['ears']) else 28
            gp=P if t>=c['years'] else (_i(t,[(c['strong'],.3),(c['strong']+.5,1.)]))
            gauges(v,t,gp,c['narrow'],c['strong'],yy)
        if c['loud']<=t<c['lean']:gauges(v,t,P,c['loud']-1,c['loud']-1,72)
    return cuts(v,t,C,['why','he','stiff','beat','forced','doctors','but','years','each','didnt','push','ears','ultra','meas','stairs','dont','very','needs','loud','lean'])
if __name__=='__main__':main('thumbhose',frame,DUR,sys.argv)
