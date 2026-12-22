import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import pickle
OUT='/home/claude/px/vid/cdiff/assets_local/'
LI=np.array([-.5,-.62,.60])
def tube(sz,pts,rad,pal,line,seed=0,band=None,tex=.05):
    """3D-lit bent capsule. pts polyline px, rad fn(u). returns RGBA"""
    Y,X=np.mgrid[0:sz,0:sz].astype(float);d,u=polyd(X,Y,pts);R=rad(u) if callable(rad) else rad+0*u
    q=np.clip(d/R,0,1);h=np.sqrt(1-q*q)*R;h=np.where(d<R,h,0);gy,gx=np.gradient(np.where(d<R*.97,h,0));n=np.stack([-gx,-gy,np.ones_like(gx)*.9],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    df=np.clip(n@(LI/np.linalg.norm(LI)),0,1);HV=LI/np.linalg.norm(LI)+np.array([0,0,1]);HV/=np.linalg.norm(HV);sp=np.clip(n@HV,0,1)**26
    v=.10+.70*df+.42*sp+tex*noise(sz,sz,1.1,abs(seed))*.5
    if band is not None:v=band(X,Y,d/R,u,v)
    o=np.zeros((sz,sz,4),np.uint8);m=d<R;o[m,:3]=ramp(np.clip(v,0,.99),pal,.55)[m];o[m,3]=255;e=(d>=R)&(d<R+1.35);o[e,:3]=line;o[e,3]=255;return o
def over(a,b):
    k=b[...,3]>0;a=a.copy();a[k]=b[k];return a
PAL=dict(teal=hx('06343c 0d5a60 16868a 36b8ae 86e4d0 dcfff2'),gold=hx('4a2606 7e4a0c b87a18 e6ac38 fbd878 fff6cc'),lil=hx('2e1a56 4e3488 7a5cba a88ae0 d2bcf6 f8f0ff'),pink=hx('561434 8a2850 c04a76 ea7ea0 fab4c4 ffeef0'),green=hx('123a14 226426 40963a 74c456 b4e68a f2ffd4'),blue=hx('0c2456 184690 2c74cc 5aa6ee a2d6fc f0fcff'),
 cd=hx('2c0612 5a0a20 960f2c d42436 ff5c4a ffb088 fff0d0'))
LN=dict(teal=(2,16,22),gold=(28,12,2),lil=(16,6,32),pink=(32,4,18),green=(4,18,6),blue=(4,8,28),cd=(18,0,8))
def rodpts(c,L,a,bend,ph,n=9,wave=0.,k=1.):
    s=np.linspace(-1,1,n);x=s*L;y=bend*(s*s-.4)+wave*np.sin(s*math.pi*k+ph);ca,sa=math.cos(a),math.sin(a);return [(c+p*ca-q*sa,c+p*sa+q*ca) for p,q in zip(x,y)]
NA,NP=16,6
def bake(kind,sz=44,sc=1.,NA=NA):
    B=[]
    for ia in range(NA):
        a=ia/NA*2*math.pi;row=[]
        for ip in range(NP):
            ph=ip/NP*2*math.pi;c=sz/2;z=np.zeros((sz,sz,4),np.uint8)
            if kind=='teal':z=tube(sz,rodpts(c,9.5*sc,a,1.6*math.sin(ph)*sc,ph),5.2*sc,PAL['teal'],LN['teal'],ia)
            elif kind=='green':z=tube(sz,rodpts(c,7*sc,a,1.2*math.sin(ph)*sc,ph),lambda u:(6.6-1.6*np.sin(np.pi*u))*sc,PAL['green'],LN['green'],ia)
            elif kind=='gold':z=tube(sz,rodpts(c,14*sc,a,0,ph,22,3.4*sc,2.6),2.9*sc,PAL['gold'],LN['gold'],ia)
            elif kind=='blue':z=tube(sz,rodpts(c,11*sc,a,(4.6+1.2*math.sin(ph))*sc,ph),3.9*sc,PAL['blue'],LN['blue'],ia)
            elif kind=='lil':
                for j in(-1.5,-.5,.5,1.5):
                    x=c+(j*8.4*math.cos(a)-1.6*math.sin(j*1.6+ph)*math.sin(a))*sc;y=c+(j*8.4*math.sin(a)+1.6*math.sin(j*1.6+ph)*math.cos(a))*sc;z=over(z,tube(sz,[(x,y),(x+.01,y)],4.9*sc,PAL['lil'],LN['lil'],ia+int(j*2)))
            elif kind=='pink':
                for j in(-.5,.5):
                    x=c+j*9.6*math.cos(a)*sc;y=c+j*9.6*math.sin(a)*sc;z=over(z,tube(sz,[(x,y),(x+.01,y)],(5.8+.3*math.sin(ph+j))*sc,PAL['pink'],LN['pink'],ia+int(j*2)))
            elif kind=='cd':z=tube(sz,rodpts(c,14*sc,a,1.8*math.sin(ph)*sc,ph,11,1.*sc,1.6),lambda u:(5.0+2.0*np.exp(-((u-.93)/.10)**2))*sc,PAL['cd'],LN['cd'],ia,band=lambda X,Y,q,u,v:np.where((np.abs(u-.93)<.075)&(q<.55),.93,v-.12*((u*7%1)<.16)))
            elif kind=='cdn':z=tube(sz,rodpts(c,14*sc,a,1.8*math.sin(ph)*sc,ph,11,1.*sc,1.6),5.2*sc,PAL['cd'],LN['cd'],ia,band=lambda X,Y,q,u,v:v-.10*((u*7%1)<.10)+.05*np.sin(u*60))
            elif kind=='spore':
                P=hx('1a1420 3a3040 64566a 968698 ccbcc6 fff6ee');z=tube(sz,rodpts(c,4.6*sc,a,0,0),8.4*sc,P,(10,4,14),ia,band=lambda X,Y,q,u,v:np.where(q>.80,v*.65,np.where((q>.68),.05,v)));w=tube(sz,rodpts(c,3.0*sc,a,0,0),(3.0+.35*math.sin(ph))*sc,hx('5a0a20 a01430 e8344a ff7a5c ffd0a0 fffbe0'),(20,2,12),ia);z=over(z,w)
            row.append(z)
        B.append(row)
    return B
if __name__=='__main__':
    o={k:bake(k) for k in('teal','green','gold','blue','lil','pink')}
    o['cd']=bake('cd',52);o['spore']=bake('spore',40);o['cdbig']=bake('cd',110,2.3,8);
    # shadow/back versions
    for k in('teal','green','gold','blue','lil','pink'):
        o['b_'+k]=[[(lambda q:(q.__setitem__((slice(None),slice(None),slice(0,3)),(q[...,:3]*np.array([.34,.32,.46])+np.array([10,6,22])).astype(np.uint8)),q)[1])(z.copy()) for z in row] for row in o[k]]
    pickle.dump(o,open(OUT+'bugs.pkl','wb'))
    R=[]
    for k in('teal','green','gold','blue','lil','pink','cd','spore'):
        t=np.concatenate([np.pad(o[k][i][i%6],((0,52-o[k][i][0].shape[0]),(0,52-o[k][i][0].shape[1]),(0,0))) for i in range(0,16,2)],1);R.append(t)
    a=np.concatenate(R,0);im=np.where(a[...,3:]>0,a[...,:3],np.array([36,22,56],np.uint8)).astype(np.uint8);cv2.imwrite('/tmp/cd/bugs.png',cv2.resize(im[...,::-1],None,fx=3,fy=3,interpolation=0))
