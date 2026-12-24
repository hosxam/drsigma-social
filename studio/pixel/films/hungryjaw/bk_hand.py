"""hand cupped on the sore jaw (same camera as the bust); hand with a torn piece of flatbread, three bite states; loose bread; doctor's hand with a light"""
from bk_her import *
import trimesh
OLD=S1
def noise3(v,f,s=0):
    r=np.random.default_rng(s);o=0
    for i in range(7):k=r.normal(size=3)*f;o=o+np.sin(v@k+r.uniform(0,6.3))
    return o/7
def rgt(m,I,wr,u,d,sc,mir):
    h,f=place(m,I,wr,u,d,sc,mir);h.fix_normals();s=sleeve(m,I,0,off=.12,a0=-.32);q=trimesh.Trimesh(f(s.vertices),s.faces,process=False);q.fix_normals();return h,q,f
def cam(LY,k,**o):
    d=O.sprite(LY,w=300,h=520,aon=18,**{**{a:k[a] for a in('ext','cen','yaw','pitch')},**o});return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),view=d['view'])
def jawhand(kw,wr=(-.074,.596,.042),u=(.10,1.,-.12),d=(-.80,.02,.60)):
    C=({2:(4,16,9),3:(5,17,9),4:(7,17,9),5:(10,18,10),1:(4,10,12)},{2:5,3:1,4:-3,5:-8,1:-26});m,I=hand(*C);h,s,f=rgt(m,I,wr,u,d,.088,-1);O._C['jh']=[('jh',h)];O._C['js']=[('js',s)];return cam([('jh','.',OLD,'skin'),('js','.',PLM,'skin')],kw)
BRD=hx('4a240c 7a4418 a8682a cc9044 e4b468 f2d08e fae4b4 fef2d4 fffaec ffffff ffffff');CRB=hx('7a5428 a87c44 cca468 e6c892 f4e0b6 fcf0d4 fffaea ffffff ffffff ffffff ffffff')
def bread(b=0):
    """folded quarter of flatbread; b bites taken from the top corner. units ~ body metres, centre at origin"""
    n=150;g=np.linspace(-1,1,n);X,Y=np.meshgrid(g,g,indexing='ij');R=1.0;a=np.arctan2(Y+.82,X);r=np.hypot(X,Y+.82);
    ed=1.62+.035*np.sin(a*9)+.02*np.sin(a*23+1);ins=np.minimum(ed-r,np.minimum(r*np.sin(np.clip(a-.42,-1.5,1.5)),r*np.sin(np.clip(np.pi-.42-a,-1.5,1.5))));
    for i,(cx,cy) in enumerate(((-.16,.86),(.24,.80),(.02,.60))[:b]):
        th=np.arctan2(Y-cy,X-cx);ins=np.minimum(ins,np.hypot(X-cx,Y-cy)-(.27+.022*np.abs(np.sin(th*7))))
    ok=ins>0;t=.085*np.clip(ins/.10,0,1)**.5+.02*np.sin(X*9)*np.sin(Y*8+1)*np.clip(ins/.2,0,1);t=np.maximum(t,.012);sc=.047;bow=-.10*X**2
    V=np.concatenate([np.stack([X*sc,Y*sc,(bow+t)*sc],-1).reshape(-1,3),np.stack([X*sc,Y*sc,(bow-t)*sc],-1).reshape(-1,3)]);q=np.arange(n*n).reshape(n,n);c=np.stack([q[:-1,:-1],q[1:,:-1],q[1:,1:],q[:-1,1:]],-1);k=(ok[:-1,:-1]&ok[1:,:-1]&ok[1:,1:]&ok[:-1,1:]);c=c[k];F=np.concatenate([c[:,[0,1,2]],c[:,[0,2,3]]]);F=np.concatenate([F,F[:,::-1]+n*n])
    # side wall
    E=np.concatenate([F[:len(F)//2][:,[0,1]],F[:len(F)//2][:,[1,2]],F[:len(F)//2][:,[2,0]]]);S_=set(map(tuple,E));bd=[e for e in S_ if (e[1],e[0]) not in S_];W_=[]
    for a_,b_ in bd:W_+=[[b_,a_,a_+n*n],[b_,a_+n*n,b_+n*n]]
    top=trimesh.Trimesh(V,F,process=False);side=trimesh.Trimesh(V,np.array(W_),process=False);return top,side
def toast(d,i=0,o=1):
    """brown blisters painted on the crust"""
    import cv2
    pid=d['pid'];h,w=pid.shape;n=vn(np.stack([d['P'][...,0]*1.,d['P'][...,1],0*d['P'][...,0]],-1),70,5);k=(pid==i);b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    for th,f in((.55,.80),(1.05,.66)):q=k&(n+.5*(b-.5)>th);d['im'][q]=(d['im'][q]*np.array([f+.05,f-.03,f-.10])).astype(np.uint8)
KB_=dict(ext=.545*.5,cen=(.018,-.105,0),yaw=-8,pitch=6)
def breadhand(b,withhand=True):
    top,side=bread(b);T=lambda m:trimesh.Trimesh(m.vertices@nview(0,0,-8).T,m.faces,process=False);O._C['bt']=[('bt',T(top))];O._C['bs']=[('bs',T(side))];LY=[('bt','.',BRD,'skin'),('bs','.',CRB,'skin')]
    if withhand:
        C=({2:(34,34,16),3:(37,36,18),4:(42,40,20),5:(50,46,24),1:(26,22,30)},{2:3,3:0,4:-2,5:-5,1:-34});m,I=hand(*C);h,s,f=rgt(m,I,*WB,.084,WM);O._C['bh']=[('bh',h)];O._C['bv']=[('bv',s)];LY+=[('bh','.',OLD,'skin'),('bv','.',PLM,'skin')]
    d=O.sprite(LY,w=190,h=330,aon=18,**{**KB_,'ext':330/ (520/.545)});toast(d);return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8))
WM=1
WB=((.040,-.098,.026),(-.36,.92,.02),(.25,.30,.90))
if __name__=='__main__':
    w=sys.argv[1:]
    if 'jaw' in w:
        d=jawhand(KW);pickle.dump(d,open(A_+'jawhand.pkl','wb'));hd=pickle.load(open(A_+'her.pkl','rb'))[0];a=tst(hd,lambda a:age(a,hd['P'],hd['face']),o=.4,worry=1.);a[d['m']]=d['im'][d['m']];cv2.imwrite(T_+'jh.png',cv2.resize(a[:400],None,fx=2,fy=2,interpolation=0)[...,::-1])
    if 'bread' in w:
        o=[breadhand(b) for b in((0,1,2,3) if 'all' in w else (0,))]+[breadhand(2,False)];pickle.dump(o,open(A_+'bread.pkl','wb'));show(o,T_+'br.png',bg=(120,60,140),k=2)
