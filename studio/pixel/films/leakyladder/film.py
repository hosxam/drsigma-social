import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/leakyladder')
from scen import *
C,DUR=cues('leakyladder',dict(same=('the same',0,-.06),why=('why wont',0,-.06),treat=('theyre all',0,-.12),beh=('the trouble',0,-.10),climb=('blood in',0,-.12),heart=('up to',0,-.05),walk=('so every',0,-.10),calf=('your calf',0,-.10),doors=('and little',0,-.06),cant=('so it',0,-.06),his=('his doors',0,-.12),clot=('an old',0,-.10),barb=('and hes',0,-.10),stand=('he stands',0,-.08),falls=('so the',0,-.10),leans=('and leans',0,-.10),swell=('the skin',1,-.12),brown=('turns brown',0,-.06),starv=('and starves',0,-.08),knock=('then one',0,-.12),opens=('and it',0,-.04),nocr=('no cream',0,.34),hold=('column of',0,-.05),band=('but a',0,-.06),firm=('firm layers',0,-.14),push=('that push',0,-.08),only=('only check',0,-.12),comp=('compare the',0,-.14),low=('far too',0,-.08),dont=('dont squeeze',0,-.08),need=('that leg',0,-.10),good=('if its',0,-.12),wrap=('wrap it',0,-.06),twelve=('not healing',0,-.12),biop=('take a',0,-.10),stop=('stop painting',0,-.12),take=('take the',0,-.12)),tail=1.15)
c=C;C['heal']=c['take']+1.02
CK=['treat','climb','walk','calf','his','barb','falls','leans','starv','knock','nocr','firm','push','only','comp','dont','need','good','wrap','twelve','biop','stop','take','heal']
TL_=(20,150,138);PUP=(130,70,190);VIO=(120,90,220)
HEM=LD('hem');SW=LD('sw');HM0=LD('hem0');INM=LD('inm');WID=LD('wide');CUF=LD('cuff');WRP=LD('wrap');PPL=LD('ppl');PRP=LD('props')
UY=(158,267)     # patch on the close picture, checked below
_u=HEM[-1]['ul'].astype(float);_y,_x=np.nonzero(_u<.5);UX=(float(_x.mean()),float(_y.mean()))
_u=WID['sw'][1]['ul'].astype(float);_y,_x=np.nonzero(_u<.6);UW=(float(_x.mean()),float(_y.mean()))
from scipy.interpolate import PchipInterpolator
ARW=lambda x:PchipInterpolator([-60,0,80,150,220,300,360],[50,48,38,14,34,46,48])(x)
for _d in PPL['arm']:
    _q=_d['im'][20:75,70:112];_k=(_q.min(-1)>120)&(np.arange(42)[None]<26);_q[_k]=np.roll(_q,20,1)[_k] if 0 else (72,20,42)
HB_=dict(im=HB[4][0],m=HB[4][1])
# vein lines in the wide and close pictures, metres -> pixels (same numbers as legs.py)
from scipy.interpolate import CubicSpline
def _rot(y,p):y,p=np.radians([y,p]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
U_=1/.10805035
def prj(cam,P):
    R,c0,s=dict(M=(_rot(62,7),np.array([.236,-.752,.040])*U_,140),W=(_rot(58,7),np.array([.222,-.655,.035])*U_,86))[cam];q=(np.asarray(P,float)*U_-c0)@R.T*s;return np.stack([q[...,0]+150,260-q[...,1]],-1)
def pth(P,n=120):P=np.array(P,float);return CubicSpline(np.linspace(0,1,len(P)),P)(np.linspace(0,1,n))
DEEP=pth([(.232,-.868,.045),(.215,-.848,.006),(.2165,-.818,-.020),(.226,-.76,-.020),(.222,-.66,-.022),(.206,-.55,-.020),(.192,-.45,-.012),(.180,-.36,-.008)]);SKV=pth([(.214,-.868,.085),(.2085,-.842,.045),(.2055,-.812,.026),(.2060,-.76,.024),(.190,-.66,.026),(.158,-.55,.024),(.142,-.45,.014),(.134,-.36,.010)])
PTA=pth([(.180,-.36,.004),(.196,-.45,.0),(.214,-.55,-.010),(.226,-.66,-.012),(.226,-.76,-.012),(.220,-.818,-.012),(.219,-.848,.012),(.232,-.866,.060)]);ATA=pth([(.186,-.37,.010),(.212,-.45,.030),(.232,-.56,.036),(.240,-.68,.036),(.238,-.78,.036),(.232,-.826,.052),(.224,-.848,.085),(.220,-.862,.115)])
DW,SVW,PW_,AW=[prj('W',p) for p in(DEEP,SKV,PTA,ATA)];DMM,SVM=prj('M',DEEP),prj('M',SKV)
def G(t):
    """vein pressure 0..1"""
    return float(np.interp(t,[0,c['beh'],c['climb'],c['calf'],c['his'],c['clot'],c['barb'],c['stand'],c['falls'],c['leans'],c['leans']+.8,c['firm'],c['push']+.7,c['only'],c['only']+.5,c['wrap'],c['twelve'],c['twelve']+.3,c['stop'],c['take'],c['take']+.6,DUR],[.8,.8,.26,.26,.28,.42,.46,.5,.80,.88,.97,.97,.30,.30,.95,.95,.45,.62,.62,.55,.24,.22]))
def gauge(v,t,t0=-9,y=24):
    yy=int(lp(-50,y,ss(t,t0,t0+.16)));w,h=242,42;x=14
    if yy<0:return
    g=G(t)+(.012*math.sin(t*9) if G(t)>.6 else 0);v[yy+3:yy+h+3,x+3:x+w+3]=(8,6,14);v[yy:yy+h,x:x+w]=(22,16,40);v[yy:yy+2,x:x+w]=(150,140,232);txt(v,(x+8,yy+14),'VEIN PRESSURE',VT(32),(232,226,250),'lm');n=20
    for i in range(n):
        a=x+8+i*11.4;on=i<round(g*n);col=(70,214,160) if i<8 else (250,190,60) if i<14 else (240,64,66);v[yy+27:yy+37,int(a):int(a)+9]=col if on else (48,38,74)
        if on:v[yy+27:yy+29,int(a):int(a)+9]=np.minimum(255,np.array(col)+50)
def fallk(t,t0,h=.10):return cl((t-t0+h)/h)
def tubes(im,t,T,ks='abc',X=(52,122,236),Y=(486,498,482),h=.16):
    for k,x,y,t0 in zip(ks,X,Y,T):
        q=t-t0
        if q<-h:continue
        d=PRP[k];f=cl((q+h)/h);yy=lp(-60,y,f*f) if q<0 else y-abs(math.sin(min(q,.32)*9.8))*9*math.exp(-q*7);r=lp(-26,0,f)+ (7*math.exp(-q*8)*math.sin(q*34) if q>0 else 0)
        if q>=0:shadow(im,x+5,y-1,30,7,.7)
        elif f>.2:shadow(im,x+5,y-1,30*f,7*f,.4)
        put(im,d['im'],d['m'],x,yy-54,1.0,r)
        if 0<q<.35:
            for j in range(9):a=math.pi*(j/8.);R=8+80*q;cv2.circle(im,(int(x+R*math.cos(a)*1.2),int(y-R*.28*math.sin(a))),1 if q>.2 else 2,(255,240,206),-1)
def floor(t,sh=True):
    im=FLO.copy();pole(im,262,60,240,t)
    if sh:shadow(im,176,462,130,13,.7)
    r=np.random.default_rng(8)
    for i in range(18):x=(r.uniform(0,W)+t*r.uniform(-5,5))%W;y=(r.uniform(0,330)+t*r.uniform(3,9))%330;im[int(y),int(x)]=(255,250,220)
    return im
def hemf(k,L=None):L=L or HEM;return L[int(round(cl(k)*(len(L)-1)))]
HM0L=[HEM[0]]+HM0+[SW[0]]
def flow(im,P,t,n,sp,col=None,r=1.,mask=None,red=False):
    """cells running along a drawn vessel; sp px-ish per second along the list (0..1)"""
    for i in range(n):
        q=((i/n+t*sp)%1)*(len(P)-1);x,y=P[int(q)]
        if col is None:cv2.circle(im,(int(x),int(y)),3,(40,4,26),-1);cv2.circle(im,(int(x),int(y)),2,(232,60,70) if red else (214,70,140),-1);im[int(y)-1,int(x)-1]=(255,190,200)
def column_in(im,P,k,w=9,t=0.):
    """fill the vein with blood from the ankle up to share k"""
    n=int(len(P)*k);q=np.round(P[:max(2,n)]).astype(np.int32)
    for ww,cc in((w+4,(24,8,50)),(w,(104,20,84)),(w-4,(176,44,112))):cv2.polylines(im,[q],False,cc,max(1,ww))
def wideleg(t,s=1,cells=0,down=0.):
    im=INK.copy();b=WID['in'];d=WID['skin8' if s else 'skin'];return glass(im,d['m'],d['nz'],b)
STEP=[c['calf']+.10,c['calf']+.92,c['cant']+.95]
def pulse(t):
    sq=0.;tr=0.;op=0.
    for a in STEP:
        u=t-a;sq=max(sq,ss(u,0,.18)*(1-ss(u,.44,.66)));tr+=SP*ss(u,.04,.50);op=max(op,ss(u,-.02,.12)*(1-ss(u,.46,.60)))
    return sq,tr,op
def tag(v,x,y,s,col=(22,16,40),fg=(240,236,250)):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;v[y+3:y+31,x+3:x+w+3]=(8,6,14);v[y:y+28,x:x+w]=col;txt(v,(x+w//2,y+15),s,VT(32),fg,'mm')
def lamp(v,x,y,good,t):
    cv2.circle(v,(x,y),19,(10,8,18),-1);cv2.circle(v,(x,y),16,(60,54,80),-1);q=(44,206,130) if good else (240,58,62);cv2.circle(v,(x,y),13,tuple(int(e*.55) for e in q),-1);cv2.circle(v,(x,y),11,q,-1);cv2.circle(v,(x-4,y-4),3,(255,255,255),-1)
    if good:cv2.polylines(v,[np.array([(x-6,y),(x-1,y+5),(x+7,y-5)],np.int32)],False,(6,50,30),3)
    else:v[y-7:y+3,x-1:x+2]=(90,6,14);v[y+5:y+8,x-1:x+2]=(90,6,14)
def bar(v,x,y0,y1,k,col,s):
    v[y0-3:y1+3,x-3:x+25]=(10,8,18);v[y0:y1,x:x+22]=(48,38,74);n=11;h=(y1-y0)/n
    for i in range(n):
        if i<round(k*n):a=int(y1-(i+1)*h)+1;v[a:int(y1-i*h)-1,x+2:x+20]=col;v[a:a+2,x+2:x+20]=np.minimum(255,np.array(col)+60)
ARMB=ramp(np.clip(.55+.06*N3+.02*N1-.10*S_(X_,140,320),0,.99),hx('123038 1c4a54 2e6a74 4c9098 7cb8ba'),.9)
def pair(t,ank_,good=None):
    """arm above, ankle below, a cuff on each"""
    pf=.5+.5*math.sin(t*5);i=min(2,int(pf*2.99));a=ARMB[:280].copy();paste(a,PPL['arm'][i],0,0);x,y=PPL['arm'][i]['cuff'];cv2.polylines(a,[bez([(x+20,y+16),(x+60,y+70),(x+90,y+20),(300,y+40)],14).astype(np.int32)],False,(20,14,30),5);cv2.polylines(a,[bez([(x+20,y+16),(x+60,y+70),(x+90,y+20),(300,y+40)],14).astype(np.int32)],False,(120,110,150),2)
    top=cv2.warpAffine(a,np.float32([[1/1.0,0,4],[0,1/1.0,28]]),(VW,214),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
    im=CLIN.copy();shadow(im,150,447,100,8,.6);leg(im,CUF[i],.75,.0,1.);cx,cy=UW[0]-4,UW[1]-58;P=bez([(cx+30,cy),(cx+80,cy+40),(cx+90,cy-60),(300,cy-30)],14).astype(np.int32);cv2.polylines(im,[P],False,(20,14,30),5);cv2.polylines(im,[P],False,(150,130,190),2);bot,p=view(im,152,352,1.12)
    v=np.zeros((VH,VW,3),np.uint8);v[:206]=top[:206];v[206:]=bot[98:98+VH-206];v[204:209]=(18,14,28);v[205:208]=(246,241,226)
    tag(v,14,28,'ARM');tag(v,14,216,'ANKLE');bar(v,232,60,190,.82+.02*math.sin(t*6),(90,170,250),'');bar(v,232,250,350 if 0 else 380,ank_+.02*math.sin(t*6+1),(70,214,160) if ank_>.6 else (240,64,66),'')
    return v
def cal(v,q,n0=1,n1=12,x=150,y=84):
    """tear-off week calendar"""
    k=cl(q/.95);n=int(min(n1,n0+(n1-n0)*k+.001));w,h=104,112;v[y+5:y+h+5,x+5:x+w+5]=(v[y+5:y+h+5,x+5:x+w+5]*.4).astype(np.uint8);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+30,x:x+w]=(200,48,56);cv2.rectangle(v,(x-1,y-1),(x+w,y+h),(24,16,28),2);txt(v,(x+w//2,y+16),'WEEK',VT(32),(255,240,230),'mm');txt(v,(x+w//2,y+72),str(n),VT(48),(24,18,34),'mm')
    for xx in(x+22,x+w-24):v[y-8:y+6,xx:xx+4]=(210,214,224);v[y-8:y+6,xx+4:xx+5]=(24,16,28)
    f=((n0+(n1-n0)*k)%1)
    if 0<k<1:
        yy=y+30+int(70*f);P=np.array([(x+4,y+30),(x+w-4,y+30),(x+w+int(18*f),yy+30),(x+int(20*f),yy+36)]).astype(np.int32);cv2.fillPoly(v,[P],(232,224,204));cv2.polylines(v,[P],True,(24,16,28),1)
def wr(t,k):
    """k 0..1 white layer, 1..2 firm layer"""
    L=WRP['p'] if k<1 else WRP['b'];i=int(round((k if k<1 else k-1)*(len(L)-1)));return L[min(i,len(L)-1)]
def clin(t,d,br=.9,ul=1.,dress=0.):
    im=CLIN.copy();shadow(im,152,447,100,8,.6);leg(im,d,br,ul,dress);r=np.random.default_rng(8)
    for i in range(16):x=(r.uniform(0,W)+t*r.uniform(-5,5))%W;y=(r.uniform(0,290)+t*r.uniform(3,9))%290;im[int(y),int(x)]=(255,255,246)
    return im
def rolldraw(im,x,y,t,sc=.6):d=PRP['roll'];put(im,d['im'],d['m'],x,y,sc,-t*420%360)
# ---------------------------------------------------------------- the film
def frame(t):
    U=lambda a,b:ss(t,a,b)
    if t<c['treat']:
        k=U(1.02,1.74);im=floor(t);d=hemf(k);leg(im,d,1.,1.);tubes(im,t,(.10,.40,.72));sx=sy=0
        for a in(.10,.40,.72):
            if 0<t-a<.4:e=shake(t-a,4);sx+=e[0];sy+=e[1]
        if t>c['why']:glow(im,*UX,44+5*math.sin(t*9),(255,120,110),.45)
        cx,cy,z=keys(t,[(0,(140,300,1.13)),(1.0,(142,300,1.13)),(1.8,(146,296,1.18)),(c['same']+.5,(124,300,1.45)),(c['why'],(122,300,1.5)),(c['treat'],(116,296,1.75))]);v,p=view(im,cx+sx,cy+sy,z)
        LB(v,t,.10,c['same']-.02,'THREE CREAMS','EIGHT MONTHS',None,GOLD,34);LB(v,t,c['same'],c['why']-.02,'THE SAME HOLE','ABOVE HIS ANKLE',None,RED,34);LB(v,t,c['why'],c['treat']-.01,"WHY WON'T","IT CLOSE?",None,RED,34)
    elif t<c['climb']:
        a=c['treat'];q=t-a;im=floor(t);d=HEM[-1];leg(im,d,1.,1.)
        if t<c['beh']:
            # a dab of every cream lands on the skin and is smeared
            for j,(col,dx,dy) in enumerate((((255,206,150),-9,-10),((178,232,226),12,-2),((250,196,222),-2,12))):
                g=q-.10-j*.30
                if g>0:
                    R=10*ss(g,0,.12);x,y=UX[0]+dx,UX[1]+dy;cv2.ellipse(im,(int(x),int(y)),(int(R*1.25)+1,int(R)+1),20*j,0,360,(70,40,50),-1);cv2.ellipse(im,(int(x),int(y)),(int(R*1.25),int(R)),20*j,0,360,col,-1);cv2.ellipse(im,(int(x-3),int(y-3)),(int(R*.5),int(R*.3)),20*j,0,360,(255,255,250),-1)
            j=min(2,int(max(0,q-.05)/.30));g=(q-.05-j*.30)/.30 if q<.95 else 1+(q-.95)*3;dd=PRP['abc'[j]];e=26*abs(1-2*cl(g)) if q<.95 else 26+90*(q-.95);put(im,dd['im'],dd['m'],UX[0]+(-9,12,-2)[j]+42+e*.6,UX[1]+(-10,-2,12)[j]-40-e,.92,-138+90)
            v,p=view(im,*keys(t,[(a,(118,284,1.65)),(c['beh'],(122,280,1.8))]));LB(v,t,a+.03,c['beh']-.02,'ALL TREATING','THE SKIN',None,GOLD,366)
        else:
            q=t-c['beh'];g=INK.copy();s=INM['s'];g=glass(g,s['m'],s['nz'],INM['b']);
            for P,n in((DMM,16),(SVM,13)):flow(g,P[8:],t,n,-.05)
            R=q*330;m=np.hypot(X_-UX[0],Y_-UX[1])+8*N2<R;im[m]=g[m];e=np.abs(np.hypot(X_-UX[0],Y_-UX[1])+8*N2-R)<2.5;im[e]=(236,226,255)
            v,p=view(im,*keys(t,[(c['beh'],(122,280,1.8)),(c['climb'],(136,262,1.42))]));LB(v,t,c['beh']+.03,c['climb']-.02,'THE TROUBLE IS','BEHIND IT',p(*DMM[44]) if q>.55 else None,VIO,366)
    elif t<c['walk']:
        d=PPL['stand'];im=BIG.copy();ox,oy=15,GY+2-412
        k=U(c['climb']+.02,c['climb']+.3);im=np.where((DM<k)[...,None],(im*.50+np.array([10,6,34])*.5).astype(np.uint8),im).astype(np.uint8);shadow(im,152,GY,62,9,.6);paste(im,d,ox,oy)
        R=pth(np.array(d['route'])+[ox,oy],240);h=R[-1];beat=max(0,math.sin(t*7.6))**3;pr=ss(t,c['climb']+.1,c['heart']+.55)
        q=np.round(R).astype(np.int32)
        for w,cc in((12,(236,232,255)),(9,(16,8,46)),(6,(70,74,190)),(2,(150,160,240))):cv2.polylines(im,[q],False,cc,w)
        n=max(2,int(240*pr))
        for w,cc in((6,(140,26,100)),(3,(240,96,150))):cv2.polylines(im,[q[:n]],False,cc,w)
        put(im,HB_['im'],HB_['m'],h[0]+4,h[1]+12,.20*(1+.07*beat),0);
        x,y=R[n-1];glow(im,x,y,26,(255,150,190),1.1)
        for i in range(16):
            z=(i/16+t*.30)%1
            if z<pr:M.spr(im,RCB[int(i+t*4)%8],*R[int(z*239)]) if 0 else cv2.circle(im,tuple(int(e) for e in R[int(z*239)]),2,(255,206,220),-1)
        if t>c['heart']+.5:rr=int(20+70*((t-c['heart']-.5)%.8));cv2.circle(im,(int(h[0]+4),int(h[1]+10)),rr,(255,140,150),1)
        cy=lp(R[0][1]-30,h[1]+20,pr);v,p=view(im,150,cy,lp(2.0,1.5,pr));gauge(v,t,c['climb']);LB(v,t,c['climb']+.05,c['heart']-.02,'BLOOD IN THE LEG','HAS TO CLIMB',None,VIO,366);LB(v,t,c['heart'],c['walk']-.02,'ALL THE WAY UP','TO THE HEART',None,RED,366)
    elif t<c['calf']:
        q=t-c['walk'];w=PPL['walk'];n=len(w);d=w[int(q/.86*n)%n];o=int(-q*150)%(2*W);im=STRIP[:,(np.arange(W)+o)%(2*W)].copy();x=34;y=GY+2-d['low'];shadow(im,152,GY+2,56,8,.6);paste(im,d,x,y);L=np.array(d['leg'])+[x,y];k=ss(q,.1,.4)
        P=pth(L[:4],40);qq=np.round(P).astype(np.int32)
        for ww,cc in((9,(16,8,46)),(6,(78,84,206)),(2,(170,176,250))):cv2.polylines(im,[qq],False,cc,ww)
        for i in range(6):z=(i/6+t*.9)%1;a=P[int(z*39)];cv2.circle(im,(int(a[0]),int(a[1])),2,(255,120,170),-1)
        m=P[24];glow(im,m[0],m[1],24+8*math.sin(t*14),(255,110,90),.75);v,p=view(im,*keys(t,[(c['walk'],(152,330,1.3)),(c['calf'],(160,360,1.75))]));gauge(v,t);LB(v,t,c['walk']+.03,c['calf']-.02,'EVERY TIME','YOU WALK',None,TL_,366)
    elif t<c['his']:
        sq,tr,op=pulse(t);Y0=390;im=ladder(t,Y0,tr,sq,op);v,p=view(im,*keys(t,[(c['calf'],(150,260,1.13)),(c['doors'],(150,262,1.2)),(c['doors']+.5,(150,316,1.75)),(c['cant'],(150,316,1.8)),(c['cant']+.7,(150,290,1.45)),(c['his'],(150,280,1.3))]))
        if sq>.15:
            for y in(170,300):
                for s in(-1,1):
                    a=p(150+s*(112-14*sq),y);arrow(v,a[0],a[1],-s,0,1.1)
        if op<.2 and c['doors']<t<c['cant']+.9:
            yv=VY[3]-Y0-78;x,y=p(150,yv);u=(t-c['doors']-.44)
            if 0<u<.45:cv2.circle(v,(x,y),int(10+110*u),(255,240,214),2)
        if t>c['cant'] and op<.2:      # blood leans on the shut doors
            for s in(-1,1):a=p(150+s*24,VY[3]-Y0-104+6*math.sin(t*9));arrow(v,a[0],a[1],0,1,.8,(214,150,226))
        gauge(v,t);LB(v,t,c['calf']+.03,c['doors']-.02,'YOUR CALF','SQUEEZES IT UP',None,RED,366);LB(v,t,c['doors'],c['cant']-.02,'LITTLE DOORS','SHUT BEHIND IT',None,GOLD,366);LB(v,t,c['cant'],c['his']-.02,"SO IT CAN'T",'FALL BACK',None,TL_,366)
    elif t<c['barb']:
        q=t-c['his'];Y0=390
        if t<c['clot']:
            im=ladder(t,Y0,-60*q-70*q*q,0,0,broken=1.);v,p=view(im,*keys(t,[(c['his'],(150,300,1.9)),(c['clot'],(150,290,1.35))]));LB(v,t,c['his']+.03,c['clot']-.02,'HIS DOORS','ARE BROKEN',None,RED,366)
        else:
            u=t-c['clot'];k=1.12*ss(u,.0,.22)*(1-ss(u,.55,1.15));im=ladder(t,Y0,0 if k>.3 else -40*u,0,0,broken=1. if u>.5 else 0.,clot=k if k>.05 else 0,dens=.8)
            v,p=view(im,*keys(t,[(c['clot'],(150,250,1.25)),(c['barb'],(150,270,1.5))]));LB(v,t,c['clot']+.03,c['barb']-.02,'AN OLD CLOT','DID THAT',None,RED,366)
        gauge(v,t)
    elif t<c['falls']:
        im=BIG.copy();h=9+9.*ss(t,c['barb']+.2,c['falls']);clock(im,256,86,h,23);w=PPL['shop'];d=w[int(t*9)%len(w)];shadow(im,120,GY-2,120,10,.6);paste(im,d,0,GY-408);r=np.random.default_rng(int(t*9)//2)
        for i in range(12):   # falling hair
            z=(t*1.3+i*.37)%1;x=100+((i*17)%34)-14+6*math.sin(i+t*4);y=GY-330+z*220;cv2.line(im,(int(x),int(y)),(int(x+3),int(y+2)),(170,176,186),1) if z<.95 else 0
        v,p=view(im,*keys(t,[(c['barb'],(170,204,1.22)),(c['stand'],(168,206,1.20)),(c['stand']+.35,(165,212,1.13)),(c['falls']-.35,(168,213,1.14)),(c['falls'],(196,340,1.55))]));gauge(v,t);LB(v,t,c['barb']+.03,c['stand']-.02,"HE'S A BARBER",'',None,GOLD,366);LB(v,t,c['stand'],c['falls']-.02,'HE STANDS','ALL DAY',None,RED,366)
    elif t<c['leans']:
        q=t-c['falls'];Y0=lp(20,1000,cl(q/(c['leans']-c['falls']))**1.3);im=ladder(t,Y0,-520*q-150*q*q,0,0,broken=1.)
        for i in range(10):x=150+((i*37)%90)-45;y=((i*71+t*900)%600)-40;cv2.line(im,(int(x),int(y)),(int(x),int(y+26)),(226,120,176),1)
        v,p=view(im,150,260,1.14);[arrow(v,x,150+((t*260+j*60)%180),0,1,1.1) for j,x in enumerate((112,158))];gauge(v,t);LB(v,t,c['falls']+.03,c['leans']-.02,'THE BLOOD FALLS','STRAIGHT DOWN',None,RED,366)
    elif t<c['swell']:
        q=t-c['leans'];im=wideleg(t);
        for P in(DW,SVW):column_in(im,P,1.,9,t);flow(im,P,t,14,-.35*max(.15,1-q*.7))
        g=ss(q,.05,.6);glow(im,UW[0]+4,UW[1]+6,30+34*g+4*math.sin(t*11),(255,56,70),1.15*g);v,p=view(im,*keys(t,[(c['leans'],(140,270,1.13)),(c['swell'],(134,330,1.6))]))
        for j in range(3):x,y=p(DW[60][0]+22,DW[60][1]-70+j*36+((t*60)%30));arrow(v,x,y,0,1,1.05,(240,96,150))
        gauge(v,t);LB(v,t,c['leans']+.03,c['swell']-.02,'AND LEANS ON','HIS ANKLE',None,RED,366)
    elif t<c['starv']:
        s=ss(t,c['swell']+.05,c['brown']);i=int(round(s*4));b=1.1*ss(t,c['brown']-.05,c['starv']-.1);im=floor(t);leg(im,SW[i],b,0);v,p=view(im,*keys(t,[(c['swell'],(116,280,1.35)),(c['brown'],(112,280,1.5)),(c['starv'],(108,284,1.75))]))
        if s<1:
            for sd in(-1,1):x,y=p(UX[0]+sd*(46+8*s),UX[1]+6);arrow(v,x+sd*8*math.sin(t*12),y,sd,0,1.,(120,190,240))
        gauge(v,t);LB(v,t,c['swell']+.03,c['brown']-.02,'THE SKIN','SWELLS',None,CY,366);LB(v,t,c['brown'],c['starv']-.02,'TURNS','BROWN',None,GOLD,366)
    elif t<c['knock']:
        k=ss(t,c['starv'],c['starv']+.45);im=starve(t*1.4,k);v,p=view(im,*keys(t,[(c['starv'],(150,270,1.2)),(c['knock'],(150,240,1.45))]));gauge(v,t);LB(v,t,c['starv']+.02,c['knock']-.02,'AND STARVES','NO OXYGEN' if 0 else '',None,PUP,366)
    elif t<c['nocr']:
        hit=c['knock']+.72;q=t-hit;im=floor(t);leg(im,SW[3],1.,ss(t,c['opens']+.02,c['opens']+.35))
        x=lp(-70,UX[0]-15,cl((t-c['knock']-.42)/.30)**2) if q<0 else UX[0]-15-120*ss(q,.05,.6)            # foot plate of the chair swings in
        y=int(UX[1]);xx=int(x)
        for a,b_,pal in((y-9,y+9,'141a28 34405a 667894 a2b2c6 dce6ee ffffff'),):
            if xx>0:
                s=slice(a,b_),slice(0,min(W,xx));im[s]=ramp(np.clip(.95-.045*(Y_[s]-a),0,.99),hx(pal),.7);im[a-1:a+1,0:xx]=(20,20,34);im[b_-1:b_+1,0:xx]=(20,20,34);im[a:b_,max(0,xx-3):xx+3]=(40,34,50)
        if 0<=q<.30:
            for j in range(8):an=j*math.pi/4+.3;cv2.line(im,(int(UX[0]-6+math.cos(an)*(6+60*q)),int(y+math.sin(an)*(6+60*q))),(int(UX[0]-6+math.cos(an)*(14+80*q)),int(y+math.sin(an)*(14+80*q))),(255,236,150),2)
        sx,sy=shake(q,5) if q>0 else (0,0);v,p=view(im,*[m+n for m,n in zip(keys(t,[(c['knock'],(112,290,1.40)),(c['opens'],(112,284,1.55)),(c['nocr'],(114,280,1.85))]),(sx,sy,0))]);gauge(v,t);LB(v,t,c['knock']+.05,c['opens']-.02,'ONE SMALL','KNOCK',None,GOLD,366);LB(v,t,c['opens'],c['nocr']-.02,'IT OPENS','',None,RED,366)
    elif t<c['firm']:
        q=t-c['nocr'];b=t-c['band'];s=ss(q,.12,.85);yb=lp(300,398,s) if b<0 else lp(398,250,ss(b,.22,.95));im=column(t,yb,0)
        cr=PRP['crush'][int(round(s*6))]
        if b<.35:
            sl=max(0,b)*900;shadow(im,150+sl,458,44,8,.6);put(im,cr['im'],cr['m'],150+sl,452-54,1.35 if 0 else 1.1,-sl*.4)
        if b>0:
            x=lp(-60,150,ss(b,.05,.42));g=ss(b,.22,.95);shadow(im,x,458,66,9,.7);d=PRP['roll'];put(im,d['im'],d['m'],x,lp(404,378,g),lp(1.0,1.42,g),-360*(1-ss(b,.05,.42)))
            if g>.05:
                for sd in(-1,1):pass
        sx,sy=(1.5*math.sin(t*40)*s*(b<0),0);v,p=view(im,150+sx,lp(262,280,s),1.13)
        if q>.0 and b<0:
            bx=card(v,q-.05,'A NEW','CREAM',150);w=t-c['nocr']-.80
            if w>0:cross(v,w,*bx)
        if b>.3:[arrow(v,135+sd*92,lp(300,250,ss(b,.22,.95)),0,-1,1.3,(70,226,200)) for sd in(-1,1)]
        gauge(v,t);LB(v,t,c['nocr']+.05,c['band']-.02,"CAN'T HOLD UP",'A COLUMN OF BLOOD',None,RED,80);LB(v,t,c['band']+.02,c['firm']-.02,'BUT A BANDAGE','CAN',None,TL_,80)
    elif t<c['push']:
        q=(t-c['firm'])/(c['push']-c['firm']);k=2*cl(q*1.02);d=wr(t,min(1.999,k));im=clin(t,d,.9,1. if k<.35 else 0,1.);v,p=view(im,*keys(t,[(c['firm'],(152,350,1.6)),(c['push'],(150,270,1.13))]));f=k if k<1 else k-1;yy=lp(400,120,f)
        P=p(178 if f<.35 else 142,yy);x,y=P;d=PRP['roll'];kk=p;put(v,d['im'],d['m'],int(cl(x+46,40,236)),int(y),.55,-t*500%360) if f<.98 else 0
        gauge(v,t);LB(v,t,c['firm']+.05,c['push']-.02,'FIRM LAYERS','UP THE LEG',None,TL_,366)
    elif t<c['only']:
        q=t-c['push'];im=ladder(t,390,260*q+120*q*q,.20+.35*ss(q,.0,.5),0,broken=1.,wrapk=ss(q,-.1,.45));v,p=view(im,150,260,lp(1.14,1.25,ss(q,0,1)));[arrow(v,135+s*(100-10*ss(q,.1,.5)+4*math.sin(t*12)),y,-s,0,1.3) for s in(-1,1) for y in(140,250,340)];arrow(v,135,300-((t*160)%130),0,-1,1.3,(70,226,200));gauge(v,t);LB(v,t,c['push']+.03,c['only']-.02,'LAYERS THAT','PUSH BACK',None,TL_,366)
    elif t<c['comp']:
        q=t-c['only'];im=wideleg(t,0);z=ss(q,.1,.9)
        for P,w in((AW,7),(PW_,7)):
            n=max(2,int(len(P)*z));g=np.round(P[:n]).astype(np.int32);pu=int(2*max(0,math.sin(t*7.5))**3)
            for ww,cc in((w+4+pu,(40,4,14)),(w+pu,(196,34,44)),(2,(255,140,120))):cv2.polylines(im,[g],False,cc,ww)
            for i in range(9):
                u=(i/9+t*.55)%1
                if u<z:x,y=P[int(u*(len(P)-1))];cv2.circle(im,(int(x),int(y)),2,(255,220,200),-1)
        v,p=view(im,*keys(t,[(c['only'],(150,200,1.4)),(c['comp'],(156,330,1.3))]));gauge(v,t) if q<.0 else None;LB(v,t,c['only']+.03,c['comp']-.02,'FIRST CHECK','THE ARTERIES',p(*PW_[60]) if q>.7 else None,RED,34 if 0 else 366)
    elif t<c['dont']:
        k=lp(.80,.22,ss(t,c['low'],c['low']+.40));v=pair(t,k)
        if t>c['low']+.3:lamp(v,206,236,False,t);edge(v,(200,34,46)) if 0 else None
        LB(v,t,c['comp']+.03,c['low']-.02,'COMPARE ANKLE','WITH ARM',None,TL_,376);LB(v,t,c['low'],c['dont']-.02,'ANKLE FAR','TOO LOW?',None,RED,376)
    elif t<c['need']:
        q=t-c['dont'];im=clin(t,WRP['b'][-1],0,0,0);im=(im*.8).astype(np.uint8);v,p=view(im,*keys(t,[(c['dont'],(150,280,1.13)),(c['need'],(150,290,1.22))]))
        cross(v,q-.08,46,96,170,250);lamp(v,232,52,False,t);LB(v,t,c['dont']+.02,c['need']-.02,"DON'T","SQUEEZE",None,RED,366)
    elif t<c['good']:
        q=t-c['need'];im=ART.copy();y0=260
        for i in range(9):
            x=((i/9+t*.16)%1)*340-20;w=float(ARW(x));a=((i*37)%11/5.5-1)*max(0,w-10);M.spr(im,RB[0][int(i+t*3)%8],x,y0+a)
        be=max(0,math.sin(t*7.5))**3;glow(im,20+260*((t*1.2)%1),y0,30,(255,120,100),.5)
        v,p=view(im,*keys(t,[(c['need'],(110,262,1.2)),(c['good'],(176,262,1.55))]));lamp(v,232,52,False,t);LB(v,t,c['need']+.03,c['good']-.02,'THAT LEG NEEDS','EVERY DROP',None,RED,366)
    elif t<c['wrap']:
        v=pair(t,lp(.22,.86,ss(t,c['good'],c['good']+.35)));lamp(v,206,236,True,t) if t>c['good']+.28 else None;LB(v,t,c['good']+.02,c['wrap']-.02,"IF IT'S GOOD",'',None,TL_,386)
    elif t<c['twelve']:
        q=(t-c['wrap'])/(c['twelve']-c['wrap']-.12);d=wr(t,min(1.999,.9+1.1*cl(q)));im=clin(t,d,.9,0,1.);v,p=view(im,150,270,1.14);gauge(v,t,c['wrap']);LB(v,t,c['wrap']+.01,c['twelve']-.02,'WRAP IT','',None,TL_,366)
    elif t<c['biop']:
        q=t-c['twelve'];im=clin(t,WID['sw'][1],1.,1.);v,p=view(im,*keys(t,[(c['twelve'],(168,350,1.5)),(c['biop'],(172,356,1.72))]));cal(v,q,1,12,146,86);LB(v,t,c['twelve']+.02,c['biop']-.02,'NOT HEALING','AFTER 12 WEEKS?',None,RED,366);gauge(v,t)
    elif t<c['stop']:
        q=t-c['biop'];im=potscene(t,q);sx,sy=shake(q-.22,4) if q>.22 else (0,0);v,p=view(im,150+sx,300+sy,1.3);LB(v,t,c['biop']+.02,c['stop']-.02,'TAKE A','BIOPSY',None,TL_,34)
    elif t<c['take']:
        q=t-c['stop'];im=floor(t);leg(im,SW[3],1.,1.);
        for j,(k,x,y) in enumerate(zip('abc',(52,122,236),(486,498,482))):
            g=max(0,q-.34-.05*j);dx=(-1 if j<2 else 1)*(60*g+900*g*g);d=PRP[k];r=(1 if dx>0 else -1)*-min(88,g*520)
            shadow(im,x+5+dx,y-1,30,7,.6);put(im,d['im'],d['m'],x+dx,y-54+min(28,g*170),1.,r)
        v,p=view(im,*keys(t,[(c['stop'],(142,306,1.2)),(c['take'],(140,302,1.32))]));LB(v,t,c['stop']+.02,c['take']-.02,'STOP PAINTING','THE HOLE',None,RED,34);
        if q>.5:pass
    elif t<c['heal']:
        q=t-c['take'];im=clin(t,WRP['b'][-1],0,0,0);v,p=view(im,*keys(t,[(c['take'],(150,300,1.35)),(c['heal'],(150,270,1.13))]))
        for s in(-1,1):
            for y in(230,300):x,yy=p(116+s*76-(0 if s<0 else -8),y);arrow(v,x-s*6*math.sin(t*10),yy,-s,0,1.1,(70,226,200))
        gauge(v,t);LB(v,t,c['take']+.02,c['heal']-.02,'TAKE THE WEIGHT','OFF IT',None,TL_,366)
    else:
        q=t-c['heal'];e=DUR-t;im=floor(t);d=hemf(1-ss(q,.35,.80),HM0L);leg(im,d,.35,0);T0=DUR+.10;tubes(im,t,(T0,9e9,9e9));v,p=view(im,140,300,lp(1.22,1.13,ss(q,.2,.8)));
        if q<.62:gauge(v,t)
    return cuts(v,t,C,CK)
def _art():
    im=ladder.__globals__['TL'];hw=ARW(X_);d=np.abs(Y_-260)-np.interp(X_,[0,300],[56,54]);S=X_;out=np.zeros((H,W,3),np.uint8);f=((Y_+6*np.sin(X_/41.))/19)%1;out[:]=ramp(np.clip(.18+.5*np.sin(np.pi*f)**.8+.05*N1+.06*np.sin(X_*.5),0,.99),hx('1a0408 3a0a14 641620 90282c b8443e d87058'),.8);out[f<.07]=(22,4,12)
    k=d<=30;v=.46+.24*np.sin(d*1.1+1.8*np.sin(S*.05)+N2)+.07*N1-.006*d;out[k]=ramp(np.clip(v,0,.99),hx('2c0612 5c1222 90222e bc403e e06a58 f8a084 ffd2b4'),.8)[k];out[np.abs(d-30)<1.2]=(24,4,12)
    a=np.abs(Y_-260);k=(d<=0)&(a>=hw);c_=art.cells(H,W,15,13,hx('7a4a10 b07a1c d8a838 f2d06c fcecac fffbe0'),(90,44,20),6,lw=1.4)[0];out[k]=c_[k];k=(d>-3)&(d<=0);out[k]=(250,206,180);k=np.abs(a-hw)<1.8;out[k&(d<=0)]=(250,214,190);k=a<hw-1.8;out[k]=ramp(np.clip(.66-.45*(a/np.maximum(hw,1))**2+.05*N2,0,.99),hx('1c0408 380812 5a101c 841c28'),.9)[k];return out
def cover():
    t=2.2;im=floor(t);leg(im,HEM[-1],.0,0,1.08);tubes(im,t,(.1,.1,.1));v,p=view(im,138,304,1.16);LB(v,5.,1.,9.,"WHY WON'T","IT CLOSE?",None,RED,34);return v
ART=_art()
if __name__=='__main__':main('leakyladder',frame,DUR,sys.argv)
