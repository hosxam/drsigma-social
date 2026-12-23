"""looking down inside the pipe; the wall bulges in from the right (growth outside), or a stone falls and jams. ray-marched"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/leaningpipe']
from kit import *
from scipy.ndimage import gaussian_filter as gf,map_coordinates
Q='/home/claude/px/vid/leaningpipe/';w,h=300,520
yy,xx=np.mgrid[0:h,0:w].astype(float);F=168.;U=(xx-150)/F;V_=(yy-236)/F
NT=np.random.default_rng(5).standard_normal((256,256));T1=gf(NT,(2.5,5),mode='wrap');T1/=T1.std();T2=gf(np.random.default_rng(6).standard_normal((256,256)),(7,9),mode='wrap');T2/=T2.std();T3=gf(np.random.default_rng(8).standard_normal((256,256)),(1.1,1.1),mode='wrap');T3/=T3.std()
def tx(T,a,z,ka=1,kz=30.):return map_coordinates(T,[(z*kz)%256,((a/(2*np.pi))*256*ka)%256],order=1,mode='wrap')
def cen(z):return .10*np.sin(z*.55)-.0*z,.06*np.sin(z*.8+1)
def rad(a,z,g,sq=0.):
    r=1.-.16*np.clip((z-1.5)/5,0,1)+.018*np.sin(z*7+.8*np.sin(a*2))+.014*np.sin(a*9+z*1.4)
    return r-sq*.40*np.exp(-((z-2.6)/.6)**2)
RS=1.15
def ball(x,y,z,g):
    q=np.sqrt((x-(1.02+RS*1.0-1.42*g))**2+((y-.12)/1.12)**2+((z-2.0)/1.05)**2);return RS*(1+.03*np.sin(y*7+z*5)+.02*np.sin(z*11-y*4))-q-.02
def f_(x,y,z,g,sq):
    cx,cy=cen(z);dx,dy=x-cx,y-cy;p=np.hypot(dx,dy)-rad(np.arctan2(dy,dx),z,g,sq)
    if g<=0:return p
    b=ball(x,y,z,g);k=.22;m=np.clip(.5+.5*(p-b)/k,0,1);return b*(1-m)+p*m+k*m*(1-m)
PAL=hx('0a0410 1c0a1c 38121e 5e2220 8a3c1e b45e24 d88632 f0b04c fcd47c feecb4 fffbe6')
ROSE=hx('0a0410 20081e 42102a 6c2036 963846 bc565a da7a72 ee a0 00'.replace(' ee a0 00',' eea08e fac8b0 ffe6d4 fffaf2'))
GREY=hx('08060e 16121e 282430 3e3846 565060 706a7a 8c8694 a8a2ae c4bfc8 e0dce2 f8f6f8')
def render(g,sq=0.,hot=0.):
    z=np.full((h,w),.30);hit=np.zeros((h,w),bool);zz=np.full((h,w),12.);st=1.035
    pf=None
    for i in range(108):
        n=z*st;f=f_(U*n,V_*n,n,g,sq);k=(f>0)&~hit
        if k.any():
            lo,hi=z.copy(),n.copy()
            for _ in range(5):m=(lo+hi)/2;q=f_(U*m,V_*m,m,g,sq)>0;hi=np.where(q,m,hi);lo=np.where(q,lo,m)
            zz=np.where(k,hi,zz);hit|=k
        z=n
    x,y,z=U*zz,V_*zz,zz;e=.01;gx=(f_(x+e,y,z,g,sq)-f_(x-e,y,z,g,sq));gy=(f_(x,y+e,z,g,sq)-f_(x,y-e,z,g,sq));gz=(f_(x,y,z+e,g,sq)-f_(x,y,z-e,g,sq));N=-np.stack([gx,gy,gz],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    cx,cy=cen(z);a=np.arctan2(y-cy,x-cx);t1,t2,t3=tx(T1,a,z),tx(T2,a,z,1,18),tx(T3,a,z,3,60);bl=np.clip((ball(x,y,z,g)+.24)/.26,0,1) if g>0 else 0*z;cm=lambda T,q:map_coordinates(T,[(y*q+90)%256,(z*q+x*q*.6)%256],order=1,mode='wrap');t1=np.where(bl>.3,.55*cm(T1,46.),t1);t2=np.where(bl>.3,cm(T2,40.),t2);t3=np.where(bl>.3,cm(T3,60.),t3)
    B=.16*np.stack([np.gradient(gf(t1,.8),axis=1),np.gradient(gf(t1,.8),axis=0)],-1);N2=N.copy();N2[...,0]-=B[...,0]*2.0;N2[...,1]-=B[...,1]*2.0;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    P=np.stack([x,y,z],-1);L=np.array([-.45,-.55,.15])-P;D=np.linalg.norm(L,axis=-1);L/=D[...,None];df=np.clip((N2*L).sum(-1),0,1);Vv=-P/np.linalg.norm(P,axis=-1,keepdims=True);H_=L+Vv;H_/=np.linalg.norm(H_,axis=-1,keepdims=True);sp=np.clip((N2*H_).sum(-1),0,1)**38
    v=(.13+1.02*df*np.clip(.42+.22*z,0,1))*(1.05/(1+.050*D**2.2))+.40*sp/(1+.05*D**2)+.035*t2+.022*t3;v=np.where(hit,v*(1-.34*bl),.02)
    im=ramp(np.clip(v,0,.99),PAL,.85).astype(np.uint8);gl=np.clip((ball(x,y,z,g)+.24)/.26,0,1) if g>0 else 0*z;bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    r_=ramp(np.clip(v,0,.99),ROSE,.85);k=(gl>.10+bb*.35)&hit;im[k]=r_[k];r_=ramp(np.clip(v*.95+.05*t1,0,.99),GREY,.85);k=(gl>.90+bb*.22-.04*t2)&(bb<.62)&hit;im[k]=r_[k]
    ves=(np.abs(t2-.15)<.035)&hit&(z<4.5)&(z>1.0);im[ves]=(im[ves]*.62+np.array([120,20,34])*.30).astype(np.uint8)
    if hot>0:k=hit&(bb<hot);im[k]=np.clip(im[k]*np.array([1.15,.55,.55])+np.array([50,0,8]),0,255).astype(np.uint8)
    return im
if __name__=='__main__':
    if len(sys.argv)>1:cv2.imwrite(Q+'t/tun.png',np.concatenate([render(float(a)) for a in sys.argv[1:]]+[render(0,1.,.6)],1)[...,::-1]);sys.exit()
    o=dict(g=[render(k/13) for k in range(14)],sq=[render(0,k/3) for k in range(4)],hot=render(0,1.,.55))
    # one big stone, tumbling
    src=open('/home/claude/px/vid/quietstones/bake_stone.py').read().split("o=dict(R=R")[0].replace('/home/claude/px/vid/quietstones','/home/claude/px/vid/leaningpipe').replace('from geo_liv import *','from organ import *\nimport organ as O');sys.path.insert(0,'/home/claude/px/mesh');G={};exec(src,G);o['stone']=G['fac'](5,88,G['P1'][0],16);pickle.dump(o,open(Q+'a/tun.pkl','wb'));cv2.imwrite(Q+'t/tun2.png',np.concatenate([np.pad(o['stone'][i][0],((0,0),(0,4),(0,0))) for i in range(4)],1)[...,::-1])
