from geo import *
from fet import fetus,ramp
import r3
sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
import trimesh
ps=load('/home/claude/px/mesh/hra/pelvis.glb') if 0 else O._load('pelvis')
def clip(m,x0):
    T=m.triangles;a=T[...,0]>x0;out=[T[a.all(1)]];new=[]
    for tr,k in zip(T[a.any(1)&~a.all(1)],a[a.any(1)&~a.all(1)]):
        p=[]
        for i in range(3):
            u,v=tr[i],tr[(i+1)%3]
            if k[i]:p.append(u)
            if k[i]!=k[(i+1)%3]:p.append(u+(v-u)*(x0-u[0])/(v[0]-u[0]))
        for i in range(1,len(p)-1):new.append([p[0],p[i],p[i+1]])
    q=np.concatenate(out+[np.array(new)]).reshape(-1,3);return trimesh.Trimesh(q,np.arange(len(q)).reshape(-1,3),process=True)
half=[]
for n,m in ps:
    if re.search('_L$',n) and 'compact' in n:half.append((n,m))
    if n.endswith('sacrum') or n.endswith('coccyx'):
        q=clip(trimesh.Trimesh(m.vertices,m.faces,process=True),.0052);half.append((n,q))
O._C['half']=half
SPG=hx('5a3a22 8a6038 b48a54 d2b078 e6cc98 f4e4bc fcf4dc')
def side(V):
    ext=520/V['px'];R=O.nview(90,0,ROLL)
    # centre so that HP lands on V.at
    d=np.array([150-V['at'][0],-(260-V['at'][1])])/V['px'];c3=np.array([0,HP[1],HP[0]])+R.T@np.array([d[0],d[1],0])
    d_=sprite([('half','.','bone','bone')],300,520,ext=ext,cen=c3,yaw=90,pitch=0,roll=ROLL,aon=28,aol=.03);im=d_['im'].copy();P=d_['P'];x=P[...,0];pid=d_['pid'];nm=d_['names']
    # cut faces: inside of the sacrum seen through the slice, and the joint face of the pubis
    M=trimesh.util.concatenate([m for n,m in half if 'sacrum' in n or 'coccyx' in n]);I,t,N,PP=cast(M,R,c3,ext,300,520);h=t>=0;fn=(M.face_normals@R.T)[:,2];cutm=h&(np.where(h,fn[t],1)<0)&(pid>=0)
    pb=np.array([('pubis' in n) for n in nm]+[False])[pid]&(x<.0085);C=cutm|pb;C=cv2.morphologyEx(C.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0;C&=d_['m']|C
    e=cv2.distanceTransform(C.astype(np.uint8),cv2.DIST_L2,3);n1=noise(520,300,2.2,4);n2=noise(520,300,5,5);v=.62+.10*n1+.07*n2;s=ramp(np.clip(v,0,.99),SPG,.8);s[(n1>.75)]=(120,78,48);k=C&(e>2.2);im[k]=s[k];k=C&(e<=2.2);im[k]=(250,240,214);k=C&(e<=1.05);im[k]=(52,26,20)
    m=d_['m']|C;return np.dstack([im,m.astype(np.uint8)*255])
if __name__=='__main__':
    import time;t=time.time();out={}
    for n,V in(('far',FAR),('near',NEAR)):out[n]=side(V);print(n,time.time()-t)
    pickle.dump(out,open(AD+'bone.pkl','wb'));L=[]
    for n,V in(('far',FAR),('near',NEAR)):
        for e in(-16,30):
            a=out[n].copy();f=fetus(V,e,0,0,0);k=f[...,3]>0;a[k]=f[k];L.append(a);print(time.time()-t)
    r3.show(L,D+'tmp/t.png',k=1)
