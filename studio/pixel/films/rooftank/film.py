"""The tank on the roof: the pipe is shut, the taps still run."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/rooftank']
from scen import *
import kit;os.chdir('/home/claude/px')
C,DUR=cues('rooftank',dict(din=('its dinner',0,-.08),fail=('did it',0,-.06),think=('think of',0,-.08),close=('close the',0,-.05),taps=('and the taps',0,-.05),full=('the tank is',0,-.06),his=('his thyroid',0,-.06),that=('that tank',0,-.10),weeks=('it keeps',0,-.06),tab=('the tablet carbimazole',0,-.06),shut=('closes the',0,-.05),old=('but the old',0,-.05),so=('so his',0,-.07),dbl=('would a',0,-.07),no=('no it',0,-.04),empty=('it cant',0,-.04),need=('what he',0,-.07),beta=('beta blocker',0,-.10),dont=('it doesnt',0,-.06),stand=('it stands',0,-.06),block=('and blocks',0,-.06),asth=('if he has',0,-.07),say=('he must',0,-.05),time=('the first tablet needs',0,-.08),one=('one to',0,-.06),two=('up to',0,-.06),warn=('one warning',0,-.07),fev=('a fever',0,-.06),sore=('or sore',0,-.05),stop=('stop it',0,-.07),cnt=('and get',0,-.05),bed=('by bedtime',0,-.08),still=('his hands are',0,-.03),isnt=('the tank isnt',0,-.08),quiet=('its just',0,-.05)),tail=1.05)
c=C;GO=(230,160,40);BL=(60,130,230);TE=(30,150,140);RD=(226,50,60);LOOP=DUR-.62
import film3 as F3,inspect
exec(inspect.getsource(F3.label).replace("y=min(y,366) if y>200 else y","y=int(y)"),globals().update({k:v for k,v in vars(F3).items() if k not in globals() and not k.startswith('__')}) or globals())
def LB(v,t,a,b,s1,s2='',ptr=None,acc=GO,y=None):label(v,t,a,b,s1,s2,24,(372 if s2 else 398) if y is None else y,ptr,acc)
FASTR,SLOWR=2.05,1.15
def ph(t):                                                            # heart phase: fast until the shields are in
    a=c['block']+.5;b=a+1.2
    if t<a:return t*FASTR
    if t<b:q=(t-a)/(b-a);return a*FASTR+(t-a)*(FASTR+(SLOWR-FASTR)*q/2)
    return a*FASTR+(b-a)*(FASTR+SLOWR)/2+(t-b)*SLOWR
fast=lambda t:1-ss(t,c['block']+.5,c['block']+1.7)
store=lambda t:lp(1.,.93,ss(t,c['old'],c['asth']))
def frame(t):
    cy=lambda *K:keys(t,[(a,(b,)) for a,b in K])[0];H_=lambda v,t0:hud(v,t,t0,store(t),ph(t),fast(t))
    if t<c['fail']:
        if t<c['din']:
            im=table(t,1.,0,5);v,p=view(im,*keys(t,[(0,(170,300,1.22)),(.5,(166,290,1.14)),(c['din'],(150,270,1.12))]))
            LB(v,t,.06,1.40,'FIRST TABLET',"AT BREAKFAST",None,TE,28);LB(v,t,1.44,c['din']-.02,'SAME DAY','DINNER TIME',None,GO,28)
        else:
            im=man(t,'down' if t<c['din']+1.3 else 'worry',y0=74,cupx=214);v,p=view(im,*keys(t,[(c['din'],(150,250,1.12)),(c['fail'],(156,262,1.20))]));LB(v,t,c['din']+.55,c['fail']-.03,'HIS HANDS','STILL SHAKE',None,RD,26)
    elif t<c['think']:
        a=c['fail'];im=blistershot(t,a);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['think'],(110,234,1.5))]));LB(v,t,a+.03,c['think']-.02,'DID IT FAIL?','',None,RD)
    elif t<c['his']:
        a,cl_,tp,fu=c['think'],c['close'],c['taps'],c['full'];y=cy((a,560),(a+.75,262),(tp-.05,262),(tp+.55,560),(tp+.65,560),(fu-.25,770),(fu+.3,240),(c['his'],240));z=cy((a,1.12),(cl_,1.12),(cl_+.3,1.36),(tp-.05,1.36),(tp+.3,1.12),(fu+.2,1.12),(c['his'],1.2));sh=ss(t,cl_+.1,cl_+.75)
        im=tank(t,y,1-sh,1.,1.-.02*sh,sh*7);x=cy((cl_,150),(cl_+.3,116),(tp-.05,116),(tp+.3,150));v,p=view(im,x,cy((cl_,260),(cl_+.3,214),(tp-.05,214),(tp+.3,260)),z)
        LB(v,t,a+.10,cl_-.03,'A WATER TANK','ON THE ROOF',None,BL);LB(v,t,cl_+.03,tp-.03,'CLOSE THE PIPE','THAT FILLS IT',None,RD);LB(v,t,tp+.03,fu-.03,'THE TAPS','KEEP RUNNING',None,BL,26);LB(v,t,fu+.04,c['his']-.03,'THE TANK IS FULL','',None,BL)
    elif t<c['weeks']:
        a,q=c['his'],c['that']
        if t<q:im=ghost(t,1.);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.25,(150,266,1.14)),(q,(150,346,2.3))]));LB(v,t,a+.03,q-.0,'HIS THYROID','',None,GO)
        else:im=neckin(t);v,p=view(im,*keys(t,[(q,(150,250,1.12)),(c['weeks'],(130,290,1.7))]));LB(v,t,q+.03,c['weeks']-.03,'IS THAT TANK','',None,GO)
    elif t<c['so']:
        a,tb,sh,o=c['weeks'],c['tab'],c['shut'],c['old'];s=ss(t,sh+.05,sh+.55);im=fol(t,store(t),1-s,1.,s*7)
        if t>tb:                                                       # the tablet lands on the valve
            u=ss(t,tb+.05,tb+.5);y=lp(-50,92,u**1.5);tabl(im,lp(120,48,u),y,.62+.05*math.sin(t*6)*(t>tb+.5),s*180);
        dx,dy=shake(t-tb-.5,5);x,y,z=keys(t,[(a,(130,240,1.7)),(a+.45,(146,226,1.13)),(tb,(140,222,1.13)),(tb+.45,(92,166,1.5)),(o,(92,166,1.52)),(o+.5,(168,262,1.42)),(c['so'],(172,276,1.5))]);v,p=view(im,x+dx,y+dy,z)
        LB(v,t,a+.03,tb-.03,'WEEKS OF HORMONE','IN STORE',None,GO);LB(v,t,tb+.03,sh-.03,'CARBIMAZOLE','',None,TE);LB(v,t,sh+.02,o-.03,'CLOSES THE PIPE','',None,RD);LB(v,t,o+.03,c['so']-.03,'THE OLD STOCK','TRICKLES OUT',None,GO)
        H_(v,a+.45)
    elif t<c['dbl']:
        a=c['so'];im=hrt(t,ph(t),1.);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['dbl'],(150,290,1.3))]));LB(v,t,a+.03,c['dbl']-.03,'SO HIS HEART','STILL RACES',None,RD);H_(v,0)
    elif t<c['need']:
        a,n,e=c['dbl'],c['no'],c['empty'];im=fol(t,store(t),0,1.,7)
        for i,x in enumerate((48,96)):
            y=lp(-60,92-10*i*0,ss(t,a+.1+i*.22,a+.42+i*.22)**1.5)
            if i and t>a+.64:q=t-a-.64;y=92+0*q-26*abs(math.sin(q*7))*math.exp(-q*4)-14
            tabl(im,x-(6*i),y,.62,30*i+i*10*math.sin(t*3))
        v,p=view(im,*keys(t,[(a,(121,214,1.12)),(n,(119,212,1.14)),(e,(121,216,1.13)),(c['need'],(140,226,1.16))]));H_(v,0)
        if t<e+.55:b=card(v,t-a-.1,'DOUBLE','THE DOSE',250);cross(v,t-n,*b) if t>n else None
        LB(v,t,n+.03 if 0 else e+.1,c['need']-.03,"IT CAN'T EMPTY",'THE TANK',None,GO)
    elif t<c['stand']:
        a,b,d=c['need'],c['beta'],c['dont']
        if t<d:                                                        # two plain tablets, side by side
            im=CLO.copy();motes(im,t);tabl(im,92,206,1.12,-12+2*math.sin(t*2),False,9);u=ss(t,b-.35,b+.05);tabl(im,lp(360,208,u),206,1.12,lp(240,14,u),True,9)
            if t>b:
                for w_,cc in((13,INK),(7,(255,236,190))):
                    r=int(11*ss(t,b,b+.12));cv2.line(im,(150-r,206),(150+r,206),cc,w_);cv2.line(im,(150,206-r),(150,206+r),cc,w_)
            v,p=view(im,*keys(t,[(a,(130,240,1.2)),(b,(150,240,1.12)),(d,(150,236,1.2))]));LB(v,t,a+.03,b-.03,'WHAT HE NEEDS','TODAY',None,TE);LB(v,t,b+.03,d-.03,'A BETA BLOCKER','AS WELL',None,BL)
        else:                                                          # it goes straight past the gland
            im=neckin(t);u=(t-d)/(c['stand']-d);tabl(im,254+4*math.sin(u*5),lp(20,470,u),.55,u*260,True,7);v,p=view(im,*keys(t,[(d,(150,250,1.12)),(c['stand'],(150,262,1.18))]));LB(v,t,d+.03,c['stand']-.03,"DOESN'T TOUCH",'THE THYROID',None,GO)
        H_(v,0)
    elif t<c['asth']:
        a,b=c['stand'],c['block']
        if t<b:s=ss(t,a+.1,a+.45);im=hrt(t,ph(t),.6,s);dx,dy=shake(t-a-.42,6);x,y,z=keys(t,[(a,(150,240,1.12)),(b,(148,290,1.26))]);v,p=view(im,x+dx,y+dy,z);LB(v,t,a+.03,b-.02,'IT STANDS','AT THE HEART',None,BL)
        else:
            bk=ss(t,b+.05,b+.75);im=recep(t,ph(t),lp(0,1,bk));v,p=view(im,*keys(t,[(b,(150,262,1.12)),(c['asth'],(150,246,1.2))]));LB(v,t,b+.03,c['asth']-.03,'BLOCKS THE SIGNAL','TO RACE',None,BL)
        H_(v,0)
    elif t<c['time']:
        a,s=c['asth'],c['say']
        if t<s:im=air(t,.15+.75*ss(t,a,s));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(s,(150,240,1.32))]));LB(v,t,a+.03,s-.02,'HAS HE GOT','ASTHMA?',None,RD)
        else:im=man(t,'say' if int((t-s)*7)%2==0 and t<s+.8 else 'say2');v,p=view(im,*keys(t,[(s,(150,240,1.14)),(c['time'],(150,240,1.24))]));LB(v,t,s+.02,c['time']-.03,'HE MUST SAY SO','FIRST',None,RD)
    elif t<c['warn']:
        a,o,w=c['time'],c['one'],c['two'];wk=cy((a,.15),(o,1.),(w-.25,3.),(w+.1,3.),(w+1.35,7.999),(c['warn'],7.999));im=calendar(t,wk,lp(.93,.12,wk/8));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(o,(150,232,1.12)),(w,(150,226,1.12)),(c['warn'],(150,250,1.12))]))
        LB(v,t,a+.03,o-.03,'THE FIRST TABLET','NEEDS TIME',None,TE);LB(v,t,o+.03,w-.03,'1 TO 3 WEEKS','TO FEEL IT',None,(60,180,120));LB(v,t,w+.03,c['warn']-.03,'UP TO 2 MONTHS','FOR ALL OF IT',None,GO)
    elif t<c['bed']:
        a,f,o,s,n=c['warn'],c['fev'],c['sore'],c['stop'],c['cnt']
        if t<f:im=CLO.copy();motes(im,t);tabl(im,150,214,1.7,-10+3*math.sin(t*2),False,12);v,p=view(im,*keys(t,[(a,(150,240,1.3)),(f,(150,236,1.14))]));LB(v,t,a+.03,f-.03,'ONE WARNING:','CARBIMAZOLE',None,RD)
        elif t<s:im=warn(t,ss(t,f+.02,f+.5),ss(t,o,o+.18));v,p=view(im,150,250,lp(1.12,1.18,ss(t,f,s)));LB(v,t,f+.03,o-.03,'A FEVER?','',None,RD);LB(v,t,o+.03,s-.03,'OR SORE THROAT?','',None,RD)
        elif t<n:im=stopshot(t,ss(t,s+.05,s+.22));dx,dy=shake(t-s-.18,7);v,p=view(im,150+dx,250+dy,1.14);LB(v,t,s+.02,n-.02,'STOP IT','',None,RD)
        else:im=tubeshot(t,t-n);v,p=view(im,*keys(t,[(n,(150,236,1.12)),(c['bed'],(150,240,1.22))]));LB(v,t,n+.03,c['bed']-.03,'A BLOOD COUNT','THAT DAY',None,RD)
    elif t<LOOP:
        a,s,i,q=c['bed'],c['still'],c['isnt'],c['quiet']
        if t<i:im=table(t,0.,1,30*ss(t,a+.5,i),5);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(i,(166,290,1.24))]));LB(v,t,a+.03,s-.03,'BY BEDTIME','',None,BL,28);LB(v,t,s+.0,i-.03,'HIS HANDS','ARE STILL',None,TE,28)
        else:y=cy((i,236),(q-.05,240),(q+.65,770),(LOOP,770));im=tank(t,y,0,.18,.93,7,1);v,p=view(im,150,260,1.13);LB(v,t,i+.03,q-.03,"THE TANK","ISN'T EMPTY",None,BL);LB(v,t,q+.03,LOOP-.03,'JUST QUIETER','DOWNSTAIRS',None,TE,26)
    else:
        k=ss(t,LOOP,DUR);im=table(t,0.,0,12*(1-k),5);v,p=view(im,*keys(t,[(LOOP,(150,270,1.12)),(DUR,(170,300,1.22))]))
    return cuts(v,t,C,['din','fail','think','his','that','weeks','so','dbl','need','dont','stand','block','asth','say','time','warn','fev','stop','cnt','bed','isnt',LOOP])
if __name__=='__main__':main('rooftank',frame,DUR,sys.argv)
