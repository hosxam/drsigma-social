"""lilac ward at sunrise; two corners of a lung; the monitor that counts one gas; valve, gas machine, tea"""
import sys;ME='/home/claude/px/vid/fullmask/';sys.path[:0]=[ME,'/home/claude/px']
from kit import *
from kit import _b
from facepe import paint
from oldage import age
import os
from bk_her import dress;os.chdir("/home/claude/px")
pk=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
MID,NEAR,TIGHT,END,SAC,CUT,VAL,HND,MON,GAS,TEA=[pk(n) for n in('mid','near','tight','end','sac','cut','valve','hand','mon','gas','tea')]
u8=lambda a:np.clip(a,0,255).astype(np.uint8);DZ=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];RN=np.random.default_rng(7).random((400,5))
IA=lambda t,k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
AMB=(236,150,30);CYN=(96,206,236);INK=(24,16,44)
def paste(im,a,m,x=0,y=0):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def shadow(im,m,x,y,k=.5,col=(.60,.50,.70)):
    x,y=int(round(x)),int(round(y));z=np.zeros((H,W),bool);h,w=m.shape;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0:z[y0:y1,x0:x1]=m[y0-y:y1-y,x0-x:x1-x]
    z&=(DZ<k);im[z]=u8(im[z]*np.array(col))
# ---- sprites: carbon dioxide (grey trio), oxygen (blue pair), red cells
def _mk(fn,n):
    a=np.zeros((H,W,3),np.uint8);b=np.full((H,W,3),255,np.uint8);fn(a);fn(b);m=(a==b).all(-1);s=slice(40-n,41+n);return a[s,s].copy(),m[s,s].copy(),n
G1,G2=hx('2a2c34 5c606c 9498a4 ccd0d8 ffffff'),hx('1c1c24 44464e 6e727c a8acb6 eceef2')
def _tri(an,r,sp):
    def f(q):
        for s in(-1,1):_b(q,40+s*sp*math.cos(an),40+s*sp*math.sin(an),r,G1,(10,10,16))
        _b(q,40,40,r*1.06,G2,(10,10,16))
    return f
CO=[_mk(_tri(a,3.1,4.6),9) for a in np.arange(4)*math.pi/4];COB=[_mk(_tri(a,5.6,8.2),16) for a in np.arange(4)*math.pi/4]
def _pr(an,r):
    def f(q):
        for s in(-1,1):_b(q,40+s*r*.8*math.cos(an),40+s*r*.8*math.sin(an),r,OX,(8,20,40))
    return f
O2=[_mk(_pr(a,2.8),7) for a in np.arange(4)*math.pi/4]
def _rc(pal,an):
    y,x=np.mgrid[-10:11,-10:11].astype(float);c,s=math.cos(an),math.sin(an);u=(x*c+y*s)/7.6;v=(-x*s+y*c)/5.6;r=np.hypot(u,v);m=r<1.12;q=.60-.32*np.exp(-(r/.42)**2)+.18*(-u*.5-v*.8)+.10*(r>.6);a=pal[np.clip(np.floor(np.clip(q,0,.99)*len(pal)).astype(int),0,len(pal)-1)].astype(np.uint8);a[r>.98]=(24,4,26);return a,m,10
CR=hx('5a0a18 941626 c83038 ec5a54 fca08c');CB=hx('240a34 46164e 6a2464 8c3c7c b86a9e');RC={k:[_rc(p,a) for a in np.arange(8)*math.pi/8] for k,p in(('r',CR),('b',CB))}
def bl(im,s,x,y,k=1.):
    a,m,n=s
    if k<.95:a=cv2.resize(a,None,fx=k,fy=k,interpolation=0);m=cv2.resize(m.astype(np.uint8),None,fx=k,fy=k,interpolation=0)>0;n=m.shape[0]/2
    paste(im,a,m,x-n,y-n)
# ---- her room
def _room():
    v=.62+.05*noise(H,W,24,3)+.03*noise(H,W,3,5)+.12*(X_/W)-.10*Y_/H;im=ramp(np.clip(v,0,.99),hx('5a4a8c 7462a8 8e7cc0 a898d6 c2b4e6 dccff2'),.9).astype(np.uint8)
    # sunlight from a window we do not see lies across the wall
    for a in(-60,10):s=(np.abs(X_*.86+Y_*.5-150-a)<24)&(Y_<330)&(DZ<.62);im[s]=u8(im[s]*.72+np.array([255,206,150])*.34)
    k=(Y_>=84)&(Y_<98);im[k]=ramp(np.clip(.60-.03*(Y_-84)+.05*noise(H,W,6,4,1),0,.99),hx('5a2230 8a3a40 b85a54 dc8470 f4b498'),.9).astype(np.uint8)[k];im[(Y_==84)|(Y_==98)]=(48,20,44);im[(Y_>98)&(Y_<103)&(DZ<.6)]=(92,76,146);return im
ROOM=_room()
def _pill():
    im=np.zeros((H,W,3),np.uint8);yy,xx=Y_.astype(float),X_.astype(float);u=(xx-150)/148;v=(yy-150)/128;r=(np.abs(u)**3.2+np.abs(v)**3.2)**(1/3.2);f=.5*np.sin(xx*.10+yy*.05+2*np.sin(yy*.03))+.5*np.sin(xx*.05-yy*.13);dent=np.exp(-((xx-150)/80)**2-((yy-170)/90)**2);q=.80-.20*np.clip(r,0,1)**4+.06*f*np.clip(r*1.4-.3,0,1)-.22*dent-.10*u-.08*v+.02*noise(H,W,3,9);im=ramp(np.clip(q,0,.99),hx('6a7098 8e96ba b0b8d4 ced6e8 e6ecf6 f8fafe ffffff'),.9).astype(np.uint8);m=r<1;im[(r>.975)&m]=(44,34,74);p=(r>.90)&(r<.925);im[p]=u8(im[p]*np.array([.9,.62,.72]));return im,m
PIL_=_pill()
_D={}
def her(t,set_,i=0,eye=.6,worry=.2,gaze=(0,0),smile=0.,fog=0.,blink=True,o2=False):
    if blink and eye>.3 and (t+.7)%2.7<.12:eye=.05
    d=set_[i] if isinstance(set_,list) else set_;k=(id(d),round(eye*20),round(worry,1),round(gaze[0],1),round(gaze[1],1),round(smile,1),round(fog*8))
    if k not in _D:
        if len(_D)>90:_D.clear()

        _D[k]=dress(d,k[1]/20,k[2],(k[3],k[4]),k[5],k[6]/8)
    return _D[k],d
def hose(im,P,col=((10,50,44),(48,176,136),(170,244,214)),w=5,t=None,bead=True):
    from scipy.interpolate import CubicSpline as CS;P=np.array(P,float);C=CS(np.linspace(0,1,len(P)),P)(np.linspace(0,1,40));q=np.int32(np.round(C)).reshape(-1,1,2);cv2.polylines(im,[q+[3,4]],False,(110,94,160),w);cv2.polylines(im,[q],False,col[0],w+2);cv2.polylines(im,[q],False,col[1],w);cv2.polylines(im,[q-[1,1]],False,col[2],1)
    if t is not None and bead:
        for i in range(7):u=1-((i/7+t*.55)%1);x,y=C[int(u*39)];cv2.circle(im,(int(x),int(y)),1,(230,255,255),-1)
def big(s,col,k=2):
    """chunky number picture"""
    f=VT(48);d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=f))+2;I=Image.new('L',(w,40),0);ImageDraw.Draw(I).text((1,-4),s,font=f,fill=255);a=np.array(I)>127;ys,xs=np.nonzero(a);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];a=np.repeat(np.repeat(a,k,0),k,1);z=np.zeros(a.shape+(3,),np.uint8);z[:]=col;return z,a
_B={}
def num(im,s,cx,cy,col,k=2):
    if (s,col,k) not in _B:_B[(s,col,k)]=big(s,col,k)
    a,m=_B[(s,col,k)];paste(im,a,m,cx-m.shape[1]/2,cy-m.shape[0]/2)
def pleth(im,x0,x1,y,amp,t,col):
    xs=np.arange(int(x0),int(x1));p=((t*1.25+xs/ (x1-x0)*3.0)%1);v=np.exp(-((p-.28)/.12)**2)+.38*np.exp(-((p-.58)/.10)**2);sw=(t*.42*(x1-x0))%(x1-x0)+x0
    pt=np.stack([xs,y-amp*v],1).astype(np.int32);cv2.polylines(im,[pt[xs<sw].reshape(-1,1,2)],False,col,2);cv2.polylines(im,[pt[xs>sw+12].reshape(-1,1,2)],False,tuple(int(c*.55) for c in col),1)
def small_mon(im,x,y,t,s,col=(255,206,84)):
    d=MON['small'];shadow(im,d['m'],x+7,y+8);paste(im,d['im'],d['m'],x,y);(a,b),(c_,e)=d['scr'];a+=x;c_+=x;b+=y;e+=y;im[int(b)+2:int(e)-1,int(a)+2:int(c_)-1]=(12,14,40);num(im,s,(a+c_)/2,b+25,col,1);pleth(im,a+4,c_-4,e-5,14,t,CYN)
def big_mon(im,x,y,t,s,col=(255,206,84),wave=True):
    d=MON;shadow(im,d['m'],x+9,y+11);paste(im,d['im'],d['m'],x,y);(a,b),(c_,e)=d['scr'];a+=x;c_+=x;b+=y;e+=y;r=(int(a)+3,int(b)+3,int(c_)-2,int(e)-2);im[max(0,r[1]):r[3],max(0,r[0]):r[2]]=(12,14,40);v=slice(max(0,r[1]),r[3]);im[v,max(0,r[0]):r[2]][::4]=(18,22,54);return r
def valve(im,x,y,f,t,hand=None,ball=True):
    """f 0..1 how far open; hand: 0 gripping .. 1 away"""
    i=int(round(cl(f)*(len(VAL)-1)));d=VAL[i];shadow(im,d['m'],x+7,y+9);paste(im,d['im'],d['m'],x,y);b0,b1=d['b0'],d['b1'];by=lp(b0[1]-2,b1[1]+4,cl(f*.94+.03))+1.4*math.sin(t*23)*(.3+f);bx=b0[0];top=int(y+by)
    for j in range(5):q=(j/5+t*2.2)%1;yy=int(lp(y+b0[1],y+by,q));cv2.line(im,(int(x+bx-3+j%3*3),yy),(int(x+bx-3+j%3*3),yy-3),(236,255,255),1)
    _b(im,x+bx,top,5.4,hx('5a3c04 a87410 e8b030 ffde78 fffbe0'),(40,24,4))
    if hand is not None and hand<.98:
        h=HND['turn'][int(round(cl(f)*4))];hx_,hy_=x+d['k'][0]-54+110*hand,y+d['k'][1]-108+150*hand;shadow(im,h['m'],hx_+8,hy_+10,.6);paste(im,h['im'],h['m'],hx_,hy_)
    return x+d['out'][0],y+d['out'][1]
def bed(t,i,x=-46,y=98,**k):
    a,d=her(t,MID,i,**k);im=ROOM.copy();return im,a,d
def ward(t,i,f,s,hand=None,x=-48,y=100,mshift=(0,0),mon=True,**k):
    a,d=her(t,MID,i,**k);im=ROOM.copy();b=1.2*math.sin(t*2.1)
    if mon:small_mon(im,8,10,t,s)
    paste(im,*PIL_,x+2,y-12);shadow(im,d['m'],x+9,y+7+b,.5,(.74,.70,.86));o=valve(im,186,20,f,t,None);paste(im,a,d['m'],x,y+b);px,py=d['port'];px+=x;py+=y+b;hose(im,[(px,py),(px+16,py+44),(px+86,py+66),(o[0]+14,py-30),(o[0]+4,o[1]+30),o],t=t if f>.05 else None)
    if hand is not None:valve(im,186,20,f,t,hand)
    return im,(px,py),d
def near(t,i,x=0,y=34,**k):
    a,d=her(t,NEAR,i,**k);im=ROOM.copy();im[:,:]=np.roll(ROOM,(60,0),(0,1));b=1.4*math.sin(t*2.1);p=cv2.resize(PIL_[0],None,fx=1.35,fy=1.35,interpolation=0);m=cv2.resize(PIL_[1].astype(np.uint8),None,fx=1.35,fy=1.35,interpolation=0)>0;paste(im,p,m,-70,y-60);shadow(im,d['m'],x+10,y+8+b,.5,(.74,.70,.86));paste(im,a,d['m'],x,y+b);px,py=d['port'];hose(im,[(px+x,py+y+b),(px+x-6,py+y+60),(px+x-60,py+y+120),(-30,py+y+90)],w=8,t=None);return im,(px+x,py+y+b),d
# ---- chest and lungs with ruined corners
LU=asset('lungs')
def _lung():
    h,w=LU['m'].shape;yy,xx=np.mgrid[0:h,0:w];n=noise(h,w,14,5)*.5+noise(h,w,5,6)*.35;z=np.zeros((h,w));ys,xs=np.nonzero(LU['m']);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    for fx,fy,r in((.24,.36,.13),(.16,.72,.15),(.80,.40,.13),(.86,.78,.14),(.36,.62,.08),(.70,.62,.07)):z=np.maximum(z,1.35-np.hypot(xx-lp(x0,x1,fx),(yy-lp(y0,y1,fy))*.9)/(r*(x1-x0)))
    return z+.30*n
LZ=_lung()
LBG=bgd('0c1a30 14284a 1e3a62 2c527e',4,(150,230,120))
def lungs(t,q,smoke=1.):
    im=LBG.copy();a=LU['im'].copy();g=(a@np.array([.3,.59,.11]))/255.;h,w=g.shape;bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];nm=np.array([('lung' in n.lower() or 'lobe' in n.lower() or 'pulm' in n.lower()) for n in LU['names']]+[False]);lm=LU['m']&(nm[LU['pid']] if nm.any() else True)
    k=lm&((LZ-1+q*1.05)>bb*.55);p=hx('141018 28222c 403840 5c5258 7a7072 9c9290 bcb4ae');a[k]=p[np.clip(np.floor(np.clip(g*.92,0,.99)*7+(bb-.5)*.8),0,6).astype(int)][k];s=1+.018*math.sin(t*2.4);put(im,a,LU['m'],150,238,s)
    for i in range(46):
        u=(RN[i,0]+t*(.22+.2*RN[i,1]))%1;x=150+(RN[i,2]-.5)*lp(26,190,u**1.4)+8*math.sin(t*2+i);y=lp(30,300,u);r=int(lp(5,13,u));
        if RN[i,3]<smoke*.8:
            y_,x_=np.ogrid[-r:r+1,-r:r+1];m=(np.hypot(x_,y_)<r);X0,Y0=int(x)-r,int(y)-r
            if X0>0 and Y0>0 and X0+2*r+1<W and Y0+2*r+1<H:mm=m&(DZ[Y0:Y0+2*r+1,X0:X0+2*r+1]<.34*(1-u)+.10);im[Y0:Y0+2*r+1,X0:X0+2*r+1][mm]=(132,128,140)
    return im
# ---- 3D sacs
SBG=bgd('1c0e2c 2c1842 40245c 583678',6,(150,200,110))
BR6=SAC[:6];OP=[SAC[3]]+SAC[6:10]
def sacs(t,o=0.,flood=0.):
    b=.5-.5*math.cos(t*3.0);d=BR6[int(round(b*5))] if o<=.02 else OP[int(round(cl(o)*4))];im=SBG.copy();y=int(1.5*math.sin(t*1.3));shadow(im,d['m'],10,y+12,.6,(.45,.4,.55));paste(im,d['im'],d['m'],0,y);P=SAC[0]['pt'];R=RN
    for i in range(30):                                      # air: busy on the left, hanging still on the right
        a,b_,c_,e,f=R[i]
        if i<18:
            u=(a+t*.75)%1;u=1-abs(2*u-1);x,yy=(lp(150,150,u),lp(10,120,u/.45)) if u<.45 else (lp(148,78+40*(b_-.5),(u-.45)/.55),lp(120,200+40*(c_-.5),(u-.45)/.55));bl(im,O2[i%4],x+4*(e-.5)*3,yy+y)
        elif flood>0:
            u=(a+t*.8)%1;x,yy=(150+6*(b_-.5),lp(10,120,u/.4)) if u<.4 else (lp(150,226+70*(b_-.5),(u-.4)/.6),lp(120,222+90*(c_-.5),(u-.4)/.6))
            if f<flood:bl(im,O2[i%4],x,yy+y)
    # cells inside the see-through arteries
    A0=P[4];A1=P[5]
    for i in range(16):
        u=(i/16+t*.5)%1;left=i%2==0 or R[i,1]>.18+.82*o
        Q=[(150,540),tuple(A1),tuple(P[3]),(76,300)] if left else [(150,540),tuple(A1),tuple(P[0]),tuple(P[1]),tuple(P[2])];Q=np.array(Q);s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];x=np.interp(u*s[-1],s,Q[:,0]);yy=np.interp(u*s[-1],s,Q[:,1])
        if yy>A1[1]-96:bl(im,RC['b'][i%8],x+3*math.sin(i*3),yy+y)
    return im,P
# ---- the cut
PL,PR=CUT['PL'],CUT['PR'];UP_=.385;_at=lambda P,u:(np.interp(u,np.linspace(0,1,len(P)),P[:,0]),np.interp(u,np.linspace(0,1,len(P)),P[:,1]))
class Flow:
    """how far each stream has run, worked out once from how open the pinch is"""
    def __init__(s,o,T0,T1):s.t=np.arange(T0-4,T1+1,1/60);v=np.array([o(x) for x in s.t]);s.o=o;s.R=np.cumsum(.05+.20*v)/60;s.L=np.cumsum(.27-.06*v)/60
    def r(s,t):return float(np.interp(t,s.t,s.R))
    def l(s,t):return float(np.interp(t,s.t,s.L))
    def when(s,x):return float(np.interp(x,s.R,s.t))
def cut(t,F,flood=0.,start=0.):
    o=F.o(t);b=.5-.5*math.cos(t*3.0);im=np.concatenate([CUT['L'][int(round(b*5))],CUT['R'][int(round(o*8))]],1)
    for i in range(34):                                      # oxygen in the air
        a,b_,c_,e,f=RN[i];u=.5-.5*math.cos(2*math.pi*(a+t*.45))
        if i<17:
            x,y=(150+16*(b_-.5),lp(-10,56,u/.35)) if u<.35 else (lp(150,95,(u-.35)/.25),lp(56,106,(u-.35)/.25)) if u<.6 else (lp(95,78+60*(b_-.5),(u-.6)/.4),lp(106,182+56*(c_-.5),(u-.6)/.4));bl(im,O2[i%4],x,y)
        elif f<.10+.9*flood and (flood>.02 or i<20):
            w=ss(flood,0,1);y0=lp(150,238,c_)-10;x0=lp(192,252,b_);u2=min(1,max(0,flood*2.2-a));x,y=(150,lp(-10,56,u2/.35)) if u2<.35 else (lp(150,208,(u2-.35)/.3),lp(56,112,(u2-.35)/.3)) if u2<.65 else (lp(208,x0,(u2-.65)/.35),lp(112,y0,(u2-.65)/.35))
            if flood<=.02:x,y=x0,y0
            if u2>0 or flood<=.02:bl(im,O2[(i+int(t*2+a*9))%4],x+2*math.sin(t*1.1+i),y+2*math.cos(t*.9+i*2))
    for i in range(6):                                       # stale carbon dioxide hanging in the slack space
        a,b_,c_,e,f=RN[60+i];bl(im,CO[(i+int(t+e*4))%4],lp(196,250,b_)+2*math.sin(t*.8+i),lp(142,212,c_)+2*math.cos(t*.7+i))
    n=17;sL=F.l(t)
    for i in range(n):                                       # left: bead steps off into the sacs and rides the breath out
        u=(i/n+sL)%1;x,y=_at(PL,u);j=3*math.sin(i*4.1);col='r' if u>.50 else 'b';bl(im,RC[col][int(i*3+u*12)%8],x+j,y+j*.6)
        if u<.44:bl(im,CO[(i+int(u*30))%4],x+j+5,y+j*.6-5)
        else:
            q=(u-.44)/.34
            if q<1:
                P=[(x_:=_at(PL,.44)[0],_at(PL,.44)[1]),(82+18*math.sin(i*2.3),205),(80+8*math.sin(i),150),(96,104),(150,54),(150,-14)];P=np.array(P,float);s=np.linspace(0,1,6);bl(im,CO[(i+int(q*14))%4],np.interp(q,s,P[:,0]),np.interp(q,s,P[:,1]))
    n=15;sR=F.r(t)
    for i in range(n):                                       # right: a trickle, then a crowd; the bead never leaves
        z=i/n+sR;u=z%1;born=F.when(math.floor(z)-i/n)
        if i%5 and not born>start-.3:
            if not(u<.30):continue
            if t<start or u>.30:u=u*.86
        x,y=_at(PR,u);sq=1-.55*(1-o)*math.exp(-((u-UP_)/.06)**2);j=(3*math.sin(i*4.1))*(o if .3<u<.5 else 1)*(.4+.6*o)*(sq>.8);g_=5*sq*(sq>.75);bl(im,RC['r' if u>.54 and o>.4 else 'b'][int(i*3+u*12)%8],x+j,y+j*.6,sq);bl(im,CO[(i+int(u*30))%4],x+j+g_,y+j*.6-g_,sq)
    return im
# ---- the gas machine
def _desk():
    im=ramp(np.clip(.50+.06*noise(H,W,26,14)+.03*noise(H,W,3,15)-.2*Y_/H,0,.99),hx('0e3440 164a58 226674 348490 52a4ac'),.9).astype(np.uint8);k=Y_>372;im[k]=ramp(np.clip(.66-.0016*(Y_-372)+.05*noise(H,W,9,16),0,.99),hx('7a4a66 a06a84 c48ea2 e2b6c2 f6dce0'),.9).astype(np.uint8)[k];im[(Y_>=372)&(Y_<374)]=(255,240,240);return im
DESK=_desk()
def gas(t,drop,lvl,acid):
    im=DESK.copy();d=GAS;x,y=10,150;shadow(im,d['m'],x+10,y+10);(a,b),(c_,e)=d['scr'];r=[int(v) for v in(a+x+3,b+y+3,c_+x-2,e+y-2)]
    s=dict(im=d['syr']['im'][::-1],m=d['syr']['m'][::-1]);sy=lp(540,y+d['port'][1]-16,drop);sx=x+d['port'][0]-35;paste(im,d['im'],d['m'],x,y);im[r[1]:r[3],r[0]:r[2]]=(10,16,36)
    n=10;w=r[2]-r[0]-12
    for i in range(n):
        x0=r[0]+6+i*w//n;on=i<lvl*n;im[r[1]+30:r[1]+50,x0:x0+w//n-2]=(44,48,76) if not on else (236,96,60) if i>5 else (210,214,226)
        if on:im[r[1]+30:r[1]+32,x0:x0+w//n-2]=(255,240,230)
    txt(im,((r[0]+r[2])//2,r[1]+15),'CARBON DIOXIDE',VT(32),(236,240,250),'mm')
    if lvl>.8:txt(im,((r[0]+r[2])//2,r[1]+62),'HIGH' if acid<.5 else 'HIGH + ACID',VT(32),(255,120,96) if acid<.5 else (255,214,70),'mm')
    if drop>0:sh=s['m'];shadow(im,sh,sx+8,sy+8);paste(im,s['im'],s['m'],sx,sy)
    return im
# ---- the score: two bars with their names written inside
def hud(v,t,o2,co,pct,u=1.,mark=False):
    x,w=12,246;y0=int(lp(-66,22,ss(u,0,1)));m=int(4*math.sin(t*7)) if co>.82 else 0
    if y0<-60:return
    y0_=y0-3;a,b=max(0,y0_),max(0,y0+59);v[a+3:b+3,x-1:x+w+5]=u8(v[a+3:b+3,x-1:x+w+5]*.4);v[a:b,x-3:x+w+3]=(250,240,222);v[max(0,y0_+2):max(0,b-2),x-1:x+w+1]=INK
    for i,(nm,f,p,s) in enumerate((('OXYGEN',o2,(34,120,196),pct),('CARBON DIOXIDE',co,(122,126,140) if co<.6 else (206,96,40) if co<.8 else (214,44,52),''))):
        y=y0+2+i*27;k=int((w-4)*cl(f))
        if y<2:continue
        v[y:y+25,x+2:x+w-2]=(52,42,82);v[y:y+25,x+2:x+2+k]=p;v[y:y+3,x+2:x+2+k]=u8(np.array(p)*.55+110);v[y+22:y+25,x+2:x+2+k]=u8(np.array(p)*.7);e=x+2+k;v[y:y+25,max(x+2,e-2):e]=(255,255,255)
        S=(CO if i else O2)
        for j in range(12):
            q=x+14+j*20+int((t*14)%20)
            if (196 if i else 92)<q-x<(238 if i else 182) and q<e-10:bl(v,S[(j+int(t*2))%4],q,y+17) if j%2 else bl(v,S[(j+int(t*2))%4],q,y+9)
        for dx,dy in((-1,0),(1,0),(0,-1),(0,1),(1,1),(-1,-1),(2,0),(-2,0)):txt(v,(x+10+dx,y+13+dy),nm,VT(32),INK,'lm');s and txt(v,(x+w-10+dx,y+13+dy),s,VT(32),INK,'rm')
        txt(v,(x+10,y+13),nm,VT(32),(255,255,255),'lm');s and txt(v,(x+w-10,y+13),s,VT(32),(255,226,120),'rm')
def ring(v,x,y,t,col=(255,214,90),r0=13,n=2):
    for i in range(n):
        u=(t*1.3+i/n)%1;r=int(r0+20*u)
        if u<.85:cv2.circle(v,(int(x),int(y)),r,(50,14,40),4);cv2.circle(v,(int(x),int(y)),r,col,2)
def arrow(v,x,y,an,col=(255,214,90),s=1.):
    d=np.array([math.cos(an),math.sin(an)]);n=np.array([-d[1],d[0]]);c=np.array([x,y],float);P=np.int32([c+d*12*s,c+n*9*s,c+n*4*s,c+n*4*s-d*11*s,c-n*4*s-d*11*s,c-n*4*s,c-n*9*s]);cv2.polylines(v,[P],True,(50,14,40),4);cv2.fillPoly(v,[P],col)
