"""true midline cut of the head (nose to the left) as a label map; atlas brain fitted into her head"""
import sys,re,pickle;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,trimesh
ME='/home/claude/px/vid/fourrooms/';A=ME+'a/'
vi,vo,F=pickle.load(open('/home/claude/px/vid/fullbox/a/vault.pkl','rb'))
def fill(img,mesh,ax,val,c,s,w,h,lab,only=None):
    o=np.zeros(3);o[ax]=val;n=np.zeros(3);n[ax]=1
    seg=trimesh.intersections.mesh_plane(mesh,n,o)
    if len(seg)==0:return
    sg,a=((-1,2) if ax==0 else (1,0));SS=np.stack([(sg*seg[...,a]-c[0])*s+w/2,h/2-(seg[...,1]-c[1])*s],-1)
    key=np.round(SS*50).astype(int);D={}
    for i,(p,q) in enumerate(key):D.setdefault(tuple(p),[]).append((i,1));D.setdefault(tuple(q),[]).append((i,0))
    used=np.zeros(len(SS),bool);L=[]
    for i in range(len(SS)):
        if used[i]:continue
        used[i]=True;lp=[SS[i,0],SS[i,1]];e=tuple(key[i,1])
        while True:
            nx=[(j,k) for j,k in D.get(e,()) if not used[j]]
            if not nx:break
            j,k=nx[0];used[j]=True;lp.append(SS[j,k]);e=tuple(key[j,k])
        if len(lp)>3:L.append(np.round(np.array(lp)*16).astype(np.int32))
    if L:
        m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,L,1,shift=4);m=m>0
        if only is not None:m&=only
        img[m]=lab
def kind(N):
    N=N.lower()
    if 'ventric' in N or 'aqueduct' in N or 'choroid' in N or 'canal' in N:return 0
    if 'white_matter' in N or 'callosum' in N or 'capsule' in N or 'commissure' in N or 'fornix' in N:return 5
    if 'cerebell' in N or 'verm' in N:return 7
    if 'pons' in N or 'pontine' in N or 'medulla' in N or 'midbrain' in N or 'collicul' in N or 'peduncle' in N or 'olive' in N or 'pretectal' in N:return 6
    if re.search('gyr|lobul|cuneus|pole|cort|opercul|insul|isthmus',N):return 4
    return 8
def section(ax,val,c,s,w,h):
    lab=np.zeros((h,w),np.uint8);T=lambda v:trimesh.Trimesh(v,F,process=False)
    fill(lab,O._load('skinm')[0][1],ax,val,c,s,w,h,1);fill(lab,T(vo),ax,val,c,s,w,h,2);fill(lab,T(vi),ax,val,c,s,w,h,3)
    g=[(kind(n),m) for n,m in O._load('brain') if m.bounds[0][ax]<=val<=m.bounds[1][ax]]
    for k0 in(4,8,5,7,6):
        for k,m in g:
            if k==k0:fill(lab,m,ax,val,c,s,w,h,k)
    return lab
C_=hx('101418 c87350 e8dec2 4a2834 d69c98 fce8de b48e3c c060a0 80a060')
if __name__=='__main__':
    r=[]
    for ax,vals,c in((0,(-.0045,-.0005,.004),(.0,.80)),(2,(-.004,.006),(0,.80))):
        for v in vals:
            l=section(ax,v,c,1350,300,360);r.append(C_[l])
    f=np.zeros((360,300),np.uint8);fill(f,O._load('skinf')[0][1],0,0.,(.0,.76),1350,300,360,1);fill(f,O._load('hijab')[0][1],0,0.,(.0,.76),1350,300,360,2);r.append(C_[f])
    cv2.imwrite(ME+'t/sec.png',np.concatenate(r,1)[...,::-1].astype(np.uint8))
