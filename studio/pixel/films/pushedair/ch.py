"""chest geometry of an earlier film (real HRA meshes), new three-quarter camera from his right"""
import sys;sys.path.insert(0,'/home/claude/px/vid/tension')
from geo import *
import pickle,time,geo as _g;_cap=_g._cap
A_='/home/claude/px/vid/pushedair/a/';T_='/home/claude/px/vid/pushedair/t/'
BK=[('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')];FR=[('cage','ribfront|stern|clav','bone','bone'),('cage','cartfront','cart','cartilage')]
AIRL=[('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('larynx','thyroid|cricoid','cart','cartilage')]
def lungpal(k):return (P_['lung']*(1-.62*k)+P_['lungsick']*.62*k).astype(np.uint8)
def pk(d):return (d['im'],d['m'],d['z'] if 'z' in d else d['P'][...,2])
def cp(d,V):
    """crop + depth along the camera"""
    m=d['m'];ys,xs=np.nonzero(m)
    if not len(ys):return (0,0,d['im'][:1,:1],m[:1,:1],np.zeros((1,1)))
    s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));z=(np.asarray(d['P'])@V)[s];return (int(ys.min()),int(xs.min()),d['im'][s].copy(),m[s].copy(),np.where(m[s],z,-9).astype(np.float32))
DX=lambda C:organ.nview(C['yaw'],C['pitch'])
def pr(C,q):q=(np.asarray(q,float)-np.array(C['cen']))@DX(C).T;s=C['h']/C['ext'];return np.stack([q[...,0]*s+C['w']/2,C['h']/2-q[...,1]*s],-1)
def spr(L,C,df=None):return cp(sprite(L,deform=df,**C),DX(C)[2]) if df else cp(sprite(L,**C),DX(C)[2])
def layers(C,k,s,b,q,ph=.0,pin=None,lp_=None,only=None,arch=1):
    """dict of cropped layers for lung collapse k, shove s, breath b, heart emptiness q"""
    o={};w=lambda n:only is None or n in only
    if w('back'):o['back']=spr(BK,C,lambda v,n:cagebr(v,b))
    if w('front'):o['front']=spr(FR,C,lambda v,n:cagebr(v,b))
    if w('rl'):o['rl']=spr([('lung','(?i)right.*segment',lungpal(k),'lung')],C,lambda v,n:shift(rlung(v,k,b*(1-.8*k)),s*.55,'air'))
    if w('ll'):o['ll']=spr([('lung','(?i)left.*segment|lingul.*segment','lung','lung')],C,lambda v,n:llung(v,s,b))
    if w('dia'):organ._C['dia']=diaph(max(s,.4*k),b);o['dia']=spr([('dia','.',MUS,'tube')],C)
    if w('air'):o['air']=spr(AIRL,C,lambda v,n:shift(v,s,'air'))
    if w('ijv'):organ._C['ijv']=ijv(s);o['ijv']=spr([('ijv','.','vein','wet')],C)
    if w('ht'):
        im,m,_=heartim(ph,q,C,s=s,pin=pin,aon=C['aon']);P=_cap.get('P');o['ht']=cp(dict(im=im,m=m,P=P),DX(C)[2])
    return o
_o=hrt.cast
def _c2(*a):
    r=_o(*a);_cap['P']=np.asarray(r[3]);return r
hrt.cast=_c2
def comp(o,h=520,w=300,bg=(40,20,44),order=('back','dia','ll','rl','air','ijv','ht','front')):
    im=np.zeros((h,w,3),np.uint8);im[:]=bg;z=np.full((h,w),-8.)
    for n in order:
        if n not in o:continue
        y,x,a,m,d=o[n];s=(slice(y,y+m.shape[0]),slice(x,x+m.shape[1]));k=m&(d>z[s]);im[s][k]=a[k];z[s][k]=d[k]
    return im
