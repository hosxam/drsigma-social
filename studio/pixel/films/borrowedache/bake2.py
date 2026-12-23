import sys;sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from anat import *
import facepe
t0=time.time();A=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def px(d,P):q=(np.asarray(P,float)-d['view']['c'])@d['view']['R'].T;return np.stack([q[...,0]*d['view']['s']+d['view']['w']/2,d['view']['h']/2-q[...,1]*d['view']['s']],-1).astype(np.float32)
BACK=[('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')]
def cr(d):
    ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=d['im'][a:b,c:e],m=d['m'][a:b,c:e],o=(int(c),int(a)))
if 'long' in A:
    L=dict(w=440,h=760,ext=.76,cen=(.03,.615,0),yaw=0,pitch=0);HM=lambda v,n:HJB(v,n) if n=='hijab' else v;o={}
    geope.TUc=IVO;d=sprite([('skh','.',SKA,'skin'),('hijab','.',IVO,'skin'),(A_+'tunic.glb','.',TEA,'skin',drape)],aon=16,deform=HM,**L);geope.fix(d,d['names'][0]);d['im']=facepe.paint(d['im'],d['P'].astype(float),d['face'],o=.95,worry=.7,gaze=(.05,-.05));o['skin']=pz(d);o['skin']['N']=None
    o['cage']=pz(sprite([('cage','rib|cart|stern|clav|vert','bone','bone'),('cage','disc','cart','cartilage')],aon=12,**L));o['spl']=pz(sprite([('spleen','.',SPL,'lobe')],aon=16,**L));o['back']=pz(sprite(BACK,aon=12,**L));print('b',time.time()-t0,flush=True)
    o['dome']=[]
    for i in range(6):
        b=.5-.5*np.cos(i/6*2*np.pi);reg('dome',[('dome',dome(b))]);e=spl_(edgeline(b),120,8);reg('edge',[('edge',tube(e,.0030,.0030,8))]);d=sprite([('dome','.',DOM,'tube'),('edge','.',MUS[3:],'tube'),('spleen','.',SPL,'lobe',spv(b))],aon=10,gain=1.12,**L);q=cr(d);q['e']=px(d,e);o['dome'].append(q)
    d=sprite([('phren','.',GOLD,'wet')],aon=6,**L);o['phr']=cr(d);o['pts']={k:px(d,v) for k,v in dict(phr=PHR,sho=SHO,hub=HUB,root=np.array(ROOT)).items()};d=sprite([('shon','.',GOLD,'wet')],aon=6,**L);o['sho']=cr(d)
    o['brain']=cr(sprite([('brain','.','brain','brain')],aon=16,**L));o['heart']=[]
    for i in range(8):a,m,z=heartim(i/8,0,L,s=0,pin=0,aon=6);o['heart'].append(cr(dict(im=a,m=m)))
    dump('long',o)
if 'close' in A:
    L=dict(w=300,h=520,ext=.27,cen=(.070,.385,0),yaw=0,pitch=0);o={};o['back']=cr(sprite(BACK+[('/home/claude/px/mesh/k1.glb','capsule|outer_cortex',hx('1a0606 340e0c 541a14 742a1e 92402c ac5a40 c47a5a d89c7c e8bea2 f4dec8 fff4e8'),'wet')],aon=14,**L));o['fr']=[]
    for i in range(12):
        b=.5-.5*np.cos(i/12*2*np.pi);reg('dome',[('dome',dome(b))]);e=spl_(edgeline(b),120,8);reg('edge',[('edge',tube(e,.0030,.0030,10))]);d=sprite([('dome','.',DOM,'tube'),('edge','.',MUS[3:],'tube'),('spleen','.',SPL,'lobe',spv(b))],aon=12,gain=1.12,**L);nm=np.array(d['names']+['']);q=cr(d);x,y=q['o'];h,w=q['m'].shape;s=(slice(y,y+h),slice(x,x+w));q['sp']=np.char.find(nm[d['pid']][s],'spleen')>=0;q['e']=px(d,e);q['P']=(d['P'][s]-np.array([0,-.016*b,0])).astype(np.float16);q['b']=b;o['fr'].append(q);print(i,time.time()-t0,flush=True)
    o['ribs']=cr(sprite([('cage','ribfrontL|cartfrontL','bone','bone')],aon=12,**L));dump('close',o)
if 'big' in A:
    L=dict(w=300,h=520,ext=.205,cen=(.082,.372,-.02),yaw=0,pitch=0);o=[]
    for i in range(12):
        d=sprite([('spleen','.',SPL,'lobe',spv(0,1.,i/12*2*np.pi))],aon=16,**L);r=sprite([('spleen','.',SPL,'lobe')],aon=0 or 1,**L) if 0 else None;q=cr(d);x,y=q['o'];h,w=q['m'].shape;q['P']=d['P'][y:y+h,x:x+w].astype(np.float16);o.append(q)
    dump('big',o)
if 'show' in A:
    o=pickle.load(open(A_+'long.pkl','rb'));C=pickle.load(open(A_+'close.pkl','rb'));B=pickle.load(open(A_+'big.pkl','rb'));I=[]
    def pa(im,q):x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']]
    a=np.full((760,440,3),20,np.uint8);a[o['skin']['m']]=o['skin']['im'][o['skin']['m']];I.append(a);a=np.full((760,440,3),20,np.uint8);a[o['back']['m']]=o['back']['im'][o['back']['m']];pa(a,o['dome'][0]);pa(a,o['heart'][0]);pa(a,o['phr']);pa(a,o['sho']);pa(a,o['brain']);I.append(a)
    for i in(0,6):a=np.full((760,300,3),20,np.uint8);pa(a,C['back']);pa(a,C['fr'][i]);I.append(a)
    a=np.full((760,300,3),20,np.uint8);pa(a,C['back']);pa(a,C['fr'][0]);pa(a,C['ribs']);I.append(a)
    a=np.full((760,300,3),20,np.uint8);pa(a,B[0]);I.append(a);cv2.imwrite(T_+'a2.png',np.concatenate(I,1)[...,::-1])
