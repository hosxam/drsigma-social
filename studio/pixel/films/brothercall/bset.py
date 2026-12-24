"""night ward desk: props and people for brothercall (own palette: bottle green, brass, crimson phone)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brothercall')
from ent0 import *
T='test' in sys.argv;AO=4 if T else 14
BR='/home/claude/px/vid/brothercall/'
G_=dict(wall=hx('020e10 05191a 092624 0d3531 144640 1d5a50 2b7063 42897a 66a596 98c6b8 cce4da'),dado=hx('0a0a14 141222 201c34 2e2846 3e365a 504770 665c88 8076a2 a29abe c8c2da ecebf4'),
 desk=hx('16060a 2a0c10 421618 5c2420 763428 904834 aa6044 c27e5c d8a07e ecc4a6 fae6d2'),crim=hx('240208 48060e 720c16 9c1420 c4202c e03a3e f05e56 f88a7a fcb8a6 fedcd0 ffffff'),
 brass=hx('1e0c06 3a1a08 5e300c 844a12 aa681c cc8a2c e4aa44 f4c868 fce29a fff4d0 ffffff'),glass=hx('02180e 063018 0a4c26 107038 1c944c 34b866 5cd488 8ee8ac beF6cc e4fce8 ffffff'),
 cream=hx('4a3a34 6a564a 8a7462 a8927c c4ae96 d8c6ae e8dac4 f2e8d8 faf4ea ffffff ffffff'),kraft=hx('2c1a30 48305a 644a86 7e64ac 967ec6 ac98d8 c0b0e6 d4c8f0 e6def8 f4f0fc ffffff'),
 dark=hx('06060c 0c0d16 141624 1e2134 2a2e46 383d5a 4a5070 60678a 7e86a6 a4aac4 d0d4e4'),white=hx('6a7080 8a90a0 a8aebc c2c8d2 d8dce4 e8ecf0 f4f6f8 fcfdfe ffffff ffffff ffffff'),
 sky=hx('0a2038 123458 1c4a78 2a6298 3c7cb4 5698ca 78b4de 9ccdec c0e2f6 e0f2fc ffffff'),rose=hx('32061e 540e34 7a1a4c a02c62 c0447a d86492 e888aa f4aac2 fac8d8 fde2ea fff4f8'),
 lav=hx('1a1030 2e1e50 443070 5c4690 7660ae 907cc6 aa9ad8 c4b8e6 dcd4f2 f0ecfa ffffff'),grey=hx('10121c 1c2030 2c3246 40485e 586278 727e94 8e9ab0 acb6c8 cad2de e6eaf0 ffffff'))
WHO['N']=dict(sk=SKH,hj=G_['white'],dr=G_['sky'],sc=.97,sx=.82);WHO['P']=dict(sk=SKB,hj=G_['rose'],dr=G_['lav'],sc=.95,sx=.80)
mv=lambda m,R=np.eye(3),t=(0,0,0),s=1.:trimesh.Trimesh(np.asarray(m.vertices)*s@np.asarray(R).T+np.array(t),m.faces,process=False)
def tube(C,r,k=10):
    C=np.asarray(C,float);n=len(C);T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;up=np.array([.13,.2,.97]);a=np.cross(T_,up);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T_,a);th=np.linspace(0,2*np.pi,k,endpoint=False);r=np.broadcast_to(r,(n,));return loft([C[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(n)])
def bz(P,n=60):
    P=np.array(P,float);u=np.linspace(0,1,n)[:,None]
    while len(P)>1 and P.ndim==2:P=[P[i] for i in range(len(P))];break
    Q_=[np.repeat(p[None],n,0) for p in P]
    while len(Q_)>1:Q_=[a*(1-u)+b*u for a,b in zip(Q_,Q_[1:])]
    return Q_[0]
def coil(P,R=.012,r=.0042,turns=30):
    n=turns*14;C=bz(P,n);T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;up=np.array([.2,.9,.3]);a=np.cross(T_,up);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T_,a);w=np.linspace(0,2*np.pi*turns,n);e=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/14.);return tube(C+(R*e)[:,None]*(np.cos(w)[:,None]*a+np.sin(w)[:,None]*b),r,7)
def hset(s=1.):
    """handset along x, cups down (-y); centre of the grip at the origin"""
    x=np.linspace(-.095,.095,40);C=np.stack([x,.018*(1-(x/.095)**2)-.004,0*x],1);g=tube(C,.0165+.003*np.abs(x/.095)**2,18);o=[g]
    for sx in(-1,1):o.append(mv(lathe([(.001,.022),(.022,.020),(.031,.008),(.033,-.012),(.036,-.028),(.034,-.036),(.026,-.038),(.001,-.034)],26),t=(sx*.098,.0,0)))
    return mv(cat(*o),s=s)
def phone(t=(0,0,0),s=1.4,ry=0,hs=True,dh=(0,0,0),rh=(0,0,0)):
    """crimson desk phone; returns parts and the cradle point"""
    R=rot(0,ry,0);f=lambda m:mv(m,R,t,s)
    b=rbox(-.10,.10,0,.075,-.085,.095,.018,4);v=np.asarray(b.vertices).copy();k=v[:,1]/.075;v[:,1]*=1-.52*np.clip((v[:,2]+.02)/.115,0,1);v[:,0]*=1-.14*k;b=trimesh.Trimesh(v,b.faces,process=False)
    P=[(f(b),None,G_['crim'],'gloss','ph')]
    cr=cat(*[rbox(sx*.055-.012,sx*.055+.012,.066,.094,-.070+dz-.007,-.070+dz+.007,.004,2) for sx in(-1,1) for dz in(0,.052)]);P.append((f(cr),None,G_['dark'],'gloss','crad'))
    sl=lambda x,z,h=0:(x,.075*(1-.52*np.clip((z+.02)/.115,0,1))+h,z)
    bt=[]
    for i in range(3):
        for j in range(4):x,y,z=sl((i-1)*.030,.016+j*.0195,.003);q=rbox(-.0115,.0115,-.004,.005,-.0075,.0075,.003,2);bt.append(mv(q,rot(19,0,0),(x,y,z)))
    P.append((f(cat(*bt)),None,G_['cream'],'x','btn'))
    c=np.array([0,.112,-.044])
    if hs:P.append((f(mv(hset(),rot(*rh),c+np.array(dh)/s)),None,G_['crim'],'gloss','hs'))
    return P,np.array(t)+R@(c*s)
def folder(ang,t=(0,0,0),ry=0,s=1.,lock=True):
    """file lying flat: spine on the left, cover turns about it; blank brass plate and padlock"""
    W_,H_=.24,.32;R=rot(0,ry,0);f=lambda m:mv(m,R,t,s);P=[(f(rbox(0,W_,0,.006,-H_/2,H_/2,.003,3)),None,G_['kraft'],'x','fback'),(f(cat(*[rbox(.006,W_-.010-.002*i,.006+.004*i,.0095+.004*i,-H_/2+.008,H_/2-.010-.002*(i%2),.001,2) for i in range(5)])),None,G_['cream'],'x','pages')]
    a=rot(0,0,ang);g=lambda m:f(mv(m,a,(0,.029,0)))
    P.append((g(cat(rbox(0,W_+.004,0,.006,-H_/2-.002,H_/2+.002,.003,3),rbox(-.006,.010,-.024,.006,-H_/2,H_/2,.005,3))),None,G_['kraft'],'x','cover'))
    P.append((g(rbox(.045,.195,.006,.010,-.105,-.045,.003,3)),None,G_['brass'],'gloss','plate'));P.append((g(rbox(.055,.185,.010,.0115,-.098,-.052,.001,2)),None,G_['cream'],'x','pcard'))
    if lock:
        P.append((g(cat(rbox(.196,.266,.004,.014,.030,.062,.004,3))),None,G_['brass'],'gloss','hasp'))
        th=np.linspace(0,np.pi,20);P.append((g(tube(np.stack([.226+.018*np.cos(th)*0+.0*th,.022+0*th,.046+0*th],1)+np.stack([.030*np.sin(th),0*th,.017*np.cos(th)],1),.0045,8)),None,G_['grey'],'gloss','shk'));P.append((g(rbox(.186,.232,.012,.034,.022,.070,.008,4)),None,G_['brass'],'gloss','lock'));P.append((g(cat(cyl((.208,.033,.044),(.208,.0355,.044),.006,14),BX(.2055,.2105,.033,.0355,.044,.057))),None,G_['dark'],'x','key'))
    return P
def lamp(t):
    """banker lamp: brass foot and stem, green glass"""
    x,y,z=t;P=[(cat(mv(lathe([(.001,.022),(.03,.022),(.055,.012),(.068,.004),(.07,0),(.001,0)],36),t=t),cyl((x,y,z),(x,y+.27,z),.008,12),cyl((x-.10,y+.27,z),(x+.10,y+.27,z),.006,10),ball((x,y+.29,z),.013)),None,G_['brass'],'gloss','lbr')]
    a=np.linspace(np.radians(-100),np.radians(80),26);u=np.linspace(-.125,.125,20);V=[];F=[]
    for r in(.062,.057):
        for q in u:V.append(np.stack([np.full(26,x+q),y+.215+r*np.cos(a),z+.018+r*1.05*np.sin(a)],1))
    V=np.concatenate(V)
    for b in(0,20*26):
        for i in range(19):
            for j in range(25):q=b+i*26+j;F+=[[q,q+1,q+26],[q+1,q+27,q+26]]
    P.append((trimesh.Trimesh(V,np.array(F),process=False),None,G_['glass'],'gloss','shade'));P.append((cyl((x-.09,y+.215,z+.03),(x+.09,y+.215,z+.03),.017,12),None,G_['brass'][[8,9,9,9,10,10,10,10,10,10,10]],'flatc','bulb'));return P
def mug(t,c='white'):
    x,y,z=t;th=np.linspace(-.5*np.pi,.5*np.pi,14);return [(cat(mv(lathe([(.001,.004),(.030,.0),(.034,.01),(.036,.085),(.032,.085),(.030,.02),(.001,.018)],28),t=t),tube(np.stack([x+.034+.024*np.cos(th),y+.045+.026*np.sin(th),z+0*th],1),.005,8)),None,G_[c],'gloss','mug'),(cyl((x,y+.066,z),(x,y+.068,z),.032,24),None,G_['desk'],'x','tea')]
DY=-.03
def room():
    zw=-1.0;P=[(BX(-3,3,FL_-.05,FL_,-3,2.),None,G_['dado'],'floor','floor')];x0,x1,y0,y1=-.98,-.24,.44,1.75
    P.append((cat(BX(-3,x0,.30,2.6,zw-.06,zw),BX(x1,3,.30,2.6,zw-.06,zw),BX(x0,x1,.30,y0,zw-.06,zw),BX(x0,x1,y1,2.6,zw-.06,zw)),None,G_['wall'],'wall','wall'));P.append((BX(-3,3,FL_,.30,zw-.06,zw),None,G_['dado'],'wall','dado'));P.append((BX(-3,3,.28,.32,zw,zw+.02),None,G_['brass'],'x','rail'))
    P.append((cat(BX(x0-.04,x0,y0-.04,y1+.04,zw-.05,zw+.03),BX(x1,x1+.04,y0-.04,y1+.04,zw-.05,zw+.03),BX(x0-.07,x1+.07,y0-.05,y0,zw-.05,zw+.08),BX(x0,x1,y1,y1+.04,zw-.05,zw+.03),BX((x0+x1)/2-.012,(x0+x1)/2+.012,y0,y1,zw-.05,zw),BX(x0,x1,.86,.88,zw-.05,zw)),None,G_['white'],'x','win'));P.append((BX(x0-.02,x1+.02,y0-.02,y1+.02,zw-.12,zw-.11),None,G_['white'],'x','tsky'))
    # shelf of files, each shut
    r=np.random.default_rng(4)
    for y in(.44,.84):
        P.append((cat(BX(.10,1.4,y-.025,y,zw,zw+.20)),None,G_['desk'],'x','shelf'));x=.13;j=0
        while x<1.3:
            w=r.uniform(.030,.048);h=r.uniform(.25,.31);k=['kraft','rose','sky','brass','crim'][int(r.integers(5))];P.append((rbox(x,x+w-.004,y,y+h,zw+.02,zw+.18,.004,2),None,G_[k],'x','fl%d'%j));P.append((BX(x+.008,x+w-.012,y+h*.55,y+h*.8,zw+.18,zw+.183),None,G_['cream'],'x','fc%d'%j));x+=w;j+=1
    P.append((rbox(-2,2,DY-.045,DY,-.30,.62,.012,4),None,G_['desk'],'wood','desk'));P.append((BX(-2,2,FL_,DY-.04,.50,.54),None,G_['desk'],'wood','dfront'));return P
LAMP=(.27,DY,-.06)
PLN=[((LAMP[0],LAMP[1]+.20,LAMP[2]+.10),.42,.25),((-1.6,1.9,.9),2.2,.25),((-.1,1.2,1.6),1.9,.3)]
def lit3(d,g=(1.0,.9,.8),cols=((1.15,.74,.32),(.20,.42,.58),(.30,.30,.30)),amb=(.37,.43,.52)):
    e=d['e'];Ls=[np.minimum(q*k,1.3) for q,k in zip(d['PL'],g)];a=pal_(d,.10+.70*d['v']+.10*np.minimum(sum(Ls),1.1))*(np.array(amb)+sum(q8(L)*np.array(c) for L,c in zip(Ls,cols)));a[e]=a[e]*.10+np.array([6,8,14]);return np.clip(a,0,255).astype(np.uint8)
def night(im,sky,seed=7):
    ys,xs=np.nonzero(sky)
    if not len(ys):return im
    y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];u=(yy-y0)/(y1-y0+1);a=ramp(np.clip(.05+.55*u+.05*noise(*im.shape[:2],12,3),0,.99),hx('04101e 08203a 0e3454 164c6c 206682 348494 58a4a2'),.9);r=np.random.default_rng(seed)
    st=(r.random(a.shape[:2])<.012)&(u<.6);a[st]=(200,230,236);mx,my=x0+(x1-x0)*.72,y0+(y1-y0)*.30;q=np.hypot(xx-mx,yy-my)<9;a[q]=(246,240,206);a[np.hypot(xx-mx+4,yy-my-2)<8]=a[int(max(0,my-12)),int(mx)];x=x0-3
    while x<x1+4:
        w=r.integers(8,15);h=int(r.uniform(.12,.42)*(y1-y0));k=(xx>=x)&(xx<x+w-1)&(yy>y1-h);a[k]=(6,20,34) if r.random()<.5 else (10,30,44);q=k&((xx-x)%4==2)&((yy-y1+h)%5==3)&(r.random(k.shape)<.4);a[q]=(255,206,110);x+=w
    im[sky]=a[sky];return im
def shot(parts,cam,faces=(),aon=None,w=300,h=520,pls=PLN,**k):
    d=render(parts,cam,w=w,h=h,aon=AO if aon is None else aon,aol=.3,edge=.012,pls=pls,line=(8,8,16));m=c=None
    for who,kw in faces:
        d2=dict(d);d2['names']=['fskin' if n==who else 'zz' for n in d['names']];paint(d2,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='fskin')
        if m is None:m,c=d2['ovm'].copy(),d2['ovc'].copy()
        else:q=d2['ovm'];m|=q;c[q]=d2['ovc'][q]
    if m is not None:d['ovm'],d['ovc']=m,c
    im=lit3(d,**k);nm=np.array(d['names']+['']);p=nm[d['pid']];im=night(im,p=='tsky');return dict(im=im,m=d['m'],name=p,z=d['z'].astype(np.float32),d=d)
def slim(o,*ks):return {k:v for k,v in o.items() if k in('im','m')+ks}
def save(n,o):pickle.dump(o,open(A_+n+('_t' if T else '')+'.pkl','wb'),4);print('saved',n,round(time.time()-t0,1),flush=True)
def pic(n,L,k=2):cv2.imwrite(BR+'t/'+n+'.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=k,fy=k,interpolation=0))

def hj(r):
    """drop the ragged hem of the scarf mesh: the bib covers it"""
    o=[]
    for q in r:
        if q[4].startswith('hijab'):m=q[0];k=q[1][np.asarray(m.faces)][...,1].mean(1)>.648;q=(trimesh.Trimesh(m.vertices,m.faces[k],process=False),)+q[1:]
        o.append(q)
    return o
