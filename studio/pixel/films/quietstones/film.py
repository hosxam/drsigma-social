"""Five quiet gallstones: trouble only when one sits in the exit. Ultrasound hook, the cut-open bag, a PAIN line as the score."""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietstones')
from scen import *
C,DUR=cues('quietstones',dict(found=('and found',0,-.05),why=('so why',0,-.08),bag=('the gallbladder is',0,-.08),under=('under the',0,-.05),stores=('it stores',0,-.08),eats=('when she',0,-.05),squ=('it squeezes',0,-.06),hers=('hers has',0,-.08),shuf=('they shuffle',0,-.06),feels=('and she feels',0,-.05),bec=('because a',0,-.08),exit=('a stone in the exit',0,-.07),eight=('about eight',0,-.06),these=('just like',0,-.06),risk=('and every',0,-.07),take=('why take',0,-.08),dont=('doesnt have',0,0),now=('now watch',0,-.08),rolls=('it rolls',0,-.05),plugs=('plugs the',0,-.02),shut=('bag squeezes',0,-.20),pain=('thats the pain',0,-.08),high=('high on',0,-.10),build=('building within',0,-.08),drops=('then the stone',0,-.08),fades=('it fades',0,-.05),deal=('that changes',0,-.08),again=('its likely',0,-.08),so=('so now',0,-.09),stop=('and pain',0,-.07),fever=('or comes',0,-.07),yellow=('or yellow',0,-.08),hosp=('hospital',0,-.10),today=('today',0,-.04),but=('but no',0,-.09),nof=('no fever',0,-.05),sleep=('let sleeping',0,-.09),lie=('lie',0,0)),tail=1.35)
c=C;LOOP=c['lie']+.42;VIO=(150,96,210);AMB=(230,160,30)
# ---------------------------------------------- the score: pain, one line for the whole film
def painf(x):
    if x<c['again']:
        r=float(ss(x,c['shut']+.15,c['build']+.75));return r*(1-float(ss(x,c['drops']+.45,c['fades']+.45)))*(1+.04*math.sin(x*11))
    if x<c['so']:return .85*float(ss(x,c['again']+.45,c['so']-.1))
    if x<c['hosp']:return float(ss(x,c['stop']-.6,c['stop']+.1))*(.95+.05*math.sin(x*12))
    return 0.
# ---------------------------------------------- squeeze, block, stones
def bump(t,a,b,u=.35,d=.4):return float(ss(t,a,a+u)*(1-ss(t,b-d,b)))
def sqf(t):
    if t<c['shuf']:return bump(t,c['squ']+.05,c['hers']+.15,.45,.3)
    if t<c['bec']:return .55*bump(t,c['shuf'],c['feels']+.3)
    if t<c['now']:return .25*max(0,math.sin((t-c['these'])*3))*(t>c['these'])
    if t<c['shut']:return .55*float(ss(t,c['rolls'],c['plugs']+.2))
    if t<c['deal']:return max(.35,.75+.25*math.sin((t-c['shut'])*7.))*float(1-ss(t,c['drops']+.05,c['drops']+.5))
    if t<c['so']:return .9*float(ss(t,c['again']+.45,c['again']+.8))
    return 0.
def bkf(t):return int(c['plugs']+.12<=t<c['drops']+.12 or c['again']+.52<=t<c['so']+.2)
_FL=np.cumsum([ (.05+1.9*max(0,sqf(i/60)-sqf(i/60-.05))*8*(1-bkf(i/60)) +.10*sqf(i/60)*(1-bkf(i/60)))/60 for i in range(int((DUR+1)*60))])
flow=lambda t:float(_FL[int(cl(t*60,0,len(_FL)-1))])
PATH=np.concatenate([AX0,CY0[:4]])
def along(a,b,q):
    """from point a up the middle of the bag to the plug"""
    i0=int(np.hypot(*(PATH-np.array(a)).T).argmin());j=lp(i0,len(PATH)-1,q);k=int(min(j,len(PATH)-2));p=PATH[k]*(1-(j-k))+PATH[k+1]*(j-k);off=(np.array(a)-PATH[i0])*(1-min(1,q*2.2));return p+off
G0=(118.,308.)
def gold(t):
    if c['rolls']-.02<=t<c['drops']+.10:
        q=float(ss(t,c['rolls'],c['plugs']+.18));p=along(G0,0,q);w=1.3*math.sin(t*23)*(t>c['shut']);return (p[0]+w*.7,p[1]-abs(w)*.6)
    if c['drops']+.10<=t<c['drops']+.62:q=1-.62*float(cl((t-c['drops']-.10)/.52))**1.5;return tuple(along(G0,0,q))
    if c['again']<=t<c['so']+.3:
        q=float(ss(t,c['again']+.02,c['again']+.60));p=along(G0,0,q);return (p[0]+math.sin(t*23)*(q>=1),p[1])
def slosh(t):
    s=0.
    if c['shuf']<=t<c['bec']-.3:s=3600*math.sin((t-c['shuf'])*12)*math.exp(-(t-c['shuf'])*1.5)
    if c['these']<=t<c['these']+.5:s=1500*math.sin((t-c['these'])*12)
    return s
SPN=[c['hers']+.20+.26*i for i in range(5)]
def mk(ev,f):
    p=Q+'a/'+f+'.pkl';key=json.dumps(['v3',c,ev['p0'],ev['spawn']])
    if os.path.exists(p):
        o=pickle.load(open(p,'rb'))
        if o[0]==key:return o[1]
    s=Sim(ev,ST['R']);pickle.dump((key,s),open(p,'wb'));return s
import scen;Sim=scen.Sim
S1=mk(dict(t0=c['hers'],t1=c['so']+.4,p0=[(150,196),(142,206),(148,200),(140,210),(146,204)],spawn=SPN,sq=sqf,bk=bkf,gold=gold,slosh=slosh),'sim1')
S2=mk(dict(t0=c['sleep']-.15,t1=DUR+.1,p0=[(96,262),(128,252),(110,226),(134,214),(120,196)],spawn=[0]*5,sq=lambda t:0.,bk=lambda t:0,gold=lambda t:None,slosh=lambda t:0.),'sim2')
def bagv(t,num=None,hot=0.):
    S=S1 if t<c['so']+.4 else S2;act=[t>=q for q in SPN] if t<c['so']+1 else [True]*5;shut=bkf(t)==1
    st=None if t<c['hers'] else (*S.at(t),act);return section(t,sqf(t),bkf(t),flow(t),st,shut,hot=hot)
vw=view
SCL=(.62,.62)
def ring(v,p,x,y,r,t,t0,col=(255,226,120),z=1.):
    q=t-t0
    for d in(0,.35):
        k=(q-d)%.9/.9
        if q>d:cv2.circle(v,p(x,y),int(r*(1+.55*k)*z),INK,4);cv2.circle(v,p(x,y),int(r*(1+.55*k)*z),col,2)
def num(v,x,y,n,q):
    if q<=0:return
    r=int(12*min(1,q/.1)*(1+.3*max(0,1-q/.25)));cv2.circle(v,(x,y),r+2,INK,-1);cv2.circle(v,(x,y),r,(246,241,226),-1)
    if q>.06:txt(v,(x+1,y),str(n),VT(32),(30,20,40),'mm')
def px(t):
    """the probe slides in from the side, settles over the bag"""
    if t<LOOP:return 150-120*(1-float(ss(t,-.25,.34)))+16*math.sin(max(0,t-.34)*2.2)*math.exp(-max(0,t-.34)*.5)
    return lp(-60,PX0,float(ss(t,LOOP,DUR-.05)))
PX0=px(0.)
def rat(t):return math.exp(-max(0,t-.30)*2.6)*(t>.26)+(.9*math.exp(-(t-c['found'])*3) if t>c['found'] else 0)
def arrows(v,p,t,q,out=False):
    """the wall pushes in"""
    if q<=0:return
    P,R=bag(sqf(t),bkf(t));w=4*math.sin(t*9)
    for i in(6,22,36):
        i=min(i,NB-2);d=P[i+1]-P[i-1];d/=np.hypot(*d);nn=np.array([-d[1],d[0]])
        for s in(-1,1):
            a=P[i]+nn*s*(R[i]+36+w);b=P[i]+nn*s*(R[i]+17+w);x0,y0=p(*a);x1,y1=p(*b);u=np.array([x1-x0,y1-y0],float);u/=np.hypot(*u)+1e-6;m=np.array([-u[1],u[0]]);A=np.array([x0,y0],float);B=np.array([x1,y1],float);poly=np.array([A+m*3,B-u*9+m*3,B-u*9+m*9,B,B-u*9-m*9,B-u*9-m*3,A-m*3]).astype(np.int32);cv2.fillPoly(v,[poly],(255,214,90));cv2.polylines(v,[poly],True,INK,2)
def frame(t):
    t=float(t);bar=0.;v=None
    if t<c['why']:
        a=c['found'];im,P=scan(t,px(t),rat(t),1. if t>.12 else .02+t*8);dx,dy=shake(t-.30,6);v,p=vw(im,*(lambda k:(k[0]+dx,k[1]+dy,k[2]))(keys(t,[(0,(150,238,1.11)),(a-.1,(150,240,1.13)),(a+.55,(150,282,1.62)),(c['why'],(150,284,1.74))])))
        if t>a+.45:
            for i,(x,y,r) in enumerate(P):
                q=t-(a+.45+.09*i)
                if q>0:X0,Y0=p(x,y);cv2.circle(v,(X0,Y0),int((r+6+10*max(0,1-q/.15))*1.6),(255,206,80),2)
        LB(v,t,-.3,a-.04,'SCANNED FOR','SOMETHING ELSE',None,CY,372);LB(v,t,a,c['why']-.04,'STONES IN HER','GALLBLADDER',None,AMB,366)
    elif t<c['bag']:
        a=c['why'];im=THEA.copy();q=cl((t-a+.05)/.62);x=lp(430,160,1-(1-q)**2.2);d=PR['stand'];k=t-a-.57;w=3.2*math.exp(-k*5)*math.sin(k*34) if k>0 else -2.5*(1-q);cv2.ellipse(im,(int(x),466),(96,11),0,0,360,(10,14,30),-1);shadow(im,d['m'],x,300,1.,0,12);put(im,d['im'],d['m'],x,290,1.,w)
        dx,dy=shake(k,4);v,p=vw(im,*(lambda z:(z[0]+dx,z[1]+dy,z[2]))(keys(t,[(a,(150,262,1.11)),(a+.7,(150,262,1.14)),(c['bag'],(162,214,1.36))])));LB(v,t,a+.03,c['bag']-.04,'WHY DOES NOBODY','BOOK THE OP?',None,RED,340)
    elif t<c['stores']:
        a,u=c['bag'],c['under']
        if t<u-.05:im=torso(t,float(ss(t,a+.35,a+1.05)));v,p=vw(im,*keys(t,[(a,(150,302,1.11)),(a+.75,(146,302,1.13)),(u-.05,(104,376,2.3))]));LB(v,t,a+.03,u-.09,'GALLBLADDER:','A SMALL BAG',None,GRN)
        else:
            im=SEC['bg'].copy();m=LIV['far']['full'];s=np.roll(np.roll(m['m'],9,0),7,1);im[s]=(im[s]*.5).astype(np.uint8);im[m['m']]=m['im'][m['m']];v,p=vw(im,*keys(t,[(u-.05,(124,244,1.15)),(c['stores'],(104,290,1.9))]));LB(v,t,u,c['stores']-.04,'UNDER','THE LIVER',None,GRN)
    elif t<c['eats']:
        a=c['stores'];im=bagv(t);q=float(ss(t,a+.10,a+.55))
        if q<1:                                            # the front of the bag wipes away
            g=LIV['near']['gb'];k=g['m']&(Y>lp(40,420,q)+4*n6);im[k]=g['im'][k];e=g['m']&(np.abs(Y-lp(40,420,q)-4*n6)<2);im[e]=(255,250,190)
        v,p=vw(im,*keys(t,[(a,(120,262,1.42)),(c['eats'],(132,264,1.18))]));LB(v,t,a+.03,c['eats']-.04,'IT STORES','BILE',None,(150,170,30))
    elif t<c['squ']:
        a=c['eats'];im=ROOM.copy();im=np.clip(ramp(np.clip(.52+.10*np.sin(Y*.10+2*n20)+.05*n2+.10*np.sin(X*.02+n20),0,.99),hx('2a1408 4c260e 743e18 9c5c28 c07e42 dea468'),.8),0,255).astype(np.uint8);d=PR['plate'];y=lp(330,238,float(ss(t,a-.1,a+.25)));shadow(im,d['m'],150,y,1.,0,14);put(im,d['im'],d['m'],150,y,1.);steam(im,t,140,y-52);v,p=vw(im,150,238,lp(1.12,1.24,ss(t,a,c['squ'])));LB(v,t,a+.02,c['squ']-.03,'SHE EATS...','',None,AMB)
    elif t<c['hers']:
        a=c['squ'];im=bagv(t);v,p=vw(im,*keys(t,[(a,(140,250,1.13)),(c['hers'],(160,240,1.20))]));arrows(v,p,t,sqf(t)>.15);LB(v,t,a+.02,c['hers']-.04,'IT SQUEEZES','',None,(150,170,30))
    elif t<c['feels']:
        a=c['hers'];bar=float(ss(t,a+.05,a+.25));im=bagv(t);v,p=vw(im,*keys(t,[(a,(140,250,1.14)),(a+.35,(116,312,1.62)),(c['shuf'],(112,320,1.72)),(c['feels'],(114,316,1.62))]))
        pos,_=S1.at(t)
        for i in range(5):
            q=t-SPN[i]-.18
            if 0<q and t<c['shuf']+.02:x,y=p(*pos[i]);num(v,x,y,i+1,q)
        LB(v,t,a+.05,c['shuf']-.04,'HERS HAS','FIVE STONES',None,AMB);LB(v,t,c['shuf'],c['feels']-.03,'THEY SHUFFLE','',None,AMB)
    elif t<c['bec']:
        a=c['feels'];bar=1;v,p=vw(face(t,smile=.9,o=.74),*keys(t,[(a,(150,236,1.12)),(c['bec'],(150,226,1.30))]));LB(v,t,a+.02,c['bec']-.04,'SHE FEELS','NOTHING',None,GRN)
    elif t<c['eight']:
        a,e=c['bec'],c['exit'];bar=1;im=bagv(t)
        if t>e+.25:
            q=.5+.5*math.sin((t-e)*8);f=ST['s'][4][int(t*7)%24];put(im,f[0],f[1],PLUG[0],PLUG[1],1.,0,.35+.4*q)
        v,p=vw(im,*keys(t,[(a,(112,320,1.70)),(e-.05,(116,312,1.50)),(e+.40,(168,152,1.85)),(c['eight'],(168,150,2.0))]))
        if t<e:x,y=p(106,250);tick(v,x,y,t-a-.75,1.5)
        else:x,y=p(*PLUG);ring(v,p,*PLUG,17,t,e+.32,(255,80,80),1.9)
        LB(v,t,a+.03,e-.04,'IN THE BAG:','NO TROUBLE',None,GRN);LB(v,t,e,c['eight']-.03,'IN THE EXIT:','TROUBLE',None,RED)
    elif t<c['these']:
        a=c['eight'];im=VEL.copy();bar=1
        for i in range(10):
            x=82+(i//5)*136;y=104+(i%5)*49;y=int(y+ (1-float(ss(t,a-.05+.03*i,a+.12+.03*i)))*-60);hot=i in(3,9);g=float(ss(t,a+.42+.05*i,a+.62+.05*i));f=ST['big'][i if not hot else (8 if i==3 else 9)][int(t*4)%8 if (hot and g>.5) else 2]
            if not hot:f=ST['big'][i%8][2]
            shadow(im,f[1],x,y,1.0,0,9);A=f[0]
            if not hot and g>0:gg=(A@np.array([.3,.59,.11]))[...,None]*np.array([.62,.60,.80]);A=(A*(1-g)+gg*g).astype(np.uint8)
            if hot and g>.5:
                k=np.hypot(X-x,Y-y);kk=(k<44+4*math.sin(t*9))&(BB<.55*np.exp(-(k/30)**2)*1.7);im[kk]=(255,120,70)
            put(im,A,f[1],x,y+(2*math.sin(t*14+i) if hot and g>.5 else 0),1.0,0)
        v,p=vw(im,*keys(t,[(a,(150,236,1.12)),(c['these'],(150,232,1.17))]))
        for i in range(10):
            if i not in(3,9) and t>a+.7+.05*i:x,y=p(82+(i//5)*136+27,104+(i%5)*49-10);zzz(v,x,y,t+i*.37,1)
        LB(v,t,a+.03,c['these']-.04,'ABOUT 8 IN 10','STAY SILENT',None,VIO)
    elif t<c['risk']:
        a=c['these'];bar=1;v,p=vw(bagv(t),*keys(t,[(a,(118,308,1.45)),(c['risk'],(114,316,1.62))]));x,y=p(112,262);zzz(v,x,y,t,3);LB(v,t,a+.02,c['risk']-.04,'JUST LIKE','THESE',None,VIO)
    elif t<c['take']:
        a=c['risk'];im=THEA.copy();d=PR['tray'];q=float(ss(t,a-.1,a+.35));y=lp(420,262,q);shadow(im,d['m'],150,y,1.,0,16);put(im,d['im'],d['m'],150,y,1.);gx=int((t-a)*300)-40;k=(np.abs(X-(Y-262)*.4-gx)<7)&(im.min(2)>190)&(Y>150);im[k]=255;v,p=vw(im,*keys(t,[(a,(150,226,1.12)),(c['take'],(178,266,1.55))]));LB(v,t,a+.03,c['take']-.04,'EVERY OPERATION','HAS A RISK',None,RED)
    elif t<c['now']:
        a=c['take'];bar=1;v,p=vw(face(t,smile=.35,o=.80,gaze=(.10,.0)),*keys(t,[(a,(150,226,1.24)),(c['now'],(150,220,1.36))]));q=t-c['dont']-.02;b=card(v,t-a-.03,'TAKE IT OUT','ANYWAY?',330)
        if q>0:cross(v,q,*b)
    elif t<c['pain']:
        a,r,g,s=c['now'],c['rolls'],c['plugs'],c['shut'];bar=1;dx,dy=shake(t-g-.16,6);pos,_=S1.at(t);hot=1 if t<g else 0;im=bagv(t,hot=hot);gx,gy=pos[4]
        k=keys(t,[(a,(114,318,1.62)),(r-.05,(gx,gy+8,2.0)),(g+.1,(162,158,1.95)),(s-.02,(164,160,1.9)),(s+.40,(136,266,1.12)),(c['pain'],(134,265,1.15))]);v,p=vw(im,k[0]+dx,k[1]+dy,k[2])
        if g+.16<t<g+.42:x,y=p(*PLUG);[cv2.line(v,(int(x+math.cos(u)*22),int(y+math.sin(u)*22)),(int(x+math.cos(u)*(34+60*(t-g-.16))),int(y+math.sin(u)*(34+60*(t-g-.16)))),(255,240,160),3) for u in np.arange(0,6.28,.785)]
        if t>s+.3:arrows(v,p,t,1);ring(v,p,*PLUG,15,t,s+.3,(255,80,80),1.2)
        LB(v,t,a+.02,r-.04,'NOW WATCH','THIS ONE',None,AMB);LB(v,t,r,g-.03,'IT ROLLS UP','',None,AMB);LB(v,t,g,s-.04,'IT PLUGS','THE WAY OUT',None,RED);LB(v,t,s,c['pain']-.04,'SQUEEZING','A SHUT DOOR',None,RED)
        if t>s+.3:edge(v,(150,20,34))
    elif t<c['high']:
        a=c['pain'];bar=1;j=1.5*math.sin(t*31);v,p=vw(face(t,worry=1.,o=.30,smile=-.40,pale=.35),150+j,232,lp(1.30,1.44,ss(t,a,c['high'])));edge(v,(200,24,40));LB(v,t,a+.02,c['high']-.03,"THAT'S",'THE PAIN')
    elif t<c['build']:
        a=c['high'];bar=1;v,p=vw(torso(t,1.,1.,1.,-.35,.35),*keys(t,[(a,(150,302,1.12)),(c['build'],(122,346,1.50))]));LB(v,t,a+.02,c['build']-.04,'HIGH ON','THE RIGHT',None,RED)
    elif t<c['drops']:
        a=c['build'];bar=1;v,p=vw(bagv(t),*keys(t,[(a,(150,266,1.12)),(c['drops'],(146,264,1.16))]));arrows(v,p,t,1);ring(v,p,*PLUG,15,t,a-1,(255,80,80),1.2);q=float(ss(t,a-.05,a+.12));h=cl((t-a-.05)/(c['drops']-a-.2));x,y=218,int(lp(520,288,q));clock(v,x,y,42,0+h,(246,241,226));pie(v,x,y,42,h,(255,150,110));clock_h(v,x,y,42,h);edge(v,(200,24,40));LB(v,t,a+.02,c['drops']-.04,'IT BUILDS WITHIN','THE HOUR',None,RED)
    elif t<c['deal']:
        a,f=c['drops'],c['fades'];bar=1;v,p=vw(bagv(t),*keys(t,[(a,(160,170,1.85)),(a+.40,(136,270,1.30)),(c['deal'],(122,304,1.42))]));LB(v,t,a+.02,f-.04,'IT DROPS BACK','',None,GRN);LB(v,t,f,c['deal']-.03,'AND IT FADES','',None,GRN)
    elif t<c['again']:
        a=c['deal'];bar=1;v,p=vw(face(t,worry=.55,o=.95,gaze=(-.05,-.06)),*keys(t,[(a,(150,226,1.24)),(c['again'],(150,216,1.42))]));LB(v,t,a+.02,c['again']-.04,'THAT CHANGES','THE DEAL',None,AMB)
    elif t<c['so']:
        a=c['again'];bar=1;pos,_=S1.at(t);dx,dy=shake(t-a-.58,6);v,p=vw(bagv(t,hot=1),*(lambda k:(k[0]+dx,k[1]+dy,k[2]))(keys(t,[(a,(126,300,1.36)),(a+.55,(140,256,1.22)),(c['so'],(140,264,1.15))])))
        if t>a+.6:ring(v,p,*PLUG,15,t,a+.6,(255,80,80),1.4);arrows(v,p,t,1);edge(v,(150,20,34))
        LB(v,t,a+.02,c['so']-.04,'LIKELY TO','HURT AGAIN',None,RED)
    elif t<c['stop']:
        a=c['so'];im=SEC['bg'].copy();N=LIV['near'];L=N['nogb'];im[L['m']]=L['im'][L['m']];u=float(ss(t,a+.62,c['stop']-.02));cp=[(186,121),(206,116)];g=N['gb'];sep=t>a+.60
        lft=g['m']&(X<196) ;rgt=g['m']&~lft
        im[rgt]=g['im'][rgt];ox,oy=-120*u*u,-330*u**1.6
        A=cv2.getRotationMatrix2D((110,250),14*u,1+.30*u);A[0,2]+=ox;A[1,2]+=oy;ga=cv2.warpAffine(g['im'],A,(W,H),flags=0);gm=cv2.warpAffine(lft.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(gm,int(9+12*u),0),int(7+6*u),1)&~gm&(BB<.8);im[s]=(im[s]*.5).astype(np.uint8);im[gm]=ga[gm];tf=lambda x,y:(A[0,0]*x+A[0,1]*y+A[0,2],A[1,0]*x+A[1,1]*y+A[1,2])
        x,y=tf(*cp[0]);clip(im,x,y,1.30-math.radians(14*u),t-a-.18);clip(im,*cp[1],1.75,t-a-.34)
        x,y=tf(140,186);h=float(ss(t,a-.05,a+.16));grasp(im,x-60*(1-h),y-130*(1-h),t>a+.17,24,1.05+.3*u)
        if 0<t-a-.60<.2:q=(t-a-.6)/.2;[cv2.line(im,(int(196+math.cos(w)*(4+14*q)),int(118+math.sin(w)*(4+14*q))),(int(196+math.cos(w)*(9+24*q)),int(118+math.sin(w)*(9+24*q))),(255,255,230),2) for w in np.arange(.3,6.5,1.05)]
        v,p=vw(im,*keys(t,[(a,(160,170,1.65)),(a+.55,(158,174,1.55)),(c['stop'],(150,262,1.14))]));LB(v,t,a+.02,c['stop']-.04,'NOW TAKE THE','GALLBLADDER OUT',None,GRN)
    elif t<c['but']:
        a,f,y_,h=c['stop'],c['fever'],c['yellow'],c['hosp']
        if t<f:
            im=ramp(np.clip(.34+.08*n20+.03*n2+.22*np.exp(-(((X-110)/120)**2+((Y-180)/150)**2)),0,.99),hx('14060e 2c0c18 4c1420 76222a a43a34 d05e44'),.9).astype(np.uint8);clock(im,150,236,92,2+(t-a)*3.4);v,p=vw(im,150+1.2*math.sin(t*37),238,lp(1.12,1.2,ss(t,a,f)));bar=1;LB(v,t,a+.02,f-.04,'PAIN THAT',"WON'T STOP")
        elif t<y_:v,p=vw(thermo(t,float(ss(t,f+.05,y_-.25))),*keys(t,[(f,(150,250,1.12)),(y_,(150,232,1.22))]));LB(v,t,f+.02,y_-.04,'OR WITH','A FEVER')
        elif t<h:v,p=vw(face(t,'eye',worry=.7,o=.95,yel=float(ss(t,y_-.05,y_+.35))),*keys(t,[(y_,(150,250,1.12)),(h,(150,252,1.42))]));LB(v,t,y_+.02,h-.04,'OR YELLOW EYES','',None,AMB)
        else:v,p=vw(doors(t,float(ss(t,h+.15,h+.55))),*keys(t,[(h,(150,250,1.12)),(c['today'],(150,272,1.25)),(c['but'],(150,290,1.5))]));LB(v,t,h+.02,c['today']-.02,'HOSPITAL','');LB(v,t,c['today'],c['but']-.03,'TODAY','')
        n=[a,f,y_]
        if t<h or True:
            for i,q0 in enumerate(n):flag(v,132+i*41,62 if t>=f or bar==0 else 104,t+i,t-q0-.08)
    elif t<c['sleep']:
        a,b=c['but'],c['nof'];bar=float(ss(t,a,a+.15));v,p=vw(face(t,smile=.65,o=.78),*keys(t,[(a,(150,236,1.14)),(c['sleep'],(150,226,1.28))]));LB(v,t,a+.02,b-.03,'NO PAIN','',None,GRN);LB(v,t,b,c['sleep']-.03,'NO PAIN,','NO FEVER?',None,GRN);tick(v,206,92,t-a-.25,1.3);tick(v,238,92,t-b-.2,1.3)
    elif t<LOOP:
        a=c['sleep'];bar=1;v,p=vw(bagv(t),*keys(t,[(a,(124,290,1.28)),(LOOP,(112,316,1.66))]))
        if t>a+.55:x,y=p(110,266);zzz(v,x,y,t,3)
        LB(v,t,a+.03,LOOP-.04,'LET SLEEPING','STONES LIE',None,VIO)
    else:
        im,_=scan(t,px(t),0.,float(ss(t,LOOP+.05,LOOP+.45))*.98+.02 if t<DUR-.12 else .02);v,p=vw(im,150,238,1.11);LB(v,t,LOOP+.10,DUR+.5,'NO SYMPTOMS:','REASSURE',None,GRN,372)
    if bar:painbar(v,t,painf,bar)
    return cuts(v,t,c,['why','bag',c['under']-.05,'stores','eats','squ','hers','feels','bec','eight','these','risk','take','now','pain','high','build','drops','deal','again','so','stop','fever','yellow','hosp','but','sleep',LOOP])
def clock_h(v,x,y,r,h):
    a=2*math.pi*h;p=lambda a,q:(int(round(x+math.sin(a)*q)),int(round(y-math.cos(a)*q)));cv2.line(v,(x,y),p(h*math.pi/6,r*.42),(12,14,22),4);cv2.line(v,(x,y),p(a,r*.70),(214,40,50),3);cv2.circle(v,(x,y),3,(12,14,22),-1)
if __name__=='__main__':main('quietstones',frame,DUR,sys.argv)
