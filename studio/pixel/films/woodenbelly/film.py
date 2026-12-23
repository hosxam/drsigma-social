"""Ten minutes ago it was indigestion. Now his belly is a plank: a sore in the front wall of the duodenum has gone through."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/woodenbelly']
from props import *
from kit import cues
C,DUR=cues('woodenbelly',dict(ago=('ago he',0,.42),now=('now his',0,-.08),hard=('hard as',0,-.02),tab=('table what',0,.02),what=('what just',0,-.06),driver=('hes a',0,-.08),back=('with a',0,-.08),weeks=('and for',0,-.08),ibu=('ibuprofen all',0,-.05),all=('all that',0,-.10),past=('just past',0,-.05),sore=('a small',0,-.10),dig=('digging into',0,-.05),lay=('layer after',0,-.05),ton=('and tonight',0,-.08),out=('came out',0,.0),so=('so the',0,-.08),spray=('it sprays',0,-.05),lin=('onto a',0,-.05),feels=('that feels',0,-.05),mus=('his muscles',0,-.08),slam=('slam shut',0,.02),metal=('like a',0,-.05),shut=('shutter he',0,.05),let=('he cant',0,-.08),lies=('and he',0,-.06),bec=('because every',0,-.08),mov=('movement burns',0,-.02),some=('someone says',0,-.08),gas=('gastritis and',0,-.05),anta=('and reaches',0,-.08),but=('but you',0,-.08),hole=('a hole',0,.0),xray=('take an',0,-.08),up=('him upright',0,.02),dark=('a dark',0,-.08),under=('under the',0,-.05),means=('means the',0,-.06),noair=('no air',0,-.08),belly=('with a',1,-.08),clear=('that doesnt',0,-.08),flu=('fluids antibiotics',0,-.08),anti=('antibiotics and',0,-.08),surg=('and a',0,-.08),snow=('now dont',0,-.12),dont=('dont send',0,-.08),hunt=('to hunt',0,-.05),ind=('indigestion doesnt',0,-.08),turn=('turn a',0,-.08),wood=('to wood',0,.02)),1.05)
c=C;LOOP=DUR-.42
fk=lambda t,k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
HOLE=c['out']+.10                      # the wall gives way
def left(t):return fk(t,[(c['sore'],4),(c['dig'],3.7),(c['lay'],2.2),(c['lay']+.7,1.05),(c['ton']+.05,.7),(HOLE-.02,.12),(HOLE,0)])
GD=lambda l:fk(4-l,[(0,0),(1,.38),(2,.60),(3,.86),(3.9,1.02),(4,1.14)])
clk=lambda t:fk(t,[(HOLE,0),(c['spray'],70),(c['slam'],600),(c['slam']+60,660)])
def redge(v,t,k=6):
    if int(t*k)%2==0:edge(v,(224,30,50))
def hook(T,t):
    q=T if T<.44 else T-.42;i=0 if q<.13 else 1 if q<.20 else 2;w=0. if T<.20 else fk(T,[(.20,.03),(.42,.40)]);return bay(CLO[i],t,w),T-.20 if T<.62 else T-.62
def ulcer(t):
    l=left(t);g=GD(l) if t<HOLE else fk(t,[(HOLE,1.14),(HOLE+.35,1.32)]);return g
def leakw(t,hard,flare,pw=1.,up=1.):
    im,lin=world(t,1.32,hard,flare,up=up);jet(im,t,HOLE,lin,pw);return im,lin
def frame(t):
    t=float(t)
    if t<c['ago'] or t>=LOOP:                              # knock on wood
        T=t if t<LOOP else 0.;im,q0=hook(T,t if t<LOOP else 0.);x,y=CLO[2]['pt'];dx,dy=shake(q0,8);z=keys(T,[(0,(150,250,1.24)),(.20,(140,226,1.36)),(c['ago'],(136,216,1.52))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2]);knock(v,*q(x-6,y-6),q0)
        if t<LOOP:LB(v,t,.04,c['ago']-.02,'WHY IS HIS BELLY','HARD AS WOOD?',None,GOLD)
    elif t<c['now']:                                       # ten minutes earlier, in the cab
        a=c['ago'];v,q=view(cab(4+int(t*2.4)%2,t,.55+.25*math.sin(t*9)),*keys(t,[(a,(160,300,1.42)),(c['now'],(164,250,1.24))]));LB(v,t,a+.04,c['now']-.04,'10 MINUTES AGO:','INDIGESTION',None,GOLD)
        if t-a<.32:
            r=np.random.default_rng(int(t*30))
            for j in range(7):yy=int(r.integers(0,VH-12));v[yy:yy+int(r.integers(2,9))]=np.roll(v[yy:yy+1],int(r.integers(-40,40)),1)
            for s in(0,26):cv2.fillPoly(v,[np.array([(204+s,40),(226+s,26),(226+s,54)],np.int32)],(255,250,230))
    elif t<c['what']:
        a=c['now'];h1,h2=c['hard'],c['tab'];qq=[t-h for h in(h1,h2)];q0=qq[1] if qq[1]>=0 else qq[0];i=0 if t<h1-.12 else 1 if t<h1-.05 else 2
        if h2-.16<t<h2-.05:i=1
        w=0 if t<h1 else fk(t,[(h1,.03),(h1+.35,.40)]);dx,dy=shake(q0,6);z=keys(t,[(a,(130,250,1.12)),(h1-.05,(152,262,1.40)),(c['what'],(146,266,1.56))]);v,q=view(bay(MID[i],t,w),z[0]+dx,z[1]+dy,z[2]);x,y=MID[2]['pt'];knock(v,*q(x,y),q0);LB(v,t,a+.03,c['what']-.04,"NOW IT'S HARD",'AS A TABLE')
    elif t<c['driver']:
        a=c['what'];i=1 if t<a+.35 else 2;v,q=view(bay(FACE[i],t),*keys(t,[(a,(150,210,1.12)),(c['driver'],(110,150,1.5))]));sweat(v,q,t);LB(v,t,a+.02,c['driver']-.04,'WHAT JUST','HAPPENED?');redge(v,t)
    elif t<c['back']:
        a=c['driver'];v,q=view(street(t),*keys(t,[(a,(150,330,1.14)),(c['back'],(156,352,1.30))]));LB(v,t,a+.03,c['back']-.03,"HE'S A",'TAXI DRIVER',None,GOLD,40)
    elif t<c['weeks']:
        a=c['back'];v,q=view(cab(2+int(t*2.2)%2,t),*keys(t,[(a,(160,250,1.16)),(c['weeks'],(162,232,1.36))]));LB(v,t,a+.02,c['weeks']-.03,'WITH A BAD BACK','')
    elif t<c['all']:                                       # strips pile up on the dashboard
        a=c['weeks'];n=int(cl((t-a-.1)/(c['all']-a-.45))*7.01);ph=(cl((t-a-.1)/(c['all']-a-.45))*7.01)%1;dy=0 if ph>.18 or n==0 else -5*(1-ph/.18);v,q=view(dash(n,t),*[k+j for k,j in zip(keys(t,[(a,(160,240,1.16)),(c['ibu'],(140,222,1.40)),(c['all'],(136,250,1.62))]),(0,dy,0))]);LB(v,t,a+.03,c['ibu']-.03,'FOR WEEKS...','',None,GOLD);LB(v,t,c['ibu'],c['all']-.03,'LIVING ON','IBUPROFEN')
    elif t<c['sore']:                                      # through him, past the stomach
        a=c['all'];b=c['past']+.08
        if t<b:z=keys(t,[(a,(240,440,.58)),(a+.25,(240,470,.62)),(b,(CAPW[0]+30,CAPW[1]+6,2.0))]);v,q=viewL(GW_,*z)
        else:
            im=GN_.copy();sore(im,*CAPN,t,.75);z=keys(t,[(b,(118,254,1.36)),(c['sore']-.15,(104,252,1.9)),(c['sore'],(96,250,5.))]);v,q=viewL(im,*z)
        LB(v,t,a+.05,c['past']-.03,'GO INSIDE','',None,GRN);LB(v,t,c['past'],c['sore']-.05,'JUST PAST','HIS STOMACH',q(CAPN[0],CAPN[1]+15) if t>b+.05 else None,GOLD)
    elif t<c['so']:                                        # the sore digs through, layer after layer
        g=ulcer(t);im,lin=world(t,g,0,0,up=0. if t<HOLE else ss(t,HOLE,HOLE+.2))
        if t<HOLE:splash(im,t,g)
        else:jet(im,t,HOLE,lin,.6+.4*ss(t,HOLE,HOLE+.5))
        dx,dy=shake(t-HOLE,12);z=keys(t,[(c['sore'],(180,560,1.5)),(c['dig'],(180,520,2.1)),(c['ton'],(180,498,2.6)),(HOLE-.05,(180,474,3.1)),(HOLE+.15,(180,440,1.9)),(c['so'],(180,400,1.24))]);v,q=viewL(im,z[0]+dx,z[1]+dy,z[2])
        if 0<=t-HOLE<.08:v[:]=np.clip(v.astype(int)+100,0,255)
        if t<HOLE+.7:score(v,t,left(t))
        else:score(v,t,clock=clk(t))
        LB(v,t,c['sore']+.03,c['dig']-.03,'A SMALL SORE','',None,GOLD);LB(v,t,c['dig'],c['lay']-.03,'DIGS INTO','THE WALL');LB(v,t,c['lay'],c['ton']-.03,'LAYER','AFTER LAYER',None,GOLD);LB(v,t,c['ton'],HOLE-.05,'AND TONIGHT...','');LB(v,t,HOLE+.06,c['so']-.04,'IT CAME OUT THE','OTHER SIDE')
        if t>HOLE:redge(v,t)
    elif t<c['mus']:                                       # acid on the lining
        f=ss(t,c['lin'],c['lin']+.9);im,lin=leakw(t,0,f,.9+.15*math.sin(t*9));z=keys(t,[(c['so'],(180,560,1.5)),(c['spray']-.05,(180,500,1.7)),(c['spray']+.55,(180,300,1.12)),(c['lin'],(180,250,1.3)),(c['feels'],(160,170,1.9)),(c['mus'],(180,160,2.05))]);v,q=viewL(im,*z);score(v,t,clock=clk(t))
        LB(v,t,c['so']+.03,c['spray']-.03,'NOW THE ACID','HAS A WAY OUT',None,GRN);LB(v,t,c['spray'],c['lin']-.03,'IT SPRAYS','INTO THE BELLY');LB(v,t,c['lin'],c['feels']-.02,'ONTO A','THIN LINING',q(150,float(lin[150])+4) if t>c['lin']+.2 else None,BLU);LB(v,t,c['feels'],c['mus']-.03,'IT FEELS','EVERYTHING')
        if t>c['feels']:redge(v,t,8)
    elif t<c['let']:                                       # the muscles slam, a shutter falls
        s=c['slam'];h=ss(t,s-.02,s+.08);im,lin=leakw(t,h,1.);dx,dy=shake(t-s,14);z=keys(t,[(c['mus'],(180,170,1.7)),(s,(180,150,1.8)),(s+.12,(180,130,2.2)),(c['let'],(180,140,1.9))]);v,q=viewL(im,z[0]+dx,z[1]+dy,z[2]);score(v,t,clock=clk(t));sh=c['shut'];p=0 if t<c['metal'] else cl((t-c['metal'])/(sh-c['metal']))**2.6;p=p if t<sh else 1-.05*abs(math.sin((t-sh)*14))*math.exp(-(t-sh)*7)
        j=shake(t-sh,9);u=np.zeros_like(v);shutter(v,p,t)
        if t>sh:v[:]=np.roll(v,int(j[1]),0)
        LB(v,t,c['mus']+.03,c['metal']-.03,'HIS MUSCLES','SLAM SHUT');LB(v,t,c['metal'],c['let']-.03,'LIKE A METAL','SHUTTER',None,GOLD)
        if 0<=t-s<.07:v[:]=np.clip(v.astype(int)+80,0,255)
    elif t<c['lies']:                                      # the hand cannot push it in
        a=c['let'];tr_=1.6*math.sin(t*57);z=keys(t,[(a,(140,226,1.7)),(c['lies'],(140,214,1.44))]);v,q=view(bay(CLO[2],t,.40),z[0]+tr_*.5,z[1]+tr_*.4,z[2]);LB(v,t,a+.02,c['lies']-.02,"HE CAN'T LET GO",'')
    elif t<c['some']:                                      # still; one movement and it burns
        a,b,m=c['lies'],c['bec'],c['mov']
        if t<b:v,q=view(bay(SOLO[0] if t%1.1>.12 else SOLO[1],t,.0),*keys(t,[(a,(128,270,1.14)),(b,(118,270,1.24))]));LB(v,t,a+.02,b-.03,'HE LIES','VERY STILL',None,BLU)
        elif t<m:v,q=view(bay(SOLO[1],t,0,.2),*keys(t,[(b,(130,290,1.5)),(m,(130,286,1.62))]));LB(v,t,b+.02,m+.0,'EVERY MOVEMENT','')
        else:
            u=t-m;i=2 if u<.42 else 3;dx,dy=shake(u,9);z=keys(t,[(m,(120,170,1.3)),(c['some'],(116,158,1.5))]);v,q=view(bay(FACE[i],t,0,0),z[0]+dx,z[1]+dy,z[2]);sweat(v,q,t);LB(v,t,m+.03,c['some']-.03,'BURNS','');redge(v,t,8)
    elif t<c['anta']:                                      # the tempting answer
        a=c['some'];v,q=view(bay(MID[0],t),*keys(t,[(a,(140,262,1.16)),(c['anta'],(136,262,1.26))]));v[:]=(v*.62).astype(np.uint8);r=card(v,t-c['gas']+.12,"IT'S GASTRITIS",'TAKE AN ANTACID',22)
    elif t<c['xray']:                                      # tablet goes straight out through the hole
        a,b=c['anta'],c['but'];im,lin=leakw(t,1.,.8);y=fk(t,[(a,760),(a+.55,600),(b-.1,565),(b+.40,505),(c['hole']-.05,440),(c['hole']+.42,318)]);x=180+fk(t,[(a,-50),(a+.55,-10),(b,0),(b+.3,0),(c['hole'],4),(c['hole']+.42,40)]);tablet(im,x,y,t*5.,15);z=keys(t,[(a,(180,600,1.24)),(b,(180,540,1.5)),(c['hole'],(184,420,1.5)),(c['xray'],(186,390,1.4))]);v,q=viewL(im,*z);score(v,t,clock=clk(t));LB(v,t,a+.03,b-.03,'AN ANTACID?','',None,GOLD)
        if t<b+.62:r=card(v,t-a+1,"IT'S GASTRITIS",'TAKE AN ANTACID',74);cross(v,t-b,*r)
        LB(v,t,b+.02,c['xray']-.03,"YOU CAN'T",'SETTLE A HOLE')
    elif t<c['noair']:                                     # upright film, the dark line
        a,u,d=c['xray'],c['up'],c['dark'];ang=fk(t,[(a,-90),(u-.12,-84),(u+.28,0)]);rv=ss(t,d-.05,d+.55);im=film_('air',ang if abs(ang)>.5 else 0,rv,t)
        if t>u+.1:bubbles(im,ss(t,u+.1,d+.5))
        z=keys(t,[(a,(150,260,1.12)),(d,(150,260,1.14)),(d+.5,(112,282,2.1)),(c['means'],(104,286,2.5)),(c['noair'],(112,284,2.2))]);v,q=view(im,*z);LB(v,t,a+.03,d-.03,'X-RAY HIM','UPRIGHT',None,BLU)
        if t>d+.45:
            x0=int(lp(60,128,ss(t,d+.45,d+.95)));P=[q(x,float(XR['dome'][int(x)])-7) for x in range(56,x0,4)]
            if len(P)>1:cv2.polylines(v,[np.array(P,np.int32)],False,(60,30,0),5);cv2.polylines(v,[np.array(P,np.int32)],False,(255,190,60) if int(t*6)%2 else (255,226,130),2)
        LB(v,t,d+.02,c['under']-.03,'A DARK LINE','OF AIR',None,GOLD);LB(v,t,c['under'],c['means']-.03,'UNDER THE','DIAPHRAGM',q(94,float(XR['dome'][94])+6),GOLD);LB(v,t,c['means'],c['noair']-.03,'THE GUT','HAS LEAKED')
    elif t<c['belly']:
        a=c['noair'];dx=int(lp(300,0,ss(t,a,a+.2)));v,q=view(film_('clear',0,0,t,dx),*keys(t,[(a,(150,262,1.12)),(c['belly'],(140,276,1.3))]));LB(v,t,a+.04,c['belly']-.02,'NO AIR?','',None,BLU)
    elif t<c['clear']:
        a=c['belly'];k=a+.42;i=1 if t<k else 2;dx,dy=shake(t-k,7);z=keys(t,[(a,(150,230,1.3)),(c['clear'],(138,214,1.6))]);v,q=view(bay(CLO[i],t,.40),z[0]+dx,z[1]+dy,z[2]);knock(v,*q(CLO[2]['pt'][0]-6,CLO[2]['pt'][1]-6),t-k);LB(v,t,a+.02,c['clear']-.03,'BUT A BELLY','LIKE THIS?',None,GOLD)
    elif t<c['flu']:
        a=c['clear'];v,q=view(film_('clear',0,0,t),*keys(t,[(a,(150,266,1.14)),(c['flu'],(146,272,1.26))]));r=card(v,t-a+.02,'CLEAR FILM','ALL CLEAR',150);cross(v,t-a-.36,*r);LB(v,t,a+.10,c['flu']-.03,"THAT DOESN'T",'CLEAR HIM')
    elif t<c['surg']:
        a,b=c['flu'],c['anti'];v,q=view(drip(t,ss(t,b-.02,b+.2)),*keys(t,[(a,(96,190,1.32)),(b,(110,196,1.22)),(c['surg'],(150,214,1.12))]));LB(v,t,a+.02,b-.02,'FLUIDS','',None,BLU);LB(v,t,b,c['surg']-.03,'ANTIBIOTICS','',None,GOLD)
    elif t<c['dont']:
        a,b=c['surg'],c['snow']-.42
        if t<b:v,q=view(SURG[min(2,int((t-a)*3.4))],*keys(t,[(a,(150,240,1.14)),(b,(150,214,1.5))]));LB(v,t,a+.02,b-.02,'AND A SURGEON','',None,GRN)
        else:im,lin=world(t,1.32,.0,0.);patch(im,ss(t,b-.05,b+.18));stitches(im,cl((t-b-.12)/.34));v,q=viewL(im,*keys(t,[(b,(180,430,1.7)),(c['dont'],(180,440,2.1))]));score(v,t,clock=clk(t)) if t<b+.36 else score(v,t,done=1.);LB(v,t,b+.0,c['dont']-.01,'NOW','',None,GRN)
    elif t<c['ind']:                                       # no camera
        a,b=c['dont'],c['hunt'];im=GN_.copy();sore(im,*CAPN,t,.9,True);scope(im,.45+.52*ss(t,a,b+.2),t);v,q=viewL(im,*keys(t,[(a,(150,200,.96)),(b,(140,236,1.1)),(c['ind'],(134,246,1.2))]));r=card(v,t-a-.02,'SEND A CAMERA','TO FIND THE HOLE',44);cross(v,t-b+.06,*r);LB(v,t,a+.05,c['ind']-.04,"DON'T SEND",'A CAMERA DOWN')
        if t>b:redge(v,t)
    elif t<c['turn']:
        a=c['ind'];v,q=view(cab(4+int(t*2.4)%2,t,.6),*keys(t,[(a,(160,270,1.24)),(c['turn'],(164,286,1.4))]));LB(v,t,a+.02,c['turn']-.02,"INDIGESTION",'',None,GOLD)
    else:
        a=c['turn'];w=fk(t,[(a+.05,.02),(c['wood']+.25,.40)]);z=keys(t,[(a,(126,270,1.2)),(c['wood'],(148,266,1.45)),(LOOP,(142,280,2.2))]);dx,dy=shake(t-c['wood'],5);v,q=view(bay(MID[2],t,w),z[0]+dx,z[1]+dy,z[2]);knock(v,*q(*MID[2]['pt']),t-c['wood']);LB(v,t,a+.02,LOOP-.06,"DOESN'T TURN",'A MAN TO WOOD',None,GOLD)
    return cuts(v,t,c,['ago','now','what','driver','back','weeks','all','sore','mus','let','lies','some','anta','xray','noair','belly','clear','flu','surg','dont','ind','turn',LOOP])
_A=FACE[0]['A'];_SW=[]
for _x,_y in((-.030,.846),(.004,.852),(.034,.842),(-.046,.822),(.050,.800),(.018,.838)):
    _d=np.where((_A[...,2]>.0)&FACE[0]['m']&~FACE[0]['k'],np.hypot(_A[...,0]-_x,_A[...,1]-_y),9);_i=np.unravel_index(_d.argmin(),_d.shape)
    if _d.min()<.006:_SW.append((_i[1],_i[0]))
def sweat(v,q,t):
    """beads on the forehead and temple"""
    for j,(x,y) in enumerate(_SW):
        x,y=q(x+1.5*((t*.5+j*.3)%1),y+4*((t*.5+j*.3)%1));cv2.ellipse(v,(x,y),(3,4),-30,0,360,(96,60,50),-1);cv2.ellipse(v,(x,y),(2,3),-30,0,360,(176,216,230),-1);v[max(0,y-2):max(0,y),max(0,x-1):max(0,x)]=(250,255,255)
if __name__=='__main__':
    if sys.argv[1]=='z':
        import time;T=time.time()
        for x in sys.argv[2:]:frame(float(x));print(x,round(time.time()-T,3));T=time.time()
    else:main('woodenbelly',frame,DUR,sys.argv)
