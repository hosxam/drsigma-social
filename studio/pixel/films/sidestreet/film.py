"""His liver is the problem. So why is he vomiting blood?  A night city with one bridge."""
import sys;sys.path[:0]=['/home/claude/px/vid/sidestreet','/home/claude/px']
from parts import *
C,DUR=cues('sidestreet',dict(so=('so why',0,-.22),nearly=('nearly all',0,-.12),cross=('has to',0,-.05),think=('think of',0,-.10),every=('every road',0,-.06),one=('one bridge',0,-.05),after=('after years',0,-.08),that=('that bridge',0,-.06),full=('full of',0,0),traffic=('the traffic',0,-.10),press=('the pressure',0,-.05),climbs=('climbs',0,0),andb=('and the',0,-.06),looks=('looking for',0,-.05),sidest=('side street',0,0),finds=('it finds',0,-.10),bottom=('at the',0,-.05),small=('small veins',0,-.12),thin=('with thin',0,-.05),never=('never built',0,-.06),stretch=('they stretch',0,-.08),bulge=('they bulge',0,-.08),tonight=('and tonight',0,-.06),burst=('bursts',0,.02),his=('his pressure',0,-.10),falling=('falling',0,0),some=('someone hangs',0,-.12),lit=('liters',0,-.06),of=('of salt',0,.02),water=('water',0,-.04),look=('look at',0,-.04),more=('more volume',0,-.10),morep=('more pressure',0,-.06),opens=('opens again',0,0),go=('go gently',0,-.12),just=('just enough',0,-.08),safe=('to keep',0,-.04),drug=('then a',0,-.10),lowers=('that lowers',0,.05),like=('like',0,-.12),anti=('and an',0,-.10),early=('early',0,-.12),prot=('protect his',0,-.12),within=('then within',0,-.12),twelve=('12 hours',0,0),camera=('a camera',0,-.10),down=('goes down',0,0),band=('and a',0,-.10),closes=('closes the',0,-.05),vein=('vein',1,0),came=('the blood came',0,-.10),but=('but the',0,-.10),jam=('traffic jam',0,.02),inliv=('in his',0,-.05)),tail=1.05)
c=C;LOOP=DUR-.50
TR=TF.run({k:c[k] for k in('think','after','full','looks','finds','drug','lowers','like','jam')})
def cars(n,t):t0,L=TR[n];return L[int(cl((t-t0)*30,0,len(L)-1))]
def bagswing(t,t0):q=t-t0;return 7*math.exp(-q*2.6)*math.sin(q*9) if q>0 else 0
def hang(im,kind,x,t,t0,y=70,used=0.,hand=True,sc=1.):
    """a gloved hand lifts the bag on to the rail"""
    u=ss(t,t0-.30,t0);
    if t<t0-.30:return None
    yy=lp(420,y,u);xx=x+lp(40,0,u)
    if t>=t0:yy=y;xx=x
    q=bag(im,kind,xx,yy,bagswing(t,t0) if t>t0 else lp(-10,0,u),used,sc)
    if hand and t<t0+.40:o=ss(t,t0+.08,t0+.40);spaste(im,HN['fist'],xx+20+60*o,yy+122*sc+230*o,1.05)
    return q
def rail(im,y=64):k=np.abs(Y_-y)<4;im[dil(k)]=(8,10,20);im[k]=ramp(np.clip(.75-.09*(Y_-y+4),0,.99),hx('30384c 6a768e a4b0c4 dce6f0'),.5)[k]
def pl(t):
    """vein pressure 0..1"""
    return keys(t,[(0,(.24,)),(c['traffic'],(.26,)),(c['press'],(.40,)),(c['climbs']+.4,(.70,)),(c['stretch'],(.76,)),(c['tonight'],(.95,)),(c['burst'],(1.,)),(c['burst']+.4,(.62,)),(c['look'],(.60,)),(c['more'],(.62,)),(c['morep']+.1,(.86,)),(c['opens'],(1.,)),(c['opens']+.3,(.78,)),(c['drug'],(.74,)),(c['lowers'],(.72,)),(c['like']-.1,(.44,)),(c['anti'],(.30,)),(50,(.30,))])[0]
def veincam(t,dx=0,dy=0):return 196+dx,240+dy
def frame(t):
    if t<c['so']:                                  # ------------ a swollen vein gives way
        q=t-.28;s=1.0 if q<0 else lp(1.,.86,ss(q,0,.5));dx,dy=shake(q,7);im=sect(t,s,hole=ss(q,0,.09),out=ss(q,.0,.35),t0=.28,puls=1 if q<0 else 0)
        v,p=cam(im,186+dx,238+dy,lp(1.62,1.40,ss(t,.28,1.3)));flash(v,q) if q<.14 else None
        if q>0 and int(t*7)%2==0:edge(v,(200,30,50))
        LB(v,t,.10,c['so']-.02,'HIS LIVER','IS THE PROBLEM',None,RED,376)
    elif t<c['nearly']:                            # ------------ him, over the bowl
        a=c['so'];q=t-a;im=WARD.copy();he=max(0,math.sin(q*6.2))**2;u=ss(t,a-.1,a+.35);x=150;y=196+16*he
        man(im,x,y,1.0,t,.30,1.5*math.sin(q*3),1,open=(.18+.10*(1-he),)*2,worry=1.,brow=(.35,.35),gaze=(0,-4))
        yb=lp(430,284,u)+5*he;glow(im,150,yb-2,74,(255,140,96),.24+.06*he);basin(im,150,yb,t,he)
        v,p=cam(im,*keys(t,[(a,(150,262,1.12)),(c['nearly'],(150,248,1.24))]));LB(v,t,a+.05,c['nearly']-.03,'SO WHY IS HE','VOMITING BLOOD?',None,RED,376)
    elif t<c['think']:                             # ------------ gut -> liver
        a=c['nearly'];b=c['cross'];im=body(t,0,-1,1.15)
        v,p=cam(im,*keys(t,[(a,(196,470,1.30)),(b,(186,360,1.36)),(c['think']-.2,(150,262,1.62)),(c['think'],(140,250,2.3))]))
        LB(v,t,a+.05,b-.03,'NEARLY ALL BLOOD','FROM HIS GUT',None,BLU);LB(v,t,b,c['think']-.05,'HAS TO CROSS','THE LIVER',p(90,215),GOLD)
    elif t<c['finds']:                             # ------------ the city
        a=c['think'];sc=ss(t,c['after']+.1,c['full']+.35);hot=ss(t,c['traffic'],c['climbs']);sg=ss(t,c['looks']+.05,c['finds']-.05)
        im=city(t,sc,cars('A',t),sg,hot)
        v,p=cam(im,*keys(t,[(a,(182,470,1.0)),(c['every']-.1,(182,470,1.02)),(c['one'],(178,330,1.06)),(c['after'],(170,312,1.14)),(c['that'],(158,308,1.62)),(c['traffic']-.1,(160,308,1.76)),(c['traffic']+.35,(182,404,1.30)),(c['press']+.2,(180,376,1.10)),(c['andb'],(182,374,1.14)),(c['looks']+.2,(222,398,1.48)),(c['finds'],(262,330,1.62))]))
        LB(v,t,a+.06,c['every']-.03,'THINK OF','A CITY',None,BLU);LB(v,t,c['every'],c['one']-.03,'EVERY ROAD','LEADS OVER',None,GOLD);LB(v,t,c['one'],c['after']-.03,'ONE BRIDGE:','THE LIVER',p(112,318),GOLD)
        LB(v,t,c['after']+.03,c['that']-.03,'YEARS','OF DAMAGE');LB(v,t,c['that'],c['traffic']-.03,'THE BRIDGE IS','FULL OF SCAR',p(176,318));LB(v,t,c['traffic'],c['press']-.03,'THE TRAFFIC','BACKS UP');LB(v,t,c['press'],c['andb']-.03,'THE PRESSURE','CLIMBS');LB(v,t,c['andb'],c['finds']-.04,'BLOOD LOOKS FOR','A SIDE STREET',None,GOLD)
        gauge(v,t,c['press']-.02,pl(t))
        if t>c['climbs'] and t<c['looks'] and int(t*6)%2:edge(v,(190,28,46))
    elif t<c['small']:                             # ------------ where that is in him
        a=c['finds'];b=c['bottom'];im=body(t,2,1 if t<b+.5 else 2,.5,1.,.42*ss(t,b,b+.4),ss(t,a-.1,b+.55))
        x,y=dpt(.72);v,p=cam(im,*keys(t,[(a,(180,262,1.45)),(a+.45,(186,232,1.55)),(b+.55,(176,130,1.95)),(c['small']-.2,(x,y+4,2.3)),(c['small'],(x,y,3.6))]))
        LB(v,t,a+.05,b-.03,'IT FINDS ONE','',p(*dpt(.24)),GOLD);LB(v,t,b,c['small']-.05,'THE BOTTOM OF','THE FOOD PIPE',p(x,y),RED,384);gauge(v,t,a-1,pl(t))
    elif t<c['his']:                               # ------------ the wall from inside
        a=c['small'];s=keys(t,[(a,(.10,)),(c['never'],(.16,)),(c['stretch'],(.24,)),(c['stretch']+.5,(.55,)),(c['bulge'],(.60,)),(c['bulge']+.5,(.90,)),(c['tonight'],(.93,)),(c['burst'],(1.,)),(c['his'],(.90,))])[0]
        q=t-c['burst'];im=sect(t,s,hole=ss(q,0,.08),out=ss(q,0,.3),t0=c['burst'],puls=ss(t,c['stretch'],c['bulge']) if q<0 else 0);dx,dy=shake(q,7)
        v,p=cam(im,*keys(t,[(a,(150,250,1.12)),(c['thin'],(196,244,1.5)),(c['never'],(200,240,1.75)),(c['stretch'],(188,240,1.36)),(c['bulge'],(190,238,1.46)),(c['burst']-.1,(192+dx,238+dy,1.70)),(c['his'],(180+dx,240+dy,1.42))]))
        LB(v,t,a+.06,c['thin']-.03,'SMALL VEINS','',p(vedge(s,190)+7,190),BLU);LB(v,t,c['thin'],c['never']-.03,'THIN WALLS','',p(vedge(s,262)+3,262),BLU);LB(v,t,c['never'],c['stretch']-.03,'NEVER BUILT','FOR THIS');LB(v,t,c['stretch'],c['bulge']-.03,'THEY STRETCH','',None,GOLD);LB(v,t,c['bulge'],c['tonight']-.03,'THEY BULGE','');LB(v,t,c['tonight'],c['his']-.04,'TONIGHT','ONE BURSTS')
        if c['stretch']<t<c['tonight']+.3:
            k=ss(t,c['stretch'],c['stretch']+.2)
            for yy in(178,236,300):x,y=p(vedge(s,yy)-3-4*abs(math.sin(t*8)),yy);arrow(v,x-8,y,-20,0,k)
        gauge(v,t,a-1,pl(t))
        if q>0:flash(v,q) if q<.14 else None;edge(v,(200,30,50)) if int(t*7)%2 else None
    elif t<c['some']:                              # ------------ his own pressure falls
        a=c['his'];im=BED.copy();man(im,150,326,.86,t,.50,4*math.sin(t*1.1),1,open=(.42*blink(t),)*2,worry=.8,brow=(.1,.1),gaze=(2*math.sin(t*2),-2));v,p=cam(im,*keys(t,[(a,(150,300,1.16)),(c['some'],(150,318,1.32))]));LB(v,t,a+.05,c['some']-.03,'HIS PRESSURE','IS FALLING',None,RED,376);bpfall(v,t,a+.02,fwd(t,a,c['falling']+.4))
        if int(t*6)%2:edge(v,(170,24,44))
    elif t<c['look']:                              # ------------ litres of salt water
        a=c['some'];im=BED.copy();man(im,150,340,.80,t,.50,2*math.sin(t),1,open=(.30*blink(t),)*2,worry=.6);rail(im,44);T_=[c['lit']-.10,c['of']+.02,c['water']]
        for x,t0 in zip((204,150,96),T_):
            q=hang(im,'S',x,t,t0,50,.5*fwd(t,t0+.1,t0+1.6),True,1.0)
            if q and t>t0:tube(im,bez([q,(q[0],q[1]+40),(150+.2*(x-150),300),(150+(x-150)*.25,430)],14),(130,204,246),3)
        dx,dy=[sum(z) for z in zip(*[shake(t-t0,3) for t0 in T_])];v,p=cam(im,*keys(t,[(a,(150+dx,262+dy,1.12)),(c['look'],(150+dx,226+dy,1.20))]));LB(v,t,a+.05,c['lit']-.04,'SOMEONE HANGS UP','',None,BLU,376);LB(v,t,c['lit'],c['look']-.03,'LITRES OF','SALT WATER',None,BLU,376)
    elif t<c['go']:                                # ------------ look at the vein
        a=c['look'];s=keys(t,[(a,(.62,)),(c['more'],(.64,)),(c['morep'],(.84,)),(c['opens'],(1.,)),(c['go'],(.92,))])[0];q=t-c['opens'];fl=ss(t,a+.1,c['more']+.4)
        im=sect(t,s,hole=.75 if q<0 else 1.,out=ss(q,0,.3),plug=1. if q<0 else max(.02,1-cl(q/.45)),fluid=fl,t0=c['opens'],vs=1+.9*fl,puls=ss(t,c['more'],c['morep']) if q<0 else 0);dx,dy=shake(q,8)
        v,p=cam(im,*keys(t,[(a,(196,240,1.95)),(c['more'],(192,240,1.56)),(c['morep']+.3,(190+dx,240+dy,1.66)),(c['opens'],(190+dx,240+dy,1.72)),(c['go'],(176+dx,246+dy,1.36))]))
        LB(v,t,a+.05,c['more']-.03,'LOOK AT','THE VEIN',p(vedge(s)-2,YB),BLU);LB(v,t,c['more'],c['morep']-.03,'MORE VOLUME','',None,BLU);LB(v,t,c['morep'],c['opens']-.22,'MORE PRESSURE','');gauge(v,t,a-.1,pl(t))
        if t>c['opens']-.20:B=card(v,t-c['opens']+.20,'FILL HIM WITH','SALINE',300);cross(v,t-c['opens']-.02,*B)
        if q>0:flash(v,q) if q<.14 else None;edge(v,(200,30,50)) if int(t*7)%2 else None
    elif t<c['drug']:                              # ------------ one small bag of blood, slowly
        a=c['go'];im=BED.copy();man(im,150,344,.80,t,.34,1.4*math.sin(t),0,open=(.5*blink(t),)*2,worry=.35);rail(im,44)
        if t<a+.45:
            for x in(204,150,96):bag(im,'S',x+300*ss(t,a+.08+x*.0005,a+.42),50,-14*ss(t,a,a+.3),.5)
        t0=c['just']-.02;q=hang(im,'B',150,t,t0,50,.35*fwd(t,t0,c['drug']+1),True,.80)
        if q and t>t0:
            cx_,cy_=q;tube(im,[(cx_,cy_),(cx_,cy_+14)],(206,60,60),3);k=(np.abs(X_-cx_)<7)&(np.abs(Y_-cy_-30)<17);im[dil(k,3)]=(10,14,26);im[k]=(188,210,226);im[k&(Y_>cy_+37)]=(170,28,40);f=(t*1.5)%1;cv2.circle(im,(int(cx_),int(cy_+15+22*f*f)),2,(190,24,36),-1);tube(im,bez([(cx_,cy_+48),(cx_,cy_+90),(210,340),(196,440)],14),(190,40,48),3)
        v,p=cam(im,*keys(t,[(a,(150,250,1.12)),(c['just']+.3,(150,186,1.30)),(c['safe'],(150,190,1.36)),(c['drug'],(150,262,1.22))]));LB(v,t,a+.05,c['just']-.04,'GO GENTLY','',None,GRN);LB(v,t,c['just']+.02,c['safe']-.03,'JUST ENOUGH','BLOOD',None,GRN,376);LB(v,t,c['safe'],c['drug']-.03,'TO KEEP','HIM SAFE',None,GRN,376)
    elif t<c['like']:                              # ------------ fewer cars before the bridge
        a=c['drug'];im=city(t,1.,cars('B',t),1.-ss(t,c['lowers'],c['like']),1-ss(t,c['lowers'],c['like']-.2));e=ss(t,c['lowers']-.05,c['lowers']+.25)
        if e>0:
            for k_ in TF.BRN:
                x,y,z,ex,ey=TF.pos(k_,{'a':-86,'b':-74,'c':-74,'d':-86}[k_],0);n=np.array([-ey,ex]);
                for s_ in(-1,1):
                    a0=np.array([x,y])+n*s_*15;b0=np.array([x,y])+n*s_*lp(15,4,e);cv2.line(im,tuple(a0.astype(int)),tuple(b0.astype(int)),(6,26,22),9);cv2.line(im,tuple(a0.astype(int)),tuple(b0.astype(int)),(60,214,150),5);cv2.line(im,tuple(a0.astype(int)),tuple(b0.astype(int)),(190,255,220),1)
                glow(im,x,y,30,(80,255,170),.5*e)
        v,p=cam(im,*keys(t,[(a,(180,382,1.14)),(c['lowers'],(180,440,1.34)),(c['like'],(180,440,1.40))]));gauge(v,t,a-.1,pl(t));LB(v,t,a+.05,c['lowers']-.03,'THEN A DRUG','',None,GRN);LB(v,t,c['lowers']+.02,c['like']-.04,'LOWERS PRESSURE','BEHIND THE BRIDGE',None,GRN)
    elif t<c['anti']:                              # ------------ like terlipressin
        a=c['like'];s=lp(.74,.42,ss(t,a+.1,c['anti']));im=sect(t,s,hole=.4,plug=1.,drug=1.,vs=.7);v,p=cam(im,*keys(t,[(a,(196,250,1.5)),(c['anti'],(192,246,1.36))]));gauge(v,t,a-1,pl(t));x0=int(lp(280,8,ss(t,a-.05,a+.18)));w_=min(254,VW-x0);v[82:154,x0:x0+w_]=(8,12,28);v[84:152,min(x0+2,VW-1):x0+w_-2]=(22,60,62);v[84:152:6,min(x0+2,VW-1):x0+w_-2]=(28,72,74);syringe(v,x0+62,118,lp(.1,.7,fwd(t,a+.2,c['anti'])));LB(v,t,a+.05,c['anti']-.03,'LIKE','TERLIPRESSIN',None,GRN)
    elif t<c['prot']:                              # ------------ and an antibiotic
        a=c['anti'];im=BED.copy();man(im,150,344,.80,t,.24,1.2*math.sin(t),0,open=(.55*blink(t),)*2,worry=.2);rail(im,44);q=bag(im,'B',92,50,0,.3,.80);tube(im,bez([q,(q[0],q[1]+60),(120,330),(130,440)],14),(190,40,48),3)
        t0=c['anti']+.42;q=hang(im,'A',196,t,t0,50,.1,True,1.0)
        if q and t>t0:tube(im,bez([q,(q[0],q[1]+60),(196,330),(180,440)],14),(246,206,96),3)
        dx,dy=shake(t-t0,3);v,p=cam(im,*keys(t,[(a,(150+dx,250+dy,1.12)),(c['early'],(168+dx,196+dy,1.34)),(c['prot'],(172+dx,190+dy,1.42))]));LB(v,t,a+.05,c['prot']-.03,'AN ANTIBIOTIC','EARLY' if t>c['early'] else ' ',None,GRN,376)
    elif t<c['within']:                            # ------------ airway
        a=c['prot'];im=airway(t,ss(t,a+.05,a+.62),ss(t,a+.62,a+.82));v,p=cam(im,*keys(t,[(a,(150,250,1.2)),(a+.6,(176,312,1.5)),(c['within'],(182,326,1.66))]));LB(v,t,a+.05,c['within']-.03,'PROTECT','HIS AIRWAY',None,GRN)
    elif t<c['camera']:                            # ------------ 12 hours
        a=c['within'];im=(city(t*3,1.,cars('C',c['jam']+.5),0,0)[60:580,30:330]*.42).astype(np.uint8);clockf(im,150,206,86,12*ss(t,a+.1,c['camera']-.12));v,p=cam(im,*keys(t,[(a,(150,240,1.12)),(c['camera'],(150,232,1.24))]));LB(v,t,a+.05,c['camera']-.03,'WITHIN','12 HOURS',None,GRN)
    elif t<c['band']:                              # ------------ the camera goes down
        a=c['camera'];q=fwd(t,a-.1,c['band']);im=np.clip(TUN['im'][int(q*17.99)]*1.45+8,0,255).astype(np.uint8);R=np.hypot(X_-150,Y_-234);k=R>121;im[k]=(5,6,12);im[(R>118)&(R<=121)]=(84,92,140);k=(R<=118)&(R>90)&(BM<(R-90)/40);im[k]=(im[k]*.5).astype(np.uint8);v,p=cam(im,150+2*math.sin(t*4),240+2*math.cos(t*5),1.10);txt(v,(30,40),'CAMERA',VT(32),(200,214,240));cv2.circle(v,(20,57),4,(232,40,50) if int(t*3)%2 else (80,20,30),-1);LB(v,t,a+.05,c['band']-.03,'A CAMERA','GOES DOWN',None,GRN,376)
    elif t<c['came']:                              # ------------ the band
        a=c['band'];b=c['closes']+.02;u=ss(t,a+.15,b-.10);r=fwd(t,b,b+.09);sh=ss(t,b+.35,c['came']+.1)*.6;o=ss(t,b+.22,b+.50);im=bandv(t,u,r,sh,o);dx,dy=shake(t-b-.05,6);v,p=cam(im,*keys(t,[(a,(178+dx,250+dy,1.14)),(b,(186+dx,250+dy,1.44)),(c['came'],(196+dx,250+dy,1.62))]))
        LB(v,t,a+.05,b-.03,'A TINY','RUBBER BAND',None,BLU);LB(v,t,b,c['came']-.03,'CLOSES','THE VEIN',p(224,250) if t>b+.1 else None,GRN)
        if 0<t-b<.35:
            x,y=p(224,250);w=int(10+150*(t-b));cv2.circle(v,(x,y),w,(190,220,255),2)
    elif t<c['jam']-.02:                           # ------------ the food pipe, then down to the liver
        a=c['came'];b=c['but'];im=body(t,2,2,.4,1.,.40*(1-ss(t,b,b+.4)),1.);x,y=dpt(.72);v,p=cam(im,*keys(t,[(a,(x,y+4,2.1)),(b,(x-2,y+14,1.8)),(c['jam'],(140,262,1.8))]));LB(v,t,a+.05,b-.03,'IT CAME FROM','HIS FOOD PIPE',p(x,y),RED,384);LB(v,t,b,c['jam']-.05,'BUT THE','TRAFFIC JAM',None,GOLD)
    elif t<LOOP:                                   # ------------ the bridge
        a=c['jam'];im=city(t,1.,cars('C',t),1.,1.);v,p=cam(im,*keys(t,[(a,(180,400,1.10)),(c['inliv']+.1,(172,350,1.20)),(LOOP-.25,(168,306,1.42)),(LOOP,(230,300,2.6))]));gauge(v,t,a,.92);LB(v,t,a+.06,LOOP-.08,'THE JAM WAS','IN HIS LIVER',p(100,314),RED)
        if int(t*6)%2:edge(v,(190,28,46))
    else:                                          # ------------ and the vein is full again
        im=sect(t-DUR,1.,puls=1);v,p=cam(im,186,238,lp(1.50,1.62,ss(t,LOOP,DUR)))
    return cuts(v,t,C,['so','nearly','think','finds','small','his','some','look','go','drug','like','anti','prot','within','camera','band','came',c['jam']-.02,LOOP])
if __name__=='__main__':main('sidestreet',frame,DUR,sys.argv)
