"""the real spleen on its own, with its artery and vein coming in at the hilum, slowly turning"""
import sys;sys.path.insert(0,'/home/claude/px/vid/elbowspleen')
from anat import *
P_=hx('12041c 2c0a34 4a1450 6c2068 8e3080 ae4894 c868a6 de8cba eeb2d0 f8d6e6 fff4fa');mk=lambda pts:EC.gaussian_filter(np.stack([np.interp(np.linspace(0,len(pts)-1,90),range(len(pts)),q) for q in zip(*pts)],1),(4,0),mode='nearest')
f0=lambda q,n:spd(0.)(q) if n=='spleen' or len(q)>5000 else q
d=sprite([('spleen','.',P_,'lobe')],deform=f0,aon=4,w=300,h=520,ext=.235,cen=(.066,.412,0),yaw=0,pitch=0);E=[d['P'][y,x].astype(float) for x,y in((148,318),(192,344),(217,371))]
A=[mk([(-.06,.425,.03),(-.02,.418,.03),(.012,.408,.024),(.04,.398+.004*(1-i),.012),e+[-.006,.004,.010],e+[.004,-.002,-.008]]) for i,e in enumerate(E)];V=[mk([(-.06,.405,.02),(-.02,.398,.02),(.012,.390,.015),(.04,.382-.003*i,.006),e+[-.006,-.005,.008],e+[.004,-.006,-.008]]) for i,e in enumerate(E)];r=np.interp(np.arange(90),[0,50,89],[.0052,.0045,.0028]);a=A[1]
reg('sart',trimesh.util.concatenate([EC.tube(q,r,r,16) for q in A]));reg('svein',trimesh.util.concatenate([EC.tube(q,r*1.3,r*1.3,16) for q in V]));VE=hx('060a24 0c1440 162466 22388c 3454ae 4c72c8 6c94dc 92b6ec bcd6f8 e4f0ff ffffff');o=[]
for i in range(8):
    K=dict(w=300,h=520,ext=.215,cen=(.072,.412,0),yaw=10*np.sin(i/8*2*np.pi)-6,pitch=2);d=sprite([('spleen','.',P_,'lobe'),('sart','.','artery','smooth'),('svein','.',VE,'smooth')],deform=f0,aon=14,**K);o.append(dict(im=d['im'],m=d['m'],path=np.stack(d['pix'](a),-1)))
pickle.dump(o,open('/home/claude/px/vid/onefilter/a/spl.pkl','wb'));cv2.imwrite('/home/claude/px/vid/onefilter/t/spl.png',np.concatenate([np.where(q['m'][...,None],q['im'],40).astype(np.uint8) for q in o[::3]],1)[...,::-1])
