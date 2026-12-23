"""emerald tiled bay, steel trolley, the patient (lemon scarf, cobalt tunic, slate trousers) and the nurse who lifts her legs"""
import ward as WD_
from ward import *
import time;t0=time.time()
A_='/home/claude/px/vid/legsup/a/';HERE='/home/claude/px/vid/legsup/'
K_=dict(coral=hx('3a0810 5c101c 861c2a b02c38 d64248 f06054 fc8268 ffa588 ffc6ae ffe2d4 fff6f0'),plum=hx('0e0618 1a0c2c 281642 38225a 4a3072 5e428a 7658a0 9074b6 ae98cc d0c0e2 f0e8f8'),tile=hx('03140f 06231a 0a3527 104a37 186049 22785c 329072 4ea98b 78c2a8 aadbc8 def3ea'),low=hx('020c0c 041616 082424 0d3434 144646 1e5a5a 2c7070 448a88 6ca8a4 a0cac4 d8ece8'),cream=hx('3c3428 5e5442 80745c a09478 beb294 d4caae e6dec6 f2ecda faf6ec ffffff ffffff'),
 lemon=hx('3c2a02 604604 866408 ac8410 d0a41c e8c034 f6d658 fce684 fef2b0 fffadc ffffff'),cobalt=hx('060c2c 0a1648 102468 18368c 244cb0 3866cc 5684e0 7ca2ee a6c2f6 d0e0fc f4f8ff'),slate=hx('0c0f1c 161b2e 232a44 323c5c 455276 5c6b90 7786a8 95a3c0 b6c1d6 d6deea f4f6fa'),
 rasp=hx('22041a 3a0a2c 581242 781e5a 982e74 b4468e cc64a8 de88c0 ecaed6 f8d4ea fef0f8'),white=hx('343a4c 4e566a 6c748a 8a92a6 a8b0c0 c2c9d4 d8dde4 e8ecf0 f4f6f8 ffffff ffffff'),steel=hx('10161e 1e2732 303c4a 465464 5e6e80 7a8a9c 98a6b4 b4c0ca d0d8de e8ecf0 ffffff'),
 oran=hx('300c02 541a04 7e2c06 a8420c d05c16 ec7a28 fa9848 ffb672 ffd29e ffeacc fff8ee'),matt=hx('080a14 10131f 1a1f2e 262d40 343d54 46506a 5c6782 78849c 98a2b6 bcc4d2 e4e8ee'),floor=hx('1c1a26 2e2c3a 43414f 5a5866 72707e 8c8a96 a5a3ad bcbac2 d2d1d6 e6e5e9 f8f8fa'))
XW_=.92;UZ0,UZ1,UY0,UY1=-.62,.22,1.02,1.52
def tiled(z0,z1,y0,y1,x,pal,nm,st='brick'):
    m=BX(x,x+.06,y0,y1,z0,z1);v=np.asarray(m.vertices);r=np.stack([v[:,2]*.55,v[:,1]*.62,v[:,0]],1);return (m,r,pal,st,nm)
def bayroom():
    X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1)
    P=[(BX(-6,X,FL_-.05,FL_,-2.6,2.6),None,K_['floor'],'floor','floor'),tiled(-2.6,2.6,.26,3.2,X,K_['tile'],'wall'),tiled(-2.6,2.6,FL_,.26,X,K_['low'],'dado')]
    P.append((cat(wx(-.03,0,.24,.31,-2.6,2.6),wx(-.02,0,FL_,FL_+.10,-2.6,2.6)),None,K_['oran'],'x','trim'))
    # window with evening light, supply rail, monitor on its arm, lamp
    P.append((cat(wx(-.05,.0,.62,1.72,.62,.68),wx(-.05,.0,.62,1.72,1.26,1.32),wx(-.05,.0,1.66,1.72,.62,1.32),wx(-.07,.0,.58,.64,.60,1.34),wx(-.04,.0,.64,1.68,.955,.985)),None,K_['white'],'x','win'));P.append((wx(-.012,-.004,.64,1.68,.68,1.26),None,K_['cobalt'],'x','tsky'))
    P.append((rbox(X-.13,X-.02,UY0-.05,UY1+.05,UZ0-.05,UZ1+.05,.03,3),None,K_['white'],'gloss','unit'));P.append((wx(-.142,-.134,UY0,UY1,UZ0,UZ1),None,P2['dark'],'x','lcd'))
    P.append((rbox(X-.05,X,.44,.60,-.92,-.34,.012,2),None,K_['white'],'x','gas'));P.append((cat(*[cyl((X-.085,.52,z),(X-.04,.52,z),.030,18) for z in(-.82,-.70)]),None,K_['oran'],'gloss','outl'));P.append((cat(*[cyl((X-.085,.52,z),(X-.04,.52,z),.030,18) for z in(-.56,-.44)]),None,K_['cobalt'],'gloss','outl2'))
    P.append((cat(cyl((.50,2.6,-.10),(.50,2.10,-.10),.02),),None,K_['steel'],'gloss','lamparm'));P.append((lathe([(.02,.10),(.10,.09),(.24,.02),(.25,0),(.23,-.01),(.001,-.012)],40,None,(.50,2.02,-.10)),None,K_['white'],'gloss','lamp'))
    # drip stand
    P.append((cat(cyl((.62,FL_,-.98),(.62,1.50,-.98),.013),cyl((.62,1.50,-1.08),(.62,1.50,-.88),.010)),None,K_['steel'],'gloss','pole'));P.append((rbox(.605,.635,1.16,1.45,-.96,-.80,.014,3),None,K_['cobalt'],'gloss','ivb'));return P
def trolley(ba):
    WD_.BA=ba;W=W_-.08;m=rbox(-W,W,MT-.12,MT,-1.02,1.00,.04,5);m=trimesh.Trimesh(back(m.vertices),m.faces,process=False);P=[(m,None,K_['matt'],'x','matt')]
    sh=grid(lambda u,v:(lp(-W-.005,W+.005,u),MT+.016+.0012*np.sin(u*20+v*12)+.0008*np.sin(v*40),lp(-1.0,.98,v)),24,120);P.append((trimesh.Trimesh(back(sh.vertices),sh.faces,process=False),None,K_['white'],'cloth','sheet'))
    fr=rbox(-W-.03,W+.03,MT-.18,MT-.125,-1.0,1.03,.012,3);P.append((trimesh.Trimesh(back(fr.vertices),fr.faces,process=False),None,K_['oran'],'gloss','frame'))
    P.append((cat(rbox(-.20,.20,MT-.33,MT-.18,-.55,.62,.03,3),cyl((0,MT-.3,-.35),(0,FL_+.2,-.35),.055),cyl((0,MT-.3,.45),(0,FL_+.2,.45),.055),rbox(-.26,.26,FL_+.13,FL_+.22,-.80,.86,.03,3)),None,K_['steel'],'gloss','base'));P.append((cat(*[ball((sx*.26,FL_+.07,sz),(.03,.07,.07)) for sx in(-1,1) for sz in(-.74,.80)]),None,P2['dark'],'gloss','wheel'))
    P.append((cat(cyl((-W-.03,MT+.10,.30),(-W-.03,MT+.10,.84),.011),*[cyl((-W-.03,MT+.10,z),(-W-.03,MT-.15,z),.009) for z in(.32,.57,.82)]) if 0 else cat(cyl((-W-.02,MT-.02,1.04),(W+.02,MT-.02,1.04),.014),cyl((-W-.02,MT-.02,1.04),(-W-.02,MT-.16,1.0),.012),cyl((W+.02,MT-.02,1.04),(W+.02,MT-.16,1.0),.012)),None,K_['steel'],'gloss','rail'))
    def pill(u,v):x=lp(-.31,.31,u);z=lp(-1.0,-.62,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.085*max(0,e)**.6-.050*np.exp(-((x/.12)**2+((z+.80)/.12)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices),p.faces,process=False),None,K_['white'],'x','pill'));return P
SC_=dict(sc=.97,sx=.88)
def legs_(q,pal,off=.020,nm='robe'):
    f=poser(q);m=RAW['h_trou'];v=np.asarray(m.vertices,float).copy();n=np.asarray(m.vertex_normals);v2=v+n*(off+.005*np.sin(v[:,1:2]*40+v[:,0:1]*30));return (trimesh.Trimesh(f(v2,'h_trou'),m.faces,process=False),v,pal,'cloth',nm)
def patient(P):
    P=dict(SC_,**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,Q['violet'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,K_['cobalt'],'cloth',lambda c:c[:,1]>-9),pose('g_tun',P,K_['cobalt'],'cloth','top'),legs_(P,K_['slate']),pose('h_boot',P,K_['white'],'x','sock')]
def nurse_(P):
    P=dict(P);P.pop('k',0);P=dict(dict(sc=.98,sx=.88),**P);r=lambda q,n:q[:4]+(n,)
    return [r(pose('f_skin',P,SKM,'skin'),'dskin'),pose('f_hijab',P,K_['white'],'cloth','dhij'),r(armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),'dhand'),r(armcut('m_slv',P,K_['rasp'],'cloth',lambda c:c[:,1]>-9),'dslv'),pose('g_tun',P,K_['rasp'],'cloth','dtop'),legs_(P,K_['plum'],.016,'dtr'),pose('h_boot',P,K_['white'],'x','dbt'),bibm(P,K_['white'],'dhij2')]
FLT=dict(root=(0,.035,-.08),rroot=(-88,0,0),hipL=(-2,0,-3),hipR=(-2,0,3),waist=(4,0,0),neck=(10,-34,4),shL=(4,0,-15),shR=(4,0,15),elL=(-14,0,0),elR=(-14,0,0),anL=(24,0,0),anR=(24,0,0))
def up(k,P=FLT):a=-2-44*k;return dict(P,hipL=(a,0,-3),hipR=(a,0,3))
def lerpP(a,b,k):return mix(a,b,k)
ARM=('shL','elL','twL','shR','elR','twR')
def lifter(k,prev=None):
    """she stands on the far side and carries both legs: one hand under the calves, one under the heels"""
    Q_=dict(SC_,**up(k));f=poser(Q_);c=lambda y,o:f(np.array([[-.155,y,o],[.155,y,o]],float),'h_trou').mean(0)
    n=dict(root=(lp(.42,.45,k),FL_+.90,lp(.56,.40,k)),rroot=(0,-90,0),waist=(lp(40,10,k),0,0),neck=(lp(-6,6,k),lp(14,22,k),0),sc=.98,sx=.88)
    g=lambda y,o:f(np.array([[-.155,y,o],[-.155,y,o-.05]],float),'h_trou');u=g(lp(-.60,-.66,k),.055);a=u[0];na=(u[1]-u[0])/np.linalg.norm(u[1]-u[0]);bb=g(-.775,.075);w=ss_(np.array(k),.15,.6);b=lp(bb[0],c(-.80,-.080),w);nb=(bb[1]-bb[0])/np.linalg.norm(bb[1]-bb[0]);pn=-na
    v_=c(-.60,-.09);d=c(-.80,-.09)-v_;d/=np.linalg.norm(d);pu=np.cross([1,0,0],d);pu=pu if pu[1]>0 else -pu;T=dict(R=(c(-.56,-.095),pu),L=(c(-.79,-.085),pu)) if k>.4 else dict(R=(a,na),L=(bb[0],nb))
    n['root']=(lp(.42,.37,k),FL_+.90,lp(.56,.34,k))
    for s in('R','L'):
        p,pn=T[s];p=np.array(p)-([.10,0,0] if k>.4 else [0,0,0]);x0=None if prev is None or (prev['k']>.4)!=(k>.4) else list(prev['sh'+s])+list(prev['el'+s])+[prev['tw'+s]];n=hold2(n,p,s,(-1.,.0,.1),pn,x0=x0,dn=.05,pn=.10)
    n['k']=k
    return n
CW=camera(76,8,144,(.4,.50,-.17))
PLW_=[((-2.2,2.6,.3),2.7,.35),((.35,1.9,-.15),1.55,.12),((-.4,1.5,-1.5),1.4,.2)]
WD_.PLW[:]=PLW_
for k_ in('UZ0','UZ1','UY0','UY1','XW_'):setattr(WD_,k_,globals()[k_])
def lay(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('f',d['PL'][0]*1.2,(.58,.66,.72),(.34,.38,.46)),('s',d['PL'][1]*1.5,(1.02,.88,.62),(0,0,0)),('r',d['PL'][2]*1.4,(1.1,.30,.30),(.05,.0,.02))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,3,10])/1.;o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=p=='tsky';o['lcd']=proj(cam,np.array([(XW_-.142,y,z) for y,z in((UY1,UZ0),(UY1,UZ1),(UY0,UZ1),(UY0,UZ0))]))[:,:2];o['mlcd']=p=='lcd'
    o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','robe','sock']);o['z']=d['z'].astype(np.float32);return o
WD_.lay3=lay
def shot_(ps,cam=CW,aon=9,faces=(),pts={}):
    o=WD_.shot(ps,cam,aon=aon,faces=faces);o['pts']={k:proj(cam,np.array([p]))[0,:2] for k,p in pts.items()};return o
def ptsof(P):
    f=poser(dict(SC_,**P));g=lambda *q:f(np.array([q],float),'h_trou')[0];return dict(heart=f(np.array([[.0,.47,.03]],float),'b_tee')[0],ankle=g(-.155,-.80,0),knee=g(-.14,-.41,0),hip=g(-.10,0,0),chest=f(np.array([[-.10,.45,.12]],float),'b_tee')[0])
if __name__=='__main__':
    A=sys.argv[1:];room_=bayroom()
    FN=('dskin',dict(brow=1.3));fh=lambda **k:('fskin',k)
    if 'q' in A:
        k=float(A[1]);N_=lifter(k);o=shot_(room_+trolley(0)+patient(up(k))+nurse_(N_),aon=5,faces=(FN,fh()),pts=ptsof(up(k)));showo([o],'t/q.png');print(time.time()-t0)
    if 'legs' in A:
        L=[];pv=None
        for k in np.linspace(1,0,9):
            pv=lifter(k,pv);L.append(shot_(room_+trolley(0)+patient(up(k))+nurse_(pv),faces=(FN,fh(brow=.1)),pts=ptsof(up(k))));print(k,time.time()-t0,flush=True)
        L=L[::-1];pickle.dump(L,open(A_+'legs.pkl','wb'));showo(L[::2],'t/legs.png')
    if 'strain' in A:
        S0=dict(FLT,waist=(44,0,0),neck=(8,-38,4));S1=dict(S0,waist=(50,0,0),neck=(22,-34,4),shL=(-2,0,-10),shR=(-2,0,10),elL=(-30,0,0),elR=(-30,0,0));SF=dict(S0,waist=(40,0,0),neck=(24,-42,8),shL=(8,0,-24),shR=(8,0,20))
        L={}
        for n,P,ba,kw in(('s0',S0,46,dict(brow=.1)),('s1',S1,46,dict(o=.1,brow=-1.)),('d1',lerpP(S1,FLT,.45),26,dict(o=.6)),('d2',lerpP(S1,FLT,.8),10,dict()),('faint',SF,46,dict(o=.05,mouth=.25))):
            L[n]=shot_(room_+trolley(ba)+patient(P),faces=(fh(**kw),),pts=ptsof(P));print(n,time.time()-t0,flush=True)
        pickle.dump(L,open(A_+'strain.pkl','wb'));showo(list(L.values()),'t/strain.png')
