"""a bare hand round a stopwatch, thumb on the button"""
import sys;import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/icecreamhip/'
src=open('/home/claude/px/mesh/hand.py').read().split("if __na"+"me__")[0]
TAN=(P_['skin'].astype(float)*.52+P_['skindark']*.48).astype(np.uint8)
STEEL=hx('1a2030 343e54 566278 7a889c 9caabc bccad6 d6e0e8 eaf0f4 f8fbfd ffffff ffffff')
BLK=hx('08090e 10121a 1a1d28 262a38 363c4c 4c5464 687284 8c98a8 b4bfcb dce4ea ffffff')
REDP=hx('30040c 580a16 841222 ae1c2e d03040 e84c54 f4706c fc9a8c ffc4b4 ffe6dc ffffff')
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
def norm(m,I):
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()}
def lathe(prof,n=64,ax='z'):
    V=[];F=[]
    for r,y in prof:V+=[((r*np.cos(a),r*np.sin(a),y) if ax=='z' else (r*np.cos(a),y,r*np.sin(a))) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    for j in range(len(prof)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
def build(pr,R=.64,cx=-.80,cy=-.36,cz=.50,mir=-1,C=None,S=None,off=(0,0,0)):
    C=C or {2:(10,40,34),3:(12,42,34),4:(12,42,36),5:(12,40,36),1:(2+7*pr,8+10*pr,16+18*pr)};S=S or {2:6,3:2,4:-3,5:-8,1:6}
    m,J=norm(*hand(C,S));A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[mir]]);f=lambda p:np.asarray(p)@A.T+np.array(off)
    h=trimesh.Trimesh(f(m.vertices),m.faces if mir>0 else m.faces[:,::-1],process=False);J={k:[f(p) for p in q] for k,q in J.items()}
    T=lambda q,x,y,z:trimesh.Trimesh(q.vertices+np.array([x,y,z]),q.faces,process=False)
    case=T(lathe([(0,-.16),(R*.9,-.16),(R,-.10),(R,.06),(R*.985,.10),(R*.93,.13),(R*.88,.12),(R*.86,.07)]),cx,cy,cz);dial=T(lathe([(0,.07),(R*.87,.07)]),cx,cy,cz)
    dy=-.05*pr;stem=T(lathe([(0,0),(.085,0),(.085,.10),(.06,.10),(.06,.22)],24,'y'),cx,cy+R-.02,cz);btn=T(lathe([(0,.16+dy),(.12,.16+dy),(.13,.18+dy),(.13,.27+dy),(.10,.30+dy),(0,.30+dy)],24,'y'),cx,cy+R-.02,cz)
    return h,case,dial,stem,btn,(cx,cy,cz),J
LAY=[('hw','.',TAN,'skin'),('sc','.',STEEL,'cartilage'),('sd','.',STEEL,'x'),('ss','.',STEEL,'cartilage'),('sb','.',REDP,'cartilage')]
def reg(o):
    for k,m in zip(('hw','sc','sd','ss','sb'),o[:5]):O._C[k]=[(k,m)]
K=dict(w=300,h=520,ext=3.47,cen=(-.62,-.22,0),yaw=0,pitch=0,aon=20,aol=.3,edge=.004)
if __name__=='__main__':
    o=[]
    for y,p in((0,0),(0,1),(50,1)):
        q=build(p);reg(q);print({k:np.round(v[3],2).tolist() for k,v in q[6].items()},np.round(q[6][3][0],2),np.round(q[6][1][0],2));o.append(sprite(LAY,**dict(K,yaw=y)))
    show(o,HERE+'t2.png')
def bakeg():
    o=[]
    for i in range(6):
        p=i/5;a=min(1,p/.75);b=max(0,(p-.75)/.25)
        q=build(b,C={2:(14,46,38),3:(12,42,34),4:(12,42,36),5:(12,40,36),1:(4,-6-4*a,-8-12*a)},S={2:2,3:0,4:-3,5:-8,1:26-20*a-3*b});reg(q);d=sprite(LAY,**K);c=d['pix'](np.array(q[5])+[0,0,.07])
        nm=np.array(d['names']+['']);o.append(dict(im=d['im'],m=d['m'],dial=nm[d['pid']]=='sd',c=(float(c[0]),float(c[1])),r=.64*.86*d['view']['s']));print(o[-1]['c'],o[-1]['r'])
    pickle.dump(o,open(HERE+'a/grip.pkl','wb'));return o
