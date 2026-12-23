from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/boneclock')
from world import *
from world import _cx,_cw
C,DUR=cues('boneclock',dict(why=('so why',0,-.06),think=('think of',0,-.08),under=('under it',0,-.05),then=('then his',0,-.08),hits=('hits the',0,0),lid=('and the lid',0,-.06),off=('off',0,-.10),dust=('dust cloth',0,-.08),bac=('and bacteria',0,-.04),bare=('bare bone',0,0),now=('right now',0,-.08),clock=('but a',0,-.08),stick=('they stick',0,-.06),mult=('they multiply',0,-.05),once=('once they',0,-.08),hard=('theyre very',0,-.06),team=('the theater',0,-.08),germs=('the germs',0,-.08),vein=('so the first',0,-.08),into=('into a',0,0),abx=('an antibiotic',0,-.08),within=('within one',0,-.05),puls=('then the team',0,-.02),feel=('and the feeling',0,-.04),cover=('they cover',0,-.08),film=('in a film',0,-.02),strt=('they straighten',0,-.08),spl=('and splint',0,-.03),hose=('dont hose',0,-.08),sti=('and dont',0,-.08),shut=('that shuts',0,-.08),scal=('now the',0,-.10),knife=('the scalpel',1,-.02),clean=('it cleans',0,-.08),tiny=('and if',0,-.08),near=('near a',0,-.06),same=('treat it',0,-.06)),1.0)
R_=(224,60,70);G_=(60,150,50);T_=(20,150,138);A_=(230,150,30);B_=(60,130,230)
LEAD=C['think'];HIT=C['hits']+.16;LOOP=DUR-.62
# ------------------------------------------------ germs: who is born when, where they end up
rg_=np.random.default_rng(11)
def _slots():
    o=[]
    for row in range(5):
        for x in np.arange(74+row*6,232-row*6,17.):
            x=x+(8 if row%2 else 0)+rg_.uniform(-2,2)
            if abs(x-CX)>15 or row>1:o.append((x,float(SB(x))-6-row*9.5+(3 if abs(x-CX)<15 else 0),rg_.uniform(-.5,.5),row))
    return o
SL_=_slots()
def _colony():
    b=[SL_[i] for i in(0,2,4,7) if i<len(SL_)];b=[min((s for s in SL_ if s[3]==0),key=lambda s:abs(s[0]-x)) for x in(82,112,142,198,226)];used=set(id(q) for q in b);G=[dict(p=q,b=0,par=None) for q in b]
    for t0,step in((C['mult']+.05,.02),(C['mult']+.36,.012),(C['germs']+.10,.010),(C['germs']+.45,.006)):
        for g in list(G):
            fr=[s for s in SL_ if id(s) not in used]
            if not fr:break
            s=min(fr,key=lambda s:math.hypot(s[0]-g['p'][0],(s[1]-g['p'][1])*1.7));used.add(id(s));G.append(dict(p=s,b=t0+step*len([1 for q in G if q['b']>=t0]),par=g['p']))
    return G
GM=_colony();DEEP=[]
for i in range(18):
    y=372+i*6.2;xc=float(_cx[int(y),0]);DEEP.append((xc+rg_.uniform(-.55,.55)*float(_cw[int(y),0]),y,rg_.uniform(0,3.1),C['once']+.15+i*.07))
def germs(im,t,kill=0.,fall=True,clean=None):
    """clean = x of the scalpel sweep"""
    for i,g in enumerate(GM):
        x,y,a,row=g['p'];al=1.
        if g['par'] is None:
            t0=C['bac']+.06+i*.13;q=(t-t0)/.55
            if fall and q<0:continue
            if fall and q<1:x+=26*math.sin(i*2.1)*(1-q);y=lp(110-12*i%30,y,q**1.5);a+=q*6
            elif t<C['stick']:           # loose: they hop and drift
                h=abs(math.sin(t*3.6+i*1.3));y-=15*h;x+=9*math.sin(t*2.1+i*2);a+=1.1*math.sin(t*4+i)
            else:
                z=t-C['stick']-i*.03
                if 0<z<.25:cv2.ellipse(im,(int(x),int(y+5)),(int(5+50*z),int(2+10*z)),0,0,360,(230,255,150),1)
        else:
            q=cl((t-g['b'])/.26)
            if q<=0:continue
            q=q*q*(3-2*q);x,y=lp(g['par'][0],x,q),lp(g['par'][1],y,q)
        if clean is not None and x<clean+14:continue
        if t>C['stick']:x+=.7*math.sin(t*5+i);y+=.6*math.sin(t*6.1+i*2);a+=.10*math.sin(t*7+i)
        if t>C['stick'] and row==0:
            for dx in(-5,0,5):im[int(y)+4:int(y)+7,int(x)+dx]=(40,90,30)
        dead=kill>0 and (i*37%100)/100<kill;rod(im,x,y,a,dead,.6 if dead else 1.)
    for i,(x,y,a,t0) in enumerate(DEEP):
        if clean is not None and y<clean*2.2+120:continue
        q=cl((t-t0)/.55)
        if q>0:rod(im,lp(CX+(8 if i%2 else -8),x,q),lp(float(SB(CX))-4,y,q),a+q*2+.12*math.sin(t*6+i))
GR=[(rg_.uniform(64,238),rg_.uniform(4,7),i,C['dust']+rg_.uniform(-.05,.9)) for i in range(26)]+[(rg_.choice([rg_.uniform(4,50),rg_.uniform(252,296)]),rg_.uniform(3.5,6),40+i,C['dust']+rg_.uniform(0,.8)) for i in range(12)]
TH=[(90,.2,44,1.),(150,-.3,52,2.3),(214,.35,46,4.),(122,-.15,40,5.2)]
def dirt(im,t,clean=None,fall=True):
    for x,s,i,t0 in GR:
        yb=float(SB(x))-3 if 62<x<240 else float(TOP[0,int(x)])-3;q=(t-t0)/.6
        if fall and q<0:continue
        if clean is not None and x<clean+10:continue
        if fall and q<1:x+=30*(1-q)*math.sin(i);yb=lp(-10,yb,q**1.4)
        grain(im,x,yb,s,i)
    for i,(x,a,L,ph) in enumerate(TH):
        t0=C['dust']+.22+i*.16;q=(t-t0)/.95
        if fall and q<0:continue
        if clean is not None and x<clean+16:continue
        yb=float(SB(x))-8
        if fall and q<1:x+=20*math.sin(q*6+i);yb=lp(10,yb,q);a+=.8*math.sin(q*5+i)
        thread(im,x,yb,a,L,ph+(t*2 if q<1 else .3*math.sin(t*2)))
def motes(im,t,c=(255,226,170),n=24,y1=340):
    r=np.random.default_rng(3)
    for i in range(n):x=int((r.uniform(0,W)+t*r.uniform(-12,12))%(W-2));y=int((r.uniform(0,y1)+t*r.uniform(4,14))%y1);im[y:y+2,x:x+2]=c
GC=lambda t:keys1(t,[(C['bac'],0),(C['now'],.10),(C['stick'],.12),(C['mult'],.13),(C['once'],.40),(C['team'],.50),(C['germs'],.52),(C['germs']+.95,.74),(C['abx']+.1,.76),(C['abx']+1.0,.78),(C['puls'],.76),(C['clean'],.76),(C['clean']+1.5,.04),(DUR,.04)])
def keys1(t,k):
    for (a,p),(b,q) in zip(k,k[1:]):
        if t<=b:return p if t<=a else lp(p,q,(t-a)/(b-a))
    return k[-1][1]
CK=lambda t:keys1(t,[(C['clock'],.0),(C['once'],.18),(C['team'],.34),(C['vein'],.48),(C['into'],.55),(C['puls'],.66),(DUR,.66)])
AB=.56
def HUD(v,t):
    if C['clock']<=t<C['hose'] or C['clean']<=t<C['tiny']:hud(v,t,C['clock']+.15 if t<C['hose'] else C['clean'],GC(t),CK(t),t>C['within']+.75,AB if t>C['into']+.1 else None)
# ------------------------------------------------ hook
def hook(t,loop=False):
    im=SAND.copy();d=HK[int(t*26)%8];x,y=150,250;paste(im,d,x,y,1.,0,(14,12))
    for i in range(5):       # sand thrown up by the spinning wheel
        q=(t*2.3+i*.2)%1;dust(im,150+30*q,404,q*.6,7,75,i+3,90)
    if not loop:
        q=(t-.27)
        if q<0:u=t/.27;im2=paste(im,PR['g'],172,lp(-80,330,u*u),1.05,lp(-60,-14,u),(int(30*(1-u))+6,int(50*(1-u))+6))
        else:
            k=1-math.exp(-q*9);paste(im,PR['g1'],172+40*k,330-26*k-20*math.sin(math.pi*cl(q/.3)),1.05,-14+44*k,(7,7));paste(im,PR['g2'],172-46*k,330+26*k-12*math.sin(math.pi*cl(q/.3)),1.05,-14-38*k,(7,7));dust(im,172,350,q,30,120,5);chips(im,172,330,q)
    return im
H2=.98
def frame(t):
    v=_frame(t);HUD(v,t) if not hasattr(frame,'nohud') else None
    return cuts(v,t,C,[H2,'think','then','lid','dust','team','germs','vein','abx','puls','cover','hose','sti','shut','scal','clean','tiny',LOOP])
def _frame(t):
    if t<H2:
        im=hook(t);s=shake(t-.27,7);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(140,300,1.12)),(.27,(146,300,1.2)),(H2,(146,296,1.3))]),(*s,0))])
        if t>.5:q=t-.62;y=lp(-90,120,min(1,(t-.5)/.12)**2) if q<0 else 120+4*math.exp(-q*12)*math.sin(q*50);stopwatch(v,196,y,.82,.0,t,8)
        return v
    if t<C['think']:
        a=t<C['why'];im=SAND.copy();b=1+0*math.sin(t*2);paste(im,LG[0],150,262,1.,0,(16,10));motes(im,t,(255,236,190),16,500)
        v,p=view(im,*keys(t,[(H2,(150,190,1.12)),(1.9,(140,290,1.75)),(3.0,(142,288,1.85)),(3.3,(150,262,1.3)),(4.9,(146,264,1.42))]));stopwatch(v,222,64,.46,.0,t,0)
        LB(v,t,H2+.1,2.9,'BONE CAME','THROUGH THE SKIN',p(143,268) if t>1.5 else None,R_,372)
        if not a:
            q=t-C['why']-.35;u=1-math.exp(-max(0,q)*9)
            if q>0:
                x,y=lp(330,212,u),lp(20,150,u)+1.5*math.sin(t*9);B=v.copy();mm=put(B,PR['s']['im'],PR['s']['m'],x,y,.95,-46);s=np.roll(np.roll(mm,14,0),10,1);v[s]=(v[s]*.6).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;v[o]=OL;v[mm]=B[mm]
            LB(v,t,C['why']+.05,C['think']-.05,"WHY ISN'T THE",'SCALPEL FIRST?',None,A_,372)
            z=t-C['why']-.95
            if z>0:
                k=1+1.2*(1-cl(z/.10));st=np.zeros((60,130,3),np.uint8);st[:]=(214,34,48);st[4:56,4:126]=(250,240,222);st[7:53,7:123]=(214,34,48);txt(st,(65,31),'WAIT',VT(48),(255,246,230),'mm');put(v,st,np.ones((60,130),bool),194,150,k,9)
        return v
    if t<C['then']:
        im=SHEET.copy() if 0 else LBG.copy();u=C['under'];i=0 if t<C['think']+.3 else min(7,int(ss(t,C['think']+.3,u+.1)*7.99));f=LI['L'][i];paste(im,f,150,260,1.,0,(12,8))
        if t>u+.3:
            for j,(x,y) in enumerate(LI['bone']):glint(im,x,y,((t-u-.3)*1.25-j*.33)%1.3,9)
        v,p=view(im,*keys(t,[(C['think'],(140,250,1.12)),(C['think']+.7,(150,262,1.2)),(u+.3,(152,264,1.18)),(C['then'],(148,262,1.6))]))
        LB(v,t,C['think']+.05,u-.05,'SKIN IS A LID','',p(128,300) if t>C['think']+.3 else None,A_,376);LB(v,t,u+.05,C['then']-.05,'UNDER IT','BONE LIVES CLEAN',p(*LI['bone'][1]),T_,376);return v
    if t<C['lid']:
        im=ROAD.copy();q=t-HIT;u=cl((t-C['then'])/(HIT-C['then']));i=int(u*11) if q<0 else min(15,12+int(q*16));x=lp(330,160,u**.8) if q<0 else 160-22*(1-math.exp(-q*3));d=CR[i]
        for j in range(3):
            if q<.4:dust(im,x+70+j*18,374,((t*3+j*.33)%1)*.7,8,60,j+9,20)
        sm=np.zeros((H,W),bool);e=np.hypot((X_-x)/112,(Y_-372)/18)<1;im[e]=(im[e]*.5).astype(np.uint8);paste(im,d,x,322,.86,0,None)
        if q>0:
            dust(im,x-20,378,q,44,150,7);chips(im,x-10,372,q,22,190,3,((255,220,110),(255,150,60),(255,250,220)))
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['then'],(170,300,1.12)),(HIT,(150,310,1.12)),(C['lid'],(140,330,1.3))]),(*shake(q,11),0))]);flash(v,q*1.6 if q>=0 else -1)
        LB(v,t,C['then']+.06,C['lid']-.04,'THEN HIS BIKE','HITS THE GROUND',None,R_,60);return v
    if t<C['dust']:
        im=SAND.copy();q=t-C['off'];d=LI['L'][0] if q<0 and t<C['off']-.12 else LI['B'];paste(im,d,150,260,1.,0,(14,10))
        if q>-.12:
            z=(q+.12)
            if z<.7:paste(im,LI['fly'][int(z*22)%8],lp(166,268,z*1.5),lp(256,-60,z*1.25),1.25+1.4*z,z*200,(int(20+60*z),int(20+60*z)))
            dust(im,150,260,z,24,150,12)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['lid'],(146,262,1.35)),(C['off'],(146,262,1.42)),(C['dust'],(146,262,1.8))]),(*shake(q+.12,9),0))]);LB(v,t,C['lid']+.05,C['dust']-.05,'THE LID','COMES OFF',None,R_,376);return v
    if t<C['team']:
        im=macro('sand');dirt(im,t);germs(im,t);motes(im,t);k=keys(t,[(C['dust'],(150,190,1.12)),(C['bac']+.3,(150,250,1.15)),(C['now'],(150,300,1.45)),(C['clock'],(152,304,1.5)),(C['stick'],(140,326,1.9)),(C['mult'],(140,326,2.0)),(C['once'],(150,320,1.55)),(C['once']+.7,(172,400,1.9)),(C['team'],(172,412,2.25))]);v,p=view(im,*k)
        LB(v,t,C['dust']+.05,C['bac']-.02,'DUST, CLOTH','',None,A_,376);LB(v,t,C['bac']+.04,C['now']-.08,'AND BACTERIA','ON BARE BONE',p(142,346),G_,376);LB(v,t,C['now']+.05,C['clock']-.03,'RIGHT NOW',"THEY'RE LOOSE",None,T_,376)
        z=t-C['clock']-.1
        if 0<z and t<C['stick']+.02:
            e=ss(t,C['stick']-.3,C['stick']);y=lp(-110,196,min(1,z/.14)**2) if z<.14 else 196+5*math.exp(-(z-.14)*12)*math.sin((z-.14)*50);stopwatch(v,lp(135,166,e),lp(y,44,e),lp(1.05,.22,e),.03+z*.05,t)
        LB(v,t,C['clock']+.10,C['stick']-.04,'BUT A CLOCK','HAS STARTED',None,R_,376);LB(v,t,C['stick']+.02,C['mult']-.02,'THEY STICK','',None,G_,376);LB(v,t,C['mult']+.02,C['once']-.04,'THEY MULTIPLY','',None,G_,376);LB(v,t,C['once']+.05,C['hard']-.03,'ONCE THEY SETTLE','INSIDE BONE',None,R_,376);LB(v,t,C['hard']+.03,C['team']-.05,'VERY HARD','TO CLEAR',None,R_,376)
        if t>C['hard'] and int(t*6)%2:edge(v,(214,30,50))
        return v
    if t<C['germs']:
        im=doors(t+.5,0.);v,p=view(im,*keys(t,[(C['team'],(150,214,1.12)),(C['germs'],(140,192,1.25))]));LB(v,t,C['team']+.05,C['germs']-.05,'THE TEAM NEEDS','TIME TO GET READY',None,A_,376);return v
    if t<C['vein']:
        im=macro('sand');dirt(im,t);germs(im,t);motes(im,t);v,p=view(im,*keys(t,[(C['germs'],(150,318,1.6)),(C['vein'],(150,322,1.25))]));LB(v,t,C['germs']+.04,C['vein']-.04,"GERMS DON'T",'NEED TIME',None,G_,376);return v
    if t<C['abx']:
        im=SHEET.copy();on=ss(t,C['into']-.35,C['into']+.15);paste(im,PA2,148,392,1.05,-9,(12,10));vn_=np.zeros((H,W),np.uint8);[cv2.polylines(vn_,[np.round(np.array(q)).astype(np.int32)],False,1,5) for q in(VN0,VN1)];mixc(im,(vn_>0)&(DM<.8),(84,104,150),.34)
        P=bez([(206,232),(214,262),(236,300),(214,318),(176,296),(158,318)],50);tubeline(im,P,t,.05+.95*on);bag(im,206,14,t,.80-.05*ss(t,C['vein'],C['abx']));chamber(im,206,182,t)
        cv2.line(im,(158,318),(150,342),OL,9);cv2.line(im,(158,318),(151,341),(236,240,246),6);cv2.line(im,(150,342),(145,357),(255,150,170),4);cv2.line(im,(143,325),(166,333),OL,7);cv2.line(im,(144,325),(165,332),(255,130,160),4)
        tp=np.array([(130,338),(166,350),(161,365),(125,353)],np.int32);T0=im.copy();cv2.fillPoly(T0,[tp],(230,244,248));im[:]=(im*.45+T0*.55).astype(np.uint8);cv2.polylines(im,[tp],True,(150,186,196),1)
        if on>.9:
            for j in range(5):z=((t*1.5+j/5)%1);k_=int(z*(len(VN)-1));gold(im,VN[k_][0],VN[k_][1],2.4)
        v,p=view(im,*keys(t,[(C['vein'],(196,140,1.35)),(C['vein']+.75,(196,190,1.35)),(C['into']+.2,(156,336,1.7)),(C['abx'],(146,362,2.1))]));LB(v,t,C['vein']+.05,C['into']-.06,'FIRST WEAPON','',None,A_,376);LB(v,t,C['into']-.02,C['abx']-.05,'INTO A VEIN','',p(143,366),A_,376);return v
    if t<C['puls']:
        im=macro('sand');dirt(im,t);u=t-C['abx'];germs(im,t,ss(u,.9,2.3)*.45);motes(im,t);r=np.random.default_rng(6)
        for P in range(6):
            Q=VES[P];n=len(Q)
            for j in range(6 if P<4 else 7):
                z=(u*.75+j/6.5+P*.13)
                if z<u*.75+.02 and 0:continue
                z=u*1.1-j*.16-P*.05
                if z<0:continue
                if z<1:p0=Q[int(z*(n-1))];gold(im,p0[0],p0[1],2.6)
                else:      # leaves the vessel and drifts to the germs
                    w=z-1;e=Q[-1];tx,ty=r.uniform(80,230),0;ty=float(SB(tx))-r.uniform(4,34);k=min(1,w*1.6);x=lp(e[0],tx,k)+3*math.sin(t*4+j);y=lp(e[1],ty,k)-14*math.sin(math.pi*k)+2*math.sin(t*5+j*2);gold(im,x,y,2.8)
                    if k>=1:glint(im,x,y,(t*2+j*.3)%1.5,6,(255,244,180))
        v,p=view(im,*keys(t,[(C['abx'],(88,316,1.9)),(C['abx']+.8,(118,320,1.6)),(C['puls'],(150,318,1.25))]));LB(v,t,C['abx']+.05,C['within']-.05,'AN ANTIBIOTIC','',None,A_,376);LB(v,t,C['within']+.02,C['puls']-.05,'IDEALLY WITHIN','1 HOUR',None,R_,376)
        z=t-C['within']-.1
        if z>0 and z<1.5:x0=146;c=(255,210,70) if int(t*8)%2 else (255,120,90);cv2.rectangle(v,(x0,24),(262,64),c,2)
        return v
    if t<C['cover']:
        im=SHEET.copy();paste(im,FT,150,260,1.,0,(14,10));f=t>=C['feel'];bt=(t*1.5)%1;g=max(0,1-bt*3.2);A0=bez([(146,120),(140,190),(132,240),(120,300)],40)
        if not f:
            q=[np.round(np.array(A0)).astype(np.int32)];k=np.zeros((H,W),np.uint8);cv2.polylines(k,q,False,1,4);z=(k>0)&(DM<.62);mixc(im,z,(214,40,54),.75)
            i=int(bt*39);x,y=A0[i];ball(im,x,y,3.4+2*g,hx('6a0a18 c02434 f05a58 ffb0a0'),(50,4,14))
            for j in range(2):
                zz=(bt+j*.5)%1;cv2.circle(im,(131,232),int(8+34*zz),(255,120,110) if zz<.5 else (200,60,70),1)
            u=ss(t,C['puls']+.05,C['puls']+.55);H_=HN['pul'];sc=.72;rt=128;tx,ty=lp(330,129,u),lp(300,234,u)+1.6*g;hand(im,H_,3,tx,ty,sc,rt)
        else:
            u=ss(t,C['feel'],C['feel']+.3);w=6*math.sin((t-C['feel'])*13);hand(im,HN['pt'],2,lp(250,118,u)+w,lp(470,392,u),.72,72)
            for j in range(3):
                zz=((t-C['feel'])*1.6+j/3)%1;y=lp(380,90,zz);x=lp(112,146,zz)+4*math.sin(zz*9);cv2.circle(im,(int(x),int(y)),4,OL,-1);cv2.circle(im,(int(x),int(y)),3,(255,226,90),-1);im[int(y)-1,int(x)-1]=(255,255,230)
        v,p=view(im,*keys(t,[(C['puls'],(150,250,1.15)),(C['puls']+1.2,(144,246,1.55)),(C['feel'],(144,246,1.6)),(C['feel']+.35,(134,316,1.5)),(C['cover'],(134,312,1.6))]));LB(v,t,C['puls']+.08,C['feel']-.05,'CHECK THE PULSE','IN HIS FOOT',None,R_,376);LB(v,t,C['feel']+.03,C['cover']-.05,'AND THE FEELING','',None,A_,80);return v
    if t<C['hose']:return dress(t)
    if t<C['shut']:
        s=t>=C['sti'];im=SHEET.copy();paste(im,EC,150,260,1.,0,(14,10))
        if not s:
            r=np.random.default_rng(int(t*30));cv2.line(im,(330,20),(268,78),OL,26);cv2.line(im,(330,20),(268,78),(44,150,90),21);cv2.line(im,(326,14),(264,72),(130,224,150),4);cv2.line(im,(276,70),(254,92),OL,22);cv2.line(im,(276,70),(254,92),(226,176,60),17);cv2.line(im,(272,66),(250,88),(255,236,160),3)
            for i in range(46):
                q=r.random();a=r.normal(0,1);x,y=lp(250,138,q)+a*3*(1+6*q),lp(96,218,q)+a*2*(1+4*q);L=5+9*(1-q);cv2.line(im,(int(x),int(y)),(int(x-L*.6),int(y+L*.8)),((120,196,246),(200,234,255),(255,255,255))[i%3],2)
            for i in range(16):a=r.uniform(0,6.28);d=r.uniform(10,60);x,y=138+math.cos(a)*d,218+math.sin(a)*d*.7;cv2.circle(im,(int(x),int(y)),r.integers(1,4),(190,230,255),-1)
            for i in range(5):z=((t*2+i*.2)%1);cv2.ellipse(im,(138,220),(int(8+60*z),int(5+34*z)),0,0,360,(170,220,250),1)
            v,p=view(im,*keys(t,[(C['hose'],(160,190,1.12)),(C['sti'],(156,200,1.25))]));b=card(v,t-C['hose']-.12,'HOSE IT OUT','IN THE ER',318);cross(v,t-C['hose']-.62,*b)
        else:
            z=t-C['sti'];n=3
            for i in range(n):
                y=182+i*56;k=cl((z-.05-i*.16)/.16);x0,x1=lp(66,100,i/2),lp(176,204,i/2)
                if k>0:x2=lp(x0,x1,k);q=[np.array([(x0-4,y),(lp(x0,x2,.5),y-10),(x2+4,y+6)],np.int32)];cv2.polylines(im,q,False,(10,12,28),6);cv2.polylines(im,q,False,(70,110,220),3);cv2.circle(im,(int(x0-4),y),4,(10,12,28),-1);cv2.circle(im,(int(x2+4),y+6),4,(10,12,28),-1)
            i=min(n-1,int(max(0,z-.05)/.16));k=cl((z-.05-i*.16)/.16);x=lp(lp(66,100,i/2),lp(176,204,i/2),k)+18;y=182+i*56-8*math.sin(math.pi*k)
            cv2.ellipse(im,(int(x),int(y)),(24,24),0,150,350,OL,7);cv2.ellipse(im,(int(x),int(y)),(24,24),0,150,350,(206,218,230),4);cv2.ellipse(im,(int(x),int(y)),(25,25),0,190,300,(255,255,255),1)
            v,p=view(im,*keys(t,[(C['sti'],(140,246,1.3)),(C['shut'],(140,236,1.45))]));b=card(v,z-.08,'STITCH IT','IN THE ER',318);cross(v,z-.50,*b)
        return v
    if t<C['scal']:
        u=ss(t,C['shut']+.02,C['shut']+.55);im=macro('er',u);dirt(im,t);germs(im,t)
        if u>=.99:
            for y in(150,):
                for i in range(3):cv2.line(im,(142,158+i*17),(158,161+i*17),(10,12,28),4);cv2.line(im,(142,158+i*17),(158,161+i*17),(80,120,230),2)
        if u>.6:k=CAV&(DEP>70)&(DM<.16+.10*math.sin(t*9));mixc(im,k,(120,220,60),.6)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['shut'],(150,250,1.15)),(C['shut']+.55,(150,276,1.3)),(C['scal'],(150,290,1.55))]),(*shake(t-C['shut']-.52,5),0))]);LB(v,t,C['shut']+.08,C['scal']-.05,'THAT SHUTS','THE DIRT INSIDE',None,R_,380)
        if u>.99 and int(t*7)%2:edge(v,(214,30,50))
        return v
    if t<C['clean']:
        op=ss(t,C['scal']+.02,C['scal']+.42);z=ss(t,C['scal']+.25,C['knife']+.25)
        im=doors(t,op,1.,True);v,p=view(im,*keys(t,[(C['scal'],(150,240,1.12)),(C['knife']+.2,(150,250,1.75))]))
        if t>=C['scal']+.45:
            j=RIN.copy();lm=PR;q=ss(t,C['scal']+.45,C['scal']+.75);k=(np.abs(X_-150)<(20+120*((Y_-110)/300)))&(Y_>120)&(DM<.38*q);mixc(j,k,(236,255,240),.42);put(j,LP['im'],LP['m'],150,96,1.15);
            d=LP['nm']=='b';
            for a in range(7):
                x,y=(150,109) if a==6 else (150+66*math.cos(a*math.pi/3),109-34*math.sin(a*math.pi/3));k=(np.hypot(X_-x,(Y_-y)*1.6)<24)&(DM<.55*q);mixc(j,k,(255,255,226),.7)
            e=1-math.exp(-max(0,t-C['knife']+.12)*7);tx,ty=lp(250,118,e),lp(560,356,e)+1.2*math.sin(t*5);knife(j,tx,ty)
            glint(j,tx+8,ty-20,(t-C['knife']-.35)*2.2,16);v,p=view(j,*keys(t,[(C['scal']+.45,(150,210,1.12)),(C['clean'],(146,268,1.35))]))
        LB(v,t,C['scal']+.08,C['clean']-.05,'NOW','THE SCALPEL',None,T_,376);return v
    if t<C['tiny']:
        u=t-C['clean'];c=lp(50,262,ss(u,.18,1.35));im=macro('or',0,1);k=TIS&(((XL-X_)<7)&(X_<150)&(c<90)|((X_-XR)<7)&(X_>150)&(c<236))&(Y_>TOP+12)&(X_>40)&(DM<.75);mixc(im,k,(70,62,60),.62)
        dirt(im,t,c);germs(im,t,.45,True,c);tx,ty=c+6,float(SB(cl(c,0,299)))-6-5*math.sin(u*16)
        r=np.random.default_rng(4)
        for i in range(26):   # what is cut away is lifted out
            x0=r.uniform(66,238);z=(c-x0)/60
            if 0<z<1.6:
                x,y=x0-30*z,float(SB(x0))-10-150*z*r.uniform(.6,1.2)
                if y>20:(grain(im,x,y,4,i) if i%3 else rod(im,x,y,z*7+i,1)) if i%5 else thread(im,x,y,z*3,30,i)
        for i in range(6):glint(im,70+i*30,float(SB(70+i*30))-1,(u*1.4-i*.12-.45)%1.6 if c>70+i*30 else 0,8)
        if u<1.55:B=np.zeros((H,W,3),np.uint8);knife(im,tx,ty,.9)
        v,p=view(im,*keys(t,[(C['clean'],(120,290,1.4)),(C['clean']+1.0,(160,300,1.35)),(C['tiny'],(150,280,1.2))]));LB(v,t,C['clean']+.05,C['tiny']-.05,'IT CLEANS WHAT',"ANTIBIOTIC CAN'T",None,T_,376);return v
    if t<LOOP:
        im=SAND.copy();paste(im,NK['leg'],150,260,1.,0,(14,10));x,y=map(int,NK['pn']);cv2.ellipse(im,(x,y),(8,4),62,0,360,(226,140,110),-1);cv2.ellipse(im,(x,y),(6,3),62,0,360,(120,24,32),-1);cv2.ellipse(im,(x,y),(4,1),62,0,360,(48,6,14),-1);im[y-4,x-3]=(255,220,190)
        q=ss(t,C['near']-.05,C['near']+.35)
        if t<C['near'] :
            z=(t*1.6)%1;cv2.circle(im,(x,y),int(12+20*z),(255,240,210),1)
        if q>0:
            R=int(74*q);cx,cy=148,246;k=np.hypot(X_-cx,Y_-cy)<R;o=ramp(np.clip(.25+.05*N1+.1*N3,0,.99),hx('04080e 0a1826 163044 285068'),.9);z=np.zeros_like(o);mm=put(z,NK['x']['im'],NK['x']['m'],150,260);o[mm]=z[mm];o[int(t*70)%H]=(130,220,230);im[k]=o[k];d=np.abs(np.hypot(X_-cx,Y_-cy)-R);im[d<4.5]=OL;im[d<3]=(150,190,204);im[(d<3)&(X_+Y_<cx+cy)]=(236,248,252);cv2.ellipse(im,(x,y),(6,3),62,0,360,(255,110,90),1)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['tiny'],(134,232,2.3)),(C['near'],(138,236,2.0)),(C['near']+.5,(148,250,1.5)),(LOOP,(148,262,1.35))]),(*shake(t-C['same']-.2,8),0))])
        LB(v,t,C['tiny']+.05,C['near']-.04,'A TINY WOUND?','',p(x,y),A_,376);LB(v,t,C['near']+.04,C['same']-.04,'NEAR A','BROKEN BONE',None,R_,376);LB(v,t,C['same']+.03,LOOP+.4,'TREAT IT','THE SAME WAY',None,R_,376)
        z=t-C['same']-.06
        if z>0:y=lp(-110,120,min(1,z/.14)**2) if z<.14 else 120+5*math.exp(-(z-.14)*12)*math.sin((z-.14)*50);stopwatch(v,196,y,.82,0.,t,8)
        return v
    im=hook(t-LOOP,True);v,p=view(im,*keys(t,[(LOOP,(146,296,1.3)),(DUR,(140,300,1.12))]));e=ss(t,DUR-.2,DUR);stopwatch(v,196,lp(120,-110,e),.82,0.,t,8);return v
VN0=bez([(176,262),(164,300),(148,340),(140,400),(146,520)],60);VN=VN0[22:50];VN1=bez([(118,276),(122,320),(134,350),(140,392)],40);PA2=dict(im=np.clip(PA['im']*[.90,.80,.74],0,255).astype(np.uint8),m=PA['m'])
def _lbg():
    im=ramp(np.clip(.30+.10*N3+.45*np.exp(-(((X_-130)/130)**2+((Y_-240)/170)**2)),0,.99),hx('1c1030 34204c 54386c 7a5688 a47ea2 ceaabc'),.95);return im
LBG=_lbg()
for _i,_m in enumerate(ER['fm']):
    _k=cv2.morphologyEx(_m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15)));_c,_=cv2.findContours(_k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);_k=np.zeros((H,W),np.uint8);cv2.drawContours(_k,[max(_c,key=len)],-1,1,-1);ER['fm'][_i]=_k>0
def hand(im,h,f,tx,ty,sc,rot):
    """fingertip f lands on tx,ty"""
    a,m=h['im'],h['m'];hh,ww=m.shape;tp=h['tips'][f];r=math.radians(rot);dx,dy=(tp[0]-ww/2)*sc,(tp[1]-hh/2)*sc;ox,oy=dx*math.cos(r)+dy*math.sin(r),-dx*math.sin(r)+dy*math.cos(r);return paste(im,dict(im=a,m=m),tx-ox,ty-oy,sc,rot,(9,12))
def knife(im,tx,ty,sc=1.):
    """gloved hand and scalpel, blade tip at tx,ty"""
    rot=-42;s=PR['s'];hh,ww=s['m'].shape;r=math.radians(rot);dx,dy=(PR['tip'][0]-ww/2)*sc,(PR['tip'][1]-hh/2)*sc;ox,oy=dx*math.cos(r)+dy*math.sin(r),-dx*math.sin(r)+dy*math.cos(r);sx,sy=tx-ox,ty-oy
    g=HN['gr'];paste(im,s,sx,sy,sc,rot,(10,14));hand(im,g,2,tx+72*sc,ty-64*sc,.80*sc,64)
def dress(t):
    im=SHEET.copy();g0=C['cover']+.35;s0=C['strt'];sp=C['spl'];f0=C['film']
    if t<s0:
        paste(im,ER['open'],150,260,1.,0,(14,10));u=(t-g0)/.32
        if t<g0:
            for j in range(5):
                z=((t-C['cover'])*2.4+j*.2)%1;x,y=132+j*9,int(lp(60,268,z*z));cv2.circle(im,(x,y),4,OL,-1);cv2.circle(im,(x,y),3,(120,200,240),-1);im[y-1,x-1]=(255,255,255)
        if u>0:
            k=ER['gm']
            if u<1:e=u*u;d=dict(im=ER['g']['im'],m=k);paste(im,d,150+40*(1-e),260-250*(1-e),1+.5*(1-e),20*(1-e),(int(10+40*(1-e)),int(10+50*(1-e))))
            else:
                paste(im,ER['g'],150,260,1.,0,None);q=t-g0-.32
                for j in range(8):
                    z=q*1.8-j*.08
                    if 0<z<1:x,y=130+(j*37)%70,250+(j*23)%90+int(30*z);im[y:y+3,x:x+2]=(150,220,250)
        fu=ss(t,f0,f0+.35)
        if fu>0:film_(im,ER['fm'][0],t,fu)
    else:
        a=ss(t,s0+.12,s0+.72);i=int(round(a*7));z=t-sp
        if z<0:paste(im,ER['st'][i],150,260,1.,0,(14,10));film_(im,ER['fm'][i],t,1)
        else:
            d=ER['sp'][min(4,int(z/.05))] if z<.28 else ER['ss'][min(3,int((z-.28)/.06))];paste(im,d,150,260,1.,0,(12,10));film_(im,ER['fm'][7]&~(np.zeros((H,W),bool)),t,1)
        if z<.0:
            q=ss(t,s0,s0+.12);x=lp(212,196,a);hand(im,HN['gr'],1,x+4,452,.62,-86) if 0 else None
            for s in(1,):       # pull along the leg
                y=int(486+10*math.sin(t*14)*0);k=int(10*a)
                P=np.array([(lp(236,206,a)-0,398+k),(lp(262,216,a),462+k)]);cv2.arrowedLine(im,tuple(P[0].astype(int)+[34,0]),tuple(P[1].astype(int)+[34,0]),OL,9,tipLength=.35);cv2.arrowedLine(im,tuple(P[0].astype(int)+[34,0]),tuple(P[1].astype(int)+[34,0]),(255,214,80),4,tipLength=.35)
    v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['cover'],(146,250,1.5)),(g0+.4,(146,268,1.75)),(s0-.1,(146,268,1.85)),(s0+.25,(154,296,1.12)),(C['hose'],(150,300,1.14))]),(*shake(t-g0-.32,4),0))])
    LB(v,t,C['cover']+.05,f0-.04,'COVER IT WITH','WET GAUZE',None,B_,376);LB(v,t,f0+.02,s0-.04,'AND A FILM','',None,B_,376);LB(v,t,s0+.05,sp-.04,'STRAIGHTEN','THE LEG',None,T_,70);LB(v,t,sp+.02,C['hose']-.05,'AND SPLINT IT','',None,T_,70);return v
def film_(im,m,t,u):
    k=m&(Y_<lp(130,380,u));im[k]=np.clip(im[k]*.84+np.array([150,214,240])*.20,0,255).astype(np.uint8);e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(230,250,255);q=(X_+Y_*.6-t*70)%150;g=k&((q<9)|((q>14)&(q<17)));im[g]=np.clip(im[g].astype(int)+44,0,255).astype(np.uint8)
if __name__=='__main__':main('boneclock',frame,DUR,sys.argv)
