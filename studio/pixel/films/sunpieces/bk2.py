import sys;sys.argv=['x','t0']
from bk_body import *
from r3 import S as SD_,shade,rgba,rotm,AD
import bk_cells as BC;import os,math;os.chdir('/home/claude/px/mesh')
print(names(D+'skinp.glb'))
nm=names(D+'skinp.glb')[0]
c=dict(cen=(0,.36,0),ext=1.24,w=360,h=640,yaw=0,pitch=0,aol=.03,aon=10)
z=sprite([(D+'skinp.glb','.',S2,'skin',lambda v:shp(arms(tuck(v)),'')),('hijab','.',CB,'x'),(D+'tunic.glb','.',WT_,'skin',lambda v:arms(drape(v))),(D+'trous.glb','.',CB,'skin')],deform=lambda v,n:shp(hijab(v,n),n) if n=='hijab' else v,edge=.02,**c);z=fix(z,z['names'][0]);z['face']&=z['P'][...,1]>.62
P=z['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.955-.006
o=pickle.load(open(A_+'body.pkl','rb'));o['body']=dict(im=z['im'],m=z['m'],face=z['face'],P=P.astype(np.float32),pid=z['pid'],names=z['names'],tun=z['pid']==2);pickle.dump(o,open(A_+'body.pkl','wb'))
# tunic masks for the portraits: white cloth = everything below the scarf that is pale
f=pickle.load(open(A_+'face.pkl','rb'))
import bk_her
for k,(e,cn,yw,pt) in dict(top=(.64,(-.004,.60,0),0,0),near=(.42,(-.004,.672,0),0,0),turn=(.42,(-.004,.672,0),-12,1)).items():
    d=sprite([('skinf','.',S2,'skin'),('hijab','.',CB,'x'),(D+'tunic.glb','.',WT_,'skin',drape)],300,520,ext=e,cen=cn,yaw=yw,pitch=pt,aon=1,deform=lambda v,n:shp(hijab(v,n),n));f[k]['tun']=d['pid']==2
f['big']['tun']=np.zeros((520,300),bool);pickle.dump(f,open(A_+'face.pkl','wb'))
# loose blebs with violet pieces on the outside
def bleb(z,sc,R,s0):
    r=np.random.default_rng(s0);s=SD_();s.at(R);s.ell((0,0,0),(.86,.82,.8),1,0);s.ell((.5,.35,.1),(.42,.40,.4),1,0,.18)
    for p in BC.fib(13):p=p+r.normal(0,.18,3);p/=np.linalg.norm(p);s.ell(p*[.88,.84,.82],(.17,.17,.17),2,1)
    a=s.render(z,z,0,0,sc,4,.5);return rgba(*shade(a,{1:(BC.KD,.3,1.08),2:(BC.VG,.5,1.2)},dz=.6,edge=.2,ol=(34,8,30)))
O=pickle.load(open(A_+'cells.pkl','rb'));tw=2*math.pi/8 if 'math' in globals() else .7854
O['b']={sc:[bleb(int(sc*2.8)|1,sc,rotm(20*np.sin(i*.7854),35*np.cos(i*.7854),i*9),s) for s in(1,) for i in range(8)] for sc in(9,14,20)}
def bigY(sc,z,ang):
    import types
    PAL=BC.hx('3c1c02 6e3c04 a86808 dc9a18 fcc83c ffe686 fffadc ffffff');s=SD_();s.at(rotm(12,-14,ang))
    for sg in(-1,1):s.chain([(sg*.10,.02,0),(sg*.34,.36,.04),(sg*.62,.80,.06)],[.13,.18,.20],1,0,.10);s.ell((sg*.30,.52,.06),(.15,.24,.15),1,0,.06,rot=(0,0,-sg*38));s.ell((sg*.66,.86,.05),(.17,.17,.17),2,0,.05);s.chain([(sg*.09,-.06,0),(sg*.11,-.45,0),(sg*.10,-.88,0)],[.12,.17,.18],1,0,.10)
    a=s.render(z,z,0,0,sc,4,.4);return rgba(*shade(a,{1:(PAL,.4,1.1),2:(PAL[1:],.4,1.3)},dz=.55,edge=.2,ol=(40,16,4)))
O['Y']={a:bigY(48,131,a) for a in(0,55,-55,82,-82,100,-100,20,-25)}
pickle.dump(O,open(A_+'cells.pkl','wb'));print('ok')
