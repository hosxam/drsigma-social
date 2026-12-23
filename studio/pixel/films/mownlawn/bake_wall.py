"""the vaginal wall in section (flat lining cells on a floor, soft tissue below), healthy and inflamed; the opposite wall; yeast threads as a growth map"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
AD='/home/claude/px/vid/mownlawn/a/';HERE='/home/claude/px/vid/mownlawn/'
Y,X=np.mgrid[0:H,0:W].astype(float)
TOP=262;BASE=386
top=TOP+5*np.sin(X/41+.4)+2.5*np.sin(X/17+1);base=BASE+10*np.sin(X/38+.6)+4*np.sin(X/15)
u=np.clip((base-Y)/(base-top),0,1);inside=(Y>top)&(Y<base)
def tiss(rows,seed,jit=.25):
    r=np.random.default_rng(seed);tot=sum(a for a,b in rows);P=[];y=0
    for h,w in rows:
        n=int(W/w)+3;off=r.uniform(0,w)
        for i in range(n):P.append(((i-1)*w+off+r.uniform(-jit,jit)*w,(y+h/2+r.uniform(-jit,jit)*h*.55)/tot,w,h))
        y+=h
    P=np.array(P);sc=BASE-TOP;yy=u*sc;d1=np.full((H,W),1e9);d2=d1.copy();I=np.zeros((H,W),int);hh=P[:,3]*sc/tot
    for i,(px,pu,w,h) in enumerate(P):d=np.sqrt(((X-px)/w)**2+((yy-pu*sc)/hh[i])**2);k=d<d1;d2=np.where(k,d1,np.minimum(d2,d));I[k]=i;d1=np.where(k,d,d1)
    pw,ph=P[I,2],hh[I];return P,I,(X-P[I,0])/pw,-(yy-P[I,1]*sc)/ph,(d2-d1)*np.minimum(pw,ph),r.uniform(-.09,.09,len(P))[I]
def paint(q,seed,red):
    P,I,dx,dy,gap,ton=q;n1=noise(H,W,1.1,seed,1.6);n2=noise(H,W,2.2,seed+1);v=.56+ton-.40*(dy+dx*.5)+.035*n1-.26*np.clip(1-gap/3.2,0,1)
    pals=[hx('5a1a4a 8c2c62 ba4c7c dc7296 f29cb2 ffc6cc ffe8e4'),hx('70204e a83a68 d26086 ee8ca2 fcb4bc ffd8d6 fff2ee'),hx('8a3058 c25a7c e688a0 f8b0ba ffd0d0 ffe8e4 fffaf6')] if not red else [hx('4a0418 7a0a20 b01a2a d83a38 f0624c ff9470 ffc8a4'),hx('5a081c 940f24 cc2832 ec4c42 fc7a5c ffaa86 ffdcc0'),hx('78142a b42a36 e24e48 f8785e ffa27e ffc8a6 ffeada')]
    lev=np.clip(np.floor(u*3+.09*n2+BM*.35-.2),0,2).astype(int);im=np.zeros((H,W,3),np.uint8)
    for i,p in enumerate(pals):im[lev==i]=ramp(np.clip(v+.05*u,0,.99),p,.7)[lev==i]
    im[gap<.9]=(84,16,58) if not red else (64,4,18);hl=(gap>1.4)&(gap<2.6)&(dy<-.12)&(dx<.25)&(np.random.default_rng(seed).random((H,W))<.7);im[hl]=np.clip(im[hl].astype(int)+(40,40,38),0,255)
    fr=np.interp(P[I,1],[0,.12,.35,.7,1],[.32,.29,.22,.15,.11]);ry=np.where(P[I,1]>.7,.16,np.where(P[I,1]<.09,.36,.30));k=(dx/fr)**2+(dy/ry)**2;im[k<1]=(74,22,104) if not red else (70,8,40);im[k<.72]=(118,50,150) if not red else (124,24,58);im[(k<.42)&(dy<0)&(dx<0)]=(184,118,206) if not red else (206,84,96);return im
def under(im,red):
    d=Y-base;v=.46+.10*noise(H,W,5,21,3)+.10*np.sin((d+6*noise(H,W,9,4,2))/5.)-.10*np.clip(d/110,0,1);s=ramp(np.clip(v,0,.99),hx('2a0a34 441648 662660 8c3e78 b05c8c ce82a4 e8aabe') if not red else hx('38040e 5c0a18 881824 b03034 d05044 e87c60 f8ac88'),.9);k=d>=0;im[k]=s[k];r=np.random.default_rng(4)
    for i in range(26):
        x0=r.uniform(-40,W);y0=BASE+26+r.uniform(0,110);p=bez([(x0,y0),(x0+30,y0+r.uniform(-14,14)),(x0+70,y0+r.uniform(-14,14)),(x0+100,y0)],14);dd,_=polyd(X,Y,p);q=(dd<.8)&(d>14);im[q]=(222,160,184) if i%2 else (164,104,142)
    for cx,cy,rx,ry in VES:
        g=1.45 if red else 1.;e=((X-cx)/(rx*g))**2+((Y-cy)/(ry*g))**2;im[e<1.35]=(60,10,28);im[e<1.22]=(240,130,126);im[e<1.0]=(130,24,44);im[e<.86]=ramp(np.clip(.5-.2*(Y-cy)/ry,0,.99),hx('4a0612 7a0c1c a21626') if red else hx('3a0612 5c0c1c 7e1626'),.8)[e<.86]
    for o,c in((-3,(60,8,44)),(-2,(255,232,190)),(-1,(252,206,160)),(0,(236,170,140)),(1,(190,110,110)),(2,(120,56,84)),(3,(44,8,40))):im[np.abs(d-o)<.52]=c
VES=((62,446,24,12),(212,460,32,13),(134,494,20,10))
q=tiss([(16,13),(16,16),(17,20),(18,25),(17,30),(15,35),(12,40),(10,44),(8,46)],3);im,rd=paint(q,3,0),paint(q,3,1)
# the space above: dim, with the opposite wall (and its own lawn) far away and out of focus
g=np.clip(Y/TOP,0,1);lum=ramp(np.clip(.16+.52*g**1.5+.07*noise(H,W,20,6,1.8)+.05*np.sin(Y/26+X/90),0,.99),hx('1c0630 2e0c46 46165c 642472 863884 aa5294 cc74a4 e69cb6 f8c4c8'),.9)
ot=44+7*np.sin(X/37+2)+3*np.sin(X/13);far=ramp(np.clip(.52+.10*np.sin(X/7.)*.4+.10*noise(H,W,3,8)-.30*(1-Y/60),0,.99),hx('200838 34104e 4e1c64 6c2c78 8c428a'),.9);k=Y<ot;lum[k]=far[k];lum[np.abs(Y-ot)<1.4]=(150,84,150)
r=np.random.default_rng(2)
for i in range(120):
    x=r.uniform(-4,W+4);y=float(np.interp(x,np.arange(W),ot[0]));L=r.uniform(14,30);b=r.uniform(-6,6);c=(30,78,76) if i%2 else (40,100,84);cv2.line(lum,(int(x),int(y)),(int(x+b),int(y+L)),(22,30,56),5);cv2.line(lum,(int(x),int(y)),(int(x+b),int(y+L)),c,3)
for a,z in((im,0),(rd,1)):
    k=Y<=top;a[k]=lum[k];under(a,z);a[np.abs(Y-top)<1.2]=(255,232,226) if not z else (255,190,160);a[np.abs(Y-top+1.8)<.8]=(56,8,50)
# ---- yeast threads: paint once, reveal by birth time
r=np.random.default_rng(11);SEED=[(34,0),(82,0),(131,0),(178,0),(226,0),(270,0)];SEED=[(x,float(top[0,x])-6) for x,_ in SEED]
TI=np.zeros((H,W,3),np.uint8);TT=np.full((H,W),9.);BUD=[]
def tube(pts,t0,t1,w):
    d,p=polyd(X,Y,pts);n=len(pts);k=d<w+1.5;tt=t0+(t1-t0)*p;L=np.linalg.norm(np.diff(pts,axis=0),axis=1).sum()
    new=k&(TT>8) | (d<w);TI[k&(TT>8)]=(74,38,52);gx=np.gradient(d,axis=1);gy=np.gradient(d,axis=0);v=.62-.30*(d/w)*((gx+gy)*.7)-.30*(d/w)**3+.03*noise(H,W,1.2,5);m=d<w;TI[m]=ramp(np.clip(v,0,.99),hx('8a5a54 b88470 dcb090 f2d6b2 fdeed2 fffaea ffffff'),.7)[m];sp=m&(np.abs(((p*L)%17)-8.5)<.7);TI[sp]=(170,116,100);TT[new]=np.minimum(np.where(TT[new]>8,9,TT[new]),tt[new])
def grow(x,y,a,L,t0,t1,w,down,dep=0):
    P=[(x,y)];n=9
    for i in range(n):a+=r.normal(0,.20)+(.10*(math.pi/2-a) if down else 0);x+=math.cos(a)*L/n;y+=math.sin(a)*L/n;P.append((x,y))
    P=np.array(bez(P,26));tube(P,t0,t1,w)
    if dep<2:
        for j in range(2 if dep==0 else 1):
            q=r.uniform(.35,.8);i=int(q*25);s=(-1)**j;b=math.atan2(*(P[min(25,i+1)]-P[i-1])[::-1])+s*r.uniform(.5,.9);grow(P[i][0],P[i][1],b,L*r.uniform(.4,.6),lp(t0,t1,q),min(1,lp(t0,t1,q)+(t1-t0)*.6),w*.86,down,dep+1)
    for q in(.45,.75):
        i=int(q*25);BUD.append((P[i][0]+r.uniform(-4,4),P[i][1]+r.uniform(-4,4),lp(t0,t1,q)+.10,r.uniform(.5,.75)))
for j,(x,y) in enumerate(SEED):
    for a,L,dn in((1.57+r.uniform(-.3,.3),r.uniform(82,118),True),(-1.57+r.uniform(-.7,.7),r.uniform(48,84),False)):grow(x,y,a,L,.02*j,.62+.05*(j%3),2.9,dn)
TT[Y>base-5]=9.
hyp=dict(im=TI,t=TT.astype(np.float32),bud=BUD)
pickle.dump(dict(im=im,red=rd,top=top[0],base=base[0],inside=inside,seed=SEED,hyp=hyp,ves=VES,lum=lum),open(AD+'wall.pkl','wb'))
a=rd.copy();k=TT<2;a[k]=TI[k];b=im.copy();k=TT<.35;b[k]=TI[k];cv2.imwrite(HERE+'t/w.png',cv2.resize(np.concatenate([im,b,a],1),None,fx=1.7,fy=1.7,interpolation=0)[...,::-1])
