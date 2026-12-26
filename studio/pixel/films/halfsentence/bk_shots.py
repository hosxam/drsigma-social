import sys;sys.path.insert(0,'/home/claude/px/vid/halfsentence')
from ward import *
import time
t0=time.time();q='q' in sys.argv;AO=4 if q else 12
def lg_(*a):print(*a,round(time.time()-t0),flush=True)
cl_,cc=clipm(LY)
D1=dict(root=(.68,-.01,-.42),rroot=(0,-50,0),waist=(7,0,0),neck=(12,4,0),shL=(-18,0,-10),shR=(-18,0,10),elL=(-70,0,0),elR=(-70,0,0),twL=-60.,twR=60.)
def b_wide():
    o=[]
    for i in range(1 if q else 3):
        D=dict(D1,neck=(12+1.5*i,4,0),elR=(-70-4*i,0,0));f,d=shoot(P+him(LY,i/2)+cl_+doc(D)[0],CM['wide'],[(.75,0.),(.75,.8),(.5,0.)],AO,df=dict(o=1.,g=-.003));o.append(f);lg_('wide',i)
    return dict(F=o,clip=proj(CM['wide'],cc[None])[0,:2],mq=proj(CM['wide'],MQ)[:,:2],mouth=proj(CM['wide'],poser(LY)(np.array([[0,.735,.10]]),'h_hair'))[0,:2],e=None)
def b_mid():
    o=[]
    for i in range(1 if q else 3):f,d=shoot(P+him(LY,i/2)+cl_,CM['mid'],[(.75,0.),(.75,.8),(.45,0.)],AO);o.append(f);lg_('mid',i)
    return dict(F=o,clip=proj(CM['mid'],cc[None])[0,:2],mouth=proj(CM['mid'],poser(LY)(np.array([[0,.735,.10]]),'h_hair'))[0,:2])
# ---------------- blowing: seen from his left, close
def blowpose(k):
    """k 0 full breath .. 1 empty"""
    B=dict(B0,waist=(BK+10+12*k,0,0),neck=(24+8*k,0,0));f=poser(B);m0,m1=f(np.array([[0,.7365,.098],[0,.7365,.30]]),'h_hair');u=(m1-m0)/np.linalg.norm(m1-m0);return B,m0,u
def b_blow():
    o=[];B,m0,u=blowpose(0.);H0=solve(B,1,m0+u*.10+np.array([.030,-.055,.0]),(-.25,.75,.60),[-40,-10,-110,0,0],TW=-20,wf=.03);cm=camera(64,4,560,(.0,.60,-.50));cm=None
    for i in range(1 if q else 7):
        k=i/6;B,m0,u=blowpose(k);Z=dict(H0,waist=B['waist'],neck=B['neck']);x=np.array([1.,0,0]);v=np.cross(u,x)
        T_=[(cat(cyl(m0-u*.012,m0+u*.075,.0135,28)),None,K['linen'],'gloss','tb1'),(cat(cyl(m0+u*.07,m0+u*.20,.030,32),cyl(m0+u*.195,m0+u*.21,.034,32)),None,K['teal'],'gloss','tb2'),(cyl(m0+u*.12,m0+u*.135,.0315,32),None,K['linen'],'x','tb3')]
        if cm is None:cm=camera(-62,4,640,(m0+u*.05)+np.array([0,-.01,-.03]))
        RM=[p for p in P if p[4] not in('curt','crail','rail','mon','mscr','cab','cabl','lampf','shade','cup')];RM+=[(BX(-1.75,-1.70,.16,3,-4,3),None,K['ochre'],'wall','wall'),(BX(-1.75,-1.70,FL,.16,-4,3),None,K['teal'],'wall','dado')];f,d=shoot(RM+him(Z,1-k)+T_,cm,[(.7,.0)],AO);o.append(f[0]);lg_('blow',i)
    return dict(F=o,tip=proj(cm,(m0+u*.22)[None])[0,:2])
# ---------------- the corridor to intensive care
def b_icu():
    o=[];sg=None;W0=-2.7;DW,DH=.84,1.22;cam=camera(0,11,142,(0,.55,-1.2))
    for i in range(2 if q else 12):
        s=i/11 if not q else i*.7;a=8+82*ss_(np.array(s),.05,.55);R=[]
        def A2(m,p,st,n):R.append((m,None,K[p],st,n))
        A2(cat(BX(-3,-DW,.10,3.2,W0-.06,W0),BX(DW,3,.10,3.2,W0-.06,W0),BX(-DW,DW,DH,3.2,W0-.06,W0)),'ochre','wall','wall');A2(cat(BX(-3,-DW,FL,.10,W0-.06,W0),BX(DW,3,FL,.10,W0-.06,W0)),'teal','wall','dado');A2(BX(-3,3,.10,.16,W0,W0+.03) if 0 else cat(BX(-3,-DW-.05,.10,.16,W0,W0+.03),BX(DW+.05,3,.10,.16,W0,W0+.03)),'linen','x','strip')
        A2(grid(lambda u,v:(lp(-3,3,u),FL,lp(W0-2.2,1.6,v)),60,80),'cob','floor','floor');A2(BX(-3,3,FL,3,W0-2.2,W0-2.18),'sky','wall','far');A2(cat(rbox(-.62,-.22,.50,.80,W0-2.18,W0-2.1,.02,2),rbox(.22,.62,.50,.80,W0-2.18,W0-2.1,.02,2)),'black','gloss','fm')
        A2(cat(BX(-DW-.05,-DW,FL,DH+.05,W0-.06,W0+.04),BX(DW,DW+.05,FL,DH+.05,W0-.06,W0+.04),BX(-DW-.05,DW+.05,DH,DH+.06,W0-.06,W0+.04)),'steel','gloss','frm');A2(rbox(-.80,.80,DH+.14,DH+.42,W0,W0+.05,.015,2),'indig','x','sign')
        for sd in(-1,1):
            R0=rot(0,a*(1 if sd<0 else -1),0);h=np.array([sd*DW,0,W0]);g=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-h)@R0.T+h,m.faces,process=False);x0,x1=(-DW+.01,-.005) if sd<0 else (.005,DW-.01);wx=(-.42,-.14) if sd<0 else (.14,.42)
            A2(g(cat(BX(x0,wx[0],FL+.02,DH,W0-.03,W0+.02),BX(wx[1],x1,FL+.02,DH,W0-.03,W0+.02),BX(wx[0],wx[1],FL+.02,.25,W0-.03,W0+.02),BX(wx[0],wx[1],.95,DH,W0-.03,W0+.02))),'mag','x','leaf');A2(g(BX(wx[0],wx[1],.25,.95,W0-.01,W0)),'sky','gloss','win');A2(g(BX(x0+.04,x1-.04,FL+.05,FL+.30,W0+.02,W0+.028)),'steel','gloss','kick')
        dz=-2.35*s+.05;b=[p for p in P if p[4] in('matt','sheet','pill','frame','wheel','blk','hem','rail')]+him(LY,.5);RY_=rot(0,180,0);mv=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@RY_.T+np.array([0,0,dz-.35]),m.faces,process=False);b=[(mv(p[0]),)+p[1:] for p in b]
        ph=s*2.2;D=dict(root=(0.02,-.01,dz+1.02),rroot=(0,180,0),waist=(9,0,0),neck=(4,0,0),shL=(-34,0,-6),shR=(-34,0,6),elL=(-32,0,0),elR=(-32,0,0));f,d=shoot(R+b+doc(D,ph,.8)[0],cam,[(.8,0.)],AO);o.append(f[0]);lg_('icu',i)
    return dict(F=o,sign=proj(cam,np.array([(-.78,DH+.41,W0+.052),(.78,DH+.41,W0+.052),(.78,DH+.15,W0+.052),(-.78,DH+.15,W0+.052)]))[:,:2])
R_={}
for n in sys.argv[1:]:
    if n=='q':continue
    r=globals()['b_'+n]();R_[n]=r;q or save(n,r)
F=[]
for n,r in R_.items():
    for f in(r['F'][0],r['F'][-1]):F.append(f if isinstance(f,np.ndarray) else f[1])
shw('sh.png',*F,k=1.4) if 0 else cv2.imwrite(TT_+'sh.png',cv2.resize(np.concatenate(F,1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
