import sys;sys.path.insert(0,'/home/claude/px/vid/busybuilder')
from ppl import *
import pickle
T=np.array([[-.461,-.046,.040],[.461,-.046,.040]]);L=lambda a,b,n:[mix(a,b,q) for q in np.linspace(0,1,n)]
def S(P,c,yaw,ppm=82,aon=12,big=0):
    w,h,cen=(150,190,(0,.02,0)) if ppm<100 else (230,300,(0,.05,0)) if not big else (300,430,(0,.36,0))
    d=shot(P,c,yaw,ppm,w,h,cen,aon);q=proj(camera(yaw,4,ppm,cen),poser(P)(T,'h_skinc'),w,h)[:,:2].mean(0);ys,xs=np.where(d['m']);f=xs[ys>ys.max()-8*ppm/82]
    return dict(im=d['im'],m=d['m'],hand=(float(q[0]),float(q[1])),foot=(float(f.mean()),int(ys.max())))
STOP=dict(shR=(-78,0,10),elR=(-78,0,0),twR=230.,shL=(4,0,-12),elL=(-14,0,0),neck=(2,0,0));PRE=dict(IDL,twR=230.)
SHR=dict(shL=(-12,0,-20),shR=(-12,0,20),elL=(-66,24,0),elR=(-66,-24,0),twL=90.,twR=-90.,neck=(-4,-12,0))
W=dict(gput=[S(p,'g',50) for p in L(CAR,PUT,5)],gwalk=[S(dict(WALKM(i/8),shL=CAR['shL'],shR=CAR['shR'],elL=CAR['elL'],elR=CAR['elR']),'g',62) for i in range(8)],gidl=[S(IDL,'g',38)],
 bstop=[S(p,'b',-40) for p in L(PRE,STOP,6)],bwalk=[S(WALKM(i/8),'b',-62) for i in range(8)],
 gshr=[S(p,'g',14,125) for p in L(IDL,SHR,5)],gbig=[S(IDL,'g',16,300,12,1)],bbig=[S(p,'b',-30,250,12,1) for p in L(PRE,STOP,5)])
R=dict(shR=(-67.3,57.3,-29.5),elR=(-59.5,77.8,0),twR=0.);A=dict(PRS,**R);Z=dict(PRS,shR=(-40,20,4),elR=(-70,30,0),twR=0.);cam=dict(yaw=-30,ppm=540,cen=(.05,.555,0))
W['lp']=[wshot(p,True,14,cam) for p in L(Z,A,7)];W['ln']=[wshot(p,False,14,cam) for p in L(Z,A,7)[::2]]
q=pose('h_pat',dict(A,sc=.95,sx=.88),PAT,'x')[0].vertices;W['pat']=proj(camera(-30,3,540,cam['cen']),np.asarray(q))[:,:2].mean(0).tolist()
pickle.dump(W,open(ME+'a/w.pkl','wb'));print(W['pat'],[(k,W[k][0]['foot'],W[k][-1]['hand']) for k in list(W)[:8]])
show([(W[k][i]['im'],W[k][i]['m']) for k,i in(('gput',2),('gput',4),('gwalk',2),('bstop',5),('bwalk',1),('gshr',4),('gbig',0),('bbig',4),('lp',0),('lp',4),('lp',6))],ME+'a/t.png',1)
