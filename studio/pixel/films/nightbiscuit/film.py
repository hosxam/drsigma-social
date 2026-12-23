"""It's two in the morning and a biscuit has just fixed his pain: a duodenal ulcer."""
import sys;sys.path[:0]=['/home/claude/px/vid/nightbiscuit','/home/claude/px']
from scen import *
C,DUR=cues('nightbiscuit',dict(bis=('and a biscuit',0,-.05),what=('what kind',0,-.08),follow=('follow the',0,-.08),past=('just past',0,-.05),bend=('a bend',0,-.06),duo=('the duodenum',0,-.06),wall=('and in',0,-.06),hole=('a small',0,-.05),acid=('acid from',0,-.10),lands=('lands',0,0),eats=('when he',0,-.08),soak=('the food',1,-.06),rest=('the sore',0,-.05),two=('two or',0,-.08),gone=('the food',2,-.05),isnt=('the acid',1,-.05),drip=('drip',0,0),drip2=('drip',1,0),awake=('and hes',0,-.08),
 most=('most would',0,-.10),ulcer=('ulcer',0,0),but=('but in',0,-.08),eating=('eating',0,-.05),clue=('its a',0,-.10),half=('only about',0,.16),cant=('and a biscuit',1,-.08),find=('so find',0,-.06),germ=('usually',0,-.08),pain=('or a',0,-.08),test=('test for',0,-.09),kill=('and kill',0,-.08),stop=('stop the',0,-.09),turn=('then turn',0,-.10),weeks=('for weeks',0,-.03),heal=('and let',0,-.05),black=('black',0,-.10),hosp=('hospital',0,-.10),end=('two in',1,-.10),sleep=('hes asleep',0,-.05),nob=('and nobody',0,-.06)),tail=1.05)
c=C
HIT1=[c['acid']+.45,c['lands']+.10,c['lands']+.48,c['lands']+.80]
HIT2=[c['soak']+.55+i*.42 for i in range(7)]
HIT3=[c['isnt']+.35,c['drip']+.06,c['drip2']+.06,c['awake']+.0]
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.03,s1,s2,ptr,acc,y)
def load_(t):
    """acid on the sore spot, 0..1, one continuous score"""
    k=[(0,.2),(c['acid']+.3,.20),(c['lands']+.1,.55),(c['lands']+.8,.95),(c['soak'],.95),(c['rest']+.3,.12),(c['two'],.08),(c['gone'],.12),(c['isnt']+.35,.35),(c['drip']+.1,.62),(c['drip2']+.1,.85),(c['awake']+.1,1.),(c['cant'],.15),(c['find'],.60),(c['germ'],.8),(c['turn'],.92),(c['weeks'],.35),(c['heal'],.04),(99,.0)]
    return keys(t,[(a,(b,)) for a,b in k])[0]
def redge(v,t,k=1.):
    if int(t*5)%2==0 and k>.5:edge(v,(224,40,40))
def frame(t):
    t=float(t)
    if t<c['what']:                                  # ------------ a bite in the dark
        s=.20;q=t-s;m=ss(t,c['bis']+.15,2.5);im=kitchen(t)
        if t<s:mo,ch,sd=lp(.95,.75,t/s),0,0
        else:mo=.75*(1-ss(t,s,s+.07));ch,sd=chew(t) if t>s+.35 else (0,0)
        o=lp(0.,.92,ss(t,c['bis']+.35,2.3))*(blink(t) if t>2.6 else 1);im=person(im,t,6,mouth=mo,chew=ch*.8,side=sd*.8,open=(round(o,1),)*2,worry=round(1-m,1),brow=(round(-.5*(1-m),1),)*2,smile=round(2.6*m,1) if t>.7 else 0,gaze=(0,0))
        hxy=(170,287) if t<s else (lp(170,212,ss(q,.05,.55))+1.5*math.sin(t*2),lp(287,352,ss(q,.05,.55))+2*math.sin(t*1.7));hand(im,0 if t<s else 1,*hxy);burst(im,156,258,q,34,2,130)
        dx,dy=shake(q,6);v,p=view(im,*keys(t,[(0,(124+dx,226+dy,1.24)),(s,(126+dx,228+dy,1.30)),(1.1,(124+dx,224+dy,1.18)),(c['what'],(136,216,1.30))]))
        if t<1.7:redge(v,t)
        lb(v,t,.04,c['bis'],'2 IN THE MORNING','',None,BLU);lb(v,t,c['bis'],c['what'],'A BISCUIT','FIXED HIS PAIN',None,GOLD)
    elif t<c['follow']:                              # ------------ what wound wants feeding
        a=c['what'];q=(t-a)/(c['follow']-a);im=section(t,8,(),0,0,196,.75*(1-.6*q));r=np.random.default_rng(5)
        for i in range(26):
            u=((t-a)*1.5-r.uniform(0,1.4))/.5
            if u>0:u1=min(1,u);x=UX+r.normal(0,11);crumb(im,i+int(8*u1),x+20*(1-u1),lp(110,UY+15-r.uniform(0,22)*q,u1**2),r.uniform(7,14))
        v,p=view(im,*keys(t,[(a,(140,196,2.0)),(c['follow'],(140,204,2.7))]));lb(v,t,a+.02,c['follow'],'WHAT WOUND','WANTS TO BE FED?')
    elif t<c['duo']:                                 # ------------ down with the food
        a=c['follow'];u=keys(t,[(a,(.0,)),(a+.5,(.18,)),(c['past'],(.55,)),(c['bend']-.1,(UBEND*.93,)),(c['duo'],(UBEND,))])[0];x,y=road(u);im=GW.copy();halo(im,x,y,34,(255,214,130),.7);crumb(im,int(t*7),x,y,22);z=keys(t,[(a,(1.25,)),(c['past'],(1.45,)),(c['bend'],(2.1,)),(c['duo'],(2.6,))])[0];v,p=viewL(im,lp(240,x,.8),y+lp(30,8,ss(t,a,c['duo'])),z)
        lb(v,t,a+.04,c['past'],'FOLLOW','THE FOOD DOWN',None,GOLD);lb(v,t,c['past'],c['duo'],'JUST PAST','THE STOMACH',None,GOLD)
    elif t<c['hole']-.10:                            # ------------ the duodenum
        a=c['duo'];im=GN.copy();g=.5+.5*math.sin(t*8);k=~DUO&(BM<.55*ss(t,a,a+.3));im[k]=(im[k]*.45).astype(np.uint8);e=(dil(DUO,5)&~DUO);im[e]=(255,int(200+40*g),120);u=((t-a)*.9)%1
        for j in range(5):d=(u+j/5)%1;i=81+d*7;ii=int(i);f=i-ii;q=RN[min(ii,len(RN)-1)]*(1-f)+RN[min(ii+1,len(RN)-1)]*f;crumb(im,j+int(t*5),q[0],q[1],13)
        w=ss(t,c['wall']-.05,c['wall']+.1)
        if w>0:sore(im,UB[0],UB[1]+4,t,.7*w)
        v,p=view(im,*keys(t,[(a,(130,262,1.25)),(c['wall'],(112,280,1.45)),(c['hole']-.1,(UB[0],UB[1]+10,3.0))]));lb(v,t,a+.02,c['wall'],'THE DUODENUM','FIRST BEND',p(38,300),BLU);lb(v,t,c['wall'],c['hole']-.1,'IN ITS WALL','')
    elif t<c['eats']:                                # ------------ the hole ; acid lands on it
        a=c['hole'];im=section(t,8,HIT1 if t>c['acid']-.3 else (),0,0,192,load_(t));v,p=view(im,*keys(t,[(a-.1,(150,190,1.45)),(a+.4,(142,206,2.15)),(c['acid']-.1,(142,206,2.2)),(c['acid']+.35,(172,196,1.62)),(c['eats'],(158,200,1.75))]));acidgauge(v,t,c['acid'],load_(t))
        lb(v,t,a-.02,c['acid'],'A SMALL','RAW HOLE',p(UX,UY+10));lb(v,t,c['acid'],c['eats'],'STOMACH ACID','LANDS ON IT',None,LIME);redge(v,t,load_(t))
    elif t<c['soak']:                                # ------------ he eats
        a=c['eats'];im=kitchen(t);b=a+.36;ch,sd=chew(t) if t>b+.1 else (0,0);im=person(im,t,6,mouth=(.7 if t<b-.05 else 0),chew=ch*.8,side=sd*.8,open=(.8,.8),smile=1.6 if t>b else 0);u=ss(t,a,b-.04);w=ss(t,b,b+.3);hand(im,1 if t<b else 2,lp(lp(214,178,u),206,w),lp(lp(340,300,u),344,w));burst(im,156,258,t-b,22,7,110);v,p=view(im,*keys(t,[(a,(150,232,1.35)),(c['soak'],(150,240,1.55))]));acidgauge(v,t,a-1,load_(t));lb(v,t,a+.03,c['soak'],'WHEN HE EATS','',None,GRN)
    elif t<c['awake']:                               # ------------ food soaks the acid ; hours pass ; food goes ; drip
        a=c['soak'];fd=ss(t,a-.1,a+.75);go=cl((t-c['two']-.15)/(c['isnt']-c['two']-.25)) if t>c['two'] else 0;im=section(t,8,HIT2 if t<c['two'] else HIT3 if t>c['isnt']-.3 else (),fd,go,194,load_(t),ss(t,a+.6,c['rest']+.6)*(1-go));v,p=view(im,*keys(t,[(a,(170,196,1.5)),(c['rest'],(146,196,1.95)),(c['two'],(144,206,1.7)),(c['gone'],(128,226,1.22)),(c['isnt'],(150,206,1.5)),(c['awake'],(146,204,2.1))]));acidgauge(v,t,a-1,load_(t))
        if t>c['two']:h=11+3*ss(t,c['two']+.1,c['gone']+.4);flipclock(v,222,112,28,h,t,c['two']+.02)
        lb(v,t,a+.02,c['rest'],'FOOD SOAKS UP','THE ACID',None,GOLD);lb(v,t,c['rest'],c['two'],'THE SORE SPOT','GETS A REST',None,GRN);lb(v,t,c['two'],c['gone'],'2 OR 3 HOURS','LATER',None,BLU);lb(v,t,c['gone'],c['isnt'],'THE FOOD','IS GONE',None,GOLD);lb(v,t,c['isnt'],c['drip']-.02,"THE ACID ISN'T",'',None,LIME);lb(v,t,c['drip']-.02,c['awake'],'DRIP. DRIP.','',None,LIME)
        if t>c['drip']:redge(v,t)
    elif t<c['most']:                                # ------------ awake
        a=c['awake'];w=ss(t,a+.10,a+.18);im=bed(t,1-w,w,w);dx,dy=shake(t-a-.12,5);v,p=viewL(im,*keys(t,[(a,(318+dx,176+dy,1.55)),(c['most'],(318+dx,176+dy,1.85))]));lb(v,t,a+.12,c['most'],"AND HE'S AWAKE",'')
        if t>a+.15:redge(v,t)
    elif t<c['but']:                                 # ------------ the tempting answer
        a=c['most'];im=GN.copy();k=~GL['near']['sto']['m']&(BM<.5);im[k]=(im[k]*.5).astype(np.uint8);xs,ys=RN[52];sore(im,xs-36,ys+4,t,.8,1.6);v,p=view(im,*keys(t,[(a,(190,250,1.15)),(c['but'],(210,250,1.4))]));B=card(v,t-c['ulcer']+.55,'STOMACH','ULCER',300);lb(v,t,a+.03,c['ulcer']-.5,'MOST WOULD SAY','',None,BLU);cross(v,t-c['but']+.30,*B) if t>c['but']-.32 else None
    elif t<c['clue']:                                # ------------ in the stomach food makes it worse
        a=c['but'];im=stomfood(t,a+.1);v,p=view(im,*keys(t,[(a,(160,200,1.16)),(c['eating'],(156,204,1.3)),(c['clue'],(146,204,1.6))]));lb(v,t,a+.02,c['eating'],'IN THE STOMACH','');lb(v,t,c['eating'],c['clue'],'EATING OFTEN','MAKES IT WORSE',None,RED)
        if t>c['eating']+.4:redge(v,t)
    elif t<c['cant']:                                # ------------ only about half
        a=c['clue'];h=c['half'];im=twomen(t,a,h);v=im;lb(v,t,a+.05,h-.05,'A GOOD CLUE','NOT PROOF',None,GOLD);lb(v,t,h,c['cant'],'ONLY ABOUT HALF','FOLLOW THE SCRIPT',None,GOLD)
    elif t<c['germ']:                                # ------------ a biscuit can't close a hole
        a=c['cant'];go=cl((t-a-.45)/1.0);im=section(t,8,[c['find']+.25,c['find']+.75] if t>c['find']-.4 else (),ss(t,a-.35,a+.30),go,194,load_(t));v,p=view(im,*keys(t,[(a,(152,196,1.7)),(c['find'],(144,204,2.0)),(c['germ'],(140,208,2.7))]));acidgauge(v,t,a-1,load_(t));lb(v,t,a+.03,c['find'],"A BISCUIT CAN'T",'CLOSE A HOLE',p(UX,UY+12) if t>a+.9 else None,GOLD);lb(v,t,c['find'],c['germ'],'FIND OUT','WHAT MADE IT',None,BLU)
        if t>c['find']:
            x,y=p(UX,UY+8);r=int(lp(120,58,ss(t,c['find'],c['find']+.4))+3*math.sin(t*8));cv2.circle(v,(x,y),r+1,(16,14,24),4);cv2.circle(v,(x,y),r,(255,226,110),2)
    elif t<c['pain']:                                # ------------ the germ
        a=c['germ'];im=germs(t);v,p=view(im,*keys(t,[(a,(150,170,1.2)),(c['pain'],(150,140,1.55))]));lb(v,t,a+.03,c['pain'],"USUALLY IT'S",'A GERM',None,VIO)
        if t>a+.95:tag(v,VW/2,34,'H. PYLORI',(236,170,255))
    elif t<c['test']:                                # ------------ or a painkiller
        a=c['pain'];im=boxshot(t,a);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['test'],(150,226,1.24))]));lb(v,t,a+.03,c['test'],'OR A PAINKILLER','LIKE IBUPROFEN',None,GOLD)
    elif t<c['kill']:                                # ------------ test
        a=c['test'];im=breathbag(t,ss(t,a+.02,a+.75));v,p=view(im,*keys(t,[(a,(146,268,1.2)),(c['kill'],(142,276,1.32))]));lb(v,t,a+.02,c['kill'],'TEST FOR','THE GERM',None,BLU,34)
    elif t<c['stop']:                                # ------------ kill
        a=c['kill'];im=germs(t,a+.12);v,p=view(im,*keys(t,[(a,(150,142,1.45)),(c['stop'],(150,150,1.3))]));flash(v,t-a-.12);lb(v,t,a+.01,c['stop'],'AND KILL IT','',None,GRN)
    elif t<c['turn']:                                # ------------ stop
        a=c['stop'];im=boxshot(t,a-2);dx,dy=shake(t-a-.15,6);v,p=view(im,150+dx,236+dy,1.16);x0,y0=p(40,120);x1,y1=p(262,262);cross(v,t-a-.12,x0,y0,x1-x0,y1-y0);lb(v,t,a+.02,c['turn'],'STOP THE TABLET','')
    elif t<c['black']:                               # ------------ acid down, for weeks, heals
        a=c['turn'];cl_=ss(t,a+.15,c['weeks']+.35);st=8*(1-ss(t,c['heal']-.25,c['black']-.35));im=section(t,st,[a+.25,a+.62],0,0,lp(194,214,cl_),load_(t));tap(im,t,cl_);v,p=view(im,*keys(t,[(a,(196,176,1.28)),(c['weeks'],(192,180,1.3)),(c['heal']+.15,(146,196,1.7)),(c['black'],(142,204,2.0))]));acidgauge(v,t,a-1,load_(t));w=int(cl(1+(t-c['weeks'])/(c['heal']+.2-c['weeks'])*3.4,1,4));weekchip(v,t,c['weeks']-.1,w) if t<c['heal']+.6 else None
        lb(v,t,a+.03,c['weeks']-.03,'TURN THE ACID','DOWN',None,LIME);lb(v,t,c['weeks']-.03,c['heal'],'FOR WEEKS','',None,BLU);lb(v,t,c['heal'],c['black'],'LET IT HEAL','',p(UX,UY+4),GRN)
    elif t<c['hosp']:                                # ------------ black stools
        a=c['black'];im=loo(t);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['hosp'],(150,250,1.5))]));lb(v,t,a+.02,c['hosp'],'BLACK STOOLS?','',None,RED);redge(v,t)
    elif t<c['end']:                                 # ------------ hospital now
        a=c['hosp'];im=hosp(t);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['end'],(150,244,1.3))]));lb(v,t,a+.02,c['end'],'HOSPITAL, NOW','',None,RED)
    else:                                            # ------------ asleep ; the biscuits
        a=c['end'];im=bed(t,1.);v,p=viewL(im,*keys(t,[(a,(90,200,1.42)),(a+.30,(94,200,1.42)),(c['sleep']+.1,(318,176,1.42)),(c['nob']-.05,(318,180,1.46)),(c['nob']+.75,(92,212,1.45)),(DUR,(78,210,1.55))]));lb(v,t,a+.02,c['sleep'],'2 IN THE MORNING','',None,BLU);lb(v,t,c['sleep'],c['nob'],"HE'S ASLEEP",'',None,GRN);lb(v,t,c['nob'],DUR-.15,'NOBODY TOUCHED','THE BISCUITS',None,GOLD)
    return cuts(v,t,C,['what','follow','duo',c['hole']-.10,'eats','soak','awake','most','but','clue','cant','germ','pain','test','kill','stop','turn','black','hosp','end'])
# two glass men side by side; ten small ulcers above count the half
_s=cv2.resize(GW[:900,75:405],(165,450),interpolation=0);HALF=[None,None]
def twomen(t,a,h):
    v=np.zeros((VH,VW,3),np.uint8);u=ss(t,h+.35,h+.75)
    for i in range(2):
        z=_s.copy();x0=(240-240)*.5;f=(t-a-.10-.12*i)/1.25;good=i==0;x,y=(UW[0]-75)*.5,UW[1]*.5
        cm=u if good else 0;sore(z,x,y,t,.9 if not good else .9*(1-u),.9,1. if good and u>.5 else 0)
        if 0<f<1.08:rx,ry=road(min(1,f)*UBEND);halo(z,(rx-75)*.5,ry*.5,18,(255,214,130),.7);crumb(z,int(t*8),(rx-75)*.5,ry*.5,13)
        s=z[-0+0:,15:150];b=2*math.sin(t*2+i);y0=int(-14+b);n=min(450+y0,VH);v[:n,i*135:(i+1)*135]=s[-y0:-y0+n] if y0<0 else s[:n];v[n:,i*135:(i+1)*135]=s[::-1][:VH-n]
        if u>.3:
            cx,cy=i*135+int(x-15)+0,y0+int(y)-56;k=min(1,(u-.3)/.4)
            if good:p=np.array([(cx-13*k,cy),(cx-3*k,cy+10*k),(cx+15*k,cy-13*k)],np.int32);cv2.polylines(v,[p],False,(6,40,30),9);cv2.polylines(v,[p],False,(80,236,160),5)
            else:
                txt(v,(cx,cy),'?',VT(48),(255,196,80),'mm',(40,14,8))
    v[:,133:137]=(8,10,20);v[:,135]=(120,200,200)
    y=int(lp(-60,26,ss(t,h-.1,h+.1)))
    if y>0:
        v[y+3:y+45,17:259]=(4,6,10);v[y-1:y+43,13:257]=(130,150,150);v[y:y+42,14:256]=(10,24,28)
        for i in range(10):
            on=t>h+.12+i*.05;cx=31+i*23+(4 if i>4 else -3);g=i<5;col=((90,232,160) if g else (236,160,60)) if on else (40,56,60);cv2.circle(v,(cx,y+21),9,(4,8,12),-1);cv2.circle(v,(cx,y+21),8,col,-1);cv2.circle(v,(cx-2,y+18),2,tuple(min(255,q+60) for q in col),-1)
    return v
if __name__=='__main__':main('nightbiscuit',frame,DUR,sys.argv)
