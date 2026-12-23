"""our runner: red top, navy joggers, yellow running shoes with laces and soles"""
import sys;sys.path[:0]=['/home/claude/px/vid/quietpressure']
from me import *
import me
from trimesh.ray.ray_pyembree import RayMeshIntersector
from scipy.spatial import ConvexHull
OUT='/home/claude/px/vid/silentpipe/'
HR=hx('08080c 100f15 191820 24232c 32313b 44434d 595863 73727c 908f98 b0afb6 d4d3d8')
NVY=hx('070a1a 0d1430 162046 20305e 2c4278 3c5894 5070ae 6c8cc4 92acd8 bccdea e8f0fa')
# shoes, both feet
u=shell(lambda c:(c[:,1]<-.805-.045*np.clip((c[:,2]-.0)/.05,0,1))&~isarm(c),.0125,5);_v=u.vertices.copy();_y=_v[:,1].min();_v[:,1]-=(1-ss_(_v[:,1],_y+.022,_y+.062))*(_v[:,1]-_y);u=trimesh.Trimesh(_v,u.faces,process=False);reg('h_sho',u)
reg('h_sok',shell(lambda c:(c[:,1]<-.765)&~isarm(c),.006,3))
v=u.vertices;y0=v[:,1].min();S=[];ST_=[]
def ring(h,k,y):q=h.mean(0)+(h-h.mean(0))*k;return np.stack([q[:,0],np.full(len(q),y),q[:,1]],1)
def dens(h,n=60):
    h=np.vstack([h,h[:1]]);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(h,axis=0),axis=1))];q=np.linspace(0,s[-1],n,endpoint=False);return np.stack([np.interp(q,s,h[:,i]) for i in(0,1)],1)
for sd in(1,-1):
    q=v[(v[:,1]<y0+.035)&(v[:,0]*sd>0)][:,[0,2]];h=dens(q[ConvexHull(q).vertices]);
    h=h[::-1]
    for lst,ys in((S,((0.001,y0-.020),(1.02,y0-.020),(1.07,y0-.012),(1.06,y0+.004),(1.02,y0+.010),(.9,y0+.012))),(ST_,((1.055,y0+.004),(1.075,y0+.007),(1.055,y0+.012)))):lst.append(loft([ring(h,k,y) for k,y in ys]))
reg('h_sol',cat(*S));reg('h_str',cat(*ST_))
I=RayMeshIntersector(u);L_=[]
for sd in(1,-1):
    cx=lambda z:sd*(.170+.10*(z-.0))
    def on(x,z):
        l,_,_=I.intersects_location([[x,-.5,z]],[[0,-1,0]]);return l[np.argmax(l[:,1])]+[0,.003,0] if len(l) else None
    zs=np.linspace(.012,.082,5)
    for i,z in enumerate(zs):
        for a,b in((-1,1),(1,-1)):
            p=[on(cx(z)+k*.022,z+(.010*(k*a))) for k in np.linspace(-1,1,7)]
            p=[q for q in p if q is not None]
            if len(p)>2:L_.append(tube(p,.0036))
    p=on(cx(.006),.006)
    if p is not None:
        for s in(-1,1):
            L_.append(tube([p+np.array([s*x,y,z]) for x,y,z in((0,.004,0),(.014,.012,.004),(.030,.012,.010),(.036,.002,.012),(.026,-.004,.010),(.008,.002,.004),(0,.004,0))],.0036));L_.append(tube([p+np.array([s*x,y,z]) for x,y,z in((0,.004,0),(.012,.0,.016),(.022,-.010,.026))],.0032))
reg('h_lac',cat(*L_))
SHOE=[('h_sok','.',WHT,'smooth'),('h_sho','.',YEL,'bone'),('h_sol','.',WHT,'x'),('h_str','.',RD,'x'),('h_lac','.',WHT,'x')]
# joggers end above the shoe; long sleeves red top
SHIRT=[('h_under','.',RD,'smooth'),('h_tee','.',RD,'bone'),('h_trim','.',WHT,'x'),('h_coll','.',WHT,'x')]
HD=[('h_hair','.',HR,'skin'),('h_brow','.',HR,'x')]
MAN=[SKL,*HD,*SHIRT,('h_trou','.',NVY,'bone'),*SHOE]
for n in('h_sho','h_sol'):me.V_[n]=np.asarray(O._C[n][0][1].vertices,float)[::5]
me.FL_=-.945
RUNP=lambda i,n:gr(hbake.run(i/n),.055*max(0,math.sin(4*np.pi*(i/n-.14))))
LEG=dict(yaw=60,pitch=10,w=620,h=520,ext=.84,cen=(0,-.60,.10))
STD=dict(hipL=(-7,0,0),hipR=(9,0,0),knL=(8,0,0),knR=(10,0,0),anL=(-1,0,0),anR=(-19,0,0),shL=(0,0,-13),shR=(0,0,13),elL=(-20,0,0),elR=(-20,0,0))
PAIN=dict(STD,waist=(13,0,0),neck=(12,0,0),shR=(-24,42,-6),elR=(-96,50,86),shL=(4,0,-16),elL=(-20,0,0))
B2={}
B2['legs']=lambda n=20:[spr(MAN,RUNP(i,n),aon=10,**LEG) for i in range(n)]
B2['stop']=lambda:[spr(MAN,gr(mix(hbake.run(.10),STD,k*k*(3-2*k))),aon=10,**LEG) for k in np.linspace(0,1,8)]
B2['full']=lambda:[spr(MAN,RUNP(i,12),SM=1.,mouth=.3,yaw=66,cen=(0,-.02,.10),ext=1.95,w=430,h=370,pitch=5) for i in range(12)]
PV=dict(yaw=26,pitch=3,w=300,h=520,ext=1.12,cen=(.0,.46,.05))
B2['pain']=lambda:idle(MAN,PAIN,SM=-.7,mouth=.12,brow=.0,**PV)
B2['ok']=lambda:idle(MAN,dict(ST,shL=(0,0,-15),shR=(0,0,15)),SM=1.,mouth=.35,yaw=0,pitch=2,w=300,h=520,ext=.86,cen=(0,.60,0))
B2['sit']=lambda:me.table(MAN[:-5]+CUFT('R'))
if __name__=='__main__':
    T_='test' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='test']:
        t=time.time()
        if T_ and k=='legs':d=[spr(MAN,RUNP(i,14),aon=6,**LEG) for i in(0,4,9)]+[spr(MAN,gr(STD),aon=6,**LEG)]
        elif T_ and k=='pain':d=[spr(MAN,PAIN,SM=-.7,mouth=.12,**PV)]
        else:
            d=B2[k]();
            for q in d:q.pop('pid',None)
            pickle.dump(d,open(OUT+f'a/{k}.pkl','wb'))
        print(k,len(d),round(time.time()-t),flush=True);z=[np.where(x['m'][...,None],x['im'],np.uint8([90,150,160])) for x in d];n=5
        while len(z)%n and len(z)>n:z.append(z[0]*0)
        cv2.imwrite(OUT+f't/{k}.png',np.concatenate([np.concatenate(z[i:i+n],1) for i in range(0,len(z),n)],0)[...,::-1])
