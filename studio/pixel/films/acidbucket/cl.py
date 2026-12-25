"""close-up from above: covered belly, a small window in the gown, clean dressing / neat closed line / moist cover. ray traced, stain painted live from room coordinates"""
from geo import *
import time;t0=time.time()
A_='/home/claude/px/vid/acidbucket/a/'
PC=dict(gown=hx('0a1a30 142c4a 224466 345e84 4a7aa0 6696b8 86b0cc a6c8dc c4dcea e0eef6 f6fcff'),blan=hx('080a20 10143a 1a2054 283070 3a448c 505ca4 6a78ba 8896cc aab6de ced6ee f0f2fc'),hem=hx('4a3c2a 6e5a3c 927a50 b49a68 d0b884 e4d2a4 f0e4c4 f8f2de fffaf0 ffffff ffffff'),
 dr=hx('6a7288 8a92a6 a6aebe bec6d2 d2d8e0 e2e6ec eef1f4 f6f8fa ffffff ffffff ffffff'),wet=hx('3e6478 5a8296 789eb0 96b8c6 b0ccd6 c8dee4 dcecf0 ecf6f8 f8fdfd ffffff ffffff'))
S_=lambda x:x*x*(3-2*x)
st=lambda x,a,b:S_(np.clip((x-a)/(b-a),0,1))
def se(x,z,a,b,n=5.):return ((np.abs(x)/a)**n+(np.abs(z)/b)**n)**(1/n)
def mound(x,z):return .070*np.exp(-(x/.20)**2-((z+.01)/.34)**2)
WA,WB=.092,.126                                            # window in the gown
FOLD=[(-.10,-.10,-1,-.55,.20,.010,.011),(-.06,-.13,-.45,-1,.26,.009,.012),(.02,-.13,.12,-1,.26,.010,.009),(.08,-.12,.8,-1,.26,.009,.012),(.10,-.05,1,-.28,.2,.010,.010),(-.10,.02,-1,.10,.2,.009,.010),(.10,.05,1,.25,.2,.010,.011),(-.09,.10,-1,.6,.2,.009,.010),(-.20,-.22,1,.12,.30,.008,.007),(.02,-.24,1,-.18,.25,.008,.008)]
def heights(x,z):
    q=se(x+.0015*np.sin(z*40),z,WA,WB,4.);y=mound(x,z);out=st(q,1.0,1.10);roll=.010*np.exp(-((q-1.09)/.055)**2)
    R=np.hypot(x,z)
    def cr(ax,az,dx,dz,L,w,h):
        n=np.hypot(dx,dz);dx,dz=dx/n,dz/n;u=(x-ax)*dx+(z-az)*dz;p=-(x-ax)*dz+(z-az)*dx+.010*np.sin(u*26+ax*50);return h*np.exp(-(p/w)**2)*st(u,-.02,.03)*(1-st(u,L-.06,L))
    f=sum(cr(*c) for c in FOLD)+.0012*np.sin(x*90+z*50+2*np.sin(z*40))+.0010*np.sin(z*120-x*70)
    return y+out*(.009+f*np.clip((q-1)*2.2,0,1))+roll,q
def surfg(x0,x1,z0,z1,n,m,f):return grid(lambda u,v:f(lp(x0,x1,u),lp(z0,z1,v)),n,m)
def sub(m,k):q=trimesh.Trimesh(m.vertices,m.faces[k],process=False);q.remove_unreferenced_vertices();return q
def base():
    m=surfg(-.23,.23,-.36,.36,300,440,lambda x,z:(x,0.,z));v=np.asarray(m.vertices).copy();h,q=heights(v[:,0],v[:,2]);v[:,1]=h;m=trimesh.Trimesh(v,m.faces,process=False);c=m.triangles_center;_,q=heights(c[:,0],c[:,2])
    P=[(sub(m,q<1.045),None,SKM,'skin','skin'),(sub(m,q>=1.045),None,PC['gown'],'cloth','gown')]
    e=lambda x:.166+.010*np.sin(x*15+1)
    def bl(x,w):z=e(x)+w;f=.0040*np.sin(x*50+z*30)+.012*np.abs(np.sin(x*13+z*6+1))**2.2;return (x,mound(x,z)+.026+f+.0022*np.sin(x*420)*np.sin(z*420)-.022*np.exp(-(w/.006)),z)
    P.append((surfg(-.23,.23,.045,.24,320,160,bl),None,PC['blan'],'cloth','blan'));P.append((surfg(-.23,.23,.0,.050,200,40,lambda x,w:(x,mound(x,e(x)+w)+.032+.0040*np.sin(x*50+(e(x)+w)*30)+.012*abs(np.sin(x*13+(e(x)+w)*6+1))**2.2-.030*np.exp(-w/.005)-.026*np.exp(-(.050-w)/.004),e(x)+w)),None,PC['hem'],'cloth','hem'));return P
def dress(a=.066,b=.100,lift=0.):
    """island dressing: thin border, soft pad in the middle"""
    def f(u,v):
        s,t=2*u-1,2*v-1;x=a*np.sign(s)*abs(s);z=b*t;q=se(x,z,a,b,9);pd=se(x,z,a*.72,b*.80,6);y=mound(x,z)+.0036+.0105*(1-st(pd,.90,1.08))+.0004*np.sin(x*330)*np.sin(z*300);k=.92 if 0 else 1.
        c=np.hypot(max(0,abs(x)-a+.012),max(0,abs(z)-b+.012));g=1-max(0,c-.012)*8
        return (x*g,y,z*g)
    return (grid(f,150,220),None,PC['dr'],'gauze','dress')
def moist(a=.080,b=.112):
    def f(u,v):
        s,t=2*u-1,2*v-1;x=a*s+.002*np.sin(t*9);z=b*t+.003*np.sin(s*7);e=max(abs(s),abs(t));return (x,mound(x,z)+.006+.0050*abs(np.sin(x*48+z*19+1.3*np.sin(z*31)))**2+.0036*np.sin(z*60+x*22)*(e<.97)+.004*(abs(t)<.02)-.004*st(e,.95,1.),z)
    return (grid(f,170,240),None,PC['wet'],'gauze','moist')
CAM=camera(-5,66,1000,(0,.045,.012))
PLc=[((-.42,.75,-.55),.95,.18),((.55,.5,.4),.9,.25)]
def bake(P,aon=14):
    d=render(P,CAM,aon=aon,aol=.05,edge=.0032,pls=PLc,line=(20,16,34));nm=np.array(d['names']+['']);p=nm[d['pid']]
    v=.16+.62*d['v']+.22*np.minimum(d['PL'][0]*1.4,1.1)
    X,Z=d['X'][...,0],d['X'][...,2];gz=(p=='dress')|(p=='moist');v=v+gz*(.035*np.sin(X*1500)*np.sin(Z*1500)) 
    from room import pal_,q8
    a=pal_(d,v);k=p=='gown';ux,uz=(X+.5*(np.floor(Z/.0145)%2)*.021)/.021,Z/.0145;w=np.hypot((ux-np.round(ux))*.021,(uz-np.round(uz))*.0145);m=k&(w<.0031);a[m]=a[m]*np.array([.62,.72,.86]);m=k&(w<.0012);a[m]=np.minimum(255,a[m]*1.9)
    m=gz&(np.sin(X*900)*np.sin(Z*900)>.62);a[m]=a[m]*.93;L0=np.minimum(d['PL'][0]*1.35,1.2)[...,None];L1=np.minimum(d['PL'][1],1.)[...,None];a=a*(np.array([.58,.58,.68])+q8(L0[...,0],9)*np.array([.60,.50,.30])+L1*np.array([.06,.10,.18]));a[d['e']]=(24,18,40)
    return dict(im=np.clip(a,0,255).astype(np.uint8),x=X.astype(np.float32),z=Z.astype(np.float32),p={k:(p==k) for k in('skin','gown','dress','moist','blan','hem')},v=np.clip(v,0,1).astype(np.float32))
if __name__=='__main__':
    ao=5 if 'q' in sys.argv else 16;b=base();o={}
    o['dr']=bake(b+[dress()],ao);print(time.time()-t0,flush=True);o['bare']=bake(b,ao);o['moist']=bake(b+[moist()],ao)
    pickle.dump(o,open(A_+'cl.pkl','wb'));print(time.time()-t0);cv2.imwrite(HERE+'t/cl.png',cv2.resize(np.concatenate([o[k]['im'] for k in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
