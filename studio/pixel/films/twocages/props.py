"""brothers, their room, the reports, x-ray, sputum pot, microscope field, chips"""
from world import *
import world as WD
from face import Man
AD='/home/claude/px/vid/twocages/a/';ld=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
SA_,SB_,SBC=ld('A'),ld('B'),ld('Bc');AH,BH=Man(ld('Ahalf')[0]),Man(ld('Bhalf')[0]);AL,BL=Man(ld('Abig')[0]),Man(ld('Bbig')[0]);LO,PI,PIA=ld('loose'),ld('pill'),ld('pillA');GL,GS=ld('glass'),ld('glassS');MPI,MPA=[Man(d) for d in PI],[Man(d) for d in PIA]
TEAL_=(40,190,180);ORG=(246,136,44)
def paste(im,d,x,y,sc=1.,tint=None,a=None):
    """sprite dict, centre at x,y, dark outline"""
    q=a if a is not None else d['im'];m=d['m'];put(im,q*0+np.array([12,8,20],np.uint8),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,x,y,sc);return put(im,q,m,x,y,sc,tint=tint)
# ---------------- the room: two walls, one counter
WT=hx('06181e 0c2a32 123e48 1a5660 28727a 409298 6cb4b4 a4d6d0');WO=hx('1e0c0c 361614 54241a 763620 9a4e2a bc6c3a d8945a f0c08a');WOOD=hx('160a0c 2e1614 4c281c 6e3e28 925836 b67a4c d6a26e f0ccA0'.lower())
def _room():
    n=noise(H,W,2,3);n3=noise(H,W,26,4);v=.42+.05*n3+.025*n+.26*np.exp(-((X-70)**2/9000+(Y-120)**2/14000));im=sh(v,WT,RIM);v=.40+.05*n3+.025*n+.24*np.exp(-((X-235)**2/9000+(Y-110)**2/14000));k=X>=150;im[k]=sh(v,WO,RIM)[k]
    pt=((X+Y)%44<1)|((X-Y)%44<1);k=pt&(Y<300);im[k]=(im[k]*.80).astype(np.uint8);k=np.roll(pt,1,1)&~pt&(Y<300);im[k]=np.minimum(255,im[k]*1.10).astype(np.uint8);k=(np.abs((X+Y)%44)<2.4)&(np.abs((X-Y)%44)<2.4);im[k&(X<150)]=(150,220,214);im[k&(X>=150)]=(250,196,130)
    im[:,148:152]=(14,8,18);im[:,150]=(255,226,170)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(12,8,18)
    for x0,sky,hz in((14,(120,206,226),(236,246,226)),(222,(70,34,84),(252,140,76))):   # day window / dusk window
        x1=x0+64;y0,y1=52,164;d.rectangle((x0-5,y0-5,x1+5,y1+5),fill=(226,214,190),outline=ol)
        for y in range(y0,y1):q=(y-y0)/(y1-y0);q=int(q*7)/7;d.line((x0,y,x1,y),fill=tuple(int(lp(a,b,q)) for a,b in zip(sky,hz)))
        r=np.random.default_rng(x0);x=x0
        while x<x1:
            w=int(r.integers(6,13));h=int(r.integers(18,62));c=(88,140,160) if x0<100 else (44,20,56);d.rectangle((x,y1-h,min(x1,x+w),y1),fill=c)
            for yy in range(y1-h+4,y1-2,6):
                for xx in range(x+2,min(x1,x+w)-1,4):
                    if r.random()<.55:d.point((xx,yy),fill=(210,240,244) if x0<100 else (255,214,120))
            x+=w
        d.rectangle((x0+30,y0,x0+33,y1),fill=(226,214,190));d.rectangle((x0-9,y1+5,x1+9,y1+11),fill=(244,234,212),outline=ol)
    im=np.array(I)
    for (x0,s) in((14,1),(222,-1)):                          # light through the window
        k=(Y>170)&(Y<330)&(np.abs(X-(x0+32+s*(Y-170)*.42))<30)&(RIM<.16);im[k]=np.clip(im[k].astype(int)+np.array([44,50,40] if s>0 else [70,36,10]),0,255).astype(np.uint8)
    k=Y>=330;im[k]=(im[k]*.6).astype(np.uint8);return im
ROOM=_room()
def _counter():
    im=np.zeros((H,W,3),np.uint8);g=np.sin(Y*.9+1.4*noise(H,W,3,12)+.3*np.sin(X/23))*.07+.05*noise(H,W,14,14)+.03*noise(H,W,1.,15);v=.60+g-.0011*(Y-326)-.0006*np.abs(X-120);im[:]=sh(v,WOOD,RIM);im[326:328]=(14,6,10);im[328:330]=(250,214,160);return im
CNT=_counter();CY0=326
def room(front=None):return ROOM.copy()
def counter(im,y=CY0):im[y:]=CNT[CY0:CY0+H-y]
# ---------------- the lab report
def report(w=118,h=140,who='A',stamp=1.,q='',yes=0.,t=0.):
    """drawn at final pixels"""
    c=TEAL_ if who=='A' else ORG;im=np.zeros((h,w,3),np.uint8);im[:]=(246,240,224);b=tb(h,w);yy=np.arange(h)[:,None]/h;im[(b<.10+.10*yy)]=(230,220,200);I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((0,0,w-1,h-1),outline=(20,16,26));d.rectangle((1,1,w-2,18),fill=tuple(int(v*.72) for v in c));d.rectangle((1,1,w-2,3),fill=c);d.text((7,6),'TB BLOOD TEST',font=SK,fill=(255,255,255))
    d.rectangle((7,24,39,60),fill=tuple(int(v*.5) for v in c),outline=(20,16,26))
    for i,l in enumerate((56,44,62,34)):d.rectangle((46,27+i*9,46+min(l,w-54),29+i*9),fill=(120,112,122) if i else (50,44,58))
    im=np.array(I);s=(SA_ if who=='A' else SB_)[0];f=cv2.resize(s['im'][8:100,48:134],(31,33),interpolation=cv2.INTER_AREA) if 0 else s['im'][12:12+99:3,72:72+93:3];m=s['m'][12:12+99:3,72:72+93:3];p=im[26:26+m.shape[0],8:8+m.shape[1]];p[m]=f[m]
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1'
    if q:
        for i,s_ in enumerate(q.split('|')):d.text((8,64+i*22),s_,font=VT(32),fill=(26,22,34))
    if stamp>0:
        y=h-46;col=(206,24,44);k=1+(1-stamp)*.5
        d.rectangle((5,y,w-6,y+34),fill=(255,232,226),outline=col);d.rectangle((6,y+1,w-7,y+33),outline=col);f=VT(32);tw=int(d.textlength('POSITIVE',font=f));d.text(((w-tw)//2,y+3),'POSITIVE',font=f,fill=col)
    if yes>0:
        y=h-46;col=(20,140,90);d.rectangle((14,y-2,w-15,y+36),fill=(222,250,226),outline=col);d.rectangle((15,y-1,w-16,y+35),outline=col);d.rectangle((16,y,w-17,y+34),outline=col);f=VT(48);tw=int(d.textlength('YES',font=f));d.text(((w-tw)//2,y-5),'YES',font=f,fill=col)
    return np.array(I)
def lay(v,r,x,y,rot=0.,sc=1.):
    """paper on the counter, screen pixels, centre x,y"""
    h,w=r.shape[:2];A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;hh,ww=v.shape[:2];a=cv2.warpAffine(r,A,(ww,hh),flags=0);m=cv2.warpAffine(np.ones((h,w),np.uint8),A,(ww,hh),flags=0)>0;o=max(3,int(4*sc));s=np.roll(m,(o,o),(0,1))&~m;v[s]=(v[s]*.45).astype(np.uint8);v[m]=a[m]
REP={(w,s):report(who=w,stamp=s) for w in'AB' for s in(0,1)}
def puff(v,x,y,q,w=60):
    if not 0<=q<.35:return
    r=np.random.default_rng(int(x))
    for i in range(22):
        a=r.uniform(0,6.3);R=w*(.8+1.1*q/.35)*r.uniform(.8,1.2);cv2.circle(v,(int(x+math.cos(a)*R),int(y+math.sin(a)*R*1.15)),int(3.5*(1-q/.35))+1,(238,226,204),-1)
# ---------------- top chips: a cage that keeps or loses its bars
def _icon(s,who):
    f=s['im'][6:6+84:3,75:75+84:3].copy();m=s['m'][6:6+84:3,75:75+84:3];o=np.zeros_like(f);o[:]=tuple(int(v*.42) for v in(TEAL_ if who=='A' else ORG));o[m]=f[m];return o
ICO={'A':_icon(SA_[0],'A'),'B':_icon(SB_[0],'B')}
def cagechip(v,t,who,full,drop=0.,y=24,al=1.):
    """full 0..1 bars standing"""
    x=8 if who=='A' else 138;w,h=124,40;y=int(lp(-60,y,al))
    if y<-45:return
    c=TEAL_ if who=='A' else ORG;bad=full<.5;y0=max(0,y);v[y0+3:y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(8,8,14)
    if y<0:return
    v[y:y+h,x:x+w]=(12,24,32);v[y:y+2,x:x+w]=c;v[y+7:y+35,x+5:x+33]=ICO[who];cv2.rectangle(v,(x+4,y+6),(x+33,y+35),c,1);txt(v,(x+40,y+6),'CAGE '+('OPEN' if bad else 'CLOSED'),SK,(255,120,110) if bad and int(t*6)%2 else (190,226,224));gx=x+40;v[y+16:y+18,gx:gx+78]=(150,170,180);v[y+33:y+35,gx:gx+78]=(150,170,180);v[y+18:y+33,gx:gx+78]=(30,14,26) if bad else (18,40,46)
    for i in range(3):
        k=(math.sin(t*3+i*2));rx=gx+16+i*23+int(3*k);ry=y+25+int(2*math.cos(t*2+i))
        if bad and i==2:rx+=int(4+6*((t*.8)%1))
        cv2.line(v,(rx-4,ry+(-2,2,1)[i]),(rx+4,ry-(-2,2,1)[i]),(255,80,126),2)
    for i in range(9):
        q=cl(full*9-i);bx=gx+3+i*9
        if q>=1:cv2.line(v,(bx,y+18),(bx,y+32),(10,10,18),4);v[y+18:y+33,bx-1:bx+2]=(110,230,214) if not bad else (255,176,90);v[y+18:y+33,bx-1]=(230,255,250) if not bad else (255,226,180)
        elif q>0:cv2.line(v,(bx,y+18),(bx+int(8*(1-q)),y+32),(255,120,90),2)
def split(L,R_,t,bright=0):
    """left and right pictures (canvas) as one screen"""
    v=np.concatenate([L[20:500,83:218],R_[20:500,83:218]],1);x=135+np.round(1.5*np.sin(np.arange(VH)/9.)+1.*np.sin(np.arange(VH)/3.7+1)).astype(int)
    for y in range(VH):v[y,x[y]-3:x[y]+4]=(12,6,16);v[y,x[y]-1:x[y]+1]=(255,232,180)
    return v
# ---------------- glass brothers
def _glass(G,who):
    """dark glass man with lungs glowing"""
    s=G['skin'];lum=(s['im']@np.array([.3,.59,.11]))/255.;p=hx('04161c 08303a 0e4c58 1a7078 34a0a0 86dcd4 e0fffa') if who=='A' else hx('1c0a06 3a160a 5e2810 8a421a c0682a f2a65c ffe6c0');h,w=lum.shape;b=tb(h,w);m=s['m'];im=sh((.62*(1-lum)+.10)*.9,p,b);d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);k=d<5;im[k]=sh(.95-.10*d,p,b)[k];im[d<1.5]=p[-1]
    L=G['lung'];k=L['m'];g=L['im'].astype(float);im[k]=np.clip(g*.88+im*.18,0,255).astype(np.uint8)[k];T=G['tree'];k=T['m']&~L['m'];im[k]=T['im'][k];k=T['m']&L['m'];im[k]=(im[k]*.66+T['im'][k]*.34).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(8,6,14);return im,m|e
GG={(w,z):_glass(G,w) for w in'AB' for z,G in(('L',GL),('S',GS))}
def glassman(im,who,z,x,y):a,m=GG[(who,z)];put(im,a,m,x,y)
def gp(z,q):
    vv=(GL if z=='L' else GS)['skin']['view'];return ((q[0]-vv['c'][0])*vv['s']+vv['w']/2,vv['h']/2-(q[1]-vv['c'][1])*vv['s'])
def cav(v,x,y,r,t,spill=0.):
    """a clean hollow with a thick pale wall, in screen pixels"""
    if r<3:return
    R=int(r*1.75);x0,x1,y0,y1=max(0,int(x-R)),min(VW,int(x+R)),max(0,int(y-R)),min(VH,int(y+R))
    if x1-x0<3 or y1-y0<3:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);xx-=x;yy-=y;th=np.arctan2(yy,xx);d=np.hypot(xx,yy*1.08)/r*(1+.07*np.cos(3*th+.6)+.05*np.cos(5*th+2)+.035*np.cos(9*th));T=v[y0:y1,x0:x1];b=tb(*xx.shape);l=-(xx*.5+yy*.8)/r;N=WD._mn[y0:y1,x0:x1]
    k=(d>1.3)&(d<1.7)&(b<.6*(1.7-d)/.4);T[k]=(T[k]*.5+np.array([80,14,20])).clip(0,255).astype(np.uint8);k=(d<1.3)&(d>.92);T[k]=sh(.52-.28*l*np.where(d>1.1,-1,1)+.09*N,CAS,b)[k];T[np.abs(d-1.3)<1.1/r]=(40,8,16);k=d<=.92;T[k]=sh(.30-.34*l+.25*d-.0+.04*N,CAV,b)[k];T[np.abs(d-.92)<.9/r]=(24,6,14)
    for i in range(8):a=i*.8;rr=r*(.35+.35*((i*.37)%1));rods(v,x+math.cos(a)*rr+math.sin(t*3+i),y+math.sin(a)*rr+math.cos(t*2.6+i),i*1.3,'m' if r>34 else 's',i,int(math.sin(t*5+i)>.3),.3)
# ---------------- x-ray
XR=pickle.load(open('/home/claude/px/vid/pe/a/xray.pkl','rb'));XP=hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc')
CXY=(88,184)
def _xb():
    im=XR.copy();g=(im@np.array([.3,.59,.11]))/250.;n=noise(H,W,3.5,91);n2=noise(H,W,1.3,92);d0=np.hypot(X-CXY[0],(Y-CXY[1])*1.05);th=np.arctan2(Y-CXY[1],X-CXY[0]);d=d0*(1+.06*np.cos(3*th+1)+.04*np.cos(5*th));lung=(X>52)&(X<136)&(Y>148)&(Y<300)
    a=.34*np.exp(-(np.clip(d-17,0,99)/16)**2)*(d>14)*(1+.45*n+.2*n2);g2=g+a*lung;ring=(d>12.5)&(d<18.5);g2=np.where(ring,np.maximum(g2,.66+.08*n+.05*n2),g2);g2=np.where(d<=12.5,.13+.03*n2+.06*(Y>CXY[1]+7),g2);r=np.random.default_rng(8)
    for i in range(34):q,s=r.uniform(20,58),r.uniform(.2,2.9);x,y=CXY[0]+q*math.cos(s)*.7,CXY[1]+q*math.sin(s);kk=np.hypot(X-x,Y-y)<r.uniform(1.4,3.4);g2=np.where(kk&lung,np.maximum(g2,g+.26),g2)
    o=im.copy();ch=np.abs(g2-g)>.012;o[ch]=sh(g2*.98,XP,RIM)[ch];return o
XB=_xb()
def xray(t,who,q):
    src=XR if who=='A' else XB;im=np.full((H,W,3),(8,12,18),np.uint8);yy=int(lp(-10,H+10,q));im[:max(0,yy)]=src[:max(0,yy)]
    if 0<yy<H:im[max(0,yy-4):yy]=(220,244,255)
    if q>=1:y=int((t*210)%620)-50;k=(np.abs(Y-y)<26)&(RIM<.5*(1-np.abs(Y-y)/26));im[k]=np.minimum(255,im[k].astype(int)+[16,30,36]).astype(np.uint8)
    im[:,:9]=im[:,-9:]=TEAL_ if who=='A' else ORG;im[:,8]=im[:,-9]=(10,10,16);return im
# ---------------- sputum pot on the bench
def _bench():
    im=bgd('0a1420 122436 1c3850 2c506e 44708e',61,(90,120,90));I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(8,10,18)
    for x,c in((26,(60,150,170)),(58,(180,90,60)),(92,(90,120,180)),(204,(70,150,120)),(238,(190,150,60)),(270,(120,90,170))):
        d.rectangle((x,96,x+24,162),fill=tuple(int(q*.55) for q in c),outline=ol);d.rectangle((x+3,100,x+7,158),fill=tuple(int(q*.95) for q in c));d.rectangle((x+4,86,x+20,96),fill=(170,180,190),outline=ol)
    d.rectangle((0,163,W,172),fill=(120,140,160),outline=ol);d.rectangle((0,164,W,166),fill=(210,226,236));im=np.array(I);k=(Y>84)&(Y<163);im[k]=(im[k]*.72).astype(np.uint8);k=Y>=350;im[k]=sh(.55-.0012*(Y-350)+.04*noise(H,W,1.4,62)+.05*noise(H,W,18,63),hx('16242e 2a404e 446070 6a8a98 98b4be cadde2'),RIM)[k];im[350:352]=(240,250,252);return im
BEN=_bench()
def pot(t,lid):
    im=BEN.copy();cx,yt,yb=150,214,372;hw=lambda y:62-8*(y-yt)/(yb-yt)
    k=((X-cx-14)/80)**2+((Y-yb-2)/13)**2<1;im[k]=(im[k]*.5).astype(np.uint8);u=(X-cx)/hw(Y);b=(np.abs(u)<1)&(Y>yt)&(Y<yb-6*(1-np.sqrt(np.clip(1-u*u,0,1)))*-1-6);b|=(np.abs(u)<1)&(Y>=yb-20)&(Y<yb-10+10*np.sqrt(np.clip(1-u*u,0,1)));v=.50+.36*np.exp(-((u+.62)/.10)**2)+.20*np.exp(-((u-.72)/.06)**2)-.15*np.abs(u)**3;c=sh(v,hx('24404c 48707e 7ca4ae b0d0d6 dcf0f2 ffffff'),RIM);im[b]=(im[b]*.42+c[b]*.58).astype(np.uint8)
    ls=328+3*np.sqrt(np.clip(1-u*u,0,1))+1.2*np.sin(X/9+t*3);l=b&(Y>ls)&(np.abs(u)<.93);im[l]=sh(.56-.22*u+.10*noise(H,W,4,64)+.05*noise(H,W,1.2,65)-.002*(Y-330),hx('5c5c34 8e8c54 bcb880 dcd8a8 f2f0d0 ffffee'),RIM)[l];im[l&(np.abs(Y-ls)<1.4)]=(255,255,236)
    e=(cv2.dilate(b.astype(np.uint8),np.ones((3,3)))>0)&~b;im[e]=(10,20,30)
    y0,y1=246,304;k=b&(np.abs(u)<.80)&(Y>y0)&(Y<y1);im[k]=sh(.86-.18*np.abs(u+.2),hx('a8a294 d0cabc ece6d6 faf6ea ffffff'),RIM)[k];im[k&(Y<y0+7)]=ORG;I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';tw=d.textlength('SPUTUM',font=VT(32));d.text((cx-tw/2,y0+14),'SPUTUM',font=VT(32),fill=(26,22,34));im=np.array(I)
    ly=int(lp(120,196,lid));x0,x1=cx-68,cx+68;k=(X>x0)&(X<x1)&(Y>ly)&(Y<ly+28);uu=(X-cx)/68;c=sh(.50-.30*uu+.12*(np.cos(X*1.05)>0)*(np.abs(Y-ly-16)<10)+.16*(Y<ly+4),hx('5a1c04 8c3208 c4540e f07c1e ffa84c ffd694'),RIM);im[k]=c[k];cv2.rectangle(im,(x0,ly),(x1,ly+28),(24,8,6),1);return im
# ---------------- microscope field: stained smear, red rods on blue
def _field():
    n=noise(H,W,9,71);n1=noise(H,W,1.2,72);im=sh(.62+.09*n+.03*n1,hx('3a5a90 5c84b8 88acd4 b2cde8 d6e6f4 f0f8fc'),RIM);r=np.random.default_rng(12)
    for i in range(15):
        c=cell(r.uniform(20,30),r.uniform(16,24),hx('4a78ae 6c9ac8 90b8dc b2d0ea cfe3f4 e8f4fb ffffff'),hx('141c50 22307a 3a4ca4 5a70c4 8698dc b8c6f0'),r.uniform(0,3),i,('oval',.42,.1,0),.10,(60,96,150),5);sp(im,c,r.uniform(10,290),r.uniform(60,440))
    return im
FLD=_field();_fr=np.random.default_rng(5);FR=[(_fr.uniform(45,255),_fr.uniform(130,350),_fr.uniform(0,3.1),int(_fr.integers(4))) for _ in range(19)]
def field(t,q):
    im=FLD.copy()
    for i,(x,y,a,k) in enumerate(FR):
        if q*1.4>i/19:rods(im,x,y,a,'l' if i%3 else 'x',k,int(math.sin(t*5+i)>.5),.25*q,1.,(255,60,110))
    d=np.hypot(X-150,Y-240);k=d>132;im[k]=(6,8,14);im[(d>129)&(d<=132)]=(70,90,110);k=(d>116)&(d<=129)&(RIM<(d-112)/20);im[k]=(im[k]*.4).astype(np.uint8);return im
# ---------------- tablets
def tablet(im,x,y,r,rot,flip,pal='70747e a4a8b0 d0d4da eef0f2 ffffff',ol=(24,24,36)):
    p=hx(pal);a,b_=r,max(2.2,r*abs(math.cos(flip)));ca,sa=math.cos(rot),math.sin(rot);R=int(r+8);x0,x1,y0,y1=max(0,int(x)-R),min(im.shape[1],int(x)+R),max(0,int(y)-R),min(im.shape[0],int(y)+R)
    if x1-x0<3 or y1-y0<3:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);u=(xx-x)*ca+(yy-y)*sa;w=-(xx-x)*sa+(yy-y)*ca;th=r*.38*abs(math.sin(flip))+1.5;f=(u/a)**2+(w/b_)**2;s=(u/a)**2+(np.clip(np.abs(w-th/2)-th/2,0,99)/b_)**2;T=im[y0:y1,x0:x1];b=tb(*xx.shape);e=(cv2.dilate((s<1).astype(np.uint8),np.ones((3,3)))>0);T[e]=ol;k=s<1;T[k]=sh(.30-.25*u/a,p,b)[k];k=f<1;T[k]=sh(.80-.16*u/a-.12*w/b_,p,b)[k];T[k&(np.abs(u)<max(.8,r*.07))]=p[1]
def bottle(im,x,y,tilt,name='STEROIDS',col=(240,150,40)):
    s=np.zeros((170,130,3),np.uint8);I=Image.fromarray(s);d=ImageDraw.Draw(I);d.fontmode='1';d.rounded_rectangle((10,44,120,164),10,fill=(1,2,3));s=np.array(I);yy,xx=np.mgrid[0:170,0:130].astype(float);b=tb(170,130);u=(xx-65)/55;k=(s!=0).any(-1);s[k]=sh(.52+.36*np.exp(-((u+.66)/.13)**2)-.28*np.clip(u,0,1)-.1*np.abs(u),hx('4a1c04 7a3608 b0590e e08420 f8b04c ffe0a0'),b)[k];q=(xx>10)&(xx<120)&(yy>74)&(yy<142);s[q]=sh(.88-.2*np.abs(u+.25),hx('9c968a c8c2b4 e8e2d4 f8f4ea ffffff'),b)[q];c=(xx>16)&(xx<114)&(yy>12)&(yy<44);s[c]=sh(.62-.3*u+.13*(np.cos(xx*1.1)>0)*(yy>20),hx('6a707c 989eaa c4cad2 e6eaee ffffff'),b)[c];m=k|c;I=Image.fromarray(s);d=ImageDraw.Draw(I);d.fontmode='1';tw=d.textlength(name,font=VT(32));d.text((65-tw/2,86),name,font=VT(32),fill=(30,24,34));d.rectangle((14,124,116,127),fill=(200,60,50));s=np.array(I);put(im,s*0+np.array([16,8,14],np.uint8),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,x,y,1.,tilt);put(im,s,m,x,y,1.,tilt)
