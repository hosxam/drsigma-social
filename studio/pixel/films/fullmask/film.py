"""Oxygen turned to full. The number is beautiful; she is falling asleep. Pinched vessels reopen, blood runs through bad corners and keeps its carbon dioxide. Aim for 88 to 92."""
import sys;sys.path[:0]=['/home/claude/px/vid/fullmask','/home/claude/px']
from scen import *
from scen import _at,_b
C,DUR=cues('fullmask',dict(num=('and the',0,-.05),n99=('99%',0,-.10),why=('so why',0,-.08),eyes=('eyes',0,-.35),smoke=('smoke',0,-.12),ruin=('ruined',0,-.05),those=('in those',0,-.08),air=('the air',0,-.10),so=('so her',0,-.08),clever=('something',0,-.05),pinch=('it pinches',0,-.10),sends=('and sends',0,-.06),better=('better',0,-.05),where=('where it',0,-.08),drop=('drop off',0,-.05),flood=('now flood',0,-.12),pv=('the pinched',0,-.10),open=('open',1,-.05),pours=('blood pours',0,-.08),bad=('the bad',0,-.05),leaves=('and leaves',0,-.08),still=('still on',0,-.05),breath=('breath by',0,-.14),builds=('it builds',0,-.05),too=('and too',0,-.05),sleepy=('sleepy',0,-.35),chin=('her chin',0,-.10),drops=('drops',0,-.05),mon=('the monitor',0,-.10),m99=('99',0,-.05),only=('it only',0,-.08),so2=('so with',0,-.12),isnt=('isnt safer',0,-.02),aim=('aim for',0,-.10),r88=('88',0,-.05),check=('and check',0,-.10),shows=('that shows',0,-.08),high=('high',0,-.12),acid=('acid',0,-.30),tight=('a tight',0,-.10),help=('help',0,-.08),dont=('but dont',0,-.12),off=('off',1,-.10),needs=('she needs',0,-.06),just=('just not',0,-.10),n90=('90%',0,-.12),awake=('and shes',0,-.10),tea=('asking',0,-.08)),1.15)
c=C;GR=(20,150,138);LOOP=DUR-.62;D0=.10
def L_(v,t,a,b,s1,s2='',p=None,acc=RED,y=366):LB(v,t,(c[a] if isinstance(a,str) else a)+.02,(c[b] if isinstance(b,str) else b)-.05,s1,s2,p,acc,y)
OPEN=lambda t:ss(t,c['pv']+.05,c['open']+.35) if t>c['flood'] else 1-ss(t,c['pinch']+.05,c['pinch']+.75)
FL=Flow(OPEN,c['so'],c['breath']+1)
CO_=[(0,.22),(c['leaves'],.24),(c['breath'],.36),(c['builds'],.46),(c['too'],.58),(c['sleepy'],.72),(c['drops'],.86),(c['mon']+1,.94),(c['tight']+.2,.94),(c['dont']-.1,.58),(c['just'],.42),(c['n90'],.34),(99,.28)]
co=lambda t:IA(t,CO_);OXP=[(0,.99),(c['r88']+.1,.99),(c['check']-.35,.90),(99,.90)];ox=lambda t:IA(t,OXP);pct=lambda t:'%d%%'%round(ox(t)*100)
def HUD(v,t):
    a=c['flood'];hud(v,t,.985 if t>c['flood']+1.1 and ox(t)>.98 else lp(.55,.985,ss(t,a+.2,a+1.1)) if t<a+1.2 else ox(t),co(t),pct(t) if t>a+.9 else '',ss(t,a-.05,a+.25)*(1-ss(t,LOOP-.05,LOOP+.2)))
VLV=lambda t:IA(t,[(0,.08),(D0,.12),(.42,1.),(c['r88']-.2,1.),(c['check']-.45,.30),(99,.30)])
NODL=lambda t,ks:min(len(MID)-1,int(round(IA(t,ks))))
def frame(t):
    t=float(t)
    if t<c['n99']+.02:                                       # the valve goes to full, the mask fogs, her head sinks
        f=IA(t,[(0,.06),(.06,.10),(.44,1.)]);s=int(round(IA(t,[(0,90),(.5,90),(1.6,97),(c['n99']-.1,98)])));i=NODL(t,[(.7,0),(c['n99'],1.4)]);e=IA(t,[(0,.62),(.7,.58),(c['n99'],.34)]);fog=ss(t,.30,.62)*(.62+.38*math.sin(t*4.2)) if t>.3 else .15
        im,pt,d=ward(t,i,f,'%d%%'%s,hand=ss(t,.62,1.0),eye=e,worry=.2,fog=fog,y=84);v,p=view(im,*(lambda k,sh:(k[0]+sh[0],k[1]+sh[1],k[2]))(keys(t,[(0,(176,204,1.28)),(.45,(174,204,1.30)),(1.0,(150,228,1.14)),(c['num'],(146,226,1.12)),(c['n99'],(118,172,1.34))]),shake(t-.44,3)))
        if .30<t<1.2:
            for j in range(9):                               # hiss at the sides of the mask
                u=((t-.30)*2.6+j/9)%1;s_=1 if j%2 else -1;x,y=p(pt[0]+s_*(20+26*u),pt[1]-26-14*u+5*(j%3));cv2.circle(v,(x,y),int(2+4*u),(222,246,250),1)
        L_(v,t,-.6,c['num'],'THEY TURNED UP','HER OXYGEN',None,BLU);L_(v,t,'num','n99','A BEAUTIFUL','NUMBER',None,GOLD)
    elif t<c['why']:                                         # 99
        a=c['n99'];q=ss(t,a,a+.16);im=ROOM.copy();r=big_mon(im,0,92,t,'');num(im,'99%',150,r[1]+58-(1-q)*14,(255,214,96),3);pleth(im,r[0]+8,r[2]-8,r[3]-10,34,t,CYN);v,p=view(im,*keys(t,[(a,(150,214,1.16)),(c['why'],(150,206,1.26))]));L_(v,t,'n99','why','99 PERCENT','OXYGEN',None,GOLD)
    elif t<c['smoke']:                                       # she cannot keep them open
        a=c['why'];b=c['smoke'];e=IA(t,[(a,.40),(a+.45,.52),(c['eyes'],.34),(c['eyes']+.35,.05),(b,.05)]);i=min(4,int(round(IA(t,[(a,0),(c['eyes'],1),(b,2.6)]))));im,pt,d=near(t,i,eye=e,worry=.1,fog=.4+.4*math.sin(t*4),blink=False);v,p=view(im,*keys(t,[(a,(140,206,1.12)),(b,(132,236,1.40))]));L_(v,t,a,'smoke',"WHY CAN'T SHE",'STAY AWAKE?')
    elif t<c['air']:                                         # smoke has ruined corners of the lung
        a=c['smoke'];im=lungs(t,ss(t,c['ruin']-.15,c['those']-.1),1-.5*ss(t,c['ruin'],c['air']));v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['those'],(152,236,1.16)),(c['air'],(208,282,3.2))]));L_(v,t,'smoke','those','SMOKE RUINED','PARTS OF HER LUNG',None,(110,100,120));L_(v,t,'those','air','IN THOSE CORNERS','',None,(110,100,120))
    elif t<c['so']:                                          # two corners, one hardly moves
        a=c['air'];im,P=sacs(t,1. if 0 else 0.);v,p=view(im,*keys(t,[(a,(150,230,1.14)),(a+.55,(150,232,1.14)),(c['so'],(196,240,1.62))]));L_(v,t,'air','so','THE AIR','BARELY MOVES',p(240,250) if t>a+.3 else None,(110,100,120))
    elif t<c['flood']:                                       # the clever part: pinch, detour, drop off
        a=c['so'];pi,se,wh=c['pinch'],c['sends'],c['where'];im=cut(t,FL);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(pi-.05,(160,250,1.3)),(pi+.35,(186,286,2.5)),(se,(180,284,2.4)),(se+.5,(112,262,1.45)),(wh,(92,240,1.6)),(wh+.6,(84,204,1.9)),(c['flood'],(110,160,1.4))]))
        if pi+.2<t<se:
            for s in(-1,1):x,y=p(170-s*20,284-s*13);q=4*math.sin(t*9);an=math.atan2(13*s,20*s);arrow(v,x+(q-8)*math.cos(an),y+(q-8)*math.sin(an),an,s=1.3)
        if se+.25<t<wh:
            for j in range(3):u=((t*1.6+j/3)%1);x_,y_=_at(PL,.30+.16*u);x2,y2=_at(PL,.32+.16*u);x,y=p(x_,y_);arrow(v,x,y,math.atan2(y2-y_,x2-x_),s=1.)
        L_(v,t,'so','pinch','HER BODY DOES','A CLEVER THING',None,GR);L_(v,t,'pinch','sends','IT PINCHES','THOSE VESSELS',None,AMB);L_(v,t,'sends','where','BLOOD GOES TO','BETTER PLACES',None,GR);L_(v,t,'where','flood','IT DROPS OFF','CARBON DIOXIDE',None,(110,100,120))
    elif t<c['pv']:                                          # flood her: down the hose
        a=c['flood'];im,pt,d=ward(t,1,1.,'99%',x=-30,y=78,mon=False,eye=.22,worry=.1,fog=.7+.3*math.sin(t*5));x0,y0=pt
        for i in range(34):
            u=(RN[i,0]+t*1.3)%1;ang=RN[i,1]*6.3
            if RN[i,2]<ss(t,a,a+.6):r=lp(70,4,u);bl(im,O2[(i+int(t*6))%4],x0+math.cos(ang)*r*.8,y0-26+math.sin(ang)*r*.7)
        v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['pv'],(118,250,1.75))]));HUD(v,t);L_(v,t,'flood','pv','NOW FLOOD HER','WITH OXYGEN',None,BLU)
    elif t<c['pours']:                                       # 3D: the pinched artery opens
        a=c['pv'];o=OPEN(t);im,P=sacs(t,max(.03,o),ss(t,a-.6,a+.3));v,p=view(im,*keys(t,[(a,(190,384,2.1)),(c['open'],(192,372,1.95)),(c['pours'],(176,268,1.34))]));HUD(v,t)
        if o<.9:ring(v,*p(*(P[0]+[4,0])),t,r0=20)
        L_(v,t,'pv','pours','PINCHED VESSELS','OPEN',None,AMB)
    elif t<c['breath']:                                      # and the blood runs past still air
        a=c['pours'];le=c['leaves'];im=cut(t,FL,ss(t,a-1.6,a+.2),c['open']);v,p=view(im,*keys(t,[(a,(170,280,1.5)),(c['bad'],(212,222,1.7)),(le,(236,236,1.7)),(le+.8,(262,300,2.0)),(c['breath'],(240,300,1.35))]));HUD(v,t)
        if t>c['still']-.1:x,y=p(262,300);arrow(v,x-12+4*math.sin(t*9),y,0,s=1.2)
        L_(v,t,'pours','leaves','BLOOD POURS INTO','THE BAD CORNERS',None,RED);L_(v,t,'leaves','breath','CARBON DIOXIDE','STILL ON BOARD',None,RED,330 if 0 else 366)
    elif t<c['mon']:                                         # each breath a little lower
        a=c['breath'];st=[(a,.0),(c['builds']-.1,0),(c['builds']+.15,1),(c['too'],1),(c['too']+.25,2),(c['sleepy'],2),(c['sleepy']+.25,3),(c['drops']-.05,3),(c['drops']+.3,5),(99,5)];i=NODL(t,st);e=IA(t,[(a,.42),(c['too'],.32),(c['sleepy'],.22),(c['chin'],.05),(99,.05)]);dr=math.exp(-max(0,t-c['drops']-.1)*7)*5*math.sin(max(0,t-c['drops']-.1)*30)
        im,pt,d=ward(t,i,1.,'99%',x=-4,y=60+dr,mon=False,eye=e,worry=.0,fog=.45+.45*math.sin((t-a)*5.2),blink=False);n=int(co(t)*46)
        for j in range(n):                                   # it gathers round her like weather
            r=RN[80+j];an=r[0]*6.28+t*.25;x=150+math.cos(an)*(116+26*r[1]);y=216+math.sin(an)*(118+34*r[2])
            if y<400:bl(im,(COB if j%3==0 else CO)[(j+int(t*1.5+r[3]*4))%4],x,y)
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['too'],(150,226,1.18)),(c['chin'],(146,224,1.26)),(c['mon'],(144,232,1.36))]));HUD(v,t);L_(v,t,'breath','too','BREATH BY BREATH','IT BUILDS UP',None,AMB);L_(v,t,'too','chin','TOO MUCH MAKES','YOU SLEEPY');L_(v,t,'chin','mon','HER CHIN DROPS','')
    elif t<c['so2']:                                         # the monitor counts one gas; the other piles up beside it
        a=c['mon'];b=c['only'];im=ROOM.copy();k=int(IA(t,[(a,10),(b,34),(c['so2'],80)]));r=big_mon(im,0,96,t,'');num(im,'99%',150,r[1]+(52),(255,214,96),3)
        for j in range(9):                                   # blue pairs pass the counter one by one
            x=r[0]+10+((j/9+t*.16)%1)*(r[2]-r[0]-20);bl(im,O2[0],x,r[3]-34)
            if abs(x-150)<9:cv2.rectangle(im,(int(x)-9,r[3]-44),(int(x)+9,r[3]-24),(120,255,200),1)
        pleth(im,r[0]+8,r[2]-8,r[3]-6,16,t,CYN)
        for j in range(k):                                   # nobody counts the grey ones
            q=RN[100+j];col=j%15;row=j//15;X0=10+col*20+(row%2)*10+4*(q[0]-.5);Y0=440-row*15-4*abs(col-7)*.6*(row>0);born=IA(j,[(0,a-1),(10,a),(34,b),(80,c['so2'])]);u=min(1,max(0,(t-born)/.30));bl(im,COB[int(q[1]*4)],X0,lp(Y0-150,Y0,u*u))
        v,p=view(im,*keys(t,[(a,(150,246,1.13)),(b,(150,250,1.13)),(c['so2'],(150,258,1.24))]));HUD(v,t);L_(v,t,'mon','only','THE MONITOR','STILL SAYS 99',None,GOLD,296);L_(v,t,'only','so2','IT ONLY COUNTS','OXYGEN',None,BLU,296)
    elif t<c['aim']:                                         # the tempting idea
        a=c['so2'];im=lungs(t,1.,.0);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['aim'],(150,244,1.22))]));HUD(v,t);x=card(v,t-a-.05,'MORE OXYGEN','IS SAFER',178);cross(v,t-c['isnt'],*x);L_(v,t,a,'aim','WITH COPD','')
    elif t<c['check']:                                       # turn it down until the number sits in the band
        a=c['aim'];f=VLV(t);im=ROOM.copy();r=big_mon(im,-22,104,t,'');n=ox(t)*100;num(im,'%d%%'%round(n),104,r[1]+36,(255,214,96) if n>92.4 else (120,240,180),2);X=lambda q:lp(r[0]+30,r[2]-62,(q-84)/16.)
        im[r[1]+84:r[1]+104,int(X(84)):int(X(100))]=(60,60,110);g=ss(t,c['r88']-.1,c['r88']+.15);x0,x1=X(88),lp(X(88),X(92),g);im[r[1]+80:r[1]+108,int(x0):int(x1)]=(40,190,130);im[r[1]+80:r[1]+83,int(x0):int(x1)]=(170,255,210);nx=X(n);cv2.fillPoly(im,[np.int32([(nx-7,r[1]+68),(nx+7,r[1]+68),(nx,r[1]+80)])],(255,226,110));cv2.line(im,(int(nx),r[1]+80),(int(nx),r[1]+107),(255,240,170),2)
        if g>.5:txt(im,(int(X(88))-3,r[1]+95),'88',VT(32),(170,255,210),'rm');txt(im,(int(X(92))+5,r[1]+95),'92',VT(32),(170,255,210),'lm')
        valve(im,176,196,f,t,1-ss(t,a,a+.25)+ss(t,c['check']-.25,c['check']));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['check'],(146,250,1.2))]));HUD(v,t);L_(v,t,'aim','check','AIM FOR','88 TO 92',None,GR)
    elif t<c['tight']:                                       # the sample shows what the clip cannot
        a=c['check'];h=c['high'];ac=c['acid'];im=gas(t,ss(t,a+.05,a+.5),lp(.0,.94,ss(t,c['shows'],h-.1)),ss(t,ac-.05,ac+.05));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['shows'],(150,256,1.14)),(h,(150,242,1.22)),(c['tight'],(150,236,1.28))]));HUD(v,t)
        L_(v,t,'check','shows','CHECK A','BLOOD GAS',None,RED,366);L_(v,t,'shows','high','IT SHOWS THE','CARBON DIOXIDE',None,(110,100,120));L_(v,t,'high','tight','HIGH, AND HER','BLOOD TURNS ACID')
    elif t<c['dont']:                                        # tight mask pushes, the grey leaves
        a=c['tight'];im=ROOM.copy();im=np.roll(im,(40,0),(0,1));x_,y_=int(75-30*ss(t,a-.1,a+.4)),22;ad,d=her(t,TIGHT,0,eye=IA(t,[(a,.12),(c['dont'],.42)]),worry=.1,fog=.25);p1=cv2.resize(PIL_[0],None,fx=1.25,fy=1.25,interpolation=0);m1=cv2.resize(PIL_[1].astype(np.uint8),None,fx=1.25,fy=1.25,interpolation=0)>0;paste(im,p1,m1,40,y_-40);b=2.2*math.sin(t*5);shadow(im,d['m'],x_+10,y_+8,.5,(.74,.70,.86));ex,ey=d['elb'];ex+=x_;ey+=y_+b
        paste(im,ad,d['m'],x_,y_+b);P=[(ex-4,ey+6),(ex-10,ey+40),(ex+10,ey+100),(ex-40,ey+190)];from_=P;hose(im,P,((14,20,70),(66,100,206),(180,204,250)),w=17,t=None)
        from scipy.interpolate import CubicSpline as CS
        Cq=CS(np.linspace(0,1,4),np.array(P,float))(np.linspace(.02,1,30))
        for x,y in Cq:cv2.line(im,(int(x)-8,int(y)),(int(x)+8,int(y)+2),(28,44,120),1)
        for i in range(16):
            u=(i/16+t*.7)%1;q=RN[200+i];x,y=ex-8-u*(10+46*q[0]),ey-30-u*(70+90*q[1]);bl(im,(COB if i%3==0 else CO)[(i+int(t*4))%4],x,y)
        v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['dont'],(146,222,1.26))]));HUD(v,t);L_(v,t,'tight','dont','A TIGHT BREATHING','MASK CAN HELP',None,GR)
    elif t<c['just']:                                        # do not take it away
        a=c['dont'];o=c['off'];n_=c['needs'];im,pt,d=ward(t,1,.45,'90%',x=-34,y=84,mon=False,eye=.42,worry=.5*(1-ss(t,n_,n_+.3)),fog=.35+.25*math.sin(t*4.5));k=ss(t,a-.05,a+.45)*(1-ss(t,n_-.05,n_+.3));h=HND['pull'];hx_,hy_=pt[0]+lp(190,-2,k)+3*math.sin(t*16)*(k>.95),pt[1]-120+60*(1-k);shadow(im,h['m'],hx_+8,hy_+10,.5);paste(im,h['im'],h['m'],hx_,hy_);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(o,(156,238,1.30)),(c['just'],(120,226,1.42))]))
        HUD(v,t);q=t-o+.28
        if 0<q and t<n_+.1:x,y=p(pt[0]+78,pt[1]-44);cross(v,q,x-42,y-34,84,68)
        L_(v,t,'dont','needs',"DON'T PULL IT OFF",'');L_(v,t,'needs','just','SHE NEEDS IT','',None,GR)
    elif t<c['n90']:                                         # just less of it
        a=c['just'];im=ROOM.copy();valve(im,70,120,lp(.62,.30,ss(t,a+.05,a+.6)),t,ss(t,a+.62,c['n90']));v,p=view(im,*keys(t,[(a,(150,262,1.5)),(c['n90'],(148,256,1.62))]));HUD(v,t);L_(v,t,'just','n90','JUST NOT','ALL OF IT',None,GR)
    else:                                                    # ninety percent, and tea
        a=c['n90'];aw=c['awake'];te=c['tea'];i=0 if (t*1.1)%2<1 else 0;e=IA(t,[(a,.55),(aw+.2,.74),(LOOP,.72)]);sm=IA(t,[(a,0),(aw,.2),(te+.2,.35)]);ad,d=her(t,END,1 if te+.35<t<te+.7 else 0,eye=e,worry=0,gaze=(.12*ss(t,te,te+.3),0),smile=sm);b=1.2*math.sin(t*2.1);im=ROOM.copy();lk=ss(t,LOOP-.1,DUR)
        small_mon(im,6,22,t,'90%',(120,240,180));x,y=-44,100;pq,pm=PIL_;paste(im,pq,pm,x+4,y-24);shadow(im,d['m'],x+9,y+7+b,.5,(.74,.70,.86));f=lp(.30,.10,lk);vo=valve(im,186,20,f,t);paste(im,ad,d['m'],x,y+b);hose(im,[(x+222,y+226),(262,300),(280,230),(vo[0]+6,vo[1]+24),vo],w=3,t=t)
        q=ss(t,aw+.05,te+.15)*(1-ss(t,LOOP+.1,DUR+.3));T_=TEA;gx,gy=lp(300,128,q),lp(420,172,q)+2*math.sin(t*2.6);k=T_['clear'];z=im.copy();shadow(im,T_['m'],gx+8,gy+9,.5,(.7,.66,.84));base=im.copy();paste(im,T_['im'],T_['m'],gx,gy);g=np.zeros((H,W),bool);x0,y0=int(round(gx)),int(round(gy));hh,ww=k.shape;xa,ya=min(W,x0+ww),min(H,y0+hh)
        if xa>x0 and ya>y0 and x0>=0 and y0>=0:g[y0:ya,x0:xa]=k[:ya-y0,:xa-x0];im[g]=u8(im[g]*.55+base[g]*.5)
        if q>.5:
            for j in range(3):
                pts=[(gx+T_['top'][0]-8+j*8+3*math.sin(t*3+j+s*.5),gy+T_['top'][1]-6-s*5) for s in range(8)];cv2.polylines(im,[np.int32(pts)],False,(255,250,246),1)
        if lk>0:valve(im,186,20,f,t,1-lk)
        v,p=view(im,*keys(t,[(a,(96,150,1.6)),(aw,(128,220,1.2)),(te+.3,(140,240,1.13)),(LOOP-.1,(146,240,1.12)),(DUR,(176,204,1.28))]));HUD(v,t);L_(v,t,'n90','awake','90 PERCENT','',None,GR);L_(v,t,'awake',LOOP+.1,'AWAKE, AND','ASKING FOR TEA',None,GOLD)
    return cuts(v,t,C,['n99','why','smoke','air','so','flood','pv','pours','breath','mon','so2','aim','check','tight','dont','just','n90'])
if __name__=='__main__':main('fullmask',frame,DUR,sys.argv)
