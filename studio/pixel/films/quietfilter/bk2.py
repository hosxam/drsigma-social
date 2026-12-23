"""the cup: straight specimen beaker with a cobalt screw lid; and the small hand that puts it down"""
from byk import *
import cot,time;t0=time.time();D_='/home/claude/px/vid/quietfilter/'
LQ,GL,LID,LBLP=95,96,97,98
PAL.update({LQ:hx('6a4204 946408 c08a14 e0ac28 f2c844 fade74 fff0ac fffbe0'),GL:hx('5a7290 86a0b8 b2c8d8 d6e6ee f0f8fc ffffff'),LID:hx('0a1450 14248a 2440c0 3c66e4 6892fa a4c0ff e4eeff'),LBLP:hx('8a90a8 c4cada eceff6 ffffff')})
def lathe(pr,n=72):
    P=np.array([[(r*np.cos(a),y,r*np.sin(a)) for r,y in pr] for a in np.linspace(0,2*np.pi,n)]);return P
def dens(pr,k=8):
    o=[]
    for a,b in zip(pr[:-1],pr[1:]):o+=[(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k) for i in range(k)]
    return o+[pr[-1]]
def addl(S,pr,mid,o=(0,0,0)):P=lathe(dens(pr));S.grid((P+np.array(o))*[1,-1,1],np.concatenate([P,P[...,:1]*0],-1),mid)
CUPL=[(.001,-1.5),(1.02,-1.5),(1.08,-1.42),(1.16,.95)];LIDL=[(1.25,.90),(1.28,.95),(1.28,1.42),(1.22,1.50),(.001,1.52)]
def cup(S,lid=True):
    addl(S,CUPL,20)
    if lid:addl(S,LIDL,21)
def shade(q,scale,d=None):
    pt,A_,N,ao=q['part'],q['A'],q['N'],q['ao'];h,w=pt.shape;x,y,z=A_[...,0],A_[...,1],A_[...,2]
    if d is None:pid=np.full((h,w),255,np.uint8);v=np.zeros((h,w))
    else:pid=d['pid'];v=d['v'].astype(float)/255
    b=light(N,ao,None,.30,.20,.50);nx=N[...,0];k=pt==20;lev=.38;liq=k&(y<lev);pid[k]=GL;v[k]=(.42+.25*np.clip(-nx,0,1)+.10*np.abs(nx)**4)[k]
    pid[liq]=LQ;v[liq]=(.50+.20*np.exp(-((nx+.30)/.35)**2)-.30*np.clip(np.abs(nx)-.55,0,1)-.10*(y+.5)*0+.05*vn(np.stack([x*1.4,y*1.4,z*1.4],-1)+9,1.,3))[liq]
    sf=k&(np.abs(y-lev)<.055);pid[sf]=LQ;v[sf]=.93
    hl=k&(np.abs(nx+.62)<.055);v[hl]=.97;hl=k&(np.abs(nx-.80)<.03);v[hl]=np.maximum(v[hl],.80)
    lb=k&(np.abs(nx-.12)<.46)&(y<-.02)&(y>-.98);pid[lb]=LBLP;v[lb]=(.80-.25*np.clip(nx,0,1))[lb]
    for i,(yy,n) in enumerate(((-.24,.36),(-.48,.24),(-.72,.33))):ln=lb&(np.abs(y-yy)<.045)&(nx>-.22)&(nx<-.22+n*1.6);v[ln]=.02
    for i in range(5):tk=k&~lb&(np.abs(y-(-1.15+i*.36))<.022)&(nx>.62)&(nx<.80);pid[tk]=GL;v[tk]=.97
    k=pt==21;pid[k]=LID;v[k]=b[k]*.95+.06;rg=k&(y<1.45)&(((np.arctan2(z,x)*8)%1)<.35);v[rg]-=.14;tp=k&(N[...,1]>.6);v[tp]=np.clip(.62+.10*(np.hypot(x,z)<.95)+.08*nx,0,1)[tp];rm=k&(np.abs(np.hypot(x,z)-.95)<.04)&(y>1.45);v[rm]=.40
    e=edges(q['P'],q['m'],.17*scale)&np.isin(pt,(20,21));pid[e]=OUTL;return pid,np.clip(v,0,.99)
SC=52;RC=rot(0,14)
for b in list(cot.SCA):cot.SCA[b]=np.eye(3)*1.08
tod.SCA.update(cot.SCA)
def one(hand=None,SC=SC):
    S=Scene();cup(S)
    if hand:hand(S)
    q=S.cast(R=RC,c=(0,0,0),w=300,h=340,aon=14,aol=1.2*SC,scale=SC);setdim(300,340);d=None
    if hand:d=shadeK(q,SC)
    P=dict(PAL);P[SLV]=hx('4a5070 7a82a4 a6aeca ccd2e4 e6eaf4 f6f8fc ffffff ffffff');pid,v=shade(q,SC,d);im=color(pid,v,P);return dict(im=im,m=pid!=255,hand=(q['part']==10)|(q['part']==11),lid=pid==LID)
def hold(S,open_=0.):
    """the hand comes from the upper right and grips the lid from above, thumb in front"""
    k=open_;ahand(S,'L',(.10+.30*k,1.02+.20*k,1.30+.15*k),'finger3-3.L',nrm(np.array([-.72,-.52,.42])),nrm(np.array([-.10,.62,.78])),nrm(np.array([-.80,-.50,.05])),curl=[0,16-6*k,18-6*k,20-6*k,24-6*k],n=2,sleeve=.8,thumb=[nrm(np.array(q)) for q in((-.75,-.05,.10),(-.80,-.35,.0),(-.75,-.60,.0))])
if __name__=='__main__':
    o=dict(cup=one(),hold=one(lambda S:hold(S,0)),rel=one(lambda S:hold(S,1.)),cups=one(None,38),holds=one(lambda S:hold(S,0),38),rels=one(lambda S:hold(S,1.),38));pickle.dump(o,open(D_+'a/cup.pkl','wb'))
    cv2.imwrite(D_+'t/c.png',cv2.resize(np.concatenate([np.where(a['m'][...,None],a['im'],110) for a in o.values()],1)[...,::-1].astype(np.uint8),None,fx=1.8,fy=1.8,interpolation=0));print(time.time()-t0)
