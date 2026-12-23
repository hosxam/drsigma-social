import sys;sys.path.insert(0,'/home/claude/px/vid/twovillages')
from geo import *
import geo,time,pickle
from facep import paint,vn
W1=dict(HV=hx('2a1206 4a220a 743a0c 9c5410 c47218 e0922a f0ae48 f8c670 fcdc9c fff0cc ffffff'),TI=hx('1c0a10 34121c 501c28 702a34 8e3c42 aa5252 c26e68 d68e84 e8b0a4 f6d4c8 ffffff'),SK=hx('2a100e 482018 6a3424 8e4c34 b0684a cc8864 e0a67e eec09a f8d8b8 ffecd6 ffffff'),TU=hx('1c0a06 34140a 502010 6e3018 8c4422 a85c30 c07a48 d49a68 e6bc92 f4dcc0 ffffff'))
W2=dict(HV=hx('04201c 083630 0e5046 166c5e 208a78 34a892 56c2aa 82d6c0 aee8d6 d8f6ec ffffff'),TI=hx('0c1024 161c3c 222c58 304074 425690 5870aa 748cc0 94a8d4 b8c6e6 dae2f4 ffffff'),SK=hx('1c0c0a 34180f 50281a 703c28 90543a ac7050 c48c6a d8a888 ebc8ac fae4d0 ffffff'),TU=hx('04141a 08242c 0e3842 164e5a 206674 34808e 5298a4 78b2ba a2ccd0 cee6e6 ffffff'))
def pk(d):P=d['P'].astype(np.float32);return dict(im=d['im'],m=d['m'],face=d['face'],P=P,nz=(vn(P,62,7)+.45*vn(P,130,8)).astype(np.float32))
def one(w,yaw,ww,hh,ext,cen,sm=0.):
    geo.TUc=w['TU'];t=time.time()
    d=sprite([('skinf','.',w['SK'],'skin'),('hijab','.',w['HV'],'x'),(D+'tunic.glb','.',w['TI'],'skin',drape)],ww,hh,ext=ext,cen=cen,yaw=yaw,pitch=1,aon=14,deform=lambda v,n:hijab(lips(v,0,sm) if n=='VH_F_skin' else v,n));print(yaw,time.time()-t,flush=True);return pk(fix(d))
A=[one(W1,y,176,320,.47,(.0,.690,0)) for y in(6,16,28)]
B=[one(W2,y,176,320,.47,(.0,.690,0)) for y in(-6,-16,-28)]
G=one(W2,-9,300,520,.46,(.004,.690,0))
pickle.dump((A,B,G),open(D+'women.pkl','wb'))
S=[]
for L in(A,B):
    for d in L:
        a=dict(d);a['im']=paint(d['im'],d['P'],d['face'],o=1.1,worry=.6,nz=d['nz']);z=np.full(a['im'].shape,90,np.uint8);z[a['m']]=a['im'][a['m']];S.append(z)
cv2.imwrite('/home/claude/px/vid/twovillages/t.png',np.repeat(np.repeat(np.concatenate(S,1),2,0),2,1)[...,::-1])
