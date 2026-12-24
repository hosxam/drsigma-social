"""drawing functions for the power cut"""
import sys;sys.path.insert(0,'/home/claude/px/vid/powercut')
from common import *
import common
A_='/home/claude/px/vid/powercut/a/';pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
SC,ORG,FET,CTY,BEDS,BABY=pk('scan'),pk('org'),pk('fet'),pk('city'),pk('bed'),pk('baby')
BB=RIM;u8=lambda a:np.clip(a,0,255).astype(np.uint8);AMB=(255,196,84);MINT=(92,240,176);REDC=(255,92,96);INK=(10,10,26)
# ------------------------------------------------ light on or off: warm picture where there is power, night picture where there is none
def lit(on,off,p):
    """p 0..1 per pixel (array or number); six dithered steps, so dimming is slow and even"""
    q=np.clip(np.floor(np.clip(p,0,1)*6+BB[:on.shape[0],:on.shape[1]]*.99)/6,0,1)
    return u8(on*q[...,None]+off*(1-q[...,None]))
for F in FET['womb']+FET['grow']+FET['A']+FET['B']+[FET['big']]:
    y=F['P'][...,1];F['hd']=np.clip((-y-.62)/.34,0,1).astype(np.float32);F['yy']=y
def baby(im,F,head=1.,body=1.,al=None,town=0.,t=0.):
    """town = street lights on his skin, going out from the feet up as body power falls"""
    p=F['hd']*head+(1-F['hd'])*np.clip(body+(.45-(F['yy']+.6)/2.1)*(1-abs(2*body-1))*.9,0,1);a=lit(F['warm'],F['night'],p);m=F['m'];im[(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m]=(8,6,24);im[m]=a[m]
    if town>0:
        s=7;g=((X.astype(int)%s)<2)&((Y.astype(int)%s)<2)&m&(cv2.erode(m.astype(np.uint8),np.ones((7,7)))>0);h=((X//s*7+Y//s*13).astype(int)*2654435%97)/97.;on=g&(h<.75)&(BB*0+h*.9<p*1.02)&(p>.08);im[on]=(255,232,150);dk=g&~on&(BB<town);im[dk]=(20,24,66)
    return p
def tube(im,P,r0,r1,pal,t=0.,sp=0.,n=0,glow=0.,cell=(255,236,190)):
    """vessel along P, radius r0..r1, small cells running inside"""
    P=np.array(P,float);N=len(P);R=np.linspace(r0,r1,N);pt=[(int(round(x*4)),int(round(y*4))) for x,y in P]
    def ln(k,c,dx=0,dy=0,mn=1):
        for i in range(N-1):cv2.line(im,(pt[i][0]+int(dx*R[i]*4),pt[i][1]+int(dy*R[i]*4)),(pt[i+1][0]+int(dx*R[i]*4),pt[i+1][1]+int(dy*R[i]*4)),c,max(mn,int(round(R[i]*2*k))),shift=2)
    for i in range(N-1):cv2.line(im,pt[i],pt[i+1],(12,4,22),max(3,int(round(R[i]*2))+3),shift=2)
    ln(1.,pal[0]);ln(.72,pal[1],-.10,-.10);
    if r0>2.2:ln(.30,pal[2],-.34,-.34)
    for i in range(n):
        u=(i/n+t*sp)%1;j=u*(N-1);a=int(j);b=min(a+1,N-1);x,y=P[a]*(1-j+a)+P[b]*(j-a);q=max(1,int(R[a]*.5));cv2.circle(im,(int(x),int(y)),q,cell,-1)
ART=((150,30,44),(226,62,62),(255,170,140));DIM=((40,30,84),(72,62,132),(130,126,190))
# ------------------------------------------------ the womb with its cable
WB,WIN=SC['womb'];_r=np.random.default_rng(3);DUST=_r.random((34,4))
PLX,PLY=150,424
def cordpath(t,F):
    n=F['navel'];s=2.2*math.sin(t*1.1);r=(PLX+9.6,PLY-49)
    return spline([n,(n[0]-34,n[1]+4+s),(62+s,n[1]+44),(70,n[1]+92),(112+s,n[1]+92-s),(r[0]-10,r[1]-22),r],14)
def place(im,k,cx,cy,sc,p,al=None):
    d=ORG[k];h,w=d['m'].shape;a=lit(d['on'],d['off'],p) if h<=H and w<=W else d['on'];return put(im,a,d['m'],cx,cy,sc,0,al)
def womb(t,sup=1.,head=1.,body=1.,town=0.,fi=None):
    im=WB.copy();F=FET['womb'][int(t*1.3)%4 if fi is None else fi]
    for a,b,c,d in DUST:x=20+260*((a+t*.012*(1+c))%1);y=60+400*((b-t*.02*(.5+d))%1);xi,yi=int(x),int(y);im[yi:yi+1+int(c>.6),xi:xi+1+int(c>.6)]=(150,176,220) if WIN[min(yi,H-1),min(xi,W-1)] else im[yi,xi]
    # glow from the placenta
    g=np.exp(-(((X-150)/120)**2+((Y-400)/60)**2))*sup;k=WIN&(BB<g*.55);im[k]=u8(im[k]*.6+np.array([255,150,80])*.4)
    place(im,'up',PLX,PLY,1.,_pp(ORG['up'],sup));P=cordpath(t,F);rope(im,P,5.4,t*0,dusk=1. if sup<.35 else 0.,shift=0)
    n=9
    for i in range(n):                                              # food and oxygen: placenta to baby
        u=1-((i/n+t*.17*(.35+.65*sup))%1)
        if (i*5%n)/n<sup*1.1:
            x,y=P[int(u*(len(P)-1))];r=3.2;kk=(X-x)**2+(Y-y)**2;q=(kk<(r+5)**2)&(BB<.45);im[q]=u8(im[q]*.5+np.array([255,206,110])*.5);im[kk<r*r]=(255,240,180);im[kk<2.2]=(255,255,240)
    baby(im,F,head,body,town=town,t=t);return im
def _pp(d,p):
    """placenta loses its light from the edge inwards"""
    if 'rr' not in d:
        h,w=d['m'].shape;y,x=np.mgrid[0:h,0:w];q=np.hypot((x-d['root'][0])/125.,(y-d['root'][1])/(150. if h>200 else 85.));d['rr']=q+.08*noise(520,300,9,4)[:h,:w]
    return np.clip((p*1.45-d['rr'])/.30+.5,0,1)
# ------------------------------------------------ the city
def city(t,pw,hosp=1.):
    """pw 1 all lit .. 0 suburbs dark; each house fades over a moment"""
    z=CTY['z'];p=np.where(z<0,1.,np.where(z>1,hosp,np.clip((z-1+pw*1.14)/.16,0,1)));im=lit(CTY['on'],CTY['off'],p);W_=CTY['wire']
    for a,b in zip(W_[:-1],W_[1:]):
        if abs(a[1]-b[1])<30:cv2.line(im,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(116,120,160),1)
    n=len(W_)
    for i in range(7):
        x,y=W_[int(((i/7+t*.16)%1)*(n-1))];k=(X-x)**2+(Y-y)**2;im[(k<30)&(BB<.4)]=(255,206,110);im[k<5]=(255,248,200)
    for j,(x,y) in enumerate(CTY['stack']):
        for i in range(7):
            q=(i/7+t*.12)%1;r=6+13*q;k=((X-x-26*q-3*math.sin(t+i))**2+(Y-y+4+58*q)**2<r*r)&(BB<.42*(1-q));im[k]=(150,156,190)
    return im
# ------------------------------------------------ flow trace: one panel, always at the bottom
def wave(u,S):
    """blood speed over one beat. S 0 forward all the time, 1 weaker, 2 stops between beats, 3 runs backwards"""
    d=float(np.interp(S,[0,1,2,3],[.44,.19,.0,.0]));tau=float(np.interp(S,[0,1,2,3],[.25,.19,.13,.10]));rv=float(np.interp(S,[2,3],[0,.34]));u=u%1.
    up=np.clip(u/.12,0,1);up=up*up*(3-2*up);q=np.exp(-np.maximum(u-.12,0)/tau);e=np.exp(-.88/tau);q=(q-e)/(1-e)
    dip=rv*np.clip((u-.42)/.14,0,1)*np.clip((1-u)/.10,0,1)
    return np.where(u<.12,d+(1-d)*up,d+(1-d)*q)-dip
NAMES=('FORWARD','WEAKER','STOPS','BACKWARDS');COLS=(MINT,AMB,(255,140,70),REDC)
def strip(v,t,Sf,a=1.,seg=0.,big=False,tag=True):
    if a<=0:return
    x0,x1=8,262;h=66;y0=int(lp(409,372,a));v[y0+3:y0+h+3,x0+3:x1+3]=u8(v[y0+3:y0+h+3,x0+3:x1+3]*.35);v[y0-2:y0+h+2,x0-2:x1+2]=(86,98,150);v[y0-1:y0+h+1,x0-1:x1+1]=INK;v[y0:y0+h,x0:x1]=(8,14,30);b=y0+46
    if b>=VH-2:return
    v[y0:y0+h:11,x0:x1]=(18,28,52);w=x1-x0-4;tt=t-(w-np.arange(w))/w*3.0;Sv=np.array([Sf(max(q,seg)) for q in tt]);U=(tt*BEAT)%1;val=np.array([float(wave(np.array(u),s)) for u,s in zip(U,Sv)])
    yy=np.mgrid[y0:y0+h,0:w][0];hh=(val*37).round();up=(yy<=b)&(yy>b-hh[None]);dn=(yy>=b)&(yy<b-hh[None]);r=np.random.default_rng(int(t*0)+5).random((h,w+400));o=int(t*w/3.0)%400;nz_=r[:,o:o+w];dep=np.where(up|dn,np.abs(b-yy)/np.maximum(np.abs(hh)[None],1),0);q=v[y0:y0+h,x0+2:x0+2+w]
    pal=np.array([(96,56,20),(190,120,40),(250,190,90),(255,240,190)]);ix=np.clip((dep*3.+nz_*1.1).astype(int),0,3);q[up]=pal[ix[up]];pr=np.array([(110,20,40),(190,40,60),(250,86,90),(255,190,180)]);q[dn]=pr[ix[dn]]
    v[b,x0:x1]=(150,170,210);S=Sf(t);i=int(round(S));c=COLS[i]
    v[y0+2:y0+h-2,x1-3:x1-1]=(255,255,255)
    if tag:s=NAMES[i];f=SK;n=len(s)*7+10;txt(v,(x0+6,y0+3),'CORD FLOW',SK,(190,206,240));txt(v,(x1-8,y0+3),s,SK,c,'ra')
BEAT=1.05
# ------------------------------------------------ inside the cord artery
ARTI,LUM=SC['art'];RBC_=[(a*340,b,c,d) for a,b,c,d in np.random.default_rng(8).random((44,4))]
def artery(t,dist,vel,S):
    """dist = how far the blood has travelled (px); baby on the left, placenta on the right"""
    im=ARTI.copy();rd=[RB[0],RB[1]]
    for i in range(9):                                              # the big vein above, bringing blood back to him
        x=(i*41-t*70)%(W+40)-20;M.spr(im,rd[0][i%8],x,34+(i*29)%56+2*math.sin(t*2+i))
    for i,(x,b,c,d) in enumerate(sorted(RBC_,key=lambda q:q[3])):
        yy=212+76*b;prof=1-.55*((yy-250)/50)**2;xx=(x+dist*prof)%340-20;M.spr(im,rd[0 if d>.4 else 1][int(c*8+ (dist/40 if d>.4 else 0))%8],xx,yy+1.2*math.sin(t*2+c*6))
    return im
def flowarrows(im,t,dist,vel):
    if abs(vel)<.06:return
    s=1 if vel>0 else -1;c=MINT if s>0 else REDC;k=min(1.35,.65+abs(vel)*.8)
    for i in range(3):x=(i*104+40+dist*.55)%312-6;arr(im,x+s*12,250,s,0,k,c)
# ------------------------------------------------ rooms
def room_sky(im,sky,t,dawn=0.):
    if dawn:
        y=np.clip(Y/235.,0,1);s=ramp(np.clip(.10+.86*y**1.5+.05*noise_a,0,.99),hx('1c2260 3a3684 6a4c9c a8649c e0847c f8b06c fed88c fff0bc'),.9)
    else:s=ramp(np.clip(.16+.5*np.clip(Y/230,0,1)+.05*noise_a,0,.99),hx('05061a 0a0c2a 10143c 1a2058 262e70'),.9)
    im[sky]=s[sky]
noise_a=noise(H,W,20,4)
_CT=CTY['off'][96:260];_CO=CTY['on'][96:260]
def skyline(im,sky,y,dark=True,t=0.,sc=.8):
    """the same city, small, outside her window"""
    a=_CT.copy();z=CTY['z'][96:260];k=(z>1);a[k]=_CO[k];h,w=a.shape[:2];q=np.zeros((H,W),bool);b=np.zeros((H,W,3),np.uint8);a=cv2.resize(a,(int(w*sc),int(h*sc)),interpolation=0);bg=cv2.resize((CTY['off'][96:260].sum(-1)<0).astype(np.uint8),(a.shape[1],a.shape[0]));h,w=a.shape[:2];y1=min(H,y+h);b[y:y1,:min(W,w)]=a[:y1-y,:W];q[y:y1,:min(W,w)]=True;zz=np.zeros((H,W),bool);o=cv2.resize((z>=0).astype(np.uint8),(w,h),interpolation=0)>0;zz[y:y1,:min(W,w)]=o[:y1-y,:W];q&=zz|(Y>y+80*sc);im[q&sky]=b[q&sky]
def bedroom(t):
    d=BEDS[2 if t%2.3<.14 else (0,1)[int(t*1.1)%2]];im=d['im'].copy();room_sky(im,d['sky'],t);
    r=np.random.default_rng(4)
    for i in range(22):
        x,y=int(r.integers(0,150)),int(r.integers(0,90))
        if d['sky'][y,x]:im[y,x]=(200,210,240)
    return im
def nursery(t):
    d=BABY[1 if t%2.6<.13 else 0];im=d['im'].copy();room_sky(im,d['sky'],t,1.);skyline(im,d['sky'],78,t=t,sc=1.);return im,d
