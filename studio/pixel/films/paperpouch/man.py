"""our patient: grey hair, plum shirt, stone trousers. poses + CT ring + front torso in the colon's own frame"""
import sys,time;sys.path.insert(0,'/home/claude/px/vid/paperpouch')
from body import *
HERE='/home/claude/px/vid/paperpouch/'
PLUM=hx('14060e 260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98 f0c6c0 fff0ea');STONE=hx('1c1a1e 34323a 504e58 6e6c76 8c8a92 a8a6ac c0bec2 d6d4d6 e8e6e6 f6f4f2 ffffff')
WHT=hx('2c3244 4c5468 70788c 949cae b4bac8 ced2dc e2e4ea f0f1f4 fafafc ffffff ffffff');GREY=hx('121218 1c1c24 2a2a32 3a3a44 4a4a54 5c5c66 6e6e78 82828c 9898a0 b0b0b8 c8c8ce')
SKL=(P_['skin'].astype(float)*.80+P_['skindark']*.20).astype(np.uint8)
O._C['h_shoe']=[('h_shoe',shell(lambda c:(c[:,1]<-.80),.013,10))]
def _sh(v):return .010+.027*(1-ss_(v[:,1],.02,.20))*(~isarm(v))
O._C['h_shirt']=[('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.36))|((~isarm(c))&(c[:,1]>.02)&(c[:,1]<.70)&((np.hypot(c[:,0],(c[:,2]+.022)*.9)>.070+.012*(c[:,2]>0))|(c[:,1]<.585))),_sh,6))]
LAY=[('h_skinc','.',SKL,'skin'),('h_hair','.',GREY,'skin'),('h_brow','.',hx('121016 1a181e 221f26 2a272e 332f37 3c3840 454149 504c54 5c5860 6a666e 7a767e'),'x'),('h_trou','.',STONE,'bone'),('h_shoe','.',WHT,'bone'),('h_shirt','.',PLUM,'bone')]
def rest(d,P):
    g=lambda k:np.array(P.get(k,(0,0,0)),float);X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));j=np.array(J['waist']);return (X-j)@rot(*g('waist'))+j
def dress(d,P):
    """thin cream stripes and a button line on the shirt"""
    X=rest(d,P);nm=np.array(d['names']+['']);k=nm[d['pid']]=='h_shirt';im=d['im'];px=1/d['view']['s'];x,y,z=X[...,0],X[...,1],X[...,2];ar=np.abs(x)>armb(y)
    if px<.006:
        q=np.where(ar,np.abs(x),y);f=(q/.040)%1;s=k&(f<max(.13,px*1.0/.040));im[s]=np.clip(im[s]*.45+np.array([246,214,176])*.55*(im[s].mean(-1,keepdims=True)/110).clip(.35,1.3),0,255).astype(np.uint8)
    return d
def shot(P,L=LAY,**kw):
    d=dress(face(sprite(L,deform=lambda v,n:poser(P)(v,n) if n[:2]=='h_' else v,**kw),P),P);return {a:d[a] for a in('im','m','view','pid','names')}
def lerp(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
ST=dict(shL=(2,0,-13),shR=(2,0,13),elL=(-12,0,0),elR=(-12,0,0),neck=(3,0,0))
PA=dict(waist=(16,0,-5),neck=(16,0,-4),shL=(16,-8,-20),elL=(-78,-52,0),shR=(-4,0,12),elR=(-30,0,0))
PB=dict(PA,waist=(21,0,-7),neck=(22,4,-6))

def lathe(prof,n=72,sq=0.):
    V=[];F=[]
    for r,z in prof:
        for a in np.linspace(0,2*np.pi,n,endpoint=False):
            e=(np.abs(np.cos(a))**4+np.abs(np.sin(a))**4)**(-.25) if r>.45 else 1;V.append((r*np.cos(a)*(1+(e-1)*sq),r*np.sin(a)*(1+(e-1)*sq),z))
    for j in range(len(prof)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
def box(a,b):
    a,b=np.array(a),np.array(b);m=trimesh.creation.box(extents=b-a);m=trimesh.Trimesh(m.vertices+(a+b)/2,m.faces,process=False);return m.subdivide().subdivide()
CREA=hx('2e2620 4e443a 72665a 968a7a b4a896 ccc2b0 e0d8c8 eee8dc f8f4ec fffefa ffffff');AMB=hx('2a1000 5a2600 8a4000 b85c04 dc7e10 f49e28 ffbc4a ffd47a ffe8ae fff6dc ffffff');BLK_=hx('0a0c14 141824 20283a 303c54 445470 5c6e8c 7a8ca8 9caabf c0cad8 e0e6ee ffffff')
LY=dict(rroot=(-90,0,0),root=(0,0,0),shL=(0,0,-4),shR=(0,0,4),elL=(-6,0,0),elR=(-6,0,0),neck=(4,0,0))
def ct():
    """he lies still, the ring glides down over him"""
    o=[]
    for i in range(12):
        z=.62-.80*i/11.      # ring position: from beyond the head to the belly (head is at -z)
        z=-1.02+1.02*i/11.
        g=lambda p:[(r,q+z) for r,q in p]
        O._C['ct_g']=[('ct_g',lathe(g([(.36,-.17),(.40,-.21),(.74,-.21),(.82,-.14),(.82,.14),(.74,.21),(.40,.21),(.36,.17),(.36,-.17)]),72,.35))];O._C['ct_r']=[('ct_r',lathe(g([(.405,.212),(.425,.224),(.455,.224),(.475,.212)])))]
        O._C['ct_t']=[('ct_t',box((-.22,-.235,-1.15),(.22,-.185,1.05)))];O._C['ct_b']=[('ct_b',box((-.16,-1.02,.55),(.16,-.24,1.0)))];O._C['ct_f']=[('ct_f',box((-.60,-1.02,z-.18),(.60,-.70,z+.18)))]
        P=dict(LY,root=(0,-.06,0));lay=[('ct_g','.',CREA,'cartilage'),('ct_f','.',CREA,'cartilage'),('ct_r','.',AMB,'x'),('ct_t','.',BLK_,'cartilage'),('ct_b','.',CREA,'cartilage')]
        d=shot(P,LAY+lay,cen=(0,-.08,.02),ext=2.50,w=360,h=380,yaw=-58,pitch=17,aol=.12,aon=14);o.append({k:d[k] for k in('im','m')})
    return o
if __name__=='__main__':
    w=sys.argv[1:]
    TO=dict(w=300,h=520,ext=.70,cen=(.012,.262,.03),yaw=0,pitch=0)
    HID=dict(ST,shL=(30,0,-62),elL=(-20,0,0),shR=(4,0,10),neck=(0,0,0))
    if 'torso' in w:
        o=dict(shirt=shot(HID,aol=.08,aon=18,**TO),shirt2=shot(ST,aol=.08,aon=18,**TO));t=lambda d:{a:d[a] for a in('im','m','view')}
        o['colon']=t(sprite([('colon','.','colon','haustra')],aon=20,**TO));o['pel']=t(sprite([('pelvis','compact|sacrum|coccyx','bone','bone')],aon=14,**TO));o['sig']=t(sprite([('colon','sigmoid','inflamed','haustra')],aon=14,**TO))
        pickle.dump(o,open(HERE+'a/torso.pkl','wb'));show(o.values(),HERE+'t/torso.png',k=1)
    if 'top' in w:
        o=[shot(dict(neck=(-2+n,0,3*n),shL=(0,0,-13-a),shR=(0,0,13+a),elL=(-22,0,0),elR=(-22,0,0)),w=300,h=520,ext=1.10,cen=(0,.40,.03),yaw=0,pitch=0,aol=.08,aon=18) for n,a in((0,0),(2,1),(5,2))];pickle.dump(o,open(HERE+'a/top.pkl','wb'));show(o,HERE+'t/top.png',k=1)
    if 'ct' in w:o=ct();pickle.dump(o,open(HERE+'a/ct.pkl','wb'));show([o[0],o[5],o[8],o[11]],HERE+'t/ct.png',k=1)
