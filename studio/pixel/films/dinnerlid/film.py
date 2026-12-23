"""One lid sinks between breakfast and dinner. The nerve throws, the hands catch, and her hands are gone."""
import sys;sys.path[:0]=['/home/claude/px/vid/dinnerlid','/home/claude/px']
from scen import *
C,DUR=cues('dinnerlid',dict(wide=('eyes are',0,-.05),by=('by dinner',0,-.10),one=('one lid',0,-.10),sunk=('sunk',0,-.32),what=('what happened',0,-.07),used=('she used',0,-.08),where=('where the',0,-.08),dont=('they dont',0,-.10),touch=('touch',0,-.05),so=('so the',0,-.10),throws=('throws a',0,-.02),catches=('catches it',0,-.02),rows=('with rows',0,-.05),but=('but her',0,-.10),destr=('destroying',0,-.05),many=('many are',0,-.05),first=('the first',0,-.10),enough=('enough hands',0,-.05),goes=('the lid',0,-.10),keeps=('but the',0,-.08),each=('and each',0,-.05),never=('youd never',0,-.10),drops=('she drops',0,-.10),another=('then another',0,-.05),comes=('and the lid',0,-.06),rests=('she rests',0,-.08),lifts=('and it',0,.0),mg=('thats myasthenia',0,.25),isnt=('so she',0,-.08),tired=('tired',0,-.05),pupils=('her pupils',0,-.08),nerve=('the nerve',3,-.08),ice=('put ice',0,-.08),two=('for two',0,-.05),iflift=('if it',0,-.08),clue=('thats a',0,-.05),test=('then test',0,-.10),neg=('a negative',0,-.10),rule=('doesnt rule',0,-.05),weak=('weak swallowing',0,-.10),breath=('or breathing',0,-.05),hosp=('hospital',0,-.10),tom=('tomorrow',0,-.08),ask=('so ask',0,-.10),din=('dinner',1,-.05)),1.05)
c=C;GRNL=(60,200,140);AMB=(230,160,30);LOOP=DUR-.42
def kf(t,k):return float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
def blink(t,p=2.9,s=0.):q=(t+s)%p;return 1-.97*max(0,1-abs(q-.09)/.09)
# ---------------------------------------------------------------- the throws. (t0, caught, dropped)
def pk(n,al=ALIVE):return tuple(al[:n])
AL=(3,5,1,7,4);DEAD=(0,2,6,8)
ONEB=[(c['throws'],(2,),())]
ALLB=[(c['rows']+.02,tuple(range(9)),()),(c['rows']+.80,tuple(range(9)),())]
HERS=[(c['first']+.16,AL,DEAD),(c['first']+1.15,AL,DEAD),(c['goes']-.05,AL,DEAD),(c['keeps']+.10,AL,DEAD[:3]),(c['keeps']+.80,AL[:4],DEAD[:3]),(c['each']+.02,AL[:4],DEAD[:2]),(c['each']+.72,AL[:4],DEAD[:1])]
SPL=c['never']+.05
LATE=[(c['drops']+.0,AL[:3],(8,)),(c['another']-.02,AL[:2],(6,)),(c['comes']+.22,AL[:1],(2,))]
def count(t,V,dly=.55):
    n=0
    for t0,ca,_ in V:
        if t>=t0+dly:n=len(ca)
    return n
def flash_(t,V,need=4):
    f=0.
    for t0,ca,_ in V:
        q=t-t0-.50
        if len(ca)>=need and 0<=q<.55:f=max(f,1-q/.55)
    return f
LID=[(c['first'],.50),(c['enough']+.25,.52),(c['goes']+.10,.55),(c['goes']+.42,1.),(c['another']+.30,.98),(c['comes']+.30,.92),(c['comes']+.72,.50)]
ST=[(c['so'],1.),(c['first'],1.),(c['keeps'],.86),(c['each'],.62),(c['never'],.46),(c['comes'],.26),(c['rests'],.22),(c['lifts']+.1,.95)]
SPT=[(c['drops'],)]
# ---------------------------------------------------------------- scenes
def s_hook(t):
    if t<c['one']:
        h=kf(t,[(0,6.2),(.30,7.5),(c['by']-.16,7.62),(c['one']-.03,19.4)]);sp=max(1-ss(t,.18,.36),ss(t,c['by']-.16,c['by'])*(1-ss(t,c['one']-.1,c['one'])))
        o=min(ss(t,.06,.24),blink(t,2.7,1.6)) if t<c['by']-.1 else blink(t,.33,.1);meal=0 if h<13.5 else 1
        im=kitchen(t,h,meal,(max(.03,o),)*2,sp,smile=.35*(h<13),gaze=(0,0));k=keys(t,[(0,(140,222,1.15)),(.6,(140,212,1.17)),(c['by'],(140,204,1.22)),(c['one'],(138,196,1.26))]);v,p=view(im,*k)
    else:
        o=lp(1.,.50,ss(t,c['sunk'],c['sunk']+.42));b=blink(t,9,-c['one']+.0) if 0 else 1.;im=close(FC,t,20,(o*b,1.*b),brow=.0)
        k=keys(t,[(c['one'],(150,212,1.12)),(c['what'],(146,206,1.22)),(c['used'],(118,196,1.9))]);v,p=view(im,*k)
    LB(v,t,.12,c['by']-.06,'BREAKFAST:','EYES WIDE OPEN',None,GOLD);LB(v,t,c['by'],c['what']-.05,'BY DINNER','ONE LID HAS SUNK',None,RED)
    LB(v,t,c['what'],c['used']-.03,'WHAT HAPPENED','IN BETWEEN?',None,AMB);return v
def s_used(t):
    q=(t-c['used'])/(c['where']-c['used']);h=7.5+12*q;o=.5+.5*math.cos(t*2*math.pi*4.2);im=close(ONE,t,12,(lp(1.,.5,q)*max(.03,o),1.),gaze=(3*math.sin(t*9),0));im=light(im,tone(h));v,p=view(im,150,256,lp(1.12,1.24,q));z=np.zeros_like(im);z[:]=v[0,0]
    clock(z,60,60,33,h,1.);d=np.hypot(Xg-60,Yg-60)[:VH,:VW]<38;x0=196;src=z[22:98,22:98];dd=d[22:98,22:98];v[28:104,184:260][dd]=src[dd];LB(v,t,c['used'],c['where']-.04,'SHE USED IT','',None,AMB);return v
def s_orbit(t):
    a=c['where'];im=orbit(t,1.-.0*t);k=keys(t,[(a,(136,232,1.2)),(a+.45,(152,226,1.26)),(c['dont'],(214,186,3.0))]);v,p=view(im,*k)
    LB(v,t,a+.02,c['dont']-.03,'NERVE MEETS','MUSCLE',None,AMB);return v
def s_gap(t):
    if t<c['so']:
        im=junction(t,[]);k=keys(t,[(c['dont'],(150,236,1.12)),(c['touch']+.3,(150,238,1.45))]);v,p=view(im,*k);q=ss(t,c['touch']-.25,c['touch']+.05)
        if q>0:
            (x,y0),(_,y1)=p(150,196),p(150,262);m=(y0+y1)//2;
            for s in(-1,1):e=int(lp(m,y0 if s<0 else y1,q));cv2.line(v,(x,m),(x,e),(16,14,20),5);cv2.line(v,(x,m),(x,e),(255,236,150),2);cv2.fillPoly(v,[np.array([(x-7,e-s*8),(x+7,e-s*8),(x,e+s*1)],np.int32)],(255,236,150))
        LB(v,t,c['dont'],c['so']-.03,"THEY DON'T","QUITE TOUCH",None,CY);return v
    if t<c['rows']-.10:
        im=junction(t,[(c['throws'],(2,),())],slow=4.9);q=cl((t-c['throws'])/(.42*4.9));y=lp(196,258,q);k=keys(t,[(c['so'],(150,182,1.5)),(c['throws'],(150,190,1.9)),(c['throws']+.6,(150,lp(200,258,.3),2.1)),(c['catches'],(142,268,2.1)),(c['rows'],(142,272,1.8))]);v,p=view(im,*k)
        LB(v,t,c['so']+.02,c['catches']-.42,'THE NERVE THROWS','A MESSENGER',None,GOLD);LB(v,t,c['catches']-.38,c['rows']-.12,'THE MUSCLE','CATCHES IT',None,RED);return v
    im=junction(t,ALLB,flash_=flash_(t,ALLB));v,p=view(im,*keys(t,[(c['rows'],(150,262,1.55)),(c['rows']+.5,(150,242,1.12)),(c['but'],(150,240,1.16))]));n=count(t,ALLB) or -1;hud(v,t,c['rows']+.05,n,lp(.5,1.,ss(t,c['rows']+.5,c['rows']+.8)))
    LB(v,t,c['rows']+.05,c['but']-.04,'ROWS OF','TINY HANDS',p(132,262),GOLD);return v
YS=[(0,c['but']+.05,-1),(2,c['but']+.20,1),(6,c['but']+.40,-1),(8,c['but']+.62,1)]
def ab(im,t,off=0.):
    for j,(i,t0,s) in enumerate(YS):
        q=ss(t,t0,t0+.62);X,Y=palm(i,t);g=gone(t).get(i,0)
        if t<t0-.2 or g>.75:continue
        x=lp(-20 if s<0 else 320,X+4,q);y=lp(206+20*j%50,Y-3,q)-22*math.sin(q*math.pi);ygrec(im,x,y,lp(s*2.4,.15*s,q)+.12*math.sin(t*6+j),1.35)
    for j in range(5):
        x=(30+j*61+40*(t-c['but'])*(1 if j%2 else -1))%300;y=214+14*math.sin(t*1.3+j*2);ygrec(im,x,y,t*.8*(1 if j%2 else -1)+j,1.05)
def gone(t):return {i:ss(t,c['destr']+.02+.27*j,c['destr']+.75+.27*j) for j,(i,_,_) in enumerate(YS)}
def s_ab(t):
    g=gone(t);sk={i:ss(t,t0+.55,t0+1.0) for i,t0,_ in YS};im=junction(t,[],gone=g,sick=sk,alive=range(9));ab(im,t)
    k=keys(t,[(c['but'],(150,240,1.14)),(c['destr']-.15,(118,262,1.75)),(c['many']-.2,(150,268,1.75)),(c['many']+.3,(150,256,1.18))]);v,p=view(im,*k)
    LB(v,t,c['but'],c['destr']-.04,'HER OWN','IMMUNE SYSTEM',None,(140,190,40));LB(v,t,c['destr'],c['many']-.04,'DESTROYS','THE HANDS',None,RED);LB(v,t,c['many'],c['first']-.04,'MANY ARE GONE','',p(58,322),RED);return v
def s_throw(t):
    im=junction(t,HERS,alive=ALIVE,store=kf(t,ST),flash_=flash_(t,HERS));k=keys(t,[(c['first'],(150,238,1.16)),(c['enough'],(150,250,1.30)),(c['goes']+.4,(150,250,1.24)),(c['keeps'],(150,216,1.16)),(c['each'],(150,206,1.28)),(c['never'],(150,236,1.22))]);v,p=view(im,*k);hud(v,t,c['first']+.05,count(t,HERS) if t>HERS[0][0]+.55 else -1,kf(t,LID))
    LB(v,t,c['first'],c['enough']-.04,'FIRST THROWS','OF THE DAY',None,GOLD);LB(v,t,c['enough'],c['goes']-.04,'ENOUGH HANDS','CATCH THEM',None,GRNL);LB(v,t,c['goes'],c['keeps']-.04,'THE LID','GOES UP',None,GRNL);LB(v,t,c['keeps'],c['each']-.04,'THE NERVE','KEEPS THROWING',None,AMB);LB(v,t,c['each'],c['never']-.04,'EACH THROW GETS','A LITTLE SMALLER',None,RED);return v
HB_=[(SPL-.25,(0,3,5,1,7,8),()),(SPL+.42,(0,3,5,1,7,8),())];SB_=[(SPL-.25,AL[:4],DEAD[:2]),(SPL+.42,AL[:4],DEAD[:2])]
def s_split(t):
    v=np.zeros((VH,VW,3),np.uint8);A=junction(t,HB_,store=.46,flash_=flash_(t,HB_));B=junction(t,SB_,alive=ALIVE,store=.46,flash_=flash_(t,SB_));u,_=view(A,150,244,1.12);w,_=view(B,150,244,1.12);h=206;v[24:24+h]=u[172:172+h];v[234:]=w[172:172+VH-234];v[:24]=(12,18,30);v[24+h:234]=(12,18,30);0
    for y,s,n,col in((24,'HEALTHY',count(t,HB_,.5) or 6,(90,240,170)),(234,'HERS',count(t,SB_,.5) or 4,(255,190,80))):
        v[y:y+30]=(12,18,30);v[y+30:y+32]=col;txt(v,(16,y+16),s,VT(32),col,'lm');lamps(v,132,y+15,n,t=t)
    LB(v,t,c['never'],c['drops']-.03,"YOU'D","NEVER NOTICE",None,GRNL);return v
def s_drop(t):
    im=junction(t,LATE,ring=True,alive=ALIVE,store=kf(t,ST),flash_=0);k=keys(t,[(c['drops'],(214,262,1.7)),(c['another']-.1,(214,268,1.7)),(c['another']+.15,(112,268,1.7)),(c['comes'],(118,262,1.6)),(c['rests'],(140,250,1.3))]);v,p=view(im,*k);n=count(t,LATE,.5) if t>LATE[0][0]+.5 else 4;hud(v,t,c['drops']-1,n,kf(t,LID))
    LB(v,t,c['drops'],c['another']-.03,'SHE DROPS ONE','',None,RED);LB(v,t,c['another'],c['comes']-.03,'THEN ANOTHER','',None,RED);LB(v,t,c['comes'],c['rests']-.04,'AND THE LID','COMES DOWN',None,RED);return edge(v,(200,40,50)) if t>c['comes']+.3 and int(t*6)%2 else v
def s_rest(t):
    if t<c['lifts']:
        im=junction(t,[],alive=ALIVE,store=kf(t,ST));im=light(im,(.74,.78,1.0));v,p=view(im,*keys(t,[(c['rests'],(150,190,1.14)),(c['lifts'],(150,178,1.3))]))
        for i in range(3):q=((t-c['rests'])*1.3+i*.33)%1;txt(v,(int(190+44*q),int(150-96*q)),'Z',VT(48 if i else 32),(214,224,255),'mm',(14,12,40)) if q<.9 else 0
    else:
        o=lp(.50,1.,ss(t,c['lifts']+.12,c['lifts']+.55));b=1. if t<c['mg'] else blink(t,3.1,.4);im=close(EYS,t,20,(o*b,b),smile=.25*ss(t,c['mg'],c['mg']+.4));v,p=view(im,*keys(t,[(c['lifts'],(120,240,1.4)),(c['mg']-.1,(128,244,1.36)),(c['isnt'],(150,256,1.12))]))
    LB(v,t,c['rests'],c['lifts']-.03,'SHE RESTS','',None,CY);LB(v,t,c['lifts'],c['mg']-.05,'IT LIFTS AGAIN','',None,GRNL);LB(v,t,c['mg'],c['isnt']-.04,'MYASTHENIA','GRAVIS',None,GOLD);return v
def s_isnt(t):
    im=kitchen(t,19.8,1,(.5*max(.05,blink(t,2.3,.2)),blink(t,2.3,.2)),worry=.5);v,p=view(im,*keys(t,[(c['isnt'],(122,184,1.5)),(c['pupils'],(120,186,1.62))]));b=card(v,t-c['isnt']-.06,"SHE'S JUST",'TIRED',300)
    if t>c['tired']:cross(v,t-c['tired'],*b)
    return v
def s_pup(t):
    im=close(EYS,t,20,(.76,1.));pts=[EYS.px(i,0,1.7) for i in(0,1)];v,p=view(im,*keys(t,[(c['pupils'],(150,232,1.12)),(c['nerve'],(150,232,1.2))]));q=ss(t,c['pupils']+.12,c['pupils']+.4)
    for i in(0,1):
        x,y=p(pts[i][0],pts[i][1]+1.2*math.sin(t*1.9));r=int(lp(46,19,q));cv2.circle(v,(x,y),r+1,(16,20,24),4);cv2.circle(v,(x,y),r,(90,240,170),2)
    if q>=1:
        (x0,y),(x1,_)=p(*pts[0]),p(*pts[1]);m=(x0+x1)//2;
        for d in(-5,5):v[y+d-3:y+d+3,m-15:m+16]=(16,20,24);v[y+d-2:y+d+2,m-14:m+15]=(90,240,170)
    LB(v,t,c['pupils'],c['nerve']-.04,'HER PUPILS','ARE NORMAL',None,GRNL);return v
def s_nerve(t):
    im=orbit(t*1.3,.5,glow=.6+.4*math.sin(t*7));v,p=view(im,*keys(t,[(c['nerve'],(262,232,2.5)),(c['ice'],(222,196,2.7))]));LB(v,t,c['nerve'],c['ice']-.04,'THE NERVE IS','HEALTHY',p(236,204) if 0 else None,GRNL);return v
def s_ice(t):
    a=c['ice'];off=c['iflift'];k=ss(t,a+.0,a+.34)*(1-ss(t,off-.05,off+.28));o=.03 if t<off+.16 else lp(.03,1.,ss(t,off+.22,off+.62));o0=lp(.5,.03,ss(t,a-.05,a+.15)) if t<a+.2 else o
    im=close(FC,t,20,(o0,o0 if t>a+.15 else lp(1,.03,ss(t,a-.05,a+.15))),smile=.3*ss(t,off+.5,off+.8));x,y=FC.px(0,0,2)
    if t>off:       # cold skin
        q=np.hypot((Xg-x)/54,(Yg-y)/38);kk=(q<1)&(BB5<.45*(1-q)*(1-ss(t,off+.6,off+1.4)));im[kk]=np.clip(im[kk]*.7+np.array([60,100,130])*.6,0,255).astype(np.uint8)
    if k>.01:ice(im,t,x,y,k,k)
    v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['two'],(136,214,1.24)),(off+.1,(136,206,1.24)),(c['test'],(126,198,1.5))]))
    if t<off+.1:
        s=int(round(120*(1-cl((t-a-.4)/(off-a-.45)))));stat(v,t,a+.35,f'{s//60}:{s%60:02d}','ICE',(120,210,255),134,28)
    LB(v,t,a+.02,c['two']-.03,'ICE ON THE','CLOSED LID',None,CY);LB(v,t,c['two'],off-.03,'FOR','TWO MINUTES',None,CY);LB(v,t,off,c['clue']-.03,'IF IT LIFTS','',None,GRNL);LB(v,t,c['clue'],c['test']-.04,"THAT'S A",'STRONG CLUE',None,GRNL);return v
def s_test(t):
    im=tube(t,ss(t,c['test']+.12,c['test']+.45),ss(t,c['neg']-.05,c['neg']+.5));v,p=view(im,*keys(t,[(c['test'],(140,216,1.13)),(c['neg'],(150,222,1.16)),(c['weak'],(150,226,1.2))]))
    if t>c['neg']:
        q=ss(t,c['neg'],c['neg']+.16);y=int(lp(480,256,q));x=62;w,h=188,78;v[y+4:y+h+4,x+4:x+w+4]=(8,10,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[:v[y:y+h].shape[0],x:x+w];v[y:y+6,x:x+w]=(60,130,140);txt(v,(x+w//2,y+24),'ANTIBODY TEST',VT(32),(70,60,78),'mm');txt(v,(x+w//2,y+55),'NEGATIVE',VT(32),(22,18,30),'mm')
        r=ss(t,c['rule'],c['rule']+.2)
        if r>0:cv2.ellipse(v,(x+w//2,y+55),(70,17),0,0,int(360*r),(226,140,24),3)
    LB(v,t,c['test'],c['neg']-.04,'THEN TEST BLOOD','FOR ANTIBODY',None,(140,190,40));LB(v,t,c['neg'],c['weak']-.04,"DOESN'T",'RULE IT OUT',None,AMB);return v
def s_throat(t):
    im,z=throat(t,1);v,p=view(im,*keys(t,[(c['weak'],(150,220,1.5)),(c['breath'],(150,290,1.3)),(c['hosp'],(150,290,1.42))]));LB(v,t,c['weak'],c['breath']-.02,'WEAK SWALLOWING','',None,RED);LB(v,t,c['breath'],c['hosp']-.03,'OR BREATHING?','',None,RED);return edge(v,(200,40,50)) if int(t*6)%2 else v
def s_door(t):
    a=c['hosp'];im=door(t,ss(t,a+.25,a+.75),0);v,p=view(im,*keys(t,[(a,(150,238,1.12)),(a+.3,(150,238,1.13)),(c['tom'],(150,232,1.24))]));LB(v,t,a,c['tom']-.03,'HOSPITAL','STRAIGHT AWAY',None,RED);return v
def s_end(t):
    a=c['ask'];h=kf(t,[(c['tom'],7.5),(a,7.62),(a+.42,19.4),(LOOP,19.6),(DUR,30.2)]);sp=ss(t,a-.03,a+.08)*(1-ss(t,a+.36,a+.46))+ss(t,LOOP,LOOP+.08);hh=h if h<24 else h-24;d=h>13.5 and h<25.5
    o=lp(1.,.5,ss(t,a+.40,a+.72)) if t<LOOP else lp(.5,.0,ss(t,LOOP,DUR));b=blink(t,2.9,.6) if t<LOOP else 1.;r=1. if t<LOOP else lp(1.,.0,ss(t,LOOP,DUR));im=kitchen(t,hh,1 if d else 0,(max(.03,o*b),max(.03,b*r)),sp,smile=.5*(1-ss(t,a,a+.2)))
    v,p=view(im,*keys(t,[(c['tom'],(138,194,1.30)),(a-.05,(138,196,1.26)),(a+.35,(140,204,1.2)),(LOOP,(138,200,1.24)),(DUR,(140,222,1.15))]));LB(v,t,c['tom'],a-.04,'AT BREAKFAST',"SHE LOOKS PERFECT",None,GOLD);LB(v,t,a,DUR-.08,'SO ASK','ABOUT DINNER',None,RED);return v
SC=[('used',s_hook),('where',s_used),('dont',s_orbit),('but',s_gap),('first',s_ab),('never',s_throw),('drops',s_split),('rests',s_drop),('isnt',s_rest),('pupils',s_isnt),('nerve',s_pup),('ice',s_nerve),('test',s_ice),('weak',s_test),('hosp',s_throat),('tom',s_door)]
CUT=['one','used','where','dont','but','never','drops','lifts','isnt','pupils','nerve','ice','test','weak','hosp','tom']
def frame(t):
    for k,f in SC:
        if t<c[k]:v=f(t);break
    else:v=s_end(t)
    return cuts(v,t,C,CUT)
if __name__=='__main__':main('dinnerlid',frame,DUR,sys.argv)
