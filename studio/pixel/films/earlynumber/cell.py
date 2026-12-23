"""one heart muscle cell cut open beside a tiny blood vessel. gold troponin sits on the thin filaments. 300 x 520"""
from relief import *
import pickle,time
W,HT=300,520;Y,X=np.mgrid[0:HT,0:W].astype(float);A_='/home/claude/px/vid/earlynumber/a/'
n1,n2,n3,n7=[noise(HT,W,s,i) for s,i in((1,13),(2,14),(3,15),(7,16))]
mx=lambda y:112+4*np.sin(np.asarray(y)/37.)+2.5*np.sin(np.asarray(y)/17.+1);vx=lambda y:74+3*np.sin(np.asarray(y)/51.+2)
P=dict(lum=hx('14040e 24081a 380c24 50122e 681a38 802640 9a364a b24c56 c86a68 e09284 f6c8b2'),endo=hx('4a1a3a 70304e 964a62 b46676 cc848a dea09e eabab4 f4d2ca fce6de fff6f0 ffffff'),gap=hx('0c1a2e 12263e 1a3450 244464 305678 40698c 527ca0 6a92b2 8aacc6 b0c8da dce8f0'),
 cyt=hx('06202a 0a2e3a 0e3c4a 144c5a 1a5c6a 226c7a 2e7e8a 42929a 62a8ac 90c2c2 c8e2de'),lip=hx('5a2c10 82461a a8642a c88440 dea25a ecbc78 f4d29a fae4bc fef2dc fffaf0 ffffff'),tail=hx('3a1c1c 583030 784848 966464 b08282 c8a0a0 dabcbc ead4d4 f4e8e8 ffffff ffffff'),
 thick=hx('1a0a38 2c1456 422276 5a3494 724aae 8a62c2 a27cd2 ba9ae0 d0b8ec e6d8f6 ffffff'),thin=hx('04302c 08483e 0e6252 167c66 24967a 3eae8e 5ec4a2 86d6ba b0e6d2 d8f4e8 ffffff'),z=hx('3a0a1c 5c142c 80223e a23450 c04c64 d66a7a e68c94 f2b0b0 f8d0cc fcebe6 ffffff'),mito=hx('4a1606 722608 9a3c10 bc561c d47230 e68e4c f0aa6e f6c492 fadcb8 fdf0de ffffff'))
KS=list(P);ID={k:i for i,k in enumerate(KS)};PL=[P[k] for k in KS];SARC=128.;Z0=20.
COLT=[134,162,190,218,246,274,302];COLK=[148,176,204,232,260,288];HOLES=[(146,15),(258,18),(352,15)]
wob=lambda y:2.2*np.sin(np.asarray(y)/60.)
BEADS=[(x+float(wob(y)),y) for x in COLT[:-1] for k in range(-1,5) for y in [Z0+k*SARC+q for q in(-46,-30,-14,14,30,46)] if 6<y<512]
def tube(z,m,gl,d,r,lev,mat,g=.4,h=1.):
    k=d<r;zz=lev+h*np.sqrt(np.clip(r*r-d*d,0,None));k&=zz>z;z[k]=zz[k];m[k]=ID[mat];gl[k]=g;return k
def build(dam=0.):
    z=np.full(X.shape,-9.)+.8*n3;m=np.full(X.shape,ID['cyt']);gl=np.full(X.shape,.25);t=.02*n2+.05*n7;M_=mx(Y);V_=vx(Y)
    r=np.random.default_rng(3)
    for i in range(420):                                         # glycogen grains
        x,y=r.uniform(116,300),r.uniform(0,520);k=tube(z,m,gl,np.hypot(X-x,Y-y),r.uniform(1.6,2.8),-9,'cyt',.2);t[k]+=.14
    xw=X-wob(Y);ph=((Y-Z0+SARC*4)%SARC);dz=np.minimum(ph,SARC-ph)      # distance to the nearest Z line
    for c in COLK:
        d=np.abs(xw-c);r_=np.where(dz>16,4.6*np.sqrt(np.clip((dz-16)/6,0,1)),0);k=tube(z,m,gl,d,r_,-2,'thick',.35);t[k]+=(.10*np.sin(Y*1.3+xw*.9))[k]
        for s in(-1,1):                                          # heads
            hy=((Y+ (7 if s>0 else 0)+400)%14)-7;k=(dz>22)&(dz<56);dd=np.hypot(xw-c-s*6.2,hy);k2=(dd<2.8)&k;zz=-1+np.sqrt(np.clip(7.8-dd**2,0,None));k2&=zz>z;z[k2]=zz[k2];m[k2]=ID['thick'];t[k2]+=.10
    for c in COLT:
        for s in(-1,1):d=np.abs(xw-c-s*1.7*np.sin(Y*.30));k=tube(z,m,gl,np.where(dz<54,d,99),2.7,-1+0*s,'thin',.4);t[k]+=(.05*np.sin(Y*1.5))[k]
    zz_=np.abs(((X/14.)%2)-1)*6-3;k=(np.abs(np.where(ph<SARC/2,ph,ph-SARC)-zz_)<3.4)&(X>124);d=np.abs(np.where(ph<SARC/2,ph,ph-SARC)-zz_);q=2+1.4*np.sqrt(np.clip(11.5-d*d,0,None));k&=q>z;z[k]=q[k];m[k]=ID['z'];t[k]+=.02
    # membrane: two rows of heads, tails between
    hole=np.zeros(X.shape)
    for y,w in HOLES:hole=np.maximum(hole,np.clip(1.25-np.abs(Y-y+3*np.sin(X*.7))/(w*max(dam,.001)),0,1)*(dam>0))
    op=hole>.25;k=(np.abs(X-M_)<11)&~op;z[k]=(3+1.4*np.sin(Y*1.9)+.4*n1)[k];m[k]=ID['tail'];t[k]=0
    for s in(-1,1):
        by=((Y+(3.6 if s>0 else 0))%7.2)-3.6;d=np.hypot(X-M_-s*9.4,by);kk=(d<4.0)&~op;q=5+np.sqrt(np.clip(16-d*d,0,None));kk&=q>z-3;z[kk]=q[kk];m[kk]=ID['lip'];t[kk]=.02;gl[kk]=.5
    for y,w in HOLES:                                            # curled broken edges
        if dam>0:
            for s in(-1,1):
                for j in range(5):
                    a=j*.75;x_,y_=float(mx(y+s*w*dam*1.02))+9.4*math.cos(a+ .2),y+s*w*dam*1.0+s*(3.-5*math.sin(a*.8));tube(z,m,gl,np.hypot(X-x_,Y-y_),4.0,6,'lip',.5)
    # gap between cell and vessel, vessel wall, blood
    k=(X<M_-13)&(X>V_);z[k]=(-13+1.0*n3)[k];m[k]=ID['gap'];t[k]=(.06*n7+.04*np.sin(X*.8+Y*.11))[k];gl[k]=.15
    yy=((Y+30)%92)/92.;slit=np.zeros(X.shape,bool)
    for y,w in HOLES:slit|=np.abs(Y-y)<7
    d=np.abs(X-V_-0);r_=4.2+5.0*np.exp(-((yy-.5)/.16)**2);k=(d<r_)&~slit;z[k]=(-3+np.sqrt(np.clip(r_**2-d**2,0,None))*1.1)[k];m[k]=ID['endo'];t[k]=.03*n2[k];gl[k]=.4;nu=k&(d<r_*.55)&(np.abs(yy-.5)<.13)
    L=X<V_-np.where(slit,0,r_)*.7;u=np.clip((V_-X)/78.,0,1);q=-8-30*np.sin(np.clip(u,0,1)*np.pi/2);kk=L&(m!=ID['endo']);z[kk]=q[kk];m[kk]=ID['lum'];t[kk]=(-.24+.04*np.sin(Y*.14+3*np.sin(X*.06))+.02*n2)[kk]
    # mitochondria under the membrane
    for x,y,rx,ry,a in((286,84,17,38,.05),(286,212,17,40,-.06),(286,340,17,38,.04),(286,466,17,38,-.03)):
        c,s=math.cos(a),math.sin(a);U=((X-x)*c+(Y-y)*s)/rx;V=(-(X-x)*s+(Y-y)*c)/ry;e=np.abs(U)**2.4+np.abs(V)**2.8;k=e<1;q=6+7*np.sqrt(np.clip(1-e,0,1));k&=q>z-2;cr=np.sin(V*21+1.5*np.sin(U*3))*(np.abs(U)<.72)*(np.abs(V)<.86);z[k]=(q+1.6*cr)[k];m[k]=ID['mito'];t[k]=(.10*cr)[k];gl[k]=.4
    v=shade(z,gl*.8,t);im=paint(v,m,PL);im=lines(im,z,m,6.5,(8,6,20));im[nu]=(im[nu]*np.array([.62,.42,.80])).astype(np.uint8)
    g=im.astype(float)@np.array([.3,.59,.11]);k=np.isin(m,[ID[q] for q in('cyt','thick','thin','z','mito')]);d_=im.copy();d_[k]=np.clip(im[k]*.42+g[k][:,None]*np.array([.42,.46,.60])*.95,0,255).astype(np.uint8);return dict(a=im,b=d_)
if __name__=='__main__':
    t0=time.time();o=dict(ok=build(),dam=[build(q) for q in(.3,.65,1.)]);pickle.dump(o,open(A_+'cell.pkl','wb'));print('cell',time.time()-t0);cv2.imwrite(A_+'../tmp/cell.png',np.concatenate([o['ok']['a'],o['dam'][2]['a'],o['dam'][2]['b']],1)[...,::-1])
