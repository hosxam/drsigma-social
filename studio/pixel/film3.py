import sys,subprocess,json
from art import *
import micro as M, sets as S
import cv2
from PIL import Image,ImageDraw,ImageFont
W,H=300,520;VW,VH=270,480;FPS=30;DUR=54.4;N=int(DUR*FPS)
cl=lambda x,a=0.,b=1.:min(b,max(a,x));ss=lambda t,a,b:(lambda k:k*k*(3-2*k))(cl((t-a)/(b-a)));lp=lambda a,b,k:a+(b-a)*k
VT=lambda s:ImageFont.truetype('vt.ttf',s);SK=ImageFont.truetype('silk.ttf',8)
# ---- assets
BED,LINE,PX=S.bedside();CH=S.chest();AB=S.abdomen();ST=M.static()
IA=M.interior(M.MUS);M.organelles(IA);ID=M.interior(M.MUSD,line=(16,8,20));M.organelles(ID,True)
Y,X=np.mgrid[0:H,0:W].astype(float);BM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];LOW=Y>=M.MEM
mem=np.zeros((H,W,3),np.uint8);mem[:]=(1,2,3);M.membrane(mem);MK=(mem!=(1,2,3)).any(-1)
RB=[M.rbc(),M.rbc(lev=1)];K=M.kion();INS=M.insulin()
KC,KF,KD=S.kclose();HB,HF=S.BK['heart'],S.BK['fib']
_fy=np.clip((np.arange(420)-335)/80,0,1)[:,None]
def hput(im,a,m,dx=0,dy=0):
    x0,y0=15+dx,38+dy;h=min(H-y0,420);k=m[:h]&(np.tile(B8+.5,(60,40))[:h,:270]>=_fy[:h]);q=im[y0:y0+h,x0:x0+270];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;q[o]=(8,4,10);q[k]=a[:h][k]
rg=np.random.default_rng(5)
rb=[dict(x=rg.uniform(0,W),y=rg.uniform(M.LUM[0]+8,M.LUM[1]-8),l=int(i<26),k=rg.integers(8),v=rg.uniform(34,48)*(0.72 if i<26 else 1),p=rg.uniform(0,9)) for i in range(62)]
def ecg(T,mode):
    G=lambda c,w,a,p:a*math.exp(-((p-c)**2)/(2*w*w));
    if mode=='fib':return .34*math.sin(T*33)*math.sin(T*5.3+1)+.22*math.sin(T*47+2)+.12*math.sin(T*71)
    if mode=='vt':return .85*math.sin(T*25)*(.5+.5*abs(math.sin(T*3.3)))
    p=(T*1.7)%1.;v=G(.18,.03,.12,p)+G(.29,.012,-.12,p)+G(.31,.013,1,p)+G(.34,.013,-.28,p)
    return v+(G(.56,.05,.30,p) if mode=='n' else G(.52,.05,.05,p)+G(.72,.05,.24,p)-(.10 if .37<p<.5 else 0))
def trace(im,x0,y0,x1,y1,t,modef,col,amp,span=1.7,lw=2):
    pts=[];w=x1-x0
    for i in range(w):
        T=t-(w-i)/w*span;pts.append((x0+i,int(round((y0+y1)/2-amp*(ecg(T,modef(T))-.18)))))
    cv2.polylines(im,[np.array(pts,np.int32)],False,tuple(int(c*.45) for c in col),lw+1);cv2.polylines(im,[np.array(pts,np.int32)],False,col,1)
def txt(im,xy,s,f,col,anchor='la',ol=None):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1'
    if ol is not None:
        for a,b in((-1,0),(1,0),(0,-1),(0,1),(1,1)):d.text((xy[0]+a,xy[1]+b),s,font=f,fill=ol,anchor=anchor)
    d.text(xy,s,font=f,fill=col,anchor=anchor);im[:]=np.array(I)
CREAM=np.where((BM[:VH,:VW]>.5)[...,None],np.array([246,241,226]),np.array([238,231,212])).astype(np.uint8)
def label(v,t,t0,t1,a,b,x,y,ptr=None,acc=(20,150,138),big=False):
    if t<t0 or t>t1:return
    f=VT(32);d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(max(d.textlength(a,font=f),d.textlength(b,font=f)))+14;h=60 if b else 34;x=14;y=min(y,366) if y>200 else y;u=ss(t,t0,t0+.13)*(1-ss(t,t1-.1,t1));hh_=max(3,int(h*u));y0=y+(h-hh_)//2
    if ptr is not None:
        px,py=ptr;q=ss(t,t0+.08,t0+.28)*(1-ss(t,t1-.12,t1));lx=int(cl(px,x+6,x+w-6));e=y0 if py<y else y0+hh_;yy=int(lp(e,py,q));lo,hi=sorted((e,yy));
        if lx!=px:
            cv2.line(v,(lx,e),(int(lp(lx,px,q)),yy),(18,16,24),3);cv2.line(v,(lx,e),(int(lp(lx,px,q)),yy),(246,241,226),1)
        else:v[lo:hi,lx-1:lx+2]=(18,16,24);v[lo:hi,lx]=(246,241,226)
        if q>.95:v[py-3:py+4,px-3:px+4]=(18,16,24);v[py-2:py+3,px-2:px+3]=(246,241,226);v[py-1:py+2,px-1:px+2]=acc
    v[y0+3:y0+hh_+3,x+3:x+w+3]=(14,12,20);v[y0-1:y0+hh_+1,x-1:x+w+1]=(18,16,24);v[y0:y0+hh_,x:x+w]=CREAM[y0:y0+hh_,x:x+w]
    if u>.95:
        n=int((t-t0-.1)*52);txt(v,(x+7,y+1),a[:n],f,(22,18,30));k=int(d.textlength(a[:n],font=f))
        if k:v[y+29:y+31,x+7:x+7+k]=acc
        if b:txt(v,(x+7,y+28),b[:max(0,n-len(a)//2)],f,(70,60,78))
def chip(v,t,t0,t1,val,mode,name='BLOOD K+'):
    if t<t0 or t>t1:return
    u=ss(t,t0,t0+.15);col={'ok':(46,200,140),'low':(255,186,70),'bad':(255,74,88)}[mode];w,h=124,40;x=(VW-w)//2;y=int(lp(-50,38,u))
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(10,10,16);v[max(0,y):y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=col
    txt(v,(x+8,y+13),name,SK,(150,200,200));fl=mode=='bad' and int(t*8)%2;txt(v,(x+w-8,y+h//2+1),val,VT(32),(255,220,220) if fl else col,'rm')
    fr=cl((float(val)-1.5)/4);v[y+28:y+33,x+8:x+58]=(40,58,64);v[y+28:y+33,x+8:x+8+int(50*fr)]=col;m=x+8+25;v[y+26:y+35,m]=(230,240,240)
# ---- K agents
class Kp:
    def __init__(s,x,y):s.x,s.y=x,y;s.hx,s.hy=x,y;s.p=rg.uniform(0,9);s.path=[];s.v=95;s.z='c' if y>M.MEM else 'l';s.on=True;s.w=0
    def go(s,path,z,wait=0,v=95):s.path=list(path);s.nz=z;s.w=wait;s.v=v
    def step(s,dt):
        if s.w>0:s.w-=dt
        if s.path and s.w<=0:
            tx,ty=s.path[0];d=math.hypot(tx-s.x,ty-s.y);st=s.v*dt
            if d<=st:
                s.x,s.y=tx,ty;s.path.pop(0)
                if not s.path:s.z=s.nz;s.hx,s.hy=s.x,s.y;s.p=-T_*1.3
            else:s.x+=(tx-s.x)/d*st;s.y+=(ty-s.y)/d*st
        elif s.z=='l':s.x=(s.x+16*dt+10)%(W+20)-10;s.hx=s.x;s.y+=(s.hy-s.y)*.1+math.sin(T_*2+s.p)*.12
        else:s.x=s.hx+4*math.sin(T_*1.3+s.p);s.y+=((s.hy+3*math.sin(T_*1.7+s.p))-s.y)*.12
T_=0.
def cellpos(n,seed=3):
    r=np.random.default_rng(seed);o=[]
    while len(o)<n:
        p=(r.uniform(26,274),r.uniform(302,475));
        if all(math.hypot(p[0]-a,p[1]-b)>27 for a,b in o) and ((p[0]-214)/52)**2+((p[1]-402)/35)**2>1:o.append(p)
    return o
def lum(n,seed=1):
    r=np.random.default_rng(seed);return [((i+.5)*W/n+r.uniform(-9,9),r.uniform(M.LUM[0]+14,M.LUM[1]-14)) for i in range(n)]
KS=[Kp(*p) for p in cellpos(24)+lum(4)];IN=[]
CHX,PMX,RCX=236,70,152
ev={}
def once(k,t,t0):
    if t>=t0 and k not in ev:ev[k]=1;return True
    return False
def micro(t):
    global KS,IN
    dt=1/FPS
    if once('dock',t,14.9):IN=[dict(x=-10-i*34,y=[150,120,172][i],tg=i==0) for i in range(3)]
    if once('gone',t,17.42):IN=[]
    if once('leak',t,20.2):
        c=[k for k in KS if k.z=='c'];c.sort(key=lambda k:math.hypot(k.x-CHX,k.y-290))
        for i,k in enumerate(c[:16]):q=lum(16,8)[i];k.go([(CHX+rg.uniform(-9,9),302),(CHX,286),(CHX,238),(lp(CHX,q[0],.35),214),(lp(CHX,q[0],.6),188),q],'l',i*.12,190)
    if once('mid',t,25.7):
        KS=[Kp(*p) for p in [(58,330),(196,322),(120,452),(262,452)]+lum(5,4)]
    if once('ins',t,31.7):IN=[dict(x=-12-i*30,y=[150,122,174,140,165,118][i],tg=i==0) for i in range(6)]
    if once('drag',t,33.0):
        l=[k for k in KS if k.z=='l'];l.sort(key=lambda k:abs(k.x-PMX));tg=[(40,372),(96,392),(150,316),(44,462)]
        for i,k in enumerate(l[:4]):k.go([(lp(k.x,PMX,.6),M.LUM[1]-10),(PMX,222),(PMX,250),(PMX,286),tg[i]],'c',i*.38,170)
    bound=(15.55<t<17.42) or t>32.35;act=(15.7<t<17.42) or t>32.45
    dead=ss(t,20.6,22.6) if t<25.7 else 1.
    im=ST.copy();push=1+.45*max(0,math.sin(t*2*math.pi*1.5))**3
    for r in rb:
        r['x']=(r['x']+r['v']*push*dt+14)%(W+28)-14;M.spr(im,RB[r['l']][int(r['k']+t*1.2+r['p'])%8 if r['l']==0 else r['k']],r['x'],r['y']+1.6*math.sin(t*2+r['p']))
    m=LOW&(BM<dead);im[LOW]=IA[LOW];im[m]=ID[m]
    im[MK]=mem[MK];leak=20.2<t<25.7
    M.pump(im,PMX,1 if act else 0,t*13 if act else 0);M.channel(im,CHX,1.5 if leak else .15);M.receptor(im,RCX,bound,t)
    if bound and t%.5<.25:
        for j in range(3):
            a=int((t*60+j*22)%66);M.blob(im,RCX-a*1.15,M.MEM+24+3*math.sin(a/6),2.4,2.4,hx('ffb52e ffe08a fff6c4'),(70,34,4))
    for k in IN:
        if k['tg']:
            tx,ty=RCX,M.MEM-34;d=math.hypot(tx-k['x'],ty-k['y'])
            if k['x']<RCX-26:k['x']+=230*dt
            elif d>2:k['x']+=(tx-k['x'])/d*min(d,170*dt);k['y']+=(ty-k['y'])/d*min(d,170*dt)
        else:k['x']+=78*dt
        M.spr(im,INS,k['x'],k['y']+(0 if k['tg'] else 2*math.sin(t*3+k['x']/20)))
    for k in KS:k.step(dt);M.spr(im,K,k.x,k.y)
    return im
KP=np.array(LINE)
SAL=bez([(220,116),(196,140),(188,200),(196,248),(222,262)],24);KLN=bez([(262,109),(293,130),(292,220),(286,280),(246,284)],24)
PT=(lambda q:(int(q[0]),int(q[1])))
def bed(t,mon='glu',kv=3.2,pump='READY',sal=False,kr=False,prog=0.,mode='n',flash=False):
    im=BED.copy();x0,y0,x1,y1=S.MONB
    for pts,c in((SAL,(196,226,238)),(KLN,(206,184,244))):
        q=np.round(pts).astype(np.int32);cv2.polylines(im,[q],False,(52,58,76),4);cv2.polylines(im,[q],False,c,2)
    # redraw pump over lines
    a,b,c,d=S.PUMPB;im[b:d+1,a:c+1]=BED[b:d+1,a:c+1]
    def dots(pts,col,sp=1.):
        n=len(pts)
        for j in range(6):
            u=((t*.45*sp+j/6)%1)*(n-1);i=int(u);p=pts[i]*(1-u+i)+pts[min(n-1,i+1)]*(u-i);cx,cy=int(p[0]),int(p[1]);im[cy-2:cy+3,cx-1:cx+2]=(30,24,50);im[cy-1:cy+2,cx-1:cx+2]=col
    if sal:dots(SAL,(70,170,220))
    if kr:dots(KLN,(130,70,236))
    if pump=='RUN':dots(KP[::-1],(245,170,30),1.4)
    im[y0:y1+1,x0:x1+1]=(6,18,22);im[y0:y1+1:9,x0:x1+1]=(10,36,40);im[y0:y1+1,x0:x1+1:9]=(10,36,40)
    if mon=='glu':
        trace(im,x0+2,y0+2,x1-1,y0+40,t,lambda T:mode,(70,240,170) if mode!='fib' else (255,80,90),17,2.0,1);txt(im,(x0+5,y1-24),'GLU',SK,(240,190,80));txt(im,(x1-4,y1-12),'30.0',VT(32),(255,200,80),'rm')
    else:
        lo=kv<3.5;c=(255,74,88) if flash else (255,186,70) if lo else (70,240,170);txt(im,(x0+5,y0+5),'POTASSIUM',SK,(190,150,255));txt(im,((x0+x1)//2+1,y0+34),f'{kv:.1f}',VT(48),c,'mm');txt(im,(x0+5,y1-13),'REF 3.5-5.0',SK,(110,160,170))
    X0,Y0=S.PUMPB[0]+6,S.PUMPB[1]+25;c={'READY':(120,220,220),'HOLD':(255,84,96),'RUN':(80,245,160)}[pump];bl=not(pump=='HOLD' and int(t*4)%2)
    if bl:txt(im,(X0+22,Y0+14),pump,SK,c,'mm')
    if prog>0:xx=S.PUMPB[0]+7;im[S.PUMPB[1]+8:S.PUMPB[1]+17,xx+int(32*(1-prog)):xx+32]=(220,240,240)
    return im
def flow(im,A,d,spr=None):
    A=np.array(A,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))]
    if d<0:return
    d=min(d,L[-1]);x,y=np.interp(d,L,A[:,0]),np.interp(d,L,A[:,1])
    if spr is None:M.blob(im,x,y,2.3,2.3,hx('d9981c ffd24a fff3b0'),(110,60,10))
    else:M.spr(im,spr,x,y)
def kclose(t,t0):
    im=KC.copy();u=t-t0
    for j in range(22):   # urine beads through each calyx
        i=j%8;P=[KF(KD['tips'][i]),KF(KD['maj'][i]),KF(KD['pv'])]+[KF(p) for p in KD['ur'][::3]];flow(im,P,((u*1.0+j*.137)%1.9)*250)
    r=np.random.default_rng(4)
    for j in range(22):   # potassium: artery -> pyramid -> calyx -> ureter
        i=(j*3)%8;tip=KD['tips'][i];py=KD['pyr'][i];P=[KF((-20,188)),KF((66,184)),KF(((66+py[0])/2+6,(184+py[1])/2)),KF(py),KF(tip),KF(KD['maj'][i]),KF(KD['pv'])]+[KF(p) for p in KD['ur'][::3]]
        flow(im,P,(u-j*.085+.8)*330,K)
    return im
def kidney(t,t0):
    im=AB.copy();u=t-t0;r=np.random.default_rng(2)
    for j in range(26):
        s=-1 if j%2 else 1;U=S.URET[s];P=[tuple(p) for p in U[::4]]+[(150+s*r.uniform(0,12),412+r.uniform(-8,10))]
        flow(im,P,(u-j*.075+1.25)*230,K)
    return im
def cheart(t,t0,mode):
    im=CH.copy()
    if mode=='sick':
        q=t-t0;md=lambda T:'u' if T<t0+.42 else 'vt' if T<t0+1.0 else 'fib';m=md(t)
        if m=='u':a,b=HB[int((((t*1.7)%1-.15)%1)*24)]
        elif m=='vt':a,b=HB[int((t*4.2%1)*24)]
        else:a,b=HF[int((t*2.6%1)*24)]
        hput(im,a,b,0 if m=='u' else int(round(1.4*math.sin(t*61))),0 if m=='u' else int(round(1.2*math.sin(t*47))))
    else:
        md=lambda T:'n';a,b=HB[int((((t*1.7)%1-.15)%1)*24)];hput(im,a,b)
    x0,y0,x1,y1=34,40,266,98;im[y0-3:y1+4,x0-3:x1+4]=(8,8,14);im[y0-2:y1+3,x0-2:x1+3]=(150,164,172);im[y0:y1+1,x0:x1+1]=(6,18,22);im[y0:y1+1:10,x0:x1+1]=(10,38,42);im[y0:y1+1,x0:x1+1:10]=(10,38,42)
    bad=mode=='sick' and t>t0+.42;c=(255,80,92) if bad else (70,240,170);trace(im,x0+2,y0,x1-2,y1,t,md,c,25,2.2,2);return im
# ---- camera
def view(im,cx,cy,z):
    w,h=VW/z,VH/z;cx=cl(cx,w/2,W-w/2);cy=cl(cy,h/2,H-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def keys(t,ks):
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b:k=ss(t,a,b);return [lp(i,j,k) for i,j in zip(p,q)]
    return ks[-1][1]
def mosaic(v,k):
    if k<.05:return v
    b=max(1,int(1+k*9));s=cv2.resize(v[b//2::b,b//2::b],(VW,VH),interpolation=0);return s
CUTS=[11.55,22.8,24.6,25.75,30.5,32.0,37.05,38.82,50.3,52.2]
HP=PT(PX(.1,.0))
def frame(t):
    global T_;T_=t;L=[]
    if t<11.55:
        if t<6.3:
            kill=4.95<t<5.95;im=bed(t,'glu',mode='fib' if kill else 'n');c=keys(t,[(0,(150,262,1.0)),(2.1,(150,258,1.04)),(2.7,(150,170,1.45)),(3.9,(150,170,1.5)),(4.6,(222,190,1.75)),(6.3,(214,176,1.9))])
            v,p=view(im,*c);label(v,t,.12,2.2,'DKA','KETOACIDOSIS',26,372,p(180,372));label(v,t,2.45,4.35,'GLUCOSE 30','VERY HIGH',26,330,p(150,122),(230,150,30));label(v,t,4.55,6.3,'INSULIN','READY TO START',26,372,p(230,176),(230,150,30))
            if kill:
                e=np.zeros((VH,VW),bool);w=int(10+8*math.sin(t*20));e[:w]=e[-w:]=True;e[:,:w]=e[:,-w:]=True;e&=BM[:VH,:VW]<.6;v[e]=(214,30,50)
        else:
            g=10.2<t<10.95 and int(t*22)%3==0;kv=3.2 if not g else [1.9,2.4,2.8][int(t*30)%3];im=bed(t,'k',kv,flash=g)
            c=keys(t,[(6.3,(170,176,1.7)),(6.9,(147,108,2.5)),(10.9,(147,106,2.75)),(11.2,(110,330,1.6)),(11.55,(HP[0],HP[1],5.5))]);v,p=view(im,*c)
            label(v,t,7.5,10.94,'A LITTLE LOW?','NORMAL: 3.5 - 5.0',26,350,p(147,128),(230,150,30));label(v,t,10.15,10.95,'OR SO IT SEEMS','',26,350)
            if t>10.98:
                a,b=p(*HP);r=int(lp(70,44,ss(t,11,11.4)))
                for sx in(-1,1):
                    for sy in(-1,1):
                        x,y=int(cl(a,60,210))+sx*r,int(cl(b,80,400))+sy*r;
                        for w_,cc in((4,(12,12,18)),(2,(246,241,226))):cv2.line(v,(x,y),(x-sx*16,y),cc,w_);cv2.line(v,(x,y),(x,y-sy*16),cc,w_)
    elif t<22.8:
        im=micro(t);c=keys(t,[(11.55,(150,150,2.6)),(12.5,(150,260,1.0)),(13.4,(150,300,1.05)),(14.6,(150,380,1.35)),(15.4,(152,270,1.45)),(17.3,(152,262,1.5)),(18.2,(150,270,1.12)),(20.1,(150,262,1.02)),(20.7,(212,262,1.4)),(22.0,(190,215,1.3)),(22.8,(180,190,1.35))]);v,p=view(im,*c)
        label(v,t,12.0,13.3,'BLOOD','ONLY 2% OF YOUR K+',26,42,p(150,122),(214,60,70));label(v,t,13.5,15.35,'POTASSIUM K+','LIVES INSIDE CELLS',26,336);label(v,t,15.6,17.35,'INSULIN','KEEPS IT INSIDE',26,380,p(152,232),(230,150,30));label(v,t,17.75,20.1,'DKA','TOO LITTLE INSULIN',26,372,p(152,234),(224,60,70));label(v,t,20.4,22.8,'K+ LEAKS OUT','INTO THE BLOOD',26,392,p(236,262),(140,80,240))
    elif t<25.75:
        if t<24.6:im=kclose(t,22.8);v,p=view(im,*keys(t,[(22.8,(110,230,1.5)),(23.5,(150,250,1.05)),(24.6,(140,275,1.12))]));label(v,t,23.0,24.5,'KIDNEYS','FLUSH OUT K+',26,366,p(150,300),(214,60,70))
        else:im=kidney(t,24.3);v,p=view(im,*keys(t,[(24.6,(150,220,1.1)),(25.75,(150,330,1.35))]));label(v,t,24.7,25.75,'LOST IN URINE','',26,40,p(150,414),(230,170,40))
    elif 30.5<=t<32.0 or 38.82<=t<50.3 or t>=52.2:
        if t<32:im=bed(t,'glu',pump='RUN',prog=cl((t-30.8)/1.6)*.8);v,p=view(im,*keys(t,[(30.5,(222,190,2.1)),(32,(232,200,2.4))]));label(v,t,30.75,32.0,'INSULIN','RUNNING',26,372,p(230,176),(230,150,30))
        elif t<40.15:
            q=(t-38.82)/1.33;im=bed(-t,'k',3.2,pump='READY');v,p=view(im,150,262,lp(1.5,1.0,ss(q,0,1)))
            r=np.random.default_rng(int(t*30));sh=(6*np.sin(np.arange(VH)/9+t*40)*(np.sin(np.arange(VH)/60-t*17)>.3)).astype(int)
            v=np.stack([np.roll(v[y],sh[y],0) for y in range(VH)]) if q<.85 else v
            if q<.85:
                for _ in range(7):y=r.integers(VH);v[y:y+r.integers(1,3),r.integers(0,90):r.integers(150,VW)]=(236,236,236)
                v[::3]=(v[::3]*.78).astype(np.uint8)
            label(v,t,38.86,40.1,'<< REWIND','THE ORDER MATTERS',26,60,None,(224,60,70))
        elif t<50.3:
            up=ss(t,45.6,47.1);kv=round(lp(3.2,3.6,up),1);run=t>47.75;im=bed(t,'k',kv,pump='RUN' if run else ('HOLD' if t>44.55 else 'READY'),sal=t>40.2,kr=t>41.3 ,prog=cl((t-47.75)/6)*.8,)
            v,p=view(im,*keys(t,[(40.15,(150,262,1.0)),(40.5,(214,130,1.7)),(41.05,(214,130,1.7)),(41.4,(250,130,1.7)),(42.1,(240,130,1.7)),(42.5,(147,118,2.1)),(43.5,(147,118,2.1)),(43.9,(224,160,1.7)),(45.5,(226,176,1.75)),(45.95,(147,118,2.1)),(47.2,(147,118,2.1)),(47.6,(226,186,1.75)),(48.5,(226,186,1.75)),(49.1,(206,170,1.35)),(50.3,(200,180,1.3))]))
            pu,am=(140,80,240),(230,150,30)
            label(v,t,40.3,41.1,'1. FLUIDS','ALWAYS FIRST',26,372,p(220,92),(40,140,200));label(v,t,41.3,42.2,'2. POTASSIUM','CHECK IT, FIX IT',26,372,p(262,88),pu);label(v,t,42.4,43.6,'BELOW 3.5 ?','DO NOT START YET',26,350,p(147,131),(224,60,70));label(v,t,43.8,44.6,'REPLACE K+','SLOW IV DRIP',26,372,p(262,88),pu);label(v,t,44.7,45.65,'3. INSULIN','HOLD IT',26,372,p(230,205),(224,60,70));label(v,t,46.0,47.35,'ABOVE 3.5','NOW IT IS SAFER',26,350,p(147,131));label(v,t,47.55,48.65,'3. INSULIN','START',26,372,p(230,205),am);label(v,t,48.8,50.3,'KEEP K+ RUNNING','AND KEEP CHECKING',26,380,p(262,88),pu)
        else:
            im=bed(t,'k' if t<54.05 else 'glu',3.6,pump='READY');v,p=view(im,*keys(t,[(52.2,(147,112,2.5)),(53.5,(147,112,2.6)),(54.35,(150,262,1.0))]));label(v,t,52.3,53.9,'CHECK K+','BEFORE INSULIN',26,350,p(147,131),(140,80,240))
    elif t<37.05:
        im=micro(t)
        if t<30.5:
            v,p=view(im,*keys(t,[(25.75,(150,150,1.5)),(27.9,(150,165,1.4)),(28.7,(150,390,1.4)),(30.5,(150,400,1.5))]));chip(v,t,25.85,30.5,'3.2','low');label(v,t,26.6,27.95,'BLOOD','LOOKS ALMOST FINE',26,350,p(150,150));label(v,t,28.6,30.5,'CELLS','NEARLY EMPTY',26,120,p(120,440),(224,60,70))
        else:
            n=sum(k.z=='l' and not(k.path and k.w<=0) for k in KS);kv=lp(3.2,2.1,ss(t,33.2,35.9));v,p=view(im,*keys(t,[(32.0,(152,230,1.35)),(32.9,(110,240,1.45)),(35.0,(100,240,1.5)),(35.7,(150,150,1.5)),(37.05,(150,146,1.75))]));chip(v,t,32.0,37.05,f'{kv:.1f}','low' if kv>2.9 else 'bad')
            label(v,t,32.3,33.35,'INSULIN','TURNS THE PUMPS ON',26,380,p(152,232),(230,150,30));label(v,t,33.45,35.45,'NA/K PUMP','PULLS K+ INTO CELLS',26,380,p(70,262));label(v,t,35.75,37.05,'BLOOD K+ CRASHES','',26,350,None,(224,60,70))
    else:
        sick=t<38.82;t0=37.05;im=cheart(t,t0,'sick' if sick else 'ok');v,p=view(im,*(keys(t,[(37.05,(150,248,1.0)),(38.82,(152,262,1.10))]) if sick else keys(t,[(50.3,(152,262,1.10)),(52.2,(150,250,1.0))])))
        if sick:label(v,t,37.2,38.82,'LOW POTASSIUM','DEADLY ARRHYTHMIA',26,380,p(176,300),(224,60,70))
        else:label(v,t,50.45,52.2,'SAME PATIENT','SAME INSULIN',26,380,p(176,300))
        if sick and t>37.5 and int(t*7)%2:e=(BM[:VH,:VW]<.3)&((np.abs(np.arange(VW)-VW/2)>VW/2-12)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-12)[:,None]);v[e]=(214,30,50)
    for c in CUTS:
        d=t-c
        if -.12<d<.15:v=mosaic(v,1-abs(d)/(.12 if d<0 else .15))
    return v
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]];o=[];
        for i in range(N):
            t=i/FPS
            if any(abs(t-x)<.017 for x in ts):o.append(frame(t));ts=[x for x in ts if abs(t-x)>=.017]
            elif 11.55<=t<22.8 or 25.75<=t<30.5 or 32<=t<37.05:T_=t;micro(t)
            if not ts:break
        k=6;rows=[np.concatenate(o[j:j+k]+[o[0]*0]*(k-len(o[j:j+k])),1) for j in range(0,len(o),k)]
        for j,r in enumerate(rows):cv2.imwrite(f'st{j}.png',cv2.resize(r[...,::-1],None,fx=1.5,fy=1.5,interpolation=cv2.INTER_AREA) if 0 else r[...,::-1])
    else:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','16','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p','v.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(N):f.stdin.write(frame(i/FPS).tobytes())
        f.stdin.close();print(f.wait());subprocess.run(['mv','v.tmp.mp4','v.mp4'])
