"""front picture, real meshes: windpipe, voice box, lungs, heart; the two halves of the food pipe swept on the real oesophagus line. turns from the front to her left side"""
import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from bake_body import *
OUT='/home/claude/px/vid/blindpouch/a/'
cs=lambda p:(lambda p:(lambda s:CubicSpline(s/s[-1],p))(np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]))(np.array(p,float))
def capd(S,r0,r1):
    """tube that widens and ends in a round blind end"""
    def R(u):e=min(1,(1-u)/.16);r=r0+(r1-r0)*min(1,max(0,(u-.35)/.4))**1.5;return (r*math.sqrt(max(1e-4,1-(1-e)**2)),)*2
    return sweep(S,R)
UP=cs([(-.003,.715,.018),(-.003,.69,.014),(-.002,.655,.010),(.0,.625,-.004),(.001,.594,-.013)])
LO=cs([(-.004,.560,.002),(-.003,.553,-.013),(.0,.538,-.026),(-.001,.50,-.025),(.002,.455,-.014),(.012,.415,.004),(.026,.392,.018)])
UPm=capd(UP,.0068,.0125);LOm=sweep(LO,lambda u:(.0058+.0016*min(1,u*3),)*2);STm=STO
TRl=cs([(-.003,.665,.046),(-.003,.63,.030),(-.003,.60,.018),(-.004,.572,.007),(-.004,.560,.002)])
LV=cat(LUN);HTm=cat(HT)
EXT=.42;CEN=np.array([.004,.505,.0]);W_,H_=300,520
def frame(yaw,w=W_,h=H_,ext=EXT,c=CEN,aon=10):
    R=nview(yaw,3);px=lambda q:(lambda z:np.stack([z[...,0]*h/ext+w/2,h/2-z[...,1]*h/ext],-1))((np.atleast_2d(q)-c)@R.T)
    o=scene([(cat(TRC),P_['cart'],.25),(LAR,P_['cart'],.2) if 0 else (cat(LAR),P_['cart'],.2),(UPm,P_['gut'],.4),(LOm,P_['gut'],.4),(STm,P_['gut'],.4)],R,c,ext,w,h,aol=.02,aon=aon,edge=.012,line=(20,3,10))
    d=dict(im=o['im'],m=o['m'],pid=o['pid'].astype('i1'))
    u=np.linspace(0,1,60);d['up']=px(UP(u));d['tr']=px(TRl(u));d['lo']=px(LO(u));d['st']=px(SP(np.linspace(0,.6,20)));return d,R
def back(R,w=W_,h=H_,ext=EXT,c=CEN):
    a=scene([(LV,P_['lung'],.15)],R,c,ext,w,h,aol=.03,aon=8,shadow=False,edge=.02);return dict(im=a['im'],m=a['m'])
if __name__=='__main__':
    q=scene([(HTm,hx('1c040c 3a0a16 621420 8a2028 ac3432 c85044 e07260 f09c86 fac8b4'),.12)],nview(-78,0),HTm.vertices.mean(0),.150,300,300,aol=.02,aon=16);pickle.dump(dict(im=q['im'],m=q['m']),open(OUT+'ht.pkl','wb'))
    t='t' in sys.argv;Y=[0,-30,-60] if t else list(np.linspace(0,-62,13));O=[]
    for y in Y:d,R=frame(y);d['lung']=back(R);O.append(d);print(y,flush=True)
    if not t:pickle.dump(O,open(OUT+'org.pkl','wb'))
    a=[]
    for d in(O if t else O[::4]):b=np.full((H_,W_,3),30,np.uint8);b[d['lung']['m']]=d['lung']['im'][d['lung']['m']]//2;b[d['m']]=d['im'][d['m']];[cv2.circle(b,tuple(int(v) for v in p),1,(255,255,0),-1) for p in d['lo'][::4]];a.append(b)
    cv2.imwrite('/home/claude/px/vid/blindpouch/t/org.png',cv2.resize(np.concatenate(a,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
