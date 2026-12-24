"""our seventy-four year old (cobalt scarf, plum dress), her daughter, the eye doctor; hands with bread"""
import sys;sys.path.insert(0,'/home/claude/px/vid/hungryjaw')
import geope
from geope import *
from facepe import paint
from oldage import age
import time;t0=time.time();A_='/home/claude/px/vid/hungryjaw/a/';T_='/home/claude/px/vid/hungryjaw/t/'
CB=hx('060a26 0c1440 14225e 1e3482 2a4aa6 3c64c6 5a84dc 82a6ea aec8f4 d8e6fb ffffff');UN=hx('04101e 0a1e34 12304c 1c4666 2a5e80 3e7a9a 5c98b4 82b4ca aacede d2e6f0 ffffff')
PLM=hx('16061c 2a0c34 44164e 602468 7e3684 9a4e9c b66eb4 ce94cc e2bce0 f4e2f2 ffffff')
S1=hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff');S2=hx('240e0c 451c16 6a2e20 8e462e ac6242 c48058 da9e76 ecbc98 f8d8bc feeedc ffffff')
ROS=hx('2a0814 4a1024 70203a 963654 b85270 d0748e e298ac f0bccb f8dae2 fdf0f3 ffffff');MNT=hx('04201c 0a3a32 14584a 207864 329880 50b69c 7ccfb8 a8e2d0 cef0e4 ecfaf5 ffffff')
WHT=hx('2a3240 4a5668 6c7c90 90a2b4 b2c2d0 ccd8e2 e0e8ee eef3f6 f8fafb ffffff ffffff');TEA=hx('041e26 083642 105262 1a7084 288ea2 46aabc 72c4d2 a2dbe4 ccedf2 ecf9fb ffffff')
def shp(kind,j=0.,sx=0.):
    def f(v,n):
        v=np.array(v,float)
        if n=='tunic':return v
        y=v[:,1];w=np.clip((y-.60)/.05,0,1);X0=np.abs(v[:,0]+.006);fr=v[:,2]>-.05
        if kind=='old':
            q=np.exp(-((y-.690)/.018)**2)*np.exp(-((X0-.044)/.016)**2)*fr;v[:,1]-=.004*q;v[:,2]+=.003*q;ck=np.exp(-((y-.722)/.016)**2)*np.exp(-((X0-.040)/.014)**2)*fr;v[:,2]-=.005*ck
            if n=='VH_F_skin':
                k=np.clip((.6965-y)/.010,0,1)*np.clip((y-.640)/.02,0,1)*np.clip((v[:,2]+.055)/.05,0,1)*np.exp(-(X0/.062)**4);v[:,1]-=.0115*j*k;v[:,0]+=sx*k;v[:,2]-=.002*j*k
                b=np.exp(-((y-.712)/.017)**2)*np.exp(-((X0-.050)/.012)**2)*fr;v[:,2]+=.0036*(1-j)*b;v[:,0]+=np.sign(v[:,0]+.006)*.0025*(1-j)*b
        else:v[:,0]=(v[:,0]+.006)*(1-.045*w)-.006
        return v
    return f
def bust(kind,yaw,pitch,ext,cen,hj,un,tu,sk,j=0.,sx=0.,w=300,h=520,dots=None,aon=14):
    geope.TUc=un;g=shp(kind,j,sx);d=fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),(D+'tunic.glb','.',tu,'skin',drape)],w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,deform=lambda v,n:g(hijab(v,n),n)));P=d['P'].astype(float).copy()
    if dots is not None:
        k=d['pid']==1;th=np.arctan2(P[...,0],P[...,2]+.055);u=th*9.+P[...,1]*22;v=P[...,1]*62-th*2.;a,b=u-np.round(u),v-np.round(v);par=(np.round(u)+np.round(v))%2==0;r=np.hypot(a,b);q=k&par&(r<.26);L=(d['im']@np.array([.3,.59,.11]))/255.;hh,ww=q.shape;bb=np.tile(B8,(hh//8+1,ww//8+1))[:hh,:ww];p=dots;d['im'][q]=p[np.clip(np.floor(np.clip(L*1.25+.22,0,.99)*len(p)+bb*.8),0,len(p)-1).astype(int)][q]
    if kind!='old':P[...,0]=(P[...,0]+.006)/.955-.006
    print(kind,j,round(time.time()-t0,1),flush=True);return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32),view=d['view'],pid=d['pid'].astype(np.int8))
KW=dict(yaw=11,pitch=3,ext=.545,cen=(-.004,.640,0));IVD=hx('4a3a20 7a6434 a88c50 d0b478 ecd8a4 faeecc fffae8')
HERK=dict(hj=CB,un=UN,tu=PLM,sk=S1,dots=IVD)
def tst(d,f=lambda x:x,**k):
    a=paint(d['im'],d['P'],d['face'],**k);a=f(a);a[~d['m']]=(236,150,120);return a
if __name__=='__main__':
    w=sys.argv[1]
    if w=='her':
        o=[bust('old',j=j,sx=sx,**KW,**HERK) for j,sx in((0,0),(.5,.002),(1.,.0),(.5,-.002))];pickle.dump(o,open(A_+'her.pkl','wb'))
        cv2.imwrite(T_+'her.png',np.concatenate([tst(d,lambda a:age(a,d['P'],d['face']),o=e,worry=wo) for d,e,wo in((o[0],.75,.1),(o[2],.75,.1),(o[0],.35,1.))],1)[...,::-1])
    if w=='near':
        o=dict(near=bust('old',yaw=7,pitch=1,ext=.30,cen=(-.004,.722,0),**HERK),eye=bust('old',yaw=4,pitch=0,ext=.150,cen=(-.0425,.752,0),**HERK));pickle.dump(o,open(A_+'near.pkl','wb'));cv2.imwrite(T_+'near.png',np.concatenate([tst(d,lambda a:age(a,d['P'],d['face']),o=.75,worry=.3) for d in o.values()],1)[...,::-1])
    if w=='two':
        o=dict(dau=bust('y',yaw=-6,pitch=2,ext=.62,cen=(-.004,.60,0),hj=ROS,un=WHT,tu=MNT,sk=S2),doc=bust('y',yaw=-24,pitch=2,ext=.60,cen=(-.004,.64,0),hj=TEA,un=UN,tu=WHT,sk=S2));pickle.dump(o,open(A_+'two.pkl','wb'));cv2.imwrite(T_+'two.png',np.concatenate([tst(d,o=.95,worry=.1,smile=.4) for d in o.values()],1)[...,::-1])
