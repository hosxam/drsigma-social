"""His ear hurts at midnight: the eardrum as a tight drum skin, the little room behind it, and an antibiotic that waits in the drawer."""
import sys;sys.path[:0]=['/home/claude/px/vid/drumskin','/home/claude/px']
from util import *
D_='/home/claude/px/vid/drumskin/';L_=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'));os.chdir('/home/claude/px')
C,DUR=cues('drumskin',dict(hold=('and hes holding',0,-.06),why=('so why',0,-.05),leave=('leave the',0,0),drw=('in the drawer',0,-.10),beh=('behind the eardrum',0,-.07),little=('a little room',0,-.05),one=('one narrow',0,-.08),into=('into the back',0,-.05),cold=('then he caught',0,-.08),acold=('a cold',0,.02),tube=('the tube',0,-.07),swell=('swelled',0,-.05),fluid=('fluid filled',0,-.10),germs=('and germs',0,-.05),now=('now the drum',0,-.07),pain=('thats the pain',0,-.07),but=('but his',0,-.08),clear=('they clear',0,-.06),opens=('the tube',1,-.06),opn=('opens',0,0),drains=('the room',1,-.06),most=('for most',0,-.08),takes=('that takes',0,-.05),noab=('with no',0,-.08),cant=('the pain cant',0,-.08),treat=('so treat',0,-.07),para=('paracetamol',0,-.08),ibu=('ibuprofen',0,-.10),dose=('the right',0,-.10),some=('and some',0,-.07),under=('under two',0,-.08),run=('a running',0,-.06),very=('very unwell',0,-.06),fever=('or a high',0,-.06),wont=('that wont',0,-.05),notb=('not better',0,-.08),worse=('getting worse',0,-.05),starts=('then he starts',0,-.08),sw=('but a swelling',0,-.07),hosp=('straight to',0,-.08),fri=('by friday',0,-.08),nine=('by nine',0,-.05),still=('the antibiotic',2,-.08),drawer=('drawer',1,0)),tail=1.15)
c=C;GRN=(30,160,110);AMBR=(230,150,40);BLU=(60,130,230)
def LB(v,t,a,b,s1,s2='',acc=RED,y=None,ptr=None):label(v,t,a,b,s1,s2,26,(366 if s2 else 390) if y is None else y,ptr,acc)
BD,DW,DC,E,OT,CE,ME,HO=[L_(n) for n in('bed','draw','doc','ear','x_otos','x_cells','x_meds','x_hosp')];FC,FK,FS,FE,FB_,FW=[L_('f_'+n) for n in('cry','cold','sleep','ears','baby','scale_')]
LOOP=DUR-.62
# ---------------------------------------------------------------- the score
def press(t):return float(np.interp(t,[0,c['tube'],c['fluid']+.1,c['germs'],c['now']+.5,c['clear'],c['opens'],c['drains'],c['drains']+.75,c['cant']-.05,c['cant'],c['still']-1.7,c['still']-1.69,DUR],[.12,.12,.2,.62,1.,1.,.9,.8,.12,.12,1.,1.,.12,.12]))
def gauge(v,t):
    q=ss(t,c['beh']+.35,c['beh']+.55)*(1-ss(t,LOOP-.12,LOOP))
    if q<=0:return
    x,w,h=10,250,32;y=int(lp(-46,22,q));p=press(t);col=(70,214,140) if p<.35 else (246,176,50) if p<.75 else (244,70,74);a=max(0,y);z=v[a+4 if a else 0:max(0,y+h+4),x+4:x+w+4];z[:]=(z*.35).astype(np.uint8);v[max(0,y-2):max(0,y+h+2),x-2:x+w+2]=(12,8,26);v[a:max(0,y+h),x:x+w]=(26,24,56);v[a:max(0,y+2),x:x+w]=col
    if y>4:
        txt(v,(x+7,y+17),'DRUM PRESSURE',VT(32),(226,226,250),'lm');n=7
        for i in range(n):
            X0=x+180+i*9;on=p*n>i+.35;v[y+8:y+h-7,X0:X0+7]=col if on else (52,50,88)
            if on:v[y+8:y+10,X0:X0+7]=tuple(min(255,k+60) for k in col)
# ---------------------------------------------------------------- bedroom
def clockhands(im,cx,cy,r,h,sec=None,ry=None):
    ry=ry or r
    for i in range(12):
        a=i*math.pi/6;s=.86;x,y=cx+r*s*math.sin(a),cy-ry*s*math.cos(a);w=2 if i%3==0 else 1;im[int(y)-w:int(y)+w+1,int(x)-w:int(x)+w+1]=(60,30,70)
    f=lambda a,l,w,col:cv2.line(im,(int(cx),int(cy)),(int(round(cx+r*l*math.sin(a))),int(round(cy-ry*l*math.cos(a)))),col,w)
    f(h/12*2*math.pi,.50,5,(34,20,58));f((h%1)*2*math.pi,.74,3,(34,20,58))
    if sec is not None:f(sec/60*2*math.pi,.78,1,(214,40,56))
    cv2.circle(im,(int(cx),int(cy)),4,(34,20,58),-1);cv2.circle(im,(int(cx),int(cy)),2,(250,200,90),-1)
KX,KY=BD['clk'][0];KR=BD['clk'][1][0]-KX;KRY=KY-BD['clk'][2][1]
def bedim(k,h,sec):im=BD[k].copy();clockhands(im,KX,KY,KR,h,sec,KRY);return im
def rings(v,x,y,t,rate=1.6,col=(255,90,80),n=2,r0=10,r1=44,arc=None):
    for i in range(n):
        q=(t*rate+i/n)%1;r=int(lp(r0,r1,q));w=3 if q<.4 else 2 if q<.75 else 1
        if arc:cv2.ellipse(v,(int(x),int(y)),(r,r),0,arc[0],arc[1],(60,10,20),w+2);cv2.ellipse(v,(int(x),int(y)),(r,r),0,arc[0],arc[1],col,w)
        else:cv2.circle(v,(int(x),int(y)),r,(60,10,20),w+2);cv2.circle(v,(int(x),int(y)),r,col,w)
def motes(v,t,n=14,col=(255,226,160),seed=3):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=int((r.uniform(0,VW)+12*math.sin(t*.6+i))%VW);y=int((r.uniform(50,360)-t*r.uniform(4,10))%360)
        if math.sin(t*1.2+i*2)>-.1:v[y,x]=dclip(v[y,x]*.4+np.array(col)*.6)
def tears(v,p,t,pts):
    for j,(x,y) in enumerate(pts):
        for o in(0,.5):
            q=(t*.75+o+j*.27)%1;X0,Y0=p(x+(1 if j else -1)*3*q,y+q*34);h=int(3+3*q)
            if q<.86:v[Y0-h:Y0+3,X0-2:X0+3]=(70,120,200);v[Y0-h+1:Y0+2,X0-1:X0+2]=(150,206,250);v[Y0-1:Y0+1,X0-1:X0]=(255,255,255)
FACEC=(138,232);EARF=(172,215)
def hookbed(t):
    f=['r0','r2','r2','r3'];k=f[min(3,int(t/.075))] if t<.30 else ('h1' if (t*1.55)%1>.52 else 'h0');s=shake(t-.26,5);h=11.985+min(1,max(0,t-.02)/.12)*.015;im=bedim(k,h,(t*1.+58)%60);z=keys(t,[(0,(222,250,1.)),(1.25,(222,250,1.02)),(c['hold'],(196,262,1.16))]);v,p=vw(im,z[0]+s[0],z[1]+s[1]+(1.2*math.sin(t*9.7) if t>.4 else 0),z[2])
    if t<1.1:X0,Y0=p(KX,KY);rings(v,X0,Y0,t,2.2,(255,226,120),2,int(KR*1.25),int(KR*1.9))
    if t>.34:X0,Y0=p(221,232);rings(v,X0,Y0,t,1.7,(255,96,84),2,14,36,(-70,70))
    motes(v,t);return v
def facecry(t,a,b,z0=1.45,z1=1.62,calm=False):
    if calm:k='c4' if (t%1.5)<.12 else 'c3'
    else:k=('c0','c1','c2','c1')[int(t*3.4)%4]
    z=lp(z0,z1,ss(t,a,b));dy=1.4*math.sin(t*(5 if calm else 10.5));v,p=vw(FC[k],FACEC[0]+8,FACEC[1]+6+dy,z);X0,Y0=p(*EARF);rings(v,X0,Y0,t,1.7,(255,96,84),3,16,62,(-75,75))
    if not calm:tears(v,p,t,((131,254),(160,263)))
    motes(v,t);return v
def drawer(t,k,cx=170,cy=262,z=1.12,dx=0):
    v,p=vw(DW[k],cx+dx,cy,z);motes(v,t,18);return v,p
DQ=DW['q'][0]
def pushin(t):
    q=ss(t,c['drw']-.02,c['drw']+.46);k='H%d'%(4-int(round(q*4)));s=shake(t-(c['drw']+.46),5);return drawer(t,k,168+s[0],268+s[1],lp(1.06,1.22,ss(t,c['leave'],c['beh'])))
# ---------------------------------------------------------------- the ear cut open
KS=np.linspace(-1,1,17);SS=np.linspace(0,1,6);EHH,EWW=E['x'].shape
_A=np.linalg.lstsq(np.stack([E['x'][::40,::40].ravel(),E['y'][::40,::40].ravel(),np.ones(E['x'][::40,::40].size)],1),np.stack(np.meshgrid(np.arange(EWW)[::40],np.arange(EHH)[::40]),-1).reshape(-1,2).astype(float),rcond=None)[0]
ep=lambda x,y:tuple(np.array([x,y,1.])@_A)
GYY,GXX=np.mgrid[0:EHH,0:EWW];DRM=(GYY<206)|(GXX>214);EYX=E['x'];EYY=E['y'];TLB=np.tile(B8+.5,(EHH//8+1,EWW//8+1))[:EHH,:EWW]
TUB=[(.585,.075),(.640,.010),(.690,-.085),(.735,-.205),(.775,-.335),(.815,-.465),(.850,-.590),(.875,-.680),(.93,-.80)];_TL=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(TUB),axis=0).T))];tubp=lambda q:ep(np.interp(q*_TL[-1],_TL,[a for a,_ in TUB]),np.interp(q*_TL[-1],_TL,[b for _,b in TUB]))
DRX=np.array([.385,.165]);AXD=np.array([math.cos(math.radians(24)),math.sin(math.radians(24))]);UPD=np.array([-AXD[1],AXD[0]])
def drumx(k,r=0.):q=(k+1)/2;d=.066*(1-abs(r))**1.25*(1-q)-.105*max(0,1-abs(r)**2.3)**.85*q;return ep(*(DRX+AXD*d+UPD*.15*r))
_c={}
def earbase(k,s):
    i=int(np.argmin(abs(KS-k)));j=int(np.argmin(abs(SS-s)))
    if (i,j) not in _c:
        if len(_c)>12:_c.clear()
        im=E['tub'][j].copy();im[DRM]=E['dr'][i][DRM];_c[i,j]=im
    return _c[i,j].copy(),i,j
RIN=(E['room']<.004)|(E['can']<.002)
def earim(t,k,s,lev,thick=1.):
    """k drum -1..1, s lining swollen shut 0..1, lev height of the fluid (ear units, None = air)"""
    im,i,j=earbase(k,s)
    if lev is not None:
        yy=EYY-lev-.006*np.sin(EYX*38+t*4.2)-.004*np.sin(EYX*71-t*3);wet=((RIN&(E['side'][i]>-.003))|((E['tubd'][j]<-.002)&(EYY<.03)&(EYY>-.70)))&(yy<0);dp=np.clip(-yy/.30,0,1);sw=np.sin(EYX*26+3*np.sin(EYY*19+t*.9)+t*1.3)
        w=im[wet].astype(float);g=np.floor((.50+.14*sw[wet]-.18*dp[wet])*5+TLB[wet]*1.0)/5;im[wet]=dclip(w*.34+(np.array([250,226,110])*g[:,None]+np.array([92,78,18]))*.92);top=wet&(yy>-.014);im[top]=(255,240,170);im[wet&(yy<=-.014)&(yy>-.022)]=(150,106,40)
    return im
RG=np.random.default_rng(21);GM=[]
while len(GM)<26:
    x,y=RG.uniform(.43,.63),RG.uniform(.02,.42);X0,Y0=ep(x,y)
    if E['room'][int(Y0),int(X0)]<-.030 and E['side'][16][int(Y0),int(X0)]>.03 and all(math.hypot(x-a,y-b)>.036 for a,b,*_ in GM):GM.append((x,y,RG.uniform(0,6.28),RG.uniform(.8,1.15)))
GM.sort(key=lambda g:g[1])
WC=[((.655,.30),(.575,.30)),((.655,.055),(.555,.10)),((.40,.405),(.475,.29)),((.50,.045),(.480,.12)),((.640,.24),(.545,.205)),((.60,.42),(.530,.375))]
def germs(im,t,n,clr=None):
    """n shown; clr(i) = 0..1 eaten"""
    for i,(x,y,a,s) in enumerate(GM[:int(n)]):
        q=clr(i,x,y) if clr else 0
        if q>=1:continue
        X0,Y0=ep(x+.010*math.sin(t*1.7+a),y+.010*math.cos(t*1.4+a*2));g=CE['g'][int((a+t*(.9 if i%2 else -.7))/math.pi*8)%8];z=s*(1-.7*q)*min(1,max(.2,(n-i)*1.3));st(im,g,X0,Y0,z,al=1-q*.6)
def whites(im,t,t0,t1=None,sz=.44):
    P=[]
    for i,(a,b) in enumerate(WC):
        q=ss(t,t0+i*.11,t0+.75+i*.11)
        if q<=0:P.append(None);continue
        x,y=lp(a[0],b[0],q),lp(a[1],b[1],q);x+=.022*math.sin(t*1.5+i*2)*q;y+=.022*math.cos(t*1.2+i)*q
        if t1 is not None:u=ss(t,t1+i*.06,t1+.7+i*.06);x,y=lp(x,.62,u),lp(y,.03-.03*i*0,u)
        X0,Y0=ep(x,y);w=CE['w'][int(t*5+i)%6];s=sz*(.55+.45*q)*(1 if t1 is None else 1-.8*ss(t,t1+.35+i*.06,t1+.75+i*.06));shadow(im,X0+3,Y0+5,24*s/.44,20*s/.44,.5)
        if s>.12:st(im,w,X0,Y0,s*(1+.05*math.sin(t*6+i)))
        P.append((x,y))
    return P
def specks(im,t,a=1.):
    r=np.random.default_rng(5)
    for i in range(26):
        x,y=r.uniform(.43,.62),r.uniform(.03,.42);X0,Y0=ep(x+.02*math.sin(t*.9+i),y+.02*math.cos(t*.7+i*1.3))
        if E['room'][int(Y0),int(X0)]<-.02 and math.sin(t*2+i)>-.3 and E['side'][0][int(Y0),int(X0)]>.02:im[int(Y0):int(Y0)+2,int(X0):int(X0)+2]=(255,240,226)
def tubedrops(im,t,rate=.42,n=5,col=(214,236,250),a=0.,b=1.,s=1.):
    for i in range(n):
        q=(t*rate+i/n)%1
        if not a<q<b:continue
        x,y=tubp(q);r=max(2,int((3.2 if .12<q<.8 else 4.5)*s));cv2.ellipse(im,(int(x),int(y)),(r,r+2),14,0,360,(70,50,90),-1);cv2.ellipse(im,(int(x),int(y)),(r-1,r+1),14,0,360,col,-1);im[int(y)-2:int(y),int(x)-1:int(x)+1]=(255,255,255)
def cam(t,ks):x,y,z=keys(t,[(a,b) for a,b in ks]);z=max(z,VW/(EWW-2));hx_,hy=VW/2/z,VH/2/z;return min(max(x,hx_),EWW-hx_),min(max(y,hy),EHH-hy),z
RM=ep(.52,.19);DM=drumx(-1,0);NO=ep(.95,-.80)
# ---------------------------------------------------------------- the drum face on
def oto(t,k,cx=VW//2,cy=214,z=1.):
    v=OBG.copy();i=int(np.clip(round((k+1)/2*7),0,7));a=OT['f'][i];r=int(118*z*(1+.012*math.sin(t*7)*(k>0)));s=int(r*2/ .80);b=cv2.resize(a,(s,s),interpolation=0);yy,xx=np.mgrid[0:s,0:s];m=np.hypot(xx-s/2,yy-s/2)<r;x0,y0=int(cx-s/2),int(cy-s/2);ys0,ys1,xs0,xs1=max(0,y0),min(VH,y0+s),max(0,x0),min(VW,x0+s);M_=m[ys0-y0:ys1-y0,xs0-x0:xs1-x0]
    cv2.circle(v,(cx+4,cy+7),r+14,(8,6,20),-1);cv2.circle(v,(cx,cy),r+13,(16,14,34),-1);cv2.circle(v,(cx,cy),r+10,(84,92,132),-1);cv2.ellipse(v,(cx,cy),(r+8,r+8),0,150,290,(170,182,214),3);cv2.circle(v,(cx,cy),r+3,(16,14,34),-1);v[ys0:ys1,xs0:xs1][M_]=b[ys0-y0:ys1-y0,xs0-x0:xs1-x0][M_];return v,r
OBG=ramp(np.clip(.34+.13*noise(VH,VW,30,6)+.05*noise(VH,VW,5,7)+.22*np.exp(-(((np.arange(VW)-80)/130)[None]**2+((np.arange(VH)-120)/170)[:,None]**2)),0,.99),hx('0c1034 141a4e 1e286c 2c3a8a 4052a4 5c70bc'),.9).astype(np.uint8)
def tight(v,cx,cy,r,q,t):
    """pull arrows round the rim: the skin is stretched"""
    for i in range(8):
        a=i*math.pi/4+.39;d=r-16+7*abs(math.sin(t*5+i*.4))*q;arrow(v,int(cx+math.cos(a)*d),int(cy+math.sin(a)*d),a,.75*q,(255,236,150))
def page(v,x,y,n,q,on,sz=(74,84)):
    """one calendar day; q 0..1 flips in, on = done"""
    if q<=0:return
    w,h=sz;hh=max(4,int(h*ss(q,0,1)));y1=y+hh;v[y+4:y1+4,x+4:x+w+4]=(v[y+4:y1+4,x+4:x+w+4]*.35).astype(np.uint8);v[y-2:y1+2,x-2:x+w+2]=(22,14,34);v[y:y1,x:x+w]=(250,244,228);v[y:min(y1,y+29),x:x+w]=(40,150,120) if on else (206,52,66)
    if q>.75:
        for u in(.25,.75):X0=int(x+w*u);v[y-6:y+5,X0-2:X0+2]=(180,190,206);v[y-6:y+5,X0+1:X0+2]=(80,90,110)
        txt(v,(x+w//2,y+16),'DAY',VT(32),(255,255,255),'mm');txt(v,(x+w//2,y+57),str(n),VT(48),(34,24,54),'mm')
# ---------------------------------------------------------------- tiles: who needs it now
def crop_(im,x0,y0,w,h,W2,H2):return cv2.resize(im[y0:y0+h,x0:x0+w],(W2,H2),interpolation=0)
TW,THH=118,122
def onto(im,m,col):a=im.copy();h,w=m.shape;g=ramp(np.clip(.45+.12*noise(h,w,24,5)+.18*(1-np.arange(h)[:,None]/h),0,.99),hx(col),.9).astype(np.uint8);a[~m]=g[~m];return a
BB=[onto(FB_['b%d'%i],FB_['b%dm'%i],'2a1640 48246a 6e3a90 9458b0 b880cc') for i in(0,1)];EB=onto(FE['ear'],FE['earm'],'0a2434 104054 1a6074 2c8494 4ca8ac')
EP=(int(FE['ew'][0][0]),int(FE['ew'][0][1]))
_ty=max(0,min(520-128,EP[1]-46));_tx=max(0,min(300-124,EP[0]-52))
def tile(v,i,t,t0,x,y):
    q=t-t0
    yy,xx=slice(y,y+THH),slice(x,x+TW);v[y+5:y+THH+7,x+5:x+TW+7]=(v[y+5:y+THH+7,x+5:x+TW+7]*.35).astype(np.uint8);v[y-3:y+THH+3,x-3:x+TW+3]=(22,12,30);k=ss(q,0,.22)
    if i==0:pic=crop_(BB[1 if (t%1.7)<.12 else 0],91,186,118,122,TW,THH)
    elif i==1:
        pic=crop_(EB,_tx,_ty,124,128,TW,THH).copy();ex,ey=int((EP[0]-_tx)*TW/124),int((EP[1]-_ty)*THH/128)
        for o in(0,.5):
            u=(t*.8+o)%1;Y0=int(ey+8+u*56);X0=int(ex+3-u*3);h=int(4+8*min(1,u*2));cv2.ellipse(pic,(X0,Y0),(4,h),0,0,360,(120,84,20),-1);cv2.ellipse(pic,(X0,Y0),(3,h-1),0,0,360,(246,216,110),-1);pic[max(0,Y0-2):Y0+1,X0-1:X0]=(255,252,220)
        cv2.line(pic,(ex+3,ey+4),(ex+2,ey+26),(214,176,80),3)
    elif i==2:pic=crop_(FS['u1' if (t%1.3)<.5 else 'u0'],40,36,122,126,TW,THH)
    else:
        pic=onto(np.zeros((THH,TW,3),np.uint8),np.zeros((THH,TW),bool),'2a0a1c 4c1428 742034 9c3440 c25450').copy();lv=ss(q,.15,.55);X0=34;cv2.line(pic,(X0,16),(X0,84),(24,10,20),19);cv2.circle(pic,(X0,94),17,(24,10,20),-1);cv2.line(pic,(X0,16),(X0,84),(226,236,244),14);cv2.circle(pic,(X0,94),14,(226,236,244),-1);cv2.circle(pic,(X0,94),11,(220,36,48),-1);yt=int(lp(80,18,lv)+1.5*math.sin(t*6));cv2.line(pic,(X0,yt),(X0,90),(220,36,48),7);pic[90:93,X0-7:X0-3]=(255,190,190);pic[20:80,X0-5:X0-4]=(255,255,255)
        for j in range(6):pic[20+j*11:22+j*11,X0+11:X0+(20 if j%2 else 16)]=(255,226,210)
        for j in range(3):                                         # nights go by, it stays high
            u=ss(q,.45+j*.28,.62+j*.28);xx_,yy_=84,24+j*36
            if u>0:r=int(13*u);cv2.circle(pic,(xx_,yy_),r+2,(24,10,20),-1);cv2.circle(pic,(xx_,yy_),r,(255,226,130),-1);cv2.circle(pic,(xx_+6,yy_-4),max(1,r-2),(66,22,46),-1)
    a=v[yy,xx];a[:]=pic if q>0 else a
    w=int(TW*(1-k)) if q>0 else TW                              # the door swings away
    if w>2:
        d=DOOR[:, np.linspace(0,TW-1,w).astype(int)];v[y:y+THH,x:x+w]=d if q>0 else DOOR;v[y:y+THH,x+w-1:x+w]=(16,8,24)
        if q<=0:cv2.circle(v,(x+TW-16,y+THH//2),6,(40,20,10),-1);cv2.circle(v,(x+TW-16,y+THH//2),5,(236,176,60),-1);v[y+THH//2-3:y+THH//2-1,x+TW-18:x+TW-16]=(255,240,190);txt(v,(x+TW//2-4,y+THH//2),'?',VT(48),(190,236,226),'mm')
    if q>.2:tick(v,x+TW-18,y+THH-17,q-.2,.8)
_yy,_xx=np.mgrid[0:THH,0:TW];DOOR=ramp(np.clip(.46+.07*np.sin(_xx*.22+2.6*noise(THH,TW,26,8)+_yy*.03)+.05*noise(THH,TW,3,9)-.10*_xx/TW,0,.99),hx('0a2c34 125058 1e7a80 36a29e 62c4b8 98dece'),.9).astype(np.uint8).copy();_b=((_xx-11)*(TW-12-_xx)>=0)&((_yy-11)*(THH-12-_yy)>=0);_e=_b&~(((_xx-14)*(TW-15-_xx)>=0)&((_yy-14)*(THH-15-_yy)>=0));DOOR[_e]=(12,54,62)
DARK=dclip(vw(DW['N4'],170,262,1.12)[0]*.42).astype(np.uint8)
def need(t):
    n=sum(t>=c[k] for k in('under','run','very','fever'));v=DARK.copy();[tile(v,i,t,c[k],x,y) for i,(k,x,y) in enumerate((('under',12,66),('run',140,66),('very',12,200),('fever',140,200)))];return v
# ---------------------------------------------------------------- relief
SHELF=ramp(np.clip(.52+.10*noise(VH,VW,34,14)+.05*noise(VH,VW,4,15)+.12*(1-np.arange(VH)[:,None]/VH),0,.99),hx('14304a 1e4864 2c6484 4284a2 66a6bc 94c8d2'),.9).astype(np.uint8).copy()
SHELF[318:]=ramp(np.clip(.50+.08*np.sin(np.arange(VW)[None]*.06+3*noise(VH-318,VW,40,3)+np.arange(VH-318)[:,None]*.25)+.05*noise(VH-318,VW,3,4),0,.99),hx('4a2434 7a4448 a66a5a d09a72 eec496'),.9);SHELF[316:320]=(44,18,34);SHELF[320:323]=(248,214,168)
def osyr(v,x,y,fill,s=1.):
    """oral syringe, upright, no needle; fill 0..1"""
    w,h=17,120;x,y=int(x),int(y);cv2.rectangle(v,(x-w-2,y-2),(x+w+2,y+h+2),(20,14,40),-1);cv2.rectangle(v,(x-w,y),(x+w,y+h),(214,232,242),-1);v[y:y+h,x-w:x-w+5]=(246,252,255);v[y:y+h,x+w-4:x+w+1]=(160,184,206);b=y+h-int((h-22)*fill);cv2.rectangle(v,(x-w+2,b),(x+w-2,y+h),(232,70,76),-1);v[b:y+h,x-w+3:x-w+6]=(255,150,140);v[b:b+2,x-w+2:x+w-1]=(255,190,180)
    cv2.rectangle(v,(x-w+1,b-10),(x+w-1,b-1),(44,40,70),-1);v[b-9:b-7,x-w+2:x+w-1]=(110,104,150);t0=b-10-94;cv2.rectangle(v,(x-7,t0),(x+7,b-10),(20,14,40),-1);cv2.rectangle(v,(x-5,t0),(x+5,b-10),(236,240,248),-1);cv2.rectangle(v,(x-20,t0-8),(x+20,t0),(20,14,40),-1);cv2.rectangle(v,(x-18,t0-6),(x+18,t0-1),(236,240,248),-1);cv2.rectangle(v,(x-26,y-7),(x+26,y+1),(20,14,40),-1);cv2.rectangle(v,(x-24,y-5),(x+24,y-1),(190,208,224),-1)
    for i in range(1,11):v[y+h-i*10:y+h-i*10+1,x+w-(14 if i%5==0 else 9):x+w-1]=(30,24,60)
    cv2.rectangle(v,(x-7,y+h+1),(x+7,y+h+14),(20,14,40),-1);cv2.rectangle(v,(x-5,y+h+1),(x+5,y+h+12),(214,232,242),-1);v[y+h+1:y+h+12,x-3:x+3]=(232,70,76)
def dial(v,cx,cy,r,q,t):
    cv2.circle(v,(cx+3,cy+4),r+3,(30,50,60),-1);cv2.circle(v,(cx,cy),r+3,(24,14,36),-1);cv2.circle(v,(cx,cy),r,(214,62,66),-1);cv2.circle(v,(cx,cy),r-6,(24,14,36),-1);cv2.circle(v,(cx,cy),r-7,(250,246,232),-1)
    for i in range(13):a=math.radians(-120+i*20);e,f=(r-10),(r-(18 if i%3==0 else 14));cv2.line(v,(int(cx+e*math.sin(a)),int(cy-e*math.cos(a))),(int(cx+f*math.sin(a)),int(cy-f*math.cos(a))),(40,30,70),2 if i%3==0 else 1)
    a=math.radians(-120+240*.40*q+1.6*math.sin(t*9)*q);cv2.line(v,(cx,cy),(int(cx+(r-16)*math.sin(a)),int(cy-(r-16)*math.cos(a))),(220,40,54),3);cv2.circle(v,(cx,cy),5,(24,14,36),-1);cv2.circle(v,(cx,cy),2,(255,220,120),-1);txt(v,(cx,cy+17),'WEIGHT',SK,(60,44,90),'mm')
def wclock(v,cx,cy,r,h,sec=None):
    cv2.circle(v,(cx+4,cy+5),r+3,(10,8,28),-1);cv2.circle(v,(cx,cy),r+3,(26,8,26),-1);cv2.circle(v,(cx,cy),r,(206,50,58),-1);cv2.ellipse(v,(cx,cy),(r-3,r-3),0,170,290,(250,140,120),2);cv2.circle(v,(cx,cy),int(r*.84),(26,8,26),-1);cv2.circle(v,(cx,cy),int(r*.84)-1,(248,242,230),-1);clockhands(v,cx,cy,r*.84,h,sec)
SWB=onto(np.zeros((520,300,3),np.uint8),np.zeros((520,300),bool),'2a0614 520a1e 821428 b02434 d04040');SWI=[]
for i in range(4):a=SWB.copy();m=FE['swm%d'%i];o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;a[o]=(250,226,200);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;a[o]=(20,8,20);a[m]=FE['sw%d'%i][m];SWI.append(a)
SP=FE['swp'][:2]
def ghost(v,p,q,t):
    """the bottle seen through the drawer front"""
    if q<=0:return
    cx,cy=p(DQ[0]+4,DQ[1]-2);k=TL[:VH,:VW]<.62*q;P=[(-56,-15),(-52,-19),(34,-19),(44,-10),(48,-10),(48,-14),(66,-14),(66,14),(48,14),(48,10),(44,10),(34,19),(-52,19),(-56,15)];P=np.array([(cx-a,cy+b) for a,b in P],np.int32);m=np.zeros((VH,VW),np.uint8);cv2.fillPoly(m,[P],1);m=(m>0)&k;v[m]=dclip(v[m]*.35+np.array([240,130,170])*.65);cv2.polylines(v,[P],True,(255,240,246) if q>.9 else (200,150,180),2)
    if q>.7:lab=np.zeros_like(v);cv2.rectangle(v,(cx-26,cy-14),(cx+44,cy+14),(250,240,214),-1);txt(v,(cx+9,cy-6),'ANTI-',SK,(150,20,60),'mm');txt(v,(cx+9,cy+5),'BIOTIC',SK,(150,20,60),'mm')
CU=['hold','why',c['leave']+.10,'beh',c['beh']+.50,'cold','tube','fluid','now','pain','but','opens','drains','most','cant','treat','dose','some',c['under']-.12,'notb','starts','sw','hosp','fri','still',LOOP]
def frame(t):
    if t<c['hold']:v=hookbed(t);LB(v,t,.32,c['hold']-.10,'MIDNIGHT',"HE'S FIVE",BLU)
    elif t<c['why']:v=facecry(t,c['hold'],c['why']);LB(v,t,c['hold']+.06,c['why']-.06,"HE'S HOLDING",'HIS EAR')
    elif t<c['leave']+.10:
        k=1 if (t%1.1)<.10 else (2 if (t*2)%1>.5 else 0);z=keys(t,[(c['why'],(168,258,1.06)),(c['leave']+.10,(176,268,1.12))]);im=DC[k].copy();clockhands(im,154,90,32,12.02,None,31);v,p=vw(im,*z);motes(v,t);LB(v,t,c['why']+.04,c['leave']+.06,'WHY DOES','THE DOCTOR...',AMBR)
    elif t<c['beh']:v,p=pushin(t);LB(v,t,c['leave']+.14,c['beh']-.04,'LEAVE IT IN','THE DRAWER?',AMBR)
    elif t<c['beh']+.50:q=(t-c['beh'])/.5;v,p=vw(EB,lp(EP[0]-14,EP[0],q),lp(EP[1]+20,EP[1],q),1.05*math.exp(2.3*q**1.4));
    elif t<c['cold']:
        im=earim(t,-1,0,None);specks(im,t);tubedrops(im,t,.40,5)
        b=c['beh']+.5;v,p=vw(im,*cam(t,[(b,(400,118,1.9)),(b+.45,(DM[0]+16,DM[1]+30,1.75)),(c['little'],(DM[0]+4,DM[1]+34,1.62)),(c['little']+.45,(RM[0]+6,RM[1]+44,1.55)),(c['one'],(RM[0],RM[1]+60,1.45)),(c['one']+.75,(150,330,1.36)),(c['into']-.1,(120,430,1.28)),(c['into']+.55,(112,590,1.30)),(c['cold'],(108,604,1.36))]))
        LB(v,t,b+.02,c['little']-.06,'THE EARDRUM','',BLU,ptr=p(*drumx(-1,-.35)));LB(v,t,c['little']+.02,c['one']-.06,'A LITTLE ROOM','FULL OF AIR',BLU);LB(v,t,c['one']+.10,c['into']-.02,'1 NARROW TUBE','DRAINS IT',BLU);LB(v,t,c['into']+.08,c['cold']-.06,'INTO THE BACK','OF THE NOSE',BLU)
    elif t<c['tube']:
        a=c['acold'];k='k0' if t<a-.30 else 'k1' if t<a-.02 else 'k2' if t<a+.34 else 'k3';s=shake(t-a,7);v,p=vw(FK[k],150+s[0],250+s[1],1.42);q=t-a
        if q>-.02:
            r=np.random.default_rng(2)
            for i in range(34):
                an=math.radians(r.uniform(30,150));d=r.uniform(40,150)*ss(q,-.02,.40);X0,Y0=p(150,300);X0+=math.cos(an)*d;Y0+=math.sin(an)*d*.7;rr=max(1,int(r.uniform(1.5,3.6)*(1-q*1.2)))
                if q<.55 and 0<X0<VW-4 and 0<Y0<VH-4:cv2.circle(v,(int(X0),int(Y0)),rr+1,(40,90,140),-1);cv2.circle(v,(int(X0),int(Y0)),rr,(200,236,252),-1)
        LB(v,t,c['cold']+.05,c['tube']-.05,'THEN HE CAUGHT','A COLD',AMBR)
    elif t<c['fluid']:
        s=ss(t,c['swell']-.05,c['swell']+.72);im=earim(t,-1,s,None);tubedrops(im,t,.40,5,a=0,b=lp(1,.10,s));z=cam(t,[(c['tube'],(150,330,1.5)),(c['fluid'],(136,360,1.85))]);sh=shake(t-c['swell']-.6,3);v,p=vw(im,z[0]+sh[0],z[1],z[2]);LB(v,t,c['tube']+.05,c['fluid']-.06,'THE TUBE','SWELLS SHUT')
        if s>.9:X0,Y0=p(*tubp(.46));cross(v,t-c['swell']-.66,X0-20,Y0-18,40,36)
    elif t<c['now']:
        L=lp(-.02,.50,ss(t,c['fluid']+.10,c['germs']+.42));k=lp(-1,.45,ss(t,c['fluid']+.5,c['now']));n=26*ss(t,c['germs']-.05,c['now']-.15);im=earim(t,k,1,L);germs(im,t,n);v,p=vw(im,*cam(t,[(c['fluid'],(RM[0]+14,RM[1]+46,1.46)),(c['now'],(RM[0]+40,RM[1]+38,1.54))]));LB(v,t,c['fluid']+.06,c['germs']-.04,'FLUID FILLS','THE ROOM',AMBR);LB(v,t,c['germs']+.04,c['now']-.05,'GERMS MOVE IN','',(70,160,50))
    elif t<c['pain']:
        q=ss(t,c['now']-.1,c['now']+1.0);v,r=oto(t,lp(-1,1,q),z=lp(.94,1.04,q));tight(v,VW//2,214,r,ss(q,.55,.95),t);LB(v,t,c['now']+.05,c['pain']-.05,'NOW THE DRUM','IS PULLED TIGHT')
    elif t<c['but']:v=facecry(t,c['pain'],c['but'],1.5,1.7);LB(v,t,c['pain']+.04,c['but']-.05,"THAT'S THE PAIN",'')
    elif t<c['opens']:
        im=earim(t,1,1,.50);T0=c['clear']
        P=[]
        def eaten(i,x,y):return ss(t,T0+.02+i*.036,T0+.20+i*.036)
        germs(im,t,26,eaten);P=whites(im,t,c['but']-.05)
        if t>T0:
            for i,(x,y,a,s) in enumerate(GM):
                q=(t-T0-.12-i*.036)/.25
                if 0<q<1:X0,Y0=ep(x,y);[im.__setitem__((slice(int(Y0+math.sin(j*1.05)*11*q),int(Y0+math.sin(j*1.05)*11*q)+2),slice(int(X0+math.cos(j*1.05)*11*q),int(X0+math.cos(j*1.05)*11*q)+2)),(226,255,170)) for j in range(6)]
        z=cam(t,[(c['but'],(RM[0]+40,RM[1]+40,1.46)),(T0,(RM[0]+34,RM[1]+36,1.60)),(c['opens'],(RM[0]+10,RM[1]+36,1.58))]);v,p=vw(im,*z);LB(v,t,c['but']+.05,T0-.05,'HIS DEFENCES','ARE INSIDE',(120,80,200));LB(v,t,T0+.04,c['opens']-.05,'THEY CLEAR','THE GERMS',GRN)
    elif t<c['most']:
        s=1-ss(t,c['opn']-.10,c['opn']+.55);d=ss(t,c['drains']+.02,c['most']-.16);L=lp(.50,-.02,d) if d<.97 else None;k=lp(1,-1,ss(d,.05,1));im=earim(t,k,s,L)
        if s<.4:tubedrops(im,t,1.15,9,(250,220,120),.12,1.,1.15)
        whites(im,t,c['but']-.05,c['drains']+.02)
        v,p=vw(im,*cam(t,[(c['opens'],(150,300,1.6)),(c['drains']-.08,(140,330,1.6)),(c['drains'],(RM[0]-10,RM[1]+70,1.42)),(c['most'],(RM[0]-14,RM[1]+84,1.30))]));LB(v,t,c['opens']+.04,c['drains']-.05,'THE TUBE','OPENS',GRN);LB(v,t,c['drains']+.04,c['most']-.05,'THE ROOM','DRAINS',GRN)
    elif t<c['cant']:
        a=c['most'];D=[a+.18,c['takes']+.05,c['takes']+.58];q=ss(t,a+.2,c['noab']-.05);v,r=oto(t,lp(.75,-1,q),cy=254,z=.70)
        for i in range(3):page(v,16+i*82,68,i+1,(t-D[i])/.22,t>D[i]+.40)
        for i in range(3):tick(v,16+i*82+56,136,t-D[i]-.40,.8)
        if t<c['noab']+.02:LB(v,t,a+.05,c['takes']-.04,'MOST CHILDREN','GET BETTER',GRN);LB(v,t,c['takes']+.04,c['noab'],'IN ABOUT','3 DAYS',GRN)
        else:b=card(v,t-c['noab']-.02,'ANTIBIOTICS NOW','FOR EVERY EAR?',344);cross(v,t-c['noab']-.44,*b)
    elif t<c['treat']:v=facecry(t,c['cant'],c['treat'],1.36,1.5,True);LB(v,t,c['cant']+.05,c['treat']-.05,'THE PAIN CAN\'T','WAIT 3 DAYS')
    elif t<c['dose']:
        v=SHELF.copy();motes(v,t,10,(255,255,240));a=c['treat'];q1=ss(t,a+.02,a+.34);q2=ss(t,a+.26,a+.60);on1,on2=ss(t,c['para'],c['para']+.15)*(1-ss(t,c['ibu']-.1,c['ibu'])),ss(t,c['ibu'],c['ibu']+.15)
        for n,x,q,o in(('para',72,q1,on1),('ibu',198,q2,on2)):
            y=lp(-160,206,q)-10*abs(math.sin((t-a)*5))*o;shadow(v,x+8,324,60,9,.8*q);z=1+.05*o
            if o>.3:halo(v,x,y,120,(255,236,170),.55*o)
            st(v,ME[n],x,y,z)
        LB(v,t,a+.05,c['para']-.05,'TREAT THE PAIN','FIRST',GRN);LB(v,t,c['para']+.03,c['dose']-.05,'PARACETAMOL','OR IBUPROFEN',GRN)
    elif t<c['some']:
        k='w1' if (t%1.4)<.10 else 'w0';q=ss(t,c['dose']+.05,c['dose']+.85);v,p=vw(FW[k],182,226,1.16);dial(v,206,112,42,q*(1+.12*math.sin(min(1,q)*9)*(1-q)),t);osyr(v,212,212,.08+.46*q);LB(v,t,c['dose']+.05,c['some']-.05,'THE RIGHT DOSE','FOR HIS WEIGHT',GRN)
        for i in range(5):u=(t*1.6+i/5)%1;Y0=int(lp(160,196,u));v[Y0:Y0+3,205:208]=(255,240,170)
    elif t<c['under']-.12:
        q=ss(t,c['some']+.10,c['some']+.62);v,p=drawer(t,'N%d'%int(round(q*4)),168,262,lp(1.06,1.2,ss(t,c['some'],c['under'])))
        if q>.95:X0,Y0=p(*(DQ[0]-4,DQ[1]-20));halo(v,X0,Y0,70,(255,220,150),.20)
        LB(v,t,c['some']+.05,c['under']-.16,'SOME CHILDREN DO','NEED IT NOW')
    elif t<c['notb']:v=need(t);LB(v,t,c['under']-.02,c['run']-.03,'UNDER 2','');LB(v,t,c['run']+.01,c['very']-.04,'A RUNNING EAR','');LB(v,t,c['very']+.02,c['fever']-.04,'VERY UNWELL','');LB(v,t,c['fever']+.02,c['notb']-.06,'OR A HIGH FEVER',"THAT WON'T GO")
    elif t<c['starts']:
        a=c['notb'];v,r=oto(t,.8+.2*ss(t,c['worse'],c['worse']+.4),cy=258,z=.68*(1+.05*ss(t,c['worse'],c['worse']+.3)));[page(v,16+i*82,68,i+1,(t-a-.04-i*.16)/.18,False) for i in range(3)];rings(v,VW//2,258,t,1.4,(255,90,80),2,92,106);LB(v,t,a+.05,c['worse']-.10,'NOT BETTER','IN 3 DAYS?',AMBR);LB(v,t,c['worse']-.05,c['starts']-.04,'OR GETTING','WORSE?')
    elif t<c['sw']:
        q=t-c['starts'];k='N4' if q<.16 else 'U0' if q<.26 else 'U1' if q<.36 else 'U2';v,p=drawer(t,k,168,232,1.12+.10*ss(q,0,.8));LB(v,t,c['starts']+.03,c['sw']-.05,'THEN HE','STARTS IT',GRN)
    elif t<c['hosp']:
        q=ss(t,c['sw']+.18,c['sw']+.80);v,p=vw(SWI[int(round(q*3))],152,226,lp(1.2,1.42,ss(t,c['sw'],c['hosp'])));X0,Y0=p(*SP);rings(v,X0,Y0,t,1.5,(255,240,200),2,26,52);e=5+int(2*math.sin(t*6));v[:e]=v[-e:]=(214,30,48);v[:,:e]=v[:,-e:]=(214,30,48);LB(v,t,c['sw']+.05,c['hosp']-.05,'SWELLING BEHIND','THE EAR?')
    elif t<c['fri']:
        q=(t-c['hosp'])/(c['fri']-c['hosp']);im=np.pad(HO['h'][:490],((0,90),(0,0),(0,0)),mode='reflect');x=lp(-40,150,1-(1-min(1,q*1.25))**2);st(im,HO['car'],x,396+int(1.2*math.sin(t*22)*(q<.8)),1.25);X1=int(x+76)
        if X1<300:
            m=np.zeros((580,300),np.uint8);cv2.fillPoly(m,[np.array([(X1,396),(X1+90,380),(X1+90,422)],np.int32)],1);k=(m>0)&(TLB[:580,:300]<.40);im[k]=dclip(im[k]*.6+np.array([255,236,160])*.5)
        v,p=vw(im,150,lp(292,298,q),lp(1.0,1.06,ss(q,0,1)));LB(v,t,c['hosp']+.04,c['fri']-.05,'STRAIGHT','TO HOSPITAL')
    elif t<c['still']:
        v,p=vw(FS['s0'],166,lp(262,256,ss(t,c['fri'],c['still'])),lp(1.10,1.20,ss(t,c['fri'],c['still'])));motes(v,t,16);wclock(v,50,106,36,9.0,(t*1.)%60);x,y=p(196,150)
        for i in range(3):q=(t*.42+i/3)%1;txt(v,(int(x+8+30*q),int(y-8-44*q)),'Z',VT(48) if q>.45 else VT(32),(20,16,60),'mm');txt(v,(int(x+7+30*q),int(y-9-44*q)),'Z',VT(48) if q>.45 else VT(32),(226,232,255),'mm')
        LB(v,t,c['fri']+.05,c['still']-.05,'FRIDAY','ASLEEP BY 9',GRN)
    elif t<LOOP:q=ss(t,c['drawer']-.02,c['drawer']+.34);s_=shake(t-c['drawer']-.34,3);v,p=drawer(t,'N%d'%(4-int(round(q*4))),168+s_[0],262+s_[1],lp(1.06,1.22,ss(t,c['still'],LOOP)));LB(v,t,c['still']+.05,LOOP-.05,'STILL IN','THE DRAWER',GRN)
    else:q=ss(t,LOOP,DUR-.06);h=9+2.985*q;im=bedim('r0',h,None);z=lp(1.35,1.,ss(q,.2,1));v,p=vw(im,lp(KX-30,222,ss(q,.2,1)),lp(KY+80,250,ss(q,.2,1)),z);motes(v,t)
    gauge(v,t);return cuts(v,t,C,CU)
if __name__=='__main__':main('drumskin',frame,DUR,sys.argv)
