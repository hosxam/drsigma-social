import sys;sys.path[:0]=['/home/claude/px/vid/fadingvolume','/home/claude/px']
from scen import *
import kit
C,DUR=cues('fadingvolume',dict(week=('the week',0,-.10),two=('hes two',0,-.10),ten=('and he has',0,-.06),could=('could it',0,-.06),ears=('his ears',0,-.06),child=('a child',0,-.08),catch=('by catching',0,-.10),cup1=('cup cup',0,0),cup2=('cup cup',1,0),cup3=('cup again',0,0),again=('again and',0,-.10),until=('until he',0,-.06),throw=('throw it',0,-.02),first=('that first',0,-.10),photo=('photo of',0,-.04),day1=('that day',0,-.08),hear=('hear then',0,-.04),then=('then slowly',0,-.08),vol=('the volume',0,-.04),down=('went down',0,0),some=('sometimes the',0,-.10),tiny=('tiny sensing',0,-.06),fading=('are fading',0,-.04),fluid=('sometimes thick',0,-.10),behind=('behind the',0,-.04),tell=('he cant',0,-.08),door=('a door',0,-.08),slam=('slams',0,.02),turns=('turns so',0,-.14),relax=('so everyone',0,-.08),but=('but cup',0,-.08),blur=('blur and',0,-.04),say=('and you cant',0,-.08),never=('you never',0,-.05),so=('so the family',0,-.02),langs=('he hears',0,-.10),doesnt=('that doesnt',0,-.05),old=('and an old',0,-.08),rule=('rule it',0,-.05),n16=('no single',0,-.10),n2=('no two',0,-.10),wait=('dont wait',0,-.10),book=('book a',0,-.10),speech=('and a speech',0,-.06),passed=('he passed',1,-.10),ago=('that was',0,-.06),ask=('ask his',0,-.08),today=('today',0,0)),tail=1.25)
c=C;TL=(20,150,138);AMB=(230,150,30);BLUE=(70,120,220);GOLD_=(224,164,30)
END=DUR-.62                                   # the fresh card under the falling stamp
CK=['two','ten','could','child','catch','again','until','first','day1','then','some','tiny','fluid','tell','door','relax','but','say','so','langs','old','n16','n2','wait','book','passed','ask',END]
CUT=[c[k] if isinstance(k,str) else k for k in CK]
LK_=['LB']
def vol(t):
    if t<c['then']:return 1.
    a=ss(t,c['then']+.12,c['then']+.80);b=ss(t,c['vol']+.25,c['down']+.45);return 1-.36*a-.42*b
# ------------------------------------------------ score
def spk(v,x,y,k,col):
    cv2.fillPoly(v,[np.array([(x,y-4),(x+5,y-4),(x+12,y-10),(x+12,y+10),(x+5,y+4),(x,y+4)])],col)
    for i in range(3):
        if k>(.12,.45,.8)[i]:cv2.ellipse(v,(x+13,y),(5+5*i,6+5*i),0,-50,50,col,2)
def vcol(k):return (70,214,160) if k>.7 else (250,186,64) if k>.4 else (244,90,84)
def hud(v,t,t0=0.,q=False):
    y=int(lp(-46,26,ss(t,t0,t0+.16)));x,w,h=14,150,36
    if y<2:return
    k=vol(t)+.012*sin(t*23);v[y+3:y+h+3,x+3:x+w+3]=(8,6,12);v[y-1:y+h+1,x-1:x+w+1]=(10,8,16);v[y:y+h,x:x+w]=(24,24,40);co=vcol(k) if not q else (240,232,210);v[y:y+2,x:x+w]=co;spk(v,x+9,y+19,k,co);txt(v,(x+46,y+6),'VOLUME',SK,(214,220,236))
    for i in range(12):
        a=x+46+i*8;on=(i<k*12) and not q;v[y+17:y+30,a:a+6]=co if on else (56,56,78)
        if on:v[y+17:y+19,a:a+6]=tuple(min(255,int(u*1.2+30)) for u in co)
    if q:txt(v,(x+92,y+20),'?',VT(48),(255,214,90),'mm')
def fader(v,t):
    """the big slider, with two birthdays under it"""
    t0=c['then'];y=int(lp(-120,26,ss(t,t0,t0+.18)));x,w,h=14,242,104;k=vol(t);co=vcol(k)
    if y<2:return
    v[y+4:y+h+4,x+4:x+w+4]=(8,6,12);v[y-2:y+h+2,x-2:x+w+2]=(10,8,16);v[y:y+h,x:x+w]=ramp(np.clip(.52+.05*NV[:h,:w]-.002*Y_[:h,:w],0,.99),hx('14142a 20203c 2e2e50 42426a'),.8).astype(np.uint8);v[y:y+3,x:x+w]=co
    spk(v,x+14,y+24,k,co);txt(v,(x+54,y+24),'VOLUME',VT(32),(244,240,228),'lm')
    for i in range(6):v[y+18:y+30,x+150+i*14:x+160+i*14]=co if i<k*6 else (50,50,76)
    a,b=x+18,x+w-18;Y=y+68;v[Y-4:Y+5,a-2:b+2]=(6,6,14);v[Y-2:Y+3,a:b]=(40,40,60);X=int(lp(a,b,k));v[Y-2:Y+3,a:X]=co
    for i in range(11):xx=int(lp(a,b,i/10));v[Y+18:Y+(26 if i%5 else 30),xx:xx+1]=(150,150,180)
    jy=int(1.5*sin(t*40)) if .02<k<.99 and (c['then']+.12<t<c['then']+.8 or c['vol']+.25<t<c['down']+.45) else 0
    v[Y-17+jy+3:Y+18+jy+3,X-10+3:X+11+3]=(6,6,12);v[Y-18+jy:Y+19+jy,X-12:X+13]=(12,10,20);v[Y-17+jy:Y+18+jy,X-11:X+12]=(206,210,222);v[Y-17+jy:Y-14+jy,X-11:X+12]=(255,255,255);v[Y-17+jy:Y+18+jy,X+8:X+12]=(140,144,164)
    for d in(-5,0,5):v[Y-12+jy:Y+13+jy,X+d-1:X+d]=(110,114,136)
    v[Y-17+jy:Y+18+jy,X-1:X+2]=co
def cakes(v,t):
    for i,(t0,x) in enumerate(((c['then']+.12,92),(c['vol']+.16,200))):
        q=ss(t,t0,t0+.16)
        if q<=0:continue
        y=int(lp(300,196,q));paste(v,PR['cake%d'%(i+1)],x,y,1,4)
        for xx in((0,),(-13,13))[i]:
            fx,fy=x+xx,y-45+(0 if i==0 else 0);j=int(2*sin(t*21+xx));cv2.ellipse(v,(fx,fy),(4,7),0,0,360,(200,70,20),-1);cv2.ellipse(v,(fx+j//2,fy+1),(3,5),0,0,360,(255,190,60),-1);v[fy:fy+4,fx-1:fx+2]=(255,250,210)
        txt(v,(x+(-64 if i==0 else 58),y+4),str(i+1),VT(48),(255,226,140),'mm',(24,10,24))
def bubble(v,x,y,w,h,q,tail=1,d=None,dots=None,col=(248,244,232)):
    k=ss(q,0,.14)
    if k<=.05:return
    ww,hh=int(w*k/2),int(h*k/2)
    for g,cc in((3,(24,16,30)),(0,col)):
        cv2.ellipse(v,(x,y),(ww+g,hh+g),0,0,360,cc,-1);p=np.array([(x+tail*ww*.15,y+hh*.7),(x+tail*ww*.55,y+hh*.6),(x+tail*(ww*.75),y+hh*1.45)]).astype(np.int32)
        if g:cv2.polylines(v,[p],True,cc,7)
        cv2.fillPoly(v,[p],cc)
    if k>.9:
        if d is not None:paste(v,d,x,y)
        if dots is not None:
            for i in range(3):cv2.circle(v,(x-14+i*14,y+int(3*sin(dots*7+i))),4,(168,160,170),-1)
def tick(v,x,y,q,s=1.,col=(24,170,120)):
    k=cl(q/.16)
    if k<=0:return
    p=np.array([(-14,0),(-4,11),(17,-15)])*s+[x,y];n=max(2,int(20*k));L=np.concatenate([np.linspace(p[0],p[1],8),np.linspace(p[1],p[2],13)[1:]])[:n].astype(np.int32)
    for w,cc in((11,(14,40,34)),(7,col),(2,(170,250,210))):cv2.polylines(v,[L],False,cc,w)
def slip(v,q,x,y,w,a,b=None,rot=0):
    k=ss(q,0,.14)
    if k<=.02:return
    h=66 if b else 38;y=int(y+(1-k)*40);v[y+4:y+h+4,x+4:x+w+4]=(12,8,16);v[y-2:y+h+2,x-2:x+w+2]=(20,14,26);v[y:y+h,x:x+w]=CREAM[:h,:w];txt(v,(x+w//2,y+19),a,VT(32),(30,22,40),'mm');b and txt(v,(x+w//2,y+47),b,VT(32),(200,56,66),'mm')
def cal(v,t,t0,num,unit,x=176,y=30):
    k=ss(t,t0,t0+.14);y=int(lp(-100,y,k));w,h=80,84
    if y<2:return
    v[y+4:y+h+4,x+4:x+w+4]=(10,8,16);v[y-2:y+h+2,x-2:x+w+2]=(20,14,26);v[y:y+h,x:x+w]=CREAM[:h,:w];v[y:y+17,x:x+w]=(214,60,62)
    for a in(18,60):v[y-7:y+6,x+a-2:x+a+2]=(200,206,216)
    txt(v,(x+w//2+1,y+41),num,VT(48),(30,22,40),'mm');txt(v,(x+w//2+1,y+69),unit,VT(32),(200,56,66),'mm')
def polaroid(t,t0):
    """the one day, caught on paper"""
    im=(BRN*.8).astype(np.uint8) if 0 else HBG2.copy();q=t-t0;b=BAB['face'][0 if not BL(t,.2) else 2]
    z=.78;w,h=190,206;A=np.array([[1/z,0,150-w/2/z],[0,1/z,250-h/2/z]],np.float32);f=cv2.WARP_INVERSE_MAP;a=cv2.warpAffine(b['im'],A,(w,h),flags=f);m=cv2.warpAffine(b['m'].astype(np.uint8),A,(w,h),flags=f)>0;p=SUN[110:110+h,50:50+w].copy();p[m]=a[m]
    F=np.zeros((286,222,3),np.uint8);F[:]=CREAM[:286,:222];F[14:14+h,16:16+w]=p;cv2.rectangle(F,(15,13),(16+w,14+h),(90,76,80),1);txt(F,(111,252),'ONE DAY',VT(48),(50,44,90),'mm');cv2.rectangle(F,(0,0),(221,285),(30,20,34),2)
    if q<.9:k=1-cl(q/.9);F[14:14+h,16:16+w]=np.clip(F[14:14+h,16:16+w]*(1-.8*k)+np.array([222,214,190])*.8*k,0,255)
    s=1.+.02*sin(t*1.7);put(im,F,np.ones(F.shape[:2],bool),158,246,s,-5+1.5*sin(t*1.3),None,((10,6,14),.75)) if 0 else None
    M_=np.zeros((H,W,3),np.uint8);mm=put(M_,F,np.ones(F.shape[:2],bool),150,236,s,-4+1.2*sin(t*1.3));sh=np.roll(np.roll(mm,9,0),10,1)&~mm;im[sh]=(im[sh]*.5).astype(np.uint8);im[mm]=M_[mm];return im
HBG2=bgd('1c1a4a 2c2e6c 44509c 6c84c8 a8c0e8',14,(150,220,170))
BOOTH=ramp(np.clip(.52+.05*N1+.20*np.sin(X_*.24)*np.sin(Y_*.24)-.0008*Y_,0,.99),hx('10203c 1c3458 2c4e7a 46709c 709cc0 a4c8dc'),.8).astype(np.uint8)
def booth(t,k='p0',y0=30):
    im=BOOTH.copy();d=BOY[k+('c' if BL(t,.1) else '')];hh,ww=d['m'].shape;m=np.zeros((H,W),bool);cc=np.zeros((H,W,3),np.uint8);b=y0+int(sin(t*2.6)>.3);n=min(hh,H-b);m[b:b+n]=d['m'][:n];cc[b:b+n]=d['im'][:n];sh=np.roll(np.roll(m,8,0),11,1)&~m;sh[:20]=False;im[sh]=(im[sh]*.6).astype(np.uint8);im[m]=cc[m]
    return im
def tones(v,t,cx,y,dx):
    for i in range(3):
        q=((t*1.5)+i/3)%1;R=int(8+30*q)
        for sd in(-1,1):arcw(v,cx+sd*dx,y,R*.6,R,-60 if sd>0 else 120,60 if sd>0 else 240,GLD,3)
def earfade(t):return .55
def frame(t):
    if t<c['two']:                                                   # the stamp and the card
        w=c['week'];hh=lp(110,0,cl((t+.02)/.20)**2) if t<.20 else (0 if t<.42 else 190*ss(t,.42,.85)*1.8);ink=0. if t<.2 else 1-.92*ss(t,w+.42,c['two']-.12);im=cardp(ink,.9*ss(t,w+.42,c['two']-.1));
        if hh<330:stampd(im,hh)
        sx,sy=shake(t-.20,7);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,300,1.42)),(.34,(150,316,1.42)),(.9,(150,272,1.14)),(w,(150,272,1.14)),(w+.45,(138,282,1.27)),(c['two']-.1,(150,278,1.20))]),(sx,sy,0))])
        LB(v,t,.50,w-.02,'HE PASSED','HIS HEARING TEST',None,TL,34 if 0 else 366);LB(v,t,w+.06,c['two']-.05,'WEEK 1','OF HIS LIFE',None,TL)
        if .18<=t<.26:v=255-(255-v)//2
    elif t<c['ten']:                                                 # his back
        im=back(t);rings(im,20,520,t,c['two']+.22,5,.17,360,420,-80,-5);paste(im,WCUP,lp(44,72,cl((t-c['two']-.1)/.6)),lp(480,246,cl((t-c['two']-.1)/.6)),1.) if t>c['two']+.1 else None
        v,p=view(im,*keys(t,[(c['two'],(150,290,1.12)),(c['ten'],(150,262,1.26))]));LB(v,t,c['two']+.02,c['ten']-.03,"HE'S 2 NOW",'',None,RED)
    elif t<c['could']:
        im=shelf(t);v,p=view(im,*keys(t,[(c['ten'],(90,130,1.62)),(c['ten']+.30,(100,140,1.5)),(c['could'],(150,236,1.12))]));LB(v,t,c['ten']+.06,c['could']-.03,'HE HAS','10 WORDS',None,RED)
    elif t<c['child']:                                               # his ear
        x=c['ears']
        if t<x-.05:
            im=FBG.copy();d=BOY['ear'];im[d['m']]=d['im'][d['m']];rings(im,-10,330,t,c['could']+.05,4,.15,330,330,-40,40);v,p=view(im,*keys(t,[(c['could'],(140,240,1.12)),(x,(178,290,1.5))]))
        else:
            im=FBG.copy();d=BOY['ear2'];im[d['m']]=d['im'][d['m']];rings(im,-30,325,t,x-.2,5,.13,330,150,-50,50);v,p=view(im,*keys(t,[(x-.05,(150,290,1.12)),(x+.28,(138,318,1.34)),(c['child'],(118,326,4.6))]))
        LB(v,t,c['could']+.02,c['child']-.08,'COULD IT STILL','BE HIS EARS?',None,RED)
    elif t<c['catch']:                                               # how a child learns
        a=c['child'];im=face(t,'g0',SUN,176);rings(im,-16,250,t,a+.1,5,.17,240,170,-60,60);x=lp(-30,66,ss(t,a+.05,a+.65));paste(im,WCUP,x,250+3*sin(t*12));v,p=view(im,*keys(t,[(a,(140,240,1.12)),(c['catch'],(150,236,1.36))]));LB(v,t,a+.03,c['catch']-.03,'A CHILD LEARNS','A WORD',None,TL)
    elif t<c['again']:                                               # the word goes in, three times
        ts=[c['cup1'],c['cup2'],c['cup3']];T3=ts+[ts[2]+.42]
        W3=[(392-430*(q-t),1.,WCUP,0) for q in ts];d=hit(t,ts,.9);G=[((t-q)/.42,1.) for q in ts if 0<t-q<.60];Q=[((t-q-.20)/.36,1) for q in ts if .2<t-q<.6]
        im=ear(t,d,G,0,0,W3,Q);v,p=vE(im,*keys(t,[(c['catch'],(150,262,1.12)),(c['cup1']-.12,(330,262,1.16)),(c['cup1']+.35,(470,252,1.20)),(c['cup2']+.1,(500,250,1.20)),(c['cup3']+.1,(560,270,1.16)),(c['again'],(640,320,1.5))]))
        LB(v,t,c['catch']+.04,c['cup1']-.12,'BY CATCHING IT','',None,TL);LB(v,t,c['cup1']+.0,c['again']-.04,'THROUGH THE DRUM','AND 3 TINY BONES',None,GOLD_)
    elif t<c['until']:                                               # the picture gets sharper each time
        a=c['again'];b=[a+.10,a+.36,a+.60];k=sum(.34*ss(t,q,q+.10) for q in b);im=shelf(t,min(1,k),False);x,y=CUB[SLOT]
        for q in b:
            if 0<=t-q<.22:cv2.circle(im,(x+38,y+40),int(20+260*(t-q)),(255,226,120),3)
        v,p=view(im,*keys(t,[(a,(150,214,2.0)),(c['until'],(150,214,1.5))]));LB(v,t,a+.02,c['until']-.03,'AGAIN AND AGAIN','',None,TL)
    elif t<c['first']:                                               # and gives it back
        h=c['throw'];q=t-h;k='g0' if q<-.05 else 'g1' if q<.04 else 'g2' if q<.30 else 'g1' if q<.40 else 'g0';im=face(t,k,SUN,132)
        if q>0:rings(im,146,290,t,h,5,.10,330,260,-46,46);s=ss(q,0,.40);q>.08 and paste(im,PR['cupM'],lp(200,238,s),lp(320,318,s),cl(q*4-.3),4);paste(im,zoomd(WCUPB,lp(.4,.9,s)),lp(165,220,s),lp(272,184,s)+3*sin(t*12))
        v,p=view(im,*keys(t,[(c['until'],(140,250,1.30)),(c['first'],(158,250,1.14))]));LB(v,t,c['until']+.02,c['first']-.03,'UNTIL HE CAN','THROW IT BACK',None,TL)
    elif t<c['then']:                                                # a photo of one day
        a=c['first'];im=polaroid(t,a);
        if t>c['day1']:rings(im,-10,190,t,c['day1']+.02,6,.16,280,250,-50,50);paste(im,WCUP,lp(-30,52,ss(t,c['day1'],c['day1']+.5)),190+3*sin(t*11))
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['day1'],(150,268,1.20)),(c['then'],(150,214,1.62))]));v=flash(v,t-c['photo']);hud(v,t,c['day1'],) if t>c['day1']-.02 else None
        LB(v,t,a+.02,c['day1']-.03,'THAT TEST WAS','A PHOTO OF 1 DAY',None,AMB);LB(v,t,c['day1']+.02,c['then']-.03,'THAT DAY','HE COULD HEAR',None,TL)
    elif t<c['some']:                                                # slowly down
        a=c['then'];k=vol(t);u=(t-a)*150;W3=[((u+j*105)%420-10,.12+.88*k**1.3,None,0) for j in range(4)];im=ear(t,.5*k**2*sin(t*20),None,0,0,W3);v,p=vE(im,250,120,1.12) if 0 else vE(im,*keys(t,[(a,(296,170,1.16)),(c['some'],(296,170,1.24))]));v=(v*(.55+.45*k)).astype(np.uint8);cakes(v,t);fader(v,t);LB(v,t,a+.12,c['vol']-.03,'THEN, SLOWLY','',None,AMB);LB(v,t,c['vol']+.03,c['some']-.03,'THE VOLUME','WENT DOWN',None,RED)
    elif t<c['tiny']:
        im=ear(t,.2*sin(t*20),[((t*1.4+j*.5)%1.2,.8) for j in range(2)],0,.10);v,p=vE(im,*keys(t,[(c['some'],(560,270,1.12)),(c['tiny'],(566,330,3.2))]));hud(v,t);LB(v,t,c['some']+.02,c['tiny']-.02,'SOMETIMES','',None,AMB)
    elif t<c['fluid']:                                               # the sensing cells
        a=c['tiny'];f=c['fading'];k=.30*ss(t,a+.7,f)+.48*ss(t,f-.15,c['fluid']-.1);im=hairs(t,k,1-.80*ss(t,f-.2,c['fluid']-.1));v,p=view(im,*keys(t,[(a,(150,250,1.72)),(a+.45,(150,240,1.34)),(c['fluid'],(156,252,1.24))]));hud(v,t);LB(v,t,a+.03,f-.12,'TINY CELLS','THAT SENSE SOUND',None,GOLD_);LB(v,t,f-.06,c['fluid']-.03,'ARE FADING','',None,RED)
    elif t<c['tell']:                                                # fluid behind the drum
        a=c['fluid'];f=.94*ss(t,a+.12,c['behind']+.1);u=(t-a)*170;W3=[((u+j*110)%440-20,.62,None,0) for j in range(4)];d=.22*sin(t*20)*(1-.7*f);im=ear(t,d,None,f,0,W3);v,p=vE(im,*keys(t,[(a,(440,250,1.16)),(c['behind'],(452,250,1.30)),(c['tell'],(456,252,1.42))]));hud(v,t);LB(v,t,a+.03,c['behind']-.03,'SOMETIMES','THICK FLUID',p(470,300) if f>.4 else None,AMB);LB(v,t,c['behind']+.0,c['tell']-.03,'SITS BEHIND','THE DRUM',p(415,290),RED)
    elif t<c['door']:
        im=face(t,'b0');v,p=view(im,*keys(t,[(c['tell'],(150,236,1.14)),(c['door'],(150,232,1.32))]));hud(v,t);LB(v,t,c['tell']+.02,c['door']-.02,"HE CAN'T",'TELL YOU',None,RED)
    elif t<c['relax']:                                               # the slam still gets through
        s=c['slam'];k=cl((t-s+.12)/.12)**2;im=back(t,ss(t,c['turns'],c['turns']+.26),k);
        if t>=s:rings(im,244,230,t,s,5,.07,620,460,0,360,GLD,9,False)
        sx,sy=shake(t-s,11);z=keys(t,[(c['door'],(196,240,1.34)),(s,(176,250,1.20)),(c['turns'],(150,280,1.12)),(c['relax'],(160,236,1.40))]);v,p=view(im,z[0]+sx,z[1]+sy,z[2]);v=flash(v,t-s) if t-s<.07 else v;hud(v,t);LB(v,t,c['door']+.02,c['turns']-.03,'A DOOR SLAMS','',None,AMB);LB(v,t,c['turns']+.0,c['relax']-.03,'HE TURNS','',None,TL)
    elif t<c['but']:
        q=ss(t,c['relax']+.10,c['relax']+.55);im=lady(t,'B',lp(1.1,.86,q),lp(.1,1.,q),1-q,(0,0),dy=int(5*q));v,p=view(im,*keys(t,[(c['relax'],(150,214,1.14)),(c['but'],(150,200,1.28))]));tick(v,226,96,t-c['relax']-.5,1.4);hud(v,t);LB(v,t,c['relax']+.03,c['but']-.03,'SO EVERYONE','RELAXES',None,TL)
    elif t<c['say']:                                                 # the quiet word
        a=c['but'];x=lp(150,404,cl((t-a)/.80));k=ss(t,a+.15,c['blur']-.05);im=ear(t,.16*sin(t*22),[((t-a-.8)/.7,.35)] if t>a+.8 else None,.55,.6,[(x if t<a+.8 else 999,.42,WCUP if k<.05 else (WG if k>.6 else WCUP),max(.05,k))])
        if t>=a+.8:g=smear(WG,1.,t);al=1-ss(t,c['say']-.35,c['say']);paste(im,dict(im=g['im'],m=g['m']),lp(338,346,cl(t-a-.8)),E.cyl(340)+2*sin(t*9),al)
        v,p=vE(im,*keys(t,[(a,(190,262,1.16)),(a+.8,(352,262,1.30)),(c['say'],(372,266,1.55))]));hud(v,t);LB(v,t,a+.02,c['blur']-.45,'BUT CUP','',None,GOLD_);LB(v,t,c['blur']-.38,c['say']-.03,'ARRIVES','AS A BLUR',None,RED)
    elif t<c['so']:
        a=c['say'];im=shelf(t);x,y=CUB[SLOT];n=c['never'];q=ss(t,a+.05,a+.45);g=zoomd(smear(WG,1.,t),1.0);paste(im,g,lp(-20,x+38,q),lp(300,y+42,q)+ (120*(t-a-.6)**2*2 if t>a+.6 else 0),1-ss(t,a+.6,a+1.05));v,p=view(im,*keys(t,[(a,(150,236,1.12)),(n,(150,206,1.42)),(c['so'],(150,204,1.62))]));LB(v,t,a+.02,n-.03,"YOU CAN'T SAY",'A WORD',None,RED);LB(v,t,n+.0,c['so']-.02,'YOU NEVER CAUGHT','',None,RED)
    elif t<c['langs']:                                               # reasons
        a=c['so'];im=lady(t,'B',1.,.25,.55,(.10*sin(t*2),.05),None,70);v,p=view(im,*keys(t,[(a,(150,196,1.12)),(c['langs'],(150,204,1.2))]));slip(v,t-a-.42,14,24,152,'2 LANGUAGES');slip(v,t-a-.86,130,70,124,'HE PASSED');LB(v,t,a+.05,c['langs']-.03,'SO THE FAMILY','FINDS REASONS',None,AMB)
    elif t<c['old']:                                                 # two languages, not guilty
        a=c['langs'];im=front(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['old'],(150,240,1.24))]));bubble(v,70,72,104,70,t-a-.05,1,WCUPd);bubble(v,204,84,104,70,t-a-.28,-1,WARd);d=c['doesnt']+.22;tick(v,104,108,t-d);tick(v,238,122,t-d-.12);LB(v,t,a+.03,c['doesnt']-.04,'HE HEARS','2 LANGUAGES',None,BLUE);LB(v,t,c['doesnt']+.0,c['old']-.03,"THAT DOESN'T",'CAUSE THIS',None,TL)
    elif t<c['n16']:                                                 # an old pass
        a=c['old'];im=cardp(.55,.9);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['n16'],(150,284,1.32))]));r=c['rule']-.42
        if t>r:x0,y0=p(48,262);x1,y1=p(252,362);cross(v,t-r,x0,y0,x1-x0,y1-y0)
        LB(v,t,a+.03,r-.02,'AN OLD PASS','',None,AMB);LB(v,t,r+.03,c['n16']-.03,"DOESN'T",'RULE IT OUT',None,RED)
    elif t<c['wait']:                                                # the two red flags
        k2=t>=c['n2'];a=c['n2'] if k2 else c['n16'];im=face(t,'b1' if not k2 else 'b0',None,120 if not k2 else 150,300 if 0 else 290);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+1.7,(150,250,1.24))]))
        if not k2:bubble(v,86,72,112,72,t-a-.12,1,None,t);cal(v,t,a+.55,'16','MTHS' if 0 else 'MONTHS');LB(v,t,a+.02,c['n2']-.03,'NO SINGLE WORDS','BY 16 MONTHS?',None,RED)
        else:bubble(v,62,66,92,62,t-a-.08,1,None,t);bubble(v,122,112,84,54,t-a-.22,-1,None,t+1);cal(v,t,a+.55,'2','YEARS');LB(v,t,a+.02,c['wait']-.03,'NO 2-WORD PHRASES','BY 2 YEARS?',None,RED)
    elif t<c['book']:
        a=c['wait'];im=front(t);v,p=view(im,*keys(t,[(a,(150,268,1.12)),(c['book'],(150,262,1.20))]));q=t-a;b=card(v,q,'WAIT','AND SEE',60);cross(v,q-.26,*b);LB(v,t,a+.05,c['book']-.03,"DON'T WAIT",'',None,RED)
    elif t<c['passed']:                                              # both, at once
        a=c['book'];s=c['speech'];k=ss(t,s,s+.18)
        v,p=view(booth(t),*keys(t,[(a,(150,250,1.12)),(s,(150,246,1.18))]));tones(v,t,*p(150,212),112)
        if k>0:
            u,_=view(booth(t,'q0',0),150,232,1.12);tones(u,t,135,105,92);lo=lady(t,'A',1.,.95,0,(-.10,.06),CLN);z=.80;A=np.array([[1/z,0,150-157/z],[0,1/z,28]],np.float32);l=cv2.warpAffine(lo,A,(VW,240),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
            o=np.zeros((240,VW),np.uint8);xl=int((0-150+157/z)*z);xr=int((W-150+157/z)*z);l[:,:max(0,xl)]=CLN[100:340,:max(0,xl)];l[:,min(VW,xr):]=CLN[100:340,:max(0,VW-xr)];paste(l,PR['cupM'],50,166-int(9*abs(sin((t-s)*6))),1,4)
            y=int(lp(VH,240,k));v[:y]=u[:y] if k>=1 else np.where(k>.5,u[:y],v[:y]);v[y:]=l[:VH-y];v[y-3:y+3]=(250,232,190);v[y-4]=v[min(VH-1,y+3)]=(30,18,34)
        LB(v,t,a+.03,s-.02,'BOOK A FULL','HEARING TEST',None,TL);LB(v,t,s+.12,41.52,'AND A SPEECH','THERAPIST',None,TL,212);LB(v,t,41.56,c['passed']-.02,'TOGETHER','',None,GOLD_,224)
    elif t<c['ask']:
        a=c['passed'];im=cardp(.62-.34*ss(t,a+.3,c['ask']),.55+.45*ss(t,a,c['ask']));v,p=view(im,*keys(t,[(a,(150,300,1.44)),(c['ago'],(150,268,1.20)),(c['ask'],(150,250,1.12))]));LB(v,t,a+.03,c['ago']-.03,'HE PASSED','',None,TL,34);LB(v,t,c['ago']+.02,c['ask']-.03,'THAT WAS','2 YEARS AGO',None,RED,366)
    elif t<END:                                                      # ask them today
        a=c['ask'];im=front(t,'f1' if t>a+.38 else 'f0',t>a+.38);rings(im,-6,220,t,a-.05,3,.12,330,170,-40,40);x=lp(-30,60,ss(t,a,a+.36));t<a+.42 and paste(im,WCUP,x,220+3*sin(t*12));v,p=view(im,*keys(t,[(a,(140,250,1.18)),(END,(150,250,1.34))]));hud(v,t,a-1,True);LB(v,t,a+.02,END-.03,'ASK HIS EARS','TODAY',None,TL)
    else:                                                            # a fresh card, the stamp comes down : loop
        q=(t-END)/(DUR-END);im=cardp(0,0,'boy' if q<.0 else 'boy','TODAY');stampd(im,lp(300,112,q**.8));v,p=view(im,*keys(t,[(END,(150,230,1.14)),(DUR,(150,300,1.42))]))
    return cuts(v,t,C,CK)
if __name__=='__main__':main('fadingvolume',frame,DUR,sys.argv)
