from geo import *
import geo,time
from scipy.interpolate import CubicSpline
t0=time.time()
from skin import vn
def dump(n,o):pickle.dump(o,open(D+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def cat(*q):return trimesh.util.concatenate(q)
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def loft(R):
    n=len(R[0]);V=np.concatenate(R);F=[]
    for i in range(len(R)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    m=trimesh.Trimesh(V,F,process=False);m.fix_normals();return m
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
def lathe(p,n=48):th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in p])
def ico(c,r,bump=0.,f=60,seed=1,sub=5):
    m=trimesh.creation.icosphere(subdivisions=sub);v=np.asarray(m.vertices).copy();q=1+bump*vn(v,f,seed) if bump else 1.;v=v*(q[:,None] if bump else 1.)*np.array(r)+np.array(c);return trimesh.Trimesh(v,m.faces,process=False)
def blobhull(P,it=10,sub=3,bump=.0006,f=300,seed=2):
    m=trimesh.convex.convex_hull(np.array(P,float))
    for _ in range(sub+1):m=m.subdivide()
    m=trimesh.Trimesh(m.vertices,m.faces,process=True);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=it);v=np.asarray(m.vertices)+m.vertex_normals*(bump*vn(np.asarray(m.vertices),f,seed))[:,None];return trimesh.Trimesh(v,m.faces,process=False)
def reg(n,m):O._C[n]=[(n,m)]
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
ADR=hx('3a1a04 663408 94560e bc7a18 dc9e2a f0bc48 f8d274 fce4a2 fff2cc fffae8 ffffff')
TUM=hx('24041c 480a34 721648 9c2656 c23e60 de5e68 f08474 f8ac8c fcd0b0 ffeedc ffffff')
OVP=hx('3a1c20 623438 8c5250 b07468 cc9684 e0b4a0 eeccba f8e0d2 fdf0e8 ffffff ffffff')
TUB=hx('38101c 601e2e 8c3440 b05054 cc7070 e2928a f0b4a8 f8d2c6 fdeae2 ffffff ffffff')
# ---- glands
def caps(f):return [m for n,m in O._load(f) if 'capsule' in n][0]
kl,kr_=caps('k1.glb'),caps('kr.glb');TL=kl.vertices[kl.vertices[:,1].argmax()];TR_=kr_.vertices[kr_.vertices[:,1].argmax()];print('tops',TL,TR_)
def adrenal(T,s):
    """yellow cap that sits astride the upper pole; right one is a pyramid, left one a longer crescent"""
    x,y,z=T
    if s<0:P=[(x-.018,y-.008,z+.004),(x+.022,y-.013,z+.006),(x+.004,y+.026,z-.002),(x-.012,y-.006,z-.012),(x+.018,y-.010,z-.012),(x+.002,y+.022,z+.004)]
    else:P=[(x-.024,y-.018,z+.008),(x+.020,y-.006,z+.004),(x-.004,y+.020,z-.002),(x-.010,y+.020,z+.004),(x+.016,y-.003,z-.012),(x-.022,y-.016,z-.012)]
    m=blobhull(P,8,3,.0009,190,4);v=np.asarray(m.vertices).copy();k=caps('kr.glb' if s<0 else 'k1.glb');from scipy.spatial import cKDTree
    d,i=cKDTree(k.vertices).query(v);nn=k.vertex_normals[i];g=np.einsum('ij,ij->i',v-k.vertices[i],nn);p=np.clip(.0030-g,0,.03);v+=nn*p[:,None]*(g<.003)[:,None];return trimesh.Trimesh(v,m.faces,process=False)
AL,AR=adrenal(TL,1),adrenal(TR_,-1);reg('adL',AL);reg('adR',AR)
def lump(c,r,seed=3):
    m=trimesh.creation.icosphere(subdivisions=6);v=np.asarray(m.vertices);rr=np.random.default_rng(seed);q=rr.standard_normal((26,3));q/=np.linalg.norm(q,axis=1,keepdims=True);w=np.max(v@q.T,1);R=.86+.16*np.clip((w-.80)/.2,0,1)**.6;return trimesh.Trimesh(v*R[:,None]*r+np.array(c),m.faces,process=False)
CL=np.array([TL[0]+.004,TL[1]+.017,TL[2]+.010]);reg('tumA',lump(CL,.0165))
OL,OR=np.array([.046,.052,-.030]),np.array([-.071,.050,-.030]);reg('ovL',ico(OL,(.0165,.0105,.0095),.05,3.2,5));reg('ovR',ico(OR,(.0165,.0105,.0095),.05,3.2,8))
tb=lambda s:tube(spl([(-.0125+s*.024,.041,-.040),(-.0125+s*.040,.054,-.040),(-.0125+s*.062,.066,-.034),(-.0125+s*.079,.058,-.028),(-.0125+s*.078,.047,-.022)],40),np.r_[np.linspace(.0024,.0034,30),np.linspace(.0036,.0075,10)],12)
reg('tubes',cat(tb(1),tb(-1)));lg=lambda s:tube([(-.0125+s*.020,.040,-.044),(-.0125+s*.036,.047,-.038),(-.0125+s*.046,.050,-.032)],.0018,8);reg('ligs',cat(lg(1),lg(-1)))
ves=lambda x:tube(spl([(x,.62,-.028),(x,.40,-.024),(x*1.02,.215,-.022)],30),.0085)
reg('m_ao',cat(ves(.010),tube(spl([(.010,.215,-.022),(.030,.18,-.012),(.052,.13,-.02),(.062,.06,.02),(.066,-.02,.045)],30),.0052),tube(spl([(.010,.215,-.022),(-.010,.18,-.012),(-.045,.13,-.02),(-.060,.06,.02),(-.066,-.02,.045)],30),.0052),tube(spl([(.010,.315,-.024),(.03,.31,-.026),(.056,.306,-.022)],14),.0036),tube(spl([(.010,.305,-.030),(-.02,.30,-.034),(-.052,.294,-.004)],14),.0036)))
AVL=spl([(.030,.314,-.010),(.034,.334,-.006),(CL[0]-.012,CL[1]-.004,-.004)],16)
reg('m_vc',cat(ves(-.014),tube(spl([(-.014,.312,-.02),(.02,.313,-.012),(.054,.300,-.012)],14),.0042),tube(spl([(-.014,.29,-.02),(-.03,.288,-.01),(-.052,.286,.004)],14),.0042),tube(AVL,.0026)))
reg('ur',cat(tube(spl([(.056,.302,-.016),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.036,.155,-.004),(.047,.105,-.028),(.045,.062,-.034),(.021,.041,-.011)]),.0032),tube(spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.036,.155,-.002),(-.047,.105,-.026),(-.046,.066,-.034),(-.027,.046,-.012)]),.0032)))
def vert(y):
    P=[lathe([(.002,-.0145),(.022,-.0145),(.0235,-.011),(.0195,0),(.0235,.011),(.022,.0145),(.002,.0145)],24)];P[0].vertices=P[0].vertices*[1.1,1,.85]+[0,y,-.052]
    for s in(1,-1):P+=[tube([(s*.016,y+.002,-.066),(s*.030,y+.004,-.076),(s*.046,y+.006,-.080)],[.006,.0045,.0035],8)]
    return cat(*P)
reg('spine',cat(*[vert(y) for y in np.arange(.1495,.62,.0355)]))
R_=[]
for i in range(6):
    y=.40+i*.034;w=[.085,.125,.145,.15,.15,.148][i]
    for s in(1,-1):R_.append(tube(spl([(s*.022,y+.012,-.078),(s*w*.62,y-.004,-.098),(s*w,y-.045,-.035)]+([(s*w*.86,y-.075,.055)] if i>1 else []),26),np.r_[.0052*np.ones(22),.0046,.004,.003,.002],8))
reg('ribs',cat(*R_))
KIDL=[('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe')]
def fem(v):
    v=v.copy();k=1.05+.34*np.clip((.055-v[:,1])/.075,0,1);v[:,0]=.003+(v[:,0]-.003)*k;return v
def slim(d):return dict(im=d['im'],m=d['m'],view=d['view'],z=(((d['P']-d['view']['c'])@d['view']['R'].T)[...,2]).astype(np.float16))
def body():
    MP=dict(cen=(-.002,.195,0),ext=.56,w=300,h=520,yaw=0,pitch=2,aol=.03,aon=18);o={}
    o['skin']=slim(sprite([(D+'skinp.glb','.','skin','skin',tuck),(D+'tunic.glb','.',OVP,'skin',drape),(D+'trous.glb','.',OVP,'skin')],**dict(MP,aon=6)))
    o['bone']=slim(sprite([('pelvis','compact|sacrum|coccyx','bone','bone',fem),('spine','.','bone','bone'),('ribs','.','bone','bone')],**MP))
    UT=[('uterus','.','uterus','lobe'),('tubes','.',TUB,'smooth'),('ligs','.',TUB,'smooth')]
    o['org']=slim(sprite(KIDL+[('ur','.',hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff'),'smooth'),('m_ao','.','artery','smooth'),('m_vc','.','vein','smooth')]+UT,**MP))
    d=sprite([('adL','.',ADR,'lobe'),('adR','.',ADR,'lobe'),('ovL','.',OVP,'lobe'),('ovR','.',OVP,'lobe')],**MP);o['gl']=slim(d)
    o['pt']={k:tuple(float(q) for q in d['pix'](p)) for k,p in dict(aL=TL+[0,.006,0],aR=TR_+[0,.006,0],oL=OL,oR=OR,tum=CL).items()}
    o['tum']=slim(sprite([('tumA','.',TUM,'wet')],**MP));dump('body',o);show([o['skin'],o['bone'],o['org'],o['gl']],'/tmp/fh/body.png',k=1)
def adr():
    MP=dict(cen=(.064,.318,-.01),ext=.175,w=300,h=520,yaw=-6,pitch=4,aol=.02,aon=22,edge=.006);o={}
    L=[('k1.glb','capsule',KID,'lobe'),('m_ao','.','artery','smooth'),('m_vc','.','vein','smooth'),('ur','.',hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff'),'smooth')]
    o['base']=slim(sprite(L+[('adL','.',ADR,'lobe')],**MP));gs=[]
    for i in range(7):
        s=.25+.75*i/6;reg('tg',lump(CL,.0165*s));gs.append(slim(sprite([('tg','.',TUM,'wet')],**dict(MP,aon=14))))
    o['tum']=gs;d=sprite([('adL','.',ADR,'lobe')],**dict(MP,aon=2));o['adm']=d['m'];o['ct']=tuple(float(q) for q in d['pix'](CL));o['vein']=np.stack(d['pix'](AVL[::-1]),1);o['vein2']=np.stack(d['pix'](np.array([(.030,.314,-.010),(.0,.313,-.018),(-.014,.33,-.02),(-.014,.42,-.02)])),1);o['kid']=tuple(float(q) for q in d['pix'](np.array([.075,.30,0])));dump('adr',o)
    b=dict(im=o['base']['im'].copy(),m=o['base']['m']|gs[6]['m']);b['im'][gs[6]['m']]=gs[6]['im'][gs[6]['m']];show([o['base'],b],'/tmp/fh/adr.png',k=1)
def tums():
    """tumour alone, big, for the close shot: turns slowly"""
    o=[]
    for i in range(8):
        reg('tg',lump((0,0,0),1.));d=sprite([('tg','.',TUM,'wet')],w=190,h=190,ext=2.25,cen=(0,0,0),yaw=-10+20*np.sin(i/8*2*np.pi)*.5,pitch=8+5*np.cos(i/8*2*np.pi),aol=.4,aon=22,edge=.02);o.append((d['im'],d['m']))
    dump('tums',o);show([dict(im=o[0][0],m=o[0][1])],'/tmp/fh/tums.png',k=2)
def props():
    o={};GL=hx('2a1404 502c08 7c4a10 a8701e cc9632 e4b850 f4d27c fce6aa fff4d6 ffffff ffffff')
    # hand mirror: brass ring, stem, grip; the hand grips the stem
    ring=trimesh.creation.torus(.0385,.0042,major_sections=90,minor_sections=18);bead=cat(*[ico((.0385*np.cos(a),.0385*np.sin(a),.0036),(.0016,)*3,sub=2) for a in np.linspace(0,2*np.pi,40,endpoint=False)])
    back=trimesh.creation.cylinder(.037,.003,sections=80);back.apply_translation([0,0,-.003]);st=lathe([(.001,-.150),(.0060,-.149),(.0072,-.142),(.0056,-.130),(.0052,-.075),(.0062,-.062),(.0040,-.054),(.0066,-.046),(.0045,-.040),(.001,-.039)],28)
    reg('mir',cat(ring,bead,st,back));
    G=({2:(66,86,46),3:(70,88,48),4:(72,90,50),5:(74,92,50),1:(22,26,30)},{2:0,3:0,4:0,5:0,1:0});m,I=hand(*G)
    for w_,pal,sl in(('A',hx('2e140e 52261a 7a4028 a05c3a c07a4e d69868 e6b486 f2cca2 fae0c0 fef0de ffffff'),hx('3a1a0e 5a2c16 7e4422 a26032 c07e48 d69c64 e6b884 f2d0a6 f9e4c8 fef4e6 ffffff')),('B',hx('2a100e 4a1e18 6c3222 8e4a30 ac6642 c68458 daa276 eabf98 f6d8bc fdecdc ffffff'),hx('0a2028 12323c 1c4854 2a6070 3e7a8a 5894a2 78aeb8 9cc6cc bedcdf deeff0 ffffff'))):
        s=1 if w_=='A' else -1;h_,f=place(m,I,(s*.058,-.100,-.019),(-s*.93,.30,.12),(0,.0,-1),.082,-1 if s>0 else 1);sv=sleeve(m,I,'x');sv=trimesh.Trimesh(f(sv.vertices),sv.faces,process=False);reg('hd',h_);reg('sv',sv)
        d=sprite([('mir','.',GL,'cartilage'),('hd','.',pal,'skin'),('sv','.',sl,'skin')],w=190,h=260,ext=.225,cen=(0,-.062,0),yaw=0,pitch=0,aol=.02,aon=22,edge=.006);o[w_]=dict(im=d['im'],m=d['m'],c=tuple(float(q) for q in d['pix'](np.array([0,0,0]))))
    dump('mirror',o);show([o['A'],o['B']],'/tmp/fh/mir.png',k=3)
def tubes():
    GLS=hx('26404e 3e6070 5e8494 82a6b4 a6c4ce c6dce2 deecf0 f0f8fa ffffff ffffff ffffff');CP=hx('30060c 560c16 821624 ae2434 d23a48 ea5c64 f6888a fcb2b0 fed8d4 fff0ee ffffff')
    reg('gl',lathe([(.002,-1.30),(.16,-1.26),(.26,-1.12),(.28,-.98),(.28,.95),(.002,.95)],56));reg('cp',lathe([(.002,.80),(.335,.80),(.345,.84),(.345,1.18),(.31,1.24),(.12,1.24),(.10,1.20),(.002,1.20)],56));d=sprite([('gl','.',GLS,'cartilage'),('cp','.',CP,'cartilage')],w=130,h=420,ext=2.75,cen=(0,-.03,0),yaw=0,pitch=4,aol=.4,aon=20,edge=.02);dump('tube',dict(im=d['im'],m=d['m'],pid=d['pid'],top=d['pix'](np.array([0,.95,0])),bot=d['pix'](np.array([0,-1.3,0]))));show([d],'/tmp/fh/tube.png',k=1)
if __name__=='__main__':
    for k in sys.argv[1:]:dict(body=body,adr=adr,tums=tums,props=props,tubes=tubes)[k]()
