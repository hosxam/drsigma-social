"""shared bits: palettes, thin arms, lighting"""
import sys;sys.path.insert(0,'/home/claude/px/vid/halfsentence')
from geo import *
import geo as G_
OUT='/home/claude/px/vid/halfsentence/a/';TT_='/home/claude/px/vid/halfsentence/t/'
BBt=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
K=dict(rose=hx('2a0c1c 48182e 6a2a44 8e4260 ae5e7a c67c92 d899a8 e6b4bc f1cdd0 f9e3e2 fff5f2'),
 blush=hx('3a1420 5c2432 823c48 a85a60 c67a7a dc9a94 ecb8ac f5d0c2 fbe3d6 fff2ea ffffff'),
 plum=hx('14081a 220f2c 341a40 482856 5e3a6c 765084 90699c ab87b4 c6a8cc dfcbe2 f5ecf6'),
 bottle=hx('04140e 08241a 0e382a 144e3a 1c664c 288062 3c9a7a 5eb296 8accb4 bae2d2 e8f6f0'),
 butter=hx('3a2404 604008 8c6210 b4861e d4a834 eac552 f6da78 fce9a2 fff4c8 fffae4 ffffff'),
 navy=hx('080c20 101834 1a264c 263866 344e82 48679c 6284b4 84a4ca acc4de d4e2f0 f6fafe'),
 gown=hx('26385a 3a5078 546c94 7089ae 8ea6c6 acc0d8 c6d6e6 dce7f1 eef4f9 fbfdff ffffff'),
 linen=hx('3a2c3c 5a4a5c 7c6a7c 9e8c9c baa9b6 d2c4cc e4d9dd f1e9ea faf5f4 ffffff ffffff'),
 steel=hx('1a1826 2c2c40 42445c 5c607a 7a8098 98a0b4 b4bccc ced5e0 e4e9f0 f6f8fb ffffff'),
 dark=hx('06060c 0c0c16 141420 1e1e2c 28283a 343448 424258 54546c 6a6a82 868698 a8a8b6'),
 cob=hx('1c1420 2c2030 402f44 564258 6e586c 867082 9e8a98 b6a4ae ccbec4 e2d8da f6f0ee'),
 brass=hx('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff0c8 fffae8 ffffff'),
 grey=hx('2a2830 45434c 615f68 7d7b84 98969e b1b0b6 c8c7cb dcdbdd ecebec f8f8f8 ffffff'),
 bag=hx('4a2c02 74480a a06a10 c88e1c e4b02e f4cc48 fcdf70 ffed9e fff7cc ffffee ffffff'),
 sky=hx('5a86a8 6e9cba 86b2ca 9ec6d8 b6d8e4 cce6ec e0f1f2 f0f9f7 fbfefc ffffff ffffff'),
 black=hx('040408 0a0a12 12121c 1a1a28 242436 303046 3e3e58 50506c 686884 8888a0 b0b0c0'))
_ax=np.array([.11,-.24,0]);_ax/=np.linalg.norm(_ax)
def thin(v,k):
    """arm wasting: soft tissue closes on the bone line; k 0 normal .. 1 wasted. rest coordinates"""
    v=np.array(v,float);arm=(np.abs(v[:,0])>armb(v[:,1])-.015)&(v[:,1]>-.12)&(v[:,1]<.60);S0=np.asarray(RAW['h_skinc'].vertices)
    for s in(1,-1):
        sj=np.array([.185*s,.555,-.03]);ax=_ax*[s,1,1];kk=arm&(v[:,0]*s>0);p=v[kk];u=(p-sj)@ax
        a0=(np.abs(S0[:,0])>armb(S0[:,1])-.015)&(S0[:,1]>-.12)&(S0[:,1]<.60)&(S0[:,0]*s>0);P0=S0[a0];u0=(P0-sj)@ax;us=np.linspace(.05,.52,16);C=np.array([ (lambda q:(q.min(0)+q.max(0))/2)(P0[np.abs(u0-x)<.022]-sj-(u0[np.abs(u0-x)<.022])[:,None]*ax) for x in us]);C=gaussian_filter(C,(1.2,0),mode='nearest')
        c=np.stack([np.interp(u,us,C[:,i]) for i in range(3)],1);r=p-sj-u[:,None]*ax-c
        f=np.interp(u,[.0,.04,.09,.20,.255,.285,.34,.42,.50,.53],[1,.86,.54,.47,.70,.72,.52,.66,.92,1]);f=1-(1-f)*k;v[kk]=sj+u[:,None]*ax+c+r*f[:,None]
    return v
def tpose(n,P,pal,st,name=None,k=1.):
    m=RAW[n];v0=np.asarray(m.vertices,float);v=thin(v0,k);return (trimesh.Trimesh(poser(P)(v,n),m.faces,process=False),v0,pal,st,name or n)
def lay(d,amb,cols,g=None,dark=(16,8,20)):
    """ambient + coloured point lights (order of pls)"""
    v=d['v'];im=np.zeros(v.shape+(3,));bb=BBt(*v.shape);L=sum(np.minimum(p*q,1.2) for p,q in zip(d['PL'],g or [1.6]*len(d['PL'])));sh=.30+.55*v+.20*np.minimum(L,1)
    for i,pl in enumerate(d['pal']):
        k=d['pid']==i
        if k.any():im[k]=pl[np.clip(np.floor(np.clip(sh[k],0,.999)*len(pl)+bb[k]*.8),0,len(pl)-1).astype(int)]
    G=np.array(amb)*np.ones(3);T=np.zeros(im.shape)+G
    for p,c,q in zip(d['PL'],cols,g or [1.6]*len(cols)):l=np.clip(np.floor(np.minimum(p*q,1.25)*9+bb*.95+.5)/9,0,None);T=T+l[...,None]*np.array(c)
    im=im*T;im[d['e']]=dark
    return np.clip(im,0,255).astype(np.uint8)
def save(n,o):pickle.dump(o,open(OUT+n+'.pkl','wb'));print('saved',n,flush=True)
def shw(f,*L,k=2):
    o=[]
    for a in L:
        if isinstance(a,dict):b=a['im'].copy();b[~a['m']]=(120,110,130);a=b
        o.append(a)
    h=max(a.shape[0] for a in o);o=[np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in o];cv2.imwrite(TT_+f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def pick(d,*ns):
    nm=np.array(d['names']+['']);return np.isin(nm[d['pid']],ns)
