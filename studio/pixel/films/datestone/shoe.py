"""real foot (mesh) inside a work shoe built as a solid: upper, insole, rubber sole, laces; can be sliced open; date stone"""
import sys;sys.path.insert(0,'/home/claude/px/vid/datestone')
from geo import *
from gfoot import FT
from skimage.measure import marching_cubes
from scipy.ndimage import distance_transform_edt as edt
A_='/home/claude/px/vid/datestone/a/';T_='/home/claude/px/vid/datestone/t/'
G=.0016;LO=np.array([.150,-.925,-.115]);N_=np.array([120,130,232])
STN=np.array([.203,-.8835,.134])
gx=[LO[i]+G*(np.arange(N_[i])+.5) for i in range(3)]
XX,YY,ZZ=np.meshgrid(*gx,indexing='ij')
def sd():
    f=A_+'sd.npy'
    if os.path.exists(f):return np.load(f)
    p=np.stack([XX,YY,ZZ],-1).reshape(-1,3);v=trimesh.Trimesh(FT.vertices,FT.faces,process=False);I=RayMeshIntersector(v)
    # inside = odd number of hits looking along x
    O_=np.stack([np.full(N_[1]*N_[2],LO[0]-.05),*[q.ravel() for q in np.meshgrid(gx[1],gx[2],indexing='ij')]],1)
    loc,ri,_=I.intersects_location(O_,np.tile([1.,0,0],(len(O_),1)),multiple_hits=True);oc=np.zeros(N_,int);iy,iz=np.unravel_index(ri,(N_[1],N_[2]));ix=np.clip(np.ceil((loc[:,0]-LO[0])/G-.5).astype(int),0,N_[0]-1);np.add.at(oc,(ix,iy,iz),1);oc=np.cumsum(oc,0)%2==1
    s=(edt(~oc)-edt(oc))*G;d=edt(~oc)*G<.013;c=(edt(d)*G-.013);s2=-np.where(d,c,-edt(~d)*G-.013)  # closing: joins the toes
    np.save(f,np.stack([s,s2]));return np.stack([s,s2])
def mc(f,cut=None):
    if cut is not None:f=np.maximum(f,(cut-XX))
    f=np.pad(f,1,constant_values=.02);v,F,_,_=marching_cubes(gaussian_filter(f,.8),0.);m=trimesh.Trimesh(v*G-G+LO+G/2,F[:,::-1],process=False)
    if m.volume<0:m.invert()
    return m
def build(cut=None):
    s,c=sd();c=gaussian_filter(c,3);toe=ss_(ZZ,.12,.21)
    out=c-.0085-.004*toe;inn=c-.0045-.004*toe;yo=np.interp(ZZ,[-.08,-.055,0,.030,.055,.075],[-.792,-.797,-.818,-.806,-.778,-.770])
    up=np.maximum.reduce([out,-inn,YY-yo,-.8885-YY])
    fp=np.minimum.reduce(np.where((YY<-.845)&(YY>-.88),out,.05).transpose(1,0,2))[:,None,:]+0*XX;fp=gaussian_filter(fp,(4,0,4))
    bot=-.9150+.0045*np.exp(-((ZZ-.045)/.022)**2)+.014*ss_(ZZ,.165,.235)**1.5;tr=.0016*(np.sin(ZZ*2*np.pi/.011)>.2)
    sole=np.maximum.reduce([fp-.0035-.002*np.sin(np.clip((YY+.915)/.026,0,1)*np.pi),YY+.8885,(bot+tr)-YY])
    ins=np.maximum.reduce([fp+.0030,YY+.8815-.004*np.exp(-((ZZ-.05)/.03)**2)*0,-.8885-YY,-(np.sqrt(((XX-STN[0])/.013)**2+((YY-STN[1])/.0062)**2+((ZZ-STN[2])/.0145)**2)-1)*.006])
    tong=np.maximum.reduce([np.abs(c-.0062)-.0022,YY-yo-.012,np.abs(XX-.243)-.021,.045-ZZ+.0*ZZ,-.84-YY])
    # stitched eyelet band
    L=[]
    for i,z in enumerate(np.linspace(.056,.108,5)):
        xs=np.linspace(-.024,.024,17);P=[]
        for x in xs:
            q=out[int((x+.243-LO[0])/G),:,int((z+.004*(x/.02)-LO[2])/G)];y=gx[1][np.flatnonzero(q<0).max()] if (q<0).any() else -.80;P.append((x+.243,y+.0022,z+.004*(x/.02)))
        P=np.array(P);P[:,1]=gaussian_filter(P[:,1],1.2,mode='nearest')
        if cut is not None:P=P[P[:,0]>cut]
        if len(P)>2:L+=[cyl(a,b,.0026,8) for a,b in zip(P,P[1:])]+[ball(p,.0026) for p in P]
    o=dict(up=mc(up,cut),sole=mc(sole,cut),ins=mc(ins,cut),tong=mc(tong,cut));o['lace']=cat(*L);return o
def stone():
    m=trimesh.creation.icosphere(4);v=np.asarray(m.vertices).copy();u=np.clip(v[:,2:],-.9999,.9999);v[:,:2]*=(1-np.abs(u)**2.5)[:]**.5/np.sqrt(1-u*u);v=v*np.array([.0058,.0058,.0140])*(1+.10*np.sin(9*v[:,2:])*0);a=np.arctan2(v[:,1],-v[:,0]);v[:,:2]*=(1-.30*np.exp(-(a/.24)**2))[:,None];return trimesh.Trimesh(v,m.faces,process=False)
PS=dict(lea=hx('1a0a0c 2e1214 48201c 663226 864832 a4623e bc7c4e d29a66 e6ba88 f4d8b0 fcf0d8'),rub=hx('2a2630 443e48 625a60 847a7a a69a94 c4b8ac dacfc0 ebe3d6 f6f2ea fffefa ffffff'),
 foam=hx('06302e 0c4a46 146660 20847a 38a294 5abeac 86d6c2 b0e8d6 d2f4e8 ecfcf6 ffffff'),lace=hx('3a2a10 5e4616 86661e ae8828 cea638 e6c250 f4d870 fce89a fff4c6 fffae4 ffffff'),
 stn=hx('1e0c08 38180e 542814 703a1c 8e5026 aa6a34 c48648 daa466 ecc48e f8e0b8 fff4dc'),jean=hx('080e28 0e1a42 162a62 203c84 2e52a4 4069be 5a84d2 7ca2e2 a2c0ee cadcf8 eef6ff'),
 skn=hx('200c10 3c1a1a 5c2c26 7c4432 9a5e42 b47a56 ca966e dcb088 eccaa6 f6dfc4 fff4e4'))
def dent(v,d=1.):
    v=np.asarray(v,float).copy();r=np.sqrt(((v[:,0]-STN[0])/.017)**2+((v[:,2]-STN[2])/.019)**2);k=ss_(v[:,1],-.856,-.874);v[:,1]+=d*.0062*np.exp(-r**2)*k;return v
def legm():
    ys=np.linspace(-.783,-.30,70);th=np.linspace(0,2*np.pi,64,endpoint=False);R=[];v=np.asarray(FT.vertices)
    for y in ys:
        q=v[np.abs(v[:,1]-y)<.008];x0,x1,z0,z1=q[:,0].min(),q[:,0].max(),q[:,2].min(),q[:,2].max();fl=.012+.008*np.exp(-(y+.783)/.05);w=.004*np.sin(y*75+2.4*np.sin(th))+.003*np.sin(th*5+y*20);R.append(np.stack([(x0+x1)/2+((x1-x0)/2+fl+w)*np.sin(th),np.full(64,y),(z0+z1)/2+((z1-z0)/2+fl+w)*np.cos(th)],1))
    return loft(R)
def parts(cut=None,foot=True,d=1.,st=True):
    o=build(cut);P=[(o['up'],None,PS['lea'],'gloss','up'),(o['sole'],None,PS['rub'],'x','sole'),(o['ins'],None,PS['foam'],'x','ins'),(o['tong'],None,PS['lea'],'x','tong'),(o['lace'],None,PS['lace'],'x','lace')]
    if foot:v=dent(FT.vertices,d);P+=[(trimesh.Trimesh(v,FT.faces,process=False),None,PS['skn'],'skin','foot'),(legm(),None,PS['jean'],'cloth','leg')]
    if st:m=stone();P.append((trimesh.Trimesh(np.asarray(m.vertices)*1.30+STN+np.array([-.004,0.0,0]),m.faces,process=False),None,PS['stn'],'gloss','stone'))
    return P
if __name__=='__main__':
    t0=time.time();C=camera(90,7,720,(.23,-.80,.06));c2=dict(C,R=nview(-90,7));o=[]
    for P,cm_ in((parts(.206),C),(parts(None,False,0,False),c2),(parts(.206),c2)):
        d=render(P,cm_,300,260,aon=8,aol=.06,edge=.004);o.append((d['im'],d['m']));print(time.time()-t0)
    show(o,T_+'shoe.png',2)
