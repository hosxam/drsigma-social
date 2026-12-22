from man import *
CC=dict(yaw=27,pitch=14,ext=1.2,cen=(.0,.24,-.45),w=300,h=520)
KL=dict(CL,shR=(-28,0,14),elR=(-128,42,-74));KL2=dict(KL,waist=(66,0,1),neck=(15,0,-3))
F=dict(CL,shR=(0,0,18),elR=(-12,0,0),waist=(30,0,4),neck=(-16,0,10),shL=(6,0,-20));Z=dict(CL,rroot=(-76,0,0),hipL=(-14,0,0),hipR=(-14,0,0),knL=(0,0,0),knR=(0,0,0),waist=(10,0,3),neck=(2,0,16),shR=(4,0,24),elR=(-14,0,0),shL=(4,0,-22),elL=(-12,0,0))
t0=time.time()
def one(P,k,**f):
    d=sprite(ROOM+MAN,deform=chest(P,k),aol=.10,aon=14,**CC);paint(d,P,beard=False,**f);print(round(time.time()-t0),flush=True);im=light(d,'day');return dict(day=im,m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=d['view'])
if __name__=='__main__':
    o={}
    o['hurt']=[one(mix(KL,KL2,.5-.5*np.cos(2*np.pi*i/6)),.5+.5*np.sin(2*np.pi*i/6),mouth=.5+.3*(i%2),brow=.8,open=.75,pale=.1) for i in range(6)]
    T=[(0,KL),(.45,F),(1,Z)];o['fall']=[one(P,.3,mouth=.5,brow=0,open=max(0,.8-q*1.6),pale=.1+.4*q) for q,P in zip(np.linspace(0,1,10),seq(T,np.linspace(0,1,10)))]
    o['out']=[one(Z,.5-.5*np.cos(np.pi*i/3),mouth=.4,open=0,pale=.5) for i in range(4)]
    pickle.dump(o,open(HERE+'a/bay.pkl','wb'));cv2.imwrite('/tmp/rv/m.png',np.concatenate([o['hurt'][0]['day'],o['fall'][3]['day'],o['fall'][6]['day'],o['out'][0]['day']],1)[...,::-1])
