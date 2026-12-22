"""gloved hands: one that works the pump spray, one that says stop"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/rvspray/'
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
def reg(o):
    for k,m in zip(('g','sb','sl','sc','sp','sn'),o[:6]):O._C[k]=[(k,m)]
LAY=[('g','.',GL,'skin'),('sb','.',RD,'cartilage'),('sl','.',WH,'x'),('sc','.',WH,'cartilage'),('sp','.',WH,'cartilage'),('sn','.',WH,'cartilage')]
if __name__=='__main__':
    R=[];o_={};K=dict(w=300,h=300,ext=2.5,cen=(.55,.02,0),yaw=40,pitch=8,aon=20,aol=.3,edge=.004)
    for nm,pr in(('up',0),('down',1.)):
        C1={2:(2+7*pr,56+4*pr,30),3:(66,72,40),4:(70,74,40),5:(74,76,40),1:(24,30,34)};S1={2:19-2*pr,3:1,4:-3,5:-7,1:-30}
        o=spray(C1,S1,mir=-1,press=pr,top=.25);reg(o);d=sprite(LAY,**K);px=d['pix'](o[6]);o_[nm]=dict(im=d['im'],m=d['m'],noz=(float(px[0]),float(px[1])));print(px)
        a=d['im'].copy();a[~d['m']]=(40,30,60);R.append(a)
    O._C['bot']=[('bot',trimesh.util.concatenate([]))] if 0 else O._C['sb']
    d=sprite(LAY[1:],w=200,h=300,ext=1.4,cen=(0,-.1,0),yaw=25,pitch=10,aon=20,aol=.3,edge=.004);o_['bottle']=dict(im=d['im'],m=d['m']);a=d['im'].copy();a[~d['m']]=(40,30,60);R.append(a)
    m,J=norm(*hand({2:(2,6,4),3:(2,6,4),4:(3,7,5),5:(4,8,6),1:(-4,4,6)},{2:9,3:2,4:-5,5:-13,1:8}));O._C['g']=[('g',m)]
    d=sprite(LAY[:1],w=240,h=400,ext=3.4,cen=(0,.1,0),yaw=-22,pitch=0,aon=20,aol=.3,edge=.004);o_['stop']=dict(im=d['im'],m=d['m']);a=d['im'].copy();a[~d['m']]=(40,30,60);R.append(a[:300])
    pickle.dump(o_,open(HERE+'a/hands.pkl','wb'));cv2.imwrite('/tmp/rv/hd.png',np.concatenate(R,1)[...,::-1])
