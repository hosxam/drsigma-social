from sp_body import *
import time
def flat(m):v=np.asarray(m.vertices)[np.asarray(m.faces)].reshape(-1,3);return trimesh.Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False)
BX=lambda x0,x1,y0,y1,z0,z1:flat(trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]]))
def rbox(x0,x1,y0,y1,z0,z1,r,sub=3):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(sub):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
def cyl(a,b,r):return trimesh.creation.cylinder(radius=r,segment=[a,b],sections=14)
def cat(*m):return trimesh.util.concatenate(list(m))
FL=-.86;MT=-.115;WZ=-1.42
def grid(f,nu,nv):
    V=[f(i/(nu-1),j/(nv-1)) for i in range(nu) for j in range(nv)];F=[]
    for i in range(nu-1):
        for j in range(nv-1):a=i*nv+j;F+=[[a,a+1,a+nv],[a+1,a+nv+1,a+nv]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)

lp_=lambda a,b,k:a+(b-a)*k
def mix(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def paint(d,P,open=1.,mouth=0.,brow=0.,pale=0.,beard=True):
    """eyes, beard and mouth from rest-pose head coordinates; open 0..1, mouth 0..1, brow = anger 0..1"""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']))
    nm=np.array(d['names']+['']);sk0=nm[d['pid']]=='h_skinc';sk=sk0&(X[...,2]>.03)&(X[...,1]>.66)&(X[...,1]<.87);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];px=1/d['view']['s'];r=np.random.default_rng(5)
    if beard:
        n=r.random(x.shape);b=np.clip((.758-y)/.012,0,1)*np.clip((y-.668)/.012,0,1);b=np.where(np.abs(x)>.040,np.clip((.800-y)/.02,0,1)*np.clip((y-.668)/.012,0,1),b);b*=~((np.abs(x)<.026)&(y>.722)&(y<.7475));b*=1-.75*((np.abs(x)<.03)&(y>.7475)&(np.abs(x)<.004));k=sk0&(z>.0)&(y>.66)&(y<.81)&(n<b*.86);im[k]=np.clip(im[k]*np.array([.26,.22,.24])+np.array([8,5,6]),0,255).astype(np.uint8)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.1,.55));n/=n.std();k=hr&(n>.75);im[k]=np.clip(im[k]*1.45+10,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.55).astype(np.uint8)
    if pale>0:
        k=sk0;q=(im@np.array([.3,.59,.11]))[...,None]*np.array([.94,.98,1.02]);im[k]=np.clip(im*(1-pale)+q*pale,0,255).astype(np.uint8)[k]
    big=px<.0027
    for s in(-1,1):
        e=(x-s*.0325)*s;q=y-.8095+e*-.05
        if not big:
            k=sk&(np.abs(e)<.012)&(np.abs(q)<max(.0032,px*.55));im[k]=(34,16,16)
            continue
        u=np.clip(1-(e/.0158)**2,0,1);h=.0085*u**.7*max(open,.001);lo=-.0052*u**.8
        if open>.08:
            op=sk&(np.abs(e)<.0158)&(q<lo+h*1.45)&(q>lo);im[op]=(236,226,218);ir=op&(np.abs(e+.001)<.0066);im[ir]=(70,38,20);im[ir&(np.abs(e+.001)<.0030)]=(10,6,8);im[ir&(np.abs(e+.0035)<.0014)&(np.abs(q-.002)<.0016)]=(255,250,240);t=lo+h*1.45
        else:t=lo+.001
        k=sk&(np.abs(e)<.0165)&(q>=t-px*.2)&(q<t+max(.0026,px*.9));im[k]=(30,10,12)
        k=sk&(np.abs(e)<.0135)&(np.abs(q-t-.0062)<max(.0010,px*.4));im[k]=(im[k]*.66).astype(np.uint8)
        yb=.0165+.004*(1-(e/.018)**2)-brow*(.0065*np.clip(.004-e,0,.02)/.02)*1.;k=sk&(np.abs(e)<.021)&(np.abs(q-yb)<.0030);im[k]=(24,12,14)
    if big:
        w=.0245;u=np.clip(1-(x/w)**2,0,1);q=y-.7345;op_=.0135*mouth*u**.6;up=.0055*u;lo=.0080*u
        k=sk&(q<up)&(q>-lo-op_);im[k]=(176,92,82);k=sk&(q<.0006)&(q>-op_-.0006)&(np.abs(x)<w*1.02);im[k]=(44,10,16)
        if mouth>.3:k=sk&(q<-.0002)&(q>-.0045)&(np.abs(x)<w*.8);im[k]=(240,232,220)
        for s in(-1,1):k=sk&(((x-s*.0085)/.0046)**2+((y-.7575)/.0025)**2<1);im[k]=(70,26,24)
    else:k=sk&(np.abs(x)<.020)&(np.abs(y-.736)<max(.003+.010*mouth,px*.5));im[k]=(70,20,24)
    return d

def seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(mix(p,q,k*k*(3-2*k)));break
        else:o.append(kf[-1][1])
    return o
def chest(P,k):
    f=poser(P)
    def g(v,n):
        if n[:2]!='h_':return v
        v=v.copy()
        if n in('h_skinc','h_shirt','h_shirtb'):
            w=np.exp(-((v[:,1]-.40)/.15)**2)*(~isarm(v))*np.clip(v[:,2]*12+.5,0,1);v[:,2]+=.020*k*w
        return f(v,n)
    return g

