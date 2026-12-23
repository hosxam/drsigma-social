"""stage pieces: cupboard + coiled scope, torso map, tyre, section, CT slice, trolley, theatre lamp"""
import sys;sys.path.insert(0,'/home/claude/px/vid/paperpouch');sys.path.insert(0,'/home/claude/px')
from kit import *
import sect as SE
HERE='/home/claude/px/vid/paperpouch/'
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
X,Y=X_,Y_;R0=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];RV=R0[:VH,:VW]
TOR,TOP,CTR,HND,SIG,SEC,TUN,CTS=[pk(n) for n in('torso','top','ct','hands','sig','sect','tun','ctslice')]
FLAT=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'))['flat']
OL=(16,8,18)
def grow(m,n=3):return cv2.dilate(m.astype(np.uint8),np.ones((n,n)))>0
def putl(im,a,m,x,y,sc=1.,rot=0.,flip=False,sh=True,al=None):
    """sprite with dark rim and a soft drop shadow"""
    if flip:a,m=a[:,::-1],m[:,::-1]
    if sh:
        z=np.zeros(im.shape[:2],bool);t=np.zeros_like(im);k=put(t,a,m,x+9,y+12,sc,rot);im[k]=(im[k]*.58).astype(np.uint8)
    put(im,a*0+np.array(OL,np.uint8),grow(m),x,y,sc,rot,al);return put(im,a,m,x,y,sc,rot,al)
# ---------------- the scope, coiled on its hook
def tubeline(im,P,r,pal=((14,16,22),(44,50,62),(84,94,110),(190,204,216)),mark=0):
    p=np.round(np.array(P)).astype(np.int32);cv2.polylines(im,[p],False,OL,2*r+3);cv2.polylines(im,[p],False,pal[0],2*r+1);cv2.polylines(im,[p-[1,1]],False,pal[1],max(1,2*r-3));cv2.polylines(im,[p-[2,2]],False,pal[2],max(1,r-2));cv2.polylines(im,[p-[int(r*.5),int(r*.6)]],False,pal[3],1)
    if mark:
        q=np.array(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        for s in np.arange(mark,L[-1],mark):
            i=np.searchsorted(L,s)-1;a=q[i];d=q[i+1]-q[i];d=d/(np.hypot(*d)+1e-6);n=np.array([-d[1],d[0]])*r;cv2.line(im,tuple((a-n).astype(int)),tuple((a+n).astype(int)),(226,232,236),2)
def mkscope():
    im=np.zeros((330,200,3),np.uint8);im[:]=(1,2,3)
    for k,(rx,ry,cy) in enumerate(((74,104,206),(62,92,210),(50,80,204))):
        a=np.linspace(-1.35*np.pi/1.35+.35,2*np.pi-.35-np.pi/1,80);a=np.linspace(-np.pi/2+.10*k,1.5*np.pi-.10*k,90);P=np.stack([100+(k-1)*3+rx*np.cos(a),cy+ry*np.sin(a)],1);tubeline(im,P,5,mark=46)
    tubeline(im,bez([(134,112),(150,170),(120,250),(126,322)],40),5,mark=46)
    # bending tip with lens and light
    tubeline(im,[(126,300),(126,322)],5,((40,30,16),(120,86,30),(200,150,60),(255,226,150)));cv2.circle(im,(126,325),6,OL,-1);cv2.circle(im,(126,325),4,(250,244,200),-1);cv2.circle(im,(128,326),1,(60,120,190),-1)
    # control head
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.polygon([(74,30),(116,22),(130,40),(136,86),(124,116),(96,118),(84,92),(72,58)],fill=(34,40,52),outline=OL);d.polygon([(78,34),(112,27),(116,34),(82,54)],fill=(74,86,104));d.polygon([(80,58),(88,90),(98,114),(104,114),(92,84),(86,56)],fill=(60,70,88));d.polygon([(82,22),(108,16),(112,24),(80,32)],fill=(16,18,26),outline=OL)
    for cx,cy,r,c in((112,72,25,(92,104,122)),(110,70,17,(150,164,180))):
        for i in range(6):a=i*np.pi/3+.3;x,y=cx+r*np.cos(a),cy+r*np.sin(a);d.ellipse((x-5,y-5,x+5,y+5),fill=c,outline=OL)
        d.ellipse((cx-r+2,cy-r+2,cx+r-2,cy+r-2),fill=c,outline=OL);d.arc((cx-r+4,cy-r+4,cx+r-4,cy+r-4),170,290,fill=(226,236,244),width=2)
    d.ellipse((103,63,117,77),fill=(40,46,58),outline=OL)
    for x,y,c in((78,44,(224,48,60)),(84,62,(50,140,230)),(90,80,(240,240,236))):d.ellipse((x-7,y-6,x+7,y+6),fill=c,outline=OL);d.ellipse((x-4,y-4,x-1,y-1),fill=(255,255,255))
    im=np.array(I);m=(im!=(1,2,3)).any(-1);n=noise(330,200,.8,3);k=m&(n>1.1);im[k]=np.minimum(255,im[k].astype(int)+12);k=m&(n<-1.1);im[k]=(im[k]*.86).astype(np.uint8);return dict(im=im,m=m)
SCP=mkscope()
# ---------------- cupboard
COB=hx('060a24 0c1440 142264 1e348c 2c4cb2 4068d0 6088e4 8cacf2 bcd2fa e6f0ff');PLA=hx('4a2620 6e3c30 925644 b4745a d0927084'.replace('d0927084','d09270')+' e4b08a f2caa4 fae0c0 fff2de');INN=hx('1a0a08 3a180c 623010 8e4c18 b86e24 dc9438 f4b858 ffd888 fff0c4')
CX0,CX1,CY0,CY1=52,248,56,452
def wallp():
    n=noise(H,W,14,3);n2=noise(H,W,1.1,4);v=.66+.05*n+.022*n2-.16*np.abs(X-120)/150-.10*Y/H;im=ramp(np.clip(v,0,.99),PLA,.85).copy()
    k=Y>478;v=.44+.05*n2+.10*((Y-478)<4);im[k]=ramp(np.clip(v,0,.99),hx('140a14 281624 40283a 5a3c50 78546a 987288'),.8)[k];im[(Y>477)&(Y<479)]=OL
    k=(X>CX0+2)&(X<CX1+34)&(Y>CY0+4)&(Y<478)&~((X>CX0-12)&(X<CX1+12));im[k]=(im[k]*.62).astype(np.uint8)
    # frame
    f=(X>CX0-12)&(X<CX1+12)&(Y>CY0-14)&(Y<CY1+16);v=.50+.02*n2+.22*((X<CX0-8)|(Y<CY0-10))-.22*((X>CX1+7)|(Y>CY1+11))-.06*(X-150)/110;im[f]=ramp(np.clip(v,0,.99),COB,.7)[f];e=grow(f)&~f;im[e]=OL
    for x in(CX0+10,CX1-24):k=(X>x)&(X<x+14)&(Y>=CY1+16)&(Y<486);im[k]=ramp(np.clip(.4-.03*(X-x),0,.99),COB,.6)[k]
    return im.astype(np.uint8)
def inner():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,10,6);n2=noise(H,W,1.,8);v=.34+.52*np.exp(-(((X-150)/80)**2+((Y-130)/140)**2))+.03*n+.02*n2;v-=.30*np.exp(-(X-CX0)/9)+.30*np.exp(-(CX1-X)/12)+.22*np.exp(-(Y-CY0)/8);im=ramp(np.clip(v,0,.99),INN,.85).copy()
    k=(Y>CY0)&(Y<CY0+9)&(np.abs(X-150)<54);im[k]=(255,250,220);k=(Y>CY0+8)&(Y<CY0+11)&(np.abs(X-150)<56);im[k]=(120,60,20)
    k=(Y>404)&(Y<412);im[k]=ramp(np.clip(.75-.06*(Y-404),0,.99),INN,.7)[k];im[(Y>412)&(Y<418)]=(im[(Y>412)&(Y<418)]*.5).astype(np.uint8);im[(Y>403)&(Y<405)]=OL
    I=Image.fromarray(im);d=ImageDraw.Draw(I)
    for x,w,h,c,c2 in((62,46,30,(222,230,236),(60,150,190)),(112,38,22,(244,226,190),(200,70,60)),(156,34,34,(190,224,214),(30,130,110)),(196,44,26,(222,230,236),(150,90,180))):d.rectangle((x,404-h,x+w,403),fill=c,outline=OL);d.rectangle((x+1,404-h+7,x+w-1,404-h+15),fill=c2);d.line((x+2,404-h+2,x+w-3,404-h+2),fill=(255,255,255))
    d.rectangle((142,74,158,80),fill=(120,130,146),outline=OL);d.polygon([(146,80),(154,80),(154,92),(148,96),(144,90)],fill=(170,182,196),outline=OL);im=np.array(I);return im
WALL,INNR=wallp(),inner();INM=(X>=CX0)&(X<CX1)&(Y>=CY0)&(Y<CY1)
DW,DH=CX1-CX0,CY1-CY0
def doortex():
    y,x=np.mgrid[0:DH,0:DW].astype(float);n=noise(DH,DW,9,5);n2=noise(DH,DW,1.1,6);v=.46+.035*n+.018*n2-.10*(x/DW-.4);b=lambda x0,y0,x1,y1:(x>=x0)&(x<x1)&(y>=y0)&(y<y1)
    v+=.20*(b(0,0,DW,4)|b(0,0,4,DH))-.20*(b(DW-4,0,DW,DH)|b(0,DH-4,DW,DH));p=b(20,236,DW-20,DH-22)&~b(25,241,DW-25,DH-27);v+=np.where(p,np.where((x<26)|(y<242),-.16,.18),0)
    r=np.hypot(x-DW/2,y-112);v+=np.where((r>=62)&(r<72),np.where((x-DW/2)+(y-112)<0,.30,-.12),0);im=ramp(np.clip(v,0,.99),COB,.75).copy();im[np.abs(r-72)<.9]=OL;im[np.abs(r-62)<.9]=OL
    for i in range(8):a=i*np.pi/4+.39;k=np.hypot(x-DW/2-67*np.cos(a),y-112-67*np.sin(a))<2.2;im[k]=(214,226,244)
    k=b(DW-26,196,DW-14,250);im[k]=ramp(np.clip(.9-.07*(x-DW+26),0,.99),hx('3a4650 74848e aebcc4 e2ecf0 ffffff'),.6)[k];im[grow(k)&~k]=OL;im[b(DW-22,252,DW-10,256)]=(im[b(DW-22,252,DW-10,256)]*.5).astype(np.uint8)
    im=im.astype(np.uint8);im[204:228,50:146]=(238,230,208);im[204:206,50:146]=im[226:228,50:146]=OL;im[204:228,50:52]=im[204:228,144:146]=OL;txt(im,(98,217),'COLONOSCOPE',SK,(26,22,40),'mm');return im,r<61
DTX,GLS=doortex()
def closet(t,a,sx=0,sy=0,scope=True,sw=0.,lit=1.):
    """a = door angle in degrees, 0 closed, 112 wide open; sx,sy = scope pulled off its hook"""
    im=WALL.copy();ins=INNR if lit>=1 else (INNR*np.array([.35+.65*lit,.32+.60*lit,.45+.5*lit])).astype(np.uint8);im[INM]=ins[INM]
    if scope:
        tmp=im.copy();rot=sw+1.2*math.sin(t*2.4);x,y=150+sx+rot*.8,250+sy;z=np.zeros_like(im);k=put(z,SCP['im'],SCP['m'],x+12,y+10,1.,rot);tmp[k]=(tmp[k]*.55).astype(np.uint8);put(tmp,SCP['im'],SCP['m'],x,y,1.,rot)
        k=INM if abs(sx)+abs(sy)<14 else INM|(X>=CX1)|(Y>CY1)|True;im[k]=tmp[k]
    if a<175:
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a));q=.34*s;xe=CX0+DW*c*(1+q*.6);gy=(CY0+CY1)/2;y0,y1=gy-(DH/2)*(1+q),gy+(DH/2)*(1+q);src=np.float32([[0,0],[DW,0],[DW,DH],[0,DH]]);dst=np.float32([[CX0,CY0],[xe,y0],[xe,y1],[CX0,CY1]])
        if abs(xe-CX0)>3:
            A=cv2.getPerspectiveTransform(src,dst);tx=DTX
            if a>90:tx=(DTX*np.array([.52,.56,.70])).astype(np.uint8)
            else:tx=np.clip(DTX*(1-.45*s),0,255).astype(np.uint8)
            d=cv2.warpPerspective(tx,A,(W,H),flags=0);m=cv2.warpPerspective(np.ones((DH,DW),np.uint8),A,(W,H),flags=0)>0;g=cv2.warpPerspective(GLS.astype(np.uint8),A,(W,H),flags=0)>0
            if a>4:
                sd=INM&~m&(X<xe+26*s+6)&(X>xe-2);im[sd]=(im[sd]*.6).astype(np.uint8)
            im[grow(m)&~m]=OL;k=m&~g;im[k]=d[k];im[g]=np.clip(im[g]*np.array([.72,.84,.92])+np.array([6,18,34]),0,255).astype(np.uint8);gl=g&((np.abs((X-Y*.6)%200-(20+DW*.3))<7)|(np.abs((X-Y*.6)%200-(38+DW*.3))<2));im[gl]=np.minimum(255,im[gl].astype(int)+54)
    return im
# ---------------- his body: shirt, then x-ray with the real colon
BLU=hx('040a1e 081634 0e2650 163a70 205292 3070b0 4c94cc 78b8e2 aed8f4 e0f4ff')
def _xr():
    d=TOR['shirt2'];l=(d['im']@np.array([.3,.59,.11]))/255.;im=ramp(np.clip(.06+.42*l,0,.99),BLU,.8).copy();m=d['m'];im[~m]=(6,10,24);e=grow(m)&~m;im[e]=(120,200,240);b=TOR['pel'];l=(b['im']@np.array([.3,.59,.11]))/255.;k=b['m']&(R0<.92);im[k]=ramp(np.clip(.12+.62*l,0,.99),BLU,.8)[k];return im.astype(np.uint8)
XR=_xr();SGX=(168,392)
SHB=bgd('1c1420 2c2032 402e46 584058',5,(210,200,120))
def torso(t,xr=0.,colon=0.,hot=0.,hand=None,shirt='shirt'):
    d=TOR[shirt];im=SHB.copy();o=grow(d['m'])&~d['m'];im[o]=OL;im[d['m']]=d['im'][d['m']]
    if hot>0:
        r=np.hypot(X-186,(Y-372));k=d['m']&(R0<hot*np.exp(-(r/52)**2)*(.75+.25*math.sin(t*9)));im[k]=(im[k]*.4+np.array([255,46,30])*.6).astype(np.uint8)
        for j in range(3):
            z=(t*1.1+j/3)%1;e=(np.abs(r-20-74*z)<1.3)&d['m']&(R0<1-z);im[e]=(255,140,96)
    if xr>0:k=R0<xr;im[k]=XR[k]
    if colon>0:
        c=TOR['colon'];k=c['m']&(R0<colon);g=grow(c['m'],7)&~c['m']&(R0<.45*colon);im[g]=(120,210,250);im[k]=c['im'][k];s=TOR['sig'];q=.5+.5*math.sin(t*7);k=s['m']&(R0<colon*(.35+.5*q)*(hot if hot else 0) if hot else False);im[k]=s['im'][k]
    if hand is not None:
        x,y=hand;putl(im,FLAT['im'],FLAT['m'],x,y,1.12,-14)
    return im
# ---------------- tyre
TY=hx('08080c 14141a 22222a 32323c 464652 5e5e6c 7c7c8a a0a0ac');TB=hx('3a0c10 6a1c20 9a3432 c4544a e07c68 f4a48a ffcdb0')
_br=noise(H,W,1.2,3);_b2=noise(H,W,18,4)
def _wk():
    bx=(X+((Y//26)%2)*26)%52;by=Y%26;v=.44+.05*_b2+.05*_br+.10*((bx<3)|(by<3))-.22*((bx>49.5)|(by>23.5));im=ramp(np.clip(v,0,.99),hx('0c2420 143a32 1e5446 2e705c 468e74 6aac90 98c8ae'),.8);return im.astype(np.uint8)
WKB=_wk()
def tyre(t,rot,b):
    """old bicycle wheel; b 0..1 the inner tube pushes out through a split"""
    im=(WKB*.72).astype(np.uint8);cx,cy=150,400;dx,dy=X-cx,Y-cy;r=np.hypot(dx,dy);an=np.arctan2(dy,dx);u=an-rot;B=np.angle(np.exp(1j*(an-(-np.pi/2)-(rot))))      # bulge sits at rot=0 on top
    sh=(np.abs(np.hypot(dx-12,dy-14)-190)<34);im[sh]=(im[sh]*.55).astype(np.uint8)
    for i in range(28):
        a=rot+i*2*np.pi/28;a2=a+(.22 if i%2 else -.22);p0=(cx+17*math.cos(a2+1.2*(1 if i%2 else -1)),cy+17*math.sin(a2+1.2*(1 if i%2 else -1)));p1=(cx+162*math.cos(a),cy+162*math.sin(a));p0,p1=[tuple(int(q) for q in p) for p in(p0,p1)];cv2.line(im,p0,p1,OL,3);cv2.line(im,p0,p1,(200,210,220),1)
    lit=-(dx+dy*1.2)/(r+1e-6)/1.56
    rim=(r>154)&(r<168);im[rim]=ramp(np.clip(.52+.34*lit+.18*np.sin((r-154)*.6),0,.99),hx('2c343e 56636e 86949e b6c2ca e0e8ec ffffff'),.7)[rim]
    tr=218+2.4*np.sign(np.sin(u*150))*(1)+0;t_=(r>=168)&(r<tr);prof=(r-168)/50.;crk=(np.abs(np.sin(u*46+2.4*np.sin(prof*7+u*9)))<.10)&(prof>.15)&(prof<.8);v=.34+.26*np.sin(np.clip(prof,0,1)*np.pi)+.20*lit+.03*_br;v=v-np.where(prof>.72,.13*(np.sin(u*150)<0),0);im[t_]=ramp(np.clip(v,0,.99),TY,.8)[t_];im[t_&crk]=(8,8,12)
    k=t_&(np.abs(prof-.40)<.035);im[k]=(176,120,74)
    for e in(154,168):im[np.abs(r-e)<1]=OL
    im[(np.abs(r-tr)<1.3)]=OL
    if b>0:
        w=.105+.02*b;split=(np.abs(B)<w)&(r>196)&(r<tr+1);im[split]=(10,6,10);h=30*b;px,py=cx+(206+h*.62)*math.cos(-np.pi/2+rot),cy+(206+h*.62)*math.sin(-np.pi/2+rot);rx=8+20*b
        ca,sa=math.cos(rot),math.sin(rot);lx=(X-px)*ca+(Y-py)*sa;ly=-(X-px)*sa+(Y-py)*ca;q=np.hypot(lx/rx,ly/(6+24*b));k=(q<1)&(r>200);v=.66-.30*(lx+ly*1.1)/(rx*1.5)*1-.28*np.clip(q-.6,0,1)+.03*_br;im[k]=ramp(np.clip(v,0,.99),TB,.8)[k];im[(np.abs(q-1)<.06)&(r>200)]=OL;k=np.hypot(lx+rx*.35,ly+(6+24*b)*.4)<2+3*b;im[k&(q<1)]=(255,240,226)
        for s in(-1,1):
            for j in range(3):
                a=-np.pi/2+rot+s*(w+.004*j);p0=(int(cx+(200+j*6)*math.cos(a)),int(cy+(200+j*6)*math.sin(a)));p1=(int(cx+(206+j*6)*math.cos(a-s*.03)),int(cy+(206+j*6)*math.sin(a-s*.03)));cv2.line(im,p0,p1,(196,170,140),1)
    return im
# ---------------- section, scope inside, air
def seqf(n,k):f=SEC[n];return f[int(round(cl(k)*(len(f)-1)))].copy()
def plug(im,press,lift=0.,t=0.,wob=0.):
    hx0,hy0=SE.hole(press,1.);c,s=math.cos(SE.HA_),math.sin(SE.HA_);x=hx0+c*(9+34*lift)+wob*math.sin(t*50);y=hy0+s*(9+34*lift)+wob*math.cos(t*43)
    for ox,oy,r in((-6,5,7),(7,-5,7),(4,7,7),(0,0,9)):M.blob(im,x+ox,y+oy,r,r*.92,hx('6a4408 a87414 dca428 f6d050 fff0a0 fffbe0'),(60,28,6))
    return x,y
def scope(im,tip,y=150,t=0.,light=1.,bend=0.):
    """black tube already lying inside the hollow, from the left"""
    if light>0:
        dx,dy=X-tip,Y-(y+bend);an=np.arctan2(dy,dx+1e-6);r=np.hypot(dx,dy);k=(dx>2)&(np.abs(an-bend*.012)<.46)&(R0<light*.55*np.exp(-r/150));lum=im.astype(int).sum(-1);im[k]=np.clip(im[k]*.72+np.array([255,244,196])*.36,0,255).astype(np.uint8)
    P=bez([(-24,y+4),(tip*.35,y+3+2*math.sin(t*1.3)),(tip*.75,y),(tip-10,y+bend*.8)],40);tubeline(im,P,12,mark=52);tubeline(im,[P[-1],(tip,y+bend)],12,((40,30,16),(120,86,30),(200,150,60),(255,226,150)));x,yy=int(tip),int(y+bend)
    cv2.ellipse(im,(x+4,yy),(5,13),0,0,360,OL,-1);cv2.ellipse(im,(x+4,yy),(3,11),0,0,360,(58,66,80),-1);cv2.circle(im,(x+4,yy-5),3,(255,252,214),-1);cv2.circle(im,(x+4,yy+5),3,(90,180,250),-1)
def air(im,tip,y,t,t0,press,n=46):
    """bubbles from the tip that fill the hollow"""
    r=np.random.default_rng(8);yb,yt,_,_=SE.geo(press,1.)
    for i in range(n):
        q=(t-t0)*r.uniform(.7,1.3)-i*.045
        if q<0:continue
        q=q%1.3;x=tip+8+190*q*r.uniform(.4,1.1);yy=lp(y,r.uniform(yt+10,yb-10),min(1,q*1.8))+3*math.sin(t*6+i);s=r.uniform(1.6,4.4)
        if x>306:continue
        c=(int(x),int(yy));cv2.circle(im,c,int(s)+1,(20,60,90),-1);cv2.circle(im,c,int(s),(150,226,250),-1);im[max(0,c[1]-1),min(W-1,max(0,c[0]-1))]=(255,255,255)
def push(im,press,t,k,col=(170,236,255)):
    """little arrows: the wall is being pushed out"""
    yb,yt,r,cy=SE.geo(press,1.);o=3*math.sin(t*9)
    for x,y,dx,dy in((96,yb-14,0,1),(212,yb-14,0,1),(100,yt+14,0,-1),(180,yt+14,0,-1),(160,cy+r*.45,0,1),(160-r*.5,cy,-1,0)):
        x,y=int(x+dx*o),int(y+dy*o)
        P=np.array([(x+dx*9,y+dy*9),(x-dy*7-dx*1,y-dx*7-dy*1),(x+dy*7-dx*1,y+dx*7-dy*1)],np.int32);S_=((x-dx*8,y-dy*8),(x,y))
        cv2.line(im,S_[0],S_[1],OL,7);cv2.fillPoly(im,[P],OL);cv2.polylines(im,[P],True,OL,3);cv2.line(im,S_[0],S_[1],col,3);cv2.fillPoly(im,[P],col)
def spray(im,press,t,t0,k=1.):
    """what was sealed now leaks: air and specks, clean"""
    hx0,hy0=SE.hole(press,1.);c,s=math.cos(SE.HA_),math.sin(SE.HA_);r=np.random.default_rng(5)
    for i in range(54):
        q=(t-t0)*r.uniform(.8,1.5)-i*.009
        if q<0:continue
        q=q%1.1;a=SE.HA_+r.uniform(-.55,.55)*min(1,q*2);d=6+130*q**.7*r.uniform(.6,1.1);x,y=hx0+d*math.cos(a),hy0+d*math.sin(a);z=int(r.uniform(1.5,4.5));col=(170,232,250) if i%3 else (150,96,40);cv2.circle(im,(int(x),int(y)),z+1,(40,20,20),-1);cv2.circle(im,(int(x),int(y)),z,col,-1)
# ---------------- what-if tint
def whatif(v,t,tag=True):
    l=(v@np.array([.34,.50,.16]))/255.;q=np.stack([l*96+34*l*l,l*190+22,l*262+36],-1);f=v.astype(float);k=np.clip((f[...,0]-1.35*f[...,1]-14)/70,0,1)[...,None]*.80;v=np.clip(q*(1-k)+(f*1.10+6)*k,0,255).astype(np.uint8);v[::4]=(v[::4]*.90).astype(np.uint8)
    for x,y,a,b in((8,8,1,1),(VW-9,8,-1,1),(8,VH-60,1,-1),(VW-9,VH-60,-1,-1)):cv2.line(v,(x,y),(x+a*18,y),(200,236,255),2);cv2.line(v,(x,y),(x,y+b*18),(200,236,255),2)
    return v
def dial(v,t,p,x=214,y=62,t0=-9,name='AIR PRESSURE'):
    """round pressure gauge, p 0..1"""
    r=int(40*ss(t,t0,t0+.16))
    if r<6:return
    p=p+(.012*math.sin(t*31) if p>.05 else 0);hot=p>.72;cv2.circle(v,(x+3,y+4),r,(6,6,10),-1);cv2.circle(v,(x,y),r,(20,18,28),-1);cv2.circle(v,(x,y),r-2,(176,190,202),-1);cv2.circle(v,(x,y),r-5,(20,18,28),-1);cv2.circle(v,(x,y),r-6,(244,238,220),-1)
    if r<38:return
    for i in range(25):
        q=i/24;a=math.radians(140+260*q);c=(30,160,130) if q<.45 else (232,160,30) if q<.72 else (222,40,54);cv2.line(v,(int(x+31*math.cos(a)),int(y+31*math.sin(a))),(int(x+26*math.cos(a)),int(y+26*math.sin(a))),c,3)
    a=math.radians(140+260*cl(p));e=(int(round(x+27*math.cos(a))),int(round(y+27*math.sin(a))));cv2.line(v,(x,y),e,(24,18,30),4);cv2.line(v,(x,y),e,(222,40,54),2);cv2.circle(v,(x,y),5,(24,18,30),-1);cv2.circle(v,(x-1,y-1),2,(200,210,220),-1)
    v[y+r+2:y+r+15,x-43:x+44]=(16,24,34);txt(v,(x,y+r+8),name,SK,(255,120,110) if hot and int(t*8)%2 else (190,226,236),'mm')
# ---------------- CT slice straight to the screen
CTP=hx('020408 0c1218 1a242c 2c3a42 42525a 5c6e76 7a8c92 9cacb0 c0cccc e2e8e4 ffffff')
_cn=[noise(VH,VW,.7,i) for i in range(6)]
def ctview(t,cx,cy,s,a='sick',scan=1.):
    """slice centre cx,cy (slice px) at the middle of the screen, s = screen px per slice px"""
    A=np.float32([[s,0,VW/2-cx*s],[0,s,215-cy*s]]);g=CTS[a]
    if s<.75:g=cv2.GaussianBlur(g,(0,0),.35/s)
    q=cv2.warpAffine(g,A,(VW,VH),flags=cv2.INTER_LINEAR,borderValue=.02);n=_cn[int(t*15)%6];v=ramp(np.clip((q-.04)*1.10+.020*n,0,.99),CTP,.75).astype(np.uint8);e=np.zeros_like(v)
    if scan<1:y=int(VH*scan);v[y:]=(v[y:]*.10).astype(np.uint8);v[max(0,y-2):y+2]=(255,190,90)
    p=lambda x,y:(int(x*s+VW/2-cx*s),int(y*s+215-cy*s));return v,p
# ---------------- trolley seen from above, theatre lamp, calendar
def _trol():
    n=noise(H,W,12,3);n2=noise(H,W,1.1,5);im=ramp(np.clip(.36+.05*n2+.10*((X%46<2)|(Y%46<2))-.0*n,0,.99),hx('10141e 1c2432 2c384a 40506a 5a6c88'),.8).copy();k=(X>18)&(X<282);v=.66+.06*np.sin(X*.05+1.4*n)+.035*n+.02*n2-.14*np.abs(X-140)/140;im[k]=ramp(np.clip(v,0,.99),hx('28504c 3c706a 58908a 7eb0a8 a6cec4 cce6dc eefaf2'),.85)[k];im[(np.abs(X-18)<1.5)|(np.abs(X-282)<1.5)]=OL
    k=(X>76)&(X<224)&(Y>4)&(Y<104);q=np.maximum(np.abs(X-150)/74,np.abs(Y-54)/50);v=.84-.20*q**4+.04*n;im[k]=ramp(np.clip(v,0,.99),hx('6a7488 96a2b4 bcc8d6 dce6ee f6fbff'),.8)[k];im[grow(k)&~k]=OL
    for x in(8,292):k=np.abs(X-x)<5;im[k]=ramp(np.clip(.8-.09*(X-x+5),0,.99),hx('2c343e 56636e 86949e b6c2ca e0e8ec ffffff'),.7)[k]
    return im.astype(np.uint8)
TRO=_trol()
def _wood():
    n=noise(H,W,1.1,3,ax=20);n2=noise(H,W,1.1,5);w=(Y//34);r=np.random.default_rng(2).uniform(-.10,.10,40)[w.astype(int)];v=.52+r+.11*np.sin(Y*.8+2.5*n)+.04*n2-.30*((Y%34)<1.6)+.14*(((Y%34)>=1.6)&((Y%34)<4));return ramp(np.clip(v,0,.99),hx('2a1006 4e220c 7a3c16 a65c24 cc8038 e6a658 f6cb86 fff0c4'),.8).astype(np.uint8)
WOOD=_wood()
def trolley(t,pain=0.,hard=0.,knock=9.):
    d=TOP[0 if pain<.34 else 1 if pain<.7 else 2];im=TRO.copy();sh=np.roll(np.roll(d['m'],8,0),7,1);im[sh]=(im[sh]*.6).astype(np.uint8);im[grow(d['m'])&~d['m']]=OL;im[d['m']]=d['im'][d['m']]
    if hard>0:
        sk=d['pid']==d['names'].index('h_shirt');r=np.hypot((X-150)/70,(Y-318)/82);k=sk&(r<1)&(R0<hard*1.3*np.clip((1-r)*5,0,1));l=(d['im']@np.array([.3,.59,.11]))/110.;im[k]=np.clip(WOOD*np.clip(l,.55,1.25)[...,None],0,255).astype(np.uint8)[k]
    if 0<=knock<.35:
        for i in range(9):a=i*2*np.pi/9+.2;r0,r1=34+130*knock,50+190*knock;cv2.line(im,(int(150+r0*math.cos(a)),int(318+r0*math.sin(a))),(int(150+r1*math.cos(a)),int(318+r1*math.sin(a))),(255,236,170),3)
    return im
def lamp(t,on):
    """theatre lamp seen from the table; bulbs snap on one by one"""
    n=noise(H,W,16,3);v=.20+.06*n+.55*on*np.exp(-(np.hypot(X-150,Y-210)/150)**2);im=ramp(np.clip(v,0,.99),hx('030c10 06181e 0c2a32 164450 24646e 46909a 86c2c4 d0eee6'),.9).copy()
    r=np.hypot(X-150,Y-210);k=(np.abs(X-150)<9)&(Y<110);im[k]=ramp(np.clip(.8-.05*(X-141),0,.99),hx('1c242c 46535e 86949e c6d2d8 ffffff'),.7)[k]
    k=r<118;v=.62-.30*(X-150+Y-210)/170+.05*n;im[k]=ramp(np.clip(v,0,.99),hx('1c242c 38444e 5c6a76 86949e b4c0c8 dee6ea ffffff'),.8)[k];im[np.abs(r-118)<1.5]=OL;im[np.abs(r-106)<1]=(70,82,94)
    B=[(150,210)]+[(150+68*math.cos(i*math.pi/3+.5),210+68*math.sin(i*math.pi/3+.5)) for i in range(6)]
    for i,(x,y) in enumerate(B):
        o=cl(on*8-i);q=np.hypot(X-x,Y-y);k=q<29;v=(.16+.10*(1-q/29))*(1-o)+o*(1.05-.35*(q/29)**2);im[k]=ramp(np.clip(v,0,.99),hx('10161e 2a3644 4c5c6c 8ea0a8 f0dc9c fff4cc ffffff'),.6)[k];im[np.abs(q-29)<1.3]=OL;im[(np.abs(q-20)<.8)&(q<29)]=(60,74,88) if o<.5 else (255,236,170)
        if o>.5:g=(q>30)&(R0<.75*np.exp(-(q-30)/15));im[g]=np.clip(im[g]*.6+np.array([255,240,190])*.42,0,255).astype(np.uint8)
    return im.astype(np.uint8)
def calpage(v,x,y,w,h,k,head='WAIT'):
    a=np.full((h,w,3),(244,238,220),np.uint8);a[RV[:h,:w]>.86]=(228,220,198);a[:26]=(196,38,54);txt(a,(w//2,13),head,VT(32),(255,240,230),'mm');cw=(w-16)//7
    for i in range(5):
        for j in range(7):
            q=i*7+j
            if (k*2)%5<=q<30+(k*2)%5:xx,yy=8+j*cw,38+i*19;a[yy:yy+12,xx:xx+cw-4]=(206,196,176) if j<5 else (226,190,180)
    a[:2]=a[-2:]=OL;a[:,:2]=a[:,-2:]=OL;return a
