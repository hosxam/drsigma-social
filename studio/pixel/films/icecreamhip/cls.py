"""the class: seated school children at birch desks, orthographic pieces that can be placed on a grid"""
from ik import *
import time;t0=time.time()
Q.update(birch=hx('2a1a14 4a2e20 6e4a30 926a44 b48a5c ccaa78 e0c698 eedab4 f8eacc fff6e2 ffffff'),ink=hx('060818 0a0e26 101636 182048 22305c 2e4270 3e5684 526c98 6e88ae 94aac8 c0d0e2'),
 pink=hx('34061e 5a0c34 861650 b0266c d23c84 e85c9c f480b4 faa6cc fcc8e0 fee4f0 ffffff'),grape=hx('140a24 22123c 341e58 483076 5e4692 7660aa 907ec0 aca0d2 c8c0e4 e2def2 f8f6fc'),grass=hx('06180e 0c2a1a 144028 1e5a38 2c764a 42925e 62ac78 8ac498 b2dabc d6ecda f4faf4'),sky=hx('0a1c34 102e52 1a4474 285e98 3c7ab8 5a96ce 80b2de a6cceb c8e0f4 e4f0fa ffffff'),red=hx('24060a 440a12 6c121c 961e28 bc3034 d64c44 e86e5e f29682 f8bea8 fcdcce fff2ea'),slate=hx('10141e 1c2230 2a3346 3c485e 526078 6a7a92 8696ac a4b2c4 c2ccd8 dee4ea f6f8fa'))
SKS=[SKC,hx('32140e 542618 7c3e26 a05a38 be7a50 d69a6e e8ba90 f4d6b4 fcecd6'),hx('200c0a 3a1a12 58291a 764028 925a3a ae7852 c89a74 deBC9a f0dcc2')]
HRS=[HRC,hx('060408 0e0a10 1a141c 2a222c 3e343e 544a54 6e646e'),hx('180a06 301608 4c260e 6c3c18 8c5426 aa703a c69056')]
K.KA=.36
S2=.128
def tow(P,V):
    P=dict(dict(sc=.60,sx=.86),**P);P.pop('hs',0);v=(np.asarray(V)-np.array([0,6.6,.1]))*S2+KC;v=v/np.array([P['sx'],1,1]);return poser(P)(v,'g_hair')
_H={}
def headp(P,who='girl',lid=0.,sm=0.,hair=HRC,skin=SKC,tie=TIE,bunch=True,long=False):
    K.JAW=0.;K.WHO=who;V=K.head(0,lid,0,0,0)
    if sm:
        x,y,z=K.V0.T;q=np.exp(-((np.abs(x)-.25)/.09)**2-((y-6.61)/.10)**2)*(z>1.);V[:,1]+=.045*sm*q
    k=(K.V0[:,1]>5.45)&((np.abs(K.V0[:,0])<.55)|(K.V0[:,1]>6.15));f=K.FB[k[K.FB].all(1)];tg=K.TG[f].all(1);o=[(trimesh.Trimesh(tow(P,V),f[~tg],process=False),K.V0,skin,'x','k_face')]
    for v,ff,dr in K.eyes(0,0,0):o.append((trimesh.Trimesh(tow(P,v),ff,process=False),dr,EYC,'x','k_eye'))
    if who not in _H:_H[who]=K.hairmesh(K.head(0,0,0,0,0))
    m=_H[who];h=np.asarray(m.vertices);o.append((trimesh.Trimesh(tow(P,h),m.faces,process=False),h,hair,'x','k_hair'))
    if who=='girl':
        for s in(1,-1):
            L=(((1.02,7.55,-.10),(.15,.18,.18)),((1.20,7.30,-.05),(.22,.30,.24)),((1.26,6.86,.0),(.22,.34,.23)),((1.22,6.42,.05),(.17,.32,.18)),((1.16,6.05,.10),(.10,.20,.11))) if bunch else (((.92,7.0,-.45),(.42,.75,.50)),((.88,6.35,-.45),(.38,.60,.45)))
            for i,(c,r) in enumerate(L):
                e=trimesh.creation.icosphere(3);v=e.vertices*np.array(r)+np.array(c)*[s,1,1];tt=bunch and i==0;o.append((trimesh.Trimesh(tow(P,v),e.faces,process=False),v,tie if tt else hair,'x','k_tie' if tt else 'k_hair'))
    return o
SITC=dict(sc=.60,sx=.86,rroot=(0,0,0),root=(0,.05,0),hipL=(-86,0,-5),hipR=(-86,0,5),knL=(84,0,0),knR=(84,0,0),waist=(6,0,0),neck=(6,0,0),shL=(-34,0,-8),shR=(-34,0,8),elL=(-50,-30,0),elR=(-50,30,0),twL=95,twR=-95)
RAW['c_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.425))|(tors(c)&(c[:,1]>-.01)&(c[:,1]<.640-.035*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.016,6)
_cut_=lambda m,sel:(lambda q:(q.remove_unreferenced_vertices(),q)[1])(trimesh.Trimesh(m.vertices,m.faces[sel(m.triangles_center)],process=False))
RAW['k_arm']=_cut_(RAW['k_body'],lambda c:isarm(c)|(c[:,1]>.612));RAW['k_vest']=_cut_(RAW['k_body'],lambda c:~(isarm(c)|(c[:,1]>.612)))
def bod(P,top,tr,skin):
    P=dict(P);return [pose('k_arm',P,skin,'skin','skin'),pose('k_vest',P,Q[top],'cloth','h_shirt'),pose('h_boot',P,Q['white'],'x'),pose('c_shirt',P,Q[top],'cloth','h_shirt'),pose('h_trou',P,Q[tr],'cloth')]
DT=.170;DZ0,DZ1=.17,.50;FY=-.30
def book(x,z,w=.105,d=.075,cov='red',turn=None,y=DT):
    """open book lying on the desk, spine along z"""
    f=lambda s:grid(lambda u,v:(x+s*u*w,y+.010+.016*math.sin(math.pi*min(1,u*1.15))**.8,z+(v-.5)*2*d),10,4);o=[(cat(f(1),f(-1)),None,Q['cream'],'flatc','page'),(BX(x-w-.008,x+w+.008,y,y+.008,z-d-.008,z+d+.008),None,Q[cov],'x','cover')]
    if turn is not None:
        a=math.pi*turn;o.append((grid(lambda u,v:(x+math.cos(a+.5*math.sin(math.pi*turn)*u)*u*w*.97,y+.014+.02*math.sin(math.pi*u)*(1-abs(2*turn-1))+max(0,math.sin(a+.5*math.sin(math.pi*turn)*u))*u*w,z+(v-.5)*1.96*d),12,4),None,Q['cream'],'flatc','leafp'))
    return o
def desk(i=0,bk=True,cov='red'):
    o=[(rbox(-.29,.29,DT-.030,DT,DZ0,DZ1,.012,4),None,Q['birch'],'wood','desk'),(cat(*[cyl((a*.25,DT-.02,b),(a*.26,FY,b+(.01 if b>.3 else -.01)),.011,8) for a in(-1,1) for b in(DZ0+.03,DZ1-.03)],BX(-.25,.25,DT-.10,DT-.03,DZ0+.02,DZ1-.05)),None,Q['steel'],'gloss','dlegs')]
    if bk:o+=book(0 if i%3 else -.02,.33,cov=cov)
    o.append((cyl((.19,DT+.008,.27+.02*(i%3)),(.20+.02*(i%2),DT+.008,.42),.007,8),None,Q[('sky','grass','must')[i%3]],'x','pencil'));return o
def chair(c='red'):
    return [(cat(rbox(-.15,.15,-.045,-.015,-.16,.14,.012,3),rbox(-.15,.15,.10,.27,-.19,-.165,.010,3)),None,Q[c],'gloss','chair'),(cat(*[cyl((a*.13,-.03,b),(a*.15,FY,b*1.15),.010,8) for a in(-1,1) for b in(-.14,.11)],*[cyl((a*.12,-.03,-.17),(a*.12,.2,-.18),.010,8) for a in(-1,1)]),None,Q['steel'],'gloss','clegs')]
# who,skin,hair,top,trousers,bunch,tie
LK_=[('girl',0,0,'pink','slate',True,'pink'),('boy',1,1,'grass','navy',True,''),('boy',0,2,'sky','navy',True,''),('girl',1,1,'white','grape',True,'white'),('boy',2,1,'grape','slate',True,''),('girl',2,1,'aqua','navy',False,''),('boy',0,1,'white','navy',True,''),('girl',0,2,'navy','slate',True,'aqua'),('boy',1,2,'slate','navy',True,''),('girl',1,0,'grape','navy',False,'')]
def child(i,P=SITC,**f):
    w,s,h,top,tr,b,tie=LK_[i];return bod(P,top,tr,SKS[s])+headp(P,w,hair=HRS[h],skin=SKS[s],tie=Q[tie] if tie else TIE,bunch=b,**f)
def shot(parts,cam,w=300,h=520,i=0,f=None,line=(12,6,22),edge=.014,aon=14,aol=.22,det=None):
    import geo,khead
    d=render(parts,cam,w,h,aon=aon,aol=aol,edge=edge,line=line)
    global SKC,HRC
    a,b=khead.SKC,khead.HRC;khead.SKC=SKS[LK_[i][1]];khead.HRC=HRS[LK_[i][2]];S=khead.S_;khead.S_=S2*.60/.54
    try:d=paintk(d,**(f or {}))
    finally:khead.SKC,khead.HRC,khead.S_=a,b,S
    return d
def plaster(d,ph=0):
    """small round plaster on the upper arm (rest coordinates); returns its mask"""
    nm=np.array(d['names']+['']);A=d['A'];k=(nm[d['pid']]=='skin')&(A[...,0]>.17)&(np.abs(A[...,1]-.385)<max(.030,1.0/d['ppm']))&(A[...,2]>-.030)&(A[...,0]>.232);e=k&~((np.abs(A[...,1]-.385)<.022)&(A[...,2]>-.024)&(A[...,0]>.238)) if d['ppm']>100 else k&False;im=d['im'];im[k]=(224,248,255);im[e]=(90,190,235);d['pl']=k;return d
def pk(d,only=None):
    m=d['m'];ys,xs=np.nonzero(m);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;nm=np.array(d['names']+['']);kid=np.char.startswith(nm[d['pid']],'k_')|np.isin(nm[d['pid']],['skin','h_shirt','h_trou','h_boot']);return dict(im=d['im'][a:b,c:e],m=m[a:b,c:e],k=(kid&m)[a:b,c:e],pl=d.get('pl',np.zeros_like(m))[a:b,c:e],o=(c,a),wh=m.shape[::-1])
CY,CP=-9,40
def ccam(ppm,cen=(0,0,0)):return camera(CY,CP,ppm,cen)
