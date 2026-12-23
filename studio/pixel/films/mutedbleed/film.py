"""The tablet turns the pain down. The leak goes on."""
import sys;sys.path[:0]=['/home/claude/px/vid/mutedbleed','/home/claude/px']
import lpw as LP
from world import *
import world as WD
C,DUR=cues('mutedbleed',dict(tab=('she takes',0,-.05),goes=('and it',0,0),why=('why is',0,-.08),knows=('she knows',0,-.08),build=('they build',0,-.06),this=('this one',0,-.06),didnt=('didnt build',0,0),secs=('in seconds',0,-.04),worst=('at its worst',0,-.02),look=('look at',0,-.08),art=('on this artery',0,-.08),weak=('weak spot',0,-.02),tyre=('like a',0,-.08),gave=('and it just',0,-.10),way=('gave way',0,.10),blood=('blood is',0,-.10),surf=('over the surface',0,0),pain=('thats the pain',0,-.08),now=('now the',0,-.10),turns=('it turns',0,-.06),all=('thats all',0,-.05),vol=('the volume',0,-.10),drops=('drops',0,-.06),leak=('the leak',0,-.06),every=('everyone',0,-.10),went=('the pain went',0,-.10),no=('no relief',0,.02),relief=('relief',0,-.10),ask=('so ask',0,-.08),fast=('how fast',0,-.10),mins=('within minutes',0,-.08),scan=('scan her',0,-.10),nw=('now the first',0,-.02),six=('the first six',0,-.10),best=('sees best',0,-.05),clear=('clear but',0,-.10),late=('but she',0,-.05),need=('then a',0,-.12),least=('at least',0,-.08),began=('after it',0,0),lk=('to look',0,-.10),old=('old blood',0,-.03),dont=('dont ask',0,-.10),how=('ask how',0,-.08)),tail=1.35)
c=C;LOOP=DUR-.95
RD_=(255,74,66)
def fade(a,b,k):
    m=BV<k;o=a.copy();o[m]=b[m];return o
def pn(t):
    """how loud the pain is, over the whole film"""
    if t<c['now']:return 1.
    if t<c['vol']:return lp(1,.62,ss(t,c['turns']+.05,c['all']+.4))
    return lp(.62,.04,ss(t,c['drops']-.05,c['drops']+.34)) if t<c['every'] else .04
def fr(t):return .010+.046*ss(t,c['blood']-.25,c['pain']+.10)**1.15
def lay(t):
    b=lp(.34,1.05,cl((t-c['pain'])/(c['vol']-c['pain'])));return layers(t,b,pn(t),cl((t-c['now']-.02)/1.35) if t>c['now'] else 0)
def frame(t):
    t=float(t);kb=t>=LOOP
    if t<c['tab']:                                           # the cup goes
        q=t-.05;h=t>HIT+.05;s=ss(t,.35,.42)*(.80+.20*math.sin(t*31));dx,dy=shake(t-.35,11)
        im=kitchen(t,max(1e-3,q),.95 if t<.33 else .0+.12*(t>1.0),.1 if not h else 1.,.1 if not h else -.0,star=s,pain=ss(t,.36,.6)*(.75+.25*math.sin(t*14)))
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,238,1.12)),(.35,(150,238,1.12)),(c['tab'],(150,240,1.16))]),(dx,dy,0))]);LB(v,t,.10,c['tab']-.04,'WORST HEADACHE','OF HER LIFE',None,RED,386)
        if .35<=t<.40:v[:]=255-(255-v)//4
        elif .36<t<1.3 and int(t*9)%2:edge(v,RD_)
    elif t<c['goes']-.10:                                    # her tablet
        a=c['tab'];v,p=view(palm(t,t-a),*keys(t,[(a,(150,262,1.12)),(c['goes'],(150,256,1.26))]));LB(v,t,a+.03,c['goes']-.14,'HER MIGRAINE','TABLET',None,GRN)
    elif t<c['why']:                                         # and it goes
        a=c['goes']-.10;k=ss(t,a+.18,a+.62);im=bigface(t,DUSK,lp(.15,.9,k),lp(1.,0,k),lp(0,.9,k),pain=(1-k)*(.8+.2*math.sin(t*14)),side=0);v,p=view(im,*keys(t,[(a,(150,226,1.24)),(c['why'],(150,240,1.14))]));LB(v,t,a+.06,c['why']-.04,'AND IT GOES','',None,GRN)
    elif t<c['knows']:                                       # why is that a trap
        a=c['why'];k=ss(t,a+.10,a+.45);x=tilt(t,0,1,k);z=keys(t,[(a,(150,240,1.14)),(c['knows'],(150,232,1.26))]);f,_=view(bigface(t,DUSK,.9,0,.9,blink=False),*z);g,p=view(x,*z);v=fade(f,g,k);LB(v,t,a+.02,c['knows']-.05,'WHY IS THAT','A TRAP?')
        if t>a+.55 and int(t*6)%2:edge(v,RD_)
    elif t<c['build']:                                       # a normal migraine
        a=c['knows'];v,p=view(bigface(t,NIGHT,.45,.8,0,pain=.45+.30*math.sin(t*7)),*keys(t,[(a,(150,240,1.13)),(c['build'],(156,216,1.30))]));LB(v,t,a+.03,c['build']-.04,'SHE KNOWS','HER MIGRAINES',None,(150,146,255))
    elif t<c['look']:                                        # slope and wall
        a=c['build'];b=c['this'];s=c['secs'];k1=.03+.94*cl((t-a)/(b+.02-a));k2=None if t<b-.0 else (.02+.575*cl((t-b)/(s+.12-b)) if t<s+.12 else .60+.03*ss(t,s+.12,s+.26)+.34*cl((t-s-.26)/(c['look']-s-.26)));dx,dy=shake(t-s-.24,10);im=curves(t,k1,k2);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,200,1.16)),(b-.05,(150,204,1.16)),(b+.3,(150,240,1.12)),(s,(150,242,1.12)),(s+.24,(150,250,1.18)),(c['look'],(150,246,1.12))]),(dx,dy,0))])
        LB(v,t,a+.02,b-.04,'THEY BUILD','',None,(150,146,255));LB(v,t,b+.02,s-.04,'THIS ONE',"DIDN'T BUILD");LB(v,t,s,c['worst']-.0,'IN SECONDS','');LB(v,t,c['worst']+.03,c['look']-.04,'AT ITS WORST','')
        if s+.24<t<s+.9 and int(t*9)%2:edge(v,RD_)
    elif t<c['art']:                                         # the brain tips to show its base
        a=c['look'];k=ss(t,a+.12,c['art']-.30);im=tilt(t,k);v,p=view(im,*keys(t,[(a,(150,236,1.14)),(c['art']-.3,(150,246,1.12)),(c['art'],(152,236,1.5))]));LB(v,t,a+.03,c['art']-.05,'THE BASE','OF HER BRAIN',None,SKYB)
    elif t<c['weak']+.05:                                    # dive to the ring of arteries
        a=c['art'];k=t-a
        if t<a+.34:v,p=view(BASE['bg'],*keys(t,[(a,(160,232,1.5)),(a+.34,(172,216,3.0))]))
        else:v,p=view(MID['bg'],*keys(t,[(a+.34,(150,262,1.12)),(c['weak']+.05,(178,268,1.9))]))
        LB(v,t,a+.04,c['weak'],'ON THIS ARTERY','',p(MID['neck'][0]-6,MID['neck'][1]-34) if t>a+.4 else None)
    elif t<c['tyre']:                                        # the weak spot swells with every beat
        a=c['weak']+.05;im,(x,y),d=sac(t);v,p=view(im,*keys(t,[(a,(160,262,1.14)),(c['tyre'],(188,280,1.45))]));LB(v,t,a+.0,c['tyre']-.04,'A WEAK SPOT','')
        q=(t*1.3)%1;X0,Y0=p(*d['cen']);cv2.circle(v,(X0,Y0),int(50+26*q),(255,226,150),2)
    elif t<c['gave']:                                        # a blister on a tyre
        a=c['tyre'];im,(x,y,r)=tyre(t,.25+.75*ss(t,a+.05,a+.85)+.03*math.sin(t*9));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['gave'],(156,236,1.36))]));LB(v,t,a+.03,c['gave']-.05,'LIKE A BLISTER','ON A TYRE',None,GOLD)
    elif t<c['blood']:                                       # it gives way
        a=c['gave'];b=c['way'];im,(x,y),d=sac(t,t-b,.0012+.018*ss(t,b,c['blood']+.1));dx,dy=shake(t-b,12);v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(186,280,1.45)),(b,(200,292,1.75)),(b+.12,(186,284,1.42)),(c['blood'],(176,280,1.2))]),(dx,dy,0))]);LB(v,t,a+.05,b-.02,'AND IT','');LB(v,t,b+.02,c['blood']-.04,'GIVES WAY','')
        if t>=b:
            flash(v,(t-b)*1.4) if t-b<.09 else 0
            if int(t*9)%2:edge(v,RD_)
    elif t<c['pain']:                                        # over the surface, not into it
        a=c['blood'];f=fr(t);m=a+.50
        if t<m:im=film_(MID,f,t);v,p=view(im,*keys(t,[(a,(176,268,1.7)),(m,(150,262,1.12))]));x,y=p(*MID['tip'])
        else:im=film_(BASE,f,t);v,p=view(im,*keys(t,[(m,(160,232,2.2)),(m+.45,(150,238,1.14)),(c['pain'],(150,234,1.10))]));x,y=p(*BASE['tip'])
        z=np.zeros((VH,VW,3),np.uint8);puff(v,t,x,y,(.9,6.2),1,16,46,.8) if t<m else None;LB(v,t,a+.04,c['surf']-.02,'BLOOD SPREADS','');LB(v,t,c['surf'],c['pain']-.04,'OVER THE SURFACE','OF THE BRAIN');hud(v,t,1,True,a+.1)
    elif t<c['vol']:                                         # layers: nerve, membrane, blood, artery; then the drug
        a=c['pain'];b=c['now'];im=lay(t);v,p=view(im,*keys(t,[(a,(118,186,1.42)),(b,(124,190,1.34)),(b+.3,(112,196,1.40)),(c['all'],(118,204,1.32)),(c['vol'],(150,236,1.13))]));LB(v,t,a+.02,b-.05,"THAT'S THE PAIN",'');LB(v,t,b+.03,c['turns']-.04,'NOW THE TABLET','ARRIVES',None,GRN);LB(v,t,c['turns'],c['all']-.04,'IT TURNS DOWN','THE PAIN SIGNAL',None,GRN);LB(v,t,c['all'],c['vol']-.05,"THAT'S ALL",'IT DOES',None,GOLD);hud(v,t,pn(t),True)
    elif t<c['leak']:                                        # the knob
        a=c['vol'];v,p=view(amp(t,pn(t)),*keys(t,[(a,(150,214,1.22)),(c['drops'],(150,218,1.24)),(c['leak'],(150,242,1.13))]));LB(v,t,a+.03,c['leak']-.04,'THE VOLUME','DROPS',None,GRN,388)
    elif t<c['every']:                                       # the lamp still burns; the blood still runs
        a=c['leak'];m=a+.42
        if t<m:v,p=view(amp(t,.04),*keys(t,[(a,(150,240,1.14)),(m,(186,300,1.85))]))
        else:v,p=view(layers(t,1.05,.04,1.),*keys(t,[(m,(206,262,2.0)),(c['every'],(196,262,1.5))]));hud(v,t,.04,True)
        LB(v,t,a+.03,c['every']-.05,'THE LEAK IS','STILL THERE',None,RED,366 if t>m else 388)
        if int(t*7)%2:edge(v,RD_)
    elif t<c['relief']:                                      # everyone relaxes
        a=c['every'];g=c['went'];im=kitchen(t,None,.95,0,.9,sis=True,gaze=(.24*ss(t,a+.3,a+.5),0));v,p=view(im,*keys(t,[(a,(146,214,1.22)),(g,(150,232,1.12)),(c['relief'],(150,230,1.15))]));hud(v,t,.04,True);LB(v,t,a+.04,g-.03,'EVERYONE','RELAXES',None,GRN)
        if t>g:z=card(v,t-g,'THE PAIN WENT, SO',"IT'S A MIGRAINE",340);cross(v,t-c['no'],*z)
    elif t<c['ask']:                                         # relief says nothing about the cause
        a=c['relief'];k=ss(t,a+.12,a+.42);z=keys(t,[(a,(150,240,1.14)),(c['ask'],(150,236,1.24))]);f,_=view(bigface(t,DUSK,.9,0,.9,blink=False),*z);g,p=view(tilt(t,0,1,k),*z);v=fade(f,g,k);hud(v,t,.04,True);LB(v,t,a+.02,c['ask']-.05,"RELIEF DOESN'T","SAY WHAT'S WRONG")
    elif t<c['fast']:
        a=c['ask'];v,p=view(bigface(t,CLIN,.95,.25,.1,gaze=(.0,.05)),*keys(t,[(a,(150,232,1.16)),(c['fast'],(150,212,1.42))]));LB(v,t,a+.03,c['fast']-.05,'ASK ONE QUESTION','',None,GOLD)
    elif t<c['scan']:                                        # how fast did it peak
        a=c['fast'];b=c['mins'];k=.10+.255*ss(t,a,a+.30)+.03*ss(t,a+.34,a+.44)+.50*cl((t-a-.44)/(c['scan']-a-.44));dx,dy=shake(t-a-.42,7);v,p=view(cliff(t,k),*[m+n for m,n in zip(keys(t,[(a,(150,236,1.12)),(b,(150,240,1.12)),(c['scan'],(150,232,1.16))]),(dx,dy,0))]);R=int(lp(40,48,ss(t,b-.05,b+.12)));x,y=p(206,262);watch(v,x,y,R,lp(0,.08,cl((t-a-.3)/.3)) if t<b else .08);LB(v,t,a+.03,b-.03,'HOW FAST','DID IT PEAK?',None,GOLD);LB(v,t,b,c['scan']-.05,'WITHIN MINUTES?','')
    elif t<c['six']:
        a=c['scan'];v,p=view(ctring(t,ss(t,a+.05,a+.95)),*keys(t,[(a,(150,250,1.13)),(c['six'],(150,240,1.24))]));LB(v,t,a+.03,c['six']-.04,'SCAN HER HEAD','NOW',None,CY)
    elif t<c['clear']:                                       # blood shows white
        a=c['six'];b=c['best'];v,p=view(ctslice(t,1.,ss(t,b-.3,b)),*keys(t,[(a,(150,262,1.13)),(b,(150,232,1.55)),(c['clear'],(150,230,1.70))]));y=int(lp(-60,70,ss(t,a+.02,a+.2)));dial(v,216,y,38,.5*ss(t,a+.15,a+.75),(94,206,150)) if y>0 else 0;LB(v,t,a+.03,b-.04,'THE FIRST','6 HOURS',None,GRN);LB(v,t,b,c['clear']-.05,'THE SCAN','SEES BEST',None,GRN)
    elif t<c['need']:                                        # late: the scan can look clear
        a=c['clear'];b=c['late'];v,p=view(ctslice(t,1-ss(t,a+.05,a+.4) if t<a+.4 else 0.),*keys(t,[(a,(150,232,1.6)),(c['need'],(150,250,1.18))]));u=.5+.42*ss(t,b-.1,c['need']-.1);dial(v,216,70,38,u,(94,206,150) if u<=.51 else GOLD);LB(v,t,a+.03,b-.04,'SCAN CLEAR?','',None,GRN);LB(v,t,b,c['need']-.05,'BUT SHE','CAME LATE?',None,GOLD)
    elif t<c['lk']:                                          # needle in the back
        a=c['need'];b=c['least'];i=lp(-.5,1,ss(t,a+.08,a+.62));im=LP.longw(t,0,0,0,14);LP.needle(im,t,i,ss(t,a+.75,a+.95),ss(t,a+.9,a+1.4));v,p=LP.cam(im,*keys(t,[(a,(176,LP.NP[1]+10,1.02)),(a+.6,(186,LP.NP[1]+8,1.22)),(b,(176,LP.NP[1]+30,1.16)),(c['lk'],(180,LP.NP[1]+34,1.24))]))
        if t>b-.1:y=int(lp(-60,74,ss(t,b-.1,b+.08)));dial(v,206,y,44,cl((t-b)/(c['began']-b)),GOLD) if y>0 else 0
        LB(v,t,a+.03,b-.04,'A NEEDLE','IN THE BACK',None,CY);LB(v,t,b,c['began']-.03,'AT LEAST','12 HOURS',None,GOLD);LB(v,t,c['began'],c['lk']-.05,'AFTER IT BEGAN','',None,GOLD)
    elif t<c['dont']:
        a=c['lk'];b=c['old'];v,p=view(tubes(t,ss(t,b,b+.3),ss(t,a+.05,a+.40)),*keys(t,[(a,(150,236,1.12)),(b,(156,228,1.16)),(c['dont'],(168,226,1.24))]));LB(v,t,a+.03,b-.02,'LOOK FOR','',None,GOLD);LB(v,t,b,c['dont']-.05,'YELLOW MEANS','OLD BLOOD',None,GOLD)
    elif t<c['how']:
        a=c['dont'];v,p=view(amp(t,.04),*keys(t,[(a,(150,232,1.18)),(c['how'],(150,242,1.12))]));LB(v,t,a+.03,c['how']-.04,"DON'T ASK","IF IT'S GONE",None,RED,388)
    elif t<LOOP:
        a=c['how'];k=.12+.235*ss(t,a,a+.22)+.03*ss(t,a+.24,a+.34)+.45*cl((t-a-.34)/1.);dx,dy=shake(t-a-.32,10);v,p=view(cliff(t,k),*[m+n for m,n in zip(keys(t,[(a,(150,240,1.12)),(a+.34,(150,232,1.17)),(LOOP,(150,236,1.12))]),(dx,dy,0))]);LB(v,t,a+.02,LOOP-.05,'ASK HOW','IT CAME',None,GRN)
        if t>a+.3 and int(t*8)%2:edge(v,RD_)
    else:                                                    # another cup under the tap
        q=ss(t,LOOP,DUR);im=kitchen(t,None,.95,.1,.1,water=1. if t<DUR-.16 else 0,lift=8*(1-q));v,p=view(im,150,238,lp(1.20,1.12,q))
    return cuts(v,t,C,['tab',c['goes']-.10,'knows','build','look','art',c['art']+.34,c['weak']+.05,'tyre','gave','blood',c['blood']+.50,'pain','vol',c['leak']+.42,'every','relief','ask','fast','scan','six','need','lk','dont','how',LOOP])
if __name__=='__main__':main('mutedbleed',frame,DUR,sys.argv)
