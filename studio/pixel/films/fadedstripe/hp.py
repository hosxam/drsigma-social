"""poses of the old man's hand: pill-rolling, reaching, holding a tea glass, tapping"""
from poses import *
B0={2:(46,44,14),3:(52,50,26),4:(58,54,30),5:(62,54,30)}
def fitg(g,b=B0,i0=(46,44),slide=0.,w=1.,x0=None):
    """thumb pad opposite the index pad, gap g between them; slide moves the thumb along the index"""
    def cost(x):
        o=jj({**b,2:(i0[0]+x[5],i0[1]+x[6],14),1:(x[0],x[1],x[2])},SF,(x[3],x[4]));dd=nrm(o[2][3]-o[2][2]);tg=o[2][3]+nrm(o[2][4])*(.115+g)+dd*slide;return ((o[1][3]-tg)**2).sum()*6+reg(x)+w*6e-5*(x[5]**2+x[6]**2)
    r=fit(cost,[(8,5,10,a,c,0,0) for a in(-40,30) for c in(-20,10)] if x0 is None else [x0]);return r.x,r.fun
def mk(x,b=B0,i0=(46,44),flex=-10,dev=0.):return dict(curl={**b,2:(i0[0]+x[5],i0[1]+x[6],14),1:tuple(x[:3])},spr=SF,op=(x[3],x[4]),flex=flex,dev=dev)
def mixp(a,b,k):
    m=lambda p,q:p*(1-k)+q*k
    return dict(curl={f:tuple(m(p,q) for p,q in zip(a['curl'][f],b['curl'][f])) for f in a['curl']},spr={f:m(a['spr'][f],b['spr'][f]) for f in a['spr']},op=tuple(m(p,q) for p,q in zip(a['op'],b['op'])),flex=m(a['flex'],b['flex']),dev=m(a.get('dev',0),b.get('dev',0)))
f_=OUT+'a/poses.pkl'
if os.path.exists(f_):FP=pickle.load(open(f_,'rb'))
else:
    FP={}
    x0=fitg(0.)[0];q=[]
    for i in range(6):
        a=2*np.pi*i/6;x,e=fitg(0.,slide=-.075+.085*np.cos(a),i0=(46+7*np.sin(a),44+6*np.sin(a)),w=3.,x0=x0);q.append((x,(46+7*np.sin(a),44+6*np.sin(a))));print(i,e,x.round(1))
    FP['pill']=q
    GB={2:(40,40,14),3:(46,42,20),4:(56,50,28),5:(62,52,30)};x,e=fitg(.42,GB,(38,34));print('glass',e,x.round(1));FP['glass']=(x,GB,(38,34))
    TB={2:(40,40,14),3:(34,34,18),4:(40,38,20),5:(44,40,20)};x,e=fitg(0.,TB,(50,40));print('tap',e,x.round(1));FP['tap']=(x,TB,(50,40))
    pickle.dump(FP,open(f_,'wb'))
PILL=[mk(x,B0,i0) for x,i0 in FP['pill']]
GLASS=mk(*FP['glass']);TAP0=mk(*FP['tap'],flex=-14)
TAP1=dict(TAP0,curl={**TAP0['curl'],2:(-8,8,4),3:(26,26,14),4:(34,32,16),5:(38,34,18),1:(-15,-12,-6)},spr={**SF,2:6},op=(56.,20.))
OPENR=dict(GLASS,curl={2:(16,24,10),3:(24,28,14),4:(34,34,18),5:(40,36,20),1:(-14,-2,6)},spr=SF,op=(GLASS['op'][0]*.6,GLASS['op'][1]*.4+10),flex=-16)
V1=lambda r=0.,z=None:Rv(nrm(D_*np.cos(np.radians(37+r))-u*np.sin(np.radians(37+r))),nrm(D_*.35+lat*.88+u*.18) if z is None else nrm(z))
if __name__=='__main__':
    I=[];L=[(PILL[0],V1()),(PILL[2],V1()),(PILL[4],V1()),(OPENR,V1(-10)),(GLASS,V1(-10)),(GLASS,V1(5))]
    for zz in(lat*.9+n*.3,lat*.75+n*.6,lat*.9-n*.25):
        for p in(TAP0,TAP1):L.append((p,Rv(nrm(u*.85+n*.35),nrm(zz))))
    for p,R in L:
        o=shotd('oa',R,wr+u*.45,2.9,300,360,6,swk=0.,sub=1,**p);q=paint(o,'oa');q[~o['m']]=(60,80,96);I.append(q[:,::-1])
    cv2.imwrite(OUT+'t/h2.png',np.concatenate([np.concatenate(I[i:i+4],1) for i in(0,4,8)],0)[...,::-1])
