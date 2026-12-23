"""food, table and tools, ray traced"""
from ppl import *
from skimage.measure import marching_cubes
FQ=dict(roast=hx('1e0804 3c1206 641f08 8c320c b04a12 cc661c e08430 efa24c f8c078 fddcaa fff2d8'),mayo=hx('5a4a38 7e6a4e a08a66 bca884 d2c09c e4d5b4 f0e5ca f8f0de fdf9ee ffffff ffffff'),pot=hx('4a3408 74540e 9c761a be962c d8b244 e8c860 f2da84 f8e8aa fdf4cc fffbe6 ffffff'),
 china=hx('3a3c54 585a74 7a7c94 9a9cb0 b8bac8 d0d2dc e2e4ea f0f1f5 fafafc ffffff ffffff'),chive=hx('04160a 0a2a10 124018 1c5a22 2a762e 40923c 5eae52 84c870 aede98 d2efc4 f2fbec'),rice=hx('4a3a20 70592e 967a42 b89a5a d0b476 e2ca94 eedcb2 f6eace fcf5e6 ffffff ffffff'),
 bone=hx('3a2c20 5c4836 806850 a28a6c c0aa8a d6c4a6 e6d8c0 f2e8d6 faf5ea ffffff ffffff'),lem=hx('4a3a04 7a6008 a8880e d0ac18 ecca2c f8de50 fdec84 fff6b8 fffce0 ffffff ffffff'),cloth=hx('3e3450 5a4e6c 7a6e8a 9a90a6 b8b0c0 d0cad6 e2dee6 efedf2 f8f7fa ffffff ffffff'),
 sil=hx('10141e 202838 364052 505c70 6e7a8e 909cac b0bac6 ced6de e6ebf0 f8fafc ffffff'),glove=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff'),red=hx('300408 54080e 801018 aa1c22 cc3230 e25444 f07e62 f8a88a fccfb8 ffeade ffffff'))
def sdf(f,lo,hi,n=90):
    ax=[np.linspace(a,b,n) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);v,fc,_,_=marching_cubes(f(G),0.);v=v/(n-1)*(np.array(hi)-np.array(lo))+np.array(lo);m=trimesh.Trimesh(v,fc,process=False)
    if m.volume<0:m=trimesh.Trimesh(v,fc[:,::-1],process=False)
    return m
el=lambda G,c,r:(np.linalg.norm((G-np.array(c))/np.array(r),axis=-1)-1)*min(r)
def cap(G,a,b,ra,rb):
    a,b=np.array(a,float),np.array(b,float);d=b-a;u=np.clip(((G-a)@d)/(d@d),0,1);return np.linalg.norm(G-a-u[...,None]*d,axis=-1)-(ra+(rb-ra)*u)
def smin(*d,k=.02):return -k*np.log(sum(np.exp(-x/k) for x in d))
def mv(m,t=(0,0,0),r=(0,0,0),s=1.):return trimesh.Trimesh((np.asarray(m.vertices)*s)@rot(*r).T+np.array(t,float),m.faces,process=False)
def lathe(prof,n=64,ax=1.,az=1.):
    a=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*ax*np.sin(a),np.full(n,y),r*az*np.cos(a)],1) for r,y in prof])
_c={}
def memo(f):
    def g(*a):
        if (f.__name__,a) not in _c:_c[(f.__name__,a)]=f(*a)
        return _c[(f.__name__,a)]
    return g
@memo
def chicken():
    """whole roast bird, legs to +z, breast up; about .5 long"""
    def f(G):
        q=[el(G,(0,.105,-.02),(.135,.105,.185)),el(G,(.045,.150,-.06),(.085,.075,.125)),el(G,(-.045,.150,-.06),(.085,.075,.125))]
        for s in(-1,1):q+=[cap(G,(s*.115,.095,.06),(s*.085,.135,.195),.066,.034),cap(G,(s*.140,.110,-.14),(s*.172,.075,-.02),.034,.026),cap(G,(s*.172,.075,-.02),(s*.150,.105,-.10),.024,.018)]
        return smin(*q,k=.011)
    b=sdf(f,(-.25,-.03,-.26),(.25,.28,.28),110)
    k=[]
    for s in(-1,1):k+=[cyl((s*.085,.135,.19),(s*.072,.158,.262),.0135),ball((s*.062,.160,.268),(.017,.016,.017)),ball((s*.082,.162,.268),(.017,.016,.017))]
    return b,cat(*k)
def drum(t=(0,0,0),r=(0,0,0),eaten=1.):
    """a leg bone, nearly clean, with a bit of meat left"""
    b=cat(cyl((0,0,-.05),(0,0,.05),.0085),ball((.008,0,.055),(.013,.012,.013)),ball((-.008,0,.055),(.013,.012,.013)),ball((0,0,-.056),(.017,.014,.014)));m=ball((0,.002,-.034),(.020,.017,.026)) if eaten else ball((0,0,-.03),(.034,.030,.050));return mv(b,t,r),mv(m,t,r)
def P_china(m,n='china'):return (m,None,FQ['china'],'gloss',n)
def plate(x,y,z,r=.135):return mv(lathe([(0,.004),(r*.62,.004),(r*.70,.010),(r*.97,.024),(r,.022),(r*.70,.0),(0,0)]),(x,y,z))
def bones(x,y,z,seed=0,n=3,s=1.):
    r=np.random.default_rng(seed);B_=[];M_=[]
    for i in range(n):b,m=drum((x+r.uniform(-.045,.045),y+.026+.020*i,z+r.uniform(-.035,.035)),(r.uniform(-8,8),r.uniform(0,360),0));B_.append(b);M_.append(m)
    return [(cat(*B_),None,FQ['bone'],'gloss','bone'),(cat(*M_),None,FQ['roast'],'roast','meat')]
def leafs(cx,y,cz,rx,rz,n,seed,L=.07):
    r=np.random.default_rng(seed);o=[]
    for i in range(n):
        a=2*np.pi*i/n+r.uniform(-.2,.2);px,pz=cx+rx*np.sin(a),cz+rz*np.cos(a);b=a+r.uniform(-.6,.6);l=L*r.uniform(.8,1.2);w=l*.32
        def g(u,v,b=b,px=px,pz=pz,l=l,w=w):q=(v-.5)*2*w*np.sin(np.pi*min(1,u*.96+.04))**.7;return (px+u*l*np.sin(b)+q*np.cos(b),y+.020*np.sin(u*2.6)+.10*abs(q),pz+u*l*np.cos(b)-q*np.sin(b))
        o.append(grid(g,10,5))
    return cat(*o)
def lemon(x,y,z,ry=0,s=.040):h=mv(trimesh.creation.cylinder(radius=s,height=.012,sections=30),(0,0,0),(90,0,0));return mv(h,(x,y,z),(18,ry,0))
def platter(x=0,y=0,z=0,s=1.,yaw=0.):
    b,k=chicken();T=lambda m:mv(m,(x,y,z),(0,yaw,0),s);P=[P_china(T(lathe([(0,.012),(.25,.012),(.29,.022),(.36,.044),(.37,.040),(.29,.0),(0,0)],80,1.,1.05)),'platter')]
    r=np.random.default_rng(3);mound=lathe([(0,.050),(.14,.048),(.21,.040),(.255,.026),(.27,.012)],80,1.,1.05);v=np.asarray(mound.vertices);v[:,1]+=.004*np.sin(v[:,0]*90)*np.cos(v[:,2]*80);P.append((T(mound),None,FQ['rice'],'rice','rice'))
    P.append((T(leafs(0,.036,0,.245,.255,26,5,.065)),None,FQ['chive'],'gloss','leaf'));P.append((T(cat(*[lemon(.245*np.sin(a),.052,.255*np.cos(a),np.degrees(a),.036) for a in(.5,1.35,2.3,3.6,4.5,5.6)])),None,FQ['lem'],'gloss','lemon'))
    P+=[(T(mv(b,(0,.030,0))),mv(b).vertices,FQ['roast'],'roast','bird'),(T(mv(k,(0,.030,0))),None,FQ['bone'],'gloss','kn')];return P
def rcube(c,h,ang,r=.35):
    m=trimesh.creation.box(extents=(2,2,2)).subdivide().subdivide().subdivide();v=np.asarray(m.vertices);i=np.clip(v,-(1-r),1-r);d=v-i;d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;v=(i+d*r)*np.array(h);return trimesh.Trimesh(v@rot(*ang).T+np.array(c),m.faces,process=False)
@memo
def salad(n,seed,spread,hs):
    """cubes of potato packed in cream, chives and egg"""
    r=np.random.default_rng(seed);C=[];K=[];pts=[]
    for i in range(n*30):
        a=r.uniform(0,6.283);q=np.sqrt(r.uniform())*spread*.86;p=np.array([q*np.sin(a),0,q*np.cos(a)]);p[1]=.055*(1-(q/spread)**2)+r.uniform(-.006,.010)
        if all(np.linalg.norm(p-o)>hs*1.75 for o in pts):pts.append(p);C.append(rcube(p,hs*np.array(r.uniform(.8,1.1,3)),r.uniform(0,360,3)))
        if len(pts)>=n:break
    for i in range(int(n*2.2)):
        a=r.uniform(0,6.283);q=np.sqrt(r.uniform())*spread*.97;h=.055*(1-(q/spread)**2)+hs*.95;b=r.uniform(0,6.28);d=np.array([np.sin(b),r.uniform(-.2,.2),np.cos(b)])*hs*.42;p=np.array([q*np.sin(a),h,q*np.cos(a)]);K.append(cyl(p-d,p+d,hs*.16,8))
    th=np.linspace(0,1,40);m=lathe([(spread*x,.055*(1-x*x)+hs*.30) for x in np.linspace(0.,1,30)],90);return cat(*C),m,cat(*K)
def bowl(x=0,y=0,z=0,s=1.,n=46,yaw=0):
    c,m,k=salad(n,4,.185,.026);T=lambda q,dy=.115:mv(q,(x,y+0*dy,z),(0,yaw,0),s) if dy==0 else mv(mv(q,(0,dy,0)),(x,y,z),(0,yaw,0),s)
    b=lathe([(0,.012),(.11,.014),(.17,.060),(.198,.125),(.205,.150),(.214,.152),(.210,.125),(.182,.052),(.118,.0),(0,0)],90);rim=lathe([(.2045,.1495),(.206,.156),(.214,.157),(.2155,.150),(.212,.142)],90)
    return [(T(b,0),None,FQ['china'],'gloss','bowl'),(T(rim,0),None,GQ['gold'],'gloss','rim'),(T(m),None,FQ['mayo'],'mayo','mayo'),(T(c),None,FQ['pot'],'mayo','potato'),(T(k),None,FQ['chive'],'gloss','chive')]
def table(y=-.155,R=.80,x=0,z=0,az=1.):
    a=np.linspace(0,2*np.pi,160,endpoint=False);R_=[np.stack([x+R*q*np.sin(a),np.full(160,y),z+R*q*az*np.cos(a)],1) for q in(0,.5,.97)]+[np.stack([x+R*np.sin(a),np.full(160,y-.012),z+R*az*np.cos(a)],1)]
    for h in np.linspace(.05,.74,16):f=1+.045*np.sin(a*18)*ss_(np.array(h),.0,.4)+.03*h;R_.append(np.stack([x+R*f*np.sin(a),np.full(160,y-h),z+R*f*az*np.cos(a)],1))
    return (loft(R_),None,FQ['cloth'],'x','cloth')
def dallah(x,y,z,s=1.,yaw=0):
    b=lathe([(0,0),(.055,0),(.062,.012),(.058,.03),(.064,.07),(.050,.115),(.030,.140),(.034,.160),(.046,.180),(.040,.190),(.020,.215),(.012,.235),(.007,.250),(.010,.262),(0,.270)],40);sp=[ball((.0+.055+.075*u,.085+.075*u**1.5,0),(.016*(1-.6*u),)*3) for u in np.linspace(0,1,40)];hd=[ball((-.050-.055*np.sin(q),.100+.055*np.cos(q),0),(.007,)*3) for q in np.linspace(.1,2.9,60)];return (mv(cat(b,*sp,*hd),(x,y,z),(0,yaw,0),s),None,GQ['gold'],'gloss','dallah')
def cupq(x,y,z,s=1.):return P_china(mv(lathe([(0,.004),(.018,.004),(.030,.045),(.033,.046),(.022,0),(0,0)],24),(x,y,z),s=s),'cup')
if __name__=='__main__':
    o=[]
    c1=camera(28,30,430,(0,.10,0));d=render(platter(yaw=20),c1,w=360,h=260,aon=16,aol=.12,edge=.012);o.append((d['im'],d['m']))
    d=render(bowl(),camera(0,34,600,(0,.10,0)),w=300,h=260,aon=16,aol=.08,edge=.010);o.append((d['im'],d['m']))
    d=render(bones(0,0,0,2)+[P_china(plate(0,0,0)),dallah(.28,0,0),cupq(.2,0,.12)],camera(0,34,500,(.12,.06,0)),w=300,h=260,aon=10,aol=.08,edge=.01);o.append((d['im'],d['m']))
    ST=dict(shL=(2,0,-15),shR=(2,0,15),elL=(-12,0,0),elR=(-12,0,0));d=trim(faceit(render(lady(ST),camera(20,4,330,(0,.55,0)),w=240,h=260,aon=10),who='fskin'),True,1.);o.append((d['im'],d['m']))
    show(o,'/home/claude/px/vid/buffetclock/t/p.png',2)
