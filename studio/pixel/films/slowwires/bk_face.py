"""her face: 0 mirror (front), turned a little; and the head in profile with the brain inside"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowwires')
import geope
from geope import *
from facepe import paint
A_='/home/claude/px/vid/slowwires/a/'
SKH=hx('30120e 542418 7c3c28 a05a3c be7c58 d69a74 e8b892 f4d0ae fce4cc fff4e6 ffffff')
ICE=hx('101a38 1e305a 34507e 5070a0 7090ba 92b0d2 b2cce2 d0e2ee e8f2f8 f8fcff ffffff')
PLUM=hx('16061a 280c2e 3e1644 56225c 703274 8a488c a464a2 bc86b8 d4accf e8d0e4 f8eef6');UN=hx('0a1226 142040 22345c 34507c 4c6c9a 6c8cb4 90acca b2c8de d2e2ee ecf4fa ffffff')
def shape(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.075*w)-.006;v[:,1]+=.10*(v[:,1]-.752)*w*(v[:,1]<.752)
    return v
geope.TUc=UN;L=[('skinf','.',SKH,'skin'),('hijab','.',ICE,'x'),(D+'tunic.glb','.',PLUM,'skin',drape)];f=lambda v,n:shape(hijab(v,n),n);o={}
for k,yw,pt in(('front',0,2),('turn',-17,4)):
    d=fix(sprite(L,300,520,ext=.42,cen=(-.004,.690,0),yaw=yw,pitch=pt,aon=16,deform=f));o[k]=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32))
d=sprite(L[:2],300,520,ext=.52,cen=(0,.735,-.045),yaw=90,pitch=0,aon=8,deform=f);b=[x for _,x in load('hra/skinf.glb')][0].bounds;print(b)
o['prof']=dict(im=d['im'],m=d['m'],N=None)
bz=lambda v,n:np.stack([v[:,0]*.90,(v[:,1]-.835)*.90+.795,(v[:,2])*.90-.043],1)
g=sprite([('brain','.','brain','brain')],300,520,ext=.52,cen=(0,.735,-.045),yaw=90,pitch=0,aol=.012,deform=bz);o['brain']=dict(im=g['im'],m=g['m'])
pickle.dump(o,open(A_+'face.pkl','wb'))
W_=[dict(im=paint(o[k]['im'],o[k]['P'],o[k]['face'],a,w,(0,0),1,0,s,0,.05,tired=.6),m=o[k]['m']) for k,a,w,s in(('front',.8,.55,0),('turn',.75,1.,0),('front',.95,0,.8))]
c=d['im'].copy();c[g['m']]=g['im'][g['m']];show(W_+[dict(im=c,m=d['m']|g['m'])],A_+'../t/face.png',k=1.4,bg=(120,150,140))
