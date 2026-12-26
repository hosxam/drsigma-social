"""his finger in the clip, close"""
import sys;sys.path.insert(0,'/home/claude/px/vid/halfsentence')
from geope import *
import geope
BR='/home/claude/px/vid/halfsentence/';T='test' in sys.argv
SKO=hx('30120c 50241a 743a28 98553a b67250 ce8e68 e0a884 eec2a2 f8dac2 fff0e2 ffffff')
SHL=hx('0a1030 141c4c 1f2c6c 2c3e8c 3c54aa 5270c4 7090d8 94b0e8 bcd0f4 e0eafc ffffff');GR=hx('20222e 363a4a 525868 707788 9098a6 b0b6c2 ccd1d9 e2e6ea f2f4f6 ffffff ffffff');SC=hx('020806 04100c 081a14 0c241c 123026 1a4032 245442 34705a 509078 80b8a0 c0e8d8')
PJ=hx('343a52 4e5670 6c7690 8c96ae aab2c6 c4cad8 d8dce6 e6e9ef f1f3f6 fafbfc ffffff')
def rbx(x0,x1,y0,y1,z0,z1,r):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(5):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
m,I=hand({2:(2,5,4),3:(26,40,26),4:(38,52,30),5:(46,56,32),1:(14,34,40)},{2:3,3:0,4:-3,5:-7,1:0})
u=np.array([.95,.30,.05]);d=np.array([-.22,.45,.92])
h,f=place(m,I,np.array([0,0,0]),u,d,sc=.092);s=sleeve(m,I,f,off=.13);s=trimesh.Trimesh(f(s.vertices),s.faces,process=False)
v=np.asarray(h.vertices);U=u/np.linalg.norm(u);al=v@U;tip=v[np.argsort(-al)[:60]].mean(0);print('tip',tip,h.bounds)
# local finger axis from the last part of the index
k=al>al.max()-.03;c0=v[k].mean(0);k2=(np.linalg.norm(v-(tip-U*.045),axis=1)<.012);c1=v[k2].mean(0) if k2.any() else tip-U*.045;ax=c0-c1;ax/=np.linalg.norm(ax);D0=d-ax*(d@ax);D0/=np.linalg.norm(D0);S0=np.cross(ax,D0);R=np.stack([ax,D0,S0]);print(ax,D0)
g=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R+tip,m.faces,process=False)
W=.0190
top=rbx(-.052,.016,.0035,.0170,-W,W,.005);bot=rbx(-.052,.016,-.0190,-.0070,-W,W,.005);hin=trimesh.creation.cylinder(radius=.0072,segment=[(-.052,-.001,-W*.94),(-.052,-.001,W*.94)],sections=36)
scr=rbx(-.040,.010,.0166,.0176,-.0150,.0150,.0004);tab=rbx(-.066,-.050,.0085,.0165,-W*.8,W*.8,.003)
P=dict(h_=(h,SKO,'skin'),sl=(s,PJ,'x'),top=(g(top),GR,'cartilage'),bot=(g(bot),SHL,'cartilage'),hin=(g(hin),SHL,'cartilage'),tab=(g(tab),SHL,'cartilage'),scr=(g(scr),SC,'cartilage'))
for n,(q,_,_) in P.items():O._C['k_'+n]=[('k_'+n,q)]
cen=tip+np.array([-.062,-.012,0]);d_=sprite([('k_'+n,'.',p,st) for n,(_,p,st) in P.items()],400,300,ext=.135,cen=cen,yaw=0,pitch=0,aon=6 if T else 26,edge=.0025)
Q=d_['pix'](np.array([(-.040,.0177,-.0150),(.010,.0177,-.0150),(.010,.0177,.0150),(-.040,.0177,.0150)])@R+tip);Q=np.stack(Q,1);print(Q)
nm=d_['names'];im=d_['im'].copy();sl=d_['pid']==nm.index('k_sl');X=d_['P'];a=(X-cen)@U;b=X@np.cross(U,D0);st=sl&(((b/.0125)%1)<.36);im[st]=(im[st]*np.array([.34,.50,.88])).astype(np.uint8)
# a nail hint is hidden under the clip; keep
o=dict(im=im,m=d_['m'],q=Q,scr=d_['pid']==nm.index('k_scr'),tip=np.array(d_['pix'](tip[None])).ravel());pickle.dump(o,open(D+'clip.pkl','wb'))
z=im.copy();z[~o['m']]=(200,132,56);cv2.imwrite(BR+'t/clip.png',cv2.resize(z,None,fx=2,fy=2,interpolation=0)[...,::-1])
