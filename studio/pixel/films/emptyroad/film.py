"""Every sac is full of air. The road beside it is empty. A shop with full shelves and no customers."""
import sys;sys.path[:0]=['/home/claude/px/vid/emptyroad','/home/claude/px']
from scen import *
import kit,scen as Z
_X,_Y=X_,Y_
C,DUR=cues('emptyroad',dict(fills=('and every',0,-.10),why=('so why',0,-.08),baby=('she had',0,-.08),morn=('this morning',0,-.08),cant=('she cant',0,-.05),sounds=('her chest',0,-.08),xr=('her x',0,-.08),fine=('so is',0,-.06),air=('the air',0,-.08),come=('come down',0,-.08),open=('its open',0,-.08),dry=('its dry',0,-.08),full=('its full',0,-.08),shop=('like a',0,-.08),shelves=('full shelves',0,-.05),door=('the door',0,-.05),wide=('wide open',0,-.05),look=('now look',0,-.08),cust=('customers',0,-.05),blood=('blood should',0,-.10),road=('but the',0,-.10),emp=('is empty',0,0),back=('because further',0,-.08),clot=('a clot',0,-.05),waits=('so the',0,-.10),outb=('and she breathes',0,-.05),clear=('a clear',0,-.08),isnt=('isnt good',0,-.05),clue=('its the',0,-.08),low=('when her',0,-.08),xcant=('and the x',0,-.08),think=('think of',0,-.08),pe=('pulmonary',0,-.03),work=('work out',0,-.10),test=('then its',0,-.10),bt=('blood test',0,0),scan=('or straight',0,-.05),isclot=('its a clot',0,-.08),thin=('thin the',0,-.08),end=('full shelves',1,-.10),eroad=('and empty',0,-.06),go=('go and',0,-.08),what=('whats',0,-.03)),1.15)
c=C;LOOP=DUR-.42;LB=kit.LB
O2=[(0,97),(.10,96),(.18,94),(.26,92),(.36,91),(1.5,90),(c['why'],90),(c['why']+.3,89),(c['cant']+.3,88),(c['fine'],88),(c['waits'],88),(c['outb']+.2,87),(c['low']+.2,86),(LOOP,86),(LOOP+.02,97)]
def oxy(v,t,hot=False):
    n=[b for a,b in O2 if a<=t][-1];col=MNT if n>=95 else AMB if n>=92 else RD;last=[a for a,b in O2 if a<=t][-1];stat(v,1.,0,f'{n}%','OXYGEN',(255,240,240) if t-last<.12 and t>.05 else col,12,24)
    for i in range(18):y=52-int(5*max(0,math.sin((t*1.9-i/18.)*2*math.pi))**3);v[y,20+i*2:22+i*2]=col
    if hot and int(t*6)%2:cv2.rectangle(v,(9,21),(138,66),AMB,2)
def xchip(v,t,t0):
    if t<t0:return
    x=int(lp(290,146,ss(t,t0,t0+.18)));w=112
    a=v[24:64,x:min(VW,x+w)];v[27:67,min(VW,x+3):min(VW,x+w+3)]=(6,6,10);a[:]=(12,26,32);v[24:26,x:min(VW,x+w)]=MNT
    if x<160:txt(v,(x+8,30),'CHEST X-RAY',SKT,(150,200,200));txt(v,(x+w-8,49),'CLEAR',VT(32),MNT,'rm')
def pant(t,f=1.7):return .5+.5*math.sin(t*f*2*math.pi)
def cotview(t,a):
    """three weeks old, asleep"""
    im=Z.nursery(t,1.,pant(t));return im
def frame(t):
    t=float(t);r=redn=0
    if t>=LOOP:q=t-LOOP;im=nursery(q,0.);v,p=view(im,*keys(q,[(0,(150,262,1.12)),(.5,(150,258,1.12))]));oxy(v,t);return cuts(v,t,C,[LOOP])
    if t<c['fills']:
        q=ss(t,.04,.34);im=nursery(t,q,cl((t-.34)*2.6),cl((t-.40)/.3)*.9);dx,dy=shake(t-.30,6);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,258,1.12)),(.38,(150,250,1.14)),(c['fills'],(158,186,1.95))]),(dx,dy,0))]);LB(v,t,.10,c['fills']-.02,'SHE BREATHES IN','',None,GRN)
    elif t<c['why']:
        a=c['fills'];f=cl((t-a+.05)/1.65);im=chest(t,f,.25+.75*ss(t,a,a+1.5),1.,True,.5*max(0,math.sin((t-a-1.7)*6)) if t>a+1.7 else 0);v,p=view(im,*keys(t,[(a,(150,190,1.7)),(a+.7,(150,262,1.26)),(c['why'],(150,300,1.15))]));LB(v,t,a+.05,c['why']-.05,'HER LUNG FILLS','WITH AIR',None,BLU)
    elif t<c['baby']:
        a=c['why'];o=.2+.7*pant(t,1.9);im=face(t,o,1.1 if (t-a)%1.1>.09 else .2,1.,(.0,.04),.4,int(-3*pant(t,1.9)));v,p=view(im,*keys(t,[(a,(142,214,1.16)),(c['baby'],(142,206,1.40))]));LB(v,t,a+.05,c['baby']-.05,'SO WHY IS SHE','SUFFOCATING?',None,RED)
    elif t<c['morn']:
        a=c['baby'];im=babyclose(t);v,p=view(im,*keys(t,[(a,(150,300,1.50)),(c['morn'],(150,250,1.18))]));LB(v,t,a+.05,c['morn']-.05,'SHE HAD A BABY','3 WEEKS AGO',None,GRN)
    elif t<c['sounds']:
        a=c['morn'];im=nursery(t,1.,pant(t,1.6));v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,262,1.12)),(c['cant'],(170,220,1.3)),(c['sounds'],(184,170,1.95))]),(0,1.5*math.sin(t*10),0))]);LB(v,t,a+.05,c['cant']-.03,'THIS MORNING','',None,GOLD);LB(v,t,c['cant'],c['sounds']-.05,"SHE CAN'T CATCH",'HER BREATH',None,RED)
    elif t<c['xr']:
        a=c['sounds'];k=pant(t,1.05);im=chest(t,1.,k);q=ss(t,a-.05,a+.18);w=ss(t,a+.62,a+.82);x,y=lp(lp(330,100,q),200,w),lp(lp(160,300,q),296,w)-16*math.sin(math.pi*w);stetho(im,int(x),int(y),1. if w in(0,1) else 0);v,p=view(im,*keys(t,[(a,(150,280,1.14)),(c['xr'],(150,276,1.24))]));waves(v,t,20,74);LB(v,t,a+.05,c['xr']-.05,'HER CHEST','SOUNDS CLEAR',None,GRN)
    elif t<c['air']:
        a=c['xr'];b=c['fine'];im=xray(t,(t-a)*.85 if t<b-.05 else None);v,p=view(im,*keys(t,[(a,(150,240,1.30)),(b,(150,242,1.13)),(b+.05,(150,242,1.13)),(c['air'],(150,232,1.26))]));LB(v,t,a+.05,b-.05,'HER X-RAY','LOOKS CLEAR',None,GRN);LB(v,t,b,c['air']-.05,'SO IS SHE FINE?','',None,RED);xchip(v,t,a+.55)
    elif t<c['come']+.42:
        a=c['air'];b=c['come'];im=chest(t,1.,pant(t,1.05),1.,True);v,p=view(im,*keys(t,[(a,(150,250,1.18)),(b,(142,268,1.34)),(b+.42,(104,322,5.2))]));LB(v,t,a+.05,b-.03,'THE AIR','IS FINE',None,GRN);LB(v,t,b,b+3,'COME DOWN TO','THE SMALLEST SAC',None,BLU)
    elif t<c['open']:
        a=c['come']+.42;u=ss(t,a-.1,c['open']+.05);cy=lp(330,790,u);cx=float(DU[int(np.argmin(np.abs(DU[:,1]-cy)))][0]);s=street(t,(cx+4,cy,lp(1.9,1.52,u)),'free',.35*u,0,0,0,False);v=s.out();LB(v,t,c['come'],c['open']-.04,'COME DOWN TO','THE SMALLEST SAC',None,BLU)
    elif t<c['blood']:
        k=lp(.35,.62,ss(t,c['open'],c['full'])) if t<c['full'] else lp(.62,1.,ss(t,c['full'],c['shop']))
        cam=keys(t,[(c['open'],(150,770,1.56)),(c['dry'],(150,790,1.62)),(c['full'],(150,800,1.66)),(c['shop'],(150,816,1.46)),(c['door'],(150,822,1.54)),(c['look'],(150,834,1.62)),(c['cust'],(154,840,1.38)),(c['blood'],(150,840,1.36))]);sh=ss(t,c['shop'],c['shop']+.22);d=ss(t,c['door']+.02,c['wide']+.22);dv=d+.10*math.sin((t-c['wide'])*16)*math.exp(-(t-c['wide'])*5) if t>c['wide']+.2 else d
        s=street(t,cam,'free' if t<c['shop']+.12 else 'shelf' if t<c['shop']+.95 else 'wait',k if t<c['shop']+.12 else (t-c['shop']-.12)/.8,sh,max(0,min(1,dv)),ss(t,c['shop']+.1,c['shop']+.35),False)
        if t<c['dry']:                                              # arrows show the way in
            for i in range(3):
                q=((t*2.2+i/3)%1);x,y=150-s.x0,int(lp(640,752,q))-s.y0;p=[np.array([(x-12,y),(x,y+11),(x+12,y)],np.int32)];cv2.polylines(s.im,p,False,(30,14,8),6);cv2.polylines(s.im,p,False,(255,255,255),3)
        elif t<c['full']:                                           # not a drop of water
            q=t-c['dry'];x,y=150-s.x0,802-s.y0;r=ss(q,0,.12);p=[(x+18*r*math.sin(a_)*(1 if math.cos(a_)<0 else (1-math.cos(a_))**1.0),y-26*r*math.cos(a_)) for a_ in np.linspace(0,2*math.pi,26)];p=[np.array(p).round().astype(np.int32)];cv2.fillPoly(s.im,p,(70,150,224));cv2.polylines(s.im,p,True,(10,24,60),3);cv2.line(s.im,(x-7,y+4),(x-4,y+12),(220,246,255),3)
            if q>.2:
                for w,cc in((9,(60,6,16)),(6,(226,34,52)),(2,(255,120,120))):cv2.line(s.im,(x-26,y-26),(int(lp(x-26,x+26,cl((q-.2)/.1))),int(lp(y-26,y+28,cl((q-.2)/.1)))),cc,w)
        v=s.out()
        LB(v,t,c['open'],c['dry']-.04,"IT'S OPEN",'',None,GRN);LB(v,t,c['dry'],c['full']-.04,"IT'S DRY",'',None,GRN);LB(v,t,c['full'],c['shop']-.04,"IT'S FULL",'OF OXYGEN',None,BLU);LB(v,t,c['shop']+.02,c['shelves']-.03,'LIKE A SHOP','',None,GOLD);LB(v,t,c['shelves'],c['door']-.03,'FULL SHELVES','',None,GOLD);LB(v,t,c['door'],c['look']-.04,'DOOR WIDE OPEN','',None,GOLD);LB(v,t,c['look'],c['blood']-.03,'NOW LOOK FOR','THE CUSTOMERS',None,RED)
    elif t<c['back']:
        a=c['blood'];b=c['road'];cam=keys(t,[(a,(150,842,1.36)),(a+.34,(428,838,1.40)),(b-.02,(428,838,1.48)),(b+.30,(154,842,1.38)),(c['back'],(156,842,1.48))]);s=street(t,cam,'wait');v=s.out();LB(v,t,a+.12,b-.03,'BLOOD SHOULD','STREAM PAST',None,GRN);LB(v,t,b+.02,c['back']-.04,'BUT THE ROAD','IS EMPTY',s.p(190,898) if t>b+.3 else None,RED)
    elif t<c['waits']:
        a=c['back'];b=c['clot'];w=ss(t,a-.05,b+.05);U=lp(LT+735,CLS+10,w);q=QA[int(U)];z=1.46 if t<b else lp(1.45,2.15,ss(t,b,c['waits']));dx,dy=shake(t-b-.05,5);cy=q[1]-8*(t>=b);s=street(t,(q[0]+dx,cy+dy,z),'wait')
        if t>b:r=((t-b)*1.5)%1;ring(s.im,CPOS[0]-s.x0,CPOS[1]-s.y0,34+20*r,(255,226,110),2)
        for i in range(4) if t<b else ():                           # looking back up the road
            U2=U-40-26*i-((t*60)%26);q2=QA[int(max(0,U2))];T2=TA[int(max(0,U2))];n=np.array([-T2[1],T2[0]]);e=q2-T2*9;p=[np.array([q2+n*9,e,q2-n*9]).round().astype(np.int32)-[s.x0,s.y0]];cv2.polylines(s.im,p,False,(20,14,40),6);cv2.polylines(s.im,p,False,(255,214,110),3)
        v=s.out();LB(v,t,a+.05,b-.03,'FURTHER BACK...','',None,GOLD);LB(v,t,b,c['waits']-.05,'A CLOT SITS IN','THE ARTERY',s.p(*CPOS),RED)
        if t>b and int(t*5)%2==0:v=edge(v,(224,30,50))
    elif t<c['clear']:
        a=c['waits'];b=c['outb'];k=(t-b)/(c['clear']-b)
        cam=keys(t,[(a,(150,806,1.86)),(b,(150,800,1.60)),(c['clear'],(150,694,1.42))]);s=street(t,cam,'wait' if t<b else 'leave',cl(k*1.02),1,1,1,False,flow=0);v=s.out();LB(v,t,a+.05,b-.04,'SO THE OXYGEN','WAITS',None,BLU);LB(v,t,b,c['clear']-.04,'SHE BREATHES IT','OUT AGAIN',None,RED)
    elif t<c['low']:
        a=c['clear'];b=c['clue'];im=xray(t,(t-b)*.5 if t>b else None);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,240,1.16)),(c['low'],(150,226,1.30))]));xchip(v,t,-1)
        if t<b:z=card(v,t-a-.02,'CLEAR CHEST','NOTHING WRONG',196);cross(v,t-c['isnt']-.12,*z)
        else:
            if int(t*7)%2 or t-b<.2:cv2.rectangle(v,(8,20),(262,68),(255,226,110),2)
            LB(v,t,b+.02,c['low']-.04,"IT'S THE CLUE",'',None,GOLD)
    elif t<c['think']:
        a=c['low'];b=c['xcant']
        if t<b:o=.2+.6*pant(t,1.9);im=face(t,o,.9,1.,(.12*math.sin(t*3),-.05),.6,int(-3*pant(t,1.9)));v,p=view(im,*keys(t,[(a,(142,206,1.36)),(b,(142,214,1.18))]));LB(v,t,a+.04,b-.04,'LOW OXYGEN','',None,RED)
        else:
            im=xray(t);v,p=view(im,*keys(t,[(b,(150,226,1.20)),(c['think'],(150,216,1.38))]));q=ss(t,b+.3,b+.5);xchip(v,t,-1);LB(v,t,b+.04,c['think']-.04,"X-RAY CAN'T",'TELL YOU WHY',None,GOLD)
            for i,(x,y) in enumerate(((94,190),(178,214),(134,280))):
                if t>b+.25+.2*i:txt(v,(x,int(y+4*math.sin(t*5+i))),'?',VT(64),(255,226,110),'mm',(30,16,10))
        if int(t*5)%2==0 and t<b:v=edge(v,(224,30,50))
    elif t<c['work']:
        a=c['think'];b=c['pe'];s=street(t,keys(t,[(a,(CPOS[0],CPOS[1]-4,2.6)),(b,(262,378,1.9)),(c['work'],(289,344,1.16))]),None);r=((t-a)*1.4)%1;ring(s.im,CPOS[0]-s.x0,CPOS[1]-s.y0,36+22*r,(255,226,110),2);v=s.out();LB(v,t,a+.04,b-.02,'THINK','',None,RED);LB(v,t,b,c['work']-.05,'PULMONARY','EMBOLISM',s.p(*CPOS),RED)
    elif t<c['test']:
        a=c['work'];e=c['test'];n=[ss(t,a+.10+.30*i,a+.26+.30*i) for i in range(3)];k=lp(.06,.80,sum(ss(t,a+.22+.30*i,a+.44+.30*i) for i in range(3))/3);im=dial(t,k,[('HAD A BABY',n[0]),("CAN'T BREATHE",n[1]),('LOW OXYGEN',n[2])]);v,p=view(im,*keys(t,[(a,(150,240,1.18)),(a+.4,(150,244,1.12)),(e,(150,246,1.14))]));LB(v,t,a+.05,e-.04,'HOW LIKELY IS IT?','',None,GOLD,404-38)
    elif t<c['isclot']:
        a=c['test'];b=c['scan'];im=hall(t,ss(t,a+.08,a+.36),ss(t,b+.05,b+.34),1 if t<b else 2);v,p=view(im,*keys(t,[(a,(150,254,1.10)),(a+.4,(138,254,1.15)),(b,(136,254,1.17)),(b+.3,(164,254,1.17)),(c['isclot'],(168,254,1.22))]));LB(v,t,a+.05,b-.04,'A BLOOD TEST','',None,RED);LB(v,t,b,c['isclot']-.04,'OR STRAIGHT','TO THE SCAN',None,GRN)
    elif t<c['thin']:
        a=c['isclot'];im=scan(t,(t-a)/.22);x,y=Z.PLC;v,p=view(im,*keys(t,[(a,(150,246,1.2)),(c['thin'],(lp(150,x,.8),lp(240,y,.7),1.9))]))
        if t>a+.24:X_p,Y_p=p(x,y);r=((t-a)*1.6)%1;ring(v,X_p,Y_p,30+4*math.sin(t*12),(255,226,110),3)
        LB(v,t,a+.04,c['thin']-.03,"IT'S A CLOT",'',None,RED)
    elif t<c['end']:
        a=c['thin'];s=street(t,keys(t,[(a,(268,330,1.7)),(c['end'],(262,352,1.95))]),None,kth=(t-a)/.8+.15);v=s.out();LB(v,t,a+.03,c['end']-.04,'THIN THE BLOOD','',None,GRN)
    elif t<c['go']:
        a=c['end'];b=c['eroad'];s=street(t,keys(t,[(a,(150,800,1.95)),(b-.05,(150,812,1.70)),(b+.25,(160,846,1.40)),(c['go'],(176,850,1.48))]),'wait',B=False);v=s.out();LB(v,t,a+.05,b-.04,'FULL SHELVES','',None,GOLD);LB(v,t,b,c['go']-.04,'AN EMPTY ROAD','',s.p(190,898) if t>b+.25 else None,RED)
    else:
        a=c['go'];b=c['what'];w=ss(t,a-.05,b+.12);U=lp(LT+700,CLS+8,w);q=QA[int(U)];s=street(t,(q[0],q[1],lp(1.5,1.9,ss(t,b,LOOP)) if t>b else 1.5),'wait')
        if t>b:r=((t-b)*1.5)%1;ring(s.im,CPOS[0]-s.x0,CPOS[1]-s.y0,34+20*r,(255,226,110),2)
        v=s.out();LB(v,t,a+.04,b-.03,'GO AND FIND','',None,GOLD);LB(v,t,b,LOOP-.06,"WHAT'S",'BLOCKING IT',s.p(*CPOS),RED)
    oxy(v,t,c['clue']<t<c['xcant'])
    return cuts(v,t,C,['fills','why','baby','morn','sounds','xr','air',c['come']+.42,'waits','clear','low','xcant','think','work','test','isclot','thin','end',LOOP])
# ------------------------------------------------ the baby, asleep in the cot
_o=pickle.load(open('/home/claude/px/vid/chalknappy/a/baby.pkl','rb'));_P=_o['PAL']
_P[42]=hx('4a2a08 744610 a0661a c88828 e6aa3c f8c85e fede8c');_P[43]=hx('0a332c 13574a 1f7a68 34a08a 68c8b0 b4ecd8 e8fff6')
def _bc(d):
    pid,v=d['pid'],d['v']/255.;im=np.zeros((H,W,3),np.uint8)
    for i,p in _P.items():
        k=pid==i
        if k.any():p=np.asarray(p);im[k]=p[np.clip(np.floor(np.clip(v[k],0,.999)*len(p)+(BT[k]-.5)*.75),0,len(p)-1).astype(int)]
    return im,pid!=255
BBY=[_bc(d) for d in _o['wide'][1::2]]
_v=.62+.08*np.sin((_X*.6+_Y*.8)/27+2.2*noise(H,W,5,3))+.03*noise(H,W,2,5)-.16*np.clip(np.hypot((_X-110)/230,(_Y-190)/330)-.4,0,1.2);CSH=ramp(np.clip(_v,0,.99),hx('1c545a 2c7276 429092 62aeaa 8ac8be b2dED2 d4eee4 eefaf4'),.85).astype(np.uint8)
for _i,_y in enumerate(range(10,530,46)):
    for _x in range(-8+(_i%2)*28,320,56):cv2.circle(CSH,(_x,_y),4,(250,214,130),-1);cv2.circle(CSH,(_x+2,_y-1),3,tuple(int(q) for q in CSH[min(H-1,_y+9),min(W-1,max(0,_x+9))]),-1)
_k=((_X*.8+_Y*.5)%150<44)&(BT<.42);CSH[_k]=np.clip(CSH[_k]*.7+np.array([255,214,150])*.3,0,255).astype(np.uint8)
def babyclose(t):
    im=CSH.copy();a,m=BBY[int(t*2.2)%len(BBY)];s=1+.007*math.sin(t*3.4);sm=np.roll(np.roll(m,9,0),8,1)&~m;im[sm]=(im[sm]*.55).astype(np.uint8);put(im,a,m,150,262+430*(1-s)*.2,s)
    for y,o in((0,0),(498,0)):                                        # the cot rails either side
        im[y:y+22]=ramp(np.clip(.75-.02*np.abs(_Y-y-8),0,.99),hx('4a3638 927470 ccb2a4 eee0d0 fffaf2'),.7)[y:y+22];im[y+21 if y==0 else y]=(30,14,20)
    return im
if __name__=='__main__':main('emptyroad',frame,DUR,sys.argv)
