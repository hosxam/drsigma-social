import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/emptybins']
from scen import *
import kit
C,DUR=cues('emptybins',dict(why=('so why',0,-.06),pile=('piling up',0,-.04),he=('hes',0,-.10),weeks=('weeks in',0,-.12),look=('look at',0,-.12),melt=('the muscle',0,-.05),how=('how do',0,-.12),rub=('we look',0,-.08),mus=('muscle makes',0,-.14),crea=('creatinine',0,-.06),day=('all day',0,-.05),carry=('and the kidneys',0,-.10),lot=('a lot',0,-.06),clean=('the cleaner',0,-.08),what=('but what',0,-.10),any=('any rubbish',0,-.30),almost=('he has',0,-.10),nowaste=('so theres',0,-.06),fail=('his kidneys',0,-.10),still=('and the blood',0,-.05),comp=('the computer',0,-.10),says=('and says',0,-.06),num=('110',0,-.02),great=('great kidneys',0,-.04),never=('it never',0,-.10),arms=('his arms',1,-.10),full=('so he',0,-.08),cant=('the kidneys',1,-.05),next=('and the next',0,-.06),top=('lands on',0,-.20),add=('so add',0,-.12),cys=('cystatin',0,-.08),dep=('it hardly',0,-.10),both=('test both',0,-.10),then=('then choose',0,-.12),empty=('empty bins',0,-.12),spot=('a spotless',0,-.10),before=('before you',0,-.12),ask=('ask whos',0,-.10)),tail=1.0)
c=C
cam=lambda im,t,ks,sh=(0,0):(lambda K:view(im,K[0]+sh[0],K[1]+sh[1],K[2]))(keys(t,ks))
P_Y=YD['proj'];CHT=np.array(P_Y['chT'][:2]);CHB=np.array(P_Y['chB'][:2]);FY=P_Y['floor'][1]
PINK=(214,74,122)
# ------------------------------------------------ gauges through the film
def reps(t):return float(np.interp(t,[c['lot'],c['lot']+.9,c['what'],c['what']+.12,c['both']-.05,c['both']+.45,DUR],[.93,.16,.16,.93,.93,.15,.15]))
def reals(t):return float(np.interp(t,[c['lot'],c['lot']+.7,DUR],[.93,.12,.12]))
def G(v,t,t0=-9.,num=None,**k):hud(v,t,t0,reps(t),reals(t),num,**k)
# ------------------------------------------------ yard
def sign(im,p,s,col=(150,40,84),y=0):
    x,y=int(p[0]),int(p[1]);txt(im,(x,y),s,VT(32),col,'mm')
def yard(t,open_=0,dim=0,flex=None,bags=(),who=None,wx=0,wpos=(0,0),fly=()):
    """bags: list of (x,y,variant); who: 'sweep','nap','push'; fly: list of start times down the chute landing at (x,y)"""
    im=YD[('open' if open_ else 'shut')+('_dim' if dim else '')].copy();g=YD['glow']
    if flex is not None:a,m=YD['flex'][flex];k=g&m;im[k]=a[k]
    sign(im,P_Y['sgM'],'MUSCLE');sign(im,P_Y['sgK'],'KIDNEYS')
    L=[];hb,wb=YD['bag'][0]['m'].shape
    for x,y,k in bags:L.append((y,'b',x,y,k,0.))
    for t0,x,y,k in fly:
        q=t-t0
        if q<0:continue
        if q<.34:u=(q/.34)**1.5;p=CHT*(1-u)+CHB*u;L.append((900 if 0 else -1,'b',p[0],p[1]+10,k,-40*u))
        elif q<.58:u=(q-.34)/.24;L.append((y,'b',lp(CHB[0],x,u),lp(CHB[1]+12,y,u*u),k,-40*(1-u)))
        else:b=-9*abs(math.sin((q-.58)*13))*math.exp(-(q-.58)*9);L.append((y,'b',x,y+b,k,0.))
    if who:
        s=YD[who][wx];L.append((s['o'][1]+s['m'].shape[0]-4+wpos[1],'w',s,wpos))
    for e in sorted(L,key=lambda e:e[0]):
        if e[1]=='b':
            _,_,x,y,k,ro=e;s=YD['bag'][k%3]
            if ro==0:
                shadow(im,x+4,y-3,s['m'].shape[1]*.55,6);spr(im,s,x-s['m'].shape[1]/2,y-s['m'].shape[0])
            else:put(im,s['im'],s['m'],x,y-s['m'].shape[0]/2,.92,ro)
        else:
            s,w=e[2],e[3];x=s['o'][0]+w[0];shadow(im,x+s['m'].shape[1]*.5+4,s['o'][1]+s['m'].shape[0]-5+w[1],s['m'].shape[1]*.46,8,.68);spr(im,s,x,s['o'][1]+w[1])
    return im
def zz(v,p,t):
    for i in range(3):
        q=(t*.55+i/3)%1;txt(v,(int(p[0]+16*q+5*math.sin(q*7)),int(p[1]-34*q)),'Z',VT(32),(255,240,226) if q<.8 else (214,170,196),'mm')
_r=np.random.default_rng(3);PILE=[(26+i%6*36+(i//6%2)*17+_r.uniform(-3,3),FY-22+ (i//6)*15,i) for i in range(18)]
# ------------------------------------------------ bed
def bed(n,t):
    F=IC[n];b=[0,1,2,1][int(t*1.9)%4];bl=1 if (t%2.7)<.11 else 0;im=F[b][bl].copy()
    if n=='wide':
        for i,(x,y) in enumerate(((282,213),(282,243),(282,273))):
            on=(t*1.3+i*.4)%1<.6;im[y-2:y+2,x-10:x-6]=(110,255,180) if on else (40,90,80);k=int((t*14+i*5)%16);im[y-1:y+1,x+0:x+0+min(16,k)]=(255,214,110)
        q=(t*.9)%1;P=bez([(292,292),(296,340),(240,345),(146,328)],20);p=pth(np.array(P),q);im[int(p[1])-1:int(p[1])+1,int(p[0])-1:int(p[0])+2]=(255,255,255)
    return im
def armf(k,t):
    im=IC['arm'][int(round(k*8))].copy();q=(t*.9)%1;x=lp(299,58,q);y=lp(340,321,q);im[int(y)-1:int(y)+1,int(x)-2:int(x)+2]=(255,255,255);return im
def cal(v,t,t0):
    """days struck off, one after another"""
    q=t-t0;y=int(lp(-120,30,ss(q,0,.16)));x0,w,h=150,106,92
    if y<-100:return
    v[max(0,y+3):y+h+3,x0+3:x0+w+3]=(28,12,34);v[max(0,y-1):y+h+1,x0-1:x0+w+1]=(28,12,34);v[max(0,y):y+h,x0:x0+w]=(252,240,232);v[max(0,y):y+16,x0:x0+w]=(196,58,104)
    for i in range(28):
        x=x0+6+(i%7)*14;yy=y+21+(i//7)*17;v[yy:yy+12,x:x+11]=(238,214,216)
        if q>.18+i*.040:cv2.line(v,(x+1,yy+1),(x+9,yy+10),(176,36,84),2);cv2.line(v,(x+9,yy+1),(x+1,yy+10),(176,36,84),2)
# ------------------------------------------------ hook: sheet and jar on one table
def hook(t,t0=0.,cnt=44):
    im=jarhook(t,t0+.30,15.,cnt);return im
def sheetdrop(v,t,x=88,y=196,rot=-6,sc=.86,t0=0.,num=1.):
    """already falling at t0"""
    q=(t-t0)/.14;k=min(1.,.50+.5*max(0,q))**1.6 if q<1 else 1.;yy=lp(-150,y,k);A=np.zeros((H,W,3),np.uint8);im=v
    a=sheetim(num,ss(t,t0+.17,t0+.36));ph,pw=a.shape[:2];s=sc*(1+.10*(1-min(1,max(0,q))));M_=cv2.getRotationMatrix2D((pw/2,ph/2),rot-10*(1-min(1,max(0,q))),s);M_[0,2]+=x-pw/2;M_[1,2]+=yy-ph/2;m=cv2.warpAffine(np.full((ph,pw),1,np.uint8),M_,(VW,VH),flags=0)>0;b=cv2.warpAffine(a,M_,(VW,VH),flags=0);sh=np.roll(np.roll(m,6 if q>=1 else 22,0),5,1);im[sh]=(im[sh]*.55).astype(np.uint8);im[m]=b[m]
def bg_table():
    im=JB['im'].copy();return im
# ================================================================ film
CUT=['he','look','how','rub','mus','carry','what','almost','fail','still','comp','never','full','add','dep','both','then','empty','spot','before','ask']
def f0(t):
    if t<c['he']:                                                     # sheet slams, tablets pile up in his blood
        dx,dy=shake(t-.14,6);im=hook(t);v,p=cam(im,t,[(0,(118,262,1.12)),(c['why']-.1,(122,262,1.14)),(c['why']+.5,(150,270,1.32)),(c['he'],(150,286,1.44))],(dx,dy))
        if t<c['why']+.45:
            k=ss(t,c['why']-.08,c['why']+.40);sheetdrop(v,t,int(lp(84,-120,k)),int(lp(186,170,k)),-6+10*k)
        LB(v,t,.10,c['why']-.04,'HIS KIDNEY TEST','IS PERFECT',None,(30,140,90));LB(v,t,c['why'],c['pile']-.04,'SO WHY ARE HIS','MEDICINES...',None,PINK);LB(v,t,c['pile'],c['he']-.05,'...PILING UP','IN HIS BLOOD?',None,PINK);return v
    if t<c['look']:                                                   # him
        a=c['he'];b=c['weeks'];im=bed('mid' if t<b-.02 else 'wide',t)
        if t<b-.02:v,p=cam(im,t,[(a,(178,214,1.62)),(b,(172,222,1.40))]);LB(v,t,a+.02,b-.05,"HE'S 64",'',None,PINK);return v
        v,p=cam(im,t,[(b-.02,(150,262,1.11)),(c['look'],(160,276,1.20))]);cal(v,t,b);LB(v,t,b+.02,c['look']-.04,'WEEKS IN','INTENSIVE CARE',None,PINK);return v
    if t<c['how']:                                                    # his arm wastes
        a=c['look'];k=ss(t,c['melt']-.05,c['melt']+1.05);im=armf(k,t);v,p=cam(im,t,[(a,(150,250,1.12)),(c['melt'],(170,250,1.30)),(c['how'],(166,232,1.42))])
        inset(v,k,74,104,t-c['melt']+.32);LB(v,t,a+.02,c['melt']-.10,'LOOK AT','HIS ARMS',None,PINK);LB(v,t,c['melt'],c['how']-.05,'THE MUSCLE','MELTED AWAY',None,PINK);return v
    if t<c['rub']:
        a=c['how'];im=kidfr(t,0,1.,18);v,p=cam(im,t,[(a,(150,250,1.12)),(c['rub'],(150,206,1.40))]);LB(v,t,a+.02,c['rub']-.04,'HOW DO WE','TEST A KIDNEY?',None,GRN);return v
    if t<c['mus']:                                                    # a lid lifts: look in the bin
        a=c['rub'];o=t>a+.30;fl=[(PILE[0][0],PILE[0][1],0),(PILE[1][0]+4,PILE[1][1]+10,1)];im=yard(t,o,0,int(1.5+1.5*math.sin(t*7)),fl,'sweep',[0,1,2,1][int(t*6)%4]);v,p=cam(im,t,[(a,(110,330,1.30)),(c['mus'],(96,345,1.75))],shake(t-a-.30,3));LB(v,t,a+.02,c['mus']-.04,'WE LOOK','FOR RUBBISH',None,GOLD);return v
    if t<c['carry']:                                                  # muscle makes it
        a=c['mus'];im=musfr(t,1.,13.,a-1.6);v,p=cam(im,t,[(a,(110,250,1.60)),(c['crea'],(140,262,1.30)),(c['carry'],(168,250,1.16))]);LB(v,t,a+.02,c['crea']-.05,'MUSCLE MAKES','A WASTE',None,GOLD);LB(v,t,c['crea'],c['day']-.02 if 0 else c['carry']-.05,'CREATININE','ALL DAY LONG',None,GOLD);return v
    if t<c['what']:
        a=c['carry'];b=c['lot'];fx=[0,1,2,3,3,2,1,0][int(t*9)%8]
        if t<b:
            u=(t-a)/(b-a);im=yard(t,0,0,fx,[],'push',int(t*8)%4,(lp(-26,150,u),0),[(a+.05,60,FY-26,0),(a+.55,96,FY-20,1)]);v,p=cam(im,t,[(a,(150,262,1.11)),(b,(150,262,1.13))]);G(v,t,a+.05);LB(v,t,a+.02,b-.05,'THE KIDNEYS','CARRY IT OUT',None,GRN);return v
        q=t-b;fl=[(b-.45+i*.088,PILE[i][0],PILE[i][1],i) for i in range(18)];im=yard(t,1,0,fx,[],'nap',int(t*1.6)%2,(0,0),fl);v,p=cam(im,t,[(b,(150,262,1.12)),(c['clean'],(150,290,1.17)),(c['what'],(206,318,1.42))]);G(v,t)
        if t>c['clean']-.3:zz(v,p(216,240),t)
        LB(v,t,b+.02,c['clean']-.05,'LOTS LEFT','IN THE BLOOD?',None,RED);LB(v,t,c['clean'],c['what']-.04,"THE CLEANER","ISN'T WORKING",None,RED)
        if t>c['clean']-.4:edge(v,(224,50,70))
        return v
    if t<c['almost']:                                                 # his house: one bag
        a=c['what'];im=yard(t,0,1,[4,5,5,4][int(t*2.5)%4],[],'nap',int(t*1.6)%2,(0,0),[(c['any']-.25,92,FY-16,0)]);v,p=cam(im,t,[(a,(150,262,1.12)),(c['almost'],(154,268,1.18))]);G(v,t,num='110');zz(v,p(216,240),t);LB(v,t,a+.02,c['any']-.05,'BUT WHAT IF','THE HOUSE...',None,GOLD);LB(v,t,c['any'],c['almost']-.04,'HARDLY MAKES','ANY RUBBISH?',None,GOLD);return v
    if t<c['fail']:
        a=c['almost'];w=lp(1.,.30,ss(t,a+.05,a+1.0));w=min(MW,key=lambda q:abs(q-w));im=musfr(t,w,1.1,a-1.4);v,p=cam(im,t,[(a,(150,250,1.14)),(c['nowaste'],(150,250,1.20)),(c['fail'],(176,270,1.40))]);G(v,t,num='110');LB(v,t,a+.02,c['nowaste']-.05,'ALMOST','NO MUSCLE',None,PINK);LB(v,t,c['nowaste'],c['fail']-.04,'ALMOST','NO WASTE',None,GOLD);return v
    if t<c['still']:
        a=c['fail'];s=ss(t,a-.02,a+.75);im=kidfr(t,s,1-.93*s,8);v,p=cam(im,t,[(a,(150,226,1.16)),(c['still'],(150,220,1.32))]);G(v,t,num='110');LB(v,t,a+.02,c['still']-.04,'HIS KIDNEYS','ARE FAILING',None,RED);return v
    if t<c['comp']:
        a=c['still'];im=jardose(t,[],.12,3);v,p=cam(im,t,[(a,(150,262,1.14)),(c['comp'],(150,268,1.24))]);G(v,t,num='110');q=ss(t,a+.42,a+.70);x,y=p(150,250)
        if q>0:tick(v,x,y,80,q,(120,240,160))
        LB(v,t,a+.02,c['comp']-.04,'HIS BLOOD STILL','LOOKS CLEAN',None,(30,140,90));return v
    if t<c['never']:
        a=c['comp'];rows=[('CREATININE LOW',(120,240,170),a+.04),('AGE 64',(120,240,170),a+.42),('SEX MALE',(120,240,170),a+.66),('EGFR 110',(255,226,110),c['num'])];im=pcfr(t,rows);v,p=cam(im,t,[(a,(150,250,1.12)),(c['num'],(148,240,1.28)),(c['never'],(146,240,1.36))],shake(t-c['num'],2));LB(v,t,a+.02,c['num']-.05,'THE COMPUTER','DOES THE SUM',None,GRN)
        if t>c['num']:
            card(v,t-c['num'],'EGFR 110','GREAT KIDNEYS',356 if 0 else 340)
        return v
    if t<c['full']:                                                   # it never saw his arms
        a=c['never'];im=bed('mid',t);v,p=cam(im,t,[(a,(140,228,1.13)),(c['full'],(132,242,1.18))]);z=card(v,t-a+.5,'EGFR 110','GREAT KIDNEYS',30);cross(v,t-a-.10,*z)
        for x,y,rx,ry in((205,303,27,52),(52,322,30,44)):
            q=ss(t,c['arms']-.30,c['arms']+.02)
            if q>0:X,Y=p(x,y);zz_=1.16;cv2.ellipse(v,(X,Y),(int(rx*zz_),int(ry*zz_)),35,-90,-90+360*q,(40,14,44),6);cv2.ellipse(v,(X,Y),(int(rx*zz_),int(ry*zz_)),35,-90,-90+360*q,(255,214,96),3)
        LB(v,t,a+.02,c['full']-.03,'IT NEVER SAW','HIS ARMS',None,PINK);return v
    if t<c['add']:                                                    # dose on dose
        a=c['full'];D=[a+.30,c['next']+.22,c['top']+.42];im=jardose(t,D,.12,0,True);v,p=cam(im,t,[(a,(150,300,1.12)),(c['cant']-.05,(150,304,1.13)),(c['cant']+.25,(190,392,1.68)),(c['next']-.02,(190,396,1.72)),(c['next']+.22,(150,304,1.13)),(c['add'],(150,300,1.12))],shake(t-D[2]-.18,4)+() if t>D[2] else shake(t-D[0]-.18,3));G(v,t,num='110')
        x,y=p(150,418)
        LB(v,t,a+.02,c['cant']-.05,'SO HE GETS','THE FULL DOSE',None,PINK);LB(v,t,c['cant'],c['next']-.05,"HIS KIDNEYS","CAN'T CLEAR IT",None,RED,98);LB(v,t,c['next'],c['add']-.04,'THE NEXT DOSE','LANDS ON TOP',None,RED)
        if t>c['top']:edge(v,(224,50,70))
        return v
    if t<c['dep']:
        a=c['add'];b=c['cys'];im=celfr(t,b-.2 if t<b+9 else b);v,p=cam(im,t,[(a,(150,250,1.55)),(b,(150,250,1.30)),(c['dep'],(150,250,1.12))]);G(v,t,num='110');LB(v,t,a+.02,b-.05,'ADD ANOTHER','MARKER',None,(130,84,214));LB(v,t,b,c['dep']-.04,'CYSTATIN C','',None,(130,84,214));return v
    if t<c['both']:                                                   # muscle shrinks, violet stays; it heaps at the failing kidney
        a=c['dep'];m=a+.02;w=lp(1.,.30,ss(t,a+.05,a+.65));w=min(MW,key=lambda q:abs(q-w));A_,_=view(musfr(t,w,2.,a-1.5),140,250,1.16);k_=ss(t,a+.05,a+.95);B_,_=view(kidfr(t,1.,.04,10,VI,k_),135,232,1.22);v=B_.copy();v[:,:133]=A_[:,60:193];v[:,131:137]=(38,18,48);v[:,133:135]=PKL;G(v,t,num='110')
        LB(v,t,a+.02,c['both']-.04,'HARDLY DEPENDS','ON MUSCLE',None,(130,84,214));return v
    if t<c['then']:                                                   # both tubes; the report drops to meet the truth
        a=c['both'];im=_TB.copy()
        for i,(n,x) in enumerate((('tubeA',92),('tubeB',208))):
            s=PR[n];q=ss(t,a-.05+i*.10,a+.16+i*.10);y=lp(620,232,q);h,w_=s['m'].shape;shadow(im,x+6,404,40,7) if q>.9 else None;put(im,s['im'],s['m'],x,y+24,.84)
        v,p=cam(im,t,[(a,(150,250,1.12)),(c['then'],(150,246,1.18))]);G(v,t,num='110' if reps(t)>.6 else None)
        for i,x in enumerate((92,208)):
            X,Y=p(x,250)
            for j in(-1,0,1):bead(v,X+j*17,Y-8,5,VI if i else YE,not i)
            tick(v,X,Y+28,32,ss(t,a+.28+i*.12,a+.44+i*.12),(64,190,120))
        LB(v,t,a+.02,c['then']-.03,'TEST BOTH','',None,(130,84,214));return v
    if t<c['empty']:                                                  # the dose is cut down
        a=c['then'];k=t-a-.34;im=_BD.copy();T_=PR['tab_whole'];L_,R_=PR['tab_hl'],PR['tab_hr'];cx,cy=150,250
        if k<0:shadow(im,cx+8,cy+18,84,46,.6);put(im,T_['im'],T_['m'],cx,cy,1.15)
        else:
            d=44*ss(k,0,.34);shadow(im,cx-30+4,cy+22,58,44,.6);put(im,L_['im'],L_['m'],cx-4,cy,1.15)
            if d<77.5 or 1:shadow(im,cx+44+d,cy+18-d*.2,46,40,.7);put(im,R_['im'],R_['m'],cx+4+d*1.2,cy-d*.45,1.15,-14*d/44)
        y=lp(-190,0,ss(t,a+.12,a+.32)) if k<.10 else lp(0,-260,ss(k,.10,.36));blade(im,cx+int(0),cy+int(y))
        if .0<k<.3:
            r=np.random.default_rng(2)
            for i in range(14):an=r.uniform(-3.1,.1);d_=k*r.uniform(60,190);cv2.circle(im,(int(cx+d_*math.cos(an)),int(cy+10+d_*math.sin(an)*.7+160*k*k)),2,(214,246,240),-1)
        v,p=cam(im,t,[(a,(150,250,1.25)),(c['empty'],(150,250,1.14))],shake(k,4));G(v,t);LB(v,t,a+.02,c['empty']-.04,'THEN CHOOSE','THE DOSE',None,GRN);return v
    if t<c['spot']:
        a=c['empty'];im=yard(t,1,1,[4,5,5,4][int(t*2.5)%4],[],'nap',int(t*1.6)%2);v,p=cam(im,t,[(a,(76,336,1.95)),(c['spot'],(84,330,1.70))]);LB(v,t,a+.02,c['spot']-.04,'EMPTY BINS','',None,GOLD);return v
    if t<c['before']:
        a=c['spot'];im=yard(t,1,1,4,[],'nap',int(t*1.6)%2);im=cv2.GaussianBlur(im,(0,0),3)//2+20;quad(im,sheetim(1,ss(t,a+.25,a+.45)),150,232,1.06,-3+1.2*math.sin(t*2.2),9);v,p=cam(im,t,[(a,(150,240,1.34)),(c['before'],(150,246,1.18))]);q=(t-a)*1.4
        for i,(x,y) in enumerate(((70,150),(232,170),(214,330),(84,320))):
            s=math.sin(math.pi*cl((q*1.3-i*.22)%1.2))*9
            if s>1:X,Y=p(x,y);cv2.line(v,(int(X-s),Y),(int(X+s),Y),(255,250,214),2);cv2.line(v,(X,int(Y-s)),(X,int(Y+s)),(255,250,214),2)
        LB(v,t,a+.02,c['before']-.04,'A SPOTLESS','REPORT',None,(30,140,90));return v
    if t<c['ask']:
        a=c['before'];im=yard(t,1,1,4,[],'nap',int(t*1.6)%2);v,p=cam(im,t,[(a,(226,330,1.75)),(c['ask'],(226,322,1.90))]);zz(v,p(216,240),t);LB(v,t,a+.02,c['ask']-.04,'BEFORE YOU PRAISE','THE CLEANER...',None,GRN);return v
    a=c['ask'];im=yard(t,1,1,[4,5,6,7,7,6,5,4][int(t*3)%8],[],'nap',int(t*1.6)%2);v,p=cam(im,t,[(a,(150,300,1.20)),(a+.9,(108,196,1.95)),(DUR,(108,192,2.1))]);LB(v,t,a+.02,DUR-.34,"ASK WHO'S MAKING",'THE RUBBISH',None,GOLD)
    q=t-(DUR-.30)
    if q>0:                                                           # the sheet comes down again
        k=ss(q,0,.30);im2=hook(0.);w_,_=view(im2,118,262,1.12);y=int(VH*k);v[:y]=w_[VH-y:] if y<VH else w_
    return v
def _tb():
    im=ramp(np.clip(.50+.10*nz(20,3)+.04*nz(3,4)+.3*np.exp(-((X_-150)**2+(Y_-210)**2)/(2*100**2)),0,.99),hx('2a0c1c 48182e 6a2a44 8e4260 ae5e7a c67c92 d899a8'),.9);k=Y_>396;im[k]=ramp(np.clip(.62-.0022*(Y_-396)+.04*nz(4,6),0,.99),hx('04140e 08241a 0e382a 144e3a 1c664c 288062 3c9a7a'),.9)[k];im[394:397]=(20,10,30);return im
def _bd():
    im=ramp(np.clip(.52+.06*nz(24,3)+.09*np.sin(Y_*.10+nz(30,5)*2.4+nz(5,2)*.25)-.0006*(X_-150),0,.99),hx('4a1830 6e2a48 943f62 b45a7c cc7a94 e09cac f0bec2'),.9)
    return im
def blade(im,x,y):
    """a pill cutter blade along the score line"""
    a=math.radians(-58);d=np.array([math.cos(a),math.sin(a)]);n=np.array([-d[1],d[0]]);P=np.array([x,y])+0;A_=P-d*78+[0,8];B=P+d*78+[0,0];up=np.array([-30,-64]);q=np.int32([A_,B,B+up,A_+up]);cv2.fillPoly(im,[q],(168,178,204));cv2.fillPoly(im,[np.int32([A_,B,B+up*.22,A_+up*.22])],(236,242,250));cv2.polylines(im,[q],True,(28,12,34),2);cv2.fillPoly(im,[np.int32([A_+up,B+up,B+up*1.6,A_+up*1.6])],(232,120,150));cv2.polylines(im,[np.int32([A_+up,B+up,B+up*1.6,A_+up*1.6])],True,(28,12,34),2)
_TB=_tb();_BD=_bd()
def frame(t):return cuts(f0(t),t,C,CUT)
if __name__=='__main__':main('emptybins',frame,DUR,sys.argv)
