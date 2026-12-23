"""real spleen, ribs, left kidney; the spleen can be normal (tucked behind the ribs) or swollen (tip out below them)"""
from people import *
import eschest as EC
from eschest import cages
CG=dict(EC.cages());EC_=[(n,m) for n,m in cages()]
O._C['cage']=EC_
SPL=hx('12041c 260a34 3c1250 56206e 72328c 8e48a6 a862bc c082ce d8a8e0 eed0f0 fff4ff')
KID='/home/claude/px/mesh/k1.glb';KP=hx('1a0606 340e0c 541a14 742a1e 92402c ac5a40 c47a5a d89c7c e8bea2 f4dec8 fff4e8')
SC0=np.array([.080,.385,-.040])
def spd(s,wob=0.,ph=0.):
    """s 0 normal .. 1 big. grows away from the diaphragm: down, forward, to the middle"""
    ax=np.array([-.10,-.62,.55]);ax/=np.linalg.norm(ax)
    def f(v,n=''):
        v=np.asarray(v,float);d=v-SC0;q=.74+.36*s;d=d*q;a=d@ax;low=sm((a+.03)/.10);d=d+np.outer(low*(.004+.020*s)-.008*(1-s),ax);d*=1+.04*s*low[:,None]
        if wob:d=d*(1+wob*np.sin(ph+a*28))[:,None]
        return SC0+d+np.array([0,.036*(1-s)-.004*s,-.010*(1-s)+.004*s])
    return f
def layers(P,cam,s=1.,org=True):
    """cage, spleen (kidney with it) with depth, for a posed body"""
    f=rigid(P);c=sprite([('cage','rib|cart|stern|clav|vert','bone','bone'),('cage','disc','cart','cartilage')],deform=f,**cam);g=spd(s)
    sp=sprite([('spleen','.',SPL,'lobe')],deform=lambda v,n:f(g(v)),**cam);return c,sp
def pz(d,P=False):
    R=d['view']['R'];o=dict(im=d['im'],m=d['m'],z=np.where(d['m'],(d['P']-d['view']['c'])@R.T[:,2],-9).astype(np.float32),view=d['view'])
    if P:o['P']=d['P'].astype(np.float16)
    return o
def comp(bg,c,sp,k=None):
    im=bg.copy();m=c['m']&~(sp['m']&(sp['z']>c['z']));q=sp['m']&~m;im[c['m']]=c['im'][c['m']];im[q]=sp['im'][q];return im
