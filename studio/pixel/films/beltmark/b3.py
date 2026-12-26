"""lying on the trolley: rest, pain climbing, the doctor's hand presses and lets go"""
from b2 import *
import ward as WM
WM.BA=16
def bel(P,x=0.,y=.17,o=0.):return poser(P)(np.array([[x,y,.155+o]],float),'b_tee')[0]
LY=dict(sc=.95,sx=.80,twL=0.,twR=0.,root=(0,MT+.105,-.02),rroot=(-86,0,0),hipL=(-4,0,-3),hipR=(-4,0,3),waist=(13,0,0),neck=(10,-34,4),shR=(4,0,14),elR=(-10,0,0),shL=(4,0,-18),elL=(-8,0,0))
def exam(b,P):
    D=dict(root=(.52,FL_+.90,.0),rroot=(0,-90,0),waist=(42+3*b,0,0),neck=(-4,12,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.86);t=bel(P,.0,.17,.040-.042*b);n=bel(P,0,.17,0)-bel(P,0,.17,.1);D=hold2(D,t,'R',(-.75,-.1,-.65),n/np.linalg.norm(n));return dict(D,shL=(-30,0,-14),elL=(-30,0,0),twL=70.)
def dip(q,b,P):
    c=bel(P,.0,.17,0);v=np.asarray(q.vertices).copy();n=bel(P,0,.17,.1)-bel(P,0,.17,0);n/=np.linalg.norm(n);r=((v-c)**2).sum(1);v-=n*(.048*b*np.exp(-r/(2*.085**2)))[:,None];return trimesh.Trimesh(v,q.faces,process=False)
CE=camera(74,24,262,(.28,.30,-.24));CP=camera(74,17,205,(.30,.30,-.26))
base=bay()+trolley(False)
base=[q for q in base if q[4]!='pole']
p=grid(lambda u,v:(lp(-.27,.27,u),MT+.004+.075*max(0,(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4))**.6,lp(-1.0,-.62,v)),60,40);base.append((trimesh.Trimesh(WM.back(p.vertices),p.faces,process=False),None,COAT,'x','pill'))
def legs(P,k):return dict(P,hipL=(-4-58*k,0,-4),hipR=(-4-50*k,0,4),knL=(92*k,0,0),knR=(80*k,0,0),anL=(10*k,0,0),anR=(10*k,0,0))
def sheet_(R,z0=0.,MT=MT,hw=.37):
    """a hospital sheet from the hips down, lying on whatever is under it"""
    from scipy.ndimage import maximum_filter
    m=cat(*[r[0] for r in R if r[4] in('robe','slip','top')]);I=RayMeshIntersector(m);nx,nz=60,90;xs=np.linspace(-hw,hw,nx);zs=np.linspace(-.05+z0,.98+z0,nz);GX,GZ=np.meshgrid(xs,zs,indexing='ij');O_=np.stack([GX.ravel(),np.full(GX.size,3.),GZ.ravel()],1);t=I.intersects_first(O_,np.tile([0,-1.,0],(len(O_),1)));y=np.full(len(t),MT);k=t>=0;y[k]=np.maximum(MT,m.triangles_center[t[k],1])
    y=y.reshape(nx,nz);y=gaussian_filter(maximum_filter(y,(7,5)),(3.0,2.2),mode='nearest')+.012;e=np.clip((np.abs(GX)-hw+.07)/.07,0,1);y-=.16*e**2*1.;y+=.006*np.sin(GZ*34+GX*18)*np.clip((y-MT)/.05,0,1)+.004*np.sin(GX*60+GZ*11);V=np.stack([GX,y,GZ],-1).reshape(-1,3);F=[]
    for i in range(nx-1):
        for j in range(nz-1):a=i*nz+j;F+=[[a,a+1,a+nz],[a+1,a+nz+1,a+nz]]
    return (trimesh.Trimesh(V,np.array(F),process=False),None,COAT,'cloth','sheet')
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao_=4 if q else 9;o={}
    if 'ex' in A:
        L=[]
        for b in((0.,1.) if q else (0.,.5,1.)):
            R=[(dip(m[0],b,LY),)+m[1:] if m[4] in('top','robe') else m for m in lyr(LY)];d=draw(base+R+[sheet_(R)]+drd(exam(b,LY)),CE,PLB,(('fskin',dict(brow=-.3-.7*b,mouth=.5*b,o=1-.5*b)),('dskin',dict(brow=.2))),aon=ao_);L.append(pk(d,mk=markmap(d,LY)));print(b,round(time.time()-t0),flush=True)
        o['ex']=L
    if 'pain' in A:
        n=lambda P:(bel(P,0,.17,0)-bel(P,0,.17,.1))/np.linalg.norm(bel(P,0,.17,0)-bel(P,0,.17,.1))
        def cl_(P):
            a=hold2(P,bel(P,.05,.185,.030),'L',(-1,-.1,.12),n(P));b=hold2(P,bel(P,-.05,.155,.030),'R',(1,-.1,.12),n(P));return dict(a,shR=b['shR'],elR=b['elR'],twR=b['twR'])
        L=[];C1=None
        for i,(k,w,nk,kw) in enumerate(((0,13,10,dict(brow=.2)),(0,13,10,dict(brow=-.3)),(.42,22,16,dict(brow=-.8,mouth=.25,o=.7)),(.85,34,24,dict(brow=-1.,mouth=.8,o=.35)))):
            if q and i in(1,2):continue
            P=dict(legs(LY,k),waist=(w,0,0),neck=(nk,-34,4));P=cl_(P) if i else P
            R=lyr(P);d=draw(base+R+[sheet_(R)],CP,PLB,(('fskin',kw),),aon=ao_);L.append(pk(d,mk=markmap(d,P)*(i==0)));print('pain',i,round(time.time()-t0),flush=True)
        o['pain']=L
    if not q:
        for k in o:save_(k,o[k])
    F=[]
    for a in sum(o.values(),[]):F.append(np.where((a['mk']>.35)[...,None],MARK[2],a['out']).astype(np.uint8))
    sh(F,'b3%s.png'%(''.join(a for a in A if a!='q')))
