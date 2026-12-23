from me import *
reg('z_leg',shell(lambda c:(c[:,1]<-.52)&(c[:,0]>0)&~isarm(c),0.))
lw=lambda c:(c[:,1]<-.79-.055*np.clip((c[:,2]-.00)/.05,0,1)+.0*c[:,2])&(c[:,0]>0)&~isarm(c)
reg('z_shoe',shell(lw,.0105,4));reg('z_sock',shell(lambda c:(c[:,1]<-.70)&(c[:,0]>0)&~isarm(c),.004,3))
v=O._C['z_shoe'][0][1].vertices;print(v.min(0),v.max(0))
y0=v[:,1].min();q=v[v[:,1]<y0+.03];hull=[]
from scipy.spatial import ConvexHull
P=q[:,[0,2]];h=P[ConvexHull(P).vertices];c=h.mean(0);h=c+(h-c)*1.03
def ext(h,a,b):
    import shapely.geometry as g;return trimesh.creation.extrude_polygon(g.Polygon(h),b-a)
try:
    m=ext(h,0,.030);w=np.asarray(m.vertices);m=trimesh.Trimesh(np.stack([w[:,0],y0-.018+w[:,2],w[:,1]],1),np.asarray(m.faces)[:,::-1],process=False)
except Exception as e:
    print(e);R=[];n=len(h);R=[np.stack([h[:,0],np.full(n,yy),h[:,1]],1) for yy in(y0-.018,y0+.012)];R=[np.repeat(h.mean(0)[None],n,0)@np.array([[1,0,0],[0,0,1]])+[0,y0-.018,0]]+R;m=loft(R)
reg('z_sole',m)
BR=hx('0a0c1c 121834 1c264e 28386a 385088 4c6ca6 688cc2 8caeda b4cdec dce8f8 ffffff')
d=sprite([('z_leg','.',SK,'skin'),('z_shoe','.',BR,'skin'),('z_sole','.',hx('0a0a10 14141c 20202a 30303c 444452 5c5c6c 787888 9898a6 b8b8c4 d8d8e0 f4f4f8'),'x')],w=300,h=520,ext=.50,cen=(.17,-.765,-.035),yaw=-78,pitch=6,aon=24,aol=.05)
g=lambda q:tuple(float(np.ravel(a)[0]) for a in d['pix'](np.array(q,float)));print(g((.17,-.86,-.10)))
for i in range(4):
    x,y=136-14*i,302+13*i;cv2.line(d['im'],(x-8,y-9),(x+17,y+9),(10,10,24),6);cv2.line(d['im'],(x-8,y-9),(x+17,y+9),(246,236,214),3)
d['im'][~d['m']]=0
pickle.dump({k:d[k] for k in('im','m')}|dict(heel=g((.17,-.86,-.10))),open(HERE+'a/shoe.pkl','wb'));show([d],HERE+'t/shoe.png',k=1)
