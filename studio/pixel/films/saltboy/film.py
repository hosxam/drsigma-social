"""The boy who looked perfect: salt-wasting CAH. A scale, a small gold gland, and salt running away."""
import sys;sys.path[:0]=['/home/claude/px/vid/saltboy','/home/claude/px']
from scen import *
C,DUR=cues('saltboy',dict(home=('went home',0,-.05),ten=('ten days',0,-.08),limp=('hes limp',0,-.08),vom=('hes vomiting',0,-.08),cold=('and hes',0,-.02),what=('what did',0,-.10),go=('go to',0,-.10),gland=('small gland',0,-.06),above=('above his',0,-.05),adr=('the adrenal',0,-.05),fac=('its a',0,-.08),raw=('from one',0,-.08),makes=('it makes',0,-.05),cor=('cortisol',0,-.12),aldo=('and aldosterone',0,-.05),hold=('to hold',0,-.05),but=('but one',0,-.08),miss=('missing',0,-.05),enz=('one enzyme',0,-.05),both=('so both',0,-.08),kid=('now look',0,-.10),nob=('nobody is',0,-.10),keep=('to keep',0,-.05),pour=('so the',0,-.10),water=('and the water',0,-.06),pot=('his potassium',0,-.10),pres=('his pressure',0,-.08),pile=('and the raw',0,-.10),spill=('and spills',0,-.08),male=('the male',0,-.05),girl=('in a',0,-.10),see=('you may',0,-.05),boy=('in a',1,-.08),noth=('nothing looks',0,-.05),bug=('a stomach',0,-.08),check=('check his',0,-.10),low=('low sodium',0,-.06),high=('high potassium',0,-.06),think=('think of',0,-.10),wait=('dont wait',0,-.08),sal=('saline',0,-.12),hyd=('hydrocortisone',0,-.06),now=('now',1,-.05),sug=('and check',0,-.08),drop=('one drop',0,-.10),heel_=('from his',0,-.05),soon=('soon after',0,-.05),find=('can find',0,-.05),time=('in time',0,-.05),perf=('perfect on',0,-.10),test=('test him',0,-.06)),tail=1.0)
c=C
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.03,s1,s2,ptr,acc,y)
VIO=(150,80,220);T0=c['both']+.0                     # last goods leave the lines here
def NA(t):return keys(t,[(0,(.5,)),(c['pour']+.1,(.5,)),(c['pot'],(.27,)),(c['low'],(.20,)),(c['wait'],(.16,)),(c['hyd']+.1,(.18,)),(c['sug']+.2,(.46,)),(99,(.5,))])[0]
def PO(t):return keys(t,[(0,(.5,)),(c['pot']+.1,(.52,)),(c['pres'],(.80,)),(c['high'],(.86,)),(c['wait'],(.90,)),(c['hyd']+.1,(.88,)),(c['sug']+.2,(.56,)),(99,(.5,))])[0]
def hd(v,t):hud(v,t,c['kid']+.02,NA(t),PO(t))
def ang(t):return 74*math.exp(-1.35*t)*math.cos(5.6*t) if t<c['ten']+1 else 0
def bl(t):return 1 if (t+.4)%2.3<.12 else 0
def redge(v,t):
    if int(t*5)%2==0:edge(v,(224,40,40))
def tick(v,x,y):
    P=np.array([(x-18,y),(x-5,y+13),(x+20,y-17)],np.int32);cv2.polylines(v,[P],False,(6,40,30),10);cv2.polylines(v,[P],False,(40,200,125),6)
def wardv(t,cam,a,extra=0.):
    im=WARD.copy();dial(im,12+26*math.exp(-2.2*max(0,t))*math.cos(t*9)+2*math.sin(t*3) if t<3 else 12+3*math.sin(t*3));baby(im,'well',(int(t*3.2)%4)*2+bl(t),t,0,1.2*math.sin(t*4));v,p=view(im,*cam);tag(v,194+extra,-30,286,a);return v,p
def frame(t):
    t=float(t)
    if t<c['ten']:                                           # ---- perfect
        v,p=wardv(t,keys(t,[(0,(150,240,1.12)),(c['ten'],(150,226,1.26))]),ang(t));lb(v,t,.02,c['home'],'A PERFECT','BABY BOY',None,GOLD);lb(v,t,c['home'],c['ten'],'WENT HOME','',None,GRN)
    elif t<c['limp']:                                        # ---- day 10
        a=c['ten'];im=WARD.copy();dial(im,12);k=ss(t,a+.15,a+.6);i=min(3,int(k*4));baby(im,'going' if k>0 else 'well',i if k>0 else 1,t,cold=.22*k);v,p=view(im,*keys(t,[(a,(150,226,1.26)),(c['limp'],(150,232,1.18))]));day(v,(t-a-.04)/.22,1,10);lb(v,t,a+.02,c['limp'],'10 DAYS LATER','')
    elif t<c['vom']:                                         # ---- the hand lets go
        a=c['limp'];q=ss(t,a+.18,a+.62);im=grip(t,q);v,p=view(im,*keys(t,[(a,(134,268,1.5)),(c['vom'],(128,300,1.3))]));lb(v,t,a+.01,c['vom'],"HE'S LIMP",'',None,RED,40)
    elif t<c['cold']:                                        # ---- vomiting
        a=c['vom'];im=SHEET.copy();q=t-a-.12;h=math.exp(-((q-.1)/.12)**2);baby(im,'face',3 if .0<q<.45 else 2,t,0,-3*h,cold=.22);dribble(im,q,180,284);v,p=view(im,*keys(t,[(a,(156,240,1.25)),(c['cold'],(160,254,1.45))]));lb(v,t,a+.01,c['cold'],"HE'S VOMITING",'')
    elif t<c['what']:                                        # ---- cold
        a=c['cold'];im=SHEET.copy();k=ss(t,a,a+.5);baby(im,'limp',int(t*2)%2,t,1.2*math.sin(t*44)*(t-a<.8),0,cold=.20+.22*k);cold(im,k,t);v,p=view(im,*keys(t,[(a,(150,220,1.55)),(c['what'],(150,232,1.3))]));lb(v,t,a+.02,c['what'],"HE'S COLD",'',None,BLU)
    elif t<c['go']:                                          # ---- mother
        a=c['what'];im=SHEET.copy();baby(im,'limp',int(t*2)%2,t,-52,26,cold=.40);cold(im,.5,t);mom(im,300,566,1.2*math.sin(t*1.5),o=.8,wo=1.,g=(-.1,-.25),sc=.92);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['go'],(136,236,1.26))]));lb(v,t,a+.02,c['go'],'WHAT DID','EVERYONE MISS?')
        redge(v,t)
    elif t<c['fac']:                                         # ---- into him, to the gland
        a=c['go'];b=a+.72
        if t<b:im=SHEET.copy();baby(im,'limp',0,t,cold=.38);window(im,ss(t,a+.02,a+.26),t);v,p=view(im,*keys(t,[(a,(150,240,1.15)),(a+.22,(158,262,1.4)),(b,(172,286,4.4))]))
        else:
            g=ss(t,c['adr']-.1,c['adr']+.2);im=gland(t,.5+.5*g);v,p=view(im,*keys(t,[(b,(170,240,1.12)),(c['above'],(160,190,1.30)),(c['adr'],(150,190,1.36)),(c['adr']+.35,(136,128,2.1)),(c['fac'],(132,118,3.6))]))
            lb(v,t,b,c['above'],'A SMALL GLAND','',p(*AC_),GOLD);lb(v,t,c['above'],c['adr'],'ABOVE','HIS KIDNEY',None,GOLD);lb(v,t,c['adr'],c['fac'],'THE ADRENAL','',None,GOLD)
    elif t<c['but']:                                         # ---- the factory at work
        a=c['fac'];im=factory(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['raw'],(150,240,1.14)),(c['raw']+.4,(84,150,2.0)),(c['makes'],(100,176,1.8)),(c['cor']+.25,(142,290,1.42)),(c['aldo']-.05,(142,300,1.45)),(c['aldo']+.35,(144,352,1.45)),(c['but'],(144,350,1.5))]))
        lb(v,t,a+.02,c['raw'],"IT'S A FACTORY",'',None,GOLD,40);lb(v,t,c['raw'],c['makes'],'ONE RAW','MATERIAL',None,GOLD);lb(v,t,c['cor']-.08,c['aldo'],'CORTISOL','FOR STRESS',None,BLU,40);lb(v,t,c['aldo'],c['but'],'ALDOSTERONE','HOLDS ON TO SALT',None,GRN,40)
    elif t<c['kid']:                                         # ---- one worker missing
        a=c['but'];im=factory(t,c['both']-.35,False,.12*ss(t,c['both'],c['kid']),0,t-a-.12,1. if t>c['miss'] else 0.);v,p=view(im,*keys(t,[(a,(112,200,1.75)),(c['miss'],(112,226,1.72)),(c['enz'],(112,236,1.8)),(c['both']-.05,(114,238,1.85)),(c['both']+.35,(142,340,1.42)),(c['kid'],(142,344,1.48))]))
        lb(v,t,a+.02,c['enz'],'ONE WORKER','IS MISSING');lb(v,t,c['enz'],c['both'],'ONE ENZYME','');lb(v,t,c['both'],c['kid'],'BOTH RUN OUT','',None,RED,40)
        if t>c['both']+.3:redge(v,t)
    elif t<c['nob']:                                         # ---- the kidney
        a=c['kid'];im=kidney(t,90,0,.35);v,p=view(im,*keys(t,[(a,(140,190,1.12)),(c['nob'],(186,262,1.75))]));lb(v,t,a+.02,c['nob'],'NOW LOOK AT','THE KIDNEY',None,BLU);hd(v,t)
    elif t<c['water']:                                       # ---- the wall: nobody calls; then it pours
        a=c['nob'];r=ss(t,c['pour']+.02,c['pour']+.45);im=tub(t if t<c['pour'] else t+.0,.0,0.) if r<=0 else tubr(t,r);v,p=view(im,*keys(t,[(a,(150,206,1.45)),(c['pour'],(150,190,1.75)),(c['pour']+.4,(150,176,1.35)),(c['water'],(150,172,1.42))]))
        lb(v,t,a+.02,c['pour'],'NOBODY SAYS','KEEP THE SALT',p(150,196) if t>a+.4 else None);lb(v,t,c['pour'],c['water'],'SALT POURS OUT','');hd(v,t)
    elif t<c['pot']:                                         # ---- water goes too
        a=c['water'];k=ss(t,a,a+.8);im=kidney(t,152,int(lp(130,330,ss(t,a+.1,c['pot']))),1.,1.*ss(t,a,a+.25),170);v,p=view(im,*keys(t,[(a,(166,240,1.3)),(c['pot'],(190,250,1.5))]));lb(v,t,a+.02,c['pot'],'AND WATER','GOES WITH IT',None,BLU,300 if False else 366);hd(v,t)
    elif t<c['pres']:                                        # ---- potassium climbs
        a=c['pot'];im=blood(t,ss(t,a,c['pres']),.45);v,p=view(im,*keys(t,[(a,(150,226,1.5)),(c['pres'],(150,232,1.2))]));lb(v,t,a+.02,c['pres'],'HIS POTASSIUM','CLIMBS',None,VIO);hd(v,t)
    elif t<c['pile']:                                        # ---- pressure falls
        a=c['pres'];k=ss(t,a+.1,a+.75);f0=a*120;im=blood(t,1.,.35,k,f0+(t-a)*120*(1-.6*k));v,p=view(im,*keys(t,[(a,(150,214,1.2)),(c['pile'],(150,218,1.3))]));pgauge(v,t,a,1-k,135,132);lb(v,t,a+.02,c['pile'],'HIS PRESSURE','FALLS');hd(v,t);redge(v,t) if k>.6 else None
    elif t<c['girl']:                                        # ---- raw material piles up and spills over
        a=c['pile'];s=c['spill'];sp_=ss(t,s,s+.9);im=factory(t,-9.,False,ss(t,a-.2,s+.1),max(.001,sp_) if t>s else 0,9.,0.,max(0,t-s)*170);dx,dy=shake(t-s-.02,3);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(110,158,1.7)),(s-.05,(118,156,1.85)),(s+.45,(196,184,1.5)),(c['male'],(178,372,1.5)),(c['girl'],(168,412,1.72))]),(dx,dy,0))])
        lb(v,t,a+.02,s,'RAW MATERIAL','PILES UP',None,GOLD);lb(v,t,s,c['girl'],'IT SPILLS INTO','MALE HORMONES',None,RED,300 if False else 84);hd(v,t)
    elif t<c['bug']:                                         # ---- two cots
        a=c['girl'];b=c['boy'];fl=max(0,(t-c['see']+.05)/.25);im=cots(t,min(1,fl)+max(0,(fl-1)*.25),ss(t,b,b+.25));v,p=view(im,*keys(t,[(a,(116,226,1.16)),(b-.05,(118,222,1.2)),(b+.35,(200,240,1.5)),(c['bug'],(206,240,1.62))]))
        lb(v,t,a+.02,b,'A GIRL: IT MAY','SHOW AT BIRTH',None,VIO);lb(v,t,b,c['bug'],'IN A BOY','NOTHING SHOWS',None,GRN)
    elif t<c['check']:                                       # ---- stomach bug?
        a=c['bug'];im=SHEET.copy();baby(im,'face',2 if (t*2)%2<1.6 else 1,t,0,0,cold=.22);dribble(im,.75+.05*math.sin(t*3),180,284);v,p=view(im,*keys(t,[(a,(152,232,1.2)),(c['check'],(152,226,1.32))]));B=card(v,t-a+.02,'JUST A','STOMACH BUG?',330);cross(v,t-a-.48,*B);hd(v,t)
    elif t<c['think']:                                       # ---- the blood says it
        a=c['check'];im=LAB.copy();tubef(im,150,276,.78*ss(t,a-.1,a+.6),t,1.,'blood',.18,ss(t,c['low'],c['high']+.4));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['low'],(150,300,1.55)),(c['think'],(150,310,1.7))]));lb(v,t,a+.02,c['low'],'CHECK','HIS BLOOD');lb(v,t,c['low'],c['high'],'LOW SODIUM','',None,BLU);lb(v,t,c['high'],c['think'],'HIGH POTASSIUM','',None,VIO);hd(v,t)
        redge(v,t) if t>c['high']+.2 else None
    elif t<c['wait']:                                        # ---- the gland
        a=c['think'];im=gland(t,1.);v,p=view(im,*keys(t,[(a,(150,210,1.2)),(c['wait'],(140,168,1.75))]));lb(v,t,a+.02,c['wait'],'THINK OF','THE GLAND',p(*AC_),GOLD);hd(v,t)
    elif t<c['sal']:                                         # ---- do not wait
        a=c['wait'];im=LAB.copy();tubef(im,92,250,.62,t,.86,'blood',.2,.3);clock(im,212,190,42,(t-a)*9);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['sal'],(150,246,1.24))]));B=card(v,t-a+.02,'WAIT FOR THE','HORMONE RESULT?',300);cross(v,t-a-.55,*B);hd(v,t)
    elif t<c['sug']:                                         # ---- treat
        a=c['sal'];h=c['hyd'];im=LAB.copy();k=ss(t,a,a+.16);bag(im,100,lp(-160,204,k)+2*math.sin(t*2.5),.74,t);k2=ss(t,h-.04,h+.16);drips(im,t,k);q=cl((t-h-.25)/1.0);syr(im,lp(430,222,k2),lp(180,246,k2),q,.82);inj(im,t,q) if q>0 else None
        v,p=view(im,*keys(t,[(a,(130,240,1.2)),(h,(150,250,1.10)),(c['sug'],(150,250,1.12))]));lb(v,t,a+.02,h,'SALINE','',None,BLU);lb(v,t,h,c['now'],'HYDROCORTISONE','',None,GOLD);lb(v,t,c['now'],c['sug'],'BOTH, NOW','',None,GRN);hd(v,t)
    elif t<c['drop']:                                        # ---- sugar
        a=c['sug'];im=LAB.copy();tx,ty=meter(im,150,286,1.0,t,t>a+.35);q=(t-a)/.30;sp(im,DR,tx,lp(60,ty-4,min(1,q)**2)) if q<1.05 else None;v,p=view(im,*keys(t,[(a,(150,236,1.14)),(c['drop'],(150,250,1.32))]));lb(v,t,a+.02,c['drop'],'AND CHECK','HIS SUGAR',None,GRN);hd(v,t)
    elif t<c['perf']:                                        # ---- heel prick
        a=c['drop'];f=c['find'];q=t-a-.05;sn=q/1.15;n=math.floor(sn);sp_n=min(1.,(n if sn%1<.52 else n+1)*.55) if n<9 else 1;im=heel(t,q if t<f+.2 else 0,sp_n,ss(t,f,f+.3));v,p=view(im,*keys(t,[(a,(156,230,1.4)),(a+.55,(150,256,1.12)),(c['soon'],(150,262,1.12)),(f,(142,300,1.2)),(c['perf'],(140,316,1.28))]))
        lb(v,t,a+.02,c['heel_'],'ONE DROP','OF BLOOD',None,RED,26);lb(v,t,c['heel_'],c['soon'],'FROM HIS HEEL','',None,RED,26);lb(v,t,c['soon'],f,'SOON AFTER BIRTH','',None,GOLD,26);lb(v,t,f,c['perf'],'CAN FIND THIS','IN TIME',None,GRN,26)
        if t>c['time']:tick(v,214,190)
    else:                                                    # ---- perfect on the outside
        a=c['perf'];k=ss(t,DUR-.62,DUR-.02);z=9*math.sin((t-a)*5.6)*math.exp(-(t-a)*.6);v,p=wardv(t,keys(t,[(a,(150,214,1.45)),(c['test'],(150,226,1.26)),(DUR-.3,(150,240,1.12)),(DUR,(150,240,1.12))]),z*(1-k)+74*k);lb(v,t,a+.02,c['test'],'PERFECT','ON THE OUTSIDE',None,GOLD);lb(v,t,c['test'],DUR-.12,'TEST HIM','ANYWAY',None,GRN)
    return cuts(v,t,C,['ten','limp','vom','cold','what','go',c['go']+.72,'fac','but','kid','nob','water','pot','pres','pile','girl','bug','check','think','wait','sal','sug','drop','perf'])
def tubr(t,r):
    q=t-c['pour'];return tub(t,r*.9,.25*r,c['pour']*22+22*q+260*max(0,q-.2*(1-math.exp(-q*5))))
DP=np.round(bez([(100,300),(100,330),(104,320),(126,370),(100,420),(140,540)],40)).astype(np.int32)
def drips(im,t,k):
    if k<.9:return
    for w,q in((15,(8,20,30)),(12,(150,204,230)),(8,(196,230,246)),(2,(240,252,255))):cv2.polylines(im,[DP],False,q,w)
    for i in range(9):a=DP[int((t*1.1+i/9)%1*39)];cv2.circle(im,(int(a[0]),int(a[1])),2,(40,120,190),-1)
def inj(im,t,q):
    for i in range(7):
        u=(t*1.0+i/7)%1;k=int(14+u*25)
        if u<q*2.2:a=DP[k];sp(im,INJ[i%6],a[0],a[1])
INJ=[scale(m,.62) for m in MOL['cor'][::2]]
if __name__=='__main__':main('saltboy',frame,DUR,sys.argv)
