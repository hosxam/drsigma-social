"""pearlstring: a full row of bubbles, an egg in every one, and none is let out (PCOS)"""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/pearlstring"]
from scen import *
import kit;from scen import _n9,_N1
C,DUR=cues('pearlstring',dict(more=('more than',0,0.),egg=('and an',0,-.06),eigh=('in 18',0,-.12),notone=('not one',0,-.05),what=('whats holding',0,-.10),go=('go inside',0,-.12),usual=('in a usual',0,-.12),few=('a few',0,-.05),grow=('to grow',0,-.05),one=('one pulls',0,-.05),swell=('it swells',0,-.06),opens=('it opens',0,.02),lets=('it lets',0,-.02),her=('in her',0,-.12),race=('the race',0,-.05),nob=('and nobody',0,-.05),amb=('theres too',0,-.12),male=('male',0,-.05),ins=('high insulin',0,-.06),push=('pushes',0,-.04),evn=('even more',0,-.04),stop=('so the',0,-.04),half=('stop halfway',0,-.02),nxt=('next month',0,-.12),fm=('a few more',0,-.03),stp=('and stop',0,.10),line=('they line',0,-.06),pearl=('like pearls',0,-.04),noegg=('no eggs',0,-.10),plenty=('she has',0,-.05),stuck=('theyre stuck',0,-.12),door=('the door',0,-.04),called=('its called',0,-.12),so=('so first',0,-.12),preg=('pregnancy',0,-.10),thy=('and a',0,-.05),part=('and test',0,-.08),food=('then food',0,-.12),move=('movement',0,-.08),supp=('and support',0,-.06),noth=('and if',0,-.12),tab=('a tablet',0,-.10),help=('to help',0,-.08),win=('win',0,.0),doc=('under a',0,-.12),never=('and never',0,-.10),doesnt=('she doesnt',0,-.12),need1=('she needs',0,-.08)),tail=1.55)
c=C;LOOP=round(DUR-.45,3);REL=c['need1']+.34
PA,HI,DO,WA=pk('pair'),pk('him'),pk('doc'),pk('walk')
def look(im,t,K_,sh=(0,0)):x,y,z=keys(t,K_);return view(im,x+sh[0],y+sh[1],z)
def L_(v,t,a,b,s1,s2='',acc=GO,y=366,ptr=None):
    a_=c[a]+.02 if isinstance(a,str) else a;b_=c[b]-.04 if isinstance(b,str) else b;LB(v,t,a_,b_,s1,s2,ptr,acc,y)
_ro=np.random.default_rng(9);ORD=[int(i) for i in _ro.permutation(24) if i!=D_]          # the order in which the stalled ones fill the row
FIVE=[D_,(D_+3)%24,(D_-4)%24,(D_+8)%24,(D_-9)%24]
def blink(t,p=2.9):return (t%p)<.13
# ---------------------------------------------------------------- first second: the row pops on, one after another
_an=(np.arange(24)-D_)%24
def hook(q):
    on=np.array([cl((q+.05-.40*a/24)/.07) for a in _an]) if q>=0 else np.zeros(24);return on
def usual(t):
    """a usual month: tiny ones wait, five start, one leads, opens, lets go"""
    a,g,o,s,w,e=c['few'],c['grow'],c['one'],c['swell'],c['opens'],c['lets'];rad=np.array([3.2+.5*(i%3) for i in range(24)]);k1=ss(t,a,g+.5);k2=ss(t,o+.1,s+.3)
    for i in FIVE[1:]:rad[i]=lp(lp(3.4,9.6,k1),4.8,k2)
    r=lp(3.4,10.5,k1);r=lp(r,24,ss(t,o,s-.05));r=lp(r,36,ss(t,s,w-.05));r*=1+.03*math.sin(t*9)*(t>s)
    q=t-w;op=.62*ss(t,w,w+.16) if q>0 else 0.;out=q>.30
    if q>.3:r=lp(r,21,ss(t,w+.45,w+1.5))
    im=cut1(t,rad,lead=(r,0. if out else 1.,.035*ss(t,w+.5,w+1.2)),op=op,fr=False);motes(im,t,18)
    if q>0:                                            # clear fluid runs out through the gap
        x0,y0=big(34)
        for i in range(26):
            u=(q-.02-i*.022)/.62
            if 0<u<1:an=NA+(R0[i][0]-.5)*1.5;d=22+66*u**.7*(.5+R0[i][1]);bead(im,x0+math.cos(an)*d,y0+math.sin(an)*d+16*u*u,(3.6-2.4*u),AQ[2:])
    if out:
        k=cl((t-w-.30)/1.05);k=k*k*(3-2*k);x,y=eggpath(k)
        if k<.985:glow(im,x,y,30,(255,220,130),.9);egg(im,x,y,lp(7.5,6.,k),t)
    im[TBm]=FR['im'][TBm]
    if t>w+1.2:glow(im,264,150-0,34,(255,226,140),.8*(1-ss(t,w+1.2,w+1.9)))
    return im
def herrad(t):
    """her row: some already stopped; five start and stop; next month a few more, and more"""
    rad=np.zeros(24)
    for n,i in enumerate(ORD+[D_]):
        if n<7:rad[i]=RR[i]
        else:
            t0=(c['race']+.03*(n-7)) if n<12 else (c['nxt']+.42+.05*(n-12)) if n<18 else (c['fm']+.10+.05*(n-18));u=cl((t-t0)/.62)
            rad[i]=lp(3.2,RR[i],u*u*(3-2*u))*(1+.16*math.sin(min(1,max(0,(t-t0-.55)/.4))*6.28)*(0<t-t0-.55<.4))
    return rad
def onebubble(t,r,op=0.,door=0.,out=None,dim=.35):
    im=cut1(t,RR,lead=(r,0. if out is not None and out>=0 else 1.,0.),op=op,dim=dim,fr=False,door=door);motes(im,t,18)
    if out is not None and out>=0:
        x0,y0=big(34)
        for i in range(24):
            u=(out-i*.016)/.55
            if 0<u<1:an=NA+(R0[i][0]-.5)*1.6;d=24+70*u**.7*(.5+R0[i][1]);bead(im,x0+math.cos(an)*d,y0+math.sin(an)*d+14*u*u,3.6-2.4*u,AQ[2:])
        k=cl(out/1.0);k=k*k*(3-2*k);x,y=eggpath(k)
        if k<.985:glow(im,x,y,36,(255,224,140),1.);egg(im,x,y,7.5,t)
    im[TBm]=FR['im'][TBm];return im
def screen_in(im,scr,corners):
    """put a painted picture on the monitor"""
    q=np.array(corners,np.float32);s=np.array([(38,112),(262,112),(262,372),(38,372)],np.float32);M_=cv2.getPerspectiveTransform(s,q);w=cv2.warpPerspective(scr,M_,(W,H),flags=cv2.INTER_NEAREST);m=DO['scr'];im[m]=w[m]
def necklace(t,k):
    """the thread that runs through the row"""
    P=np.concatenate([RPc,RPc[:1]]);n=int(k*24)
    return P[:n+1]
CK=[('PREGNANCY',),('THYROID',),('HER PARTNER',)]
def clip(t,t0):
    im=TOP.copy();x0,x1,y0,y1=52,250,112,352;im[y0+9:y1+9,x0+7:x1+7]=(im[y0+9:y1+9,x0+7:x1+7]*.55).astype(np.uint8);cv2.rectangle(im,(x0-3,y0-3),(x1+3,y1+3),(24,14,20),-1);im[y0:y1,x0:x1]=ramp(np.clip(.55+.10*np.sin(Y_*.7+2*_n9)+.0*X_,0,.99),hx('4a2414 74401f 9a5c30 bc7c48 d8a068'),.8)[y0:y1,x0:x1];im[y0+18:y1-10,x0+10:x1-10]=(250,244,228);cv2.rectangle(im,(118,y0-12),(184,y0+14),(24,14,20),-1);cv2.rectangle(im,(120,y0-10),(182,y0+12),(150,166,180),-1);cv2.rectangle(im,(120,y0-10),(182,y0-6),(220,230,238),-1)
    txt(im,(151,156),'CHECKED',VT(32),(40,130,90),'mm')
    for i,(s,) in enumerate(CK):
        y=200+i*52;txt(im,(100,y),s,VT(32),(50,30,44),'lm');cv2.rectangle(im,(68,y-12),(92,y+12),(60,40,56),2);im[y+22:y+23,70:236]=(206,190,170);tick(im,80,y,cl((t-t0-.10-.16*i)/.14),.78)
    return im
CUT=['egg','eigh','what','go','usual','her','amb','nxt','stuck','called','so','thy','part','food','supp','noth','tab','help','doc','never','doesnt',LOOP]
def frame(t):
    t=float(t);n=0;col=GO;hs=9.;tt=-9.;showh=True
    if t<c['egg'] or t>=LOOP:
        q=t-LOOP if t>=LOOP else t;im=usscreen(t,hook(q) if t<LOOP else np.array([1-cl((q-.02-.30*a/24)/.07) for a in _an]));v,p=look(im,q,[(0,(150,250,1.16)),(c['egg'],(150,246,1.36))])
        if t<LOOP:L_(v,t,-.6,1.20,'MORE THAN 20','TINY BUBBLES',GO);L_(v,t,1.24,'egg','ON EACH OVARY','',GO)
        tt=-9.
    elif t<c['eigh']:
        a=c['egg'];im=usscreen(t,np.ones(24));k=ss(t,a+.05,a+.62)
        im2=cut1(t,RR,egl=np.ones(24)*1.5,fr=True);d=np.hypot(X_-C1[0],(Y_-C1[1]));R=lp(0,330,k);w=d<R;im2=np.roll(im2,(-24,12),(0,1));w=np.roll(w,(-24,12),(0,1));im[w]=im2[w];e=np.abs(np.roll(d,(-24,12),(0,1))-R)<2;im[e]=(255,226,150);v,p=look(im,t,[(a,(150,246,1.36)),(c['eigh'],(150,250,1.24))]);L_(v,t,'egg','eigh','AN EGG','IN EVERY ONE',GR)
    elif t<c['what']:
        a,b=c['eigh'],c['notone'];im=PA['i1' if blink(t-a+2.0) else 'i0'].copy();m=1+min(17,int(cl((t-a-.12)/.72)*17.99));v,p=look(im,t,[(a,(150,236,1.12)),(b,(130,232,1.16)),(c['what'],(98,214,1.62))]);fl=((t-a-.12)/.72*18)%1 if m<18 else 0
        X0=lp(330,206,ss(t,a+.04,a+.20));leaf(v,X0,lp(132,122,ss(t,b,b+.3)),str(m),'MONTHS' if m>1 else 'MONTH',1.05+.06*math.exp(-max(0,t-a-.84)*10)*(m==18),3-2.5*fl);L_(v,t,'eigh','notone','18 MONTHS','',PU);L_(v,t,'notone','what','NOT ONE EGG','HAS COME OUT',RD);hs=t-b
    elif t<c['go']:
        a=c['what'];im=cut1(t,RR);motes(im,t);v,p=look(im,t,[(a,(150,262,1.14)),(c['go'],(146,266,1.42))]);L_(v,t,'what','go',"WHAT'S",'HOLDING THEM?',GO)
    elif t<c['usual']:
        a=c['go'];k=ss(t,a+.34,a+.62);o=OG['wide' if k<.5 else 'near'];im=MAL.copy();s=np.roll(np.roll(o['m'],10,0),7,1)&~o['m']&(TQ<.6);im[s]=(im[s]*.5).astype(np.uint8);im[o['m']]=o['im'][o['m']];motes(im,t)
        if k<.5:v,p=look(im,t,[(a,(150,250,1.14)),(a+.50,(222,252,2.4))])
        else:v,p=look(im,t,[(a+.46,(168,270,1.12)),(c['usual'],(184,290,2.1))])
        L_(v,t,'go','usual','GO INSIDE','',GR)
    elif t<c['her']:
        im=usual(t);v,p=look(im,t,[(c['usual'],(150,262,1.14)),(c['one'],(158,258,1.18)),(c['swell'],(180,246,1.44)),(c['opens'],(186,232,1.52)),(c['lets']+.5,(182,226,1.36)),(c['her'],(160,250,1.18))]);R1=c['lets']+.42
        n=1 if t>R1 else 0;hs=t-R1;col=GR;tt=-9;L_(v,t,'usual','few','A USUAL MONTH','',GR);L_(v,t,'few','one','A FEW BUBBLES','START TO GROW',GR);L_(v,t,'one','swell','ONE PULLS AHEAD','',GR);L_(v,t,'swell','opens','IT SWELLS','',GR);L_(v,t,'opens','lets','IT OPENS','',GR);L_(v,t,'lets','her','AND LETS','ITS EGG GO',GR)
    elif t<c['amb']:
        a,r,b=c['her'],c['race'],c['nob'];im=cut1(t,herrad(t));motes(im,t)
        v,p=look(im,t,[(a,(150,262,1.14)),(r,(146,268,1.24)),(c['amb'],(142,272,1.38))]);L_(v,t,'her','race','IN HER OVARY','',GO);L_(v,t,'race','nob','THE RACE STARTS','',GO);L_(v,t,'nob','amb','NOBODY WINS','',RD);hs=t-a
    elif t<c['nxt']:
        a,m,i_,s,h=c['amb'],c['male'],c['ins'],c['stop'],c['half'];am=lp(0,.52,ss(t,a+.05,m+.7))+.48*ss(t,c['push'],c['evn']+.5);ins=ss(t,i_,i_+.5)*(1-ss(t,s,s+.4));im=macro(t,1.,am,ins,ss(t,s,h+.15),ss(t,h-.05,h+.25))
        v,p=look(im,t,[(a,(150,250,1.42)),(m,(152,240,1.18)),(i_+.1,(150,268,1.14)),(c['push']+.3,(150,250,1.20)),(s,(160,196,1.30)),(c['nxt'],(166,176,1.46))]);L_(v,t,'amb','ins','TOO MUCH','MALE-TYPE HORMONE',GO);L_(v,t,'ins','push','HIGH INSULIN','',BLU);L_(v,t,'push','stop','PUSHES HER OVARY','TO MAKE MORE',BLU);L_(v,t,'stop','nxt','THE BUBBLES','STOP HALFWAY',RD)
    elif t<c['stuck']:
        a,f,s,l,pe,no,pl=[c[k] for k in('nxt','fm','stp','line','pearl','noegg','plenty')];rad=herrad(t);pk_=None
        if t>pe-.05:                                      # a wave of pearl runs along the row and back
            back=ss(t,no-.10,no+.12);pk_=np.array([cl((t-pe-.018*a_)/.12)*(1-back) for a_ in _an])
        eg=np.ones(24)
        if t>pl:eg=np.array([1+1.2*max(0,math.sin((t-pl)*9-a_*.5)) for a_ in _an])
        im=cut1(t,rad,egl=eg,pearl=pk_,fr=True)
        if t>l and t<no+.1:                               # gold light runs just under the surface
            u=(t-l)/(pe-l);
            for a_ in range(24):
                i=(D_+a_)%24;g=max(0,1-abs(u*30-a_)/4.)
                if g>0:glow(im,*RPc[i],20,(255,230,150),g)
        if t>pl:
            for i in range(24):
                if eg[i]>1.5:glow(im,*RPc[i],18,(255,214,110),(eg[i]-1)*.55)
        motes(im,t);v,p=look(im,t,[(a,(150,250,1.14)),(f,(150,254,1.16)),(l,(146,266,1.26)),(pe+.2,(142,276,1.36)),(no,(142,282,1.36)),(c['stuck'],(140,270,1.24))])
        if t<l:
            y=lp(-70,124,ss(t,a+.03,a+.16))*(1-0)-260*ss(t,l-.16,l);leaf(v,62,y,'+1','MONTH',1.,-3+2*math.sin(t*6),(150,60,40),94,96)
        L_(v,t,'nxt','fm','NEXT MONTH','',PU);L_(v,t,'fm','line','A FEW MORE','START, AND STOP',RD);L_(v,t,'line','pearl','THEY LINE UP','UNDER THE SURFACE',GO);L_(v,t,'pearl','noegg','LIKE PEARLS','ON A STRING',GO)
        if t>=no:
            bx=card(v,t-no-.02,'SHE HAS','NO EGGS',84)
            if t>pl:cross(v,t-pl-.05,*bx)
            L_(v,t,'plenty','stuck','SHE HAS PLENTY','',GR)
    elif t<c['called']:
        a=c['stuck'];im=shut(t,a);motes(im,t);v,p=look(im,t,[(a,(152,238,1.14)),(c['called'],(160,216,1.36))]);L_(v,t,'stuck','called',"THEY'RE STUCK",'AT THE DOOR',RD)
    elif t<c['so']:
        a=c['called'];im=PA['look1' if blink(t-a+1.9) else ('i0' if t<a+.62 else 'look')].copy();v,p=look(im,t,[(a,(150,232,1.14)),(c['so'],(150,226,1.26))]);L_(v,t,'called','so','POLYCYSTIC OVARY','SYNDROME (PCOS)',PU)
    elif t<c['thy']:
        a=c['so'];im=testsc(t,a);v,p=look(im,t,[(a,(150,240,1.13)),(c['thy'],(140,226,1.36))]);tick(v,226,130,cl((t-c['preg']-.35)/.2),1.2);L_(v,t,'so','preg','SO FIRST','',GR);L_(v,t,'preg','thy','RULE OUT','A PREGNANCY',GR)
    elif t<c['part']:
        a=c['thy'];im=thy(t,a);v,p=look(im,t,[(a,(150,250,1.14)),(c['part'],(160,262,1.30))]);tick(v,60,130,cl((t-a-.62)/.2),1.2);L_(v,t,'thy','part','RULE OUT A','THYROID PROBLEM',GR)
    elif t<c['food']:
        a=c['part'];im=HI['im'][1 if blink(t-a+2.2) else (0 if t<a+.75 else 2)].copy();v,p=look(im,t,[(a,(146,290,1.13)),(c['food'],(148,292,1.22))]);tick(v,222,120,cl((t-a-.80)/.2),1.2);L_(v,t,'part','food','AND TEST','HER PARTNER TOO',GR,286)
    elif t<c['supp']:
        a,b=c['food'],c['move'];im=FOOD.copy();v,p=look(im,t,[(a,(150,240,1.13)),(b,(150,232,1.18)),(c['supp'],(172,226,1.2))]);q=ss(t,b-.04,b+.12)
        if q>0:
            o=(t*46)%300;w=PROM[:,int(o):int(o)+W].copy();f=WA[int(t*8.5)%8];m=f['m'];sh=((X_-215)/50.)**2+((Y_-430)/7.)**2<1;w[sh]=(w[sh]*.55).astype(np.uint8);put(w,f['im'],m,157,284,.8);v2,_=view(w,206,252,1.13);yy,xx=np.mgrid[0:VH,0:VW];x0=lp(290,118,q)+.12*(240-yy);k=xx>x0;v[k]=v2[k];e=np.abs(xx-x0)<3.5;v[e]=(26,14,26);e=np.abs(xx-x0)<1.8;v[e]=(255,246,226)
        L_(v,t,'food','move','FOOD','',GR);L_(v,t,'move','supp','MOVEMENT','',GR)
    elif t<c['noth']:
        a=c['supp'];im=PA['look'].copy();v,p=look(im,t,[(a,(150,226,1.24)),(c['noth'],(146,234,1.42))]);L_(v,t,'supp','noth','SUPPORT','',GR)
    elif t<c['tab']:
        a=c['noth'];im=clip(t,a);v,p=look(im,t,[(a,(150,238,1.14)),(c['tab'],(150,240,1.22))]);L_(v,t,'noth','tab','NOTHING ELSE','IN THE WAY',GR)
    elif t<c['help']:
        a=c['tab'];im=TOP.copy();y=lp(-60,214,min(1,ss(t,a,a+.20)));pill(im,150,y-6*abs(math.sin(max(0,t-a-.2)*14))*math.exp(-max(0,t-a-.2)*7),64);v,p=look(im,t,[(a,(150,240,1.13)),(c['help'],(150,226,1.34))]);L_(v,t,'tab','help','A TABLET CALLED','LETROZOLE',GO)
    elif t<c['doc']:
        a,w=c['help'],c['win'];r=lp(RR[D_],30,ss(t,a+.10,w+.25));im=onebubble(t,r);
        for i in range(10):
            u=(t-a-.05-i*.05)/.5
            if 0<u<1:x0,y0=RPc[D_];an=i*.63;d=46*(1-u);bead(im,x0+math.cos(an)*d,y0+math.sin(an)*d,3.4,TBP)
        v,p=look(im,t,[(a,(160,250,1.2)),(c['doc'],(182,240,1.46))]);L_(v,t,'help','doc','TO HELP','ONE BUBBLE WIN',GR)
    elif t<c['never']:
        a=c['doc'];im=DO['im'][1 if blink(t-a+2.1) else 0].copy();on=np.ones(24);on[D_]=0;r=lp(24,31,ss(t,a,c['never']));bx=URP[D_]+np.array(NP)*r*.2;scr=usscreen(t,on,0.,[(bx[0],bx[1],r,1.)])
        for s in(-1,1):x,y=int(bx[0]+s*r),int(bx[1]);cv2.line(scr,(x-7,y),(x+7,y),(255,220,90),2);cv2.line(scr,(x,y-7),(x,y+7),(255,220,90),2)
        for x in range(int(bx[0]-r),int(bx[0]+r),7):scr[int(bx[1]):int(bx[1])+2,x:x+3]=(255,220,90)
        screen_in(im,scr,DO['c']);v,p=look(im,t,[(a,(176,236,1.12)),(c['never'],(170,238,1.20))]);L_(v,t,'doc','never',"UNDER A DOCTOR'S",'EYE',PU)
    elif t<c['doesnt']:
        a=c['never'];im=TOP.copy();b=ST2;put(im,np.zeros_like(b[...,:3])+np.array([60,26,18],np.uint8),b[...,3]>0,156,163,1.,-12,.6);put(im,b[...,:3],b[...,3]>0,150,154,1.,-12+1.2*math.sin(t*2));pill(im,150,282,44);q=ss(t,a+.42,a+.62)
        if q>0:
            for th,cc in((13,(60,6,16)),(9,(226,34,52)),(3,(255,120,120))):cv2.ellipse(im,(150,288),(74,74),0,0,int(360*q),cc,th);(q>.9) and cv2.line(im,(98,236),(202,340),cc,th)
        v,p=look(im,t,[(a,(150,236,1.13)),(c['doesnt'],(150,238,1.22))]);L_(v,t,'never','doesnt',"NEVER ONCE SHE'S",'PREGNANT',RD)
    else:
        a,b=c['doesnt'],c['need1'];r=lp(28,36,ss(t,a+.3,b+.2));out=t-REL;op=.6*ss(t,REL-.14,REL);im=onebubble(t,r,op,1. if t>REL-.16 else 0.,out,.35+.2*ss(t,b,b+.3))
        if t<b:                                            # all the others are counted once more
            for a_ in range(1,24):
                i=(D_+a_)%24;g=max(0,1-abs((t-a)/(b-a)*26-a_)/3.)
                if g>0:glow(im,*RPc[i],20,(255,226,150),g*.9)
        if out>.9:glow(im,264,150,40,(255,230,150),.9*(1-ss(out,.9,1.5)))
        v,p=look(im,t,[(a,(150,262,1.14)),(b,(156,258,1.2)),(REL+.1,(186,228,1.50)),(REL+.75,(192,214,1.42)),(LOOP,(150,250,1.18))]);R1=REL+.40;n=1 if t>R1 else 0;hs=t-R1
        L_(v,t,'doesnt','need1',"SHE DOESN'T",'NEED 20',GO);L_(v,t,c['need1']+.02,LOOP-.04,'SHE NEEDS ONE','',GR)
    v=cuts(v,t,C,CUT);hud(v,t,n,tt,col,hs);return v
if __name__=='__main__':main('pearlstring',frame,DUR,sys.argv)
