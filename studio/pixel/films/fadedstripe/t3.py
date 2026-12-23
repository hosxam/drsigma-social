from sec0 import *
def ras(m,Yp,ppm,w,h,cx,cz,R=None):
    """filled section at height Yp: image right = +x*sx, down = +z (front at the bottom)"""
    s=m.section(plane_origin=[0,Yp,0],plane_normal=[0,1,0]);M=np.zeros((h,w),np.uint8)
    if s is None:return M>0
    for q in s.discrete:
        p=np.stack([(q[:,0]-cx)*ppm+w/2,(q[:,2]-cz)*ppm+h/2],1);K=np.zeros_like(M);cv2.fillPoly(K,[np.round(p*8).astype(np.int32)],1,shift=3);M^=K
    return M>0
if __name__=='__main__':
    I=[];r=np.random.default_rng(2)
    for Yp in(.8135,.8155,.8170,.8185):
        im=np.zeros((420,520,3),np.uint8);nm=[]
        for n,m in B:
            k=ras(m,Yp,9500,520,420,0,-.003)
            if k.sum()>40:
                c=(230,40,40) if 'nigra' in n else (240,140,60) if 'red_n' in n else (90,90,230) if 'crus' in n else (60,220,220) if 'aqued' in n else (90,200,90) if 'collic' in n else (170,170,120) if 'tegm' in n else r.integers(60,130,3);im[k]=c;nm.append((n,int(k.sum())))
        print(Yp,[a for a in nm if a[0].endswith('_R')]);I.append(im)
    cv2.imwrite(OUT+'t/sec.png',np.concatenate([np.concatenate(I[:2],1),np.concatenate(I[2:],1)],0)[...,::-1])
