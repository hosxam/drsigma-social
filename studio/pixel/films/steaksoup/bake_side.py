"""glass man from his left/right side, face to the viewer's right: gullet behind the windpipe"""
import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from bake_body import *
import bake_body as BB_
A_='/home/claude/px/vid/steaksoup/a/';T_='/home/claude/px/vid/steaksoup/t/'
W_,H_=420,860;ext=.80;c=np.array([0,.545,.0])
# road of a bite: mouth, back of the tongue, gullet, stomach
RP=np.array([(0,.727,.105),(0,.735,.075),(0,.735,.045),(0,.722,.024),(0,.700,.0135),(-.001,.675,.009)]+[tuple(p) for p in ES(np.linspace(.18,1,9))]+[(.040,.372,.026)])
_L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(RP,axis=0),axis=1))];RS=CubicSpline(_L/_L[-1],RP)
EO=sweep(ES,lambda u:(.0085,.0080));ORAL=sweep(RS,lambda u:(.0075,.0075))
yaw=float(sys.argv[1]) if len(sys.argv)>1 else -80
A=dict(R=nview(yaw,2),c=c,ext=ext,w=W_,h=H_);px=lambda q:(lambda z:np.stack([z[...,0]*H_/ext+W_/2,H_/2-z[...,1]*H_/ext],-1))((np.atleast_2d(q)-c)@A['R'].T)
v=np.asarray(SK.vertices);f=np.asarray(SK.faces);cen=v[f].mean(1);arm=(np.abs(cen[:,0])>np.interp(cen[:,1],[-.1,0,.1,.3,.45,.5,.56],[.36,.32,.28,.205,.178,.17,.30]))&(cen[:,1]<.60)
S2=SK
o={};o['skin']=scene([(S2,P_['skin'],.05)],**A,aol=.06,aon=10)
o['lung']=scene([(cat(LUN),P_['lung'],.2)],**A,aol=.03,aon=12)
o['heart']=scene([(cat(HT),P_['gut'],.3)],**A,aol=.03,aon=12)
o['air']=scene([(cat(TRC),P_['cart'],.25),(cat(LAR),P_['cart'],.2)],**A,aol=.02,aon=14)
o['eso']=scene([(EO,P_['gut'],.45),(STO,P_['gut'],.45)],**A,aol=.03,aon=14)
o['spine']=scene([(cat(G('hra/cord.glb')),P_['nerve'],.1)],**A,aol=.03,aon=6) if 0 else None
z=np.where(o['skin']['m'],0,0)
o={k:{a:b for a,b in d.items() if a in('im','m','pid','N')} for k,d in o.items() if d}
for k in o:
    if k!='skin':o[k].pop('N',None)
o['road']=px(RS(np.linspace(0,1,300)));pickle.dump(o,open(A_+'side.pkl','wb'))
a=np.zeros((H_,W_,3),np.uint8)+30;q=[]
for k in('skin','lung','heart','eso','air'):
    a=a.copy();a[o[k]['m']]=o[k]['im'][o[k]['m']];q.append(a)
for p in o['road'][::6]:cv2.circle(q[-1],(int(p[0]),int(p[1])),2,(255,255,0),-1)
cv2.imwrite(T_+'side.png',np.concatenate([q[0],q[2],q[3],q[4]],1)[...,::-1])
