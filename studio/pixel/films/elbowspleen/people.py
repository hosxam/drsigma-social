"""two clothed footballers, one body frame each, ray traced together"""
import sys;sys.path.insert(0,'/home/claude/px/vid/elbowspleen')
from esbody import *
import math,time
from PIL import Image,ImageDraw,ImageFont
A_=HERE+'a/';T_=HERE+'t/'
ORG=hx('3a0e02 6a1e02 9a3404 c84e06 ec6c0c fc8a1c ffa63a ffc060 ffd890 ffecc4 ffffff')
BLU_=hx('060c2a 0c1846 142868 1e3c90 2c56b8 4274d6 6494ea 8cb2f4 b6d0fa dce8fe ffffff')
NVY=hx('060a18 0c1430 162248 203262 2e4680 42609e 5e7cb8 829cce a8bce0 d0dcf0 f4f8ff')
RSK=(P_['skin'].astype(float)*.12+P_['skindark']*.88).astype(np.uint8);RSK2=(P_['skin'].astype(float)*.8+P_['skindark']*.2).astype(np.uint8)
HAIR2=hx('0a0504 160a06 24120a 341a0e 462414 58301c 6c3e26 845034 a06a48 bc8a66 dcb490')
def kit(sk,sh,so,bo,hair=HAIR,trim=WHT,trou=None):
    L=[('h_skink','.',sk,'skin'),('h_hair','.',hair,'skin'),('h_brow','.',hair,'x')]
    if trou is None:L+=[('h_shorts','.',WHT,'smooth'),('h_sock','.',so,'smooth'),('h_band','.',trim,'x')]
    else:L+=[('h_trou','.',trou,'smooth')]
    return L+[('h_boot','.',bo,'smooth'),('h_shirt','.',sh,'smooth'),('h_cuff','.',trim,'x'),('h_under','.',sh,'smooth'),('h_coll','.',trim,'x')]
CY_=hx('032a34 064654 0a6678 10889c 1caac0 3cc8da 70e0ea a4f0f4 d0fafa f0ffff ffffff')
HERO=kit(TAN,ORG,NVY,CY_);RIV=kit(RSK,BLU_,BLU_,LIME,HAIR);MATE=kit(RSK2,ORG,NVY,LIME,HAIR2);HTRK=kit(TAN,ORG,NVY,WHT,trou=NVY)
V_={n:np.asarray(O._C[n][0][1].vertices,float)[::7] for n in('h_skinc','h_boot','h_shorts','h_shirt','h_hair')}
FL=-.93
def gr(P,up=0.):
    P=dict(P);r=np.array(P.get('root',(0,0,0)),float);f=poser(P);lo=min(f(V_[n],n)[:,1].min() for n in V_);r[1]-=lo-FL-up;P['root']=r;return P
def rigid(P):
    """trunk contents follow waist + root"""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);W_=rot(*g('waist'));R0=rot(*g('rroot'));j=np.array(J['waist']);return lambda v,n='':(((np.asarray(v,float)-j)@W_.T+j)@R0.T)+g('root')
def unrigid(P):
    g=lambda k:np.array(P.get(k,(0,0,0)),float);W_=rot(*g('waist'));R0=rot(*g('rroot'));j=np.array(J['waist']);return lambda X:(((X-g('root'))@R0)-j)@W_+j
_I=Image.new('L',(46,40));ImageDraw.Draw(_I).text((23,20),'17',font=ImageFont.truetype('/home/claude/px/vt.ttf',48),fill=255,anchor='mm');N17=np.array(_I)>90
_ys,_xs=np.nonzero(N17);N17=N17[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1]
def number(d,P,k):
    X=unrigid(P)(d['P'].astype(float));h,w=N17.shape;u=(X[...,0]+.058)/.116;v=(.455-X[...,1])/.135;q=k&(X[...,2]>.03)&(u>0)&(u<1)&(v>0)&(v<1);i=np.clip((v*h).astype(int),0,h-1);j=np.clip((u*w).astype(int),0,w-1);q&=N17[i,j];d['im'][q]=np.clip(d['im'][q]*.25+np.array([255,252,244])*.75,0,255).astype(np.uint8)
def shot(ppl,extra=(),num=None,**cam):
    """ppl = [(layers,pose),...]"""
    LL=[];fs={}
    for i,(L_,P) in enumerate(ppl):
        f=poser(P)
        for (n,rx,p,s) in L_:
            s='skin' if s=='smooth' and n!='h_boot' else s
            nn='p%d_'%i+n;m=O._C[n][0][1];O._C[nn]=[(nn,trimesh.Trimesh(f(np.asarray(m.vertices,float),n),m.faces,process=False))];LL.append((nn,rx,p,s))
    LL+=list(extra);d=sprite(LL,**cam);nm=d['names'];
    for i,(L_,P) in enumerate(ppl):
        e=dict(d);e['names']=[n[3:] if n.startswith('p%d_'%i) else 'zz' for n in nm];face(e,P)
        if i==0:d['own']=np.isin(np.array(nm+[''])[d['pid']],[n for n in nm if n.startswith('p0_')])
        if num==i:number(d,P,np.isin(np.array(nm+[''])[d['pid']],['p%d_h_shirt'%i,'p%d_h_under'%i]))
    return d
def sm(k):k=np.clip(k,0,1);return k*k*(3-2*k)
def Lp(a,b,k):
    z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in set(a)|set(b)}
def crp(d):
    ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=d['im'][a:b,c:e].copy(),m=d['m'][a:b,c:e].copy(),o=(int(c),int(a)),view=d['view'],**({'own':d['own'][a:b,c:e]} if 'own' in d else {}))
def contact(ds,f,bg=(120,190,200),n=8,sc=1):
    z=[]
    for d in ds:a=d['im'].copy();a[~d['m']]=bg;z.append(a)
    while len(z)%n:z.append(z[0]*0)
    cv2.imwrite(f,cv2.resize(np.concatenate([np.concatenate(z[i:i+n],1) for i in range(0,len(z),n)],0)[...,::-1],None,fx=sc,fy=sc,interpolation=0))
# ---- the duel in the air
def hero(k):
    """k 0..1: still rising .. top"""
    a=dict(rroot=(-4,0,5),waist=(-3,0,3),neck=(-16,-8,0),hipL=(-14,0,4),hipR=(4,0,-4),knL=(34,0,0),knR=(52,0,0),anL=(38,0,0),anR=(42,0,0),shL=(-10,0,34),shR=(-16,0,-30),elL=(-62,0,0),elR=(-62,0,0))
    b=dict(rroot=(-7,0,7),waist=(-5,0,4),neck=(-24,-10,0),hipL=(-34,0,6),hipR=(10,0,-6),knL=(66,0,0),knR=(84,0,0),anL=(42,0,0),anR=(46,0,0),shL=(-12,0,68),shR=(-26,0,-46),elL=(-78,0,0),elR=(-70,0,0))
    p=Lp(a,b,k);p['root']=np.array([-.30,.02+.20*sm(k),0]);return p
def rival(k,e):
    """e: elbow swing 0 folded in front .. 1 out at the ribs"""
    a=dict(rroot=(-3,0,-3),waist=(-3,-10,-2),neck=(-16,8,0),hipL=(6,0,4),hipR=(-16,0,-4),knL=(50,0,0),knR=(36,0,0),anL=(42,0,0),anR=(38,0,0),shL=(-24,0,26),elL=(-60,0,0))
    b=dict(rroot=(-6,0,-5),waist=(-4,14,-3),neck=(-24,4,0),hipL=(12,0,6),hipR=(-30,0,-6),knL=(80,0,0),knR=(60,0,0),anL=(46,0,0),anR=(42,0,0),shL=(-34,0,40),elL=(-70,0,0))
    p=Lp(a,b,k);p['shR']=np.array([lp_(-66,-4,e),lp_(20,0,e),lp_(-6,-66,e)]);p['elR']=np.array([lp_(-104,-135,e),0,lp_(0,-42,e)]);p['root']=np.array([lp_(.40,.255,e),-.17+.15*sm(k),lp_(-.02,.0,e)]);return p
lp_=lambda a,b,k:a+(b-a)*k

def reg(n,m):O._C[n]=[(n,m)]
_hv=np.asarray(O._C['h_skinc'][0][1].vertices,float)
def handc(P,s):
    k=(_hv[:,0]*s>.38)&(_hv[:,1]<.075)&(_hv[:,1]>-.03);v=np.concatenate([_hv[k],_hv[k]]);return poser(P)(v,'h_skinc')[:k.sum()].mean(0)
WHTP=hx('4a4e5c 6a7080 8c93a2 aeb5c2 cbd0da dfe3ea eef0f4 f8f9fb ffffff ffffff ffffff')
OJ=hx('4a1a02 7a2e02 a84604 d06006 ee7c0c fc961e ffac3c ffc264 ffd892 ffeec8 ffffff');LEAF=hx('06200c 0c3414 144c1c 206826 348634 50a248 74bc64 9ed68a c8ecb4 e8f8dc ffffff')
def plate(c,r=.205,rx=0.):
    a=np.linspace(0,np.pi*2,48,endpoint=False);R=[]
    for q,y in((.0,0),(.6,0),(.8,.006),(1.,.022),(1.0,.016),(.78,-.006),(.55,-.012),(0.,-.012)):R.append(np.stack([np.cos(a)*r*q,np.full(48,y),np.sin(a)*r*q],1)[::-1])
    p=loft(R);p.fix_normals();o=[];le=[]
    B=[(0,0,0)]+[(.082*np.cos(i*np.pi/3+.3),0,.082*np.sin(i*np.pi/3+.3)) for i in range(6)]+[(.045*np.cos(i*2.094+.8),.062,.045*np.sin(i*2.094+.8)) for i in range(3)]+[(0,.118,0)]
    for i,b in enumerate(B):s=trimesh.creation.icosphere(3,.0405);s.apply_scale([1,.95,1]);s.apply_translation(np.array(b)+[0,.044,0]);o.append(s)
    M=rot(rx);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@M.T+c,m.faces,process=False)
    reg('plate',f(p));reg('orng',f(trimesh.util.concatenate(o)));return [('plate','.',WHTP,'smooth'),('orng','.',OJ,'smooth')]
def walk(p):
    s=math.sin(2*np.pi*p);c=math.cos(2*np.pi*p);h=lambda q:-20*math.sin(2*np.pi*q)-2;k=lambda q:6+44*max(0,math.cos(2*np.pi*q-.35))**1.6*(1 if 1 else 0)
    P=dict(rroot=(2,0,1.5*c),waist=(2,4*s,0),neck=(2,-3*s,0),hipL=(h(p),0,0),hipR=(h(p+.5),0,0),knL=(k(p),0,0),knR=(k(p+.5),0,0),anL=(6*s,0,0),anR=(-6*s,0,0),shL=(-26,-27,-22),shR=(-26,27,22),elL=(-62,0,-4),elR=(-62,0,4));return gr(P)
SITU=dict(waist=(4,0,0),neck=(-2,10,0),hipL=(-84,0,4),hipR=(-84,0,-4),knL=(82,0,0),knR=(86,0,0),shL=(-20,-20,-16),shR=(-20,20,16),elL=(-58,0,0),elR=(-58,0,0))
SLMP=dict(waist=(40,6,-7),neck=(26,4,-6),hipL=(-82,0,5),hipR=(-86,0,-3),knL=(80,0,0),knR=(74,0,0),shL=(0,-66,-12),shR=(4,60,10),elL=(-96,0,0),elR=(-98,0,0))
def jug(p):
    """right foot taps the ball up once per cycle"""
    k=max(0,math.sin(2*np.pi*p))**1.3;s=math.sin(2*np.pi*p+.5);P=dict(rroot=(-2,0,-3*k),waist=(5+3*k,-6*k,0),neck=(16-8*k,0,0),hipL=(-4,0,0),hipR=(-6-46*k,0,-4),knL=(10,0,0),knR=(12+34*k,0,0),anR=(6-4*k,0,0),shL=(-8-16*k,0,24+16*k),shR=(6+10*k,0,-22-12*k),elL=(-38,0,0),elR=(-34,0,0));return gr(P)
