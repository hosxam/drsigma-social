"""two bare hands round a filled roll; a hand with a spoon; gloved hand with a pen torch"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lockedjaw')
from grip import *
import math
A_='/home/claude/px/vid/lockedjaw/a/'
exec(open('/home/claude/px/vid/zigzags/hands.py').read().split("def sleeve")[1].join(["def sleeve",""]).split("def shot")[0]) if 0 else None
src2=open('/home/claude/px/vid/zigzags/hands.py').read();i=src2.index("def sleeve");exec(src2[i:src2.index("def shot")])
SK=hx('2c1010 522219 7e3e2a a45c3c c27a50 da9868 ecb688 f7cfa6 fde3c4 fff2dc fffaf0')
SHR=hx('050a26 0a1440 10205c 182e7c 22409e 3058be 4a76d4 6e98e4 98b8ee c4d8f6 eef4fc')
CRU=hx('2e1206 58260c 864216 b0621e ce842e e2a448 f0c06c f8d694 fde8ba fff4d8 fffcf0');CRM=hx('6a4a28 9a7444 c49e68 dec08c eed8aa f6e6c2 fcf0d6 fff8e6 fffcf2 ffffff ffffff')
LET=hx('0a2408 14420e 246616 3c8c1e 5cb02a 84cc40 aee264 d0f094 eafac4 f8fee6 ffffff');TOM=hx('3a0608 660c0e 961614 c02a1c dc4428 ee6a44 f89470 fcbca0 ffdcca fff0e6 ffffff');CHE=hx('6a3a04 965a08 c07e0e e0a21a f2c034 fad45a fee48a fff0b8 fff8dc ffffff ffffff')
MET=hx('161a28 2c3444 4a5668 6c7a8c 90a0b0 b2c0cc ced8e0 e4ecf0 f4f8fa ffffff ffffff');GLV=hx('06281e 0c4634 14684c 1e8c66 34ae82 5aca9e 88deba b4eed4 d8f8e8 f0fdf8 ffffff')
def nails(d,m,J,ND=None):return d
def orient(m,J,F,U,P,org,s=1.,at=None):
    """fingers along U, palm facing P; joint point `at` goes to org"""
    U=np.array(U,float);U/=np.linalg.norm(U);P=np.array(P,float);P-=U*(P@U);P/=np.linalg.norm(P);L=np.cross(U,P)*F;B=np.stack([L,U,P]);f=lambda q:(np.asarray(q)-at)@B*s+np.array(org);h=trimesh.Trimesh(f(m.vertices),m.faces if F>0 else m.faces[:,::-1],process=False);h.fix_normals();return h,f
def noise3(v,f,s=0):
    r=np.random.default_rng(s);o=0
    for i in range(7):k=r.normal(size=3)*f;o=o+np.sin(v@k+r.uniform(0,6.3))
    return o/7
def roll():
    """a filled roll, 1.25 wide"""
    q=trimesh.creation.icosphere(6);v=q.vertices;pw=lambda a,p:np.sign(a)*np.abs(a)**p
    def slab(a,b,c,p,y0,cut=None,bump=0):
        w=np.stack([pw(v[:,0],p)*a,pw(v[:,1],.85)*b,pw(v[:,2],p)*c],1)
        if cut:w[:,1]=np.maximum(w[:,1],cut[0]);w[:,1]=np.minimum(w[:,1],cut[1])
        w=w*(1+bump*noise3(v,9)[:,None]);w[:,1]+=y0;return trimesh.Trimesh(w,q.faces,process=False)
    top=slab(.66,.40,.48,.75,.13,(-.02,9),.012);bot=slab(.65,.30,.47,.75,-.20,(-9,.03),.010)
    # crumb edges
    ct=slab(.63,.06,.465,.72,.125);cb=slab(.63,.05,.46,.72,-.175)
    n=90;L=[]
    for k,(y0,am,rr) in enumerate(((.055,.050,.70),(.0,.045,.68))):
        th=np.linspace(0,2*np.pi,360,endpoint=False);R=np.linspace(.3,1.,14);V=[];F=[]
        for i,r in enumerate(R):
            z=r**6;w=am*z*np.sin(th*23+k*2+1.3*np.sin(th*5))+.02*z*np.sin(th*41+k);V.append(np.stack([pw(np.cos(th),.75)*rr*r*(1+.03*np.sin(th*7+k)*z),y0+w-.02*z,pw(np.sin(th),.75)*rr*.74*r*(1+.04*np.sin(th*9)*z)],1))
        V=np.concatenate(V);
        for i in range(13):
            for j in range(360):a,b=i*360+j,i*360+(j+1)%360;F+=[[a,b,a+360],[b,b+360,a+360]]
        L.append(trimesh.Trimesh(V,np.array(F),process=False))
    let=trimesh.util.concatenate(L)
    T=[]
    for x in(-.42,-.05,.34):
        c=lathe([(0,-.032),(.235,-.032),(.25,-.015),(.25,.015),(.235,.032),(0,.032)],48,'y');T.append(trimesh.Trimesh(c.vertices+np.array([x,-.055,.235]),c.faces,process=False))
    tom=trimesh.util.concatenate(T);xs=np.linspace(-.66,.66,60);zs=np.linspace(-.5,.53,40);G=np.array([[x,-.115-(.09*max(0,(z-.44)/.09)**1.2*(1+.7*math.sin(x*9)))-.004*math.sin(x*20),z-.10*abs(x/.66)**6] for z in zs for x in xs]);F=[]
    for j in range(39):
        for i in range(59):a=j*60+i;F+=[[a,a+60,a+1],[a+1,a+60,a+61]]
    ch=trimesh.Trimesh(np.concatenate([G,G-[0,.03,0]]),np.array(F+[[a+2400,c+2400,b+2400] for a,b,c in F]),process=False)
    r=np.random.default_rng(4);S=[]
    for i in range(46):
        a=r.uniform(-.52,.52);z=r.uniform(-.05,.42);yy=.13+.40*max(0,1-abs(a/.66)**2.6-abs(z/.48)**2.6)**.42;e=trimesh.creation.icosphere(1);e.apply_scale([.030,.012,.017]);e.apply_transform(trimesh.transformations.rotation_matrix(r.uniform(0,3),[0,1,0]));e.apply_translation([a,yy+.002,z]);S.append(e)
    return dict(top=top,bot=bot,cr=trimesh.util.concatenate([ct,cb]),let=let,tom=tom,che=ch,ses=trimesh.util.concatenate(S))
def tuckl(l,h,d,sc):pass
S_=1/.0116/10    # units: 1 = ~92 mm
def sand():
    R=roll();LY=[]
    for k,p,st in(('top',CRU,'bone'),('bot',CRU,'bone'),('cr',CRM,'bone'),('let',LET,'skin'),('tom',TOM,'smooth'),('che',CHE,'smooth'),('ses',CRM,'cartilage')):O._C[k]=[(k,R[k])];LY.append((k,'.',p,st))
    H_=[];SL=[]
    C={2:(20,52,34),3:(22,54,34),4:(26,56,36),5:(32,56,36),1:(34,26,24)};S={2:-2,3:-1,4:0,5:1,1:-38}
    m,J=norm(*hand(C,S));sl=sleeve(m,-.50);tc=m.triangles_center;a_,b_=J[1][0]+(J[1][1]-J[1][0])*.55,J[1][3];d_=b_-a_;L_=np.linalg.norm(d_);d_=d_/L_;al=(tc-a_)@d_;rr=np.linalg.norm(tc-a_-np.clip(al,0,9)[:,None]*d_,axis=1);m=trimesh.Trimesh(m.vertices,m.faces[~((al>0)&(rr<.30))],process=False)
    for sd in(-1,1):
        c=(J[2][1]+J[3][1])/2;U=(-sd*.74,.60,.30);P=(-sd*.40,.0,-.90)   # palm looks back at the roll
        h,f=orient(m,J,1 if sd>0 else -1,U,P,(sd*.62,.04,.58),.86,c);H_.append(h);q,_=orient(sl,J,1 if sd>0 else -1,U,P,(sd*.62,.04,.58),.86,c);SL.append(q)
    O._C['g']=[('g',trimesh.util.concatenate(H_))];O._C['sl']=[('sl',trimesh.util.concatenate(SL))]
    LY+=[('g','.',SK,'skin'),('sl','.',SHR,'bone')]
    s=1560*.092;return [sprite(LY,w=400,h=420,ext=420/s,cen=(0,-.75,0),yaw=y,pitch=8,aon=18,aol=.3,edge=.004) for y in(0,)]
def spoon():
    PC={2:(40,44,24),3:(46,52,28),4:(56,62,34),5:(60,64,34),1:(11,-5,8)};PS={2:1,3:-2,4:-3,5:-6,1:-40}
    m,J=norm(*hand(PC,PS));sl=sleeve(m,-.55);c=(J[1][3]+J[2][3]+J[3][3])/3+np.array((-.03,.03,0));d=(J[2][0]+np.array((-.10,0,.12)))-c;d/=np.linalg.norm(d)
    w=np.cross(d,[0,1,.3]);w/=np.linalg.norm(w);B=np.stack([w,np.cross(d,w),d])
    fx=lambda q:(lambda t:(t.fix_normals(),t)[1])(trimesh.Trimesh(np.asarray(q.vertices)@B+c,q.faces,process=False))
    return m,sl,fx,c,d,B
if __name__=='__main__':
    d=sand();pickle.dump([dict(im=x['im'],m=x['m'],view=x['view']) for x in d],open(A_+'sand.pkl','wb'));show(d,A_+'../t/sand.png',bg=(230,180,60),k=2)
