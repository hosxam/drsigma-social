import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
D='/home/claude/px/vid/stillpond/t/'
H2='/home/claude/px/mesh/h2.glb';BV='/home/claude/px/mesh/bv.glb'
P=[(H2,'left_cardiac_atrium',(90,140,255)),(H2,'left_ventricle',(255,60,60)),(H2,'septum',(255,140,60)),(H2,'right_ventricle',(150,60,60)),(H2,'right_cardiac',(60,80,150)),(H2,'mitral',(255,255,120)),(H2,'aortic_valve',(255,255,255)),(H2,'papill',(200,120,120)),(BV,'pulmonary_vein',(255,120,200)),(BV,'pulmonary_trunk|pulmonary_artery',(160,90,220)),(BV,'ascending_aorta|aortic_arch|descending_aorta_a',(120,220,120)),(BV,'coronary|marginal|diagonal|descending_artery',(255,200,0))]
h,w=300,280;ext=.15;cen=(.022,.500);s=h/ext
out=[]
for z in(0.,.006,.012,.018,.024,.030,.036,.042):
    im=np.zeros((h,w,3),np.uint8)+16
    for f,rx,c in P:
        for n,m in load(f):
            if not re.search(rx,n):continue
            sec=m.section([0,0,1],[0,0,z])
            if sec is None:continue
            pl=[np.stack([(q[:,0]-cen[0])*s+w/2,h/2-(q[:,1]-cen[1])*s],1).round().astype(np.int32) for q in sec.discrete]
            t=np.zeros((h,w),np.uint8);cv2.fillPoly(t,pl,1);im[t>0]=c
    cv2.putText(im,'%.3f'%z,(4,14),0,.45,(255,255,255),1);out.append(im)
cv2.imwrite(D+'sl.png',np.concatenate([np.concatenate(out[:4],1),np.concatenate(out[4:],1)],0)[...,::-1])
