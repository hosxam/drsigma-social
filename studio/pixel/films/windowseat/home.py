"""two days later, at home: two calves from behind, rubbing it, a hand on the chest"""
import sys;sys.path[:0]=['/home/claude/px/vid/windowseat']
from cab import *
import cab
PLH=[((-1.7,1.7,2.0),2.7,.35),((1.7,1.0,1.2),1.6,.25),((-.6,1.4,-.4),1.2,.25),((9,9,9),.01,0.)]
def lith(d):
    e=d['e'];L=[np.minimum(p*g,1.3) for p,g in zip(d['PL'],(1.35,1.5,1.4,0))];a=pal_(d,.14+.68*d['v']+.18*np.minimum(L[0],1)+.08*L[1]);a=a*(np.array([.60,.56,.66])+q8(L[0])*np.array([.50,.44,.32])+q8(L[1])*np.array([.22,.30,.42])+q8(L[2])*np.array([.34,.24,.10]));a[e]=a[e]*.12+np.array([14,6,14]);a[~d['m']]=(60,40,40);nm=np.array(d['names']+['']);p=nm[d['pid']].astype(str)
    return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],sky=np.zeros_like(d['m']),legL=(p=='legs')&(d['X'][...,0]>0),A=d['A'].astype(np.float16))
_f=np.asarray(organ._load('skinf')[0][1].vertices,float);_ff=np.asarray(organ._load('skinf')[0][1].faces);_FM=trimesh.Trimesh(_f,_ff,process=True)
k_=_FM.triangles_center[:,1]<-.30;_LG=trimesh.Trimesh(_FM.vertices,_FM.faces[k_],process=False);_LG.remove_unreferenced_vertices()
FY=float(_LG.bounds[0,1])
def legs(k):
    v=np.asarray(_LG.vertices,float).copy();n=np.asarray(_LG.vertex_normals).copy();y=v[:,1];s=v[:,0]>0
    n[:,1]=0;a=.0300*np.exp(-((y+.55)/.115)**2)+.009*np.exp(-((y+.74)/.07)**2);b=.006*np.exp(-((y+.50)/.07)**2)*np.clip(-n[:,2],0,1)
    v+=n*(b+a*k*s)[:,None];return trimesh.Trimesh(v,_LG.faces,process=False)
def rolled(xc,zc,sd,y0=-.375,k=0.):
    th=np.linspace(0,2*np.pi,72,endpoint=False);R_=[]
    def ring(y,rx,rz,w=0.):f=w*np.sin(th*7+y*60);return np.stack([xc(y)+(rx+f)*np.sin(th),np.full(72,y)+.004*np.sin(th*2+1),zc(y)+(rz+f)*np.cos(th)],1)
    g=np.linspace(0,1,40);R_=[ring(lp(.02,y0+.03,q),lp(.118,.076,q),lp(.120,.080,q),.0035*q) for q in g];t=loft(R_);o=[]
    for j in range(3):
        yy=y0+.026-.021*j;o.append(loft([ring(yy+.0145*math.cos(a),.081+.0015*j+.0105*math.sin(a),.085+.0015*j+.0105*math.sin(a),.0015) for a in np.linspace(0,2*np.pi,18)]))
    return t,cat(*o)
def cal2(k,cam,aon,room=True,extra=()):
    L=legs(k);v=np.asarray(L.vertices);P=[V(K.SKW,L,'skin','legs')]
    for sd in(1,-1):
        q=v[(v[:,0]*sd>0)];c=lambda y,i,q=q:float((lambda a:(a.min()+a.max())/2)(q[np.abs(q[:,1]-min(y,-.33))<.012][:,i]));xs={}
        X=lambda y,sd=sd,c=c:xs.setdefault((sd,round(y,3)),c(y,0));Z=lambda y,sd=sd,c=c:xs.setdefault((sd,9,round(y,3)),c(y,2));t,r=rolled(X,Z,sd);P+=[V(K.NAV,t,'cloth','trou'),V(K.NAV[2:],r,'cloth','roll')]
    ys=np.linspace(.3,-.16,40);th=np.linspace(0,2*np.pi,96,endpoint=False);P.append(V(K.TUN,loft([np.stack([(lp(.21,.285,ss_(np.array(y),.3,-.02))+.008*np.sin(th*9+y*5))*np.sin(th),np.full(96,y),(lp(.17,.235,ss_(np.array(y),.3,-.02))+.008*np.sin(th*9+y*5))*np.cos(th)-.012],1) for y in ys]),'cloth','top'))
    if room:P+=house()
    return shotx(P+list(extra),cam,[],aon,pls=PLB,lt=lith)
PLB=[((1.4,1.2,-2.4),2.6,.35),((-1.6,.6,-1.4),1.7,.25),((.6,1.0,.9),1.2,.25),((9,9,9),.01,0.)]
def house():
    """seen from behind her: wall with a window seat of light, bed end, her suitcase"""
    P=[V(K.HWAL,BX(-3,3,FY,2.5,1.05,1.12),'wall','wall'),V(K.CREAM,cat(BX(-3,3,FY,FY+.10,1.02,1.05)),'x','rail')]
    P.append(V(K.WOOD[2:],cat(*[BX(-3,3,FY-.05,FY,z,z+.146) for z in np.arange(-5.0,1.05,.15)]),'wood3','plank'));P.append(V(K.WOOD[:4],BX(-3,3,FY-.08,FY-.01,-5.,1.1),'x','gap'))
    P.append(V(K.MINT,grid(lambda u,v:(.62*math.cos(6.2832*u)*v,FY+.010,-.02+.42*math.sin(6.2832*u)*v),90,20),'rug','rug'))
    # suitcase, plain
    x,z=.42,.62;P.append(V(K.HIJ,rbox(x-.17,x+.17,FY+.05,FY+.62,z-.12,z+.12,.035,5),'cloth','case'));P.append(V(K.HIJ[3:],cat(*[rbox(x+a-.008,x+a+.008,FY+.09,FY+.58,z-.128,z-.115,.004,2) for a in(-.12,-.06,0,.06,.12)]),'x','cs2'));P.append(V(K.STL,cat(cyl((x-.08,FY+.60,z),(x-.08,FY+.80,z),.008),cyl((x+.08,FY+.60,z),(x+.08,FY+.80,z),.008),cyl((x-.09,FY+.80,z),(x+.09,FY+.80,z),.014),*[ball((x+a,FY+.03,z+b),(.03,.03,.02)) for a in(-.13,.13) for b in(-.09,.09)]),'gloss','csh'))
    P.append(V(K.TUN,rbox(-1.5,-.28,FY+.18,FY+.46,.45,1.02,.06,5),'cloth','bed'));P.append(V(K.CREAM,rbox(-1.52,-.27,FY+.40,FY+.52,.43,1.02,.05,5),'cloth','sheet'));return P
CB_=camera(180,6,395,(.0,-.52,0.));CK2=camera(172,5,860,(.105,-.50,-.05))
# ---------------------------------------------------------------- sofa
def sofa():
    P=[V(K.WOOD[2:],cat(*[BX(-3,3,FLR-.05,FLR,z,z+.146) for z in np.arange(-1.4,3,.15)]),'wood3','plank'),V(K.HWAL,BX(-3,3,FLR,2.6,-1.12,-1.05),'wall','wall'),V(K.CREAM,BX(-3,3,FLR,FLR+.10,-1.05,-1.02),'x','rail')]
    P.append(V(K.MINT,cat(rbox(-.80,.80,-.42,-.115,-.42,.20,.07,5),rbox(-.84,.84,-.42,.42,-.58,-.36,.09,5),rbox(-.98,-.76,-.42,.12,-.55,.20,.08,5),rbox(.76,.98,-.42,.12,-.55,.20,.08,5)),'cloth','sofa'));P.append(V(K.WOOD,cat(*[cyl((x,-.42,z),(x,FLR,z),.025) for x in(-.85,.85) for z in(-.45,.12)]),'gloss','leg'))
    P.append(V(K.PLAID,(lambda m:trimesh.Trimesh((np.asarray(m.vertices)-[.50,.08,-.30])@rot(-14,0,12).T+[.50,.08,-.28],m.faces,process=False))(rbox(.30,.70,-.12,.28,-.36,-.24,.07,5)),'cloth','cush'))
    P.append(V(K.CREAM,cat(BX(-.72,-.20,.70,1.36,-1.05,-1.02)),'x','pfr'));P.append(V(K.VEIN[4:],BX(-.68,-.24,.74,1.32,-1.02,-1.015),'wall','pic'));P.append(V(K.PLAID,cyl((-.38,1.16,-1.02),(-.38,1.16,-1.008),.055,30),'x','sun'));P.append(V(K.MINT,cat(grid(lambda u,v:(lp(-.68,-.24,u),lp(.74,.90+.06*math.sin(u*5+1),v),-1.010),60,8)),'x','hill'))
    P.append(V(K.TUN,grid(lambda u,v:(.9*math.cos(6.2832*u)*v,FLR+.010,.55+.42*math.sin(6.2832*u)*v),90,20),'rug','rug'))
    return P
CS_=camera(-40,8,270,(.03,.10,.12));CS3=camera(-20,6,330,(.0,.40,0))
def rub(P,s):
    Q=dict(DEF,**P);f=poser(Q);a=f(np.array([[.155,-.50+.09*s,-.105]]),'h_trou');return ik(ik(P,a[0]+np.array([.045,0,-.01]),'L',(.1,-1,.3),(-.6,0,.6),key='rl'),lcl(Q,-.10,.215,.33),'R',(.35,-.15,1),(0,-1,.1),key='rr')
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao=4 if q else 10;PO=poses()
    S0=dict(PO['H'],root=(-.02,MTC+.095,-.08),rroot=(0,0,0))
    B0=dict(S0,waist=(52,0,-6),neck=(-6,0,0),hipL=(-92,0,-4),knL=(74,0,0))
    def chest(k):
        P=dict(S0,waist=(9+3*k,0,0),neck=(10-6*k,8,0));f=poser(dict(DEF,**P));h=f(np.array([[.02,.45,.15],[.02,.45,.25]]),'b_tee');return ik(P,h[0]+(h[1]-h[0])*.32,'R',(1,.18,.15),h[0]-h[1],key='ch')
    if 'legs' in A:
        L=[cal2(k,CB_,ao) for k in((1.,) if q else (0,.25,.5,.75,1.))];dump('legs',L);prev('legs',L[-1:],2)
        L=[cal2(1.,CK2,ao)];dump('legc',L);prev('legc',L,2)
    if 'sofa' in A:
        f=A_+'rub.pkl'
        if os.path.exists(f):R=pickle.load(open(f,'rb'))
        else:R=dict(r=[rub(B0,s) for s in(0,.5,1.)],c=[chest(k) for k in(0,.5,1.)]);pickle.dump(R,open(f,'wb'))
        r=R['r'][::2] if q else R['r'];c=R['c'][:1] if q else R['c'];o=dict(rub=[shotx(sofa()+seated(P),CS_,[('fskin',dict(o=.8,brow=-1.))],ao,pls=PLH,lt=lith) for P in r],chest=[shotx(sofa()+seated(P),CS3,[('fskin',dict(o=1.,brow=-1.,mouth=.25+.35*i/2))],ao,pls=PLH,lt=lith) for i,P in enumerate(c)]);dump('sofa',o);prev('sofa',o['rub'][::2]+o['chest'][:1],1.4)
