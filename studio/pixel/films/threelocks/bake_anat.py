from womb import *
import time
t0=time.time();B=pickle.load(open(AD+'bone.pkl','rb'));O={}
O['far_wall']=[wall(FAR,s) for s in np.linspace(0,1,6)];print('fw',time.time()-t0,flush=True)
O['near_wall']=[wall(NEAR,s) for s in np.linspace(0,1,6)];print('nw',time.time()-t0,flush=True)
O['far_fet']=[fetus(FAR,-8,0,k,b) for k,b in((0,0),(.15,.6),(.35,1),(.15,.5))]
O['far_tuck']=[fetus(FAR,28,0,k,b) for k,b in((0,0),(.2,.8))];print('ff',time.time()-t0,flush=True)
O['es']=np.linspace(28,-8,10);O['near_fet']=[fetus(NEAR,e,0,0,.3,cord=False) for e in O['es']];print('nf',time.time()-t0,flush=True)
O['caps']=np.linspace(0,1,6);O['near_cap']=[fetus(NEAR,-8,c,0,.3,cord=False) for c in O['caps']]
# presenting width: head alone, measured square to the way out
W_={}
for e in O['es']:
    m=fetus(NEAR,e,only=True)[...,3]>0;ys,xs=np.nonzero(m);sc=U*NEAR['px'];q=(np.stack([xs-NEAR['at'][0],NEAR['at'][1]-ys],1)/sc)@r2(ANG)+np.array(HC)
    lo=q[:,1].min();best=(0,)
    for y in np.arange(lo+.1,-.9,.04):
        k=np.abs(q[:,1]-y)<.02
        if k.any() and np.ptp(q[k,0])>best[0]:best=(np.ptp(q[k,0]),q[k,0].min(),q[k,0].max(),y)
    W_[float(e)]=best;print(round(e,1),[round(float(b),2) for b in best],'low',round(lo,2))
O['ring']=W_;O['bone']=B;O['bg']=bgr();O['bg2']=bgr(9,200,90)
pickle.dump(O,open(AD+'anat.pkl','wb'));print(time.time()-t0)
