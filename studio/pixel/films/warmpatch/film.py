"""Corneal ulcer: the clear window of a contact lens wearer's eye, and why a patch turns it into a warm still room."""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/warmpatch')
from kit import *
import kit
from scene import *
C,DUR=cues('warmpatch',dict(light=('and he cant',0,-.06),soft=('a soft patch',0,-.08),why=('why would',0,-.05),slept=('he slept',0,-.06),on=('and on',0,-.06),white=('theres a',0,-.04),surf=('the surface',0,-.08),bact=('bacteria',0,-.08),open=('now an',0,-.08),blink=('every blink',0,-.05),tears=('tears',0,-.05),put=('put a patch',0,-.03),stops=('and all',0,-.03),warm=('its warm',0,-.08),still=('its still',0,-.05),wash=('nothing gets',0,-.08),one=('so one',0,-.06),two=('becomes two',0,.10),four=('two become',0,.10),deep=('and the ulcer',0,-.05),fast=('fast',0,-.03),keep=('and the patch',0,-.08),med=('the medicine',0,-.03),leave=('so leave',0,-.05),lens=('lenses out',0,-.36),spec=('he needs',0,-.08),urg=('urgently',0,-.08),samp=('they take',0,-.08),start=('and start',0,-.05),again=('again and',0,-.03),ster=('and no steroid',0,-.08),worse=('they can',0,-.06),fing=('a sore finger',0,-.08),plas=('wants a',0,-.02),eye=('a sore eye',0,-.08),wants=('wants to',0,-.03)),tail=1.0)
c=C;AMB=(236,150,40);TL=(20,150,138);GR=(70,176,60);CUT=['light','soft','slept','on','surf','open','blink','put','stops','keep','leave','lens','spec','urg','samp','start','ster','worse','fing','eye']
ptx=lambda q:(int(cl(q[0],8,VW-8)),int(cl(q[1],8,VH-120)))
def bump(t,a,b):return max(0.,math.sin(math.pi*cl((t-a)/(b-a))))
# ------------------------------------------------ score: germs in the tear layer
def germs(v,t,t0,n,t1=99,pop=99.):
    if t<t0 or t>t1:return
    y=int(lp(-60,24,ss(t,t0,t0+.18)));x,w,h=12,246,46
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(10,24,14);v[y-1:y+h+1,x-1:x+w+1]=(120,190,110);v[y:y+h,x:x+w]=(10,30,20);hot=n>=8;col=(255,96,90) if hot else (150,240,110)
    txt(v,(x+9,y+24),'GERMS',VT(32),(214,240,206),'lm');z=pop<.16;txt(v,(x+113,y+24-(3 if z else 0)),str(n),VT(48) if z else VT(32),(255,255,230) if z else col,'mm')
    for i in range(8):
        xx=x+136+i*13;k=np.s_[y+13:y+33,xx:xx+9]
        if i<n:v[y+12:y+34,xx-1:xx+10]=(4,16,8);v[k]=(52,166,60) if not hot else (198,70,60);v[y+14:y+32,xx+1:xx+4]=(162,234,118) if not hot else (255,170,130)
        else:v[k]=(20,50,34)
def grip(t,x,y,i=3,on=1.):glov=(x+66+lp(110,0,on),y-52+lp(30,0,on));return glov
# places for the eight germs inside the still tear layer (canvas x, dy above the cut edge, angle)
S1=[(150,-2,.5)]
S2=[(139,3,.9),(166,-8,-.4)]
S4=[(128,-14,.5),(146,12,1.2),(163,-10,-.5),(176,8,-1.1)]
S8=[(112,-24,.2),(132,2,.9),(145,24,1.4),(158,-22,-.3),(162,30,1.7),(172,6,-1.0),(196,-26,.3),(148,-4,.1)]
PAR2=[0,0];PAR4=[0,0,1,1];PAR8=[0,0,1,1,3,2,2,3]
def colony(im,t,oy,sc=1.3,bias=0.):
    """1 -> 2 -> 4 -> 8 by real splitting: stretch, pinch, part"""
    a,b,d=c['two'],c['four'],c['deep']+.35
    def at(P,i):x,dy,an=P[i];return np.array([x,EDGE[int(x)]+oy+dy,an])
    if t<a:n=1
    elif t<b:n=2
    elif t<d:n=4
    else:n=8
    T0,Q,PA=({1:(None,S1,None),2:(a,S2,(S1,PAR2)),4:(b,S4,(S2,PAR4)),8:(d,S8,(S4,PAR8))})[n];nx={1:a,2:b,4:d,8:1e9}[n]
    for i in range(len(Q)):
        p=at(Q,i)
        if T0 is not None:u=ss(t,T0,T0+.34);o=at(PA[0],PA[1][i]);p=o+(p-o)*u
        pin=ss(t,nx-.26,nx) if n<8 else 0.;rod(im,p[0]+.8*math.sin(t*2+i),p[1]+.8*math.cos(t*1.7+i),p[2]+.08*math.sin(t*2.3+i),t,sc,pin,seed=i)
    return n
def stage(t):return lp(.0,1.,cl((math.floor((t-c['deep']-.25)/.13)+1)*.1) if t>c['deep']+.25 else 0.)
def face(t,x,y,cam,gl=1.,i=3,**f):
    im=him(t,**f);sx,sy=x,y
    if x is not None:
        pathand(im,x,y)
        if gl>0:glove(im,x+27+lp(150,0,gl),y-74+lp(46,0,gl),i,.60,8)
    return view(im,*cam)
# ------------------------------------------------ film
def frame(t):
    if t<c['light']:                                  # 1 the patch comes down, a gloved hand stops it
        k=ss(t,0,.36);q=t-.40;sh=5*math.exp(-q*6)*math.sin(q*34) if q>0 else 0;x,y=lp(204,170,k)+sh*.6,lp(92,170,k)-sh+1.2*math.sin(t*5);v,p=face(t,x,y,keys(t,[(0,(156,222,1.10)),(.4,(158,216,1.14)),(c['light'],(162,212,1.20))]),ss(t,.10,.38),0 if t<.3 else 3,open=(.62,1.),pain=.45,red=1.,wet=t%7,gaze=(.8,1.));LB(v,t,.02,c['light']-.03,'HIS EYE IS RED',"IT'S STREAMING",None,RED)
    elif t<c['soft']:                                 # 2 light hurts
        a=c['light'];s=ss(t,a+.10,a+.75);im=MC.face(open=(lp(.80,.20,ss(t,a+.25,a+.8))+.05*math.sin(t*9),1.),pain=lp(.3,1.,s),red=1.,wet=t%7,gaze=(0,-.3)).copy();im[~MC.m]=ROOM[~MC.m];tears(im,MC,t,1.);x=XG*.8+YG*.55;b=(np.abs(x-lp(-60,230,s))<74)&(BT<.50);im[b]=np.clip(im[b]*.70+np.array([98,84,48]),0,255).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['soft'],(156,250,1.30))]));LB(v,t,a+.02,c['soft']-.03,"HE CAN'T STAND",'THE LIGHT',None,AMB)
    elif t<c['slept']:                                # 3 so kind ... so why the worst thing
        a=c['soft'];w=c['why'];u=ss(t,a+.05,a+.75);r=ss(t,w,w+.35);x=lp(lp(172,160,u),182,r);y=lp(lp(176,214,u),168,r)+1.0*math.sin(t*4);v,p=face(t,x,y,keys(t,[(a,(158,224,1.14)),(w,(162,216,1.22)),(c['slept'],(164,206,1.32))]),lp(.62,1.,r),1 if t<w else 3,open=(.5,1.),pain=.35*(1-u)+.4*r,red=1.,wet=t%7,gaze=(lp(0,1.2,r),0),brow=.5*r)
        LB(v,t,a+.02,w-.03,'A SOFT PATCH','WOULD FEEL KIND',None,AMB);LB(v,t,w+.02,c['slept']-.03,'WHY IS IT THE','WORST THING?',None,RED)
    elif t<c['on']:                                   # 4 asleep with lenses in
        a=c['slept'];im=bed(t);x,y=bedeye();q=(t-a)/.5;v,p=view(im,*keys(t,[(a,(150,270,1.12)),(c['on'],(132,262,1.32))]));e=p(x,y-3);g=ss(t,a+.25,a+.55)
        for R,al in((15+2*math.sin(t*4),1.),(15+26*((t*.8)%1),1-((t*.8)%1))):
            m=(np.abs(np.hypot(*(np.mgrid[0:VH,0:VW]-np.array([e[1],e[0]])[:,None,None]))-R)<1.3)&(BM[:VH,:VW]<al*g);v[m]=(130,236,255)
        LB(v,t,a+.02,c['on']-.03,'HE SLEPT IN HIS','CONTACT LENSES',None,BLU,300)
    elif t<c['surf']:                                 # 5 the real eye turns: clear dome, thin lens, white spot
        a=c['on'];w=c['white'];im,s,ap=ball(t,lp(0,9.0,ss(t,a+.08,a+.95))-lp(0,6.6,ss(t,a+1.05,w+.15)),spot=1. if t>w-.15 else 0.);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(a+1.0,(110,258,1.40)),(w,(120,258,1.40)),(c['surf'],(s[0]+16,s[1]+16,2.3))]))
        LB(v,t,a+.02,w-.03,'ON THE CLEAR','WINDOW OF HIS EYE',ptx(p(ap[0]+4,ap[1]+30)),BLU);LB(v,t,w+.02,c['surf']-.03,"THERE'S A",'WHITE SPOT',ptx(p(*s)),RED)
    elif t<c['open']:                                 # 6 the wall is broken, germs under the lens
        a=c['surf'];b=c['bact'];im=mac(t,.0+.1*ss(t,b,c['open']));
        for i in range(6):
            q=ss(t,b-.25+i*.10,b+.55+i*.12);x=lp(-40-20*i,[128,146,160,172,112,190][i],q);dy=lp(20,[14,3,16,26,30,20][i],q);X=int(cl(x,0,W-1));rod(im,x,EDGE[X]-dy+1.5*math.sin(t*6+i),.35*math.sin(t*3+i)+.15,t,1.15,seed=i)
        lens(im,0,1.2*math.sin(t*2));v,p=view(im,*keys(t,[(a,(150,236,1.9)),(b,(150,240,1.62)),(c['open'],(150,244,1.75))]));LB(v,t,a+.02,b-.03,'THE SURFACE','HAS BROKEN',ptx(p(150,250)),RED);LB(v,t,b+.02,c['open']-.03,'BACTERIA HAVE','MOVED IN',ptx(p(146,252)),GR)
    elif t<c['blink']:                                # 7 an open eye defends itself
        a=c['open'];o=1-bump(t,a+.55,a+.80)**.7-bump(t,a+1.35,a+1.6)**.7;im=MC.face(open=(cl(o)*.95,1.),red=.9,wet=t%7,spot=1.,gaze=(.6*math.sin(t*2),0)).copy();im[~MC.m]=ROOM[~MC.m];v,p=view(im,*keys(t,[(a,(156,250,1.15)),(c['blink'],(162,244,1.62))]));LB(v,t,a+.02,c['blink']-.03,'AN OPEN EYE','DEFENDS ITSELF',None,TL)
    elif t<c['put']:                                  # 8 the lid wipes, tears rinse
        a=c['blink'];w=c['tears'];f=ss(t,w-.05,w+.75);s1=ss(t,a+.10,a+.46);s2=ss(t,a+.56,a+.98);L=lp(lp(330,-70,s1),330,s2);fl=lp(340,-90,f);wet=13*ss(t,w-.1,w+.2);im=mac(t,.1,lid=L if L<326 else None,wet=wet);G=[(60,10),(96,14),(128,8),(150,0),(172,12),(205,10),(238,13)]
        for i,(x,dy) in enumerate(G):
            edge_=L-16+(i%3)*5 if t<a+.50 else -99
            if t<a+.50 and edge_<x and i in(0,1,2,4,5,6):x=edge_
            elif t>=a+.50 and i!=3:continue
            if t>w-.05 and fl<x:x=fl-6*i
            if x<-30:continue
            X=int(cl(x,0,W-1));rod(im,x,EDGE[X]-dy+1.5*math.sin(t*5+i),.25*math.sin(t*3+i),t,1.15,seed=i)
        if t>w-.1:
            for i in range(7):x=fl+30+i*34;X=int(cl(x,0,W-1));(0<x<W) and drop(im,x,EDGE[X]-15-9*abs(math.sin(t*7+i)),4.5+i%3,'tear',.1)
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(w,(150,226,1.22)),(c['put'],(146,236,1.42))]));LB(v,t,a+.02,w-.03,'EVERY BLINK','WIPES IT',None,TL);LB(v,t,w+.02,c['put']-.03,'TEARS','RINSE IT',None,BLU)
    elif t<c['stops']:                                # 9 patch on
        a=c['put'];k=ss(t,a-.1,a+.30);im=him(t,open=(.0,1.),red=1.,wet=0,tear=0,gaze=(-1,0));pathand(im,lp(196,159,k),lp(130,224,k));v,p=view(im,*keys(t,[(a,(150,232,1.2)),(c['stops'],(156,230,1.5))]));LB(v,t,a+.02,c['stops']+.0,'PUT A PATCH ON','',None,RED)
    elif t<c['keep']:                                 # 10 lid shut, gauze down: warm, still, breeding
        a=c['stops'];s=ss(t,a+.05,a+.40);pd=lp(120,0,ss(t,a+.20,a+.55));st=ss(t,a+.25,a+.9);im=mac(t,stage(t) if t>c['deep'] else .1*1.,lid=lp(180,-70,s),pad=pd,still=st);motes(im,t,17,0,60*(1-st)+0.);n=0
        if t>=c['one']-.5:n=colony(im,t,0)
        else:rod(im,150,EDGE[150]-2,.5+.08*math.sin(t*2.3),t,1.3,seed=0)
        z=keys(t,[(a,(150,224,1.12)),(c['warm'],(150,224,1.14)),(c['wash'],(150,232,1.5)),(c['one'],(150,240,1.95)),(c['deep'],(150,244,1.62)),(c['deep']+.5,(150,262,1.42)),(c['keep'],(150,268,1.50))]);v,p=view(im,*z);w=ss(t,a+.3,c['warm']+.3);v=warm(v,w,t);v=heat(v,t,w*(t<c['still']+9))
        pt=[c['one'],c['two'],c['four'],c['deep']+.35];germs(v,t,c['one']-.12,n,99,min([t-x for x in pt if t>=x],default=9.))
        LB(v,t,a+.05,c['warm']-.03,'ALL OF THAT','STOPS',None,RED);LB(v,t,c['warm'],c['still']-.03,"IT'S WARM",'IN THERE',None,AMB);LB(v,t,c['still'],c['wash']-.03,"IT'S STILL",'',None,AMB);LB(v,t,c['wash'],c['one']-.03,'NOTHING GETS','WASHED AWAY',None,RED);LB(v,t,c['one'],c['two']-.03,'ONE GERM','',None,GR);LB(v,t,c['two'],c['four']-.03,'BECOMES TWO','',None,GR);LB(v,t,c['four'],c['deep']-.03,'TWO BECOME','FOUR',None,GR);LB(v,t,c['deep'],c['fast']-.03,'THE ULCER','CAN GO DEEP',ptx(p(150,250+MA.CP*(12+92*stage(t))*.92)),RED);LB(v,t,c['fast'],c['keep']-.03,'FAST','',None,RED)
    elif t<c['leave']:                                # 11 the medicine lands on the gauze
        a=c['keep'];m=c['med'];im=mac(t,1.,lid=-90,pad=0,still=1.,oy=50);motes(im,t,17,50,0);colony(im,t,50);top=EDGE[150]+50-GAP-MA.LH-MA.GH
        g=ss(t,a,a+.3);im=np.clip(im*(1-(YG>top+4)[...,None]*np.array([-.10,.16,.40])),0,255).astype(np.uint8)
        for i,h in enumerate((a+.42,a+.95,a+1.45,a+1.95)):
            x=[150,132,166,150][i];yy=EDGE[x]+50-GAP-MA.LH-MA.GH
            if h-.30<t<h:q=(t-h+.30)/.30;drop(im,x,lp(-10,yy-9,q*q),9)
            if t>=h:splash(im,x,yy-2,t-h,'med',14,1.1,i);r=ss(t,h,h+.35);k=(((XG-x)/(20*r+.1))**2+((YG-yy-5)/(8*r+.1))**2<1)&(YG>yy)&(BT<.62);im[k]=np.clip(im[k]*.6+np.array([20,70,100]),0,255).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,218,1.12)),(c['leave'],(150,214,1.20))]));LB(v,t,a+.02,m-.03,'AND IT KEEPS','SOMETHING OUT',None,RED);LB(v,t,m,c['leave']-.03,'THE MEDICINE','',ptx(p(150,top-4)),BLU)
    elif t<c['lens']:                                 # 12 card crossed, patch away
        a=c['leave'];u=ss(t,a+.22,a+.62);im=him(t,open=(lp(.1,.8,u),1.),red=1.,wet=t%7,pain=.2,tear=u);x,y=lp(160,250,u),lp(220,20,u);pathand(im,x,y);v,p=view(im,*keys(t,[(a,(150,232,1.35)),(c['lens'],(156,232,1.24))]));b=card(v,t-a+.12,'PATCH','HIS EYE',272);cross(v,t-a-.16,*b);LB(v,t,a+.05,c['lens']-.03,'LEAVE IT OPEN','',None,TL)
    elif t<c['spec']:                                 # 13 lens lifts off
        a=c['lens'];u=ss(t,a+.08,a+.62);im,s,ap=ball(t,3,1.,(lp(0,34,u),lp(0,-190,u)));v,p=view(im,*keys(t,[(a,(140,258,1.42)),(c['spec'],(145,250,1.2))]));LB(v,t,a+.02,c['spec']-.03,'LENSES OUT','',None,TL)
    elif t<c['urg']:                                  # 14 specialist
        a=c['spec'];im,e=lamp(t,ss(t,a+.25,a+.6));v,p=view(im,*keys(t,[(a,(150,236,1.10)),(c['urg'],(154,220,1.24))]));LB(v,t,a+.02,c['urg']-.03,'HE NEEDS AN EYE','SPECIALIST',None,TL)
    elif t<c['samp']:                                 # 15 what she sees: the dye glows in the gap
        a=c['urg'];im,s,ap=ball(t,1,1.,lensa=0.,green=ss(t,a+.08,a+.35),blue=1.,slit=lp(60,215,ss(t,a,c['samp'])));v,p=view(im,*keys(t,[(a,(140,258,1.3)),(c['samp'],(134,254,1.62))]));LB(v,t,a+.02,c['samp']-.03,'URGENTLY','',None,RED)
    elif t<c['start']:                                # 16 sample
        a=c['samp'];im=sample(t,ss(t,a+.05,c['start']+.1));v,p=view(im,*keys(t,[(a,(160,250,1.12)),(c['start'],(152,262,1.30))]));LB(v,t,a+.02,c['start']-.03,'THEY TAKE','A SAMPLE',None,TL)
    elif t<c['ster']:                                 # 17 drops, again and again
        a=c['start'];g=c['again'];hs=[a+.34,a+.74,a+1.12,g+.36,g+.68,g+1.0];nh=sum(t>=h for h in hs);n=[8,7,5,4,3,2,2][nh];im=mac(t,1.,wet=8+5*sum(math.exp(-(t-h)*5) for h in hs if t>=h));L0=[0,3,6,1,4,7,2,5]
        for j,i in enumerate(L0):
            x,dy,an=S8[i];gone=[1,2,2,3,4,5,99,99][j]
            if nh>=gone:
                q=t-hs[gone-1]
                if q<.45:X=x-q*150-5;rod(im,X,EDGE[int(cl(X,0,W-1))]+dy*(1-q*2)-30*q,an+q*7,t,1.3*(1-q*1.2),seed=i)
            else:rod(im,x+1.5*math.sin(t*4+i),EDGE[x]+dy+1.5*math.cos(t*3+i),an+.2*math.sin(t*4+i),t,1.3,seed=i)
        for i,h in enumerate(hs):
            x=[150,128,172,150,136,164][i];y=EDGE[x]-14
            if h-.30<t<h:q=(t-h+.30)/.30;drop(im,x,lp(-10,y,q*q),10)
            splash(im,x,y,t-h,'med',13,1.1,i)
        v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['ster'],(150,224,1.28))]));germs(v,t,a-.3,n,99,min([t-h for h in hs if t>=h],default=9.) if nh and nh<6 else 9.);LB(v,t,a+.02,g-.03,'ANTIBIOTIC DROPS','',None,BLU);LB(v,t,g,c['ster']-.03,'AGAIN','AND AGAIN',None,BLU)
    elif t<c['worse']:                                # 18 no steroid drops on their own
        a=c['ster'];im=ball(t,3,1.,lensa=0.)[0];h=a+.50;q=(t-a-.05)/.45;y=lp(-20,92,ss(t,a,a+.28));bottle(im,150,y);v,p=view(im,*keys(t,[(a,(150,284,1.12)),(c['worse'],(150,280,1.2))]));b=card(v,t-a-.12,'STEROID DROPS','ON THEIR OWN',272);cross(v,t-a-.62,*b);LB(v,t,a+.02,c['worse']-.03,'NOT ALONE','',None,RED)
    elif t<c['fing']:                                 # 19 germs climb again
        a=c['worse'];h=a+.26;u=ss(t,h,c['fing']-.1);n=int(cl(2+int(max(0,t-h)/.12),2,8));im=mac(t,1.,wet=5);
        if h-.28<t<h:q=(t-h+.28)/.28;drop(im,150,lp(-10,EDGE[150]-14,q*q),10,'ster')
        splash(im,150,EDGE[150]-14,t-h,'ster',13,1.1,3)
        for j,i in enumerate([5,2,1,4,7,3,0,6]):
            if j<n:x,dy,an=S8[i];s=1.3 if j<2 else 1.3*ss(t,h+.12*(j-2),h+.12*(j-2)+.22);(s>.2) and rod(im,x+2*math.sin(t*4+i),EDGE[x]+dy+2*math.cos(t*3+i),an+.2*math.sin(t*4+i),t,s,seed=i)
        v,p=view(im,*keys(t,[(a,(150,230,1.2)),(c['fing'],(150,246,1.6))]));germs(v,t,a-.3,n,99,(t-h)%.12 if t>h and n<8 else 9.);LB(v,t,a+.02,c['fing']-.03,'THEY CAN MAKE','IT WORSE',None,RED)
    elif t<c['eye']:                                  # 20 finger
        a=c['fing'];im=finger(t,cl((t-c['plas']+.12)/.42));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['eye'],(142,216,1.36))]));LB(v,t,a+.02,c['plas']-.03,'A SORE FINGER','',None,AMB);LB(v,t,c['plas'],c['eye']-.03,'WANTS','A PLASTER',None,AMB)
    else:                                             # 21 eye blinks free, back to the start
        a=c['eye'];w=c['wants'];e=DUR-.42;o=cl(1-bump(t,a+.30,a+.56)**.7-bump(t,w+.22,w+.48)**.7-bump(t,w+.78,w+1.02)**.7);im=MC.face(open=(o*.95,1.),red=.75,wet=t%7,gaze=(.5*math.sin(t*1.7),0),brow=.2).copy();im[~MC.m]=ROOM[~MC.m];tears(im,MC,t,.9);v,p=view(im,*keys(t,[(a,(156,250,1.5)),(DUR,(152,250,1.14))]));LB(v,t,a+.02,w-.03,'A SORE EYE','',None,TL);LB(v,t,w,e-.02,'WANTS','TO BLINK',None,TL)
        if t>e:
            q=(t-e)/.42
            if q>.4:v=frame(0.)
            v=mosaic(v,max(0,1-abs(q-.4)/.4))
    return cuts(v,t,C,CUT)
def bottle(im,x,y):
    """plain dropper bottle, tip down"""
    y=int(y);n=1
    def lathe(y0,y1,r0,r1,pal):
        for Y in range(max(0,int(y0)),min(H,int(y1))):
            r=lp(r0,r1,(Y-y0)/max(1,y1-y0));X=np.arange(int(x-r),int(x+r)+1);u=(X-x)/r;v=np.clip(.62-.42*u-.35*u*u+.4*np.exp(-((u+.5)/.14)**2),0,.99);im[Y,X]=pal[np.clip((v*len(pal)+B8[Y%8][X%8]*.7).astype(int),0,len(pal)-1)];im[Y,[X[0]-1,X[-1]+1]]=(20,12,34)
    W_=hx('4a4a70 7878a4 a6a6ca d0d0e6 eeeef8 ffffff');P=hx('3a0c4a 6e1e86 a840c0 d480e4 f4ccfa');lathe(y-84,y-6,26,26,W_);lathe(y-62,y-28,26.5,26.5,P);lathe(y-6,y+4,26,14,W_);lathe(y+4,y+14,13,12,P);lathe(y+14,y+32,9,3.5,W_)
if __name__=='__main__':main('warmpatch',frame,DUR,sys.argv)
