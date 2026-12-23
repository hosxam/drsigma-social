"""The cat is not the danger: the timing of the first meeting with the parasite is."""
import sys;sys.path[:0]=['/home/claude/px/vid/innocentcat','/home/claude/px']
from scen import *
from scen import _b
C,DUR=cues('innocentcat',dict(what=('what if it',0,-.08),para=('the danger',0,-.08),tox=('toxoplasma',0,-.12),soil=('its in soil',0,-.10),meat=('its in raw',0,-.06),yes=('and yes',0,-.06),cat=('a cat leaves',0,-.10),ago=('if she met',0,-.08),body=('her body',0,-.08),guards=('the guards',0,-.05),risk=('and the risk',0,-.08),but=('but what',0,-.08),no=('no guards',0,-.08),reach=('it reaches',0,-.05),cross=('and it can',0,-.05),other=('on the other',0,-.08),brain=('brain',0,-.10),eyes=('eyes',0,-.06),built=('are still',0,-.05),early=('the earlier',0,-.08),worse=('the worse',0,-.05),feel=('and she may',0,-.08),stay=('so the cat',0,-.08),can=('can stay',0,-.02),some=('let someone',0,0),every=('every day',0,-.05),fresh=('fresh mess',0,-.08),least=('for at least',0,-.05),glove=('gloves in',0,-.10),salad=('wash the',0,-.10),cook=('cook the',0,-.10),right=('right through',0,-.05),worry=('worried',0,-.10),test=('a blood',0,-.05),then=('then another',0,-.05),found=('found early',0,-.10),treat=('theres treatment',0,-.05),never=('it was never',0,-.10),when=('its when',0,-.06)),tail=1.15)
c=C;LOOP=DUR-.36
def drop(t,t0,y1,h=330):
    """fall with one small bounce"""
    q=(t-t0)/.24
    if q<1:return y1-h*(1-cl(q)**2)
    q=t-t0-.24;return y1-12*abs(math.sin(q*13))*math.exp(-q*9)
def her(im,t,x,y,s=.72,look=0):
    b=(3 if not look else 6) if (t%2.9)<.12 else ((0,1,2,1)[int(t*2.2)%4] if not look else (4,5)[int(t*1.6)%2]);d=HS[b];put(im,d['im'],d['m'],x,y,s)
def catf(im,t,k,x,y,s=1.):
    q=CT[k];q=q[int(t*4)%len(q)] if isinstance(q,list) else q;sp(im,q,x,y,s)
def dust(im,q,x,y,n=12,seed=1):
    if not 0<=q<.55:return
    r=np.random.default_rng(seed)
    for i in range(n):a=(i%2)*3.1416+r.uniform(-.35,.35);d=34+r.uniform(70,230)*q;xx,yy=x+math.cos(a)*d,y-abs(math.sin(a))*d*.5-r.uniform(0,16)*q*2;rr=int((3+r.uniform(0,5))*(1-q/.55));cv2.circle(im,(int(xx),int(yy)),max(1,rr),(236,214,214),-1);cv2.circle(im,(int(xx-1),int(yy-1)),max(1,rr-2),(255,244,238),-1)
# ---------------------------------------------------------------- the hallway
def hall(t,drops=True):
    im=RM.copy();a=.12;b=.36;y1=drop(t,a,405) if drops else -200;y2=drop(t,b,428) if drops else -200
    shadow(im,212,462,66,11);her(im,t,214,300,.72,look=1 if t>.6 else 0)
    if y1>330:shadow(im,52,478,54,10,.45)
    sp(im,HM_['case'],52,y1,.92)
    if y2>370:shadow(im,238,482,58,11,.45)
    sp(im,HM_['car0'],238,y2,.86);dust(im,t-a-.24,52,478,14,2);dust(im,t-b-.24,238,480,14,3)
    shadow(im,140,484,58,11,.5);hop=0;jq=t-a-.22
    if 0<jq<.34:hop=14*math.sin(math.pi*jq/.34)
    k='shock' if a+.15<t<.86 else ('up' if t<1.62 else 'off')
    if k=='off' and 1.75<t<1.87:k='bl'
    if t<a+.15:k='ok'
    catf(im,t,k,142,410-hop,1.);return im
def hook(t):
    im=hall(t);d=shake(t-.36,7);d2=shake(t-.60,8);z=ss(t,.9,c['what']);v,p=view(im,lp(150,146,z)+d[0]+d2[0],lp(294,292,z)+d[1]*.6+d2[1]*.6,lp(1.12,1.22,z));LB(v,t,-.32,c['what']-.02,'GIVE AWAY','THE CAT?',None,RED,34);return v
BGF=cv2.resize(cv2.resize(RM[150:410,60:210],(38,65),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)
def stare(t):
    q=t-c['what'];im=u8(BGF*np.array([.80,.72,.80]));i=(0,1,2,3)[int(t*2.4)%4];b=.72<q<.84;sp(im,CT['bigb'] if b else CT['big'][i],150,352);v,p=view(im,150,lp(262,250,ss(q,0,1.4)),lp(1.12,1.24,ss(q,0,1.5)));LB(v,t,c['what']+.04,c['para']-.02,"IS IT REALLY","ABOUT THE CAT?",None,GO,34);return v
# ---------------------------------------------------------------- the parasite
PB=bgd('10040e 2a0a22 4c1236 741e48 a0385c cc6470',5,(110,170,120)).astype(np.uint8)
def para(t):
    q=t-c['para'];im=PB.copy();blood(im,t,.7,18,480)
    for i in range(9):
        r=np.random.default_rng(i+20);x=(r.uniform(0,360)+t*30*r.uniform(.6,1.3))%370-35;y=r.uniform(40,480)+8*math.sin(t*1.5+i);crescent(im,x,y,(r.uniform(0,360)+40*math.sin(t*1.2+i)),'mid' if i%3==0 else 'sm',(.72,.72,.78))
    e=ss(q,0,.45);x=lp(-90,150,e)+6*math.sin(t*1.7);y=lp(330,222,e)+6*math.sin(t*2.1);sp(im,MI['big'][int(t*7)%8],x,y,1.22,8*math.sin(t*1.3))
    v,p=view(im,150,lp(262,240,ss(q,0,2.4)),lp(1.12,1.30,ss(q,0,2.5)))
    LB(v,t,c['para']+.05,c['tox']-.03,'THE DANGER IS','A PARASITE',None,RED);LB(v,t,c['tox'],c['soil']-.02,'TOXOPLASMA','',None,OKG);return v
# ---------------------------------------------------------------- three places it hides
P3=(86,260,434)
def _trip():
    im=np.zeros((H,W,3),np.uint8);im[:173]=SOIL[120:293];im[173:347]=KIT[262:436];im[347:]=UTL[330:503]
    for y in(173,347):im[y-3:y+3]=(26,12,26);im[y-1:y+1]=(255,214,130)
    s=im
    for i,(x,y,a) in enumerate(((52,96,.95),(118,72,.85),(246,104,.9))):shadow(s,x,y+34,26,6);sp(s,LF['seed'][i],x,y,a*1.15,0,None,(1.35,1.25,1.1))
    shadow(s,142,292,110,16,.55);cv2.ellipse(s,(142,284),(118,30),0,0,360,(36,40,60),-1);cv2.ellipse(s,(142,281),(116,28),0,0,360,(232,238,246),-1);cv2.ellipse(s,(142,281),(94,20),0,0,360,(196,208,224),2);sp(s,MT['raw'],142,262,.92)
    shadow(s,136,486,120,14,.5);sp(s,HM_['tray'][3],136,436,1.12);return s
TRIP=_trip()
def src(t):
    on=(c['soil'],c['meat'],c['yes']);im=TRIP.copy()
    for i in range(3):
        k=ss(t,on[i],on[i]+.18);s=slice((0,173,347)[i],(173,347,H)[i]);d=lp(.26,1.,k)
        if d<1:im[s]=u8(im[s]*np.array([d,d,min(1,d*1.25)]))
        if k>0:
            x,y=((190,62),(214,226),(212,398))[i];g=t-on[i]
            def dr(b,i=i,x=x,y=y):
                if i==1:
                    for j in range(7):a=j*.9+t*.3;crescent(b,x+(16*math.cos(a) if j else 0),y+(16*math.sin(a) if j else 0),j*50,'sm')
                else:
                    for j,(dx,dy) in enumerate(((-9,-7),(12,4),(-6,14))):sp(b,MI['egg'],x+dx+2*math.sin(t*2+j),y+dy+2*math.cos(t*1.7+j),.62)
            r=30*(ss(g,.08,.30)+.10*math.sin(min(1,max(0,(g-.2)/.3))*math.pi))
            if r>5:lens(im,x,y,r,dr)
    w=c['cat']+.25;v,p=view(im,*keys(t,[(c['soil'],(150,100,1.42)),(c['meat']-.10,(150,100,1.46)),(c['meat']+.12,(150,256,1.42)),(c['yes']-.10,(150,256,1.46)),(c['yes']+.15,(150,430,1.42)),(w+.35,(150,430,1.46)),(w+.75,(150,262,1.12))]))
    LB(v,t,c['soil']+.02,c['meat']-.02,"IT'S IN SOIL",'',None,RED);LB(v,t,c['meat']+.02,c['yes']-.02,'IN RAW MEAT','',None,RED);LB(v,t,c['yes']+.04,c['ago']-.02,'IN WHAT A CAT','LEAVES BEHIND',None,GO,34);return v
# ---------------------------------------------------------------- years ago: by mouth, into the blood
GB=bgd('060a1c 0e1430 182046 24305e 384878',7,(150,200,130)).astype(np.uint8)
def _gh():
    im=GB.copy();a,m,e=GH['body'];k=m;im[k]=u8(a[k]*np.array([.42,.46,.62])+np.array([2,6,20]));g,gm=GH['gut'];im[gm]=u8(g[gm]*.92);return im
GHB=_gh()
WAY=spline([(150,140),(150,176),(150,232),(158,284),(136,318),(168,344),(140,364),(160,384)],30)
def years(t):
    q=t-c['ago'];im=GHB.copy();n=len(WAY);h=ss(q,.0,.8)
    for i in range(0,int(n*h),6):x,y=WAY[i];im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(255,226,140)
    for i in range(5):
        u=h-i*.05
        if 0<u:x,y=WAY[min(n-1,int(u*(n-1)))];crescent(im,x+3*math.sin(i*3+t*9),y,i*70+t*120,'sm')
    v,p=view(im,150,lp(230,268,ss(q,0,.9)),lp(1.30,1.36,ss(q,0,1.)));v=film(v);perf(v,t);LB(v,t,c['ago']+.03,c['body']-.02,'SHE MET IT','YEARS AGO',None,GO);return v
# ---------------------------------------------------------------- the wall
def visitors(t,t0,n=7,seed=0):
    r=np.random.default_rng(40+seed);return [(t0+i*.34+r.uniform(0,.12),r.uniform(20,280),r.uniform(0,360),i) for i in range(n)]
def gate(t,guarded,t0,cross=None,pic=True,n=8,sz='sm'):
    """guarded: Ys on the wall catch what arrives. else: empty posts, some slips through after `cross`"""
    im=WALLG.copy();blood(im,t);grille(im,0 if guarded else (0 if cross is None else ss(t,cross-.5,cross)));baby(im,t)
    if guarded:
        gp=[[x,TOPY(x)-31+2*math.sin(t*3+i*1.7),0] for i,x in enumerate(GX+[122,180])]
        for s,x,a,i in visitors(t,t0,n):
            q=t-s;g=i%len(gp);gx=gp[g][0]
            if q<0:continue
            hit=.62
            if q<hit:k=q/hit;x_,y_=lp(x*.6-10,gx,k),lp(20,gp[g][1]-26,k**1.2);crescent(im,x_,y_,a+q*160,sz)
            else:
                k=q-hit;gp[g][2]=max(gp[g][2],math.exp(-k*3));x_,y_=gx+k*26+4*math.sin(k*5),gp[g][1]-27-46*k-10*k*k
                if y_>-20:
                    crescent(im,x_,y_,a+99+k*40,sz,(.55,.52,.62))
                    for s_ in(-1,1):sp(im,MI['gh'][(i+int(t*6))%8],x_+s_*10,y_+6*s_,.42,s_*70)
                    if k<.25:cv2.circle(im,(int(x_),int(y_)),int(8+70*k),(255,240,170),2)
        for i,(x,y,b) in enumerate(gp):sp(im,(MI['gh'] if b>.2 else MI['g'])[(int(t*5)+i*2)%8],x,y-7*b,1.)
        if pic:frame_pic(im,84,TOPY(84)-86+2*math.sin(t*3+1.7),3*math.sin(t*2.2),1.);
    else:
        for i,x in enumerate(GX):                     # chalk outlines where guards should stand
            y=TOPY(x)-31;m=MI['g'][0][...,3]>0;e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);h,w=m.shape;ys,xs=np.nonzero(e);k=((xs+ys+int(t*8))%6)<4;yy,xx=(ys+int(y-h/2))[k],(xs+int(x-w/2))[k];ok=(xx>=0)&(xx<W)&(yy>=0);im[yy[ok],xx[ok]]=(236,214,226)
        r=np.random.default_rng(7)
        for i in range(12):
            s=t0+i*.13;q=t-s
            if q<0:continue
            x0,x1=r.uniform(-20,200),r.uniform(96,204);a=r.uniform(0,360);k=ss(q,0,.9);x_,y_=lp(x0,x1,k)+5*math.sin(t*2+i),lp(-10,188+18*(i%3)-10,k)+4*math.sin(t*2.6+i*2)
            if cross is not None and i%3==0:
                z=(t-cross-.12*(i//3))/1.15
                if z>0:
                    z=min(1,z);P=spline([(x_,y_),(150,226),(150,290),(150+(-1)**(i//3)*24,334),(126+18*(i//3),362)],12);j=z*(len(P)-1);x_,y_=P[int(j)]
            crescent(im,x_,y_,a+t*50,sz)
    return im
def met(t):
    q=t-c['body'];im=gate(t,True,c['body']-.3);z=ss(t,c['guards']-.05,c['guards']+.4);r=ss(t,c['risk']-.05,c['risk']+.45)
    v,p=view(im,lp(lp(150,112,z),150,r),lp(lp(230,176,z),292,r),lp(lp(1.14,1.72,z),1.14,r))
    LB(v,t,c['body']+.04,c['guards']-.03,'HER BODY','REMEMBERS',None,MINT);LB(v,t,c['guards'],c['risk']-.03,'THE GUARDS','KNOW THAT FACE',p(84,TOPY(84)-86) if z>.9 and r<.02 else None,GO);LB(v,t,c['risk']+.05,c['but']-.02,'RISK TO THE BABY','IS LOW',None,OKG,34);return v
def split(t):
    q=t-c['but'];a,_=view(gate(t,True,c['body']-.3+.0,n=16,pic=True),150,222,1.12);b,_=view(gate(t,False,c['but']+.1),150,222,1.12);h=VW//2;e=ss(t,c['no']-.22,c['no']+.02);xs=int(h*(1-e));v=np.zeros_like(a);L=a[:,60:60+h] if False else a[:,28:28+h];sh=int(67*(1-e))
    if xs>0:v[:,:xs]=L[:,h-xs:]
    v[:,xs:]=b[:,sh:sh+VW-xs] if sh+VW-xs<=VW else np.pad(b[:,sh:],((0,0),(0,sh-xs),(0,0)),'edge')
    if xs>2:v[:,xs-3:xs+3]=(24,12,26);v[:,xs-1:xs+1]=(255,214,130)
    k=ss(q,.0,.15)*(1-e)
    if k>.5:chipx(v,h//2-2,34,'MET IT',(150,232,190));chipx(v,h//2-2,64,'YEARS AGO',(150,232,190))
    if k>.5 and q>.45:chipx(v,h+h//2+2,34,'FIRST',(255,150,130));chipx(v,h+h//2+2,64,'TIME NOW',(255,150,130))
    return v
def first(t):
    im=gate(t,False,c['but']+.1,c['cross']);r,x=c['reach'],c['cross'];v,p=view(im,*keys(t,[(c['no'],(150,222,1.12)),(r,(150,212,1.34)),(x,(150,232,1.42)),(x+.75,(150,316,1.50)),(c['other'],(150,330,1.54))]))
    if t>x:v=edge(v,(200,40,60))
    LB(v,t,c['no']+.04,r-.03,'NO GUARDS YET','',None,RED);LB(v,t,r,x-.03,'IT REACHES','THE PLACENTA',None,GO);LB(v,t,x,c['other']-.02,'AND IT','CAN CROSS',None,RED,34);return v
# ---------------------------------------------------------------- behind the wall: still being built
BLU=hx('050a22 0a1438 12225a 1e3680 3454a8 5a80cc');BGN=ramp(np.clip(.26+.06*nz(24,4,2)+.40*np.exp(-(((X-120)/110)**2+((Y-210)/130)**2)),0,.99),BLU,.9).astype(np.uint8)
def _site():
    im=BGN.copy();im[::20]=u8(im[::20]*.8+np.array([20,40,70])*.5);im[:,::20]=u8(im[:,::20]*.8+np.array([20,40,70])*.5);h=FT['head'];m=h[...,3]>0;g=(h[...,:3]@np.array([.3,.59,.11]))/255.;a=ramp(np.clip(g*.72,0,.99),hx('0e1240 1c2264 30388c 4c58b0 747ed0 a4acea'),.7);fd=np.clip((430-Y)/90,0,1);k=m&(BB<fd);im[k]=a[k];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0)&(BB<fd);im[e]=(170,190,250);return im
SITE=_site()
BS=.60;bi,bm=AN['brain'];BH,BW=bm.shape;_n=(int(BW*BS),int(BH*BS));BIM=cv2.resize(bi,_n,interpolation=0);BMK=cv2.resize(bm.astype(np.uint8),_n,interpolation=0)>0;_g=cv2.resize((bi@np.array([.3,.59,.11])).astype(np.uint8),_n,interpolation=cv2.INTER_AREA);BED=(cv2.Canny(_g,70,150)>0)&BMK;BED|=BMK&~(cv2.erode(BMK.astype(np.uint8),np.ones((3,3)))>0)
BX0,BY0=52,150                                       # brain top left on the canvas
ei,em=AN['eye'][:2];_ye,_xe=np.nonzero(em);ei,em=ei[_ye.min():_ye.max()+1,_xe.min():_xe.max()+1],em[_ye.min():_ye.max()+1,_xe.min():_xe.max()+1];ES=50/em.shape[0];_n=(int(em.shape[1]*ES),50);EIM=cv2.resize(ei,_n,interpolation=0);EMK=cv2.resize(em.astype(np.uint8),_n,interpolation=0)>0
EX0,EY0=176,226
def built(im,a,m,ed,x0,y0,k,t,dmg=0.,slant=.25):
    """solid below the building line, blueprint above it"""
    h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];ln=h*(1-k)+slant*(xx-w/2)*.6+3*np.sin(xx/5.);step=np.floor(ln/6)*6;so=m&(yy>step);D=(slice(y0,y0+h),slice(x0,x0+w));b=im[D];gh=m&~so;b[gh]=u8(b[gh]*.55+np.array([20,50,96])*.6);e=gh&ed&(((xx+yy)%4)<3);b[e]=(120,220,255);aa=a.astype(float)
    if dmg>0:
        n=noise(h,w,7,9);z=so&(n>1.5-2.0*dmg);aa[z]=aa[z]*np.array([.50,.20,.26])+np.array([44,4,16]);z2=so&(np.abs(n-(1.5-2.0*dmg))<.10);aa[z2]=(255,110,90)
    b[so]=u8(aa)[so];r=so&(yy<step+3);b[r]=(255,226,150);im[D]=b
def pole(im,a,b,w=2,cc=(244,184,60)):cv2.line(im,a,b,(40,18,18),w+2);cv2.line(im,a,b,cc,w);cv2.line(im,(a[0]-(1 if w>1 else 0),a[1]),(b[0]-(1 if w>1 else 0),b[1]),(255,230,150),1)
def scaff(im,x0,x1,y0,y1,nx,ny,fall=0.,seed=0,diag=True):
    r=np.random.default_rng(seed)
    for i in range(nx+1):x=int(lp(x0,x1,i/nx));pole(im,(x,y0-8),(x,y1))
    for j in range(ny+1):
        y=int(lp(y0,y1,j/ny))
        for i in range(nx):
            xa,xb=int(lp(x0,x1,i/nx)),int(lp(x0,x1,(i+1)/nx));f=cl(fall*2.2-r.uniform(0,1.2));d=int(200*f*f);an=int(26*f*(1 if i%2 else -1))
            if f<1:cv2.line(im,(xa-3,y+d),(xb+3,y+d+an),(40,18,18),7);cv2.line(im,(xa-3,y+d),(xb+3,y+d+an),(196,120,62),4);cv2.line(im,(xa-3,y+d-1),(xb+3,y+d-1+an),(244,190,120),1)
    for i in range(nx):
        if diag and i%2==0 and fall<.5:pole(im,(int(lp(x0,x1,i/nx)),y1),(int(lp(x0,x1,(i+1)/nx)),y0),1)
def site(t,k,ke,dmg=0.,fall=0.,bugs=0.):
    im=SITE.copy();scaff(im,46,216,136,284,5,4,0,1) if 0 else None
    built(im,BIM,BMK,BED,BX0,BY0,k,t,dmg);ed=EMK&~(cv2.erode(EMK.astype(np.uint8),np.ones((3,3)))>0);ed|=EMK&(np.abs(np.hypot(*(np.mgrid[0:50,0:EMK.shape[1]]-np.array([25,EMK.shape[1]*.62]).reshape(2,1,1)))-8)<.8);built(im,EIM,EMK,ed,EX0,EY0,ke,t,0,0)
    # scaffolding hugs the unfinished top and the eye
    ty=int(BY0+BIM.shape[0]*(1-k));scaff(im,44,206,140,ty+14,5,2,fall,2);scaff(im,172,234,206,int(EY0+50*(1-ke))+2,2,1,fall,3,False)
    # crane with a swinging block
    cx=int(120+44*math.sin(t*1.5));pole(im,(26,96),(26,300),4);pole(im,(16,100),(206,100),4);[pole(im,(26+i*18,100),(35+i*18,108),1) for i in range(10)];yb=int(122+10*math.sin(t*2.3));cv2.line(im,(cx,102),(cx,yb),(236,226,200),1);cv2.rectangle(im,(cx-9,yb),(cx+9,yb+13),(40,14,26),-1);cv2.rectangle(im,(cx-8,yb+1),(cx+8,yb+12),(230,150,146),-1);cv2.rectangle(im,(cx-8,yb+1),(cx+8,yb+3),(255,206,196),-1)
    for i in range(7):                                    # sparks at the building line
        q=(t*2.6+i*.37)%1;x=BX0+20+i*19;y=ty+6+int(3*math.sin(x/5.))-q*12
        if BB[int(y)%8,int(x)%8]>q*.8 and fall<.4:im[int(y):int(y)+2,int(x):int(x)+2]=(255,250,200)
    if bugs>0:
        for i in range(7):
            r=np.random.default_rng(60+i);a0=r.uniform(0,6.28);d=lp(170,r.uniform(18,62),ss(bugs,.05*i,.6+.05*i));crescent(im,124+math.cos(a0+t*.4)*d,214+math.sin(a0+t*.4)*d*.8,i*50+t*60,'sm')
    return im
def other(t):
    q=t-c['other']
    if t<c['brain']-.35:
        im=gate(t,False,c['but']+.1,c['cross']-.4);v,p=view(im,lp(150,118,ss(q,.1,1.1)),lp(372,396,ss(q,0,1.1)),lp(1.6,2.2,ss(q,.1,1.1)));LB(v,t,c['other']+.03,c['brain']-.38,'ON THE OTHER SIDE','A BABY',None,MINT,34);return v
    k=lp(.34,.60,ss(t,c['brain']-.3,c['early']));im=site(t,k,lp(.30,.80,ss(t,c['eyes'],c['early'])));v,p=view(im,*keys(t,[(c['brain']-.35,(118,212,1.42)),(c['eyes']-.05,(124,208,1.50)),(c['eyes']+.28,(180,236,1.72)),(c['built']+.10,(180,238,1.72)),(c['built']+.5,(134,222,1.20))]))
    LB(v,t,c['brain']-.30,c['eyes']-.02,'HIS BRAIN' if 0 else 'BRAIN','',None,GO);LB(v,t,c['eyes'],c['built']-.02,'AND EYES','',p(EX0+22,EY0+18),GO);LB(v,t,c['built'],c['early']-.02,'STILL','BEING BUILT',None,GO);return v
def tline(v,t,t0,pos,hot):
    y=int(lp(-80,30,ss(t,t0,t0+.18)));x0,x1=16,VW-16;h=66
    if y+h<2:return
    a=max(0,y);v[a:y+h,x0-4:x1+4]=(12,16,34);v[a:max(0,y+2),x0-4:x1+4]=(255,196,84);txt(v,(VW//2,y+14),'PREGNANCY',VT(32),(240,232,214),'mm');by=y+28;w=x1-x0-12
    for i in range(24):
        xa=x0+6+int(w*i/24);u=i/23;col=(int(lp(236,64,u)),int(lp(52,170,u)),int(lp(64,150,u)));on=1. if hot or i<0 else 1.;v[max(0,by):by+12,xa:xa+int(w/24)-1]=col
    txt(v,(x0+6,y+53),'EARLY',VT(32),(255,130,120),'lm');txt(v,(x1-6,y+53),'LATE',VT(32),(130,214,196),'rm')
    x=int(x0+6+w*pos);p=[np.array([(x,by+3),(x-8,by-9),(x+8,by-9)],np.int32)];cv2.polylines(v,p,True,(16,10,24),4);cv2.fillPoly(v,p,(255,246,214));v[by:by+13,x-1:x+2]=(255,255,255)
def early(t):
    q=t-c['early'];k=ss(t,c['worse']-.15,c['worse']+.5);im=site(t,.60,.80,k,k*.9,ss(q,0,1.));d=shake(t-c['worse']-.05,5);v,p=view(im,134+d[0],lp(210,206,ss(q,0,1.4))+d[1],lp(1.24,1.32,ss(q,0,1.5)));
    if k>.1:v=edge(v,(208,40,56))
    tline(v,t,c['early']+.02,lp(.90,.07,ss(q,.15,.62)),k);LB(v,t,c['early']+.05,c['worse']-.02,'THE EARLIER','',None,GO);LB(v,t,c['worse'],c['feel']-.02,'THE WORSE','THE DAMAGE',None,RED);return v
# ---------------------------------------------------------------- she feels nothing
def feel(t):
    q=t-c['feel'];im=u8(cv2.resize(cv2.resize(RM[60:360,120:290],(30,52),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)*.92);i=1 if .55<q<.67 else 0;a,m=FACE[i];put(im,a,m,150,262+2*math.sin(t*1.8),1.)
    x,y,r=222,372,46*ss(q,.12,.34)
    if r>4:
        def dr(b):
            b[:]=np.where(((X-x)**2+(Y-y)**2<r*r)[...,None],u8(PB*.9),b)
            for j in range(6):rbc(b,x-60+((j*31+t*44)%124),y-30+j*11,12,j+int(t*3),(.9,.8,.86))
            for j in range(4):crescent(b,x-60+((j*37+t*52+14)%124),y-26+j*17,j*80+t*40,'sm')
        lens(im,x,y,r,dr)
    v,p=view(im,150,lp(250,262,ss(q,0,1.3)),1.12);LB(v,t,c['feel']+.04,c['stay']-.02,'SHE MAY NOT','FEEL A THING',None,GO,34);return v
# ---------------------------------------------------------------- the cat stays
def stay(t):
    q=t-c['stay'];im=RM.copy();shadow(im,150,486,92,13,.45);sp(im,HM_['car0'],150,430,1.14);h=9*abs(math.sin(cl(q/.3)*math.pi))*(q<.3);shadow(im,150,392,48,8,.55);sp(im,(CT['okb'] if .62<q<.74 else CT['ok'][int(t*4)%6]),146,296-h,1.12);v,p=view(im,150,lp(300,292,ss(q,0,1.)),1.13+.06*ss(q,0,1.));b=card(v,q-.02,'GIVE AWAY','THE CAT',36)
    if t>c['can']-.12:cross(v,t-c['can']+.12,*b)
    return v
# ---------------------------------------------------------------- someone else, every day
def _floor():
    im=UTL.copy();k=Y>402;yy=np.maximum(Y-402,0);u=np.floor((X-150)/(26+yy*.10)/1.4)+np.floor(yy/22);a=ramp(np.clip(.62+.03*nz(4,3)-.16*(u%2)-.0008*yy,0,.99),hx('2a2c4c 444a70 646c94 8c96b8 b8c2d8 e2e8f2 ffffff'),.8);im[k]=a[k];im[402:406]=(250,250,255);im[396:402]=u8(im[396:402]*.55)
    # shelf with folded towels and a plant
    im[172:180,176:300]=(90,48,60);im[172:174,176:300]=(230,170,140);im[180:186,176:300]=u8(im[180:186,176:300]*.6)
    for i,cc in enumerate(((60,150,150),(240,190,80),(226,96,96))):y=172-14*(i+1);im[y:y+13,206:276]=cc;im[y:y+2,206:276]=u8(np.array(cc)*1.25);im[y+11:y+13,206:276]=u8(np.array(cc)*.6);cv2.ellipse(im,(206,y+6),(5,6),0,0,360,cc,-1)
    return im.astype(np.uint8)
UTF=_floor()
def litter(t):
    q=t-c['some'];im=UTF.copy();ph=(q*1.35)%1.;i=int(cl(1-abs(ph*2-1))*2.99);d=MAN[i];n=max(0,3-int(q*1.35+.25));shadow(im,150,478,120,14,.5);x0,y0=128,306;s=.80;ty=452
    tx=214;sp(im,HM_['tray'][n],tx,ty-6,.86) if 0 else None
    put(im,d['im'],d['m'],x0,y0,s);px,py=d['pt'][0];hx_,hy=x0+(px-150)*s,y0+(py-260)*s
    sp(im,HM_['tray'][min(3,n)],216,446,.90)
    lift=math.sin(ph*math.pi);sx,sy=hx_+30+6*lift,hy+42-12*lift;sp(im,HM_['scoop'],sx,sy,.66,78+12*lift)
    if lift>.35:
        cv2.ellipse(im,(int(sx+20),int(sy+20)),(9,6),0,0,360,(80,74,84),-1);cv2.ellipse(im,(int(sx+19),int(sy+18)),(8,5),0,0,360,(196,188,180),-1)
        for j in range(5):zz=(t*3+j*.21)%1;im[int(sy+26+34*zz):int(sy+28+34*zz),int(sx+12+j*4):int(sx+14+j*4)]=(222,216,206)
    v,p=view(im,lp(140,158,ss(q,0,2.2)),lp(318,312,ss(q,0,2.2)),lp(1.12,1.19,ss(q,0,2.2)))
    if t>c['every']-.45:                                 # a week of ticks
        for j in range(7):
            u=ss(t,c['every']-.42+.03*j,c['every']-.25+.03*j)
            if u>.36:
                x=17+j*34;y=int(lp(-40,74,u));v[y+3:y+33,x+3:x+33]=(20,10,26);v[y:y+30,x:x+30]=(16,14,24);v[y+2:y+28,x+2:x+28]=(246,241,226);v[y+2:y+8,x+2:x+28]=(214,72,72);tick(v,x+6,y+14,cl((t-c['every']+.10-.075*j)/.12),(30,170,110),.9)
    LB(v,t,c['some']+.04,c['every']-.03,'SOMEONE ELSE','DOES THE LITTER',None,MINT,34);LB(v,t,c['every'],c['fresh']-.02,'EVERY DAY','',None,GO,34);return v
# ---------------------------------------------------------------- the first day
def dial(im,x,y,r,k,t):
    """one turn from sun to sun"""
    d=np.hypot(X-x,Y-y);a=(np.arctan2(X-x,-(Y-y))/(2*math.pi))%1;cv2.circle(im,(x,y),r+5,(24,12,30),-1);cv2.circle(im,(x,y),r+3,(255,206,96),-1);cv2.circle(im,(x,y),r,(24,12,30),-1);s=d<r-1;ngt=np.abs(a-.5)<.25;p=np.where(ngt[...,None],np.array([30,34,92]),np.array([120,200,236]));v=p*(1.15-.35*d/r)[...,None];im[s]=u8(v)[s];f=s&(a>k)&(BB<.72);im[f]=u8(im[f]*.35)
    for j in range(24):
        q=j/24*2*math.pi;r0=r-(8 if j%6==0 else 5);cv2.line(im,(int(x+math.sin(q)*r0),int(y-math.cos(q)*r0)),(int(x+math.sin(q)*(r-2)),int(y-math.cos(q)*(r-2))),(255,246,220),2 if j%6==0 else 1)
    cv2.circle(im,(x,y-int(r*.55)),8,(255,214,80),-1);cv2.circle(im,(x-1,y-int(r*.55)-1),5,(255,244,170),-1);cv2.circle(im,(x,y+int(r*.55)),8,(236,236,250),-1);cv2.circle(im,(x+4,y+int(r*.55)-2),7,(30,34,92),-1)
    q=k*2*math.pi;e=(int(x+math.sin(q)*(r-9)),int(y-math.cos(q)*(r-9)));cv2.line(im,(x,y),e,(24,12,30),7);cv2.line(im,(x,y),e,(255,96,84),4);cv2.circle(im,(x,y),6,(24,12,30),-1);cv2.circle(im,(x,y),4,(255,230,150),-1)
def fresh(t):
    q=t-c['fresh'];im=UTL.copy();L=c['glove']-c['fresh'];k=cl(q/(L-.05))*.93;out=ss(t,c['least']+.55,c['glove']-.10);shadow(im,142,470,140,18,.5);sp(im,HM_['tray'][1] if out<.12 else HM_['tray'][0],142,412,1.42)
    if out>.02:
        x,y=lp(80,250,out),lp(396,300,out);sp(im,HM_['scoop'],x+20,y-18,1.0,0);cv2.ellipse(im,(int(x-8),int(y+6)),(17,10),0,0,360,(80,74,84),-1);cv2.ellipse(im,(int(x-9),int(y+3)),(16,9),0,0,360,(204,196,186),-1)
    dial(im,84,214,50,k,t);r=52*ss(q,.05,.26)
    def dr(b):
        for j,(dx,dy) in enumerate(((-16,-13),(18,-2),(-9,21))):sp(b,MI['egx'],212+dx+1.5*math.sin(t*1.6+j),222+dy,.52,0,None,(.60,.62,.72))
        for j in range(1):zz=(t*.8+j/3)%1;txt(b,(int(226+12*zz+4*math.sin(zz*6)),int(204-28*zz)),'z',VT(32),(236,240,250),'mm') if zz<.9 else None
    if r>5:lens(im,212,222,r,dr);cv2.line(im,(196,276),(122,372),(255,206,96),2) if out<.02 else None
    v,p=view(im,150,lp(300,290,ss(q,0,2.4)),1.12);LB(v,t,c['fresh']+.04,c['least']-.03,"FRESH MESS CAN'T",'INFECT ANYONE',None,MINT,34);LB(v,t,c['least'],c['glove']-.02,'FOR AT LEAST','A DAY',None,GO,34);return v
# ---------------------------------------------------------------- garden, sink, pan
def garden(t):
    q=t-c['glove'];im=SOIL.copy();
    for i,(x,y,s) in enumerate(((48,150,1.5),(150,128,1.6),(256,156,1.5))):shadow(im,x,y+48,34,8);sp(im,LF['seed'][i],x+math.sin(t*2+i),y,s,3*math.sin(t*1.8+i),None,(1.3,1.2,1.1))
    pr=abs(math.sin(q*5.4));y=lp(520,372,ss(q,-.05,.28))+9*pr;cv2.ellipse(im,(150,322),(int(58+5*pr),int(20+3*pr)),0,0,360,(36,14,12),-1);cv2.ellipse(im,(150,318),(int(52+4*pr),int(16+2*pr)),0,0,360,(112,64,38),-1);sp(im,LF['seed'][1],150,262+2*pr,2.0,3*math.sin(t*3),None,(1.3,1.2,1.1))
    sp(im,GLV,236,y+22,.78,-26);sp(im,GLM,64,y+22,.78,26)
    r=np.random.default_rng(3)
    for i in range(14):
        z=(q*2.2+r.uniform())%1;x=150+r.uniform(-70,70);yy=330-40*math.sin(z*math.pi)*r.uniform(.4,1);im[int(yy):int(yy)+3,int(x+20*(z-.5)):int(x+20*(z-.5))+3]=(150,96,58)
    v,p=view(im,150,lp(268,280,ss(q,0,1.)),1.13+.05*ss(q,0,1.));LB(v,t,c['glove']+.03,c['salad']-.02,'GLOVES','IN THE GARDEN',None,MINT,34);return v
def salad(t):
    q=t-c['salad'];im=KIT.copy();shadow(im,150,446,120,18,.6)
    # steel basin
    k=(((X-150)/132)**2+((Y-420)/52)**2<1);im[k]=ramp(np.clip(.50-.28*(X-150)/132*-1*.4+.10*np.sin(X/19.)-.003*(Y-380),0,.99),hx('28324a 46566e 6e8298 9eb0c2 ced8e2 f8fafc'),.8)[k];cv2.ellipse(im,(150,420),(132,52),0,0,360,(20,18,34),3);cv2.ellipse(im,(150,418),(128,48),0,180,360,(250,252,255),2);k=(((X-150)/112)**2+((Y-424)/38)**2<1);im[k]=ramp(np.clip(.55+.14*np.sin(X/8.+t*9)+.10*np.sin(Y/4.-t*12),0,.99),hx('165a86 2a86ae 58b2cc 9cdce4 e2fafa'),.8)[k]
    sp(im,HM_['tap'],85,268,1.0);wob=2*math.sin(t*7);sp(im,LF['let'],152+wob,384+1.5*math.sin(t*9),1.05,4*math.sin(t*5))
    x0=134;top=231;k=(np.abs(X-x0-1.5*np.sin(Y/9.-t*22))<8+1.2*np.sin(Y/6.-t*30))&(Y>top)&(Y<356);im[k]=ramp(np.clip(.62-.05*(X-x0)+.12*np.sin(Y/5.-t*34),0,.99),hx('2a86ae 58b2cc 9cdce4 e2fafa ffffff'),.8)[k]
    r=np.random.default_rng(5)
    for i in range(34):
        z=(t*1.9+r.uniform())%1;a=r.uniform(-2.9,-.25);s=r.uniform(50,110);x=x0+math.cos(a)*s*z;y=348+math.sin(a)*s*z*.8+95*z*z;d=r.integers(2,4)
        if 0<x<W-4 and y<470:im[int(y):int(y)+d,int(x):int(x)+d]=(226,250,255)
    for i in range(5):
        z=(q*1.1+i*.2)%1;sp(im,MI['egs'],150+(i-2)*30*(1+z),392+44*z,1.,0,1-z)
    v,p=view(im,150,lp(330,318,ss(q,0,.9)),1.16);LB(v,t,c['salad']+.03,c['cook']-.02,'WASH','THE SALAD',None,MINT,34);return v
def cook(t):
    q=t-c['cook'];im=COOK.copy();e=c['right']-c['cook'];k=ss(q,.05,e+.05)
    sp(im,HM_['pan'],176,384,1.08);j=2*math.sin(t*40)*(q<e)
    for i in range(26):                                    # flame ring under the pan
        a=i/26*math.pi;x=146-math.cos(a)*92;h=14+6*math.sin(t*19+i*2.2);y=436+math.sin(a)*12;p=np.array([(x-5,y),(x,y-h),(x+5,y)],np.int32);cv2.fillPoly(im,[p],(60,130,250));p=np.array([(x-2,y),(x,y-h*.55),(x+2,y)],np.int32);cv2.fillPoly(im,[p],(196,236,255))
    if t<c['right']-.02:sp(im,MT['pan'][int(k*6.99)],136,364+.4*j,1.02)
    else:
        z=t-c['right'];n=int(cl(z/.42)*9.99);sp(im,MT['cut'][n],136,362-3*math.exp(-z*9),.98)
        if z>.45:tick(im,206,300,cl((z-.45)/.16),(40,190,120),1.7)
    r=np.random.default_rng(int(t*15))
    for i in range(16):x,y=r.uniform(56,216),r.uniform(340,404);im[int(y):int(y)+2,int(x):int(x)+2]=(255,226,150)
    for i in range(6):
        z=(t*.6+i/6)%1;x=90+i*22+10*math.sin(z*7+i);y=326-150*z;m=(((X-x)/(9+16*z))**2+((Y-y)/(12+14*z))**2<1)&(BB<.42*(1-z));im[m]=u8(im[m]*.5+np.array([250,246,244])*.5)
    v,p=view(im,142,lp(322,330,ss(q,0,1.4)),lp(1.14,1.26,ss(q,0,1.4)));LB(v,t,c['cook']+.03,c['worry']-.02,'COOK THE MEAT','RIGHT THROUGH',None,GO,34);return v
# ---------------------------------------------------------------- blood tests
def bench(im,t,x1=True,x2=True):
    shadow(im,150,440,128,14,.5);ty=lambda s:drop(t,s,340,300)
    y1,y2=ty(c['test']-.12),ty(c['then']-.12);sp(im,HM_['rack'],150,372,1.10)
    back=im.copy()
    if x1:sp(im,HM_['tube'],102,y1-26,1.12)
    if x2:sp(im,HM_['tube2'],198,y2-26,1.12)
    # the front rail of the rack passes before the tubes
    k=(Y>322)&(Y<346);im[k]=back[k]
def tests(t):
    if t<c['test']-.13:
        q=t-c['worry'];im=u8(cv2.resize(cv2.resize(RM[60:360,120:290],(30,52),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)*np.array([.66,.68,.86]));a,m=FACE[4];put(im,a,m,150,272,1.06);v,p=view(im,150,262,1.14+.10*ss(q,0,.6));LB(v,t,c['worry']+.03,c['test']-.14,'WORRIED?','',None,GO,34);return v
    q=t-c['worry'];im=CLIN.copy();bench(im,t,True,t>c['then']-.4)
    if t>c['then']:
        k=ss(t,c['then']+.05,c['then']+.35);xe=int(lp(118,184,k));P=[np.array([(lp(118,184,u*k),206-26*math.sin(u*k*math.pi)) for u in np.linspace(0,1,14)]).round().astype(np.int32)];cv2.polylines(im,P,False,(20,12,26),8);cv2.polylines(im,P,False,(255,196,84),4)
        if k>.9:arr(im,186,212,.5,1,1.1)
    v,p=view(im,*keys(t,[(c['worry'],(120,290,1.36)),(c['then']-.1,(118,292,1.40)),(c['then']+.3,(150,296,1.16)),(c['found'],(150,296,1.19))]));LB(v,t,c['test'],c['then']-.02,'A BLOOD TEST','',None,RED,40);LB(v,t,c['then'],c['found']-.02,'THEN ANOTHER','',None,RED,40);return v
def treat(t):
    q=t-c['found'];im=CLIN.copy();bench(im,t);k=ss(t,c['treat']-.12,c['treat']+.18);x=lp(420,150,k)
    if k>0:shadow(im,x,462,92,10,.5);sp(im,HM_['blis'],x,420+3*math.sin(t*2),1.10,-4)
    lx=lp(150,150,k);r=44*ss(q,.05,.28)
    def dr(b):
        n=int(6*(1-ss(t,c['treat']+.1,c['treat']+.6))+.99)
        for j in range(6):
            a=j*1.05+t*.6;dd=22 if j else 0
            if j<max(1,n)-0:crescent(b,150+dd*math.cos(a),206+dd*math.sin(a),j*60+t*30,'sm',None if j<n else (.5,.5,.6))
    if r>5:
        lens(im,150,206,r,dr);h0,h1=(182,240),(222,286)
        for w,cc in((15,(24,12,24)),(10,(150,60,50)),(3,(236,140,110))):cv2.line(im,h0,h1,cc,w)
        if t>c['treat']+.35:tick(im,136,204,cl((t-c['treat']-.35)/.16),(80,230,150),1.8)
    v,p=view(im,150,lp(300,304,ss(q,0,1.2)),lp(1.14,1.20,ss(q,0,1.3)));LB(v,t,c['found']+.03,c['treat']-.02,'FOUND EARLY','',None,GO,34);LB(v,t,c['treat'],c['never']-.02,"THERE'S",'TREATMENT',None,OKG,34);return v
# ---------------------------------------------------------------- home
def home(t):
    q=t-c['never'];im=RM2.copy();shadow(im,70,488,56,11,.5);sp(im,HM_['car1'],68,442,.90);k=(((X-122)/50)**2+((Y-392)/12)**2<1)&(BB<.6);im[k]=u8(im[k]*.55);b=.5+.5*math.sin(t*2.1);sp(im,CT['curl'][int(b*5.99)],116,362,.62)
    d=HSIT[3 if .9<q<1.02 or 2.1<q<2.2 else (0,1,2,1)[int(t*2.2)%4]];shadow(im,166,484,52,9,.5);put(im,d['im'],d['m'],199,315,.74)
    for i in range(3):
        z=(t*.55+i/3)%1
        if z<.88:txt(im,(int(94+10*math.sin(z*6+i)),int(334-46*z)),'z',VT(32),(255,240,236),'mm')
    e=ss(t,c['when']-.10,c['when']+.45);v,p=view(im,lp(132,150,e),lp(338,284,e),lp(1.62,1.13,e))
    LB(v,t,c['never']+.04,c['when']-.03,'NEVER WHO','SHE LIVES WITH',None,MINT,34);LB(v,t,c['when'],LOOP+.02,"IT'S WHEN",'SHE MEETS IT',None,RED,34);return v
SC=[('0',hook),('what',stare),('para',para),('soil',src),('ago',years),('body',met),('but',split),('no',first),('other',other),('early',early),('feel',feel),('stay',stay),('some',litter),('fresh',fresh),('glove',garden),('salad',salad),('cook',cook),('worry',tests),('found',treat),('never',home)]
def frame(t):
    if t>=LOOP:v,p=view(hall(t-DUR,False),150,294,1.12)
    else:v=[g for n,g in SC if n=='0' or t>=c[n]][-1](t)
    return cuts(v,t,C,[n for n,_ in SC[1:] if n not in('no','early')]+[c['brain']-.35,c['test']-.13,LOOP])
if __name__=='__main__':main('innocentcat',frame,DUR,sys.argv)
