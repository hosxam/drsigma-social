"""gloved hands: one that works the pump spray, one that says stop"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/leakyroof/'
GL=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff')
WH=hx('30384a 4a5468 68748a 8894a8 a6b0c2 c0c8d6 d6dce6 e8ecf2 f6f8fa ffffff ffffff');RD=hx('30040c 580a16 841222 ae1c2e d03040 e84c54 f4706c fc9a8c ffc4b4 ffe6dc ffffff')
src=open('hand.py').read().split("if __na"+"me__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
def norm(m,I):
    """fingers up +y, palm to +z, thumb side along x; wrist at 0"""
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()}
def lathe(prof,n=28):
    V=[];F=[]
    for r,y in prof:V+=[(r*np.cos(a),y,r*np.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    for j in range(len(prof)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
def spray(curl,spr,press=0.,mir=1,yz=None,r=.17,top=None,LN=.95,sw=0):
    """hand + pump spray; bottle axis vertical, nozzle to -x, wrist to +x"""
    m,J=norm(*hand(curl,spr));t=J[2][3]
    if yz is None:yz=np.mean([J[f][k][1:] for f in(3,4,5) for k in(0,1,2,3)],0)
    A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[mir]])          # x->-Y, y->-X
    c=np.array([0,yz[0],yz[1]]);f=lambda p:(np.asarray(p)-c)@A.T;h=trimesh.Trimesh(f(m.vertices),m.faces if mir>0 else m.faces[:,::-1],process=False);T=f(t);h1=T[1]-.07 if top is None else top;h0=h1-LN;H_=LN;y=lambda q:h0+H_*q;k=r/.172
    dy=-.05*press;Q=lambda p:[(a*k,b) for a,b in p];body=lathe(Q([(0,y(0)),(.150,y(0)),(.172,y(.03)),(.172,y(.56)),(.150,y(.60)),(.112,y(.63)),(.112,y(.66)),(0,y(.66))]));lab=lathe(Q([(.176,y(.12)),(.179,y(.13)),(.179,y(.46)),(.176,y(.47))]));col=lathe(Q([(0,y(.64)),(.135,y(.64)),(.135,y(.74)),(.05,y(.74))]));cap=lathe(Q([(0,y(.78)+dy),(.128,y(.78)+dy),(.138,y(.80)+dy),(.138,y(.95)+dy),(.10,y(1.)+dy),(0,y(.985)+dy)]))
    q=lathe([(0,0),(.050,0),(.040,.38),(.026,.40),(0,.395)],16);v=q.vertices;noz=trimesh.Trimesh(np.stack([-.10-v[:,1],y(.88)+dy+v[:,0],v[:,2]],1),q.faces,process=False)
    for q in(body,lab,col,cap,noz):q.fix_normals()
    return h,body,lab,col,cap,noz,np.array([-.50,y(.88)+dy,0]),T

C1={2:(48,58,34),3:(58,62,36),4:(62,64,38),5:(66,66,40),1:(20,28,30)};S1={2:7,3:1,4:-3,5:-7,1:-24}
m,J=norm(*hand(C1,S1));yz=np.mean([J[f][k][1:] for f in(3,4,5) for k in(0,1,2,3)],0);mir=-1
A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[mir]]);c=np.array([0,yz[0],yz[1]]);f=lambda p:(np.asarray(p)-c)@A.T
O._C['g']=[('g',trimesh.Trimesh(f(m.vertices),m.faces[:,::-1],process=False))]
r=.215;y0,y1=-.42,.62
q=lathe([(0,y0),(r*.95,y0),(r,y0+.03),(r,y1),(r*.9,y1),(r*.9,y0+.05),(0,y0+.05)],40);q.fix_normals();O._C['tb']=[('tb',q)]
q=lathe([(r+.004,y1-.16),(r+.02,y1-.15),(r+.02,y1-.02),(r+.004,y1),(r*.9,y1)],40);q.fix_normals();O._C['rim']=[('rim',q)]
R=[];o={}
for nm,LY in(('pot',[('g','.',GL,'skin'),('tb','.',WH,'cartilage'),('rim','.',WH,'cartilage')]),('fist',[('g','.',GL,'skin')])):
    d=sprite(LY,w=300,h=230,ext=1.95,cen=(.55,.05,0),yaw=38,pitch=16,aon=20,aol=.3,edge=.004);px=d['pix'];o[nm]=dict(im=d['im'],m=d['m'],pid=d['pid'],pts=[tuple(float(v) for v in px(p)) for p in((0,y1,0),(0,y0,0),(-r,0,0),(r,0,0))]);print(nm,o[nm]['pts']);a=d['im'].copy();a[~d['m']]=(200,180,150);R.append(a)
pickle.dump(o,open(HERE+'a/hands.pkl','wb'));cv2.imwrite(HERE+'t/hd.png',cv2.resize(np.concatenate(R,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
