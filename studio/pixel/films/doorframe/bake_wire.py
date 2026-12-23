from anat import *
import skullbase,time
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
t0=time.time();log=lambda *a:print(*a,round(time.time()-t0,1),flush=True)
P_['bn']=hx('120c1c 211a2c 33293f 483a52 604e68 7a6680 978298 b3a0ac cebfc2 e8ded8 ffffff')
P_['bn2']=hx('241a14 45342a 685040 8c6e56 ac8c6e c8aa88 dec6a4 efdec0 faf0dc ffffff ffffff')
P_['pit']=hx('2c0a14 561426 82243a a83a4c c85a60 de7e78 ee a49a'.replace('ee a4','eea4')+' f8c6b8 fee4d8 ffffff ffffff')
P_['tum']=hx('240620 44103a 6c1c4c 942c56 b8445c d46664 e68c78 f2b296 fad6bc fff0e0 ffffff')
def poly_d(X,P,r):
    k=cKDTree(P);d,i=k.query(X);return d-r[i]
def field(g=0.,lift=None):
    """wires as one smooth body; lift(x,z)->metres"""
    st=.00036;x=np.arange(-.037,.0371,st);y=np.arange(.803,.834,st);z=np.arange(-.006,.0765,st);X=np.stack(np.meshgrid(x,y,z,indexing='ij'),-1).reshape(-1,3);d=np.full(len(X),9.)
    for P,rr in((NER,([0,.1,.8,1],[.0016,.0023,.0026,.0028])),(TRA,([0,.2,1],[.0028,.0024,.0019]))):
        for f in(np.array,mir):
            C=cr(f(P),500);r=np.interp(np.linspace(0,1,500),*rr);d=np.minimum(d,poly_d(X,C,r))
    ch=[m for n,m in O._load('brain') if 'chiasm' in n][0];q=trimesh.Trimesh(sh(np.asarray(ch.vertices)),ch.faces,process=False);k=np.flatnonzero((np.abs(X[:,0])<.0082)&(X[:,1]>.8100)&(X[:,1]<.8195)&(X[:,2]>.0205)&(X[:,2]<.0345));ins=q.contains(X[k]);dd,_=cKDTree(q.sample(9000)).query(X[k]);d2=np.where(ins,-dd,dd)
    # flat plate where the two sides cross
    s=X[k];pl=np.sqrt((s[:,0]/.0062)**2+((s[:,2]-.0278)/.0050)**2+((s[:,1]-.8155)/.0026)**2)-1;d2=np.minimum(d2,pl*.0026);h=.0012;a=d[k];w=np.clip(.5+.5*(a-d2)/h,0,1);d[k]=a*(1-w)+d2*w-h*w*(1-w)
    F=gaussian_filter(d.reshape(len(x),len(y),len(z)).clip(-.004,.004),1.0);v,f,_,_=marching_cubes(F,0.);return trimesh.Trimesh(v*st+np.array([x[0],y[0],z[0]]),f[:,::-1],process=False)
def wir():
    f=D+'a/wir.pkl'
    if not os.path.exists(f):m=field();pickle.dump((m.vertices,m.faces),open(f,'wb'))
    v,fc=pickle.load(open(f,'rb'));m=trimesh.Trimesh(v,fc,process=False)
    if m.volume<0:m.invert()
    return m
O._C['wir']=[('wir',wir())];log('wires',len(O._C['wir'][0][1].faces))
O._C['ec']=eyecut()
EC=[('ec',r,p,'smooth')+x for x in((),(fl,)) for r,p in(('sclera|conj','scl'),('choroid','chor'),('retina','ret'),('cornea|corneo','cor'),('lens','cart'),('iris','iris'))]
EW=[('eye',r,p,'smooth')+x for x in((),(fl,)) for r,p in(('sclera_L$|conjunctiva_L','scl'),('corneo','scl'),('iris','iris'),('pupil',hx('04040a 06060c 08080e 0a0a12 0c0c14 101018 14141e 1a1a24 22222e 60607a ffffff')))]
def liftf(h):
    """how far the crossing is pushed up"""
    return lambda x,z:h*np.exp(-(np.abs(x)/.0105)**2.6-(np.abs(z-.0275)/.0115)**2.4)
def lifted(h):
    m=O._load('wir')[0][1];v=np.asarray(m.vertices).copy();v[:,1]+=liftf(h)(v[:,0],v[:,2]);v[:,1]-=.0008*h/.006*np.exp(-(v[:,0]/.004)**2-((v[:,2]-.0275)/.004)**2)*0;return trimesh.Trimesh(v,m.faces,process=False)
def gsdf(X,Y,Z,g):
    """tumour: grows from the top of the pea, smooth, up through the roof of the saddle"""
    e=lambda c,r:(np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2)-1)*min(r)
    k=S(g,0,1);h=.0022
    def sm(d,b):w=np.clip(.5+.5*(d-b)/h,0,1);return d*(1-w)+b*w-h*w*(1-w)
    d=e((0,.8062,.0265),(.0052+.0018*k,.0026+.0008*k,.0040+.0008*k));d=sm(d,e((.0003,.8062+.0076*k,.0268+.0006*k),(.0040+.0061*k,.0024+.0058*k,.0036+.0052*k)))
    for c,r in(((-.0052*k,.8066+.0099*k,.0270+.0030*k),(.0042*k+.001,.0036*k+.001,.0042*k+.001)),((.0050*k,.8066+.0084*k,.0262-.0024*k),(.0044*k+.001,.0038*k+.001,.0040*k+.001))):d=sm(d,e(c,r))
    return d
def pea(X,Y,Z,g=0.):return (np.sqrt((X/.0066)**2+((Y-.8043+.0006*g)/(.0038-.0009*g))**2+((Z-.0258)/.0054)**2)-1)*.0038
def mc(f):
    st=.0004;x=np.arange(-.016,.0161,st);y=np.arange(.795,.832,st);z=np.arange(.010,.0445,st);X,Y,Z=np.meshgrid(x,y,z,indexing='ij');v,fc,_,_=marching_cubes(gaussian_filter(f(X,Y,Z).clip(-.004,.004),1.),0.);m=trimesh.Trimesh(v*st+np.array([x[0],y[0],z[0]]),fc[:,::-1],process=False)
    if m.volume<0:m.invert()
    return m
def gland(g):return mc(lambda X,Y,Z:pea(X,Y,Z,g))
def tumour(g):return mc(lambda X,Y,Z:gsdf(X,Y,Z,g))
def saddle():
    """the middle of the skull floor only: the bony saddle and the ledge in front"""
    m=O._load('base')[0][1];c=m.triangles_center;r=np.sqrt((c[:,0]/.031)**2+((c[:,2]-.0245)/.0255)**2);return trimesh.Trimesh(m.vertices,m.faces[(r<1)&(c[:,1]>.7985)],process=False)
def LIFT(g):return .0078*S(g,.18,1.)
def sv(n,d):d={k:v for k,v in d.items() if k not in('pix','P')};pickle.dump(d,open(D+'a/'+n+'.pkl','wb'));log(n)
def slim(d):return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=d['view'])
TOP=dict(w=300,h=520,ext=520/2700,cen=(0,.812,.030),yaw=180,pitch=90)
CLO=dict(w=300,h=520,ext=520/6600,cen=(0,.812,.0285),yaw=180,pitch=90)
OBL=dict(w=300,h=520,ext=520/4700,cen=(.006,.8110,.034),yaw=24,pitch=24)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'top' in A:
        o={}
        for n,V in(('top',TOP),('clo',CLO)):
            O._C['gl']=[('gl',gland(0))];o[n+'_base']=slim(sprite([('base','.','bn','bone')],aon=30,aol=.02,edge=.004,**V));o[n+'_gl']=slim(sprite([('gl','.','pit','wet')],aon=12,edge=.0045,**V));o[n+'_wir']=slim(sprite([('wir','.','nrv','smooth')],aon=16,aol=.01,edge=.0045,**V));o[n+'_eye']=slim(sprite(EC,aon=14,aol=.02,edge=.0016,**V))
        sv('top',o);show([o[k] for k in o],D+'t.png',k=1)
    if 'obl' in A:
        L=[];O._C['sad']=[('sad',saddle())]
        for g in np.linspace(0,1,13) if 'one' not in A else (0,.5,1):
            O._C['gl']=[('gl',gland(g))];O._C['wl']=[('wl',lifted(LIFT(g)))];T_=[]
            if g>.02:O._C['tm']=[('tm',tumour(g))];T_=[('tm','.','tum','wet')]
            d=sprite([('sad','.','bn2','bone'),('gl','.','pit','wet'),('wl','.','nrv','smooth')]+T_+EW,aon=16,aol=.02,edge=.003,**OBL);d=slim(d);d['g']=float(g);L.append(d);log(g)
        sv('obl',dict(F=L)) if 'one' not in A else None;show(L[::max(1,len(L)//3)],D+'t2.png',k=2)
