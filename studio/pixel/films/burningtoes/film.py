"""The TB drug works, her toes burn: isoniazid locks vitamin B6 away and the longest nerve goes dark first."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/burningtoes']
from scen import *
C,DUR=cues('burningtoes',dict(why=('so why have',0,-.08),burn=('started to',0,-.05),preg=('shes pregnant',0,-.08),three=('shes three',0,-.08),miss=('and she hasnt',0,-.06),cough=('the cough',0,-.08),night=('but at night',0,-.08),like=('like hot',0,-.06),blame=('you could',0,-.10),look=('look at the',0,-.06),one=('one of her',0,-.10),iso=('isoniazid',0,-.04),kill=('its very',0,-.08),also=('but it also',0,-.08),grab=('grabs hold',0,-.02),lock=('and locks',0,.22),follow=('now follow',0,-.10),back=('from her back',0,-.04),down=('all the way',0,-.04),toe=('it needs',0,-.10),short=('and when it',0,-.06),long=('the longest',0,-.10),feet=('so it starts',0,-.06),many=('many people',0,-.02),some=('some dont',0,-.06),r0=('pregnancy',0,-.08),r1=('diabetes',0,-.05),r2=('hiv',0,-.05),r3=('kidney failure',0,-.05),r4=('alcohol',0,-.05),r5=('poor food',0,-.05),r6=('old age',0,-.05),they=('they should',0,-.10),day=('from day',0,-.05),now=('and now',0,-.08),quit=('she doesnt',0,-.06),x=('her tb treatment',0,.10),doc=('she tells',0,-.10),vit=('and the vitamin',0,-.08),four=('four drugs',0,-.03),small=('one small',0,-.10),toes=('for her toes',0,-.05)),tail=1.0)
c=C;LOOP=round(DUR-.55,3)
BK_=[(0,1.),(c['grab'],.95),(c['follow'],.62),(c['short'],.55),(c['long'],.38),(c['feet']+.4,.20),(c['many'],.20)]
LV=lambda t:float(np.interp(t,[a for a,_ in BK_],[b for _,b in BK_]))
def L_(v,t,a,b,s1,s2,ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
def hookpose(t):
    """pose, lift, heat, ripple"""
    lift=keys(t,[(0,(.115,0,1)),(.30,(0.,0,1)),(.40,(0,0,1)),(.60,(.120,0,1)),(1.05,(.105,0,1)),(1.30,(.055,0,1)),(1.45,(.120,0,1)),(9,(.115,0,1))])[0];p=keys(t,[(0,(0,0,1)),(.28,(5,0,1)),(.40,(6,0,1)),(.58,(10,0,1)),(1.0,(8,0,1)),(1.3,(4,0,1)),(1.45,(10,0,1)),(9,(9,0,1))])[0];h=ss(t,.28,.42)*(1-.25*ss(t,.8,1.2)+.25*ss(t,1.25,1.4));return p,lift,h,t-.32
def frame(t):
    t=float(t)
    if t<c['why'] or t>=LOOP:
        if t>=LOOP:u=ss(t,LOOP,DUR);p,l,h,r=lp(5,0,u),.115*u,0,None
        else:p,l,h,r=hookpose(t)
        sh=3*math.sin(t*58)*math.exp(-abs(t-.55)*4) if .4<t<LOOP else 0;im=feet(t,p,l,h,0,sh,r);dx,dy=shake(t-.32,4) if t<LOOP else (0,0)
        z=keys(t if t<LOOP else 0,[(0,(150,318,1.24)),(.32,(150,326,1.32)),(.6,(150,310,1.22)),(c['why'],(150,306,1.30))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2])
        if t<LOOP:LB(v,t,.06,c['why']-.04,'HER TB IS','GETTING BETTER',None,TEAL)
    elif t<c['preg']:
        a=c['why'];k=4*keys(t,[(a,(0,0,1)),(a+.22,(0,0,1)),(a+.42,(1,0,1)),(a+.9,(.8,0,1)),(c['burn']+.25,(.25,0,1)),(c['burn']+.42,(1,0,1)),(c['preg'],(.9,0,1))])[0];im=bedroom(t,k,.55+.45*ss(t,a,a+.4));v,q=view(im,*keys(t,[(a,(140,268,1.14)),(c['burn'],(134,268,1.15)),(c['preg'],(134,264,1.19))]))
        L_(v,t,'why','preg','SO WHY DO','HER FEET BURN?',None,RED,24)
    elif t<c['three']:
        a=c['preg'];v,q=view(bump_(t,0),*keys(t,[(a,(140,274,1.12)),(c['three'],(134,288,1.20))]));L_(v,t,'preg','three',"SHE'S PREGNANT",'',None,RED,400)
    elif t<c['cough']:
        a=c['three'];b=c['cough'];tt=[a+.12+i*(b-a-.9)/21 for i in range(21)];n=sum(t>=x for x in tt);im=blister(t,n,t-tt[n-1] if n else 9);v,q=view(im,*keys(t,[(a,(156,238,1.12)),(c['miss'],(156,244,1.12)),(b,(156,252,1.15))]));L_(v,t,'three','miss','THREE WEEKS IN','',None,GOLD);L_(v,t,'miss','cough','NOT ONE TABLET','MISSED',None,TEAL)
    elif t<c['night']:
        a=c['cough'];v,q=view(lungs(t,1-ss(t,a+.25,a+1.0)),*keys(t,[(a,(150,238,1.12)),(c['night'],(150,228,1.28))]));L_(v,t,'cough','night','THE COUGH','IS FADING',None,TEAL)
    elif t<c['blame']:
        a=c['night'];b=c['like'];tw=max(0,math.sin((t-a)*7.4));im=feet(t,5+3.4*tw*ss(t,a+.5,a+.8),.012*tw*0,lp(.35,1,ss(t,a+.1,a+.9)),ss(t,b-.15,b+.55),1.5*math.sin(t*41)*ss(t,a+.9,a+1.1),t-b if t>b else None);v,q=view(im,*keys(t,[(a,(150,290,1.14)),(b-.1,(150,322,1.32)),(b+.3,(150,308,1.20)),(c['blame'],(150,318,1.34))]));L_(v,t,'night','like','BUT AT NIGHT','HER TOES STING',None,RED);L_(v,t,'like','blame','LIKE HOT SAND','',None,(240,130,30))
        k=cl(1-(t-a)/.4)
        if k>0:v=u8(v*(1-.5*k))
    elif t<c['look']:
        a=c['blame'];v,q=view(face(t,1.,.8,0,(.004*math.sin(t*3),0)),*keys(t,[(a,(150,196,1.12)),(c['look'],(150,190,1.2))]));x=card(v,t-a-.05,'IS IT','THE TB?',300);cross(v,t-c['look']+.32,*x)
    elif t<c['one']:
        a=c['look'];u=cl((t-a-.05)/.24);im=TBL.copy();sq=2.4*math.exp(-max(0,t-a-.29)*8)*math.sin(max(0,t-a-.29)*40);tablet(im,150,232,1.35,(1-u*u)*230+max(0,sq*3));dust(im,t,16);dx,dy=shake(t-a-.29,4)
        if .29<t-a<.6:cv2.ellipse(im,(152,240),(int(70+(t-a-.29)*260),int(50+(t-a-.29)*180)),0,0,360,(255,230,190),2)
        v,q=view(im,*(lambda z:(z[0]+dx,z[1]+dy,z[2]))(keys(t,[(a,(150,236,1.12)),(c['one'],(150,232,1.45))])));L_(v,t,'look','one','LOOK AT','THE TABLET',None,GOLD)
    elif t<c['kill']:
        a=c['one'];v,q=view(dissolve(t,t-a),*keys(t,[(a,(150,232,1.45)),(c['iso'],(150,232,1.16)),(c['kill'],(150,236,1.10))]));L_(v,t,'one','iso','ONE OF','HER DRUGS',None,GOLD);L_(v,t,'iso','kill','ISONIAZID','',None,TEAL)
    elif t<c['also']:
        a=c['kill'];v,q=view(hunt(t,t-a,1),*keys(t,[(a,(150,232,1.32)),(a+.5,(150,240,1.12)),(c['also'],(150,250,1.18))]));L_(v,t,'kill','also','GREAT AT KILLING','THE TB GERM',None,TEAL)
    elif t<c['follow']:
        a=c['also'];g=c['grab'];l=c['lock'];v,q=view(grab(t,t-a,t-g,t-l),*keys(t,[(a,(150,240,1.12)),(g+.3,(150,238,1.42)),(l-.1,(150,240,1.3)),(l+.12,(150,232,1.62)),(c['follow'],(150,234,1.5))]));hud(v,t,a+.25,LV(t));L_(v,t,'also',l-.05,'BUT IT ALSO GRABS','VITAMIN B6',None,GOLD);L_(v,t,l-.02,'follow','AND LOCKS','IT AWAY',None,RED)
    elif t<c['toe']:
        a=c['follow'];b=c['back'];e=c['toe'];u=keys(t,[(a,(.02,0,1)),(b,(.05,0,1)),(c['down'],(.20,0,1)),(e-.35,(.985,0,1)),(e,(1.,0,1))])[0];im,(px,py)=ride(t,u);z=keys(t,[(a,(1.12,0,1)),(b+.3,(1.25,0,1)),(c['down']+.3,(1.12,0,1)),(e-.4,(1.2,0,1)),(e,(1.7,0,1))])[0];v,q=view(im,150+(px-150)*.6,250+(py-250)*.55,z);hud(v,t,0,LV(t))
        L_(v,t,'follow','back','FOLLOW','ONE NERVE',None,GOLD);L_(v,t,'back','down','FROM HER BACK','',None,GOLD);L_(v,t,'down','toe','ALL THE WAY','TO HER TOE',None,GOLD,84)
    elif t<c['long']:
        a=c['toe'];b=c['short'];s=ss(t,b,b+.7);lit=[1,1 if t<b+.95 else 0,1 if t<b+.45 else .5 if t<b+.75 else 0,1 if t<b+.15 else .5 if t<b+.4 else 0];v,q=view(fibre(t,1-.85*s,lit),*keys(t,[(a,(146,196,1.55)),(b-.1,(152,236,1.14)),(c['long'],(166,300,1.25))]));hud(v,t,0,LV(t));L_(v,t,'toe','short','IT NEEDS','THAT VITAMIN',None,GOLD);L_(v,t,'short','long','WHEN SUPPLIES','RUN SHORT',None,RED)
    elif t<c['many']:
        a=c['long'];b=c['feet'];o=keys(t,[(a,(1.02,0,1)),(a+.25,(1.0,0,1)),(b,(.80,0,1)),(c['many'],(.70,0,1))])[0];im=legs(t,o,.35*(1-ss(t,a,b)),ss(t,b-.1,b+.3));v,q=view(im,*keys(t,[(a,(150,262,1.10)),(a+.7,(150,262,1.12)),(b,(156,318,1.30)),(b+.5,(206,398,1.95)),(c['many'],(206,400,2.05))]));hud(v,t,0,LV(t));L_(v,t,'long','feet','LONGEST CABLES','SUFFER FIRST',None,RED,84);L_(v,t,'feet','many','SO IT STARTS','IN THE FEET',None,RED,84)
    elif t<c['r0']:
        a=c['many'];b=c['some'];k=ss(t,b-.02,b+.4);v,q=view(jars(t,k),*keys(t,[(a,(150,256,1.12)),(b,(150,256,1.16)),(b+.35,(150,262,1.5)),(c['r0'],(150,262,1.56))]));L_(v,t,'many','some','MANY HAVE','ENOUGH TO SPARE',None,TEAL);L_(v,t,'some','r0',"SOME DON'T",'',None,RED)
    elif t<c['they']:
        v=inside(t)[20:20+VH,15:15+VW].copy();T0=[c[f'r{i}'] for i in range(7)];risk(v,t,T0);N=['PREGNANCY','DIABETES','HIV','KIDNEY FAILURE','ALCOHOL','POOR FOOD','OLD AGE'];E_=T0[1:]+[c['they']]
        for i in range(7):L_(v,t,T0[i],E_[i],N[i],'',None,GOLD,384,.02)
    elif t<c['now']:
        a=c['they'];d=c['day'];im=TBL.copy();u=cl((t-a-.10)/.24);w=cl((t-a-.32)/.24);tablet(im,88,232,.82,(1-u*u)*240);tablet(im,218,236,.95,(1-w*w)*240,1.,'b6')
        if t>a+.56:
            glow(im,218,232,58,.55+.2*math.sin(t*6),(255,206,96),.35);k=ss(t,a+.6,a+.8);txt(im,(158,232),'+',VT(48),(255,244,220),'mm') if k>0 else 0
        dust(im,t,16);v,q=view(im,*keys(t,[(a,(152,240,1.12)),(d,(153,234,1.14)),(c['now'],(153,232,1.18))]));hud(v,t,a+.3,1.);L_(v,t,'they','day','B6 WITH','THE DRUG',None,GOLD);L_(v,t,'day','now','FROM DAY ONE','',None,TEAL);leaf(v,204,26,'1','DAY',t-d+.02,TEAL)
    elif t<c['doc']:
        a=c['now'];b=c['quit'];v,q=view(face(t,1.,.6*(1-ss(t,c['x'],c['x']+.3)),0,(0,0) if t<b else (.002,-.002)),*keys(t,[(a,(150,196,1.32)),(b,(150,192,1.16)),(c['doc'],(150,188,1.2))]));L_(v,t,'now','quit','AND NOW?','',None,RED)
        if t>b:x=card(v,t-b,'JUST STOP THE','TB TREATMENT?',300);cross(v,t-c['x'],*x)
    elif t<c['vit']:
        a=c['doc'];v,q=view(clinic(t,t-a),*keys(t,[(a,(150,240,1.11)),(c['vit'],(150,226,1.14))]));bubble(v,112,30,t-a-.18,t);L_(v,t,'doc','vit','SHE TELLS','HER DOCTOR',None,TEAL)
    elif t<c['four']:
        a=c['vit'];b=c['four'];f=ss(t,a+.05,b-.12);o=max(.10,f*1.04);im=legs(t,lp(.70,1.03,f) if False else max(.70*0+o,.02),1.,1-ss(t,b-.45,b-.1),o);v,q=view(im,*keys(t,[(a,(150,176,1.5)),(a+.25,(150,190,1.35)),(b-.1,(150,300,1.12)),(b,(150,310,1.14))]));hud(v,t,0,lp(.2,1,f));L_(v,t,'vit','four','THE VITAMIN','GOES BACK IN',None,TEAL)
    elif t<c['small']:
        a=c['four'];im=lungs(t,0)
        for i,(x,y) in enumerate(((58,128),(244,128),(58,352),(244,352))):
            q0=a+.05+i*.13;u=cl((t-q0)/.2)
            if u>0:X0,Y0=150+(x-150)*(2.2-1.2*u*u),240+(y-240)*(2.2-1.2*u*u);P_(im,PR['four'][i],X0,Y0+2*math.sin(t*4+i),1,None,1.05)
            if 0<t-q0-.2<.2:cv2.circle(im,(x,y),int(28+(t-q0-.2)*160),(255,240,200),2)
        v,q=view(im,*keys(t,[(a,(150,250,1.12)),(c['small'],(150,250,1.16))]));L_(v,t,'four','small','FOUR DRUGS','FOR HER LUNGS',None,TEAL)
    else:
        a=c['small'];u=cl((t-a-.05)/.3);im=feet(t,5+1.6*max(0,math.sin((t-c['toes'])*6)) if t>c['toes'] else 5,0,0,0,0,None,ss(t,c['toes'],c['toes']+.25))
        y=lp(60,232,1-(1-u)**2)+2*math.sin(t*4);k=1-ss(t,c['toes']+.05,c['toes']+.45)
        if u>0 and k>0:glow(im,150,y,60,.6*k,(255,214,110),.4);P_(im,PR['b6'],150,y,k,None,1.)
        if t>c['toes']:
            for i in range(24):
                a_,b_,c_,d_,e_,g_=RR[i];p=(t-c['toes'])*1.5-b_*.5
                if 0<p<1:s=1 if i%2 else -1;bead(im,lp(150,150+s*(26+a_*66),p),lp(232,370-10*d_,p),9)
        v,q=view(im,*keys(t,[(a,(150,276,1.12)),(c['toes'],(150,296,1.18)),(LOOP,(150,318,1.24))]));L_(v,t,'small',LOOP,'ONE SMALL VITAMIN','FOR HER TOES',None,GOLD)
    return cuts(v,t,C,['why','preg','three','cough','night','blame','one','follow','toe','long','many','r0','they','now','doc','vit','four','small'])
if __name__=='__main__':main('burningtoes',frame,DUR,sys.argv)
