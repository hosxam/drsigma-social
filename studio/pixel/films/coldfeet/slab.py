"""a block of her skin, cut open: feeding artery, small arteries with muscle rings, loops under the surface"""
from tod import *
VES,RNG,TOP,FRT,DEEP=60,61,62,63,64
rng=np.random.default_rng(4)
def cr(P,n=60):
    from scipy.interpolate import CubicSpline;P=np.array(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(L,P,axis=0)(np.linspace(0,L[-1],n))
XS=[34,92,150,208,266]
def surf(x):return 128+5*np.sin(x*.05)+3*np.sin(x*.021+1)
def paths():
    out=[]   # (curve, r, kind) kind 0 feeder,1 arteriole,2 loop
    out.append((cr([(-30,418,6),(60,410,10),(150,416,14),(240,408,10),(330,414,6)],90),np.full(90,17.),0))
    for i,x in enumerate(XS):
        j=(-1)**i;C=cr([(x-10,412,12),(x-4,376,16),(x+7*j,330,20),(x-5*j,288,20),(x,254,18)],60);out.append((C,np.interp(np.linspace(0,1,60),[0,.12,1],[13,10.5,8.5]),1))
        for k,dx in enumerate((-19,0,19)):
            sx=x+dx;y0=surf(sx)+32+3*np.sin(i*2+k);h=[(x,258,18),(x+dx*.55,236,20),(sx-5,212,20),(sx-6,y0+26,21),(sx-4,y0+4,22),(sx+1,y0-2,22),(sx+6,y0+6,21),(sx+7,y0+30,17),(sx+8,206,8),(x+27,226,2)];out.append((cr(h,64),np.interp(np.linspace(0,1,64),[0,.25,.6,1],[4.6,3.6,3.8,4.2]),2))
    # small veins, dark, behind
    out.append((cr([(-30,452,-14),(80,446,-12),(170,454,-12),(330,446,-14)],80),np.full(80,15.),3))
    for i,x in enumerate(XS):out.append((cr([(x+27,220,4),(x+26,262,-2),(x+30,330,-6),(x+22,400,-10),(x+16,444,-12)],50),np.interp(np.linspace(0,1,50),[0,1],[5,9]),3))
    return out
PA=paths()
def rad(r,kind,u,lv):
    if kind==0:return r
    if kind==3:return r*(1-.25*lv)
    if kind==1:return r*(1-lv*(.20+.50*(.5+.5*np.cos((u*6.0-.5)*2*np.pi))*ss(u,.06,.16)+.10))
    return r*(1-.66*lv)
def background():
    Y,X=np.mgrid[0:H,0:W].astype(float);P=np.stack([X,Y,0*X],-1);n1=vn(P,1/38.,3);n2=vn(P,1/11.,5);n3=vn(P,1/4.,7);s=surf(X);d=Y-s;s2=s+36+9*np.cos((X-150)/19*np.pi+.6*np.sin(X*.05));im=np.zeros((H,W,3));pid=np.zeros((H,W),int)
    bb=np.tile(B8,(H//8+1,W//8+1))[:H,:W];rp=lambda v,p,q=.8:hx(p)[np.clip(np.floor(np.clip(v,0,.999)*len(hx(p))+bb*q),0,len(hx(p))-1).astype(int)]
    der='3a1022 5a1c30 7e2f3e a4484c c4685e dc8a76 eeae94 f8ccb2';fat='5a2c10 8c4c1a b87830 d8a04a eec470 f8de9c fdf0c8';epi='3c1436 64264c 96405e c2646c e08e80 f2b69c fcd8c0'
    fb=np.abs(np.sin((X*.5+Y*1.1+26*n1)/9.));im[:]=rp(.42+.10*n1+.10*n2+.17*(fb>.90)-.12*(fb<.18)+.0004*(300-Y),der)
    # epidermis with cell rows
    k=(d>=0)&(Y<s2);r=(Y-s)/(s2-s);cw=np.abs(((X+6*np.floor(r*5))%12)-6);v=.80-.45*r+.05*n3;v[(cw<.8)]-=.13;v[np.abs((r*5)%1)<.10]-=.12;im[k]=rp(v,epi)[k]
    nu=k&(np.hypot(((X+6*np.floor(r*5))%12)-6-3,(((r*5)%1)-.5)*7)<1.8)&(r>.3);im[nu]=(92,34,84);e=np.abs(Y-s2)<1.3;im[e]=(64,14,44)
    # fat lobules at the bottom
    fy=470+9*np.sin(X*.045);k=Y>fy;c=vn(P,1/17.,11);im[k]=rp(.62+.22*c+.05*n2,fat)[k];im[np.abs(Y-fy)<1.4]=(80,30,20)
    # surface: receding skin plane above the cut
    t=d<0;hz=s-86-6*np.sin(X*.03);u=np.clip((s-Y)/86.,0,1);gr=np.sin(X*.22*(1+.4*u)+3*n1)*np.sin((s-Y)*.30*(1+u)+X*.05);v=.72-.30*u+.06*gr+.04*n3+.05*n1;skin=np.zeros((H,W));sk=t&(Y>hz);return im.astype(np.uint8),sk,v,(Y<=hz)&t
if __name__=='__main__':
    import time;t=time.time();im,sk,v,air=background();o=dict(bg=im,sk=sk,sv=(np.clip(v,0,1)*255).astype(np.uint8),air=air,lv=[],paths=[(C[:,:2].astype(np.float32),k) for C,r,k in PA])
    for lv in np.linspace(0,1,10):
        S=Scene()
        for C,r,kd in PA:
            u=np.linspace(0,1,len(C));rr=rad(r,kd,u,lv);S.tube(C,rr,kd,k=14);n=len(C);S.A[-1][:,2]=np.repeat(u,15)
        for C,r,kd in PA:
            if kd!=1:continue
            u=np.linspace(0,1,len(C));T=np.gradient(C,axis=0);rr=rad(r,1,u,lv)
            for m in range(1,6):
                i=int(np.argmin(np.abs(u-(m+.5)/6.)));ax=nrm(T[i]);a1=nrm(np.cross(ax,[0,0,1]));b1=np.cross(ax,a1);R_=rr[i]+2.2+1.0*lv;th=np.linspace(0,2*np.pi,26)
                for off in(-3.6,0,3.6):S.tube(C[i]+ax*off+R_*(np.cos(th)[:,None]*a1+np.sin(th)[:,None]*b1),2.3+.9*lv,7,k=7)
        z=S.cast(R=np.eye(3),c=(150,260,0),aon=8,aol=24);b=light(z['N'],z['ao'],None,.42,.14,.60);p=z['part'].copy();e=edges(z['P'],z['m'],5);ol=(cv2.dilate(z['m'].astype(np.uint8),np.ones((3,3)))>0)&~z['m'];sh=np.roll(np.roll(z['m'],5,0),4,1)&~z['m'];o['lv'].append(dict(p=p.astype(np.int8),v=(np.clip(b,0,1)*255).astype(np.uint8),e=e|ol,sh=sh))
        print(round(time.time()-t,1),flush=True)
    pickle.dump(o,open(OUT+'a/slab.pkl','wb'))
