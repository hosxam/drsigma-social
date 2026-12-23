from cls import *
from multiprocessing import Pool
ST=dict(f=dict(neck=(-24,0,0)),l=dict(neck=(-22,-38,0)),r=dict(neck=(-22,38,0)),d=dict(neck=(8,0,0)),b=dict(neck=(-24,0,0)),u=dict(neck=(-34,0,0),waist=(2,0,0)))
COV=['grape','sky','red','grass','must','red','sky','grape','grass','must']
def one(a):
    ppm,i,s=a;d=shot(desk(i,cov=COV[i])+chair()+child(i,dict(SITC,**ST[s]),lid=1. if s=='b' else 0.,sm=.8),ccam(ppm,(0,.12,.1)),w=int(ppm*1.1),h=int(ppm*1.34),i=i,f=dict(lid=1. if s=='b' else 0.,gaze=(0,-.05),red=.3),aon=12,edge=.024)
    return a,pk(plaster(d) if i>1 else d)
if __name__=='__main__':
    J=[(p,i,s) for p in(64,128,256) for i in range(10) for s in ST]
    with Pool(2) as P:o=dict(P.imap_unordered(one,J,4))
    pickle.dump(o,open(A_+'kids.pkl','wb'));print(len(o),time.time()-t0)
    R=[]
    for p,L in((256,[(0,'d'),(0,'f'),(1,'f'),(2,'l'),(3,'r'),(4,'f'),(5,'f'),(7,'u'),(9,'b')]),(128,[(i,'f') for i in range(9)]),(64,[(i,'f') for i in range(9)])):
        r=[]
        for i,s in L:q=o[p,i,s];a=np.full((int(p*1.34),int(p*1.1),3),(24,32,64),np.uint8);y=q['o'][1];x=q['o'][0];h,w=q['m'].shape;a[y:y+h,x:x+w][q['m']]=q['im'][q['m']];k=256//p;r.append(np.repeat(np.repeat(a[:int(p*.95)],k,0),k,1))
        R.append(np.concatenate(r,1)[:,:2500])
    cv2.imwrite(A_+'../ref/k.png',np.concatenate(R,0)[...,::-1])
