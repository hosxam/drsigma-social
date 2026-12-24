"""glass man: front (hand to brain) and his LEFT side (brain to neck), left carotid tree as real tubes on the real brain. x+ = his left. The mesh parts called _R sit at x+, so they are used for his left side."""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/stillpond']
import organ as O
from organ import *
import trimesh,time
from scipy.ndimage import maximum_filter1d
from cr_bake import spl,tube,R as R0
OUT='/home/claude/px/vid/stillpond/a/'
import geope
from geope import hijab,drape
_src=open('/home/claude/px/vid/kettleclock/bk_face.py').read();exec(_src[_src.index('def shp(old)'):_src.index('def face(old')]);_g=shp(True);UP_=np.array([0,.030,0]);T0=time.time()
mir=np.array([-1,1,1.])
R={k:(R0[k][0]*mir,R0[k][1]) for k in('cca','ica','eca','fac','max','thy')}
BR=trimesh.util.concatenate([m for n,m in O._load('brain') if re.search('_R$',n) and np.asarray(m.vertices)[:,0].mean()>0])
from trimesh.ray.ray_pyembree import RayMeshIntersector
RI=RayMeshIntersector(BR)
def surf(zy,off=.0010):
    zy=np.array(zy,float);o=np.stack([np.full(len(zy),.2),zy[:,1],zy[:,0]],1);loc,ir,_=RI.intersects_location(o,np.tile([-1.,0,0],(len(o),1)),multiple_hits=False);x=np.full(len(o),np.nan);x[ir]=loc[:,0];g=np.isnan(x);x[g]=np.interp(np.flatnonzero(g),np.flatnonzero(~g),x[~g]);x=gaussian_filter(maximum_filter1d(x,9,mode='nearest'),1.8,mode='nearest')+off;return np.stack([x,zy[:,1],zy[:,0]],1)
def cspl(p,n=70):return spl(np.array(p,float),n)
# the main trunk leaves the top of the inner carotid, runs in the side fissure and comes out on the surface
TR_=cspl([(.021,.8175),(.012,.826),(.002,.8315),(-.010,.837),(-.022,.8425),(-.034,.849)])
R['mca']=(np.concatenate([spl([(.015,.815,.025),(.024,.8158,.0252),(.036,.8165,.0238)],16)[:-1],np.where(np.arange(70)[:,None]<9,surf(TR_,.0006),surf(TR_))]),[.0034,.0031,.0028,.0025,.0021,.0017,.0013])
BRN=dict(arm=[(-.004,.8335),(.000,.842),(-.001,.850),(.001,.858),(-.003,.866),(-.003,.874),(-.010,.884)],
 arm2=[(.001,.858),(.006,.864),(.0065,.872)],
 b1=[(.014,.8245),(.020,.834),(.028,.840),(.034,.850),(.040,.855)],b2=[(.006,.8295),(.012,.840),(.014,.852),(.020,.863),(.019,.873)],
 b3=[(-.019,.8412),(-.024,.852),(-.022,.862),(-.030,.872),(-.034,.880)],b4=[(-.030,.8468),(-.042,.853),(-.048,.862),(-.056,.866)],
 b5=[(-.024,.8435),(-.036,.840),(-.048,.8415),(-.060,.838)],b6=[(-.006,.8345),(-.014,.826),(-.028,.823),(-.040,.816)],b7=[(.010,.8275),(.006,.817),(-.006,.810),(-.016,.803)])
RA=dict(arm=[.00185,.0016,.0014,.0012,.0008],arm2=[.0011,.0006])
for k,p in BRN.items():R[k]=(surf(cspl(p)),RA.get(k,[.0016,.0013,.0010,.0006]))
if __name__=='__main__':
    W_=sys.argv[1:]
    O._C['ves']=[(k,tube(*v)) for k,v in R.items()];O._C['lar']=[(n,m) for f in('larynx','trachea') for n,m in O._load(f) if not re.search('epigl|cornic|aryt',n)]
    g=lambda d,x=False:dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int16),z=np.where(d['m'],d['P']@d['view']['R'][2],-9).astype(np.float32),names=d['names'])
    BRL='_R$|chiasm|cerebell.*_R$'
    if 'near' in W_ or 'wide' in W_ or 'test' in W_:
        CFG=dict(test=dict(w=420,h=620,ext=.290,cen=(0,.752,.004)),near=dict(w=640,h=1120,ext=1120/3600.,cen=(0,.757,.004)),wide=dict(w=300,h=520,ext=520/1300.,cen=(0,.738,.004)))
        for c in [q for q in W_ if q in CFG]:
            kw=dict(CFG[c],yaw=-90,pitch=0);D={}
            for k,L in dict(skin=[('skinf','.','skin','skin',lambda v:_g(hijab(np.asarray(v),'VH_F_skin'),'')+UP_),('hijab','.','skin','x',lambda v:_g(hijab(np.asarray(v),'hijab'),'')+UP_),('/home/claude/px/vid/stillpond/a/tunic.glb','.','skin','skin',lambda v:drape(np.asarray(v))+UP_)],brain=[('brain',BRL,'brain','brain')],lar=[('lar','.','cart','cartilage')],ves=[('ves','.','artery','smooth')]).items():
                d=sprite(L,aon=6 if c=='test' else 4 if k=='skin' else 14,aol=.012,edge=.0016 if k!='ves' else .012,**kw);D[k]=g(d)
                if k=='brain':D['X']=d['P'].astype(np.float32)
                print(c,k,round(time.time()-T0,1),flush=True)
            q=d['pix'];D['px']={k:np.stack(q(v[0]),-1) for k,v in R.items()};D['s']=kw['h']/kw['ext'];D['r']={k:np.interp(np.linspace(0,1,len(v[0])),np.linspace(0,1,len(v[1])),v[1])*D['s'] for k,v in R.items()};pickle.dump(D,open(OUT+c+'.pkl','wb'),4)
            a=D['brain']['im'].copy();a[~D['brain']['m']]=(20,30,30);pc=np.char.find(np.array(D['brain']['names']+['']),'precentral_g')>=0;k=pc[D['brain']['pid']]&D['brain']['m'];a[k]=(a[k]*.6+np.array([0,110,60])).clip(0,255).astype(np.uint8);m=D['ves']['m'];a[m]=D['ves']['im'][m];cv2.imwrite(OUT+f'p_{c}.png',a[...,::-1])
