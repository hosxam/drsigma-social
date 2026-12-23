from byk import *
D_='/home/claude/px/vid/quietfilter/';r=np.random.default_rng(8)
u=np.unique(F_LEG);P=V0[u];P=P[(P[:,0]>0)&(P[:,1]<-4.0)&(P[:,1]>-8.05)&((P[:,2]>-.12)|(P[:,1]<-6.9))&~((P[:,1]<-7.55)&(P[:,2]>.35))];P=P[r.permutation(len(P))];SP=[]
for p in P:
    low=p[1]<-6.2;g=.27 if low else .36
    if r.random()>(.95 if low else .55):continue
    if all(np.linalg.norm(p-q[:3])>g for q in SP):SP.append(np.r_[p,r.uniform(.06,.14)*(1 if r.random()<.8 else 1.35)])
SP=np.array(SP);R=SP.copy();R[:,0]*=-1;R[:,1:3]+=r.normal(0,.06,(len(R),2));SP=np.concatenate([SP,R]);print(len(SP))
for n in('legs','wide'):
    o=pickle.load(open(D_+f'a/{n}.pkl','rb'))
    for k in('sw','bl'):
        for f in o.get(k,[]):
            if 'A' not in f:continue
            A=f.pop('A').astype(float);k_=A[...,0]<90;Q=A[k_];w=1+.30*vn(Q+30,6.,4)+.18*vn(Q+30,14.,5);D=np.full(len(Q),9.);I=np.full(len(Q),-1)
            for i,s in enumerate(SP):d=np.linalg.norm(Q-s[:3],axis=1)/s[3]*w;m=d<D;D[m]=d[m];I[m]=i
            a=np.full(k_.shape,9.,np.float32);a[k_]=np.minimum(D,9);b=np.full(k_.shape,-1,np.int16);b[k_]=I;f['d']=a;f['id']=b
    o['ys']=SP[:,1];pickle.dump(o,open(D_+f'a/{n}2.pkl','wb'))
