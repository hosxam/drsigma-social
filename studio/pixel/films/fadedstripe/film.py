"""His hand shakes in his lap and stops when he reaches: the stripe that fades, and why you watch it tap."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/fadedstripe']
from scen import *
C,DUR=cues('fadedstripe',dict(reach=('he reaches',0,-.05),stops=('and it',0,.10),back=('isnt that',0,-.06),go=('go down',0,-.10),should=('there should',0,-.10),dark=('dark stripe',0,-.05),each=('on each',0,-.05),cells=('the cells',0,-.10),make=('make dopamine',0,-.05),hold=('hold a',0,-.05),him=('in him',0,-.10),strp=('the stripe',0,-.04),pale=('gone pale',0,-.05),dying=('those cells',0,-.10),wo=('without dopamine',0,-.10),slow=('movement gets',0,-.08),circ=('and the circuits',0,-.08),slip=('slip into',0,-.02),five=('about five',0,-.10),thumb=('the thumb',0,-.10),then=('then he',0,-.08),real=('a real',0,-.05),fades=('and the beat',0,-.05),but=('but dont',0,.05),plenty=('plenty of',0,-.06),arent=('arent parkinsons',0,-.05),cup=('if a',0,-.10),hcup=('while its',0,-.05),think=('think of',0,-.08),ask=('ask him',0,-.10),big=('big and',0,-.06),watch=('watch the taps',0,-.08),slower=('get slower',0,.05),small=('and smaller',0,.02),wri=('his writing',0,-.10),that=('that slowness',0,-.10),no=('no slowness',0,-.10),dont=('then dont',0,-.06),some=('some patients',0,-.10),lapc=('so dont watch',0,-.10),tapc=('watch it',0,-.10)),tail=1.25)
c=C;END=DUR-.78                                  # the hand is back in the lap: joins the first frame
DP=[(0,1.),(c['him'],1.),(c['pale']+.5,.62),(c['dying'],.55),(c['wo'],.30),(c['slow'],.22),(99,.18)]
dopl=lambda t:float(np.interp(t,[a for a,_ in DP],[b for _,b in DP]))
def L_(v,t,a,b,s1,s2='',ptr=None,acc=TE,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
# his taps: big and fast, then each one slower and smaller
_n0=c['big']-.02
def _his():
    L=[(c['ask']+.72,.52,.9)];t=_n0;i=0
    while t<c['no']+.2:
        k=ss(t,c['watch']-.1,c['small']+.5);L.append((t,lp(.27,.60,k),lp(1.,.16,k)));t+=L[-1][1]
    return L
HIS=_his();OK=[(c['no']-.4+i*.27,.27,1.) for i in range(14)]
LAST=[(c['tapc']+.12,.30,.62),(c['tapc']+.42,.34,.40),(c['tapc']+.76,.40,.24)]
HS=[(c['wo'],.9,1.)]
def split(a,b,y):
    v=b.copy();v[:y]=a[:y];v[y-1:y+2]=(214,176,96);return v
def frame(t):
    t=float(t)
    if t<c['go'] or t>=END:
        T=t if t<c['go'] else t-DUR
        if T<c['reach']:q=0.
        elif T<c['stops']:q=lp(0,1,cl((T-c['reach'])/.62)) if T<c['reach']+.62 else 1+cl((T-c['reach']-.70)/.55)
        else:q=1+cl((T-c['reach']-.70)/.55)
        z=keys(T,[(-.8,(172,262,1.36)),(0,(168,268,1.42)),(.45,(158,280,1.62)),(c['reach'],(152,272,1.52)),(c['reach']+.62,(128,240,1.36)),(c['stops']+.3,(158,226,1.30)),(c['back'],(160,218,1.40)),(c['go'],(160,214,1.58))]);v,p=view(lap(t,q),*z)
        if t<c['go']:
            L_(v,t,.05,'reach','HIS HAND SHAKES','IN HIS LAP',None,RED,30);L_(v,t,c['reach']+.08,'stops','HE REACHES','FOR HIS TEA',None,AM);L_(v,t,'stops','back','AND IT STOPS','',None,TE);L_(v,t,'back','go',"ISN'T THAT",'BACKWARDS?',None,RED)
    elif t<c['should']:
        a=c['go'];q=cl((t-a-.22)/1.25);mx,my=MBP;v,p=view(descend(t,q),*keys(t,[(a,(150,240,1.12)),(a+1.35,(150,262,1.24)),(c['should'],(mx,my,3.6))]));L_(v,t,'go','should','GO DOWN','INTO THE BRAIN',None,AM)
    elif t<c['cells']:
        a=c['should'];l=SNC['l'];r=SNC['r'];v,p=view(stripe(t,1,1,ss(t,c['dark'],c['dark']+.2)*(1 if t<c['each']+.5 else 1)),*keys(t,[(a,(150,250,1.14)),(c['dark'],(150,262,1.22)),(c['each'],(150,276,1.40)),(c['cells']-.15,(150,278,1.44)),(c['cells'],(l[0],l[1],4.2))]))
        L_(v,t,'should','each','THERE SHOULD BE','A DARK STRIPE',p(*l) if t>c['dark'] else None,AM);L_(v,t,'each','cells','ONE ON','EACH SIDE',None,AM)
    elif t<c['him']:
        a=c['cells'];v,p=view(cells(t,0),*keys(t,[(a,(150,250,1.12)),(c['hold'],(140,236,1.30)),(c['him'],(118,196,2.3))]));L_(v,t,'cells','hold','THESE CELLS','MAKE DOPAMINE',None,AM);L_(v,t,'hold','him','THEY HOLD','BLACK PIGMENT',p(112,196) if t>c['hold']+.4 else None,RED)
    elif t<c['dying']:
        a=c['him'];k=ss(t,c['him']+.35,c['pale']+.45);v,p=view(stripe(t,lp(1,.34,k),lp(1,.09,k)),*keys(t,[(a,(150,250,1.16)),(c['pale'],(150,272,1.36)),(c['dying'],(SNC['r'][0]-16,SNC['r'][1],1.9))]));gauge(v,t,a+.05,dopl(t));L_(v,t,'him','strp','IN HIM','',None,RED);L_(v,t,'strp','dying','THE STRIPE','HAS GONE PALE',None,RED)
    elif t<c['wo']:
        a=c['dying'];v,p=view(cells(t,.10+.88*ss(t,a-.1,c['wo']+.1)),*keys(t,[(a,(140,220,1.36)),(c['wo'],(150,254,1.14))]));gauge(v,t,0,dopl(t));L_(v,t,'dying','wo','THOSE CELLS','ARE DYING',None,RED)
    elif t<c['slow']:
        a=c['wo'];v,p=view(inside(t,.20),*keys(t,[(a,(152,250,1.24)),(c['slow'],(152,272,2.1))]));gauge(v,t,0,dopl(t));L_(v,t,'wo','slow','WITHOUT','DOPAMINE',None,RED)
    elif t<c['circ']:
        a=c['slow'];im,d,_=tapv(t,[(a-.35,2.2,.85)]);v,p=view(im,*keys(t,[(a,(158,220,1.16)),(c['circ'],(162,190,1.34))]));gauge(v,t,0,dopl(t));L_(v,t,'slow','circ','MOVEMENT','GETS SLOW',None,RED)
    elif t<c['five']:
        a=c['circ'];b=ss(t,c['slip'],c['slip']+.55);v,p=view(inside(t,.18,ss(t,a+.05,a+.75),b),*keys(t,[(a,(170,250,1.5)),(c['slip'],(196,226,1.42)),(c['five'],(196,230,1.56))]));trace(v,t,300,44,lambda z:ss(z,c['slip'],c['slip']+.6));gauge(v,t,0,dopl(t));L_(v,t,'circ','slip','CIRCUITS SHOULD','BE QUIET AT REST',None,TE);L_(v,t,'slip','five','THEY SLIP','INTO A BEAT',None,RED)
    elif t<c['thumb']:
        a=c['five'];A,_=view(inside(t,.18,1,1),*keys(t,[(a,(196,318,1.5)),(c['thumb'],(196,314,1.6))]));Bv,_=view(lap(t,0),*keys(t,[(a,(150,268,1.4)),(c['thumb'],(150,276,1.5))]));v=split(A,Bv,212);trace(v,t,192,40,lambda z:1.);n=max(0,int((t-a)*5))%5+1;x0,y0=12,24;v[y0+3:y0+37,x0+3:x0+139]=(5,5,12);v[y0-2:y0+36,x0-2:x0+138]=(214,176,96);v[y0:y0+34,x0:x0+136]=(12,14,34)
        for i in range(5):on=i<n;cv2.circle(v,(x0+22+i*23,y0+17),8,(120,30,30) if on else (38,40,66),-1);cv2.circle(v,(x0+22+i*23,y0+17),6,(255,110,84) if on else (28,30,52),-1)
        L_(v,t,'five','thumb','ABOUT 5 TIMES','A SECOND',None,RED)
    elif t<c['then']:
        a=c['thumb'];v,p=view(lap(t,0),*keys(t,[(a,(150,290,1.9)),(c['then'],(148,318,2.7))]));L_(v,t,'thumb','then','THE THUMB ROLLS','ON THE FINGER',None,RED,30)
    elif t<c['but']:
        a=c['then'];q=cl((t-a-.12)/.62) if t<a+.74 else 1+cl((t-a-.82)/.6);R_=ss(t,c['then']+.12,c['real']+.35);fd=lambda z:1-ss(z,c['then']+.3,c['fades']+.45)
        A,_=view(inside(t,.18,1,1,R_),*keys(t,[(a,(196,318,1.5)),(c['but'],(192,300,1.3))]));Bv,_=view(lap(t,q),*keys(t,[(a,(150,214,1.45)),(a+.74,(132,186,1.3)),(c['but'],(150,172,1.34))]));v=split(A,Bv,212);trace(v,t,192,40,fd);L_(v,t,'then','real','THEN HE REACHES','',None,AM);L_(v,t,'real','fades','A REAL','MOVEMENT',None,AM);L_(v,t,'fades','but','THE BEAT','FADES',None,TE)
    elif t<c['cup']:
        a=c['but'];v,p=view(lap(t,0),*keys(t,[(a,(168,256,1.30)),(c['cup'],(164,288,1.42))]));L_(v,t,'but','plenty',"DON'T STOP AT",'THE SHAKING',None,RED,30)
        if t>c['plenty']:x=card(v,t-c['plenty'],'ALL TREMORS ARE',"PARKINSON'S",60);cross(v,t-c['arent']-.12,*x);L_(v,t,c['arent'],'cup',"PLENTY AREN'T",'',None,TE,396)
    elif t<c['think']:
        a=c['cup'];v,p=view(hercup(t),*keys(t,[(a,(150,232,1.20)),(c['think'],(164,236,1.48))]));L_(v,t,'cup','hcup','A HAND THAT','SHAKES WHILE',None,AM);L_(v,t,'hcup','think','HOLDING','THE CUP',None,AM)
    elif t<c['ask']:
        a=c['think'];A,_=view(face(t,.40,(-.05,-.42)),*keys(t,[(a,(150,262,1.14)),(c['ask'],(150,266,1.22))]));Bv,_=view(hercup(t),*keys(t,[(a,(130,186,1.32)),(c['ask'],(128,186,1.38))]));v=split(A,Bv,226);L_(v,t,'think','ask','THINK OF','SOMETHING ELSE',None,TE)
    elif t<c['wri']:
        a=c['ask'];im,d,(ox,oy)=tapv(t,HIS,'tap',ss(t,a,a+.5));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['big'],(156,232,1.20)),(c['watch'],(160,226,1.26)),(c['wri'],(164,196,1.52))]))
        if t>c['big']:arcs(v,t,HIS,24,70,t0=_n0,col=(255,206,80) if t<c['slower'] else (255,120,90))
        L_(v,t,'ask','big','ASK HIM TO TAP','FINGER AND THUMB',None,AM);L_(v,t,'big','watch','BIG AND FAST','',None,TE);L_(v,t,'watch','slower','WATCH THE TAPS','',None,AM);L_(v,t,'slower','small','SLOWER','',None,RED);L_(v,t,'small','wri','AND SMALLER','',None,RED)
    elif t<c['that']:
        a=c['wri'];q=lp(.03,.60,cl((t-a)/(c['that']-a)));v,p=view(writing(t,q),*keys(t,[(a,(140,244,1.14)),(c['that'],(146,252,1.22))]));L_(v,t,'wri','that','HIS WRITING','SHRINKS TOO',None,RED,384)
    elif t<c['no']:
        a=c['that'];im,d,_=tapv(t,HIS);v,p=view(im,*keys(t,[(a,(160,216,1.24)),(c['no'],(166,176,1.72))]));arcs(v,t,HIS,24,70,win=3.4,t0=_n0,col=(255,120,90));L_(v,t,'that','no','THAT SLOWNESS','IS THE DISEASE',None,RED)
    elif t<c['some']:
        a=c['no'];im,d,_=tapv(t,OK,'tapo');v,p=view(im,*keys(t,[(a,(156,224,1.16)),(c['some'],(160,206,1.28))]));arcs(v,t,OK,24,70,win=2.4,t0=OK[0][0],col=(90,226,190));L_(v,t,'no','dont','NO SLOWNESS?','',None,TE)
        if t>c['dont']:x=card(v,t-c['dont'],"CALL IT","PARKINSON'S?",318);cross(v,t-c['dont']-.62,*x)
    elif t<c['lapc']:
        a=c['some'];v,p=view(still(t),*keys(t,[(a,(160,256,1.24)),(c['lapc'],(152,276,1.56))]));L_(v,t,'some','lapc','SOME PATIENTS','NEVER SHAKE',None,AM,30)
    elif t<c['tapc']:
        a=c['lapc'];im=lap(t,0);k=ss(t,a+.25,c['tapc']-.3);g=(im@LG)[...,None];im=u8(im*(1-.75*k)+g*np.array([.62,.66,.90])*.62*k);v,p=view(im,*keys(t,[(a,(150,276,1.5)),(c['tapc'],(160,256,1.24))]));L_(v,t,'lapc','tapc',"DON'T WATCH THE",'HAND IN HIS LAP',None,RED,30)
    else:
        a=c['tapc'];im,d,_=tapv(t,LAST);v,p=view(im,*keys(t,[(a,(160,216,1.24)),(END,(164,180,1.6))]));arcs(v,t,LAST,24,70,win=1.6,t0=a,col=(255,206,80));L_(v,t,'tapc',END,'WATCH IT TAP','',None,TE)
    return cuts(v,t,C,CUTS)
CUTS=['go','should','cells','him','dying','wo','slow','circ','five','thumb','then','but','cup','think','ask','wri','that','no','some','lapc','tapc',END]
if __name__=='__main__':main('fadedstripe',frame,DUR,sys.argv)
