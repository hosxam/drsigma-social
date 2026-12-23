"""bust and head of the man (50), plus his upper arm with a short sleeve"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
src=open('/home/claude/px/vid/hiddenbump/bakeman.py').read().split('MEN=dict(')[0].replace('/home/claude/px/vid/hiddenbump/a/','/home/claude/px/vid/repairclock/a/');exec(src)
SK=hx('260e0c 44201a 663626 885036 a86c48 c2865e d8a27a e8bc96 f4d4b4 fcead4 fffaf0');HA=hx('0c0a0e 16131a 221e28 322d38 454049 5a555e 726c74 8e888e aca6aa cac6c8 eceaea')
SHR=hx('081222 0e1d36 16304e 204468 2e5a82 40729a 588cb0 78a6c4 a0c2d6 cadde8 f2f8fa')
LY=[('skinm','.',SK,'skin'),('hair','.','bone','smooth')]
for n,kw in(('bust',dict(w=380,h=600,ext=600/1100,cen=(0,.68,0.),yaw=0,pitch=0)),('head',dict(w=420,h=520,ext=520/1350,cen=(0,.80,0.),yaw=0,pitch=0))):
    d=sprite(LY,**kw);d['bald']=sprite(LY[:1],**kw);d=finish(d,True,HA,SHR);[d.pop(k) for k in('bald','P','pid')];sv(n+'R',d)
d=sprite(LY[:1],w=300,h=520,ext=.40,cen=(.235,.41,-.03),yaw=-62,pitch=4,aon=20);P=d['P'];im=d['im'];m=d['m'];x,y,z=P[...,0],P[...,1],P[...,2];lum=(im@np.array([.3,.59,.11]))/255.
cu=.435+.10*(np.abs(x)-.2)+.004*np.sin(z*60);c=m&(y>cu);h,w=m.shape;f=np.sin(y*70+z*45+N3[(np.abs(y)*160).astype(int)%300,(np.abs(z)*300).astype(int)%300]*.9);tw=np.sin((x+y)*900)*np.sin((y-z)*900)
vv=np.clip(lum*.82+.03*tw+.045*f,0,.99);q=SHR[np.clip(np.floor(vv*11+bb(h,w)*.75),0,10).astype(int)];im[c]=q[c]
e=c&(y<cu+.012);im[e]=(im[e]*.8+np.array([20,24,30])).astype(np.uint8);im[m&(np.abs(y-cu-.012)<.0009)]=(10,22,40);im[m&(np.abs(y-cu)<.0010)]=(8,14,28);s=m&(y<cu)&(y>cu-.016);im[s]=(im[s]*.58).astype(np.uint8)
p=d['pix'](np.array([.275,.375,.0]));d['c']=[float(p[0]),float(p[1])];pickle.dump(dict(im=im,m=m,P=P.astype(np.float16),view=d['view'],c=d['c']),open(L+'arm.pkl','wb'));show([d],'/home/claude/px/vid/repairclock/t/arm.png',bg=(20,60,70),k=1);print(d['c'])
