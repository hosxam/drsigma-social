"""true cross-sections of the head from the atlas meshes: label maps"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O, trimesh, time
L='/home/claude/px/vid/epidural/assets_local/'
vi,vo,F=pickle.load(open(L+'vault.pkl','rb'))
def fill(img,mesh,ax,val,c,s,w,h,lab):
    o=np.zeros(3);o[ax]=val;n=np.zeros(3);n[ax]=1
    try:seg=trimesh.intersections.mesh_plane(mesh,n,o)
    except Exception:return False
    if len(seg)==0:return False
    # stitch segments into loops
    a,b=(0,1) if ax==2 else (0,2);SS=4;P=np.stack([(seg[...,a]-c[0])*s+w/2,h/2-(seg[...,b]-c[1])*s],-1)
    key=np.round(P*50).astype(int);D={}
    for i,(p,q) in enumerate(key):D.setdefault(tuple(p),[]).append((i,1));D.setdefault(tuple(q),[]).append((i,0))
    used=np.zeros(len(P),bool);loops=[]
    for i in range(len(P)):
        if used[i]:continue
        used[i]=True;lp=[P[i,0],P[i,1]];e=tuple(key[i,1])
        while True:
            nx=[(j,k) for j,k in D.get(e,()) if not used[j]]
            if not nx:break
            j,k=nx[0];used[j]=True;lp.append(P[j,k]);e=tuple(key[j,k])
        if len(lp)>3:loops.append(np.round(np.array(lp)*16).astype(np.int32))
    if not loops:return False
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,loops,1,shift=4);img[m>0]=lab;return True
def section(ax,val,c,s,w,h):
    lab=np.zeros((h,w),np.uint8);T=lambda v:trimesh.Trimesh(v,F,process=False)
    fill(lab,O._load('skinm')[0][1],ax,val,c,s,w,h,1)
    hairm=np.zeros((h,w),np.uint8)
    fill(lab,T(vo),ax,val,c,s,w,h,2);fill(lab,T(vi),ax,val,c,s,w,h,3)
    g=[];
    for n,m in O._load('brain'):
        b=m.bounds
        if b[0][ax]>val or b[1][ax]<val:continue
        N=n.lower();k=5 if 'white_matter' in N or 'callosum' in N or 'capsule' in N or 'commissure' in N else 7 if 'ventric' in N or 'aqueduct' in N or 'choroid' in N else 4 if ('gyr' in N or 'lobule' in N or 'cuneus' in N or 'pole' in N or 'cort' in N or 'hemisphere' in N or 'verm' in N or 'opercul' in N or 'insul' in N) else 6
        g.append((k,n,m))
    for k0 in(4,5,6,7):
        for k,n,m in g:
            if k==k0:fill(lab,m,ax,val,c,s,w,h,k)
    return lab,[(k,n) for k,n,m in g]
if __name__=='__main__':
    C_=hx('101418 c87350 e8dec2 4a2834 d69c98 fce8de b48e3c 30486a');o=[]
    for z in(.012,.004,-.004,-.012,-.020):
        l,g=section(2,z,(0,.80),1350,300,520);o.append(C_[l]);print(z,[n for k,n in g if k in(6,7)][:60])
    for y in(.835,.843,.85):
        l,g=section(1,y,(0,0),1350,300,520);o.append(C_[l])
    cv2.imwrite('/tmp/ep/sec.png',np.concatenate([a[60:420] for a in o[:5]]+[a[80:440] for a in o[5:]],1)[...,::-1])
