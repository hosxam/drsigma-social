import sys;sys.path.insert(0,'/home/claude/px/vid/leaningpipe')
src=open('/home/claude/px/vid/leaningpipe/geo_q.py').read().split("HIL=np")[0];exec(src)
Q='/home/claude/px/vid/leaningpipe/';STL=hx('10141e 262e3e 424e62 647288 8898ac a8b8c8 c6d2de e0e8ee f4f8fa ffffff ffffff')
BRS=hx('2a1206 52280a 7e4210 a8661c cc8e30 e6b44c f6d47c fdeab0 fff8dc ffffff ffffff')
o={};ms=[];n=8;L=5.2;R=.72
for s in(-1,1):
    for k in range(n):
        t=np.linspace(0,1,60);a=2*np.pi*k/n+s*t*2*np.pi*1.25;ms.append(tube(np.stack([R*(1+.16*np.abs(2*t-1)**8)*np.cos(a),L*(t-.5),R*(1+.16*np.abs(2*t-1)**8)*np.sin(a)],1),np.full(60,.052),n=8,cap=False)[0])
O._C['stent']=[('s',trimesh.util.concatenate(ms))]
d=sprite([('stent','.',STL,'cartilage')],w=120,h=330,ext=5.6,cen=(0,0,0),yaw=12,pitch=14,aon=14,aol=.4,edge=.012);o['stent']=dict(im=d['im'],m=d['m'])
# round brass mirror frame, facing us
th=np.linspace(0,2*np.pi,161);rm=[tube(np.stack([1.0*np.cos(th),1.28*np.sin(th),0*th],1),np.full(161,r),n=16,cap=False)[0] for r in(.075,)]
rm2=tube(np.stack([.915*np.cos(th),1.195*np.sin(th),0*th+.03],1),np.full(161,.022),n=8,cap=False)[0];bd=[trimesh.creation.icosphere(subdivisions=2,radius=.034) for _ in range(44)]
for i,b in enumerate(bd):a=2*np.pi*i/44;b.vertices=b.vertices+np.array([1.0*np.cos(a),1.28*np.sin(a),.075])
O._C['fr']=[('f',trimesh.util.concatenate(rm+[rm2]+bd))];d=sprite([('fr','.',BRS,'cartilage')],w=300,h=520,ext=3.55,cen=(0,-.02,0),yaw=0,pitch=0,aon=14,aol=.3,edge=.01);o['frame']=dict(im=d['im'],m=d['m'])
pickle.dump(o,open(Q+'a/prop.pkl','wb'));show([o['stent'],o['frame']],Q+'t/prop.png',k=1)
