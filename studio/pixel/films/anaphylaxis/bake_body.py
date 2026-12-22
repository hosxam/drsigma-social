from geo import *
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
if __name__=='__main__':
    if 'test' in sys.argv:
        R=[body(p,f,w=300,h=200,ext=1.15,cen=(0,.08,0),yaw=yw,roll=r,aon=8,aol=.08) for p,f,yw,r in((0,16,66,90),(25,8,66,90),(50,0,66,90))]
        show(R,'/tmp/an/b1.png',k=2)
        th=sprite([(D+'trous.glb','.',TR,'skin',tr_),(D+'tunic.glb','.',TU,'skin',drape)],300,520,ext=.62,cen=(.165,-.33,0),yaw=-24,pitch=0,aon=10,aol=.08);show([th],'/tmp/an/b2.png',k=2);print(time.time()-t)
    else:
        o=[]
        for i in range(12):
            q=i/11;d=body(52*(1-q),16*q,w=300,h=230,ext=1.62,cen=(0,.06,0),yaw=66,roll=90,aon=16,aol=.08);o.append((d['im'],d['m']));print(i,time.time()-t,flush=True)
        th=sprite([(D+'trous.glb','.',TR,'skin',tr_),(D+'tunic.glb','.',TU,'skin',drape)],300,520,ext=.62,cen=(.165,-.33,0),yaw=-10,pitch=0,aon=20,aol=.08)
        pickle.dump(dict(body=o,thigh=(th['im'],th['m'])),open(D+'body.pkl','wb'));show([dict(im=o[0][0],m=o[0][1]),dict(im=o[11][0],m=o[11][1]),dict(im=th['im'],m=th['m'])],'/tmp/an/b1.png',k=2)
