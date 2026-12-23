"""real cut-open arteries from signed distances: the fork in his neck with the rough patch and a clot that grows; and the small brain branch"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/secondcoffee']
from organ import *
import organ as O,time
from skimage.measure import marching_cubes
OUT='/home/claude/px/vid/secondcoffee/a/';T0=time.time();T='test' in sys.argv
def cr_(P,n=24):
    P=np.array(P,float);o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)];u=np.linspace(0,1,n,endpoint=False)[:,None];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    return np.concatenate(o+[P[-1:]])
def tubed(X,C):
    """C rows x,y,z,r ; distance to a tube of changing width"""
    C=cr_(C);sh=X.shape[:-1];X=X.reshape(-1,3);b=np.full(len(X),1e9)
    for p,q in zip(C[:-1],C[1:]):
        d=q[:3]-p[:3];u=np.clip(((X-p[:3])@d)/(d@d),0,1);b=np.minimum(b,np.linalg.norm(X-p[:3]-u[:,None]*d,axis=1)-(p[3]+u*(q[3]-p[3])))
    return b.reshape(sh)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
CCA=[(0,-3.4,0,.50),(.02,-1.6,0,.50),(.04,-.5,0,.54),(.10,.05,0,.50)];ICA=[(.06,-.55,0,.48),(.30,.10,0,.47),(.62,.70,0,.45),(.84,1.35,0,.36),(.90,2.1,0,.31),(.84,3.4,0,.30)];ECA=[(.02,-.55,0,.44),(-.24,.10,0,.34),(-.56,.75,0,.28),(-.80,1.5,0,.25),(-.98,2.3,0,.24),(-1.02,3.4,0,.24)]
def lumF(X):return smin(smin(tubed(X,CCA),tubed(X,ICA),.10),tubed(X,ECA),.06)
BRC=[(0,-3.4,0,.62),(.05,-1.5,0,.60),(-.05,-.2,0,.54),(.05,.6,0,.42),(.08,1.0,0,.38)];BRL=[(.08,.95,0,.36),(.35,1.6,0,.30),(.62,2.4,0,.26),(.75,3.4,0,.25)];BRR=[(.06,.95,0,.34),(-.28,1.6,0,.25),(-.60,2.4,0,.22),(-.78,3.4,0,.21)]
def lumB(X):return smin(smin(tubed(X,BRC),tubed(X,BRL),.08),tubed(X,BRR),.06)
PC=np.array([.98,.62,-.06])                                  # centre of the patch on the back wall of the inner road
def plq(X,L,g=1.):
    q=X-PC;c,s=np.cos(.42),np.sin(.42);a=q[...,0]*c+q[...,1]*-s*-1*0+q[...,0]*0;t=q[...,1]*.93-q[...,0]*-.30;n_=-(q[...,0]*.90-q[...,1]*.38)
    r=.052*vn(X*1.,5.5,3)+.035*vn(X,12.,8);return np.maximum(np.sqrt((t/.86)**2+(n_/.50)**2+(q[...,2]/.75)**2)*.52-.52+r,L-.035)
CLO=np.array([.42,.68,-.12])
def clt(X,g):
    q=X-CLO-np.array([-.02,.10*g,0]);q=q-0;r=.07*vn(X,5.5,21)+.05*vn(X,12.,5);t=q[...,1]*.92+q[...,0]*.36;n_=q[...,0]*.92-q[...,1]*.36;return np.sqrt((t/(.14+.36*g))**2+(n_/(.11+.15*g))**2+(q[...,2]/(.18+.18*g))**2)*(.12+.17*g)-(.12+.17*g)+r*(.5+.7*g)
def mesh(F,lo,hi,st):
    ax=[np.arange(a,b+st,st) for a,b in zip(lo,hi)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);v,f,_,_=marching_cubes(F(X),0,spacing=(st,)*3);return trimesh.Trimesh(v+np.array(lo),f[:,::-1],process=False)
WALLP=hx('200410 460a1c 74142a a2263a c84450 e06a68 f09088 fab8aa fed8cc fff0e8 ffffff');INP=hx('12020a 2a0612 460c1c 681626 8a2432 aa3840 c65450 dc7866 eea288 fcd0b8 ffffff');PLP=hx('3a2006 6a420c 9a6816 c89028 e8b844 f8d66a fdeaa0 fff6cc fffce8 ffffff ffffff');CLP=hx('10020a 220410 3a0814 580c18 78121c 961c22 b22e2c c84a40 de7662 f0aa92 ffe4d4')
TW=.27
def render_(L,extra,cam,cut=0.):
    """L lumen function; extra = [(name, mesh, palette)]"""
    lo,hi=(-1.75,-2.9,-.95),(1.75,3.05,.02);st=.05 if T else .03
    if L not in _W:_W[L]=mesh(lambda X:np.maximum(np.maximum(L(X)-TW,-L(X)),X[...,2]),lo,hi,st)
    O._C['wl']=[('wl',_W[L])];lay=[('wl','.',INP,'wet')]
    for n,m,p in extra:O._C[n]=[(n,m)];lay.append((n,'.',p,'wet'))
    d=sprite(lay,aon=6 if T else 16,aol=.5,edge=.012,**cam);P=d['P'].astype(float);im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];h,w=nm.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];q=L(P);w_=nm=='wl';face=w_&(P[...,2]>-.012)
    n3=vn(P,7.,4);n5=vn(P,22.,6);y=P[...,1];v=np.zeros((h,w))                          # the cut face: lining, muscle, outer coat
    a=face&(q<.035);im[a]=hx('c2606a e89a92 fbc8b4 ffe8da')[np.clip(((.55+.3*np.sin(y*60))*4+bb*.8).astype(int),0,3)][a]
    a=face&(q>=.035)&(q<.175);v=.46+.24*np.sin(q*150+1.2*n3)+.10*n5;im[a]=hx('3a0a18 6a1424 96243a be3c44 dc5c54 f28672 fdb49a')[np.clip((np.clip(v,0,.99)*7+bb*.8).astype(int),0,6)][a]
    a=face&(q>=.175);v=.50+.22*np.sin(q*120+2*n3+y*3)+.10*n5;im[a]=hx('4a3218 7c5a2c a8803e d0a85a eccc86 faeab8')[np.clip((np.clip(v,0,.99)*6+bb*.8).astype(int),0,5)][a]
    for c in(.035,.175):im[face&(np.abs(q-c)<.010)]=(40,8,20)
    ins=w_&~face&(q<.06);lg=ins&(np.abs(np.sin(np.arctan2(P[...,2],P[...,0]-.0)*9+n3))<.12);im[lg]*=.86
    k=nm=='pl'
    if k.any():                                               # fat: soft yellow grains, pale crystals, a sore rough skin
        from scipy.spatial import cKDTree
        r=np.random.default_rng(5);g_=np.stack(np.meshgrid(np.arange(.0,1.7,.088),np.arange(-.7,2,.088)),-1).reshape(-1,2)+r.uniform(-.036,.036,(20*31,2)) if 0 else None
        gx,gy=np.meshgrid(np.arange(0,1.7,.088),np.arange(-.7,2,.088));g_=np.stack([gx.ravel(),gy.ravel()],1);g_=g_+r.uniform(-.036,.036,g_.shape);u=P[k][:,:2]+.35*P[k][:,2:3];dd,ii=cKDTree(g_).query(u,k=2);br=dd[:,1]-dd[:,0];of=u-g_[ii[:,0]];tone=.60-.9*(-of[:,0]*-2.2+-of[:,1]*2.2)*1.+.10*np.sin(ii[:,0]*7.7)-.25*np.clip(1-br/.022,0,1);lum=im[k]@np.array([.3,.59,.11])/235.
        pal=hx('4a260a 7c4a10 ac761e d6a236 f0c85c fbe494 fffad2');b2=bb[k];c_=pal[np.clip((np.clip(tone*(.35+.75*lum),0,.99)*7+b2*.8).astype(int),0,6)].astype(float);c_[br<.010]=(84,44,14);im[k]=c_
        cf=k&(P[...,2]>-.02);z=vn(P*np.array([1,.3,1]),30.,12);im[cf&(z>1.25)]=(255,253,236);cap=cf&(plq(P,q)>-.055);im[cap]=im[cap]*.45+np.array([226,130,100])*.55;ul=k&~cf&(vn(P,8.,77)>.75);im[ul]=im[ul]*.5+np.array([150,30,34])*.45
    k=nm=='cl'
    if k.any():n=vn(P,6.,31);lu=im[k]@np.array([.3,.59,.11])/255.;im[k]=CLP[np.clip((np.clip(lu*1.9-.06+.07*vn(P,14.,8)[k],0,.99)*8.4+bb[k]*.9).astype(int),0,9)];s=k&(np.abs(n)<.10);im[s]=im[s]*.55+np.array([236,176,146])*.42;s=k&(vn(P,17.,12)>.8);im[s]=np.clip(im[s]*1.3+[30,8,4],0,255)
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],lum=(w_&~face)|(w_&(q<0)),clot=nm=='cl',pl=nm=='pl',pix=d['pix'])
_W={};CAM=dict(w=360,h=620,ext=5.9,cen=(0,.05,-.3),yaw=-7,pitch=3)
def road(o,C):q=cr_(C,40);x,y=o['pix'](q[:,:3]*np.array([1,1,0])+np.array([0,0,-.2]));return np.stack([x,y,q[:,3]*620/5.9],1)
if __name__=='__main__':
    D={};st=.045 if T else .024;pm=mesh(lambda X:np.maximum(plq(X,lumF(X)),X[...,2]+.004),(.1,-.7,-.8),(1.5,1.9,.02),st);o=[]
    D['clean']=render_(lumF,[],CAM)
    for g in((0,.5,1.) if T else np.linspace(0,1,9)):
        e=[('pl',pm,PLP)]
        if g>0:e.append(('cl',mesh(lambda X:np.maximum(clt(X,g),X[...,2]-.10),(-.7,-.6,-.85),(1.2,1.8,.16),st),CLP))
        o.append(render_(lumF,e,CAM));print(round(time.time()-T0,1),flush=True)
    D['fork']=o;D['roads']=dict(i=road(o[0],[(a,b,c,r) for a,b,c,r in CCA[:3]+ICA[1:]]),e=road(o[0],CCA[:3]+ECA[1:]))
    D['branch']=render_(lumB,[],CAM);D['broads']=dict(i=road(o[0],BRC+BRL[1:]),e=road(o[0],BRC+BRR[1:]))
    for x in o+[D['branch'],D['clean']]:x.pop('pix')
    if not T:pickle.dump(D,open(OUT+'ves.pkl','wb'),4)
    I=[x['im']*x['m'][...,None]+(~x['m'][...,None])*np.uint8(40) for x in [D['clean'],o[0],o[len(o)//2],o[-1],D['branch']]];cv2.imwrite('/home/claude/px/vid/secondcoffee/t/ves.png',np.concatenate(I,1)[...,::-1].astype(np.uint8));print(round(time.time()-T0,1))
