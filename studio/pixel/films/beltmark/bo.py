"""beltmark insides: side section with belt, wall, loop and spine; the closed loop close up. real meshes, one body frame"""
import sys,time;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px']
import organ,cv2,pickle
from organ import *
from scipy.interpolate import CubicSpline
t0=time.time();AO='/home/claude/px/vid/beltmark/a/';TO='/home/claude/px/vid/beltmark/t/';BV='/home/claude/px/mesh/bv.glb'
ARTP=hx('2c0408 560a12 861420 b4242c d83e3a f0604e fc8a6c ffb494 ffd8bc fff0e2 ffffff')
BONP=hx('1e1c24 3a3640 5a545a 7c7472 9c9288 b8ae9e d0c8b4 e4decc f2eee0 fbf9f0 ffffff')
DIMG=hx('140a1c 2a1430 46203f 64304c 7e4258 965666 ac6e78 c08a8c d2a8a2 e4c8ba f4e6d8')
LOOPP=hx('3a0a14 661826 94283a bc4048 d85e5a ec7e70 f8a08a ffc0a4 ffdcc2 fff0e2 ffffff')
MESP=hx('4a2010 74381c a0562c c47840 dc9a5a eebc7c f8d6a0 feeac2 fff6de ffffff ffffff')
def sm(x,a,b):x=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return x*x*(3-2*x)
def tube(P,ra,rb=None,n=22,ref=0):
    P=np.asarray(P,float);rb=ra if rb is None else rb;T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;U=np.eye(3)[ref]-T*T[:,ref:ref+1];U/=np.linalg.norm(U,axis=1,keepdims=True)+1e-9;S=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);ra=np.broadcast_to(ra,len(P));rb=np.broadcast_to(rb,len(P))
    V=(P[:,None]+S[:,None]*(np.cos(a)[None,:,None]*ra[:,None,None])+U[:,None]*(np.sin(a)[None,:,None]*rb[:,None,None])).reshape(-1,3);F=[]
    for i in range(len(P)-1):
        for j in range(n):k=(j+1)%n;F+=[(i*n+j,i*n+k,i*n+n+j),(i*n+k,i*n+n+k,i*n+n+j)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
pk=lambda d:dict(im=d['im'],m=d['m'],view=d['view'])
def shw(L,f,k=1.6,bg=(26,20,40)):
    o=[]
    for d in L:
        a=d if not isinstance(d,dict) else np.where(d['m'][...,None],d['im'],np.uint8(bg));o+=[a,np.zeros((a.shape[0],4,3),np.uint8)]
    cv2.imwrite(TO+f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def dump(n,o):pickle.dump(o,open(AO+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
# ---------------- spine, whole vertebrae seen from her left
VZ=lambda y:-.034+.010*np.cos((y-.25)/.10)          # gentle forward curve of the low back
def spine():
    o=[];cy_=trimesh.creation.cylinder(radius=1,height=1,sections=40)
    for _ in range(3):cy_=cy_.subdivide()
    v=np.asarray(cy_.vertices)
    for i in range(10):
        y=.183+.0318*i;w=.0215-.0005*i;c=np.array([0,y,VZ(y)]);tl=np.radians(-14+5*i if i<4 else 4);p=1-.15*np.cos(v[:,2]*np.pi);q=np.stack([v[:,0]*w*1.15*p,v[:,2]*.0242,v[:,1]*w*p],1);R=np.array([[1,0,0],[0,np.cos(tl),-np.sin(tl)],[0,np.sin(tl),np.cos(tl)]]);T=lambda a:np.asarray(a)@R.T+c
        o.append(('vert%d'%i,trimesh.Trimesh(T(q),cy_.faces,process=False)));d=np.stack([v[:,0]*w*1.12,v[:,2]*.0072-.0159,v[:,1]*w*.99],1);o.append(('disc%d'%i,trimesh.Trimesh(T(d),cy_.faces,process=False)))
        for s in(1,-1):
            o.append(('ped%d'%i,tube(spl(T([(s*.012,.006,-.014),(s*.015,.006,-.026),(s*.016,.004,-.036)]),12),.0056,.0050)));o.append(('tp%d'%i,tube(spl(T([(s*.015,.005,-.030),(s*.030,.006,-.036),(s*.042,.007,-.040)]),12),np.linspace(.0062,.0036,12),np.linspace(.0056,.0036,12))))
            o.append(('fac%d'%i,tube(spl(T([(s*.014,.018,-.036),(s*.015,.004,-.039),(s*.013,-.016,-.041)]),14),np.r_[.002,np.full(12,.0066),.002])))
        sp=trimesh.creation.icosphere(3);V=np.asarray(sp.vertices)*[.0034,.0125,.0185]+[0,-.004,-.058];V[:,1]-=.18*(-.045-V[:,2]);o.append(('sp%d'%i,trimesh.Trimesh(T(V),sp.faces,process=False)))
    return o
organ._C['spine']=spine()
YB_=.208
def dent(y,k):return .084*k*np.exp(-((np.asarray(y)-YB_)/.036)**2)*1.+.012*k*np.exp(-((np.asarray(y)-YB_)/.10)**2)
FW=lambda y:np.interp(y,[-.05,.0,.05,.10,.15,.20,.25,.30,.35,.40,.48],[.118,.128,.137,.146,.151,.154,.152,.147,.143,.139,.134])
BW=lambda y:np.interp(y,[-.05,.0,.05,.10,.15,.20,.25,.30,.40,.48],[-.128,-.132,-.134,-.126,-.112,-.103,-.110,-.119,-.131,-.136])
WT=lambda y:.030+.004*np.sin(y*14)          # thickness of the front wall
def zin(y,k):return FW(y)-WT(y)-dent(y,k)*1.0
Z0=.006
def sq(k):
    """everything soft between wall and spine is pressed back"""
    def f(v,n=''):
        if re.search('vert|disc|tp|sp\\d|ped|fac|sacrum|coccyx|ilium|ischium|pubis|aorta',n):return v
        v=v.copy();z=v[:,2];a=zin(v[:,1],0)-.001;b=zin(v[:,1],k)-.001;u=np.clip((z-Z0)/(a-Z0),-1,1.);v[:,2]=np.where(z>Z0,Z0+u*(b-Z0),z);return v
    return f
def loop(k,sw=0.):
    """one closed loop hanging in the gap: two limbs up through the belt level, blind end below"""
    P=spl([(-.012,.330,.060),(-.008,.300,.078),(-.002,.262,.092),(.002,.222,.092),(.003,.180,.096),(.004,.145,.094),(.004,.116,.078),(.004,.110,.056),(.003,.126,.036),(.002,.160,.030),(.001,.205,.036),(-.004,.245,.040),(-.012,.285,.030),(-.02,.315,.010)],150)
    g=np.exp(-((P[:,1]-YB_)/.020)**2);low=sm(.196-P[:,1],0,.03);r=.0150*(1-.62*k*g)*(1+.36*sw*low)*(1+.035*np.sin(np.arange(150)*.9));m=tube(P,r,r*(1+.5*k*g),26);return m
CS_=dict(w=300,h=520,ext=.52,cen=(0,.21,.022),yaw=-90,pitch=0,aol=.04)
for f,n in(('sbowel','sb_h'),('colon','co_h'),('liver','lv_h')):
    o=[]
    for nm,m in organ._load(f):
        if f=='colon' and not re.search('(?i)trans|sigm',nm):continue
        if f=='liver' and not re.search('(?i)lobe|segment|capsule',nm):continue
        c=m.triangles_center[:,0]<(-.004 if f=='sbowel' else .006);q=trimesh.Trimesh(m.vertices,m.faces[c],process=False);q.remove_unreferenced_vertices()
        if len(q.faces):o.append((nm,q))
    organ._C[n]=o
def section(k,sw=0.,aon=14):
    organ._C['lp']=[('loop',loop(k,sw))];d=sprite([('spine','vert|ped|tp|fac|sp',BONP,'bone'),('spine','disc','cart','cartilage'),('pelvis','(?i)sacrum|coccyx|ilium_compact_bone_R|pubis_compact_bone_R|ischium_compact_bone_R',BONP,'bone'),(BV,'descending_aorta',ARTP,'wet'),('lv_h','.','liver','lobe'),('co_h','.',DIMG,'haustra'),('sb_h','jejunum|ileum|duod',DIMG,'tube')],deform=sq(k),aon=aon,**CS_)
    l=sprite([('lp','.',LOOPP,'tube')],deform=sq(k),aon=aon,**CS_);return d,l
# ---------------- the closed loop on its own, front view
CC=dict(w=300,h=520,ext=.335,cen=(0,.0,0),yaw=-10,pitch=4,aol=.03)
def cloop(s):
    """s 0 slack .. 1 tight as a drum"""
    P=spl([(-.030,.170,-.002),(-.030,.120,0),(-.031,.090,0),(-.046,.050,.002),(-.060,.0,.004),(-.054,-.050,.006),(-.024,-.086,.008),(.016,-.088,.008),(.050,-.056,.006),(.061,-.004,.004),(.048,.046,.002),(.031,.090,0),(.030,.120,0),(.030,.170,-.002)],220);y=P[:,1]
    pin=np.exp(-((y-.092)/.013)**2);low=sm(.088-y,0,.035);r=.0205*(1+.045*np.sin(np.arange(220)*.62)*(1-.8*s*low))*(1+.42*s*low)*(1-(.45+.33*s)*pin);P=P*(1+np.array([.12,.05,0])*s*low[:,None]);return tube(P,r,r,40,2),P
def mesen(P):
    """the fan that carries its vessels, inside the loop"""
    n=220;top=np.array([0,.115,-.012]);V=[];F=[]
    for i in range(20,200):
        for j in range(18):u=j/17;q=P[i]*(1-u)+top*u;V.append(q+[0,0,-.004-.006*np.sin(u*9+i*.09)])
    for i in range(179):
        for j in range(17):a=i*18+j;F+=[(a,a+1,a+18),(a+1,a+19,a+18)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);ve=[]
    for h,i in enumerate(range(32,192,16)):
        q=P[i];ve.append(('ves%d'%h,tube(spl([top+[0,0,.004],top*.55+q*.45+[.004*np.sin(h*2.1),.004,.004],q*.86+top*.14+[0,0,.003]],24),np.linspace(.0030,.0013,24),None,10)))
        for g in(-7,7):p=P[i+g];a=top*.42+q*.58+[0,0,.004];ve.append(('ves%d_%d'%(h,g),tube(spl([a,(a+p*.86+top*.14)/2+[0,.002,0],p*.88+top*.12+[0,0,.002]],16),np.linspace(.0016,.0008,16),None,8)))
    return [('mes',m)],ve
def close(s,aon=18):
    m,P=cloop(s);organ._C['cl']=[('cl',m)];a,b=mesen(P);organ._C['me']=a;organ._C['ve']=b;d=sprite([('cl','.',LOOPP,'tube'),('me','.',MESP,'lobe'),('ve','.',ARTP,'wet')],aon=aon,**CC);d['apex']=tuple(float(x) for x in d['pix'](P[118]+[0,0,.028]));return d
if __name__=='__main__':
    if 't' in sys.argv:
        L=[]
        for k in(0,1.):
            d,l=section(k,k,5);a=np.where(d['m'][...,None],d['im'],np.uint8([26,20,40]));a[l['m']]=l['im'][l['m']];L.append(a)
        L+=[close(0,5),close(1.,5)];shw(L,'bo.png',1.4);print(time.time()-t0,L[-1]['apex'])
    if 'sec' in sys.argv:
        o=dict(b=[],l=[])
        for i in range(9):k=i/8;d,l=section(k,0.);o['b'].append(pk(d));o['l'].append(pk(l));print(i,round(time.time()-t0),flush=True)
        dump('sec',o)
    if 'cl' in sys.argv:
        o=[]
        for i in range(9):d=close(i/8);q=pk(d);q['apex']=d['apex'];o.append(q);print(i,round(time.time()-t0),flush=True)
        dump('cl',o)
