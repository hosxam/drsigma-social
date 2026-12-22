from bgeo import *
import bgeo
# --------------------------------------------------------------- the manager: pituitary in the sella (sagittal, front to the right), own units (m, 5x)
PITA=hx('2e0814 5a1428 8a2a3a b4464a d0685e e48c78 f2ae94 facdb4 ffe6d6 fff6ee ffffff');PITP=hx('3a1a10 66341c 90562e b67c48 d2a068 e6c08c f3d8b0 fceacc fff6e6 ffffff ffffff')
U=.012      # one unit = 1.2 cm so the bumps match the other organs
def bpit():
    q=lambda Q:Q/U
    ant=lambda Q:(smin(ell(q(Q),(.45,.0,0),(1.22,.98,1.2)),ell(q(Q),(.95,.42,0),(.50,.45,.8)),.35)+VN(Q.reshape(-1,3),260,4).reshape(Q.shape[:-1])*.055+VN(Q.reshape(-1,3),620,6).reshape(Q.shape[:-1])*.022)*U
    pos=lambda Q:(smin(ell(q(Q),(-.92,.02,0),(.66,.84,.9)),cone(q(Q),(-.62,.55,0),(-.40,2.3,0),.26,.34),.35)+VN(Q.reshape(-1,3),240,8).reshape(Q.shape[:-1])*.035)*U
    def bone(Q):
        p=q(Q);P=Q.reshape(-1,3);Z=(1,1,.12);o=smin(cone(p,(-2.05,-1.5,0),(-1.85,.75,0),.42,.30,Z),cone(p,(-2.9,-3.0,0),(-2.05,-1.5,0),.7,.46,Z),.3)
        o=smin(o,cone(p,(-2.05,-1.35,0),(1.9,-1.45,0),.40,.40,Z),.4);o=smin(o,cone(p,(1.9,-1.45,0),(2.15,.35,0),.40,.26,Z),.4);o=smin(o,cone(p,(2.15,.35,0),(4.4,.95,0),.26,.30,Z),.3)
        d=np.abs(p[...,2])-1.5;return (np.maximum(o,d)+VN(P,420,5).reshape(o.shape)*.03)*U
    reg('ant',mesh(ant,np.array([-1.3,-1.4,-1.6])*U,np.array([2.0,1.5,1.6])*U,.05*U));reg('pos',mesh(pos,np.array([-1.8,-1.1,-1.2])*U,np.array([.2,2.7,1.2])*U,.05*U));reg('sel',mesh(bone,np.array([-4.4,-4.4,-1.8])*U,np.array([5,1.7,1.8])*U,.06*U))
    d=sprite([('sel','.','bone','bone'),('pos','.',PITP,'lobe'),('ant','.',PITA,'lobe')],w=300,h=300,ext=300/(40./U),cen=(.4*U,-.4*U,0),yaw=-20,pitch=22,aol=.02,aon=24,edge=.012);dump('pit',KEEP(d));return d
MET=hx('1a0e06 3c220c 664014 94641e bc8a2c d8ae44 eccb68 f8e294 fff3c4 fffbe8 ffffff');RIM=hx('300810 5c1018 8c1c22 b83030 d84c40 ec7460 f8a088 fcc8b4 ffe4d8 ffffff ffffff')
def rev(prof,n=48,ax=0):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([np.full(n,x),r*np.sin(th),r*np.cos(th)],1) for x,r in prof])
def bhorn():
    """old brass horn loudspeaker, points right; the open mouth is turned a little to us"""
    X=np.linspace(0,1,40);o=[(x*.05,.0042+.0225*x**3.1+.0025*x) for x in X];i=[(x*.05,max(.0005,.0032+.0222*x**3.1+.0022*x)) for x in X[::-1]];reg('horn',rev(o+[(.0508,.0300),(.0512,.0292)]+i));rm=[(.0496+.0014*np.sin(a),.0296+.0014*np.cos(a)) for a in np.linspace(0,2*np.pi,14)];reg('hrim',rev(rm))
    reg('hbod',rev([(-.018,.0002),(-.018,.0085),(-.0165,.0100),(-.004,.0100),(-.002,.0075),(.004,.0062),(.004,.0002)]));reg('hband',trimesh.util.concatenate([rev([(x-.0009,.0100),(x-.0009,.0112),(x+.0009,.0112),(x+.0009,.0100)]) for x in(-.0145,-.0065)]))
    o=[]
    for yw in(-38,):
        d=sprite([('horn','.',MET,'x'),('hrim','.',RIM,'x'),('hbod','.',RIM,'x'),('hband','.',MET,'x')],w=240,h=200,ext=.08,cen=(.017,0,0),yaw=yw,pitch=10,aol=.03,aon=24,edge=.004);o.append(KEEP(d));o[-1]['mouth']=tuple(float(a) for a in d['pix'](np.array([.05,0,0])));o[-1]['back']=tuple(float(a) for a in d['pix'](np.array([-.014,0,0])))
    dump('horn',o[0]);return o[0]
GLS=hx('10202e 28465a 4a7086 7698aa 9cb8c6 bcd2dc d6e6ec ecf6f8 fbffff ffffff ffffff');STL=hx('10141c 2a3240 4a5668 6e7c90 94a2b4 b6c2d0 d2dce6 eaf0f6 ffffff ffffff ffffff');WHT=hx('2a3040 565e70 8890a0 b2bac6 ced6de e2e8ee f2f6f8 ffffff ffffff ffffff ffffff')
GAM=hx('121a2a 25334a 3c4f6c 58708e 7a93ae 9db3c8 bfd0de dbe6ee f0f6fa ffffff ffffff');TEA=hx('04201e 0a3a36 125a52 1e7c70 349e8e 58bca8 86d4c2 b6e8da dcf6ee f6fffc ffffff')
def bsyr():
    """syringe, needle to the left"""
    reg('ndl',rev([(-.060,.0001),(-.056,.0007),(0,.0009),(.0,.0001)],20));reg('hub',rev([(-.004,.0008),(-.003,.0022),(.006,.0034),(.008,.0034),(.008,.0002)],28));reg('bar',rev([(.008,.0004),(.0085,.0078),(.010,.0088),(.064,.0088),(.0645,.0150),(.0665,.0150),(.067,.0090),(.067,.0002)],44));reg('tck',trimesh.util.concatenate([rev([(x-.00035,.0086),(x-.00035,.0091),(x+.00035,.0091),(x+.00035,.0086)],44) for x in np.linspace(.016,.056,9)]));reg('plg',rev([(.060,.0002),(.060,.0036),(.094,.0036),(.0945,.0120),(.0965,.0125),(.0975,.0118),(.0975,.0002)],36))
    d=sprite([('ndl','.',STL,'x'),('hub','.',TEA,'x'),('bar','.',GLS,'x'),('tck','.',hx('142030 '*11),'x'),('plg','.',WHT,'x')],w=420,h=90,ext=.036,cen=(.0195,0,0),yaw=0,pitch=12,aol=.02,aon=18,edge=.003);o=KEEP(d);o['tip']=tuple(float(a) for a in d['pix'](np.array([-.060,0,0])));dump('syr',o);return o
def sup(y,a,b,p,n=48,z=0):th=np.linspace(0,2*np.pi,n,endpoint=False);c,s=np.cos(th),np.sin(th);return np.stack([a*np.sign(c)*np.abs(c)**p,np.full(n,y),z+b*np.sign(s)*np.abs(s)**p],1)
def bprobe():
    """linear ultrasound probe, face down"""
    reg('pf',loft([sup(y,a,b,.35) for y,a,b in((0,.0002,.0002),(0,.0235,.0055),(.002,.0255,.0072),(.007,.0258,.0074),(.007,.001,.001))]));reg('pb',loft([sup(y,a,b,p) for y,a,b,p in((.006,.0265,.0085,.4),(.020,.0270,.0095,.42),(.032,.0215,.0100,.6),(.046,.0125,.0098,.85),(.075,.0115,.0100,.95),(.092,.0125,.0102,.95),(.098,.0085,.0080,1),(.102,.0050,.0050,1),(.102,.0002,.0002,1))]));reg('pc',tube(spl([(0,.100,0),(.002,.125,0),(.018,.150,-.005),(.06,.170,-.01)],40),.0032,16));reg('pm',loft([sup(y,a,b,.5) for y,a,b in((.022,.0274,.0099),(.0245,.0264,.0101))]))
    d=sprite([('pc','.',GAM,'x'),('pf','.',GAM,'x'),('pb','.',WHT,'x'),('pm','.',TEA,'x')],w=180,h=240,ext=.15,cen=(.012,.073,0),yaw=-14,pitch=10,aol=.03,aon=20,edge=.004);o=KEEP(d);o['tip']=tuple(float(a) for a in d['pix'](np.array([0,0,0])));dump('probe',o);return o
def bcam():
    """gamma camera head seen from the front-below: a box with a lead face"""
    def bx(c,r,rd=.004):m=trimesh.creation.box(extents=np.array(r)*2);m=m.subdivide().subdivide().subdivide();v=np.asarray(m.vertices);r=np.array(r);q=np.clip(v,-(r-rd),r-rd);e=v-q;l=np.linalg.norm(e,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(q+e/np.maximum(l,1e-9)*np.minimum(l,rd)+np.array(c),m.faces,process=False)
    reg('cb',bx((0,.032,0),(.085,.028,.030),.010));reg('cf',bx((0,.004,0),(.078,.005,.027),.003));reg('ca',trimesh.util.concatenate([bx((0,.085,-.004),(.014,.030,.012),.005),bx((0,.120,-.004),(.120,.010,.014),.005)]));reg('cs',bx((0,.034,.030),(.050,.0045,.0015),.001))
    d=sprite([('ca','.',GAM,'x'),('cb','.',WHT,'x'),('cf','.',GAM,'x'),('cs','.',TEA,'x')],w=260,h=170,ext=.150,cen=(0,.058,0),yaw=12,pitch=-14,aol=.05,aon=20,edge=.004);dump('cam',KEEP(d));return d
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R.append(dict(pit=bpit,horn=bhorn,syr=bsyr,probe=bprobe,cam=bcam)[k]())
    show(R,A_+'../p.png',k=1 if len(R)>3 else 2)
