from scen import *
from kit import _b
LG=hx('3a2a34 6a525a 9c8480 c8b4a4 e6d8c4 f8f0e0 ffffff');LGC=[tuple(int(q) for q in c) for c in LG]
_r=np.random.default_rng(17);NF=13
FB=[dict(b=_r.uniform(.40,.62),c=_r.uniform(-1,1),sag=_r.uniform(-1,1),tone=_r.integers(3)) for _ in range(NF)]
TORN=[12,11,9,10,7,8,5];ORD={i:k/len(TORN) for k,i in enumerate(TORN)}
def strap(im,P,Q,wP,wQ,tear=0.,t=0.,taut=0.,torn=True,n=NF,ves=True,red=0.):
    """band of collagen fibres from bone P to bone Q; tear 0..1 snaps some of them one after another"""
    P,Q=np.array(P,float),np.array(Q,float);d=Q-P;L=np.linalg.norm(d);d/=L;p=np.array([-d[1],d[0]]);S=np.linspace(0,1,26);lines=[]
    def pt(i,s,sag=0.):
        u=i/(n-1)-.5;w=(wP*(1-s)+wQ*s)*(1.16-.40*np.sin(np.pi*np.clip(s,0,1))**.6*(.5+.5*taut));return P+d*s*L+p*(u*w+sag*np.sin(np.pi*s))
    for i in range(n):
        f=FB[i%NF];sg=f['sag']*(1.6-1.4*taut)
        r=cl((tear*1.25-ORD.get(i,9))/.10) if torn else 0
        if r<=0:lines.append((i,np.array([pt(i,s,sg) for s in np.linspace(-.05-.05*abs(f['c']),1.05+.05*abs(f['sag']),26)])));continue
        r=1-(1-r)**3;b=f['b'];e1=b*(1-.52*r);e2=b+(1-b)*.50*r
        for a,bb,o in((0,e1,1),(e2,1,-1)):
            q=np.array([pt(i,s,sg) for s in np.linspace(a-(.07 if o>0 else 0),bb+(.07 if o<0 else 0),14)]);k=np.linspace(0,1,14) if o>0 else np.linspace(1,0,14);cu=(5+7*abs(f['c']))*np.sign(f['c'])*r*(1+.10*math.sin(t*5+i));q=q+p*(k**3*cu)[:,None]+d*(k**2*np.sin(k*9+i)*1.6*r)[:,None];lines.append((i,q))
    for i,q in lines:cv2.polylines(im,[np.round(q).astype(np.int32)],False,(26,10,22),7)
    for i,q in lines:
        u=i/(n-1);k=int(cl(5.0-abs(u-.35)*3.6+FB[i%NF]['tone']*.9-1.1,1,5));c=LGC[k]
        if red>0 and i in ORD:c=(int(c[0]),int(c[1]*(1-.35*red)),int(c[2]*(1-.35*red)))
        cv2.polylines(im,[np.round(q).astype(np.int32)],False,c,5);h=LGC[min(6,k+1)];cv2.polylines(im,[np.round(q+[0,-1]).astype(np.int32)],False,h,1)
        for z in range(2,len(q)-2,3):x,y=q[z].astype(int);im[max(0,y):y+2,x:x+1]=(im[max(0,y):y+2,x:x+1]*.72).astype(np.uint8)
    if ves:            # hair-thin vessels running on the strap
        for u,o in((-.22,0),(.18,2)):
            q=np.array([P+d*s*L+p*((wP*(1-s)+wQ*s)*(u+.10*math.sin(s*9+o))) for s in S]);cut=tear>.35 and torn
            for seg in((q[:11],q[16:]) if cut else (q,)):g=np.round(seg).astype(np.int32);cv2.polylines(im,[g],False,(70,6,20),4);cv2.polylines(im,[g],False,(222,44,52),2)
    return P+d*L*.5
# ---------------------------------------------------------------- under the skin
LY=292
def _top():
    im=np.zeros((H,W,3),np.uint8);k0=np.zeros((H,W),bool);sy=112+2.4*np.sin(X_*.10)+1.6*np.sin(X_*.23+1)+1.2*N1
    ju=134+5*np.sin(X_*.19)+3*np.sin(X_*.31+2);de=178+5*np.sin(X_*.05+1)+3*N2;fa=242+7*np.abs(np.sin(X_*.052+.5))+2*N1
    fatc,g,_=art.cells(H,W,30,26,hx('8a4a14 b8741e dc9c34 f2c458 fbe08c fff4c4'),(110,50,26),5,lw=1.6)
    k=(Y_>=de-2)&(Y_<fa);im[k]=fatc[k];d=ramp(np.clip(.52+.10*N1+.12*np.sin(X_*.09+Y_*.35+3*N2)-.002*(Y_-ju),0,.99),hx('5a1c2c 8a3040 b84c54 da7470 f09c90 fcc4b4'),.9);k=(Y_>=ju)&(Y_<de);im[k]=d[k]
    e=ramp(np.clip(.95-.028*(Y_-sy)+.06*N1,0,.99),hx('7a3a22 a45a34 c87e50 e4a676 f6cca0 fee8cc'),.9);k=(Y_>=sy)&(Y_<ju);im[k]=e[k];im[np.abs(Y_-ju)<1.1]=(110,34,44);im[np.abs(Y_-sy)<1.3]=(40,14,16);im[np.abs(Y_-de)<1.2]=(96,30,38);im[np.abs(Y_-fa+1)<1.6]=(74,20,34)
    r=np.random.default_rng(5)
    for i in range(16):
        x=r.uniform(0,W);y=r.uniform(144,172);cv2.ellipse(im,(int(x),int(y)),(4,2),r.uniform(0,180),0,360,(98,26,66),-1)
    for x in(52,120,196,262):cv2.polylines(im,[bez([(x-20,184),(x,150),(x+16,180)],10).astype(np.int32)],False,(120,14,30),4);cv2.polylines(im,[bez([(x-20,184),(x,150),(x+16,180)],10).astype(np.int32)],False,(222,56,60),2)
    return im,(Y_>=sy-1.4)&(Y_<fa+.6),fa[0],sy[0]
TOP,TOPM,_,_=_top();FA=np.array([np.flatnonzero(TOPM[:,x])[-1] for x in range(W)]);SYT=np.array([np.flatnonzero(TOPM[:,x])[0] for x in range(W)])
def _lig():
    w=Y_+5*np.sin(X_*.035+.4)+3*np.sin(X_*.08+Y_*.02);b=(w%15)/15;v=.30+.55*np.sin(np.pi*b)-.12*b+.10*NH*.5+.07*np.sin(X_*.55+w*.4)*np.sin(np.pi*b);im=ramp(np.clip(v,0,.99),hx('2c1a2a 5c4250 947a7a c4aea0 e6d6c2 f8f0e0 ffffff'),.9);im[b<.07]=(40,18,34)
    r=np.random.default_rng(8);row=np.floor(w/15).astype(int);gap=np.zeros((H,W),bool);ed=np.zeros((H,W),bool)
    for i in range(row.min(),row.max()+1):
        y=(i+.5)*15
        if y>424:continue
        c=152+r.uniform(-14,14);g=(24-.10*(y-290))*r.uniform(.6,1.3);j=3*np.sin(Y_*1.9+i)+2*np.sin(Y_*4.1+2*i);a,bb=c-g+j,c+g+j*.7;k=(row==i)&(X_>a)&(X_<bb);gap|=k;ed|=(row==i)&((np.abs(X_-a)<1.4)|(np.abs(X_-bb)<1.4))
    im[gap]=ramp(np.clip(.30+.12*N1+.1*N2,0,.99),hx('1c0614 38101e 5a1a2a 86303a'),.9)[gap];im[ed]=(255,246,230);k=Y_<LY+2*np.sin(X_*.07);return im,~k,k
LIGI,LIGM,_=_lig()
WEB=ramp(np.clip(.36+.13*N2+.07*N1,0,.99),hx('18060e 30101a 4c1a26 6e2c34 944a48'),.9)
_q=np.random.default_rng(23);VX=[(66,4),(150,-6),(236,5)]
PT=[dict(k=_q.integers(3),e=_q.random()**.8,x=_q.uniform(4,W-4),y=_q.random(),s=_q.integers(8),r=_q.uniform(0,9),pl=_q.random()<.30) for _ in range(230)]
def under(t,tb,fill,rate=1.):
    """tb = moment the vessels tear; fill 0..1 raises the skin"""
    d=np.round((10+64*fill)*np.exp(-((X_[0]-150)/118)**2)+6*fill).astype(int);im=ramp(np.clip(1-Y_/300+.05*N3,0,.99),hx('5c9a88 88bca0 b4d8b8 dcf0d4'),.9);ys=(Y_+d[None]).astype(int);kk=ys<H;ys=np.minimum(ys,H-1);xs=X_.astype(int)
    sp=(Y_>(FA-d)[None]-3);im[sp]=WEB[sp]
    for i in range(34):          # loose strands get pulled long
        x=(i*37)%W;x2=x+((i*53)%31)-15;y1=FA[x]-d[x]-2;y2=LY+6;c=(150,84,84) if i%3 else (186,120,110);p=bez([(x,y1),(x+9*math.sin(i*2+t),(y1+y2)/2),(x2,y2)],9).astype(np.int32);cv2.polylines(im,[p],False,(46,14,26),3);cv2.polylines(im,[p],False,c,1)
    if fill>0:
        w=.42+.14*np.sin(X_*.05+t*1.3+2*N2)+.12*np.sin(Y_*.11-t*1.9+2*N3)+.05*N1;k=sp&(DM<min(.9,fill*1.5));im[k]=np.clip(im[k]*.30+ramp(np.clip(w,0,.99),hx('2c0828 501040 7c1c54 a43468 cc5c80'),.8)[k]*.78,0,255).astype(np.uint8)
    q=t-tb;sn=1-math.exp(-max(0,q)*9) if q>0 else 0
    for j,(vx,dx) in enumerate(VX):
        y1=FA[vx]-d[vx]-6;y2=LY+16;p=bez([(vx,y1),(vx+dx+4*math.sin(t*3+j),(y1+y2)/2),(vx+dx,y2)],24);m=len(p);segs=[p] if q<=0 else [p[:int(m*(.5-.12*sn))],p[int(m*(.5+.18*sn)):]]
        for s in segs:
            if len(s)<2:continue
            g=s.astype(np.int32)
            for wd,c in((23,(34,4,16)),(19,(176,34,46)),(15,(236,96,88)),(11,(96,10,26))):cv2.polylines(im,[g],False,c,wd)
        for i in range(5 if q<=0 else 3):
            z=(t*1.6+i/5+j*.2)%1;a=p[int(z*(m-1))]
            if q<=0 or z<.42 or z>.72:M.spr(im,RB[0][(i+int(t*3))%8],*a)
    if q>0:
        for o in PT:
            te=o['e']*3.0/rate;a=q-te
            if a<0:continue
            vx,dx=VX[o['k']];up=o['y']<.5;x0=vx+dx*.5;yt=FA[int(o['x'])]-d[int(o['x'])]+8;y0=(FA[vx]-d[vx]+LY)/2;z=1-math.exp(-2.6*a);tx,ty=o['x'],lp(yt,LY-2,o['y']);x=lp(x0,tx,z)+3*math.sin(t*1.7+o['r']);y=lp(y0,ty,z)+2.5*math.cos(t*2.1+o['r'])-10*math.sin(math.pi*z)*(1-z)
            if o['pl']:_b(im,x,y,3.4,hx('9a5a10 dc9a28 ffd666 fff4b8'),(60,20,20))
            else:M.spr(im,RB[0][int(o['s']+t*1.5)%8],x,y)
    im[LIGM]=LIGI[LIGM]
    if q>0:
        for o in PT[:40]:
            a=q-o['e']*2.6
            if a>0:x=150+(o['x']-150)*.13;y=LY+6+(o['y']*70)*(1-math.exp(-1.6*a));M.spr(im,RB[o['s']%2][o['s']],x,y)
    k=kk&TOPM[ys,xs];im[k]=TOP[ys,xs][k];return im
