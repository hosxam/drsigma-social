"""his hand round a saffron cup ; his other hand with a cigarette between two fingers ; an open hand (used as the smoke puppeteer)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/behindthecup')
from bake_ph import *
SKN_=(P_['skin'].astype(float)*.70+P_['skindark']*.30).astype(np.uint8)
JKT=hx('04161a 08262c 0c3a40 125056 1a686c 2a8482 48a09a 74bcb2 a4d6cc d0ece4 f4fcfa')      # petrol jacket
SAF=hx('4a1c04 743004 a24c06 cc7008 e8940e f8b424 ffcc48 ffde78 ffeca8 fff8da ffffff')      # saffron glaze
CRM=hx('4a3a4c 74627a 9c8a9c beb0ba d8ccd0 e8e0e0 f4eeea fbf8f2 ffffff ffffff ffffff')
COF=hx('0c0304 160606 220a08 2e100a 3c180e 4c2212 603018 7a4424 9c6238 c89058 f0c894')
def lay(C,S,ang,mir=-1):
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[mir]]);Rz=rotz(ang);f=lambda p:(np.asarray(p)@A.T)@Rz.T
    h=trimesh.Trimesh(f(m.vertices),m.faces[:,::-1] if mir<0 else m.faces,process=False);s=trimesh.Trimesh(f(sl.vertices),sl.faces,process=False);s.fix_normals();O._C['hw']=[('hw',h)];O._C['sl']=[('sl',s)];return {a:[f(q) for q in v] for a,v in J.items()}
def cup(x,y,z,R=.50,H_=1.02):
    p=[(.02,0),(R*.60,0),(R*.64,.03),(R*.66,.08),(R*.86,.24),(R*.97,.48),(R*1.0,H_-.05),(R*1.01,H_-.02),(R*.98,H_),(R*.93,H_-.02),(R*.90,H_-.12),(R*.88,H_-.20)]
    p2=[(r,y_) for r,y_ in p];b=lathe(p2,110,'y');c=lathe([(.001,H_-.125),(R*.895,H_-.125)],90,'y');mv=lambda m:trimesh.Trimesh(m.vertices+np.array([x,y,z]),m.faces,process=False)
    O._C['cu']=[('cu',mv(b))];O._C['co']=[('co',mv(c))];O._C['ri']=[('ri',mv(lathe([(R*.90,H_-.13),(R*.925,H_-.025),(R*.98,H_+.004),(R*1.02,H_-.02),(R*1.012,H_-.055)],110,'y')))]
    g=lathe([(R*.985,.50),(R*1.012,.51),(R*1.018,.66),(R*1.0,.67)],110,'y');O._C['cb']=[('cb',mv(g))]
CL_=[('hw','.',SKN_,'skin'),('sl','.',JKT,'bone'),('cu','.',SAF,'cartilage'),('co','.',COF,'x'),('ri','.',CRM,'x'),('cb','.',CRM,'x')]
def cupshot(C,S,ang,pos,R=.5,aon=8,yaw=0,pitch=24,w=420,h=420,ext=3.4,cen=(-.25,-.1,0)):
    J=lay(C,S,ang);cup(*pos,R=R);d=sprite(CL_,w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,aol=.3,edge=.004);nm=np.array(d['names']+['']);d['nm']=nm[d['pid']];d['cof']=d['nm']=='co';d['J']={a:[tuple(float(v) for v in d['pix'](q)) for q in v] for a,v in J.items()};return d
FILT=hx('4a2008 7a3c10 a85c1e cc8034 e09c50 eeb878 f6d09c fce4c0 fff2dc ffffff ffffff');PAP=hx('4a4860 74728a 9c9aac bebcc6 d8d6da eae8e6 f6f4ee fffdf8 ffffff ffffff ffffff');EMB=hx('3a0604 7a0e08 b81c0c e83a10 ff6a1c ff9a34 ffc45c ffe698 fff6d0 ffffff ffffff')
CC={2:(16,18,10),3:(20,20,12),4:(50,56,34),5:(60,62,38),1:(6,22,26)};CS={2:3,3:-3,4:-4,5:-7,1:4}
def cig(yaw,pitch,roll,mir=1,C=CC,S=CS,tilt=(0,0),w=420,h=420,ext=3.2,cen=(0,.4,0),aon=8,L=.92,dn=1):
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);M=np.array([mir,1,1.]);fl=(lambda F:F if mir>0 else F[:,::-1])
    O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*M,fl(m.faces),process=False))];s=trimesh.Trimesh(sl.vertices*M,fl(sl.faces),process=False);s.fix_normals();O._C['sl']=[('sl',s)]
    c=(J[2][2]*.6+J[2][3]*.4+J[3][2]*.75+J[3][3]*.25)/2;d=np.array([tilt[0],tilt[1],dn],float);d/=np.linalg.norm(d);a=np.cross(d,[0,1,.1]);a/=np.linalg.norm(a);B=np.stack([a,np.cross(d,a),d])
    def fx(q):q=trimesh.Trimesh((np.asarray(q.vertices)@B+c)*M,q.faces,process=False);q.fix_normals();return q
    r=.052
    for k,p in(('cf',[(0,-.30),(r,-.30),(r,-.02),(0,-.02)]),('cp',[(0,-.02),(r,-.02),(r,L-.10),(0,L-.10)]),('ce',[(0,L-.10),(r*1.0,L-.10),(r*.94,L-.03),(r*.6,L),(0,L)])):O._C[k]=[(k,fx(lathe(p,24)))]
    dd=sprite([('hw','.',SKN_,'skin'),('sl','.',JKT,'bone'),('cf','.',FILT,'x'),('cp','.',PAP,'x'),('ce','.',EMB,'x')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.3,edge=.004)
    dd['tip']=[float(np.ravel(q)[0]) for q in dd['pix'](((c+d*L)*M)[None])];return dd
def slim(d):return {k:d[k] for k in('im','m','cof','tip','J','nm') if k in d}
if __name__=='__main__':
    if 'tc' in sys.argv:
        o=[]
        for C1,S1 in(((6,14,14),38),((16,24,24),30),((26,26,26),22),((10,30,36),40)):
            o.append(cupshot({2:(16,62,46),3:(16,64,48),4:(18,64,48),5:(22,60,46),1:C1},{2:4,3:1,4:-3,5:-8,1:S1},-12,(-.68,-.40,.56),.44,aon=5,ext=2.6,cen=(-.28,.05,0),w=300,h=300))
        show(o,HERE+'t/cup.png',bg=(60,90,90),k=1)
    if 'tg' in sys.argv:
        o=[]
        for y,p,r in((0,0,0),(40,10,20),(-40,10,20),(70,10,0),(-70,10,0),(110,10,0),(150,10,0),(200,10,0),(240,10,0),(290,10,0)):o.append(cig(y,p,r,aon=4,w=230,h=260))
        show(o,HERE+'t/cig.png',bg=(60,90,90),k=1)
CP=dict(C={2:(12,52,40),3:(12,56,44),4:(14,56,44),5:(18,54,42),1:(10,26,30)},S={2:4,3:1,4:-3,5:-8,1:34},ang=-12)
SMK=hx('140a26 241440 3a2460 563a82 7452a0 9270b8 b092cc ccb4de e4d4ee f6ecfa ffffff')
def pup(q,yaw=165,aon=12,w=420,h=420,ext=2.5,cen=(0,.45,0)):
    """hand hanging from above, fingers down; q 0..1 lifts index and ring in turn"""
    a=math.sin(q*2*math.pi)
    C={2:(26+16*a,24,14),3:(20-4*a,22,14),4:(28-16*a,26,16),5:(24+8*a,26,16),1:(4,12,14)}
    m,J=norm(*hand(C,{2:9,3:2,4:-6,5:-15,1:10}));O._C['hw']=[('hw',m)]
    d=sprite([('hw','.',SMK,'skin')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=-14,roll=180,aon=aon,aol=.3,edge=.004)
    d['tips']={f:[float(np.ravel(z)[0]) for z in d['pix'](J[f][3][None])] for f in J};return d
import math
if __name__=='__main__':
    if 'tc2' in sys.argv:
        o=[cupshot(CP['C'],CP['S'],-12,(x,-.40,z),R,aon=5,ext=2.6,cen=(-.28,.05,0),w=300,h=300) for x,z,R in((-.68,.66,.42),(-.62,.70,.42),(-.62,.62,.38),(-.74,.72,.44))]
        show(o,HERE+'t/cup.png',bg=(60,90,90),k=1)
        o=[pup(.25,y,5,w=300,h=300) for y in(150,180,210)]+[cig(y,10,0,aon=6,w=300,h=300,ext=2.6,cen=(.1,.45,0)) for y in(125,140)]
        show(o,HERE+'t/cig.png',bg=(60,90,90),k=1)
if __name__=='__main__' and 'go' in sys.argv:
    o={};o['cup']=slim(cupshot(CP['C'],CP['S'],-12,(-.68,-.40,.66),.42,aon=22,ext=2.75,cen=(-.28,.05,0),w=460,h=460));print('cup',o['cup']['J'][1][3],flush=True)
    c=o['cup'];ys,xs=np.nonzero(c['cof']);c['ce']=(float(xs.mean()),float(ys.mean()),float(np.ptp(xs))/2,float(np.ptp(ys))/2);print(c['ce']);k=np.isin(c['nm'],['cu','co','ri','cb']);c['cupm']=k;del c['nm']
    o['cig']=slim(cig(125,10,0,aon=22,w=420,h=520,ext=3.1,cen=(.1,.25,0)));print(o['cig']['tip'],flush=True)
    r=[]
    for i in range(10):d=pup(i/10,152,10,w=420,h=420,ext=2.75);r.append(dict(im=d['im'],m=d['m'],tips=d['tips']))
    o['pup']=r;print(r[0]['tips']);pickle.dump(o,open(HERE+'a/hand.pkl','wb'),4);show([o['cup'],o['cig'],r[0],r[3]],HERE+'t/hand.png',bg=(60,90,90),k=1)
