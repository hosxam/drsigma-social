"""everybody in slowwires: her (ice-blue scarf, plum dress), her sister (marigold scarf, moss dress), the doctor, a young man"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
import pset
from pset import *
import time;t0=time.time();HERE='/home/claude/px/vid/emptyfactory/'
SKH=hx('30120e 542418 7c3c28 a05a3c be7c58 d69a74 e8b892 f4d0ae fce4cc fff4e6 ffffff')
ICE=hx('16203c 263a60 3c5684 5876a4 7896bc 98b4d0 b6cee0 d2e2ee e8f2f8 f8fcff ffffff')
PLUM=hx('16061a 280c2e 3e1644 56225c 703274 8a488c a464a2 bc86b8 d4accf e8d0e4 f8eef6')
MARI=hx('3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff2d4 fffcf2')
MOSS=hx('061410 0c241c 143a2c 1e523c 2c6c4e 408662 5ca07c 80ba9a a8d2ba d0e8da f2faf4')
COAT=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff')
TEALH=hx('04161c 08262e 0e3a44 16505c 206a74 34868c 52a2a2 7abeb8 a6d8ce ceece2 f2fbf6')
WHO['H']=dict(sk=SKH,hj=ICE,dr=PLUM,sc=.95,sx=.78);WHO['F']=dict(sk=SKB,hj=MARI,dr=MOSS,sc=.98,sx=.80);WHO['B']=dict(WHO['B'])
def W(who,P,ph=None,amp=0.,sit=False):
    r,P=woman(who,P,ph,amp,sit=sit,extra=False);return [q[:4]+(q[4]+who,) for q in r],P
def walkp(q,x=0,z=0,ry=0,arm=1.,lean=0,**k):
    a=20*math.sin(2*math.pi*q)*arm;b=.012*abs(math.sin(2*math.pi*q));return dict(dict(root=(x,b,z),rroot=(0,ry,0),waist=(3,0,0),neck=(6,lean,0),shL=(a,0,-9),shR=(-a,0,9),elL=(-16,0,0),elR=(-16,0,0)),**k)
def litp(d,L0c,L1c,amb,k0=1.5,k1=1.6):
    """d with two lights -> flat picture, dithered steps"""
    e=d['e'];L0=np.minimum(d['PL'][0]*k0,1.3);L1=np.minimum(d['PL'][1]*k1,1.3);a=pal_(d,.14+.68*d['v']+.20*np.minimum(L0,1)+.16*L1);a=a*(np.array(amb)+q8(L0)*np.array(L0c)+q8(L1)*np.array(L1c));a[e]=a[e]*.12+np.array([14,8,22]);return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'])
DAWN=[((-3.4,2.6,2.6),4.4,.30),((3.0,1.6,-4.6),4.2,.12)]
def shot(parts,cam,w,h,faces=(),aon=10,pls=DAWN,L=((.50,.46,.44),(1.25,.78,.36),(.62,.58,.76))):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='fskin') if False else None
        nm=d['names'];d2=dict(d);d2['names']=['fskin' if n==who else 'skin' if n=='skin' else 'zz' for n in nm];paint(d2,**dict(dict(o=1.,mouth=0.,brow=.1,bd=who=='skin',gaze=0.,gy=0.),**kw),who='skin' if who=='skin' else 'fskin')
        if m is None:m,c=d2['ovm'].copy(),d2['ovc'].copy()
        else:k=d2['ovm'];m|=k;c[k]=d2['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    o=litp(d,*L[:2],L[2]);o['raw']=None;return o
def sv(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def look(L,f,k=1.6,bg=(150,140,80)):showim([dict(im=q['im'],m=q['m']) for q in L],'t/'+f,k,bg)
def khim(P,pal,nm):
    """scarf falling over shoulders and back"""
    P=dict(dict(sc=.98,sx=.88),**P)
    def f(u,v):
        a=(u-.5)*2*math.pi;sd=abs(math.sin(a));bk=max(0,-math.cos(a));lo=.47+.05*sd-.10*bk+.008*math.sin(u*44);y=lp(.668,lo,v);Y_=[.36,.45,.50,.54,.575,.60,.635,.67];rx=np.interp(y,Y_,[.238,.236,.228,.212,.182,.150,.108,.084]);rz=np.interp(y,Y_,[.182,.176,.170,.162,.146,.130,.112,.098]);g=v**.7;w=(.008*math.sin(a*7+y*40)+.005*math.sin(a*15-y*50))*g;q=.88;return ((rx+w)*math.copysign(sd**q,math.sin(a)),y,(rz+w)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.016)
    b=grid(f,130,40);v=np.asarray(b.vertices,float);Z=(0,0,0);return (trimesh.Trimesh(poser(dict(P,shL=Z,shR=Z,elL=Z,elR=Z))(v,'b_tee'),b.faces,process=False),v,pal,'cloth',nm)
def loose(P,ph,amp,pal,nm):
    """one long loose dress, shoulder to ankle"""
    ys=np.linspace(.640,-.86,94);th=np.linspace(0,2*np.pi,96,endpoint=False);R_=[]
    for y in ys:
        rx=np.interp(y,[-.86,-.4,0,.2,.35,.5,.56,.60,.64],[.300,.262,.226,.214,.206,.200,.182,.140,.05]);rz=np.interp(y,[-.86,-.4,0,.2,.4,.5,.56,.60,.64],[.250,.214,.182,.168,.158,.140,.120,.092,.05]);lo=ss_(np.array(y),.30,-.7);fold=(.016*np.sin(th*9+y*3)+.010*np.sin(th*17-y*5))*(lo+.15)
        x=(rx+fold)*np.sin(th);z=(rz+fold)*np.cos(th)-.015
        if ph is not None:s=np.sin(ph*2*np.pi);l2=ss_(np.array(y),.10,-.7);z=z+l2*amp*(.13*s*np.tanh(x*14)*np.where(np.cos(th)*s*np.sign(x)>0,1,.35)-.03)
        R_.append(np.stack([x,np.full_like(x,y),z],1))
    m=loft(R_);v=np.asarray(m.vertices);q=dict(P);q['neck']=(0,0,0)
    w=np.array(P.get('waist',(0,0,0)),float);u=v.copy();k=ss_(v[:,1],.0,.30)[:,None];j=np.array(J['waist']);u=u*(1-k)+((u-j)@rot(*w).T+j)*k
    return (trimesh.Trimesh(P['sc']*(u@rot(*P['rroot']).T)+np.array(P['root'],float),m.faces,process=False),v,pal,'cloth',nm)
def W(who,P,ph=None,amp=0.):
    """standing or walking woman"""
    w=WHO[who];P=dict(dict(sc=w['sc'],sx=w['sx'],twL=-70.,twR=70.,rroot=(0,0,0),root=(0,0,0)),**P);dr=w['dr']
    R=[pose('f_skin',P,w['sk'],'skin','fskin'+who),pose('f_hijab',P,w['hj'],'cloth','hijab'+who),armcut('h_skinc',P,w['sk'],'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,dr,'cloth',lambda c:c[:,1]>-9),khim(P,w['hj'],'khim'+who),loose(P,ph,amp,dr,'robe'+who)]
    m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>.515],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,dr,'cloth','yoke'))
    for s in(-1,1):
        k=math.sin((ph or 0)*2*math.pi)*s;lf=max(0,math.cos((ph or 0)*2*math.pi)*s);b=rbox(s*.085-.045,s*.085+.045,-.905+.05*lf*amp,-.845+.05*lf*amp,-.09+.17*k*amp,.15+.17*k*amp,.025,3);R.append((trimesh.Trimesh(P['sc']*(np.asarray(b.vertices)@rot(*P['rroot']).T)+np.array(P['root'],float),b.faces,process=False),None,PC['tyre'],'x','shoe'))
    return [q[:4]+(q[4] if q[4].endswith(who) else q[4]+who,) for q in R],P
def walkp(q,x=0,z=0,ry=0,arm=1.,lean=0,**k):
    a=15*math.sin(2*math.pi*q)*arm;b=.012*abs(math.sin(2*math.pi*q));return dict(dict(root=(x,b,z),rroot=(0,ry,0),waist=(2,0,0),neck=(8,lean,0),shL=(a,0,-13),shR=(-a,0,13),elL=(-14,0,0),elR=(-14,0,0)),**k)
