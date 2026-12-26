"""the eardrum again, as a thin pearly see-through cone on its ring; bulges smoothly. rebakes only the drum frames"""
import earb as M
from earb import *
import geo
def prof(r,k):
    r=np.abs(r);q=(k+1)/2;a=.066*(1-np.minimum(r,1))**1.25*(1-.25*np.exp(-(r/.10)**2));b=-.082*0-.105*np.clip(1-r**2.3,0,1)**.85;return a*(1-q)+b*q
M.dprof=prof
KN=np.linspace(-1,1,17)
AX,UP=dframe()
def P3(r,k,z,d=0.):return DC_*np.array([1,1,0])+AX*(float(prof(np.array(r),k))+d)+UP*(.150*r)+np.array([0,0,z])
def drum2(k):
    q=(k+1)/2;th=lp(.0065,.020,q);o=[]
    for s in(1,-1):
        def g(u,v,s=s):a=math.pi+v*math.pi;p=DC_+AX*(float(prof(np.array(u),k))+s*th/2)+UP*(.150*u*math.cos(a));return p+np.array([0,0,.106*u*math.sin(a)])
        o+=[grid(g,30,70),grid(lambda u,v,s=s:P3(u*2-1,k,lp(ZC,-.004,v),s*th/2),70,3)]
    return cat(*o),grid(lambda u,v:P3(u*2-1,k,-.0035,(v-.5)*th),70,4)
def ring(k):
    t=np.linspace(math.pi,2*math.pi,40);p=[DC_+UP*.150*RR*math.cos(a)+np.array([0,0,.106*RR*math.sin(a)]) for a in t];f=lambda e:[DC_+UP*.150*RR*e+np.array([0,0,z]) for z in(0,.012,.024)]
    return cat(tubm(p,[.0085]*40),tubm(f(-1),[.0095]*3),tubm(f(1),[.0095]*3))
RR=.985
def sleeve():
    """canal lining carried on to the ring, so the drum closes the canal all round"""
    c=np.array([.325,.182,ZC])
    def g(u,v):
        a=math.pi+v*math.pi;p=DC_+UP*.150*math.cos(a)+np.array([0,0,.106*math.sin(a)]);q=c+np.array([.02*math.cos(a),.119*math.cos(a),.119*math.sin(a)]);return p*(1-u)+q*u
    lp_=[]
    for e in(-1,1):
        a=DC_+UP*.150*e;b=c+np.array([.02*e,.119*e,0]);n=np.array([0,-1. if e<0 else 1.,0])*.016;f=[a,b,b+n,a+n*.9]
        lp_.append(trimesh.Trimesh(np.array([p*np.array([1,1,0])+np.array([0,0,z]) for z in(-.003,ZC) for p in f]),np.array([[0,1,2],[0,2,3],[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[0,5,1],[0,4,5]]),process=False))
    return grid(g,16,60),cat(*lp_)
def one(k,blk,bg):
    q=(k+1)/2;sk,ed=drum2(k);mal,inc,sta=ossicles(k);c=Q['drumc']*(1-q)+Q['drumr']*q
    d=render([blk,(mir(sk),None,c,'x','drum'),(mir(ed),None,c,'x','edge'),(mir(SLV[0]),None,Q['pinkb'],'x','slv'),(flat(mir(SLV[1])),None,Q['muco'],'x','lip'),(mir(ring(k)),None,Q['ossi']*(1-.45*q)+Q['muco']*.45*q,'gloss','ring'),(mir(mal),None,Q['ossi'],'gloss','mal'),(mir(inc),None,Q['ossi'],'gloss','inc'),(mir(sta),None,Q['ossi'],'gloss','sta')],ECAM,CW_,CH_,aon=AO,aol=.16,edge=.012,line=(26,6,24));d=paintear(d,0)
    nm=np.array(d['names']+[''])[d['pid']];im=d['im'].astype(float);X=d['X']*np.array([-1,1,1]);b=B5(CH_,CW_)+.5;m=(nm=='drum')&~d['e'];r=((X-DC_)@UP)/.150;l=(X[...,2]-ZC)/.106;R=np.hypot(r,l)
    v=.07+.44*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac']
    pearl=np.array([198,206,226])*(.62+.55*v)[...,None]+np.array([18,10,14]);sheer=pearl*.60+bg*.44                      # thin skin over what lies behind
    col=sheer*(1-q)+im*q;a=np.arctan2(l,r)
    ves=m&(np.abs(vn(np.stack([a*2.6,R*1.3,0*a],-1),1.,9))<.045)&(R>.38)&(b<.75);col[ves]=col[ves]*.72+np.array([206,60,70])*.28
    hl=np.exp(-((r+.42)/.17)**2-((l+.30)/.16)**2)*(1-q)*.85;hl=np.floor(hl*5+b)/5*(hl>.06);col=col*(1-hl[...,None]*.8)+np.array([255,255,252])*hl[...,None]*.8
    im[m]=col[m];e=(nm=='edge');lpm=nm=='lip';im[lpm]=np.where((b<.35)[lpm][:,None],Q['pinkb'][7],Q['pinkb'][8]);im[e]=(np.array([236,238,246])*(1-q)+np.array([236,112,92])*q);d['im']=im.clip(0,255).astype(np.uint8);return d
SLV=sleeve()
if __name__=='__main__':
    o=pickle.load(open(HERE+'a/ear_old.pkl','rb'));V,F=vol(0.);blk=(trimesh.Trimesh(V*np.array([-1,1,1]),F[:,::-1],process=False),None,Q['ebone'],'x','blk')
    bg=paintear(render([blk],ECAM,CW_,CH_,aon=AO,aol=.16,edge=.012,line=(26,6,24)),0)['im'].astype(float)
    if T_:
        L=[one(k,blk,bg) for k in(-1,-.5,0,1)];geo.show([(d['im'][60:330,170:430],None) for d in L],HERE+'t/dr.png',2)
    else:
        o['dr']=[]
        for k in KN:o['dr'].append(one(k,blk,bg)['im']);print(k,round(time.time()-t0),flush=True)
        X=plane();r=(X-DC_)@UP/.150;d=(X-DC_)@AX;o['side']=[np.where(np.abs(r)<1,d-prof(r,k),np.where(X[...,0]>.40,1,-1)).astype(np.float32) for k in KN];W1('ear',o)
    print(time.time()-t0)
