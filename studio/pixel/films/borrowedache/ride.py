"""the rider (scarf, riding hat, long tunic, trousers, boots) and her slide off the near side of the horse"""
from pset import *
import horse as HS
from scipy.spatial.transform import Rotation as RT,Slerp
IVO=hx('3a2c34 5a4650 7c646a 9c8484 b8a29c d0beb2 e2d3c6 eee3d8 f7f0e8 fdfaf5 ffffff')
TEA=hx('031a1e 06292e 0b3d42 12555a 1b7074 2a8c8e 46a8a4 6fc2b8 9cd8cc cdece2 f2fbf8')
NAV=hx('080a1c 0f1430 182046 24305e 334278 465892 5f72aa 8090c0 a6b2d4 ccd4e8 eef0f8')
BTS=hx('060408 0c090e 151016 201820 2e232c 40323a 584650 74606a 988690 c4b6bc ece4e6')
HAT=hx('05060c 0a0c16 121522 1c2030 282e42 383f56 4e566e 6a738c 9099ae c0c6d4 f0f2f6')
SKR=SKA
RAW['r_hat']=(lambda m:trimesh.Trimesh((np.asarray(m.vertices)-[0,.838,-.008])*[1.04,1.0,.98]+[-.004,.806,-.038],m.faces,process=False))(helmet())
RAW['r_tun']=shell(lambda c:tors(c)&(c[:,1]>-.20)&(c[:,1]<.42),lambda v:.016+.022*ss_(v[:,1],.12,-.15),10)
def rider(P,hat=True,boots=True,skirt=False):
    P=dict(dict(sc=.93,sx=.84,twL=0.,twR=0.,rroot=(0,0,0),root=(0,0,0)),**P);R=[pose('f_skin',P,SKR,'skin','fskin'),pose('f_hijab',P,IVO,'cloth','hijab'),armcut('h_skinc',P,SKR,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,TEA,'cloth',lambda c:c[:,1]>-9),bibm(P,IVO,'bib'),pose('b_tee',P,TEA,'cloth','top'),pose('r_tun',P,TEA,'cloth','tun'),pose('h_trou',P,NAV,'cloth','trou')]
    if boots:
        m=RAW['h_trou'];q=trimesh.Trimesh(np.asarray(m.vertices)+np.asarray(m.vertex_normals)*.006,m.faces[m.triangles_center[:,1]<-.47],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'h_trou'),q.faces,process=False),v,BTS,'gloss','shaft'));R.append(pose('h_boot',P,BTS,'gloss','boot'))
    if skirt:
        m=RAW['h_trou'];v=np.asarray(m.vertices,float);n=np.asarray(m.vertex_normals).copy();cx=np.where(v[:,1]>-.1,0,np.sign(v[:,0])*.125);n*=np.where(n[:,0]*(v[:,0]-cx)+n[:,2]*(v[:,2]+.01)<0,-1,1)[:,None];v2=v+n*(.020+.012*ss_(v[:,1:2],-.1,-.40)+.005*np.sin(v[:,1:2]*46+v[:,0:1]*40));q=trimesh.Trimesh(v2,m.faces[m.triangles_center[:,1]>-.44],process=False);R.append((trimesh.Trimesh(poser(P)(v2,'h_trou'),q.faces,process=False),v,TEA,'cloth','skirt'))
    if hat:q=pose('r_hat',P,HAT,'x','hat');m=RAW['r_hat'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'f_hijab'),m.faces,process=False),v,HAT,'x','hat'))
    return R
E3=lambda M:tuple(M.as_euler('xyz',degrees=True))
def eu(*a):return RT.from_euler('xyz',a,degrees=True)
SITH_=dict(hipL=(-62,0,24),hipR=(-62,0,-24),knL=(78,0,0),knR=(78,0,0),anL=(-6,0,0),anR=(-6,0,0),waist=(4,0,0),neck=(6,0,0),shL=(-26,0,-8),shR=(-26,0,8),elL=(-52,0,0),elR=(-52,0,0))
# time, root xyz, body turn, joints
KF=[(0.00,(.02,1.545,.00),eu(0,-90,0),SITH_),
 (0.22,(.05,1.52,.10),eu(0,-78,-12),dict(SITH_,waist=(-4,0,-10),neck=(10,0,6),shL=(-40,0,-30),shR=(-64,0,14),elL=(-30,0,0),elR=(-24,0,0))),
 (0.46,(.12,1.30,.40),eu(0,-48,-38),dict(SITH_,hipL=(-46,0,10),hipR=(-60,0,-20),knL=(50,0,0),knR=(70,0,0),waist=(12,0,-8),neck=(14,0,10),shL=(-54,0,-44),shR=(-76,0,20),elL=(-30,0,0),elR=(-20,0,0))),
 (0.74,(.20,.72,.70),eu(0,-16,-70),dict(hipL=(-44,0,2),hipR=(-52,0,-4),knL=(56,0,0),knR=(62,0,0),anL=(12,0,0),anR=(12,0,0),waist=(16,0,-4),neck=(10,0,12),shL=(-20,0,60),shR=(-50,0,12),elL=(-20,0,0),elR=(-40,0,0))),
 (0.96,(.24,.205,.82),eu(0,-4,-90),dict(hipL=(-58,0,0),hipR=(-50,0,-8),knL=(84,0,0),knR=(74,0,0),anL=(16,0,0),anR=(16,0,0),waist=(14,0,0),neck=(8,0,16),shL=(-10,0,118),shR=(-30,0,6),elL=(-30,0,20),elR=(-46,0,0))),
 (1.10,(.24,.225,.82),eu(0,-6,-86),dict(hipL=(-58,0,0),hipR=(-48,0,-10),knL=(86,0,0),knR=(72,0,0),anL=(16,0,0),anR=(16,0,0),waist=(14,0,4),neck=(8,0,10),shL=(-10,0,118),shR=(-30,0,6),elL=(-30,0,20),elR=(-50,0,0))),
 (1.30,(.24,.190,.82),eu(0,-4,-89),dict(hipL=(-60,0,0),hipR=(-54,0,-6),knL=(88,0,0),knR=(80,0,0),anL=(16,0,0),anR=(16,0,0),waist=(18,0,2),neck=(12,0,14),shL=(-10,0,118),shR=(-36,0,4),elL=(-30,0,20),elR=(-56,0,0)))]
def fallpose(t):
    t=max(0,min(t,KF[-1][0]))
    for a,b in zip(KF,KF[1:]):
        if t<=b[0]:break
    k=(t-a[0])/(b[0]-a[0]);u=k if a[0]>.1 and b[0]<.9 else k*k*(3-2*k);M=Slerp([0,1],RT.concatenate([a[2],b[2]]))(u);z=np.zeros(3);J={q:tuple(np.array(a[3].get(q,z),float)*(1-u)+np.array(b[3].get(q,z),float)*u) for q in set(a[3])|set(b[3])}
    return dict(J,root=tuple(np.array(a[1])*(1-u)+np.array(b[1])*u),rroot=E3(M))
_R90=rot(0,-90,0)
def turn(o,x=0.):return [(trimesh.Trimesh(np.asarray(m.vertices)@_R90.T+[x,0,0],m.faces,process=False),(np.asarray(m.vertices) if r is None else r),p,s,n) for m,r,p,s,n in o]
CF=camera(0,5,106,(-.10,1.12,.3))
PLF=[((-3.4,3.2,3.2),5.0,.30),((3.4,1.4,-2.6),3.6,.10)]
def shade(d,warm=1.):
    """low sun from the left, violet fill"""
    e=d['e'];L0=np.minimum(d['PL'][0]*1.5,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);a=pal_(d,.13+.70*d['v']+.24*np.minimum(L0,1)+.12*L1);a=a*(np.array((.62,.56,.80))+q8(L0)*np.array((.66,.48,.24))+q8(L1)*np.array((.85,.34,.30)));a[e]=a[e]*.12+np.array([12,4,18]);return np.clip(a,0,255).astype(np.uint8)
def shot(parts,cam,w=300,h=520,aon=9,faces=(),edge=.022,keep=()):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.3,edge=edge,pls=PLF)
    for who,kw in faces:paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
    im=shade(d)
    if faces:im[d['ovm']]=np.clip(d['ovc'][d['ovm']]*np.array([.98,.90,.90]),0,255)
    nm=np.array(d['names']+['']);return dict(im=im,m=d['m'],P=d['A'].astype(np.float16),z=d['z'].astype(np.float16),nm=nm[d['pid']] if keep else None,ppm=d['ppm'])

SG=dict(sc=.93,sx=.84,twL=0.,twR=0.,fiR=0.,root=(0,0,0),rroot=(-6,-24,0),hipL=(-76,0,2),hipR=(-72,0,-3),knL=(140,0,0),knR=(140,0,0),anL=(50,0,0),anR=(50,0,0),waist=(12,0,-3),neck=(8,14,-10),shL=(-14,0,-14),shR=(-14,0,14),elL=(-34,0,0),elR=(-34,0,0))
def onP(P,q):return poser(dict(dict(sc=.93,sx=.84),**P))(np.array([q],float),'b_tee')[0]
SHP=(.176,.612,.02)         # the tip of her left shoulder, rest coordinates
def clutchL(P,rest=(.172,.606,.052),seed=0):return hold2(dict(P,sc=.93,sx=.84),onP(P,rest),'R',(1,.25,-.45),(.25,-.62,-.72),seed=seed,dn=.12,pn=.12)|dict(fiR=-30.)
