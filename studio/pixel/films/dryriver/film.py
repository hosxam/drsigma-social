import sys;sys.path.insert(0,'/home/claude/px/vid/dryriver')
from parts import *
C,DUR=cues('dryriver',dict(aug=('in august',0,-.10),now=('now theres',0,-.10),dark=('dark urine',0,-.06),test=('and a kidney',0,-.02),dbl=('doubled',0,-.10),ruin=('are his',0,-.10),walk=('walk upstream',0,-.10),filt=('a kidney',1,-.10),need=('and a filter',0,-.04),lost=('hes lost',0,-.10),what=('what reaches',0,-.10),so=('so the',0,-.10),good=('what a',0,-.05),holds=('it holds',0,-.10),water=('and the water',0,.0),lets=('it lets',0,-.10),waste=('and the waste',0,-.10),piles=('piles up',0,-.08),paper=('on paper',0,-.10),but=('but nothing',0,-.06),yet=('not yet',0,-.08),ask=('ask three',0,-.10),q1=('is it',0,-.06),q2=('is it',1,-.06),q3=('is it',2,-.06),blk=('blocked means',0,.06),pro=('or a',0,.02),scan=('scan and',0,-.12),open=('open the',0,-.06),burn=('burned means',0,-.10),inj=('are injured',0,-.06),he=('and hes',0,.0),give=('so give',0,-.10),stop=('and stop',0,.02),ibu=('like ibuprofen',0,-.02),early=('do it',0,-.10),long=('starve a',0,-.10),burns=('and it burns',0,-.02),morn=('by morning',0,-.10),jug=('the jug',0,-.08),pale=('pale',0,-.05),fine=('the filter',0,-.10),wait=('it was',0,-.08),riv=('river',1,-.05)),tail=1.05)
c=C;PJ=.70                         # the jug empties again: loop
E0=DUR-PJ
def cam(im,t,ks):x,y,z=keys(t,ks);return vw(im,x,y,z)
def sp(v,q,a=5):dx,dy=shake(q,a);return np.roll(np.roll(v,int(dx),1),int(dy),0) if 0<=q<.4 else v
RK=[(0,0),(c['walk'],.95),(c['lost'],.95),(c['what'],.20),(c['so'],.10),(c['give'],.10),(c['stop'],.55),(c['ibu'],.42),(c['ibu']+.5,.62),(c['long'],.75),(c['long']+.01,.10),(c['burns']+.5,.04),(c['morn'],.8),(c['fine'],.95),(DUR,1.)]
WK=[(0,.1),(c['lost'],.12),(c['so'],.2),(c['waste'],.42),(c['paper'],.92),(c['give'],.92),(c['long'],.62),(c['long']+.01,.92),(c['burns']+.5,1.),(c['morn'],.4),(c['wait'],.12),(DUR,.1)]
def lev(K,t):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def hud(v,t):
    if t<c['walk']+.1 or t>=E0:return
    q=ss(t,c['walk']+.1,c['walk']+.3);y=int(lp(-30,22,q))
    for i,(n,K,p) in enumerate((('RIVER',RK,((10,60,76),(40,176,190),(170,240,236))),('WASTE',WK,((66,54,6),(206,184,44),(250,240,150))))):
        x=8+i*129;w=125;a=lev(K,t);y0=max(0,y);y1=max(0,y+26)
        if y1<=y0:continue
        v[y0:y1,x:x+w]=(12,10,20);v[y0,x:x+w]=v[y1-1,x:x+w]=(96,86,104)
        if y<4:continue
        txt(v,(x+6,y+12),n,VT(32),(244,238,222),'lm');bx=x+74;bw=46
        v[y+7:y+20,bx-1:bx+bw+1]=(46,40,58)
        for s in range(8):
            if a*8>s+.15:xx=bx+1+int(s*bw/8);v[y+8:y+19,xx:xx+4]=p[1];v[y+8:y+10,xx:xx+4]=p[2]
def lb(v,t,a,b,s1,s2='',ptr=None,acc=BLU,y=366):LB(v,t,a,b,s1,s2,ptr,acc,y)
def room(o,t,k=0):return o['front' if k==0 else 'mid'][int((.5+.5*math.sin(t*2.1))*2.99)][1 if (t%2.4)>2.28 else 0].copy()
def motes(im,t):
    for j in range(26):x=(20+j*47%190+14*math.sin(t*.7+j))%300;y=(j*73%330+t*9)%340;im[int(y),int(x)]=(255,252,226)
    return im
def slip(t,t0=None):
    im=dc(cv2.GaussianBlur(ROOM0['front'][0][0],(0,0),5)*.62);q=t-(t0 or c['test']);y0=int(lp(-330,48 if t0 is None else 94,1-(1-cl(q/.22))**3));a=np.full((300,210,3),(248,242,224),np.uint8);a[N1[:300,:210]>1.2]=(238,230,208);a[:46]=(34,112,128);txt(a,(105,24),'KIDNEY TEST',VT(32),(255,250,236),'mm')
    for i in range(4):cv2.line(a,(26,96+i*42),(190,96+i*42),(208,200,184),1)
    k=ss(t,c['test']+.15,c['test']+.45) if t<c['ruin'] else 1;k2=1+ss(t,c['dbl']-.35,c['dbl']+.12)
    for x,h,cl_ in((44,75,(52,140,150)),(122,75*k2,(206,52,56) if k2>1.05 else (52,140,150))):
        hh=int(h*k);a[236-hh:236,x:x+48]=(24,18,30);a[238-hh:236,x+2:x+46]=cl_;a[238-hh:236,x+5:x+10]=dc(np.array(cl_)*1.35+20)
    a[236:238,24:192]=(24,18,30);txt(a,(68,254),'BEFORE',VT(32),(40,34,50),'mm');txt(a,(150,254),'NOW',VT(32),(40,34,50),'mm')
    if k2>1.95:txt(a,(146,66),'x2',VT(48),(206,40,56),'mm')
    m=np.ones((300,210),bool);put(im,a*0,m,156,y0+158,1.,-3,al=.5);put(im,a,m,150,y0+150,1.,-3+4*math.exp(-q*5)*math.sin(q*20));return im
def ureter(t,ph):
    """front view: 0 walking up, 1 stone"""
    im=KBG.copy();b=KI['base'];d=KI['fr'][2 if ph==0 else 0];P(im,(b['im']*0,b['m']),156,267,al=.6);P(im,(b['im'],b['m']),150,260);P(im,(d['im'],d['m']),150,260)
    for Q,o in((KI['ul'],0.),(KI['ur'],.5)):
        for i in range(6 if ph<2 else 1):
            u=(t*(.5 if ph<2 else .3)+i/6+o*.2)%1
            if ph==1:
                if o==0 and u>.60:continue
            p=along(Q,u);cv2.circle(im,(int(p[0]),int(p[1])),4,(70,30,6),-1);cv2.circle(im,(int(p[0]),int(p[1])),3,(246,180,44),-1)
    for Q in(KI['ao'],KI['rl'],KI['rr']):
        for i in range(9 if Q is KI['ao'] else 3):u=(t*(.9 if ph<2 else .35)+i/(9 if Q is KI['ao'] else 3))%1;p=along(Q,u);P(im,'rbc',p[0],p[1],.42 if Q is KI['ao'] else .3,0,i)
    if ph==1:
        q=t-c['blk'];Q=KI['ul'];st=.62;z=along(Q,st*cl(q/.32))
        k=np.min([np.hypot(X-p[0],Y-p[1]) for p in Q[2:int(st*len(Q)):2]],0);g=ss(t,c['blk']+.3,c['pro']);w=4.5+4*g;im[k<w+1.5]=(70,24,20);im[k<w]=(214,120,84);kk=k<w-2;im[kk]=q8(.55+.2*N3-.05*k,sec_URI,T8[:H,:W])[kk]
        rr=9;cv2.circle(im,(int(z[0]),int(z[1])),rr+1,(22,14,16),-1);r=np.random.default_rng(2)
        for j in range(26):an,ra=r.uniform(0,6.28),rr*math.sqrt(r.random());s=.4+.6*r.random()-.03*ra*math.cos(an-.8);cv2.circle(im,(int(z[0]+ra*math.cos(an)*.9),int(z[1]+ra*math.sin(an)*.9)),2,dc(np.array([206,186,160])*s).tolist(),-1)
        if q>.32:
            for a in(.0,.4):
                e=((q-.32)*1.3+a)%1
                cv2.circle(im,(int(z[0]),int(z[1])),int(12+20*e),(255,120,90),1) if e<.8 else 0
        return im,z
    return im,None
KP_=(207,111)
KBG=ramp(np.clip(.30+.10*noise(H,W,24,5)+.10*noise(H,W,60,6)+.26*np.exp(-(((X-150)/120)**2+((Y-220)/190)**2)),0,.99),hx('140a1e 22122e 341c40 48284e 5e3a5e 785070'),.9).astype(np.uint8);sec_URI=SC.URI
def scan(t,g):
    """ultrasound of the full bladder over the big gland"""
    s=_SG;q=np.clip(s+ .10*np.random.default_rng(int(t*12)).standard_normal((H,W)),0,1);im=np.zeros((H,W,3),np.uint8);a=np.arctan2(X-150,Y+10);r=np.hypot(X-150,Y+10);f=(np.abs(a)<.62)&(r>70)&(r<430);sw=math.sin(t*3.)*.6;q=q*(.72+.5*np.exp(-((a-sw)/.10)**2));w=q8(q,hx('020406 0c1216 1c262c 34424a 526470 7c909a aabcc2 e0ecee'),T8[:H,:W]);im[:]=(8,12,18);im[f]=w[f];e=f&((np.abs(np.abs(a)-.61)<.004)|(np.abs(r-428)<1.2));im[e]=(70,110,120);return im
_a=SEC.draw(1.,st=.95,g=1.)[20:540,20:320];_g=(_a@np.array([.3,.55,.15]))/255.;_h=(_a[...,0].astype(int)-_a[...,2]>70)&(_a[...,1]>120);_h=cv2.morphologyEx(_h.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));_q=max(cv2.findContours(_h,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea);_h=np.zeros_like(_h);cv2.drawContours(_h,[_q],-1,1,-1);_h=cv2.morphologyEx(np.pad(_h,60),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)))[60:-60,60:-60]>0;_SG=np.where(_h,.05,.26+.55*_g+.13*N1+.10*N3);_SG[cv2.dilate(_h.astype(np.uint8),np.ones((5,5))).astype(bool)&~_h]=.92
_gm=SEC.GL[-1]['m'][20:540,20:320];_SG=np.where(_gm&~_h,_SG+.20,_SG);_SG[_gm&~(cv2.erode(_gm.astype(np.uint8),np.ones((5,5)))>0)&~_h]=.90
def _box():
    w,h=132,58;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);f=lambda p,col:(cv2.fillPoly(a,[np.array(p,np.int32)],col),cv2.polylines(a,[np.array(p,np.int32)],True,(26,12,20),1));M=np.zeros((h,w),np.uint8)
    f([(0,12),(10,0),(131,0),(121,12)],(250,246,238));f([(121,12),(131,0),(131,44),(121,57)],(150,40,52));f([(0,12),(121,12),(121,57),(0,57)],(238,232,222));cv2.rectangle(a,(1,44),(120,56),(206,46,60),-1);cv2.rectangle(a,(1,13),(120,16),(206,46,60),-1);txt(a,(61,31),'IBUPROFEN',VT(32),(40,20,34),'mm');cv2.fillPoly(M,[np.array([(0,12),(10,0),(131,0),(131,44),(121,57),(0,57)],np.int32)],1);return a,M>0
BOX=_box()
def painkiller(t):
    a,b=c['stop'],c['early'];pr=ss(t,a+.10,a+.42)*(1-ss(t,c['ibu']+.42,c['ibu']+.70));op=1-.88*pr;gr=ss(t,c['ibu']+.02,c['ibu']+.34);aw=ss(t,c['ibu']+.42,c['ibu']+.86)
    def ov(im,rd):
        n=nrm(AF,.45);p=along(AF,.45);n=n if n[1]<0 else -n;R_=50+12*op;x,y=p+n*(R_+lp(60,0,ss(t,a,a+.2)));x+=150*aw;y-=170*aw;x+=1.2*math.sin(t*40)*pr*(1-gr)
        P(im,(BOX[0]*0,BOX[1]),x+5,y+8,1.,-31+30*aw,al=.45);P(im,BOX,x,y,1.,-31+30*aw)
        if gr>0:h=HN[1 if gr>.85 else 0];hx_,hy=x+128+150*(1-gr),y-4-60*(1-gr);P(im,(h['im'],h['m']) if isinstance(h,dict) else h,hx_,hy,.80,8)
    return filt(t,op,lp(.62,.12,pr),lp(.45,.05,pr),9,0,ov),pr
def clock(v,t,t0,x,y,r):
    q=ss(t,t0,t0+.18);r=max(4,int(r*q));cv2.circle(v,(x+3,y+4),r+4,(10,6,14),-1);cv2.circle(v,(x,y),r+4,(20,12,24),-1);cv2.circle(v,(x,y),r+2,(196,150,70),-1);cv2.circle(v,(x,y),r-3,(250,244,226),-1)
    e=cl((t-t0)/1.5);cv2.ellipse(v,(x,y),(r-4,r-4),-90,0,360*e,tuple(int(k) for k in np.array([240,190,120])*(1-e)+np.array([214,60,40])*e),-1)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+(r-9)*math.sin(a)),int(y-(r-9)*math.cos(a))),(int(x+(r-5)*math.sin(a)),int(y-(r-5)*math.cos(a))),(40,26,40),2)
    for a,L,w in((e*2*math.pi*4,.80,2),(e*2*math.pi,.52,4)):cv2.line(v,(x,y),(int(x+r*L*math.sin(a)),int(y-r*L*math.cos(a))),(30,16,34),w)
    cv2.circle(v,(x,y),4,(200,50,50),-1)
def wang(t):
    """wheel turning: runs with the river, stops when it dies"""
    a=c['need'];g=lambda x:x*9;s=g(max(0,min(t,c['lost'])-a));x=cl((t-c['lost'])/1.3);s+=9*1.3*(x-.5*x*x)
    if t>c['early']:s=20+8*(t-c['early'])*ss(t,c['early'],c['early']+.4)
    if t>c['fine']:s=9*(t-c['fine'])
    return s
CUT=['aug','now','test','ruin','walk','filt','need','what','so','holds','waste','paper','ask','blk','pro','scan','open','burn','he','give','stop','early','long','morn','fine','wait']
def frame(t):v=f0(t);hud(v,t);v=cuts(v,t,c,CUT+[E0]);return v
def f0(t):
    if t<c['aug']:
        im=jug(t,.05,0,max(0,1-t/.14)*.8,(t-.22)/.24 if t>=.14 else None,.8);v,p=cam(im,t,[(0,(152,262,1.18)),(c['aug'],(150,272,1.30))]);lb(v,t,.05,c['aug']-.03,'TWO DAYS','OF VOMITING',None,RED);return v
    if t<c['now']:
        im=motes(room(ROOM0,t),t);v,p=cam(im,t,[(c['aug'],(178,304,1.12)),(c['now'],(186,300,1.24))]);lb(v,t,c['aug']+.02,c['now']-.03,'IN AUGUST','',None,RED);return v
    if t<c['test']:
        a=c['now'];q=(t-a-.25)/.32;im=jug(t,.05+.012*ss(t,a+.5,a+.7),0,0,q if q>0 else 0.,.7);v,p=cam(im,t,[(a,(150,318,1.9)),(c['test'],(146,326,2.35))]);lb(v,t,a+.05,c['dark']-.03,'A SPOONFUL','',None,GOLD,60);lb(v,t,c['dark'],c['test']-.03,'DARK URINE','',p(120,340),GOLD,60);return v
    if t<c['ruin']:
        v,p=cam(slip(t),t,[(c['test'],(150,250,1.12)),(c['ruin'],(150,240,1.22))]);lb(v,t,c['dbl']-.3,c['ruin']-.03,'KIDNEY TEST','HAS DOUBLED',None,RED,366);return v
    if t<c['walk']:
        a=c['ruin'];im=motes(room(ROOM0,t,1),t);v,p=cam(im,t,[(a,(130,250,1.25)),(c['walk'],(116,220,1.7))]);lb(v,t,a+.02,c['walk']-.03,'ARE HIS KIDNEYS','RUINED?',None,RED);return v
    if t<c['filt']:
        a=c['walk'];im,_=ureter(t,0);v,p=cam(im,t,[(a,(150,410,2.2)),(a+.15,(150,400,2.2)),(c['filt']-.05,(188,120,2.3))]);lb(v,t,a+.04,c['filt']-.03,'WALK UPSTREAM','',None,BLU);return v
    if t<c['need']:
        a=c['filt'];v,p=cam(filt(t),t,[(a,(185,300,1.95)),(c['need'],(180,290,1.30))]);lb(v,t,a+.02,c['need']-.03,'A KIDNEY','IS A FILTER',None,BLU);return v
    if t<c['what']:
        a=c['need'];l=.96-.86*ss(t,c['lost']+.02,c['what']+.25);im=mill('wide',t,l,wang(t));v,p=cam(im,t,[(a,(150,268,1.12)),(c['lost'],(150,262,1.30)),(c['what'],(140,262,1.50))]);lb(v,t,a+.02,c['lost']-.03,'A FILTER NEEDS','A RIVER',None,BLU);lb(v,t,c['lost'],c['what']-.03,"HE'S LOST LITRES",'',None,RED);return v
    if t<c['so']:
        a=c['what'];im=mill('bed',t,lp(.16,.05,ss(t,a,c['so'])));v,p=cam(im,t,[(a,(190,120,1.9)),(c['so'],(120,240,1.5))]);lb(v,t,a+.02,c['so']-.03,'ONLY A TRICKLE','REACHES IT',None,RED);return v
    if t<c['holds']:
       a=c['so'];im,_=ureter(t,2);halo(im,KP_[0],KP_[1],46,(120,240,170),.5*ss(t,c['good'],c['good']+.4)*(.8+.2*math.sin(t*6)));v,p=cam(im,t,[(a,(150,150,1.45)),(c['good'],(176,140,1.75)),(c['holds'],(204,128,2.5))]);lb(v,t,a+.02,c['holds']-.03,'SO IT DOES WHAT','A KIDNEY SHOULD',None,GRN);return v
    if t<c['waste']:
        a=c['holds'];im=tub(t,1,1.-.85*ss(t,c['lets'],c['lets']+.4),t0=0);z=lp(1.5,1.18,ss(t,a,a+1.2))
        if t>=c['lets']:
            q=(t-c['lets'])/.8;y=330+150*q*q;cv2.circle(im,(int(CX(y)),int(y)),9,(40,18,4),-1);cv2.circle(im,(int(CX(y)),int(y)),8,(190,110,24),-1);cv2.circle(im,(int(CX(y))-2,int(y)-2),3,(250,206,110),-1)
        v,p=cam(im,t,[(a,(175,190,1.55)),(c['lets']-.1,(165,262,1.20)),(c['lets']+.3,(128,400,1.5)),(c['waste'],(124,420,1.62))])
        lb(v,t,a+.02,c['water']-.03,'IT HOLDS ON TO','THE SALT',None,GRN);lb(v,t,c['water'],c['lets']-.03,'AND THE WATER','',None,GRN);lb(v,t,c['lets'],c['waste']-.03,'ALMOST NOTHING','GETS OUT',None,GOLD,70);return v
    if t<c['paper']:
        a=c['waste'];n=int(lp(8,44,ss(t,a,c['paper']-.2)));im=filt(t,1.,.2,.04,n);v,p=cam(im,t,[(a,(170,250,1.35)),(c['piles'],(120,200,1.7)),(c['paper'],(84,168,2.1))]);lb(v,t,a+.02,c['piles']-.03,'WASTE',"CAN'T LEAVE",None,GOLD);lb(v,t,c['piles'],c['paper']-.03,'IT PILES UP','IN HIS BLOOD',None,GOLD);return v
    if t<c['ask']:
        a=c['paper'];g=ss(t,c['but']+.5,c['but']+.8)*(1-.7*ss(t,c['yet'],c['yet']+.2));v,p=cam(slip(t,a),t,[(a,(150,262,1.10)),(c['but']+.55,(150,262,1.2))]) if t<c['but']+.5 else cam(filt(t,1.,.2,.05,26,g),t,[(c['but']+.5,(184,250,1.35)),(c['yet'],(184,280,1.8)),(c['ask'],(182,284,2.15))])
        if t<c['but']+.5:b=card(v,t-a-.12,"IT'S KIDNEY",'DISEASE',354) if t>a+.12 else None;cross(v,t-c['but']-.08,*b) if b and t>c['but'] else 0
        lb(v,t,c['but']+.60,c['yet']-.03,'NOTHING','IS DAMAGED',None,GRN);lb(v,t,c['yet'],c['ask']-.03,'NOT YET','',None,RED);return cuts(v,t,c,[c['but']+.5])
    if t<c['blk']:
        a=c['ask'];im=signpost(t,[t-c[k]-.14 for k in('q1','q2','q3')])
        for i,k in enumerate(('q1','q2','q3')):
            q=t-a-.12-i*.26
            if q>0 and t<c[k]+.14:s_=max(1,int(26*ss(q,0,.12)+2*math.sin(t*6+i)));cv2.circle(im,(150,132+i*82),s_+2,(26,10,8),-1);cv2.circle(im,(150,132+i*82),s_,(244,232,204),-1);txt(im,(151,134+i*82),'?',VT(48),(170,40,40),'mm')
        v,p=cam(im,t,[(a,(150,270,1.10)),(c['q1'],(150,240,1.18)),(c['blk'],(150,236,1.26))]);v=sp(v,min([t-c[k]-.28 for k in('q1','q2','q3') if t-c[k]-.28>=0] or [-1]));lb(v,t,a+.02,c['q1']-.03,'ASK THREE','QUESTIONS',None,BLU);return v
    if t<c['pro']:
        a=c['blk'];im,z=ureter(t,1);v,p=cam(im,t,[(a,(160,200,1.5)),(c['pro'],(186,250,2.4))]);lb(v,t,a+.02,c['pro']-.03,'BLOCKED:','A STONE',p(*z) if t>a+.5 else None,GOLD);return v
    if t<c['scan']:
        a=c['pro'];k=ss(t,a,c['scan']);im=SEC.draw(t,st=.55+.40*k,g=.0+k,flow=0.)[20:540,20:320];v,p=cam(im,t,[(a,(120,300,1.2)),(c['scan'],(112,350,1.5))]);lb(v,t,a+.02,c['scan']-.03,'OR A BIG','PROSTATE',p(168,382),GOLD);return v
    if t<c['open']:
        v,p=cam(scan(t,1),t,[(c['scan'],(150,260,1.12)),(c['open'],(150,256,1.2))]);lb(v,t,c['scan']+.02,c['open']-.03,'SCAN','',None,BLU);return v
    if t<c['burn']:
        a=c['open'];k=ss(t,a,a+.45);im=SEC.draw(t,st=.95-.45*ss(t,a+.45,c['burn']+.1),g=1.,tip=lp(-44,24,k),dash=ss(t,a+.42,a+.6))[20:540,20:320];v,p=cam(im,t,[(a,(150,330,1.5)),(c['burn'],(150,280,1.3))]);lb(v,t,a+.02,c['burn']-.03,'OPEN THE','WAY OUT',None,GRN,60 if 0 else 366);return v
    if t<c['he']:
        a=c['burn'];b=ss(t,a+.1,c['inj']+.35);im=tub(t,0,.3,burn=b);k=T8[:H,:W]<.32*math.sin(math.pi*cl((t-a)/1.3))*np.clip(1-np.abs(X-106)/110,0,1);im[k]=dc(im[k]*.6+np.array([250,110,30])*.5);v,p=cam(im,t,[(a,(110,200,1.7)),(c['he'],(116,300,1.35))]);lb(v,t,a+.02,c['inj']-.03,'BURNED: THE','PIPES INSIDE',None,RED);lb(v,t,c['inj'],c['he']-.03,'ARE INJURED','',None,RED);return v
    if t<c['give']:
        a=c['he'];im=signpost(t,(9,9,9),0 if t>a+.12 else None);v,p=cam(im,t,[(a,(150,200,1.3)),(c['give'],(170,150,1.75))]);lb(v,t,a+.02,c['give']-.03,"HE'S STARVED",'',None,BLU);return v
    if t<c['stop']:
        a=c['give'];im=mill('mill',t,lp(.02,.70,ss(t,a+.15,c['stop']+.2)),0 if t<a+.5 else (t-a-.5)*6);b=BAG;x=int(lp(60,0,ss(t,a,a+.2)));v,p=cam(im,t,[(a,(150,300,1.2)),(c['stop'],(150,280,1.3))])
        # drip bag hangs over the river head
        q=cv2.resize(b['im'],(150,260),interpolation=0),cv2.resize(b['m'].astype(np.uint8),(150,260),interpolation=0)>0;yy=int(lp(-150,10,ss(t,a,a+.22)));put(v[:480],q[0]*0,q[1],70,yy+124,1.,2,al=.5);put(v,q[0],q[1],64,yy+118,1.,2+2*math.sin(t*3));txt(v,(64,yy+96),'FLUID',VT(32),(20,70,90),'mm') if yy>-60 else 0
        for i in range(4):u=((t-a)*2.2+i/4)%1;yd=yy+236+u*u*130;drop_(v,66,yd,4) if t>a+.25 else 0
        lb(v,t,a+.02,c['stop']-.03,'GIVE HIS','FLUID BACK',None,BLU);return v
    if t<c['early']:
        a=c['stop'];im,pr=painkiller(t);v,p=cam(im,t,[(a,(150,240,1.25)),(c['ibu'],(140,200,1.5)),(c['ibu']+.4,(140,200,1.5)),(c['early'],(170,240,1.28))]);v=sp(v,t-a-.38,4);lb(v,t,a+.02,c['ibu']-.03,'PAINKILLERS','PINCH THE INFLOW',None,RED);lb(v,t,c['ibu'],c['early']-.03,'STOP','PAINKILLERS',None,GRN);return v
    if t<c['long']:
        a=c['early'];im=mill('mill',t,lp(.68,.92,ss(t,a,c['long'])),wang(t));v,p=cam(im,t,[(a,(150,330,1.9)),(c['long'],(150,316,1.7))]);lb(v,t,a+.02,c['long']-.03,'DO IT EARLY','',None,GRN);return v
    if t<c['morn']:
        a=c['long'];b=ss(t,c['burns']-.5,c['burns']+.45);im=tub(t,0,.12,burn=b) if t>c['burns']-.55 else mill('mill',t,lp(.06,0,ss(t,a,c['burns'])),0)
        if t>c['burns']-.55:v,p=cam(im,t,[(c['burns']-.55,(110,330,1.6)),(c['morn'],(112,250,1.95))])
        else:v,p=cam(im,t,[(a,(160,210,1.25)),(c['burns']-.55,(165,200,1.45))])
        clock(v,t,a,206,112,46);lb(v,t,a+.02,c['burns']-.03,'STARVED','TOO LONG...',None,RED);lb(v,t,c['burns'],c['morn']-.03,'...IT BURNS','',None,RED);return v
    if t<c['fine']:
        a=c['morn']
        if t<c['jug']:im=motes(room(ROOM,t),t);v,p=cam(im,t,[(a,(180,190,1.35)),(c['jug'],(160,262,1.12))]);lb(v,t,a+.02,c['jug']-.03,'BY MORNING','',None,BLU);return v
        im=jug(t,lp(.35,.93,ss(t,c['jug'],c['pale'])),1,1.,None,1.);v,p=cam(im,t,[(c['jug'],(160,250,1.6)),(c['fine'],(150,238,1.22))]);lb(v,t,c['jug']+.02,c['pale']-.03,'THE JUG IS FULL','',None,GOLD);lb(v,t,c['pale'],c['fine']-.03,'AND PALE','',None,GRN);return v
    if t<c['wait']:
        a=c['fine'];v,p=cam(filt(t,1,1,1,0,ss(t,a,a+.5)),t,[(a,(180,250,2.2)),(c['wait'],(180,280,1.4))]);lb(v,t,a+.02,c['wait']-.03,'THE FILTER','WAS FINE',None,GRN);return v
    if t<E0:
        a=c['wait'];im=mill('mill' if 0 else 'wide',t,lp(.35,1.,ss(t,a,a+.7)),wang(t),.6);v,p=cam(im,t,[(a,(110,130,1.8)),(c['riv'],(158,262,1.45)),(E0,(150,268,1.22))]);lb(v,t,a+.02,E0-.03,'IT WAS WAITING','FOR THE RIVER',None,BLU);return v
    q=(t-E0)/PJ;k=ss(q,.02,.80);im=jug(t,lp(.93,.05,k),1-ss(q,.35,.95),ss(q,.35,.6)*.8,None,.8);return cam(im,t,[(E0,(150,256,1.13)),(DUR,(152,262,1.18))])[0]
if __name__=='__main__':main('dryriver',frame,DUR,sys.argv)
