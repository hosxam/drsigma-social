"""lining of the womb under the microscope, hanging from the muscle: ordinary map and changed map on the same glands"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);AD='/home/claude/px/vid/onedrop/a/'
base=120+5*np.sin(X/37)+3*np.sin(X/15+1);q=Y-base
r=np.random.default_rng(11);n1=noise(H,W,1.1,3);n2=noise(H,W,2.4,4);n3=noise(H,W,7,5)
# muscle above
v=.46+.16*np.sin((q*1.0+9*np.sin(X/40)+7*n3)/4.2)+.05*n1+.10*np.clip(q/90,-1,0);mus=ramp(np.clip(v,0,.99),hx('2a0a1e 4c1430 74243e 9a3c4a bc5a56 d87e6c eeaa8c'),.8)
for i in range(70):
    x,y=r.uniform(0,W),r.uniform(0,112);cv2.ellipse(mus,(int(x),int(y)),(5,1),float(10*math.sin(x/40)),0,360,(70,20,70),-1)
# loose tissue between the glands
st,_,_=cells(H,W,7.5,6,hx('6a2038 963446 bc5456 da7a6c f0a288 fcc8a8 ffe4c8'),(120,40,62),seed=6,nuc=(2.4,1.7,((74,26,80),(108,46,116),(150,86,154)),.75),jit=.45,lw=.8)
sp,_,_=cells(H,W,7.0,5.5,hx('3a2458 543676 704c94 8e68ae ac88c6 ccaede e8d6f2'),(24,8,40),seed=6,nuc=(2.6,2.0,((14,4,28),(34,12,52),(80,40,110)),.9),jit=.45,lw=.8)
# glands: small and far apart near the muscle, big and crowded deeper
G=[]
def tryadd(x,d,rx,ry,gap):
    for a in G:
        if math.hypot((x-a[0])/(rx+a[2]),(d-a[1])/(ry+a[3]))<gap:return
    G.append((x,d,rx,ry))
for i in range(120):tryadd(r.uniform(-5,W+5),r.uniform(13,18),r.uniform(6,7.5),r.uniform(6.5,8),1.75)
for i in range(2600):
    d=r.uniform(38,330);k=min(1,(d-30)/70);R=r.uniform(10,12+9*k);tryadd(r.uniform(-10,W+10),d,R,R*r.uniform(.8,1.25),lp(1.15,.93,k))
for i in range(3000):tryadd(r.uniform(-10,W+10),r.uniform(42,330),r.uniform(7,10),r.uniform(7,10),.97)
F=np.full((H,W),9.);I=np.zeros((H,W),int);AN=np.zeros((H,W));RR=np.ones((H,W))
for i,(x,d,rx,ry) in enumerate(G):
    a=np.arctan2(q-d,X-x);wob=1+(.05 if d<30 else .13)*np.sin(a*3+i)+.07*np.sin(a*5+2*i);f=np.hypot((X-x)/rx,(q-d)/ry)/wob;k=f<F;F[k]=f[k];I[k]=i;AN[k]=a[k];RR[k]=(rx+ry)/2
wd=np.clip(6.4/RR,.34,.66)          # wall thickness of one gland, as a fraction
u=(1-F)/wd                         # 0 outside edge, 1 at the hollow
nc=np.round(RR*2*np.pi/4.4);c=(AN/(2*np.pi)*nc)%1;ci=np.floor(AN/(2*np.pi)*nc);jit=((np.sin(ci*12.9+I*78.2)*43758.5)%1)
lx=np.cos(AN)*-.4+np.sin(AN)*-.8
def glands(im,pal,lum,nuc,line,ch):
    w=(F<1)&(u<1);v=.50+.20*(-lx)+.05*n1-.20*np.clip(np.abs(c-.5)*2-.62,0,1)*1.6+.10*(u>.6);im[(F>=1)&(F<1+1.5/RR)]=line;im[w]=ramp(np.clip(v,0,.99),pal,.7)[w]
    uc=.36+(jit-.5)*(.25 if not ch else .62);ex=((c-.5)/(.34 if not ch else .44))**2+((u-uc)/(.25 if not ch else .36))**2;k=w&(ex<1);im[k]=nuc[0];k=w&(ex<.6);im[k]=nuc[1];k=w&(ex<.3)&(lx>0)&(u>uc);im[k]=nuc[2]
    h=(F<1)&(u>=1);im[h]=ramp(np.clip(.45+.30*lx+.10*n2+.2*np.clip(u-1.1,0,1),0,.99),lum,.8)[h];im[h&(u<1+1.2/(RR*wd))]=line
glands(st,hx('741838 a83048 d25458 ee8070 fcae92 ffd8bc'),hx('8c3850 c4706c eeb096 ffdcc0 fff4e2'),((70,18,84),(104,38,124),(170,98,180)),(84,14,46),False)
glands(sp,hx('2a1650 4a2c80 7048a8 9a6cc8 c29ae2 e8ccf8'),hx('1c0e34 30195a 4a2e76 6c4c96'),((8,2,18),(24,8,40),(74,36,104)),(12,2,24),True)
for im in(st,sp):
    k=q<0;im[k]=mus[k];e=np.abs(q)<1.4;im[e]=(76,14,42);e=np.abs(q-2.2)<.9;im[e]=(255,206,170)
lum=ramp(np.clip(.34+.12*noise(H,W,16,8)+.05*n2-.10*(X/W)+.10*(Y/H),0,.99),hx('0a0612 140a1e 20102c 2e183a 40224a'),.9)
pickle.dump(dict(n=st,c=sp,lum=lum,base=base[0],F=F.astype(np.float32),I=I,G=np.array(G),n2=n2.astype(np.float32)),open(AD+'lin.pkl','wb'));print(len(G))
cv2.imwrite('/home/claude/px/vid/onedrop/t/lin.png',cv2.resize(np.concatenate([st,sp],1),None,fx=2.4,fy=2.4,interpolation=0)[:1150,:,::-1])
