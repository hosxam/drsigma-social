"""a block of the cervix lining: living surface on top (height field), cut front face below with every layer, and one raised growth that goes down"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
W,H=300,560;AD='/home/claude/px/vid/seenflames/';BACK,FRONT=150,262;CX=158
Y,X=np.mgrid[0:H,0:W].astype(float);NR=260
NOR=hx('4a0c22 76182e 9e2c3c c24a4e de6e64 f0947e fbb89c ffd8bc ffeede');LES=hx('1e0c38 3c1a54 64286a 923c70 bc586e de8472 f4b088 ffd8ae fff2d8')
def smooth(a,b,x):q=np.clip((x-a)/(b-a),0,1);return q*q*(3-2*q)
# --- height of the surface: x 0..300, d 0 front .. 1 back
def surf():
    x=np.arange(W)[None].repeat(NR,0).astype(float);d=np.linspace(0,1,NR)[:,None].repeat(W,1);r=np.hypot((x-CX)/58,(d-.10)/.36);k=smooth(1.05,.55,r)
    kn=np.zeros_like(x);R=np.random.default_rng(6)
    for i in range(34):
        a=R.uniform(0,6.28);q=R.uniform(0,.98)**.6;cx,cd=CX+58*q*np.cos(a),.10+.36*q*np.sin(a);s=R.uniform(7,13);kn=np.maximum(kn,R.uniform(5,11)*np.sqrt(np.clip(1-((x-cx)/s)**2-((d-cd)*165/s)**2,0,1)))
    h=6*np.sin(x/62+.4)+4*np.sin(d*5+x/90)+k*(30+kn)+.5*gaussian_filter(np.random.default_rng(1).normal(0,3,x.shape),3.);h-=14*np.abs((x-150)/150)**2.4
    return x,d,h,k
def top():
    x,d,h,k=surf();gy,gx=np.gradient(h);gy=gy/((FRONT-BACK)*1.6/NR)
    N=np.stack([-gx,gy*0+1,-(-gy)*-1],-1);N=np.stack([-gx,np.ones_like(h),gy],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)   # x right, y up, z towards us (d falls towards us)
    L=np.array([-.55,.66,.42]);L/=np.linalg.norm(L);df=np.clip(N@L,0,1);Hh=L+np.array([0,.45,.9]);Hh/=np.linalg.norm(Hh);sp=np.clip(N@Hh,0,1)
    n1=noise(NR,W,2.,3);n2=noise(NR,W,9,4);v=.04+.68*df+.035*n1+.05*n2-.22*d+.55*sp**46;ves=np.zeros_like(h);R=np.random.default_rng(9)
    for i in range(16):
        x0=R.uniform(0,W);d0=R.uniform(0,1);p=[(x0,d0*165)];a=R.uniform(0,6.28)
        for j in range(8):a+=R.uniform(-.7,.7);p.append((p[-1][0]+9*np.cos(a),p[-1][1]+9*np.sin(a)))
        dd,_=polyd(x,d*165,np.array(p));ves=np.maximum(ves,np.clip(1.3-dd,0,1)*(1-k))
    g=noise(NR,W,3.2,12);a=ramp(np.clip(v-.10*ves,0,.99),NOR,.8) if 0 else None
    bb=np.tile(B8,(NR//8+1,W//8+1))[:NR,:W];f=lambda p,v:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+bb*.8),0,len(p)-1).astype(int)]
    A=f(NOR,v-.20*ves);B=f(LES,v+.05*g-.02);A=np.where((k>.42+.10*n1)[...,None],B,A);rim=(np.abs(k-.42-.10*n1)<.07);A[rim]=A[rim]*.62
    im=np.zeros((H,W,3),np.uint8);m=np.zeros((H,W),bool);ys=np.zeros((NR,W))
    for i in range(NR-1,-1,-1):
        y0=lp(FRONT,BACK,d[i,0]**.92)-h[i];ys[i]=y0;yi=np.round(y0).astype(int)
        for q in range(3):
            yy=np.clip(yi+q,0,H-1);im[yy,np.arange(W)]=A[i];m[yy,np.arange(W)]=1
        for xx in np.flatnonzero(yi<yi):pass
        if i:
            y1=np.round(lp(FRONT,BACK,d[i-1,0]**.92)-h[i-1]).astype(int)
            for xx in np.flatnonzero(y1>yi+3):im[yi[xx]:y1[xx],xx]=A[i,xx];m[yi[xx]:y1[xx],xx]=1
    sil=np.array([np.argmax(m[:,i]) for i in range(W)]);
    for i in range(W):im[max(0,sil[i]-2):sil[i],i]=(20,3,10);m[max(0,sil[i]-2):sil[i],i]=1
    return im,m,ys[0],k[0],sil
def face(yf,k0):
    """layers of the front face. u = depth in px under the skin line"""
    u=Y-yf[None];BD=62+7*np.sin(X/21+.5)+4*np.sin(X/9.);n=noise(H,W,7,5);dx=X-CX;dep=np.where(np.abs(dx)<74,0,0)
    # the growth: wide cap, then tongues running down
    w=np.interp(u,[-20,0,30,62,95,130,165,196,214],[60,58,55,56,50,42,34,20,0]);G=(np.abs(dx+3*np.sin(u/17))<w+4.5*n)&(u<206)
    for cx,r,l in((-38,9,150),(22,11,190),(48,8,132),(-10,12,214)):G|=(np.abs(dx-cx-4*np.sin(u/21+cx))<r*np.clip((l-u)/40,0,1)**.5+1.5*n)&(u<l)&(u>30)
    R=np.random.default_rng(2);P=[];T=[]
    def scat(n_,cond,sp,ty):
        c=np.stack([R.uniform(-6,W+6,n_),R.uniform(120,H+4,n_)],1);keep=[]
        ix=np.clip(c[:,0].astype(int),0,W-1);iy=np.clip(c[:,1].astype(int),0,H-1);ok=cond[iy,ix];c=c[ok];sq=sp[iy,ix][ok] if not np.isscalar(sp) else np.full(len(c),sp);uu=u[iy,ix][ok];tr=[];g={}
        for j,(q,s) in enumerate(zip(c,sq)):
            sx,sy=(s,s) if ty else (s*(1+.9*np.clip(1-uu[j]/62,0,1)),s*(1-.42*np.clip(1-uu[j]/62,0,1)));key=(int(q[0]//30),int(q[1]//30));bad=False
            for a in(-1,0,1):
                for b in(-1,0,1):
                    for z in g.get((key[0]+a,key[1]+b),()):
                        if ((z[0]-q[0])/(sx+z[2])*2)**2+((z[1]-q[1])/(sy+z[3])*2)**2<1:bad=True;break
                    if bad:break
                if bad:break
            if not bad:e=(q[0],q[1],sx,sy);g.setdefault(key,[]).append(e);keep.append(e)
        return np.array(keep)
    ep=(u>-3)&(u<BD+3)&~G;H_=scat(60000,ep,np.interp(u,[0,20,45,58,70],[11,10.5,8.5,6.2,5.6]),0);Gc=scat(60000,G&(u>-3),8.8,1);C_=np.concatenate([H_,Gc]);ty=np.r_[np.zeros(len(H_)),np.ones(len(Gc))].astype(int)
    d1=np.full((H,W),1e9);d2=d1.copy();I=np.zeros((H,W),int);LIM=(u>-3)&((u<BD+3)|G)
    for j,(cx,cy,sx,sy) in enumerate(C_):
        x0,x1,y0,y1=int(max(0,cx-sx*2)),int(min(W,cx+sx*2+1)),int(max(0,cy-sy*2)),int(min(H,cy+sy*2+1));s=np.s_[y0:y1,x0:x1]
        if x1<=x0 or y1<=y0:continue
        d=np.sqrt(((X[s]-cx)/sx)**2+((Y[s]-cy)/sy)**2)+(0 if (ty[j]==1) else 0);d=np.where(G[s]==(ty[j]==1),d,9e9);kk=d<d1[s];d2[s]=np.where(kk,d1[s],np.minimum(d2[s],d));I[s]=np.where(kk,j,I[s]);d1[s]=np.where(kk,d,d1[s])
    q=C_[I];ex,ey=(X-q[...,0])/q[...,2],(Y-q[...,1])/q[...,3];gap=(d2-d1)*np.minimum(q[...,2],q[...,3]);ton=R.uniform(-.10,.10,len(C_))[I];n1=noise(H,W,1.2,7)
    v=.56+ton-.34*(ey+.5*ex)+.04*n1-.28*np.clip(1-gap/3.,0,1);im=np.zeros((H,W,3),np.uint8)
    # stroma
    st=.40+.10*noise(H,W,5,21,3)+.12*np.sin((Y+9*noise(H,W,16,4,3)+.12*X)/4.4)-.10*np.clip((u-120)/160,0,1);im[:]=ramp(np.clip(st,0,.99),hx('26081e 420f2a 641c38 8a3048 ac4c5a c87070 e29c90 f6cab4'),.9)
    for i in range(46):
        x0=R.uniform(-40,W);y0=R.uniform(330,H);p=bez([(x0,y0),(x0+22,y0+R.uniform(-9,9)),(x0+50,y0+R.uniform(-9,9)),(x0+74,y0)],12);dd,_=polyd(X,Y,p);kk=dd<.7;im[kk]=(240,176,160) if i%2 else (96,24,52)
    for cx,cy,rx,ry in((42,352,19,10),(262,372,22,11),(70,436,26,12),(232,470,30,13),(120,512,24,11)):
        e=((X-cx)/rx)**2+((Y-cy)/ry)**2;im[e<1.5]=(40,6,22);im[e<1.32]=(236,120,104);im[e<1.0]=(110,14,30);kk=e<.82;im[kk]=ramp(np.clip(.6-.3*(Y-cy)/ry-.15*(X-cx)/rx,0,.99),hx('46060f 7c0e1c b41e28 de4438'),.8)[kk]
    hp=(u>=0)&(u<BD)&~G;a=ramp(np.clip(v+.10*(1-u/62)+.06,0,.99),hx('7a2036 a83a48 cc5e5a e8866e f8ae88 ffd2a8 fff0d2'),.7);im[hp]=a[hp];im[hp&(gap<.95)]=(110,24,48)
    fr=np.interp(u,[0,16,45,62],[.13,.17,.27,.33]);k_=(ex**2+(ey*1.15)**2)/fr**2;im[hp&(k_<1)]=(70,24,78);im[hp&(k_<.45)&(ey<0)]=(140,74,140)
    gp=G&(u>=0);a=ramp(np.clip(v-.02,0,.99),hx('120e3a 20205e 323a8a 4c58b4 7480d4 a4aeec dee2ff'),.7);im[gp]=a[gp];im[gp&(gap<1.0)]=(18,4,34);a1=R.uniform(-.09,.09,(len(C_),2))[I];sz=R.uniform(.29,.41,len(C_))[I];k_=((ex-a1[...,0])**2+(ey-a1[...,1])**2)/sz**2;im[gp&(k_<1)]=(14,4,30);im[gp&(k_<.68)]=(44,14,66);im[gp&(k_<.24)&(ey<0)]=(128,70,160)
    e=np.abs(u-BD);for_=(~G)&(u>0)
    for o,c in((2.2,(48,8,34)),(1.3,(255,214,130)),(.5,(255,240,190))):im[for_&(e<o)]=c
    Ge=G^(cv2.erode(G.astype(np.uint8),np.ones((3,3)))>0);im[Ge&(u>2)]=(12,2,24);im[(np.abs(u)<1.2)]=(255,226,190);im[(u>=1.2)&(u<2.4)]=(70,14,40)
    return im,u,G&(u>=0),C_,ty
if __name__=='__main__':
    t_,m,yf,k0,sil=top();f,u,G,C_,ty=face(yf,k0);im=t_.copy();fm=u>=-.5;im[fm]=f[fm];m|=fm;dark=im.copy();dd=(f*np.array([.20,.16,.26])+np.array([10,4,14])).astype(np.uint8);dark[fm]=dd[fm];e=np.abs(u)<1.6;dark[e]=(255,214,180)
    pickle.dump(dict(im=im,dark=dark,m=m,face=fm,u=u.astype(np.float32),G=G,yf=yf,sil=sil,cells=C_,ty=ty,W=W,H=H),open(AD+'a/tis.pkl','wb'));o=np.concatenate([im,dark],1);o[~np.concatenate([m,m],1)]=(10,24,40);cv2.imwrite(AD+'t/tis.png',cv2.resize(o,None,fx=2,fy=2,interpolation=0)[...,::-1]);print(len(C_))
