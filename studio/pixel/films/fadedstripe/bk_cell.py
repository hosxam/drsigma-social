from r3 import *
import time;t0=time.time()
CELL=hx('04161e 0a2a38 124458 1c6078 2c7e94 469cae 6ab8c4 98d2d8 c6e8ea ecfafa ffffff');PIG=hx('040206 0a060a 140c10 20141a 2e1e22 42302e 5e4a44 8a746a');GREY=hx('0c0c18 1a1a2a 2a2c40 3e4056 54566e 6c6e84 86889a a2a4b2 c0c2cc dcdee4 f4f4f8')
def cell(seed,q,w=300,h=380,sc=62.,cx=0.,cy=0.):
    """q 0 full of pigment .. .5 pigment gone .. 1 shrunken"""
    r=np.random.default_rng(seed);s=S();sh=1-.42*q;th=1-.55*q;R0=np.array([.92,1.12,.78])*sh
    s.ell((0,0,0),tuple(R0),1,1,.22,0,(0,0,18))
    for i,a in enumerate(np.radians([22,75,128,170,232,318])+r.normal(0,.16,6)):
        L=r.uniform(1.7,2.5);z=r.uniform(-.5,.3);n=9;u=np.linspace(0,1,n);bend=r.uniform(-.7,.7);p=np.stack([np.cos(a+bend*u)*(.55+L*u)*(1. if q<.5 else 1-.12*(q-.5)),np.sin(a+bend*u)*(.62+L*u),z*u],1);rs=np.interp(u,[0,.25,1],[.40,.22,.07])*th;s.chain([tuple(x) for x in p],list(rs),1,1,.16)
        for f_,sg in((.50,1),(.72,-1)):
            k=int(f_*(n-1));d=p[k]-p[k-1];d/=np.linalg.norm(d);e=np.array([-d[1],d[0],0])*sg;b=[tuple(p[k]+(d*.7+e*.8)*L*.34*t) for t in np.linspace(0,1,5)]
            if q<.8 or sg>0:s.chain(b,list(np.interp(np.linspace(0,1,5),[0,1],[.13,.04])*th),1,1,.10)
    ax=[(.15,-.8,.0),(.3,-1.7,.1),(.15,-2.6,.1),(.35,-3.6,0)];s.chain(ax,[.26*th,.13*th,.11*th,.11*th],1,1,.14)
    keep=np.clip(1-q**1.1,0,1);N=300;rr=np.random.default_rng(seed+7);o=rr.permutation(N)
    for i in range(N):
        a=rr.uniform(0,6.283);b=np.sqrt(rr.uniform(0,.80));x,y=np.cos(a)*b*.86,np.sin(a)*b*.98-.05;rad=rr.uniform(.045,.085)
        if np.hypot(x-.28,y-.38)<.30:continue          # the nucleus stays free
        if o[i]>=N*keep:continue
        c,s_=np.cos(np.radians(18)),np.sin(np.radians(18));X,Y=(c*x-s_*y)*sh,(s_*x+c*y)*sh;z=R0[2]*np.sqrt(max(0,1-(x/.92)**2-(y/1.12)**2));s.ell((X,Y,z-.02),(rad,rad,rad*.8),2)
    X,Y=.28*sh*.95-.38*.31*sh,.38*sh+.09*sh;z=R0[2]*.90;s.ell((X,Y,z-.07),(.30*sh,.27*sh,.13),3,1,.05)
    d=s.render(w,h,cx,cy,sc);m=d['m'];X_=d['P'];nz=noise(h,w,5,seed)*.05
    im,_=shade(d,{1:(CELL,.30,1.),2:(PIG,.45,1.),3:(hx('0a2a3c 164258 285e78 3e7e98 5c9eb6 86bccc b6d8e0'),.3,1.05),4:(hx('0a1a30 14304e 204a70 3a6a92'),.3,1.)},edge=.22,tint=nz,rim=.25)
    return dict(im=im,m=m>0,part=m.astype(np.int8))
if __name__=='__main__':
    o={}
    for sd in(3,11,23):o[sd]=[cell(sd,q) for q in((0,.14,.28,.42,.56,.70,.85,1.) if 't' not in sys.argv else (0,.3,.47,1.))];print(sd,time.time()-t0,flush=True)
    pickle.dump(o,open(AD+'cell.pkl','wb'),4) if 't' not in sys.argv else 0
    I=[]
    for sd in o:
        for d in (o[sd] if 't' in sys.argv else o[sd][::2]):i=np.full((380,300,3),(40,14,46),np.uint8);i[d['m']]=d['im'][d['m']];I.append(i)
    cv2.imwrite(D+'t/cell.png',np.concatenate([np.concatenate(I[i:i+4],1) for i in(0,4)],0)[...,::-1])
