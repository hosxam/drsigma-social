"""The spray empties a heart that lives on filling: right-sided heart attack."""
import sys;sys.path.insert(0,'/home/claude/px/vid/rvspray')
from faces import *
C,DUR=cues('rvspray',dict(spray0=('heart spray',0,-.05),why=('why did',0,-.06),look=('look at',0,-.08),left=('the left',0,-.05),right=('the right side just',0,-.05),hit=('this heart attack',0,-.08),wall=('that wall',0,-.06),cant=('it cant',0,-.05),only=('so the only',0,-.08),full=('how full',0,-.05),living=('its living',0,-.05),flows=('what flows',0,-.05),
    now=('now here',0,-.08),spr=('spray',1,-.05),opens=('it opens',0,-.08),wide=('wide',0,-.05),blood=('the blood sits',0,-.08),nothing=('and nothing',0,-.05),empt=('the right side empties',0,-.08),thenl=('then the',0,-.05),press=('and his',0,-.05),cliff=('falls off',0,-.05),didnt=('the spray didnt',0,-.08),exact=('it did',0,-.06),wrong=('in the wrong',0,-.08),
    bottom=('so if',0,-.08),lookr=('look at the right',0,-.05),move=('move the',0,-.08),check=('and check',0,-.05),before=('before the',0,-.08),ifr=('and if',0,-.08),nitr=('no nitrates',0,-.05),water=('no water',0,-.05),fluid=('give him',0,-.08) if 0 else ('give him fluid',0,-.08),fill=('fill it',0,-.08),open=('and open',0,-.08),pain=('same pain',0,-.08),same=('same spray',0,-.06),first=('look right',0,-.07)),tail=1.15)
c=C
def hud(v,t,fill=None,bp=None,y=26,hr=1.55,name='RIGHT SIDE FILL'):
    if fill is not None:
        x,w,h=11,122,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);cc=(255,74,88) if fill<.35 else (255,186,70) if fill<.6 else (214,96,140);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+6),name,SK,(150,200,200));n=int(round(14*cl(fill)))
        for i in range(14):
            v[y+21:y+36,x+6+i*8:x+12+i*8]=cc if i<n else (34,52,60)
            if i<n:v[y+21:y+23,x+6+i*8:x+12+i*8]=np.minimum(255,np.array(cc)+60)
        if n<4 and int(t*7)%2:v[y+19:y+38,x+4]=v[y+19:y+38,x+118]=(255,74,88)
    if bp is not None:
        x,w,h=138,121,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);cc=(70,240,170) if bp>=95 else (255,186,70) if bp>=80 else (255,74,88);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+6),'BLOOD PRESSURE',SK,(150,200,200));a=(bp-42)/66
        xs=np.arange(x+7,x+62);ph=(t-(x+62-xs)*.022)*hr%1;yy=(y+37-19*a*np.exp(-((ph-.25)/.13)**2)-8*a*np.exp(-((ph-.52)/.12)**2)).astype(int);P=[np.stack([xs,yy],1).astype(np.int32)];cv2.polylines(v,P,False,tuple(int(q*.4) for q in cc),3);cv2.polylines(v,P,False,cc,1);txt(v,(x+w-7,y+29),str(int(round(bp))),VT(32),(255,225,225) if bp<80 and int(t*8)%2 else cc,'rm')
def ecgr(v,t,lift,y=24,names=('V3R','V4R')):
    x,w,h=11,248,70;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(150,164,172);v[y:y+h,x:x+w]=(6,18,22);v[y:y+h:8,x:x+w]=(10,38,42);v[y:y+h,x:x+w:8]=(10,38,42);v[y:y+h,x+w//2]=(60,84,92)
    for j,n in enumerate(names):
        a=x+j*(w//2)+3;b=a+w//2-7;xs=np.arange(a,b);l=lift*(1 if j else .75);p=((t-(b-xs)*.0125)*1.5)%1;G=lambda m,s,k:k*np.exp(-((p-m)/s)**2);s_=lambda q,u0,u1:np.clip((q-u0)/(u1-u0),0,1);st=l*13*s_(p,.33,.38)*(1-s_(p,.52,.70));yy=y+46-(G(.18,.035,3)+G(.31,.016,18*(1-.35*l))-G(.345,.014,6*(1-l))+G(.56,.06,6+5*l)+st);cc=(255,96,100) if l>.4 else (70,240,170);P=[np.stack([xs,yy],1).round().astype(np.int32)];cv2.polylines(v,P,False,tuple(int(q*.4) for q in cc),4);cv2.polylines(v,P,False,cc,2);txt(v,(a+3,y+6),n,SK,(190,226,226));cv2.line(v,(a,y+47),(b,y+47),(40,84,92),1)
def bar1(v,q,s,y):
    """one-line wrong answer"""
    if q<0:return None
    w,h=214,42;x=(VW-w)//2;hh=max(3,int(h*ss(q,0,.13)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if q>.12:txt(v,(VW//2,y+22),s,VT(32),(22,18,30),'mm')
    return x,y,w,h
def drip(t,q):
    """bag and chamber, close; q bag level"""
    im=BAGBG.copy();I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(12,16,28);d.line((150,-5,150,50),fill=ol,width=9);d.line((150,-5,150,50),fill=(170,184,200),width=5);d.arc((134,34,166,66),0,360,fill=ol,width=7);d.arc((136,36,164,64),0,360,fill=(196,208,222),width=3)
    d.rounded_rectangle((80,60,220,300),16,fill=(150,184,206),outline=ol,width=3);y=int(lp(270,84,q))+0;d.rounded_rectangle((86,66,214,294),12,fill=(176,206,224));d.rectangle((88,y,212,286),fill=(96,164,214));d.rectangle((88,y,212,y+3),fill=(224,244,255));d.rectangle((94,72,102,284),fill=(214,238,250));d.rectangle((200,80,207,280),fill=(70,120,168))
    d.rectangle((116,120,190,232),fill=(240,244,246),outline=(60,80,104))
    for i in range(6):yy=132+i*17;d.line((122,yy,122+(18 if i%2 else 28),yy),fill=(60,90,130),width=2)
    d.rectangle((140,300,160,318),fill=(224,232,240),outline=ol,width=2);d.rounded_rectangle((128,318,172,410),9,fill=(150,190,212),outline=ol,width=3);d.rectangle((133,324,139,402),fill=(226,244,252));d.rectangle((132,376,168,405),fill=(90,160,212));d.rectangle((132,376,168,378),fill=(230,246,255));d.rectangle((144,410,156,530),fill=(170,206,226),outline=ol,width=2);d.rectangle((147,412,149,530),fill=(240,250,255));im[:]=np.array(I)
    p=(t*3.2)%1;yy=328+44*p*p;ball_(im,150,yy,5 if p<.8 else 4)
    if p<.25:
        for s in(-1,1):cv2.line(im,(150+s*4,376),(int(150+s*(8+20*p*2)),int(370-12*math.sin(p*12.5))),(224,244,255),2)
    for i in range(8):u=(t*1.6+i/8)%1;yq=int(412+u*110);im[yq:yq+7,150:154]=(90,170,230)
    im[:]=np.where(((X+Y*.6+0*t)%97<5)[...,None]&((X>88)&(X<212)&(Y>66)&(Y<294))[...,None],np.minimum(255,im.astype(int)+34),im).astype(np.uint8);return im
WB=[ball(r,'123a68 2468a4 48a0d8 8cd0f4 d4f0ff ffffff',(8,20,44)) for r in(4.,5.)]
def ball_(im,x,y,r):M.spr(im,WB[1 if r>=5 else 0],x,y)
BAGBG=soft(BAY['out'][0]['day'],.62);BOTBG=ramp(np.clip(.30+.09*noise(H,W,24,8)+.34*np.exp(-((X-150)**2+(Y-250)**2)/14000),0,.99),hx('0a0c1e 141a36 22305a 385084 5878ac'),.9).astype(np.uint8)
EXT=pk('ext');RCP=(0,0)
_a7=EXT['tilt'][0][3];_yy,_xx=np.nonzero(_a7&(np.arange(270)[None]<90));_j=int(np.argmin(np.abs(_yy-np.percentile(_yy,16))+.2*_xx));RCP=(int(_xx[_j])+15,int(_yy[_j])+60)
def exth(t,q):
    """whole heart, tips back until its under side shows; q 0..1"""
    d=EXT['tilt'][int(round(cl(q)*8))] if q<.99 else EXT['under'][int((t*1.55%1)*8)];im=HBG.copy();a,m,inf,_=d;x0,y0=15,60;s=im[y0:y0+420,x0:x0+270];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;s[o]=(8,4,10);s[m]=a[m]
    p=.5+.5*math.sin(t*9);k=(RIM[:420,:270]<inf.astype(float)*ss(q,.15,.6)*(.62+.22*p));g=(a@np.array([.3,.59,.11]))[...,None];s[k]=np.clip(g*np.array([.62,.66,.92])+np.array([16,14,30]),0,255).astype(np.uint8)[k]
    e=(cv2.dilate((inf>.5).astype(np.uint8),np.ones((3,3)))>0)&(inf<=.5)&m
    if q>.4:s[e]=(255,226,120) if int(t*5)%2 else (200,150,60)
    ys,xs=np.nonzero(inf>.5);return im,(xs.mean()+x0,ys.mean()+y0) if len(xs) else (150,380)
def bpf(t):
    return float(np.interp(t,[0,.22,.55,1.0,1.7,2.6,c['look'],c['look']+.001,c['press'],c['cliff'],c['cliff']+.75,c['fluid'],c['fill'],c['open']+.9,c['pain']-.01,c['pain'],DUR],[104,104,86,72,62,58,57,104,92,86,56,58,66,104,108,104,104]))
def pain_face(t,q0,o,sc=1.15):
    """spray close up; q0 = time of the click"""
    im=face(t,o,.92,.62,.12,brow=.7)
    return im
def hookv(t):
    s=.20;q=t-s;im=pain_face(t,s,1.);dn=0<=q<.30;x=190+60*ss(t,.62,.95);y=338+1.5*math.sin(t*9)
    if q>=0:puff(im,x-4,y+2,q,132,354)
    spray(im,x,y,dn,1.12,-6);return im
def frame(t):
    t=float(t);v=None;c=C
    if t<c['why']:                                         # one puff, the number falls, he goes
        a=.98
        if t<a:
            v,p=view(hookv(t),*keys(t,[(0,(150,288,1.12)),(.2,(150,288,1.13)),(.45,(150,292,1.22)),(a,(150,286,1.12))]));LB(v,t,-.6,a-.02,'HEART SPRAY','FOR CHEST PAIN')
        else:
            f0=1.42;q=(t-f0)/.85;im=bay(t,'hurt') if q<0 else bay(t,'fall',q);dx,dy=shake(t-f0-.80,7);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(200,172,1.42)),(f0,(192,186,1.30)),(f0+.85,(150,266,1.12)),(c['why'],(144,262,1.16))]),(dx,dy,0))]);LB(v,t,a+.02,c['why']-.05,'HIS PRESSURE','CRASHES')
        hud(v,t,None,bpf(t))
        if t>.5 and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['look']:
        a=c['why'];v,p=view(bay(t,'out'),*keys(t,[(a,(110,262,1.40)),(c['look']-.15,(112,258,1.62)),(c['look'],(170,300,2.4))]));LB(v,t,a+.02,c['look']-.08,'WHY DID HE','JUST COLLAPSE?');hud(v,t,None,bpf(t));edge(v,(224,30,50)) if int(t*6)%2==0 else 0
    elif t<c['hit']:                                       # the heart opens
        a=c['look'];l,r=c['left'],c['right'];im=cutheart(t,0,.9,.95,travel=t*(1.+.0))
        w=ss(t,a+.35,a+.85)
        if w<1:
            e=exth(t,0)[0];k=(RIM*.4+.6*(Y/H))>w*1.05;im[k]=e[k] if e.shape==im.shape else im[k]
        v,p=view(im,*keys(t,[(a,(150,270,1.5)),(a+.4,(150,268,1.12)),(l-.1,(152,266,1.12)),(l+.45,(190,280,1.62)),(r-.1,(194,276,1.66)),(r+.45,(122,292,1.56)),(c['hit'],(118,290,1.62))]))
        LB(v,t,a+.05,l-.05,'LOOK AT','THE HEART',None,BLU);LB(v,t,l,r-.05,'LEFT SIDE','HEAVY WORK',p(228,316));LB(v,t,r,c['hit']-.05,'RIGHT SIDE','PASSES BLOOD ON',p(150,300),BLU)
    elif t<c['only']:                                      # the right wall is stunned
        a=c['hit'];w=c['wall'];s=a+.92;h=a+.34
        if t<s:                                            # the artery of the right side blocks
            im,_=exth(t,0);d=EXT['tilt'][0];q=ss(t,h,h+.5);A7=d[3]&(np.arange(270)[None]<150);yy=np.arange(420)[:,None];k=A7&(yy>RCP[1]-60)&(yy<RCP[1]-60+190*q);S_=im[60:480,15:285];S_[k]=(S_[k]*.25+np.array([26,18,40])).clip(0,255).astype(np.uint8)
            if t>h:
                kit._b(im,RCP[0],RCP[1],6.5,hx('1c0208 3a0610 5e0e1a 8a1c26 b83a38 e07860'),(12,2,6))
                for j in(0,.2):
                    r=(t-h-j)*120
                    if r>2:cv2.circle(im,RCP,int(r),(255,236,200),2)
            dx,dy=shake(t-h,6);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(130,250,1.35)),(h,(104,250,1.9)),(s,(100,262,2.1))]),(dx,dy,0))]);TG=RCP
        else:
            g=ss(t,s,s+.65);im=cutheart(t,g,.86,.92,1-g,1,travel=t*.9);v,p=view(im,*keys(t,[(s,(150,290,1.2)),(w,(146,304,1.45)),(c['cant'],(150,308,1.62)),(c['only'],(150,300,1.36))]));TG=(150,374)
        LB(v,t,a+.03,w-.05,'THE HEART ATTACK','HIT THIS SIDE',p(*TG) if t>h else None);LB(v,t,w,c['cant']-.05,'THIS WALL','IS STUNNED',p(140,370),(120,110,150));LB(v,t,c['cant'],c['only']-.05,"IT CAN'T",'PUSH ANY MORE',p(140,370),(120,110,150));hud(v,t,.86,104)
    elif t<c['now']:                                       # filling is all it has
        a=c['only'];f=c['living'];u=c['full'];fl=.86-.44*ss(t,a+.15,u-.25)+.46*ss(t,u,f+.1)+.02*math.sin(t*5);im=cutheart(t,1,fl,.92-.25*ss(t,a+.4,u-.1)+.25*ss(t,u+.2,f+.3),0,1,1.,travel=t*.95);v,p=view(im,*keys(t,[(a,(130,300,1.3)),(c['full'],(116,300,1.42)),(f,(100,340,1.5)),(c['now'],(96,372,1.68))]));LB(v,t,a+.05,c['full']-.05,'WHAT MOVES','THE BLOOD NOW?',None,BLU);LB(v,t,c['full'],f-.05,'ONLY HOW FULL','IT IS',p(80,290),BLU);LB(v,t,f,c['now']-.05,'IT LIVES ON','WHAT FLOWS IN',p(66,400),BLU);hud(v,t,fl,104-14*ss(t,a+.5,u-.1)+14*ss(t,u+.2,f+.3))
    elif t<c['opens']:                                     # the spray again
        a=c['now'];s=c['spr']+.02;q=t-s;im=pain_face(t,s,ss(t,a,a+.3));x=lp(290,190,ss(t,a+.05,s-.08));y=338+1.5*math.sin(t*9)
        if q>=0:puff(im,x-4,y+2,q,132,354)
        spray(im,x,y,0<=q<.3,1.12,-6);v,p=view(im,*keys(t,[(a,(150,286,1.12)),(s,(150,292,1.2)),(c['opens'],(140,316,1.6))]));hud(v,t,.88,104);LB(v,t,a+.05,c['opens']-.05,'NOW THE SPRAY','GOES IN')
    elif t<c['blood']:                                     # vein opens
        a=c['opens'];w=c['wide'];o=.12*ss(t,a+.25,w)+.88*ss(t,w-.10,w+.45);tr=150*(t-a)-60*max(0,t-w-.2)*1.2;im=vein(t,o,tr,t-a);arrows(im,o,t);v,p=view(im,*keys(t,[(a,(150,260,1.45)),(w,(150,256,1.35)),(c['blood'],(150,260,1.12))]));hud(v,t,.86,102);LB(v,t,a+.05,w-.05,'IT OPENS','THE VEINS',None,GOLD);LB(v,t,w,c['blood']-.05,'WIDE','',None,GOLD)
    elif t<c['empt']:                                      # into the legs
        a=c['blood'];n=c['nothing'];o=ss(t,a-.1,a+.9);im=longbody(t,o,ss(t,a+.1,n+.2),1-ss(t,a+.3,n+.4));v,p=viewL(im,*keys(t,[(a,(218,200,1.12)),(a+.28,(220,240,1.05)),(a+1.0,(230,900,.72)),(n,(230,930,.74)),(n+.75,(215,330,1.0)),(c['empt'],(205,170,1.7))]));f=.86-.36*ss(t,a+.3,c['empt']);hud(v,t,f,102-6*ss(t,n,c['empt']));LB(v,t,a+.10,n-.05,'BLOOD SITS','IN HIS LEGS',None,BLU);LB(v,t,n,c['empt']-.05,'NOTHING','COMES BACK',p(199,270) if t>n+.7 else None,BLU)
    elif t<c['didnt']:                                     # right empties, then left
        a=c['empt'];l=c['thenl'];pr=c['press'];rf=.52-.46*ss(t,a+.1,a+1.0);lf=.86-.72*ss(t,l,l+.75);im=cutheart(t,1,rf,lf,0,1-.7*ss(t,l,l+.7),1-ss(t,a-.1,a+.6),travel=t*.8);dx,dy=shake(t-c['cliff']-.35,6);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(110,300,1.5)),(l-.05,(120,300,1.44)),(l+.4,(192,298,1.52)),(pr,(188,296,1.5)),(pr+.5,(152,276,1.14)),(c['didnt'],(152,276,1.12))]),(dx,dy,0))]);hud(v,t,rf,bpf(t));LB(v,t,a+.05,l-.05,'THE RIGHT SIDE','EMPTIES',p(150,320),BLU);LB(v,t,l,pr-.05,'THEN THE LEFT','',p(228,316));LB(v,t,pr,c['didnt']-.05,'HIS PRESSURE','FALLS OFF A CLIFF')
        if t>pr and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['bottom']:                                    # not a bad drug: the wrong heart
        a,x_,w=c['didnt'],c['exact'],c['wrong']
        if t<x_:
            im=BOTBG.copy();d=HD['bottle'];q=(t-a-.2);y=250+4*math.sin(t*3);put(im,d['im']*0+np.array([8,8,18],np.uint8),cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0,182,y,1.1,3*math.sin(t*2));put(im,d['im'],d['m'],182,y,1.1,3*math.sin(t*2));puff(im,76,y-34,q,8,y-46,110,.30);v,p=view(im,*keys(t,[(a,(150,250,1.3)),(x_,(150,246,1.14))]));LB(v,t,a+.03,x_-.05,"THE SPRAY",'DID NOT FAIL',None,GRN)
        elif t<w:
            o=.25+.75*ss(t,x_+.05,x_+.7);im=vein(t,o,60*(t-x_),t-x_);arrows(im,o,t);v,p=view(im,*keys(t,[(x_,(150,240,1.3)),(w,(150,250,1.12))]));LB(v,t,x_+.03,w-.05,'IT OPENED VEINS','AS IT SHOULD',None,GRN)
        else:
            im=cutheart(t,1,.08,.2,0,.3,0,travel=t);v,p=view(im,*keys(t,[(w,(150,290,1.42)),(c['bottom'],(150,276,1.18))]));z=card(v,t-w-.02,'SPRAY EVERY','CHEST PAIN',344);cross(v,t-w-.62,*z);LB(v,t,w,c['bottom']-.05,'WRONG HEART','',None,RED,40)
    elif t<c['move']:                                      # bottom of the heart
        a=c['bottom'];l=c['lookr'];im,pt=exth(t,ss(t,a+.05,a+1.0));v,p=view(im,*keys(t,[(a,(150,276,1.12)),(a+1.0,(158,286,1.34)),(l,(158,284,1.38)),(l+.5,(132,284,1.5)),(c['move'],(130,284,1.58))]));LB(v,t,a+.05,l-.05,'BOTTOM OF THE','HEART HIT?',p(*pt) if t>a+.75 else None,GOLD);LB(v,t,l,c['move']-.05,'LOOK AT THE','RIGHT SIDE',p(140,292),BLU)
    elif t<c['ifr']:                                       # move the leads across
        a=c['move'];k=c['check'];b=c['before'];im,ps=chest(t,cl((t-a-.10)/1.0),1.);v,p=view(im,*keys(t,[(a,(196,262,1.32)),(a+.35,(180,262,1.26)),(a+1.15,(110,262,1.36)),(b,(104,264,1.44)),(c['ifr'],(104,262,1.5))]));LB(v,t,a+.05,k-.05,'MOVE THE LEADS','ACROSS',None,GRN);LB(v,t,k,b-.05,'AND CHECK','',p(*ps['4'][:2]),GRN);LB(v,t,b,c['ifr']-.05,'BEFORE','THE SPRAY');li=ss(t,k+.15,k+.75)
        if t>a+.75:ecgr(v,t,li,int(lp(-80,24,ss(t,a+.75,a+.95))) if t>a+.95 else 24)
    elif t<c['fluid']:                                     # nothing that drains it
        a=c['ifr'];n=c['nitr'];w=c['water'];im=cutheart(t,1,.24+.02*math.sin(t*4),.4,0,.5,.25,travel=t*.5);v,p=view(im,*keys(t,[(a,(130,296,1.5)),(n,(140,280,1.24)),(c['fluid'],(146,278,1.14))]));hud(v,t,.24,58);LB(v,t,a+.03,n-.05,"IF IT'S",'THE RIGHT SIDE',p(140,370),BLU)
        if t>n:v[:]=(v*.72).astype(np.uint8);hud(v,t,.24,58)
        z=bar1(v,t-n,'NITRATES',130);cross(v,t-n-.50,*z) if z else 0;z=bar1(v,t-w,'WATER TABLETS',206);cross(v,t-w-.50,*z) if z else 0;LB(v,t,n+.1,c['fluid']-.05,'THEY EMPTY IT','EVEN MORE')
    elif t<c['open']:                                      # fluid
        a=c['fluid'];f=c['fill']
        if t<f:v,p=view(drip(t,.95-.10*(t-a)),*keys(t,[(a,(150,190,1.3)),(f-.1,(150,330,1.55)),(f,(150,380,1.8))]));LB(v,t,a+.02,f-.04,'GIVE HIM','FLUID',None,GRN,300);hud(v,t,.26,bpf(t))
        else:
            q=ss(t,f-.05,c['open']-.02);im=cutheart(t,1,lp(.28,.93,q),lp(.4,.9,q),0,lp(.6,1.,q),1.,travel=t*2.);v,p=view(im,*keys(t,[(f,(96,350,1.6)),(c['open'],(128,296,1.24))]));LB(v,t,f,c['open']-.04,'FILL IT','',None,GRN);hud(v,t,lp(.28,.93,q),bpf(t))
    elif t<c['pain']:                                      # and open the artery
        a=c['open'];q=ss(t,a+.42,a+.80);im=artery(t,q,.45+.55*ss(t,a-.05,a+.38),ss(t,a+.72,a+.95));v,p=view(im,*keys(t,[(a,(130,250,1.2)),(a+.45,(150,250,1.55)),(c['pain'],(156,250,1.26))]));hud(v,t,.93,bpf(t));LB(v,t,a+.02,c['pain']-.05,'OPEN THAT','ARTERY',None,GRN)
        if a+.80<t<a+.95:edge(v,(120,255,190))
    else:                                                  # same pain, same spray: a hand says wait
        a,s,f=c['pain'],c['same'],c['first']
        if t<s:v,p=view(bay(t,'hurt'),*keys(t,[(a,(196,196,1.34)),(s,(200,176,1.6))]));LB(v,t,a+.02,s-.04,'SAME PAIN','')
        else:
            e=DUR-.42;im=pain_face(t,9,ss(t,s-.1,s+.2));h=ss(t,f+.02,f+.20)*(1-ss(t,e-.16,e+.05));x=lp(280,190,ss(t,s,s+.35))+46*h;y=338+1.5*math.sin(t*9)
            if t>e:x=lp(x,190,ss(t,e,DUR-.05))
            spray(im,x,y,0,1.12,-6)
            if h>0:
                d=HD['stop'];X0,Y0=lp(-120,118,h)+2.2*math.sin(t*5.2),lp(560,398,h)+2*math.sin(t*3.7);put(im,d['im']*0+np.array([8,8,18],np.uint8),cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0,X0,Y0,1.0,-8);put(im,d['im'],d['m'],X0,Y0,1.0,-8)
            dx,dy=shake(t-f-.18,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(s,(150,290,1.18)),(f,(150,288,1.13)),(DUR,(150,288,1.12))]),(dx,dy,0))]);LB(v,t,s,f-.04,'SAME SPRAY','');LB(v,t,f,DUR-.40,'LOOK RIGHT','FIRST',None,GRN)
            if f+.16<t<e:ecgr(v,t,1.)
        if t<c['first'] or t>DUR-.36:hud(v,t if t<c['first'] else t-DUR,None,104)
    return cuts(v,t,C,[.98,'why','look','hit',C['hit']+.92,'only','now','opens','blood','empt','didnt','exact','wrong','bottom','move','ifr','fluid','fill','open','pain','same'])
if __name__=='__main__':main('rvspray',frame,DUR,sys.argv)
