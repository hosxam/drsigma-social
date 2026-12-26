"""She's pregnant and feels great. The slow river is the ureter."""
import sys;sys.path[:0]=['/home/claude/px/vid/slowriver','/home/claude/px']
import scen;globals().update({k:v for k,v in vars(scen).items() if not k.startswith('__')})
C,DUR=cues('slowriver',dict(feels=('and she feels',0,-.05),why=('so why',0,-.06),inf=('an infection',0,-.05),lab=('the lab',0,-.10),frm=('from her',0,-.05),nob=('no burning',0,-.10),nof=('no fever',0,-.05),ifs=('if she',0,-.10),leave=('theyd usually',0,-.05),fol=('but follow',0,-.10),frk=('from each',0,-.10),thin=('one thin',0,-.06),car=('carries urine',0,-.05),blad=('to the bladder',0,-.0),sqz=('it squeezes',0,-.10),cur=('and the current',0,-.05),down=('way',0,.52),rel=('pregnancy relaxes',0,-.10),wide=('they go',0,-.05),wom=('then the',0,-.10),riv=('the river',0,-.10),clm=('and germs',0,-.05),rch=('if they reach',0,-.04),fev=('she gets',0,-.08),pain=('and a pain',0,-.03),spl=('they can',0,-.10),bab=('the baby',0,-.10),so=('so dont',0,-.10),wait=('wait for',0,.0),ear=('early in',0,-.10),snd=('send a',0,-.05),dip=('a dipstick',0,-.10),notq=('isnt enough',0,-.03),bac=('bacteria',1,-.10),abx=('a short',0,-.08),suit=('one that',0,-.10),fv2=('fever or',0,-.22),hos=('hospital',0,-.32),end=('she still',0,-.10),idea=('that was',0,-.06)),1.0)
c=C;LOOP=DUR-.42
def kf(t,K):
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:return lp(p,q,ss(t,a,b)) if b>a else q
    return K[-1][1]
CUR=lambda t:kf(t,[(0,1.),(c['rel']+.5,1.),(c['wide']+.2,.75),(c['wom'],.45),(c['wom']+.7,.45),(c['riv'],.18),(c['clm'],.04),(99,.04)])
GH=lambda t:kf(t,[(0,.12),(c['sqz'],.12),(c['down']+.3,.02),(c['wide'],.04),(c['clm']-.1,.12),(c['rch'],.62),(c['rch']+.9,1.),(c['so'],1.),(c['so']+.7,.40),(c['suit']+.15,.40),(c['suit']+1.25,0.),(99,0.)])
_T=np.arange(0,DUR+1,1/30);_FO=np.cumsum([lp(6,185,max(0,CUR(x)-.04)**.8) for x in _T])/30;FO=lambda t:float(np.interp(t,_T,_FO));_PH=np.cumsum([lp(30,150,CUR(x)) for x in _T])/30;PH=lambda t:float(np.interp(t,_T,_PH))
G_=lambda v,t:hud(v,t,CUR(t),GH(t),c['fol']+.25)
def chip(v,x,y,kind,q,bad=False):
    k=ss(q,0,.14)
    if k<=0:return
    w=h=62;y=int(y-30*(1-k));v[y+4:y+h+4,x+4:x+w+4]=(10,14,24);v[y-2:y+h+2,x-2:x+w+2]=INK;v[y:y+h,x:x+w]=(250,242,218);cx,cy=x+31,y+31
    if kind=='flame':
        for s,cc in((1.,(24,12,24)),(.90,(232,84,40)),(.58,(255,176,52)),(.30,(255,240,150))):p=np.array([(0,-24),(9,-10),(17,2),(15,15),(6,22),(-6,22),(-15,15),(-17,3),(-9,-4),(-6,-13)])*s+np.array([cx,cy+22*(1-s)+1]);cv2.fillPoly(v,[p.round().astype(np.int32)],cc)
    elif kind=='therm':
        for w_,cc in((13,(24,12,24)),(9,(255,255,255))):cv2.line(v,(cx,cy-18),(cx,cy+10),cc,w_)
        cv2.circle(v,(cx,cy+14),11,(24,12,24),-1);cv2.circle(v,(cx,cy+14),9,(232,60,60),-1);cv2.line(v,(cx,cy-14 if bad else cy+4),(cx,cy+12),(232,60,60),5);cv2.circle(v,(cx-3,cy+11),2,(255,200,190),-1)
        for i in range(4):cv2.line(v,(cx+10,cy-17+i*6),(cx+15,cy-17+i*6),(24,12,24),2)
    elif kind=='side':
        a,m=KC['im'],KC['m'];s=cv2.resize(a,(34,48),interpolation=0);mm=cv2.resize(m.astype(np.uint8),(34,48),interpolation=0)>0;r=v[cy-24:cy+24,cx-17:cx+17];r[mm]=u8(s[mm]*np.array([1.2,1.,.9]))
        for R in(26,):cv2.circle(v,(cx,cy),int(R+2*math.sin(q*9)),(232,60,60),2)
    if not bad:
        z=ss(q,.18,.34)
        if z>0:
            for (a,b),(d,e) in(((x+4,y+4),(x+58,y+58)),((x+58,y+4),(x+4,y+58))):
                E=(int(lp(a,d,z)),int(lp(b,e,z)));cv2.line(v,(a,b),E,(60,6,16),8);cv2.line(v,(a,b),E,(226,34,52),5)
# ------------------------------------------------ hook / end
def hook(t):
    e=t>=c['end'];lit=(ss(t,.04,.42) if not e else 0.);z=0 if e else ss(t,c['why']-.1,c['why']+.9);im=herwin(t if not e else t-c['end']+.2,lit,12 if lit>0 else 0,look=0)
    if e:
        L=ss(t,LOOP-.4,DUR);v,p=view(im,*keys(t,[(c['end'],(148,286,1.24)),(LOOP,(150,284,1.12))]));LB(v,t,c['end']+.05,c['idea']-.03,'SHE STILL','FEELS GREAT',None,GRN);LB(v,t,c['idea'],LOOP,'THAT WAS','THE WHOLE IDEA',None,GRN)
        q=t-c['end']-.35
        if q>0 and t<LOOP:tick(v,226,232,cl(q/.2),s=1.5)
        return v
    v,p=view(im,lp(150,166,z),lp(284,352,z),lp(1.12,1.72,z)+.05*ss(t,c['why']+.9,c['lab']))
    LB(v,t,.06,c['feels']-.02,'14 WEEKS','PREGNANT',None,GO);LB(v,t,c['feels'],c['why']-.03,'SHE FEELS','GREAT',None,GRN);LB(v,t,c['why'],c['inf']-.02,'SO WHY TREAT','AN INFECTION',None,RED);LB(v,t,c['inf'],c['lab']-.03,'AN INFECTION',"SHE CAN'T FEEL?",None,RED);return v
# ------------------------------------------------ lab bench
def _bench():
    im=WBL.copy();y=150;k=Y>=y;v=.60-.0014*(Y-y)+.05*nz(3,5,6)+.10*(np.sin(Y*.42+np.sin(X/31)*2)>.84);im[k]=ramp(np.clip(v,0,.99),hx('0e2e38 184850 22606a 3a8084 62a09a 94c0b0 c8e0cc'),.9)[k];im[y:y+3]=(236,248,236);im[y-1]=INK;return im
BEN=_bench();D_=PR['dish'];_r=np.random.default_rng(4);_L=[]
def _cols():
    P=D_['P'];ag=D_['ag'];o=[];r=np.random.default_rng(9);path=[]
    for i in range(6):
        z=-.62+.10*i;path+=[(-.60+.02*i,z),(.60-.03*i,z+.05)]
    for i in range(6):x=.58-.11*i;path+=[(x,.02),(x-.05,.72-.04*i)]
    pp=np.array(path);S=np.r_[0,np.cumsum(np.hypot(*np.diff(pp,axis=0).T))];ys,xs=np.nonzero(ag);Q=np.stack([P[ys,xs,0],P[ys,xs,2]],1)
    for s in np.sort(r.uniform(0,S[-1],150)):
        q=np.array([np.interp(s,S,pp[:,0]),np.interp(s,S,pp[:,1])])+r.normal(0,.012,2)
        if np.hypot(*q)>.84:continue
        j=np.argmin(((Q-q)**2).sum(1));o.append((xs[j],ys[j],r.uniform(2.,3.4)*(1+.35*s/S[-1]),s/S[-1]))
    return o
COL=_cols();CP=hx('5a3a04 a87410 e8b430 fcdc6c fff6c0')
DS=.90
def dish(im,cx,cy,g,lid=0.):
    h,w=D_['m'].shape;oval(im,cx+10,cy+62,122,52,.45);put(im,D_['im'],D_['m'],cx,cy,DS)
    for x,y,r,u in COL:
        k=cl(g*1.7-u*.7)
        if k>0:ball(im,cx+DS*(x-w/2),cy+DS*(y-h/2),max(1.2,r*k*.95),CP,(40,50,20))
    m=D_['m'];gl=np.zeros((H,W),bool)
def lab(t):
    q=t-c['lab'];im=BEN.copy();lab_cup(im,236,196,.92,1.,t,7,L=5);dish(im,146,268,.04+1.1*ss(q,.05,1.25));v,p=view(im,*keys(t,[(c['lab'],(150,262,1.12)),(c['nob'],(148,256,1.30))]));LB(v,t,c['lab']+.04,c['frm']-.02,'THE LAB GREW','BACTERIA',None,GO);LB(v,t,c['frm'],c['nob']-.03,'FROM HER URINE','',None,GO);return v
def nosym(t):
    im=nearface(t);v,p=view(im,150,lp(268,262,ss(t,c['nob'],c['ifs'])),1.12+.05*ss(t,c['nob'],c['ifs']));chip(v,16,34,'flame',t-c['nob']-.05);chip(v,192,34,'therm',t-c['nof']);LB(v,t,c['nob']+.04,c['nof']-.02,'NO BURNING','',None,GRN);LB(v,t,c['nof'],c['ifs']-.03,'NO FEVER','',None,GRN);return v
def alone(t):
    q=t-c['ifs'];im=window(t);im=u8(im*.92);oval(im,168,364,110,18,.5);cup(im,150,356,66,78,188,1.,t,15,L=14,spd=.6,seed=11);v,p=view(im,150,lp(262,276,ss(q,0,2)),1.14+.10*ss(q,0,2.4));LB(v,t,c['ifs']+.04,c['leave']-.02,"IF SHE WEREN'T",'PREGNANT...',None,BLU);LB(v,t,c['leave'],c['fol']-.03,"THEY'D USUALLY",'LEAVE THEM ALONE',None,BLU);return v
# ------------------------------------------------ the pipes
UB=OG['big']['uR']
def pipes(t):
    a=c['fol'];b=c['frk']
    if t<b:
        im=body(t,0,FO(t)*.5);v,p=view(im,*keys(t,[(a,(148,262,1.12)),(b,(118,214,1.42))]));k=ss(t,a+.25,a+.4)
        if k>0:
            for s in 'LR':
                U=OG['rel'][0]['u'+s];j=int(8+(t-a-.25)/.9*95)
                if j<118:ring(v,p(U[j,0],U[j,1]),13,t)
        G_(v,t);LB(v,t,a+.04,b-.03,'FOLLOW','THE PIPES',None,GO);return v
    im=body(t,0,FO(t)*.5,big=True);u=keys(t,[(b,(0.,0,0)),(c['thin'],(.06,0,0)),(c['car'],(.45,0,0)),(c['blad']+.1,(1.,0,0)),(c['sqz'],(1.,0,0))])[0];x,y=float(np.interp(u,np.linspace(0,1,120),UB[:,0])),float(np.interp(u,np.linspace(0,1,120),UB[:,1]));x=lp(x,282,ss(u,.62,1.));x=lp(200,x,ss(t,b,c['thin']+.4));y=lp(270,y+8,ss(t,b,c['thin']+.5));y=min(y,780);ox=int(cl(x-150,0,300));oy=int(cl(y-262,0,520));v,p=view(im[oy:oy+H,ox:ox+W].copy(),150,262,1.12);G_(v,t)
    LB(v,t,b+.04,c['thin']-.02,'FROM EACH KIDNEY','',None,GO);LB(v,t,c['thin'],c['car']-.02,'ONE THIN TUBE','',None,GO);LB(v,t,c['car'],c['sqz']-.03,'CARRIES URINE','TO THE BLADDER',None,GO);return v
def wash(im,G,t,q,n=9,y0=300,k=1.):
    """rods swept down by the stream"""
    r=np.random.default_rng(5)
    for i in range(n):
        y=(r.uniform(0,520)+FO(t)*1.02)%560-20;j=int(cl(y,0,H-1));w=(G[1][j]+G[2][j])/2;x=G[0][j]+r.uniform(-.5,.5)*w;germ(im,x,y,1.57+.8*math.sin(t*5+i*2),t+i,10 if w>12 else 7)
def downarr(v,p,t,y=250,x=150,s=1.5):
    for i in range(3):arr(v,*p(x,y+i*42+(t*60)%14),0,1,s,(180,240,255))
def squeeze(t):
    q=t-c['sqz'];im,G=ureter(t,0.,PH(t),0.,FO(t));streaks(im,G,FO(t));wash(im,G,t,q);v,p=view(im,*keys(t,[(c['sqz'],(150,262,1.45)),(c['cur'],(150,262,1.12)),(c['rel'],(150,262,1.2))]));G_(v,t)
    if t>c['cur']:
        for s in(-1,1):arr(v,p(150+s*88,0)[0],150+(t*150)%130,0,1,1.7,(120,228,255))
    LB(v,t,c['sqz']+.04,c['cur']-.02,'IT SQUEEZES','WAVE AFTER WAVE',None,GO);LB(v,t,c['cur'],c['down']-.02,'THE CURRENT RUNS','ONE WAY',None,BLU);LB(v,t,c['down'],c['rel']-.03,'DOWN','',None,BLU);return v
def relax(t):
    k=ss(t,c['rel']+.45,c['wide']+.75);im,G=ureter(t,k,PH(t),0.,FO(t));streaks(im,G,FO(t),k=max(.1,CUR(t)));wash(im,G,t,0,6);v,p=view(im,150,262,1.2-.08*ss(t,c['rel'],c['wom']));G_(v,t)
    if t>c['wide']-.1:
        for s in(-1,1):arr(v,*p(150+s*(96+5*math.sin(t*9)),210),s,0,1.6,GO)
    LB(v,t,c['rel']+.04,c['wide']-.02,'PREGNANCY RELAXES','THOSE TUBES',None,GO);LB(v,t,c['wide'],c['wom']-.03,'THEY GO WIDE','AND SLOW',None,GO);return v
def lean(t):
    q=t-c['wom'];g=ss(q,.12,.95);i=4+int(round(g*8));im=body(t,i,FO(t)*.5,gh=.10);v,p=view(im,*keys(t,[(c['wom'],(148,262,1.12)),(c['wom']+.6,(148,290,1.2)),(c['riv'],(140,300,1.5))]));G_(v,t)
    if g>.75:
        U=OG['gro'][8]
        for s,sc in((-1,1.7),(1,1.25)):x,y=p(150+s*(74 if s<0 else 62)-(4 if s<0 else 0),318);arr(v,x+s*(4+4*math.sin(t*10)),y,s,.0,sc,HOT)
    LB(v,t,c['wom']+.04,c['riv']-.03,'THE GROWING WOMB','LEANS ON THEM',None,RED);return v
def climb(im,G,t,q,n=30,spd=70,al=1.,stop=None):
    r=np.random.default_rng(8)
    for i in range(n):
        y=560+r.uniform(0,330)-spd*q*r.uniform(.85,1.25);u=r.uniform(-.75,.75)
        if stop is not None:y=max(y,stop+r.uniform(-20,120))
        if y>H+10 or y<-12:continue
        j=int(cl(y,0,H-1));w=G[1][j] if u<0 else G[2][j];x=G[0][j]+u*max(3,w-7)+3*math.sin(t*2.4+i);germ(im,x,y,1.57+.55*math.sin(t*3.1+i*1.7),t+i,10,al if not callable(al) else al(y))
def pond(t):
    q=t-c['riv'];pr=ss(q,-.2,.55);im,G=ureter(t,1.,PH(t),pr,FO(t));streaks(im,G,FO(t),10,.1);climb(im,G,t,max(0,q-.25),46,lp(150,235,ss(q,.9,2.4)));v,p=view(im,*keys(t,[(c['riv'],(158,300,1.3)),(c['clm'],(150,262,1.12)),(c['rch'],(150,236,1.22))]));G_(v,t)
    if t>c['clm']:
        for s in(-1,):arr(v,p(150+s*98,0)[0],290-(t*110)%110,0,-1,1.7,GRNN)
    LB(v,t,c['riv']+.04,c['clm']-.02,'THE RIVER TURNS','INTO A POND',None,BLU);LB(v,t,c['clm'],c['rch']-.03,'GERMS CAN CLIMB','A POND',None,GRN);return v
def reach(t):
    q=t-c['rch'];im=kidney(t,q);v,p=view(im,*keys(t,[(c['rch'],(150,280,1.14)),(c['fev'],(140,236,1.24))]));G_(v,t);LB(v,t,c['rch']+.04,c['fev']-.03,'IF THEY REACH','THE KIDNEY',None,RED);return v
def _figbg(t):im=window(t);return u8(im*np.array([.86,.78,.86]))
def figure(im,t,hot):
    i=(1,2,2,1,2)[int(t*3)%5];d=FIG['ill'][i];y=int(round(math.sin(t*2.2)));m=np.roll(d['m'],y+28,0);m[:28]=False;e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e]=INK;im[m]=np.roll(d['im'],y+28,0)[m];x,yy=d['pt'][0];yy+=10+y
    if hot>0:halo(im,x,yy,46+5*math.sin(t*8),(255,84,40),.95*hot);a,mm=KC['im'],KC['m'];put(im,u8(a*np.array([1.15,.95,.85])),mm,x,yy,.20,0,hot)
    return x,yy
def sick(t):
    q=t-c['fev']
    if t<c['pain']:
        im=u8(nearface(t,4)*np.array([1.,.94,.94]));r=np.random.default_rng(4);d=HR['near']
        for i in range(9):
            x=lp(98,196,r.uniform());y=lp(100,122,r.uniform())+10*((t*.5+i*.37)%1);ball(im,x,y,2.6,hx('5a90b8 a4d0ea e4f6ff ffffff'),(90,60,70))
        v,p=view(im,150,lp(276,268,ss(q,0,.7)),1.13+.05*ss(q,0,.7));G_(v,t);chip(v,14,288,'therm',q-.05,True);LB(v,t,c['fev']+.04,c['pain']-.02,'SHE GETS','A FEVER',None,RED);return v
    im=_figbg(t);hot=ss(t,c['pain']+.02,c['pain']+.4);x,y=figure(im,t,hot);v,p=view(im,*keys(t,[(c['pain'],(148,270,1.12)),(c['pain']+.6,(146,284,1.26))]));G_(v,t);chip(v,16,66,'therm',9,True)
    if hot>0:ring(v,p(x,y),40,t,HOT)
    LB(v,t,c['pain']+.02,c['spl']-.03,'AND A PAIN','IN HER SIDE',None,RED);return v
def spill(t):
    q=t-c['spl'];im=vessel(t,q);v,p=view(im,lp(140,158,ss(q,0,1.3)),lp(240,280,ss(q,0,1.2)),1.18);G_(v,t);LB(v,t,c['spl']+.04,c['bab']-.03,'THEY CAN SPILL','INTO HER BLOOD',None,RED,382);return v
def _lay(im,a):k=a[...,3]>0;im[k]=a[...,:3][k]
def baby(t):
    q=t-c['bab'];im=MAP.copy();sq=1+.0*q;_lay(im,WO['back']);f=WO['F'][(0,1,2,3)[int(t*2.6)%4]];k=f[1]&WO['ins'];im[k]=f[0][k];nv=f[2];P=bez([(nv[0],nv[1]),(nv[0]+46,nv[1]+20),(200,150),(96,118)],30).round().astype(np.int32)
    for w,cc in((8,(40,10,40)),(6,(206,150,160)),(2,(96,110,200))):cv2.polylines(im,[P],False,cc,w)
    im[k]=f[0][k];_lay(im,WO['pl']);_lay(im,WO['wall']);v,p=view(im,150,lp(250,260,ss(q,0,1)),1.12+.05*ss(q,0,1.2));G_(v,t)
    x0,y0,w,h=10,300,222,54;v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,8,14);v[y0-2:y0+h+2,x0-2:x0+w+2]=INK;v[y0:y0+h,x0:x0+w]=(250,242,218);yl=y0+38;cv2.line(v,(x0+14,yl),(x0+w-16,yl),(120,96,120),3);X1=x0+w-22;txt(v,(X1+8,y0+15),'DUE',VT(32),(28,18,40),'rm');cv2.circle(v,(X1,yl),7,INK,-1);cv2.circle(v,(X1,yl),5,GRNN,-1)
    k=ss(q,.25,.75);xx=int(lp(X1,x0+126,k));cv2.circle(v,(xx,yl),8,INK,-1);cv2.circle(v,(xx,yl),6,HOT,-1)
    if k>.5:txt(v,(x0+14,y0+15),'TOO EARLY',VT(32),(200,30,50),'lm')
    LB(v,t,c['bab']+.04,c['so']-.03,'THE BABY CAN','COME TOO EARLY',None,RED);return v
def dont(t):
    q=t-c['so'];im=nearface(t,2 if q<.7 else 0);v,p=view(im,150,lp(280,274,ss(q,0,1.2)),1.13+.04*ss(q,0,1.3));G_(v,t);B=card(v,q-.02,'NO SYMPTOMS,','NO TREATMENT',274)
    if t>c['wait']-.05:cross(v,t-c['wait']+.05,*B)
    LB(v,t,c['wait'],c['ear']-.03,"DON'T WAIT",'FOR A SYMPTOM',None,GRN,372);return v
def early(t):
    q=t-c['ear'];s=ss(t,c['snd']-.15,c['snd']+.3)
    if t<c['snd']-.1:
        im=BEN.copy();oval(im,156,370,90,16,.5);cup(im,140,362,56,68,170,1.,t,12,L=10,seed=5);v,p=view(im,150,lp(280,262,ss(q,0,1)),1.14+.06*ss(q,0,1.1));G_(v,t);LB(v,t,c['ear']+.04,c['snd']-.12,'EARLY IN','PREGNANCY',None,GRN);return v
    k=ss(t,c['snd']+.1,c['dip']);im=BEN.copy();lab_cup(im,226,194,.92,1.,t,7,L=5);dish(im,lp(390,136,ss(t,c['snd']-.14,c['snd']+.14)),268,.02+.35*k);v,p=view(im,150,262,1.12+.06*k);G_(v,t);LB(v,t,c['snd'],c['dip']-.03,'SEND A','URINE CULTURE',None,GRN);return v
def dip(t):
    q=t-c['dip'];im=BEN.copy();dish(im,lp(136,160,ss(q,0,.2)),276,.37+.1*ss(q,0,1.2));a,m=PR['strip'];z=ss(t,c['notq'],c['notq']+.35);y=lp(-120,232,ss(q,-.08,.16));x=lp(92,70,z);an=lp(4,15,z);sh=np.zeros((H,W,3),np.uint8);k=put(sh,a,m,x+9,y+9,1.,an);shd(im,k,.5);put(im,a if z<.5 else u8(a*.72+30),m,x,y,1.,an);v,p=view(im,150,262,1.13);G_(v,t)
    if t>c['notq']:cross(v,t-c['notq'],16,120,112,190)
    LB(v,t,c['dip']+.04,c['notq']-.02,'A DIPSTICK','',None,RED);LB(v,t,c['notq'],c['bac']-.03,"ISN'T ENOUGH",'',None,RED);return v
def bact(t):
    q=t-c['bac'];im=BEN.copy();dish(im,138,250,.45+.7*ss(q,0,.5));v,p=view(im,146,250,1.14+.16*ss(q,0,.75));G_(v,t);LB(v,t,c['bac']+.04,c['abx']-.03,'BACTERIA?','',None,GO);return v
def tabs(t):
    q=t-c['abx'];im=BEN.copy();a,m=PR['box'];x=130;y=lp(-60,222,ss(q,-.1,.16));oval(im,x+12,290,116,16,.5);put(im,a,m,x,y+10,.86);T=PR['tabs']
    for i in range(5):
        z=q-.16-i*.07
        if z<0:continue
        u=min(1,z/.24);yy=lp(170,350+10*(i%2),u*u)-16*abs(math.sin(max(0,z-.24)*13))*math.exp(-max(0,z-.24)*7);oval(im,46+i*46+4,364+10*(i%2),24,7,.55);blit(im,*T[(i+(int(z*14) if u<1 else 0))%6],46+i*46,yy)
    v,p=view(im,140,266,1.13+.05*ss(q,0,1));G_(v,t);LB(v,t,c['abx']+.04,c['suit']-.03,'A SHORT','ANTIBIOTIC',None,GRN);return v
def cure(t):
    q=t-c['suit'];im,G=ureter(t,1.,PH(t),1.,FO(t));k=ss(q,.0,.25);fr=lp(-30,540,ss(q,.1,1.15));r=np.random.default_rng(4);climb(im,G,t,2.6,34,150,al=lambda y:1-cl((fr-y)/60),stop=190)
    for i in range(44):
        y=fr-r.uniform(0,520)+8*math.sin(t*2+i)
        if y<-5:continue
        j=int(cl(y,0,H-1));u=r.uniform(-.85,.85);w=G[1][j] if u<0 else G[2][j];ball(im,G[0][j]+u*max(2,w-5),y,4,MINTB,(6,40,60))
    v,p=view(im,*keys(t,[(c['suit'],(150,262,1.2)),(c['fv2'],(150,262,1.12))]));G_(v,t);LB(v,t,c['suit']+.04,c['fv2']-.03,'ONE THAT SUITS','PREGNANCY',None,GRN)
    if q>.9:tick(v,120,150,cl((q-.9)/.15),s=2.2)
    return v
# ------------------------------------------------ hospital across the river
def _hos():
    im=RIV.copy();n=nz(18,3,3.2);v=.06+.92*(Y/330)**1.5+.05*n;im[:]=ramp(np.clip(v,0,.99),hx('2c3a78 4a4e90 7a62a0 b07aa0 e0948c f8b478 ffd280'),.95);y1=352;k=Y>y1;q=(Y-y1)/168;w=.80-.75*np.clip(q,0,1)+.05*nz(3,9,7)+.3*np.exp(-((X-150)/(26+q*20))**2);im[k]=ramp(np.clip(w,0,.99),hx('10204a 1c3466 305088 5872a0 9a88a8 d8a094 f8c480 ffe49a'),.95)[k];k=(Y>338)&(Y<=y1);im[k]=ramp(np.clip(.6-.03*(Y-338)+.08*n,0,.99),hx('1c2a34 30443c 4a6248 6a8054'),.9)[k]
    for x,y,h,s in((18,346,150,1),(286,346,128,-1)):_palm(im,x,y,h,s,(24,34,44))
    return im
HB_=_hos();HB_=HB_.copy();_hm=HOS['m'];_o=cv2.dilate(_hm.astype(np.uint8),np.ones((3,3)))>0;HB_[_o]=INK;HB_[_hm]=HOS['im'][_hm]
def hosp(t):
    q=t-c['fv2'];z=ss(t,c['hos']-.2,c['hos']+.5);im=HB_.copy();k=(np.sin(Y*.7+1.6*np.sin(X/21+t*.8)+_rn*2-t*1.4)>.84)&(Y>356);im[k]=u8(im[k]*.7+np.array([255,220,170])*.34);g=np.hypot(X-HOS['pt']['door'][0],(Y-HOS['pt']['door'][1])*.9);k=(g<96)&(BB<.55*(.4+.6*z)*(1-g/96));im[k]=u8(im[k]*.7+np.array([255,206,110])*.38);sx,sy=HOS['pt']['sign'];txt(im,(int(sx)+1,int(sy)+1),'HOSPITAL',VT(32),(170,24,44),'mm')
    v,p=view(im,150,lp(258,266,z),lp(1.12,1.46,z));G_(v,t)
    if z<.5:chip(v,46,66,'therm',q-.08,True);chip(v,146,66,'side',t-c['fv2']-.42,True)
    LB(v,t,c['fv2']+.08,c['hos']-.03,'FEVER, OR PAIN','IN HER SIDE?',None,RED);LB(v,t,c['hos'],c['end']-.03,'HOSPITAL','THE SAME DAY',None,RED);return v
SC=[('hook',hook),('lab',lab),('nob',nosym),('ifs',alone),('fol',pipes),('sqz',squeeze),('rel',relax),('wom',lean),('riv',pond),('rch',reach),('fev',sick),('spl',spill),('bab',baby),('so',dont),('ear',early),('dip',dip),('bac',bact),('abx',tabs),('suit',cure),('fv2',hosp),('end',hook)]
C['hook']=0.;CK=[n for n,_ in SC[1:]]+['frk','pain']
def frame(t):
    f=hook
    for n,g in SC:
        if t>=c[n]:f=g
    v=f(t);
    if f in(sick,):edge(v,(214,40,50))
    return cuts(v,t,c,[k for k in CK if k!='rel'])
if __name__=='__main__':main('slowriver',frame,DUR,sys.argv)
