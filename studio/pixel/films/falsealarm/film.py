import sys;sys.path.insert(0,'/home/claude/px/vid/falsealarm')
from folk import *
from folk import _SX,_SY,_BT,_n1,_n2
from facep import paint
ME='/home/claude/px/vid/falsealarm/'
C,DUR=cues('falsealarm',dict(good=('its a',0,-.05),why=('so why',0,-.06),take=('take a',0,-.08),ten=('10 of',0,-.05),rare=('its a',1,-.05),now=('now test',0,-.08),acc=('the test',0,-.05),finds=('so it',0,-.05),nine=('nine of',0,0),miss=('good but',0,-.54),look=('the other',0,-.08),n990=('990',0,0),hlt=('theyre healthy',0,-.06),one=('and in',0,-.08),mist=('mistake',0,-.2),n99=('thats 99',0,-.08),noth=('with nothing',0,-.06),pos=('and a',0,-.05),room=('now put',0,-.08),n108=('108',0,-.03),only=('and only',0,-.05),sure=('so her',0,-.08),isnt=('isnt 90%',0,.05),eight=('its eight',0,-.05),worse=('the test',1,-.08),just=('the disease',0,-.06),rarer=('the rarer',0,-.08),more=('the more',0,0),so2=('so a',0,-.08),ans=('answer',0,-.05),next=('its a',2,-.08),never=('never treat',0,-.08),she=('shes standing',0,-.08),p108=('108',1,-.05),ill9=('nine of',1,-.05),breathe=('breathe',0,-.10)),tail=2.05)
LOOP=DUR-.10
HERS=pickle.load(open(ME+'assets_local/her.pkl','rb'));WHT=(246,241,226);AMB=(230,150,30);CYN=(60,170,200);GR=(70,240,170);RD=(255,74,88);AM=(255,196,70)
# ------------------------------------------------ HUD
def hud(v,t,t0,val,name,col,x=14,y=27,w=118,k=None):
    if t<t0:return
    y=int(lp(-46,y,ss(t,t0,t0+.15)));h=36
    if y<3:return
    if k is not None and 0<=t-k<.12:col=(255,255,255)
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,14);v[y-1:y+h+1,x-1:x+w+1]=(8,8,18);v[y:y+h,x:x+w]=(14,22,40);v[y:y+2,x:x+w]=col;txt(v,(x+7,y+6),name,SK,(176,200,226));txt(v,(x+w-7,y+23),val,VT(32),col,'rm')
def chance(v,t,t0,val,y=27):
    if t<t0:return
    y=int(lp(-66,y-4,ss(t,t0,t0+.15)));x,w,h=14,242,58
    if y<3:return
    col=RD if val>60 else AM if val>20 else GR;v[y+3:y+h+3,x+3:x+w+3]=(6,6,14);v[y-1:y+h+1,x-1:x+w+1]=(8,8,18);v[y:y+h,x:x+w]=(14,22,40);v[y:y+2,x:x+w]=col;txt(v,(x+8,y+19),'HER CHANCE',VT(32),(214,228,244),'lm')
    bx,by,bw=x+8,y+38,w-16;v[by-1:by+15,bx-1:bx+bw+1]=(4,8,18);v[by:by+14,bx:bx+bw]=(34,46,72);f=max(1,int(bw*val/100));v[by:by+14,bx:bx+f]=col;v[by:by+3,bx:bx+f]=np.clip(np.array(col)+70,0,255);v[by+11:by+14,bx:bx+f]=(np.array(col)*.65)
    for i in range(1,20):v[by:by+14,bx+int(i*bw/20)]=(14,22,40)
    txt(v,(x+w-8,y+20),f'{int(round(val))}%',VT(48),col,'rm')
def slider(v,t,t0,k):
    y=int(lp(-60,27,ss(t,t0,t0+.15)));x,w,h=14,242,54
    if y<3:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,14);v[y-1:y+h+1,x-1:x+w+1]=(8,8,18);v[y:y+h,x:x+w]=(14,22,40);v[y:y+2,x:x+w]=CYN;txt(v,(x+8,y+15),'COMMON',VT(32),(255,130,120) if k<.4 else (120,136,166),'lm');txt(v,(x+w-8,y+15),'RARE',VT(32),AM if k>.5 else (120,136,166),'rm')
    a,b,yy=x+14,x+w-14,y+40;v[yy-3:yy+4,a-3:b+4]=(4,8,18);n=b-a;q=np.arange(n)/n;c=(np.array(RD)*(1-q[:,None])+np.array(AM)*q[:,None]).astype(np.uint8);v[yy-1:yy+2,a:b]=c[None]
    for i in range(0,n+1,n//10):v[yy-4:yy+5,a+i]=(90,110,146)
    kx=int(lp(a,b,k));v[yy-10:yy+11,kx-7:kx+8]=(8,8,18);v[yy-9:yy+10,kx-6:kx+7]=(222,230,240);v[yy-9:yy-7,kx-6:kx+7]=(255,255,255);v[yy+7:yy+10,kx-6:kx+7]=(140,152,176);v[yy-5:yy+6,kx-2:kx-1]=v[yy-5:yy+6,kx+2:kx+3]=(110,122,150)
# ------------------------------------------------ paper, stamp, desk
WD=hx('1c0c0a 341810 4e2618 6c3a22 8c5030 aa6a42 c88a5c e4b088')
def wood(h,w,seed=4,k=.5):
    y,x=np.mgrid[0:h,0:w].astype(float);r=np.random.default_rng(seed);b=(y//46).astype(int);off=r.uniform(0,90,40)[b];g=np.sin((y+3*np.sin(x/37+off)+1.5*np.sin(x/13+off))*1.15)+.6*np.sin((y+4*np.sin(x/61+off))*2.7);v=k+.07*g+r.uniform(-.06,.06,40)[b]+.05*noise(h,w,2,seed)-.12*(x/w)-.10*(y/h);v[(y%46)<1.5]-=.24;v[((y%46)>=1.5)&((y%46)<3)]+=.10;return ramp(np.clip(v,0,.99),WD,.8)
_INK=noise(120,220,2.2,9)+.6*noise(120,220,1,3)
def stampart(w=176,h=52):
    m=np.zeros((h,w,3),np.uint8);m[2:h-2,2:w-2]=255;m[6:h-6,6:w-6]=0;m[8:h-8,8:10]=m[8:h-8,w-10:w-8]=255;m[8:10,8:w-8]=m[h-10:h-8,8:w-8]=255;txt(m,(w//2,h//2+1),'POSITIVE',VT(48),(255,255,255),'mm');k=(m[...,0]>120);k[:,1:]|=k[:,:-1].copy();return k&(_INK[:h,:w]>-1.75)
def ink(im,cx,cy,rot,sc=1.):
    k=stampart().astype(np.uint8);h,w=k.shape[0]*3,k.shape[1]*3;cx*=3;cy*=3;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=cx-w/2;A[1,2]+=cy-h/2;m=cv2.warpAffine(np.repeat(np.repeat(k,3,0),3,1),A,(im.shape[1],im.shape[0]),flags=0)>0;im[m]=(im[m]*.10+np.array([214,22,40])*.90).astype(np.uint8)
def sheetart(w,h,big=False):
    y,x=np.mgrid[0:h,0:w];im=ramp(np.clip(.80-.10*x/w-.08*y/h+.03*noise(h,w,2,2),0,.99),hx('b8a88e d2c6ac e6dcc4 f2ecda faf6ea fffef8'),.7);im[:30]=ramp(np.clip(.55-.2*x[:30]/w-.01*y[:30],0,.99),hx('0c3440 125062 1c7084 3494a4 62bcc4'),.7);im[30:32]=(8,34,44);txt(im,(10,15),'TEST RESULT',VT(32),(250,250,240),'lm')
    im[8:22,w-26:w-20]=im[12:18,w-30:w-16]=(250,250,240)
    r=np.random.default_rng(3);y0=42
    s=person(HER,64)[:38] ;im[y0-2:y0+42,10:54]=(26,34,60);im[y0:y0+40,12:52]=ramp(np.clip(.7-.012*np.mgrid[0:40,0:40][0],0,.99),hx('3a5478 5a7ca0 88a8c4 b8d0e0'),.7);q=im[y0+4:y0+40,12:52];s=s[:36,(s.shape[1]-40)//2:(s.shape[1]-40)//2+40];m=s[...,3]>0;q[:,:s.shape[1]][m]=s[...,:3][m]
    for i in range(4):
        L=int(r.uniform(.45,.95)*(w-78));im[y0+2+i*10:y0+5+i*10,64:64+L]=(120,124,140) if i else (50,56,80)
    for i in range((h-100)//12):
        yy=100+i*12
        if big or i>99:
            xx=14
            while xx<w-30:L=int(r.uniform(10,40));im[yy:yy+2,xx:min(w-14,xx+L)]=(150,152,162);xx+=L+5
    im[0]=im[-1]=(90,80,70);im[:,0]=im[:,-1]=(90,80,70);im[-3:-1,1:-1]=(196,182,156);return im
X3=lambda a:np.repeat(np.repeat(a,3,0),3,1)
SH0=X3(sheetart(224,132));SH1=SH0.copy();ink(SH1,116,100,-5,.98)
BIG0=X3(sheetart(226,300,True));BIG1=BIG0.copy();ink(BIG1,113,168,-7,1.12)
WOOD=wood(H,W,4,.46)
def warp(im,s,q):
    h,w=s.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(q));b=cv2.warpPerspective(s,A,(im.shape[1],im.shape[0]),flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0;return b,m
def clinic():
    v=.50+.03*noise(H,W,2,3)-.16*np.abs(X_-90)/210-.16*Y_/520+.30*np.exp(-((X_-60)**2+(Y_-120)**2)/9000);im=ramp(np.clip(v,0,.99),hx('0e2026 16323a 224a50 34666a 4e8684 74a89e a2cabc d2ead8'),.9);I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(8,16,22)
    d.rectangle((-4,30,104,262),fill=ol);d.rectangle((0,34,100,258),fill=(150,206,222))
    for y in range(36,258,9):
        f=(y-36)/222;d.rectangle((0,y,100,y+6),fill=tuple(int(lp(a,b,f)) for a,b in zip((236,250,246),(146,196,204))));d.line((0,y+6,100,y+6),fill=(74,120,134));d.line((0,y+7,100,y+7),fill=(190,232,240) if y%2 else (120,180,200))
    for x in(22,80):d.line((x,34,x,258),fill=(60,100,112))
    d.rectangle((104,26,109,266),fill=(92,132,136),outline=ol)
    d.rectangle((206,86,304,340),fill=ol);d.rectangle((210,90,304,340),fill=(40,58,72));r=np.random.default_rng(4);cs=[(64,120,150),(150,170,176),(96,84,150),(52,130,116),(196,204,204),(80,96,130)]
    for y in(90,152,214,276):
        x=213
        while x<300:
            w=int(r.integers(8,14));h=int(r.integers(38,52));c=cs[r.integers(6)];d.rectangle((x,y+57-h,x+w,y+57),fill=c,outline=ol);d.line((x+1,y+58-h,x+1,y+56),fill=tuple(min(255,a+50) for a in c));d.rectangle((x+3,y+66-h,x+w-3,y+72-h),fill=(236,236,226));x+=w+1
        d.rectangle((206,y+57,304,y+62),fill=(112,134,146),outline=ol)
    return np.array(I)
CLI=clinic();DY=344
BT=np.tile(B8+.5,(66,38))[:H,:W]
@functools.lru_cache(300)
def _face(i,o,wo,sm,gx,gy,sw):
    a=HERS[i];ys,xs=np.nonzero(a['face']);z=(slice(ys.min()//8*8,ys.max()+1),slice(xs.min()//8*8,xs.max()+1));r=a['im'].copy();r[z]=paint(a['im'][z],a['P'][z],a['face'][z],o=o,worry=wo,gaze=(gx,gy),smile=sm,sw=sw,nz=a['nz'][z]);return r
def her(im,o=1.,wo=0.,sm=0.,blow=0.,g=(0,0),dx=0,dy=0):
    q=lambda x,n:round(x*n)/n;i=(1 if sm<.8 else 2) if sm>.3 else (3 if blow<.7 else 4) if blow>.3 else 0;a=_face(i,q(o,8),q(wo,6),q(sm,4),q(g[0],10),q(g[1],10),q(blow*.6,5));m=HERS[i]['m'];s=(im.shape[1],im.shape[0]);A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,s,flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0,borderMode=cv2.BORDER_REPLICATE)>0;im[m]=a[m];return im
def blink(t,o=1.):p=(t+.9)%2.7;return o*(1-math.sin(math.pi*p/.17)) if p<.17 else o
def stamper(im,x,y):
    """rubber stamp, its base at x,y"""
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(20,8,12);d.rectangle((x-84,y-20,x+84,y),fill=(44,40,54),outline=ol);d.rectangle((x-82,y-18,x+82,y-14),fill=(92,88,108));d.rectangle((x-84,y-4,x+84,y),fill=(196,24,40),outline=ol);d.rectangle((x-70,y-40,x+70,y-20),fill=(150,84,46),outline=ol);d.rectangle((x-68,y-38,x+68,y-33),fill=(214,146,92));d.rectangle((x-68,y-25,x+68,y-21),fill=(104,54,32));d.polygon([(x-20,y-40),(x+20,y-40),(x+12,y-96),(x-12,y-96)],fill=(150,84,46),outline=ol);d.polygon([(x-15,y-41),(x-6,y-41),(x-5,y-95),(x-9,y-95)],fill=(226,164,108));im[:]=np.array(I);M.blob(im,x,y-114,25,23,WD[2:],ol)
QD=[(56,352),(238,350),(264,452),(28,456)]
def desk(t,fall=1.,stamped=True,o=1.,wo=0.,sm=0.,blow=0.,g=(0,0),dy=0,sl=0.,st=None):
    """fall 0..1 the sheet lands; sl slides the sheet away to the right"""
    im=CLI.copy();her(im,o,wo,sm,blow,g,0,dy);s=im[DY-7:DY+1];s[:]=(s*.55).astype(np.uint8);im[DY:]=WOOD[DY:];im[DY:DY+2]=(255,214,166);im[DY+2:DY+4]=(120,66,40);im[DY-1]=(18,8,10)
    k=1-fall;cx,cy=146,402;q=[((x-cx)*(1+.55*k)+cx-30*k+sl*330,(y-cy)*(1+.75*k)+cy-95*k+sl*20) for x,y in QD]
    if k>0:q[1]=(q[1][0],q[1][1]-46*k);q[3]=(q[3][0],q[3][1]+30*k)
    b,m=warp(im,SH1 if stamped else SH0,q);d=int(5+40*k);sh=np.roll(np.roll(m,d,0),int(d*.8),1)&~m;sh[:DY]=False;im[sh]=(im[sh]*.42).astype(np.uint8);o_=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o_]=(24,14,18);im[m]=b[m]
    if st is not None:stamper(im,148,int(st))
    return im
def hook(t):
    f=ss(t,-.09,.13)**1.6;hit=t-.36;st=None
    if .16<t<.36:st=lp(150,428,ss(t,.16,.36)**1.5)
    elif .36<=t<.47:st=428
    elif t<.74 and t>=.47:st=lp(428,60,ss(t,.47,.74)**1.4)
    w=ss(t,.36,.55);o=1.0+.28*w*(1-.35*ss(t,1.2,2.));gy=lp(-.24,-.02,ss(t,.95,1.15));dy=-3*math.exp(-max(0,t-.4)*7)*(t>.4)+.8*math.sin(t*2.6)
    im=desk(t,f,t>=.36,blink(t+.3,o) if t>1. else o,w,0,0,(0,gy),dy,0,st)
    for t0,n in((.13,12),(.36,20)):       # dust kicked up by the slam
        q=t-t0;r=np.random.default_rng(n)
        if 0<q<.5:
            for i in range(n*2):
                a=r.uniform(-1,1);x=148+a*(100+170*q*r.uniform(.4,1)),;x=x[0];y=(456 if i%2 else 352)-90*q*r.uniform(.2,1)+160*q*q
                if q<r.uniform(.2,.5):cv2.circle(im,(int(x),int(y)),1 if i%3 else 2,(238,214,180),-1)
    a=shake(t-.13,5);b=shake(t-.36,11);return im,a[0]+b[0],a[1]+b[1]
# ------------------------------------------------ the glass room
RID=np.nonzero(POS)[0];_g=np.random.default_rng(5);_red=[7,21,34,40,57,66,79,92,101];_amb=[i for i in RID if not ILL[i]];_g.shuffle(_amb);_il=[i for i in RID if ILL[i]]
RM=[]                                    # 108 slots: person index
for k in range(108):RM.append(_il.pop() if k in _red else _amb.pop())
RILL=np.array([ILL[i] for i in RM]);assert len(RM)==108 and RILL.sum()==9 and not _amb and not _il
RX=np.array([20.5+(k%12)*20.+(10 if (k//12)%2 else 0)+_g.uniform(-2,2) for k in range(108)]);RY=np.array([147+(k//12)*24.3+_g.uniform(-2.2,2.2) for k in range(108)])
FLR=hx('101a34 182848 223a60 30527c 46709a 6a96b8 9cc4d8')
@functools.lru_cache(24)
def _room(cx,cy,z,lit):
    v=ground(cx,cy,z,.62,SLT,(150,150,170));p=lambda x,y:(int(round((x-cx)*z+VW/2)),int(round((y-cy)*z+VH/2)));WX=(_SX-VW/2)/z+cx;WY=(_SY-VH/2)/z+cy
    x0,x1,yb,yf,yt=10,260,122,354,74;k=(WX>x0)&(WX<x1)&(WY>yb)&(WY<yf);e=1/z;fx,fy=(WX-x0)%25,(WY-yb)%19.33
    w=.52+.05*(((WX-x0)//25+(WY-yb)//19.33)%2)-.14*(WX-60)/250-.18*(WY-yb)/260+.03*_n2[_SY.astype(int)%256,_SX.astype(int)%256]-.13*((fx<e*1.3)|(fy<e*1.3));w+=.10*(np.abs(((WX+WY*.6)%120)-40)<13);f=ramp2(np.clip(w*lit,0,.99),FLR);v[k]=f[k]
    k=(WX>x0)&(WX<x1)&(WY>yt)&(WY<=yb);s=.38+.30*(yb-WY)/(yb-yt)+.16*(np.abs(((WX+WY*.9)%74)-30)<9)-.12*(np.abs(((WX+WY*.9)%74)-44)<3);f=ramp2(np.clip(s*lit,0,.99),hx('12283e 1c4058 2c5e76 468496 70aeb6 a6dcd8'));v[k]=f[k]
    q=max(1,int(1.6*z));ol=(8,10,22)
    def bar(a,b,c,d):
        (ax,ay),(bx,by)=p(a,b),p(c,d);cv2.rectangle(v,(ax-1,ay-1),(bx+1,by+1),ol,-1);cv2.rectangle(v,(ax,ay),(bx,by),(150,170,190),-1);cv2.rectangle(v,(ax,ay),(bx,ay+max(0,q-1)),(230,242,248),-1)
    for x in(10,60,210,257):bar(x,yt,x+3,yb)
    bar(8,yt-4,262,yt);bar(8,yb-2,110,yb+1);bar(160,yb-2,262,yb+1);bar(106,yt,110,yb+1);bar(160,yt,164,yb+1)
    (ax,ay),(bx,by)=p(111,yt+1),p(159,yb+2);cv2.rectangle(v,(ax,ay),(bx,by),(6,10,24),-1)
    for i in range(6):cv2.line(v,(ax,by-i*max(1,int(2*z))),(bx,by-i*max(1,int(2*z))),(18+4*(5-i),30+7*(5-i),52+10*(5-i)),max(1,int(1.5*z)))
    bar(7,yt,10,yf);bar(260,yt,263,yf);return v
ramp2=lambda v,p:p[np.clip(np.floor(v*len(p)+_BT*.9),0,len(p)-1).astype(int)].astype(np.uint8)
def front(v,p,z):
    """front glass pane"""
    (ax,ay),(bx,by)=p(8,330),p(262,356);
    if ay<VH and by>0:
        q=v[max(0,ay):by,max(0,ax):bx];k=BTs[max(0,ay):by,max(0,ax):bx]<.22;q[k]=np.clip(q[k]*.5+np.array([150,220,230])*.5,0,255).astype(np.uint8)
        for y,c in((ay,(214,240,246)),(by,(150,170,190))):cv2.rectangle(v,(ax-1,y-1),(bx+1,y+3),(8,10,22),-1);cv2.rectangle(v,(ax,y),(bx,y+1),c,-1)
def roomv(t,cam,tint=None,fl=None,enter=None,glow=None,lit=1.,ring=None):
    cx,cy,z=cam;cx,cy,z=round(cx*4)/4,round(cy*4)/4,round(z*50)/50;v=_room(cx,cy,z,round(lit,1)).copy();p=lambda x,y:(int(round((x-cx)*z+VW/2)),int(round((y-cy)*z+VH/2)));h=int(round(23*z));L=[]
    for k in range(108):
        x,y,ph=RX[k],RY[k],int((t*.9+PPH[k])%2.2>1.5);i=RM[k]
        if enter is not None:
            u=(t-enter-ORD[k]*.0178)/.42
            if u<0:continue
            if u<1:a=min(1,u/.30);b=cl((u-.18)/.82);x,y=lp(135+4*math.sin(k),x,b*b*(3-2*b)),lp(112,y,cl(u));ph=2+int(t*14+k)%4
        L.append((y,k,x,ph,i))
    L.sort()
    for y,k,x,ph,i in L:
        X,Y=p(x,y)
        if glow is not None and glow[k]:halo(v,X,Y,h*(1.0+.12*math.sin(t*7+k)),(255,60,70),.62)
    for y,k,x,ph,i in L:
        X,Y=p(x,y)
        if -30<X<VW+30 and -10<Y<VH+h:shadow(v,X,Y,h)
    for y,k,x,ph,i in L:
        X,Y=p(x,y);s=person(int(PL_[i]),h,ph,tint[k] if tint else '')
        paste(v,s,X,Y)
        if fl and fl[k]:flagat(v,X,Y,h,fl[k],.82)
    front(v,p,z)
    if ring is not None:
        X,Y=p(RX[ring],RY[ring]);R=int(h*.72);y0=Y-int(h*.5);cv2.circle(v,(X,y0),R,(10,8,20),4);cv2.circle(v,(X,y0),R,(255,255,255),2)
        z_=np.array([(X-6,y0-R-13),(X+6,y0-R-13),(X,y0-R-3)],np.int32);cv2.fillPoly(v,[z_],(255,255,255));cv2.polylines(v,[z_],True,(10,8,20),1)
    return v,p
ORD=np.zeros(108,int)                    # front rows fill first
for n,k in enumerate(sorted(range(108),key=lambda k:(-(k//12),abs(k%12-5.5)))):ORD[k]=n
RT=['r' if q else 'a' for q in RILL];RF=['r' if q else 'a' for q in RILL];RW=['w']*108
# ------------------------------------------------ plaza states
WAVE=np.hypot(PX-135,(PY-220)*1.0);WAVE/=WAVE.max();ILI=np.nonzero(ILL)[0];ILO={i:n for n,i in enumerate(np.random.default_rng(3).permutation(ILI))}
WIDE=(135,242,1.)
YS0,YS1=62,372
def scan1(t):return lp(YS0,YS1,cl((t-C['now']-.35)/(C['miss']-C['now']-.55)))
def scan2(t):return lp(YS0,YS1,cl((t-C['n99']-.05)/(C['noth']-C['n99']-.05)))
# the line of ten
TENX=[28,81,134,187,240];TENL=[0,2,1,9,6,8,5,3,4,11];BADT=7
def tenscene(t):
    a,b=C['one'],C['n99'];cam=(148+4*(t-a),236,4.);v=ground(*cam,1.05);ys=lp(120,372,cl((t-a-.2)/(C['mist']-a-.05)));S=[]
    p=lambda x,y:(int(x),int(y));gt=lambda:gantry(v,t,lambda x,y:(6 if x<100 else 264,int(ys)),ys,3.1,(90,226,240));dn=False
    for r in range(2):
        for i in range(5):
            k=r*5+i;x,y=TENX[i],(218 if r==0 else 334);hit=ys>y+4;bad=k==BADT and hit;S.append((y,k,x,hit,bad))
    for y,k,x,hit,bad in S:
        if bad:halo(v,x,y,82+4*math.sin(t*8),(255,190,60),.6)
        shadow(v,x,y,84)
    for y,k,x,hit,bad in S:
        if not dn and y>ys:gt();dn=True
        paste(v,person(TENL[k],84,int((t*1.1+k*.7)%2.2>1.5),'a' if bad else '',1 if bad else 0),x,y)
    if not dn and ys<370:gt()
    for y,k,x,hit,bad in S:
        if bad:flagat(v,x,y,84,'a',.95*(1+.35*math.exp(-9*max(0,t-C['mist']))))
        elif hit:                # a quiet green light: correctly negative
            q=v[y+4:y+11,x-9:x+10];q[:]=(8,20,24);q[2:5,2:-2]=(70,230,160)
    return v
# the next, finer door
GO=np.random.default_rng(8);GRED={4,17,29,41};GAMB={35}
def gatescene(t):
    a=C['next'];cam=(135,236,2.6);v=ground(*cam,.95);ax,ay,aw,ah=135,262,74,92;T=(t-a)*17+16;h=40;S=[]
    halo(v,ax,ay+66,96,(150,110,255),.5)
    for n in range(118):
        u=(T-n)/2                       # arrives at the door at u=0
        r=np.random.default_rng(n+50);k=RM[(n*7)%108];red=n in GRED;keep=red or n in GAMB;lk=int(PL_[k])
        if u<0:
            q=min(1,-u/17);x=ax+(r.uniform(-1,1))*(8+122*min(1,-u/6));y=ay-8-17*(-u)**.80-r.uniform(0,6)
            if y<10:continue
            S.append((y,x,lk,'','w',2+int(t*9+n)%4,0))
        elif keep:
            y=ay+min(1,u/6.)*98;x=ax+((n*37)%50-25)*min(1,u/6);S.append((y,x,lk,'r' if red else 'a','r' if red else 'a',2+int(t*9+n)%4 if u<6 else 0,1))
        else:
            sd=-1 if n%2 else 1;q=u/5.;x=ax+sd*(8+175*q**1.1);y=ay+12+34*min(1,q*1.6)
            if abs(x-ax)<170:S.append((y,x,lk,'g','',2+int(t*9+n)%4,0))
    S.sort(key=lambda s:s[0]);dn=False
    def arch():
        x0,x1,y0=ax-aw//2,ax+aw//2,ay-ah;q=v[y0:ay,x0:x1];yy,xx=np.mgrid[y0:ay,x0:x1];g=((xx+yy+int(t*40))%7<1)|((xx-yy-int(t*40))%7<1);b=BTs[y0:ay,x0:x1]<.30;q[b]=np.clip(q[b]*.5+np.array([130,90,240])*.5,0,255).astype(np.uint8);q[g]=(206,180,255)
        for x in(x0,x1):cv2.rectangle(v,(x-9,y0-8),(x+9,ay+4),(12,8,24),-1);cv2.rectangle(v,(x-8,y0-7),(x+8,ay+3),(96,84,150),-1);cv2.rectangle(v,(x-8,y0-7),(x-5,ay+3),(190,180,236),-1);[cv2.rectangle(v,(x-2,y),(x+2,y+5),(214,190,255) if (y//14+int(t*8))%2 else (110,80,200),-1) for y in range(y0+8,ay-6,14)]
        cv2.rectangle(v,(x0-13,y0-32),(x1+13,y0-6),(12,8,24),-1);cv2.rectangle(v,(x0-12,y0-31),(x1+12,y0-7),(120,106,184),-1);cv2.rectangle(v,(x0-12,y0-31),(x1+12,y0-29),(220,210,250),-1);txt(v,(ax,y0-18),'TEST 2',VT(32),(255,255,255),'mm')
    for y,x,*_ in S:shadow(v,int(x),int(y),h)
    for y,x,lk,ti,f,ph,gl in S:
        if not dn and y>ay:arch();dn=True
        if gl:halo(v,int(x),int(y),44,(255,60,70) if ti=='r' else (255,190,60),.5)
        paste(v,person(lk,h,ph,ti),int(x),int(y))
        if f:flagat(v,int(x),int(y),h,f,.8)
    if not dn:arch()
    return v
# the sheet from above
def capsule(im,x,y,rot,sc):
    c,s=math.cos(rot),math.sin(rot);m=int(32*sc);x0,y0=int(x)-m,int(y)-m;q=im[max(0,y0):y0+2*m,max(0,x0):x0+2*m]
    if not q.size:return
    yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]];xx=xx+max(0,x0)-x;yy=yy+max(0,y0)-y;U=xx*c+yy*s;V=-xx*s+yy*c;R=14*sc;L=26*sc;d=np.hypot(np.clip(np.abs(U)-(L-R),0,None),V)/R;bb=np.tile(B8,(q.shape[0]//8+1,q.shape[1]//8+1))[:q.shape[0],:q.shape[1]];q[(d<1+2/R)]=(14,12,30);v=np.clip(.58-.42*V/R*np.sign(c),0,.99)
    for sg,p in((-1,hx('4a1a08 8a3a10 cc6a1e f09a3c ffc880 fff0d8')),(1,hx('6a7890 9cacc0 ccd8e4 ecf4f8 ffffff ffffff'))):k=(d<1)&(U*sg>=0);q[k]=p[np.clip(np.floor(v*6+bb*.6),0,5).astype(int)][k]
    q[(d<1)&(np.abs(U)<1)]=(60,30,30)
def topsheet(t,pen=0.,pills=None):
    im=WOOD.copy();s=BIG1;q=[(34,108),(262,100),(270,404),(42,412)];b,m=warp(im,s,q);sh=np.roll(np.roll(m,8,0),7,1)&~m;im[sh]=(im[sh]*.4).astype(np.uint8);im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=(24,14,18);im[m]=b[m]
    if pen>0:
        P=np.concatenate([bez([(118,322),(116,286),(176,280),(172,318)],16),bez([(172,318),(170,342),(146,340),(146,362)],12)]);n=max(2,int(len(P)*min(1,pen/.85)));q=[np.round(P[:n]).astype(np.int32)];cv2.polylines(im,q,False,(20,40,120),9);cv2.polylines(im,q,False,(50,96,214),6)
        if pen>.92:cv2.circle(im,(146,378),6,(20,40,120),-1);cv2.circle(im,(146,378),4,(50,96,214),-1)
        tip=P[n-1] if pen<.9 else (146,378)
        if pen<1.02:
            x,y=int(tip[0]),int(tip[1]);R=[np.array([(x,y),(x+10,y-16),(x+92,y-104),(x+106,y-90),(x+18,y-8)],np.int32)];cv2.fillPoly(im,R,(40,72,150));cv2.polylines(im,R,True,(12,14,34),2);cv2.line(im,(x+14,y-17),(x+93,y-101),(150,190,250),3);cv2.fillPoly(im,[np.array([(x,y),(x+10,y-16),(x+18,y-8)],np.int32)],(220,226,236))
    if pills is not None:
        for i,(x,y,r) in enumerate(((112,300,.5),(186,330,-.55),(150,376,.12))):
            u=pills-i*.09
            if u>0:
                k=1-ss(u,0,.16);yy=y-240*k*k-(0 if k else 5*math.exp(-9*(u-.16))*abs(math.sin(u*30)))
                capsule(im,x,yy,r+3*k,1.25)
    return im
# ------------------------------------------------ the film
def frame(t):
    c=C
    if t<c['take'] or t>=LOOP:
        T=0. if t>=LOOP else t;im,dx,dy=hook(T);k=keys(T,[(0,(148,266,1.12)),(.5,(148,264,1.12)),(c['good'],(148,264,1.12)),(c['why'],(148,263,1.13)),(c['take']-.3,(148,262,1.15)),(c['take'],(146,226,1.34))]);v,p=view(im,k[0]+dx,k[1]+dy,k[2])
        if t<LOOP:LB(v,t,.10,c['good']-.04,'HER TEST IS','POSITIVE',None,RED,30);LB(v,t,c['good'],c['why']-.04,'AND IT IS','A GOOD TEST',None,GRN,30);LB(v,t,c['why'],c['take']-.05,'SO WHY IS SHE','PROBABLY HEALTHY?',None,BLU,30)
    elif t<c['now']:           # a thousand people, ten ill
        st=blank();a=c['ten']
        for i in ILI:
            n=ILO[i];q=t-a-n*.085
            if q>0:st[0][i]='r';st[3][i]=1
        n=sum(1 for i in ILI if st[0][i]);cam=keys(t,[(c['take'],(139,236,7.)),(c['take']+.22,(139,236,6.6)),(a-.22,WIDE),(c['rare']-.05,WIDE),(c['rare']+.75,(PX[ILI[5]],PY[ILI[5]]-3,4.6)),(c['now'],(PX[ILI[5]],PY[ILI[5]]-3,5.))]);v,p=plaza(t,cam,st)
        q=cl((t-c['take']-.1)/(a-.35-c['take']));m=int(1000*q**2.2) if q<1 else 1000
        hud(v,t,c['take']+.1,f'{m}','PEOPLE',WHT);hud(v,t,a,f'{n}','ILL',RD,138)
        LB(v,t,c['take']+.05,a-.05,'TAKE','1000 PEOPLE',None,BLU);LB(v,t,a,c['rare']-.04,'ONLY 10','ARE ILL',None,RED);LB(v,t,c['rare'],c['now']-.05,'A RARE DISEASE','',None,RED)
    elif t<c['look']:          # test them all
        st=blank();ys=scan1(t);mm=t>c['miss']-.25;fz=0
        for i in range(1000):
            ps=PY[i]<ys-2
            if ILL[i]:
                st[0][i]='r';st[3][i]=1
                if ps and FOUND[i]:st[1][i]='r';st[2][i]=1+.9*math.exp(-(ys-PY[i])/9);fz+=1
            elif ps and BTs[i%64//8,i%8]<cl((ys-PY[i])/26):st[0][i]='d'
        cam=keys(t,[(c['now'],(135,232,1.12)),(c['now']+.4,WIDE),(c['miss']-.1,WIDE),(c['miss']+.38,(PX[MISS],PY[MISS]+2,4.6)),(c['look'],(PX[MISS],PY[MISS]+2,4.9))]);v,p=plaza(t,cam,st,1.-.2*ss(t,c['acc'],c['finds']),ys if ys<YS1-1 else None)
        hud(v,t,c['now'],'90%','ACCURATE',CYN);hud(v,t,c['now']+.3,f'{fz}/10','FOUND',RD,138)
        LB(v,t,c['now']+.03,c['acc']-.04,'NOW TEST','EVERYONE',None,CYN);LB(v,t,c['acc'],c['finds']-.04,'THE TEST IS','90% ACCURATE',None,CYN);LB(v,t,c['finds'],c['miss']-.04,'IT FINDS','9 OF THE 10',None,RED);x,y=p(PX[MISS],PY[MISS]-3);LB(v,t,c['miss']+.12,c['look']-.04,'ONE IS MISSED','',(x,y),RED)
        if t>c['miss']+.2:R=int(44+3*math.sin(t*9));yy=p(0,PY[MISS]-5)[1];cv2.circle(v,(x,yy),R,(12,8,20),4);cv2.circle(v,(x,yy),R,(255,240,230),2)
    elif t<c['one']:           # the healthy ones
        st=blank();a=c['look'];w=ss(t,a+.15,c['n990']+.35)*1.08
        for i in range(1000):
            if ILL[i]:st[0][i]='d'
            elif WAVE[i]>w:st[0][i]='d'
        n=int((~ILL&(WAVE<=w)).sum());b=c['hlt'];cam=keys(t,[(a,(135,244,1.25)),(a+.5,WIDE),(b-.02,WIDE),(b+.02,WIDE)]) if t<b else keys(t,[(b,(76,150,4.4)),(c['one'],(104,176,4.1))]);v,p=plaza(t,cam,st)
        hud(v,t,a+.1,f'{n}','HEALTHY',GR);LB(v,t,a+.05,b-.04,'NOW LOOK AT','THE OTHER 990',None,GRN);LB(v,t,b,c['one']-.04,'THEY ARE HEALTHY','',None,GRN)
    elif t<c['n99']:           # one in ten
        v=tenscene(t);hud(v,t,c['one'],'1 IN 10','WRONG',AM,118,27,138);LB(v,t,c['one']+.05,c['n99']-.04,'1 OUT OF 10:','THE TEST IS WRONG',None,AMB)
    elif t<c['room']:          # ninety nine false alarms
        st=blank();ys=scan2(t);n=0
        for i in range(1000):
            if ILL[i]:st[0][i]='d'
            elif FALSE[i] and PY[i]<ys-2:st[0][i]='a';st[1][i]='a';st[2][i]=1+.9*math.exp(-(ys-PY[i])/9);n+=1
        b,e=c['noth'],c['pos'];J=[i for i in np.nonzero(FALSE)[0] if 80<PX[i]<190];j1,j2=J[13],J[36]
        if t>b-.1:st[3][j1]=st[3][j2]=2
        cam=keys(t,[(c['n99'],(135,238,1.06)),(c['n99']+.3,WIDE),(b-.1,WIDE),(b+.42,(PX[j1],PY[j1]-2,5.)),(e-.05,(PX[j1]+1,PY[j1]-2,5.2)),(e+.45,(PX[j2],PY[j2]-2,4.4)),(c['room'],(PX[j2]+2,PY[j2]-2,4.2))]);v,p=plaza(t,cam,st,1.,ys if ys<YS1-1 else None)
        hud(v,t,c['n99'],f'{n}','FALSE ALARMS',AM,138);LB(v,t,c['n99']+.04,b-.04,'99 PEOPLE:','FALSE ALARM',None,AMB);LB(v,t,b,e-.04,'NOTHING WRONG','WITH THEM',None,GRN);LB(v,t,e,c['room']-.05,'STILL POSITIVE','',None,AMB)
    elif t<c['sure']:          # everyone with a positive, in one room
        a=c['room'];o=c['only'];rv=lambda k:t-o-.12-(k%12)*.018-(k//12)*.03;on=[rv(k)>0 for k in range(108)];n=int(sum(1 for k in range(108) if t-a-.05-ORD[k]*.0178>.12))
        v,p=roomv(t,keys(t,[(a,(135,176,1.5)),(a+.7,(135,206,1.18)),(c['n108']-.1,(135,226,1.)),(o,(135,226,1.)),(c['sure'],(135,230,1.08))]),[RT[k] if on[k] else '' for k in range(108)],[RF[k] if on[k] else 'w' for k in range(108)],a+.05,[on[k] and RILL[k] for k in range(108)])
        hud(v,t,a+.05,f'{n}','POSITIVE',WHT,k=c['n108']);
        if t>o:hud(v,t,o,f'{sum(1 for k in range(108) if on[k] and RILL[k])}','ILL',RD,138)
        LB(v,t,a+.05,c['n108']-.04,'ALL POSITIVES','IN ONE ROOM',None,BLU);LB(v,t,c['n108'],o-.04,'108 PEOPLE','',None,BLU);LB(v,t,o,c['sure']-.05,'ONLY 9','ARE ILL',None,RED)
    elif t<c['worse']:         # her chance
        a=c['sure'];e=c['eight'];q=int((t-a)*7);r=np.random.default_rng(31).permutation([k for k in range(108) if 8<k<99])[q%40];val=90 if t<c['isnt']+.35 else lp(90,8,ss(t,c['isnt']+.35,e+.15));v,p=roomv(t,(135,226,1.),RT,RF,None,list(RILL),.8,int(r));chance(v,t,a,val)
        u=t-a-.10
        if t<e-.08:z=card(v,u,'90% SURE',"SHE'S ILL?",176);cross(v,t-c['isnt'],*z)
        LB(v,t,e,c['worse']-.04,'HER CHANCE','IS 8%',None,GRN)
        if 0<=t-e-.12<.10:edge(v,GR)
    elif t<c['just']:          # same test
        a=c['worse'];st=blank();ys=218+5*(t-a);cam=keys(t,[(a,(150,206,5.4)),(c['just'],(140,208,4.6))]);v,p=plaza(t,cam,st,1.05,ys);hud(v,t,a,'90%','ACCURATE',CYN);LB(v,t,a+.03,c['just']-.03,'THE TEST','DID NOT GET WORSE',None,CYN)
    elif t<c['rarer']:         # rare
        a=c['just'];st=blank();g=ILI[4]
        for i in range(1000):st[0][i]='r' if ILL[i] else 'd';st[3][i]=int(ILL[i])
        v,p=plaza(t,keys(t,[(a,(PX[g],PY[g]-3,4.6)),(a+.35,(PX[g],PY[g]-3,4.2)),(a+1.15,WIDE),(c['rarer'],WIDE)]),st);hud(v,t,a,'10','ILL',RD,138);hud(v,t,a,'1000','PEOPLE',WHT);LB(v,t,a+.03,c['rarer']-.04,'THE DISEASE','IS JUST RARE',None,RED)
    elif t<c['so2']:           # the rarer, the more false alarms
        a=c['rarer'];k=ss(t,a+.25,c['so2']-.45);th=lp(.56,.035,k);sl_=[SLO[j]<th for j in range(108)];v,p=roomv(t,(135,226+3*k,1.+.03*k),['r' if s else 'a' for s in sl_],['r' if s else 'a' for s in sl_],None,None);slider(v,t,a,k);LB(v,t,a+.03,c['so2']-.04,'THE RARER IT IS','MORE FALSE ALARMS',None,AMB)
    elif t<c['next']:          # not an answer
        a=c['so2'];im=topsheet(t,cl((t-c['ans']+.45)/.75)*1.05);v,p=view(im,*keys(t,[(a,(150,236,1.45)),(a+.7,(152,250,1.22)),(c['next'],(152,262,1.16))]));LB(v,t,a+.03,c['next']-.04,'POSITIVE IS NOT','AN ANSWER',None,BLU,30)
    elif t<c['never']:
        a=c['next'];v=gatescene(t);LB(v,t,a+.03,c['never']-.04,'IT MEANS: DO','THE NEXT TEST',None,(130,90,220))
    elif t<c['she']:           # no treatment on the first one
        a=c['never'];im=topsheet(t,1.1,t-a-.05);dx,dy=shake(t-a-.62,7);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(152,262,1.16)),(c['she'],(152,284,1.24))]),(dx,dy,0))]);cross(v,t-a-.55,56,208,162,124);LB(v,t,a+.03,c['she']-.04,'NEVER TREAT','ON THE FIRST ONE',None,RED,30)
    elif t<c['p108']:          # she is in there
        a=c['she'];v,p=roomv(t,(118+7*(t-a),196,1.7),None,RW,None,None,.7);v[:]=(v*.62).astype(np.uint8);k=BTs<.16;v[k]=np.clip(v[k]+np.array([30,54,70]),0,255).astype(np.uint8);her(v,blink(t-a+.3,1.08),1.,0,0,(lp(-.22,.22,ss(t,a+.25,a+.75)),0),-15+int(3*(t-a)),18);LB(v,t,a+.03,c['p108']-.04,'SHE IS STANDING','IN THAT ROOM',None,BLU)
    elif t<c['breathe']:
        a=c['p108'];b=c['ill9'];on=[t-b-(k%12)*.018-(k//12)*.02>0 for k in range(108)];q=int((t-a)*6)
        v,p=roomv(t,keys(t,[(a,(130,190,1.7)),(a+.8,(135,226,1.)),(c['breathe'],(135,226,1.))]),[RT[k] if on[k] else '' for k in range(108)],[RF[k] if on[k] else 'w' for k in range(108)],None,[on[k] and RILL[k] for k in range(108)],1.)
        hud(v,t,a+.02,'108','POSITIVE',WHT);hud(v,t,b,'9','ILL',RD,138);LB(v,t,a+.03,b-.04,'108 PEOPLE','',None,BLU);LB(v,t,b,c['breathe']-.04,'9 OF THEM ILL','',None,RED)
    else:                      # breathe
        a=c['breathe'];e=LOOP;i=ss(t,a,a+.42);o_=ss(t,a+.45,a+1.1);cl_=ss(t,a+.06,a+.26)*(1-ss(t,a+1.0,a+1.2));dy=-6*i*(1-o_)+1.5*o_;sl=ss(t,e-.28,e-.02)
        im=desk(t,1.,True,lp(.95,.0,cl_),lp(.9,.3,ss(t,a+.3,a+.9)),.5*ss(t,a+1.0,a+1.25),math.sin(math.pi*cl((t-a-.40)/.6)) if t<a+1.0 else 0,(0,0),dy,sl)
        k=keys(t,[(a,(146,214,1.42)),(a+.55,(147,226,1.36)),(a+1.35,(146,222,1.34)),(e-.05,(148,266,1.12))]);v,p=view(im,*k);LB(v,t,a+.03,e-.22,'BREATHE','',None,GRN,30)
        chance(v,t,99,8)
    return cuts(v,t,c,['take','now','look','hlt','one','n99','room','sure','worse','just','rarer','so2','next','never','she','p108','breathe'])
SLO=np.random.default_rng(12).permutation(108)/108.
if __name__=='__main__':main('falsealarm',frame,DUR,sys.argv)
