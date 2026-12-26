"""the idea: four slices of Swiss cheese hanging over a sleeping patient; marching cubes on a distance field"""
import sys;sys.path.insert(0,'/home/claude/px/vid/luckyslice')
import bk_bed as BB
from bk_bed import *
import geo as G
from skimage.measure import marching_cubes
HERE='/home/claude/px/vid/luckyslice/';T='q' in sys.argv;n=5 if T else 14
E_.update(vio=hx('1c0616 340e28 4e1a3c 6a2a52 863e68 a2587e ba7696 d098b0 e2bccc f0dce6 fffaff'),gown=hx('1c2c4a 2c4266 425c84 5e7aa0 7e98ba 9cb4d0 b8cce0 d0deec e4eef6 f6fafe ffffff'),cor=hx('04201e 083430 0e4c46 16665c 228274 389c8a 58b4a0 82ccb8 aee0d0 d6f0e6 f4fcf8'),
 but=hx('060c1e 0a142c 0e1e3e 142a52 1c3868 28487e 365a92 4a70a6 688cba 90acd0 c0d2e6'),sea=hx('1a1c3a 2a2e54 3e4470 565e8e 7078a8 8c94be a8b0d0 c4cae0 dce0ee f0f2fa ffffff'),wood=hx('0a0c20 101430 181e42 222a56 2e386a 3c4880 4e5c94 6674aa 8692c0 b0b8d8 dce0f0'))
CHZ=hx('5a2c06 82460a a86610 c88618 e2a426 f2be3a fcd358 ffe27c ffeea2 fff7c8 fffde8');RND=hx('3a1004 5c1e06 84320a ac4a10 cc661a e4842a f4a044 fcbc68 ffd694 ffecc4 fffae8');PLT=hx('10182c 1c2a44 2e4260 46607e 627e9c 82a0ba a4c0d2 c4dae6 deecf4 f2fafe ffffff')
HX,HY,HZ=.86,.105,.60
HOL={0:[(-.52,.22,.13),(.50,-.25,.15),(-.42,-.30,.09),(.36,.33,.08),(-.16,.40,.06),(.68,.20,.07)],1:[(-.56,-.16,.15),(.46,.26,.12),(.40,-.32,.08),(-.32,.36,.09),(.70,-.12,.07),(.10,-.42,.06)],
 2:[(.54,-.10,.16),(-.48,.28,.11),(-.50,-.28,.12),(.30,.38,.07),(.18,-.40,.08),(-.72,.02,.06)],3:[(-.50,.24,.08),(.54,.20,.10),(-.56,-.22,.07),(.40,-.36,.07),(-.20,-.42,.05)]}
R0={0:.23,1:.215,2:.225,3:.19}
def slab(i,k=1.,main=1.,st=.0135):
    """k opens the small holes, main the big one in the middle"""
    ax=[np.arange(-h-.05,h+.05+st,st) for h in(HX,HY,HZ)];x,y,z=np.meshgrid(*ax,indexing='ij');r=np.random.default_rng(i+5);p=r.uniform(0,6.28,6)
    wob=.022*np.sin(x*4+p[0])+.016*np.sin(z*6+p[1])+.012*np.sin(x*9+z*5+p[2]);rd=.07;q=np.stack([np.abs(x)-(HX-rd-.05)-wob,np.abs(y)-(HY-rd)+.012*np.sin(x*5+z*4+p[3]),np.abs(z)-(HZ-rd-.05)-wob])
    # round the corners seen from above
    c=.12;e=np.hypot(np.maximum(q[0]+c,0),np.maximum(q[2]+c,0))-c+np.minimum(np.maximum(q[0]+c,q[2]+c),0);d=np.hypot(np.maximum(e,0),np.maximum(q[1],0))+np.minimum(np.maximum(e,q[1]),0)-rd
    L=[(0,0,R0[i]*main,1.)]+[(a,b,R*k,1.) for a,b,R in HOL[i]]
    for a,b,R,_ in L:
        if R<.015:continue
        h=np.hypot(np.hypot(x-a,z-b),y*.55)-R;d=np.maximum(d,-h) if 0 else (lambda u:u)(-np.minimum(-d,h)+0*h);w=.03;m=np.abs(d+h)
    if k>0:
        for j in range(16):a,b=r.uniform(-HX,HX),r.uniform(-HZ,HZ);s=r.choice([-1,1,1]);R=r.uniform(.03,.07)*k;h=np.sqrt((x-a)**2+(z-b)**2+(y-s*HY*1.02)**2)-R;d=np.maximum(d,-h)
        for j in range(9):a=r.uniform(-HX,HX);R=r.uniform(.03,.055)*k;h=np.sqrt((x-a)**2+(z-HZ*1.0)**2+(y-r.uniform(-.07,.07))**2)-R;d=np.maximum(d,-h)
    d=gaussian_filter(d,.8);v,f,_,_=marching_cubes(d,0,spacing=(st,)*3);v+=np.array([a[0] for a in ax]);m=trimesh.Trimesh(v,f[:,::-1],process=False)
    if m.volume<0:m=trimesh.Trimesh(v,f,process=False)
    return m
def cheese(i,k=1.,main=1.,plate=False):
    m=slab(i,k,main);c=m.triangles_center;rn=((np.abs(c[:,0])>HX-.15)|(np.abs(c[:,2])>HZ-.15))&(np.abs(m.face_normals[:,1])<.80)&(np.hypot(c[:,0],c[:,2])>.42);rn&=np.min([np.hypot(c[:,0]-a,c[:,2]-b)-R for a,b,R in HOL[i]],0)>.02
    if plate:return [(m,None,PLT,'gloss','ch')]
    mm=lambda s:trimesh.Trimesh(m.vertices,m.faces[s],process=False);a,b=mm(~rn),mm(rn);a._cache.cache['vertex_normals']=b._cache.cache['vertex_normals']=m.vertex_normals
    return [(a,None,CHZ,'wall','ch'),(b,None,RND,'wall','rind')]
PIT=33;YS=-13
def one(i,k=1.,main=1.,plate=False,ppm=126,w=300,h=190,cen=(0,0,0),aon=n,pit=PIT):
    d=render(cheese(i,k,main,plate),camera(YS,pit,ppm,cen),w,h,aon=aon,aol=.22,edge=.03,line=(40,14,6) if not plate else (8,12,26));im=np.clip(d['im']*np.array([1.05,1.03,.98]),0,255).astype(np.uint8);return dict(im=im,m=d['m'])
def ward2(w,h,ppm,cen,kw=dict(o=.05,mouth=0.,brow=.3,smile=.6),yaw=74,br=(0,1),pit=PIT):
    WM.BA=20;P0=dict(PRE,rroot=(-86,0,0),waist=(14,0,0),neck=(6,-16,4),shL=(-2,0,-9),shR=(-2,0,9),elL=(-10,0,0),elR=(-10,0,0));cam=camera(yaw,pit,ppm,cen);global AMP;BB.AMP=0.
    base=[(BX(-6,X_W,FL_-.05,FL_,-4,4),None,E_['wood'],'wood3','floor'),(BX(X_W,X_W+.1,FL_,8.,-4,4),None,E_['but'],'wall','wall'),(cat(BX(X_W-.03,X_W,.45,.52,-4,4),BX(X_W-.02,X_W,FL_,FL_+.12,-4,4)),None,E_['sea'],'x','rail')]
    base+=[(rbox(X_W-.06,X_W,.72,.98,-1.05,.55,.03,3),None,E_['sea'],'gloss','pan'),(cat(*[cyl((X_W-.09,.85,z),(X_W-.05,.85,z),.05,20) for z in(-.8,-.5,-.2)]),None,E_['cor'],'gloss','knob')]
    o=[]
    for b in br:
        P=dict(P0,waist=(14+1.3*b,0,0));ps=base+bedset(20)+pole(.62,-1.0)+lady(P)+blanket(P0,-.36,br=b,arms=True);d=render(ps,cam,w,h,aon=n,aol=.35,edge=.02,pls=[((-2.0,2.8,.6),2.4,.35),((.70,1.35,-.35),1.3,.3)]);paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='fskin');o.append(d);print('ward',time.time()-t0,flush=True)
    r=[]
    for d in o:
        e=d['e'];a=pal_(d,.20+.64*d['v']+.24*np.minimum(d['PL'][0]*1.2,1))*(np.array([.46,.50,.66])+q8(np.minimum(d['PL'][0]*1.25,1.25))*np.array([.42,.44,.48])+q8(np.minimum(d['PL'][1]*1.5,1.25))*np.array([.62,.46,.26]));a[e]=a[e]*.1+np.array([8,6,22]);k=d['ovm'];a[k]=d['ovc'][k]*(np.array([.46,.50,.66])+(q8(np.minimum(d['PL'][0]*1.25,1.25))[k]*np.array([.42,.44,.48]))+(q8(np.minimum(d['PL'][1]*1.5,1.25))[k]*np.array([.62,.46,.26])));r.append(np.clip(a,0,255).astype(np.uint8))
    f=poser(dict(dict(sc=.97,sx=.86),**P0));return dict(im=r,chest=tuple(proj(cam,f(np.array([[0,.30,.12]]),'b_tee'),w,h)[0,:2]),head=tuple(proj(cam,f(np.array([[0,.75,.09]]),'f_skin'),w,h)[0,:2]))
X_W=1.10
def cc(q,b=(20,30,60)):a=q['im'].copy();a[~q['m']]=b;return a
if __name__=='__main__':
    o={};S=(1.,) if T else (0,.25,.5,.75,1.)
    if 'c' in sys.argv:
        o['pl']=one(0,0,0,True);o['s']=[[one(i,k,k) for k in S] for i in range(4)];o['shut']=[one(0,1.,m) for m in((0.,) if T else (.8,.6,.4,.2,0.))];print('sl',time.time()-t0,flush=True)
        o['big']=one(3,1.,1.12,ppm=330,w=420,h=520,pit=60);print('big',time.time()-t0,flush=True)
        if not T:pickle.dump(o,open(A_+'ch.pkl','wb'))
        cv2.imwrite(HERE+'t/ch.png',np.vstack([np.hstack([cc(o['pl']),cc(o['s'][0][-1]),cc(o['s'][1][-1])]),np.hstack([cc(o['s'][2][-1]),cc(o['s'][3][-1]),cc(o['shut'][-1])])])[...,::-1]);cv2.imwrite(HERE+'t/big.png',cc(o['big'])[...,::-1])
    if 'w' in sys.argv:
        w=dict(wide=ward2(300,760,126,tuple(np.array([.25,.95,-.12])-.30*nview(74,PIT)[0]),br=(0,) if T else (0,1)),near=ward2(420,520,330,(.0,-.02,-.50),br=(0,) if T else (0,1),pit=60))
        if not T:pickle.dump(w,open(A_+'wd.pkl','wb'))
        print({k:(v['chest'],v['head']) for k,v in w.items()});cv2.imwrite(HERE+'t/wd.png',np.hstack([w['wide']['im'][0],np.pad(w['near']['im'][0],((0,240),(0,0),(0,0)))])[...,::-1])
