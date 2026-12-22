"""long glass body for the ride, back of the calf, lungs with their arteries"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/pe')
from geochest import *
import organ
D='/home/claude/px/vid/pe/a/';t0=time.time()
def curve(P,n=60,s=2.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1),(s,0),mode='nearest')
# deep veins of the left leg, drawn as tubes inside the skin (veins with slight valve bulges)
FEM=curve([(.036,.105,.024),(.047,.075,.034),(.060,.045,.036),(.078,.0,.030),(.088,-.10,.020),(.098,-.20,.000),(.112,-.30,-.030),(.132,-.36,-.052),(.142,-.42,-.062),(.146,-.475,-.069)],90)
PT1=curve([(.146,-.450,-.066),(.142,-.50,-.078),(.140,-.58,-.092),(.146,-.66,-.096),(.150,-.74,-.092),(.140,-.80,-.080)],70)
PT2=curve([(.146,-.455,-.066),(.158,-.50,-.080),(.172,-.58,-.092),(.178,-.66,-.098),(.184,-.74,-.096),(.188,-.80,-.088)],70)
AT=curve([(.146,-.455,-.066),(.166,-.485,-.050),(.170,-.56,-.052),(.172,-.68,-.056),(.168,-.79,-.050)],50)
SO=[curve([(.143,-.52,-.080),(.128,-.56,-.100),(.124,-.62,-.108)],24),curve([(.166,-.54,-.086),(.182,-.58,-.104),(.186,-.64,-.108)],24),curve([(.143,-.60,-.094),(.158,-.64,-.108),(.160,-.70,-.108)],24)]
def bul(P,r,k=9):u=np.linspace(0,k*2*np.pi,len(P));return r*(1+.16*np.maximum(0,np.sin(u))**3)
def legv(s=1):
    o=[('femv',tube(FEM,bul(FEM,.0072),bul(FEM,.0072),14)),('ptv',tube(PT1,bul(PT1,.0074),bul(PT1,.0074),12)),('perv',tube(PT2,bul(PT2,.0070),bul(PT2,.0070),12)),('atv',tube(AT,bul(AT,.0056),bul(AT,.0056),12))]+[('solv',tube(P,np.linspace(.0060,.0034,24),np.linspace(.0060,.0034,24),10)) for P in SO]
    return o
def mir(L):
    o=[]
    for n,m in L:
        v=np.asarray(m.vertices)*[-1,1,1];o.append((n+'m',trimesh.Trimesh(v,np.asarray(m.faces)[:,::-1],process=False)))
    return o
organ._C['legv']=legv()+mir(legv())
kn=[(n,m) for n,m in organ._load('knee') if len(m.faces)>800];
FIB=curve([(.186,-.435,-.052),(.190,-.50,-.062),(.196,-.62,-.070),(.202,-.74,-.074),(.206,-.83,-.076)],40);fb=[('fibula',tube(FIB,np.r_[.010,.008,np.full(34,.0056),.007,.009,.010,.009],np.r_[.010,.008,np.full(34,.0056),.007,.009,.010,.009],12))]
organ._C['legb']=kn+fb+mir(kn+fb)
BV='/home/claude/px/mesh/bv.glb';VEN=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 aec6e6 d0e0f2 eaf4fb ffffff');PUL=hx('160a28 2a1546 402468 5a388a 7650a6 926ebe ae90d2 c8b2e2 dfd0f0 f2eafa ffffff')
_bv=organ._load(BV);V1='VH_M_(common_iliac_vein|external_iliac_vein|inferior_vena|renal_vein)'
fs=lambda v:np.stack([v[:,0]*1.0,v[:,1]*1.045-.005,v[:,2]],1)   # her skin on the shared bone frame
_sk=fs(np.asarray(organ._load('skinf')[0][1].vertices));_tb=np.concatenate([np.asarray(m.vertices) for n,m in organ._load('knee') if len(m.faces)>800]+[np.asarray(fb[0][1].vertices)])
_yy=np.linspace(-.84,-.04,41);_dx=[];_dz=[]
for y in _yy:
    a=_sk[(np.abs(_sk[:,1]-y)<.012)&(_sk[:,0]>.004)&(_sk[:,0]<.26)];b=_tb[np.abs(_tb[:,1]-y)<.03];_dx.append((a[:,0].min()+a[:,0].max())/2-(b[:,0].min()+b[:,0].max())/2);_dz.append((a[:,2].min()+a[:,2].max())/2-(b[:,2].min()+b[:,2].max())/2)
_ax=gaussian_filter(np.array([(lambda a:(a[:,0].min()+a[:,0].max())/2)(_sk[(np.abs(_sk[:,1]-y)<.012)&(_sk[:,0]>.004)&(_sk[:,0]<.26)]) for y in _yy]),2,mode='nearest')
_dx=gaussian_filter(np.array(_dx),2,mode='nearest');_dz=gaussian_filter(np.array(_dz),2,mode='nearest');print(_dx.round(3)[::5],_dz.round(3)[::5])
def fit(v,n=''):
    v=v.copy();y=v[:,1];s=np.sign(v[:,0]);w=np.clip((-.03-y)/.39,0,1);k=np.interp(-.42,_yy,_dx);d=np.where(y>-.42,w*k,np.interp(y,_yy,_dx));q=np.clip((-.42-y)/.12,0,1)
    if n[:4] not in('VH_M','fibu'):
        ax=np.interp(y,_yy,_ax)*s;v[:,0]=np.where(y<-.42,ax+(v[:,0]+s*d-ax)*(1-.34*q),v[:,0]+s*d)
    else:v[:,0]+=s*d
    return v
def pk(d):return dict(im=d['im'],m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16),view=d['view'])
if 'long' in sys.argv:
    L=dict(w=460,h=1300,ext=1.46,cen=(.035,-.10,0),yaw=0,pitch=0);o={}
    o['skin']=pk(sprite([('skinf','.','skin','skin',fs)],aon=1,**L));print('skin',time.time()-t0,flush=True)
    o['bone']=pk(sprite([('legb','.','bone','bone',lambda v:fit(v,'VH_M')),('pelvis','(?i)compact|sacrum|coccyx','bone','bone'),('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')],aon=8,aol=.04,**L));print('bone',time.time()-t0,flush=True)
    o['vein']=pk(sprite([('legv','.',VEN,'wet',fit),(BV,V1,VEN,'wet')],aon=8,**L))
    o['aorta']=pk(sprite([(BV,'descending_aorta','artery','wet')],aon=6,**L))
    pickle.dump(dict(FEM=fit(FEM),PT1=fit(PT1)),open(D+'paths.pkl','wb'))
    if os.path.exists(D+'long.pkl'):q=pickle.load(open(D+'long.pkl','rb'));o['lung'],o['heart']=q['lung'],q['heart'];pickle.dump(o,open(D+'long.pkl','wb'));o=None
if 'long0' in sys.argv:
    o['lung']=pk(sprite([('lung','(?i)segment','lung','lung')],aon=8,**L));print('lung',time.time()-t0,flush=True)
    c=dict(w=460,h=1300,ext=1.46,cen=(.035,-.10,0),yaw=0,pitch=0);o['heart']=[]
    for i in range(6):
        a,m,z=heartim(i/6,0,c,s=0,pin=0,aon=5);ys,xs=np.nonzero(m);s_=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o['heart'].append((ys.min(),xs.min(),a[s_],m[s_]))
    pickle.dump(o,open(D+'long.pkl','wb'));print('long',time.time()-t0,flush=True)
if 'calf' in sys.argv:
    L=dict(w=300,h=520,ext=.50,cen=(.150,-.600,-.05),yaw=180,pitch=0);o={}
    o['skin']=pk(sprite([('skinf','.','skin','skin',fs)],aon=10,aol=.05,**L));o['bone']=pk(sprite([('legb','[^m]$','bone','bone',lambda v:fit(v,'VH_M'))],aon=10,**L));o['vein']=pk(sprite([('legv','[^m]$',VEN,'wet',fit)],aon=10,**L));pickle.dump(o,open(D+'calf.pkl','wb'));print('calf',time.time()-t0)

if 'fulls' in sys.argv:
    L=dict(w=760,h=1560,ext=1560/(1300/1.46),cen=(.035,-.83+.5*1560/(1300/1.46),0),yaw=0,pitch=0);pickle.dump(pk(sprite([('skinf','.','skin','skin',fs),('hijab','.','skin','skin',fs)],aon=1,**L)),open(D+'fulls.pkl','wb'))
