"""Two tablets were fine. The third one starved the filter."""
import sys;sys.path[:0]=['/home/claude/px/vid/thirdtablet','/home/claude/px']
from scen import *
import kit;os.chdir('/home/claude/px')
C,DUR=cues('thirdtablet',dict(perf=('perfect',0,-.10),hurt=('then his knee',0,-.08),bought=('and he bought',0,-.08),third=('a third',0,-.02),why=('why did',0,-.08),kid=('his kidney',0,-.02),this=('this is one',0,-.08),runs=('it runs',0,-.08),blood=('blood comes',0,-.08),leaves=('leaves on',0,-.06),first=('his first',0,-.08),ace=('ace inhibitor',0,-.05),opens=('it opens',0,-.08),press=('so the pressure',0,-.06),second=('his second',0,-.08),water=('water tablet',0,-.05),lowers=('it lowers',0,-.08),less=('less blood',0,-.08),copes=('the kidney copes',0,-.08),makes=('it makes',0,-.06),holds=('holds the',0,-.05),that=('and that signal',0,-.08),ibu=('ibuprofen',0,-.10),off=('switches off',0,-.02),tight=('so the way',0,-.08),tens=('tightens',0,-.05),wayout=('the way out',1,-.08),tank=('the tank is',0,-.02),slack=('and the filter',0,-.06),goes=('goes slack',0,-.02),didnt=('he didnt',0,-.08),only=('its only',0,-.08),said=('he said',0,-.02),ask=('so ask',0,-.06),nobody=('nobody',0,-.04),withh=('with those',0,-.08),keep=('keep anti',0,-.06),away=('away',0,-.05),para=('parasatomol',0,-.08),enough=('may be',0,-.04),already=('already',0,-.08),three=('all three',0,-.04),stop=('stop the',0,-.08),pain=('painkiller',0,-.04),check=('check his',0,-.08),pot=('potassium',0,-.12),each=('each tablet',0,-.08),good=('good reason',0,-.05),got=('the kidney got',0,-.08),all3=('all three',1,-.05)) ,tail=1.10)
c=C;PNKc=(226,40,140);GOL=(226,150,30);SKY=(40,140,200);CRI=(210,50,70);PUR=(130,96,220);SEA=(20,140,130)
import film3 as F3,inspect
exec(inspect.getsource(F3.label).replace("y=min(y,366) if y>200 else y","y=int(y)"),globals().update({k:v for k,v in vars(F3).items() if k not in globals() and not k.startswith('__')}) or globals())
def LB(v,t,a,b,s1,s2='',ptr=None,acc=CRI,y=None):label(v,t,a,b,s1,s2,26,(374 if s2 else 392) if y is None else y,ptr,acc)
HIT=.36;END=DUR-.40
# --- the state of the filter, one story
I_=lambda t:k1(t,[(c['copes'],5.4),(c['holds']-.05,5.4),(c['holds']+.55,8.),(c['tight']+.02,8.),(c['tens']+.38,0.),(c['check']+.05,0.),(c['check']+.80,5.4)])
O_=lambda t:k1(t,[(c['opens']+.08,1.),(c['opens']+.75,4.)])
SL=lambda t:k1(t,[(c['press']+.1,0.),(c['press']+1.0,1.),(c['less'],1.),(c['less']+.7,2.2),(c['holds'],2.2),(c['holds']+.6,.8),(c['tight']+.2,.8),(c['tens']+.45,4.),(c['slack']+.05,4.6),(c['goes']+.45,8.),(c['check'],8.),(c['check']+1.0,1.5)])
LV=lambda t:k1(t,[(c['lowers']+.15,.86),(c['lowers']+.85,.36)])
PRS=lambda t:k1(t,[(c['press']+.05,.95),(c['press']+.9,.83),(c['less']-.1,.83),(c['less']+.6,.64),(c['holds'],.64),(c['holds']+.6,.76),(c['tight']+.1,.76),(c['tens']+.45,.44),(c['tank'],.42),(c['tank']+.5,.34),(c['slack'],.33),(c['goes']+.5,.07),(c['check']+.05,.07),(c['check']+1.05,.74)])+.010*math.sin(t*6.6)
FLW=lambda t:k1(t,[(c['lowers']+.4,1.),(c['less']+.5,.62),(c['holds'],.62),(c['holds']+.6,.78),(c['tight']+.2,.78),(c['tens']+.4,.30),(c['check']+.1,.30),(c['check']+.9,.75)])
DRP=lambda t:k1(t,[(c['press'],1.),(c['press']+.9,.85),(c['less'],.85),(c['less']+.7,.60),(c['holds'],.60),(c['holds']+.6,.78),(c['tight']+.2,.78),(c['tens']+.4,.30),(c['slack'],.24),(c['goes']+.2,0.),(c['check']+.25,0.),(c['check']+.7,.8)])
_T=np.arange(0,DUR+1,.02);PH=np.cumsum([.34*(.25+.75*FLW(x)) for x in _T])*.02
def prop(t):
    L=[]
    for j in range(5):
        a=c['holds']-.10+j*.09;g=c['off']-.02+[2,0,4,1,3].index(j)*.085
        L.append(0 if t<a or t>g+.40 else (1+(t-g)/.40 if t>g else ss(t,a,a+.22)))
    return L
def FF(t,**k):return filt(t,I_(t),O_(t),SL(t),LV(t),float(np.interp(t,_T,PH)),t*.36,DRP(t),prop=prop(t),flow=FLW(t),**k)
def tiltpalm(t,**k):
    q=t-HIT;im=palm(t,q3=min(.999,t/HIT*.90+.10) if t<HIT else 1+q,**k);r=0. if q<0 else 9*(1-math.exp(-q*16)*math.cos(q*15));dx,dy=shake(q,7);return vw(im,212+dx,382+dy,lp(1.12,1.24,ss(t,HIT-.02,HIT+.12)),r+1e-6)
def tcard(t,a,n,bg,label1,label2,b,acc):
    """one tablet comes down on its own colour"""
    im=bg[swi(t)].copy();q=t-a;L_=.20;y=lp(-90,206,cl(q/L_)**1.7) if q<L_ else 206-22*abs(math.sin((q-L_)*12))*math.exp(-(q-L_)*7);tab(im,n,150,y,1.65 if q>L_ else 1.9,6*math.sin(t*1.8)+(40*(1-q/L_) if q<L_ else 0),(10,14))
    dx,dy=shake(q-L_,7);v,p=vw(im,150+dx,250+dy,lp(1.13,1.22,ss(t,a,b)))
    if L_<q<L_+.25:x,y=p(150,210);cv2.ellipse(v,(x,y),(int(80+300*(q-L_)),int(60+220*(q-L_))),0,0,360,(255,255,250),3)
    k=ss(q,.18,.32);r=int(24*k)
    if r>3:cv2.circle(v,(44,64),r+3,(18,14,30),-1);cv2.circle(v,(44,64),r,(250,246,236),-1);k>.8 and txt(v,(45,65),str(n),VT(48),(22,18,30),'mm')
    return v
def icon(v,kind,x,y,t):
    if kind=='dial':dial(v,x,y,30,.40+.015*math.sin(t*8),t)
    elif kind=='tap':
        cv2.circle(v,(x+3,y+5),33,(60,54,84),-1);cv2.circle(v,(x,y),34,(18,14,30),-1);cv2.circle(v,(x,y),32,(226,246,250),-1);drop(v,x,y+6+2*math.sin(t*5),15)
    else:
        cv2.circle(v,(x+3,y+5),33,(60,54,84),-1);cv2.circle(v,(x,y),34,(18,14,30),-1);yy,xx=np.mgrid[y-32:y+33,x-32:x+33];k=(xx-x)**2+(yy-y)**2<32**2;s=v[y-32:y+33,x-32:x+33];s[k]=KNEEI[k];cv2.circle(v,(x,y),12+int(3*math.sin(t*8)),(240,50,70),2)
def frame(t):
    t=float(t)
    if t<c['perf']:
        v,p=tiltpalm(t);LB(v,t,.05,c['perf']-.03,'TWO TABLETS','FOR YEARS',None,SKY)
    elif t<c['hurt']:                                                   # the good years
        a=c['perf'];im=TER['calm'][int(t*1.6)%2]['im'].copy();petals(im,t,5);v,p=vw(im,*keys(t,[(a,(150,262,1.14)),(c['hurt'],(140,272,1.30))]));q=ss(t,a+.02,a+.20);dial(v,int(lp(330,206,q)),92,44,.40+.10*math.exp(-3*max(0,t-a-.2))*math.sin((t-a)*14),t);tick(v,236,132,t-a-.42,1.2);LB(v,t,a+.05,c['hurt']-.03,'BLOOD PRESSURE','PERFECT',None,SEA)
    elif t<c['bought']:
        a=c['hurt'];n=[0,1,2,1][int(t*5)%4];im=TER['hurt'][n]['im'].copy();x,y=TER['kn'][0];k=ss(t,a+.12,a+.35);petals(im,t,3)
        halo(im,x,y,26,(255,70,60),.8*k)
        for j in range(3):
            rr=(t*1.3+j/3)%1
            if k>0 and rr<.9:cv2.circle(im,(int(x),int(y)),int(8+36*rr),(255,int(120-100*rr),70),2)
        v,p=vw(im,*keys(t,[(a,(140,262,1.16)),(a+.35,(136,284,1.55)),(c['bought'],(138,292,1.72))]));LB(v,t,a+.05,c['bought']-.03,'THEN HIS KNEE','HURT')
    elif t<c['why']:                                                    # the paper bag, the box, the third tablet
        a,b=c['bought'],c['third'];im=TWS[swi(t)].copy();q=t-a;big(im,PR['bag'],204,lp(-140,170,cl(q/.16)**1.5) if q<.16 else 170,.86,4*math.exp(-q*5)*math.sin(q*30),(12,16));e=ss(t,a+.16,a+.36);big(im,IBU[0],lp(330,128,e),236,.80,-6+10*(1-e),(9,12)) if e>0 else None
        qq=t-b
        if qq>0:x=lp(120,152,ss(qq,0,.16));y=lp(230,316,ss(qq,0,.16)**1.4)-(12*abs(math.sin((qq-.16)*13))*math.exp(-(qq-.16)*8) if qq>.16 else 0);tab(im,3,x,y,.80,40*math.exp(-qq*5),(5,8))
        dx,dy=shake(t-a-.16,5);v,p=vw(im,150+dx,lp(238,250,ss(t,a,c['why']))+dy,lp(1.12,1.20,ss(t,a,c['why'])));LB(v,t,a+.05,c['why']-.03,'HE BOUGHT','A THIRD',None,PNKc)
    elif t<c['this']:                                                   # the question
        a,k=c['why'],c['kid'];im=back(t,ss(t,a+.05,a+.40),ss(t,k,k+.65));v,p=vw(im,*keys(t,[(a,(150,205,1.45)),(a+.45,(150,222,1.80)),(c['this'],(150,226,1.95))]));LB(v,t,a+.05,c['this']-.03,'WHY DID HIS','KIDNEYS SUFFER?');edge(v,(224,40,60)) if t>k+.3 else None
    elif t<c['runs']:                                                   # into the kidney, to one filter
        a,b=c['this'],c['runs'];im=BGK.copy();fx,fy=196,268;u=ss(t,a+.30,b)
        for i in range(30):
            r=np.random.default_rng(i);an=r.uniform(-1.3,1.45);R=r.uniform(.84,.95);x,y=150+97*R*math.cos(an)-6,262+176*R*math.sin(an);cv2.circle(im,(int(x),int(y)),3,(60,8,20),-1);cv2.circle(im,(int(x),int(y)),2,(255,150,120),-1)
        fx,fy=236,232;cv2.circle(im,(fx,fy),5,(60,8,20),-1);cv2.circle(im,(fx,fy),4,(255,214,100),-1);v,p=vw(im,*keys(t,[(a,(150,262,1.14)),(a+.30,(158,258,1.22)),(a+.62,(fx-14,fy+14,2.0)),(b,(fx,fy+8,5.4))]));x,y=p(fx,fy);rr=int(13+2.5*math.sin(t*9)+24*u)
        for w,cc in((6,(20,10,30)),(3,(255,230,130))):cv2.circle(v,(x,y),rr,cc,w)
        LB(v,t,a+.05,b-.04,'ONE OF','HIS FILTERS',None,GOL)
    elif t<c['first']:                                                  # how it works
        a,b,l=c['runs'],c['blood'],c['leaves'];im=FF(t);cam=keys(t,[(a,(165,320,1.9)),(a+.45,(165,292,1.0)),(b-.05,(165,292,1.0)),(b+.35,(112,196,1.75)),(l-.05,(116,200,1.75)),(l+.35,(248,206,1.75)),(c['first'],(252,206,1.80))]);v,p=vw(im,*cam);gauge(v,t,PRS(t),a+.15)
        if t<b+.05:LB(v,t,a+.05,b-.03,'IT RUNS','ON PRESSURE',None,SEA)
        LB(v,t,b+.02,l-.03,'BLOOD COMES IN','HERE',p(118,204) if t>b+.3 else None);LB(v,t,l+.0,c['first']-.02,'AND LEAVES','HERE',p(248,199) if t>l+.3 else None,PUR)
        if t>b+.2:a_=(p(66,150),p(104,204)) if t<l else (p(214,218),p(262,198));arrow(v,*a_[0],*a_[1],(255,226,120),t)
    elif t<c['opens']:v=tcard(t,c['first'],1,BG1,'','',c['opens'],SKY);LB(v,t,c['first']+.05,c['opens']-.03,'FIRST TABLET','ACE INHIBITOR',None,SKY)
    elif t<c['second']:
        a,b=c['opens'],c['press'];im=FF(t);v,p=vw(im,*keys(t,[(a,(236,212,1.8)),(b-.05,(240,210,1.9)),(b+.45,(165,292,1.02)),(c['second'],(165,294,1.06))]));gauge(v,t,PRS(t))
        LB(v,t,a+.05,b-.02,'IT OPENS','THE WAY OUT',p(250,199),PUR);LB(v,t,b+.03,c['second']-.03,'PRESSURE INSIDE','DROPS A LITTLE',None,SEA)
        if t<b:
            for s in(1,-1):x,y=p(244,199);arrow(v,x,y+s*14,x+s*3,y+s*lp(24,58,ss(t,a+.1,a+.7)),(226,206,255),t)
    elif t<c['lowers']:v=tcard(t,c['second'],2,BG2,'','',c['lowers'],GOL);LB(v,t,c['second']+.05,c['lowers']-.03,'SECOND TABLET','WATER TABLET',None,GOL)
    elif t<c['copes']:
        a,b=c['lowers'],c['less'];im=FF(t,rip=ss(t,a,a+.2)*(1-ss(t,a+.8,a+1.3)));v,p=vw(im,*keys(t,[(a,(92,140,1.9)),(b-.05,(94,146,1.8)),(b+.40,(150,262,1.12)),(c['copes'],(160,288,1.04))]));gauge(v,t,PRS(t))
        LB(v,t,a+.05,b-.03,'IT LOWERS','THE TANK',None,GOL);LB(v,t,b+.03,c['copes']-.03,'LESS BLOOD','COMES IN')
        if t<b:x,y=p(TX1+16,TY0+12);arrow(v,x,y,x,y+62,(255,226,120),t)
    elif t<c['that']:                                                   # the gold signal
        a,m,h=c['copes'],c['makes'],c['holds'];im=FF(t,sig=ss(t,m-.05,m+.5));v,p=vw(im,*keys(t,[(a,(165,292,1.04)),(m,(150,270,1.12)),(h,(124,216,1.75)),(c['that'],(118,208,1.95))]));gauge(v,t,PRS(t))
        LB(v,t,a+.05,m-.02,'THE KIDNEY','COPES',None,SEA);LB(v,t,m+.02,h-.02,'IT MAKES','A SIGNAL',None,GOL);LB(v,t,h+.02,c['that']-.03,'IT HOLDS THE','WAY IN WIDE OPEN',None,GOL)
    elif t<c['wayout']:                                                 # and the painkiller switches it off
        a,b,o,g=c['that'],c['ibu'],c['off'],c['tight'];im=FF(t,sig=(1. if t<b+.30 else None),mag=(t-b-.12)/.95 if t<g else None);sx,sy=shake(t-c['tens']-.34,5);cam=keys(t,[(a,(118,208,1.95)),(b,(116,202,2.15)),(b+.3,(126,200,1.75)),(g,(122,204,1.85)),(c['wayout'],(120,206,2.15))]);v,p=vw(im,cam[0]+sx,cam[1]+sy,cam[2]);gauge(v,t,PRS(t))
        q=t-b+.04
        if 0<q and t<g+.10:x=lp(340,206,ss(q,0,.18));tb=dict(PR['t3'][0]);big(v,tb,x,118+3*math.sin(t*6),1.05,8*math.sin(t*3),(7,10),1-ss(t,g-.15,g+.08))
        LB(v,t,a+.05,b-.03,'THAT EXACT','SIGNAL',None,GOL);LB(v,t,b+.03,g-.03,'IBUPROFEN','SWITCHES IT OFF',None,PNKc);LB(v,t,g+.03,c['wayout']-.03,'SO THE WAY IN','TIGHTENS')
    elif t<c['didnt']:                                                  # three hits
        a,b,s=c['wayout'],c['tank'],c['slack'];im=FF(t);v,p=vw(im,*keys(t,[(a,(248,206,1.75)),(b-.10,(250,206,1.8)),(b+.22,(94,146,1.7)),(s-.05,(96,148,1.75)),(s+.40,(165,312,1.30)),(c['didnt'],(165,322,1.62))]));gauge(v,t,PRS(t))
        LB(v,t,a+.03,b-.03,'THE WAY OUT','IS OPEN',None,PUR);LB(v,t,b+.03,s-.03,'THE TANK','IS LOW',None,GOL);LB(v,t,s+.03,c['didnt']-.03,'AND THE FILTER','GOES SLACK');edge(v,(224,40,60)) if t>c['goes'] else None
    elif t<c['only']:                                                   # the thing he didn't say
        a=c['didnt'];im=CLI['fr'][1 if t<a+.55 else 2]['im'].copy();x,y=CLI['bag'];k=ss(t,a+.25,a+.5)
        v,p=vw(im,*keys(t,[(a,(152,262,1.12)),(c['only'],(150,272,1.16))]));LB(v,t,a+.05,c['only']-.03,"HE DIDN'T TELL",'ANYONE',None,PNKc,36);X0,Y0=p(x,y+36)
        for w,cc in((6,(40,8,30)),(3,(255,120,190))):cv2.ellipse(v,(X0,Y0),(int(34+4*math.sin(t*7)),int(40+4*math.sin(t*7))),0,0,360*k,cc,w) if k>0 else None
    elif t<c['ask']:
        a,s=c['only'],c['said'];tk=t<s+.30;im=face(t,2*math.sin(t*2.2),-46,open=(.95,.95),brow=(.5,.5),worry=.5,gaze=(3.,1.) if t<a+.7 else (0.,0.),mouth=(.30 if int(t*9)%2 else .08) if tk else 0.,smile=.3);v,p=vw(im,*keys(t,[(a,(150,240,1.13)),(c['ask'],(150,250,1.24))]))
        bx=card(v,t-a-.04,"IT'S ONLY","FOR MY KNEE",348);cross(v,t-c['said']-.02,*bx) if t>c['said'] else None
    elif t<c['withh']:                                                  # turn the box round
        a,b=c['ask'],c['nobody'];im=TWS[swi(t)].copy();big(im,PR['bag'],70,150,.80,-7,(12,16));q=ss(t,a+.45,b+.15);i=int(round(q*8));e=ss(t,a-.02,a+.34);s=.92;bx,by=130+4*math.sin(q*3.1),222-20*math.sin(math.pi*q)
        hx_,hy_=lp(420,240,e)-12*math.sin(math.pi*q),by+4-3*math.sin(t*2);w=.5*abs(math.cos(math.radians(lp(-14,166,q))))+.5
        kw=dict(sc=.86,rot=10-10*math.sin(math.pi*q));A=(118,118);big(im,HAN['turn'],hx_-lp(0,52,1-w)*1.2,hy_,kw['sc'],kw['rot'],(12,16),at=A);big(im,IBU[i],bx,by,s,0,None);big(im,HFR,hx_-lp(0,52,1-w)*1.2,hy_,kw['sc'],kw['rot'],at=A)
        v,p=vw(im,*keys(t,[(a,(150,236,1.12)),(c['withh'],(148,232,1.17))]));LB(v,t,a+.05,b-.03,'ASK ABOUT','THE TABLETS',None,PNKc);LB(v,t,b+.02,c['withh']-.03,'NOBODY','PRESCRIBED',None,PNKc)
    elif t<c['para']:                                                   # two on board: no third
        a,k,w=c['withh'],c['keep'],c['away'];im=palm(t);x0,y0=PX-20,PY+4
        q=t-k
        if q>0:
            if q<.42:x,y=lp(PX+150,PX+62,q/.42),lp(PY-300,PY-96,q/.42);r_=q*200
            else:u=q-.42;x,y=PX+62+165*u*2.0,PY-96-190*u+260*u*u;r_=84+u*420
            tab(im,3,x,y,.80,r_,(9,14),int(q*10)%6 if q<.42 or q>.42 else 0)
        v,p=vw(im,*keys(t,[(a,(212,388,1.35)),(k,(212,384,1.30)),(k+.4,(216,356,1.16)),(c['para'],(216,356,1.18))]));cx,cy=p(x0,y0);R=int(96*p(1,0)[0]*0+100)
        if q>.30:
            g=ss(q,.30,.45)
            for j,(rr,cc,wd) in enumerate(((R+4,(10,70,60),7),(R+4,(70,230,180),4))):cv2.ellipse(v,(cx,cy),(int(rr*g),int(rr*.98*g)),0,0,360,cc,wd)
            if .42<q<.60:cv2.ellipse(v,(cx,cy),(int(R+4+240*(q-.42)),int(R+4+240*(q-.42))),0,-90,30,(230,255,244),3)
        LB(v,t,a+.05,k-.03,'WITH THOSE TWO','ON BOARD',None,SKY);LB(v,t,k+.02,c['para']-.03,'ANTI-INFLAMMATORY','KEEP IT AWAY',None,PNKc)
    elif t<c['already']:
        a,b=c['para'],c['enough'];im=BGP[swi(t)].copy();q=t-a;big(im,PAR,150,lp(-140,176,cl(q/.18)**1.5) if q<.18 else 176-10*abs(math.sin((q-.18)*14))*math.exp(-(q-.18)*8),.99,-4,(12,16))
        for j,(x,y,d) in enumerate(((100,300,.30),(186,318,.38))):
            qq=t-a-d
            if qq>0:big(im,WTAB,lp(150,x,ss(qq,0,.14)),lp(200,y,ss(qq,0,.14)),.72,30*j,(6,9))
        dx,dy=shake(q-.18,5);v,p=vw(im,150+dx,250+dy,lp(1.13,1.20,ss(t,a,c['already'])));LB(v,t,b+.0,c['already']-.03,'MAY BE','ENOUGH',None,SEA)
    elif t<c['check']:                                                  # already on all three
        a,s,pn=c['already'],c['stop'],c['pain'];u=ss(t,pn-.02,pn+.42);im=palm(t,L=(1,2) if u>0 else (1,2,3))
        if u>0:x,y=PX+TP[3][0]+150*u,PY+TP[3][1]-330*u*u;tab(im,3,x,y,.60+.25*u,60*u,(int(6+20*u),int(8+30*u)))
        v,p=vw(im,*keys(t,[(a,(206,380,1.22)),(s,(206,404,1.55)),(pn+.1,(206,404,1.5)),(c['check'],(212,372,1.25))]))
        if t<s:
            for n in(1,2,3):
                g=ss(t,c['three']-.35+n*.12,c['three']-.20+n*.12);x,y=p(PX+TP[n][0],PY+TP[n][1])
                if g>0:cv2.circle(v,(x,y),int(38*g),(18,14,30),5);cv2.circle(v,(x,y),int(38*g),((90,190,236),(250,196,60),(244,80,170))[n-1],3)
        elif u<.6:x,y=p(PX+TP[3][0]+150*u,PY+TP[3][1]-330*u*u);cross(v,t-s-.02,x-32,y-26,64,52)
        LB(v,t,a+.05,s-.03,'ALREADY TAKING','ALL THREE?');LB(v,t,s+.03,c['check']-.03,'STOP THE','PAINKILLER',None,PNKc)
    elif t<c['each']:                                                   # the way in opens again; and the blood test
        a,b=c['check'],c['pot'];im=FF(t);v,p=vw(im,*keys(t,[(a,(150,262,1.3)),(c['each'],(150,290,1.10))]));gauge(v,t,PRS(t));e=ss(t,a+.12,a+.34);big(v,PR['tube'],lp(330,226,e),240+3*math.sin(t*3),.78,8,(7,10))
        LB(v,t,a+.04,c['each']-.03,'CHECK KIDNEYS','AND POTASSIUM',None,SEA)
    elif t<c['got']:                                                    # three good reasons
        a=c['each'];im=TWS[swi(t)].copy();v,p=vw(im,150,250,1.12)
        for n,ic in((1,'dial'),(2,'tap'),(3,'knee')):
            k=ss(t,a+.02+(n-1)*.26,a+.18+(n-1)*.26);y=64+(n-1)*106
            if k<=0:continue
            x=int(lp(-260,22,k));w,h=226,92;s=v[y+5:y+h+5,max(0,x+5):max(0,x+w+5)];s[:]=dclip(s*np.array([.62,.6,.75]));v[y-2:y+h+2,max(0,x-2):max(0,x+w+2)]=(18,14,30);v[y:y+h,max(0,x):max(0,x+w)]=((176,226,244),(255,232,160),(255,190,220))[n-1]
            if k>.95:tab(v,n,x+58,y+46,.78,4*math.sin(t*3+n),(5,7));arrow(v,x+102,y+46,x+136,y+46,(18,14,30),t);icon(v,ic,x+184,y+46,t);tick(v,x+212,y+76,t-a-.34-(n-1)*.26,.9)
        LB(v,t,a+.05,c['got']-.03,'EACH ONE HAD','A GOOD REASON',None,SEA,388)
    elif t<END:                                                         # one kidney, three tablets
        a=c['got'];im=BGD.copy();g=ss(t,a+.55,a+1.25);d=KDN;m=np.zeros((H,W),bool);dx,dy=-14,-30;A=np.float32([[1,0,dx],[0,1,dy]]);aa=cv2.warpAffine(d['im'],A,(W,H),flags=0);mm=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;pd=cv2.warpAffine((d['pid']==0).astype(np.uint8),A,(W,H),flags=0)>0;q=np.roll(np.roll(mm,14,0),10,1)&~mm;im[q]=dclip(im[q]*.55);pu=1+.05*math.sin(t*6.6)*(1-g);im[mm]=dclip(aa[mm]*pu);gg=(aa@np.array([.4,.45,.15]))/255.;b=SLK[np.clip(np.floor(gg*1.25*9+BMW*.8-.3),0,8).astype(int)];z=mm&pd&(BMW<g*.92);im[z]=b[z]
        for n,(x,y,d0) in enumerate(((128,150,.02),(196,196,.24),(166,268,.52))):
            qq=t-a-d0
            if qq>0:u=cl(qq/.22);tab(im,n+1,x,lp(-60,y,u**1.7)-(14*abs(math.sin((qq-.22)*13))*math.exp(-(qq-.22)*7) if u>=1 else 0),lp(1.1,.66,u),20*(1-u)*(n-1),(5,8))
        sx,sy=(0,0)
        for d0 in(.24,.46,.74):
            z_=shake(t-a-d0,4);sx+=z_[0];sy+=z_[1]
        v,p=vw(im,150+sx,250+sy,lp(1.14,1.30,ss(t,a,END)));LB(v,t,a+.05,END-.03,'THE KIDNEY','GOT ALL THREE');edge(v,(224,40,60)) if t>c['all3']+.3 else None
    else:                                                               # and round again
        q=(t-END)/(DUR-END);im=palm(t-DUR,q3=.10*q);v,p=vw(im,212,382,1.12)
    return cuts(v,t,C,['perf','hurt','bought','why','this','runs','first','opens','second','lowers','didnt','only','ask','withh','para','already','check','each','got',END])
def arrow(v,x0,y0,x1,y1,col,t):
    a=math.atan2(y1-y0,x1-x0);k=3*math.sin(t*9);x1+=k*math.cos(a);y1+=k*math.sin(a);dk=(18,14,30) if sum(col)>120 else (250,246,236)
    for w,cc in((9,dk),(5,col)):
        cv2.line(v,(int(x0),int(y0)),(int(x1),int(y1)),cc,w)
        for s in(-1,1):cv2.line(v,(int(x1),int(y1)),(int(x1-13*math.cos(a+s*.7)),int(y1-13*math.sin(a+s*.7))),cc,w)
def _bgk():
    v=.26+.12*noise(H,W,30,4)+.34*np.exp(-((X-120)**2+(Y-200)**2)/22000.);o=ramp(np.clip(v,0,.99),hx('3a0c34 5e1a4c 862c62 ac4478 cc648c e48ca4'),.9);a=cv2.resize(KC_['im'],(286,396),interpolation=0);m=KC_['m'];y0,x0=(H-396)//2,(W-286)//2;q=np.zeros((H,W),bool);q[y0:y0+396,x0:x0+286]=m;shd(o,q,10,14,.5);o[y0:y0+396,x0:x0+286][m]=a[m];return o
def _bgd():v=.34+.10*noise(H,W,30,4)+.40*np.exp(-((X-110)**2+(Y-160)**2)/26000.);return ramp(np.clip(v,0,.99),hx('0c4a50 14686a 24888a 44a8a4 74c6bc aee0d2'),.9)
BGK,BGD,BGP=_bgk(),_bgd(),tint((150,236,206))
def _wtab():
    d=PR['t1'][0];g=(d['im']@np.array([.3,.4,.3]))/255.;return dict(im=dclip(hx('6a647c 9c98aa c6c4d0 e4e2ea f6f5f8 ffffff')[np.clip(np.floor(g*6+TL[:150,:150]*.6-.2),0,5).astype(int)]),m=d['m'])
WTAB=_wtab();_k=TER['kn'][0];KNEEI=TER['hurt'][0]['im'][int(_k[1])-32:int(_k[1])+33,int(_k[0])-32:int(_k[0])+33]
if __name__=='__main__':main('thirdtablet',frame,DUR,sys.argv)
