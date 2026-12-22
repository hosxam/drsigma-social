import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
from kit import _X,_Y
AD='/home/claude/px/vid/cdiff/assets_local/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
BD=_l('body');G=_l('gut');BG=_l('bugs');BG['cdn']=_l('cdn');MA=_l('macro');TU=_l('tunnel')
C,DUR=cues('cdiff',dict(gave=('and it gave',0,-.04),how=('how',0,-.05),go=('go inside',0,-.08),crowd=('crowded',0,-.32),friendly=('friendly',0,-.05),seat=('not one',0,-.05),corner=('and in the',0,-.06),one=('one spore',0,-.05),asleep=('fast asleep',0,-.05),then=('then the',0,-.08),chest=('it clears the',0,-.05),gut=('but it clears',0,-.05),spore=('and the spore',0,-.08),armour=('it has',0,-.04),notice=('it doesnt',0,-.04),empty=('now the',0,-.08),wake=('so it',0,-.06),multi=('it multiplies',0,-.05),spray=('and it sprays',0,-.06),ta=('toxin a',0,-.05),tb=('toxin b',0,-.05),weep=('the wall weeps',0,.04),yellow=('yellow',0,-.08),side=('so is',0,-.08),one2=('one or',0,-.05),three=('three or',0,-.05),test=('test for',0,-.05),stop=('stop the',0,-.08),can=('if you',0,-.05),give=('give one',0,-.08),works=('works inside',0,-.05),wash=('and wash',0,-.08),alco=('because',0,-.08),wont=('wont',0,-.05),job=('the antibiotic did',0,-.08),wrong=('it just emptied',0,-.06),emptied=('emptied the',0,-.02)),tail=1.1)
c=C;WAT=hx('0e3a66 1c66a8 3c9ce0 86ccfa e2f8ff');TA=hx('24380a 4c7a10 86c41c c4f04a f4ffc0');TB=hx('4a2204 94480a e08418 ffbe44 fff0b0');ABX=hx('0a3c78 1a80d8 58c0ff b8ecff ffffff');AB2=hx('5a3a04 b07c0c f0b828 ffe474 fffbe0');BM3=BM[...,None]
def bl(im,x,y,r,p,l=(14,8,24)):
    x,y=int(round(x)),int(round(y));q=int(r+3);x0,y0,x1,y1=max(0,x-q),max(0,y-q),min(W,x+q+1),min(H,y+q+1)
    if x1-x0<2 or y1-y0<2:return
    M.blob(im[y0:y1,x0:x1],x-x0,y-y0,r,r,p,l)
def sp2(im,s,x,y,al=1.,white=0.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);c_,d=min(w,W-x0),min(h,H-y0)
    if c_<=a or d<=b:return
    q=s[b:d,a:c_];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+c_]
    if al<1:k=k&(BM[y0+b:y0+d,x0+a:x0+c_]<al)
    T[k]=q[...,:3][k] if white<=0 else (q[...,:3][k]*(1-white)+np.array([235,250,255])*white).astype(np.uint8)
# ------------------------------------------------ the gut room
LUM=G['lum'];DIN=G['din'];SPX=(236,284)
def comp(w,b):i=w.copy();i[LUM]=b[LUM];return i
RH=comp(G['wall'],G['back']);RS=comp(G['sick'],G['back']);RC=comp(G['wall'],G['backclean'])
muc=(LUM)&(DIN>0)&(DIN<8);
for q in(RH,RC):k=muc&(BM<.30);q[k]=(q[k]*.55+np.array([150,196,214])*.45).astype(np.uint8)
rr=np.random.default_rng(21)
def crowd(n,gap,edge,kinds,seed):
    r=np.random.default_rng(seed);o=[];tr=0
    while len(o)<n and tr<9000:
        tr+=1;x,y=r.uniform(12,266),r.uniform(66,304);iy,ix=int(y),int(x)
        if DIN[iy,ix]<edge or math.hypot(x-SPX[0],y-SPX[1])<21 or any((x-a[0])**2+(y-a[1])**2<gap*gap for a in o):continue
        o.append((x,y,kinds[r.integers(len(kinds))],int(r.integers(16)),r.uniform(0,6.28),r.uniform(.7,1.4)))
    return o
KN=['teal','green','gold','lil','pink','blue','teal','green','lil']
B1=crowd(210,15.5,10,['b_'+k for k in KN],2);B2=crowd(230,16.2,10.5,KN,5);B2.sort(key=lambda b:b[1])
def bugs(im,t,die=None,push=None,grow=None):
    """die(x,y)->time of death or None; push=(x,y,t0,speed)"""
    for L,ly in((B1,0),(B2,1)):
        for x,y,k,a,ph,sp in L:
            dx=1.7*math.sin(t*2.1*sp+ph)+(1.1*math.sin(t*5.3+ph*3) if ly else 0);dy=1.5*math.cos(t*1.8*sp+ph*2);al=1.;wh=0.
            if grow is not None:
                g=ss(t,grow+(ph%.9)*.25,grow+(ph%.9)*.25+.18);al=g
                if g<=0:continue
            if die is not None:
                q=t-die(x,y)-(.0 if ly else .05)
                if q>.34:continue
                if q>0:
                    wh=.85 if q<.08 else .45;al=1-max(0,q-.08)/.26
                    if push:d=math.hypot(x-push[0],y-push[1])+1;f=70*q;dx+=(x-push[0])/d*f;dy+=(y-push[1])/d*f
                elif push and q>-.12:d=math.hypot(x-push[0],y-push[1])+1;f=9*(1+q/.12);dx+=(x-push[0])/d*f;dy+=(y-push[1])/d*f
            sp2(im,BG[k][(a+(int(round(math.sin(t*1.3*sp+ph)*1.0)) if ly else 0))%16][int(t*7*sp+ph)%6],x+dx,y+dy,al,wh)
def debris(im,t,t0,n=70,col=((120,150,170),(200,220,230),(90,80,130))):
    r=np.random.default_rng(3)
    for i in range(n):
        x=r.uniform(20,256)+7*math.sin(t*1.1+i);y=r.uniform(70,296);v=r.uniform(4,16);q=t-t0;y=68+((y-68+v*q)%230);iy,ix=int(cl(y,0,H-2)),int(cl(x,0,W-2))
        if DIN[iy,ix]>3 and q>r.uniform(0,.5):im[iy,ix:ix+1+(i%3==0)]=col[i%3]
def littlespore(im,t,glow=0.,x=SPX[0],y=SPX[1],a=14):
    s=BG['spore'][a][int(t*3)%6]
    if glow>0:
        d=np.hypot(_X-x,_Y-y);k=(d<17+13*glow+2*math.sin(t*5))&(BM<.55*glow*np.clip(1.5-d/22,0,1));im[k]=np.clip(im[k]*.5+np.array([255,70,60])*.55,0,255).astype(np.uint8)
    sp2(im,s,x,y+.6*math.sin(t*1.6))
def bar(v,t,t0,val,t1=1e9,nm='FRIENDLY BACTERIA'):
    if t<t0 or t>t1:return
    y=int(lp(-40,28,ss(t,t0,t0+.18)));x0,x1=40,230;e=val<.04
    v[max(0,y-1):max(0,y+31),x0-1:x1+1]=(8,8,14);v[max(0,y):max(0,y+30),x0:x1]=(12,26,32)
    if y<4:return
    cc=(255,74,88) if e else (70,230,170);v[y:y+2,x0:x1]=cc;txt(v,(x0+7,y+5),nm,SK,(150,200,200))
    if e and int(t*4)%2==0:txt(v,(x1-6,y+5),'GONE',SK,(255,110,120),'ra')
    n=22;f=val*n
    for i in range(n):xx=x0+7+i*8;v[y+18:y+25,xx:xx+6]=(tuple(int(q*(1. if i<f-1 else .8)) for q in ((70,230,170) if val>.5 else (255,186,70)))) if i<f else (34,50,58)
def wavecurtain(im,t,t0,sp,pal=ABX,org=None):
    """falling front of drug: returns front(y) """
    if org is None:
        yf=58+(t-t0)*sp;d=yf-_Y+6*np.sin(_X/17+t*6)
    else:d=(t-t0)*sp-np.hypot(_X-org[0],_Y-org[1])
    k=LUM&(d>0)&(d<46)&(BM<np.clip(1-d/46,0,1)*.85);im[k]=(im[k]*.35+pal[2]*.70).clip(0,255).astype(np.uint8);k=LUM&(d>0)&(d<4);im[k]=pal[3];k=LUM&(d>1)&(d<2.4);im[k]=pal[4]
def beads(im,t,t0,pal,n=40,v0=(90,170),seed=7,top=62,ybot=302,fade=9.):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(24,254);v=r.uniform(*v0);w=r.uniform(0,1.1);q=t-t0-w
        if q<0:continue
        y=top+(q*v)%(ybot-top+20);iy,ix=int(cl(y,0,H-1)),int(cl(x,0,W-1))
        if LUM[iy,ix] and DIN[iy,ix]>4:bl(im,x+3*math.sin(t*3+i),y,2.6+(i%3)*.7,pal)
# ------------------------------------------------ body
SKN=BD['skin']['im'].copy();SKM=BD['skin']['m'];lum_=(SKN@np.array([.3,.59,.11]))/255.
cloth=(_Y>424+2*np.sin(_X/40))&SKM;wv=np.clip(.10+.74*lum_+.10*np.sin(_X/9+_Y/60+noise(H,W,14,3)),0,.99);SKN[cloth]=ramp(wv,hx('06201f 0c3a38 14605a 1f8a7e 46b8a4 9ae4d0'),.7)[cloth]
k=cloth&(_Y<434+2*np.sin(_X/40));SKN[k]=ramp(np.clip(wv+.16,0,.99),hx('06201f 0c3a38 14605a 1f8a7e 46b8a4 9ae4d0'),.7)[k];k=cloth&(np.abs(_Y-(434+2*np.sin(_X/40)))<1);SKN[k]=(4,20,22);k=(np.abs(_Y-(424+2*np.sin(_X/40)))<1)&SKM;SKN[k]=(4,20,22)
q=np.hypot((_X-150)/4.2,(_Y-374)/5.5);k=q<1.5;SKN[k]=ramp(np.clip(.42-.34*(1-q/1.5)+.18*((_Y-374)>3),0,.99),hx('3a1212 6a2a20 a4543a d08658 eeac82'),.6)[k]
acc=np.where(SKM,.10+.34*lum_**1.2,0.)
for sx in(-1,1):
    for i in range(10):
        y=46+i*19;w=(44+i*7 if i<7 else 92-(i-6)*7);S.tubeden(acc,_X,_Y,bez([(150+sx*7,y),(150+sx*w*.7,y-16),(150+sx*(w+16),y+20),(150+sx*(w+4),y+46+i*2)],18),3.6,.34)
S.spine(acc,_X,_Y,150,20,440,1.)
XRI=ramp(np.clip(acc*1.05,0,.99),hx('05060e 0a1020 101b34 1a2b4e 294168 446490 7098bc a8c8dc'),.8);XRI[~SKM]=0
BGB=bgd('080b16 0e1526 16223a 20314f',4,(150,220,130))
WL=BD['lung']['m'];DST={}
infn=noise(H,W,9,31)
def patch(k):return WL&((np.hypot((_X-98)/34,(_Y-134)/33)+.09*infn)<k)
def body(t,open_=1.,org=(150,262,262),sick=1.,gutdim=0.,gutglow=0.,ring=None,ringpal=ABX):
    im=BGB.copy();im[SKM]=SKN[SKM];o=cv2.dilate(SKM.astype(np.uint8),np.ones((3,3)))>0;im[o&~SKM]=(20,3,10)
    if open_>0:
        r=open_*170;d=(((_X-150)/106)**4+((_Y-org[1])/org[2])**4)**.25*170;w=SKM&(np.clip((r-d)/26,0,1)>BM);J=XRI.copy();br=1+.012*math.sin(t*3.4)
        L=BD['lung'];hh=slice(0,220);a=L['im'][hh];m=L['m'][hh];sub=J[hh];put(sub,a,m,150,110,br);
        if sick>0:
            p=patch(sick)[hh];q=p&(BM[hh]<.93);z=BD['lungsick']['im'][hh];y_=ramp(np.clip((z@np.array([.3,.59,.11]))/255*.95+.06,0,.99),hx('1c1206 463010 7c5a1c b48c34 dcc060 f6ecaa'),.7);sub[q]=y_[q];e=p&~(cv2.erode(p.astype(np.uint8),np.ones((3,3)))>0);sub[e]=(90,20,16)
            r_=np.random.default_rng(6)
            for i in range(26):
                x,y=98+r_.normal(0,16),134+r_.normal(0,15);
                if patch(max(0,sick-.12))[int(y),int(x)]:
                    x+=1.5*math.sin(t*4+i);y+=1.5*math.cos(t*3.3+i*2)
                    for s in(-1.7,1.7):bl(J,x+s,y+s*.4,2.0,hx('3a0a30 7a1c58 c43c84 ff84b4 ffd8e8'),(24,2,20))
        g=BD['gut'];gi=g['im']
        if gutdim>0:gi=np.where(g['m'][...,None],grey(gi,gutdim),gi).astype(np.uint8);gi=(gi*(1-.35*gutdim)).astype(np.uint8)
        sh=np.roll(np.roll(g['m'],4,0),3,1)&~g['m']&SKM;J[sh]=(J[sh]*.4).astype(np.uint8);J[g['m']]=gi[g['m']]
        if gutglow>0:
            col=np.isin(g['pid'],[i for i,n in enumerate(g['names']) if any(s in n for s in('colon','caecum','rectum','valve'))]);
            z=(_Y*.05-_X*.02+t*2.2)%1;k=col&(BM<.55*gutglow*(.45+.55*(z<.45)));J[k]=np.clip(J[k]*.45+np.array([255,206,70])*.6,0,255).astype(np.uint8)
        if ring is not None and ring[2]>0:
            d2=np.hypot(_X-ring[0],_Y-ring[1])-ring[2];k=SKM&(d2<0)&(d2>-30)&(BM<np.clip(1+d2/30,0,1)*.8);J[k]=np.clip(J[k]*.45+ringpal[2]*.65,0,255).astype(np.uint8);k=SKM&(np.abs(d2)<2.6)&(BM<.55);J[k]=ringpal[3]
        im[w]=J[w];ed=SKM&(np.abs(d-r)<2.2)&(BM<.7);im[ed]=(255,214,170) if open_<1 else im[ed]
    return im
def capsule(im,x,y,t,kind='cap1',spin=5.,a0=0):sp2(im,MA[kind][int(a0+t*spin)%16],x,y)
# ------------------------------------------------ macro spore
SHm=MA['shell'][...,3]>0;SHc=MA['shell'][...,:3];CXS,CYS=150,226
MBG=bgd('0b0716 170e28 261a3e 3a2a58 54407a',12,(120,170,90))
def macro_bg(t,friends=1.,wh=0.):
    im=MBG.copy()
    if friends>0:
        for k,a,x,y,ph in(('teal',0,34,70,0),('lil',1,262,84,1),('green',2,20,214,2),('pink',1,282,214,3),('gold',1,40,372,4),('blue',2,252,372,5),('green',1,150,62,2.4),('lil',0,150,410,1.5),('teal',3,276,300,3.3),('pink',2,92,424,.7)):
            sp2(im,MA['big'][k][a][int(t*5+ph)%4],x+3*math.sin(t*1.7+ph),y+3*math.cos(t*1.4+ph),friends,wh)
    return im
def spore(im,t,win=0.,crack=0.,glow=.5,x=CXS,y=CYS,sc=1.,hit=0.):
    a=SHc.copy();m=SHm.copy()
    if win>0:
        q=MA['win']&(BM<win);a[q]=MA['layers'][q];q=MA['core']&(BM<win);f=MA['coref'][int(t*(4+14*glow))%12];z=np.clip(f[q]*(.45+.65*glow+.12*math.sin(t*3)),0,255).astype(np.uint8);a[q]=z
        if win>.9:a[MA['winring']]=(8,6,12)
    if crack>0:
        cr=MA['crack'].astype(int);im2=a
        for j in range(len(cr)-1):
            if crack*7>j:p,q=tuple(int(v) for v in cr[j]),tuple(int(v) for v in cr[j+1]);cv2.line(im2,p,q,(10,4,10),5);cv2.line(im2,p,q,(255,120,60),3);cv2.line(im2,p,q,(255,244,200),1)
    dx=int(round(1.5*hit*math.sin(t*70)));put(im,a,m,W/2+(x-CXS)+dx,H/2+(y-CYS)+1.6*math.sin(t*1.5),sc)
def sporesplit(im,t,k,rod):
    """halves move apart, the rod climbs out"""
    a=SHc.copy();m=SHm;sd=MA['side']
    for s in(1,0):
        pass
    L=m&sd;R=m&~sd;rot=16*k;dx=46*k
    g=np.hypot(_X-150,(_Y-226)*1.0);q=(g<120)&(BM<.75*np.clip(1.2-g/110,0,1)*min(1,k*2));im[q]=np.clip(im[q]*.4+np.array([255,96,60])*.7,0,255).astype(np.uint8)
    put(im,a,L,W/2-dx,H/2+10*k,1,rot);put(im,a,R,W/2+dx,H/2+12*k,1,-rot)
    s=MA['cdhuge'][6][int(t*7)%6];yy=226+lp(26,-14,rod)
    sp2(im,s,150+2*math.sin(t*9),yy,min(1,k*3))
    # front rims of the shell cover the lower part of the rod
    f=_Y>int(lp(150,268,rod));put(im,a,L&f,W/2-dx,H/2+10*k,1,rot);put(im,a,R&f,W/2+dx,H/2+12*k,1,-rot)
    r=np.random.default_rng(5)
    for i in range(26):
        an=r.uniform(0,6.28);v=r.uniform(60,230);q=k*.6;x=150+math.cos(an)*(40+v*q);y=226+math.sin(an)*(40+v*q)+120*q*q;h=r.integers(2,6)
        if k<.98:cv2.rectangle(im,(int(x),int(y)),(int(x+h),int(y+h*.7)),(138,132,156),-1);cv2.rectangle(im,(int(x),int(y)),(int(x+h),int(y+h*.7)),(12,9,18),1)
# ------------------------------------------------ C. diff family
r=np.random.default_rng(33);CDP=[(SPX[0]-16,268,3)]
while len(CDP)<32:
    x,y=r.uniform(34,240),r.uniform(96,286)
    if DIN[int(y),int(x)]>14 and all(math.hypot(x-a,y-b)>25 for a,b,_ in CDP):CDP.append((x,y,int(r.integers(16))))
CDP[1:]=sorted(CDP[1:],key=lambda p:math.hypot(p[0]-SPX[0],p[1]-SPX[1]))
def cdq(i):return BG['cd' if i%4==3 else 'cdn']
def family(im,t,t0,step=.30,n=32,die=None):
    for i in range(n):
        g=0 if i==0 else int(math.log2(i))+1;tb=t0+g*step
        if t<tb:continue
        x,y,a=CDP[i]
        if i:p=CDP[i-2**(g-1)];u=ss(t,tb,tb+step*.95);x,y=lp(p[0],x,u),lp(p[1],y,u)
        al=1.;wh=0.
        if die is not None:
            q=t-die(i,x,y)
            if q>.34:continue
            if q>0:wh=.8 if q<.1 else .4;al=1-max(0,q-.08)/.26
        ph=i*1.7;sp2(im,cdq(i)[(a+int(round(math.sin(t*2.2+ph))))%16][int(t*8+ph)%6],x+2*math.sin(t*2.6+ph),y+2*math.cos(t*2.2+ph),al,wh)
# ------------------------------------------------ poison, water, plaques
FY=lambda x:304+5*math.sin(x/31+.6)+2.5*math.sin(x/13)
GUN=[(62,250,1),(112,240,3),(170,252,15),(216,236,2)]
def sickmap(q):return np.clip(q*1.5-np.minimum.reduce([np.hypot(_X-g[0],(_Y-306)*.9) for g in GUN])/150,0,1)
_sm=np.minimum.reduce([np.hypot(_X-g[0],(_Y-306)*.9) for g in GUN])/150
def sickroom(q):
    if q>=1:return RS.copy()
    im=RH.copy();k=np.clip(q*2.4-_sm,0,1)>BM;im[k]=RS[k];return im
def toxins(im,t,t0,pal,off,n=34,t1=1e9):
    n*=2
    for i in range(n):
        g=GUN[((i%2)*2+off)%4];w=i*.024
        q=(t-t0-w)
        if q<0:continue
        q=(q*1.5)%1.55
        if t-q/1.5>t1:continue
        x0,y0=g[0],g[1];a=(((i*37+off*11)%23)/23-.5)*1.3+math.pi/2;L=58
        x=x0+math.cos(a)*L*q*1.0+2*math.sin(t*9+i);y=y0+8+math.sin(a)*L*min(q,1.05)
        if q>1.05:
            u=(q-1.05)/.5
            for s_ in(-1,1):
                for w_ in(.5,1.):xx,yy=int(x+s_*w_*13*u),int(y-(16*w_*u-26*u*u));im[yy-1:yy+1,xx-1:xx+1]=pal[2+(w_>.7)]
            continue
        bl(im,x-1.8,y,3.1,pal);bl(im,x+2.,y+1.2,2.5,pal);bl(im,x+.2,y-2.2,2.3,pal)
def water(im,t,lev):
    """lev 0..1 : pool depth in the lumen"""
    if lev<=0:return
    ys=302-150*lev+2.6*np.sin(_X/15+t*3.2)+1.6*np.sin(_X/7-t*4.1);k=LUM&(_Y>ys);g=.52+.10*np.sin(_Y/6+np.sin(_X/21+t*1.4)*2.2+t*2);b=ramp(np.clip(g-.0014*(_Y-ys)*1.4,0,.99),WAT,.8);im[k]=(im[k]*.50+b[k]*.50).astype(np.uint8);e=LUM&(np.abs(_Y-ys)<1.1);im[e]=(200,240,255);e=LUM&(_Y-ys>2)&(_Y-ys<3.4)&(BM<.5);im[e]=(120,200,250)
CRF=[(a,b) for a,b,gx,gy,d in G['CR'] if gy>.5]
def weep(im,t,t0,n=44):
    for i in range(n):
        x,y=CRF[i%len(CRF)];x=x+((i*29)%17-8)*(i%3>0)*1.3;q=(t-t0-i*.035)
        if q<0:continue
        q=(q*1.15+i*.13)%1.2;yy=FY(x)+16-90*q+34*q*q;xx=x+7*math.sin(i*2.3+q*5)*q
        rad=1.6+2.3*min(1,q*2)
        if LUM[int(yy),int(cl(xx,0,W-1))]:
            bl(im,xx,yy,rad,WAT,(6,20,44));
YP=hx('3c2808 7c5c18 bc9630 e6c858 f8e898 fffbe0')
def plaque(im,x,k,s=1.,seed=0):
    if k<=0:return
    r=np.random.default_rng(seed);y=FY(x)
    for i in range(13):
        u=r.uniform(-1,1);h=(1-u*u)*r.uniform(.25,1);bl(im,x+u*21*s*k**.5,y+3-h*20*s*k,(3.4+4.2*(1-u*u)*r.uniform(.6,1))*s*k**.6,YP,(64,26,10))
# ------------------------------------------------ pots
def potscene():
    im=ramp(np.clip(.52+.10*(1-_Y/300)+.02*noise(H,W,1,2),0,.99),hx('122a34 1c404c 2a5a66 40788299'[:27]+' 6aa0a6'),.8) if False else ramp(np.clip(.46+.22*(1-_Y/300)+.02*noise(H,W,1,2),0,.99),hx('16323c 214a55 30656f 4a868d 78adb0'),.8)
    k=((_X%36<1.2)|(_Y%36<1.2))&(_Y<330);im[k]=(24,56,64);k=((_X%36>1.2)&(_X%36<2.4)|(_Y%36>1.2)&(_Y%36<2.4))&(_Y<330);im[k]=(116,172,174)
    b=_Y>=330;im[b]=ramp(np.clip(.72-.42*(_Y-330)/190+.03*noise(H,W,1.5,4,8),0,.99),hx('3a2c30 5c4a4c 84706c b09a90 d8c6b8 f2e8dc'),.8)[b];k=(_Y>=330)&(_Y<334);im[k]=(248,240,228);k=(_Y>=342)&(_Y<345);im[k]=(66,50,54);return im
POT=potscene()
def pot(im,x,y,t,fill=1.,sl=0.):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(18,20,30);w,h=28,74;d.ellipse((x-w-6,y-5,x+w+10,y+7),fill=(70,56,58))
    d.polygon([(x-w,y-h),(x+w,y-h),(x+w-4,y),(x-w+4,y)],fill=(188,214,216),outline=ol);fy=int(y-4-44*fill)
    L=[(x-w+3,fy+int(sl*3)),(x+w-3,fy-int(sl*3)),(x+w-6,y-3),(x-w+6,y-3)];d.polygon(L,fill=(134,92,44));d.polygon([(x-w+4,fy+int(sl*3)),(x-w+13,fy+int(sl*2)),(x-w+14,y-3),(x-w+7,y-3)],fill=(170,124,66));d.polygon([(x+w-13,fy),(x+w-4,fy-int(sl*3)),(x+w-7,y-3),(x+w-14,y-3)],fill=(98,62,30));d.line([L[0],L[1]],fill=(216,172,104),width=2)
    for i in range(7):bx=x-w+11+(i*17)%(2*w-20);by=y-8-(i*13+int(t*9))%34;d.ellipse((bx-1,by-1,bx+1,by+1),fill=(196,150,86))
    d.line((x-w+5,y-h+6,x-w+8,y-6),fill=(244,252,252),width=2)
    for i in range(4):d.line((x+w-12,y-16-i*12,x+w-5,y-16-i*12),fill=(70,90,100))
    d.rectangle((x-w-4,y-h-15,x+w+4,y-h+1),fill=(222,74,60),outline=ol);d.line((x-w-3,y-h-14,x+w+3,y-h-14),fill=(255,168,144))
    for i in range(-w,w,6):d.line((x+i,y-h-11,x+i,y-h-1),fill=(156,38,38))
    im[:]=np.array(I)
def clock(im,x,y,r_,h):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(18,20,30);d.ellipse((x-r_-3+3,y-r_-3+4,x+r_+3+3,y+r_+3+4),fill=(26,60,68));d.ellipse((x-r_-3,y-r_-3,x+r_+3,y+r_+3),fill=(60,70,84),outline=ol);d.ellipse((x-r_,y-r_,x+r_,y+r_),fill=(246,241,226),outline=ol);a=h/24*2*math.pi-math.pi/2
    pts=[(x,y)]+[(x+(r_-3)*math.cos(q),y+(r_-3)*math.sin(q)) for q in np.linspace(-math.pi/2,a,40)]
    if h>.2:d.polygon(pts,fill=(255,206,110))
    for i in range(24):
        q=i/24*2*math.pi;k=(r_-(6 if i%6==0 else 3));d.line((x+k*math.cos(q),y+k*math.sin(q),x+(r_-1)*math.cos(q),y+(r_-1)*math.sin(q)),fill=ol,width=2 if i%6==0 else 1)
    d.line((x,y,x+(r_-9)*math.cos(a),y+(r_-9)*math.sin(a)),fill=(200,40,50),width=3);d.ellipse((x-3,y-3,x+3,y+3),fill=ol);im[:]=np.array(I);txt(im,(x,y+r_*.45),'24 H',SK,(60,50,66),'mm')
# ------------------------------------------------ blister pack of the first antibiotic
def blister():
    im=bgd('120a12 24141c 3a2028 563038',9,(110,190,110));I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(14,14,24);x0,y0,x1,y1=52,66,248,330
    d.rectangle((x0+7,y0+9,x1+7,y1+9),fill=(8,5,9));d.rectangle((x0,y0,x1,y1),fill=ol);im=np.array(I);k=(_X>x0+1)&(_X<x1-1)&(_Y>y0+1)&(_Y<y1-1);v=.62+.16*np.sin((_X+_Y)/38)+.05*(((_X+_Y)//3)%2)+.05*noise(H,W,2,4)-.0012*(_Y-y0);im[k]=ramp(np.clip(v,0,.99),hx('4c5868 74828f 9cabb5 c4d0d6 e8f0f2 ffffff'),.7)[k]
    for j in range(4):
        for i in range(2):
            cx,cy=x0+52+i*92,y0+36+j*63;q=np.hypot(np.maximum(np.abs(_X-cx)-18,0),_Y-cy);k=q<22;im[k]=np.clip(im[k]*.72+np.array([20,40,60])*.3,0,255).astype(np.uint8);k=(q>=20.6)&(q<22);im[k]=(40,50,66);k=(q>=19)&(q<20.4)&(_Y<cy);im[k]=(250,254,255)
            if (i,j)!=(0,0) and (i,j)!=(1,0):sp2(im,MA['cap1'][0],cx,cy)
            else:
                k=q<18;im[k]=(34,24,34);k=(q<18)&(q>15)&(BM<.6);im[k]=(120,130,140)
            for a in(-.7,.7):cv2.line(im,(cx-12,cy-15),(cx+6,cy-16),(255,255,255),2)
    return im
BLI=blister()
# ------------------------------------------------ sink
def sinkbg():
    im=ramp(np.clip(.62+.16*(1-_Y/300)+.015*noise(H,W,1,3),0,.99),hx('86a8b0 a8c4c8 c6dcdc e0eeec f6fbf8'),.8);k=((_X%44<1.4)|((_Y+10)%44<1.4));im[k]=(120,152,160);k=((_X%44>1.4)&(_X%44<2.8)|((_Y+10)%44>1.4)&((_Y+10)%44<2.8));im[k]=(252,255,255)
    q=np.hypot((_X-150)/176,(_Y-404)/66);k=(q<1)|(_Y>404);im[k]=ramp(np.clip(.80-.25*(_Y-340)/180,0,.99),hx('7a98a4 9eb8c0 c2d6da e2eeee ffffff'),.8)[k];e=(q>=.985)&(q<1.01)&(_Y<404);im[e]=(60,84,96);q2=np.hypot((_X-150)/154,(_Y-412)/52);k=q2<1;im[k]=ramp(np.clip(.22+.55*q2**3+.12*(_Y-412)/52,0,.99),hx('48687a 6a8c9a 92b0ba bcd2d6 e4f0f0'),.8)[k];e=(q2>=.985)&(q2<1.02);im[e]=(96,122,134)
    k=np.hypot((_X-150)/20,(_Y-428)/8)<1;im[k]=(26,36,46);k=(np.hypot((_X-150)/20,(_Y-428)/8)<1.25)&(np.hypot((_X-150)/20,(_Y-428)/8)>1);im[k]=(206,220,226)
    ch=hx('1a2430 3e5060 70889a a8bcc8 dceaf0 ffffff')
    for pts,rad in(([(150,-20),(150,64)],19),([(150,60),(150,92)],15)):
        d,_=polyd(_X,_Y,pts);sx=(_X-150)/rad;k=d<rad;v=.5+.42*np.cos(sx*4.6+.9)*(1-.3*np.abs(sx))-.2*sx;im[k]=ramp(np.clip(v,0,.99),ch,.6)[k];e=(d>=rad)&(d<rad+1.6);im[e]=(14,20,30)
    k=(np.abs(_Y-100)<5)&(np.abs(_X-150)<13);im[k]=(36,46,58);return im
SINK=sinkbg()
HR=HA.copy();HRm=HMk.copy();HLa=HA[:,::-1].copy();HLm=HMk[:,::-1].copy()
def handput(im,a,m,x,y,sc,rot):
    A=cv2.getRotationMatrix2D((150,150),rot,sc);A[0,2]+=x-150;A[1,2]+=y-150;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    s=np.roll(np.roll(mm,7,0),4,1)&~mm;im[s]=(im[s]*.62).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,18,18);im[mm]=aa[mm]
def stream(im,t,y0,y1,w=11):
    k=(_Y>y0)&(_Y<y1)&(np.abs(_X-150-1.2*np.sin(_Y/9-t*16))<w-1.5*np.sin(_Y/21+1));v=.52+.30*np.sin((_X-150)/2.6+np.sin(_Y/14-t*20)*1.3)+.12*np.sin(_Y/5-t*34);b=ramp(np.clip(v,0,.99),hx('3c90cc 6cb8e8 a4dcfa dcf6ff ffffff'),.8);im[k]=(im[k]*.25+b[k]*.75).astype(np.uint8)
SOAP=hx('8ea8c8 b8cee4 dcebf6 f6fcff ffffff')
def wash(t,a):
    im=SINK.copy();stream(im,t,104,236);w=math.sin(t*9)*8;w2=math.cos(t*9)*3
    handput(im,HLa,HLm,82-w,322+w2,.92,-6);stream(im,t,104,232,9);handput(im,HR,HRm,206+w,286-w2,.92,4)
    r=np.random.default_rng(9)
    for i in range(58):   # foam
        x=152+r.normal(0,42)+w*.6*(1 if i%2 else -1);y=268+r.normal(0,22);rad=r.uniform(2.5,8)*(.85+.15*math.sin(t*5+i))*ss(t,a+.1+i*.008,a+.35+i*.008)
        if rad>1.5:bl(im,x,y,rad,SOAP,(120,146,176))
    for i in range(11):   # water sheets off the hands with the spores in it
        q=(t*1.25+i*.137)%1;x=118+(i*31)%74+4*math.sin(i+q*6);y=lp(276,424,q**1.4);x=lp(x,150,cl((q-.55)/.45)**1.5)
        for j in range(3):bl(im,x+j*3-3,y-j*7,2.4,WAT[1:],(60,110,160))
        if i%2==0 and q>.02:sp2(im,BG['spore'][(i+int(t*9))%16][0],x,y,1 if q<.93 else .5)
    return im
def gelscene(t,a,b):
    im=bgd('0c1420 142434 1e384c 2e5268 467488',6,(110,240,110))
    g=.72;spore(im,t,1.,0,.45+.1*math.sin(t*2),104,296,g,0)
    # gel running over the coat
    q=ss(t,a+.35,a+.95);d=np.hypot((_X-104)/ (80),(_Y-296)/66);lim=300-70+150*q+7*np.sin(_X/8+t*1.5)+5*np.sin(_X/17)
    k=(d<1.05)&(_Y<lim)&(q>0);v=.55+.25*np.sin(_X/9+_Y/13+t*2)-.3*(d-.4);z=ramp(np.clip(v,0,.99),hx('3c8cb4 6cc0dc a8e8f0 e4ffff ffffff'),.8);kk=k&((BM<.36)|(d>.98)|(np.abs(_Y-lim)<2));im[kk]=(im[kk]*.35+z[kk]*.65).astype(np.uint8)
    I=Image.fromarray(im);dd=ImageDraw.Draw(I);ol=(14,18,30);p=5*math.sin(cl((t-a-.15)/.3)*math.pi)
    dd.rectangle((184,152,270,330),fill=(8,14,22));S.panel(dd,(180,146,264,326),(206,236,240),(250,255,255),(120,164,176),ol);dd.rectangle((184,186,260,322),fill=(132,208,226));dd.rectangle((184,186,192,322),fill=(206,244,250));dd.rectangle((250,186,260,322),fill=(84,160,184));S.panel(dd,(190,212,254,284),(246,250,248),(255,255,255),(180,196,200),ol)
    dd.rectangle((208,132,236,146),fill=(236,240,244),outline=ol);dd.rectangle((217,104+p,227,132),fill=(206,214,222),outline=ol);S.panel(dd,(176,92+p,240,106+p),(240,244,248),(255,255,255),(150,164,176),ol);dd.rectangle((170,96+p,178,112+p),fill=(226,232,238),outline=ol)
    for i in range(6):bx=200+(i*23)%52;by=316-(i*31+int(t*14))%124;dd.ellipse((bx-2,by-2,bx+2,by+2),outline=(230,252,255))
    im=np.array(I);txt(im,(222,232),'ALCOHOL',SK,(20,90,130),'mm');txt(im,(222,246),'HAND GEL',SK,(20,90,130),'mm');cv2.rectangle(im,(218,256),(226,276),(60,160,200),-1);cv2.rectangle(im,(212,262),(232,270),(60,160,200),-1)
    for i in range(12):
        q=(t-a-.22-i*.045)/.32
        if 0<q<1:bl(im,lp(173,122,q),lp(112,238,q*q),4.2,hx('3c8cb4 6cc0dc a8e8f0 e4ffff ffffff'),(20,60,90))
    return im
# ------------------------------------------------ the film
BX,BY=146,150
def frame(t):
    t=float(t)
    if t<c['go']:      # pill hits, everything dies, one spore is left
        s=.20;im=RH.copy();die=lambda x,y:s+math.hypot(x-BX,y-BY)/430
        bugs(im,t,die,(BX,BY));debris(im,t,s+.1,90);littlespore(im,t,ss(t,.9,1.5))
        q=t-s
        if q<0:capsule(im,BX,lp(56,BY,(t/s)**.7),t,'cap1',26,2)
        else:
            wavecurtain(im,t,s,430,ABX,(BX,BY))
            for sgn in(-1,1):
                if q<.9:ix=(int(q*20)*sgn)%16;z=MA['cap1'][ix].copy();g_=np.mgrid[0:92,0:92]-46;pr=(g_[1]*math.cos(ix*math.pi/8)+g_[0]*math.sin(ix*math.pi/8))*sgn<-1;z[pr]=0;sp2(im,z,BX+sgn*(4+150*q),BY-70*q+330*q*q,1-max(0,q-.6)/.3)
            r=np.random.default_rng(8)
            for i in range(54):
                a=r.uniform(0,6.28);v_=r.uniform(90,330);x,y=BX+math.cos(a)*v_*q,BY+math.sin(a)*v_*q+90*q*q
                if q<.8 and 12<x<270 and 64<y<302:bl(im,x,y,2.4+(i%3)*.8,ABX)
        dx,dy=shake(q,8);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(142,216,1.12)),(c['gave'],(142,222,1.14)),(c['how']-.1,(212,276,1.75)),(c['how']+.3,(226,284,2.15)),(c['go'],(228,284,2.25))]),(dx,dy,0))])
        if 0<=q<.2:v=flash(v,q)
        bar(v,t,.02,cl(1-(q/.55)) if q>0 else 1.,c['gave']+.2)
        LB(v,t,.12,c['gave']-.05,'HE TOOK AN','ANTIBIOTIC',None,CY);LB(v,t,c['gave'],c['go']-.05,'GAVE HIM AN','INFECTION. HOW?')
    elif t<c['crowd']: # into the man
        a=c['go'];o=ss(t,a+.10,a+.70);im=body(t,o,(150,350,176),0.);L=c['crowd']-a;v,p=view(im,*keys(t,[(a,(150,240,1.12)),(a+.45*L,(150,290,1.22)),(c['crowd'],(222,352,3.4))]));LB(v,t,a+.08,c['crowd']-.12,'INSIDE','HIS GUT',None,GRN)
    elif t<c['one']-.02:  # crowded
        a=c['crowd'];im=RH.copy();littlespore(im,t,.35*ss(t,c['corner'],c['corner']+.3));bugs(im,t)
        # a stranger tries to get a seat and is pushed out
        q=(t-c['seat'])/1.1
        if 0<q<1.4:
            u=min(q,1.);y=44+62*math.sin(min(1,u)*math.pi)**.6;sp2(im,cv2.resize(MA['big']['teal'][1][int(t*14)%4],(66,66),interpolation=0),150+5*math.sin(t*34),y,1,.45)
        v,p=view(im,*keys(t,[(a,(150,190,2.0)),(a+.6,(140,196,1.22)),(c['friendly']-.05,(140,200,1.20)),(c['friendly']+.45,(92,226,2.05)),(c['seat']-.45,(186,208,2.05)),(c['seat']+.1,(142,196,1.16)),(c['corner'],(146,214,1.12)),(c['one']+.1,(220,274,1.9))]));bar(v,t,a+.25,1.,c['one']-.1);LB(v,t,a+.1,c['friendly']-.05,'CROWDED','',None,GRN);LB(v,t,c['friendly'],c['seat']-.05,'FRIENDLY BACTERIA','PACKED IN TIGHT',None,GRN);LB(v,t,c['seat'],c['corner']-.05,'NOT ONE','FREE SEAT',None,GRN);LB(v,t,c['corner'],c['one']-.05,'IN THE CORNER','',p(*SPX),RED)
    elif t<c['then']:  # the sleeping spore
        a=c['one'];im=macro_bg(t);w=ss(t,c['asleep']-.15,c['asleep']+.3);spore(im,t,w,0,.22+.12*math.sin(t*2.2));v,p=view(im,*keys(t,[(a,(150,236,1.55)),(a+.45,(150,232,1.16)),(c['then'],(152,230,1.24))]));LB(v,t,a+.08,c['asleep']-.05,'ONE SPORE','',p(110,190),RED);LB(v,t,c['asleep'],c['then']-.05,'FAST ASLEEP','',p(158,228),RED)
    elif t<c['gut']:   # the drug works in the chest
        a=c['then'];b=a+.55;h=c['chest'];im=body(t,1.,sick=1.18*(1-ss(t,h+.35,h+1.35)),ring=(150,236,(t-b)*210 if t>b else 0));
        if t<b:capsule(im,150,lp(-10,236,((t-a)/(b-a))**1.3),t,'cap1b',14)
        elif t<b+.9:
            r=np.random.default_rng(4)
            for i in range(34):
                q=(t-b)*1.1;an=r.uniform(-2.9,-.25);R=q*r.uniform(70,190);bl(im,150+math.cos(an)*R*.7,236+math.sin(an)*R,2.4,ABX)
        for i in range(16):
            q=((t-h)*.9+i/16)%1
            if t>h-.1:x=lp(150,72+(i*37)%62,ss(q,0,.7));y=lp(118,106+(i*23)%60,q);bl(im,x,y,2.4,ABX)
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(b,(150,230,1.14)),(h+.1,(122,150,1.62)),(c['gut']-.25,(118,150,1.70)),(c['gut'],(150,250,1.4))]));LB(v,t,a+.08,h-.05,'THE ANTIBIOTIC','ARRIVES',None,CY);LB(v,t,h,c['gut']-.05,'IT CLEARS','HIS CHEST',p(98,136),GRN)
    elif t<c['spore']: # and in the gut
        a=c['gut'];z=a+.42;L=c['spore']-z;sp=250/max(.6,L*.62);t0=z+.12
        if t<z:im=body(t,1.,sick=0.,ring=(150,200,40+(t-a)*420));v,p=view(im,*keys(t,[(a,(150,290,1.35)),(z,(176,340,2.3))]))
        else:
            im=RH.copy();die=lambda x,y:t0+(y-60)/sp;littlespore(im,t,0);bugs(im,t,die);debris(im,t,t0+.3,70);wavecurtain(im,t,t0,sp);beads(im,t,t0-.1,ABX,46);v,p=view(im,*keys(t,[(z,(146,200,1.2)),(c['spore'],(146,214,1.12))]));bar(v,t,z-1,cl(1-(t-t0)*sp/235))
        LB(v,t,a+.08,c['spore']-.05,'IT CLEARS','HIS GUT TOO')
    elif t<c['empty']: # armour
        a=c['spore'];im=macro_bg(t,cl(1-(t-a)/.7),.5);r=np.random.default_rng(14);hit=0
        F=[]
        for i in range(64):
            an=r.uniform(-3.05,-.1);t0=a-.3+r.uniform(0,1)*(c['empty']-a+.1);q=(t-t0)/.42;ex,ey=150+math.cos(an)*100,226+math.sin(an)*84
            if q<0 or q>2:continue
            if q<1:x,y=lp(150+math.cos(an)*280,ex,q),lp(226+math.sin(an)*260-40,ey,q)
            else:u=q-1;x,y=ex+math.cos(an)*60*u+(30 if i%2 else -30)*u,ey+math.sin(an)*50*u+90*u*u;hit=max(hit,1-u*4)
            F.append((x,y,q,ex,ey))
        spore(im,t,1-ss(t,a,a+.2) if t<c['notice'] else ss(t,c['notice'],c['notice']+.25),0,.25+.08*math.sin(t*2),hit=.5*hit)
        for x,y,q,ex,ey in F:
            if q<1 or q<1.8:bl(im,x,y,4.2,ABX,(6,20,50))
            if 1<=q<1.35:
                R=int(3+(q-1)*34);cv2.ellipse(im,(int(ex),int(ey)),(R,R),0,0,360,(230,250,255),1);im[int(ey)-1:int(ey)+2,int(ex)-1:int(ex)+2]=(255,255,255)
        v,p=view(im,*keys(t,[(a,(150,226,1.45)),(a+.5,(150,226,1.18)),(c['notice'],(150,226,1.22)),(c['empty'],(154,228,1.42))]));LB(v,t,a+.08,c['armour']-.05,'THE SPORE?','',p(116,180),RED);LB(v,t,c['armour'],c['notice']-.05,'IT HAS ARMOUR','',p(96,190),(120,110,150));LB(v,t,c['notice'],c['empty']-.05,"IT DOESN'T",'EVEN NOTICE',p(158,228),RED)
    elif t<c['wake']:  # empty room
        a=c['empty'];im=RC.copy();debris(im,t,a-3,60);littlespore(im,t,ss(t,a+.3,c['wake']));v,p=view(im,*keys(t,[(a,(140,200,1.12)),(a+.5,(142,206,1.13)),(c['wake'],(206,262,1.7))]));bar(v,t,a-1,0.);LB(v,t,a+.08,c['wake']-.05,'NOW THE PLACE','IS EMPTY',None,CY)
    elif t<c['multi']: # wakes
        a=c['wake'];L=c['multi']-a;k0=a+min(.55,L*.5);im=macro_bg(t,0);r_=t
        if t<k0:spore(im,t,1-ss(t,a+.1,a+.3),cl((t-a-.12)/(k0-a-.12)),ss(t,a,k0),hit=1.2*ss(t,a+.1,k0))
        else:sporesplit(im,t,ss(t,k0,k0+.45),ss(t,k0+.05,k0+.6))
        dx,dy=shake(t-k0,7);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,226,1.30)),(k0,(150,226,1.42)),(k0+.4,(150,222,1.12)),(c['multi'],(150,220,1.12))]),(dx,dy,0))]);v=flash(v,t-k0+.09) if 0<=t-k0<.12 else v;LB(v,t,a+.05,c['multi']-.05,'C. DIFFICILE','WAKES UP')
    elif t<c['spray']: # multiplies
        a=c['multi'];L=c['spray']-a;im=RH.copy();debris(im,t,a-4,40);littlespore(im,t,.6);family(im,t,a+.02,min(.30,L/6.2));n=min(32,2**int(cl((t-a)/min(.30,L/6.2),0,5)));v,p=view(im,*keys(t,[(a,(206,258,1.75)),(a+L*.75,(142,206,1.13)),(c['spray'],(142,214,1.14))]));LB(v,t,a+.05,c['spray']-.05,'IT MULTIPLIES','AND MULTIPLIES')
    elif t<c['weep']:  # toxins
        a=c['spray'];q=cl((t-a-.35)/(c['weep']-a-.35));im=sickroom(q*.98);littlespore(im,t,.4)
        for i,(x,y,an) in enumerate(GUN):sp2(im,BG['cdn'][(an*0+4+(-1,0,1,0)[i])%16][int(t*12+i)%6],x+1.5*math.sin(t*22+i),y-12-2.4*abs(math.sin(t*9+i)))
        for i in range(9):x,y,an=CDP[(i*3+4)%32];y=70+(y-96)*.6;sp2(im,cdq(i)[an][int(t*7+i)%6],x+3*math.sin(t*2+i),y+3*math.cos(t*2.2+i))
        toxins(im,t,a+.1,TA,0,30);toxins(im,t,max(a+.45,c['tb']-.25),TB,1,30)
        v,p=view(im,*keys(t,[(a,(142,220,1.16)),(a+.55,(124,262,1.52)),(c['tb'],(128,266,1.56)),(c['tb']+.4,(158,266,1.56)),(c['weep'],(150,262,1.45))]));LB(v,t,a+.08,c['ta']-.05,'IT SPRAYS','POISON');LB(v,t,c['ta'],c['tb']-.05,'TOXIN A','',p(168,280),(120,176,24));LB(v,t,c['tb'],c['weep']-.05,'TOXIN B','',p(112,276),(224,132,24))
    elif t<c['yellow']: # weeps
        a=c['weep'];L=c['yellow']-a;im=RS.copy();lev=.12+.70*cl((t-a)/L);
        for i in range(14):x,y,an=CDP[i];sp2(im,cdq(i)[(an+int(math.sin(t*2+i)*1.3))%16][int(t*7+i)%6],x+4*math.sin(t*1.6+i),y+4*math.cos(t*1.9+i)-8)
        water(im,t,lev);weep(im,t,a-.4);
        for i,x in enumerate((74,150,214)):plaque(im,x,ss(t,a+L*.62+.08*i,c['yellow']+.1),.8,i)
        v,p=view(im,*keys(t,[(a,(150,270,1.5)),(a+.5,(146,262,1.34)),(c['yellow'],(146,240,1.16))]));LB(v,t,a+.08,c['yellow']-.05,'THE WALL','WEEPS WATER',p(116,262),CY)
    elif t<c['one2']:  # endoscope view, plaques, then the tempting answer
        a=c['yellow'];s=c['side'];k=cl((t-a+.05)/max(.8,(s-a)*.85));im=TU[1+min(11,int(k*12))].copy();w=noise_w(t);v,p=view(im,150+4*math.sin(t*1.3),226+4*math.cos(t*1.1),lp(1.12,1.36,cl((t-a)/(c['one2']-a))));
        r_=np.hypot(np.arange(VW)[None]-VW/2,(np.arange(VH)[:,None]-218)*.86);v[(r_>150)&(BM[:VH,:VW]<np.clip((r_-150)/40,0,1))]=(6,3,8)
        LB(v,t,a+.08,s-.05,'YELLOW PATCHES','ON THE BOWEL WALL',None,GOLD)
        if t>s:v=(v*lp(1,.42,ss(t,s,s+.15))).astype(np.uint8);card(v,t-s,'JUST A','SIDE EFFECT?',150)
    elif t<c['stop']:  # count them
        a=c['one2'];h=c['three'];im=POT.copy();x3=lp(-60,150,0)
        clock(im,150,212,34,24*cl((t-a)/(c['test']-a)) if t<c['test'] else 24)
        T0=[a+.05,a+.45,h+.02];XS=[72,150,228]
        for i in range(3):
            if t>T0[i]:
                q=ss(t,T0[i],T0[i]+.22);y=int(lp(60,356,q**2));sl=math.exp(-max(0,t-T0[i]-.2)*3.2)*math.sin((t-T0[i])*17);pot(im,XS[i],y,t,.62+.09*i,sl)
        qh=t-h-.22;dx,dy=shake(qh,6);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,252,1.10)),(h,(150,252,1.10)),(c['test'],(150,256,1.12)),(c['stop'],(150,262,1.16))]),(dx,dy,0))])
        z=card(v,t-a+.3,'JUST A','SIDE EFFECT?',56)
        if t>h:cross(v,t-h-.22,*z)
        LB(v,t,a+.08,h-.05,'ONE OR TWO?','MAYBE',None,GOLD);LB(v,t,h,c['test']-.05,'THREE OR MORE','IN ONE DAY?');LB(v,t,c['test'],c['stop']-.05,'TEST FOR','C. DIFFICILE');edge(v,(224,30,50)) if t>h+.2 and int(t*5)%2==0 else 0
    elif t<c['give']:  # stop the first one
        a=c['stop'];im=BLI.copy();q=ss(t,a+.05,a+.4);
        v,p=view(im,*keys(t,[(a,(150,250,1.30)),(a+.4,(150,236,1.12)),(c['give'],(150,232,1.18))]))
        if t<a+.5:pass
        x,y=p(150,198);cross(v,t-a-.38,x-78,y-96,156,192);LB(v,t,a+.06,c['give']-.05,'STOP THE FIRST','ONE, IF YOU CAN',None,RED)
    elif t<c['wash']:  # the one that stays in the gut
        a=c['give'];w=c['works'];z=lp(w,c['wash'],.30)
        if t<z:
            im=body(t,1.,sick=0.,gutdim=.35*(1-ss(t,w-.1,w+.3)),gutglow=ss(t,a+.45,w+.1));q=cl((t-a)/.5)
            if q<1:capsule(im,150,lp(-10,300,q**1.3),t,'cap2b',12,3)
            else:
                P=[(98,400),(92,330),(96,276),(120,290),(170,250),(214,220),(232,300),(222,380),(176,410)]
                for i in range(16):
                    u=((t-a-.5)*.55+i/16)%1*(len(P)-1);j=int(u);f=u-j;bl(im,lp(P[j][0],P[j+1][0],f)+3*math.sin(i*2),lp(P[j][1],P[j+1][1],f)+3*math.cos(i*3),3.2,AB2,(60,30,4))
            v,p=view(im,*keys(t,[(a,(150,240,1.12)),(a+.55,(160,320,1.36)),(z,(170,326,1.6))]))
        else:
            q=cl((t-z)/(c['wash']-z));sp=250/max(.4,(c['wash']-z)*.7);im=RS.copy();k=np.clip(q*1.5-.1,0,1)>BM;im[k]=RH[k];water(im,t,.55*(1-ss(q,0,.8)));family(im,t,t-9,.3,20,lambda i,x,y:z+.05+(y-60)/sp);beads(im,t,z-.7,AB2,54,(110,190));wavecurtain(im,t,z,sp,AB2);littlespore(im,t,.1);v,p=view(im,*keys(t,[(z,(146,214,1.20)),(c['wash'],(146,214,1.12))]))
        LB(v,t,a+.08,c['wash']-.05,'FIDAXOMICIN','WORKS IN THE GUT',None,GOLD)
    elif t<c['alco']:
        a=c['wash'];im=wash(t,a);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['alco'],(150,268,1.26))]));LB(v,t,a+.08,c['alco']-.05,'SOAP + WATER','WASHES SPORES OFF',None,CY)
    elif t<c['job']:
        a=c['alco'];b=c['wont'];im=gelscene(t,a,b);v,p=view(im,*keys(t,[(a,(150,232,1.10)),(c['job'],(151,240,1.15))]));x0,y0=p(176,92);x1,y1=p(264,326);cross(v,t-b-.05,x0,y0,x1-x0,y1-y0);LB(v,t,a+.08,c['job']-.05,"ALCOHOL GEL WON'T"[:17],'KILL A SPORE')
    elif t<c['wrong']:
        a=c['job'];im=body(t,1.,sick=0.);v,p=view(im,*keys(t,[(a,(130,170,1.5)),(c['wrong'],(128,160,1.36))]));
        LB(v,t,a+.08,c['wrong']-.05,'IT DID ITS JOB','CHEST IS CLEAR',p(104,150),GRN)
    else:              # wrong room, and back to the crowd
        a=c['wrong'];e=c['emptied'];x=DUR-.42;im=RH.copy();sp=520
        if t<x:die=lambda X,Y:e-.05+(Y-60)/sp;bugs(im,t,die);debris(im,t,e+.2,70);littlespore(im,t,ss(t,e+.5,e+1.1))
        else:littlespore(im,t,0);bugs(im,t,None,None,x)
        if t<x:wavecurtain(im,t,e-.05,sp)
        if t>DUR-.12:capsule(im,BX,lp(40,56,(t-DUR+.12)/.12),t-DUR,'cap1',26,2)
        v,p=view(im,*keys(t,[(a,(142,206,1.13)),(e+.4,(142,214,1.13)),(x-.1,(168,232,1.26)),(DUR-.08,(142,216,1.12))]));bar(v,t,a-1,cl(1-(t-e+.05)*sp/235) if t<x else ss(t,x,DUR-.06));LB(v,t,a+.08,DUR-.16,'IT EMPTIED','THE WRONG ROOM')
    return cuts(v,t,c,['go','crowd','one','then','spore','empty','wake','multi','spray','weep','yellow','one2','stop','give','wash','alco','job','wrong',C['gut']+.42,lp(c['works'],c['wash'],.30)])
def noise_w(t):return 0
if __name__=='__main__':main('cdiff',frame,DUR,sys.argv)
