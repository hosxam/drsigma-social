import sys;sys.path.insert(0,'/home/claude/px/vid/corkedtunnel')
from scen import *
from kit import cues
C,DUR=cues('corkedtunnel',dict(five=('five times',0,-.05),so=('so why',0,-.06),spots=('spots go',0,-.05),follow=('follow the',0,-.08),lands=('it lands',0,-.08),wipes=('wipes the',0,-.05),gone=('disappears down',0,-.10),trouble=('the trouble',0,-.08),lower=('lower down',0,-.05),every=('every pore',0,-.08),gland=('with an',0,-.05),teen=('in the',0,-.08),horm=('hormones open',0,-.08),tap=('oil tap',0,-.30),dead=('and dead',0,-.08),out=('which should',0,-.02),stick=('stick together',0,-.06),make=('they make',0,-.06),behind=('behind the',0,-.08),germs=('germs that',0,-.08),move=('move in',0,-.05),wall=('the wall',0,-.06),swells=('it swells',0,-.06),red=('and theres',0,-.05),even=('even a',0,-.02),isnt=('isnt dirt',0,-.02),its=('its the',0,-.05),scrub=('so scrubbing',0,-.08),sore=('makes the',0,-.05),gentle=('gentle washing',0,-.12),twice=('twice a',0,-.05),send=('then send',0,-.08),ret=('a retinoid',0,-.06),bpo=('benzoyl peroxide',0,-.08),gel=('one gel',0,-.08),weeks=('for 12',0,-.10),expect=('expect results',0,-.06),six=('week 6',0,-.0),but=('but no',0,-.08),plan=('or when',0,-.05),she=('she was',0,-.08),blocked=('she was',1,-.06)),tail=1.05)
c=C
def L2(v,t,a,b,s1,s2='',acc=RED,y=None,ptr=None):LB(v,t,a,b,s1,s2,ptr,acc,(366 if s2 else 392) if y is None else y)
def score(t):
    if t<c['every']:return .88
    if t<c['behind']:return .06+.10*ss(t,c['make'],c['behind'])
    if t<c['even']:return .16+.36*ss(t,c['behind'],c['germs'])+.36*ss(t,c['wall'],c['swells']+.5)
    if t<c['gel']:return .88
    return lp(.88,.10,ss(t,c['six'],c['but']-.1))
TEAL=(20,150,138);PURP=(130,80,210)
def pore(t,s=0.,red=0.,b=None,lvl=560,cork_=0.,loose=0.,g=0.,gd=0.,tp=0.,hm=1.,dock=0.,fl=None,foam=None,blk=False,drift=0.,hr=1.,extra=None,nudge=0.,duct=1.,flm=0.):
    im,bb=base(s,b=b);redden(im,bb,red)
    if cork_>=1 and loose<=0:lvl=max(lvl,SY-40*bb['s']+12)
    oil(im,bb,t,lvl,duct,flm)
    if hr:hair(im,bb,t)
    if drift>0:      # loose flat cells ride up and out, as they should
        for i in range(9):
            q=(t*.42+i/9)%1;y=SY+190-250*q;w=bb['w'][int(cl(y,0,FH-1))] if y>SY else 14;x=axis(y)+(w*.55)*math.sin(i*2.4+q*3)+(0 if y>SY else (SY-y)*.7*(1 if i%2 else -.6));
            if i/9<drift:flake(im,x,y,7,3.2,30*math.sin(i+t*2),i)
    germs(im,bb,t,g,gd) if g>0 else None
    if extra:extra(im,bb)
    if cork_>0:cork(im,bb,t,cork_,loose,blk,nudge)
    if tp is not None:tap(im,tp,t)
    hormones(im,t,hm,dock)
    if fl is not None:film(im,bb,t,fl)
    if foam is not None:foamline(im,bb,t,foam)
    return im,bb
def ret_(im,bb,t,q):
    """violet beads go down and work between the flat cells"""
    r=np.random.default_rng(8);top=SY-40*bb['s']
    for i in range(22):
        a,h,o=r.uniform(-1,1),r.uniform(4,58),r.uniform(0,.35);u=cl((q*1.35-o)/.75);y1=top+h;x1=axis(y1)+a*(bb['w'][int(cl(y1,0,FH-1))]+1);y=lp(top-105-50*o,y1,u);x=lp(XC+70*a,x1,ss(u,0,.7))+1.5*math.sin(t*8+i)
        if u>0:ball(im,x,y,4.5,PV)
def bpo_(im,bb,t,q):
    for i in range(24):
        u=cl(q*1.3-i*.035);a=i*1.7;yy_=SY+50+(i*37%24)*5.;y=lp(-10-12*(i%5),yy_,u**.8);x=lp(XC+50*math.sin(a),axis(yy_)+(bb['w'][int(yy_)]-7)*math.sin(a*1.3),u) if y>SY+22 or u<.35 else axis(y)+7*math.sin(a)
        if u>0:ball(im,x+math.sin(t*7+i)*1.5,y,4+(i%3)*.8,PB)
def her(t,z,cy=205,n='front',cx=128,**k):
    im=mirror(t,n,**k);return im
def frame(t):
    if t<c['follow']:      # foam, water, same spots
        w=ss(t,.04,.62);fr=lp(70,372,w);im=mirror(t,o=1. if t>.55 else lp(.05,1.,ss(t,.42,.55)),worry=.55 if t>1 else .3,gaze=(.0,-.06) if t<c['so'] else (0,0))
        if w<1:foamface(im,'front',fr);sheet_(im,fr,t)
        splash(im,t-.03);glare(im)
        for i in range(3):   # a last drop runs off the chin
            q=((t-.6)*.8+i*.33)%1
            if t>.6:drop(im,(95,128,160)[i],lp((292,304,292)[i],420,q*q),2)
        v,p=view(im,*keys(t,[(0,(140,218,1.14)),(.7,(136,212,1.2)),(c['so'],(132,212,1.26)),(c['follow'],(128,216,1.62))]))
        if t<c['so']-.05:tally(v,cl((t-.15)/1.45)*5)
        if c['spots']<t<c['follow']:
            for i,s in enumerate((0,3,6,9)):
                q=t-c['spots']-.07*i
                if q>0:P_=p(*px('front',*SPOTS[s][:2]));ringm(v,*P_,lp(24,12,ss(q,0,.18)))
        L2(v,t,.35,c['so']-.05,'WASHES HER FACE','FIVE TIMES A DAY',BLU);L2(v,t,c['so'],c['follow']-.05,"SO WHY WON'T",'THE SPOTS GO?')
    elif t<c['lands']:
        im=hands_(t,1.,9);v,p=view(im,*keys(t,[(c['follow'],(150,250,1.12)),(c['lands'],(152,290,1.55))]));L2(v,t,c['follow']+.02,c['lands']-.05,'FOLLOW','THE SOAP',BLU);gauge(v,t,score(t))
    elif t<c['gone']:      # it slides over the top
        a=c['lands'];x=lp(-60,390,ss(t,a,c['gone']+.1));im,bb=pore(t,s=.75,red=.75,lvl=SY-60,cork_=1.,g=1.,tp=1.,dock=1.,fl=x,foam=x);v,p=viewT(im,*keys(t,[(a,(128,150,1.7)),(c['gone'],(160,156,1.62))]));gauge(v,t,score(t));L2(v,t,a+.04,c['wipes']-.04,'IT LANDS','ON THE SKIN',BLU);L2(v,t,c['wipes'],c['gone']-.03,'WIPES OIL','OFF THE TOP',GOLD)
    elif t<c['trouble']:
        a=c['gone'];k=(t-a)/(c['trouble']-a);im=drain(t,k*1.05);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['trouble'],(150,250,1.42))]));gauge(v,t,score(t));L2(v,t,a+.04,c['trouble']-.05,'GONE','DOWN THE SINK',BLU)
    elif t<c['every']:     # dive under the cork
        a=c['trouble'];im,bb=pore(t,s=.75,red=.75,lvl=SY-60,cork_=1.,g=1.,tp=1.,dock=1.);v,p=viewT(im,*keys(t,[(a,(140,120,1.9)),(c['lower']-.05,(140,150,1.9)),(c['every'],(142,262,1.75))]));gauge(v,t,score(t));L2(v,t,a+.05,c['every']-.04,'THE TROUBLE IS','LOWER DOWN')
    elif t<c['horm']:      # a healthy pore; her teenage years
        a=c['every'];n=0
        if t<c['teen']:
            im,bb=pore(t,flm=.0,hm=.0,tp=None,drift=1.,lvl=560,duct=0);v,p=viewT(im,*keys(t,[(a,(140,210,1.12)),(c['gland']-.1,(140,330,1.3)),(c['gland']+.4,(196,372,1.75)),(c['teen'],(200,374,1.85))]));L2(v,t,a+.04,c['gland']-.04,'EVERY PORE IS','A NARROW TUNNEL',PURP);L2(v,t,c['gland'],c['teen']-.04,'AN OIL GLAND','AT THE SIDE',GOLD,None,p(GX+4,GY+4))
        else:
            q=t-c['teen'];im,bb=pore(t,hm=1.4,tp=None,drift=1.,duct=0);v,p=viewT(im,*keys(t,[(c['teen'],(262,440,1.9)),(c['horm'],(262,350,1.9))]));L2(v,t,c['teen']+.04,c['horm']-.04,'THE TEENAGE','YEARS',(224,60,150))
        gauge(v,t,score(t))if t<c['teen'] or t>=c['teen'] else 0
    elif t<c['dead']:      # the tap opens
        a=c['horm'];k=ss(t,a+.35,c['tap']+.45);im,bb=pore(t,tp=k,dock=cl((t-a+.05)/.8),hm=1.4,lvl=lp(560,SY+16,ss(t,c['tap']-.05,c['dead']+.1)),duct=1. if t>a+.45 else 0,drift=1.);v,p=viewT(im,*keys(t,[(a,(206,330,1.85)),(c['tap']+.2,(196,330,1.7)),(c['dead'],(160,290,1.25))]));gauge(v,t,score(t));L2(v,t,a+.02,c['dead']-.05,'HORMONES OPEN','THE OIL TAP',(224,60,150))
    elif t<c['behind']:    # flat cells: out, then stuck
        a=c['dead'];k=cl((t-c['stick']+.05)/(c['make']+.35-c['stick']));im,bb=pore(t,s=.0,lvl=SY+12,tp=1.,dock=1.,drift=1.-ss(t,c['stick']-.2,c['stick']+.1),cork_=k);v,p=viewT(im,*keys(t,[(a,(142,220,1.6)),(c['stick'],(140,214,1.85)),(c['make']+.3,(139,204,2.3)),(c['behind'],(139,206,2.35))]))
        gauge(v,t,score(t));L2(v,t,a+.04,c['out']-.03,'DEAD SKIN CELLS','',(180,110,60));L2(v,t,c['out'],c['stick']-.04,'THEY SHOULD','DRIFT OUT',TEAL);L2(v,t,c['stick'],c['make']-.03,'THEY STICK','TOGETHER',(180,110,60));L2(v,t,c['make'],c['behind']-.04,'THEY MAKE','A CORK',RED,None,p(138,200))
    elif t<c['red']:       # pressure
        a=c['behind'];s=.50*ss(t,a,c['germs'])+.14*ss(t,c['germs'],c['wall'])+.36*ss(t,c['swells']-.15,c['swells']+.45);r=.80*ss(t,c['wall']-.1,c['wall']+.8)+.2*ss(t,c['swells'],c['swells']+.4)
        im,bb=pore(t,s=s,red=r,lvl=SY-60,cork_=1.,tp=1.,dock=1.,g=ss(t,c['germs']-.1,c['move']+.9)*1. if t>c['germs']-.1 else 0,nudge=2*math.sin(t*9)*(t>c['swells']))
        v,p=viewT(im,*keys(t,[(a,(139,230,1.9)),(c['germs'],(139,256,1.6)),(c['germs']+.4,(139,206,1.75)),(c['wall']-.1,(139,262,1.8)),(c['wall']+.3,(120,262,1.95)),(c['swells'],(124,262,1.9)),(c['red'],(140,214,1.2))]));gauge(v,t,score(t));L2(v,t,a+.04,c['germs']-.04,'BEHIND THE CORK','OIL PILES UP',GOLD);L2(v,t,c['germs'],c['move']-.03,'GERMS FROM','NORMAL SKIN',TEAL);L2(v,t,c['move'],c['wall']-.03,'MOVE IN','AND FEED ON IT',TEAL);L2(v,t,c['wall'],c['swells']-.03,'THE WALL','GETS IRRITATED');L2(v,t,c['swells'],c['red']-.03,'IT SWELLS')
    elif t<c['even']:      # from outside
        q=t-c['red'];a=face('cheek',o=1.,worry=.6,amt=.9,grow=(0,round(.35+.9*ss(q,0,.45),1)),only=(0,2));im=ROOM.copy();m=F['cheek']['m'];im[m]=a[m];X0=px('cheek',*SPOTS[0][:2]);v,p=view(im,*keys(t,[(c['red'],(130,240,1.3)),(c['even'],(108,262,1.75))]));gauge(v,t,score(t));P_=p(*X0);ringm(v,*P_,34+2*math.sin(t*8)) if q>.25 else 0;L2(v,t,c['red']+.03,c['even']-.03,'YOUR RED SPOT','',RED)
    elif t<c['scrub']:     # blackhead
        a=c['even'];b_=B['b'];k=ss(t,c['its']-.05,c['its']+.4);im,bb=pore(t,b=b_,lvl=SY-60,cork_=1.,blk=True,tp=1.,dock=1.);v,p=viewT(im,*keys(t,[(a,(139,176,1.5)),(c['isnt'],(139,176,2.0)),(c['its'],(139,184,2.1)),(c['scrub'],(139,190,2.35))]));gauge(v,t,score(t));tp_=p(139,163)
        L2(v,t,a+.05,c['isnt']-.02,'A BLACKHEAD','',(60,40,40),None,tp_)
        if c['isnt']-.15<t<c['its']-.02:x=card(v,t-c['isnt']+.15,'IS IT','DIRT?',300);cross(v,t-c['isnt']-.12,*x)
        L2(v,t,c['its'],c['scrub']-.04,"IT'S THE CORK",'',RED,None,tp_)
    elif t<c['gentle']:    # scrubbing
        a=c['scrub'];im=scrub(t,.45+.55*ss(t,a,c['sore']+.3));v,p=view(im,*keys(t,[(a,(146,258,1.35)),(c['gentle'],(146,268,1.6))]));gauge(v,t,score(t))
        if t<c['sore']-.03:x=card(v,t-a-.02,'SCRUB','HARDER?',352);cross(v,t-a-.55,*x)
        L2(v,t,c['sore'],c['gentle']-.04,'ONLY MAKES','THE SKIN SORE')
    elif t<c['send']:
        a=c['gentle'];im=hands_(t,.8,3.4);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['send'],(150,268,1.22))]));gauge(v,t,score(t));sunmoon(v,t,c['twice']-.25);L2(v,t,a+.03,c['send']-.04,'GENTLE WASHING','TWICE A DAY',TEAL)
    elif t<c['gel']:       # down the tunnel
        a=c['send'];q=t-c['ret'];q2=t-c['bpo'];lo=ss(t,c['ret']+.45,c['bpo']+.65);s=.75-.55*ss(t,c['bpo']+.9,c['gel']+.1);r=.75*(1-.8*ss(t,c['bpo']+1.,c['gel']))
        def ex(im,bb):
            if t>c['bpo']-.05:bpo_(im,bb,t,(t-c['bpo']+.05)/1.0)
        im,bb=pore(t,s=s,red=r,lvl=lp(SY-60,SY+60,ss(t,c['bpo']+.4,c['gel'])),cork_=1.,loose=lo,g=1.,gd=ss(t,c['bpo']+.55,c['gel']-.1),tp=1.,dock=1.,extra=ex)
        if t<c['bpo']+.3:ret_(im,bb,t,(t-c['ret']+.25)/.95) if t>c['ret']-.25 else 0
        gelfilm(im,bb,t,ss(t,a+.1,a+.9))
        v,p=viewT(im,*keys(t,[(a,(140,120,1.35)),(c['ret'],(139,160,1.75)),(c['ret']+.6,(139,176,2.2)),(c['bpo']-.05,(139,180,2.1)),(c['bpo']+.5,(139,248,1.6)),(c['gel'],(139,246,1.5))]));L2(v,t,a+.04,c['ret']-.05,'SEND SOMETHING','DOWN THE TUNNEL',PURP);L2(v,t,c['ret'],c['bpo']-.05,'A RETINOID','LOOSENS THE CORK',PURP);L2(v,t,c['bpo'],c['gel']-.05,'BENZOYL PEROXIDE','KILLS THE GERMS',CY)
        tag2(v,t,c['ret'],c['bpo']-.05)
    elif t<c['but']:       # one gel, twelve weeks
        a=c['gel'];wk=0 if t<c['weeks'] else (lp(0,5,cl((t-c['weeks']-.2)/(c['six']-c['weeks']-.25))) if t<c['six'] else lp(6,12.01,cl((t-c['six'])/(c['but']-.15-c['six']))));wk=int(wk+1e-6);am=lp(1.,.12,cl((wk-5)/7)) if wk>5 else 1.
        im=mirror(t,o=blink(t),worry=round(lp(.4,0,cl((wk-5)/5)),1) if wk>5 else .4,smile=round(lp(0,.7,cl((wk-5)/6)),1) if wk>5 else 0.,amt=am,nk=.62,bg=NIGHT);v,p=view(im,*keys(t,[(a,(128,236,1.24)),(c['weeks'],(128,240,1.24)),(c['weeks']+.4,(128,266,1.24))]))
        x=lp(330,222,ss(t,a,a+.28))+lp(0,170,ss(t,c['weeks']-.05,c['weeks']+.25));TQ_=(x,300+3*math.sin(t*3))
        if a+.45<t<c['weeks']+.3:
            for i,(gx,gy,gr) in enumerate(((.0405,.7235,8),(-.0560,.7260,7),(-.0130,.6720,7),(-.0230,.8060,7))):gelblob(v,*p(*px('front',gx,gy)),gr*ss(t,a+.45+.1*i,a+.6+.1*i)*(1-ss(t,c['weeks'],c['weeks']+.3)))
        stick(v,TU['gel'],*TQ_,.95,-24) if x<340 else 0;gauge(v,t,score(t));calendar(v,t,wk,19,286,ss(t,c['weeks'],c['weeks']+.25));L2(v,t,a+.03,c['weeks']-.03,'ONE GEL','EVERY EVENING',PURP);L2(v,t,c['expect'],c['but']-.04,'EXPECT RESULTS','FROM WEEK 6',TEAL,62)
    elif t<c['she']:       # not in pregnancy
        a=c['but'];im=preg(t,t-a,t-c['plan']);stick(im,TU['ret'],212,lp(-120,266,ss(t,a+.02,a+.3)),.95,8);v,p=view(im,150,258,1.11);ban(v,*p(212,258),78,t-a-.42);L2(v,t,a+.05,c['plan']-.04,'NO RETINOID','IN PREGNANCY');L2(v,t,c['plan'],c['she']-.04,'OR WHEN','PLANNING ONE')
    else:                  # her, then lather again
        a=c['she'];b1=c['blocked'];e=b1+.72;f_=ss(t,e,DUR-.12)
        if b1<=t<e:
            im,bb=pore(t,s=.75,red=.75,lvl=SY-60,cork_=1.,g=1.,tp=1.,dock=1.);v,p=viewT(im,*keys(t,[(b1,(139,200,1.5)),(e,(139,206,1.9))]));gauge(v,t,.88);L2(v,t,b1+.02,e-.02,'SHE WAS','BLOCKED',RED)
        else:
            im=mirror(t,o=blink(t) if t<e else lp(1.,.05,ss(t,e+.5,e+.65)),worry=.1 if t<e else .3,smile=.2 if t<e else 0.);
            if t>=e:foamface(im,'front',lp(380,60,f_))
            glare(im);v,p=view(im,*(keys(t,[(a,(130,214,1.34)),(b1,(130,214,1.46))]) if t<e else keys(t,[(e,(140,218,1.2)),(DUR,(140,218,1.14))])));L2(v,t,a+.03,b1-.04,'SHE WAS','NEVER DIRTY',TEAL)
    return cuts(v,t,C,['follow','lands','gone','trouble','every','teen','horm','red','even','scrub','gentle','send','gel','but','she','blocked',c['blocked']+.72])
NIGHT=night(ROOM,.8);moon(NIGHT)
def sunmoon(v,t,t0):
    for i,(x,n) in enumerate(((66,'AM'),(204,'PM'))):
        k=ss(t,t0+.28*i,t0+.28*i+.16)
        if k<=0:continue
        R=int(27*k);y=98;cv2.circle(v,(x+3,y+4),R+3,(10,8,20),-1);cv2.circle(v,(x,y),R+3,INK,-1);cv2.circle(v,(x,y),R,((110,186,236),(26,32,92))[i],-1)
        if k>.95:
            if i==0:
                for j in range(8):q=j*math.pi/4+t*.8;cv2.line(v,(int(x+14*math.cos(q)),int(y+14*math.sin(q))),(int(x+20*math.cos(q)),int(y+20*math.sin(q))),(255,226,90),3)
                cv2.circle(v,(x,y),11,(255,206,50),-1);cv2.circle(v,(x-3,y-3),4,(255,246,190),-1)
            else:cv2.circle(v,(x-2,y),15,(255,240,186),-1);cv2.circle(v,(x+6,y-5),13,(26,32,92),-1);v[y-12:y-10,x+12:x+14]=255;v[y+9:y+11,x+15:x+17]=255
def gelfilm(im,bb,t,k):
    """clear gel spread over the bump"""
    if k<=0:return
    a,b=SY-60,SY+16;d=yy[a:b]-bb['sf'][None];xs=xx[a:b];hgt=9+3*np.sin(xs/12.+t*2);z=(d<0)&(d>-hgt)&(xs<320*k-10);q=im[a:b];w=rp(np.clip(.55+.3*np.sin(xs/9.+t*2)+.03*(-d),0,.99),hx('8a7ad0 b0a4ea d2ccfa eeeaff ffffff'));q[z]=dc(q[z]*.25+w[z]*.75);e=(np.abs(d+hgt)<.9)&(xs<320*k-10);q[e]=(255,255,255)
def tag2(v,t,a,b):pass
if __name__=='__main__':main('corkedtunnel',frame,DUR,sys.argv)
