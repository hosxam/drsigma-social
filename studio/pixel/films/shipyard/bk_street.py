"""the quay: the taxi and the driver beside it, hand on the roof"""
import sys
from eng import *
PLS=[((-2.6,2.4,2.6),3.0,.22),((2.6,.3,2.0),2.4,.3)]
CAM=camera(-12,7,292,(.10,.13,0))
STAND=dict(sc=1.,sx=1.,root=(.42,-.0,.30),rroot=(0,-26,0),waist=(10,0,-4),neck=(10,8,0),hipL=(-6,0,-2),hipR=(4,0,2),knL=(8,0,0),knR=(4,0,0),shL=(-20,0,-14),shR=(-20,0,14),elL=(-60,0,0),elR=(-30,0,0))
def poses():
    o=[]
    for b in(0,1,2):
        P=dict(STAND,waist=(9+4*b,0,-4),neck=(8+5*b,8,0));P=hold2(P,np.array([-.04,.405,-.20]),'R',(-.45,0,-.9),(0,-1,.1),x0=(-20,0,60,-30,0,0,0));t=poser(P)(np.array([[.015,.43,.165]]),'b_tee')[0];P=hold2(P,t,'L',(-.95,.25,.0),(.1,0,-1));o.append(P)
    return o
if __name__=='__main__':
    q='q' in sys.argv;a=sys.argv[1]
    if a=='pose':pickle.dump(poses(),open(AA+'sp.pkl','wb'))
    SP=pickle.load(open(AA+'sp.pkl','rb'));aon=4 if q else 11;R_=[]
    CARS=[keep(shot2(taxi(x),CAM,PLS,aon,w=420),('im','m','z')) for x in((34,0) if q else (46,30,13,0))];print(time.time()-t0,flush=True)
    for i,f in enumerate([dict(o=1.,mouth=.1,brow=-.2),dict(o=.9,mouth=.8,brow=-1.),dict(o=.45,mouth=.45,brow=-1.)]):
        if q and i!=1:continue
        d=shot2(driver(SP[i])+taxi(0),CAM,PLS,aon,w=420,face=f,grey=True);k=np.isin(d['pn'],['skin','hair','brow','trou','boot','shirt','vest','hem']);R_.append(dict(im=d['im'],m=d['m'],man=k));print(i,time.time()-t0,flush=True)
    CF=camera(-12,7,900,tuple(poser(SP[1])(np.array([[.0,.775,.0]]),'h_hair')[0]+[-.03,-.02,0]));F_=[]
    for f in([dict(o=.9,mouth=.8,brow=-1.)] if q else [dict(o=.95,mouth=.25,brow=-.8),dict(o=.8,mouth=.95,brow=-1.),dict(o=.05,mouth=.25,brow=-.8),dict(o=.95,mouth=.55,brow=-.9)]):F_.append(keep(shot2(driver(SP[1])+taxi(0),CF,PLS,aon,face=f,grey=True,edge=.008)));print('f',time.time()-t0,flush=True)
    pickle.dump(F_,open(AA+'face.pkl','wb'));strip_(F_,'face.png')
    pickle.dump(dict(cars=CARS,man=R_,sgn=proj(CAM,SGN,420,520)[:,:2]),open(AA+'street%s.pkl'%('_q' if q else ''),'wb'));strip_(CARS[:4]+R_,'street.png')
