from leaf import *
import leaf
ap=np.array([.0743,.4314,.0718]);rc=ORG+AX_A*.005
n=np.cross(ap-rc,AX_A);n/=np.linalg.norm(n);n=n if n[2]>0 else -n
LX=(rc-ap)/np.linalg.norm(rc-ap)
up=AX_A*1.+LX*.8;up=up-(up@n)*n;up/=np.linalg.norm(up);R=np.stack([np.cross(up,n),up,n])
hcut.PARTS[:]=[(H2,'left_ventricle|septum','m'),(H2,'right_ventricle','m'),(H2,'cardiac_atrium','a'),(H2,'papill','m'),(H2,'pulmonary_valve|tricuspid|mitral','v'),(BV,'superior_vena_cava|inferior_vena_cava','b'),(BV,'pulmonary_trunk|pulmonary_artery','p'),(BV,'ascending_aorta|aortic_arch|descending_aorta_a|subclavian_artery|common_carotid|brachiocephalic_artery','r'),(BV,'pulmonary_vein','r'),('root','.','r'),('lf','leaf','l'),('lf','chalk','c')]
hcut.PAL['l']=hx('5a3028 86504a b0786c cc9c8c e0bcac f0d8c8 fae8dc fff6f0 ffffff ffffff ffffff');hcut.CUT['l']=((255,232,212),(214,160,140))
hcut.PAL['c']=hx('4a3a24 7a6440 a48c60 c8b284 e0d0a6 f0e6c8 faf4e2 fffdf4 ffffff ffffff ffffff');hcut.CUT['c']=((248,238,206),(190,166,112))
organ._C['root']=[('root',rootopen())]
def pj(P,cen,ext,w=300,h=520):q=(np.asarray(P)-cen)@R.T;s=h/ext;return np.stack([q[...,0]*s+w/2,h/2-q[...,1]*s],-1)
def sec(ext,cen,aon=6,off=0.,parts=None,w=300,h=520):
    sv=hcut.PARTS[:]
    if parts is not None:hcut.PARTS[:]=[p if p[0] in parts else (p[0],'^$',p[2]) for p in sv]
    d=cutview(w,h,ext,cen,0,0,(rc-cen)@n+off,aon=aon,RR=R);hcut.PARTS[:]=sv;return d
if __name__=='__main__':
    t=time.time();o=[]
    leaf.PH0=float(sys.argv[1]) if len(sys.argv)>1 else 0.
    setvalve(.13,1.,.0002)
    for ext,cen in((.150,ORG+.020*AX_A*0-LX*.026+0*n),(.062,ORG+AX_A*.010)):
        d=sec(ext,cen);a=d['im'].copy();a[~d['m']]=(13,17,25);o.append(a);K=np.zeros_like(a)
        for j in range(12):K[d['kind']==j]=np.array([j*20,255-j*20,(j*77)%255])//2;K[d['cut']==j]=np.array([j*20,255-j*20,(j*77)%255])
        o.append(K)
    cv2.imwrite(ME+'tmp/s0.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));print(time.time()-t)
