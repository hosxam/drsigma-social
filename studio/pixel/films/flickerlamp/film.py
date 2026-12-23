"""Delirium: attention is a lamp. Three things drain it in two days. How much power she has to spare is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/flickerlamp']
from scen import *
C,DUR=cues('flickerlamp',dict(wed=('on wednesday',0,-.10),cant=('she cant',0,-.10),what=('what happens',0,-.08),two=('in two',0,-.06),think=('think of',0,-.10),lamp=('a lamp',0,-.02),lights=('it lights',0,-.08),look=('youre looking',0,-.06),at82=('at 82',0,-.10),less=('with less',0,-.10),then=('then she',0,-.10),stops=('she stops',0,-.10),new=('theres a',0,-.10),blad=('for her',0,-.06),blocks=('which blocks',0,-.08),chem=('a chemical',0,-.02),each=('each one',0,-.10),starts=('it starts',0,-.10),bre=('at breakfast',0,-.10),knows=('she knows',0,-.06),eve=('by evening',0,-.10),talk=('talking to',0,-.06),isnt=('who isnt',0,-.06),or_=('or shes',0,-.10),that=('that one',0,-.10),say=('they say',0,-.10),her=('her dementia',0,-.06),but=('but dementia',0,-.10),slow=('slowly',0,-.06),off=('it doesnt',0,-.08),sud=('sudden',0,-.06),up=('up and',0,-.06),del_=('thats delirium',0,-.10),until=('until youve',0,-.08),so=('so get',0,-.10),hosp=('hospital',0,-.06),find=('find whats',0,-.10),check=('check her',0,-.10),ox=('oxygen',0,0),su=('sugar',0,0),fl=('fluids',0,0),ta=('tablets',0,0),help=('then help',0,-.10),gl=('her glasses',0,-.10),aid=('her hearing',0,-.10),calm=('a calm',0,-.08),fac=('a face',0,-.10),take=('it can',0,-.10),deal=('but deal',0,-.10)),tail=1.15)
c=C;END=DUR
def L_(v,t,a,b,s1,s2='',ptr=None,acc=AM,y=366,d=.05):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
LV_=lambda t:float(np.interp(t,[c['at82'],c['less'],c['less']+.6,c['then']+.35,c['stops']-.1,c['stops']+.3,c['new']-.1,c['blocks']+.8,c['each'],c['each']+.8,c['starts'],c['bre'],c['bre']+.4,c['eve'],c['eve']+.35,c['say'],c['check'],c['ta']+.4,c['help'],c['gl']+.6,c['aid']+.6,c['calm']+.4,c['fac']+.6,c['deal']],[10,10,6,6,4.4,4.4,3.1,3.1,3.1,1.3,1.0,1.0,4.2,4.0,1.2,1.0,1.0,1.8,1.8,3.0,3.8,4.6,5.6,6.0]))
def flick(t,a,p=1.25):                                       # slow: up and down in more than a second
    return .5+.5*math.cos((t-a)/p*2*math.pi)
hR={k:np.array(TB[k]['hR'],float) for k in('up','slap1','slap2','slap','hold','lost','lost1','cup')};hL={k:np.array(TB[k]['hL'],float) for k in hR}
def table_cards(q,win=1.,play=True):
    """pile on the table, jumping after the slap; q seconds after it"""
    o=[]
    for i,(x,z,a,k) in enumerate(PILE):
        j=max(0,math.sin(math.pi*cl(q/(.30+.04*i))))*(.05+.018*(i%3)) if q>0 else 0;o.append((flat_(x,z,a+.25*cl(q*3)*(1 if i%2 else -1)*(q>0)),k)) if j<.004 else o.append((flat_(x,z,a+j*5)+np.array([0,j,0]),k))
    return o
def monday(t,cal='MON',w=WM,back=False):
    """she lifts the winning card and slaps it down"""
    S0=.27;k='up' if t<.14 else 'slap1' if t<.20 else 'slap2' if t<.27 else 'slap';q=t-S0;h=hR[k];A=held(h+np.array([.012,.0,.035]),.20,tilt=.5,up=-.02);land=flat_(-.095,.70,-.12,-.180);u={'up':0.,'slap1':.35,'slap2':.75,'slap':1.}[k]
    cd=table_cards(q)+fan(hL[k]);Pc=lerpP(A,land,u) if u<1 else land;cd.append((Pc,'lamp'))
    im,cam=kitchen(t,k,w,1.,cal,cards=cd,glas=1.,smile=.35 if t<S0 else 1.,open_=0 if t<S0 else .8*ss(t,S0,S0+.15)*(.7+.3*math.sin(t*14)),o=.8,gaze=(0,-.05),worry=.35);return im,q,land,cam
def frame(t):
    t=float(t);F0=None
    if t<c['wed']:                                           # Monday
        im,q,land,cam=monday(t);dx,dy=shake(q,5)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,272,1.12)),(.22,(150,275,1.14)),(.6,(146,282,1.24)),(c['wed'],(140,272,1.34))]),(dx,dy,0))])
        if 0<q<.34:
            x,y=p(*proj(cam,land.mean(0))[:2]);cv2.ellipse(v,(int(x),int(y)),(int(26+230*q),int(10+80*q)),0,0,360,(255,230,150),2)
        L_(v,t,.30,'wed','MONDAY: SHE','BEATS YOU',None,AM,136)
    elif t<c['what']:                                        # Wednesday: the same cards slide out of her hand
        a=c['wed'];s_=c['cant'];k='hold' if t<s_ else 'lost1' if t<s_+.12 else 'lost';w=tuple(lp(np.array(WM),np.array(WN),ss(t,a,a+.5)));cd=table_cards(-1);F=fan(hL['hold']);
        for i,(P,kk) in enumerate(F):
            u=cl((t-s_-.02-.13*(4-i))/.34);T_=flat_(-.16+.10*i-.02*(i%2),.50+.09*((i*2)%3),.7*i-1.2,-.184+.002*i);cd.append((lerpP(P+(hL[k]-hL['hold'])*(1-u)*(u<=0),T_,u*u,.05),kk))
        im,cam=kitchen(t,k,w,1.,'WED',ss(t,a+.02,a+.42),'MON',glas=0.,cards=cd,o=.78,worry=1.,smile=-.35,gaze=(.35*math.sin(t*2.2),-.1) if t>s_ else (0,-.1))
        v,p=view(im,*keys(t,[(a,(130,220,1.36)),(a+.40,(132,224,1.34)),(s_+.3,(150,280,1.16)),(c['what'],(150,284,1.26))]))
        if t>s_+.05:                                         # the sentence comes apart before it reaches her
            for i,(s,x0) in enumerate((("IT'S",-62),('YOUR',0),('TURN',62))):
                u=cl((t-s_-.05-.16*i)/.42);f=max(0,t-s_-.75-.14*i);hx_,hy_=p(150,150);x=lp(135,hx_,.55*u)+x0*(1-.25*u);y=lp(430,hy_+90,u)+520*f*f;tile(v,x,y,s,-4+4*i+f*(150 if i!=1 else -170))
        L_(v,t,'wed','cant','WEDNESDAY','',None,RED);L_(v,t,'cant','what',"SHE CAN'T FOLLOW",'ONE SENTENCE',None,RED,232)
    elif t<c['think']:
        a=c['what'];b=c['think'];v,p=view(face(t,'F',1,.70,.9,-.25,(.10*math.sin(t*1.6),-.05),gl=0.,lit=np.array([.86,.88,.98])),*keys(t,[(a,(150,250,1.12)),(b-.42,(146,232,1.24)),(b-.10,(186,141,3.6)),(b,(186,140,7.))]));L_(v,t,'what',b-.35,'WHAT HAPPENS TO','A MIND IN 2 DAYS?',None,RED)
    elif t<c['at82']:                                        # the room behind her eyes
        a=c['think'];l=c['lights'];k0=ss(t,c['lamp']-.12,c['lamp']+.35)
        if t<a+.52:v,p=brain(t,ss(t,a,a+.5));L_(v,t,a,a+.5,'GO BEHIND','HER EYES')
        else:
            s=[(a,'you'),(l,'face'),(l+.50,'words'),(l+.95,'cup'),(l+1.30,'card')];i=max(j for j,x in enumerate(s) if t>=x[0]-.001);aim=s[i][1];am0=s[i-1][1] if i else None;im=mind(t,aim,.12+.92*k0,10,am0,ss(t,s[i][0],s[i][0]+.16))
            v,p=view(im,*keys(t,[(a+.5,(150,236,1.6)),(l,(150,226,1.24)),(c['at82'],(150,234,1.12))]));L_(v,t,a+.55,'lights','ATTENTION','IS A LAMP');L_(v,t,'lights','at82','IT LIGHTS UP WHAT',"YOU'RE LOOKING AT")
    elif t<c['then']:
        a=c['at82'];b=c['less'];v,p=view(mind(t,'card' if t<b else 'down',1.,LV_(t),'card',ss(t,b,b+.16)),*keys(t,[(a,(150,240,1.12)),(b,(150,262,1.3)),(b+.45,(150,300,1.62)),(c['then'],(150,304,1.7))]));L_(v,t,'at82','less','AT 82','IT STILL WORKS');L_(v,t,'less','then','LESS POWER','TO SPARE',None,AM);hud(v,t,c['then']-.3,LV_(t)) if t>c['then']-.3 else None
    elif t<c['stops']:
        a=c['then'];v,p=view(lung(t,ss(t,a+.1,a+.9)),*keys(t,[(a,(150,240,1.14)),(c['stops'],(136,252,1.34))]));spark(v,(96,64),p(96,292),t,bend=-50);hud(v,t,0,LV_(t));L_(v,t,'then','stops','A CHEST','INFECTION',None,RED)
    elif t<c['new']:
        a=c['stops'];q=(t-a)/(c['new']-a);v,p=view(drink(t,q),*keys(t,[(a,(150,262,1.12)),(c['new'],(148,276,1.24))]));spark(v,(110,64),p(118,300),t,bend=-70);hud(v,t,0,LV_(t));L_(v,t,'stops','new','SHE STOPS','DRINKING',None,RED)
    elif t<c['blocks']:
        a=c['new'];b=c['blad'];im=tablets(t,(t-a)/.5);
        if t>b:bladder(im,t,198,176,ss(t,b,b+.18))
        v,p=view(im,*keys(t,[(a,(150,240,1.24)),(b,(150,262,1.14)),(c['blocks'],(150,262,1.12))]));hud(v,t,0,LV_(t));L_(v,t,'new','blad','A NEW TABLET','',None,RED);L_(v,t,'blad','blocks','FOR HER BLADDER','',None,RED)
    elif t<c['each']:                                        # what the tablet does
        a=c['blocks'];b=c['chem'];im=synapse(t,ss(t,a-.5,a+.2),ss(t,a+.18,a+.95),ss(t,a+.5,a+1.));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b+.3,(150,296,1.36)),(c['each'],(150,290,1.22))]));spark(v,(110,64),p(258,330),t,bend=70) if 0 else None;hud(v,t,0,LV_(t));L_(v,t,'blocks',b+.45,'IT BLOCKS','A CHEMICAL',None,RED);L_(v,t,b+.45,'each','THAT ATTENTION','NEEDS',None,RED)
    elif t<c['bre']:                                         # drained, then the flicker
        a=c['each'];b=c['starts'];e=c['bre'];k=lp(1.,.52,ss(t,a+.2,b)) if t<b else .30+.36*flick(t,b+.05,1.3)
        fl=ss(t,b-.05,e);im=mind(t,'words',k,LV_(t),words=[1-cl((t-b-.02-.22*i)/.55) if t>b else 1. for i in range(3)])
        if t<b+.0:
            for i,(x,q) in enumerate(((58,'l'),(150,'g'),(242,'t'))):
                u=ss(t,a+.02+.10*i,a+.22+.10*i)
                if u<=0:continue
                y=lp(560,424,u);spark(im,(150+(i-1)*36,368),(x,y-34),t+i*.2,4,bend=0);cv2.circle(im,(x,int(y)),36,(14,10,28),-1);cv2.circle(im,(x,int(y)),34,(255,120,110),1);cv2.circle(im,(x,int(y)),32,(30,34,72),-1);A,M_=ICON[q];paste(im,A,M_,x-M_.shape[1]/2,y-M_.shape[0]/2)
            v,p=view(im,*keys(t,[(a,(150,288,1.15)),(b,(150,286,1.12))]));L_(v,t,'each','starts','EACH ONE DRAINS','THE LAMP',None,RED,78)
        else:v,p=view(im,*keys(t,[(b,(160,236,1.12)),(e,(176,222,1.28))]));L_(v,t,'starts','bre','IT STARTS','TO FLICKER',None,RED)
        hud(v,t,0,LV_(t))
    elif t<c['eve']:                                         # breakfast
        a=c['bre'];im,cam=kitchen(t,'cup',(.42,.86,.36),1.,None,cards=(),glas=0.,smile=1.5,open_=.45*(math.sin(t*9)>.1),worry=.4);mug(im,cam,t);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['eve'],(150,206,1.42))]));dclock(v,t-a,8);hud(v,t,0,LV_(t));L_(v,t,'bre','knows','BREAKFAST');L_(v,t,'knows','eve','SHE KNOWS YOU','',None,GR)
    elif t<c['or_']:                                         # evening: nobody sits there
        a=c['eve'];b=c['isnt'];w=(.72,.02,.42+.26*flick(t,a+.3,1.7));k='talk' if int((t-a)*2.4)%2==0 else 'talk2'
        im,cam=kitchen(t,k,w,0.,None,glas=0.,smile=.1,open_=.75*max(0,math.sin(t*11)),worry=.35,gaze=(-.25,-.02),boost=1.2);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(b-.1,(146,244,1.2)),(b+.35,(94,286,1.5)),(c['or_'],(92,288,1.55))]));dclock(v,t-a,21);hud(v,t,0,LV_(t))
        if t>b:
            x,y=p(47,268);r=int(54+3*math.sin(t*4));u=cl((t-b)/.25);cv2.ellipse(v,(int(x),int(y)),(r,int(r*1.5)),0,0,int(360*u),(20,10,30),4);cv2.ellipse(v,(int(x),int(y)),(r,int(r*1.5)),0,0,int(360*u),(255,226,150),2)
        L_(v,t,'eve','isnt','BY EVENING SHE','TALKS TO SOMEONE',None,RED);L_(v,t,'isnt','or_',"WHO ISN'T THERE",'',None,RED)
    elif t<c['say']:                                         # loud and quiet
        a=c['or_'];b=c['that'];q=ss(t,a,a+.22);w=(.85,.14,.62);im,cam=kitchen(t,'quiet',w,0.,None,glas=0.,smile=-.1,o=.30,worry=.5,gaze=(0,-.3),boost=1.25);im2,_=kitchen(t,'talk' if int(t*2.4)%2 else 'talk2',w,0.,None,glas=0.,open_=.75*max(0,math.sin(t*11)),worry=.35,gaze=(-.25,-.02),boost=1.2)
        v,p=view(im,*keys(t,[(a,(150,256,1.14)),(b,(150,250,1.2)),(c['say'],(150,240,1.46))]))
        if t<b+.05:
            h=int(lp(480,222,q)*(1-ss(t,b-.18,b+.05)))
            if h>4:v2,_=view(im2,150,262,1.16);v[:h]=v2[60:60+h] if h<=420 else v2[:h];v[max(0,h-3):h+3]=(18,10,28);v[max(0,h-1):h+1]=(255,214,140)
        hud(v,t,0,LV_(t));L_(v,t,'or_','that',"OR SHE'S",'JUST QUIET',None,BLU);L_(v,t,'that','say','QUIET COUNTS TOO','THIS GETS MISSED',None,RED)
    elif t<c['but']+.40:
        a=c['say'];h=c['her'];w=(.85,.14,.62);im,cam=kitchen(t,'quiet',w,0.,None,glas=0.,smile=-.1,o=.30,worry=.5,gaze=(0,-.3),boost=1.25);v,p=view(im,*keys(t,[(a,(150,228,1.5)),(c['but'],(150,220,1.64))]));x=card(v,t-h+.12,'HER DEMENTIA','GOT WORSE',296) if t>h-.12 else None;hud(v,t,0,LV_(t));L_(v,t,'say','her','THEY SAY...') if h-c['say']>.5 else None
        if x:cross(v,t-c['but']+.02,*x)
    elif t<c['del_']:v=graph(t)
    elif t<c['so']:
        a=c['del_'];u=c['until'];q=.55+.45*flick(t,a+.2,1.9);v,p=view(face(t,'L',0,.62,.7,-.15,(-.2,-.05),gl=0.,shade=q),*keys(t,[(a,(150,250,1.12)),(c['so'],(150,226,1.30))]));hud(v,t,0,LV_(t));L_(v,t,'del_','until',"THAT'S DELIRIUM",'',None,RED);L_(v,t,'until','so',"UNTIL YOU'VE","PROVED IT ISN'T",None,RED)
    elif t<c['check']:
        a=c['so'];f=c['find'];w=(.36,.98,.40);im=ward(t,'A',w,1.,0.,o=.66,worry=.8,smile=-.2,gaze=(.2*math.sin(t*1.8),0))
        v,p=view(im,*keys(t,[(a,(172,236,1.22)),(f,(176,226,1.32)),(c['check'],(172,196,1.66))]));hud(v,t,0,LV_(t));L_(v,t,'so','find','GET HER TO','HOSPITAL, TODAY',None,RED);L_(v,t,'find','check',"FIND WHAT'S",'DRAINING HER',None,GR)
    elif t<c['help']:v=checks(t);hud(v,t,0,LV_(t))
    elif t<c['gl']:
        a=c['help'];v,p=view(mind(t,'words',.42+.14*ss(t,a,c['gl']),LV_(t),words=(.0,.0,.0),op=.8),*keys(t,[(a,(150,236,1.12)),(c['gl'],(150,226,1.24))]));hud(v,t,0,LV_(t));L_(v,t,'help','gl','THEN HELP','THE LAMP',None,GR)
    elif t<c['aid']:
        a=c['gl'];s=ss(t,a+.30,a+.62);v,p=view(face(t,'F',1,.62+.12*s,.6*(1-s),.55*s,(.0,-.05),gl=ss(t,a+.05,a+.40) if t<a+.42 else 1.,lit=lp(.84,1.02,s)),*keys(t,[(a,(150,240,1.14)),(c['aid'],(150,222,1.36))]));hud(v,t,0,LV_(t));L_(v,t,'gl','aid','HER GLASSES','',None,GR)
    elif t<c['calm']:
        a=c['aid'];q=ss(t,a+.08,a+.50);im=face(t,'S',1,.72,.0,.6,(-.1,0),gl=0.,lit=1.);d=PR['aid'];s=lp(1.15,.42,q);A,M_=rotz(d['im'],d['m'],lp(-24,0,q),s);x,y=lp(214,232,q),lp(330,196,q);shadow(im,M_,x-M_.shape[1]/2+7,y-M_.shape[0]/2+9,.6);paste(im,A,M_,x-M_.shape[1]/2,y-M_.shape[0]/2)
        if t>a+.5:
            for i in range(3):
                u=((t-a-.5)*1.3+i/3)%1;cv2.ellipse(im,(232,196),(int(22+66*(1-u)),int(26+76*(1-u))),0,-52,52,(255,244,190),2)
        v,p=view(im,*keys(t,[(a,(168,262,1.14)),(c['calm'],(186,232,1.36))]));hud(v,t,0,LV_(t));L_(v,t,'aid','calm','HER HEARING AID','',None,GR)
    elif t<c['take']:
        a=c['calm'];f=c['fac'];k=ss(t,f,f+.5);w=(.85,.50,.55+.20*k);im=ward(t,'B',w,0.,1.,o=.68+.08*k,worry=.3*(1-k),smile=.2+.9*k,gaze=(-.30,0),boost=1.28)
        v,p=view(im,*keys(t,[(a,(150,252,1.12)),(f,(146,250,1.16)),(f+.45,(104,226,1.36)),(c['take'],(103,222,1.42))]));hud(v,t,0,LV_(t));L_(v,t,'calm','fac','A CALM ROOM','',None,GR);L_(v,t,'fac','take','A FACE','SHE KNOWS',None,GR)
    elif t<c['deal']:v=weeks(t)
    else:                                                    # home: the cards go round again
        a=c['deal'];w=tuple(lp(np.array((.42,.9,.42)),np.array(WM),ss(t,a,END-.2)));cd=table_cards(-1);F=fan(hL['hold'])
        for i,(P,kk) in enumerate(F):u=cl((t-a-.05-.13*i)/.30);S_=flat_(.0,1.05,.3,-.10);cd.append((lerpP(S_,P,1-(1-u)**2,.10),kk)) if u>0 else None
        z=ss(t,END-.45,END-.12);k='hold' if t<END-.30 else 'up'
        if k=='up':cd=table_cards(-1)+fan(hL['up'])+[(held(hR['up']+np.array([.012,.0,.035]),.20,tilt=.5,up=-.02),'lamp')]
        im,cam=kitchen(t,k,w,1.,'MON' if t>END-.30 else None,cards=cd,glas=1.,smile=.9 if k=='hold' else .4,o=.8,worry=.35,gaze=(.1,-.15) if k=='hold' else (0,-.05));v,p=view(im,*keys(t,[(a,(150,290,1.24)),(END-.1,(150,272,1.12)),(END,(150,272,1.12))]));L_(v,t,'deal',END-.10,'BUT DEAL','THE CARDS',None,AM,150)
    return cuts(v,t,C,['wed','what','think','at82','then','stops','new','blocks','each','starts','bre','eve','or_','say',c['but']+.40,'del_','so','check','help','gl','aid','calm','take','deal'])
# ------------------------------------------------ small scenes
_bA=asset('brain_side');_bv=bgd('0a0818 140e30 221848 342660',9,(150,230,120))
def brain(t,q):
    im=_bv.copy();dust(im,t,26,(200,190,255));A,M_=resz(_bA['im'],_bA['m'],.98);glow(im,150,232,150,.25+.45*q,(255,190,90));y=232+2*math.sin(t*2);paste(im,A,M_,150-M_.shape[1]/2,y-M_.shape[0]/2);glow(im,196,214,46*q+4,.75*q,(255,214,120));return view(im,lp(150,196,q*q),lp(240,214,q*q),1.12+1.7*q**3)
def _ic():
    d=FC['lung'];t=lung(1.,1.);m=np.zeros((H,W),bool);A,M_=resz(d['im'],d['m'],.98);m[232-M_.shape[0]//2:232-M_.shape[0]//2+M_.shape[0],150-M_.shape[1]//2:150-M_.shape[1]//2+M_.shape[1]]=M_;ys,xs=np.nonzero(m);l=resz(t[ys.min():ys.max(),xs.min():xs.max()],m[ys.min():ys.max(),xs.min():xs.max()],.20)
    g=PR['glass'];a=PR['tab'];return dict(l=l,g=resz(u8(g['im']*np.array([.72,.92,1.08])+20),g['m'],.24),t=resz(a['im'],a['m'],.42))
ICON=_ic()
def mug(im,cam,t):
    o=PR['glass'];x,y=proj(cam,np.array([.02,-.185,.86]))[:2];a,m=resz(o['im'],o['m'],.30);a=u8(a*np.array([1.05,.62,.55]));shadow(im,m,x-m.shape[1]/2+5,y-m.shape[0]+7);paste(im,a,m,x-m.shape[1]/2,y-m.shape[0]+3)
    for i in range(12):
        a_,b,c_,d,e=RR[240+i];p=(t*.5+a_)%1;xx,yy=x+9*math.sin(t*1.6+b*6+p*5)*(p+.2),y-m.shape[0]-p*46;q=(np.hypot(X_-xx,Y_-yy)<3+6*p)&(DZ<.30*(1-p));im[q]=u8(im[q]*.5+128)
def dclock(v,q,hour):
    """a plain wall clock: eight in bright day, nine in the dark"""
    u=ss(q,0,.18);x,y,r=228,int(lp(-40,56,u)),25;day=hour==8;cv2.circle(v,(x+3,y+3),r+2,(8,6,14),-1);cv2.circle(v,(x,y),r+2,(24,16,32),-1);cv2.circle(v,(x,y),r,(244,206,120) if day else (96,90,160),-1);cv2.circle(v,(x,y),r-3,(255,250,232) if day else (34,32,74),-1);f=(40,26,44) if day else (232,226,250)
    for i in range(12):a=i/12*6.283;cv2.line(v,(int(x+(r-6)*math.sin(a)),int(y-(r-6)*math.cos(a))),(int(x+(r-4)*math.sin(a)),int(y-(r-4)*math.cos(a))),f,1)
    a=(hour%12)/12*6.283;cv2.line(v,(x,y),(int(x+11*math.sin(a)),int(y-11*math.cos(a))),f,3);cv2.line(v,(x,y),(x,y-17),f,2);cv2.circle(v,(x,y),2,(220,60,70),-1)
_ld=MD['down'];LI=(slice(200,334),slice(96,204))
def lampi(v,x,y,k,s=.42):
    """one small lamp at strength k"""
    a=u8(_ld['n'][LI].astype(float)*1.1+_ld['l'][LI]*.9*k+k*18);m=np.array([True]);z=LMASK;A,M_=resz(a,z,s);glow(v,x,y+4,34,.62*k);w=int(24*s/.42);p=np.array([(x-6,y-6),(x+6,y-6),(x+w,y+26),(x-w,y+26)],np.int32);q=np.zeros(v.shape[:2],np.uint8);cv2.fillConvexPoly(q,p,1);q=(q>0)&(DZ[:VH,:VW]<.62*k);v[q]=u8(v[q]*.4+np.array([255,214,120])*.6);paste(v,A,M_,x-M_.shape[1]/2,y-M_.shape[0]*.40)
def _lm():return MD['down']['lamp'][LI]
LMASK=_lm()
def panelbg():
    v=np.zeros((VH,VW,3),np.uint8);im=bgd('0a0c22 121634 1c2248 2a3262',12);v[:]=im[:VH,:VW];return v
GBG=panelbg()
JAG=[(0,.95),(.10,.92),(.22,.90),(.34,.22),(.46,.66),(.58,.14),(.70,.60),(.84,.10),(1.,.34)]
def graph(t):
    a=c['but']+.40;s=c['off'];z=c['sud'];e=c['del_'];v=GBG.copy();x0,x1=26,246
    def plot(y0,y1,f,q,col,lab):
        cv2.rectangle(v,(12,y0-36),(258,y1+20),(8,8,22),-1);cv2.rectangle(v,(12,y0-36),(258,y1+20),(70,78,130),1);txt(v,(22,y0-20),lab,VT(32),(236,230,214),'lm')
        for i in range(1,4):yy=int(lp(y0,y1,i/4));v[yy,x0:x1:4]=(44,50,92)
        cv2.line(v,(x0,y1),(x1,y1),(120,128,180),1);P=[(x0+(x1-x0)*u,lp(y1,y0,f(u))) for u in np.linspace(0,max(q,.001),90)];P=[np.array(P,np.int32)];cv2.polylines(v,P,False,tuple(int(b*.4) for b in col),6);cv2.polylines(v,P,False,col,3);return P[0][-1]
    f1=lambda u:.95-.50*u**1.3+.012*math.sin(u*30);f2=lambda u:float(np.interp(u,[p for p,_ in JAG],[b for _,b in JAG]))
    q1=cl((t-a-.05)/(s-a-.1));o_=int(lp(84,0,ss(t,z-.35,z-.02)));p=plot(150+o_,228+o_,f1,q1,(130,170,250),'DEMENTIA')
    for i in range(6):
        u=(i+.5)/6
        if q1>=u-.08:lampi(v,int(lp(x0+6,x1-6,u)),72+o_,f1(u),.42)
    if t>s:
        q2=cl((t-z+.10)/(e-z-.25)) if t>z-.10 else 0
        if t>z-.12:
            y0,y1=352,420;p=plot(y0,y1,f2,q2,(255,120,110),'HER, THIS WEEK')
            for i,d in enumerate(('MON','TUE','WED')):txt(v,(int(lp(x0,x1,(i+.5)/3)),y1+11),d,SK,(200,204,236),'mm')
            lampi(v,226,y0-52+0,f2(q2),.40) if 0 else None
            k=f2(q2);lampi(v,216,y0-76,k,.50)
    LB(v,t,a+.15,s-.05,'DEMENTIA DIMS','SLOWLY',None,BLU,366);LB(v,t,s+.03,z-.14,'NOT SWITCHED OFF','BY WEDNESDAY',None,BLU,366);LB(v,t,z+.02,e-.05,'SUDDEN,' if t<c['up'] else 'SUDDEN, AND','' if t<c['up'] else 'UP AND DOWN',None,RED,252);return v
def _pan():
    o=[]
    for i,p in enumerate(('0c2030 143448 1e4c62 2c6880','2a1024 441a34 602848 7e3c5e','101c40 1a2c5a 284278 3a5c98','241a44 382a60 4e3e7e 6a589e')):o.append(bgd(p,20+i,(66,70,60))[:178,:120])
    return o
PN=_pan()
def checks(t):
    a=c['check'];v=np.zeros((VH,VW,3),np.uint8);v[:]=GBG;J=HND['jp'];b_=1.3*math.sin(t*2)
    for i,(k,s,x,y) in enumerate((('ox','OXYGEN',12,72),('su','SUGAR',138,72),('fl','FLUIDS',12,258),('ta','TABLETS',138,258))):
        on=t>c[k]-.10;u=ss(t,c[k]-.12,c[k]+.05);z=PN[i].copy()
        if i==0:
            A,M_=resz(HND['im'],HND['m'],.62);tip=np.array(J[2][3])*.62;ox_,oy=62-tip[0],58-tip[1];shadow(z,M_,ox_+6,oy+7+b_);paste(z,A,M_,ox_,oy+b_);d=PR['clip'];B,N_=rotz(d['im'],d['m'],0,.62);lift=lp(-60,0,u);yy=62+b_+lift;shadow(z,N_,62-N_.shape[1]/2+4,yy-N_.shape[0]/2+5);paste(z,B,N_,62-N_.shape[1]/2,yy-N_.shape[0]/2);glow(z,62,yy,30,.55*u*(.75+.25*math.sin(t*4)),(255,70,70))
        elif i==1:
            d=PR['meter'];A,M_=resz(d['im'],d['m'],.66);shadow(z,M_,30,10+b_);paste(z,A,M_,24,3+b_);yy=lp(100,137,u) if u<1 else 137
            q=np.zeros((24,20),np.uint8);cv2.circle(q,(10,14),7,1,-1);cv2.fillConvexPoly(q,np.array([(4,11),(10,1),(16,11)],np.int32),1);B,N_=solid(q,hx('4a0610 7a0e1c b01e2c d8424a f07a78 ffd0c8'),7,0,1,.4);paste(z,B,N_,50,yy-14)
            if on:cv2.rectangle(z,(46,30),(74,48),(110,235,190),-1);cv2.line(z,(50,40),(56,45),(14,60,50),2);cv2.line(z,(56,45),(69,33),(14,60,50),2)
        elif i==2:
            d=PR['bag'];A,M_=resz(d['im'],d['m'],.66);sw=int(2*math.sin(t*2));shadow(z,M_,26+sw,0);paste(z,A,M_,18+sw,-6)
            if on:
                for j in range(2):w=((t*1.5+j/2)%1);kit._b(z,50+sw,int(118+w*18),2,OX,(8,20,40))
        else:
            d=PR['blis'];A,M_=resz(d['im'],d['m'],.60);shadow(z,M_,5,84+b_);paste(z,A,M_,0,78+b_);d=PR['tab'];A,M_=resz(d['im'],d['m'],.50);paste(z,A,M_,22,22+b_)
            x2,y2=int(lp(110,60,u)),int(lp(20,58,u)+b_);r=30;sx=z.copy();mm=np.hypot(X_[:178,:120]-x2,Y_[:178,:120]-y2);k_=mm<r;yy_=np.clip((Y_[:178,:120]-y2)/1.45+y2,0,177).astype(int);xx_=np.clip((X_[:178,:120]-x2)/1.45+x2,0,119).astype(int);z[k_]=u8(sx[yy_,xx_][k_]*1.05+6);cv2.line(z,(x2+20,y2+22),(x2+44,y2+50),(20,14,26),9);cv2.line(z,(x2+20,y2+22),(x2+44,y2+50),(196,120,60),5);z[(mm>=r)&(mm<r+4)]=(24,16,30);z[(mm>=r+.8)&(mm<r+3)]=(236,190,96)
        if not on:z=u8(z*.42)
        z[146:]=(12,14,30);z[146:148]=(94,226,170) if on else (80,84,120);txt(z,(8,162),s,VT(32),(255,250,234) if on else (120,124,160),'lm')
        cv2.rectangle(z,(2,2),(25,25),(12,14,30),-1);cv2.rectangle(z,(2,2),(25,25),(200,204,230),1)
        if on:
            w=cl((t-c[k]-.02)/.14);P=[(7,13),(12,19),(21,7)];cv2.line(z,P[0],P[1],(94,226,170),3)
            if w>.4:cv2.line(z,P[1],P[2],(94,226,170),3)
        v[y+3:y+181,x+3:x+123]=(4,4,12);v[y-2:y+180,x-2:x+122]=(24,20,44);v[y:y+178,x:x+120]=z
    return v
def weeks(t):
    a=c['take'];b=c['deal'];im=mind(t,'words',.62+.38*ss(t,a,b),6,words=[ss(t,a+.05+.14*i,a+.35+.14*i) for i in range(3)]);v,p=view(im,*keys(t,[(a,(160,232,1.12)),(b,(162,226,1.2))]))
    x,y,w,h=14,272,242,84;v[y+4:y+h+4,x+4:x+w+4]=(6,6,14);v[y-2:y+h+2,x-2:x+w+2]=(24,16,30);v[y:y+h,x:x+w]=(250,244,228);v[y:y+14,x:x+w]=(196,46,58);n=int(cl((t-a-.05)/(b-a-.25))*28)
    for i in range(28):
        X0=x+8+(i%7)*33;Y0=y+18+(i//7)*16;v[Y0:Y0+13,X0:X0+29]=(226,214,190)
        if i<n:v[Y0:Y0+13,X0:X0+29]=(150,206,176);cv2.line(v,(X0+10,Y0+7),(X0+13,Y0+10),(20,110,84),2);cv2.line(v,(X0+13,Y0+10),(X0+20,Y0+3),(20,110,84),2)
    L_(v,t,'take','deal','IT CAN','TAKE WEEKS',None,GR);return v
if __name__=='__main__':main('flickerlamp',frame,DUR,sys.argv)
