"""eight kinds of people for the sports hall: standing, tossing, sitting on their chair. small (hall) and mid size"""
import sys;sys.path.insert(0,'/home/claude/px/vid/fiveheads')
from bk_base import *
CL=dict(coral=PK['coral'],teal=hx('04181c 08282e 0e3e44 16565c 227076 348a8c 50a4a2 78bcb6 a4d6cc ceebe2 f0faf6'),mus=PK['butter'],ink=hx('0a0c1e 121630 1c2246 2a325e 3c4678 525e92 6e7aac 8e9ac4 b2bcda d6dcee f6f8fe'),
 plum=PK['plum'],sage=PK['sage'],ivo=PK['ivory'],sky=hx('0a1c34 12305a 1c4880 2c62a2 447ebe 6298d2 86b2e2 aacaee ccdff6 e6f0fc ffffff'),brick=hx('240a08 401410 60221a 823426 a24a36 bc644a d08264 e2a284 f0c4aa fae2d2 fff6ee'),grey=PC['grey'])
SKC=hx('1c0a08 32160e 4c2618 683824 844e34 9e6648 b68060 cc9c7c e0ba9c f0d8c0 fcf0e4')
Q.update({'c_'+k:v for k,v in CL.items()})
# kind, skin, top, second colour (hijab / trousers), size
LK_=[('w',SKB,'teal','coral',.95),('m',SKA,'mus','ink',1.02),('w',SKA,'plum','ivo',.94),('m',SKB,'coral','ink',1.03),('w',SKC,'sky','mus',.96),('m',SKC,'sage','grey',1.0),('w',SKB,'brick','sky',.93),('m',SKA,'sky','plum',.99)]
def who(i,P,sit):
    k,sk,a,b,sc=LK_[i]
    if k=='w':
        WHO['z']=dict(sk=sk,hj=CL[b],dr=CL[a],sc=sc,sx=.80);L,_=woman('z',P,sit=sit,extra=False);return L,P
    P=dict(P,sc=sc);return man(P,'c_'+a,'c_'+b,skin=sk),P
ST=dict(root=(0,0,0),shL=(2,0,-9),shR=(2,0,9),elL=(-14,0,0),elR=(-14,0,0),neck=(2,0,0),hipL=(0,0,-2),hipR=(0,0,2))
RD=dict(ST,shR=(-16,0,8),elR=(-74,0,0),neck=(12,-6,0))
UP=dict(ST,shR=(-46,0,12),elR=(-84,0,0),neck=(-14,-4,0))
SI=dict(S_,root=(0,-.36,-.16),shL=(-24,0,-5),shR=(-24,0,5),elL=(-40,0,0),elR=(-40,0,0),neck=(6,0,0),waist=(3,0,0))
def seat(z=-.36):x=0;return [(cat(rbox(x-.26,x+.26,-.47,-.40,z-.10,z+.42,.03,3),rbox(x-.25,x+.25,-.16,.20,z-.17,z-.11,.03,3)),None,CL['ink'][2:],'gloss','seat'),(cat(*[cyl((x+a,F,z+b),(x+a,-.44,z+b),.018,8) for a in(-.22,.22) for b in(-.08,.38)],*[cyl((x+a,-.44,z-.14),(x+a,.0,z-.14),.018,8) for a in(-.2,.2)]),None,PC['grey'],'gloss','legs')]
def shot(L,cam,w,h,aon,P=None,**f):
    names=[q[4] for q in L];wn='fskin' if 'fskin' in names else 'skin'
    d=render(L,cam,w=w,h=h,aon=aon,aol=.3,edge=.10 if cam['ppm']<60 else .03,pls=[((-1.6,2.6,2.2),3.2,.35),((1.6,1.2,-1.4),1.4,.2)])
    if wn in names and cam['ppm']>60:paint(d,**dict(dict(o=1.,mouth=0.,brow=.4,bd=False),**f),who=wn)
    im=mlit(d,'am');k=d.get('ovm')
    if P is not None and cam['ppm']<60:
        wm=wn=='fskin';E=np.array([[s*(.040)-(.006 if wm else 0),.764 if wm else .8095,.09] for s in(-1,1)]);q=proj(cam,poser(P)(E,'f_skin' if wm else 'h_hair'),w,h);p=np.array(d['names']+[''])[d['pid']]==wn
        x=[int(np.floor(q[0,0])),int(np.floor(q[1,0]))];y=int(np.floor(q[:,1].mean()));x[1]=max(x[1],x[0]+2)
        fc=p&(np.abs(np.arange(h)[:,None]-y)<5);im[fc]=np.clip(im[fc]*1.0+16,0,255)
        for a in x:im[y,a]=(20,10,16);im[y-1,a]=np.clip(im[y-1,a]*.75,0,255)
    return dict(im=im,m=d['m'])
def cr(q,fx,fy):
    ys,xs=np.nonzero(q['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;r=np.zeros((b-a+2,e-c+2,4),np.uint8);r[1:-1,1:-1,:3]=q['im'][a:b,c:e];r[1:-1,1:-1,3]=q['m'][a:b,c:e]*255
    o=cv2.dilate((r[...,3]>0).astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0;o&=r[...,3]==0;r[o]=(16,10,20,255);return dict(s=r,ax=float(fx-c+1),ay=float(fy-a+1))
def bake(ppm,looks,yaws,poses,aon=8):
    w,h=int(1.6*ppm),int(2.7*ppm);o={}
    for i in looks:
        for j,yw in enumerate(yaws):
            cam=camera(yw,24,ppm,(0,.05,0));fx,fy=proj(cam,np.array([[0,F,0]]),w,h)[0,:2]
            for n,(P,sit) in poses.items():
                L,PP=who(i,dict(P,**(dict(hs=1.28) if ppm<60 else {})),sit);L+=seat() if sit else [];o[i,j,n]=cr(shot(L,cam,w,h,aon,PP),fx,fy)
        print(i,round(time.time()-t0,1),flush=True)
    cam=camera(-10,24,ppm,(0,.05,0));fx,fy=proj(cam,np.array([[0,F,0]]),w,h)[0,:2];o['seat']=cr(shot(seat(),cam,w,h,aon),fx,fy);return o
def view_(o,f,k=3):
    L=[q['s'] for q in o.values()];h=max(a.shape[0] for a in L);R_=[]
    for j in range(0,len(L),10):
        r=[]
        for a in L[j:j+10]:b=np.zeros((h,max(x.shape[1] for x in L)+3,3),np.uint8);b[:]=(190,130,70);m=a[...,3]>0;b[:a.shape[0],:a.shape[1]][m]=a[...,:3][m];r.append(b)
        while len(r)<10:r.append(r[0]*0)
        R_.append(np.concatenate(r,1))
    cv2.imwrite(HERE+f,cv2.resize(np.concatenate(R_,0)[...,::-1],None,fx=k,fy=k,interpolation=0))
HERE='/home/claude/px/vid/fiveheads/'
PO=dict(st=(ST,False),rd=(RD,False),up=(UP,False),si=(SI,True))
if __name__=='__main__':
    if 's' in sys.argv:o=bake(27,range(8),(-10,14),PO);dump('small',o);view_(o,'t/small.png',3)
    if 't' in sys.argv:o=bake(27,(0,1),(-10,),PO);view_(o,'t/small.png',5)
    if 'm' in sys.argv:o=bake(84,range(4),(-10,),PO,10);dump('mid',o);view_(o,'t/mid.png',1)
