import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/silentchest')
from kit import *
import kit
from gear import *
C,DUR=cues('silentchest',dict(stop=('stopped',0,-.30),why=('so why',0,-.10),bay=('doctor',0,.16),listen=('listen',0,-.10),whist=('that whistle',0,-.10),sounds=('it sounds',0,-.08),means=('but it',0,-.08),watch=('now watch',0,-.08),mus=('the muscle',0,-.04),lin=('the lining',0,-.04),muc=('mucus',0,-.04),loud=('and the whistle',0,-.08),louder=('louder',0,0),noth=('and then',0,.10),isnt=('she isnt',0,-.10),noair=('theres just',0,-.10),look=('and look',0,-.08),first=('at first',0,-.06),low=('was low',0,-.04),now=('now its',0,-.06),paper=('normal',1,-.12),fight=('but shes',0,-.08),should=('it should',0,-.02),tired=('normal means',0,-.10),high=('high means',0,-.08),quiet=('so a',0,-.10),t2=('a normal',0,-.05),t3=('and a sleepy',0,-.05),three=('three good',0,-.05),bad=('that are',0,.0),oxy=('oxygen',0,-.12),inh=('inhalers',0,-.10),ag1=('again',0,-.02),ag2=('again',1,-.02),ster=('steroids',0,-.10),snow=('now',2,-.02),mag=('magnesium',0,-.10),vein=('into the',0,-.03),call=('and call',0,-.08),back=('if the',0,-.08),good=('good',2,-.05),moving=('now shes',0,-.08),sil=('silence',0,-.12),again=('listen again',0,-.08)),tail=1.05)
c=C;LOOP=DUR-.42;c['stop']=.44
# ---------- how loud her chest is, through the whole film
def key1(t,ks):return float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
LV=[(-9,1.),(c['stop'],1.),(c['stop']+.02,0),(c['listen']+.05,0),(c['listen']+.35,.55),(c['mus'],.42),(c['lin'],.55),(c['loud'],.66),(c['louder'],.78),(c['noth']-.10,1.),(c['noth']-.02,1.),(c['noth'],0),(c['first'],0),(c['first']+.12,.5),(c['now']-.02,.45),(c['now'],0),(c['back']+.15,0),(c['good']-.1,.55),(c['good']+.3,.72),(c['sil']-.02,.72),(c['sil'],0),(LOOP,0),(LOOP+.04,1.),(DUR+9,1.)]
env=lambda t:key1(t,LV)
RS=[(0,0),(c['mus'],0),(c['mus']+.72,1),(c['lin'],1),(c['lin']+.80,2),(c['muc'],2),(c['muc']+1.0,2.72),(c['louder'],2.80),(c['noth']-.05,2.86),(c['noth'],3),(99,3)]
def co2v(t):return key1(t,[(0,.5),(c['first'],1.45),(c['low']-.3,.42),(c['now'],.45),(c['now']+.55,1.5),(c['high']-.05,1.72),(c['high']+.55,2.55),(c['quiet'],2.6)])
def huds(v,t,env=env):
    big=t<c['why']+.25 or t>=c['again']+.02
    if big:
        q=ss(t,c['why'],c['why']+.25) if t<c['listen'] else 1-ss(t,c['again'],c['again']+.25);T=t if t<LOOP else t
        y=int(lp(286,26,q));h=int(lp(74,42,q));dx,dy=shake(t-c['stop'],6) if t<c['why'] else (0,0);wavebox(v,T,env,y+int(dy),h)
        if 0<=t-c['stop']<.10:k=(255-v[y:y+h,14:256])//3;v[y:y+h,14:256]=255-k
    else:wavebox(v,t,env,col=(GR if t>c['back'] and env(t)>.04 else None))
def face(t,src='br',**k):
    """fighting for air"""
    im=WARD.copy();motes(im,t);d=dict(o=blink(t,1.15),worry=1,gap=lp(.35,1.,heave(t)),blue=.15);d.update(k);b=d.pop('b',heave(t));dn=d.pop('down',0);return her(im,src,7*b if src=='br' else b,dy=dn+(int(round(-3*heave(t))) if src=='br' else 0),**d)
def redge(v,t,f=5):
    if int(t*f)%2==0:edge(v,(224,30,50))
def panel(v,y,h,u,col):
    hh=max(3,int(h*u));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,18:260]=(5,6,10);v[y0-2:y0+hh+2,14:256]=(150,164,172);v[y0:y0+hh,16:254]=(12,16,44);v[y0:y0+3,16:254]=col
_TH={}
def tiles(t):
    im=PROPB.copy();motes(im,t);v,_=view(im,150,240,1.12);f=c['bad']
    for i,(k,a,b) in enumerate((('quiet','QUIET','CHEST'),('t2','NORMAL','NUMBER'),('t3','SLEEPY','PATIENT'))):
        t0=c[k]+.04;y=84+i*92;h=82
        if t<t0:e=VT_[y:y+h,16:254]<.5;q=v[y:y+h,16:254];q[e]=(16,18,48);v[[y,y+h-1],16:254:1]=(70,78,130);v[y:y+h,[16,253]]=(70,78,130);continue
        fl=f+i*.17;red=t>=fl;col=RD if red else GR;jx=int(3*math.sin((t-fl)*60)*math.exp(-(t-fl)*9)) if red else 0;panel(v,y,h,ss(t,t0,t0+.13),col)
        if t<t0+.13:continue
        x0=20;w=78;yy=y+6;hh=70
        if i==0:z=TUB['close'][30][124:304:2,60:240:2] if False else cv2.resize(TUB['close'][30][116:312,41:259],(w,hh),interpolation=0)
        elif i==1:
            z=np.zeros((hh,w,3),np.uint8);z[:]=(10,12,34);cv2.ellipse(z,(39,52),(28,28),0,180,240,ZC[0],9);cv2.ellipse(z,(39,52),(28,28),0,240,300,ZC[1],9);cv2.ellipse(z,(39,52),(28,28),0,300,360,ZC[2],9);a_=math.radians(-90+4*math.sin(t*7));cv2.line(z,(39,52),(int(39+25*math.cos(a_)),int(52+25*math.sin(a_))),(255,255,255),3);cv2.circle(z,(39,52),5,(255,255,255),-1);z[60:]=(10,12,34)
        else:
            b=6+round(2*(.5+.5*math.sin(t*1.8)));F_=her(WARD.copy(),'nod',b,.22+.1*math.sin(t*2),.2,.15,.6,.5);z=cv2.resize(F_[60:315,30:290],(w,hh),interpolation=0)
        v[yy:yy+hh,x0+jx:x0+w+jx]=z
        if red:e=VT_[yy:yy+hh,x0:x0+w]<.28;q=v[yy:yy+hh,x0+jx:x0+w+jx];q[e]=(200,30,50)
        v[yy:yy+hh,[x0+jx,x0+w-1+jx]]=(4,6,14);v[[yy,yy+hh-1],x0+jx:x0+w+jx]=(4,6,14)
        txt(v,(108,y+16),a,VT(32),(255,206,206) if red else (228,240,240));txt(v,(108,y+42),b if i<9 and isinstance(b,str) else 'PATIENT',VT(32),(255,206,206) if red else (228,240,240))
        X=228;Y0=y+44
        if red:xx(v,X,Y0,16,t-fl)
        elif t>t0+.2:
            u=.0 if t<c['three'] else 2*abs(math.sin((t-c['three'])*9+i));tick(v,X,int(Y0-u),15,t-t0-.2)
    return v
def frame(t):
    if t>=LOOP:
        w=(t-LOOP)/(DUR-LOOP);T=lp(-.30,0,w)
        v=hook(T);wavebox(v,T,lambda q:1.,286,74);return mosaic(v,max(0,1-(t-LOOP)/.13))
    v=scene(t);huds(v,t)
    return cuts(v,t,C,['why','bay','listen','whist','sounds','means','watch','isnt','noair','look','paper','fight','should','tired','quiet','oxy','inh','ster','mag','call','back','moving','sil','again']) if t<LOOP-.1 else mosaic(v,max(0,1-(LOOP-t)/.1))
def hook(t):
    k=ss(t,c['stop'],c['stop']+.10);w=1.;im=face(t,o=1.0+.25*k,gap=lp(.5+.4*heave(t),.95 if heave(t)>.4 else .35,k),blue=.35*k,pale=.35*k,g=(0,0) if t<.8 else (.16*ss(t,.8,.95),0));dx,dy=shake(t-c['stop'],6)
    v,p=view(im,*[a+b for a,b in zip(keys(t,[(-1,(150,214,1.11)),(0,(150,214,1.12)),(c['stop'],(150,212,1.17)),(c['stop']+.12,(150,208,1.30)),(c['why'],(150,210,1.36))]),(dx,dy,0))]);
    if t>c['stop']:redge(v,t,6)
    return v
def scene(t):
    if t<c['why']:v=hook(t);LB(v,t,.10,c['why']-.04,'HER WHEEZING','JUST STOPPED',None,RED);return v
    if t<c['bay']:
        a=c['why'];im=runlegs(t);p_=(t*5)%1;v,p=view(im,*keys(t,[(a,(140,318,1.5)),(c['bay'],(150,292,1.26))]));LB(v,t,a+.05,c['listen']-.05,'SO WHY IS THE','DOCTOR RUNNING?',None,RED);return v
    if t<c['listen']:
        a=c['bay'];q=ss(t,a-.15,c['listen']);im=bedscene(t,heave(t),lp(290,222,q),env);v,p=view(im,*keys(t,[(a,(166,238,1.11)),(c['listen'],(156,232,1.17))]));LB(v,t,c['why']+.05,c['listen']-.05,'SO WHY IS THE','DOCTOR RUNNING?',None,RED);redge(v,t);return v
    if t<c['whist']:
        a=c['listen'];im=chest(t,.8,hot=1.);q=ss(t,a,a+.22);stetho(im,int(lp(330,112,q)),int(lp(180,318,q)),t,ss(t,a+.2,a+.28))
        for j in range(3):
            p=(t*1.6+j/3)%1
            if q>.95:cv2.circle(im,(112,318),int(40+70*p),(60,30,6),4);cv2.circle(im,(112,318),int(40+70*p),AMB,2)
        v,p=view(im,*keys(t,[(a,(150,300,1.16)),(c['whist'],(132,312,1.42))]));LB(v,t,a+.02,c['whist']-.02,'LISTEN','',None,GOLD);return v
    if t<c['sounds']:
        a=c['whist'];im=pipescene(t,.80,0,1.,.6);m=lp(a,c['sounds'],.5);v,p=view(im,*keys(t,[(a,(176,230,1.75)),(a+.5,(150,238,1.30)),(m+.3,(150,238,1.26)),(c['sounds'],(134,234,1.48))]));LB(v,t,a+.12,m,'THAT WHISTLE','IS AIR',p(96,232),GOLD);LB(v,t,m+.04,c['sounds']-.05,'SQUEEZED THROUGH','A NARROW PIPE',p(158,236),GOLD);return v
    if t<c['means']:
        a=c['sounds'];v,p=view(face(t),*keys(t,[(a,(150,224,1.14)),(c['means'],(150,206,1.34))]));LB(v,t,a+.04,c['means']-.05,'IT SOUNDS BAD','');return v
    if t<c['watch']:
        a=c['means'];im=chest(t,1.);v,p=view(im,*keys(t,[(a,(150,290,1.42)),(c['watch'],(150,282,1.14))]));LB(v,t,a+.04,c['watch']-.05,'BUT IT MEANS','AIR IS MOVING',None,GRN);return v
    if t<c['isnt']:
        a=c['watch'];s=key1(t,RS);n=c['noth'];fl=key1(t,[(a,1),(c['muc'],.75),(c['loud'],.45),(n-.02,.3),(n,0)]);im=ringscene(t,s,flow=fl)
        if c['mus']+.02<t<c['mus']+.85:squeeze(im,t,lp(126,106,ss(t,c['mus'],c['mus']+.7)))
        if c['loud']<t<n:
            L_=env(t)
            for j in range(4):p=(t*2.2+j/4)%1;R=int(14+150*p);cv2.circle(im,(150,214),R,(60,30,6),4);cv2.circle(im,(150,214),R,AMB if p<.6 else (180,110,40),2 if p>.4 else 3)
        if t>n:im=(im*np.array([.62,.60,.80])).astype(np.uint8);r=np.random.default_rng(3).random((16,3));[fly(im,AIRB[2],150+(116+24*b)*math.cos(6.283*a_)+2*math.sin(t*6+9*b),214+(116+24*b)*math.sin(6.283*a_)+2*math.cos(t*5+7*b)) for a_,b,_ in r[:0]]
        jit=1.6*env(t) if c['loud']<t<n else 0;v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,204,1.9)),(a+.6,(150,204,1.12)),(c['lin'],(150,206,1.14)),(c['lin']+.8,(150,208,1.28)),(c['muc']+.2,(150,208,1.32)),(c['loud'],(150,212,1.50)),(n-.03,(150,212,1.78)),(n+.10,(150,208,1.42)),(c['isnt'],(150,206,1.30))]),(jit*math.sin(t*71),jit*math.cos(t*59),0))])
        LB(v,t,a+.05,c['mus']-.03,'NOW WATCH','THE PIPE',None,BLU);LB(v,t,c['mus'],c['lin']-.05,'MUSCLE','TIGHTENS',p(150+92,214-30),RED);LB(v,t,c['lin'],c['muc']-.05,'LINING','SWELLS',p(150+38,214+30),RED);LB(v,t,c['muc'],c['loud']-.05,'MUCUS FILLS',"WHAT'S LEFT",p(152,222),(150,170,40));LB(v,t,c['loud'],n-.05,'THE WHISTLE','GETS LOUDER',None,GOLD);LB(v,t,n+.10,c['isnt']-.04,'THEN NOTHING','',None,RED)
        if t>n:redge(v,t,4)
        return v
    if t<c['noair']:
        a=c['isnt'];im=face(t,o=blink(t,.95),blue=.45,pale=.35,gap=lp(.2,.7,heave(t)));v,p=view(im,*keys(t,[(a,(150,214,1.16)),(c['noair'],(150,200,1.28))]));q=t-a+.02;z=card(v,q,"SHE'S GETTING",'BETTER',340);cross(v,q-.42,*z);return v
    if t<c['look']:
        a=c['noair'];im=pipescene(t,1.,1.,0);b=a+.95;v,p=view(im,*keys(t,[(a,(196,230,1.55)),(c['look'],(160,236,1.20))]));LB(v,t,a+.05,b-.03,'NO AIR MOVES','',p(172,230),RED);LB(v,t,b,c['look']-.05,'SO THERE IS','NO SOUND',None,RED);redge(v,t,4);return v
    if t<c['paper'] or c['should']<=t<c['tired']:
        a=c['look'];f=c['first'];n=c['now'];s2=t>=c['should'];ld=key1(t,[(a,.5),(f,.5),(f+1.2,.22),(n,.22),(n+1.2,.62),(c['should'],.72),(c['tired'],.86)]);fw=key1(t,[(a,.15),(f,.2),(f+.3,1.),(n,1.),(n+.5,.12),(99,.10)])
        im=blood(t,ld,fw,1.6 if f<t<n else .8);v,p=view(im,*(keys(t,[(a,(150,330,1.9)),(f,(150,300,1.30)),(f+.5,(150,236,1.12)),(n,(150,240,1.14)),(n+.4,(150,300,1.36)),(c['paper'],(150,306,1.48))]) if not s2 else keys(t,[(c['should'],(150,300,1.30)),(c['tired'],(150,308,1.50))])))
        co2bar(v,t,co2v(t),ghost=s2,u=ss(t,a+.15,a+.35) if not s2 else 1)
        LB(v,t,a+.05,f-.04,'LOOK AT','HER BLOOD',None,RED);LB(v,t,f,c['low']-.55,'FAST BREATHING','AT FIRST',None,GRN);LB(v,t,c['low']-.50,n-.04,'BLOWS AWAY','CARBON DIOXIDE',None,GRN);LB(v,t,n,c['paper']-.03,"NOW IT'S NORMAL",'',None,GOLD);LB(v,t,c['should'],c['tired']-.04,'IT SHOULD','BE LOW',None,GRN);return v
    if t<c['fight']:
        a=c['paper'];im=slipscene(t,t-a-.12);v,p=view(im,*keys(t,[(a,(150,214,1.11)),(c['fight'],(150,216,1.19))]));LB(v,t,a+.10,c['fight']-.05,'LOOKS GOOD','ON PAPER',None,GRN);return v
    if t<c['should']:
        a=c['fight'];im=face(t,blue=.45,pale=.3,o=blink(t,1.05),gap=lp(.4,1.,heave(t)),down=58);dy=-7*heave(t);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,250,1.12)),(c['should'],(150,214,1.30))]),(0,dy,0))]);LB(v,t,a+.05,c['should']-.05,"SHE'S FIGHTING",'FOR EVERY BREATH');co2bar(v,t,co2v(t));return v
    if t<c['quiet']:
        a=c['tired'];h=c['high'];k=key1(t,[(a,0),(a+1.1,4.6),(h,5.),(h+.8,8),(99,8)]);k=cl(k+.5*math.sin(t*2.2),0,8);o=key1(t,[(a,.95),(a+.5,.55),(a+.75,.75),(a+1.3,.40),(h,.42),(h+.7,.06),(99,0)]);d=ss(t,h,h+.8);im=WARD.copy();motes(im,t);her(im,'nod',k,o,.5*(1-d),lp(.3,.15,d),lp(.5,1.,d),lp(.35,.65,d),dim=.5*d,dy=44)
        if d>0:im[:]=np.where((im==WARD).all(-1)[...,None],(WARD*(1-.4*d)).astype(np.uint8),im)
        v,p=view(im,*keys(t,[(a,(150,226,1.24)),(h,(152,226,1.13)),(c['quiet'],(152,246,1.30))]));co2bar(v,t,co2v(t));LB(v,t,a+.05,h-.05,'NORMAL MEANS',"SHE'S TIRED",None,GOLD);LB(v,t,h,c['quiet']-.05,'HIGH MEANS',"SHE'S LOSING")
        if t>h:redge(v,t,6)
        return v
    if t<c['oxy']:
        v=tiles(t);LB(v,t,c['three'],c['bad']-.03,'3 GOOD SIGNS?','',None,GRN,370);LB(v,t,c['bad']+.02,c['oxy']-.05,'ALL BAD','',None,RED,370)
        if t>c['bad']+.4:redge(v,t,6)
        return v
    if t<c['inh']:
        a=c['oxy'];im=WARD.copy();motes(im,t);b=1.5*(1-math.cos(t*5));her(im,'ok',b,blink(t,.62),.6,0,.35,.25);dy=int(round(lp(60,0,ss(t,a+.04,a+.24))));
        mask(im,'ok',int(round(b)),t,dy=dy);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['inh'],(150,226,1.24))]));LB(v,t,a+.04,c['inh']-.04,'OXYGEN','',None,GRN);return v
    if t<c['ster']:
        a=c['inh'];pf=[a+.14,c['ag1']+.06,c['ag2']+.06];im=spacerscene(t,pf,c['ag1']-.10<t<c['ag2']-.14);dx,_=shake(t-max([x for x in pf if x<=t] or [-9]),4);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(170,206,1.34)),(c['ag1'],(150,214,1.11)),(c['ster'],(146,214,1.15))]),(0,dx,0))])
        LB(v,t,a+.04,c['ag1']-.03,'INHALERS','',None,GRN);LB(v,t,c['ag1'],c['ster']-.04,'AGAIN','AND AGAIN',None,GRN)
        for i,x in enumerate(pf):
            if t>x:u=ss(t,x,x+.12);cx=106+i*30;cv2.circle(v,(cx,94),int(11*u)+2,OL,-1);cv2.circle(v,(cx,94),int(11*u),GR,-1);cv2.circle(v,(cx-3,91),2,(255,255,255),-1)
        return v
    if t<c['mag']:
        a=c['ster'];n=c['snow']-.28;im=packscene(t,t-n);dx,dy=shake(t-n,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(130,226,1.24)),(n,(116,226,1.36)),(c['mag'],(150,214,1.18))]),(dx,dy,0))]);LB(v,t,a+.04,c['mag']-.04,'STEROIDS','NOW',None,(174,46,152));return v
    if t<c['call']:
        a=c['mag'];b=c['vein'];im=dripscene(t);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(b-.1,(150,206,1.18)),(c['call'],(126,286,1.32))]));LB(v,t,a+.04,b-.03,'MAGNESIUM','',None,(130,90,220));LB(v,t,b,c['call']-.04,'MAGNESIUM','INTO THE VEIN',None,(130,90,220));return v
    if t<c['back']:
        a=c['call'];rg_=1 if (t*2.6)%1<.6 else .1;im=phonescene(t,rg_);v,p=view(im,*keys(t,[(a,(150,214,1.11)),(c['back'],(150,206,1.24))]));LB(v,t,a+.04,c['back']-.04,'CALL','INTENSIVE CARE');return v
    if t<c['moving']:
        a=c['back'];op=ss(t,a+.10,c['good']+.25);im=ringscene(t,0,op,flow=.9*op);
        if env(t)>.1:
            for j in range(4):p=(t*1.8+j/4)%1;R=int(14+150*p);cv2.circle(im,(150,214),R,(4,40,34),4);cv2.circle(im,(150,214),R,GR if p<.6 else (30,140,110),2)
        v,p=view(im,*keys(t,[(a,(150,212,1.7)),(c['moving'],(150,206,1.14))]));LB(v,t,a+.05,c['good']-.04,'IF THE WHEEZE','COMES BACK?',None,GOLD);LB(v,t,c['good'],c['moving']-.04,'GOOD','',None,GRN);
        if 0<t-c['good']<1:tick(v,222,384,17,t-c['good'])
        return v
    if t<c['sil']:
        a=c['moving'];im=chest(t,1.);v,p=view(im,*keys(t,[(a,(150,268,1.13)),(c['sil'],(150,286,1.34))]));LB(v,t,a+.04,c['sil']-.05,"SHE'S MOVING AIR",'',None,GRN);return v
    if t<c['again']:
        a=c['sil'];im=bedscene(t,.15*heave(t,.7),None,env,.7);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['again'],(112,238,1.62))]));LB(v,t,a+.04,c['again']-.04,"SILENCE ISN'T",'RECOVERY');redge(v,t,4);return v
    a=c['again'];im=chest(t,0,sick=.8,infl=.8+.15*math.sin(t*5));q=ss(t,a,a+.24);stetho(im,int(lp(330,112,q)),int(lp(150,268,q)),t,ss(t,a+.2,a+.28))
    v,p=view(im,*keys(t,[(a,(150,270,1.14)),(LOOP,(138,262,1.30))]));LB(v,t,a+.04,LOOP-.03,'LISTEN AGAIN','',None,GOLD);return v
if __name__=='__main__':main('silentchest',frame,DUR,sys.argv)
