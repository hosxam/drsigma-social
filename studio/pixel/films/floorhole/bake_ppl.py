"""her: face, eyes, side bust (stiff neck), arms (one drifts down)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/floorhole')
import geope;from geope import *
import organ as O,time
D='/home/claude/px/vid/floorhole/a/';t0=time.time()
HJ=hx('120c26 20163e 30225a 443278 5a4698 7460b2 9080c8 aca0da c8c0ea e2deF6 ffffff'.lower());geope.TUc=hx('0a0818 141028 1e183c 2a2250 382e66 483c7a 5c5090 746aa6 928abe b4aed6 d8d4ec')
TU=hx('0a1c1a 143430 204c46 2e665c 408074 589a8c 76b2a2 98c8b8 bcdccf dcefe6 ffffff')
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.640)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0125*o*w;v[:,2]-=.003*o*w;return v
def nod(v,deg):
    y=v[:,1];w=np.clip((y-.60)/.10,0,1);w=w*w*(3-2*w);a=np.radians(deg)*w;dy,dz=v[:,1]-.655,v[:,2]+.055;o=v.copy();o[:,1]=.655+dy*np.cos(a)-dz*np.sin(a);o[:,2]=-.055+dy*np.sin(a)+dz*np.cos(a);return o
def arm(v,aL,aR):
    """turn each straight arm about its shoulder in the front plane; a = degrees upward"""
    v=v.copy();x,y,z=v.T.copy()
    for s,a in((1,aL),(-1,aR)):
        w=np.clip((x*s-np.interp(y,[-.1,.0,.05,.10,.15,.20,.25,.30,.35,.45,.55],[.33,.29,.27,.25,.226,.203,.183,.168,.158,.148,.140])+.004)/.028,0,1)*np.clip((.63-y)/.04,0,1)*(y>-.35);w=w*w*(3-2*w);r=np.radians(a)*w;dx=x*s-.155;dy=y-.555;X=.155+dx*np.cos(r)-dy*np.sin(r);Y=.555+dx*np.sin(r)+dy*np.cos(r);k=w>0;v[k,0]=(s*X)[k];v[k,1]=Y[k]
    return v
sl=lambda d:{k:v for k,v in d.items() if k!='pix'}
w=sys.argv[1:]
if 'face' in w:
    o=[]
    for q in(0,.35):
        d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],300,520,ext=.36,cen=(-.004,.690,0),yaw=8,pitch=0,aon=16,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print('f',time.time()-t0,flush=True)
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x')],300,520,ext=.2300,cen=(-.006,.752,0),yaw=0,pitch=0,aon=16,deform=lambda v,n:hijab(v,n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));pickle.dump(o,open(D+'face.pkl','wb'))
if 'side' in w:
    o=[]
    for i in range(6):
        g=16*i/5;F=lambda f:(lambda v:nod(f(v),g));d=sprite([(D+'skinp.glb','.','skin','skin',F(tuck)),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',F(drape))],300,520,ext=.62,cen=(0,.62,-.045),yaw=60,pitch=0,aon=12,aol=.05,edge=.006,deform=lambda v,n:nod(hijab(v,n),g) if n=='hijab' else v);o.append((d['im'],d['m'],d['pid'],d['P'].astype(np.float32)));print('s',time.time()-t0,flush=True)
    pickle.dump(o,open(D+'side.pkl','wb'))
if 'arm' in w:
    o=[]
    for i in range(9):
        q=i/8;F=lambda f:(lambda v:arm(f(v),lp_(0),lp_(q)));lp_=lambda q:38-52*q
        d=sprite([(D+'skinp.glb','.','skin','skin',F(tuck)),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',F(drape))],344,420,ext=1.98,cen=(0,.34,0),yaw=8,pitch=0,aon=10,aol=.06,edge=.012,deform=lambda v,n:hijab(v,n) if n=='hijab' else v);o.append((d['im'],d['m'],d['pid'],d['P'].astype(np.float32)));print('a',time.time()-t0,flush=True)
    pickle.dump(o,open(D+'arm.pkl','wb'))
