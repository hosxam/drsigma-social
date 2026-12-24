"""her right hand round a phone (seen by her), forearm from the lower right; doctor's hand with a pen"""
from grip import *
import grip,hands as HN
from hands import sleeve
HN.SLV[:]=0
def box(w,h,d,r=.10,n=8):
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for a in np.linspace(a0,a0+90,n):P.append((cx+r*np.cos(np.radians(a)),cy+r*np.sin(np.radians(a))))
    P=np.array(P);N=len(P);V=[];b=.025
    rings=[(0,-d/2),(1-b*2.2,-d/2),(1,-d/2+b),(1,d/2-b),(1-b*2.2,d/2),(0,d/2)]
    for s,z in rings:V+=[(x*s,y*(1-(1-s)*w/h if s>0 else 0),z) for x,y in P]
    F=[]
    for j in range(len(rings)-1):
        for i in range(N):a,c=j*N+i,j*N+(i+1)%N;F+=[(a,c,a+N),(c,c+N,a+N)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
def rotz(a):a=np.radians(a);return np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
TC=hx('2c0a10 4e1418 78221e a2382a c45238 dc7250 ee9672 f8b898 fdd6be fff0e4 ffffff')
WC=hx('2a3444 465468 66768a 8898aa a6b4c2 c0ccd6 d6dee6 e6ecf0 f4f7f9 ffffff ffffff')
def phone(C,S,ang,pos,**k):
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[-1]]);Rz=rotz(ang)
    f=lambda p:(np.asarray(p)@A.T)@Rz.T
    h=trimesh.Trimesh(f(m.vertices),m.faces[:,::-1],process=False);s=trimesh.Trimesh(f(sl.vertices),sl.faces[:,::-1],process=False);s.fix_normals()
    p=box(*k.get('sz',(.80,1.62,.09)));p=trimesh.Trimesh(p.vertices+np.array(pos),p.faces,process=False);J={a:[f(q) for q in v] for a,v in J.items()}
    O._C['hw']=[('hw',h)];O._C['sl']=[('sl',s)];O._C['ph']=[('ph',p)];return J
PK=dict(w=300,h=520,ext=3.0,cen=(-.45,-.20,0),yaw=0,pitch=0,aon=18,aol=.3,edge=.004)
LP=[('hw','.',TAN,'skin'),('sl','.',TC,'bone'),('ph','.',BLK,'cartilage')]
PK=dict(w=300,h=520,ext=2.75,cen=(-.42,-.02,0),yaw=0,pitch=0,aon=18,aol=.3,edge=.004)
def pen(C,S,mir,yaw,pitch,roll,off,dirn,**k):
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);M=np.array([mir,1,1.]);fl=(lambda F:F if mir>0 else F[:,::-1])
    O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*M,fl(m.faces),process=False))];O._C['sl']=[('sl',trimesh.Trimesh(sl.vertices*M,fl(sl.faces),process=False))]
    c=(J[1][3]+J[2][3]+J[3][3])/3+np.array(off);d=(J[2][0]+np.array(dirn))-c;d/=np.linalg.norm(d);w=np.cross(d,[0,1,.3]);w/=np.linalg.norm(w);B=np.stack([w,np.cross(d,w),d])
    f=lambda q:trimesh.Trimesh((np.asarray(q.vertices)@B+c)*M,q.faces,process=False)
    def fx(q):q=f(q);q.fix_normals();return q
    T=.50;O._C['pb']=[('pb',fx(lathe([(0,-T+.02),(.012,-T+.02),(.02,-T+.07),(.045,-T+.20)],20)))];O._C['pc']=[('pc',fx(lathe([(.045,-T+.20),(.058,-T+.24),(.060,.55),(.052,.95),(.045,1.0),(0,1.0)],20)))]
    dd=sprite([('hw','.',TAN,'skin'),('sl','.',WC,'bone'),('pb','.',STEEL,'cartilage'),('pc','.',REDP,'cartilage')],w=k.get('w',300),h=k.get('h',380),ext=k.get('ext',2.9),cen=k.get('cen',(0,.3,0)),yaw=yaw,pitch=pitch,roll=roll,aon=16,aol=.3,edge=.004)
    tip=dd['pix']((c+d*(-T+.02))*M);dd['tip']=(float(tip[0]),float(tip[1]));return dd
PC={2:(40,44,24),3:(46,52,28),4:(56,62,34),5:(60,64,34),1:(11,-5,8)};PS={2:1,3:-2,4:-3,5:-6,1:-40}
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[]
        for y,p,r in((180,20,60),(210,40,60),(180,60,60),(150,40,75),(240,30,60),(200,75,30)):
            o.append(pen(PC,PS,-1,y,p,r,(-.03,.03,0),(-.10,0,.12)));print(o[-1]['tip'])
        show(o,HERE+'t/ph.png',bg=(60,90,90),k=1)
    if 'final' in sys.argv:
        J=phone({2:(12,50,40),3:(12,52,42),4:(12,52,44),5:(14,50,40),1:(0,20,24)},{2:4,3:1,4:-3,5:-8,1:8},-22,(-.60,.18,.36));d=sprite(LP,**PK)
        x0,y0=d['pix'](np.array([-.60-.40,.18+.81,.40]));x1,y1=d['pix'](np.array([-.60+.40,.18-.81,.40]));o=dict(ph=dict(im=d['im'],m=d['m'],front=np.isin(d['pid'],[i for i,n in enumerate(d['names']) if n=='ph']),box=(float(x0),float(y0),float(x1),float(y1))));print(o['ph']['box'])
        p=pen(PC,PS,-1,240,30,60,(-.03,.03,0),(-.10,0,.12),w=420,h=440,ext=3.4,cen=(.55,.12,0));o['pen']=dict(im=p['im'],m=p['m'],tip=p['tip']);print(p['tip'])
        pickle.dump(o,open(HERE+'a/hand.pkl','wb'));show([d,p],HERE+'t/ph.png',bg=(60,90,90),k=1)
