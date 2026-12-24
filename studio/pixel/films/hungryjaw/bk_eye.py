"""the back of her right eye: ball, nerve, and the small arteries that feed the nerve (HRA eye and vessels; short ciliary twigs added)"""
from bk_map import *
import trimesh
bv=trimesh.load('/home/claude/px/mesh/bv.glb').geometry
C0=np.array([-.03645,.8103,.0826]);B=np.array([-.0330,.8102,.0728])   # ball centre, where the nerve joins
ax=(B-C0)/np.linalg.norm(B-C0);nr=spl([B-ax*.0012,B+ax*.004,(-.0290,.8095,.060),(-.0230,.8085,.046),(-.0150,.8060,.030)],60)
u=np.cross(ax,[0,1,0]);u/=np.linalg.norm(u);w=np.cross(u,ax);SH={};oph=spl([(-.0140,.8080,.030),(-.0175,.8165,.040),(-.0225,.8195,.050),(-.0270,.8185,.0585),(-.0265,.8165,.066)],60)
for i,a in enumerate(np.radians([35,85,130,175,220,265,320])):
    e=C0+(ax*np.cos(.40)+(u*np.cos(a)+w*np.sin(a))*np.sin(.40))*.0112;o=e+ax*.0048+(u*np.cos(a)+w*np.sin(a))*.0014;q=B+ax*(.0105+.0012*(i%3))+(u*np.cos(a)+w*np.sin(a))*.0042;src=oph[26+5*i]
    SH['c%d'%i]=(spl([src,(src+q)/2+(u*np.cos(a)+w*np.sin(a))*.0018,q,o,e],50),[.00075,.0007,.0006,.00042])
if __name__=='__main__':
    E=[]
    for n,m in O._load('eye'):
        if re.search('(?i)sclera_|cornea_|iris_|pupil_',n):q=m.copy();q.vertices=np.asarray(m.vertices)*[-1,1,1];q.faces=np.asarray(m.faces)[:,::-1];E.append((n,q))
    O._C['eyeR']=E;O._C['nv']=[('nv',tube(nr,[.0019,.0022,.0023,.0023],24))];O._C['lp']=[(k,m) for k,m in bv.items() if 'long_posterior_ciliary_artery_R' in k]
    O._C['sm']=[(k,tube(*v,12)) for k,v in SH.items()]+[('oph',tube(oph,[.0014,.0013,.0011,.0003],16))]
    kw=dict(w=300,h=520,ext=.062,cen=(-.0290,.8105,.0700),yaw=128,pitch=10,aon=20,aol=.004,edge=.0016)
    LY=[('eyeR','.','sclera','smooth'),('nv','.','nerve','smooth'),('sm','.','artery','smooth')]
    d=sprite(LY,**kw);P=d['pix'];o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int16),names=d['names'],px={k:np.stack(P(v[0]),-1) for k,v in {**SH,'oph':(oph,)}.items()},nr=np.stack(P(nr),-1),B=tuple(map(float,P(B))));n=sprite(LY[:2],**kw);o['bare']=dict(im=n['im'],m=n['m'],pid=n['pid'].astype(np.int16))
    pickle.dump(o,open(A_+'eye.pkl','wb'));show([d,n],T_+'eye.png',bg=(60,30,40),k=2);print(o['names'],o['B'])
