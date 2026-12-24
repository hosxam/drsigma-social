"""the red box on the sage tiles: carton and vial behind glass, a lock that reads the blood pressure"""
import sys;sys.path[:0]=['/home/claude/px/vid/quietpressure']
from me import *
OUT='/home/claude/px/vid/meltingpatch/';T='test' in sys.argv
exec(open(OUT+'b_man.py').read().split('SAGE=')[1].join(['SAGE=','']).split('trol()')[0])
W_,Y0,Y1,YF,D=.225,.03,.36,-.17,.17
reg('m_wall',BX(-2,2,-2,2,-.05,0))
def ring(x0,x1,y0,y1,z0,z1,t,r=.006):return cat(rbox(x0-t,x1+t,y0-t,y0,z0,z1,r,2),rbox(x0-t,x1+t,y1,y1+t,z0,z1,r,2),rbox(x0-t,x0,y0,y1,z0,z1,r,2),rbox(x1,x1+t,y0,y1,z0,z1,r,2))
reg('k_box',cat(ring(-W_+.02,W_-.02,Y0,Y1,0,D,.02),rbox(-W_,W_,YF,Y0-.02,0,D,.012,3)));reg('k_back',BX(-W_,W_,Y0,Y1,0,.01));reg('k_shelf',rbox(-W_+.02,W_-.02,Y0,Y0+.012,.01,D-.02,.003,1))
CQ=(-.165,.045,.050,.290,.115)       # carton x0,x1,y0,y1,front z
reg('k_cart',rbox(CQ[0],CQ[1],CQ[2],CQ[3],.03,CQ[4],.005,3))
def lathe(pr,c,n=36):
    th=np.linspace(0,2*np.pi,n,endpoint=False);R=[np.stack([c[0]+r*np.cos(th),np.full(n,c[1]+y),c[2]+r*np.sin(th)],1) for r,y in pr];V=np.concatenate(R);F=[]
    for j in range(len(R)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,a+n,b],[b,a+n,b+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
VC=(.125,.042,.085)
reg('k_vial',lathe([(0,0),(.044,0),(.047,.006),(.047,.115),(.040,.135),(.026,.148),(.026,.162),(0,.162)],VC));reg('k_pow',lathe([(.0475,.008),(.0478,.045),(.0475,.048)],VC));reg('k_vcap',lathe([(0,.150),(.034,.150),(.034,.186),(.030,.190),(0,.190)],VC));reg('k_vlab',lathe([(.0482,.060),(.0484,.062),(.0484,.104),(.0482,.106)],VC))
# lock: screen on the left, latch on the right
LQ=(-.195,.045,-.140,-.020);z=D
reg('k_lcdf',ring(LQ[0],LQ[1],LQ[2],LQ[3],z,z+.012,.010,.003));reg('k_lcd',BX(LQ[0],LQ[1],LQ[2],LQ[3],z,z+.004))
reg('k_plate',rbox(.080,.200,-.145,-.015,z,z+.012,.004,2))
def latch(o):return cat(cyl((.140,-.080,z),(.140,-.080,z+.040),.030),mvr(rbox(-.016,.016,-.052,.052,.034,.060,.008,3),-90*o,(.140,-.080,z)))
def mvr(m,a,t):return trimesh.Trimesh(np.asarray(m.vertices)@rot(0,0,a).T+np.array(t),m.faces,process=False)
def door(a):
    f=ring(-W_+.040,W_-.040,Y0+.018,Y1-.018,0,.020,.036,.006);h=rbox(W_-.034,W_-.016,.14,.25,.018,.045,.007,3);o=np.array([-W_+.004,0,D]);r=rot(0,-a,0)
    g=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-o*[1,0,0])@r.T+o,m.faces,process=False);q=np.array([(-W_+.040,Y1-.018,.012),(W_-.040,Y1-.018,.012),(W_-.040,Y0+.018,.012),(-W_+.040,Y0+.018,.012)]);return g(f),g(h),(q-o*[1,0,0])@r.T+o
CM=dict(w=300,h=520,ext=520/455.,cen=(.012,.085,.08),yaw=-16,pitch=9,aol=.08,aon=5 if T else 24)
RD_=CRIM;GLD=hx('1e0c06 3a1a08 5e300c 844a12 aa681c cc8a2c e4aa44 f4c868 fce29a fff4d0 ffffff')
def shot(L):
    d=sprite(L,**CM);X=d['P'].astype(float);im=d['im'].astype(float);nm=list(d['names'])+[''];y,x=X[...,1],X[...,0]
    wl=d['pid']==(nm.index('m_wall') if 'm_wall' in nm else 99)
    if wl.any():
        im[wl]*=1.12;r=np.floor((y+.03)/.150);u=(x+.03+.11*(r%2))/.22;ky=((y+.03)/.15)%1;g=wl&((np.abs(ky-.5)>.47)|(np.abs(u%1-.5)>.48));k=wl&~g;im[k]*=(.92+.05*((r*3+np.floor(u)*5)%4))[k][:,None];im[g]*=.58;hl=k&((u%1)<.14)&(ky>.74);im[hl]=np.clip(im[hl]*1.18,0,255);b=k&((ky<.08)|((u%1)>.955));im[b]*=.82
        sh=wl&(x>-W_-.0)&(x<W_+.07)&(y<Y1-.02)&(y>YF-.075);im[sh]*=.55
        lamp=np.exp(-((x+.35)**2+(y-.55)**2)/(2*.42**2));im[wl]*=(np.array([.62,.66,.72])+lamp[...,None]*np.array([.75,.62,.38]))[wl]
    ins=np.isin(np.array(nm)[d['pid']],['k_back','k_shelf']);im[ins]*=np.array([.62,.55,.60]);d['im']=np.clip(im,0,255).astype(np.uint8);return d
BASE=[('m_wall','.',SAGE,'x'),('k_box','.',RD_,'cartilage'),('k_back','.',RD_,'x'),('k_shelf','.',RD_,'x'),('k_lcdf','.',STL,'cartilage'),('k_lcd','.',BLKK[:6],'x'),('k_plate','.',STL,'cartilage')]
CONT=[('k_cart','.',WHT,'x'),('k_vial','.',CLR,'cartilage'),('k_pow','.',WHT,'x'),('k_vcap','.',GWN,'cartilage'),('k_vlab','.',WHT,'x')]
if __name__=='__main__':
    t=time.time();o={}
    reg('k_lat',latch(0));f=shot(BASE+CONT+[('k_lat','.',GLD,'cartilage')]);p=lambda Q:np.array([[float(a) for a in f['pix'](np.array(q,float))] for q in Q])
    o['full']=f['im'];o['empty']=shot(BASE+[('k_lat','.',GLD,'cartilage')] if 0 else BASE)['im']
    z=CQ[4]+.001;o['cq']=p([(CQ[0],CQ[3],z),(CQ[1],CQ[3],z),(CQ[1],CQ[2],z),(CQ[0],CQ[2],z)]);z=D+.004;o['lq']=p([(LQ[0],LQ[3],z),(LQ[1],LQ[3],z),(LQ[1],LQ[2],z),(LQ[0],LQ[2],z)]);o['lat']=p([(.140,-.080,D+.05)])[0]
    o['latch']=[]
    for q in ((0,1) if T else np.linspace(0,1,5)):
        reg('k_lat',latch(q));d=sprite([('k_lat','.',GLD,'cartilage')],**CM);o['latch'].append((d['im'],d['m']))
    o['door']=[]
    for a in ((0,60) if T else (0,8,20,36,54,72,90,104)):
        A,B_,q=door(a);reg('k_door',A);reg('k_hnd',B_);d=sprite([('k_door','.',RD_,'cartilage'),('k_hnd','.',STL,'cartilage')],**CM);o['door'].append((d['im'],d['m'],p(q)))
    d=sprite(CONT[:1],**CM);o['cart']=(d['im'],d['m'])
    if not T:pickle.dump(o,open(OUT+'a/box.pkl','wb'))
    Z=[o['full']]
    for im,m,q in o['door'][::3] if not T else o['door']:
        a=o['full'].copy();a[m]=im[m];cv2.polylines(a,[q.round().astype(np.int32)],True,(255,255,255),1);Z.append(a)
    cv2.imwrite(OUT+'t/box.png',np.concatenate(Z,1)[...,::-1]);print(o['cq'],o['lq'],o['lat'],time.time()-t)
