from womb import *
import time
def front(o):
    f=np.zeros((H,W,4),np.uint8)
    if 'gap' in o:f[o['gap']]=np.dstack([o['gapim'],np.full((H,W),255,np.uint8)])[o['gap']]
    for n in('pl','wall'):
        if n in o:k=o[n][...,3]>0;f[k]=o[n][k]
    return (f[...,:3].copy(),f[...,3]>0)
def pack(o):b=o['back'];return dict(back=(b[...,:3].copy(),b[...,3]>0),front=front(o),os=tuple(float(x) for x in o['os']),gap=o.get('gap'))
if __name__=='__main__':
    t=time.time();O=dict(bg=bgr());AT=(150,300);ZN=1.95
    O['high']=pack(womb(low=False));O['low']=pack(womb());O['none']=pack(womb(plc=False));O['lowst']=pack(womb(st=1.,lift=.55));k=womb();O['plhigh']=womb(low=False)['plm'];O['pllow']=k['plm']
    O['st']=[pack(womb(ZN,AT,st=s)) for s in np.linspace(0,1,7)]
    O['lift']=[pack(womb(ZN,AT,st=1.,lift=l)) for l in np.linspace(0,1,8)]
    O['fin']=[pack(womb(ZN,AT,st=1.,lift=lp(.75,1.55,p),op=o,push=p)) for o,p in((0,0),(3.,0),(6.,0),(6.2,0),(6.2,.35),(6.3,.7),(6.4,1.))]
    print('womb',time.time()-t)
    A4=((0,0,0),(.2,.6,.8),(.35,1,1.5),(.15,.4,.6))
    O['FH']=[(lambda f:(f['im'],f['m']))(fetus(k,b,50,152,226,rz=8+r)) for k,b,r in A4];O['FL']=[(lambda f:(f['im'],f['m']))(fetus(k,b,50,146,196,rz=12+r)) for k,b,r in A4];f=fetus(0,0,50,152,226,rz=8);O['navH']=tuple(f['navel']);f=fetus(0,0,50,146,196,rz=12);O['navL']=tuple(f['navel'])
    O['FN']=[(lambda f:(f['im'],f['m']))(fetus(k,b,97.5,124,-26,rz=20+r)) for k,b,r in A4]
    pickle.dump(O,open(AD+'womb.pkl','wb'));print(time.time()-t);T=[]
    for q,f in((O['high'],O['FH'][0]),(O['low'],O['FL'][0]),(O['st'][0],O['FN'][0]),(O['lift'][-1],O['FN'][2]),(O['fin'][3],O['FN'][0]),(O['fin'][-1],O['FN'][0])):
        a=O['bg'].copy();x,m=q['back'];a[m]=x[m];m2=f[1]&m;a[m2]=f[0][m2];x,m=q['front'];a[m]=x[m];T.append(a)
    show(T,D+'tmp/w.png',k=1.3)
