"""our class: looks, sick poses, the tube path in head units and body rest coordinates"""
from cls import *
ME='/home/claude/px/vid/sofachildren/'
Q['ylw']=hx('3a1e02 66380a 94580e be7a14 dc9a1e f0b62e fad04a fee276 fff0a8 fff8d8 ffffff')
# our boy: violet top, navy trousers, dark curls
LK_.clear();LK_.extend([('boy',1,1,'violet','navy',True,''),('girl',0,0,'white','navy',True,'coral'),('boy',0,2,'mint','navy',True,''),('girl',2,1,'white','navy',False,''),('boy',2,1,'sky','navy',True,''),('girl',1,1,'mint','navy',True,'ylw'),('boy',0,0,'white','navy',True,''),('girl',0,2,'sky','navy',True,'white'),('boy',1,2,'white','navy',True,''),('girl',1,0,'mint','navy',False,''),('boy',2,1,'white','navy',True,''),('girl',0,2,'white','navy',False,'')])
def headc(P,i,lid=0.,cry=0.,jaw=0.,sm=0.):
    """child head with a worried brow; the mouth stays shut unless jaw"""
    w,s,h,top,tr,b,tie=LK_[i];return w,s,h,tie,b
import cls as _c
_h0=K.head;FROWN=0.
def child2(i,P,lid=0.,cry=0.,jaw=0.,sm=0.):
    def hd(c,l,*a):
        K.JAW=jaw-cry*25/29;V=_h0(cry,l,*a);x,y,z=K.V0.T;V[:,1]-=.085*FROWN*np.exp(-((np.abs(x)-.27)/.10)**2-((y-6.62)/.10)**2)*(z>.9);return V
    K.head=hd
    try:return child(i,P,lid=lid,sm=sm)
    finally:K.head=_h0
def ptk(P,q,n='h_skinc'):P=dict(dict(sc=.60,sx=.86),**P);return poser(P)(np.array([q,q],float),n)[0]
from scipy.optimize import minimize
def reach(P,s,target,x0,rest=(.355,.03,0.),w=.00004):
    sd='L' if s>0 else 'R'
    def f(a):
        A=dict(P);A['sh'+sd]=(a[0],0,s*a[1]);A['el'+sd]=(a[2],s*a[3],0);h=ptk(A,(s*rest[0],rest[1],rest[2]));return 900*((h-target)**2).sum()+w*((a-np.array(x0))**2).sum()
    a=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=900)).x;h=dict(P);h['sh'+sd]=(a[0],0,s*a[1]);h['el'+sd]=(a[2],s*a[3],0);return h
def sick(k,yaw=0.):
    """hands on the belly, folding forward k 0..1"""
    P=dict(SITC,waist=(6+24*k,0,0),neck=(8+10*k,yaw,0))
    for s in(1,-1):P=reach(P,s,ptk(P,(s*.045,.21,.150),'c_shirt'),(-8,-4,-70,-60))
    P['twL'],P['twR']=70,-70;return P
# ---- the tube. head part in head units (x<0 = his right), body part in rest metres
TH=np.array([(-.70,8.12,.10),(-.83,7.80,-.02),(-.86,7.40,-.12),(-.80,7.00,-.14),(-.68,6.62,-.10),(-.60,6.28,.0)])
TB=np.array([(-.074,.590,.050),(-.076,.545,.082),(-.076,.480,.110),(-.072,.400,.114),(-.068,.320,.110),(-.060,.265,.110)])
def h2k(X):
    """atlas head metres -> child head units"""
    X=np.asarray(X,float);return np.stack([X[...,0]*10.5,8.50+(X[...,1]-.911)*10.2,.52+X[...,2]*10.5],-1)
def h2w(P,X):return tow(P,h2k(X))
def tubew(P,n=90):
    """tube centre line in world metres for a pose, from the skull hole to the belly"""
    P=dict(dict(sc=.60,sx=.86),**P);a=tow(P,TH);b=poser(P)(TB,'c_shirt');q=np.concatenate([a,b]);from scipy.interpolate import splprep,splev
    t,_=splprep(q.T,s=0,k=3);return np.stack(splev(np.linspace(0,1,n),t),1)
