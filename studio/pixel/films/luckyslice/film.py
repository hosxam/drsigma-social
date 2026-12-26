import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
R_='/home/claude/px/vid/luckyslice/'
C,DUR=cues('luckyslice',dict(nurse=('the nurse',0,-.06),throw=('threw it',0,-.10),nobody=('nobody was',0,-.06),so=('so what',0,-.05),rew=('rewind',0,-.05),btw=('between a',0,-.06),layers=('there are layers',0,.2),pha=('the pharmacy',0,.02),lab=('the label',0,.02),dbl=('the double',0,.02),think=('think of',0,.0),swiss=('swiss',0,-.10),stops=('each one stops',0,-.05),holes=('and each one',0,-.05),most=('most days',0,-.08),slips=('slips through',0,.0),hits=('hits the',0,.12),ton=('tonight it',0,-.08),sl3=('slipped through',0,.0),two=('two boxes',0,-.08),same=('the same',0,-.05),side=('side by side on',0,-.0),read=('a label',0,-.07),hurry=('in a hurry',0,.05),chk=('a check',0,-.07),skip=('skipped',0,-.05),last=('and the last',0,-.06),one=('one nurse',0,-.08),twice=('twice',0,-.12),isnt=('that isnt',0,-.02),luck=('luck',0,-.12),say=('say nothing',0,-.06),tom=('tomorrow',0,-.10),still=('still side',0,-.03),some=('and somebody',0,-.06),tired=('tired',0,-.05),near=('its called',0,-.06),miss=('near miss',0,-.05),rep=('so report',0,-.06),not_=('not to',0,-.06),how=('to find out how',0,-.06),far=('it got that',0,.0),move=('then move',0,-.07),close=('close the',0,-.07),noth=('nothing happened',0,-.07),write=('write it',0,-.07),stl=('still nothing',0,-.18)),tail=1.0)
c=C
pk=lambda n:pickle.load(open(R_+'a/'+n+'.pkl','rb'))
CH,WD,TR,PR,FA,HN=[pk(n) for n in('ch','wd','tray','prop','face','hand')]
INK=(18,8,20);TL=np.tile(B8+.5,(110,110));YEL_=(255,206,70);TEAL=(60,220,170);K3=np.ones((3,3),np.uint8)
def vw(im,cx,cy,z=1.12):
    h,w=im.shape[:2];z=max(z,VW/w+.004,VH/h);cx=min(max(cx,VW/2/z),w-VW/2/z);cy=min(max(cy,VH/2/z),h-VH/2/z);A=np.float32([[z,0,VW/2-cx*z],[0,z,VH/2-cy*z]]);return cv2.warpAffine(im,A,(VW,VH),flags=0,borderMode=cv2.BORDER_REPLICATE),lambda x,y:(int((x-cx)*z+VW/2),int((y-cy)*z+VH/2))
def stamp(im,a,m,x,y,sc=1.,rot=0.,out=False,piv=None,sh=0,al=1.):
    h,w=m.shape;px,py=(w/2,h/2) if piv is None else piv;A=cv2.getRotationMatrix2D((px,py),rot,sc);A[0,2]+=x-px;A[1,2]+=y-py;S=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,S,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,S,flags=0)
    if sh:s=np.roll(np.roll(mm,sh,0),sh//2,1)>0;s[:sh]=False;s&=mm==0;im[s]=(im[s]*.5).astype(np.uint8)
    if out:im[cv2.dilate(mm,K3)>0]=INK
    mm=mm>0
    if al<1:mm&=TL[:S[1],:S[0]]<al
    im[mm]=aa[mm];return mm
def warp(im,tex,q,key=None):
    h,w=tex.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(q));S=(im.shape[1],im.shape[0]);a=cv2.warpPerspective(tex,A,S,flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8) if key is None else key.astype(np.uint8),A,S,flags=0)>0;im[m]=np.clip(a[m].astype(int)*(.62+.38*im[m].astype(int).sum(-1,keepdims=True)/690.),0,255).astype(np.uint8)
def tint(im,g):return np.clip(im*np.array(g),0,255).astype(np.uint8)
def motes(im,t,col=(255,226,170),n=16):
    h,w=im.shape[:2]
    for i in range(n):x=int((i*47+9*math.sin(t*.7+i)+t*6)%w);y=int((i*83-t*11)%h);im[y,x]=col
def ring(v,p,r,col,k=1.):
    r=int(r);cv2.circle(v,p,r,INK,5);cv2.circle(v,p,r,col,3)
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,c[a] if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-.04,s1,s2,ptr,acc,y)
# ---------------------------------------------------------------- the score, always visible
HITS=[(c['ton']+.62,3),(c['ton']+.92,2),(c['ton']+1.22,1)]
def left(t):
    if t<c['rew']:return 1
    if t<c['btw']:return 1+min(3,int((t-c['rew'])/(c['btw']-c['rew'])*4))
    if c['thru']+.05<=t<c['ton']:return 3
    if t<HITS[0][0]:return 4
    if t<c['close']+.35:return [n for a,n in HITS if t>=a][-1]
    return 4
def hud(v,t):
    n=left(t);x,y,w,h=12,24,132,38;ch=min([t-a for a,_ in HITS if t>=a]+[9.]);y+=int(round(4*math.exp(-ch*9)*math.sin(ch*50))) if ch<.6 else 0;col=(255,74,84) if n==1 else YEL_ if n<4 else TEAL
    v[y+3:y+h+3,x+3:x+w+3]=(4,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(20,22,48);v[y:y+2,x:x+w]=col;txt(v,(x+7,y+6),'SLICES LEFT',SK,(190,200,230));txt(v,(x+w-8,y+h//2+1),str(n),VT(32),col,'rm')
    for i in range(4):
        q=np.array([(0,0),(20,0),(20,11),(0,11)])+(x+7+i*25,y+20);on=i>=4-n;cv2.fillPoly(v,[q],(252,206,72) if on else (44,46,78));X0,Y0=q[0]
        if on:v[Y0+8:Y0+12,X0:X0+21]=(214,120,30);v[Y0:Y0+2,X0:X0+21]=(255,240,170);cv2.circle(v,(int(X0+6),int(Y0+5)),2,(150,86,14),-1);cv2.circle(v,(int(X0+14),int(Y0+4)),1,(150,86,14),-1)
        cv2.polylines(v,[q],True,INK,1)
# ---------------------------------------------------------------- tray
PPU=TR['ppu']*math.sin(math.radians(58))
def shift(q,dx,dy):
    M_=np.float32([[1,0,dx],[0,1,dy]]);h,w=q[1].shape;return cv2.warpAffine(q[0],M_,(w,h),flags=0,borderMode=cv2.BORDER_REPLICATE),cv2.warpAffine(q[1].astype(np.uint8),M_,(w,h),flags=0,borderMode=cv2.BORDER_REPLICATE if dy<0 else cv2.BORDER_CONSTANT)>0
def lay(im,q,dx,dy,lf=8):
    a,m=shift(q,int(dx),int(dy));s=np.roll(np.roll(m,lf,0),lf//2,1);s[:lf]=False;s&=~m;im[s]=(im[s]*.55).astype(np.uint8);im[cv2.dilate(m.astype(np.uint8),K3)>0]=INK;im[m]=a[m]
TUBE=bez([(-10,402),(60,330),(150,352),(200,318)],30),bez([(200,318),(240,298),(270,352),(312,338)],24)
def tube(im,t):
    p=np.concatenate(TUBE);q=[np.round(p).astype(np.int32)];cv2.polylines(im,[q[0]+(3,6)],False,(8,44,46),7);cv2.polylines(im,q,False,INK,8);cv2.polylines(im,q,False,(150,196,214),5);cv2.polylines(im,[q[0]-(0,1)],False,(232,248,252),2)
    for i in range(9):u=((t*.22+i/9)%1)*(len(p)-1);a=p[int(u)];cv2.circle(im,(int(a[0]),int(a[1])),2,(80,150,200),-1)
    x,y=200,318;cv2.rectangle(im,(x-13,y-8),(x+13,y+8),INK,-1);cv2.rectangle(im,(x-11,y-6),(x+11,y+6),(84,170,236),-1);cv2.rectangle(im,(x-11,y-6),(x+11,y-4),(190,228,255),-1);cv2.circle(im,(x,y+1),3,(20,40,90),-1)
Z1=.42
def tray(t):
    """0..: it rolls, she stops it at .40"""
    im=TR['bg'].copy();tube(im,t);HT=.40;k=cl(t/HT);z=-1.35+(Z1+1.35)*(k**1.15)
    if t<HT:
        lay(im,TR['roll'][int((-z*1.9/.18*.6)*10/6.28)%10],0,z*PPU,5);g=cl((t-.12)/.28);lay(im,TR['open'][0 if g<.8 else 1],14*(1-g),Z1*PPU+230*(1-g)**1.6,10)
    else:q=t-HT;d=4*math.exp(-q*10)*math.sin(q*45);lf=16*ss(t,1.0,1.5);lay(im,TR['hold'],1.2*math.sin(t*2),Z1*PPU+d-lf,8+int(lf*.6))
    motes(im,t);return im
def traygood(t,a):
    im=TR['bg'].copy();tube(im,t);q=t-a;z=-1.35+.05*math.sin(q*2.2);lay(im,TR['good'],0,z*PPU+1.5*math.sin(q*2.6),5)
    p=(q*.7)%1.5;x=int(20+p*260);k=(np.abs(X_+(Y_-180)*.4-x)<6)&(Y_>150)&(Y_<220)&(TL[:H,:W]<.4);im[k]=np.clip(im[k].astype(int)+70,0,255);motes(im,t);return im
# ---------------------------------------------------------------- faces
_f=cv2.resize(cv2.GaussianBlur(WD['wide']['im'][0][250:640],(0,0),5),(380,494),interpolation=0);BGF=ramp(np.clip((_f[:494,:300]@np.array([.3,.59,.11]))/255*1.5+.05,0,.99),hx('0a1024 101a3a 1a2a54 26406e 345a86 4a789c 6a98b2 94bac8'),.9);BGF=np.pad(BGF,((0,H-494),(0,0),(0,0)),mode='edge')
def face(w,i,t,cx=150,cy=250,z=1.12,dx=0,dy=0,br=1.):
    im=np.roll(BGF,int(6*math.sin(t*.5)),1).copy();motes(im,t);f=FA[w];d=int(round(1.6*math.sin(t*2.2)*br))+dy;stamp(im,f['L'][i],f['m'],150+dx,260+d,out=True);return vw(im,cx,cy,z)
# ---------------------------------------------------------------- sharps bin
BINBG=np.clip(BGF*np.array([1.,1.1,1.05]),0,255).astype(np.uint8)
def bin_(t,a):
    im=BINBG.copy();im[430:]=ramp(np.clip(.5+.05*noise(90,300,8,3),0,.99),hx('10182e 1e2a48 2e3e64 445880'),.9);q=t-a;B,m=PR['bin'];sq=1+.02*math.exp(-max(0,q-.42)*9)*math.sin(max(0,q-.42)*40);Y0=290;stamp(im,B,m,150,Y0,sc=1.12*sq,sh=9)
    Q=(PR['binq']-np.array([150,260]))*1.12+np.array([150,Y0]);tx=np.full((70,100,3),(250,246,238),np.uint8);tx[:4]=tx[-4:]=(30,24,40);tx[:,:4]=tx[:,-4:]=(30,24,40);txt(tx,(50,24),'SHARPS',VT(32),(170,20,40),'mm');cv2.line(tx,(20,50),(74,50),(60,60,80),3);cv2.line(tx,(74,50),(86,50),(60,60,80),1);cv2.rectangle(tx,(30,46),(60,54),(60,60,80),1);warp(im,tx,Q[4:]*[1,1]+np.array([0,-14]))
    cy=Q[:4].mean(0);y=lerp3(q,.0,.42,-150,cy[1]+150)
    if q<.55:
        S,sm=TR['roll'][2];c_=im.copy();stamp(c_,S,sm,cy[0]+4,y,sc=.66,rot=88,out=True);ed=(Q[3]+Q[2])/2;fr=(Y_<Q[3][1]+(X_-Q[3][0])*(Q[2][1]-Q[3][1])/(Q[2][0]-Q[3][0]));im[fr]=c_[fr]
    return im
def lerp3(q,a,b,u,v):k=cl((q-a)/(b-a));return u+(v-u)*k*k
# ---------------------------------------------------------------- the cheese
YC=[118,204,290,376];SL=.108
def sign(s):
    w={'PHARMACY':118,'LABEL':82,'CHECK':82,'NURSE':82}[s];h=26;a=np.zeros((h,w,3),np.uint8)+np.array((26,30,70),np.uint8);a[:2]=(120,140,220);a[-2:]=(10,12,34);txt(a,(w//2,h//2+1),s,VT(32),(250,244,226),'mm');im=np.zeros((h+18,w+2,3),np.uint8);m=np.zeros(im.shape[:2],bool)
    for x in range(w):y=2+int(x*SL);im[y:y+h,x+1]=a[:,x];m[y:y+h,x+1]=True
    return im,m
SG=[sign(s) for s in('PHARMACY','LABEL','CHECK','NURSE')]
def puff(im,x,y,q,col=(255,240,190)):
    if 0<=q<.35:
        for i in range(9):a=i*.7;r=8+70*q;p=(int(x+r*math.cos(a)*1.3),int(y+r*math.sin(a)*.5-12*q));cv2.circle(im,p,max(1,int(4-10*q)),INK,-1);cv2.circle(im,p,max(1,int(3-9*q)),col,-1)
def ball_(im,x,y,r=9):M.blob(im,x,y,r,r,hx('4a0410 7c0a1c b4142a e2303c ff5a54 ff9a84 ffe2d2'),(34,2,10))
def world(t,off,op=(1,1,1,1),plate=0.,drop=(0,0,0,0),dot=None,depth=0,shut=None,trail=0.,br=0):
    """slices painted from the lowest up, the mistake slotted in between"""
    im=WD['wide']['im'][int(.5+.5*math.sin(t*1.5)>.5)].copy()
    def dt():
        if dot is None:return
        x,y=dot
        if depth<4:
            d=YC[depth]-9-y;s=max(3,9-d*.03);k=(((X2-x)/s/1.2)**2+((Y2-YC[depth]+7)/s/.55)**2<1)&(TL[:760,:300]<.6)
            if abs(x-150-off[depth])>24:im[k]=(im[k]*.45).astype(np.uint8)
        for i in range(3):cv2.circle(im,(int(x),int(y-10-i*7)),4-i,(150,20,40),-1) if SPD[0] else None
        ball_(im,x,y)
    for i in(3,2,1,0):
        if depth==i+1:dt()
        if drop[i] is None:continue
        y=YC[i]+drop[i]+1.6*math.sin(t*1.7+i*1.3);x=150+off[i]
        if plate>=1:q=CH['pl']
        elif i==0 and shut is not None:q=CH['shut'][min(4,int(shut*5))] if shut>0 else CH['s'][0][4]
        else:q=CH['s'][i][int(round(cl(op[i])*4))]
        stamp(im,q['im'],q['m'],x,y,out=True)
        if 0<plate<1:p=CH['pl'];stamp(im,p['im'],p['m'],x,y,al=plate)
        stamp(im,*SG[i],max(x-58,33+SG[i][1].shape[1]/2),y+39,out=True)
        if trail>0 and i<3:
            k=cl(trail*4-(2-i));
            if k>0:cv2.ellipse(im,(int(150+off[i]),int(y)),(int(34*k),int(17*k)),6,0,360,INK,5);cv2.ellipse(im,(int(150+off[i]),int(y)),(int(34*k),int(17*k)),6,0,360,(255,80,90),3)
    if depth==0:dt()
    if trail>0:
        y1=YC[3]-24;y0=lp(y1,40,cl(trail))
        for y in range(int(y1),int(y0),-12):cv2.line(im,(150,y),(150,y-6),INK,5);cv2.line(im,(150,y),(150,y-6),(255,96,100),3)
        cv2.fillPoly(im,[np.array([(150,y0-12),(141,y0+2),(159,y0+2)],np.int32)],(255,96,100))
    motes(im,t,(160,190,230),20);return im
Y2,X2=np.mgrid[0:760,0:300].astype(float);SPD=[False]
dr=lambda t,k:tuple(a*math.sin(t*w+p)*k for a,w,p in((40,.9,.2),(46,.75,2.1),(38,1.05,4.),(34,.8,5.2)))
def bnc(t,t0,yh,sg,x0=150,h=150,f=.34,b=56):
    """falls on a slice, bounces off sideways"""
    q=t-t0
    if q<-f:return None
    if q<0:return x0,yh-h*(1-((q+f)/f)**2)
    p=q/.62;return x0+sg*150*p,yh-b*4*p*(1-p)+(90*p*p if p>.7 else 0)
def drops(t):
    def f(a):
        q=t-c[a]
        if q<-.30:return None
        k=cl((q+.30)/.30);return -260*(1-k**2)+(7*math.exp(-q*9)*math.sin(q*40) if q>0 else 0)
    return f('pha'),f('lab'),f('dbl'),f('nz')
c['nz']=c['think']-.06;c['thru']=c['hits']-.50
def intro(t):
    """first a long fall with nothing in the way, then the layers arrive"""
    cy=keys(t,[(c['btw'],(150,170,1.12)),(c['layers']-.25,(150,420,1.12)),(c['layers']+.1,(150,420,1.12)),(c['pha'],(150,215,1.12)),(c['dbl'],(150,290,1.12)),(c['think'],(150,345,1.12)),(c['swiss']+.5,(150,268,1.12)),(c['stops'],(150,230,1.12))])
    pl=1-ss(t,c['swiss'],c['swiss']+.45);op=[ss(t,c['swiss']+.1+i*.08,c['swiss']+.7+i*.08) for i in range(4)];o=dr(t,ss(t,c['swiss']+.4,c['stops']));d=(150,lp(60,440,ss(t,c['btw']+.2,c['layers']-.2)) if t<c['layers'] else lp(440,62,ss(t,c['layers'],c['layers']+.5)))
    d=(d[0],d[1]+3*math.sin(t*3));SPD[0]=False;im=world(t,o,op,pl,drops(t),d,4 if t<c['layers']+.3 else 0);return vw(im,*cy)
def stops(t):
    o=(48*math.sin(t*1.1+1.3),)+dr(t,1.)[1:];d=None;S0=[(c['stops']+.32,-1),(c['stops']+.78,1),(c['stops']+1.22,-1)];im=None
    for a,s in S0:
        if a-.34<=t<a+.62 and (d is None or t>=a-.10):d=bnc(t,a,YC[0]-18,s)
    k=ss(t,c['holes']+.05,c['holes']+.8);im=world(t,o,dot=d if t<c['holes']+.2 else None)
    for a,s in S0:puff(im,150,YC[0]-12,t-a)
    if t>c['holes']+.25:
        q=t-c['holes']-.25
        for i in(0,1,2,3):
            r=cl(q*3-i*.5);y=YC[i]+1.6*math.sin(t*1.7+i*1.3)
            if r>0:cv2.ellipse(im,(int(150+o[i]),int(y)),(int(36*r),int(20*r)),6,0,360,INK,5);cv2.ellipse(im,(int(150+o[i]),int(y)),(int(36*r),int(20*r)),6,0,360,(120,240,255),3)
    return vw(im,150,lp(230,262,k),1.12)
def most(t):
    a,b=c['thru'],c['hits'];o=dr(t,1.);k=ss(t,c['most'],a-.3);o=(o[0]*(1-k),54,o[2],o[3]);y0=YC[0]-18
    if t<a-.75:d,dp=(150-30*(1-k),66+4*math.sin(t*4)),0
    elif t<a:q=(t-a+.75)/.75;d,dp=(150,lp(66,YC[0]-2,q*q)),0
    elif t<b:q=(t-a)/(b-a);d,dp=(150,lp(YC[0]-2,YC[1]-18,.35*q+.65*q*q)),1
    else:q=bnc(t,b,YC[1]-18,1,b=9);d,dp=q,1
    im=world(t,o,dot=d,depth=dp);puff(im,150,YC[1]-12,t-b);return vw(im,150,lp(235,250,ss(t,a,b)),1.12+.10*ss(t,a-.6,b))
RIM=36
def tonight(t):
    T0=c['ton'];k=ss(t,T0,T0+.5);o=dr(t,1.);o=(o[0]*(1-k),o[1]*(1-k),o[2]*(1-k),lp(o[3],RIM,k));h=[T0+.62,T0+.92,T0+1.22,T0+1.50];SPD[0]=False
    if t<h[0]-.32:d,dp=(150,60+3*math.sin(t*4)),0
    elif t<h[3]:
        ks=[(h[0]-.32,60)]+[(h[i],YC[i]) for i in range(3)]+[(h[3],YC[3]-19)];y=float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]));d,dp=(150,y),sum(t>=a for a in h[:3]);SPD[0]=True
    else:q=t-h[3];d,dp=(150+1.5*math.sin(t*9)*math.exp(-q*2),YC[3]-19-12*abs(math.sin(q*9))*math.exp(-q*5)),3
    im=world(t,o,dot=d,depth=dp);SPD[0]=False;puff(im,150,YC[3]-12,t-h[3]);s=shake(t-h[3],5);cy=float(np.interp(t,[h[0]-.3,h[0],h[3]],[235,250,372]));return vw(im,150+s[0],cy+s[1],1.12)
def stuck(t,cy=376,z=1.12,trail=0.):
    im=world(t,(0,0,0,RIM),dot=(150+.8*math.sin(t*7),YC[3]-19),depth=3,trail=trail);return vw(im,150,cy,z)
def mended(t):
    a=c['close'];k=ss(t,a+.08,a+.45);o=(0,30*math.sin(t),40*math.sin(t*.8+2),RIM);d=bnc(t,a+.66,YC[0]-18,1);im=world(t,o,dot=d,shut=k*.999 if k>0 else 0);puff(im,150,YC[0]-12,t-a-.66)
    if .1<t-a<.6:cv2.ellipse(im,(150,YC[0]),(int(44-20*k),int(24-10*k)),6,0,360,INK,5);cv2.ellipse(im,(150,YC[0]),(int(44-20*k),int(24-10*k)),6,0,360,TEAL,3)
    return vw(im,150,235,1.16)
_n=WD['near'];NB=[cv2.warpAffine(a,np.float32([[1,0,90],[0,1,62]]),(420,520),flags=0,borderMode=cv2.BORDER_REPLICATE) for a in _n['im']]
def luck(t):
    im=tint(NB[int(math.sin(t*1.5)>0)],(.92,.92,1.));q=t-c['isnt'];B=CH['big'];s=np.roll(np.roll(B['m'],26,0),14,1)&~B['m'];im[s]=(im[s]*.5).astype(np.uint8);im[cv2.dilate(B['m'].astype(np.uint8),K3)>0]=INK;im[B['m']]=B['im'][B['m']]
    x=122+5*math.sin(t*3.1)+3*math.sin(t*7);y=246;k=(((np.mgrid[0:520,0:420][1]-x-8)/27)**2+((np.mgrid[0:520,0:420][0]-y-18)/13)**2<1)&B['m'];im[k]=(im[k]*.5).astype(np.uint8);ball_(im,x,y,25);v,p=vw(im,lp(196,186,ss(t,c['isnt'],c['say'])),lp(280,262,ss(t,c['isnt'],c['say'])),lp(1.12,1.32,ss(t,c['isnt'],c['say'])));return v,p
# ---------------------------------------------------------------- shelf
def tex(l,w=94,h=62):
    a=np.full((h,w,3),(244,242,244),np.uint8);cv2.ellipse(a,(26,20),(17,8),-25,0,360,(150,40,120),-1);cv2.ellipse(a,(26,20),(17,8),-25,90,270,(250,190,230),-1);cv2.ellipse(a,(26,20),(17,8),-25,0,360,(60,10,50),1);txt(a,(8,40),'MEDICINE',SK,(60,30,70));txt(a,(72,24),l,VT(48),(110,16,86),'mm')
    for i in range(2):a[52+i*5,8:80-i*22]=(170,160,180)
    return a
TA,TB=tex('A'),tex('B')
def facetex(im,Q,tx):Q=np.array(Q,float);a=Q[0]*.88+Q[3]*.12;b=Q[1]*.88+Q[2]*.12;e=Q[1]*.31+Q[2]*.69;f=Q[0]*.31+Q[3]*.69;warp(im,tx,[a,b,e,f])
def mkshelf(k,Q):im=PR[k].copy();[facetex(im,q,x) for q,x in zip(Q,(TA,TB))];return im
SH={k:mkshelf(k,PR['q'+k]) for k in('ab','a','ab2')};BB_=PR['b'][0].copy();facetex(BB_,PR['qab'][1],TB);BXB=(BB_,PR['b'][1]);QA,QB,QU=PR['qab'][0],PR['qab'][1],PR['qab2'][1]
NIGHT,DAY=(.60,.62,.98),(1.08,1.02,.92)
def lamp(im,x,y,r,k=.6):
    d=np.hypot(X_-x,(Y_-y)*.8)/r;q=np.clip(1.15-d,0,1);im[:]=np.clip(im*(1+k*np.floor(q*5+TL[:H,:W])[...,None]/5*np.array([1.,.86,.5])),0,255).astype(np.uint8)
def hand2(im,k,x,y,i=1):h=HN[k][i];stamp(im,h['im'],h['m'],x,y,out=True,piv=(150,330),sh=0)
def shelf(t,night=1.,hand=None):
    im=SH['ab'].copy();im=tint(im,tuple(lp(DAY[i],NIGHT[i],night) for i in range(3)))
    if night>.5:lamp(im,150,280,170,.7)
    if hand:hand2(im,*hand)
    motes(im,t,(230,200,250));return im
def movebox(t,a):
    q=t-a;im=SH['a'].copy();b=ss(q,.18,.72);d=(QU-QB).mean(0);x,y=d[0]*ss(q,.3,.75),d[1]*ss(q,.16,.6)-14*math.sin(math.pi*b);im=tint(im,DAY);r=ss(q,.80,1.1);im2=(BXB[0],BXB[1]);h,w=im2[1].shape;stamp(im,tint(im2[0],DAY),im2[1],w/2+x,h/2+y,sh=8);cx=QB[:2].mean(0);hand2(im,'cl',cx[0]+x+8,cx[1]+y+28-150*r-60*(1-ss(q,-.1,.12)),1);motes(im,t);return im
# close label: the light leaves before the letter that matters
def mklab():
    im=ramp(np.clip(.80+.035*noise(H,W,3,5)+.03*noise(H,W,30,2)-.12*(X_/W)-.06*(Y_/H),0,.99),hx('6e6276 8c8094 aca2b2 c8c0cc dcd8e0 eeeaf0 faf8fa'),.9);im[70:112]=ramp(np.clip(.62+.04*noise(42,W,4,2)-.2*X_[70:112]/W,0,.99),hx('50083e 8a1c6c b8348e d85cb0 ee90ce'),.9);im[430:]=ramp(np.clip(.62+.04*noise(H-430,W,4,2)-.2*X_[430:]/W,0,.99),hx('50083e 8a1c6c b8348e d85cb0 ee90ce'),.9);im[70]=im[111]=im[430]=(60,8,48)
    M.blob(im,96,190,46,22,hx('3c0a30 6a1450 9c2478 c4409c e476c0 fab8e2'),(40,6,34),1,None,-20) if 0 else None
    txt(im,(34,232),'MEDICINE',VT(64),(70,24,74),'lm');txt(im,(222,318),'B',VT(160),(120,14,92),'mm')
    for i,w in enumerate((150,120,136)):im[290+i*20:294+i*20,36:36+w]=(150,138,160)
    k=((X_-88)*.9+(Y_-168)*-.42);u=((Y_-168)*.9+(X_-88)*.42);d=np.hypot(np.maximum(np.abs(k)-26,0),u);m=d<17;sh=np.clip(.72-u/40-.2*(d/17)**3,0,.99);A=ramp(sh,hx('50083e 8a1c6c b8348e d85cb0 ee90ce fcd0ee'),.8);B=ramp(sh,hx('7a7088 a49ab0 c8c0d0 e4e0e8 f6f4f8 ffffff'),.8);im[d<19]=INK;im[m]=np.where((k<0)[...,None],A,B)[m];return im
LAB=mklab()
def hurry(t):
    a,b=c['read'],c['chk'];q=t-a;x=float(np.interp(q,[0,.2,.75,.95,1.2],[-60,20,175,330,460]));im=tint(LAB,(.30,.30,.52));d=np.hypot(X_-x,(Y_-236)*.72);k=np.clip((112-d)/26,0,1)>TL[:H,:W]*.98;im[k]=tint(LAB,(1.08,1.02,.88))[k];ed=(np.abs(d-112)<1.2);im[ed]=(255,236,170)
    sp=abs(math.cos(q*3));n=int(4+7*sp);im=cv2.blur(im,(n,1)) if q>.75 else im;v,p=vw(im,150+12*math.sin(q*8),lp(262,250,cl(q)),1.14);
    if t>c['hurry']+.3:r=cl((t-c['hurry']-.3)*6);ring(v,p(222,318),lp(80,56,r),(255,80,90))
    return v,p
# ---------------------------------------------------------------- clipboard
PADBG=ramp(np.clip(.42+.05*noise(H,W,12,8)+.04*np.sin(Y_*.35+noise(H,W,20,3)*2)+.10*(1-X_/W),0,.99),hx('08222c 0e3440 164a56 20626c 307c82'),.9)
def ink(a,p,k,col,w=3):
    p=np.array(p,float);n=max(2,int(len(p)*k));cv2.polylines(a,[np.round(p[:n]).astype(np.int32)],False,col,w);return p[n-1]
def scr(x0,y,w,sd,am=5):
    r=np.random.default_rng(sd);n=int(w/2);return [(x0+i*2,y+am*math.sin(i*.9+r.uniform(0,.8))*(.5+.5*math.sin(i*.23+sd))) for i in range(n)]
def pad(fn,t,z=1.12,cy=250,cx=150,pen=None,hx_=0):
    """fn draws on the paper and returns the pen point"""
    im=PADBG.copy();stamp(im,*PR['pad'],150,260,sh=9);tx=np.full((300,214,3),(248,244,232),np.uint8);tx[(np.arange(300)%30==29)]=(224,222,222);pt=fn(tx);Q=PR['padq'];warp(im,tx,Q)
    if pt is not None:
        A=cv2.getPerspectiveTransform(np.float32([(0,0),(214,0),(214,300),(0,300)]),np.float32(Q));g=A@np.array([pt[0],pt[1],1.]);tip=g[:2]/g[2];hd=HN['pen'];ax,ay=(np.array(hd['J'][1][-1])+np.array(hd['J'][2][-1]))/2;P=tip+np.array([44,-50]);s=.86
        for w,cc in((9,INK),(6,(200,40,60)),(2,(255,150,150))):cv2.line(im,tuple(int(q) for q in tip+np.array([7,-8])),tuple(int(q) for q in P+np.array([34,-39])),cc,w)
        cv2.fillPoly(im,[np.array([tip,tip+[5,-11],tip+[11,-6]],np.int32)],(240,214,150));cv2.circle(im,(int(tip[0]),int(tip[1])),1,INK,-1);stamp(im,hd['im'],hd['m'],P[0],P[1],sc=s,piv=(ax,ay),out=True)
    motes(im,t);return vw(im,cx,cy,z)
def box(a,x,y,on,col=(20,130,90)):
    cv2.rectangle(a,(x,y),(x+26,y+26),(250,250,250),-1);cv2.rectangle(a,(x,y),(x+26,y+26),(40,34,60),3)
    if on>0:p=np.array([(x+5,y+13),(x+11,y+21),(x+30,y-4)],float);q=np.concatenate([np.linspace(p[0],p[1],8),np.linspace(p[1],p[2],16)]);ink(a,q,on,col,5)
def checks(t):
    a0=c['chk'];q=t-a0
    def f(a):
        txt(a,(107,34),'DOUBLE CHECK',VT(32),(40,34,80),'mm');a[52:55,16:198]=(40,34,80);txt(a,(20,88),'CHECK 1',VT(32),(60,50,80),'lm');box(a,160,75,cl(q/.16));txt(a,(20,158),'CHECK 2',VT(32),(60,50,80),'lm');box(a,160,145,0);ink(a,scr(20,118,120,3),1.,(40,70,170),2)
        for x in range(20,140,8):a[188:190,x:x+4]=(150,140,160)
        if q<.16:return (174,95)
        return (lp(174,196,ss(q,.2,.6)),lp(95,240,ss(q,.2,.6))-20*math.sin(math.pi*ss(q,.2,.6))) if q<.62 else (lp(196,400,ss(q,.6,1.0)),240)
    v,p=pad(f,t);
    if t>c['skip']:k=cl((t-c['skip'])*7);ring(v,p(207,263),lp(60,34,k),(255,80,90))
    return v,p
def report(t,md):
    """md 0 title being filled, 1 who/how, 2 last line"""
    a0=c[('rep','not_','write')[md]];q=t-a0
    def f(a):
        a[8:50,14:200]=(176,30,60);txt(a,(107,29),'NEAR MISS',VT(32),(255,250,240),'mm');pt=None;txt(a,(20,74),'WHO?',VT(32),(60,50,80),'lm');txt(a,(20,140),'HOW?',VT(32),(60,50,80),'lm')
        if md>=1:k=cl((q-.25)/.3) if md==1 else 1.;p=ink(a,[(16+i*3,76+2*math.sin(i)) for i in range(26)],k,(214,30,50),5) if k>0 else (16,76);pt=p if md==1 and q<.6 else (20,166)
        L=[scr(24,168,150,1),scr(24,198,164,2),scr(24,228,140,7),scr(24,258,150,9)]
        if md==0:p=ink(a,scr(88,78,96,5),cl(q/.7),(40,70,170),2) if 0 else None;k=cl(q/.75);pt=ink(a,L[0],max(k,.03),(40,70,170),3)
        else:
            ink(a,L[0],1.,(40,70,170),3)
            for i,l in enumerate(L[1:]):
                k=1. if (md==2 and i<1) else cl((q-(0 if md==2 else .7)-(i-(1 if md==2 else 0))*.50)/.46)
                if k>0:pt2=ink(a,l,k,(40,70,170),3);pt=pt2 if k<1 or i==2 else pt
        if md==2 and pt is None:pt=L[2][0]
        return pt
    return pad(f,t,cy=lp(236,262,ss(q,0,1.2)),z=1.14)
# ---------------------------------------------------------------- story
CUT=['nurse','throw','nobody','rew','btw','stops','most','ton','two','read','chk','last','one','isnt','say','tom','some','near','rep','not_','how','move','close','noth','write','end']
c['end']=c['stl'];c['reach']=c['some']+.78;CUT.append('reach')
def patient(t,a,tn=(1.,1.,1.)):
    return vw(tint(_n['im'][int(math.sin(t*1.5)>0)],tn),lp(185,170,ss(t,a,a+2.4)),lp(262,240,ss(t,a,a+2.4)),lp(1.12,1.26,ss(t,a,a+2.4)))
def hook(t):
    if t<c['nurse']:
        s=shake(t-.40,5);v,p=vw(tray(t),150+s[0],256+s[1],1.12+.08*ss(t,.4,1.8))
        if t>.62:ring(v,p(112,int(243+Z1*PPU-16*ss(t,1.0,1.5))),lp(60,32,cl((t-.62)*6)),(255,80,90))
        return v,p
    if t<c['throw']:q=t-c['nurse'];return face('n',4 if q<.12 or q>=.2 and q<.62 else 5 if q>=.62 else 7,t,z=1.12+.05*q)
    if t<c['nobody']:return vw(bin_(t,c['throw']),150,262,1.12)
    return patient(t,c['nobody'])
def frame(t):
    t=max(0.,min(t,DUR-1/60))
    if t<c['rew']:v,p=hook(t)
    elif t<c['btw']:
        k=(t-c['rew'])/(c['btw']-c['rew']);u=float(np.interp(k,[0,.3,.6,1.],[c['nobody']+.6,c['throw']+.15,c['nurse']+.3,.02]));v,p=hook(u);v=tint(v,(.62,.70,.95));r=np.random.default_rng(int(t*30))
        for i in range(4):y=int((i*131-t*900)%VH);h=int(r.integers(3,9));v[y:y+h]=np.roll(v[y:y+h],int(r.integers(-22,22)),1);v[y:y+1]=(150,190,240)
    elif t<c['stops']:v,p=intro(t)
    elif t<c['most']:v,p=stops(t)
    elif t<c['ton']:v,p=most(t)
    elif t<c['two']:v,p=tonight(t)
    elif t<c['read']:q=ss(t,c['two'],c['read']);v,p=vw(shelf(t),150,lp(256,268,q),lp(1.0,1.06,q))
    elif t<c['chk']:v,p=hurry(t)
    elif t<c['last']:v,p=checks(t)
    elif t<c['one']:v,p=stuck(t,390,lp(1.12,1.3,ss(t,c['last'],c['one'])))
    elif t<c['isnt']:q=t-c['one'];tw=c['twice']-c['one'];i=0 if q<.18 else 1 if q<tw-.30 else 7 if q<tw-.2 else 2 if q<tw+.05 else 3;v,p=face('n',i,t,z=lp(1.12,1.5,ss(q,0,1.1)),cy=lp(250,205,ss(q,0,1.1)))
    elif t<c['say']:v,p=luck(t)
    elif t<c['tom']:v,p=vw(shelf(t),150,268,1.06)
    elif t<c['some']:
        n=1-ss(t,c['tom']+.05,c['tom']+1.0);im=shelf(t,n);x=lp(-160,330,ss(t,c['tom'],c['tom']+1.6));k=(np.abs(X_+Y_*.45-x-90)<46)&(TL[:H,:W]<.32);im[k]=np.clip(im[k].astype(int)+(46,36,10),0,255).astype(np.uint8);v,p=vw(im,150,lp(268,256,ss(t,c['tom'],c['some'])),lp(1.06,1.0,ss(t,c['tom'],c['some'])))
    elif t<c['near']:
        q=t-c['some']
        if q<.78:v,p=face('t',0 if q<.35 else 1 if q<.62 else 2,t,dy=int(5*ss(q,.3,.8)),z=1.14)
        else:k=ss(q,.70,1.2);cx=QB[:2].mean(0);v,p=vw(shelf(t,0,('cg',cx[0]+8,cx[1]+28-200*(1-k),1)),154,256,1.04)
    elif t<c['rep']:v,p=stuck(t,398,lp(1.12,1.2,ss(t,c['near'],c['rep'])))
    elif t<c['not_']:v,p=report(t,0)
    elif t<c['how']:v,p=report(t,1)
    elif t<c['move']:k=ss(t,c['how']+.1,c['move']-.25);v,p=stuck(t,lp(385,240,k),1.12,max(.01,k))
    elif t<c['close']:v,p=vw(movebox(t,c['move']),150,lp(262,240,ss(t,c['move']+.2,c['move']+.8)),1.02)
    elif t<c['noth']:v,p=mended(t)
    elif t<c['write']:v,p=patient(t,c['noth'])
    elif t<c['end']:v,p=report(t,2)
    else:v,p=vw(traygood(t,c['end']),150,256,1.12)
    v=np.ascontiguousarray(v)
    # tags in the picture
    if c['two']<t<c['read'] and t>c['same']:
        for i,Q in enumerate((QA,QB)):q=Q[0]*.30*.55+Q[1]*.70*.55+(Q[3]*.30+Q[2]*.70)*.45;k=cl((t-c['same'])*5-i*.8);k>0 and ring(v,p(q[0]+4,q[1]-14),lp(46,22,k),(255,214,80))
    if c['rew']<=t<c['btw'] and int(t*6)%2>=0:
        for i in range(2):q=np.array([(116+i*30,214),(116+i*30,254),(88+i*30,234)]);cv2.fillPoly(v,[q+3],INK);cv2.fillPoly(v,[q],(255,244,214))
    # words
    lb(v,t,.05,'nurse','WRONG DRUG','IN THE SYRINGE');lb(v,t,'nurse','throw','THE NURSE','NOTICED',None,GRN);lb(v,t,c['throw']+.02,'nobody','THREW IT AWAY','',None,GRN);lb(v,t,'nobody','so','NOBODY WAS HURT','',None,GRN)
    if c['so']<=t<c['rew']:card(v,t-c['so'],'NO HARM,','NO REPORT?',330)
    lb(v,t,'rew','btw','REWIND','',None,BLU);lb(v,t,'btw',c['layers']-.1,'BETWEEN A MISTAKE','AND A PATIENT',None,RED,72);lb(v,t,'layers',c['think']-.05,'THERE ARE LAYERS','',None,BLU,376 if t<c['dbl'] else 376);lb(v,t,'think','stops','LIKE SLICES OF','SWISS CHEESE',None,GOLD,376)
    lb(v,t,'stops','holes','EACH ONE','STOPS THINGS',None,GRN,376);lb(v,t,'holes','most','EACH ONE','HAS HOLES',None,BLU,376);lb(v,t,'most',c['slips']-.1,'MOST DAYS','',None,GRN,376);lb(v,t,c['slips']-.1,'ton','THROUGH ONE,','STOPPED BY NEXT',None,GRN,376)
    lb(v,t,'ton','two','TONIGHT:','THROUGH THREE',None,RED,72);lb(v,t,'two','side','TWO BOXES','LOOK THE SAME',None,GOLD);lb(v,t,'side','read','SIDE BY SIDE','ON ONE SHELF',None,RED);lb(v,t,'read','chk','A LABEL READ','IN A HURRY',None,RED,376);lb(v,t,'chk','last','A CHECK','THAT WAS SKIPPED',None,RED,376)
    lb(v,t,'last','one','THE LAST SLICE?','',None,GOLD,72);lb(v,t,'one','isnt','ONE NURSE','LOOKED TWICE',None,GRN,376);lb(v,t,'isnt',c['luck']-.15,"THAT ISN'T","A SAFE SYSTEM",None,RED,376);lb(v,t,c['luck']-.15,'say',"THAT'S LUCK",'',None,GOLD,376)
    if c['say']<=t<c['tom']+.42:
        b=card(v,t-c['say'],'NO HARM,','NO REPORT',330);cross(v,t-c['tom']-.02,*b)
    lb(v,t,c['tom']+.45,'some','TOMORROW:','STILL SIDE BY SIDE' if 0 else 'STILL TOGETHER',None,RED);lb(v,t,'some','near','AND SOMEBODY ELSE','IS TIRED',None,RED,376)
    lb(v,t,'near','rep',"IT'S CALLED",'A NEAR MISS',None,GOLD,72);lb(v,t,'rep','not_','SO REPORT IT','',None,GRN,376);lb(v,t,'not_','how','NOT TO FIND OUT','WHO',None,RED,376);lb(v,t,'how','move','FIND OUT HOW','IT GOT THAT FAR',None,GRN,376)
    lb(v,t,'move','close','MOVE THE BOX','',None,GRN,376);lb(v,t,'close','noth','CLOSE THE HOLE','',None,GRN,376);lb(v,t,'noth','write','NOTHING HAPPENED','TONIGHT',None,GRN,376);lb(v,t,'write','end','WRITE IT DOWN','',None,GRN,376);lb(v,t,'end',DUR+1,"WHILE IT'S",'STILL NOTHING',None,GRN)
    hud(v,t);return cuts(v,t,C,CUT)
if __name__=='__main__':main('luckyslice',frame,DUR,sys.argv)
