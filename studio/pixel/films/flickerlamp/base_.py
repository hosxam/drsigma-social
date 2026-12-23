"""shared bits for the bakes: palettes, layered light, her"""
from pset import *
import pset
from kit import noise
import kit as K_
HERE='/home/claude/px/vid/flickerlamp/';A_=HERE+'a/';t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
PK=dict(teal=hx('04101c 08202e 0c3240 124654 1a5c68 26747c 3c8e92 5ea8a6 88c2ba b6dcd0 e4f4ea'),ink=hx('060818 0c1028 141a3c 1e2650 2a3466 3a467c 505c92 6c78aa 8e98c0 b4bcd8 e0e4f0'),
 lav=hx('1c1830 302a4c 48406c 62588c 7e74a8 9a90c0 b4acd2 cac4e0 dedaec f0eef6 ffffff'),wine=hx('16040c 2c0814 460e1e 62162a 7e2236 9a3444 b44e58 cc7074 e09a96 f2c6be ffece6'),
 brass=P2['brass'],oak=hx('1a0c14 32181c 4e2824 6c3c2c 8a5436 a87044 c28e58 d8ac76 eaca9c f8e4c4 fff6e4'),cream=PC['cream'],white=PC['white'],steel=PC['grey'],green=PC['green'],red=PC['red'],blue=PC['blue'],
 cloth=hx('1c0814 360e1e 541628 742232 94323a b24a44 cc6a54 e08e6c f0b48e fad8b8 fff2de'),rust=P2['rust'],dark=PC['tyre'],must=P2['must'],moss=hx('08140c 122414 1e381e 2e4e2a 426638 5a8048 769a5e 96b47c b8cea0 dae6ca f6faee'))
SKO=hx('34180f 5a3022 824a34 a66850 c28468 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff'.replace('34180f','341a14'))
WHO['G']=dict(sk=SKO,hj=PK['lav'],dr=PK['moss'],sc=.92,sx=.78)
WP,HP=300,520
def lay(d,Ls):
    """Ls = {name:(light index or None, strength, colour, ambient colour)} -> dict of uint8 layers that add up"""
    e=d['e'];o={}
    for n,(i,g,c,amb) in Ls.items():
        L=np.zeros(d['v'].shape) if i is None else d['PL'][i]*g;a=pal_(d,.15+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.3))*np.array(c));a[e]=a[e]*.10+np.array([6,4,12])/len(Ls);o[n]=np.clip(a,0,255).astype(np.uint8)
    return o
def fmap(d,who='fskin'):
    """crop of the face with its rest coordinates, for live painting"""
    nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];k=(nm[d['pid']]==who);f=np.sqrt(((x+.004)/.066)**2+((y-.752)/.090)**2)<1.10;k&=f
    ys,xs=np.nonzero(k)
    if len(ys)<20:return None
    a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(o=(a,b,c,e),A=A[a:b,c:e].astype(np.float32),k=k[a:b,c:e],v=d['v'][a:b,c:e].astype(np.float32))
def pts(cam,**kw):return {k:tuple(float(q) for q in proj(cam,np.array([p],float),WP,HP)[0,:2]) for k,p in kw.items()}
def saveim(L,f,k=1.4):
    h=max(a.shape[0] for a in L);cv2.imwrite(HERE+'t/'+f,cv2.resize(np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in L],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
