"""export meshes once: her posable hands (cm: wrist at 0, fingers +y, thumb +x, back of hand +z) and the baby (y up, face +z)"""
import sys,pickle;sys.dont_write_bytecode=True
D='/home/claude/px/vid/tightsleeve/'
def sv(n,o):pickle.dump(o,open(D+'a/'+n+'.pkl','wb'))
if sys.argv[1]=='hand':
    sys.path.insert(0,D);from bake2 import *
    Q=dict(head=({1:(4,8,8),2:(44,44,22),3:(46,44,22),4:(46,44,22),5:(46,44,22)},{1:4,2:7,3:2,4:-4,5:-9},0,0),
      L=({1:(-8,0,0),2:(16,26,16),3:(18,28,18),4:(20,30,18),5:(22,30,18)},{1:24,2:7,3:2,4:-4,5:-10},14,0),   # thumb wide, wrist tipped to the little finger
      Lf=({1:(-4,4,4),2:(20,24,14),3:(22,26,16),4:(24,28,16),5:(26,28,16)},{1:20,2:8,3:2,4:-5,5:-12},6,0),
      safe=({1:(8,10,10),2:(12,18,10),3:(13,20,12),4:(15,22,12),5:(18,24,12)},{1:-20,2:3,3:0,4:-2,5:-5},0,0),
      hold=({1:(6,10,10),2:(22,28,16),3:(24,30,18),4:(26,32,18),5:(28,32,18)},{1:-8,2:3,3:0,4:-2,5:-4},0,0))
    o={}
    for k,(c,s,dv,fx) in Q.items():
        H,jp,_=hand3(c,s,dev=dv,flex=fx,ycut=-3.);a,b=H['rest'],H['thumb'];o[k]=(np.r_[a.vertices,b.vertices],np.r_[a.faces,b.faces+len(a.vertices)],jp)
    H,jp,_=hand3(*Q['hold'][:2],splint=True,ycut=-7.);a,b=H['rest'],H['thumb'];o['spl']=(np.r_[a.vertices,b.vertices],np.r_[a.faces,b.faces+len(a.vertices)],jp,(H['splint'].vertices,H['splint'].faces))
    sv('hands',o);print({k:np.ptp(v[0],0).round(1) for k,v in o.items()})
elif sys.argv[1]=='baby':
    sys.path.insert(0,'/home/claude/px/vid/quietsmile');import baby as B;np=B.np;trimesh=B.trimesh
    B.SMILE=.25;o={}
    V=B.head(0,1.)-np.array([0,B.DROP,0]);V0=B.V0;k=(V0[:,1]>5.55)&((np.abs(V0[:,0])<.55)|(V0[:,1]>6.15));f=B.FB[k[B.FB].all(1)];f=f[~B.TG[f].all(1)]
    o['head']=(V,f,V0);o['eyes']=[(v-np.array([0,B.DROP,0]),fc,d) for v,fc,d in B.eyes(0,0,0)]
    m=trimesh.Trimesh(V,f,process=False);n=m.vertex_normals;x,y,z=V0.T;line=np.interp(z,[-1.2,-.2,.6,1.5],[6.95,7.15,7.62,7.70])
    c=V0[f].mean(1);ln=np.interp(c[:,2],[-1.2,-.2,.6,1.5],[6.80,7.12,7.60,7.68]);kf=c[:,1]>ln
    h=trimesh.Trimesh(V+n*.13,f[kf],process=False);h.remove_unreferenced_vertices();trimesh.smoothing.filter_laplacian(h,lamb=.5,iterations=5);o['hat']=(np.asarray(h.vertices),np.asarray(h.faces))
    hv=np.asarray(h.vertices);an=np.arctan2(hv[:,0],hv[:,2]-.25);L=[]
    for a in np.linspace(-np.pi,np.pi,48,endpoint=False):
        w=np.flatnonzero(np.abs((an-a+np.pi)%(2*np.pi)-np.pi)<.13);w=w[np.argsort(hv[w,1])[:3]];L.append(hv[w].mean(0))
    L=np.array(L)
    for _ in range(3):L=(np.roll(L,1,0)+2*L+np.roll(L,-1,0))/4
    ms=[trimesh.creation.cylinder(radius=.125,segment=[L[i]+[0,.06,0],L[(i+1)%48]+[0,.06,0]],sections=10) for i in range(48)]+[trimesh.Trimesh(trimesh.creation.icosphere(1,.125).vertices+q+[0,.06,0],trimesh.creation.icosphere(1,.125).faces) for q in L];b=trimesh.util.concatenate(ms);o['brim']=(np.asarray(b.vertices),np.asarray(b.faces))
    for p in (0.,.45,.75):o['body%d'%(p*100)]=[(np.asarray(a[0]),np.asarray(a[1])) for a in B.body(p,0,0)[0]]
    sv('bmesh',o);print({k:(np.min(v[0],0).round(2),np.max(v[0],0).round(2)) for k,v in o.items() if k in('head','hat','brim')})
elif sys.argv[1]=='scaph':
    sys.path.insert(0,D);from bake import *
    M=bones();d=ren([(k,m,BONE) for k,m in M.items()],RA,CAM,PPM,300,520,aon=1,seed=1);k=d['pid']==list(M).index('scaphoid');sv('scaph',k);ys,xs=np.nonzero(k);print(k.sum(),xs.min(),xs.max(),ys.min(),ys.max())
