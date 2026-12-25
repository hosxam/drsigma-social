"""her at home by a sunny sill with plants: bust shots"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thinlawn')
from cab import *
import cab
POT=hx('2c0c10 4c1a18 70301f 96482c b8623e d08058 e4a078 f2c09c fadec4 fff2e4 ffffff');LEAF=hx('04160e 0a2a18 124426 1e6236 32824a 50a062 78be80 a4d6a4 cceccc ecfaec ffffff');WL=hx('10303a 1a4650 285e66 3a787e 529296 6eaaaa 8ec2be b0d8d0 d0eae2 ecf8f2 ffffff')
P=[V(WL,BX(-2,2,-1,2,-.92,-.86),'wall','wall'),V(K.CREAM,rbox(-1.2,1.2,.30,.345,-.86,-.52,.012,2),'x','sill')]
r=np.random.default_rng(3)
for x,s in((-.40,1.),(.42,1.15),(.14,.7)):
    P.append(V(POT,lathe([(.001,0),(.055*s,0),(.075*s,.11*s),(.084*s,.11*s),(.084*s,.135*s),(.07*s,.135*s),(.001,.12*s)],28,None,(x,.345,-.68)),'x','pot'))
    L=[]
    for i in range(16):
        a=r.uniform(0,6.28);h=r.uniform(.12,.34)*s;q=r.uniform(.03,.12)*s
        def f(u,v,a=a,h=h,q=q):
            w=.020*s*math.sin(math.pi*min(1,v*.92+.08))**.8*(2*u-1);d=q*v**1.6;return (x+math.cos(a)*d-math.sin(a)*w,.345+.12*s+h*v-.03*v*v,-.68+math.sin(a)*d+math.cos(a)*w)
        L.append(grid(f,4,14))
    m=cat(*L);m=cat(m,trimesh.Trimesh(m.vertices,np.asarray(m.faces)[:,::-1],process=False));P.append(V(LEAF,m,'cloth','leaf'))
H0=pickle.load(open(A_+'poses.pkl','rb'));C=camera(-8,3,560,(.0,.475,0.));L={}
PLH=[((-1.0,1.4,1.6),2.3,.35),((9,9,9),.01,0.),((-.9,.8,.5),1.1,.3),((9,9,9),.01,0.)]
for n,u,k in(('u0',dict(neck=(-6,-14,0)),dict(gaze=-.003,brow=-.2)),('u1',dict(neck=(-6,14,2)),dict(gaze=.004,brow=-.4)),('u2',dict(neck=(-4,-14,0)),dict(o=.05,brow=-.2)),('u3',dict(neck=(-2,0,0)),dict(brow=.3,mouth=.15))):
    q=[z for z in seated(dict(H0,root=(0,MTC+.095,-.10),rroot=(0,0,0),**u))];L[n]=shotx(P+q,C,[('fskin',dict(dict(o=1.,mouth=0.),**k))],10,pls=PLH,lt=day);print(n,round(time.time()-t0),flush=True)
pickle.dump(L,open(A_+'home.pkl','wb'));prev('home',list(L.values()),1.2)
