import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
sys.path.insert(0,'/home/claude/px/mesh')
from organ import sprite
OUT='/home/claude/px/vid/sockbowel/';o={}
X,Y=X_,Y_
# --- large bowel with a 0..1 way from the rectum to the caecum
d=sprite([('colon','(?<!appendix)$','colon','haustra'),('sbowel','jejunum|ileum','gut','tube')],w=300,h=520,ext=.40,cen=(.005,.165,.03),yaw=-4,pitch=2,aon=20)
P=d['P'];nm=d['names'];pid=d['pid'];w=np.full((H,W),9.);p1=lambda v,a,b:np.clip((v-a)/(b-a+1e-9),0,1)
def bb(k):return [(np.percentile(P[k][:,i],2),np.percentile(P[k][:,i],98)) for i in range(3)]
for i,n in enumerate(nm):
    k=pid==i
    if not k.any():continue
    b=bb(k);x,y=P[...,0],P[...,1];print(n,k.sum(),np.round(b,3).tolist())
    q=None
    if 'rectum' in n or 'anal' in n:q=.12*p1(y,*b[1])
    elif 'sigmoid' in n:q=.12+.12*p1(x,*b[0])
    elif 'descending' in n:q=.24+.24*p1(y,*b[1])
    elif 'splenic' in n:q=.48+.04*p1(-x,-b[0][1],-b[0][0])
    elif 'transverse' in n:q=.52+.22*p1(-x,-b[0][1],-b[0][0])
    elif 'hepatic' in n:q=.74+.05*p1(-y,-b[1][1],-b[1][0])
    elif 'ascending' in n:q=.79+.14*p1(-y,-b[1][1],-b[1][0])
    elif 'caecum' in n or 'cecum' in n or 'valve' in n:q=.93+.07*p1(-y,-b[1][1],-b[1][0])
    if q is not None:w[k]=q[k]
o['gut']=dict(im=d['im'],m=d['m'],w=w.astype('f4'),view=d['view'])
# --- X-ray of a small belly (normal looking)
cx=150;hw=np.interp(Y,[30,90,170,260,330,390,440,520],[92,100,98,92,98,108,104,96]);sil=np.abs(X-cx)<hw;e=np.clip((hw-np.abs(X-cx))/60,0,1)
acc=np.where(sil,.16+.17*np.sqrt(e),0.)
acc+=np.where(sil,.10*np.exp(-(((X-98)/62)**2+((Y-150)/52)**2)),0)   # liver
lungs=np.exp(-(((np.abs(X-cx)-46)/34)**4+((Y-52)/42)**4));acc-=.20*lungs*sil
for sx in(-1,1):
    for i in range(6):
        y=26+i*19;w_=62+i*5;S.tubeden(acc,X,Y,bez([(cx+sx*7,y),(cx+sx*w_*.7,y-12),(cx+sx*(w_+20),y+18),(cx+sx*(w_+6),y+40+i*2)],18),3.4,.55)
S.spine(acc,X,Y,cx,12,390,.80)
from scipy.ndimage import distance_transform_edt as edt
def bone_(pts,am=.24,ed=.20):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(pts).astype(np.int32)],1);m=gaussian_filter(m.astype(float),2.2)>.5;q=edt(m);return np.where(m,am+ed*np.exp(-(q/2.2)**2)+.05*np.sin(X/5+Y/7),0)
from scipy.ndimage import gaussian_filter
for sx in(-1,1):
    F_=lambda P_:[(cx+sx*a_,b_) for a_,b_ in P_]
    acc+=bone_(F_([(15,352),(26,336),(44,324),(62,324),(73,338),(70,358),(60,376),(52,396),(34,402),(27,386),(18,372)]))
    acc+=bone_(F_([(6,414),(18,408),(34,410),(36,418),(20,420),(8,424)]),.22,.16)+bone_(F_([(36,424),(44,424),(40,446),(26,456),(20,450),(32,440)]),.22,.16)
    k=np.hypot((X-cx-sx*62),(Y-414))<9;acc+=np.where(k,.26,0);S.tubeden(acc,X,Y,[(cx+sx*72,436),(cx+sx*80,540)],11,.62);acc+=bone_(F_([(56,428),(74,424),(88,430),(84,442),(62,442)]),.2,.12)
acc+=bone_([(cx-14,356),(cx+14,356),(cx+8,392),(cx,402),(cx-8,392)],.12,.10)
r=np.random.default_rng(5);gas=np.zeros((H,W))
def gasloop(pts,rad,g):
    dd,u=polyd(X,Y,bez(pts,24));rr=rad*(1+.16*np.sin(u*26));return np.clip(1-(dd/rr)**2,0,1)**.5*g
for pts,rad,g in(([(196,196),(214,250),(206,300),(196,340)],13,.17),([(108,206),(140,226),(170,214),(196,196)],12,.15),([(176,176),(186,160),(204,150),(214,164)],16,.20),([(118,262),(140,250),(162,266),(150,288)],8,.13),([(160,300),(140,312),(120,300),(106,316)],8,.12),([(150,346),(156,366),(150,386),(146,396)],11,.15)):gas=np.maximum(gas,gasloop(pts,rad,g))
acc-=gas*sil;acc+=.02*noise(H,W,2,3)*sil
xr=ramp(np.clip(acc*1.25,0,.99),hx('04060c 0a121e 142434 22394c 385666 587886 80a0aa aac6cc d2e6e8 f4fcfa'),.8);xr[~sil]=(5,7,13)
o['xray']=xr
# --- ultrasound fan : value map of the target
ap=(150,64);R=np.hypot(X-ap[0],Y-ap[1]);A=np.arctan2(X-ap[0],Y-ap[1]);fan=(np.abs(A)<.66)&(R>26)&(R<352)
tx,ty=150,262;rg=np.hypot((X-tx)/1.06,(Y-ty)/.96);th=np.arctan2(Y-ty,X-tx);rg=rg*(1+.03*np.sin(3*th+.6)+.02*np.sin(5*th));sp=[]
base=.34+.10*noise(H,W,14,3)-.0004*(R-100)
for k0,a in((84,.16),(108,.20),(128,.14)):base+=a*np.exp(-((R-k0-6*np.sin(X/36))/3.4)**2)     # layers of the belly wall
base=np.where((R>112)&(R<330),base-.03+.07*noise(H,W,9,9),base)
def ring(r0,w,a):return a*np.exp(-((rg-r0)/w)**2)
T=np.where(rg<82,.20,base);T=T+ring(80,2.6,.52)+0*T
ins=rg<79;T=np.where(ins,.10+.05*noise(H,W,5,4),T);T+=ring(66,4.6,.46)*1+ring(80,2.8,.10)
T=np.where(rg<60,.13,T);T+=np.where(rg<62,ring(50,5.,.40),0);T=np.where(rg<43,.12+.04*noise(H,W,4,6),T);T+=np.where(rg<46,ring(33,4.6,.52),0)
fatc=(np.hypot((X-tx-52)/16,(Y-ty+4)/34)<1)&(rg<62);T=np.where(fatc,.68+.10*noise(H,W,3,8),T)     # bright mesentery pulled in on one side
core=rg<17;T=np.where(core,.30+.35*np.exp(-(rg/7)**2),T);T-=np.where((np.abs(A-(tx-ap[0])/200)<.20)&(R>288),.10*np.clip((R-288)/40,0,1),0)
o['us']=dict(v=T.astype('f4'),fan=fan,rg=rg.astype('f4'),c=(tx,ty),R=R.astype('f4'),A=A.astype('f4'))
pickle.dump(o,open(OUT+'misc.pkl','wb'))
us=ramp(np.clip(T*(1+.3*noise(H,W,1.3,1)),0,.99),hx('04070c 101a22 223038 3a4a52 5a6c74 82949a acbcc0 d4e0e2 f8fffe'),.8);us[~fan]=(4,7,12)
g=o['gut']['im'].copy();g[~d['m']]=(40,50,60);z=g.copy();k=w<2;z[k]=(np.stack([w*255]*3,-1))[k].astype(np.uint8)
cv2.imwrite('/tmp/sb/m.png',np.concatenate([g,z,xr,us],1)[...,::-1])
