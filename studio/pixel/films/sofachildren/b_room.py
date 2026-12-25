"""quiet room at night: mother in the armchair, girl leaning forward on her lap, doorway, team"""
from place import *
import time;t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
AMB=(.80,.74,.92)
Q.update(lav=hx('140a26 20123a 301e52 42306c 584686 705e9e 8a7ab4 a698c8 c2b8da dcd6ea f2eefa'),must=hx('2a1404 48240a 6c3a10 925418 b47022 d08e34 e4aa50 f2c474 fadb9e fdeecb fffaee'),teal=hx('0a2c34 0e3c44 125058 1a686e 24827f 36a29e 62c4b8 98dece ccf0e4 f0fcf6 ffffff'),moon=hx('b08a40 e0bc68 f6dc94 fdf0c4 fffbe8'),rug=hx('1a0a20 301434 4c224a 6c3460 8c4a74 a86488 c2829e d6a2b4 e6c0cc f2dce2 fcf4f4'),emer=hx('04160e 08281a 0e3e2a 18583e 267454 3a906c 58aa86 7ec2a2 a6d8c0 ccead8 f0faf4'))
SEAT=-.50
MR=np.array([.02,SEAT+.10,-.38]);YW=34
MP=dict(LAP,rroot=(0,YW,0),root=tuple(MR),waist=(2,0,0),neck=(16,8,0),hipL=(-84,0,-11),hipR=(-84,0,11),shL=(-30,0,-12),shR=(-30,0,12),elL=(-44,-30,0),elR=(-44,30,0))
_o=rot(0,YW,0)@np.array([0,.125,.26]);GR=MR+_o
GP=dict(rroot=(0,YW,0),root=tuple(GR),hipL=(-82,0,-9),hipR=(-82,0,9),knL=(70,0,0),knR=(76,0,0),waist=(32,0,0),neck=(-30,0,0),shL=(-52,0,-7),shR=(-52,0,7),elL=(-6,0,0),elR=(-6,0,0))
GU=dict(GP,waist=(4,0,0),neck=(6,0,0),shL=(-22,0,-8),shR=(-22,0,8),elL=(-30,-20,0),elR=(-30,20,0))
def armchair():
    R0=rot(0,YW,0);T=np.array([MR[0],0,MR[2]]);f=lambda m:trimesh.Trimesh(m.vertices@R0.T+T,m.faces,process=False)
    c=[rbox(-.30,.30,SEAT-.16,SEAT+.02,-.20,.36,.06,5),rbox(-.36,.36,SEAT-.10,SEAT+.66,-.36,-.17,.09,5),rbox(-.47,-.29,SEAT-.24,SEAT+.20,-.26,.36,.08,5),rbox(.29,.47,SEAT-.24,SEAT+.20,-.26,.36,.08,5),rbox(-.40,.40,SEAT-.27,SEAT-.12,-.28,.34,.04,4)]
    l=[cyl((a,SEAT-.24,b),(a*1.05,FL,b*1.1),.026) for a in(-.38,.38) for b in(-.26,.30)];return [(f(cat(*c)),None,Q['must'],'cloth','chair'),(f(cat(*l)),None,Q['wood'],'wood','legs')]
def girl4(P,**k):return kid(P,'teal','navy',puff=True,sc=.54,**k)
def mom(P):return seated(P,'ivory','rug')
ED2=(-1.30,-.52,1.10)
def room(door=True):
    L=bwall(None,ED2);P=shellroom([],L,'lav','rug','wood');x0,x1,DY=ED2
    P.append((cat(BX(x0-.06,x0,FL,DY+.06,ZB-.09,ZB+.03),BX(x1,x1+.06,FL,DY+.06,ZB-.09,ZB+.03),BX(x0-.06,x1+.06,DY,DY+.06,ZB-.09,ZB+.03)),None,Q['cream'],'x','dframe'))
    P.append((flat(cyl((-.05,FL,-.05),(-.05,FL+.014,-.05),.92,60)),None,Q['emer'],'cloth','rug'));P.append((flat(cyl((-.05,FL+.010,-.05),(-.05,FL+.030,-.05),.74,60)),None,Q['ivory'],'cloth','rug2'));P.append((flat(cyl((-.05,FL+.010,-.05),(-.05,FL+.046,-.05),.60,60)),None,Q['emer'],'cloth','rug3'))
    # floor lamp, side table with a cup, mural moon
    lx,lz=.86,-.86;P.append((cat(cyl((lx,FL,lz),(lx,.86,lz),.018),cyl((lx,FL,lz),(lx,FL+.03,lz),.15,30)),None,Q['steel'],'gloss','pole'));th=np.linspace(0,2*np.pi,40,endpoint=False);P.append((loft([np.stack([lx+r*np.sin(th),np.full(40,y),lz+r*np.cos(th)],1) for r,y in((.21,.78),(.13,1.10))]),None,Q['moon'],'flatc','shade'))
    P.append((cyl((.30,1.32,ZB),(.30,1.32,ZB+.014),.24,44),None,Q['moon'],'flatc','moon'));P.append((cyl((.40,1.40,ZB+.002),(.40,1.40,ZB+.018),.20,44),None,Q['lav'][3:],'wall','moon2'))
    r=np.random.default_rng(3);P.append((cat(*[ball((x,y,ZB+.01),(s,s,.012)) for x,y,s in((-.25,1.62,.022),(.02,1.18,.018),(.78,1.60,.024),(1.05,1.30,.018),(.62,1.12,.014),(-.32,1.24,.016))]),None,Q['moon'],'flatc','stars'))
    # soft toys box
    P.append((rbox(.92,1.30,FL,FL+.26,-.55,-.25,.03,4),None,Q['coral'],'cloth','box'));P.append((cat(ball((1.02,FL+.34,-.42),(.10,.11,.10)),ball((.96,FL+.45,-.42),(.035,.035,.025)),ball((1.08,FL+.45,-.42),(.035,.035,.025))),None,Q['sand'],'cloth','bear'));P.append((ball((1.20,FL+.31,-.36),(.085,.085,.085)),None,Q['aqua'],'gloss','ball'));return P+armchair()
RC=camera(-6,11,205,(-.10,-.02,-.3));MC=camera(-6,8,372,(.10,.00,-.2))
def LT(d):return dict(im=light(d,amb=AMB,lit=np.zeros_like(d['m'])),m=d['m'],z=d['z'].astype(np.float32),pid=d['pid'].astype(np.int8),A=d['A'].astype(np.float32),names=d['names'])
def lamp(im,X,m,lx=.86,ly=.94,lz=-.70):
    """warm pool of the floor lamp"""
    d=np.sqrt((X[...,0]-lx)**2+(X[...,1]-ly)**2+(X[...,2]-lz)**2);k=np.clip(1.30-d/1.55,0,1)*m;k=np.floor(k*6+np.tile(B8,(66,38))[:520,:300]+.5)/6;g=im.astype(float);return np.clip(g*(1+k[...,None]*np.array([.62,.42,.10]))+k[...,None]*np.array([26,14,0]),0,255).astype(np.uint8)
def rnd(parts,cam,mom_=1,girl=None):
    d=render(parts,cam,aon=20,aol=.25);d=faceit(d,who='fskin') if mom_ else d
    d=faceit(d,**(girl or {}));r=LT(d);r['im']=lamp(r['im'],d['X'],d['m']);return r
def pack(r):
    ys,xs=np.nonzero(r['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=r['im'][a:b,c:e],m=r['m'][a:b,c:e],z=r['z'][a:b,c:e],o=(c,a))
def pair(cam,G,M,g):return rnd(mom(M)+girl4(G),cam,1,g)
if __name__=='__main__':
    if sys.argv[1]=='t':
        o=[]
        for cam in(RC,MC):
            r=rnd(room()+mom(MP)+girl4(GP),cam,1,dict(red=1,mouth=.6));o.append((r['im'],r['m']))
        show(o,'/home/claude/px/vid/sofachildren/ref/r.png',2);print(time.time()-t0)
