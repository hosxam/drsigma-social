"""He put out the last one ten minutes ago. The clock runs, and the body is already repairing."""
import sys;sys.path.insert(0,'/home/claude/px/vid/repairclock')
from scen import *
import artery as AT
_b=kit._b
C,DUR=cues('repairclock',dict(last=('he put',0,-.06),ten=('ten minutes',0,-.05) if 0 else ('10 minutes',0,-.05),late=('is it',0,-.08),watch=('watch his',0,-.08),nic=('nicotine whips',0,0.),more=('give it',0,-.06),there=('there its',0,-.05),slow=('its slowing',0,-.05),tonight=('by tonight',0,-.08),smoke=('smoke fills',0,-.08),co=('carbon',0,-.05),steals=('and that',0,-.05),h12=('in 12',0,-.06),free=('the seats are',0,-.05),weeks=('in the next',0,-.08),lungs=('and his lungs',0,-.06),months=('over the',0,-.08),cough=('the cough',0,-.05),stairs=('the stairs',0,-.08),
 one=('one year',0,-.04),his=('his risk of heart',0,-.05),half=('about half',0,-.05),teny=('ten years' if 0 else 'ten years',0,-.08),so=('so is',0,-.05),dam=('and the damage',0,-.07),stays=('some of',0,-.06),but=('but at',0,-.08),stop=('stopping still',0,-.03),wins=('wins him',0,-.05),dont=('and dont',0,-.08),will=('willpower',0,-.07),give=('give him',0,-.06),med=('and a medicine',0,-.07),var=('varinocline',0,-.08),orr=('or a patch',0,-.06),fast=('with a fast',0,-.05),thirty=('30 years of smoke',0,-.08),rep=('and the repairs',0,-.07),twenty=('in 20',0,-.04)),1.5)
c=C;LOOP=DUR-.70
def interp(t,K):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
# ------------------------------------------------ his pulse: fast, then easing once the 20 minutes are up
_T=np.arange(0,DUR+1,.01);_HK=[(0,2.15),(c['there'],2.15),(c['there']+.9,1.25),(DUR,1.2)];_PH=np.cumsum([interp(x,_HK) for x in _T])*.01
PH=lambda t:float(np.interp(t,_T,_PH))
def pulse(v,t,y=84):
    x,w,h=10,250,38;k=ss(t,c['there'],c['there']+.8);col=tuple(int(lp(a,b,k)) for a,b in zip((255,84,84),(70,240,170)));v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(16,14,26);v[y:y+h,x:x+w]=(8,24,30);v[y:y+h:9,x:x+w]=(12,42,48);v[y:y+h,x:x+w:9]=(12,42,48);txt(v,(x+5,y+3),'HEARTBEAT',SK,(150,200,200));p=[]
    for i in range(w-8):
        q=PH(max(0,t-(w-8-i)*.0125))%1;G=lambda m,s,a:a*math.exp(-((q-m)**2)/(2*s*s));e=G(.10,.03,.14)+G(.20,.012,-.12)+G(.225,.014,1.)+G(.255,.014,-.3)+G(.46,.05,.24);p.append((x+4+i,int(y+27-19*e)))
    p=np.array(p,np.int32);cv2.polylines(v,[p],False,tuple(int(a*.45) for a in col),3);cv2.polylines(v,[p],False,col,1);cv2.circle(v,(int(p[-1][0]),int(p[-1][1])),2,(255,255,255),-1)
# ------------------------------------------------ what the clock says
def clockstate(t):
    """text, turn of the hand, repair 0..1, running, spin sign"""
    if t<c['last']:return '0 MIN',0.,0.,0,0
    if t<c['watch']:k=ss(t,c['ten']-.1,c['ten']+.7);m=int(round(10*k));return f'{m} MIN',10*k/60,0.,0<k<1,1
    if t<c['tonight']:k=ss(t,c['more']+.25,c['there']);m=int(round(10+10*k));return f'{m} MIN',(10+10*k)/60,.08*ss(t,c['there'],c['there']+.3),0<k<1,1
    if t<c['h12']:u=t-c['tonight'];r=t<c['smoke'];return 'TONIGHT',.333+2.2*min(u,c['smoke']-c['tonight']),.08,r,1
    if t<c['weeks']:k=ss(t,c['h12'],c['h12']+.7);return ('12 HOURS' if k>.6 else 'TONIGHT'),3*k,.08+.13*ss(t,c['free'],c['free']+.6),0<k<1,1
    if t<c['months']:return 'WEEKS',(t-c['weeks'])*3,.21+.15*ss(t,c['weeks']+.7,c['months']-.4),1,1
    if t<c['one']:return 'MONTHS',(t-c['months'])*4,.36+.14*ss(t,c['cough'],c['stairs']+.6),1,1
    if t<c['teny']:k=ss(t,c['one'],c['one']+.6);return ('1 YEAR' if k>.3 else 'MONTHS'),5*k,.50+.12*ss(t,c['half'],c['half']+.5),0<k<1,1
    if t<c['dont']:k=ss(t,c['teny'],c['teny']+.7);return ('10 YEARS' if k>.3 else '1 YEAR'),7*k,.62+.165*ss(t,c['so'],c['so']+.6),0<k<1,1
    if t<c['thirty']:k=ss(t,c['dont'],c['dont']+.6);return ('TODAY' if k>.7 else '10 YEARS'),-6*k,.785*(1-k),0<k<1,-1
    k=ss(t,c['rep']+.1,c['twenty']+.35);return f'{int(round(20*k))} MIN',20*k/60,.08*ss(t,c['twenty']+.25,c['twenty']+.5),0<k<1,1
def score(v,t,up=1.):
    s,a,r,g,sp=clockstate(t);sc=ss(t,c['stays'],c['stays']+.9) if c['stays']<=t<c['dont'] else 0;hud(v,t,s,a%1,r,up,sc,bool(g),sp)
# ------------------------------------------------ scenes
def ash(t,q,n=3,sm=1.):
    """q = seconds since the cigarette started down"""
    im=trayscene(TAB,n);D=np.zeros((H,W),np.float32)
    dn=ss(q,.0,.13);cr=ss(q,.10,.34);tw=9*math.sin(max(0,q-.16)*17)*math.exp(-max(0,q-.16)*2.2)*(q>.16);lift=ss(q,.95,1.75);y=lp(248,266,dn)+lp(0,14,cr);L=lp(44,17,cr);x=151+tw*.5
    if q>.16:curl(D,150,300,t,250,cl((q-.16)/.9),1.35,al=1.25*sm);paintsmoke(im,D,t)
    if lift<=0:handcig(im,x,y,L,1-cr,cr,tw,t)
    else:
        stub(im,150,297,1.35,24,.7);put(im,HC['im'],HC['m'],x-HO[0]+190*lift,y-HO[1]-150*lift,1.)
    sparks(im,152,302,q-.10,30);return im
def redin(t):return AT
def hbscene(t):
    im=HBI.copy();r=np.random.default_rng(9);A=c['steals'];F=c['h12']+.30
    steal=[A+.10,None,None,A+.55];leave=[F+.05,None,None,F+.35];
    # smoke drifting through
    k=ss(t,c['smoke'],c['smoke']+.8)*(1-ss(t,F,F+.9))
    if k>0:
        D=np.zeros((H,W),np.float32);curl(D,60,500,t,520,1,2.2,1.,.55*k);curl(D,236,520,t,540,1,2.2,3.,.50*k);paintsmoke(im,D,t,((120,112,124),(86,78,94)),.9)
    for i,(x,y) in enumerate(SEAT):
        y=y-3;s,l=steal[i],leave[i];rot=.25*math.sin(t*2+i)+.3*i
        if s is None or t<s:gas(im,x,y+1.2*math.sin(t*3+i),1,rot,11);kicked=0
        else:
            u=ss(t,s,s+.16);sx=-1 if x<150 else 1
            if t<s+1.3:q=t-s;gas(im,x+sx*150*q-10*sx*q*q,y-70*q+150*q*q,1,rot+7*q,11)          # knocked out of the seat
            if l is None or t<l:gas(im,lp(150,x,u),lp(400,y,u),0,rot,11.5)
            else:
                q=t-l;gas(im,x+sx*46*q*(1+q),y-150*q*q-26*q,0,rot+3*q,11.5)
                a=c['free']+.02+.22*(i>0);u=ss(t,a,a+.26)
                if u>0:gas(im,lp(x-sx*10,x,u),lp(20,y,u),1,rot+2*(1-u),11)
                if 0<t-a-.24<.4:e=(t-a-.24)/.4;cv2.ellipse(im,(x,y+3),(int(26+26*e),int(20+22*e)),0,0,360,(120,255,214),2)
    # loose carbon monoxide, and oxygen with nowhere to sit
    for i in range(15):
        a=c['co']-.45+i*.075;q=t-a
        if q<0:continue
        x=(r.uniform(0,300)+14*math.sin(t*1.3+i));y0=r.uniform(120,440);out=ss(t,F+.02*i,F+.9+.02*i);y=lp(540,y0,ss(q,0,.8))+7*math.sin(t*1.9+i*2)-560*out
        if min(np.hypot(x-sx_,y-sy_) for sx_,sy_ in SEAT)<40 and out<.05:x=150+8*math.sin(t+i);
        if y>-20:gas(im,x,y,0,t*.8+i,8)
    if A+.8<t<F+.3:
        for j,(s,ph) in enumerate(((0,0.),(3,.45))):       # tries the taken seat, bounces off
            q=((t-A-.8)*1.15+ph)%1;x,y=SEAT[s];sx=-1 if x<150 else 1;e=abs(q*2-1);gas(im,x+sx*(24+52*e)*.35,y-26-74*e,1,2*q+j,9)
            if abs(q-.5)<.07:cv2.circle(im,(x+sx*8,y-22),9,(255,240,190),2)
    return im
def cells_in(t,z):
    """one red cell comes at the camera"""
    im=AT.healthy(t,0,t*70)
    if z>0:
        R=16+230*z**2.2;u=(X-150)/R;w=(Y-240)/(R*.86);g=np.hypot(u,w);k=(g<1.14)&(TL<.7)&(g>1);im[k]=(im[k]*.4).astype(np.uint8);k=g<1;im[g<1+2.5/R]=(24,3,10)
        h=np.clip(1-((g-.72)/.36)**2,0,1);sl=np.where(g<.72,-1,1)*np.abs(g-.72)*1.5;v=.34+.30*h-.30*(u*.6+w*.75)*sl/np.maximum(g,.1)*1.2+.035*n2+.03*n5-.10*(g>.95);im[k]=ramp(np.clip(v,0,.99),hx('2e040c 520a16 7a1220 a01e2a c4343a de5650 f07e6c fcac94 ffd8c4'),.8)[k]
    return im
RINGF=pk('air');STF=pk('stairs')
def airbeads(im,t,k,cx=150,cy=214):
    r=np.random.default_rng(3)
    for i in range(int(16+34*k)):
        a=r.uniform(0,6.28);q=(t*(1.0+.8*k)+r.uniform())%1;R=lp(34,88,k)*(1-q)**1.4+4;x,y=cx+R*math.cos(a+.5*q),cy+R*math.sin(a+.5*q);_b(im,x,y,max(1.4,4.6*(1-q)),OX,(8,20,40))
def sweat(im,t,n,pts):
    for i,(x,y) in enumerate(pts[:n]):
        q=(t*.55+i*.37)%1;yy=y+34*q*q;cv2.ellipse(im,(int(x),int(yy)),(3,5),0,0,360,(24,60,90),-1);cv2.ellipse(im,(int(x),int(yy)),(2,4),0,0,360,(150,220,250),-1);im[int(yy)-2:int(yy),int(x)-1:int(x)+1]=(255,255,255)
def suns(v,t,a,y=176):
    """six small suns: the years he wins back"""
    for i in range(6):
        q=t-a-i*.085
        if q<0:continue
        s=ss(q,0,.12);R=int(lp(26,13,s));x=35+i*40
        for j in range(8):g=j*math.pi/4+t*.8;cv2.line(v,(int(x+math.cos(g)*(R+3)),int(y+math.sin(g)*(R+3))),(int(x+math.cos(g)*(R+7)),int(y+math.sin(g)*(R+7))),(60,24,10),4);cv2.line(v,(int(x+math.cos(g)*(R+3)),int(y+math.sin(g)*(R+3))),(int(x+math.cos(g)*(R+7)),int(y+math.sin(g)*(R+7))),(255,206,90),2)
        cv2.circle(v,(x,y),R+2,(60,24,10),-1);cv2.circle(v,(x,y),R,(255,190,60),-1);cv2.circle(v,(x-2,y-2),max(2,R-5),(255,236,150),-1)
_sn=noise(H,W,8,21);_lm=cv2.erode(L_['m'].astype(np.uint8),np.ones((13,13)))>0;SCAR=_lm&(_sn>1.05)&(X>150)&(Y>110)&~AR_['m'];_sd=SCAR&~(cv2.erode(SCAR.astype(np.uint8),np.ones((3,3)))>0)
def scars(im,t,k):
    q=SCAR&(TL<k*.9);g=(im[q]@np.array([.3,.59,.11]))[...,None];im[q]=np.clip(g*.45+np.array([146,146,158]),0,255).astype(np.uint8);h=SCAR&((X+Y*1.3+3*n5).astype(int)%7<2)&(TL<k);im[h]=(104,98,114)
    if k>.5 and int(t*4)%2:im[_sd]=(255,214,120)
    elif k>.2:im[_sd]=(40,30,44)
def handin(q):
    """the lit cigarette comes down toward the tray; ends exactly on frame 0"""
    im=trayscene(TAB,3);k=ss(q,0,1);D=np.zeros((H,W),np.float32);curl(D,150,296,q,200,1,1.2,0,1.1*(1-q));paintsmoke(im,D,q) if q<.97 else 0;handcig(im,151+120*(1-k),248-95*(1-k),44,1.,0,0,0);return im
def frame(t):
    t=float(t)
    if t>=LOOP:
        im=handin((t-LOOP)/(DUR-LOOP));v,q=view(im,150,268,1.30)
    elif t<c['late']:
        im=ash(t,t);d=shake(t-.12,7);k=ss(t,c['last']+.55,c['ten']-.05)
        if k>0:smokeclock(im,t,150,168,57,10*ss(t,c['ten']-.1,c['ten']+.7),k)
        z=keys(t,[(0,(150,268,1.30)),(.14,(150,282,1.42)),(1.2,(150,262,1.22)),(c['late'],(150,240,1.13))]);v,q=view(im,z[0]+d[0],z[1]+d[1],z[2]);score(v,t,ss(t,.30,.48))
        LB(v,t,.04,c['last']-.04,'HE SMOKED FOR','30 YEARS',None,RED);LB(v,t,c['last'],c['ten']-.04,'HE PUT OUT','THE LAST ONE',None,GOLD);LB(v,t,c['ten'],c['late']-.04,'10 MINUTES AGO','',None,GOLD)
        if .10<t<.15:v[:]=np.clip(v.astype(int)+60,0,255)
    elif t<c['watch']:
        a=c['late'];im=him(SKY,'head',y=266,worry=.7,gaze=(1.5*math.sin(t*3),-1),brow=(.35,.35),open=(blink(t,1.05),)*2);D=np.zeros((H,W),np.float32);curl(D,44,500,t,420,1,.9,2,.6);paintsmoke(im,D,t);v,q=view(im,*keys(t,[(a,(150,262,1.12)),(c['watch']-.12,(150,262,1.18)),(c['watch'],(150,430,2.6))]));score(v,t);LB(v,t,a+.02,c['watch']-.03,'IS IT','TOO LATE?',None,RED)
    elif t<c['tonight']:
        a=c['watch'];ph=PH(t);hot=(1-ss(t,c['there'],c['there']+.8));w=ss(t,c['nic']-.15,c['nic']+.2)*hot;im=chest(t,ph,.35*w*(ph%1<.4));nic(im,t,w);whips(im,t,ph,w);im2=im
        z=keys(t,[(a,(165,250,2.4)),(a+.3,(165,262,1.12)),(c['nic'],(168,272,1.20)),(c['nic']+.6,(180,290,1.42)),(c['there'],(176,286,1.34)),(c['tonight']-.12,(170,276,1.22)),(c['tonight'],(196,250,4.))]);v,q=view(im2,*z);score(v,t);pulse(v,t)
        LB(v,t,a+.05,c['nic']-.08,'WATCH HIS HEART','',None,RED);LB(v,t,c['nic'],c['more']-.04,'NICOTINE','WHIPS IT ALONG',None,GOLD);LB(v,t,c['more'],c['there']-.03,'GIVE IT','10 MORE MINUTES',None,BLU);LB(v,t,c['there'],c['tonight']-.05,"IT'S SLOWING",'DOWN',None,GRN)
    elif t<c['smoke']:
        a=c['tonight'];im=cells_in(t,ss(t,c['smoke']-.75,c['smoke']));v,q=view(im,*keys(t,[(a,(150,226,1.7)),(a+.35,(150,226,1.12)),(c['smoke'],(150,240,1.4))]));score(v,t);LB(v,t,a+.05,c['smoke']-.05,'BY TONIGHT','HIS BLOOD CHANGES',None,BLU)
    elif t<c['weeks']:
        a=c['smoke'];im=hbscene(t);s=c['steals'];d=shake(t-s-.24,3);z=keys(t,[(a,(150,232,1.9)),(a+.4,(150,238,1.12)),(s,(150,234,1.14)),(s+.5,(150,226,1.24)),(c['h12'],(150,226,1.26)),(c['free']+.3,(150,234,1.14)),(c['weeks'],(150,236,1.18))]);v,q=view(im,z[0]+d[0],z[1]+d[1],z[2]);score(v,t)
        LB(v,t,a+.05,c['co']-.03,'SMOKE FILLS IT','WITH...',None,GOLD);LB(v,t,c['co'],s-.03,'CARBON','MONOXIDE',None,GOLD);LB(v,t,s,c['h12']-.04,'IT STEALS','OXYGEN\'S SEATS',None,RED);LB(v,t,c['h12'],c['free']-.03,'IN 12 HOURS','',None,BLU);LB(v,t,c['free'],c['weeks']-.05,'THE SEATS','ARE FREE AGAIN',None,GRN)
        if s+.2<t<c['h12'] and int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['lungs']:
        a=c['weeks'];o=ss(t,a+.75,a+1.6);im=AT.healthy(t,o,60*(t-a)+150*max(0,t-a-.75)**1.4);v,q=view(im,*keys(t,[(a,(150,226,1.5)),(a+.4,(150,226,1.12)),(c['lungs'],(150,226,1.22))]));score(v,t);LB(v,t,a+.05,c['lungs']-.05,'IN A FEW WEEKS','BLOOD FLOWS' if t<0 else 'IT FLOWS BETTER',None,RED)
    elif t<c['months']:
        a=c['lungs'];k=cl((t-a-.10)/.62);im=RINGF['ring'][int(round(k*13))].copy();airbeads(im,t,k);v,q=view(im,*keys(t,[(a,(150,214,1.9)),(a+.25,(150,232,1.2)),(c['months'],(150,226,1.32))]));score(v,t);LB(v,t,a+.04,c['months']-.04,'HIS LUNGS','OPEN UP',None,BLU)
    elif t<c['stairs']:
        a=c['months'];im=RINGF['line'][int(cl((t-a)*30,0,53))].copy();dx=dy=0
        for b,g in((.22,10),(.72,5),(1.14,2)):e=shake(t-a-b,g);dx+=e[0];dy+=e[1]
        for b,g in((.22,1.),(.72,.6),(1.14,.3)):
            q_=t-a-b
            if 0<q_<.34:
                for i in range(int(3*g+1)):cv2.ellipse(im,(-10,150),(int(40+i*30+430*q_),int(30+i*20+190*q_)),0,-60,60,(226,214,250),2)
        v,q=view(im,150+dx,236+dy,keys(t,[(a,(1.5,)),(a+.3,(1.14,)),(c['stairs'],(1.24,))])[0]);score(v,t);LB(v,t,a+.05,c['cough']-.02,'OVER MONTHS','',None,GOLD);LB(v,t,c['cough'],c['stairs']-.05,'THE COUGH','FADES',None,GRN)
    elif t<c['one']:
        a=c['stairs'];i=int(cl((t-a)/(c['one']-a)*14,0,13));v,q=view(STF[i]['im'],150,260,lp(.93,.99,(t-a)));score(v,t);LB(v,t,a+.03,c['one']-.03,'THE STAIRS','GET SHORTER',None,GRN)
    elif t<c['dam']:
        yr=t<c['teny'];a=c['one'] if yr else c['teny'];ph=PH(t)
        im=chest(t,ph) if yr else LUNGS.copy();v,q=view(im,*(keys(t,[(a,(176,280,2.0)),(a+.35,(176,268,1.4)),(c['teny'],(176,268,1.5))]) if yr else keys(t,[(a,(236,250,2.4)),(a+.35,(226,250,1.6)),(c['dam'],(226,250,1.7))])))
        u=ss(t,a+.18,a+.42);v=(v*lp(1,.42,u)).astype(np.uint8);h=c['half'] if yr else c['so']+.15;f=lp(1,.5,ss(t,h,h+.55))
        if u>.02:
            y0,y1=128,322;o=int(lp(330,0,u));column_(v,34+0,y0+o,y1+o,76,1.,t);column_(v,160,y0+o,y1+o,76,f,t+3)
            if u>.95:
                txt(v,(135,102),'HEART DISEASE RISK' if yr else 'LUNG CANCER RISK',VT(32),(255,240,214),'mm',(20,8,20));txt(v,(72,342),'SMOKER',VT(32),(255,170,120),'mm',(20,8,20));txt(v,(198,342),'HIM',VT(32),(120,255,200),'mm',(20,8,20))
                if t>h+.3:
                    for x in range(34,236,10):v[(y0+y1)//2-1:(y0+y1)//2+1,x:x+6]=(120,255,200)
        score(v,t)
        if yr:LB(v,t,a+.04,c['his']-.04,'ONE YEAR','',None,GOLD);LB(v,t,c['his'],c['half']-.03,'HIS RISK','',None,RED);LB(v,t,c['half'],c['teny']-.05,'ABOUT HALF',"A SMOKER'S",None,GRN)
        else:LB(v,t,a+.04,c['so']-.04,'TEN YEARS','',None,GOLD);LB(v,t,c['so'],c['dam']-.05,'ABOUT HALF','AGAIN' if 0 else "A SMOKER'S",None,GRN)
    elif t<c['but']:
        a=c['dam'];im=LUNGS.copy();scars(im,t,ss(t,c['stays'],c['stays']+.35));v,q=view(im,*keys(t,[(a,(226,240,1.5)),(c['stays'],(226,236,2.0)),(c['but'],(228,240,2.25))]));score(v,t);LB(v,t,a+.04,c['stays']-.04,'AND THE DAMAGE?','',None,RED);LB(v,t,c['stays'],c['but']-.05,'SOME OF IT','STAYS',None,(120,116,130))
    elif t<c['dont']:
        a=c['but'];s=c['stop'];w=ss(t,s,s+.5);im=him(BALC,'bust',y=352,sc=.82,worry=.6*(1-w),brow=(.15+.35*w,)*2,smile=.75*w,open=(blink(t,1.),)*2,gaze=(0,-1+2*w));v,q=view(im,*keys(t,[(a,(150,250,1.14)),(s,(150,256,1.2)),(c['dont'],(150,250,1.12))]));score(v,t)
        if t<c['wins']+.12:
            b=card(v,t-a-.03,'THE DAMAGE','IS DONE',262);cross(v,t-s-.02,*b)
        LB(v,t,a+.05,c['wins']-.03,'STOPPING AT 50','',None,GOLD);LB(v,t,c['wins'],c['dont']-.05,'STILL WINS HIM','ABOUT 6 YEARS',None,GRN);suns(v,t,c['wins']+.12,102)
    elif t<c['give']:
        if t<c['will']:
            a=c['dont'];im=him(NBAL,'bust',y=330,sc=.78,lum=(.62,.68,.95),worry=.7,gaze=(0,-3),brow=(.1,.1),open=(blink(t,.7),)*2);z=np.zeros((H,W),bool);v,q=view(im,*keys(t,[(a,(150,240,1.5)),(c['will'],(150,250,1.12))]));score(v,t);LB(v,t,a+.05,c['will']-.05,"DON'T LEAVE HIM",'ALONE WITH IT',None,RED)
        else:
            a=c['will'];g=1.5*math.sin((t-a)*26)*(1-ss(t,a+.9,a+1.3));im=him(NBAL,'head',x=150+g,y=300,lum=(.74,.76,.98),worry=1.,gaze=(-3,-2),brow=(-.3,-.3),open=(blink(t+1,.55),)*2,mouth=.12);sweat(im,t,6,[(92,190),(206,182),(70,236),(228,240),(118,170),(182,168)]);D=np.zeros((H,W),np.float32);curl(D,20,520,t,460,1,1.3,1,.8);curl(D,286,520,t,440,1,1.2,4,.7);paintsmoke(im,D,t);v,q=view(im,*keys(t,[(a,(150,262,1.12)),(c['give'],(150,268,1.26))]));score(v,t);LB(v,t,a+.05,c['give']-.05,'WILLPOWER IS','THE HARD WAY',None,RED)
    elif t<c['med']:
        a=c['give'];k=ss(t,a+.02,a+.32);w=ss(t,a+.3,a+.7);im=him(BALC,'bust',y=300,sc=.82,worry=.7*(1-w),smile=.7*w,brow=(.1+.3*w,)*2,gaze=(3*w,-1),open=(blink(t,1.),)*2);friend(im,k,t);d=shake(t-a-.30,3);v,q=view(im,150+d[0],250+d[1],lp(1.12,1.2,ss(t,a,c['med'])));score(v,t);LB(v,t,a+.05,c['med']-.05,'GIVE HIM','SUPPORT',None,GRN)
    elif t<c['orr']:
        a=c['med'];k=ss(t,a+.05,a+.35);u=ss(t,a+.45,a+.75);im=TAB.copy();spr_(im,*CART,lp(-140,146,k),206,1.06);spr_(im,*BLI,170,lp(560,316,u),1.12,-9+3*(1-u))
        g=(t-c['var'])/.6
        if 0<g<1:b=lp(20,290,g);k_=(np.abs(X+Y*.4-b-70)<9)&(np.abs(Y-216)<62)&(TL<.5);im[k_]=np.minimum(255,im[k_].astype(int)+60).astype(np.uint8)
        v,q=view(im,*keys(t,[(a,(150,250,1.12)),(c['var'],(150,246,1.16)),(c['orr'],(150,240,1.24))]));score(v,t);LB(v,t,a+.04,c['var']-.03,'AND','A MEDICINE',None,GRN);LB(v,t,c['var'],c['orr']-.03,'VARENICLINE','',None,BLU)
    elif t<c['thirty']:
        a=c['orr'];k=ss(t,a+.05,a+.34);f=ss(t,c['fast'],c['fast']+.28);im=ARMI.copy();patch(im,lp(260,138,k),lp(180,312,k),ss(t,a+.26,a+.36),t,lp(50,8,k));q0=t-a-.36
        if 0<q0<.5:cv2.circle(im,(138,312),int(36+90*q0),(255,240,200),2)
        if f>0:spr_(im,*GUM,lp(-90,84,f),196,1.18,12)
        d=shake(t-a-.35,3);v,q=view(im,*[p+e for p,e in zip(keys(t,[(a,(150,270,1.14)),(a+.5,(142,290,1.34)),(c['fast'],(142,280,1.26)),(c['fast']+.3,(140,256,1.14)),(c['thirty'],(138,254,1.18))]),(*d,0))]);score(v,t);LB(v,t,a+.05,c['fast']-.03,'OR A PATCH','',None,BLU);LB(v,t,c['fast'],c['thirty']-.05,'+ FAST NICOTINE','ON TOP',None,GRN)
    else:
        a=c['thirty'];b=c['rep'];im=trayscene(TAB,12);D=np.zeros((H,W),np.float32);w=1-ss(t,b-.1,b+.3)
        if w>0:
            for j in range(4):curl(D,112+j*25,292,t+j*.7,280,1,2.3,j*1.7,1.25*w)
        else:curl(D,150,292,t,90,1,.8,0,.5)
        paintsmoke(im,D,t);m=20*ss(t,b+.1,c['twenty']+.35);smokeclock(im,t,150,168,59,m,ss(t,b-.1,b+.25),m);v,q=view(im,*keys(t,[(a,(150,290,1.5)),(a+.5,(150,262,1.2)),(b,(150,250,1.13)),(c['twenty']+.3,(150,238,1.18)),(LOOP,(150,240,1.14))]));score(v,t,1-ss(t,LOOP-.2,LOOP-.02));LB(v,t,a+.04,b-.04,'30 YEARS','OF SMOKE',None,RED);LB(v,t,b,c['twenty']-.03,'THE REPAIRS','BEGAN',None,GRN);LB(v,t,c['twenty'],LOOP-.10,'IN 20 MINUTES','',None,GRN)
    return cuts(v,t,C,['late','watch','tonight','smoke','weeks','lungs','months','stairs','one','teny','dam','but','dont','will','give','med','orr','thirty',LOOP])
def column_(v,x,y0,y1,w,f,t):
    if y0>=VH-8:return
    if y1<VH-8:column(v,x,y0,y1,w,f,t)
    else:column(v,x,y0,min(y1,VH-10),w,f,t)
if __name__=='__main__':main('repairclock',frame,DUR,sys.argv)
