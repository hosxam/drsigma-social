"""Two women wake with stiff hands. How long it lasts is the clue. Minutes of stiffness are the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/kettleclock']
from scen import *
C,DUR=cues('kettleclock',dict(two=('two women',0,0),so=('so why',0,-.08),seven=('seven o',0,-.08),neither=('neither of',0,-.06),first=('the first',0,-.10),cush=('the cushions',0,-.10),worn=('are worn',0,-.08),fills=('she fills',0,-.10),moves=('she moves',0,-.10),by=('and by',0,-.08),work=('they work',0,-.06),second=('the second',0,-.10),twenty=('twenty past',1,-.10),nothing=('nothing',0,-.06),half=('half past',0,-.08),still=('still cant',0,-.08),button=('button',0,-.04),go=('go into',0,-.10),lining=('the lining',0,-.10),thin=('be thin',0,.05),but=('but her',0,-.06),swollen=('its swollen',0,-.10),night=('and a',0,-.06),hard=('set it',0,-.04),creep=('and its',0,-.10),eat=('and eating',0,-.06),grow=('what it',0,-.08),dont=('so dont',0,-.10),just=('its just',0,-.05),looks=('this looks',0,-.08),ra=('rheumatoid',0,-.06),over=('over an',0,-.10),small=('small joints',0,-.06),both=('both hands',0,-.06),even=('even if',0,-.10),refer=('refer her',0,-.10),urg=('urgently',0,-.04),hh=('half an',0,-.10),wear=('thats more',0,-.06),over2=('over an',1,-.10),think=('think inflammation',0,-.06),good=('good morning',0,-.10),what=('what time',0,-.06)),tail=1.05)
c=C
def L_(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366,d=.05):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
IA=lambda t,ks:float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
def tries(t,a,lo=.05,hi=.52,d=.62):
    """push, stick, let go a little, push again"""
    q=max(0,(t-a)/d);u=q%1;return lp(hi-.12 if q>=1 else lo,hi,ss(u,0,.45))-(.12 if q>=0 else 0)*ss(u,.72,1.)*1. if q>0 else lo
def frame(t):
    t=float(t)
    if t<c['seven']:                                         # seven o'clock: both try, both stop halfway
        k=lp(.0,.52,ss(t,.10,.55)) if t<1.2 else tries(t,1.2,.40);tr=ss(t,.42,.6)*.9;m=419+(t>.08);rg=1. if .08<t<c['so']+.5 else 0
        v,p=view(split(t,k,k,m,m,rg,rg,tr,tr),*keys(t,[(0,(150,260,1.10)),(.12,(150,260,1.12)),(.6,(150,258,1.16)),(c['so'],(150,262,1.11)),(c['seven'],(150,262,1.17))]))
        L_(v,t,.05,'so','BOTH WAKE UP','WITH STIFF HANDS',None,GOLD);L_(v,t,'so','seven','WHY ASK WHEN','IT WEARS OFF?',None,GOLD)
    elif t<c['first']:
        a=c['seven'];b=c['neither'];k=.10 if t<b else tries(t,b,.10);tr=ss(t,b+.2,b+.4);rg=1. if t<b else 0
        v,p=view(split(t,k,k,420,420,rg,rg,tr,tr),*keys(t,[(a,(150,196,1.62)),(b-.15,(150,200,1.5)),(b+.2,(150,260,1.12)),(c['first'],(150,262,1.16))]));L_(v,t,'seven','neither',"7 O'CLOCK",'',None,GOLD,250);L_(v,t,'neither','first','NEITHER CAN','MAKE A FIST',None,RED)
    elif t<c['cush']:
        a=c['first'];v,p=view(face(t,'OA',.25+.12*math.sin(t*3),worry=.25,smile=.15,gaze=(.05,-.1)),*keys(t,[(a,(150,236,1.12)),(c['cush'],(150,216,1.24))]));L_(v,t,'first','cush','THE FIRST','IS 70',None,GOLD)
    elif t<c['fills']:                                       # into an end joint
        a=c['cush'];i=a+.62;J=HN['oaB']['jp'];x,y=J[3][2];im=big(t,'oa',None,0,40);y+=40
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.35,(150,236,1.2)),(i+.35,(x,y+16,2.5))]))
        if t<i+.1:
            for n_,f in enumerate((5,4,3,2)):halo(v,p(J[f][2][0],J[f][2][1]+40),t,1,14) if t>a+.08*n_+.08 else None
        if t>i:
            w=ss(t,c['worn']-.35,c['worn']+.45);v2,p2=view(joint('oa',w),*keys(t,[(i,(150,270,1.9)),(c['fills'],(150,272,1.45))]));iris(v,p(x,y) if t<i+.4 else (135,200),330*ss(t,i,i+.42),v2)
            for s_ in range(int(10*w)):q=(t*.9+s_*.13)%1;xx,yy=p2(110+80*RR[s_,0]+6*math.sin(t*3+s_),262+22*RR[s_,1]+10*q);cv2.circle(v,(int(xx),int(yy)),2,(196,226,230),-1)
            L_(v,t,'worn','fills','WORN','',p2(162,272),RED)
        L_(v,t,'cush','worn','THE CUSHIONS','IN HER JOINTS',None,GOLD)
    elif t<c['moves']:
        a=c['fills'];im=kettle(t,ss(t,a+.05,a+1.));aclock(im,238,120,lp(420,427,ss(t,a,c['moves'])),t) if False else None
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['moves'],(140,286,1.24))]));bar(v,t,a+.02,lp(0,7,cl((t-a)/(c['moves']-a))));L_(v,t,'fills','moves','SHE FILLS','THE KETTLE',None,GR)
    elif t<c['second']:                                      # they loosen while the kettle boils
        a=c['moves'];b=c['by'];w=c['work'];q=cl((t-a)/(w-a-.15));m=lp(427,440,q);am=lp(.40,.92,cl((t-a)/(b-a)));k=lp(.10,am,.5-.5*math.cos((t-a)*7.4)) if t<b else lp(.25,1.,ss(t,b+.2,w+.12)) if t<w+.75 else lp(1.,.0,ss(t,w+.75,w+1.0)) if t<w+1.05 else ss(t,w+1.05,w+1.35)
        im=kettle(t,0,False,open_=False,st=1.);im=u8(im*.72);aclock(im,150,250,m,t);pair(im,t,'oa',k,256,kr=k);v,p=view(im,*keys(t,[(a,(150,300,1.24)),(b,(150,292,1.14)),(w,(150,290,1.12)),(w+.2,(150,298,1.2)),(c['second'],(150,292,1.14))]));bar(v,t,0,m-420)
        if 0<t-w<.5:
            for s_ in(74,226):x,y=p(s_,342);cv2.circle(v,(x,y),int(26+110*(t-w)),(150,255,200),2)
        L_(v,t,'moves','by','SHE MOVES','HER HANDS',None,GR);L_(v,t,'by','second','BY 7:20' if t<w else 'THEY WORK','' if t<w else 'BY 7:20',None,GR)
    elif t<c['twenty']:
        a=c['second'];v,p=view(face(t,'RA',.40,trem=.6,worry=.75,gaze=(-.04,-.12)),*keys(t,[(a,(150,236,1.12)),(c['twenty'],(150,216,1.24))]));L_(v,t,'second','twenty','THE SECOND','IS 38',None,BLU)
    elif t<c['half']:
        a=c['twenty'];n_=c['nothing'];k=tries(t,a+.12,.12,.52,.70);v,p=view(bed(t,'ra',k,440,trem=.9),*keys(t,[(a,(150,262,1.12)),(n_,(150,260,1.16)),(c['half'],(150,256,1.24))]));bar(v,t,a,20);L_(v,t,'twenty','nothing','7:20','',None,BLU);L_(v,t,'nothing','half','NOTHING','',None,RED)
    elif t<c['go']:
        a=c['half'];s_=c['button']-.34;q=ss(t,a+.25,s_-.1);sl=cl((t-s_)/.42);m=lp(440,510,ss(t,a,a+.75));im=cardigan(t,q,sl);v,p=view(im,*keys(t,[(a,(150,270,1.12)),(s_,(158,270,1.42)),(s_+.35,(152,290,1.26))]));bar(v,t,0,m-420);dclock(v,46,112,m,t)
        L_(v,t,'half','still','HALF PAST 8','',None,RED);L_(v,t,'still','go',"STILL CAN'T",'CLOSE A BUTTON',None,RED)
    elif t<c['but']:                                         # into the knuckle, the healthy lining first
        a=c['go'];i=a+.55;l=c['thin'];J=HN['raB']['jp'];x,y=J[2][0];x-=13;y+=34
        if t<l:
            v,p=view(big(t,'ra',None,0,40),*keys(t,[(a,(150,250,1.14)),(i+.35,(x,y,2.7))]))
            if t<i+.12:halo(v,p(x,y),t,1,22)
            if t>i:v2,p2=view(joint('sw',0.),*keys(t,[(i,(150,280,1.7)),(c['lining'],(150,280,1.3)),(l,(92,300,2.4))]));iris(v,p(x,y) if t<i+.4 else (135,200),340*ss(t,i,i+.42),v2);L_(v,t,'lining','thin','THE LINING','OF THE JOINT',p2(72,300),GOLD) if t>i+.3 else None
            L_(v,t,'go','lining','GO INTO','HER KNUCKLE',None,BLU)
        else:v,p=view(lining(t,0.),*keys(t,[(l,(150,270,1.7)),(c['but'],(150,262,1.2))]));L_(v,t,'thin','but','SHOULD BE THIN','AS TISSUE PAPER',p(150,264) if t>l+.35 else None,GR,300)
    elif t<c['swollen']:
        a=c['but'];q=cl((t-a)/(c['swollen']-a));v,p=view(lining(t,ss(q,.35,1.)*.82,ss(q,0,.95)),*keys(t,[(a,(150,300,1.3)),(a+.7,(150,280,1.14)),(c['swollen'],(150,250,1.18))]));L_(v,t,'but','swollen','HER OWN IMMUNE','SYSTEM ATTACKS',None,RED,30)
    elif t<c['creep']:                                       # swollen, then a night of lying still
        a=c['swollen'];b=c['night'];h=c['hard']
        if t<b:im=joint('sw',ss(t,a+.05,a+.55));v,p=view(im,*keys(t,[(a,(150,290,1.5)),(b,(150,290,1.18))]));L_(v,t,'swollen','night','SWOLLEN','',p(66,300) if t>a+.3 else None,RED)
        else:
            q=ss(t,h-.45,h+.35);im=JT['hd'][int(round(q*3))].copy() if q>.1 else JT['sw'][-1].copy();j=t-h-.15;dx,dy=shake(j,3) if j>0 else (0,0);nk=ss(t,b,b+.25);im=u8(im*(1-nk*np.array([.52,.44,.18])))
            v,p=view(im,152+dx,288+dy,1.16+.05*ss(t,b,c['creep']));mx,my=int(lp(40,216,ss(t,b,c['creep']))),int(96-34*math.sin(3.1416*ss(t,b,c['creep'])));cv2.circle(v,(mx,my),17,(20,20,44),-1);cv2.circle(v,(mx,my),15,(248,240,206),-1);cv2.circle(v,(mx+7,my-4),12,(56,54,92),-1)
            for s_ in range(26):
                if math.sin(t*4+s_*2)>-.3:x,y=int(RR[s_,0]*VW),int(RR[s_,1]*130+16);v[y,x]=(250,246,226)
            L_(v,t,'night','hard','A NIGHT OF','LYING STILL',None,BLU);L_(v,t,'hard','creep','SETS IT HARD','',None,RED)
    elif t<c['dont']:                                        # it eats the bone
        a=c['creep'];e=c['eat'];g=c['grow'];q=IA(t,[(a,0),(e,.42),(g-.05,1.)]);im=joint('cr',q).copy()
        if t>e-.1:
            for s_ in range(22):
                u_=(t*.9+RR[s_,0])%1;sd=1 if s_%3==0 else -1;x=150+sd*(58+34*u_*RR[s_,1]);y=330+10*(RR[s_,2]-.5)*2-26*u_*(RR[s_,3]-.3)
                if t<g+.2:cv2.circle(im,(int(x),int(y)),2,(250,232,186),-1);im[int(y)-1,int(x)-1]=(255,255,244)
        if t>g:
            k=int(t*9);A=[(int(150+64*math.cos(z)),int(336+64*math.sin(z))) for z in np.radians(np.arange(158,212,3))];
            for n_,(q0,q1) in enumerate(zip(A,A[1:])):
                if (n_+k//2)%3:cv2.line(im,q0,q1,(255,250,200),2)
        dx,dy=(.8*math.sin(t*33),.6*math.cos(t*29)) if e<t<g else (0,0);z=keys(t,[(a,(130,300,1.35)),(e,(104,318,1.9)),(g,(98,324,2.1)),(g+.5,(98,326,2.7)),(c['dont'],(100,326,2.9))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        L_(v,t,'creep','eat','IT CREEPS','OVER THE BONE',None,RED);L_(v,t,'eat','grow','AND EATS IT','',None,RED);L_(v,t,'grow','dont','WHAT IT EATS',"WON'T GROW BACK",p(88,334) if t>g+.3 else None,RED)
    elif t<c['over']:
        a=c['dont'];l=c['looks'];v,p=view(face(t,'RA',.36,trem=.5,worry=.6 if t<l else .35,gaze=(.0,-.02) if t<l else (.08,-.2)),*keys(t,[(a,(150,232,1.14)),(l,(150,226,1.2)),(l+.01,(150,240,1.12)),(c['over'],(150,214,1.22))]))
        if t<l:x=card(v,t-c['just']+.30,"IT'S JUST",'YOUR AGE',300);cross(v,t-c['just']-.28,*x)
        L_(v,t,'looks','over','LIKELY RHEUMATOID','ARTHRITIS',None,RED,366)
    elif t<c['even']:
        a=c['over'];s_=c['small'];b=c['both'];K=.30;v,p=view(bed(t,'ra',K,510,trem=.4,clk=not(s_-.05<t<b)),*keys(t,[(a,(150,262,1.12)),(s_,(100,290,1.6)),(b-.05,(100,292,1.68)),(b+.2,(150,262,1.12)),(c['even'],(150,262,1.17))]));bar(v,t,0,lp(20,90,ss(t,a,a+.5)))
        if t>s_:
            for sd in('LR' if t>b else 'L'):
                for n_,f in enumerate((2,3,4,5)):
                    if t>(b if sd=='R' else s_)+.06*n_:
                        for j in(0,1):halo(v,p(*pix('ra',sd,K,f,j,222)),t+n_*.2+j,1,8 if t<b else 5)
        L_(v,t,'over','small','OVER AN HOUR','',None,RED);L_(v,t,'small','both','SMALL JOINTS','',None,RED);L_(v,t,'both','even','BOTH HANDS','',None,RED)
    elif t<c['refer']+.42:
        a=c['even'];im=big(t,'ra',None,0,70);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['refer'],(150,250,1.18))]));v=u8(v*.55);G2=(16,128,96);paper(v,t,a,'BLOOD TESTS',[('RF','NEGATIVE',G2,a+.35),('ANTI-CCP','NEGATIVE',G2,a+.55),('MARKERS','NORMAL',G2,a+.75)],y=58,x=16,w=238);x=card(v,t-a-1.02,'NORMAL BLOODS?',"DON'T REFER",290) if t>a+1.02 else None
        if x:cross(v,t-c['refer']+.05,*x)
        L_(v,t,'even',a+1.0,'EVEN IF BLOODS','ARE NORMAL',None,GOLD)
    elif t<c['hh']:
        a=c['refer']+.42;v,p=view(big(t,'ra',None,0,70),*keys(t,[(a,(150,262,1.18)),(c['hh'],(150,256,1.12))]));v=u8(v*.62);R2=(60,50,76);paper(v,t,a-.3,'REFERRAL',[('SMALL JOINTS','',R2,0),('BOTH HANDS','',R2,0),('STIFF 90 MIN','',R2,0)],acc=(190,46,62),y=56,h=248);stamp(v,t-c['urg']-.12,'URGENT',136,258);L_(v,t,a,'hh','REFER HER','URGENTLY',None,RED)
    elif t<c['good']:                                        # the rule: one clock, two answers
        a=c['hh'];o=c['over2'];u_=ss(t,o,o+.25);k=IA(t,[(a,.35),(a+.9,1.),(o-.3,1.),(o+.2,.2),(c['good'],.0)]);kb=.35 if t<o else tries(t,o+.1,.35);mb=lp(30,90,ss(t,o+.1,o+.9))
        v,p=view(split(t,k,kb,440 if t>a+.7 else lp(420,440,ss(t,a,a+.7)),lp(440,510,ss(t,o,o+.8)),0,0,0,.9 if t>o else 0,(u_,1-u_)),*keys(t,[(a,(150,250,1.12)),(o,(150,246,1.18)),(o+.3,(150,268,1.12)),(c['good'],(150,270,1.17))]));bar(v,t,0,lp(0,20,ss(t,a,a+.7)) if t<o else lp(20,90,ss(t,o+.05,o+.8)));L_(v,t,'hh','wear','HALF AN HOUR','OR LESS?',None,GR);L_(v,t,'wear','over2','MORE LIKE WEAR','',None,GR);L_(v,t,'over2','think','OVER AN HOUR?','',None,RED);L_(v,t,'think','good','THINK','INFLAMMATION',None,RED)
    else:                                                    # next morning
        a=c['good'];w=c['what'];k=IA(t,[(a,.45),(w+.4,.40),(DUR-.25,.0),(DUR,.0)]);rg=1. if t<w else 0
        v,p=view(split(t,k,k,420 if t<DUR-.3 else 419,420 if t<DUR-.3 else 419,rg,rg,.3*(k>.2),.3*(k>.2)),*keys(t,[(a,(150,196,1.5)),(a+.5,(150,240,1.2)),(w,(150,260,1.12)),(DUR-.1,(150,260,1.10))]));L_(v,t,'good','what','GOOD MORNING','',None,GOLD);L_(v,t,'what',DUR-.12,'WHEN DID YOUR','HANDS WAKE UP?',None,GOLD)
    return cuts(v,t,C,['seven','first','cush','fills','moves','second','twenty','half','go','thin','swollen','creep','dont','over','even','hh','good'])
if __name__=='__main__':main('kettleclock',frame,DUR,sys.argv)
