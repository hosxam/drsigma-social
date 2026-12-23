import sys;sys.path.insert(0,'/home/claude/px/vid/quietstones')
from mech import *
from mech import tube as tb
Q='/home/claude/px/vid/quietstones/';o={}
kp=lambda d:dict(im=d['im'],m=d['m'],view=d['view'])
STL=hx('10141e 262e3e 424e62 647288 8898ac a8b8c8 c6d2de e0e8ee f4f8fa ffffff ffffff')
def dish(a,b,h,t=.05,n=96,p=4.):
    """rounded square dish"""
    A=np.linspace(0,2*np.pi,n,endpoint=False);sg=lambda q,e:np.sign(q)*np.abs(q)**e;R=[]
    for k,y in((0,0.),(.90,0.),(.95,.02),(1.,h),(1.06,h),(1.06,h-t),(1.03,h-t),(.97,-t),(0,-t)):R.append(np.stack([a*k*sg(np.cos(A),2/p),np.full(n,y),b*k*sg(np.sin(A),2/p)],1))
    V=np.concatenate(R);F=[]
    for j in range(len(R)-1):
        for i in range(n):q,w=j*n+i,j*n+(i+1)%n;F+=[(q,w,q+n),(w,w+n,q+n)]
    return T_(V,np.array(F),process=False)
def lay(P,scale,rotz,at):
    """lay a flat tool (made in xy) on the dish floor"""
    a=np.radians(rotz);Rz=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);Rx=np.array([[1,0,0],[0,0,1],[0,-1,0]]);L=[]
    for m,p,s,n in P:L.append((T_(((m.vertices@Rz.T)*scale)@Rx.T+np.array(at),m.faces,process=False),p,s,n))
    return L
GRN_=hx('04201c 0a3a34 14564c 207466 369082 58ac9a 82c6b4 aedecc d4f0e4 f0fcf6 ffffff')
def stand():
    P=[(dish(1.05,.62,.13),STL,'cartilage','dish')];sc=scalpel()
    P+=[(dish(.92,.50,.02,.02),GRN_,'bone','cloth')]
    P[1]=(T_(P[1][0].vertices+np.array([0,.03,0]),P[1][0].faces,process=False),)+P[1][1:]
    P+=lay(sc,.50,82,(.60,.09,.14))
    fc=[tb([(-.62,.08,-.30),(-.1,.10,-.24),(.45,.08,-.20)],.030,10),tb([(-.62,.08,-.14),(-.1,.10,-.20),(.45,.08,-.20)],.030,10),torus(.09,.026,c=(-.70,.08,-.33),n=30,m=8,ax=1),torus(.09,.026,c=(-.70,.08,-.10),n=30,m=8,ax=1)]
    P+=[(cat(*fc),STL,'cartilage','clamp')]
    P+=[(cat(tb([(0,-.05,-.1),(0,-1.2,-.1),(0,-2.35,-.1)],.055,14),tb([(-.85,-2.38,.30),(0,-2.36,-.1),(.85,-2.38,.30)],.05,12),tb([(0,-2.36,-.1),(0,-2.38,-.6)],.05,12)),STL,'cartilage','pole')]
    P+=[(cat(*[torus(.09,.05,c=c,n=26,m=10,ax=0) for c in((-.85,-2.50,.30),(.85,-2.50,.30),(0,-2.50,-.6))]),hx('08080e 14141e 22222e 343442 4a4a5a 666678 868698 aaaabc d0d0dc f0f0f6 ffffff'),'x','wheel')]
    return P
d=shot(stand(),w=300,h=420,ext=3.75,cen=(0,-1.05,0),yaw=-14,pitch=26,aon=16);o['stand']=kp(d)
d=shot(stand()[:5],w=300,h=300,ext=2.3,cen=(0,0,0),yaw=-14,pitch=52,aon=20);o['tray']=kp(d)
# a plate of rice, grilled pieces, tomato, herbs
r=np.random.default_rng(4);RC=hx('5a3a1c 8a6430 b48e52 d2b27a e6cfa0 f2e2c0 faf0da fffaf0 ffffff');MT=hx('200a06 401608 64260e 8a3c18 ac5624 c87438 dc9858 eebe88 fae0c0')
pl=T_(lathe([(0,0),(.78,0),(1.0,.10),(1.18,.17),(1.20,.15),(1.0,.05),(.7,-.05),(0,-.05)],80).vertices[:,[0,2,1]],lathe([(0,0),(.78,0),(1.0,.10),(1.18,.17),(1.20,.15),(1.0,.05),(.7,-.05),(0,-.05)],80).faces,process=False);pl.fix_normals()
gr=[]
for i in range(1500):
    a=r.uniform(0,6.283);q=math.sqrt(r.uniform()) if False else np.sqrt(r.uniform());h=.42*np.sqrt(max(0,1-q*q));gr.append(ell((-.14+.62*q*np.cos(a),.03+h,.04+.56*q*np.sin(a)),(.052,.017,.017) if i%2 else (.017,.017,.052),1.,8,6))
ms=[ell((.42+.16*k,.13+.02*k,-.28+.30*k),(.17,.10,.13),1.,24,16) for k in range(3)];tm=[ell(c,(.12,.12,.12),1.,24,16) for c in((-.62,.12,.44),(-.36,.12,.62),(.72,.12,-.42))];hb=[ell((-.14+r.normal(0,.22),.47-.05*abs(r.normal()),.04+r.normal(0,.2)),(.035,.012,.022),1.,8,6) for _ in range(26)]
P=[(pl,hx('16304a 2a4e70 4a7698 749ebc a0c2d6 c8dee8 e6f0f4 f8fcfc ffffff'),'cartilage','plate'),(cat(*gr),RC,'x','rice'),(cat(*ms),MT,'wet','meat'),(cat(*tm),hx('3a0408 6e0a10 a4161a d02c26 ee5038 fa8058 ffb48c ffe0c8'),'wet','tom'),(cat(*hb),hx('08200a 143e12 26641e 428c30 6cb24c a0d47c d4f0b4'),'x','herb')]
d=shot(P,w=290,h=290,ext=2.7,cen=(0,.05,0),yaw=10,pitch=58,aon=14);o['plate']=kp(d)
# keyhole grasper: long shaft, two jaws
for n,g in(('gopen',.34),('gshut',.07)):
    P=[(tb([(0,.55,0),(0,2.,0),(0,4.4,0)],.12,20),hx('08080e 12141c 20242e 343a46 4c5462 6a7484 909cac bcc8d4 e4ecf2 ffffff'),'cartilage','shaft'),(cat(tb([(0,.40,0),(0,.60,0)],.13,20),*[tb([(0,.42,0),(s*g*.8,.16,0),(s*g,-.12,0),(s*g*.55,-.40,0)],.062,12) for s in(-1,1)]),STL,'cartilage','jaw')]
    d=shot(P,w=60,h=320,ext=5.,cen=(0,1.95,0),yaw=0,pitch=0,aon=12);o[n]=kp(d);o['gtip']=[float(x) for x in d['pix'](np.array([0,-.28,0]))]
pickle.dump(o,open(Q+'a/prop.pkl','wb'));show([o[k] for k in('stand','tray','plate','gopen','gshut')],Q+'t/prop.png',k=1)
