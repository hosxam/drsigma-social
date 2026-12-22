import sys;sys.path.insert(0,'/home/claude/px/vid/silentchest')
from hergeo import *
import time;t=time.time()
def bend(v,psi,phi):
    x,y,z=v.T;w=np.clip((y+.05)/.16,0,1);w=w*w*(3-2*w);a=np.radians(psi)*w-0*w;l=np.clip((.02-y)/.16,0,1);l=l*l*(3-2*l);b=np.radians(phi)*l;dy,dz=y,z+.09
    y1=dy*np.cos(a)-dz*np.sin(a);z1=dy*np.sin(a)+dz*np.cos(a);y2=y1*np.cos(b)+z1*np.sin(b);z2=-y1*np.sin(b)+z1*np.cos(b);return np.stack([x,y2,z2-.09],1)
def arms(v):
    """bring the arms closer to the body"""
    v=v.copy();x,y,z=v.T;w=np.clip((np.abs(x)-.17)/.05,0,1)*(y<.6)*(y>-.3);s=np.sign(x);dx=np.abs(x)-.19;dy=y-.52;a=np.radians(20);X=.19+dx*np.cos(a)+dy*np.sin(a);Y=.52-dx*np.sin(a)+dy*np.cos(a);X=np.maximum(X,.19);v[:,0]=np.where(w>0,s*(np.abs(x)*(1-w)+X*w),x);v[:,1]=y*(1-w)+Y*w;return v
def tr_(v):
    v=v.copy();x,y,z=v.T;s=np.sign(x);h=np.clip((y+.70)/.10,0,1);q=y*34+np.abs(x)*26*np.sin(y*7)+z*22;f=(.0022*np.sin(q+1.3*np.sin(x*30+y*11))+.0012*np.sin(y*61-x*50+z*20))*h;ax=np.interp(y,[-.7,-.4,-.1],[.105,.10,.11]);r=np.hypot(np.abs(x)-ax,z+.07)+1e-6;g=f+.007*h-.016*np.clip((y+.185)/.04,0,1);v[:,0]+=(np.abs(x)-ax)/r*s*g;v[:,2]+=(z+.07)/r*g;return v
def body(psi,phi,**k):
    B=lambda f:(lambda v:bend(arms(f(v)),psi,phi))
    d=sprite([(D+'skinp.glb','.','skin','skin',B(tuck)),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',B(drape)),(D+'trous.glb','.',TR,'skin',B(tr_))],deform=lambda v,n:bend(arms(hijab(v,n)),psi,phi) if n=='hijab' else v,**k);return d

def heave(k):
    def f(v):
        v=np.array(v,float);y=v[:,1];b=np.clip((y-.34)/.14,0,1)*np.clip((.70-y)/.07,0,1);v[:,1]+=.022*k*b;v[:,2]+=.018*k*b;return v
    return f
def wide(psi,k,aon=16):
    h=heave(k);nod=lambda v:v
    B=lambda f:(lambda v:bend(h(arms(f(v))),psi,6))
    return sprite([(D+'skinp.glb','.','skin','skin',B(tuck)),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',B(drape)),(D+'trous.glb','.',TR,'skin',B(tr_))],deform=lambda v,n:bend(h(arms(hijab(v,n))),psi,6) if n=='hijab' else v,w=300,h=230,ext=1.42,cen=(0,.10,0),yaw=60,roll=90,aon=aon,aol=.08)
if __name__=='__main__':
    if 'test' in sys.argv:show([wide(60,0,8),wide(60,1,8)],'/tmp/sil/bed.png',k=2)
    else:o=[(lambda d:(d['im'],d['m'],d['view']))(wide(60,i/5)) for i in range(6)];pickle.dump(o,open(D+'bed.pkl','wb'))
