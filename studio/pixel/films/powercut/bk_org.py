"""real organ meshes: placenta (baby's side), brain from the left, liver and bowel"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import trimesh
O='/home/claude/px/vid/powercut/a/'
c=np.array([-.020,.202,.160])
PL=[('placenta','basal','uterus','lobe'),('placenta','chorionic_plate',hx('1c0610 420e20 701c30 9c3040 c04c50 da7064 ec987e f8c0a0 fee0c8 fff4e8 ffffff'),'wet'),('placenta','placenta_vessels','vein','tube')]
def go(yaw,pitch,roll,w=300,h=300,ext=.25):
    d=sprite(PL,w,h,ext=ext,cen=c,yaw=yaw,pitch=pitch,roll=roll,aon=20,edge=.0045 if h>200 else .02);return d
if __name__=='__main__':
    if sys.argv[1]=='t':
        ds=[go(0,0,0),go(0,-40,0),go(0,50,0),go(180,0,0),go(0,65,0)];show(ds,O+'../t/o.png',k=1)
        print(ds[0]['names'])
        a=sprite([('brain','Allen_(?!.*(ventricle|atrium))','brain','brain')],270,270,ext=.2,cen=(0,.85,-.01),yaw=-90,pitch=0,aon=16)
        b=sprite([('liver','segment|lobe','liver','lobe'),('sbowel','jejunum|ileum|duod','gut','tube')],270,300,ext=.36,cen=(.0,.28,.03),yaw=-60,pitch=0,aon=16);show([a,b],O+'../t/o2.png',k=1)
    if sys.argv[1]=='go':
        o={}
        for k,a in dict(up=(0,-92,0),face=(-10,-26,0)).items():
            d=go(*a,w=300,h=300 if k=='face' else 170,ext=.25 if k=='face' else .25*170/300);g=(d['im']@np.array([.3,.59,.11]))/255.;h,w=g.shape;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
            def rc(p,v):p=hx(p);return p[np.clip((v*len(p)+(b-.5)*.8).astype(int),0,len(p)-1)]
            ves=d['pid']==2;on=d['im'].copy();on[ves]=rc('7a2408 b8501a e88a2c ffc04c ffe48c fff8d0',np.clip(g*1.35+.1,0,.99))[ves];off=rc('08081e 10122e 1a1e44 262c5a 363e74 4a5490 6470ac 8894c8 b4bee0',np.clip(g*.95,0,.99));off[ves]=rc('10183a 1c2a5c 304684 4c68a8 7894c8 a8c0e0',np.clip(g*1.1,0,.99))[ves];ol=~d['m'];o[k]=dict(on=on,off=off.astype(np.uint8),m=d['m'],ves=ves,root=[float(v) for v in d['pix'](np.array([-.012,.178,.20]))]);print(k,o[k]['root'])
        br=sprite([('brain','Allen_(?!.*(ventricle|atrium))','brain','brain')],270,270,ext=.2,cen=(0,.85,-.01),yaw=-90,pitch=0,aon=22);o['brain']=dict(im=br['im'],m=br['m'])
        bl=sprite([('liver','segment|lobe','liver','lobe'),('sbowel','jejunum|ileum|duod','gut','tube')],270,300,ext=.36,cen=(.0,.28,.03),yaw=-60,pitch=0,aon=22);o['belly']=dict(im=bl['im'],m=bl['m'],pid=bl['pid'])
        pickle.dump(o,open(O+'org.pkl','wb'));show([dict(im=o[k][s],m=o[k]['m']) for k in('up','face') for s in('on','off')],O+'../t/o.png',k=1)
