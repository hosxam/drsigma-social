"""He bleeds a lot and feels nothing: a small artery stretched over a pouch in the wall of the large bowel."""
import sys;sys.path.insert(0,'/home/claude/px/vid/thinpouch')
from scen import *
C,DUR=cues('thinpouch',dict(feel=('and he feels',0,-.10),where=('where is it',0,-.10),age=('hes 72',0,-.10),hurt=('something this',0,-.10),up=('travel up',0,-.10),large=('into the',0,-.02),years=('over the',0,-.10),small=('small pouches',0,-.05),weak=('they come',0,-.09),ves=('and the weak',0,-.08),thr=('where the blood',0,-.03),art=('so a small',0,-.08),stre=('stretched over',0,-.03),one=('one day',0,-.08),way=('gives way',0,.10),strai=('straight into',0,-.04),noth=('nothing is',0,-.08),inf=('nothing is',1,-.05),pour=('it just',0,-.08),canc=('it must',0,-.09),could=('it could',0,-.06),look=('so somebody',0,-.04),but=('but a sudden',0,-.07),sud=('sudden',0,-.03),hea=('heavy',0,-.03),pl=('painless',0,-.03),often=('is often',0,-.05),div=('diverticula',0,-.05),most=('most stop',0,-.10),dont=('dont bet',0,-.10),go=('go to',0,-.09),first=('first fluids',0,-.09),bl=('and blood',0,-.02),steady=('is he',0,-.07),cam=('then a',0,-.09),still=('still pouring',0,-.09),fall=('and his pressure',0,-.05),ct=('a ct',0,-.09),find=('to find',0,-.05),nop=('no pain was',0,-.09),good=('good news',0,-.04),pipe=('that pipe',0,-.09),alarm=('has no',0,.0)),tail=1.05)
RED_WATER=True   # the script's hook: the water turns red. False keeps the bowl clear
c=C;RED_T=.10;BACK=c['alarm']+.52
def level(t):return keys(t,[(0,(1.,)),(.12,(1.,)),(1.4,(.86,)),(c['up'],(.84,)),(c['up']+.4,(.96,)),(c['way'],(.96,)),(c['pour'],(.66,)),(c['canc'],(.56,)),(c['most'],(.50,)),(c['first'],(.46,)),(c['steady'],(.72,)),(c['still'],(.72,)),(c['ct'],(.36,)),(c['nop'],(.26,)),(c['nop']+.6,(.30,)),(c['pipe'],(.60,)),(BACK,(.70,)),(DUR,(1.,))])[0]
def add(k,s):return [a+b for a,b in zip(k,(*s,0))]
def fbg(t):return FBG
FBG=RB_.copy();FBG=cv2.resize(cv2.GaussianBlur(RB_[40:300,150:300],(0,0),2.2),(W,H),interpolation=0);FBG=ramp(np.clip((FBG@np.array([.3,.59,.11]))/255*.95,0,.99),hx('1c5a68 34808a 5aa2a4 86c0ba b6dcd0 e4f4ea'),.9).astype(np.uint8)
def frame(t):
    t=float(t);L=lambda *a,**k:LB(v,t,*a,**k)
    if t<c['feel'] or t>=BACK:                              # the bowl: clear, then red. at the end it is clear again
        if t>=BACK:im=bowl(t-DUR,0);v,p=view(im,*keys(t,[(BACK,(146,262,1.62)),(DUR,(146,262,1.34))]))
        else:im=bowl(t,ss(t,RED_T,RED_T+.32) if RED_WATER else 0);v,p=view(im,*add(keys(t,[(0,(146,262,1.34)),(c['feel'],(148,268,1.55))]),shake(t-RED_T,2.5)))
        L(-.35,c['feel']-.05,'THE TOILET IS','FULL OF BLOOD');L(c['alarm']+.02,DUR+1,'THAT PIPE HAS','NO ALARM',None,GOLD)
    elif t<c['age']:                                        # him from behind, then his hand, quite calm
        a,w=c['feel'],c['where']
        if t<a+.86:im=room(t);v,p=view(im,*keys(t,[(a,(140,250,1.14)),(a+.86,(136,250,1.30))]))
        else:im=belly(t);v,p=view(im,*keys(t,[(a+.86,(150,262,1.14)),(w,(146,280,1.24)),(c['age'],(142,304,1.62))]))
        L(a+.04,w-.05,'AND HE FEELS','NO PAIN AT ALL',None,TEAL);L(w,c['age']-.04,'WHERE IS IT','COMING FROM?')
    elif t<c['hurt']:                                       # his face
        a=c['age'];bk=1-max(0,1-abs(t-a-.62)/.07);im=canvas(FC,FBG,open=(bk,bk),worry=.35,gaze=(1.2*math.sin(t*1.7),0));v,p=view(im,*keys(t,[(a,(150,226,1.14)),(c['hurt'],(150,214,1.34))]));L(a,c['hurt']-.05,"HE'S 72",'',None,GOLD)
    elif t<c['up']:                                         # the needle does not move
        a=c['hurt'];im=(belly(t)*.62).astype(np.uint8);k=t-a;dial(im,t,shk=1.5*abs(math.sin(k*9))*math.exp(-(k%.62)*7));v,p=view(im,*add(keys(t,[(a,(150,268,1.12)),(c['up'],(150,258,1.30))]),shake((k-.45),2)));L(a,c['up']-.05,'SOMETHING THIS','BAD SHOULD HURT')
    elif t<c['years']:                                      # up, into the large bowel
        a=c['up'];im=inside(t,ss(t,a+.05,a+.42));u=ss(t,a+.25,c['years']);P=bez(COLP,120) if 0 else np.stack([np.interp(np.linspace(0,11,160),range(12),[q[i] for q in COLP]) for i in(0,1)],1);n=int(u*159)
        for j in range(0,n,1):
            if (j-int(t*30))%8<4 and j<n:cv2.circle(im,(int(P[j,0]),int(P[j,1])),2,(255,244,190),-1)
        x,y=P[n];cv2.circle(im,(int(x),int(y)),6,OL,-1);cv2.circle(im,(int(x),int(y)),4,(255,236,130),-1);v,p=view(im,*keys(t,[(a,(150,400,1.16)),(a+.3,(150,400,1.3)),(a+1.0,(170,372,1.75)),(c['years'],(196,330,1.95))]));L(a+.05,c['years']-.05,'TRAVEL UP INTO','THE LARGE BOWEL',None,TEAL)
    elif t<c['weak']:                                       # pouches push out over the years
        a,s=c['years'],c['small'];im=outside(ss(t,s-.35,s+1.35));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(s,(160,240,1.2)),(c['weak'],(178,226,1.6))]));L(a+.03,s-.04,'OVER THE YEARS','',None,GOLD);L(s,c['weak']-.04,'SMALL POUCHES','PUSH OUT',None,CORAL)
    elif t<c['art']:                                        # the wall, cut: the gap and the vessel in it
        a,b,h=c['weak'],c['ves'],c['thr'];im=seq('grow',0);cellsrun(im,t,0.);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,262,1.55)),(h,(144,240,1.75)),(c['art'],(140,230,1.6))]))
        if t<h:
            q=.5+.5*math.sin(t*9);x,y=p(150,258)
            for sg in(-1,1):
                e=int(x+sg*(34+6*q));
                for th,co in((9,OL),(5,(255,226,120))):cv2.line(v,(e+sg*26,y),(e,y),co,th);cv2.line(v,(e,y),(e+sg*10,y-10),co,th);cv2.line(v,(e,y),(e+sg*10,y+10),co,th)
        L(a,b-.04,'AT WEAK SPOTS','IN THE WALL',None,GOLD);L(h-.02,c['art']-.04,'WHERE BLOOD','VESSELS PASS',p(110,198) if t>h+.25 else None)
    elif t<c['noth']:                                       # it climbs, lifts the artery, stretches it; it gives way
        a,s,o,w,z=c['art'],c['stre'],c['one'],c['way'],c['strai'];im=seq('grow',ss(t,a+.05,s+.55)) if t<s+.55 else seq('thin',ss(t,s+.5,o)) if t<w-.03 else seq('open',(t-w)/.12)
        if t<w:cellsrun(im,t,ss(t,a+.05,s+.55))
        stream(im,t,w,1.05);j=1.3*ss(t,o,w)*(t<w);v,p=view(im,*add(keys(t,[(a,(140,235,1.35)),(s,(140,200,1.3)),(o,(152,140,1.95)),(w,(164,120,2.35)),(w+.22,(162,140,2.0)),(z+.35,(150,280,1.25)),(c['noth'],(150,290,1.16))]),shake(t-w,7) if t>=w else (j*math.sin(t*58),j*math.cos(t*51))))
        L(a+.02,s-.04,'A SMALL ARTERY','',None);L(s,o-.04,'STRETCHED OVER','THE POUCH',p(150,86) if t>s+.6 else None);L(o,w-.05,'ONE DAY...','',None,GOLD);L(w-.02,z-.04,'IT GIVES WAY','');L(z,c['noth']-.04,'STRAIGHT INTO','THE BOWEL')
    elif t<c['pour']:                                       # not swollen, not infected
        a=c['noth'];im=seq('open',1.);stream(im,t,c['way'],1.05);v,p=view(im,*keys(t,[(a,(150,240,1.16)),(c['pour'],(150,220,1.34))]));chips(v,t,[(a+.10,'SWOLLEN','x'),(c['inf']+.05,'INFECTED','x')],318)
    elif t<c['canc']:                                       # it just pours
        a=c['pour'];i=6*ss(t,a,c['canc']);im=tun(i);tpour(im,i,t,a-.3,1.15);v,p=view(im,*keys(t,[(a,(140,240,1.14)),(c['canc'],(136,250,1.26))]));L(a,c['canc']-.03,'IT JUST','POURS')
    elif t<c['but']:                                        # must be cancer? somebody has to look
        a,b,l=c['canc'],c['could'],c['look'];wr=ss(t,a,a+.3);im=canvas(FC,FBG,open=(1.,1.),worry=.9*wr+.1,brow=(.3*wr,.3*wr),gaze=(0,2.2*ss(t,b,b+.2)));v,p=view(im,*keys(t,[(a,(150,232,1.14)),(c['but'],(150,226,1.26))]));z=card(v,t-a-.04,'IT MUST BE','CANCER?',272);L(b,l-.03,'IT COULD BE','',None,GOLD);L(l,c['but']-.03,'SO SOMEBODY','HAS TO LOOK',None,TEAL)
        if t>l+.30:cross(v,t-l-.30,*z)
    elif t<c['often']:                                      # the three words
        a=c['but'];i=lp(6,9,ss(t,a,c['often']));im=tun(i);tpour(im,i,t,a-.6,1.);v,p=view(im,*keys(t,[(a,(130,250,1.14)),(c['often'],(130,240,1.24))]));chips(v,t,[(c['sud'],'SUDDEN','ok'),(c['hea'],'HEAVY','ok'),(c['pl'],'PAINLESS','ok')],236)
    elif t<c['most']:                                       # these pouches
        a,d=c['often'],c['div'];im=outside(1);v,p=view(im,*keys(t,[(a,(160,240,1.14)),(d,(176,214,1.55)),(c['most'],(172,220,1.36))]))
        for i,g in enumerate(GROW['pt'][:8]):
            if t>a+.25+i*.09:x,y=p(*g);cv2.circle(v,(x,y),19,OL,4);cv2.circle(v,(x,y),19,(255,226,150),2)
        L(a,d-.03,'OFTEN ONE OF','THESE POUCHES',None,GOLD)
        if t>d:bigtag(v,t,d,'DIVERTICULA',340)
    elif t<c['dont']:                                       # most clot
        a=c['most'];im=seq('open',1.);k=ss(t,a+.25,a+.9);stream(im,t,a-3,1.05*(1-.75*k),a+.55);clot(im,k)
        v,p=view(im,*keys(t,[(a,(150,210,1.2)),(c['dont'],(158,150,1.75))]));L(a,c['dont']-.04,'MOST STOP','BY THEMSELVES',None,TEAL)
    elif t<c['go']:                                         # but not at home
        a=c['dont'];im=room(t);v,p=view(im,*add(keys(t,[(a,(140,250,1.40)),(c['go'],(140,250,1.16))]),shake(t-a-.05,4)));L(a,c['go']-.03,"DON'T BET ON IT",'AT HOME')
    elif t<c['first']:
        a=c['go'];im=hospital(t,ss(t,a+.05,a+.5),ss(t,a-.1,c['first']+.1));v,p=view(im,*keys(t,[(a,(150,280,1.12)),(c['first'],(150,290,1.42))]));L(a,c['first']-.03,'GO TO HOSPITAL','NOW',None,RED)
    elif t<c['steady']:                                     # fluid, then blood if he needs it
        a,b=c['first'],c['bl'];im=bags(t,a,b);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,250,1.14)),(c['steady'],(156,240,1.24))]));L(a,b-.03,'FIRST: FLUIDS','',None,BLU);L(b,c['steady']-.03,'AND BLOOD IF','HE NEEDS IT',None,RED)
    elif t<c['cam']:v=np.zeros((VH,VW,3),np.uint8);fork(v,t,c['steady'],0);L(c['steady'],c['cam']-.03,'IS HE STEADY?','',None,GRN,376)
    elif t<c['still']:                                      # a camera finds the mouth of the pouch
        a=c['cam'];i=lp(0,13,ss(t,a,c['still']));im=tun(i);tpour(im,i,t,a-1,.45);x,y=mouth(i);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['still'],(118,190,1.32))]));v=scope(v);q=p(x,y);ring(v,q[0]+4,q[1]-4,26,t);L(a,c['still']-.03,'THEN A CAMERA','',None,GRN)
    elif t<c['fall']+.02:v=np.zeros((VH,VW,3),np.uint8);fork(v,t,c['still'],1)
    elif t<c['ct']:v=np.zeros((VH,VW,3),np.uint8);fork(v,t,c['still'],1);L(c['fall'],c['ct']-.03,'PRESSURE','IS FALLING',None,RED,376)
    elif t<c['nop']:                                        # the vessels light up, one of them leaks
        a,f=c['ct'],c['find'];im=ct(t,a,f);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(f,(156,262,1.3)),(c['nop'],(172,296,2.0))]))
        if t>f+.1:x,y=p(*LEAK);ring(v,x,y,30,t,(255,196,90))
        for x,y,s,u in((8,68,1,1),(VW-9,68,-1,1),(8,VH-62,1,-1),(VW-9,VH-62,-1,-1)):cv2.line(v,(x,y),(x+s*16,y),(130,190,206),2);cv2.line(v,(x,y),(x,y+u*16),(130,190,206),2)
        L(a,f-.03,'CT OF THE','VESSELS',None,GRN);L(f,c['nop']-.02,'FIND THE LEAK','',None,GOLD)
    elif t<c['pipe']:                                       # a clip shuts it
        a=c['nop'];k=(t-a-.10)/.42;im=seq('clip',k) if t>a+.08 else seq('open',1.);sh=a+.52;stream(im,t,a-3,1.05*(1-.5*ss(t,a+.2,sh)),sh);v,p=view(im,*add(keys(t,[(a,(160,130,1.9)),(sh,(162,120,2.1)),(c['pipe'],(150,200,1.24))]),shake(t-sh,3)));L(a,c['pipe']-.04,'NO PAIN WAS','NEVER GOOD NEWS',None,RED)
    else:                                                   # an alarm with a cut wire
        a=c['pipe'];im=outside(1);im=(im*.80).astype(np.uint8);bell(im,t,98,196,t-a);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(BACK,(140,230,1.28))]));L(a,c['alarm']-.03,'THAT PIPE','',None,GOLD);L(c['alarm']+.02,DUR+1,'THAT PIPE HAS','NO ALARM',None,GOLD)
    gauges(v,t,level(t))
    return cuts(v,t,C,['feel','age','hurt','up','years','weak','art','pour','canc','but','often','most','dont','go','first','steady','cam','still','ct','nop','pipe',c['feel']+.86,BACK])
if __name__=='__main__':main('thinpouch',frame,DUR,sys.argv)
