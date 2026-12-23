"""T cells, the antibody, blood tube, tablet, cream tube, bottles"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,math
Q='/home/claude/px/vid/loststreams/';o={}
from pset import cyl,ball,rbox,cat,lathe,rot
os.chdir('/home/claude/px/mesh')
TC=hx('06122c 0c2450 143c7a 2058a4 3278c8 529ae4 7cbcf6 a8d8fe d2eeff f2fbff ffffff');NU_=hx('1a0838 30105c 4a1c84 6630aa 844ccc a06ee4 bc94f4 d8bcfc f0e2ff ffffff ffffff')
def tcell(k,seed=0):
    m=trimesh.creation.icosphere(subdivisions=5,radius=1.);v=m.vertices;g=np.random.default_rng(seed);n=vn(v[None]*1.,2.2,5+seed)[0];C=g.normal(size=(90,3));C/=np.linalg.norm(C,axis=1,keepdims=True);d=(v@C.T).max(1);b=np.clip((d-.972)/.028,0,1)**.7;m.vertices=v*(1+.05*n+.13*b)[:,None];return m
m=tcell(0);L=[]
for i in range(8):
    R=rot(i*45*.35,i*45,i*20);O._C['tc']=[('t',trimesh.Trimesh(m.vertices@R.T,m.faces,process=False))];d=sprite([('tc','.',TC,'wet')],w=76,h=76,ext=2.7,cen=(0,0,0),yaw=0,pitch=0,aon=14,aol=.4,edge=.03);L.append(dict(im=d['im'],m=d['m']))
o['tc']=L
# antibody : a Y of paired chains
def bead(a,b,r,n=5):
    a,b=np.array(a,float),np.array(b,float);return [ball(tuple(a+(b-a)*i/(n-1)),(r,r,r*.9)) for i in range(n)]
AB=hx('300a08 58160c 8c2a10 bc4614 e06820 f68c3c ffae64 ffcc92 ffe4c2 fff6e8 ffffff');AB2=hx('2c0a24 501440 7c2460 a83c80 cc5a9a e47eb2 f4a4c8 fcc8de ffe4f0 ffffff ffffff')
hv=[];lt=[]
for s in(-1,1):
    hv+=bead((s*.13,-1.15,0),(s*.13,-.12,0),.17,6);hv+=bead((s*.20,.10,0),(s*.86,.88,0),.165,6);lt+=bead((s*.54,.02,.05),(s*1.12,.70,.05),.15,5)
O._C['h']=[('h',cat(*hv))];O._C['l']=[('l',cat(*lt))]
o['ab']=[]
for y in(-16,-8,0,8,16):d=sprite([('h','.',AB,'wet'),('l','.',AB2,'wet')],w=150,h=150,ext=2.9,cen=(0,-.12,0),yaw=y,pitch=6,aon=14,aol=.4,edge=.02);o['ab'].append(dict(im=d['im'],m=d['m']))
WHT=hx('3a4058 5c647e 828aa2 a6adc0 c4c9d6 dadde6 eaecf2 f6f7fa ffffff ffffff ffffff');BLU=hx('08122e 0e2050 183678 2650a2 3c70c8 5c92e2 86b4f2 b0d0fa d6e8fe f2f8ff ffffff');GRN=hx('04201a 083428 0e4c38 186a4c 2a8a62 48a87c 72c49c a0dcbe cceedc eefaf4 ffffff');RD=hx('26040c 48081a 760e24 a41a30 ca3040 e65456 f6807a fdaca0 fed4ca fff0ea ffffff')
# tablet with a score line
t=lathe([(.001,-.20),(.86,-.20),(.96,-.14),(1.0,-.05),(1.0,.05),(.96,.14),(.86,.20),(.08,.26),(.001,.26)],72);v=t.vertices.copy();k=(v[:,1]>.1)&(np.abs(v[:,0])<.07);v[k,1]-=.10;O._C['tb']=[('t',trimesh.Trimesh(v,t.faces,process=False))]
o['tab']=[]
for i in range(8):d=sprite([('tb','.',WHT,'cartilage')],w=110,h=110,ext=2.5,cen=(0,0,0),yaw=22*i,pitch=30+22*math.sin(i*.8) if 0 else 46,roll=i*45,aon=12,aol=.4,edge=.03);o['tab'].append(dict(im=d['im'],m=d['m']))
# pill bottle : cap + body (label painted in 2D)
def bottle(cap):return [('bt','.',WHT,'cartilage'),('cp','.',cap,'cartilage')]
O._C['bt']=[('b',lathe([(.001,-1.1),(.62,-1.1),(.68,-1.04),(.68,.52),(.60,.66),(.46,.70),(.46,.80),(.001,.80)],64))]
cp=lathe([(.001,.78),(.56,.78),(.56,1.16),(.52,1.20),(.001,1.20)],96);v=cp.vertices.copy();a=np.arctan2(v[:,2],v[:,0]);r=np.hypot(v[:,0],v[:,2]);k=r>.53;v[k,0]*=1+.02*np.sin(a[k]*32);v[k,2]*=1+.02*np.sin(a[k]*32);O._C['cp']=[('c',trimesh.Trimesh(v,cp.faces,process=False))]
for n,p in(('btA',GRN),('btB',BLU)):d=sprite(bottle(p),w=130,h=210,ext=2.6,cen=(0,.05,0),yaw=0,pitch=14,aon=14,aol=.5,edge=.03);o[n]=dict(im=d['im'],m=d['m'])
# cream tube : crimped flat end up, nozzle down
def tub(u,v):
    a=u*2*math.pi;q=v;rx=np.interp(q,[0,.05,.5,1],[.42,.47,.52,.58]);rz=np.interp(q,[0,.05,.5,.92,1],[.42,.45,.34,.05,.03]);return (rx*math.sin(a),lp_(-.9,1.35,q),rz*math.cos(a))
lp_=lambda a,b,k:a+(b-a)*k
from geo import grid
O._C['cr']=[('c',cat(grid(tub,90,40),rbox(-.60,.60,1.33,1.56,-.035,.035,.01,2)))];O._C['nz']=[('n',cat(lathe([(.001,-1.30),(.12,-1.30),(.15,-1.0),(.42,-.90),(.001,-.88)],48)))]
os.chdir('/home/claude/px/mesh');TEA=hx('04161c 08262e 0e3a44 16505c 206a74 34868c 52a2a2 7abeb8 a6d8ce ceece2 f2fbf6')
d=sprite([('cr','.',WHT,'cartilage'),('nz','.',TEA,'cartilage')],w=150,h=290,ext=3.1,cen=(0,.12,0),yaw=14,pitch=8,aon=14,aol=.5,edge=.03);o['cream']=dict(im=d['im'],m=d['m'])
pickle.dump(o,open(Q+'a/prop.pkl','wb'));show([o['tc'][0],o['tc'][3],o['ab'][2],o['ab'][4],o['tab'][0],o['tab'][3],o['btA'],o['btB'],o['cream']],Q+'t/prop.png',k=1,bg=(40,30,60))
