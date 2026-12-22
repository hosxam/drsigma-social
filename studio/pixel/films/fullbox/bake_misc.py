import time,os,sys;t0=time.time()
sys.path.insert(0,'/home/claude/px/vid/fullbox')
from geope import *
import geope
A_='/home/claude/px/vid/fullbox/a/'
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
HJ=hx('2e1604 4e2a08 744410 9a6218 bc8226 d8a23c ecbe5c f8d684 fdeab0 fff7da ffffff');GN=hx('0c1230 16204a 243266 364884 4c62a2 667ebc 859bd0 a6b8e0 c6d3ee e2eaf8 ffffff')
geope.TUc=hx('14060e 26101a 3c1a28 54263a 6e344c 884560 a25a76 b8748c cc92a4 e0b4c0 f2d8de')
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.640)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0125*o*w;v[:,2]-=.003*o*w;return v
which=sys.argv[1:]
if 'face' in which:
    o=[]
    for q in(0,.4,1.):
        d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.36,cen=(-.004,.690,0),yaw=0,pitch=0,aon=14,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)))
    dump('face',o)
if 'glass' in which:
    from skin import vn
    def tube(P,r,n=14):
        P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))]);F=[]
        for j in range(len(P)-1):
            for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[[p,q,p+n],[q,q+n,p+n]]
        return trimesh.Trimesh(V,np.array(F),process=False)
    def spl(P,n=60):
        from scipy.interpolate import CubicSpline
        P=np.array(P,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(u,P)(np.linspace(0,u[-1],n))
    up=lambda v:v+np.array([0,-.044,-.004])
    JV=spl([(.034,.742,-.030),(.040,.700,-.026),(.040,.650,-.018),(.034,.600,-.004),(.018,.562,.012),(.010,.530,.020)]);CA=spl([(.030,.742,-.018),(.032,.700,-.008),(.030,.650,-.002),(.024,.600,.012),(.012,.560,.022)])
    O._C['jv']=[('jv',tube(JV,.0098))];O._C['ca']=[('ca',tube(CA,.0056))]
    k=dict(w=300,h=520,ext=.70,cen=(0,.640,-.01),yaw=90,pitch=0,aol=.03);o={}
    H_=lambda v,n:hijab(v,n) if n=='hijab' else v
    s=sprite([(D+'skinp.glb','.','skin','skin',tuck),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],deform=H_,aon=8,**k);o['skin']=dict(im=s['im'],m=s['m'],P=s['P'].astype(np.float32))
    for n,l in(('brain',[('brain','.','brain','brain',up)]),('jv',[('jv','.','vein','wet')]),('ca',[('ca','.','artery','wet')]),('lung',[('lung','(?i)segment','lung','lung',lambda v:v+np.array([0,-.02,0]))])):d=sprite(l,aon=10,**k);o[n]=dict(im=d['im'],m=d['m'])
    o['JV']=np.stack(d['pix'](JV),1);o['CA']=np.stack(d['pix'](CA),1)
    try:
        from geochest import heartim
    except Exception as e:print(e)
    dump('glass',o)
    im=np.full((520,300,3),18,np.uint8);im[o['skin']['m']]=(o['skin']['im'][o['skin']['m']]*.4).astype(np.uint8)
    for n in('lung','brain','ca','jv'):im[o[n]['m']]=o[n]['im'][o[n]['m']]
    cv2.imwrite('/home/claude/px/vid/fullbox/t/g.png',np.concatenate([o['skin']['im'],im],1)[...,::-1])
