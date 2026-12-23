"""an old lane in the sun: wind tower, pastel walls, carved door, lattice window, bougainvillea"""
from her_geo import *
OUT='/home/claude/px/vid/greyhairs/'
S_=np.array([.62,-.80,-.42]);PK=dict(apr=hx('4a1c1c 6e302a 96483a b8644c d4825f e8a078 f4bc94 fbd4b2 fee6cc fff4e2 ffffff'),pink=hx('3c1430 5c2446 80385e a45074 c26e8a d88ea0 e8acb6 f4c8cc fadedd fdeeec ffffff'),cream=hx('54402e 78603f 9c8056 bc9f72 d4ba8e e6d0a8 f2e2c2 f9eed8 fdf7ea ffffff ffffff'),
 teal=hx('02202a 05343f 0a4c58 126672 1c818a 309c9f 52b5b2 7ccbc4 a8ded6 d2f0ea ffffff'),mag=hx('3a0428 5e0840 8a0e58 b41a70 d6348a ec5aa4 f884be fcaed6 fed2e8 fff0f8'),leaf=hx('04180e 082c16 0e4420 185e2a 267a36 3e9648 60b060 8aca82 b6e0aa e0f4d6'),stone=hx('4c3a4c 6a5464 8a727c a89096 c2acaa d8c6bc e8dacc f3eadc fbf6ec ffffff ffffff'),wood=hx('1c0a10 32141a 4c2024 683030 844238 9e5844 b67254 cc8e6c e0ac8a f0ccae fae8d4'),red=hx('30040c 560a16 801420 a8202a cc3434 e2524a f07868 f8a494 fccec0 ffeae2'),blue=hx('0a1c44 123064 1c4888 2a64ac 4082c8 60a0dc 88bcea b0d6f4 d4eafa f4fbff'))
Z0=-.95;P=[]
def add(m,p,s,n):P.append((m,None,PK[p] if isinstance(p,str) else p,s,n))
def wall(x0,x1,y1,pal,d=0.,holes=()):
    z=Z0+d;y0=FL;H=sorted(holes);x=x0;b=[]
    for a,c,l,h in H:b+=[BX(x,a,y0,y1,z-.3,z),BX(a,c,h,y1,z-.3,z)]+([BX(a,c,y0,l,z-.3,z)] if l>y0 else []);x=c
    b.append(BX(x,x1,y0,y1,z-.3,z));add(cat(*b),pal,'wall','wall');add(cat(BX(x0,x1,y1-.02,y1+.05,z-.3,z+.05)),'cream','x','cop');add(BX(x0,x1,y0,y0+.16,z,z+.02),'stone','x','base')
def door(x,w=.40,h=1.55,z=Z0,pal='teal'):
    y0=FL;add(BX(x-w,x+w,y0,y0+h,z-.12,z-.10),pal,'wood3','door');b=[]
    for s in(-1,1):
        for j in range(3):b.append(rbox(x+s*w/2-w*.36,x+s*w/2+w*.36,y0+.10+j*h*.32,y0+.10+j*h*.32+h*.26,z-.10,z-.075,.01,2))
    add(cat(*b),pal,'x','pan');add(cat(BX(x-w-.07,x-w,y0,y0+h+.07,z-.12,z+.03),BX(x+w,x+w+.07,y0,y0+h+.07,z-.12,z+.03),BX(x-w-.07,x+w+.07,y0+h,y0+h+.09,z-.12,z+.04)),'cream','x','dfr');add(cat(BX(x-.012,x+.012,y0,y0+h,z-.1,z-.07),ball((x-.05,y0+.78,z-.06),(.025,.025,.02)),ball((x+.05,y0+.78,z-.06),(.025,.025,.02))),'cream','gloss','kn');add(BX(x-w-.12,x+w+.12,y0,y0+.07,z,z+.24),'stone','x','step')
def window(x,y,w=.30,h=.42,z=Z0,pal='wood'):
    add(BX(x-w,x+w,y-h,y+h,z-.16,z-.14),PK['teal'][:3].repeat(3,0),'x','dk');b=[BX(x-w-.05,x-w,y-h-.05,y+h+.05,z-.1,z+.04),BX(x+w,x+w+.05,y-h-.05,y+h+.05,z-.1,z+.04),BX(x-w-.05,x+w+.05,y+h,y+h+.05,z-.1,z+.04),BX(x-w-.09,x+w+.09,y-h-.09,y-h,z-.1,z+.10)]
    for i in range(1,8):b.append(cyl((x-w+2*w*i/8,y-h,z-.02),(x-w+2*w*i/8,y+h,z-.02),.013,6))
    for i in range(1,11):b.append(cyl((x-w,y-h+2*h*i/11,z-.02),(x+w,y-h+2*h*i/11,z-.02),.013,6))
    add(cat(*b),pal,'x','win')
def bush(x,y,rx,ry,n,seed,z=Z0+.10,fl=.7):
    r=np.random.default_rng(seed);A,B_=[],[]
    for i in range(n):
        a=r.uniform(0,6.28);q=r.uniform()**.5;c=np.array([x+rx*q*math.cos(a),y+ry*q*math.sin(a)-abs(q)*.05,z+.16*(1-q*q)*r.uniform(.3,1)]);u=r.standard_normal(3);u/=np.linalg.norm(u);v=np.cross(u,[.3,.5,.8]);v/=np.linalg.norm(v);s=r.uniform(.028,.05);w=np.cross(u,v);m=trimesh.Trimesh(np.array([c-u*s,c+v*s*.7+w*.012,c+u*s,c-v*s*.7+w*.012]),[[0,1,2],[0,2,3],[2,1,0],[3,2,0]],process=False);(A if r.random()<fl else B_).append(m)
    add(cat(*A),'mag','x','fl');add(cat(*B_),'leaf','x','lf')
def pot(x,z,h=.34,r=.17,pal='blue',seed=1):
    a=np.linspace(0,2*np.pi,28,endpoint=False);add(loft([np.stack([x+q*np.sin(a),np.full(28,FL+y),z+q*np.cos(a)],1) for q,y in((r*.6,0),(r*.95,h*.4),(r,h*.75),(r*.8,h*.9),(r*.92,h),(r*.75,h),(r*.7,h*.85),(.001,h*.85))]),pal,'gloss','pot');rr=np.random.default_rng(seed);l=[]
    for i in range(22):
        b=rr.uniform(0,6.28);L=rr.uniform(.35,.65);s=rr.uniform(.12,.5)
        def f(u,v,b=b,L=L,s=s):q=u*L;d=s*u**1.5*.6;w=(v-.5)*.09*np.sin(np.pi*min(1,u*.95+.04));return (x+d*np.cos(b)-w*np.sin(b),FL+h*.85+q*(1-.4*u*s),z+d*np.sin(b)+w*np.cos(b))
        l.append(grid(f,9,3))
    add(cat(*l),'leaf','gloss','lv')
def bench(x,z=-.62):
    add(cat(BX(x-.55,x+.55,FL+.40,FL+.46,z-.18,z+.18),*[BX(x+s*.45-.04,x+s*.45+.04,FL,FL+.40,z-.15,z+.15) for s in(-1,1)]),'wood','wood','bench')
def tower(x,y0,w,h):
    z=Z0-1.2;add(cat(BX(x-w,x+w,y0,y0+h*.35,z-w,z+w),BX(x-w-.05,x+w+.05,y0+h*.35,y0+h*.41,z-w,z+w+.05),BX(x-w-.05,x+w+.05,y0+h*.93,y0+h,z-w,z+w+.05),*[BX(x-w+2*w*i/4-.05,x-w+2*w*i/4+.05,y0+h*.4,y0+h*.95,z-w,z+w) for i in range(5)]),'cream','wall','tw');add(BX(x-w,x+w,y0+h*.4,y0+h*.94,z-w,z-w+.1),'wood','x','twd')
W0=1400;PPM=140;cam=dict(R=nview(0,10),c=np.array([0,.26,-.2]),ppm=PPM)
def scene():
    add(BX(-6,6,FL-.1,FL,-1.6,3.),'stone','floor','floor')
    wall(-5.2,-2.55,1.62,'pink',0,[(-4.6,-3.8,FL,.64),(-3.35,-2.85,-.05,.75)]);door(-4.2,.40,1.57);window(-3.1,.35,.25,.40)
    wall(-2.55,-.35,1.95,'apr',.10,[(-2.2,-1.6,.0,.84),(-1.25,-.55,FL,.60)]);window(-1.9,.42,.30,.42,Z0+.1,'teal');door(-.90,.35,1.53,Z0+.1,'wood')
    wall(-.35,1.75,1.30,'cream',-.05,[(.65,1.25,.05,.75)]);window(.95,.40,.30,.35,Z0-.05,'blue')
    wall(1.75,3.4,1.85,'pink',.08,[(2.2,2.95,FL,.70)]);door(2.575,.375,1.63,Z0+.08,'blue')
    wall(3.4,5.6,1.50,'apr',0,[(3.9,4.5,.0,.82)]);window(4.2,.41,.30,.41,Z0,'teal')
    bush(-2.62,1.30,.75,.42,900,1);bush(.05,1.12,.62,.34,700,2,Z0+.05);bush(3.35,1.42,.62,.36,650,4);bush(-5.,1.4,.5,.3,300,6)
    pot(-3.55,-.62,.34,.17,'blue',1);pot(-1.42,-.55,.30,.16,'red',2);pot(1.55,-.62,.36,.18,'teal',3);pot(1.98,-.52,.26,.14,'mag',5);pot(3.62,-.6,.34,.17,'blue',7);bench(.55)
    tower(-3.1,1.2,.42,1.9);tower(1.0,1.1,.40,1.75);tower(4.4,1.2,.36,1.6)
    # shade cloths across the lane, high up
    for x,p in((-1.9,'cream'),(2.2,'blue')):add(grid(lambda u,v,x=x:(x+(u-.5)*1.9,2.06-.16*math.sin(math.pi*u)*(1),Z0+.1+v*1.4),20,8),p,'cloth','shade')
if __name__=='__main__':
    t=time.time();scene();d=render(P,cam,w=W0,h=520,aon=10,aol=.35,edge=.03,shadow=S_,line=(60,26,44));im=light(d,sun=S_,amb=(.66,.62,.92),key=(1.10,1.02,.90),lit=d['sh']>0);nm=np.array(d['names']+['']);k=nm[d['pid']]=='fl';im=im.astype(float);im[k]=im[k]*1.35+np.array([62,8,40]);k=nm[d['pid']]=='lf';im[k]=im[k]*1.4+np.array([6,34,14]);im=im.clip(0,255).astype(np.uint8);m=d['m'];print(time.time()-t)
    Y,X=np.mgrid[0:520,0:W0];v=np.clip(Y/330,0,1);b=np.tile(B8,(65,188))[:520,:W0];sk=hx('1c86c4 2c9cd4 46b2e0 6cc6ea 98daf0 c4ecf4 ecf8f0');n=gaussian_filter(np.random.default_rng(3).standard_normal((520,W0)),(9,30));n/=n.std();c=sk[np.clip(((v*.9)*7+b*.9-.1).astype(int),0,6)];k=(n>1.0+(b-.5)*.5);c[k]=(250,252,250);im=np.where(m[...,None],im,c).astype(np.uint8);pickle.dump(im,open(OUT+'a/lane.pkl','wb'));cv2.imwrite(OUT+'t/lane.png',im[...,::-1])
