from bake2 import *
from bake import *
TH=((-10,40,40),-35)
def tools():
    c=(-.35,1.15,.3);o={}
    for k,n,nd in(('hold','hold',True),('scal','scal',True)):
        d=tool(n,180,155,cen=c,ext=4.6,w=380,h=520,th=TH,aon=20,needle=nd);o[k]=KEEP(d,tip=d['tip'],nt=d['nt'],nh=d['nh'])
    for nm in('holder','needle'):
        a,n=holder();reg('q',a);reg('qn',n);L=[('q','.',STL,'cartilage'),('qn','.',STL,'cartilage')] if nm=='holder' else [('qn','.',STL,'cartilage')]
        d=sprite(L,w=140,h=330,ext=3.4 if nm=='holder' else 1.9,cen=(0,-1.1,0) if nm=='holder' else (0,.18,0),yaw=0,pitch=0,aon=20,aol=.3,edge=.004);o[nm]=KEEP(d)
    dump('tool',o);show([o['hold'],o['scal'],o['holder'],o['needle']],ME+'t.png',k=1)
def sleeve(m,y0,y1,g=.10,seed=3):
    """rolled shirt sleeve round the forearm: loft of its own cross sections"""
    v=np.asarray(m.vertices);R=[];n=64;ys=np.linspace(y0,y1,40);r=np.random.default_rng(seed)
    for i,y in enumerate(ys):
        q=v[np.abs(v[:,1]-max(y,-2.0))<.05];x0,x1,z0,z1=q[:,0].min(),q[:,0].max(),q[:,2].min(),q[:,2].max();u=i/39;th=np.linspace(0,2*np.pi,n,endpoint=False)
        k=g+(.07*np.exp(-((u-.10)/.10)**2)+.045*np.exp(-((u-.30)/.05)**2))+.10*u+.018*np.sin(y*22+3*np.sin(th*2))+.012*np.sin(th*5+y*9);k=np.where(i==0,.01,k)
        R.append(np.stack([(x0+x1)/2+((x1-x0)/2+k)*np.cos(th),np.full(n,y)+.03*np.sin(th*3),(z0+z1)/2+((z1-z0)/2+k)*np.sin(th)],1))
    V=np.concatenate(R);F=[]
    for j in range(39):
        for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[(p,q,p+n),(q,q+n,p+n)]
    s=T_(V,np.array(F),process=False);s.fix_normals();return s
SHT=hx('0e120c 1c2416 2e3a22 445430 5c6e40 788a56 96a672 b4c094 d0d8b8 e8ecd8 fafcf2')
def arm():
    m,J=norm(*hand(*RELAX));reg('h',m);s=sleeve(m,-1.78,-2.6);reg('sl',s);o={}
    for k,e,c,w,h in(('arm',3.7,(-.02,-.62,0),300,560),):
        d=sprite([('h','.',SKN,'skin'),('sl','.',SHT,'smooth')],w=w,h=h,ext=e,cen=c,yaw=180,pitch=0,roll=-14,aon=24,aol=.3,edge=.004)
        px=lambda q:tuple(float(a) for a in d['pix'](np.array(q)));P=d['P'];im=d['im'];sl=d['pid']==1
        c0=np.array([(np.asarray(s.vertices)[:,0].min()+np.asarray(s.vertices)[:,0].max())/2,0,0]);st=np.sin(np.arctan2(P[...,0]-.05,-(P[...,2]-.1))*16);q=sl&False;im[q]=(im[q]*.55+np.array([246,226,180])*.45).astype(np.uint8);q=sl&False;im[q]=(im[q]*.75).astype(np.uint8)
        o[k]=KEEP(d,c=px((.02,-.98,-.2)),up=px((-.0,-.5,-.2)),lum=(im@np.array([.3,.59,.11])).astype(np.uint8))
    dump('arm',o);show(list(o.values()),ME+'t.png',k=1.5)
def pinch():
    m,J=norm(*hand({2:(26,36,16),3:(34,40,20),4:(50,54,30),5:(58,58,32),1:(30,40,14)},{2:0,3:0,4:-2,5:-5,1:6}));reg('h',m);d=sprite([('h','.',GLV,'skin')],w=300,h=420,ext=3.9,cen=(-.1,.1,.2),yaw=120,pitch=10,roll=140,aon=20,aol=.3,edge=.004);t=d['pix'](np.array(J[2][3]));dump('pinch',KEEP(d,tip=tuple(map(float,t))));show([d],ME+'t.png',k=1)
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
