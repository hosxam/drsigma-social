"""the floor of the skull seen from inside, with its one big hole. metres, same frame as the section"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
from scipy.ndimage import gaussian_filter as gf
S=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def mk():
    n=230;xs=np.linspace(-.080,.080,n);zs=np.linspace(-.100,.098,n+50);X,Z=np.meshgrid(xs,zs,indexing='ij');A=np.abs(X)
    hw=np.interp(Z,[-.092,-.085,-.065,-.035,-.005,.02,.045,.065,.080,.086],[.0,.028,.050,.063,.0665,.063,.053,.043,.024,.0])
    _z=np.linspace(-.092,.086,400);_q=np.interp(_z,[-.092,-.085,-.065,-.035,-.005,.02,.045,.065,.080,.086],[.0,.028,.050,.063,.0665,.063,.053,.043,.024,.0]);_t=np.linspace(-1,1,400);_e=.0665*np.sqrt(np.clip(1-np.abs(np.where(_z<-.01,(_z+.01)/.082,(_z+.01)/.096))**2.3,0,1))*np.where(_z>.02,1-.10*np.sin(np.clip((_z-.02)/.066,0,1)*np.pi),1);hw=np.interp(Z,_z,_e,left=-.02,right=-.02)
    seg=lambda a,b:(lambda q:(np.hypot(A-a[0]-q*(b[0]-a[0]),Z-a[1]-q*(b[1]-a[1])),q))(np.clip(((A-a[0])*(b[0]-a[0])+(Z-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1))
    ant=.809+.007*S(A,.006,.030)+.0012*np.sin(A*420+Z*160)*S(A,.012,.02);mid=.783+.010*S(A,.050,.066)+.0008*np.sin(Z*380+A*200);post=.757+.014*S(np.hypot(A,(Z+.035)*.9),.030,.066)
    dw,qw=seg((.012,.034),(.060,.046));wing=Z-(.031+.27*np.clip(A-.012,0,1));dp,qp=seg((.014,.008),(.064,-.026));pet=Z-(.0175-.68*A)
    y=np.where(wing>0,ant,np.where(pet>0,mid,post));y=gf(y,3.0);y=np.maximum(y,(.816-.001*qw)-dw*.9);y=np.maximum(y,(.7975+.004*qp)-np.maximum(0,dp-.002)*.75)
    # body of the sphenoid with the saddle, slope down to the hole
    sph=np.where(Z>.031,.8095,np.where(Z>.019,.8015,np.interp(Z,[.0065,.012,.017,.019],[.7535,.775,.800,.808])));kk=S(.0145+.004*(Z<.012)-A,0,.006);y=np.where((Z<.040)&(Z>.0055),y*(1-kk)+np.maximum(sph,np.where(Z>.0055,sph,0))*kk,y)
    y=np.maximum(y,.8175-np.hypot(A,np.maximum(0,np.abs(Z-.066)-.008))*3.)                     # crista galli
    y=np.maximum(y,np.where(Z<-.036,.764-A*1.2+(-Z-.036)*.45,0))                                  # inner crest at the back
    y=np.maximum(y,np.where(Z<-.03,.788-np.abs(Z+.074+.35*A-.0)*.0-np.abs((Z+.070)-.55*A)*1.1,0)*(A>.012)) # groove rim
    y=gf(y,1.6)
    # hole
    r=np.hypot(X/.0152,(Z+.0135)/.0200);y=y+.0022*np.exp(-((r-1.10)/.09)**2);y=gf(y,.8);y=np.where(r<1,y-.030*S(1-r,0,.10),y)
    for sx,sz,rr in((.0205,.0010,.0030),(.026,.017,.0026),(.021,.0245,.0020),(.0285,.0060,.0022)):y-=.006*np.exp(-(((A-sx)**2+(Z-sz)**2)/(rr**2))**2)
    # wall going up to the saw cut
    d=np.minimum(hw-A,np.minimum(Z+.092,.086-Z)*1.0);d=gf(d,1.5);wall=S(-d,-.013,.0)**1.6;top=.828;y=np.maximum(y,y+(top-y)*wall);y=np.where(d<0,top+.0006*np.sin(X*900)*np.sin(Z*800),y);out=d<-.0085;y=np.where(out,.5,y);return X,Z,y,r
X,Z,Y,Rr=mk();n,m=X.shape;V=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1);i=np.arange(n*m).reshape(n,m);q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);rk=(Rr.ravel()[q].max(1)>.90)&(V[q][:,:,1].min(1)>.70) ;q=q[rk];F=np.concatenate([q[:,[0,2,1]],q[:,[0,3,2]]]);O._C['base']=[('base',trimesh.Trimesh(V,F,process=False))]
if __name__=='__main__':
    P_['bn']=hx('2a1a12 4a3424 6c5038 8e7050 ae9068 caae84 e0c8a0 f0dfc0 faf0dc ffffff ffffff')
    d=sprite([('base','.','bn','bone')],300,520,ext=.285,cen=(0,.79,-.004),yaw=180,pitch=70,aon=40,aol=.03,edge=.004)
    p=d['P'];r=np.hypot(p[...,0]/.0152,(p[...,2]+.0135)/.0200);d['hc']=d['pix']((0,.7525,-.0135));print(d['hc']);d.pop('pix');pickle.dump(d,open('/home/claude/px/vid/floorhole/a/base.pkl','wb'));a=d['im'].copy();a[~d['m']]=(8,14,22);cv2.imwrite('/home/claude/px/vid/floorhole/st1.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0))
