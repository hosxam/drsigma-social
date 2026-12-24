import sys;sys.path[:0]=['/home/claude/px/vid/loudfilm','/home/claude/px']
from kit import *
import kit,scen
from scen import *
from scen import _b
C,DUR=cues('loudfilm',dict(awful=('looks awful',0,0),why=('so why',0,-.08),cls=('sitting in',0,0),sev=('shes 17',0,-.08),two=('two weeks',0,-.05),cough=('dry cough',0,-.02),head=('a headache',0,-.05),sore=('a sore',0,-.05),tired=('shes tired',0,-.05),bus=('but she caught',0,-.08),
 go=('go down',0,-.08),hair=('tiny hairs',0,-.08),sweep=('sweeping germs',0,-.05),one=('but one',0,-.08),hold=('holds on',0,0),tip=('sticky tip',0,-.05),broom=('the broom',0,-.08),called=('its called',0,-.05),irr=('it irritates',0,-.08),coughs=('so she coughs',0,-.08),noth=('and almost',0,-.06),
 pneu=('its pneumonia',0,-.08),still=('but shes still',0,-.05),loud=('a loud',0,-.08),quiet=('a quiet',0,-.03),clue=('thats a clue',0,-.05),so=('so amoxicillin',0,-.08),good=('its a good',0,-.03),wreck=('wrecks the',0,0),that=('that bacteria',0,0),around=('around themselves',0,0),
 now=('now look',0,-.08),nowall=('no wall',0,-.05),swing=('the hammer',0,-.05),miss1=('swings and',0,.10),nohit=('theres nothing',0,-.05),miss2=('to hit',0,.02),needs=('she needs',0,-.08),inside=('gets inside',0,-.04),stops=('and stops',0,-.04),prot=('its proteins',0,-.02),mac=('a macrolide',0,-.08),azi=('like',0,-.03),
 butc=('but a clue',0,-.08),proof=('isnt proof',0,-.03),iff=('and if',0,-.08),breath=('breathless or',0,-.05),conf=('confused',0,-.05),nota=('shes not a',0,-.05),dont=('so dont',0,-.08),read=('read the',0,0),look=('look up',0,-.06),pack=('shes packing',0,-.08),bagc=('bag',0,0)),tail=1.35)
c=C;UP=DUR-.72          # the camera climbs back to the box
puls=lambda t,f=1.:.5+.5*math.sin(2*math.pi*t*f)
def blink(t,k='up'):return 'blink' if (t*.41)%1<.045 else k
def redge(v,k,col=(214,40,52)):
    """soft red frame, slow"""
    d=np.minimum(np.minimum(np.arange(VW)[None],VW-1-np.arange(VW)[None]),np.minimum(np.arange(VH)[:,None],VH-1-np.arange(VH)[:,None]));m=(BT[:VH,:VW]<k*np.clip(1-d/26.,0,1));v[m]=(v[m]*.4+np.array(col)*.6).astype(np.uint8)
# ------------------------------------------------ classroom shots
def wide(t,k,fy=None,rot=0.):
    im=WID[k].copy()
    if fy is not None:
        film_at(im,FS,BCX,fy,rot)
        if abs(fy-BCY)<8:clips(im,BCX,BCY-104)
    # dust in the light of the box
    for i in range(26):
        x=(i*47.3+t*6*(1+i%3))%300;y=(i*83.1-t*9*(1+i%2)+14*math.sin(t+i))%640;im[int(y),int(x)]=(250,255,240)
    return im
def slap(t):
    """film drops in from above and hits the clips at .27 s"""
    u=cl(t/.27);y=lp(-20,BCY,u*u);q=t-.27
    if q>0:y=BCY+7*math.exp(-9*q)*math.sin(q*42)
    return y,(1-u)*7+(2.2*math.exp(-6*q)*math.sin(q*34) if q>0 else 0)
def rays(im,x,y,t,r0=30,r1=44,n=3,col=(255,196,70)):
    for i in range(n):
        p=((t*1.1+i/n)%1);r=int(lp(r0,r1,p))
        if p<.85:[cv2.ellipse(im,(int(x),int(y)),(r,int(r*.9)),0,a0,a0+44,k_,w_) for a0 in(196,300) for k_,w_ in(((60,20,20),4),(col,2))]
def puffs(im,x,y,q,sg=-1):
    """dry cough: short lines of air, no spray"""
    if not 0<q<.34:return
    for i in range(5):
        a=(-.5+.25*i);r0=16+90*q;r1=r0+16*(1-q*2.4)
        if r1>r0:p0=(int(x+sg*r0*math.cos(a)),int(y+r0*math.sin(a)));p1=(int(x+sg*r1*math.cos(a)),int(y+r1*math.sin(a)));cv2.line(im,p0,p1,(30,50,60),4);cv2.line(im,p0,p1,(250,255,250),2)
def coughk(t,ts):
    """pose + shake for coughs at times ts"""
    for a in ts:
        q=t-a
        if -.10<q<0:return 'cough0',0,-1
        if 0<=q<.20:return 'cough1',4*math.exp(-9*q)*math.sin(q*60),q
        if .20<=q<.34:return 'cough0',0,q
    return None,0,-1
# ------------------------------------------------ glass body
GL=pk('glass');_gb=bgd('0a1c20 10303a 184a54 246a70 3a8c8c',5,(150,250,110))
def glass(t,q):
    im=_gb.copy();k=GL['sm'];im[k]=(im[k]*.45+np.array([26,70,92])*.62).astype(np.uint8)
    for n,f in(('lung',.82+.10*math.sin(t*3)),('tree',1.),('lar',1.)):m=GL[n]['m'];im[m]=np.clip(GL[n]['im'][m]*f,0,255).astype(np.uint8)
    r=GL['rim'][...,None]*.62;im=(im*(1-r)+np.array([176,236,250])*r).astype(np.uint8)
    (x,y0),(_,y1)=GL['tr'];y=lp(y0-64,y1+14,q);_b(im,x+1.5*math.sin(t*9),y,4,hx('32560c 80b02c acd650 f4ffc8'),(16,20,8))
    for i in range(5):yy=y-9-i*7;cv2.line(im,(int(x),int(yy)),(int(x),int(yy-3)),(206,250,170),1)
    return im
# ------------------------------------------------ hair carpet
def riders(im,t,yt,yb,flow,r,n=6,stop=9e9):
    for i in range(n):
        x=(i*67+flow)%400-50;j=int(cl(x,0,W-1));cocc(im,x,(yt[j]+yb[j])/2+2*math.sin(t*3+i),r*(1+.1*(i%3)),i%2,i*1.3+t*1.2)
def small(t):
    im=cells_(1.,330,False)[0][:,:300].copy();f=t*62;hairs(im,t,1.,330,1,0);hairs(im,t,1.,330,1,1);yt,yb=mucus(im,t,1.,330,f,th=24);riders(im,t,yt,yb,f,5.6)
    q=t-c['sweep']
    if q>0:
        for i in range(3):
            x=(t*150+i*100)%300;y=236+4*math.sin(x*.05);fp(im,[(x,y-9),(x+13,y),(x,y+9),(x+4,y)],(255,236,150),(50,34,16))
    return im
CLN=2.3
def close(t,arr=1.,sway=0.,grey=0.,off=0.,health=1.,beadq=-1,flow=None):
    """big hairs with the flask between them. arr 0..1 lands, off>0 lets go"""
    s=CLN;ys=402;im=cells_(s,ys,False)[0][:,:300].copy();f=t*70 if flow is None else flow;hairs(im,t,s,ys,health,0);x,y=150,ys+1
    a=lp(-.95,.10,ss(arr,0,1));x+=lp(78,0,ss(arr,0,1));y+=lp(-205,0,ss(arr,.25,1)**1.3)
    if off>0:x+=230*off**1.7;y-=150*ss(off,0,.75);a+=.9*off
    b=beat(t*1.75-150/(105*s))[0];w=(.30*max(0,b)+.06*math.sin(t*5))*(1 if off<=0 else .3)*sway
    fn=myco(im,x,y,43,a+w*.45,t,w*.9,grey,stick=1. if arr>.95 and off<=0 else 0.);yt,yb=mucus(im,t,s,ys,f,th=20,al=.50,lift=62);riders(im,t,yt,yb,f,11,4)
    hairs(im,t,s,ys,health,1,bald=((104,196),));return im,fn
MYX=[(18,.25,12),(52,-.2,14),(84,.1,13),(118,.3,12.5),(150,-.1,15),(186,.2,13),(214,-.25,12.5),(246,.15,14),(280,-.1,12)]
def sick(t,k,air=0.):
    """the lining gets sore: hairs thin out, more germs hold on"""
    im=cells_(1.,330,False)[0][:,:300].copy();r=cells_(1.,330,True)[0][:,:300];m=BT<k*1.05;im[m]=r[m];h=lp(1.,.28,k);hairs(im,t,1.,330,h,0)
    for i,(x,a,R) in enumerate(MYX):
        z=ss(k,i/14,i/14+.3)
        if z>0:myco(im,x,331,R*z,a+air*.55+.05*math.sin(t*4+i),t+i,.10*math.sin(t*4+i)+air*.5)
    hairs(im,t,1.,330,h,1);yt,yb=mucus(im,t,1.,330,t*lp(40,6,k),th=14,al=.42,lift=62)
    for i in range(7):
        p=(t*.8+i*.37)%1;x=20+i*43;y=350+26*(i%2);rr=int(3+9*p)
        if k>.4 and p<.8:cv2.circle(im,(x,y),rr,(255,226,150),1)
    if air>0:
        for i in range(12):y=60+i*17;x=(t*900+i*83)%420-60;cv2.line(im,(int(x),y),(int(x+40),y),(214,246,250),2)
    return im
# ------------------------------------------------ big cut germ
MX,MYY,MR=126,436,70
BB=bgd('10142c 1a2246 263466 3a5292 5c7cba',31,(130,250,130))
def bare(t,sw=0.,ghost=0.,wob=0.):
    im=BB.copy()
    for i in range(18):x=(i*61+t*7)%300;y=(i*97-t*10)%520;_b(im,x,y,2+i%3,hx('263466 3a5292 5c7cba 8cacdc'),(16,22,46))
    fn=myco(im,MX,MYY,MR,.03+.02*math.sin(t*2)+wob*.12,t,sw+.03*math.sin(t*2.4)+wob*.18,cut=True,stick=0)
    if ghost>0:
        P=[]
        for u in np.linspace(.9,4.75,26):P.append(fn(u,np.interp(u,UU,WWD)+.27))
        Q=[fn(u,-np.interp(u,UU,WWD)-.27) for u in np.linspace(4.75,.9,26)];P=np.array(P+Q);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(d[-1]/13)
        for i in range(int(n*ghost)):
            a,b=[np.array([np.interp(q_,d,P[:,0]),np.interp(q_,d,P[:,1])]) for q_ in(i*13+t*8%13,i*13+t*8%13+7)];cv2.line(im,tuple(I32(a)),tuple(I32(b)),(50,16,18),4);cv2.line(im,tuple(I32(a)),tuple(I32(b)),(250,150,110),2)
    return im,fn
def arc(im,th,k,piv=(318.,392.),L=212.):
    if k<=0:return
    for r in(L-30,L,L+30):cv2.ellipse(im,(int(piv[0]),int(piv[1])),(int(r),int(r)),0,math.degrees(th)-90,math.degrees(th)-90+40*k,(196,220,250),2)
def swingth(t,hits,lo=-.10,hi=-.70,thru=0.):
    """angle: draws back, snaps to the hit"""
    for h in hits:
        if h-.55<t<=h:
            u=(t-h+.55)/.55;return lp(lo,hi,cl((u-.68)/.32)**2) if u>.68 else lp(hi+.05 if h!=hits[0] else -.18,lo,ss(u,0,.6))
        if h<t<h+.10:return hi-thru*ss(t,h,h+.10)
    return lp(hi-thru,-.2,ss(t,hits[-1]+.15,hits[-1]+.6))
def frame(t):
    if t<c['sev']:
        k=0 if t<c['cls']-.12 else 1
        if t>c['sev']-.36 and 0:k=2
        im=wide(t,k,*slap(t));q=t-.27;sh=shake(q,5) if 0<=q<.5 else (0,0);v,p=vw(im,*keys(t,[(0,(150,178,1.30)),(1.1,(150,184,1.34)),(c['why']-.12,(150,190,1.34)),(c['why']+.52,(150,512,1.20)),(c['sev'],(150,486,1.52))]))
        if sh!=(0,0):v=np.roll(v,(int(sh[1]),int(sh[0])),(0,1))
        LB(v,t,.10,c['why']-.06,'HER X-RAY','LOOKS AWFUL',None,RED);LB(v,t,c['why']+.12,c['sev']-.05,'SO WHY IS SHE','IN CLASS?',None,GOLD)
    elif t<c['bus']:
        n,dy,q=coughk(t,(c['cough']+.05,c['cough']+.52));cam=[(c['sev'],(152,250,1.24)),(c['two'],(152,240,1.36)),(c['cough'],(150,232,1.55)),(c['head'],(150,226,1.62)),(c['sore'],(150,228,1.70)),(c['tired'],(152,232,1.62)),(c['bus'],(152,236,1.46))]
        if n is None:n=blink(t) if t<c['head']-.05 else 'headache' if t<c['sore'] else 'throat' if t<c['tired'] else ('tired2' if (t-c['tired'])%.8>.45 else 'tired')
        im=MED[n].copy()
        if c['cough']-.05<t<c['head']:puffs(im,118,212,q)
        if n=='headache':rays(im,157,172,t,34,50,3,(255,120,90))
        if n=='throat':
            d=np.hypot(X-157,(Y-237)*1.25)/(15+4*puls(t,1.5));m=(d<1)&(BT<1.25*(1-d)+.12);im[m]=(im[m]*.25+np.array([236,40,52])*.75).astype(np.uint8)
        v,p=view(im,*keys(t,cam));v=np.roll(v,int(dy),0)
        LB(v,t,c['sev']+.04,c['two']-.05,"SHE'S 17",'',None,BLU);LB(v,t,c['two'],c['head']-.05,'TWO WEEKS','OF DRY COUGH',None,GOLD);LB(v,t,c['head'],c['sore']-.04,'A HEADACHE','',None,RED);LB(v,t,c['sore'],c['tired']-.05,'A SORE THROAT','',None,RED);LB(v,t,c['tired'],c['bus']-.05,"SHE'S TIRED",'',None,BLU)
    elif t<c['go']:
        a=c['bus'];im=bus(t,lp(235,322,cl((t-a)/(c['go']-a))));v,p=vw(im,*keys(t,[(a,(262,262,1.12)),(c['go'],(334,262,1.18))]));LB(v,t,a+.03,c['go']-.04,'BUT SHE','CAUGHT THE BUS',None,GRN)
    elif t<c['hair']:
        a=c['go'];q=ss(t,a+.05,c['hair']);v,p=view(glass(t,q),*keys(t,[(a,(150,200,1.25)),(a+.35,(150,190,1.7)),(c['hair'],(150,278,3.0))]));LB(v,t,a+.03,c['hair']-.04,'GO DOWN','HER AIRWAY',None,CY)
    elif t<c['one']:
        a=c['hair'];im=small(t);v,p=view(im,*keys(t,[(a,(150,320,1.85)),(c['sweep'],(150,300,1.42)),(c['one'],(160,290,1.30))]));LB(v,t,a+.03,c['sweep']-.05,'TINY HAIRS','LINE THE WALL',None,GOLD,40);LB(v,t,c['sweep'],c['one']-.04,'THEY SWEEP','GERMS OUT',None,GRN,40)
    elif t<c['irr']:
        a=c['one'];ar=cl((t-a)/(c['hold']+.25-a));im,fn=close(t,ar,sway=1.);v,p=view(im,*keys(t,[(a,(158,250,1.12)),(c['hold'],(146,300,1.30)),(c['tip'],(150,344,1.95)),(c['broom']-.1,(150,346,2.0)),(c['broom']+.35,(150,300,1.34)),(c['called']+.1,(150,310,1.45)),(c['irr'],(150,312,1.55))]))
        LB(v,t,a+.05,c['tip']-.05,'ONE GERM','HOLDS ON',None,GOLD,40);LB(v,t,c['tip'],c['broom']-.05,'A STICKY TIP','',p(150,396),(240,90,150),40);LB(v,t,c['broom'],c['called']-.05,'THE BROOM',"CAN'T MOVE IT",None,RED,40);LB(v,t,c['called'],c['irr']-.05,"IT'S CALLED",'MYCOPLASMA',p(*fn(3.2,0)),GRN,40)
    elif t<c['coughs']:
        a=c['irr'];im=sick(t,ss(t,a,a+.95));v,p=view(im,*keys(t,[(a,(150,320,1.35)),(c['coughs'],(150,332,1.62))]));LB(v,t,a+.04,c['coughs']-.04,'IT IRRITATES','THE LINING',None,RED,40)
    elif t<c['noth']:
        a=c['coughs'];n,dy,q=coughk(t,(a+.22,a+.62));im=MED[n or 'up'].copy();puffs(im,118,212,q);v,p=view(im,*keys(t,[(a,(150,232,1.40)),(c['noth'],(150,228,1.55))]));v=np.roll(v,int(dy),0);LB(v,t,a+.03,c['noth']-.03,'SO SHE COUGHS','',None,GOLD)
    elif t<c['pneu']:
        a=c['noth'];q=t-a;air=ss(q,.05,.2)*(1-ss(q,.55,.95));im=sick(t,1.,air)
        if .15<q<1.2:_b(im,150+190*(q-.15),240-190*(q-.15)+90*(q-.15)**2,4,hx('1c6a80 74ccc0 e8fff2'),(12,50,66))
        v,p=view(im,*keys(t,[(a,(150,286,1.2)),(c['pneu'],(150,300,1.32))]));LB(v,t,a+.03,c['pneu']-.04,'ALMOST NOTHING','COMES UP',None,CY,40)
    elif t<c['loud']:
        a=c['pneu'];v,p=view(walkcor(t),*keys(t,[(a,(150,290,1.45)),(c['loud'],(150,280,1.14))]));LB(v,t,a+.03,c['still']-.04,"IT'S PNEUMONIA",'',None,RED);LB(v,t,c['still'],c['loud']-.04,"BUT SHE'S",'STILL WALKING',None,GRN)
    elif t<c['so']:
        a=c['loud'];lo,_=vw(walkcor(t),150,268,1.12);v=lo.copy();h=176;v[176:]=lo[np.clip(np.arange(176,VH)-190,0,VH-1)];fz=lp(1.02,1.14,ss(t,a,c['so']));f=cv2.resize(FF[0],None,fx=fz,fy=fz,interpolation=0);x0=(f.shape[1]-VW)//2;y0=int(76+6*math.sin(t));up=int(lp(-h,0,ss(t,a,a+.22)));hh=h+up
        if hh>0:v[:hh]=f[y0-up:y0-up+hh,x0:x0+VW]
        d=int(h+up);v[max(0,d-3):d+1]=(250,252,240);v[d+1:d+3]=(14,12,20)
        meter(v,ss(t,a+.1,a+.55),.17*ss(t,c['quiet'],c['quiet']+.25),d+6 if d>0 else 6)
        LB(v,t,a+.05,c['quiet']-.03,'A LOUD PICTURE','',None,RED);LB(v,t,c['quiet'],c['clue']-.04,'A QUIET PATIENT','',None,GRN);LB(v,t,c['clue'],c['so']-.04,"THAT'S A CLUE",'',None,GOLD)
    elif t<c['now']:
        a=c['so'];H3=(c['wreck']+.03,c['that']-.02,c['around']-.02);im=GBG.copy()
        for i in range(16):x=(i*53+t*8)%300;y=(i*91-t*9)%520;_b(im,x,y,2+i%3,hx('1c2c5c 2a4280 3e5ea6 6c8cd0'),(10,16,36))
        walled(im,t,H3,c['around']+.20);th=swingth(t,H3) if t>H3[0]-.55 else -.18+.03*math.sin(t*3);sl=lp(230,0,ss(t,a,a+.35))
        if t>H3[2]+.30:sl=260*ss(t,H3[2]+.30,H3[2]+.75)
        h=hammer(im,th,(318+sl,392));tag(im,152+sl,384,'AMOXICILLIN',math.sin(t*5))
        s_=(0,0)
        for h_ in H3:
            if 0<=t-h_<.4:s_=shake(t-h_,5)
        v,p=view(im,*[q+o for q,o in zip(keys(t,[(a,(150,268,1.12)),(c['wreck']-.2,(150,272,1.16)),(H3[2],(150,276,1.22)),(c['now'],(146,270,1.2))]),(s_[0],s_[1],0))])
        LB(v,t,a+.05,c['good']-.04,'SO, AMOXICILLIN?','',None,GOLD,40);LB(v,t,c['good'],c['wreck']-.32,'A GOOD DRUG','',None,GRN,40);LB(v,t,c['wreck']-.05,c['now']-.05,'IT WRECKS','THE GERM WALL',None,GOLD,40)
    elif t<c['needs']:
        a=c['now'];H2=(c['miss1']+.12,c['miss2']+.10);wb=sum(math.exp(-4*(t-h))*math.sin(11*(t-h)) for h in H2 if t>h);im,fn=bare(t,0,ss(t,c['nowall'],c['nowall']+.4),wb)
        if t>c['swing']-.1:
            sl=lp(230,0,ss(t,c['swing']-.1,c['swing']+.12));th=swingth(t,H2,.10,-.30,.14);arc(im,th,max([1-ss(t,h+.05,h+.25) if h-.12<t<h+.25 else 0 for h in H2]),(354+sl,424.),192.);hammer(im,th,(354+sl,424.),192.)
        v,p=view(im,*keys(t,[(a,(130,300,1.30)),(c['swing']-.1,(134,290,1.26)),(c['swing']+.2,(150,262,1.11)),(c['needs'],(150,262,1.13))]))
        LB(v,t,a+.03,c['nowall']-.04,'NOW LOOK','AT THIS ONE',None,GOLD);LB(v,t,c['nowall'],c['swing']-.04,'NO WALL','ONLY SOFT SKIN',p(*fn(3.0,.70)),RED);LB(v,t,c['swing']+.02,c['nohit']-.04,'AMOXICILLIN','SWINGS',None,GOLD);LB(v,t,c['nohit'],c['miss2']-.08,'NOTHING TO HIT','',None,RED)
        if t>c['miss2']-.06 and 0:pass
        if t>c['nohit']+.02:b=card(v,t-c['nohit']-.02,'AMOXICILLIN','WILL DO',34);cross(v,t-c['miss2']+.02,*b)
    elif t<c['stops']:
        a=c['needs'];im,fn=bare(t)
        for i in range(5):
            t0=a+.05+i*.11;q=cl((t-t0)/1.05);e=np.array(fn(1.7+.36*i,(.18-.09*i)));s0=np.array([300+20*i,120+62*i]);k=ss(q,0,1);x,y=s0*(1-k)+e*k;macro(im,x,y+10*math.sin(t*4+i),9,t*1.5+i)
        v,p=view(im,*keys(t,[(a,(150,280,1.14)),(c['inside'],(140,280,1.3)),(c['stops'],(132,270,2.1))]));LB(v,t,a+.04,c['stops']-.04,'A DRUG THAT','GETS INSIDE',None,CY)
    elif t<c['mac']:
        a=c['stops'];J=a+.62;run=9+max(0,min(t,J)-a)*7.5;im=protein(t,run,1. if t>J else 0.);k=ss(t,a+.05,J);x,y=lp(262,rpos(118)[0]+0,k),lp(60,rpos(118)[1],k)
        if t>J:x+=1.5*math.exp(-6*(t-J))*math.sin(60*(t-J))
        macro(im,x,y,9.5,(1-k)*4);q=t-J
        if 0<q<.45:cv2.circle(im,(int(x),int(y)),int(14+70*q),(214,250,255),2)
        v,p=view(im,*keys(t,[(a,(150,262,1.14)),(J,(150,236,1.45)),(c['mac'],(150,232,1.6))]));LB(v,t,a+.03,c['prot']-.35,'IT STOPS THE GERM','',None,CY);LB(v,t,c['prot']-.32,c['mac']-.04,'NO MORE PROTEINS','',None,RED)
    elif t<c['butc']:
        a=c['mac'];L_=c['azi']+.10;g=ss(t,a+.1,L_);im,fn=close(t,1.,1-g*.4,g,cl((t-L_)/1.05))
        for i in range(4):
            x,y=fn(1.6+.42*i,.12*(-1)**i)
            if g>.1 and t<L_+.3:macro(im,x,y,7,t+i)
        v,p=view(im,*keys(t,[(a,(150,312,1.5)),(L_,(152,300,1.4)),(c['butc'],(164,280,1.2))]));LB(v,t,a+.03,c['azi']-.04,'A MACROLIDE','',None,CY,40);LB(v,t,c['azi'],c['butc']-.04,'LIKE','AZITHROMYCIN',None,GRN,40)
    elif t<c['iff']:
        a=c['butc'];v=np.zeros((VH,VW,3),np.uint8);im=np.zeros((H,W,3),np.uint8);im[:]=(214,232,238);film_at(im,FF,150,250);ex,ey=lp(214,96,ss(t,a,a+.75)),lp(330,272,ss(t,a,a+.75));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['iff'],(146,256,1.24))]));x,y=p(ex,ey);R=52
        m=np.hypot(X[:VH,:VW]-x,Y[:VH,:VW]-y);z=cv2.resize(v[max(0,y-28):y+28,max(0,x-28):x+28],(112,112),interpolation=0) if 28<x<VW-28 else None
        if z is not None:
            yy,xx=np.nonzero(m<R);v[yy,xx]=z[np.clip(yy-y+56,0,111),np.clip(xx-x+56,0,111)]
        cv2.line(v,(x+38,y+38),(x+82,y+86),(20,14,24),15);cv2.line(v,(x+38,y+38),(x+82,y+86),(168,42,58),10);cv2.line(v,(x+37,y+35),(x+80,y+82),(240,120,120),3);cv2.circle(v,(x,y),R,(20,14,24),9);cv2.circle(v,(x,y),R,(232,196,96),5)
        if t>c['proof']:txt(v,(x,y),'?',VT(48),(255,236,120),'mm',(30,10,20))
        LB(v,t,a+.03,c['proof']-.03,'BUT A CLUE','',None,GOLD);LB(v,t,c['proof'],c['iff']-.03,"ISN'T PROOF",'',None,RED)
    elif t<c['dont']:
        a=c['iff'];k=ss(t,a,c['nota']);n='breath' if (t-a)%.62<.33 else 'breath2'
        if c['conf']+.05<t<c['nota']:n='tired' if (t-c['conf'])<.45 else 'breath'
        im=MED[n].copy()
        if c['conf']<t:
            for i in range(3):a_=t*1.6+i*2.1;txt(im,(int(157+54*math.cos(a_)),int(152+13*math.sin(a_))),'?',VT(32),(255,226,90),'mm',(50,20,30))
        v,p=view(im,*keys(t,[(a,(152,236,1.40)),(c['conf'],(152,226,1.52)),(c['nota'],(152,232,1.42)),(c['dont'],(152,238,1.36))]));redge(v,.35+.55*k);meter(v,1.,lp(.17,1.,k))
        LB(v,t,a+.05,c['nota']-.05,'BREATHLESS','OR CONFUSED?',None,RED)
        LB(v,t,c['nota'],c['dont']-.05,'NOT A WALKING','CASE ANY MORE',None,RED,300)
        q=t-c['nota']-.45
        if q>0:
            w,h=150,40;x0=60;y0=int(lp(VH,374,ss(q,0,.16)));v[y0+3:y0+h+3,x0+3:x0+w+3]=(14,8,16);v[y0:y0+h,x0:x0+w]=(196,30,46);v[y0:y0+3,x0:x0+w]=(250,120,120);cv2.rectangle(v,(x0,y0),(x0+w-1,y0+h-1),(30,8,16),1);txt(v,(x0+w//2,y0+21),'HOSPITAL',VT(32),(255,250,244),'mm')
    elif t<UP:
        # the film hangs right in front of us, then drops away: look up, she is there
        a=c['dont'];L_=c['look'];k=5 if t>c['bagc']-.05 else 4;im=wide(t,k,None);v,p=vw(im,*keys(t,[(a,(150,506,1.42)),(L_,(150,506,1.42)),(c['pack']+.3,(150,488,1.62)),(UP-.05,(150,494,1.56))]))
        d=ss(t,L_-.02,L_+.34);y=int(18+6*math.sin(t*2)+(VH+20)*d*d)
        if y<VH:
            f,m=FF;s=np.zeros((VH,VW),bool);F_=cv2.resize(f,(258,297),interpolation=cv2.INTER_NEAREST) if 0 else FB[0];M_=FB[1];v[max(0,y-6):min(VH,y+F_.shape[0]+6)]=(v[max(0,y-6):min(VH,y+F_.shape[0]+6)]*.5).astype(np.uint8);pst(v,F_,M_,4,y)
        if t<L_:b=card(v,t-c['read']+.16,'TREAT','THE X-RAY',340) if t>c['read']-.16 else None;(cross(v,t-c['read']-.12,*b) if b else None)
        LB(v,t,L_+.04,c['pack']-.04,'LOOK UP','',None,GOLD);LB(v,t,c['pack'],UP-.02,"SHE'S PACKING",'HER BAG',None,GRN)
    else:
        q=(t-UP)/(DUR-UP);im=wide(t,5,lp(-150,-20,cl((t-DUR+.16)/.16)),7.);v,p=vw(im,*keys(t,[(UP,(150,494,1.56)),(DUR-.1,(150,178,1.30)),(DUR,(150,178,1.30))]))
    return cuts(v,t,C,['sev','bus','go','hair','one','irr','coughs','noth','pneu','loud','so','now','needs','stops','mac','butc','iff','dont'])
if __name__=='__main__':main('loudfilm',frame,DUR,sys.argv)
