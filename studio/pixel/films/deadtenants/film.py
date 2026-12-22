"""The mites are dead. The itch isn't: scabies, a building at night with its dead tenants."""
import sys;sys.path.insert(0,'/home/claude/px/vid/deadtenants')
from places import *
C,DUR=cues('deadtenants',dict(so=('so why',0,-.06),two=('at two',0,-.04),back=('go back',0,-.06),one=('one tiny',0,-.06),settled=('settled',0,-.05),dug=('she dug',0,-.08),layer=('in the top',0,-.05),laid=('she laid',0,-.05),left=('she left',0,-.04),felt=('and he felt',0,-.07),took=('it took',0,-.08),notice=('notice',0,-.05),because=('because',0,-.06),allergy=('its an',0,-.06),mite=('to the mite',0,-.02),every=('and to everything',0,-.04),
    cream=('so he',0,-.07),perm=('permethrin',0,-.05),neck=('from the neck',0,-.07),again=('and again',0,-.06),babies=('for babies',0,-.07),die=('the mites die',0,-.08),dies=('die',0,-.02),but=('but their',0,-.06),alarm=('the alarm',0,.18),until=('until his',0,-.06),three=('that can',0,-.05),fail=('so the cream',0,-.08),new=('but new',0,-.07),month=('an itch',0,-.06),check=('check again',0,-.06),alone=('dont treat',0,-.08),moves=('scabies moves',0,-.06),all=('everyone',0,-.06),wash=('wash the',0,-.08),gone=('the tenants',0,-.07),walls=('the walls',0,-.06)),tail=1.15)
c=C;E1=C['walls']+.72;DIVE=DUR-.42
TIC=[small(d,.21,ol=None) for d in MT['top'][:1]][0];TIC=TIC[:, :]
def hud(v,t,alive=None,itch=None,y=26):
    if alive is not None:
        x,w,h=11,122,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);cc=(255,196,96) if alive>0 else (130,140,160);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+6),'MITES' if alive>0 else 'MITES: DEAD',SK,(150,200,200))
        for i in range(4):
            xx=x+17+i*29;s=TIC if i<alive else shade(TIC,(.42,.42,.5));s=s if i<alive else s[::-1];pst(v,s,xx,y+28+(int(t*8+i)%2 if i<alive else 0))
            if i>=alive:
                for a in(-1,1):cv2.line(v,(xx-7*a,y+21),(xx+7*a,y+35),(226,44,58),2)
    if itch is not None:
        x,w,h=138,121,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);cc=(255,74,88) if itch>.6 else (255,186,70) if itch>.25 else (70,240,170);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+6),'ITCH',SK,(150,200,200));n=int(round(13*cl(itch)))
        for i in range(13):
            q=v[y+20:y+37,x+8+i*8:x+14+i*8];q[:]=cc if i<n else (34,52,60)
            if i<n:q[:2]=np.minimum(255,np.array(cc)+60)
        if itch>.75 and int(t*8)%2:v[y+18:y+39,x+4:x+6]=v[y+18:y+39,x+114:x+116]=(255,74,88)
def cal(v,n,q=1.,x=196,y=82,word='WEEK',s=1):
    """tear-off page; q 0..1 the old page lifts away"""
    w,h=62,70;v[y+4:y+h+4,x+4:x+w+4]=(8,8,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+15,x:x+w]=(206,46,56);v[y:y+2,x:x+w]=(244,110,104)
    for xx in(x+14,x+w-18):v[y-5:y+5,xx:xx+4]=(30,26,36);v[y-4:y+4,xx+1:xx+3]=(200,206,216)
    txt(v,(x+w//2,y+8),word,SK,(255,236,220),'mm');txt(v,(x+w//2+1,y+44),str(n),VT(48),(26,20,34),'mm')
    if q<1:
        hh=int((h-15)*(1-q));v[y+15:y+15+hh,x:x+w]=(226,218,198);v[y+15+hh-3:y+15+hh,x+1:x+w-1]=(150,140,130)
def calrun(v,t,a,b,seq,**k):
    n=len(seq);u=cl((t-a)/(b-a),0,.9999)*n;i=int(u);cal(v,seq[i],cl((u-i)*n and (u-i)/ .30),**k)
def arrow(v,x0,y0,x1_,y1,col=(255,226,130)):
    for w,cc in((6,(20,14,24)),(2,col)):cv2.line(v,(x0,y0),(x1_,y1),cc,w)
SKNTX=ramp(np.clip(.60+.06*noise(110,110,2,3)+.10*(np.sin(np.arange(110)[:,None]*.5+2*np.sin(np.arange(110)[None]*.12))>.86)*-1,0,.99),hx('5e3422 7e4a30 a26444 c4825c dea07a f0c09c'),.8)
def lens(v,x,y,r,inner,tip=None):
    """round magnifier; inner(canvas 110x110) painted inside"""
    a=SKNTX.copy();inner(a)
    if tip:
        for w,cc in((3,(18,14,24)),(1,(250,240,214))):
            for s in(-1,1):an=math.atan2(tip[1]-y,tip[0]-x)+s*1.35;cv2.line(v,(int(x+r*math.cos(an)),int(y+r*math.sin(an))),tip,cc,w)
        cv2.circle(v,tip,6,(18,14,24),3);cv2.circle(v,tip,6,(250,240,214),1)
    yy,xx=np.mgrid[-r-7:r+8,-r-7:r+8];R=np.hypot(xx,yy);k=R<r;q=v[y-r-7:y+r+8,x-r-7:x+r+8]
    if q.shape[:2]!=R.shape:return
    q[(R<r+7)]=(16,12,22);q[R<r+5.5]=(196,150,70);q[(R<r+5.5)&(xx+yy<-r*.6)]=(250,220,150);q[R<r+1.5]=(16,12,22);b=a[55-r-7:55+r+8,55-r-7:55+r+8] if r+8<=55 else None;q[k]=b[k];g=k&(np.abs(xx+yy+r*1.05)<5);q[g]=np.clip(q[g].astype(int)+50,0,255).astype(np.uint8)
def sk(t,ks,**k):
    im=skin(t,**k);return vw(im,*keys(t,ks))
def bigmite(v,p,z,d,x,y,s=1.):
    a=rgba(d['im'],d['m'],(20,8,14));g=z*.418*s;X0,Y0=p(x,y);pst(v,rsz(a,g) if abs(g-1)>.02 else a,X0,Y0)
def itchf(t):
    return float(np.interp(t,[0,c['back'],c['back']+.8,c['felt'],c['notice'],c['allergy'],c['every'],c['cream'],c['until'],c['three'],c['fail']-.1,c['fail'],c['new'],c['month'],c['month']+.5,c['check']+.9,c['alone'],E1,DIVE,DUR],[.95,.95,0,0,0,.35,.8,.95,.95,.88,.08,.3,.3,.55,.9,.9,.9,.42,.12,.95]))
def hook(t):
    """a tenant rolls over"""
    tm=t if t<5 else t-DUR;z,x,y=keys(tm,[(-.5,(2.25,666,240)),(.75,(2.25,664,240)),(1.75,(1.18,560,262)),(9,(1.18,560,262))])
    im=skin(tm+20,shed=0,lamps=1. if tm<.2 else (.55 if tm<1.2 else 1.),dead=((558,9),(452,8),(350,9)),poo=15,eggs=6,imm=1.,hot=.6,bea=(470,342,1.));dx,dy=shake(tm-.46,5);v,p=vw(im,x+dx/z,y+dy/z,z);s=.10
    if tm<s:d=MT['big'][0];oy=-1.5*math.sin(tm*60)
    elif tm<.50:d=MT['big'][int(cl((tm-s)/.40)*11)];oy=-15*math.sin(math.pi*cl((tm-s)/.40))
    else:d=MT['twitch'][int((tm-.5)*16)%4 if tm<1.0 else 0];oy=0
    bigmite(v,p,z,d,668,FLOORY(668)-30+oy/z*1.4)
    if .44<tm<.75:
        r=np.random.default_rng(3);q=(tm-.44)/.31
        for i in range(16):a,b=p(668+r.uniform(-60,60)*(.5+q),FLOORY(668)-4-28*q*r.uniform(.2,1));cv2.circle(v,(a,b),int(4*(1-q)+1),(214,176,140),-1)
    return v
def frame(t):
    t=float(t);v=None
    if t<c['so'] or t>=DIVE+.20:
        v=hook(t);tm=t if t<5 else t-DUR;LB(v,tm,-.6 if tm>=0 else 9,c['so']-.05,'THE MITES','ARE DEAD');hud(v,t,0 if tm>.46 else 1,.95)
    elif t<c['back']:
        a,w=c['so'],c['two']
        if t<w:v,p=vw(room(t),*keys(t,[(a,(150,230,1.12)),(w,(160,216,1.5))]));LB(v,t,a+.02,w-.03,'SO WHY IS HE','STILL AWAKE?')
        else:v,p=vw(hand(t,1.,4.6,1.,1.,red=1.),*keys(t,[(w,(168,196,1.35)),(c['back'],(166,188,1.85))]));LB(v,t,w+.02,c['back']-.05,'SCRATCHING','AT 2 AM?')
        hud(v,t,0,.95)
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['one']:
        a=c['back'];q=ss(t,a+.05,a+.95);v,p=vw(hand(-t*.6,1.-q,4.6,1-ss(t,a,a+.45),1-q,red=1-q),*keys(t,[(a,(166,188,1.85)),(a+.7,(150,230,1.14)),(c['one'],(150,230,1.14))]));calrun(v,t,a+.05,c['one']-.12,[4,3,2,1],x=14,y=34);LB(v,t,a+.02,c['one']-.05,'GO BACK','A FEW WEEKS',None,BLU);hud(v,t,None,itchf(t))
    elif t<c['dug']:
        a,s=c['one'],c['settled'];q=ss(t,a,s+.45);x=lp(WX+30,WX+1,q)+2*math.sin(q*9);y=lp(WY-66,WY+5,q);im=hand(t,0,1,0,0);im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(60,20,20);im[int(y),int(x)]=(255,246,220);im[int(y)-1,int(x)]=(255,246,220);v,p=vw(im,*keys(t,[(a,(146,170,1.6)),(s,(146,172,2.0)),(c['dug']-.2,(146,176,2.5)),(c['dug'],(146,178,5.))]))
        g=int(t*13)%8;an=205 if q<.98 else 205;ins=lambda b:pst(b,shade(rsz(rgba(MT['top'][g]['im'],MT['top'][g]['m'],(40,14,12)),.95,-115),(1,1,1)),55+2*math.sin(t*3),55+2*math.cos(t*4))
        if t<c['dug']-.16:lens(v,70,int(lp(-60,132,ss(t,a+.10,a+.30))) if t>a+.24 else 132,46,ins,p(x,y)) if t>a+.10 else 0
        LB(v,t,a+.02,s-.04,'ONE TINY MITE','',None,GOLD);LB(v,t,s,c['dug']-.12,'SETTLES BETWEEN','HIS FINGERS',None,GOLD);hud(v,t,None,0) if t<a else 0
    elif t<c['felt']:
        a,l,g,f=c['dug'],c['layer'],c['laid'],c['left'];q=float(np.interp(t,[a,l,g,c['felt']],[160,330,520,TX1]));f_=int(t*12)%8;ne=int(np.interp(t,[g,g+.75],[0,6.99]));np_=int(np.interp(t,[f,f+.65],[0,15.99]))
        v,p=sk(t,[(a,(150,214,2.7)),(a+.5,(205,226,2.0)),(l,(290,236,1.7)),(l+.5,(330,250,1.45)),(g-.05,(440,250,1.45)),(g+.35,(372,244,2.15)),(f,(420,246,2.15)),(c['felt'],(470,248,2.0))],dig=q,mt=('walk',q-46,f_),mdig=True,eggs=ne,poo=np_,imm=0)
        LB(v,t,a+.05,l-.04,'SHE DIGS A TUNNEL','',None,GOLD);LB(v,t,l,g-.04,'ONLY IN THE','TOP LAYER',p(q+20,ty(q)+44) if t>l+.3 else None,GOLD);LB(v,t,g,f-.04,'SHE LAYS EGGS','',p(398,FLOORY(398)-8),GOLD);LB(v,t,f,c['felt']-.05,'SHE LEAVES','DROPPINGS',p(422,FLOORY(422)-2),GOLD)
        for i in range(ne):
            d=t-(g+.75*(i+1)/6.99)
            if 0<=d<.18:x_,y_=p(NMK['eggs'][i][0],FLOORY(NMK['eggs'][i][0])-8);cv2.circle(v,(x_,y_),int(16+60*d),(255,244,210),1)
    elif t<c['took']:
        v,p=vw(hand(t,0,1,0,0,bur=(1.,)),*keys(t,[(c['felt'],(140,220,1.7)),(c['took'],(146,214,1.4))]));LB(v,t,c['felt']+.02,c['took']-.05,'HE FEELS','NOTHING',None,GRN);hud(v,t,None,0.)
    elif t<c['because']:
        a,n=c['took'],c['notice'];v,p=sk(t,[(a,(520,330,1.0)),(a+.5,(470,400,1.12)),(n,(450,360,1.3)),(c['because'],(440,340,1.6))],mt=('walk',TX1-46,int(t*8)%8),imm=ss(t,a+.05,n+.3)*1.,hot=ss(t,n,n+.3),bea=(404,342,ss(t,n+.05,n+.2)));calrun(v,t,a+.05,n+.1,[1,2,3],x=196,y=82);LB(v,t,a+.03,c['because']-.05,'HIS IMMUNE SYSTEM','TAKES WEEKS',None,BLU);hud(v,t,None,itchf(t))
    elif t<c['allergy']:
        a=c['because'];v,p=sk(t,[(a,(700,240,2.0)),(c['allergy'],(716,242,2.35))],mt=('walk',TX1-46,int(t*12)%8),mdig=True,imm=1,hot=.5);LB(v,t,a+.02,c['allergy']-.04,"THE ITCH ISN'T",'HER DIGGING');hud(v,t,None,itchf(t));q=t-a-.75
        if q>0:X0,Y0=p(TX1-6,ty(TX1-6));cross(v,q,X0-30,Y0-30,44,60)
    elif t<c['cream']:
        a,m_,e=c['allergy'],c['mite'],c['every'];v,p=sk(t,[(a,(480,330,1.25)),(m_-.05,(520,310,1.4)),(m_+.3,(660,280,1.6)),(e-.08,(660,280,1.6)),(e+.35,(420,300,1.5)),(c['cream'],(400,318,1.7))],mt=('walk',TX1-46,int(t*9)%8),imm=1,hot=1.,bea=(404,342,1.),allerg=ss(t,a,a+.4));LB(v,t,a+.02,m_-.04,"IT'S AN ALLERGY",'');LB(v,t,m_,e-.04,'TO THE MITE','',p(690,FLOORY(690)-24));LB(v,t,e,c['cream']-.05,'AND EVERYTHING','SHE LEAVES BEHIND',p(446,FLOORY(446)-8));hud(v,t,None,itchf(t))
        if int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['neck']:
        a=c['cream'];v,p=vw(tube(t,ss(t,a+.45,c['neck']-.1)),*keys(t,[(a,(150,200,1.5)),(a+.4,(150,300,1.12)),(c['neck'],(150,300,1.13))]));LB(v,t,a+.02,c['perm']-.04,'SO HE USES','THE CREAM',None,GRN);LB(v,t,c['perm'],c['neck']-.05,'PERMETHRIN','',None,GRN)
    elif t<c['babies']:
        a,g=c['neck'],c['again']
        if t<g:v,p=vw(ghost(t,ss(t,a+.15,g-.05)),*keys(t,[(a,(150,150,1.7)),(a+.3,(150,200,1.3)),(g,(150,262,1.12))]));LB(v,t,a+.02,g-.04,'FROM THE NECK','DOWN',None,GRN,300 if 0 else 366)
        else:v,p=vw(ghost(t,ss(t,g+.62,c['babies']-.12)),*keys(t,[(g,(150,262,1.12)),(c['babies'],(150,232,1.18))]));calrun(v,t,g+.02,g+.66,[2,3,4,5,6,7],x=196,y=34,word='DAY');LB(v,t,g+.02,c['babies']-.05,'AND AGAIN','A WEEK LATER',None,GRN)
    elif t<c['die']:
        a=c['babies'];v,p=vw(doctor(t,ss(t,a,a+.8)),*keys(t,[(a,(140,330,1.5)),(a+.5,(150,270,1.12)),(c['die'],(152,264,1.18))]));LB(v,t,a+.02,c['die']-.05,'FOR A BABY','ASK A DOCTOR',None,GRN,28)
    elif t<c['until']:
        a,d,b,l=c['die'],c['dies'],c['but'],c['alarm'];r=cl((t-d)/.34);m=('walk',TX1-52,int(t*9)%8) if t<d else ('roll',TX1-52,int(r*9)) if t<d+1.2 else ('dead',TX1-52,9)
        v,p=sk(t,[(a,(640,214,1.7)),(d,(676,232,2.1)),(b-.05,(676,234,2.2)),(b+.45,(430,250,2.0)),(l-.05,(340,252,2.1)),(l+.4,(400,300,1.45)),(c['until'],(420,300,1.5))],mt=m,cream=lp(470,900,ss(t,a-.1,a+.42)),drops=ss(t,a+.05,d+.1),imm=1,hot=1 if t>l else .7,bea=(404,342,1.),lamps=1 if t<d else .45 if t<b else 1.,allerg=ss(t,l-.6,l))
        LB(v,t,a+.02,b-.04,'THE MITES DIE','',None,GRN);LB(v,t,b,l-.04,'THEIR RUBBISH','IS STILL IN THERE',p(352,FLOORY(352)-8) if t>b+.35 else None,GOLD);LB(v,t,l,c['until']-.05,'SO THE ALARM','KEEPS RINGING',p(404,346));hud(v,t,0 if t>d+.2 else 1,.95)
        if t>l and int(t*7)%2==0:edge(v,(224,30,50))
    elif t<c['fail']:
        a,w=c['until'],c['three'];q=float(np.interp(t,[a,a+.25,c['fail']-.15],[0,4,142]));k=ss(t,a+.8,c['fail']-.2)
        v,p=sk(t,[(a,(420,300,1.5)),(a+.4,(430,214,1.45)),(w,(450,220,1.35)),(c['fail'],(440,290,1.05))],shed=q,mt=('dead',TX1-52,9),fl=int(54*ss(t,a,a+.4)*(1-.5*k)),imm=1-k,hot=1-k,bea=(404,342,1-.0*k if k<.8 else 0),lamps=1. if q<20 else 0,allerg=.6*(1-ss(t,a+.3,w)))
        LB(v,t,a+.02,w-.04,'UNTIL HIS SKIN','SHEDS IT ALL',None,GOLD);LB(v,t,w,c['fail']-.05,'THAT CAN TAKE','3 WEEKS',None,GOLD);calrun(v,t,a+.1,c['fail']-.05,[1,2,3],x=196,y=82);hud(v,t,0,itchf(t))
    elif t<c['new']:
        a=c['fail'];im=hand(t,.5,2.4,1.,.5,red=.35);v,p=vw(im,*keys(t,[(a,(160,196,1.5)),(c['new'],(156,206,1.3))]));z=card(v,t-a-.02,'THE CREAM',"DIDN'T WORK",352);cross(v,t-a-.62,*z);hud(v,t,0,itchf(t))
    elif t<c['alone']:
        a,m_,k=c['new'],c['month'],c['check'];P0=(WEB2[0]+OX-3,WEB2[1]+OY+6)
        if t<m_:v,p=vw(hand(t,0,1,0,.25,bur=(ss(t,a+.1,m_-.1),t,True,P0)),*keys(t,[(a,(130,206,1.9)),(m_,(124,206,2.5))]));LB(v,t,a+.02,m_-.04,'BUT NEW TUNNELS?','',p(P0[0]+6,P0[1]+20) if t>a+.3 else None)
        elif t<k:v,p=vw(hand(t,.9,4.4,1,.9,red=.8),*keys(t,[(m_,(166,190,1.7)),(k,(160,196,1.45))]));calrun(v,t,m_,k-.35,[2,3,4,5],x=22,y=82);LB(v,t,m_+.02,k-.04,'OR AN ITCH THAT','PASSES A MONTH?');hud(v,t,None,itchf(t))
        else:
            v,p=vw(hand(t,0,1,0,.8,bur=(1.,t,True,P0),red=.4),*keys(t,[(k,(124,200,1.9)),(c['alone'],(128,206,2.2))]));g=int(t*13)%8;tp=p(P0[0]+3,P0[1]+18)
            def ins(b):
                cv2.line(b,(0,62),(110,50),(120,56,44),52);cv2.line(b,(0,62),(110,50),(226,176,140),46);pst(b,rsz(rgba(MT['top'][g]['im'],MT['top'][g]['m'],(40,14,12)),.95,6),55+1.5*math.sin(t*5),56)
            lens(v,196,int(lp(-60,108,ss(t,k,k+.2))) if t>k+.12 else 108,46,ins,tp) if t>k+.12 else 0;LB(v,t,k+.02,c['alone']-.05,'CHECK AGAIN','',None,GRN)
    elif t<c['wash']:
        a,m_,e=c['alone'],c['moves'],c['all'];q=ss(t,e+.12,c['wash']-.35)
        if t<m_:im=house(t,(0,),0.,1);im2=im
        elif t<e:n=min(4,1+int((t-m_)/.32));im=house(t,tuple(range(n)),0,n)
        else:im=house(t,(),max(.001,q),4)
        v,p=vw(im,*keys(t,[(a,(88,190,1.95)),(m_-.1,(92,196,1.8)),(m_+.7,(150,262,1.12)),(c['wash'],(150,262,1.12))]));LB(v,t,a+.02,m_-.04,"DON'T TREAT",'HIM ALONE',None,RED,34);LB(v,t,m_,e-.04,'SCABIES MOVES','THROUGH THE HOUSE',None,RED,34);LB(v,t,e,c['wash']-.05,'EVERYONE','ON THE SAME DAY',None,GRN,34)
    elif t<c['gone']:
        a=c['wash'];v,p=vw(washer(t),*keys(t,[(a,(150,272,1.6)),(c['gone'],(150,262,1.14))]));LB(v,t,a+.02,c['gone']-.05,'WASH','THE SHEETS',None,GRN)
    elif t<E1:
        a,w=c['gone'],c['walls'];v,p=vw(tower(t,float(np.interp(t,[a,a+.3,E1-.15],[.85,.8,0])),1-ss(t,a+.25,w)),*keys(t,[(a,(150,200,1.14)),(w-.1,(150,210,1.2)),(E1,(150,262,1.12))]));LB(v,t,a+.02,w-.04,'THE TENANTS','ARE GONE',None,GOLD);LB(v,t,w,E1+.9,'THE WALLS NEED','TIME TO FORGET',None,GOLD)
    else:
        k=ss(t,E1,DIVE-.1);v,p=vw(hand(E1+(t-E1)*(1-.42*k),1-.75*k,3.4,1.,1-.5*k,red=.8*(1-k)),*keys(t,[(E1,(160,206,1.3)),(DIVE,(150,196,1.5)),(DIVE+.2,(WX,WY+6,6.))]));LB(v,t,c['walls'],DIVE-.02,'THE WALLS NEED','TIME TO FORGET',None,GOLD);hud(v,t,0,itchf(t))
    return cuts(v,t,C,['so','two','back','one','dug','felt','took','because','allergy','cream','neck','again','babies','die','fail','new','month','check','alone','wash','gone',E1,DIVE+.20])
if __name__=='__main__':main('deadtenants',frame,DUR,sys.argv)
