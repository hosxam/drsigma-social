from who import *
K.WHO='boy';K.JAW=0;V=K.head(0,0,0,0,0);V0=K.V0;u=np.unique(K.FB)
b=V[u];print('bounds',b[b[:,1]>6.5].min(0),b[b[:,1]>6.5].max(0))
for y in(8.4,8.1,7.8,7.5,7.2,6.9,6.6,6.3,6.0,5.8):
    k=u[(np.abs(V[u][:,1]-y)<.06)&(np.abs(V[u][:,0])<1.6)];q=V[k];print(y,'x',q[:,0].min().round(2),'z',q[:,2].min().round(2),q[:,2].max().round(2),'at z~-.5 x',q[np.abs(q[:,2]+.5)<.12][:,0].min().round(2) if (np.abs(q[:,2]+.5)<.12).any() else None,'z~-.2',q[np.abs(q[:,2]+.2)<.12][:,0].min().round(2) if (np.abs(q[:,2]+.2)<.12).any() else None)
m=[x for n,x in load('hra/brain.glb')];B=np.concatenate([np.asarray(x.vertices) for x in m]);print('brain',B.min(0),B.max(0))
vi,vo,F=pickle.load(open('/home/claude/px/vid/fullbox/a/vault.pkl','rb'));print('vault',vi.min(0),vi.max(0),vo.min(0),vo.max(0),F.shape)
v=np.asarray(RAW['h_skinc'].vertices)
for y in(.70,.66,.62,.58,.5,.4,.3,.25):
    q=v[(np.abs(v[:,1]-y)<.008)&(np.abs(v[:,0])<.2)];n=q[np.abs(q[:,2])<.02];print(y,'side x',n[:,0].min().round(3),'front z at x-.07',q[(np.abs(q[:,0]+.07)<.012)][:,2].max().round(3) if (np.abs(q[:,0]+.07)<.012).any() else None)
