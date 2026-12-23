"""liver big, tall skin cut, quiet ultrasound"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
Q='/home/claude/px/vid/loststreams/'
LV=hx('200810 40101a 641c22 8a2e2c ac4638 c86048 de8060 eea684 f8caae fde6d4 ffffff')
d=sprite([('liver','.',LV,'lobe')],w=300,h=300,ext=.235,cen=(-.034,.335,.03),yaw=6,pitch=-8,aon=22);liv=dict(im=d['im'],m=d['m'])
from kit import *
TH=940;r=np.random.default_rng(4);Y,X=np.mgrid[0:TH,0:W].astype(float);b=np.tile(B8+.5,(TH//8+1,W//8+1))[:TH,:W];n2,n6,n20=[noise(TH,W,s,i+3) for i,s in enumerate((1.6,6,20))]
top=92+4*np.sin(X*.045)+2*np.sin(X*.11+1);rete=226+17*np.sin(X*.082+.6)+7*np.sin(X*.19)
im=ramp(np.clip(.22+.05*n20+.25*np.exp(-((Y-40)/60)**2),0,.99),hx('0a0818 140f28 20183c 302450 443466'),.9).astype(np.uint8)
# dermis : wavy collagen
u=Y+13*np.sin(X*.030+Y*.012)+7*np.sin(X*.07-Y*.02+n20);f=np.sin(u*.42+1.2*n6);v=.46+.17*f+.06*n2+.07*n20-.00020*(Y-230);der=ramp(np.clip(v,0,.99),hx('2c0c24 4a1838 6c284c 8e3c5e b0566e ca7480 e09a98 f2c2b4 fce4d2'),.85).astype(np.uint8);k=Y>=rete;im[k]=der[k];k=(Y>=rete)&(f<-.93);im[k]=(im[k]*.55).astype(np.uint8)
for i in range(70):
    x,y=r.uniform(0,W),r.uniform(262,900);cv2.ellipse(im,(int(x),int(y)),(7,2),r.uniform(-25,25),0,360,(60,18,70),-1);cv2.ellipse(im,(int(x),int(y)-1),(4,1),0,0,360,(140,80,160),-1)
# epidermis : cells flatten towards the top
ep,ci,gap=cells(TH,W,17,15,hx('3c1420 642434 8c3c46 b05a5a cc7c70 e2a08c f2c2a8 fce0ca'),(50,14,30),7,warp=-.8*17*np.sin(X*.082+.6)*np.clip((Y-130)/90,0,1),nuc=(4.4,4.0,hx('2a1048 5a2c86 9a6cc0'),1.))
k=(Y<rete)&(Y>top+20);im[k]=ep[k];k=(Y<rete)&(Y>rete-13);q=ramp(np.clip(.5+.25*np.sin(X*.62)+.05*n2-.02*(rete-Y),0,.99),hx('3a1040 602060 8c3c80 b8609c dc90b8 f6c4d6'),.7);im[k]=q[k]
k=(Y<=top+22)&(Y>=top);q=ramp(np.clip(.62+.22*np.sin((Y-top)*1.45+.8*n6)+.05*n2,0,.99),hx('5a2c30 8a5048 b87c66 dca888 f4d0b0 fff0da'),.7);im[k]=q[k]
for y0 in(top,rete):im[np.abs(Y-y0)<1.3]=(34,8,24)
k=(Y>rete)&(Y<rete+4);im[k]=(250,204,196)
# nerve : one bundle rising, free endings in the epidermis
ends=[(28,176),(66,160),(104,172),(146,152),(188,168),(230,156),(270,172)];tr=bez([(262,940),(240,760),(120,640),(158,470)],50);PT=[]
mid=[(70,340),(70,340),(112,330),(150,320),(200,336),(238,330),(244,330)]
for (ex,ey),(mx,my) in zip(ends,mid):PT.append(np.concatenate([tr,bez([(158,470),(156,410),(mx,my+36),(mx,my)],16)[1:],bez([(mx,my),(mx+(ex-mx)*.2,my-50),(ex+6,ey+66),(ex,ey)],22)[1:]]))
def wire(P,w0,w1,layer):
    for i in range(len(P)-1):
        q=i/(len(P)-1);w=w0+(w1-w0)*q;a,c=tuple(int(z) for z in P[i]),tuple(int(z) for z in P[i+1])
        for dw,col in((5,(40,14,20)),(0,(196,136,40))) if layer==0 else ((-2,(244,200,96)),):
            if w+dw>=1:cv2.line(im,a,c,col,int(round(w+dw)))
for L_ in(0,1):
    wire(tr,11,8,L_)
    for P in PT:wire(P[49:],7,2.2,L_)
wire(tr,11,8,1)
for i in range(3,48,4):cv2.line(im,(int(tr[i][0])-4,int(tr[i][1])),(int(tr[i][0])+3,int(tr[i][1])-1),(150,92,26),1)
for ex,ey in ends:cv2.circle(im,(ex,ey),4,(40,14,20),-1);cv2.circle(im,(ex,ey),3,(255,226,130),-1)
VY=(676,832)
o=dict(liv=liv,skin=im,PT=PT,ends=ends,VY=VY)
pickle.dump(o,open(Q+'a/paint.pkl','wb'));cv2.imwrite(Q+'t/paint.png',np.concatenate([im[:470],im[470:],np.pad(liv['im'],((0,170),(0,0),(0,0)))],1)[...,::-1])
