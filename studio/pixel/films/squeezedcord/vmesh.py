import sys;sys.path.insert(0,"/home/claude/px/mesh")
from organ import *
from skimage.measure import marching_cubes
def smin(a,b,k=.004):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def vert():
    n=np.array([90,110,150]);lo=np.array([-.052,-.034,-.078]);hi=np.array([.0005,.026,.024]);g=[np.linspace(lo[i],hi[i],n[i]) for i in range(3)];x,y,z=np.meshgrid(*g,indexing='ij')
    def cap(a,b,r1,r2):
        a=np.array(a);b=np.array(b);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    A,Bx,Hh=.0174,.0245,.0137;k=1-.10*np.clip(1-(y/Hh)**2,0,1);r=((np.abs(x)/(Bx*k))**2.3+(np.abs(z)/(A*k))**2.3)**(1/2.3);d=np.maximum((r-1)*A,np.abs(y)-Hh+.0011*np.clip(1-r*r,0,1))
    d=np.maximum(d,-(np.hypot(x,(z+.0255))-.0088));s=-1
    d=smin(d,cap((s*.0135,.005,-.012),(s*.0150,.004,-.026),.0052,.0050));d=smin(d,cap((s*.0150,.002,-.028),(s*.002,-.004,-.0385),.0062,.0050));d=smin(d,cap((s*.016,.004,-.024),(s*.044,.006,-.030),.0046,.0040))
    d=smin(d,cap((s*.0165,.004,-.028),(s*.0175,.020,-.0305),.0052,.0040));d=smin(d,cap((s*.012,-.006,-.033),(s*.0135,-.0215,-.0335),.0054,.0044))
    q=np.clip((-.0365-z)/.030,0,1);cb=-.003-.006*q;hs=.0068+.003*q-.0035*np.exp(-((q-.35)/.3)**2);sp=np.maximum(np.maximum(np.abs(y-cb)-hs,np.abs(x)-.0034-.0016*q),np.maximum(z+.0355,-.0655-z));d=smin(d,sp,.003)
    V,F,_,_=marching_cubes(np.pad(d,1,constant_values=.01),0.,spacing=tuple((hi-lo)/(n-1)));V=V+lo-(hi-lo)/(n-1);m=trimesh.Trimesh(V,F[:,::-1],process=False)
    if m.volume<0:m.invert()
    return m

pickle.dump(vert(),open('/home/claude/px/vid/squeezedcord/a/vert.pkl','wb'))
