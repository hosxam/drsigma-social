"""painted sections: skin with one sweat gland, the duct wall, salt cubes, small gate icons"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/sockbowel')
from kit import *
import rend as RD
from rend import Scene,light,edges,color,rot
D='/home/claude/px/vid/saltykiss/assets_local/';X,Y=X_,Y_;o={}
# ------------------------------------------------ salt cubes, ray traced
SP=hx('2a3a5c 4a6890 7a9cc0 aac8e0 d2e6f4 eef8fe ffffff ffffff')
def cube(r,R,crust=False,n=None):
    m=__import__('trimesh').creation.box((r*1.45,)*3)
    if crust:
        r_=np.random.default_rng(int(r*7));L=[m]
        for i in range(4):q=__import__('trimesh').creation.box((r*r_.uniform(.6,.95),)*3);q.apply_translation(r_.uniform(-.62,.62,3)*r);L.append(q)
        m=__import__('trimesh').util.concatenate(L)
    m=__import__('trimesh').Trimesh(m.triangles.reshape(-1,3),np.arange(len(m.triangles)*3).reshape(-1,3),process=False)
    S=Scene();n=int(r*3.4)+5|1;S.add(m.vertices@R.T*np.array([1,-1,1])+[n/2,n/2,0],m.faces,np.zeros((len(m.vertices),4)),1);q=S.cast(c=(n/2,n/2,0),w=n,h=n,aon=16,aol=r);k=q['m'];N=q['N'];v=.30+.62*np.clip(N@np.array([-.42,.78,.46]),0,1)+.10*q['ao']+.0*N[...,0]
    y,x=np.mgrid[0:n,0:n];v+=.10*np.clip(1-np.hypot(x-n*.36,y-n*.34)/(n*.3),0,1);im=ramp(np.clip(v,0,.99),SP,.5);a=np.zeros((n,n,4),np.uint8);dl=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;a[dl]=(16,26,58,255);a[k,:3]=im[k];return a
RT=[rot(35+a,30+8*math.sin(i*2),12*math.cos(i*1.7)) for i,a in enumerate(np.arange(8)*11.25)]
o['salt']=[[cube(r,R) for R in RT] for r in(2.6,3.6,5.,7.)];o['crys']=[[cube(r,RT[i],True) for i in(0,3,5)] for r in(5,8,12)]
# ------------------------------------------------ gate icon (channel runs up and down) : 0 shut 1 open 2 broken
def icon(st,sc=1.):
    n=int(46*sc)|1;c=n//2;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);p=hx('04302c 0a6256 16a088 44d8b4 a4f6dc f0fffa') if st<2 else hx('2a0c08 6a2014 a8402a d8704c f6b08c ffe8d8')
    gap={0:3.5,1:8.5,2:3.0}[st]*sc;a=int(17*sc)
    if st==1:cv2.rectangle(im,(int(c-gap),c-a+2),(int(c+gap),c+a-2),(8,18,44),-1);cv2.rectangle(im,(int(c-gap*.45),c-a+2),(int(c+gap*.45),c+a-2),(150,240,255),-1)
    else:cv2.rectangle(im,(int(c-gap),c-a+3),(int(c+gap),c+a-3),(20,8,16),-1)
    for s in(-1,1):
        r_=(s*(.05 if st==0 else -.05 if st==1 else .16));dy=0 if st<2 else s*2.4*sc
        M.blob(im,c+s*(gap+4.6*sc),c+dy,6.6*sc,18*sc,p,(8,10,20),rot=r_)
        for j in(-1,0,1):cv2.line(im,(int(c+s*(gap+1*sc)),int(c+dy+j*8*sc)),(int(c+s*(gap+8*sc)),int(c+dy+j*8*sc-2*s)),tuple(int(v) for v in p[1]),1)
    if st==2:
        z=np.array([(c-1,c-a),(c+4*sc,c-7*sc),(c-4*sc,c-1),(c+4*sc,c+7*sc),(c-2,c+a)],np.int32);cv2.polylines(im,[z],False,(20,4,8),max(3,int(3.4*sc)));cv2.polylines(im,[z],False,(255,80,60),1)
    k=(im!=(1,2,3)).any(-1);return np.dstack([im,k*255]).astype(np.uint8)
o['ico']={s:[icon(i,s) for i in range(3)] for s in(.55,.8,1.,1.5)}
# ------------------------------------------------ skin block
def skin():
    n1=noise(H,W,1.2,2);n2=noise(H,W,4,5);n3=noise(H,W,16,6);top=86+4*np.sin(X/23+.6)+2.4*np.sin(X/9.)-9*np.exp(-((X-150)/9)**2)*-1;bas=172+13*np.sin(X/15.5+1.2)+4*np.sin(X/7);fat=432+12*np.sin(X/31)+6*np.sin(X/12+1)
    im=bgd('1a0f1c 2c1a2c 46283c 66404e 8a5c60 b28478',4,(70,30,90))
    # dermis with bundles of collagen
    k=Y>bas;w=np.sin((Y+22*np.sin(X/38+.5)+9*n3*2)/4.6+1.3*np.sin(X/21));v=.40+.13*w+.05*n1+.09*n3-.16*np.exp(-(Y-bas)/12)+.05*np.cos((X-60)/90);im[k]=ramp(np.clip(v,0,.99),hx('4a1220 6e2030 96383e b85650 d67c6a eca48a fcccb0'),.8)[k]
    # living epidermis : cells flatten on the way up
    e=(Y<=bas)&(Y>top);u=np.clip((Y-top)/(bas-top),0,1);yy=u**1.55;rw=yy*8.;row=np.floor(rw);cw=15+7*(1-yy);cx=(X+row*7.3+2*np.sin(row*3+X/17))/cw;fx=cx%1;fy=rw%1;d=np.minimum(np.minimum(fx,1-fx)*cw,np.minimum(fy,1-fy)*(9*u+2.5));v=.30+.44*(1-u)+.12*np.clip(d/4,0,1)+.10*(.5-fy)+.03*n1;c=ramp(np.clip(v,0,.99),hx('5a1c3a 843052 ae4e68 d0767e e8a094 f8c8b0 ffe6d0'),.7);c[d<.8]=(96,30,58);nu=(np.hypot((fx-.5)*cw/3.2,(fy-.5)*(9*u+3)/2.5)<1)&(u>.38);c[nu]=(92,40,104);c[nu&(fy<.45)]=(150,86,156);im[e]=c[e]
    h=(Y>top)&(Y<top+17);v=.66+.17*np.sin((Y-top)*1.55+1.5*n2)+.05*n1-.012*(Y-top);im[h]=ramp(np.clip(v,0,.99),hx('9a5a44 c08460 dcac84 f0d0a8 fcecd0 fffaf0'),.8)[h]
    im[np.abs(Y-top)<1.]=(50,18,26);im[np.abs(Y-bas)<.9]=(70,14,40)
    # fat
    t0,_,g0=cells(H,W,30,9,hx('6a3a0c a0641c cc9434 ecc05c fade90 fff4c8'),(74,34,14),5);k=Y>fat;im[k]=t0[k].astype(np.uint8);im[np.abs(Y-fat)<1.4]=(90,34,24)
    # vessels : loops under the ridges, one artery, one vein
    def ves(p,r,pal):
        dd,uu=polyd(X,Y,bez(p,40));q=dd<r;v=.16+.70*np.sqrt(np.clip(1-(dd/r)**2,0,1))-.10*(X-150)/300;im[q]=ramp(np.clip(v,0,.99),pal,.7)[q];im[(dd>=r)&(dd<r+1.2)]=(40,6,18)
    RP=hx('4a0814 8c1420 c42c30 ec6050 ffa888');BP=hx('16183e 2a3068 465498 7484c4 b0bce8')
    ves([(-10,398),(60,384),(130,416),(210,402),(310,392)],6,RP);ves([(-10,414),(70,404),(150,430),(220,420),(310,410)],6,BP)
    for x0 in(28,76,232,276):ves([(x0,392),(x0-16,320),(x0+12,250),(x0-3,186)],2.6,RP);ves([(x0+9,404),(x0+24,320),(x0-2,250),(x0+5,188)],2.6,BP)
    return im,top
im,top=skin()
# the gland : one long tube, coil then duct then corkscrew
a=np.linspace(0,1,900);s=a*math.pi*2.0
q=np.stack([np.sin(5*s+.3+.6*np.sin(2*s)),np.sin(7*s+1.1+.5*np.sin(3*s)),np.sin(8*s+.4)],1)*1.05;q=q/(1+(q**2).sum(1)**3)[:,None]**(1/6);C=q*np.array([62,50,50])+np.array([150,352,0]);p0=C[-1]
up=bez([tuple(p0[:2]),(205,p0[1]-14),(196,300),(156,290),(146,250),(152,215),(150,182)],90);b=np.linspace(0,1,170)
cs=np.stack([150+9*np.sin(b*4.2*2*np.pi)*np.minimum(1,b*6)*np.minimum(1,(1-b)*8),182-96*b,8*np.cos(b*4.2*2*np.pi)],1)
Z=np.r_[np.linspace(p0[2],46,len(up))];C=np.r_[C,np.c_[up,np.r_[np.linspace(p0[2],50,20),np.full(len(up)-20,50.)]],cs+[0,0,50]];rr=np.r_[np.full(900,10.5),np.linspace(10.5,8.2,len(up)),np.linspace(8.2,6.,len(cs))]
# resample evenly
L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];g=np.arange(0,L[-1],3.);C=np.stack([np.interp(g,L,C[:,i]) for i in range(3)],1);rr=np.interp(g,L,rr);print('length',L[-1])
S=Scene();S.tube(C,rr,1,at=np.interp(g,L,np.r_[np.zeros(900),np.ones(len(C)*0+len(L)-900)])[:,None],k=22);q=S.cast(c=(150,260,0),aon=20,aol=20);k=q['m'];A=q['A'];l=A[...,0];nz=q['N'][...,2];v=light(q['N'],q['ao'],None,.16,.20,.60)
cell=(np.abs(np.sin(l/6.2))<.18)|(np.abs(np.sin(A[...,1]*4))<.10);v2=v-.10*cell+.03*noise(H,W,1.3,4);gl=ramp(np.clip(v2,0,.99),hx('3a0e2c 6a1e44 9c3a5c c8606e e88c80 fab89c ffe0c4 fff6e8'),.7);nu=(np.sin(l/3.1)>.55)&(np.cos(A[...,1]*8)>.6)&k;gl[nu]=(gl[nu]*.72+np.array([70,30,90])*.28).astype(np.uint8)
im[np.roll(np.roll(k,6,0),4,1)&~k&(Y>top+3)]=(im[np.roll(np.roll(k,6,0),4,1)&~k&(Y>top+3)]*.6).astype(np.uint8);im[k]=gl[k];cut=k&(nz>.80);rim=k&(nz>.72)&~cut;im[rim]=(74,16,44);w=.34+.30*(nz-.8)/.2+.05*noise(H,W,2,8);im[cut]=ramp(np.clip(w,0,.99),hx('0c2a5a 144884 2470b4 4a9cd8 8accf2'),.7)[cut];e=edges(q['P'],k,5.);im[e]=(34,6,22)
o['skin']=dict(im=im,l=l.astype('f4'),cut=cut&~e,top=top.astype('f4'),end=float(l[k].max()),C=C.astype('f4'))
# ------------------------------------------------ duct wall, close
def duct():
    n1=noise(H,W,1.2,12);n2=noise(H,W,5,15);im=bgd('240a18 3a1222 561e2c 743038 924a48',9,(150,260,300));w=np.sin((X+10*np.sin(Y/30))/3.6);v=.32+.12*w+.08*n2;im=ramp(np.clip(v,0,.99),hx('2c0a18 48142a 6a2438 8c3c48 ac5c5c cc8878'),.8)
    CH_=66
    for sd in(-1,1):
        u=(X-150)*sd;off=0 if sd<0 else 33;wb=54+2.2*np.sin((Y+off)/21*np.pi/1.571);y=(Y+off)%CH_;i=np.floor((Y+off)/CH_);ou=134+3*np.sin((Y+off)/CH_*2*np.pi)
        k=(u>wb)&(u<ou);d=np.minimum(np.minimum(y,CH_-y),np.minimum(u-wb,ou-u));v=.46+.17*np.clip(d/12,0,1)-.20*(y/CH_-.4)-.0010*(X-150)+.05*n2+.03*n1;c=ramp(np.clip(v,0,.99),hx('5e1c40 8a3456 b4546a d67c7e eea696 fcceb4 ffeeda'),.8);c[d<1.6]=(70,14,46);c[(d>=1.6)&(d<2.8)]=(255,206,180);im[k]=c[k]
        k=(u>=ou)&(u<ou+3);im[k]=(60,14,40)
        for j in range(-1,9):
            cy=j*CH_+33-off;cx=150+sd*100;M.blob(im,cx,cy,15,19,hx('2a1450 45247a 6a40a4 966cc8 c4a0e6 eedcfc'),(24,8,40),j+3)
            r=np.random.default_rng(j*7+sd+40)
            for z in range(3):M.blob(im,150+sd*r.uniform(72,84) if z<2 else 150+sd*124,cy+(-20+40*z if z<2 else r.uniform(-14,14)),7,3.4,hx('6a240c a84a1c dc8034 f8b868 ffe8b8'),(54,14,14),rot=r.uniform(-.7,.7))
    l=np.abs(X-150)<53;return im,l
di,dl=duct();o['duct']=dict(im=di,lum=dl)
pickle.dump(o,open(D+'sec.pkl','wb'))
z=np.full((H,W,3),(60,30,40),np.uint8);y=10
for i,L_ in enumerate(o['salt']+o['crys']):
    x=20
    for s in L_:M.spr(z,s,x,y+20);x+=s.shape[1]+3
    y+=46 if i>3 else 26
for i,(s,L_) in enumerate(o['ico'].items()):
    for j,a in enumerate(L_):M.spr(z,a,60+j*80,330+i*46)
cv2.imwrite('/tmp/sk/s.png',cv2.resize(np.concatenate([o['skin']['im'],di,z],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
