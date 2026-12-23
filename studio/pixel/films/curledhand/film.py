"""Two days after her thyroid came out, her hand curls shut. The calcium column is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/curledhand']
from scen import *
C,DUR=cues('curledhand',dict(two=('two days',0,-.08),lips=('her lips',0,-.08),hand=('and her hand',0,-.06),what=('what happened',0,-.06),look=('look behind',0,-.10),was=('was four',0,.05),four=('four tiny',0,-.06),rice=('about the size',0,-.06),keep=('they keep',0,-.10),some=('some were',0,-.10),came=('or came',0,-.04),drain=('so the calcium',0,-.10),but=('but why',0,-.10),nerve=('look at a',0,-.08),stand=('calcium stands',0,-.06),keeps=('and keeps',0,-.06),take=('take it',0,-.06),open=('gates open',0,-.04),fires=('the nerve fires',0,-.06),first=('first she',0,-.10),tips=('in the fingertips',0,-.08),cramp=('then the muscles',0,-.10),anx=('is it',0,-.10),tap=('tap her',0,-.10),front=('in front',0,-.05),twitch=('it twitches',0,-.08),heart=('the heart needs',0,-.10),trace=('so get',0,-.10),meas=('and measure',0,-.08),tabs=('tablets',0,-.08),slow=('too slow',0,-.04),gluc=('she needs',0,-.10),slowly=('slowly',0,-.24),vein=('into a',0,.28),mon=('with her',0,.18),now=('now watch',0,-.10),one=('one finger',0,-.04),then=('then the next',0,-.04)),tail=1.15)
c=C;LOOP=round(DUR-.16,3)
HK=[(0,.80),(c['drain'],.80),(c['but']-.1,.22),(c['nerve'],.22),(c['nerve']+.1,.80),(c['take']+.05,.80),(c['take']+.95,.22),(c['slowly'],.22),(c['mon'],.46),(c['now'],.62),(c['one']+.5,.80),(DUR,.84)]
LV=lambda t:float(np.interp(t,[a for a,_ in HK],[b for _,b in HK]))
def L_(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
def relq(t):
    """index of the opening frame, one finger after another"""
    a=c['one'];S_=[(a+.02,a+.42),(c['then']+.02,c['then']+.36),(c['then']+.42,c['then']+.70),(c['then']+.66,c['then']+.92),(c['then']+.90,DUR-.12)]
    k=0
    for i,(p,q) in enumerate(S_):
        u=ss(t,p,q)
        if u>0:k=i*5+int(round(u*5))
    return k
def openhand(t):k=relq(t);return CU[-1] if k==0 else RL[k-1]
def frame(t):
    t=float(t)
    if t<c['two']:                                           # the hand shuts at once
        q=ss(t,.06,.46);im=hero(t,curlf(q),1.*(t>.4),dy=62)
        dx,dy=shake(t-.44,3);z=keys(t,[(0,(150,262,1.12)),(.5,(156,268,1.24)),(c['two'],(150,262,1.14))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);L_(v,t,.05,.98 and c['two'],'HER THYROID','CAME OUT FINE',None,GR,30)
    elif t<c['lips']:
        a=c['two'];v,p=view(hero(t,CU[-1],1.),*keys(t,[(a,(150,262,1.16)),(c['lips'],(130,240,1.3))]));day(v,t,a+.05,1 if t<a+.36 else 2,190,74);L_(v,t,'two','lips','TWO DAYS LATER','',None,GOLD,24)
    elif t<c['hand']:
        a=c['lips'];x,y=facepx('F',-.0075,.6985);im=close('F',t,worry=.8,gaze=(0,-.05),lipglow=ss(t,a+.25,a+.5));v,p=view(im,*keys(t,[(a,(150,190,1.2)),(a+.5,(x,y-20,1.9)),(c['hand'],(x,y-14,2.1))]));L_(v,t,'lips','hand','HER LIPS','ARE TINGLING',None,GOLD)
    elif t<c['look']:
        a=c['hand'];b=c['what'];k=ss(t,a+.12,c['what']-.35) if t<b else 1
        if t<b:v,p=view(study(t,curlf(k),shake_=k,bg=ROOM2),*keys(t,[(a,(150,190,1.12)),(b,(176,262,1.55))]));L_(v,t,'hand','what','HER HAND IS','CURLING SHUT',None,RED,30)
        else:v,p=view(hero(t,CU[-1],1.,worry=.9),*keys(t,[(b,(150,258,1.14)),(c['look'],(132,214,1.34))]));L_(v,t,'what','look','WHAT HAPPENED?','',None,RED,30)
    elif t<c['keep']:                                        # walk round behind it
        a=c['look'];f=c['four'];yaw=lp(0,180,ss(t,a+.10,a+1.45));th=1-.45*ss(t,c['was']-.9,c['was']-.4) if t<c['was'] else .55*(1-ss(t,c['was']-.1,f+.05));gh=t>c['was']-.75
        im,P=neck(t,yaw,max(0,th),gh,ss(t,f-.1,f+.3));R_=c['rice']
        if t>R_:
            u=ss(t,R_,R_+.25);x,y=P[2];paste(im,*RICE,lp(330,x+13,u),y-34)
        z=keys(t,[(a,(150,250,1.12)),(a+1.45,(150,250,1.2)),(f,(150,262,1.3)),(R_-.05,(150,262,1.42)),(R_+.35,(P[2][0]+8,P[2][1]-4,2.7)),(c['keep'],(P[2][0]+9,P[2][1]-3,3.1))]);v,p=view(im,*z)
        if f<t<R_:
            for j in range(4):
                q=t-f-.10*j
                if 0<q<.6:x,y=p(*P[j]);cv2.circle(v,(x,y),int(12+34*q),(255,240,180),2)
        L_(v,t,'look','four','LOOK BEHIND','THE THYROID' if t<c['was']-.75 else 'WHERE IT WAS',None,GOLD);L_(v,t,'four','rice','FOUR TINY GLANDS','',None,GOLD);L_(v,t,'rice','keep','THE SIZE OF','A GRAIN OF RICE',None,GOLD)
    elif t<c['some']:
        a=c['keep'];v,p=view(blood(t,.8),*keys(t,[(a,(150,190,1.5)),(c['some'],(150,206,1.24))]));hud(v,t,a+.1,LV(t));L_(v,t,'keep','some','THEY KEEP CALCIUM','IN HER BLOOD',p(150,150) if t>a+.4 else None,GR)
    elif t<c['drain']:
        a=c['some'];b=c['came'];br=(ss(t,a+.15,a+.45),0,ss(t,a+.35,a+.65),0);l=ss(t,b+.12,b+.95)**1.3
        im,P=neck(t,180,.60,True,.8,br,l,3);v,p=view(im,*keys(t,[(a,(150,250,1.34)),(b,(150,254,1.28)),(c['drain'],(150,240,1.16))]));hud(v,t,0,LV(t))
        if t<b:
            for j in(0,2):x,y=p(*P[j]);q=t-a-.25-.2*(j>0);[cv2.circle(v,(x,y),int(8+60*q),(226,90,140),2)] if 0<q<.4 else None
        L_(v,t,'some','came','SOME GOT','BRUISED',None,RED);L_(v,t,'came','drain','SOME LEFT WITH','THE THYROID',None,RED)
    elif t<c['but']:
        a=c['drain'];q=cl((t-a)/(c['but']-a-.1));v,p=view(blood(t,LV(t)*1.0,.8,q),*keys(t,[(a,(150,200,1.24)),(c['but'],(150,226,1.14))]));hud(v,t,0,LV(t));day(v,t,a+.05,1 if t<a+.75 else 2);L_(v,t,'drain','but','THE CALCIUM','DRAINS AWAY',None,RED)
    elif t<c['nerve']:
        a=c['but'];im=study(t,CU[-1],ss(t,a+.25,a+.95),shake_=1.);w=CU[-1]['wr'];v,p=view(im,*keys(t,[(a,(160,262,1.2)),(c['nerve']-.2,(150,280,1.45)),(c['nerve'],(w[0],w[1]+44,4.6))]));hud(v,t,0,LV(t));L_(v,t,'but','nerve','WHY THE HAND?','',None,RED,366,.2)
    elif t<c['first']:                                       # the gates
        a=c['nerve'];g=1-ss(t,c['take']+.05,c['take']+.75) if t>c['take'] else 1.;op=[0,0,0];fi=0.
        if t>c['open']:op=[max(0,ss(t,c['open']+.12*i,c['open']+.12*i+.14)*(.70+.30*math.sin(t*23+i*2.4))) for i in range(3)];fi=ss(t,c['open']+.35,c['fires'])
        elif t>c['take']+.5:op=[.22*max(0,math.sin(t*31+i*2)) for i in range(3)]
        dx,dy=(1.5*math.sin(t*47)*fi,1.5*math.cos(t*39)*fi);z=keys(t,[(a,(150,250,2.4)),(a+.5,(150,254,1.5)),(c['stand'],(150,240,1.3)),(c['stand']+.4,(150,214,1.9)),(c['keeps'],(150,226,1.5)),(c['take'],(150,236,1.3)),(c['open'],(150,256,1.16)),(c['fires'],(150,270,1.3)),(c['first'],(150,290,1.16))]);v,p=view(gates(t,g,op,fi),z[0]+dx,z[1]+dy,z[2]);hud(v,t,c['take']-.15,LV(t))
        L_(v,t,'nerve','stand','LOOK AT A NERVE','',None,GOLD);L_(v,t,'stand','keeps','CALCIUM GUARDS','ITS GATES',p(150,206),GR);L_(v,t,'keeps','take','AND KEEPS THEM','STEADY',None,GR);L_(v,t,'take','open','TAKE IT AWAY','',None,RED);L_(v,t,'open','fires','GATES OPEN','AT NOTHING',None,RED);L_(v,t,'fires','first','THE NERVE FIRES','BY ITSELF',None,RED)
    elif t<c['anx']:                                         # lips, fingertips, hand
        a=c['first'];b=c['tips'];d=c['cramp']
        if t<b:x,y=facepx('F',-.0075,.6985);v,p=view(close('F',t,worry=.8,gaze=(.02,-.1),lipglow=ss(t,a+.5,a+.9)),*keys(t,[(a,(150,184,1.16)),(b,(x,y-10,1.8))]));L_(v,t,'first','tips','FIRST: ROUND','THE MOUTH',None,GOLD)
        elif t<d:v,p=view(study(t,CU[2],.0,ss(t,b,b+.2),shake_=.4),*keys(t,[(b,(170,190,1.2)),(d,(196,150,1.6))]));L_(v,t,'tips','cramp','THEN: THE','FINGERTIPS',None,GOLD)
        else:v,p=view(study(t,curlf(.17+.83*ss(t,d+.05,d+.5)),0,0,ss(t,d,d+.2),1.,sl=False),*keys(t,[(d,(170,220,1.2)),(c['anx'],(150,280,1.34))]));L_(v,t,'cramp','anx','THEN THE MUSCLES','CRAMP',None,RED)
        hud(v,t,b+.1,LV(t))
    elif t<c['tap']:
        a=c['anx'];v,p=view(hero(t,CU[-1],1.,worry=1.,gaze=(.25*math.sin(t*3),-.1)),*keys(t,[(a,(134,220,1.3)),(c['tap'],(128,206,1.45))]));hud(v,t,0,LV(t));x=card(v,t-a-.05,'IT IS JUST','ANXIETY?',300);cross(v,t-c['tap']+.42,*x)
    elif t<c['heart']:                                       # tap in front of the ear
        a=c['tap'];hits=[a+.36,a+1.0,c['twitch']-.08,c['twitch']+.42];q=min([t-h for h in hits if t>=h] or [9]);tw=(ss(q,.02,.09)*(1-ss(q,.26,.42))) if q<9 else 0;n=min([abs(t-h) for h in hits]);off=26*ss(n,0,.20)
        x0,y0=TAPP;im=close('L',t,worry=.4,gaze=(.18,0),tw=tw)
        lit=max(0,1-q/.45) if q<9 else 0
        for br in FN:
            pt=np.array(br,float);k=int(len(pt)*cl((q-.0)/.09)) if q<.45 else 0
            cv2.polylines(im,[pt.astype(np.int32)],False,(196,130,60),1)
            if k>1:cv2.polylines(im,[pt[:k].astype(np.int32)],False,(120,50,10),4);cv2.polylines(im,[pt[:k].astype(np.int32)],False,(255,226,110),2)
        for i in range(0,34):
            s=EARO[i%len(EARO)]
            if (i+int(t*6))%3:im[int(s[1])-1:int(s[1])+1,int(s[0])-1:int(s[0])+1]=(255,246,214)
        G_=HD['gl'];gx,gy=GLT;paste(im,GLI,GLM,x0-gx+off,y0-gy+off*.5)
        if q<.3:cv2.circle(im,(x0,y0),int(6+90*q),(255,240,190),2)
        mx,my=facepx('L',.018,.6985);z=keys(t,[(a,(160,180,1.16)),(c['front'],(186,186,1.32)),(c['twitch']-.1,(188,188,1.36)),(c['twitch']+.2,(mx+6,my-22,1.9)),(c['heart'],(mx+6,my-22,2.0))]);v,p=view(im,*z);hud(v,t,0,LV(t)) if t<c['twitch']-.05 else None
        L_(v,t,'tap','front','TAP HER CHEEK','',None,GOLD);L_(v,t,'front','twitch','IN FRONT OF','THE EAR',None,GOLD);L_(v,t,'twitch','heart','IT TWITCHES','',None,RED)
    elif t<c['trace']:
        a=c['heart'];im=CH.copy();heart(im,t,'beat');
        for i in range(9):x=40+i*28;y=300+20*math.sin(t*2+i*1.7)-((t*30+i*37)%240);ca(im,x,y,4.) if i%2 else None
        v,p=view(im,*keys(t,[(a,(150,240,1.35)),(c['trace'],(150,236,1.16))]));hud(v,t,0,LV(t));L_(v,t,'heart','trace','THE HEART NEEDS','CALCIUM TOO',None,RED)
    elif t<c['meas']:
        a=c['trace'];v,p=view(paper(t,1.,int(lp(0,W+4,ss(t,a,a+.4))),44.,k=ss(t,a+.5,a+.95)),*keys(t,[(a,(150,232,1.12)),(c['meas'],(150,234,1.2))]));hud(v,t,0,LV(t));L_(v,t,'trace','meas','GET A','HEART TRACING',None,RED)
    elif t<c['tabs']:
        a=c['meas'];im=ROOM.copy();dust(im,t);u=ss(t,a,a+.22);h,w=TM.shape;k=np.zeros((H,W),bool);x_=130-w/2+4*math.sin(t*3);paste(im,TI,TM,x_,lp(-300,40,u))
        if u>=1:
            for i in range(12):A_,B_,c_,d_,e=RR[450+i];ca(im,x_+w/2-26+52*A_,235+(130*B_-t*14)%130,(2.4,3.2,4.)[i%3])
        v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['tabs'],(150,236,1.24))]));hud(v,t,0,LV(t));L_(v,t,'meas','tabs','MEASURE THE','CALCIUM',None,GOLD)
    elif t<c['gluc']:
        a=c['tabs'];im=study(t,CU[-1],shake_=1.,bg=ROOM2,dx=0,dy=78);g=TAB['big'];u=ss(t,a+.02,a+.3);q=t-a-.3;by=6*abs(math.sin(q*14))*math.exp(-q*5) if q>0 else 0
        a_,m_=resz(g['im'],g['m'],.62);v,p=view(im,*keys(t,[(a,(140,256,1.12)),(c['gluc'],(140,252,1.2))]));hud(v,t,0,LV(t));paste(v,a_,m_,30,lp(-130,24,u)-by);x=card(v,t-a-.18,'JUST GIVE','TABLETS?',160);cross(v,t-c['slow']-.02,*x);L_(v,t,'slow','gluc','TOO SLOW','',None,RED,396)
    elif t<c['vein']:
        a=c['gluc'];b=c['slowly'];v,p=view(bag(t,0,.92-.03*(t-a)),*keys(t,[(a,(184,130,1.22)),(a+.7,(184,206,1.12)),(b-.1,(182,210,1.16)),(b+.35,(146,308,1.9))]));hud(v,t,0,LV(t));L_(v,t,'gluc','slowly','SHE NEEDS CALCIUM','GLUCONATE',None,GR);L_(v,t,'slowly','vein','SLOWLY','',None,GOLD)
    elif t<c['mon']:
        a=c['vein'];v,p=view(blood(t,.25+.25*ss(t,a,c['mon']),.9,0,1.),*keys(t,[(a,(120,130,1.6)),(c['mon'],(150,160,1.36))]));hud(v,t,0,LV(t));L_(v,t,'vein','mon','INTO A VEIN','',None,GR)
    elif t<c['now']:
        a=c['mon'];im=hero(t,CU[-1],.4,worry=.25,gaze=(-.2,.15));cv2.line(im,(262,-5),(262,300),(24,40,66),8);cv2.line(im,(262,-5),(262,300),(196,222,232),5)
        for i in range(8):ca(im,262,((t*40+i*38)%300),2.4)
        v,p=view(im,*keys(t,[(a,(146,232,1.12)),(c['now'],(140,226,1.2))]));hud(v,t,0,LV(t));screen(v,t,1-ss(t,a+.2,c['now']-.25));L_(v,t,'mon','now','HEART ON','THE MONITOR',None,GR)
    else:                                                    # one finger, then the next
        a=c['now'];o=openhand(t);k=ss(t,c['then']+.5,DUR-.14);im=hero(t,o,.5*(1-ss(t,c['one'],c['one']+.4)),worry=lp(.25,.0,ss(t,a,c['then'])),smile=.45*ss(t,c['one']+.3,c['then']+.4),gaze=(.12,-.22))
        v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['one'],(198,322,1.56)),(c['then']+.3,(200,316,1.56)),(DUR-.12,(150,262,1.12))]));hud(v,t,0,LV(t)) if t<c['then']+.85 else None
        if t<c['one']+.0:lens(v,56,64,40*ss(t,a+.08,a+.3)*(1-ss(t,c['one']-.12,c['one'])),gates(t,1.,(0,0,0),0.) if t>a+.55 else gates(t,ss(t,a+.05,a+.55),(.5*(1-ss(t,a+.2,a+.6)),)*3,0.))
        L_(v,t,'now','one','NOW WATCH','THE HAND',None,GR);L_(v,t,'one','then','ONE FINGER','OPENS',None,GR,24);L_(v,t,'then',DUR-.2,'THEN','THE NEXT',None,GR,24)
    return cuts(v,t,C,['lips','hand','what','look','keep','some','drain','but','nerve','first','tips','cramp','anx','tap','heart','trace','meas','tabs','gluc','vein','mon','now'])
def lens(v,x,y,r,im):
    if r<4:return
    z=im[150:330,60:240];s=2*r/180;g=cv2.resize(z,None,fx=s,fy=s,interpolation=0);h,w=g.shape[:2];d=np.hypot(X[:VH,:VW]-x,Y[:VH,:VW]-y);xx=np.clip(X[:VH,:VW]-x+w/2,0,w-1).astype(int);yy=np.clip(Y[:VH,:VW]-y+h/2,0,h-1).astype(int);v[d<r+4]=(24,10,30);v[d<r+3]=(250,236,206);k=d<r;v[k]=g[yy,xx][k]
ROOM2=ROOM.copy();ROOM2[SMK]=SHEET[SMK]
TAPP=(222,176)
_e=np.array([(0,-24),(9,-27),(17,-20),(19,-6),(15,8),(8,18),(3,25),(-3,23),(-5,14),(-4,4),(-6,-4),(-5,-14),(0,-24)],float)+[268,172]
EARO=np.array([[np.interp(s,range(len(_e)),_e[:,i]) for i in(0,1)] for s in np.linspace(0,len(_e)-1,34)])
_m=[facepx('L',a,b) for a,b in((.018,.6985),(.004,.690),(.012,.708),(.040,.778),(.046,.745))];_o=(258,196)
FN=[bez([_o,TAPP,((TAPP[0]+m[0])/2,(TAPP[1]+m[1])/2+dy),m],24) for m,dy in zip([m for m in _m if m],(6,18,-4,-22,-10))]
_G=HD['gl'];_A=cv2.getRotationMatrix2D((150,260),62,.72);GLI=cv2.warpAffine(_G['im'],_A,(W,H),flags=0);GLM=cv2.warpAffine(_G['m'].astype(np.uint8),_A,(W,H),flags=0)>0;GLT=tuple(_A@np.array([_G['tip'][0],_G['tip'][1],1]))
if __name__=='__main__':main('curledhand',frame,DUR,sys.argv)
