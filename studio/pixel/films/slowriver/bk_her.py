"""her: coral scarf, cobalt dress, a clear cup on her open hand"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowriver')
import geope
from geope import *
from facepe import paint
import time,pickle,trimesh;t0=time.time();HERE='/home/claude/px/vid/slowriver/';A_=HERE+'a/'
SK=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff')
HJC=hx('3a0a10 5e141a 86241f ae3a2c cc5440 e27256 f09274 f8b496 fdd2ba ffeadc ffffff')
UN=hx('2a0810 4a121a 6c2024 8c3430 aa4c42 c26a5a d68a78 e6aa9a f2cabe fae4dc ffffff')
DR=hx('060c2c 0c184c 142a72 1f409a 3058bc 4a76d4 6c96e4 96b6ee c0d4f6 e0eafc ffffff')
def shp(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.05*w)-.006
    return v
KW=dict(yaw=8,pitch=2,ext=.60,cen=(.012,.610,0))
def bust(aon=14,**k):
    geope.TUc=UN;d=fix(sprite([('skinf','.',SK,'skin'),('hijab','.',HJC,'x'),('tun','.',DR,'cloth')],300,520,aon=aon,deform=lambda v,n:shp(hijab(v,n),n),**{**KW,**k}));P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.95-.006
    return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32),view=d['view'])
def _tun():
    m=[x for _,x in load(D+'tunic.glb')][0];m=trimesh.Trimesh(drape(np.asarray(m.vertices,float)),m.faces,process=True);k=np.abs(m.vertices[:,0])<.30;v0=m.vertices.copy();trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=24);v=m.vertices.copy();y=v[:,1:2]
    v[:,2]+=.0032*np.sin(v[:,0]*85+2.2*np.sin(v[:,1]*13))*np.clip((.60-v[:,1])*5,0,1)*(v[:,2]>-.02);return trimesh.Trimesh(v,m.faces,process=False)
O._C['tun']=[('tunic',_tun())]
def lathe(pr,n=48):
    th=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([np.stack([r*np.cos(th),0*th+y,r*np.sin(th)],1) for r,y in pr]);F=[]
    for i in range(len(pr)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[[a,a+n,b],[b,a+n,b+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
CC=np.array([.012,.4540,.185]);CH=.108;RB,RT=.036,.043
def hand1(kw,wr=(.137,.430,.150),u=(-1.,.03,.22),d=(.0,-1.,.08),aon=16):
    C=({2:(12,14,8),3:(12,16,8),4:(14,18,8),5:(18,20,10),1:(-6,6,10)},{2:4,3:0,4:-4,5:-8,1:-16});m,I=hand(*C)
    h,f=place(m,I,wr,u,d,.096,HM);h.fix_normals();s=sleeve(m,I,0,off=.12,a0=-.17);q=trimesh.Trimesh(f(s.vertices),s.faces,process=False);q.fix_normals();O._C['hh']=[('hh',h)];O._C['hs']=[('hs',q)]
    c=lathe([(.0001,0),(RB,0),(RT,CH),(.0001,CH)]);c.vertices=c.vertices+CC;O._C['cup']=[('cup',c)];k=dict(w=300,h=520,aon=aon,**kw)
    a=O.sprite([('hh','.',SK,'skin'),('hs','.',DR,'skin'),('cup','.',DR,'skin')],**k);b=O.sprite([('hh','.',SK,'skin'),('hs','.',DR,'skin')],**k)
    return dict(im=b['im'],m=b['m'],cup=a['pid']==2,front=(a['pid']!=2)&a['m'],pix=[tuple(float(x) for x in np.ravel(p)) for p in(b['pix'](CC),b['pix'](CC+[0,CH,0]))],s=b['view']['s'])
HM=1
if __name__=='__main__':
    q='q' in sys.argv;an=5 if q else 16;f=A_+'her.pkl'
    o=pickle.load(open(f,'rb')) if os.path.exists(f) and 'h' in sys.argv else dict(bust=bust(an))
    if 'near' in sys.argv or not q:o['near']=bust(an,ext=.40,cen=(-.004,.685,0),yaw=5)
    o['hand']=hand1(KW,aon=an);pickle.dump(o,open(f,'wb'));print(time.time()-t0,o['hand']['pix'],o['hand']['s'])
    b=o['bust'];a=paint(b['im'],b['P'],b['face'],.92,0,(0,0),1,0,1.,0,.2);a[~b['m']]=(240,200,120);h=o['hand'];a[h['m']]=h['im'][h['m']];z=a.copy();z[h['cup']]=(255,230,120)
    L=[a,z]
    if 'near' in o:b=o['near'];n=paint(b['im'],b['P'],b['face'],.92,0,(0,0),1,0,1.,0,.2);n[~b['m']]=(240,200,120);L.append(n)
    cv2.imwrite(HERE+'t/her.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
