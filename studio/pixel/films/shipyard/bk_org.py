"""real lungs (with a map of where the scar grows: low and outside, both sides), airways, and the cleaning cell"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
D='/home/claude/px/vid/shipyard/'
c=dict(cen=(.004,.500,.0),ext=.40,w=300,h=440,yaw=-6,pitch=3)
l=sprite([('lung','.','lung','lung')],aon=24,**c);X=l['P'].astype(float);m=l['m'];x,y=X[...,0],X[...,1];y0,y1=y[m].min(),y[m].max();lx=np.abs(x-.004);
rowmax=np.array([lx[i][m[i]].max() if m[i].any() else .1 for i in range(m.shape[0])])[:,None];low=np.clip((.56-(y-y0)/(y1-y0))/.50,0,1);out=np.clip((lx/rowmax-.42)/.50,0,1);n1=vn(X,60,3);f=np.clip(low*1.05*(.25+.95*out)+.10*n1*(low>0)+.18*low**2,0,1)*(low>0)
net=np.minimum(np.abs(vn(X,150,5)),np.abs(vn(X,190,9)));l['scar']=np.where(m,f,0).astype(np.float32);l['net']=np.where(m,net,9).astype(np.float32);l['lum']=((l['im']@np.array([.3,.59,.11]))/255).astype(np.float32)
t=sprite([('bronchus','.','cart','tube'),('trachea','.','cart','cartilage')],aon=20,aol=.02,**c)
def g(d,ks):return {k:d[k] for k in ks}
px=lambda q:tuple(float(v) for v in l['pix'](np.array(q)));o=dict(lung=g(l,('im','m','scar','net','lum')),tree=g(t,('im','m')),tra=[px(p) for p in((0,.70,.0),(0,.62,-.0),(0,.56,-.0))]);print(o['tra'],flush=True)
ico=trimesh.creation.icosphere(subdivisions=6);v0=np.asarray(ico.vertices);LAV=hx('140a2c 261648 3c2668 543a8a 6e52a8 8a6ec2 a68cd6 c0aae6 d8c8f2 ece2fa ffffff');NUC=hx('0c0628 18103e 281c5a 3a2c78 4e4094 6656ae 8070c4 9c90d8 bab2ea dad6f6 ffffff');C=[]
for i in range(14):
    k=min(1,i/9);ph=i*.35;n_=vn(v0+np.array([0,ph*.25,ph*.1]),1.7,3);n2=vn(v0+ph*.12,4.2,7);r=1+.10*n_+.055*n2;p=v0*r[:,None];ax=np.abs(p[:,0]);rim=np.exp(-((ax-.86)/.16)**2)
    p=p*np.array([1+.62*k,1-.20*k,1-.12*k]);e=np.sign(p[:,0])*np.clip(ax-.55,0,1)*k;ang=np.arctan2(p[:,2],p[:,1]);p[:,0]+=e*(.55+.35*np.sin(3*ang+i*.2));p[:,1:]*=(1+.30*k*rim*np.sin(4*ang+1+i*.15))[:,None]
    O._C['mc']=[('mc',trimesh.Trimesh(p,ico.faces,process=False))];d=sprite([('mc','.',LAV,'lobe')],cen=(0,0,0),ext=2.9,w=250,h=140,yaw=0,pitch=12,aon=16,aol=.6,edge=.02);P=d['P'];q=((P[...,0]+.30)/.44)**2+((P[...,1]-.10)/.36)**2;q=np.minimum(q,((P[...,0]-.12)/.36)**2+((P[...,1]-.26)/.24)**2);kk=d['m']&(q<1)&(P[...,2]>0);L_=(d['im']@np.array([.3,.59,.11]))/255;im=d['im'];b=np.tile(B8,(18,32))[:140,:250];im[kk]=NUC[np.clip(np.floor((L_*.72+.05*vn(P,9,2))*11+b*.8),0,10).astype(int)][kk];im[d['m']&(np.abs(q-1)<.09)&(P[...,2]>0)]=(24,12,56)
    r_=np.random.default_rng(4)
    for j in range(26):
        a,b_=r_.uniform(-1.1,1.1)*(1+.5*k),r_.uniform(-.7,.7);kk=d['m']&(np.hypot(P[...,0]-a,P[...,1]-b_)<r_.uniform(.035,.075))&(P[...,2]>0)&(q>1.1);im[kk]=np.clip(im[kk]*.55+np.array([130,84,120])*.5,0,255).astype(np.uint8) if j%2 else np.clip(im[kk]*.8+50,0,255).astype(np.uint8)
    C.append(g(d,('im','m')));print(i,flush=True)
o['mac']=C;pickle.dump(o,open(D+'a/org.pkl','wb'))
S=l['im'].copy();b=np.tile(B8+.5,(55,38))[:440,:300];k=(l['scar']>.25)&(net<.05+.16*l['scar']);S[k]=(236,220,190);show([l,dict(im=S,m=m),t]+[dict(im=np.pad(C[i]['im'],((0,300),(0,0),(0,0))),m=np.pad(C[i]['m'],((0,300),(0,0)))) for i in(0,5,12)],D+'t/org.png',(20,40,50),1)
