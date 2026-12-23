"""woman's portrait, cream tubes (full to flat), her hand round a tube, gloved hand with a punch"""
import sys;sys.path.insert(0,'/home/claude/px/vid/ductclimbers')
import time;t0=time.time()
HD='/home/claude/px/vid/ductclimbers/'
w_=sys.argv[1:]
from grip import *
import geope;from geope import hijab,drape,fix
import hands as HN
from hands import sleeve
D=HD+'a/'
HJ=hx('04201a 08342a 0e4c3c 156650 208266 349e7e 58b898 86ceb2 b4e2cc daf2e6 ffffff');geope.TUc=hx('2c1a06 4a2e0a 6c4610 8e6018 b07c26 cc9a3c e2b85c f0d084 f8e4b0 fcf2d8 ffffff')
TU=hx('1c1430 2c2046 40305e 564478 705c92 8c78aa a896c0 c2b4d4 dad0e6 eee8f4 ffffff')
WHT=hx('2c3448 46526c 66748e 8896ac a8b4c6 c4ced8 dae2e8 eaeff2 f6f8f8 ffffff ffffff');ORG=hx('3c1006 621c0a 8c2e10 b4441a d65e2a ee7e44 fa9e68 fcbe92 fedabc fff0e0 ffffff');CAPP=hx('0a1a34 10284c 183a6a 24508a 3468aa 4e84c4 74a4d8 a0c4e8 cce0f4 eaf4fc ffffff')
GLV=hx('0c2440 14365c 1e4c7c 2c669c 4284ba 62a2d0 8abee0 b2d6ec d6eaf6 eef8fc ffffff')
def tube(s,n=72,m=60,L=2.0,seed=2):
    """axis y: cap end y=0, crimped tail y=L. s 0 full .. 1 squeezed flat"""
    r=np.random.default_rng(seed);V=[];ys=np.linspace(0,L,m);th=np.linspace(0,2*np.pi,n,endpoint=False);ph=r.uniform(0,6,6)
    for y in ys:
        u=y/L;wx=.34+.10*u+.05*s*np.sin(np.pi*min(1,u*1.2));tz=.33*(1-u**1.6)+.012;tz=tz*(1-s*(.88*min(1,u*5)))
        cr=s*(.030*np.sin(u*17+ph[0]+np.cos(th)*2.2)+.022*np.sin(u*31+ph[1]+np.cos(th)*4.))*min(1,u*6)*(1-u**6)
        be=s*.10*np.sin(u*5+ph[2]);z=np.sin(th)*tz+cr+be;x=np.cos(th)*wx+s*.03*np.sin(u*9+ph[3])
        V.append(np.stack([x,np.full(n,y),z],1))
    V=[V[0]*np.array([.0,1,.0])+[0,0,0]]+V+[V[-1]*np.array([1,1,.0])+[0,0,V[-1][:,2].mean()]];V=np.concatenate(V);F=[]
    for j in range(m+1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    F=np.array(F);c=(V[F].mean(1)[:,1])/L
    def part(k):q=trimesh.Trimesh(V,F[k],process=False);q.remove_unreferenced_vertices();return q
    b=trimesh.Trimesh(V,F,process=False);fl=b.volume<0;F=F[:,::-1] if fl else F
    body=part((c<.12)|((c>.30)&(c<.72))|(c>.78));band=part((c>=.12)&(c<=.30));b2=part((c>=.72)&(c<=.78))
    sh=lathe([(0,-.16),(.12,-.16),(.12,-.10),(.33,.0),(.34,.02)],40,'y');cap=lathe([(0,-.60),(.17,-.60),(.20,-.57),(.23,-.16),(.20,-.12),(0,-.12)],40,'y')
    v=cap.vertices.copy();a=np.arctan2(v[:,2],v[:,0]);k=(v[:,1]>-.58)&(v[:,1]<-.14);v[k,0]*=1+.05*np.sign(np.sin(a[k]*20));v[k,2]*=1+.05*np.sign(np.sin(a[k]*20));cap=trimesh.Trimesh(v,cap.faces,process=False)
    return dict(tb=body,tn=band,tm=b2,ts=sh,tc=cap)
TL=[('tb','.',WHT,'cartilage'),('tn','.',ORG,'cartilage'),('tm','.',ORG,'cartilage'),('ts','.',WHT,'cartilage'),('tc','.',CAPP,'cartilage')]
def reg(P,f=lambda v:v):
    for k,m in P.items():
        q=trimesh.Trimesh(f(np.asarray(m.vertices)),m.faces,process=False);q.fix_normals() if k!='x' else None;O._C[k]=[(k,q)]
def pk(d):n=np.array(d['names']+['']);return dict(im=d['im'],m=d['m'],id=n[d['pid']],view=d['view'])
def dump(n,o):pickle.dump(o,open(D+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
if 'tube' in w_:
    o=[]
    for i in range(9):
        reg(tube(i/8));o.append(sprite(TL,w=300,h=130,ext=1.30,cen=(0,.72,0),yaw=0,pitch=0,roll=90,aon=14,aol=.3,edge=.004) if False else sprite(TL,w=130,h=300,ext=2.95,cen=(0,.72,0),yaw=18,pitch=0,roll=0,aon=14,aol=.3,edge=.004))
    dump('tube',[pk(d) for d in o]);show([o[0],o[3],o[6],o[8]],HD+'t/tube.png',bg=(150,90,70),k=2)
if 'hold' in w_:
    HN.SLV[:]=TU[:len(HN.SLV)] if len(TU)>=len(HN.SLV) else HN.SLV
    o={}
    for nm,s in(('full',0.),('half',.55),('flat',1.)):
        C={2:(12,50,40),3:(12,52,42),4:(12,52,44),5:(14,50,40),1:(0,20,24)};S={2:4,3:1,4:-3,5:-8,1:8};ang=-22
        m,J=norm(*hand(C,S));sl=sleeve(m,-.55);A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[-1]]);a=np.radians(ang);Rz=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);f=lambda p:(np.asarray(p)@A.T)@Rz.T
        h=trimesh.Trimesh(f(m.vertices),m.faces[:,::-1],process=False);q=trimesh.Trimesh(f(sl.vertices),sl.faces[:,::-1],process=False);q.fix_normals();O._C['hw']=[('hw',h)];O._C['sl']=[('sl',q)]
        T=tube(s);reg(T,lambda v:v*np.array([.95,.92,.62])*np.array([1,-1,1])+np.array([-.60,1.10,.36]))
        d=sprite([('hw','.',TAN,'skin'),('sl','.',TU,'bone')]+TL,w=300,h=520,ext=3.3,cen=(-.30,.10,0),yaw=0,pitch=0,aon=16,aol=.3,edge=.004);o[nm]=pk(d);show([d],HD+'t/hold_%s.png'%nm,bg=(150,90,70),k=1)
    d=sprite([('hw','.',TAN,'skin'),('sl','.',TU,'bone')],w=300,h=520,ext=3.3,cen=(-.30,.10,0),yaw=0,pitch=0,aon=16,aol=.3,edge=.004);o['empty']=pk(d);show([d],HD+'t/hold_e.png',bg=(150,90,70),k=1)
    dump('hold',o)
if 'her' in w_:
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n),w=300,h=520,ext=.40,cen=(-.004,.690,0),yaw=8,pitch=0,aon=16))
    dump('her',dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),view=d['view']));show([d],HD+'t/her.png',k=1)
if 'punch' in w_:
    PC={2:(40,44,24),3:(46,52,28),4:(56,62,34),5:(60,64,34),1:(11,-5,8)};PS={2:1,3:-2,4:-3,5:-6,1:-40};mir=-1
    m,J=norm(*hand(PC,PS));sl=sleeve(m,-.55);M=np.array([mir,1,1.]);O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*M,m.faces[:,::-1],process=False))];O._C['sl']=[('sl',trimesh.Trimesh(sl.vertices*M,sl.faces[:,::-1],process=False))]
    c=(J[1][3]+J[2][3]+J[3][3])/3+np.array((-.03,.03,0));dr=(J[2][0]+np.array((-.10,0,.12)))-c;dr/=np.linalg.norm(dr);w=np.cross(dr,[0,1,.3]);w/=np.linalg.norm(w);B=np.stack([w,np.cross(dr,w),dr])
    def fx(q):q=trimesh.Trimesh((np.asarray(q.vertices)@B+c)*M,q.faces,process=False);q.fix_normals();return q
    T=.55;O._C['pb']=[('pb',fx(lathe([(.045,-T),(.055,-T),(.055,-T+.18),(.075,-T+.22),(.075,-T+.26)],28)))];O._C['pc']=[('pc',fx(lathe([(.075,-T+.24),(.095,-T+.28),(.070,-T+.40),(.070,.55),(.085,.62),(.085,.80),(0,.80)],28)))]
    d=sprite([('hw','.',GLV,'skin'),('sl','.',WHT,'bone'),('pb','.',STEEL,'cartilage'),('pc','.',ORG,'cartilage')],w=420,h=440,ext=3.4,cen=(.55,.12,0),yaw=240,pitch=30,roll=60,aon=16,aol=.3,edge=.004);tp=d['pix']((c+dr*(-T))*M);o=pk(d);o['tip']=(float(tp[0]),float(tp[1]));print(o['tip']);dump('punch',o);show([d],HD+'t/punch.png',bg=(60,90,90),k=1)
