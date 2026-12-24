"""typewriter (ray traced), the room with books, typed cells"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
import organ as O
from organ import *
from kit import *
HERE='/home/claude/px/vid/typingerror/'
def sq(c,r,p=(.3,.3),nu=90,nv=48,rx=0,shear=0):
    """super-ellipsoid : soft box"""
    f=lambda a,e:np.sign(a)*np.abs(a)**e;u=np.linspace(-np.pi,np.pi,nu,endpoint=False);v=np.linspace(-np.pi/2,np.pi/2,nv);V=[]
    for b in v:
        for a in u:V.append((f(np.cos(b),p[1])*f(np.cos(a),p[0]),f(np.sin(b),p[1]),f(np.cos(b),p[1])*f(np.sin(a),p[0])))
    V=np.array(V)*np.array(r);V[:,1]+=shear*V[:,2];a=np.radians(rx);V=V@np.array([[1,0,0],[0,np.cos(a),np.sin(a)],[0,-np.sin(a),np.cos(a)]])+np.array(c)
    F=[]
    for j in range(nv-1):
        for i in range(nu):q=j*nu+i;w=j*nu+(i+1)%nu;F+=[[q,q+nu,w],[w,q+nu,w+nu]]
    return trimesh.Trimesh(V,np.array(F),process=False)
def cylx(c,r,L,n=64):
    m=trimesh.creation.cylinder(r,L,sections=n);v=m.vertices[:,[2,1,0]];return trimesh.Trimesh(v+np.array(c),m.faces[:,::-1],process=False)
KEYS=[]
def build():
    P={}
    P['t_body']=trimesh.util.concatenate([sq((0,.018,.01),(.168,.030,.165),(.22,.35)),sq((0,.066,-.045),(.166,.050,.085),(.22,.4)),sq((0,.105,-.022),(.120,.026,.040),(.3,.6))])
    P['t_well']=sq((0,.046,.095),(.140,.012,.066),(.22,.3),shear=-.20)
    P['t_plat']=cylx((0,.142,-.085),.024,.300)
    P['t_knob']=trimesh.util.concatenate([cylx((s*.166,.142,-.085),.021,.024) for s in(-1,1)]+[sq((0,.1255,-.050),(.100,.004,.004)),sq((-.176,.165,-.075),(.006,.006,.040),(.6,.6))])
    P['t_spool']=trimesh.util.concatenate([sq((s*.083,.128,-.012),(.028,.006,.028),(1,.5)) for s in(-1,1)])
    P['t_hub']=trimesh.util.concatenate([sq((s*.083,.135,-.012),(.009,.005,.009),(1,.6)) for s in(-1,1)])
    n=0
    for r in range(4):
        z=.050+.030*r;y=.082-.0115*r;k=10 if r else 10
        for i in range(k):
            x=(i-(k-1)/2)*.0262+(r%2)*.006-.003;KEYS.append((x,y,z));P[f't_key{n:02d}']=sq((x,y,z),(.0108,.0045,.0108),(1,.45),36,14);P[f't_rim{n:02d}']=sq((x,y-.0022,z),(.0124,.0040,.0124),(1,.5),36,12);n+=1
    P['t_space']=sq((0,.040,.170),(.080,.006,.008),(.4,.5));P['t_plate']=sq((0,.105,.021),(.040,.007,.004),(.5,.5))
    for k,m in P.items():O._C[k]=[(k,m)]
    return P
MINT=hx('04201e 0a3834 10544c 1a7466 2c9684 4cb49e 78ceb8 a6e4d0 d0f4e6 f0fef8 ffffff');BLK=hx('06060c 0c0c16 141624 1e2232 2c3246 40485e 5c667e 808aa2 a8b2c6 d4dae6 ffffff');CHR=hx('20222e 3a3e50 585e74 7c8498 a0a8b8 c0c8d4 dae0e8 eef2f6 ffffff ffffff ffffff');IVO=hx('4a3a30 6c584a 907a66 b49e84 d0bca0 e4d4ba f2e8d2 faf4e6 fffcf4 ffffff ffffff');RIB=hx('1c040a 3a0a14 5c1220 841c2e aa2c3e c84850 e07068 f09c88 fcc8b4 ffe8dc ffffff')
def tw(down):
    lay=[('t_body','.',MINT,'x'),('t_well','.',BLK,'x'),('t_plat','.',BLK,'x'),('t_knob','.',CHR,'x'),('t_spool','.',RIB,'x'),('t_hub','.',CHR,'x'),('t_plate','.',hx('4a2c08 7a4c10 a87420 d09a34 ecbc54 fadc88 fff0bc ffffff ffffff ffffff ffffff'),'x'),('t_space','.',IVO,'x')]+[(f't_key{i:02d}','.',IVO,'x') for i in range(40)]+[(f't_rim{i:02d}','.',CHR,'x') for i in range(40)]
    d=(lambda v,n:v-np.array([0,.0085*(n[:5] in('t_key','t_rim','t_spa')),0])) if down else None
    return sprite(lay,300,250,ext=.292,cen=(0,.075,.03),yaw=0,pitch=38,aon=20,aol=.02,deform=d,edge=.004)
# ---- typed cells
PAP=[hx('6a3a5a a86888 dc9ab0 f4c0c4 fde0d8 fff6ee'),hx('6e3204 b45c08 e8961a fcbc3c ffdc78 fff6c8'),hx('5a0a38 a0145c d83480 f866a4 ff9cc6 ffd8ea'),hx('28540a 468414 74bc20 a2e03c caf66c f0ffba')]
NUC=[(70,52,150),(130,40,24),(80,24,116),(10,76,66)]
def glyph(k,seed,rot=0.):
    """one typed cell 20 x 22 rgba"""
    r=np.random.default_rng(seed);y,x=np.mgrid[0:22,0:20].astype(float);a=math.radians(rot);u=(x-9.5)*math.cos(a)+(y-10.5)*math.sin(a);v=-(x-9.5)*math.sin(a)+(y-10.5)*math.cos(a)
    j=r.uniform(-1,1,6)*(1.0 if k==0 else 2.0);w=7.2+.35*j[0]+.05*j[1]*v;h=8.6+.35*j[2]+.06*j[3]*u;d=(np.abs(u/w)**3.6+np.abs(v/h)**3.6);B=np.tile(B8+.5,(3,3))[:22,:20]
    q=np.zeros((22,20,4),np.uint8);p=PAP[k];l=np.clip(.56-.035*(u+v)-.10*(d>.72)*((u+v)>0)+.14*(d>.60)*((u+v)<-4),0,.99);q[...,:3]=p[np.clip(np.floor(l*6+(B-.5)*.9),0,5).astype(int)];q[d<1,3]=255;q[(d>=1)&(d<1.55)]=(48,20,44,255)
    e=((u-.8*j[4])/3.3)**2+((v-1.5-.8*j[5])/(3.6+.8*(k>0)))**2;q[e<1]=(*NUC[k],255);q[(((u-.8*j[4]+1.2)/1.2)**2+((v+.2-.8*j[5])/1.2)**2)<1]=(*[min(255,c+90) for c in NUC[k]],255);return q
GL=[[glyph(k,10*k+i,0 if k==0 else (-14,11,-9,17,-20,8)[i]) for i in range(6)] for k in range(4)]
# ---- the room : book shelves in lamp light
def room():
    r=np.random.default_rng(21);im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,4);n2=noise(H,W,20,8);v=np.zeros((H,W));wood=ramp(np.clip(.38+.10*np.sin(Y_/2.3+2*n2)+.05*n,0,.99),hx('12080c 281218 442026 663236 8a4a44 ae6c58'),.9);im[:]=(wood*.45).astype(np.uint8)
    cols=[hx(q) for q in('0c1a34 1a3460 2c5490 4c7cbc 8cb0e0','1c0a24 3c1a50 5c2e78 8450a0 b888cc','06241e 0e463a 1a6c58 3c9880 84ccb4','300a10 60161e 942832 c44c4c eC948a','2c2408 5c4a10 94781c c8a838 f0d888','1a1c22 383c46 5c626e 8a909c c4c8d0')]
    for y0 in(92,190,288,386,484):
        x=-6
        while x<W:
            if r.random()<.10:x+=int(r.integers(8,16));continue
            w=int(r.integers(9,19));h=int(r.integers(56,84));p=cols[r.integers(6)];u=(np.arange(w)+.5)/w;a,b=max(0,x),min(W,x+w-1)
            if b>a:
                yy=np.arange(y0-h,y0);k=yy>=0;g=.24+.52*np.sin(np.pi*u)**.8*(1.15-u*.7);g=np.repeat(g[None],h,0)+.03*n[:h,:w]
                for q in((.14,.17),(.80,.83)):g[int(h*q[0]):int(h*q[1])+1]+=.24
                if r.random()<.5:g[int(h*.34):int(h*.55),2:-3]+=.20
                q=ramp0(g,p,y0-h,x);im[yy[k],a:b]=q[k][:,a-x:b-x];im[yy[k],b:b+1]=(8,4,8)
            x+=w
        im[y0:y0+9]=wood[y0%400:y0%400+9];im[y0:y0+1]=(214,150,110);im[y0+9:y0+13]=(10,5,10)
    f=.34+.85*np.exp(-(((X_-52)/120)**2+((Y_-120)/170)**2));o=im*f[...,None]*np.array([1.10,.96,.80])+np.array([34,16,6])*np.clip(f-.5,0,1)[...,None];return np.clip(o+(np.tile(B8,(66,38))[:H,:W]*10)[...,None],0,255).astype(np.uint8)
def ramp0(g,p,y,x):
    h,w=g.shape;b=B8[np.ix_((np.arange(h)+y)%8,(np.arange(w)+x)%8)];return p[np.clip(np.floor(np.clip(g,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)]
if __name__=='__main__':
    build();u=tw(0);d=tw(1);kp=[tuple(np.round(q).astype(int)) for q in np.stack(u['pix'](np.array(KEYS)),-1)];o=dict(up=u['im'],m=u['m'],dn=d['im'],md=d['m'],pid=u['pid'],pidd=d['pid'],names=u['names'],keys=kp,plat=u['pix']((0,.166,-.085)),room=room())
    pickle.dump(o,open(HERE+'a/props.pkl','wb'));a=o['room'].copy();put(a,u['im'],u['m'],150,390);
    for i in range(24):
        g=GL[(0,0,1,2,3,0)[i%6]][i%6];y,x=100+(i//6)*26,60+(i%6)*24;k=g[...,3]>0;a[y:y+22,x:x+20][k]=g[k][:,:3]
    cv2.imwrite(HERE+'t/props.png',cv2.resize(np.concatenate([a,o['room']],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
