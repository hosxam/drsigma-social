"""props: tumbler of amber drink, a balance, gallstones with pea, ultrasound monitor body, drip bag, padlock-free. all ray traced"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sharedexit')
from bake_sci import *
src=open('/home/claude/px/vid/quietstones/bake_stone.py').read();exec(src.split("def rock(seed):")[1].join(['def rock(seed):','']).split("def fac(")[0])
Q='/home/claude/px/vid/sharedexit/'
BRA=hx('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff0c8 fffae8 ffffff');AMB=hx('2a0c02 501a04 7e3008 ac4c0c d46e14 f09428 fcb84c fed682 ffecb8 fffae4 ffffff');ICE=hx('4a6a8a 6e90b0 92b2cc b4cee0 d2e4ee e8f2f8 f8fcff ffffff ffffff ffffff ffffff')
S1=hx('3a1c08 643410 90541c b8782e d49c4a e6bc70 f2d698 faeac0 fffae4 ffffff ffffff');S2=hx('2a1c16 4c362a 725644 98785e ba9a7c d4b89a e8d2b6 f4e6d0 fdf8ec ffffff ffffff')
def lathe(pr,c=(0,0,0),n=56):
    a=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([np.stack([r*np.cos(a),np.full(n,y),r*np.sin(a)],1) for r,y in pr]);F=[]
    for j in range(len(pr)-1):
        for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[(p,p+n,q),(q,p+n,q+n)]
    m=T_(V+np.array(c),np.array(F),process=False);m.fix_normals();return m
def go(P,**k):
    for i,(m,p,s) in enumerate(P):O._C[f'g{i}']=[(f'g{i}',m)]
    return sprite([(f'g{i}','.',p,s) for i,(m,p,s) in enumerate(P)],**k)
def box(b):m=trimesh.creation.box(bounds=b);return T_(m.vertices[m.faces].reshape(-1,3),np.arange(len(m.faces)*3).reshape(-1,3),process=False)
def tumbler(c=(0,0,0),s=1.):
    f=lambda pr:lathe([(r*s,y*s) for r,y in pr],c)
    P=[(f([(.001,.10),(.50,.10),(.56,.72),(.001,.72)]),AMB,'wet'),(f([(.001,0),(.54,0),(.55,.09),(.001,.09)]),ICE,'cartilage'),(f([(.60,1.18),(.635,1.20),(.66,1.18),(.635,1.16),(.60,1.18)]),ICE,'cartilage')]
    P.append((cat(*[tube(np.array([[sd*.545*s+c[0],.05*s+c[1],c[2]],[sd*.59*s+c[0],.6*s+c[1],c[2]],[sd*.632*s+c[0],1.17*s+c[1],c[2]]]),.018*s,8) for sd in(-1,1)]),ICE,'cartilage'))
    for x,z,a in((-.16,.10,20),(.20,.16,55)):
        b=box([[-.15,-.15,-.15],[.15,.15,.15]]);R=nview(a,18,12);P.append((T_(b.vertices@R.T*s+np.array(c)+np.array([x,.74,z])*s,b.faces,process=False),ICE,'cartilage'))
    return P
kp=lambda d:dict(im=d['im'],m=d['m'])
def bal(a):
    """balance; a = degrees, positive = left pan down"""
    r=np.radians(a);R=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]);L=R@np.array([-.80,0]);Rr=R@np.array([.80,0]);py=1.25;P=[(cat(lathe([(.001,0),(.62,0),(.60,.08),(.20,.14),(.07,.22),(.05,py-.05),(.001,py)],(0,-1.55+1.55-.0,0)),ball((0,py,.02),.10),tube(np.array([[L[0],py+L[1],.04],[L[0]*.5,py+L[1]*.5+.05,.04],[0,py+.06,.04],[Rr[0]*.5,py+Rr[1]*.5+.05,.04],[Rr[0],py+Rr[1],.04]]),[.028,.04,.06,.04,.028])),BRA,'cartilage')];o=[]
    for (x,y),sd in((L,0),(Rr,1)):
        yy=py+y-.78;P.append((cat(lathe([(.001,0),(.40,.03),(.52,.10),(.54,.10),(.42,-.01),(.001,-.05)],(x,yy,.04)),*[tube(np.array([[x,py+y,.04],[x+q*.26,yy+.44,.04+z*.5],[x+q*.51,yy+.10,.04+z]]),.012,6) for q,z in((-1,.0),(1,.0),(0,.5))]),BRA,'cartilage'))
        if sd==0:
            g=np.random.default_rng(5)
            for i,(dx,dy,dz,s) in enumerate(((-.22,.15,.05,.155),(.10,.15,.12,.165),(.30,.14,-.04,.13),(-.06,.36,.05,.15),(.16,.38,.02,.13),(-.02,.16,-.2,.15),(.03,.55,.03,.12))):
                m=rock(i+3);P.append((T_(m.vertices*s+np.array([x+dx,yy+dy,.04+dz]),m.faces,process=False),(S1,S2)[i%2],'bone'))
        else:P+=tumbler((x,yy+.05,.06),.46)
    return P
if __name__=='__main__':
    o={}
    d=go(tumbler(),w=130,h=170,ext=1.62,cen=(0,.60,0),yaw=0,pitch=16,aon=10,aol=.4,edge=.02);o['glass']=kp(d)
    o['bal']=[kp(go(bal(a),w=290,h=290,ext=2.75,cen=(0,.62,0),yaw=0,pitch=12,aon=8,aol=.3,edge=.01)) for a in((-14,-9,-4,1,6,10,13) if len(sys.argv)<2 else(-14,13))]
    for k,(sd,pal,n) in enumerate(((4,S1,16),(7,S2,12),(9,S1,12),(5,S2,12))):   # stones, tumbling, in film sizes
        m=rock(sd)
        for rr in((19,),(12,),(10,),(11,))[k]+((46,) if k==0 else ()):
            fr=[]
            for i in range(n):
                T=trimesh.transformations.rotation_matrix(-2*np.pi*i/n,[.25,.15,1]);O._C['st']=[('s',T_(trimesh.transform_points(m.vertices,T),m.faces,process=False))];w=int(2*rr+8)|1;q=sprite([('st','.',pal,'bone')],w=w,h=w,ext=w/rr,cen=(0,0,0),yaw=0,pitch=0,aon=4,aol=.3,edge=.02,gain=1.02);im,mm=np.pad(q['im'],((1,1),(1,1),(0,0))),np.pad(q['m'],1);e=(cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0)&~mm;im[e]=(24,8,8);fr.append((im,mm|e))
            o[f'st{k}_{rr}']=fr
    bag=[(cat(box([[-.34,-.60,-.06],[.34,.42,.06]])),hx('123a4e 1c5670 2c7690 4698ae 6cb8c8 96d2dc bee8ec e0f8f8 f6ffff ffffff ffffff'),'cartilage')]
    b=ball((0,0,0),1.,sub=4);v=np.asarray(b.vertices);v=np.sign(v)*np.abs(v)**.55;bag=[(T_(v*np.array([.44,.68,.14]),b.faces,process=False),bag[0][1],'cartilage'),(cat(torus(.09,.025,(0,.74,0)),tube(np.array([[0,-.66,0],[0,-.74,0],[0,-.82,0]]),.07),tube(np.array([[0,-.80,0],[0,-.9,0],[0,-1.0,0]]),.045)),ICE,'cartilage')]
    o['bag']=kp(go(bag,w=170,h=300,ext=1.95,cen=(0,-.10,0),yaw=-10,pitch=0,aon=12,aol=.3,edge=.02))
    scr=[(T_(np.sign(v)*np.abs(v)**.25*np.array([1.,1.16,.12]),b.faces,process=False),hx('10141e 1c2430 2a3646 3c4c60 50647c 6a8098 88a0b4 a8bccc c8d8e2 e6f0f4 ffffff'),'cartilage')];o['mon']=kp(go(scr,w=290,h=340,ext=2.44,cen=(0,0,0),yaw=0,pitch=0,aon=10,aol=.3,edge=.05))
    pickle.dump(o,open(Q+'a/prp.pkl','wb'));show([o[k] for k in('glass','bag','mon')]+[o['bal'][0],o['bal'][-1]]+[dict(im=a,m=m) for a,m in(o['st0_19'][0],o['st0_46'][3],o['st1_12'][0],o['st3_11'][0])],Q+'t/prop.png',k=1)
