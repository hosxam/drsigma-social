"""the kidney filter as glass-walled loops hanging like a chandelier (blood seen inside) + ivory octopus cells; platelets; staircase; small cells"""
from rend import *
import math,time;t0=time.time();Q=OUT
def spl(p,n=60):
    from scipy.interpolate import CubicSpline
    p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def filt():
    S=Scene();r=np.random.default_rng(12);R0=np.array([150,92,-10.]);LP=[]
    # way in (left, wide) and way out (right, thinner)
    LP.append((spl([(78,-40,0),(84,10,0),(104,52,0),(134,84,-4),(150,118,-6)],60),np.linspace(23,17,60)));LP.append((spl([(214,-40,-12),(206,14,-12),(190,50,-12),(164,84,-12),(152,118,-10)],60),np.linspace(16,14,60)))
    N=21
    for i in range(N):
        row=0 if i<8 else 1 if i<15 else 2
        if row==0:a=-112+32*i;L=168-9*abs(i-3.5);z=-34
        elif row==1:a=-96+32*(i-8);L=146;z=6
        else:a=-85+34*(i-15);L=112;z=42
        a=math.radians(a+r.uniform(-5,5));L*=r.uniform(.95,1.06);d=np.array([math.sin(a)*.86,math.cos(a),0]);p=np.array([d[1],-d[0],0]);w=r.uniform(24,31)*(1 if row<2 else .85);k=r.choice([-1,1]);zz=lambda q:np.array([0,0,z*min(1,q*2.2)+9*k*math.sin(q*7)]);b=r.uniform(-14,14)
        C=[R0+[0,22,0]]+[R0+[0,22,0]+d*L*q+p*(w*s*math.sin(min(1,q*1.25)*2.0)+b*math.sin(q*3.1)+5*math.sin(q*9+i)*s)+zz(q)*(1 if s>0 else .8) for q,s in((.28,1),(.55,1),(.82,1))]+[R0+[0,22,0]+d*L*1.02+p*b*.2+zz(1)]+[R0+[0,22,0]+d*L*q+p*(w*s*math.sin(min(1,q*1.25)*2.0)+b*math.sin(q*3.1)+5*math.sin(q*9+i)*s)+zz(q)*.8 for q,s in((.82,-1),(.55,-1),(.28,-1))]+[R0+[0,22,-4]]
        LP.append((spl(C,130),11.5+1.5*np.sin(np.linspace(0,20,130)+i)))
    for i,(C,rr) in enumerate(LP):S.tube(C,rr,1,at=float(i),k=26)
    pods=[[0,0]]
    q=S.cast(R=np.eye(3),c=(150,260,0),aon=20,aol=40);A=q['A'];m=q['m'];pt=q['part'];s=A[...,0];th=A[...,1];li=np.where(pt==1,np.round(A[...,2]),-1).astype(int)
    lat=np.cos(th);v=light(q['N'],q['ao'],None,0,.20,.56);sp=np.clip(q['N']@HH,0,1);e=edges(q['P'],m,7);n=vn(q['P']+300,.05,3)
    return dict(m=m,pt=pt.astype(np.int8),s=s.astype(np.float32),lat=lat.astype(np.float32),fz=q['N'][...,2].astype(np.float32),li=li.astype(np.int16),v=v.astype(np.float32),sp=(sp**40).astype(np.float32),e=e,pA=A.astype(np.float32),n=n.astype(np.float32),z=q['P'][...,2].astype(np.float32),L=[float(np.linalg.norm(np.diff(C,axis=0),axis=1).sum()) for C,_ in LP],C=[C.astype(np.float32) for C,_ in LP],pods=np.array(pods)[:,:2])
def cell(vf,pal,size,R,ext=2.5,hf=.03,gl=.35,seed=0):
    v,f=vf;S=Scene();S.add(v*size/ext*np.array([1,-1,1]),f,np.c_[v,np.zeros(len(v))],1);s=int(size);q=S.cast(R=R,c=(0,0,0),w=s,h=s,aon=10,aol=size*.6);n=vn(q['A'][...,:3]+9,5.,seed);vv=light(q['N'],q['ao'],hf*size*n,gl,.2,.56)+.05*n;pid=np.where(q['m'],1,255);e=q['m']&~(cv2.erode(q['m'].astype(np.uint8),np.ones((3,3)))>0);pid[e]=0;return dict(im=color(pid,np.clip(vv,0,.99),{0:hx('1c0616 1c0616'),1:pal}),m=q['m'])
ico=trimesh.creation.icosphere(4)
def plate(i):v=np.asarray(ico.vertices);v=v*np.array([1,1,.42]);v=v*(1+.17*vn(v+9,1.9,i)+.10*vn(v+9,4.5,i+20))[:,None];return v,ico.faces
def spiky(i):
    v=np.asarray(ico.vertices);r=np.random.default_rng(i);k=1+.12*vn(v+9,3.,i)
    for _ in range(8):d=r.normal(size=3);d/=np.linalg.norm(d);k=k+.62*np.exp(-((1-v@d)/.035))
    return v*k[:,None]*[1,1,.7]*.8,ico.faces
def stairs():
    TR,RS,WL,SK_,RG,RD=range(1,7);S=Scene();fl=np.array([1,-1,1])
    def bx(x0,x1,y0,y1,z0,z1,mid):
        e=trimesh.creation.icosphere(5);v=np.asarray(e.vertices);n=40;q=np.sign(v)*np.abs(v)**(2/n);q/=np.maximum(1e-9,(np.abs(q)**n).sum(1,keepdims=True)**(1/n));v=q*[(x1-x0)/2,(y1-y0)/2,(z1-z0)/2]+[(x0+x1)/2,(y0+y1)/2,(z0+z1)/2];S.add(v*fl,e.faces,np.c_[v,np.zeros(len(v))],mid)
    st=[]
    for i in range(9):
        x=5.5-i*1.55;y=4.6-i*1.05;bx(x-1.7,x+.06,y-.20,y,-3.2,3.2,TR);bx(x-1.56,x+9,-5.,y-.18,-3.0,3.0,RS);st.append((x-.8,y))
    bx(-30,30,-20,20,-4.0,-3.05,WL);bx(-30,30,-12,-4.72,-6,5.2,RD)
    for x,y in st:
        a=np.array([[x,y,2.6],[x,y+2.6,2.6]]);C=np.linspace(a[0],a[1],8);S.tube(C*fl,.09,RG,k=10)
    C=np.linspace(np.array([st[0][0]+2,st[0][1]+2.6+1.35,2.6]),np.array([st[-1][0],st[-1][1]+2.6,2.6]),40);S.tube(C*fl,.20,RG,k=14)
    sc=25;Rr=rot(44,20);q=S.cast(R=Rr,c=(-1.2,-.2,0),aon=22,aol=60,scale=sc);A=q['A'];x,y,z=A[...,0],A[...,1],A[...,2];pt=q['part'];n=vn(np.stack([x*.5,y*4,z*.35],-1)+40,1.5,3);n2=vn(A[...,:3]+40,.9,5);v=light(q['N'],q['ao'],None,.05,.20,.54)+.05*n*(np.isin(pt,(TR,RS,RG)))+.03*n2
    k=pt==WL;v[k]+=.03;dm=k&((np.abs(((x*.8)%1)-.5)+np.abs(((y*.8)%1)-.5))<.13);v[dm]+=.13;v[(pt==TR)&(q['N'][...,1]>.5)]+=.08;run=(np.isin(pt,(TR,RS)))&(np.abs(z)<1.7);pid=np.where(q['m'],pt,255);pid[run]=7;tr=run&(np.abs(np.abs(z)-1.45)<.10);pid[tr]=8
    e=edges(q['P'],q['m'],5)&(pt!=WL);pid[e]=9;P={TR:hx('3a1c10 6a3820 965632 be7c4c dca472 f2caa0 fee8cc'),RS:hx('4a4a66 74769a a0a4c4 c8cce0 e8eaf4 ffffff'),WL:hx('0c1a3c 162c58 224278 325c98 4a7cb6 74a2d0 a8c8e6'),RG:hx('2a120c 542818 80442a a86640 cc9062 ecbe92'),RD:hx('3a1c10 6a3820 965632 be7c4c dca472'),7:hx('14383c 1e5a5a 2e807a 4aa89a 7accba b4e8da'),8:hx('8a6a20 c09a38 e8c860 fae8a0'),9:hx('140a12 140a12')}
    im=color(pid,np.clip(v,0,.99),P);pj=[(( np.array([x_,y_,0.])*[1,1,1]-np.array([-1.2,.2,0]))@Rr.T*sc*[1,-1,1]+[150,260,0])[:2] for x_,y_ in st];return dict(im=im,st=np.array(pj))
if __name__=='__main__':
    o=dict(f=filt());print('filt',time.time()-t0,flush=True)
    LIL=hx('1a0c3a 34206a 54389a 7858c0 9c7cdc bea2f0 dcc8fa f6ecff ffffff')
    o['pl']={s:[cell(plate(i),LIL,s,rot(40*i,30+17*i,25*i),seed=i) for i in range(6)] for s in(20,30,46)};o['sp']=[cell(spiky(i),LIL,34,rot(40*i,20*i,0),ext=3.,seed=i) for i in range(4)];o['st']=stairs();print(time.time()-t0)
    pickle.dump(o,open(Q+'a/filt.pkl','wb'))
    f=o['f'];a=np.full((520,300,3),40,np.uint8);k=f['m'];a[k]=(np.clip(f['v'],0,1)[k][:,None]*np.where(f['pt'][k]==1,1,0)[:,None]*[255,120,110]+np.clip(f['v'],0,1)[k][:,None]*np.where(f['pt'][k]==2,1,0)[:,None]*[240,230,255]).clip(0,255);b=o['st']['im'];c=np.full((520,300,3),70,np.uint8)
    for r_,L in enumerate((o['pl'][20],o['pl'][30],o['pl'][46],o['sp'])):
        for i,d in enumerate(L):h=d['m'].shape[0];c[10+r_*60:10+r_*60+h,5+i*49:5+i*49+h][d['m']]=d['im'][d['m']]
    cv2.imwrite(Q+'t/f.png',cv2.resize(np.concatenate([a,b,c],1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))
