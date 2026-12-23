"""thyroid from the side-front, slow version; megaphone; womb and ovaries; a milk lobule; cot; pregnancy test"""
import sys;sys.path.insert(0,'/home/claude/px/vid/overheard')
from oorg import *
A_='/home/claude/px/vid/overheard/a/'
def bx(c,r,rd=.004,n=3):
    m=trimesh.creation.box(extents=np.array(r)*2.)
    for _ in range(n):m=m.subdivide()
    v=np.asarray(m.vertices);r=np.array(r,float);rd=min(rd,r.min()*.98);q=np.clip(v,-(r-rd),r-rd);e=v-q;l=np.linalg.norm(e,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(q+e/l*np.minimum(l,rd)+np.array(c),m.faces,process=False)
def cyl(a,b,r,n=12):return tube(np.linspace(np.array(a,float),np.array(b,float),6),r,n)
def ball_(c,r,sub=3):m=trimesh.creation.icosphere(sub,1.);return trimesh.Trimesh(m.vertices*np.array(r)+np.array(c),m.faces,process=False)
J=trimesh.util.concatenate
def rev(prof,n=48):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([np.full(n,x),r*np.sin(th),r*np.cos(th)],1) for x,r in prof])
def sup(y,a,b,p,n=48,z=0):th=np.linspace(0,2*np.pi,n,endpoint=False);c,s=np.cos(th),np.sin(th);return np.stack([a*np.sign(c)*np.abs(c)**p,np.full(n,y),z+b*np.sign(s)*np.abs(s)**p],1)
TH2=hx('2a0814 521020 80202c aa3a38 c85846 e07c5c f09e7a f8c09c fcdcc0 fff0e2 ffffff');CT=hx('182030 2c3a50 485a74 6a809a 8ca4b8 aec2d0 cadae2 e2ecf0 f4f9fb ffffff ffffff')
def b_neck():
    thyroid();L=[('jug','.','vein','smooth'),('car','.','artery','smooth'),('trachea','.',CT,'cartilage'),('larynx','.',CT,'cartilage'),('thy','.',TH2,'lobe'),('tve','.','vein','x'),('tar','.','artery','x')];d=sprite(L,**dict(CAM(2450.,Y0-.004,yaw=26,aon=20),pitch=4));o=KEEP(d);px=lambda q:tuple(float(a) for a in d['pix'](np.array(q)));o['pt']=dict(isth=px((TX,Y0-.016,Z2)),lobe=px((TX+.019,Y0-.004,Z1)),lobe2=px((TX-.019,Y0-.004,Z1)),car=px((TX+.0345,Y0,Z1-.024)),jug=px((TX+.0445,Y0,Z1-.024)),jug2=px((TX-.0445,Y0,Z1-.024)));dump('neck',o);print(o['pt']);return [o]
RD=hx('2a0408 56080e 88101a b81c26 dc3434 f05a4c fa8870 ffb49c ffd8c8 fff0e8 ffffff');WH_=hx('2a2c40 50546c 7c8096 a4a8ba c4c8d4 dcdfe6 ecEEf2 f8f9fb ffffff ffffff ffffff'.lower());GY=hx('0c0e16 1c202c 303644 48505f 646d7e 848d9d a6aebb c6ccd5 e2e6eb f6f8fa ffffff')
def b_mega():
    """hand-held megaphone, mouth to the right; turned a little to us"""
    f=lambda u:.0062+.0235*u**1.9;X=np.linspace(0,1,34);reg('mb',rev([(x*.052,f(x)) for x in X]+[(x*.052,f(x)-.0016) for x in X[::-1]]));reg('mr',rev([(.0515+.0022*np.sin(a),.0298+.0022*np.cos(a)) for a in np.linspace(0,2*np.pi,14)]))
    reg('mk',rev([(-.020,.0002),(-.020,.0090),(-.018,.0108),(.000,.0108),(.002,.0080),(.002,.0002)]));reg('ms',rev([(.012,f(.23)+.0006),(.020,f(.385)+.0006),(.020,f(.385)),(.012,f(.23))]));reg('mc',rev([(.006,.0002),(.030,.0002),(.034,.0060),(.030,.0085),(.006,.0040)]));reg('mh',J([bx((-.006,-.020,0),(.0038,.012,.0036),.0025),bx((.0005,-.0135,0),(.0045,.0016,.0018),.001)]))
    d=sprite([('mb','.',WH_,'x'),('ms','.',RD,'x'),('mr','.',RD,'x'),('mk','.',RD,'x'),('mc','.',GY,'x'),('mh','.',GY,'x')],w=220,h=170,ext=.080,cen=(.017,-.002,0),yaw=-34,pitch=8,aol=.03,aon=24,edge=.004);o=KEEP(d);o['mouth']=tuple(float(a) for a in d['pix'](np.array([.052,0,0])));o['back']=tuple(float(a) for a in d['pix'](np.array([-.020,0,0])));dump('mega',o);print(o['mouth'],o['back']);return [o]
def b_pelv():
    import oanat as N
    NV=hx('0c1034 161c50 22306e 32488e 4664ac 6084c4 82a4d8 a8c4e8 cee0f4 eef6fc ffffff');V=dict(cen=[.005,.066,-.03],ext=.185*520/300,yaw=0,pitch=0)
    d=sprite(N.layers(0.),300,520,aon=20,**V);o=KEEP(d);o['tpL']=np.stack(d['pix'](N.tpath(1)),1);o['ov']=[tuple(float(a) for a in d['pix'](np.array([.005+s*.0555,.0705,-.026]))) for s in(1,-1)];b=sprite([('pelvis','(?i)compact|sacrum|coccyx',NV,'bone')],300,520,aon=14,**V);o['b']=KEEP(b);dump('pelv',o);print(o['ov']);return [o,o['b']]
PKA=hx('360a26 641438 962a4c bc4a62 d8707c ea949a f6b6b4 fcd2cc ffe8e2 fff6f2 ffffff');DU=hx('3c2030 6a4048 96665e bc8c78 d8b096 ecceb4 f8e4d0 fef4e8 ffffff ffffff ffffff')
def b_lob():
    """grape-like milk glands on a branching pipe: internal schematic, nothing around it"""
    r=np.random.default_rng(4);root=np.array([0,-.115,0]);hub=np.array([0,-.028,0]);D_=[tube(spl([root,(.004,-.07,0),hub],30),.0085,18)];B=[];PA=[]
    for i,(x,y) in enumerate(((-.056,-.010),(-.052,.034),(-.022,.056),(.018,.060),(.052,.036),(.058,-.006),(-.004,.026))):
        e=np.array([x,y,(-.012 if i<6 else .022)]);md=hub+(e-hub)*.5+np.array([0,.006,.004]);p=spl([hub,md,e],24);PA.append(p);D_.append(tube(p,np.linspace(.0062,.0040,24),14))
        for j in range(5 if i<6 else 6):
            a=2*np.pi*j/5+r.uniform(-.3,.3);u=(e-hub)/np.linalg.norm(e-hub) if i<6 else np.array([0,.6,.8]);w=np.cross(u,[0,0,1.]);w/=np.linalg.norm(w)+1e-9;q=np.cross(u,w);R=r.uniform(.0118,.0145);c=e+u*.007+(w*np.cos(a)+q*np.sin(a))*.0135;B.append(ball_(c,(R,)*3))
        B.append(ball_(e+u*.020,(.0145,)*3))
    for b in B:n=VN(np.asarray(b.vertices),420,3);b.vertices=np.asarray(b.vertices)+b.vertex_normals*(n*.0007)[:,None]
    reg('al',J(B));reg('du',J(D_));d=sprite([('al','.',PKA,'lobe'),('du','.',DU,'smooth')],w=300,h=520,ext=.36,cen=(0,-.030,0),yaw=0,pitch=0,aol=.02,aon=22,edge=.006);o=KEEP(d);o['pa']=[np.stack(d['pix'](p),1) for p in PA];o['main']=np.stack(d['pix'](spl([hub,(.004,-.07,0),root,(0,-.20,0)],40)),1);dump('lob',o);return [o]
WD=hx('1a0e14 34202a 543640 78504e 9a6e60 b88c74 d0a88c e2c4a8 f0dcc6 faf0e2 ffffff');MA=hx('14182c 262e4a 3e4a6e 5c6c94 8090b4 a2b0cc c0cbde d8e0ec ecf1f7 fafcfe ffffff');BLK=hx('0c2030 163a4c 22566a 347688 4e96a2 74b2b8 9cccc8 c2e2da e0f2ec f6fcfa ffffff');STR=hx('4a2a04 7a4a08 aa7010 d2981c ecbc38 fad860 ffec98 fff8cc ffffff ffffff ffffff')
def b_cot():
    """an empty cot, blanket folded, little stars turning above"""
    X,Zz=.150,.085;S=[]
    for z in(Zz,-Zz):
        S+=[bx((0,.075,z),(X+.006,.006,.006)),bx((0,-.070,z),(X+.006,.006,.006))]+[cyl((x,-.07,z),(x,.075,z),.0033) for x in np.linspace(-X+.02,X-.02,12)]
    for x in(-X,X):S+=[bx((x,-.02,z),(.007,.115,.007)) for z in(Zz,-Zz)]+[bx((x,.092,0),(.005,.010,Zz)),bx((x,-.070,0),(.005,.006,Zz))]+[cyl((x,-.07,z),(x,.09,z),.0033) for z in np.linspace(-Zz+.02,Zz-.02,6)]
    reg('fr',J(S));reg('ma',bx((0,-.052,0),(X-.009,.016,Zz-.009),.010,5));reg('pl',bx((-.105,-.029,0),(.030,.009,.050),.009,5));bl=[bx((.075,-.030+.009*i,.0),(.050-.002*i,.0055,.060-.003*i),.005,5) for i in range(3)]
    reg('bl',J(bl));reg('arm',tube(spl([(-X,.09,-Zz),(-X,.24,-Zz),(-X+.03,.285,-Zz+.03),(0,.290,0)],50),.0038,12));o=[]
    for i in range(8):
        a=2*np.pi*i/8/4;P=[cyl((np.cos(a+k*np.pi/2)*-.055,.262,np.sin(a+k*np.pi/2)*-.055),(np.cos(a+k*np.pi/2)*.055,.262,np.sin(a+k*np.pi/2)*.055),.0022) for k in range(2)]+[cyl((0,.262,0),(0,.290,0),.0014)];Q=[]
        for k in range(4):
            b=a+k*np.pi/2;x,z=.055*np.cos(b),.055*np.sin(b);yy=.205-.012*(k%2);P.append(cyl((x,.262,z),(x,yy,z),.0011));th=np.linspace(0,2*np.pi,11)[:-1];rr=np.where(np.arange(10)%2==0,.019,.0085);t2=b+.6;pr=np.stack([rr*np.sin(th),rr*np.cos(th)],1);V=[];[V.append((x+dz_*-np.sin(t2)*1.+q[0]*np.cos(t2),yy-.012+q[1],z+dz_*np.cos(t2)+q[0]*np.sin(t2))) for dz_ in(-.003,.003) for q in pr];V+=[(x+.006*np.sin(t2),yy-.012,z-.006*np.cos(t2)),(x-.006*np.sin(t2),yy-.012,z+.006*np.cos(t2))];F=[]
            for j in range(10):n=(j+1)%10;F+=[[j,n,20],[n,j,j+10],[n,j+10,n+10],[j+10,21,n+10]]
            Q.append(trimesh.Trimesh(np.array(V),np.array(F),process=False))
        reg('mo',J(P));reg('st',J(Q));d=sprite([('fr','.',WD,'smooth'),('ma','.',MA,'x'),('pl','.',MA,'x'),('bl','.',BLK,'x'),('arm','.',WD,'x'),('mo','.',WD,'x'),('st','.',STR,'x')],w=300,h=420,ext=.52,cen=(0,.075,0),yaw=-26,pitch=20,aol=.05,aon=14,edge=.006);o.append(KEEP(d,('im','m')))
    dump('cot',o);return [o[0],o[4]]
LIL=hx('1c1440 32246a 4c3892 6a52b4 8a74cc a898de c4b8ec dcd4f6 f0ecfc ffffff ffffff')
def b_test():
    sup_=lambda x,a,b,p:sup(x,a,b,p)[:,[1,0,2]]
    reg('tb',loft([sup_(x,a,b,.45) for x,a,b in((-.070,.0002,.0002),(-.070,.0100,.0050),(-.067,.0118,.0062),(.030,.0118,.0062),(.034,.0100,.0056),(.034,.0002,.0002))]));reg('tc',loft([sup_(x,a,b,.45) for x,a,b in((.034,.0002,.0002),(.034,.0112,.0060),(.037,.0122,.0066),(.066,.0112,.0060),(.070,.0085,.0042),(.070,.0002,.0002))]));reg('tr',loft([sup_(x,a,b,.4) for x,a,b in((.0375,.0127,.0071),(.0395,.0127,.0071))]))
    d=sprite([('tb','.',WH_,'x'),('tc','.',LIL,'x'),('tr','.',LIL,'x')],w=250,h=70,ext=.0445,cen=(0,0,0),yaw=0,pitch=0,aol=.02,aon=20,edge=.004);im=d['im'];X=d['P'][...,0];Y=d['P'][...,1]
    k=(np.abs(X+.022)<.0225)&(np.abs(Y)<.0068);im[k]=(70,64,90);k=(np.abs(X+.022)<.0215)&(np.abs(Y)<.0059);im[k]=(196,200,214);k=(np.abs(X+.022)<.0208)&(np.abs(Y+.0005)<.0050);im[k]=(250,249,244);o=KEEP(d);o['win']=tuple(float(a) for a in d['pix'](np.array([-.022,0,0])));o['line']=tuple(float(a) for a in d['pix'](np.array([-.012,0,0])));dump('test',o);return [o]
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R+=dict(neck=b_neck,mega=b_mega,pelv=b_pelv,lob=b_lob,cot=b_cot,test=b_test)[k]()
    show(R,A_+'../p_org.png',k=1)
