import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/cdiff')
from kit import *
from bake_bugs import *
from scipy.ndimage import gaussian_filter as gf
o={}
# ---- giant spore, cut open on one side: hairs, plated coat, cortex, membrane, core
CX,CY=150,226;X,Y=X_,Y_
rot=-.35;c,s=math.cos(rot),math.sin(rot);U=((X-CX)*c+(Y-CY)*s);V=(-(X-CX)*s+(Y-CY)*c)
def E(a,b):return np.hypot(U/a,V/b)
R=E(104,84)
nz=noise(H,W,2,3)
def shade(q,k=1.):  # sphere-like light
    z=np.sqrt(np.clip(1-q*q,0,1));nx=U/104*c-V/84*s;ny=U/104*s+V/84*c;return .18+.62*np.clip(-nx*.5-ny*.62+z*.62,0,1)*k
sh=np.zeros((H,W,4),np.uint8)
P=hx('0e0b16 1c1826 2f2a3c 484256 676077 8a849c b2aebf dad8e0 ffffff')
im,i,gap=cells(H,W,24,20,P,(10,8,16),seed=11,rot=.4,jit=.34,lw=1.6,tone=.0*X)
sph=shade(R);r=np.random.default_rng(2);ton=r.uniform(-.06,.06,i.max()+1)[i]
v=sph*1.0+ton+.05*nz*.5-np.clip(1-gap/4,0,1)*.20;v+=.35*np.clip(shade(R)*1.25-.72,0,1);coat=ramp(np.clip(v,0,.99),P,.6);coat[gap<1.5]=(12,9,18)
hl=(gap>2)&(gap<3.6);dv=np.roll(gap,2,0)<np.roll(gap,-2,0);k=hl&dv&(sph>.42);coat[k]=np.clip(coat[k].astype(int)+46,0,255)
m=R<1;sh[m,:3]=coat[m];sh[m,3]=255
# hairs (exosporium)
I=Image.fromarray(np.zeros((H,W,3),np.uint8));d=ImageDraw.Draw(I)
for a in np.linspace(0,2*np.pi,120,endpoint=False):
    q=r.uniform(5,11);x0,y0=103*math.cos(a),83*math.sin(a);x1,y1=(103+q)*math.cos(a+.03),(83+q)*math.sin(a+.03);g=lambda x,y:(CX+x*c-y*s,CY+x*s+y*c);d.line([g(x0,y0),g(x1,y1)],fill=(118,108,134) if a%1<.5 else (74,66,90),width=2)
h=np.array(I);k=h.any(-1)&~m;sh[k,:3]=h[k];sh[k,3]=255
e=(R>=1)&(R<1.022);sh[e]=(8,6,12,255)
o['shell']=sh
# window: wedge with layers inside
wob=.02*noise(H,W,5,9)
Rw=np.hypot((U-10)/74,(V+2)/56)+wob*.6
win=Rw<1
lay=np.zeros((H,W,3),np.uint8)
def put_layer(mask,pal,val):lay[mask]=ramp(np.clip(val,0,.99),hx(pal),.7)[mask]
q=Rw
put_layer(q<1.0,'1a1626 2c263c 453d56 645b78',.75-1.0*np.clip(1-(q-.90)/.1,0,1)*0+.12*np.sin(q*170)-.3*(V/60))
put_layer(q<.885,'3a2620 6a4630 a07448 d2a868 f0d49a fff2cc',.55+.10*np.sin(q*95+nz*.4)-.0045*V-.0025*U+.05*nz)
put_layer(q<.60,'14040c 14040c',.5+0*X)
put_layer(q<.575,'3a0a4a 6a1a78 9c38a0 cc68c4 f0a8e4',.55-.006*V)
put_layer(q<.535,'14040c 14040c',.5+0*X)
o['win']=win;o['layers']=lay;ring=(Rw>=1)&(Rw<1.03);o['winring']=ring
core=q<.52;t2=np.arctan2(V,U*.75);
o['core']=core
cf=[]
for f in range(12):
    ph=f/12*2*np.pi;v=.30+.35*np.clip(1-q/.52,0,1)+.24*np.sin(9*np.hypot(U*.8,V)/9*1.0+2*t2+ph)*np.clip(q*3,0,1)+.06*nz-.004*V;cf.append(ramp(np.clip(v,0,.99),hx('2c0410 5c0a20 9c1430 d8303c ff6a4c ffb27c fff0c4'),.7))
o['coref']=cf
cr=[(CX-6,CY-112),(CX+10,CY-78),(CX-12,CY-52),(CX+12,CY-20),(CX-14,CY+12),(CX+10,CY+40),(CX-10,CY+68),(CX+6,CY+112)]
o['crack']=np.array(cr);xs=np.interp(Y,[p[1] for p in cr],[p[0] for p in cr]);o['side']=X<xs
o['big']={}
for k in('teal','green','gold','blue','lil','pink'):
    import bake_bugs as BB;BB.NP=4;o['big'][k]=bake(k,124,3.0,4)
BB.NP=6;o['cdhuge']=bake('cdn',230,5.2,8)
# capsules, 16 angles, two liveries
def caps(p1,p2,line,sz=92,L=19,rd=12.5):
    out=[]
    for i in range(16):
        a=i/16*2*math.pi;pts=rodpts(sz/2,L,a,0,0,3);A=tube(sz,pts,rd,hx(p1),line,3,tex=.03);B=tube(sz,pts,lambda u:rd-.9+0*u,hx(p2),line,3,tex=.03);Y_1,X_1=np.mgrid[0:sz,0:sz]-sz/2;pr=X_1*math.cos(a)+Y_1*math.sin(a);z=A.copy();z[pr>0]=B[pr>0];k=(np.abs(pr)<.8)&(A[...,3]>0);z[k,:3]=line;out.append(z)
    return out
o['cap1']=caps('0c2a5a 1650a0 2a7ed8 5cb4f6 b4e4ff f8ffff','6a7a8a 98a8b4 c4d0d6 e6eeee ffffff ffffff',(6,12,34))
o['cap2']=caps('5a2a06 9a5410 dc8a1c ffbc3c ffe48a fffbe0','0e4a38 14785a 26ac7c 5cdca4 b0f8d0 f4fff4',(10,20,14))
o['cap1b']=caps('0c2a5a 1650a0 2a7ed8 5cb4f6 b4e4ff f8ffff','6a7a8a 98a8b4 c4d0d6 e6eeee ffffff ffffff',(6,12,34),40,8,5.5)
o['cap2b']=caps('5a2a06 9a5410 dc8a1c ffbc3c ffe48a fffbe0','0e4a38 14785a 26ac7c 5cdca4 b0f8d0 f4fff4',(10,20,14),40,8,5.5)
pickle.dump(o,open(OUT+'macro.pkl','wb'))
im=np.zeros((H,W,3),np.uint8);im[:]=(30,20,48);a=im.copy();k=sh[...,3]>0;a[k]=sh[k,:3];b=a.copy();b[win]=lay[win];b[core]=cf[3][core];b[ring]=(8,6,12)
z=im.copy();M.spr(z,o['cap1'][1],70,70);M.spr(z,o['cap2'][3],200,70);M.spr(z,o['cap1b'][1],70,140);M.spr(z,o['cdhuge'][1][0],150,280);M.spr(z,o['big']['lil'][1][0],80,440);M.spr(z,o['big']['green'][1][0],220,440)
cv2.imwrite('/tmp/cd/mac.png',cv2.resize(np.concatenate([a,b,z],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
