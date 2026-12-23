"""front view of the glass man: brain, cord, spine, ribs + the extra rib on HIS RIGHT (x<0), lung tips, neck artery, arm nerves, the gold wire"""
import sys,time,pickle,re;sys.path[:0]=['/home/claude/px/vid/eyelidwire','/home/claude/px/vid/borrowedache']
from anat import *
from geo_wire import *
import trimesh
A2='/home/claude/px/vid/eyelidwire/a/';T0=time.time()
BON=hx('241c1c 463834 6a5648 8e7860 b09a7c ccb898 e0d0b4 f0e6d0 faf4e6 ffffff ffffff')
XTR=hx('3a1408 66280e 943f16 c05c22 dc7c34 f09c50 fcbc78 ffd6a2 ffeccc fffaee ffffff')
ARM=hx('28303a 46525e 687684 8a98a4 a8b6c0 c4d0d6 dae4e6 ecf4f2 f8fdfa ffffff ffffff')
CRD=hx('4a2c3e 74485c 9c6a7a be8c96 d8aeb0 eaccc8 f6e2dc fdf2ec ffffff ffffff ffffff')
LNG=hx('240a1a 471428 6c2438 92384c b2525e ca7074 de908c eeb0a4 f8cfc0 ffeadc ffffff')
def reg2(n,p):organ._C[n]=p
cg=organ._C['cage'];sel=lambda rx:[(n,m) for n,m in cg if re.search(rx,n)]
reg2('spine',sel(r'^(vert|disc)'));reg2('back',sel(r'^ribback'));reg2('front',sel(r'^(ribfront|cartfront|stern)'));reg2('rib1',sel(r'^(ribback|ribfront)[RL]1$'));reg2('clav',sel('^clav'))
reg2('xrib',[('xrib',tube(XRIB,np.interp(np.linspace(0,1,len(XRIB)),[0,.08,.85,1],[.0040,.0036,.0034,.0022]),np.interp(np.linspace(0,1,len(XRIB)),[0,.1,.85,1],[.0046,.0058,.0050,.0026]),12))])
reg2('art',[(k,tube(p,np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(r)),r),np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(r)),r),14)) for k,(p,r) in ART.items()])
for k in range(NSQ):reg2('plex%d'%k,[('p%d'%i,tube(p,np.full(len(p),.0021),np.full(len(p),.0021),9)) for i,p in enumerate(PLEX(k/(NSQ-1)))])
E_=[]
for n,m in organ._load('eye'):
    if re.search('(?i)sclera_|cornea_|iris_|pupil_',n):
        E_.append((n,m));q=m.copy();q.vertices=np.asarray(m.vertices)*[-1,1,1];q.faces=np.asarray(m.faces)[:,::-1];E_.append((n+'R',q))
reg2('eyes2',E_)
J=dict(skin=[('skinm','.','skin','skin')],spine=[('spine','vert',BON,'bone'),('spine','disc','cart','cartilage')],back=[('back','.',BON,'bone')],front=[('front','rib',BON,'bone'),('front','cart|stern','cart','cartilage')],rib1=[('rib1','.',BON,'bone')],clav=[('clav','.',BON,'bone')],xrib=[('xrib','.',XTR,'bone')],lung=[('lung','(?i)segment',LNG,'lung')],cord=[('cord','.',CRD,'smooth',lambda v:v+np.array([.0045,.008,0]))],brain=[('brain','.','brain','brain')],art=[('art','.','artery','smooth')],lar=[('larynx','(?i)thyroid|cricoid','cart','cartilage'),('trachea','.','cart','cartilage')],eyes=[('eyes2','.','sclera','smooth')])
for k in range(NSQ):J['plex%d'%k]=[('plex%d'%k,'.',ARM,'smooth')]
CFG=dict(wide=dict(w=300,h=520,ext=520/1115.,cen=(0,.703,0)),near=dict(w=640,h=1120,ext=1120/2400.,cen=(0,.703,0)))
want=sys.argv[1:]
for c,kw in CFG.items():
    f=A2+c+'.pkl';D=pickle.load(open(f,'rb')) if want else {}
    for k,L in J.items():
        if want and not any(k.startswith(q) for q in want):continue
        d=sprite(L,aon=4 if k=='skin' else 14,aol=.012,edge=.0016,yaw=0,pitch=0,**kw);D[k]=dict(im=d['im'],m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16));print(c,k,round(time.time()-T0,1),d['m'].mean().round(3),flush=True)
        if k=='eyes':D[k]['iris']=np.isin(d['pid'],[i for i,n in enumerate(d['names']) if re.search('(?i)iris|cornea',n)])
    D['s']=kw['h']/kw['ext'];D['cen']=kw['cen'];pickle.dump(D,open(f,'wb'),4)
