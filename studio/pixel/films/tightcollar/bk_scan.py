"""scanner room: the ring, the table sliding in, a covered patient on it (only the hijab head shows); trolley by the theatre doors is 2-D"""
from ngeo import *
from geope import hijab as HJF
import geope,time;T_='test' in sys.argv
from bk_face import ICE,PLUM,SK
WHTG=hx('1c2238 343c58 505a7a 70799a 929ab6 b2b9ce d0d5e2 e6e9f0 f6f8fb ffffff ffffff');RING=hx('0c0a2c 1c1650 302672 4a3c98 6a5abc 8e80d6 b4aae8 d8d2f6 f4f2fe ffffff ffffff');TBL=hx('0a1c30 14344e 22506e 367090 5492ae 78b2c8 a0d0de c8e8ee e6f8f8 ffffff ffffff');BLK=hx('2a0e2a 48193f 6a2852 8c3c64 aa5676 c4748a d896a2 e8b8bc f4d6d6 fceeec ffffff')
def gantry():
    a=np.linspace(0,2*np.pi,80,endpoint=False);sq=lambda r,p:(np.sign(np.cos(a))*np.abs(np.cos(a))**p*r,np.sign(np.sin(a))*np.abs(np.sin(a))**p*r);R=[]
    for r,z,p in((.42,-.40,1.),(.42,.30,1.),(.46,.38,1.),(.54,.42,.95),(.86,.40,.72),(.92,.34,.70),(.92,-.36,.70),(.86,-.42,.72),(.42,-.42,1.)):x,y=sq(r,p);R.append(np.stack([x,y+.05,np.full(80,z)],1))
    return loft(R),loft([np.stack([sq(r,1.)[0],sq(r,1.)[1]+.05,np.full(80,z)],1) for r,z in((.455,.380),(.50,.408),(.52,.414),(.50,.42),(.455,.390))])
def lie(z0):
    """head end towards the ring: body metres -> lying on the table, face up"""
    def f(v):v=np.asarray(v,float);return np.stack([v[:,0],.0+(v[:,2]+.05)-.06,z0-(v[:,1]-.75)],1)
    return f
g,r=gantry();reg('b_gan',g);reg('b_rin',r);reg('b_ped',rbox(-.20,.20,-.95,-.27,.75,1.6,.05,4))
from facepe import paint
def one(z):
    tf=lie(z);h=[(n,m) for n,m in O._load('hijab')];s=O._load('skinf');geope.WID=1.
    reg('b_tab',rbox(-.24,.24,-.27,-.20,z-.35,z+1.75,.03,4));mv=lambda ms,nm:trimesh.util.concatenate([trimesh.Trimesh(tf(HJF(np.asarray(m.vertices,float),nm if nm=='hijab' else n)),m.faces,process=False) for n,m in ms])
    reg('p_h',mv(h,'hijab'));sk=mv(s,'x');c=(sk.triangles_center[:,2]<z+.17)&(np.abs(sk.triangles_center[:,0])<.12);reg('p_s',trimesh.Trimesh(sk.vertices,sk.faces[c],process=False))
    xs=np.linspace(-.30,.30,60);zs=np.linspace(z+.17,z+1.62,70);V=[];Z=VN(np.stack([np.repeat(xs,70),np.tile(zs-z,60),np.zeros(4200)],1),7,3)
    for i,x in enumerate(xs):
        for j,zz in enumerate(zs):
            u_=(zz-z-.17)/1.45;hh=(.20+.05*np.exp(-((u_-.93)/.05)**2)-.03*u_)*np.exp(-(abs(x)/.235)**6)*min(1,.55+u_*6)+.014*Z[i*70+j];V.append((x,-.195+max(0,hh)-max(0,abs(x)-.25)*3.2,zz))
    F=[]
    for i in range(59):
        for j in range(69):a=i*70+j;F+=[[a,a+1,a+70],[a+1,a+71,a+70]]
    reg('p_b',trimesh.Trimesh(np.array(V),np.array(F),process=False))
    d=sprite([('b_gan','.',WHTG,'cartilage'),('b_rin','.',RING,'x'),('b_tab','.',TBL,'x'),('b_ped','.',WHTG,'x'),('p_h','.',ICE,'x'),('p_s','.',SK,'skin'),('p_b','.',BLK,'skin')],300,520,ext=2.75,cen=(.02,-.06,.80),yaw=-40,pitch=17,aon=5 if T_ else 12,aol=.2,edge=.0045);return dict(im=d['im'],m=d['m'])
o=[one(z) for z in((.95,) if T_ else np.linspace(1.05,.52,8))];dump('scan'+('_t' if T_ else ''),o);i=o[0]['im'].copy();i[~o[0]['m']]=(40,36,80);cv2.imwrite('t/scan.png' if os.path.exists('t') else '/home/claude/px/vid/tightcollar/t/scan.png',i[...,::-1])
