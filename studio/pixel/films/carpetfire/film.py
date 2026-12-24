"""A small pink patch, a huge pain: the fire is on the sheet under the fat. Night ward, ember light."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/carpetfire']
from scen import *
from sec import X0,FY as FY_,SY as SY_
C,DUR=cues('carpetfire',dict(hard=('youd hardly',0,-.08),why=('so why',0,-.08),peel=('peel back',0,-.08),skin=('skin',0,-.04),fat=('fat',0,-.04),und=('and under',0,-.04),thin=('a thin',0,-.06),wrap=('wrapped',0,-.04),mus=('the muscle',0,-.04),sheet=('that sheet',0,-.08),fire=('the fire',0,-.06),bac=('bacteria',0,-.05),race=('racing',0,-.10),like=('like flames',0,-.08),top=('from the',0,-.08),fine=('looks fine',0,-.04),but=('but underneath',0,-.08),ves=('little vessels',0,-.06),clot=('clotting',0,-.04),nob=('no blood',0,-.05),die=('so the',0,-.06),nrv=('and the',0,-.06),match=('thats why',0,-.08),last=('the skin',1,-.08),know=('to know',0,0.),says=('someone says',0,-.08),card=('its a',1,-.05),abx=('give antibiotics',0,-.04),look=('look again',0,-.05),morn=('by morning',0,-.08),bl=('blisters',0,-.10),gas=('gas under',0,-.08),blk=('black patches',0,-.08),call=('call the',0,-.08),notaf=('not after',0,-.08),fluid=('fluids',0,-.06),strong=('strong antibiotics',0,-.04),way=('on the',0,-.05),out=('the dead',0,-.08),come=('come out',0,-.05),warn=('one warning',0,-.08),dia=('if diabetes',0,-.08),numb=('numbed',0,-.05),may=('he may',0,-.08),small=('small patch',0,-.08),huge=('huge pain',0,-.08),bel=('believe the',0,-.08)),tail=1.0)
c=C;ORG=(236,120,30);PNK=(236,84,110);YL=(214,160,20);LOOP=round(DUR-.42,3)
PA=PX(LEGS['A'][0]);PB=PX(LEGS['B'][0])
def L_(v,t,a,b,s1,s2='',ptr=None,acc=ORG,y=366,d=.04):LB(v,t,c[a]+.02 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
BLW=lambda t:float(np.interp(t,[c['fire'],c['race'],c['like'],c['but'],c['die'],c['match'],c['morn'],c['gas'],c['call'],c['out'],c['come'],c['come']+.5],[.5,1.2,3.,3.4,5.,6.,7.,9.,9.6,9.8,9.4,1.5]))/10
def jk(t):
    """how high the knee is: still, touched, yanked, trembling, slowly down"""
    q=t-.27
    if q<0:return 0.
    if q<.13:return 1.15*q/.13
    return max(0,(1-ss(q,.75,1.75))*(1+.16*math.sin(q*34)*math.exp(-q*2.2)))
TIP=lambda o:PX(o)
def legview(t,im,z=1.12,cx=150,cy=250,q=None,a=6):
    dx,dy=shake(q,a) if q is not None else (0,0);return view(im,cx+dx,cy+dy,z)
def hover(im,o,t,h,g=GP,rot=33):
    x,y=PA if o is None else PX(o);hand(im,g,x+h*.62,y+h*.78+1.2*math.sin(t*2.4),rot,.80,sh=(int(5+h*.35),int(7+h*.5)))
def sect(t,cx,cy,z,**k):v,p=view2(S_.scene(t,**k),cx,cy,z);return v,p
fronts=lambda t:(float(np.interp(t,[c['fire']+.05,c['bac'],c['race'],c['like']+.05,c['but'],c['die'],c['match'],c['gas'],c['call']],[279,262,236,96,88,66,40,22,14])),float(np.interp(t,[c['fire']+.05,c['bac'],c['race'],c['like']+.05,c['but'],c['die'],c['match'],c['gas'],c['call']],[281,300,330,476,486,500,524,540,548])))
def clots(t):
    def f(x):return ss(t,c['clot']-.25+abs(x-292)/260.,c['clot']+.45+abs(x-292)/260.)
    return f
def SCR(t,t0):i=int((t-t0)*7.5);return (1,2,3,2)[i%4]
def split(t,top,bot,y=232):
    v=top.copy();j=(y+5*np.sin(np.arange(VW)/21.)+3*np.sin(np.arange(VW)/8.)).astype(int);m=np.arange(VH)[:,None]>j[None];v[m]=bot[m];e=np.abs(np.arange(VH)[:,None]-j[None]);v[e<=3]=INK;v[e<=1]=(255,170,70);return v
def morning(t):return ss(t,c['morn']-.5,c['morn']+.2)
def frame(t):
    t=float(t)
    if t<c['why']:
        if .98<=t<c['hard']:
            i=2+int((t-.98)*8)%2 if t<1.75 else 1;im,o=ward(t,'w',i);v,p=view(im,*[a+b for a,b in zip(keys(t,[(.98,(184,250,1.24)),(c['hard'],(186,250,1.4))]),(1.2*math.sin(t*46)*(1-ss(t,1.3,1.8)),0,0))]);x,y=p(*o['mouth'])
            if t<1.85:shout(v,x,y-8,t)
        else:
            k=jk(t) if t<.98 else 0.;im,o=leg(t,k);d=PX(o);h=float(np.interp(t,[0,.24,.30,.55,.98],[26,0,2,60,80])) if t<.98 else 90+60*ss(t,c['hard'],c['hard']+.5)
            hover(im,LEGS['A'][0] if t>=.98 else o if t<.31 else LEGS['A'][0],t,h)
            q=t-.27
            if 0<=q<.4:
                x,y=d
                for i in range(9):a=i*2*math.pi/9+.3;r0,r1=16+110*q,26+150*q;cv2.line(im,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))),(255,232,110),2)
            z=keys(t,[(0,(168,235,1.22)),(.98,(160,240,1.14)),(c['hard'],(PA[0],PA[1]+46,1.5)),(c['why'],(PA[0],PA[1]+30,2.1))]);v,p=legview(t,im,z[2],z[0],z[1],t-.27 if t<.98 else None,7)
        hud(v,t,.12,1. if t>.3 else .1,on=ss(t,-.2,.0)) if t<.98 or t>=c['hard'] else hud(v,t,.12,1.)
        L_(v,t,.04,'hard','A SMALL','RED PATCH',None,PNK);L_(v,t,'hard','why',"YOU'D HARDLY",'NOTICE IT',None,PNK)
    elif t<c['peel']:
        im,o=ward(t,'m',SCR(t,c['why']));v,p=view(im,*[a+b for a,b in zip(keys(t,[(c['why'],(180,236,1.2)),(c['peel'],(188,212,1.5))]),(1.3*math.sin(t*44),.8*math.sin(t*37),0))]);x,y=p(*o['mouth']);shout(v,x,y-10,t);hud(v,t,.12,1.);L_(v,t,'why','peel','SO WHY IS','HE SCREAMING?',None,YL)
    elif t<c['sheet']:
        n=float(np.interp(t,[c['peel']+.25,c['skin'],c['und']+.05,c['thin']-.05,c['wrap'],c['wrap']+.75],[0,5,5,8,8,10]));o=PEEL['f'][int(round(n))];im=o['n'].copy();pink(im,o,1.);P=PEEL['pt']
        z=keys(t,[(c['peel'],(150,262,1.12)),(c['skin'],(130,280,1.14)),(c['und'],(150,262,1.24)),(c['thin'],(176,240,1.42)),(c['wrap'],(180,236,1.45)),(c['wrap']+.8,(196,212,1.42)),(c['sheet'],(202,206,1.62))]);k=o['p']==3
        if t>c['thin']-.1:g=np.exp(-((X_-Y_*.5-lp(-20,260,cl((t-c['thin'])/1.0)))/16.)**2);k&=TLc<g;im[k]=np.minimum(255,im[k].astype(int)+[50,50,30])
        v,p=view(im,*z);L_(v,t,'peel','skin','PEEL BACK','THE LAYERS');L_(v,t,'skin','fat','SKIN','',p(72,300),PNK);L_(v,t,'fat','thin','FAT','',p(*(P['fat'] if t>c['und'] else (150,240))),YL);L_(v,t,'thin','wrap','A THIN SHEET','',p(*P['fas']),(120,120,190));L_(v,t,'wrap','sheet','WRAPPED AROUND','THE MUSCLE',p(*P['mus']) if t>c['wrap']+.75 else None,(200,50,60))
    elif t<c['like']:
        a,b=fronts(t);g=ss(t,c['fire']-.05,c['fire']+.5);r=c['race'];z=keys(t,[(c['sheet'],(280,250,1.12)),(c['fire']+.3,(280,290,1.45)),(c['bac'],(280,300,1.6)),(r,(292,304,1.9)),(r+.35,(b-30,300,1.7)),(c['like'],(456,298,1.6))]);v,p=sect(t,*z,a=a,b=b,g=g,n=int(np.interp(t,[c['fire'],c['bac'],r],[0,5,17])),sp=1+4*ss(t,r,r+.3));hud(v,t,.12,1.,BLW(t) if t>c['fire'] else 0)
        L_(v,t,'sheet','bac','THAT SHEET IS','WHERE THE FIRE IS',p(280,float(FY_(280))+8) if t<c['fire']+.9 else None);L_(v,t,'bac','race','BACTERIA','GOT IN',None,(130,80,220));L_(v,t,'race','like','RACING','ALONG IT')
    elif t<c['top']:
        q=ss(t,c['like']-.1,c['top']+.1);im=rug(t,.12+.86*(t-c['like'])/(c['top']-c['like']));v,p=view(im,*keys(t,[(c['like'],(130,226,1.18)),(c['top'],(168,240,1.36))]));L_(v,t,'like','top','LIKE FLAMES','UNDER A CARPET')
    elif t<c['but']:
        im,o=leg(t);v,p=legview(t,im,*(lambda z:(z[2],z[0],z[1]))(keys(t,[(c['top'],(150,250,1.14)),(c['but'],(176,226,1.5))])));hud(v,t,.12,1.,BLW(t));L_(v,t,'top','but','FROM THE TOP','IT LOOKS FINE',None,PNK)
    elif t<c['match']:
        a,b=fronts(t);dg=.85*ss(t,c['die']+.05,c['nrv']+.1);nv=ss(t,c['nrv']-.05,c['nrv']+.4);z=keys(t,[(c['but'],(280,120,1.5)),(c['ves']-.05,(284,250,1.35)),(c['clot'],(292,268,2.0)),(c['nob']+.3,(292,232,2.0)),(c['die']+.1,(286,240,1.35)),(c['nrv']+.1,(280,244,1.2)),(c['match'],(300,252,1.55))]);v,p=sect(t,*z,a=a,b=b,clot=clots(t),grey=dg,nerve=nv,hot=nv);hud(v,t,.12,1.,BLW(t))
        L_(v,t,'but','ves','BUT','UNDERNEATH');L_(v,t,'ves','nob','LITTLE VESSELS','ARE CLOTTING',p(292,256) if t>c['clot']-.1 else None,(150,30,46));L_(v,t,'nob','die','NO BLOOD','GETS THROUGH',None,(110,100,140));L_(v,t,'die','nrv','THE TISSUE','STARTS TO DIE',None,(110,100,140));L_(v,t,'nrv','match','NERVES IN THE','MIDDLE OF IT',None,YL)
    elif t<c['last']:
        q=t-c['match'];im,o=leg(t);top,_=view(im,PA[0]+6,PA[1]+20,1.35);bot,_=sect(t,280+30*q,214,1.35,a=30,b=530,clot=lambda x:1.,grey=.9,nerve=1,hot=1);v=split(t,top,bot);hud(v,t,.12,1.,BLW(t));L_(v,t,'match','last',"THE PAIN DOESN'T",'MATCH THE SKIN',None,YL)
    elif t<c['says']:
        q=ss(t,c['last'],c['know']+.35);v,p=sect(t,*keys(t,[(c['last'],(280,300,1.5)),(c['know']+.3,(280,150,1.6))]),a=26,b=534,clot=lambda x:1.,grey=lp(.55,1.05,q),nerve=.5,hot=1.);hud(v,t,.12,1.,BLW(t));L_(v,t,'last','says','THE SKIN IS THE','LAST TO KNOW',p(280,float(SY_(280))+8) if t>c['know'] else None,PNK)
    elif t<c['morn']:
        a=c['says'];q=cl((t-a-.35)/1.15);sp=float(np.interp(t,[c['abx'],c['look'],c['morn']],[0.,.045,.115]));im,o=leg(t,0,'A',0.,1.,sp,q);
        off=ss(t,a+1.6,a+2.0)
        if off<1:x,y=penpt(o,min(q,.999)) if q>0 else penpt(o,.001);h=40*(1-ss(t,a+.05,a+.35))+220*off;hand(im,GR,x+h*.7,y+h,30,.80,tip=(201,50),penq=1)
        v,p=legview(t,im,*(lambda z:(z[2],z[0],z[1]))(keys(t,[(a,(PA[0]-6,PA[1]+34,1.5)),(c['look'],(PA[0]-10,PA[1]+34,1.42)),(c['morn'],(PA[0]-16,PA[1]+44,1.3))])))
        x1=c['morn']-.62;hud(v,t,.14,1.,BLW(t))
        if t>c['card']:
            if t<c['abx']:b=card(v,t-c['card'],"IT'S A SKIN",'INFECTION',330)
            elif t<c['look']:b=card(v,t-c['abx'],'GIVE','ANTIBIOTICS',330)
            else:
                b=card(v,t-c['look'],'LOOK AGAIN','IN THE MORNING',330)
                if t>x1:cross(v,t-x1,*b)
        L_(v,t,a,'card','SOMEONE SAYS','',None,(120,120,150))
    elif t<c['gas']:
        d=ss(t,c['morn']-.05,c['morn']+.45);im,o=leg(t,0,'A',d,1.15,.115,1.,ss(t,c['bl']-.25,c['bl']+.5),0,.8);v,p=legview(t,im,*(lambda z:(z[2],z[0],z[1]))(keys(t,[(c['morn'],(150,250,1.16)),(c['gas'],(PA[0]-4,PA[1]+34,1.85))])));hud(v,t,.45,1.,BLW(t));L_(v,t,'morn','bl','BY MORNING','THERE MAY BE');L_(v,t,'bl','gas','BLISTERS','',None,YL)
    elif t<c['blk']:
        v,p=sect(t,*keys(t,[(c['gas'],(270,236,1.6)),(c['blk'],(300,214,1.8))]),a=22,b=540,clot=lambda x:1.,grey=1.1,skin=.35,gasq=ss(t,c['gas']-.05,c['blk']-.35),n=12);hud(v,t,.45,1.,BLW(t));L_(v,t,'gas','blk','GAS UNDER','THE SKIN',None,(70,130,190))
    elif t<c['call']:
        im,o=leg(t,0,'A',1.,1.2,0.,0.,0.,ss(t,c['blk']-.05,c['blk']+.55));v,p=legview(t,im,1.75,PA[0]-4,PA[1]+36);hud(v,t,.85,1.,BLW(t));L_(v,t,'blk','call','BLACK PATCHES','',None,(80,60,110))
    elif t<c['notaf']:
        im=phone(t,t-c['call']);v,p=view(im,150+1.2*math.sin(t*50)*(int(t*2.4)%2),252,1.12);L_(v,t,'call','notaf','CALL THE','SURGEON NOW',None,(120,70,200),380 if 0 else 366)
    elif t<c['out']:
        a=c['notaf'];xw=float(np.interp(t,[a,a+1.0,c['fluid'],c['way'],c['out']],[60,268,300,560,720]));im=run(t,xw,cl((t-a-.35)/.3),t-c['fluid'],ss(t,c['way']+.45,c['out']-.05));cam=float(np.interp(t,[a,a+1.0,c['fluid'],c['way'],c['out']],[190,300,410,712,800]));dy=1.0*abs(math.sin(t*13*math.pi/4));z=keys(t,[(a,(0,227+dy,1.13)),(c['fluid'],(0,227+dy,1.13)),(c['fluid']+.35,(0,250+dy,1.3)),(c['way'],(0,250+dy,1.3)),(c['way']+.4,(0,227+dy,1.13)),(c['out'],(0,226+dy,1.18))]);v,p=view2(im,cam,z[1],z[2]);L_(v,t,a,'fluid','NOT AFTER','THE SCAN',None,(226,40,56));L_(v,t,'fluid','way','FLUIDS, STRONG','ANTIBIOTICS',None,(60,140,220));L_(v,t,'way','out','ON THE WAY','TO THEATRE',None,(30,160,110))
    elif t<c['warn']:
        v,p=theatre(t);hud(v,t,.85,lp(1.,.35,ss(t,c['come']+.1,c['warn'])),BLW(t));L_(v,t,'out','warn','THE DEAD TISSUE','HAS TO COME OUT',None,(30,160,150))
    elif t<c['small']:
        a=c['warn']
        if t<c['dia']:im,o=ward(t,'b',0);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['dia'],(160,262,1.3))]));L_(v,t,'warn','dia','ONE WARNING','',None,(226,40,56))
        elif t<c['may']:
            sp=lp(.03,.10,ss(t,c['dia'],c['may']));im,o=leg(t,0,'B',0,1.,sp,0,0,0,.9);h=float(np.interp(t,[c['dia'],c['dia']+.35,c['numb'],c['numb']+.25,c['numb']+.45,c['may']],[60,0,8,0,8,0]));x,y=PB;hand(im,GP,x+h*.62,y+h*.78,33,.80,sh=(int(5+h*.35),int(7+h*.5)));v,p=legview(t,im,*(lambda z:(z[2],z[0],z[1]))(keys(t,[(c['dia'],(160,244,1.2)),(c['may'],(164,240,1.42))])));L_(v,t,'dia','may','IF DIABETES HAS','NUMBED THE LEG',None,YL)
        else:
            b=c['may']+.62;i=1 if b<t<b+.16 else 0;im,o=ward(t,'bm',i);v,p=view(im,*keys(t,[(c['may'],(180,236,1.2)),(c['small'],(176,196,1.5))]));L_(v,t,'may','small','HE MAY NOT','SCREAM AT ALL',None,YL)
        hud(v,t,.12,0. if t>c['dia'] else 0.,lp(.3,.8,ss(t,a,c['small'])))
    elif c['huge']<=t<c['bel']:
        im,o=ward(t,'m',SCR(t,c['huge']));v,p=view(im,*[a+b for a,b in zip(keys(t,[(c['huge'],(184,226,1.3)),(c['bel'],(188,212,1.5))]),(1.3*math.sin(t*44),.8*math.sin(t*37),0))]);x,y=p(*o['mouth']);shout(v,x,y-10,t);hud(v,t,.12,1.,.7);L_(v,t,'huge','bel','HUGE PAIN','',None,YL)
    else:
        im,o=leg(t);h=float(np.interp(t,[c['bel'],DUR],[70,26])) if t>=c['bel'] else 150
        if t>=c['bel']:hover(im,o,t if t<LOOP else 0,h)
        z=keys(t,[(c['small'],(PA[0],PA[1]+40,1.7)),(c['huge'],(PA[0],PA[1]+36,2.0)),(c['bel'],(170,236,1.34)),(DUR,(168,235,1.22))]);v,p=legview(t,im,z[2],z[0],z[1]);hud(v,t,.12,1. if t<LOOP else .1,None if t>c['bel'] else .7);L_(v,t,'small','huge','SMALL PATCH','',None,PNK);L_(v,t,'bel',DUR,'BELIEVE','THE PAIN',None,YL)
    return cuts(v,t,C,[.98,'hard','why','peel','sheet','like','top','but','match','last','says','morn','gas','blk','call','notaf','out','warn','dia','may','small','huge','bel'])
_TC={}
def theatre(t):
    """clean light: the grey part is outlined, lifts off in one piece, and what is left is pink"""
    q=t-c['out'];co=t-c['come'];a,b=60,500;g=1-ss(t,c['come']-.25,c['come']+.35);am=(.92,.98,1.02);f=lambda x:1. if a+20<x<b-20 else 0.
    im=S_.scene(t,a,b,clot=f,grey=1.,g=g,amb=am,n=10,fl=g)
    if 'k' not in _TC:
        k=S_.dead(S_.BASE.copy(),0,a,b,1.);k=cv2.morphologyEx(k.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0;e=k&~(cv2.erode(k.astype(np.uint8),np.ones((5,5)))>0);_TC['k']=(k,e)
    k,e=_TC['k'];u=ss(t,c['come']-.1,c['come']+.55);wipe=(S_.X-a)/(b-a);dash=((S_.X+S_.Y-t*26)%16<9)
    r=k&(wipe+.05*S_.DN<u*1.25)
    if u>0:
        cav=ramp(np.clip(.36+.05*S_.n3+.03*S_.n1+.30*np.clip((S_.Y-S_.fy+60)/90,0,1),0,.99),S_.hx('0a1030 141e4e 22306e 344890 4e68b0 7492cc'),.8).astype(np.uint8);im[r]=cav[r];ed=(cv2.dilate(r.astype(np.uint8),np.ones((3,3)))>0)&~r;im[ed]=(255,206,190);sw=k&~r&(wipe+.05*S_.DN<u*1.25+.05)&(u<1);im[sw]=(236,255,255)
    p1=ss(t,c['out']+.15,c['out']+.75);z=e&~r&dash&(wipe<p1);im[z]=(120,255,226)
    return view2(im,*keys(t,[(c['out'],(280,236,1.3)),(c['come'],(270,236,1.18)),(c['warn'],(290,236,1.25))]))
if __name__=='__main__':main('carpetfire',frame,DUR,sys.argv)
