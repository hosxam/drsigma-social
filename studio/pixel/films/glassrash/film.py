import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/glassrash"]
from arm import *
import arm,sec,ves,eye,sets_ as S_,run
from kit import *
C,DUR=cues('glassrash',dict(why=('why would',0,-.05),most=('most rashes',0,-.08),wide=('wide open',0,-.05),press=('press on',0,-.08),push=('you push',0,-.05),fades=('and the red',0,-.06),now=('now this',0,-.08),press2=('press',2,-.06),stays=('it stays',0,-.05),because=('because this',0,-.08),out=('its out',0,-.05),skin=('in the skin',0,-.05),look=('look inside',0,-.08),bact=('bacteria are',0,-.05),tear=('they tear',0,-.05),leak=('the walls',0,-.05),clots=('and tiny',0,-.05),seeing=('thats what',0,-.08),iff=('and if',0,-.08),every=('everywhere',0,-.05),hour=('an hour',0,-.08),three=('three spots',0,-.02),so=('so dont',0,-.08),needle=('dont wait',1,-.08),blood=('take blood',0,-.08),give=('and give',0,-.08),within=('within the',0,-.06),dark=('on dark',0,-.08),lids=('look inside',1,-.02),no=('and no',0,-.08),clear=('that doesnt',0,-.06),fever=('fever',0,-.10),spots=('and spots',0,-.08),dont=('dont watch',0,-.08),run=('run',0,-.10)),tail=1.95)
LOOP=DUR-.42
PUR=(196,44,96);TEAL=(20,150,138)
def clock(v,x,y,r,mins,q=1.,wedge=None,col=(214,40,52)):
    """mins on the dial (0..60 = one turn). wedge=(a,b,colour) minutes filled"""
    y=int(lp(-60,y,ss(q,0,.18)));I=Image.fromarray(v);d=ImageDraw.Draw(I);d.ellipse((x-r,y-r+4,x+r+6,y+r+8),fill=(6,8,18));d.ellipse((x-r-4,y-r-4,x+r+4,y+r+4),fill=(14,16,32));d.ellipse((x-r-2,y-r-2,x+r+2,y+r+2),fill=(150,164,186));d.ellipse((x-r+1,y-r+1,x+r-1,y+r-1),fill=(246,241,226))
    if wedge and wedge[1]-wedge[0]>.1:d.pieslice((x-r+4,y-r+4,x+r-4,y+r-4),wedge[0]*6-90,wedge[1]*6-90,fill=wedge[2])
    for i in range(12):
        a=math.radians(i*30);R=r-(5 if r<40 else 9);px,py=x+R*math.cos(a),y+R*math.sin(a);b=(1 if r<40 else 2)+(i%3==0);d.rectangle((px-b//2,py-b//2,px+b//2,py+b//2),fill=(40,34,48))
    a=math.radians(mins*6/12+110-90);d.line((x,y,x+r*.48*math.cos(a),y+r*.48*math.sin(a)),fill=(18,16,24),width=4 if r<40 else 6);a=math.radians(mins*6-90);d.line((x,y,x+r*.76*math.cos(a),y+r*.76*math.sin(a)),fill=col,width=2 if r<40 else 4);d.ellipse((x-3,y-3,x+3,y+3),fill=(18,16,24));v[:]=np.array(I)
def tag(v,x,y,s,col=(246,241,226)):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+10;x=int(cl(x-w/2,4,VW-w-4));y=int(y);v[y-1:y+29,x-1:x+w+1]=(230,224,206);v[y:y+28,x:x+w]=(18,16,24);txt(v,(x+w//2+1,y+13),s,f,col,'mm')
def hourclock(v,t):
    """the one hour that is left, runs from 'don't wait' to the antibiotic"""
    a,b=C['so'],C['within'];m=lp(0,46,cl((t-a)/(b-a)));clock(v,232,60,26,m,t-a,(m,60,(94,206,150) if m<30 else (255,196,80)))
def drop(t,t0,d=.26):
    """glass coming down: returns lift 1..0, press"""
    q=(t-t0)/d;l=1-ss(q,0,1);return l,ss(t,t0+d-.03,t0+d+.12)
def arm_hit(im,t,t0,bl,dx=0,dy=0):
    l,p=drop(t,t0);press(im,GX+dx+60*l,GY+dy-150*l,p,l,bl);return p
def cam(im,t,ks,hit=None,amp=6,**k):
    x,y,z=keys(t,ks);a,b=shake(t-hit,amp) if hit is not None else (0,0);return view(im,x+a,y+b,z)
BF=blB(104)
def hook(t):return arm_hit(armB(),t,.06,BF)
def frame(t):
    c=C
    if t<c['most']:
        im=armB();arm_hit(im,t,.06,BF);v,p=cam(im,t,[(0,(150,262,1.12)),(.32,(150,262,1.20)),(c['why']-.1,(150,268,1.30)),(c['why']+.35,(150,258,1.12)),(c['most'],(148,276,1.55))],.30,7)
        if .30<t<.55:
            z=p(GX,GY+20);cv2.circle(v,z,int(30+(t-.30)*420),(255,255,255),2 if t<.42 else 1)
        LB(v,t,.10,c['why']-.05,'PRESS A GLASS','ON THIS RASH',None,PUR);LB(v,t,c['why'],c['most']-.05,'WHY WOULD','A DOCTOR DO THAT?',None,RED)
    elif t<c['fades']:
        a=c['most'];b=c['press'];w=c['wide'];h=lp(120,0,ss(t,b-.25,b+.16)) if t>b-.25 else 120;pr=ss(t,b+.14,c['push']+.55);im=sec.section(t,'A',pr,h)
        if t>c['push']-.1:sec.arrows(im,t,pr)
        v,p=cam(im,t,[(a,(150,230,1.12)),(w,(150,272,1.50)),(b-.35,(150,276,1.56)),(b+.1,(150,236,1.14)),(c['push'],(150,262,1.34)),(c['fades'],(150,262,1.40))],b+.16,5)
        LB(v,t,a+.1,b-.10,'MOST RASHES:','WIDE OPEN VESSELS',p(142,300) if t>w-.1 else None,RED);LB(v,t,b,c['push']-.05,'PRESS ON THEM','',None,TEAL);LB(v,t,c['push'],c['fades']-.04,'YOU PUSH','THE BLOOD AWAY',None,GOLD)
    elif t<c['now']:
        a=c['fades'];k=ss(t,a+.22,a+.62);im=armA();press(im,GX,GY,1.,0,lambda i,m,q:pale(i,m&(DM<k*1.05),q));v,p=cam(im,t,[(a,(150,270,1.45)),(c['now'],(150,268,1.22))]);LB(v,t,a+.05,c['now']-.05,'THE RED FADES','',None,TEAL)
    elif t<c['because']:
        a=c['now'];b=c['press2'];e=c['stays'];im=armB()
        if t>b-.12:arm_hit(im,t,b-.10,BF)
        else:
            l=1.;press(im,GX+60*l+lp(130,0,ss(t,a,a+.5)),GY-150*l-lp(120,0,ss(t,a,a+.5)),0,l,None)
        v,p=cam(im,t,[(a,(150,280,1.32)),(b-.1,(150,268,1.14)),(b+.2,(150,268,1.22)),(e,(150,276,1.35)),(c['because'],(150,284,2.0))],b+.14,8)
        LB(v,t,a+.08,b-.06,'NOW THIS ONE','',None,PUR,40);LB(v,t,b,e-.03,'PRESS','',None,PUR);LB(v,t,e,c['because']-.05,'IT STAYS','',p(150,292),RED)
    elif t<c['look']:
        a=c['because'];o=c['out'];im=sec.section(t,'B',1.,0+3*max(0,math.sin((t-a)*3))*0);v,p=cam(im,t,[(a,(150,232,1.12)),(a+1.0,(150,300,1.5)),(o-.1,(150,296,1.5)),(o+.25,(150,262,1.75)),(c['skin'],(150,262,1.8)),(c['look'],(150,250,1.30))],o+.02,5)
        LB(v,t,a+.1,o-.05,'NOT IN THE VESSEL','ANY MORE',p(150,328) if t<o else None,GOLD);LB(v,t,o,c['look']-.05,'THE BLOOD IS OUT','IN THE SKIN',p(150,276),RED)
    elif t<c['seeing']:
        a=c['look'];b=c['tear'];l=c['leak'];k=c['clots'];st=ss(t,c['bact']+.6,b+.25);tr=ss(t,b+.05,b+.85);lk=ss(t,l-.35,k+.5);clt=ss(t,k-.05,k+1.05);im=ves.vessel(t,tr,lk,clt,1.,st)
        v,p=cam(im,t,[(a,(150,250,2.4)),(a+.6,(150,250,1.18)),(c['bact'],(150,250,1.14)),(c['bact']+.5,(152,262,1.55)),(b-.1,(176,262,1.7)),(b+.5,(196,262,1.95)),(l,(192,262,1.7)),(k-.05,(180,262,1.36)),(k+.5,(152,250,1.24)),(c['seeing'],(150,250,1.38))],b+.12,3)
        LB(v,t,a+.1,c['bact']-.05,'LOOK INSIDE','',None,PUR);LB(v,t,c['bact'],b-.05,'BACTERIA','IN HIS BLOOD',None,(120,170,30));LB(v,t,b,l-.05,'THEY TEAR AT','THE WALLS',p(222,280),RED);LB(v,t,l,k-.05,'THE WALLS LEAK','',p(238,280),RED);LB(v,t,k,c['seeing']-.05,'TINY CLOTS','BLOCK THE REST',None,(130,100,190))
    elif t<c['iff']:
        a=c['seeing'];im=armB();press(im,GX,GY+1.2*math.sin(t*5),1.,0,BF);v,p=cam(im,t,[(a,(150,290,3.6)),(a+.55,(150,284,2.1)),(c['iff'],(150,270,1.22))]);LB(v,t,a+.08,c['iff']-.05,'THAT\'S WHAT YOU','SEE IN THE GLASS',None,PUR)
    elif t<c['hour']:
        a=c['iff'];e=c['every'];im=S_.body(t,lp(.02,.30,ss(t,a+.1,e-.35)) if t<e-.35 else lp(.30,1.,ss(t,e-.35,c['hour']-.15)));v,p=cam(im,t,[(a,(86,240,2.0)),(a+.9,(110,220,1.7)),(e-.3,(150,212,1.16)),(c['hour'],(150,212,1.12))]);LB(v,t,a+.1,c['every']-.45,'IF IT\'S','IN HIS SKIN...',None,PUR);LB(v,t,e-.40,c['hour']-.05,'IT\'S EVERYWHERE','',None,RED)
    elif t<c['so']:
        a=c['hour'];b=c['three']+.30;k=ss(t,b,c['so']-.10);im=S_.torso(t,3 if t<b else lp(3,96,k**1.4))
        v,p=cam(im,t,[(a,(140,232,1.46)),(b,(140,236,1.52)),(c['so'],(150,240,1.14))])
        for x,y,s in(S_.TSP[:3] if t<b+.05 and t>c['three']-.35 else []):
            z=p(x,y);cv2.circle(v,z,15,(20,8,24),4);cv2.circle(v,z,15,(255,240,214),2)
        clock(v,232,64,28,lp(0,60,k),t-a,(0,lp(0,60,k),(240,150,150)));LB(v,t,a+.08,c['so']-.05,'AN HOUR AGO:','3 SPOTS',None,PUR)
    elif t<c['blood']:
        a=c['so'];n=c['needle']
        if t<n:v,p=cam(S_.scanner(t),t,[(a,(150,250,1.12)),(n,(150,240,1.22))]);z=card(v,t-a-.05,'WAIT FOR','THE SCAN?',150);cross(v,t-a-.62,*z);LB(v,t,a+.35,n-.05,'DON\'T WAIT','',None,RED)
        else:v,p=cam(S_.back(t,ss(t,n,n+1.2)),t,[(n,(156,300,1.16)),(c['blood'],(160,310,1.34))]);z=card(v,t-n-.05,'WAIT FOR','THE NEEDLE?',120);cross(v,t-n-.72,*z);LB(v,t,n+.35,c['blood']-.05,'DON\'T WAIT','',None,RED)
        hourclock(v,t)
    elif t<c['give']:
        a=c['blood'];v,p=cam(S_.tube(t,ss(t,a+.05,c['give']+.05)),t,[(a,(150,250,1.3)),(c['give'],(150,262,1.12))]);LB(v,t,a+.05,c['give']-.05,'TAKE BLOOD','',None,RED);hourclock(v,t)
    elif t<c['within']:
        a=c['give'];v,p=cam(S_.drip(t),t,[(a,(150,200,1.5)),(a+.5,(150,214,1.18)),(c['within']-.4,(150,262,1.16)),(c['within'],(150,300,1.3))]);LB(v,t,a+.08,c['within']-.05,'THEN GIVE','THE ANTIBIOTIC',None,TEAL);hourclock(v,t)
    elif t<c['dark']:
        a=c['within'];v,p=cam((S_.drip(t)*.55).astype(np.uint8),t,[(a,(150,300,1.3)),(c['dark'],(150,300,1.36))]);m=lp(46,54,ss(t,a,c['dark']));R=int(lp(30,84,ss(t,a-.02,a+.16)));clock(v,135,196,R,m,1.,(0,60,(150,222,176)));LB(v,t,a+.02,c['dark']-.04,'WITHIN THE HOUR','',None,TEAL)
    elif t<c['no']:
        a=c['dark'];b=c['lids'];k=ss(t,b-.30,b+.35);v,p=cam(eye.eye(t,k*(1+.04*math.sin(t*5))),t,[(a,(150,240,1.12)),(b-.1,(150,256,1.3)),(b+.5,(148,274,1.72)),(c['no'],(148,276,1.8))]);LB(v,t,a+.08,b-.05,'ON DARK SKIN','',None,GOLD);LB(v,t,b,c['no']-.05,'LOOK INSIDE','THE EYELIDS',None,PUR)
    elif t<c['fever']:
        a=c['no'];e=c['clear'];im=armC();arm_hit(im,t,a+.02,pale);v,p=cam(im,t,[(a,(150,262,1.14)),(e,(150,268,1.24)),(c['fever'],(150,268,1.14))],a+.26,5)
        LB(v,t,a+.08,e-.04,'AND NO RASH?','',None,GOLD)
        if t>e:z=card(v,t-e,'NO RASH','SO HE\'S FINE?',62);cross(v,t-e-.55,*z);LB(v,t,e+.30,c['fever']-.05,'NOT CLEARED','',None,RED)
    elif t<c['spots']:
        a=c['fever'];v,p=cam(S_.fever(t),t,[(a,(150,262,1.12)),(c['spots'],(150,250,1.22))]);S_.thermo(v,t,ss(t,a-.05,a+.4),238,110,330);LB(v,t,a+.02,c['spots']-.04,'FEVER','',None,RED)
    elif t<c['dont']:
        a=c['spots'];im=armB();arm_hit(im,t,a+.02,BF);v,p=cam(im,t,[(a,(150,262,1.16)),(c['dont'],(150,280,1.6))],a+.26,7);LB(v,t,a+.06,c['dont']-.05,'+ SPOTS THAT','DON\'T FADE',None,PUR)
    elif t<c['run']:
        a=c['dont'];k=ss(t,a,c['run']);im=S_.torso(t*1.6,lp(96,150,k));v,p=cam(im,t,[(a,(150,230,1.3)),(c['run'],(150,240,1.14))]);clock(v,232,64,28,60*k,t-a,(0,60*k,(255,150,140)));LB(v,t,a+.05,c['run']-.04,'DON\'T WATCH THEM','',None,RED)
        if int(t*7)%2==0:edge(v,(224,30,50))
    elif t<LOOP:
        a=c['run'];im=run.runner(t);b=2.*math.sin(t*29);v,p=cam(im,t,[(a,(130,322,1.42)),(a+.40,(122,304,1.25)),(LOOP-.1,(116,302,1.25)),(LOOP,(90,270,1.9))]);LB(v,t,a+.02,LOOP-.06,'RUN','',None,RED,40)
        if int(t*6)%2==0:edge(v,(60,120,255) if int(t*3)%2 else (224,30,50))
    else:
        im=armB();press(im,GX+60,GY-150,0,1.,None);v,p=view(im,150,262,1.12)
    return cuts(v,t,C,['most','fades','now','because','look','seeing','iff','hour','so','needle','blood','give','dark','no','fever','spots','dont','run',LOOP])
if __name__=='__main__':main('glassrash',frame,DUR,sys.argv)
