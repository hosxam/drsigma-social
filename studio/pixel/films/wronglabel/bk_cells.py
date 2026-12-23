"""islet as a workshop at night, the wall of a muscle cell, fat cells, vessel, desk, belt cloth"""
import sys;sys.path[:0]=['/home/claude/px']
from kit import *
HERE='/home/claude/px/vid/wronglabel/';X,Y=X_,Y_;u8=lambda a:np.clip(a,0,255).astype(np.uint8);DZ=np.tile(B8+.5,(66,38))[:H,:W]
o={}
# ---------- islet
AMB=hx('5a1c0c 8a3410 b85418 dc7c26 f2a43e fcca68 fee79c fffad8');OFF=hx('0c1026 141a38 1e264c 2a3460 384474 4c5a8a 6674a2 8a98c0');ROS=hx('3a0a2a 621844 8c2c5c b4486e d66c80 ee9a98 fcccbc fff0e4');AC=hx('12081c 20102e 321a44 46285a 5c3a70 745088 9470a4 b898c4')
th=np.arctan2(Y-250,X-150);wob=8*np.sin(th*5+1)+6*np.sin(th*3);D=np.hypot(X-150,(Y-250)*.92)-122-wob;IN=D<0
NU=lambda a,b,c:(a,b,c)
kw=dict(seed=4,jit=.34,lw=1.4);a,lab,gap=cells(H,W,31,29,AMB,(58,14,20),nuc=(7,7,((120,30,20),(255,236,170),(255,255,236)),1.),**kw);b,_,_=cells(H,W,31,29,OFF,(4,6,18),nuc=(7,7,((6,8,22),(26,32,62),(44,54,92)),1.),**kw);c,_,_=cells(H,W,31,29,ROS,(48,10,34),nuc=(7,7,((70,16,60),(150,60,120),(206,120,160)),1.),**kw)
bg,_,_=cells(H,W,17,16,AC,(8,4,16),seed=9,nuc=(4,4,((16,8,34),(60,34,96),(96,64,136)),.85),jit=.4)
r=np.random.default_rng(3);cl_=np.stack([r.uniform(-10,310,80),r.uniform(-10,530,80)],1);d=np.sort(np.stack([np.hypot(X-x,Y-y) for x,y in cl_]),0);bg[(d[1]-d[0])<2.6]=(8,4,14);bg[d[0]<3]=(206,170,120);bg=u8(bg*(.62+.38*np.clip(1-D/150,0,1))[...,None])
ids=np.unique(lab[IN]);cen={};alpha=[]
for i in ids:
    k=(lab==i)&IN;n=k.sum()
    if n<60:continue
    cx,cy=X[k].mean(),Y[k].mean();cen[int(i)]=(cx,cy);dd=np.hypot(cx-150,(cy-250)*.92)
    if dd>84 and r.random()<.42:alpha.append(int(i))
CAPS=[bez([(-10,150),(60,190),(90,120),(150,180),(190,260),(250,250),(310,330)],60),bez([(-20,470),(60,350),(60,260),(130,300),(180,330),(230,350),(310,420)],60)]
cap=np.zeros((H,W,3),np.uint8);cm=np.zeros((H,W),bool);CP=hx('24040f 4a0c1c 781828 a42c38 c8484a')
for P in CAPS:
    q,_=polyd(X,Y,P);cap[q<9]=(30,6,18);k=q<7.6;cap[k]=(240,150,140);k=q<6;cap[k]=ramp(np.clip(.7-.08*q+.05*noise(H,W,2,5),0,.99),CP,.8)[k];cm|=q<9
rim=(np.abs(D)<1.6);r2=(D>1.6)&(D<5);r3=(D>5)&(D<6.6)
for im in(a,b,c,bg):im[rim]=(20,8,18);im[r2]=(226,176,150);im[r3]=(16,6,14)
o['islet']=dict(bg=bg,on=a,off=b,al=c,lab=np.where(IN&(np.abs(D)>=1.6),lab,-1).astype(np.int32),cen=cen,alpha=alpha,cap=cap,cm=cm,caps=CAPS,inn=IN,gap=gap.astype('f4'))
# ---------- wall of a cell seen from the blood: fat heads packed, some proteins
P=[]
for j in range(-1,56):
    for i in range(-1,34):P.append((i*9.4+(j%2)*4.7+r.uniform(-.7,.7),j*9.4+r.uniform(-.7,.7)))
P=np.array(P);from scipy.spatial import cKDTree
d,i=cKDTree(P).query(np.stack([X.ravel(),Y.ravel()],1));d=d.reshape(H,W);i=i.reshape(H,W);dx,dy=X-P[i][...,0],Y-P[i][...,1];nz=np.sqrt(np.clip(1-(d/5.0)**2,0,1));v=.18+.44*nz-.05*(dx+dy*1.3)+.10*noise(H,W,20,4)+r.uniform(-.05,.05,len(P))[i]
WL=hx('200a30 3a1450 5a2470 7e3a88 a4569a c87aa8 e6a4ba f8d2d4');im=ramp(np.clip(v,0,.99),WL,.7);im[d>4.7]=(24,8,34)
for k_ in range(15):
    x,y,s=r.uniform(0,300),r.uniform(0,520),r.uniform(9,15)
    if abs(x-165)<95 and abs(y-250)<115:continue
    kit_=hx('0c2030 144050 1e6a78 38989a 6cc4b8 b4e8d8 eefff6');M.blob(im,x,y,s,s*.85,kit_,(8,10,26));M.blob(im,x+s*.7,y+s*.4,s*.6,s*.6,kit_,(8,10,26))
o['wall']=u8(im*np.clip(1.12-.0016*np.hypot(X-150,Y-250),.55,1.1)[...,None])
# ---------- fat cells and the vessel beneath
FP=hx('5a3408 8a5a10 b88420 dcac3c f2cc62 fce494 fff4c4 ffffee');pts=np.array([(20,20),(96,-6),(176,24),(262,8),(60,104),(142,112),(226,100),(306,110),(10,190),(98,206),(184,200),(270,196)],float);rad=np.array([46,42,46,46,44,46,46,40,40,46,48,46],float)
bgF=ramp(np.clip(.36+.10*noise(H,W,7,3)+.05*noise(H,W,2,6),0,.99),hx('1a0a14 34121e 541e28 763030 9a4a3c b86a4c'),.9)
F=[]
for (x,y),R in zip(pts,rad):
    n=int(R)+8;yy,xx=np.mgrid[-n:n+1,-n:n+1].astype(float);an=np.arctan2(yy,xx);q=np.hypot(xx,yy)*(1+.035*np.sin(an*3+x)+.02*np.sin(an*5+y));z=np.zeros((2*n+1,2*n+1,3),np.uint8);m=q<R;v=.60-.0085*(xx*.7+yy)*46/R-.10*(q/R)**3+.04*noise(2*n+1,2*n+1,3,int(x)+5);z[m]=ramp(np.clip(v,0,.99),FP,.8)[m];e=(q>=R-3.2)&(q<R-1.4);z[e]=(255,240,190);e=(q>=R-1.4)&(q<R+.2);z[e]=(70,30,10);hl=((xx+R*.36)/(R*.30))**2+((yy+R*.44)/(R*.16))**2<1;z[hl]=(255,255,236);nu=((xx-R*.62)/8)**2+((yy-R*.62)/5)**2<1;z[nu]=(96,44,100);F.append(dict(im=z,m=q<R+.2,x=x,y=y,R=R))
o['fat']=dict(bg=bgF,cells=F)
V0,V1=300,440;wv=4*np.sin(X*.035+1);T0,T1=Y-(V0+wv),(V1+wv)-Y;L=(T0>0)&(T1>0);ves=np.zeros((H,W,3),np.uint8);vm=(T0>-12)&(T1>-12);ves[vm]=(26,6,20)
base=np.clip(.34+.30*np.sin(np.pi*np.clip(T0/140,0,1))+.06*noise(H,W,2,6,4.5),0,.99);va=ves.copy();ves[L]=ramp(base,hx('24040f 430a1a 6a1426 902432 b23c40'),.9)[L];va[L]=ramp(base,hx('1c1406 3c2c08 625010 8a781c b2a438'),.9)[L]
for z in(ves,va):
    for T in(T0,T1):
        k=(T<=0)&(T>-10);z[k]=ramp(np.clip(.62+.10*np.sin(X*.10)+.05*T,0,.99),hx('7a1e34 a83c48 d06058 ee9078 fcc4a4'),.8)[k];z[(T<=0)&(T>-10)&(np.abs((X+20)%74-37)<.9)]=(60,10,26)
        for x in range(17,320,74):y=(V0-5 if T is T0 else V1+5)+4*math.sin(x*.035+1);cv2.ellipse(z,(x,int(y)),(12,4),0,0,360,(52,20,84),-1);cv2.ellipse(z,(x-1,int(y)-1),(8,1),0,0,360,(136,96,190),-1)
o['ves']=dict(n=ves,a=va,m=vm,lum=L)
# ---------- desk
v=.42+.05*np.sin(Y*.55+3*noise(H,W,22,5)+X*.02)+.07*noise(H,W,3,5,14)+.10*noise(H,W,30,8);v-=.16*((np.abs((Y+.12*X)%104)<1.6));im=ramp(np.clip(v,0,.99),hx('0c0c2a 161840 24285c 363e7c 4c589a 6a78b8 92a0d2'),.9);u=X+.7*Y;w=((u>120)&(u<230))|((u>246)&(u<360));f=np.where(w,1.12,.70);f=np.floor(f*8+DZ*.8)/8;o['desk']=u8(im*f[...,None]*np.array([1.06,1.,.94]))
# ---------- folder: 236 x 300
fh,fw=316,240;yy,xx=np.mgrid[0:fh,0:fw].astype(float);z=np.zeros((fh,fw,3),np.uint8);m=np.zeros((fh,fw),bool);n=noise(fh,fw,1.4,3)+noise(fh,fw,12,4)
MAN=hx('6a3410 965420 c07c34 dea050 f0c074 fad89c fee9c0 fff6de');body=(yy>=24)&(xx<236)&(yy<312);tabk=(yy>=4)&(yy<26)&(xx>14)&(xx<104+(yy-4)*.8);m=body|tabk;v=.66+.03*n-.0006*(yy+xx);v-=.12*((xx>228)&body);z[m]=ramp(np.clip(v,0,.99),MAN,.7)[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)),borderValue=0)>0);z[e]=(60,26,14);z[(yy>=26)&(yy<28)&(xx>2)&(xx<233)]=(255,240,204)
pg=(yy>=42)&(yy<300)&(xx>=14)&(xx<222);sh=np.roll(np.roll(pg,3,0),3,1)&~pg&m;z[sh]=u8(z[sh]*.6);z[pg]=ramp(np.clip(.80+.02*noise(fh,fw,1.2,8)-.0004*yy,0,.99),hx('a49cb4 c2bccc dad6e0 ece8ec f8f4f0 ffffff'),.6)[pg];e=pg&~(cv2.erode(pg.astype(np.uint8),np.ones((3,3)),borderValue=0)>0);z[e]=(70,60,88)
for i,(y,wd) in enumerate(((60,74),(74,96),(88,60),(102,86),(116,70))):cv2.rectangle(z,(110,y),(110+wd,y+4),(120,126,170) if i else (60,64,120),-1)
for i,y in enumerate(range(246,296,12)):cv2.rectangle(z,(26,y),(26+[170,140,184,110,150][i%5],y+3),(168,172,204),-1)
cv2.rectangle(z,(24,54),(98,136),(40,36,60),-1);o['folder']=dict(im=z,m=m,photo=(26,56,71,79),slot=(118,190))
# ---------- dress cloth and belt strap
PR=hx('0e1034 191d52 272e74 384298 4c5abc 6676d6 8596e8 a8b6f2 c8d2f8');fo=np.sin(X*.16+1.4*np.sin(Y*.02)+.6*noise(H,W,16,3))+.5*np.sin(X*.33+Y*.03+2);o['cloth']=ramp(np.clip(.50+.15*fo+.03*noise(H,W,1.1,4)-.0004*(X-150),0,.99),PR,.8)
sw=520;yy,xx=np.mgrid[0:46,0:sw].astype(float);LE=hx('2a0812 4c1020 741c30 9c2e40 c04a52 da6e6a f09c8c fccebc');v=.52+.22*np.cos((yy-16)/46*3.1)-.25*(np.abs(yy-22.5)/22.5)**6+.05*noise(46,sw,1.5,3)+.05*noise(46,sw,9,4);st=ramp(np.clip(v,0,.99),LE,.8);st[(yy<1)|(yy>44)]=(30,6,16)
for y in(6,39):st[y,(np.arange(sw)%9)<5]=(255,220,180)
o['strap']=st;pickle.dump(o,open(HERE+'a/cells.pkl','wb'));T=[]
i2=o['islet'];q=bg.copy();q[IN]=a[IN];k=np.isin(lab,alpha)&IN;q[k]=c[k];q[cm]=cap[cm];T.append(q);q=q.copy();q[IN]=b[IN];q[k]=c[k];q[cm]=cap[cm];T.append(q);T.append(o['wall']);q=bgF.copy()
for f in F:
    n=f['m'].shape[0]//2
    y0,x0=int(f['y'])-n,int(f['x'])-n
    for (yy_,xx_) in zip(*np.nonzero(f['m'])):
        if 0<=yy_+y0<H and 0<=xx_+x0<W:q[yy_+y0,xx_+x0]=f['im'][yy_,xx_]
q[vm]=va[vm];T.append(q);q=o['desk'].copy();q[100:416,30:270][m]=z[m];T.append(q);q=o['cloth'].copy();q[300:346]=st[:,:300];T.append(q);cv2.imwrite(HERE+'t/cells.png',np.concatenate(T,1)[...,::-1])
