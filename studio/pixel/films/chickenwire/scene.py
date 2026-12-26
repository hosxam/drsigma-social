"""the block's stairwell (petrol tiles, concrete steps with yellow nosing, iron rail, one warm lamp), the clinic couch, the ward, and him in red"""
import sys;sys.path.insert(0,'/home/claude/px/vid/chickenwire')
from room import *
import room,math
from scipy.optimize import minimize
from geo_t import tube,spl_
HERE='/home/claude/px/vid/chickenwire/';FL=-.915;TR,RI=.29,.175;SX=.0;ZW=-.86;ZS=.10;AH=.085
Pq=dict(conc=hx('141826 20283a 303a50 444f66 5a657c 727d92 8c96a8 a8b0be c4cad4 dfe3e8 f6f8fa'),tile=hx('021418 05222a 0a343e 104854 185e6a 247682 388e98 58a8ae 84c2c4 b6dcda e4f4f0'),plas=hx('0c1026 151b3a 202850 2e3866 3e4a7c 526092 6a78a6 8894ba a8b2ce cad0e2 eceef6'),
 iron=hx('08080e 12141c 1e222c 2c323e 3e4652 545e6a 6e7884 8e96a0 aeb4bc d0d4d8 f0f2f4'),lamp=hx('8a4a10 b06818 d08a26 e8aa3c f6c65c fcdc84 fff0b4 fffade ffffff ffffff ffffff'),red=hx('26040c 440814 680e1e 8e1626 b2202c d03438 e65048 f27662 faa288 fdcdb6 fff0e4'),jean=hx('0a0e18 121a2a 1e293e 2c3a54 3e4f6c 546786 6e829e 8c9eb6 aebccc d0d9e2 f0f4f6'),
 shoe=hx('30343c 4a505a 686e78 888e96 a6abb2 c0c4ca d6d9dd e8eaec f6f6f8 ffffff ffffff'),vio=hx('140826 24123e 381e5a 4e2e78 684296 845ab2 a078ca bc9adc d6bcec ecdcf8 fbf6ff'),olive=hx('10160a 1c2612 2c3a1c 3e5028 546a38 6c844c 889e66 a6b888 c4d0ac e0e6d0 f8f8f0'),
 mint=hx('0c2a26 143e38 20544c 306c62 44867a 5ea094 7ebab0 a2d0c8 c4e4dc e2f4ee ffffff'),couch=hx('101a3a 1a2850 28396a 3a4e86 4e66a0 6680b8 829ccc a2b8de c2d2ec e0e9f6 ffffff'),blue=hx('061432 0a2050 10306e 18448e 225aac 3074c6 4890d8 6cace6 96c8f0 c4e2f8 ecf8ff'))
SKM=TAN;HR1=HAIR;HR2=hx('1a0c06 2a140a 3e2010 542e18 6c3e22 86522f a26a42 bc865c d4a680 e8c8a8 f8e8d4')
LAY={}
def add_(n,m,p,s='x'):O._C[n]=[(n,m)];LAY[n]=(n,'.',Pq[p] if isinstance(p,str) else p,s)
add_('w_floor',BX(-4,6,FL-.05,FL,ZW,4),'conc');add_('w_wall',BX(-6,8,FL-1,6.5,ZW-.05,ZW),'plas');add_('w_side',cat(*[BX(SX+k*TR+.01,SX+(k+1)*TR+.02,FL-.2,FL+(k+1)*RI-.03,ZW,ZS) for k in range(9)]),'conc')
add_('t_tread',cat(*[rbox(SX+k*TR-.018,SX+(k+1)*TR+.004,FL+(k+1)*RI-.04,FL+(k+1)*RI,ZW,ZS+.02,.010,2) for k in range(9)]),'conc');add_('t_ris',cat(*[BX(SX+k*TR,SX+k*TR+.02,FL+k*RI,FL+(k+1)*RI-.03,ZW,ZS) for k in range(9)]),'conc')
RH=.92;RZ=ZW+.10;rl_=lambda x:FL+RI+(x-SX)/TR*RI+RH-.0
add_('t_rail',cat(cyl((SX-.62,rl_(SX)-.06,RZ),(SX-.05,rl_(SX)-.02,RZ),.021),cyl((SX-.05,rl_(SX)-.02,RZ),(SX+8*TR,rl_(SX+8*TR),RZ),.021),*[cyl((x,(rl_(x) if x>0 else rl_(0)-.04)-.0,RZ),(x,(rl_(x) if x>0 else rl_(0)-.04)-.09,ZW),.010) for x in(-.45,.35,1.15,1.9)]),'iron','cartilage')
LMP=np.array([.50,FL+2.02,ZW+.10]);_s=trimesh.creation.icosphere(3);add_('w_lamp',trimesh.Trimesh(_s.vertices*np.array([.15,.10,.09])+LMP,_s.faces,process=False),'lamp','cartilage')
add_('w_cage',cat(rbox(LMP[0]-.19,LMP[0]+.19,LMP[1]-.13,LMP[1]+.13,ZW,ZW+.05,.02,2),*[cyl((LMP[0]+a,LMP[1]-.115,ZW+.17),(LMP[0]+a,LMP[1]+.115,ZW+.17),.007) for a in(-.09,0,.09)],cyl((LMP[0]-.16,LMP[1],ZW+.18),(LMP[0]+.16,LMP[1],ZW+.18),.007)),'iron','cartilage')
STW=['w_floor','w_wall','w_side','t_tread','t_ris','t_rail','w_lamp','w_cage']
# clothes : red hooded top with long sleeves, dark jeans, white trainers
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.555)&~isarm(c)|(c[:,1]>.67),0.))];O._C['h_hand']=[('h_hand',shell(lambda c:isarm(c)&(c[:,1]<.20),0.))]
add_('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.115))|(tors(c)&(c[:,1]>-.005)&(c[:,1]<.640-.045*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.05))),.021,8),'red','bone')
add_('h_coll',shell(lambda c:tors(c)&(c[:,1]>.585)&(c[:,1]<.660)&~((c[:,2]>.02)&(np.abs(c[:,0])<.012+(.66-c[:,1])*.35)),.030,5),'red','bone')
add_('h_under',shell(lambda c:(isarm(c)&(c[:,1]>.13))|(tors(c)&(c[:,1]>.03)&(c[:,1]<.605)),.004),'red','bone')
add_('h_sole',shell(lambda c:(c[:,1]<-.872),.020,3),'shoe','x')
add_('h_lace',shell(lambda c:(c[:,1]<-.80)&(c[:,1]>-.872)&(c[:,2]>.045)&(np.abs(np.abs(c[:,0])-.17)<.022)&(np.sin(c[:,2]*260)>0),.018),'shoe','x')
add_('h_shsit',shell(lambda c:(isarm(c)&(c[:,1]>.115))|(tors(c)&(c[:,1]>.075)&(c[:,1]<.640-.045*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.05))),.021,8),'red','bone')
def him(shirt='red',hair=None,skin=None,tr='jean',boot='blue',top='h_shirt'):h=HR1 if hair is None else hair;return [('h_under','.',Pq[shirt],'bone'),('h_skinc','.',SKM if skin is None else skin,'skin'),('h_hand','.',SKM if skin is None else skin,'skin'),('h_hair','.',h,'skin'),('h_brow','.',h,'x'),('h_trou','.',Pq[tr],'bone'),('h_boot','.',Pq[boot],'bone'),LAY['h_sole'],LAY['h_lace'],(top,'.',Pq[shirt],'bone'),('h_coll','.',Pq[shirt],'bone')]
# nerves : cord, one trunk to each leg and arm
def nmesh(r=.0095,front=0.):
    M=[tube(spl_([(0,.66,-.045+front),(0,.45,-.06+front),(0,.25,-.05+front),(0,.12,-.045+front)],80),r*1.25,r*1.0,8)]
    for s in(1,-1):
        M.append(tube(spl_([(s*.008,.16,-.045),(s*.05,.07,-.055),(s*.095,-.02,-.06),(s*.11,-.18,-.04),(s*.13,-.36,-.035),(s*.143,-.48,-.035),(s*.155,-.66,-.03),(s*.168,-.80,-.02),(s*.172,-.862,.02),(s*.18,-.885,.09)],160),r,r*.5,8));M.append(tube(spl_([(s*.118,-.24,-.035),(s*.125,-.36,.0),(s*.135,-.5,.02),(s*.15,-.70,.015),(s*.165,-.83,.03)],90),r*.6,r*.4,8))
        for k in(-1,1):M.append(tube(spl_([(s*.172,-.862,.02),(s*(.178+.015*k),-.88,.07),(s*(.182+.028*k),-.892,.12)],30),r*.5,r*.35,6))
        M.append(tube(spl_([(0,.60,-.045),(s*.07,.60,-.035),(s*.15,.565,-.03),(s*.21,.47,-.03),(s*.262,.375,-.03),(s*.297,.30,-.02),(s*.335,.17,.0),(s*.362,.06,.02),(s*.375,-.02,.03)],140),r*.9,r*.5,8))
    return cat(*M)
O._C['n_all']=[('n_all',nmesh())]
def leg(dz,dy):
    d=min(math.hypot(dz,dy),.826);k=math.pi-math.acos(max(-1,min(1,(2*.4165**2-d*d)/(2*.4165**2))));a=math.atan2(dz,-dy);h=-(a+k/2);return np.degrees([h,k,-(h+k)])
def legs(P,rooty,L,R,flatL=0,flatR=0):
    for s,(dz,y),f in(('L',L,flatL),('R',R,flatR)):h,k,a=leg(dz,y-rooty);P['hip'+s]=(h,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(a+f,0,0)
    return P
v_=np.asarray(O._C['h_hand'][0][1].vertices)
def hand(s):k=isarm(v_)&(v_[:,0]*s>0)&(v_[:,1]<.09);q=v_[k];c=q.mean(0);tip=q[np.argsort(q[:,1])[:20]].mean(0);return c,(tip-c)/np.linalg.norm(tip-c)
def solve(s,base,tgt,nrm,fin,x0,wf=.15,wn=.4,lim=(35,45,-5,70),n=3):
    """palm centre to tgt, palm normal nrm, fingers fin (world)"""
    c,f=hand(s);sd='L' if s>0 else 'R';n0=np.array([0,0,1.]);Q=np.array([c+n0*.03,c+n0*.06,c+f*.08+n0*.03]);nrm=np.array(nrm,float);nrm/=np.linalg.norm(nrm);fin=np.array(fin,float);fin/=np.linalg.norm(fin);tgt=np.array(tgt,float)
    def e(a):
        P=dict(base);P['sh'+sd]=a[:3];P['el'+sd]=a[3:6];P['tw'+sd]=a[6];o=poser(P)(Q,'h_skinc');n=(o[1]-o[0])/.03;u=(o[2]-o[0])/.08;return 60*((o[0]-tgt)**2).sum()+wn*((n-nrm)**2).sum()+wf*((u-fin)**2).sum()+3e-5*(max(0,abs(a[1])-lim[0])**2+max(0,abs(a[4])-lim[1])**2+max(0,a[3]-lim[2])**2+max(0,abs(a[5])-lim[3])**2+max(0,abs(a[6]-60)-110)**2)+1e-6*((np.array(a)-x0)**2).sum()
    best=None
    for d in range(n):
        r=np.random.default_rng(d);m=minimize(e,np.array(x0)+r.normal(0,12,7)*(d>0),method='Powell',options=dict(maxiter=3000,xtol=1e-3,ftol=1e-7));best=m if best is None or m.fun<best.fun else best
    a=best.x;P=dict(base);P['sh'+sd]=a[:3];P['el'+sd]=a[3:6];P['tw'+sd]=a[6];o=poser(P)(Q,'h_skinc');print('solve',sd,round(best.fun,3),(o[0]-tgt).round(3),a.round(1).tolist(),flush=True);return {'sh'+sd:np.array(a[:3]),'el'+sd:np.array(a[3:6]),'tw'+sd:float(a[6])}
SWL=dict(shL=(4,0,-10),elL=(-22,0,0),twL=85.);SWR=dict(shR=(4,0,10),elR=(-24,0,0),twR=85.)
PX,PZ=SX-.33,-.42
def stand(h=0.,fx=0.,dip=0.,lean=6.,arm=None,hang=0.):
    """near (right) foot at height h and forward fx; dip lowers the hips"""
    y=FL+AH+.812-dip;P=dict(rroot=(0,90,0),root=(PX,y,PZ),waist=(lean,0,0),neck=(4-lean*.3,0,0));legs(P,y,(.02,FL+AH),(-.02+fx,FL+AH+h),flatR=hang);P.update(SWL);P.update(SWR)
    if arm is not None:P.update(arm)
    return P
CHK=dict(yaw=-24,pitch=9,ext=1.36,cen=(-.215,FL+.565,-.42),w=300,h=520)
CWD=dict(yaw=-24,pitch=9,ext=3.0,cen=(-.03,FL+1.04,-.42),w=300,h=520)
def paints(d):
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];N_=nm[d['pid']];h,w=x.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=im.astype(float)@np.array([.3,.59,.11])/255
    rep=lambda k,pal,v:im.__setitem__(k,pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+bb*.7),0,len(pal)-1).astype(int)][k])
    k=N_=='w_wall';ln=y-(FL+np.maximum(0,(x-SX)/TR*RI)+1.16);lo=k&(ln<0);ty=((ln)/.105);row=np.floor(ty);tx=x/.21+.5*(row%2);e=(np.abs(ty-np.round(ty))<.055)|(np.abs(tx-np.round(tx))<.028);var=vn(np.stack([np.floor(tx),row,0*x],-1),1.7,3);rep(lo,Pq['tile'],np.clip(.42+.09*var+.12*((ty%1)>.75)-.26*e,0,1));q=k&(ln>=0)&(ln<.045);rep(q,Pq['lamp'],.16+.10*(ln>.03));q=k&(ln>=.045);n=vn(X*np.array([1,1,0]),16,5);n2=vn(X*np.array([1,1,0]),90,8);rep(q,Pq['plas'],.40+.035*n+.02*n2)
    k=np.isin(N_,['w_floor','w_side','t_tread','t_ris']);n=vn(X,150,5);im[k]=np.clip(im[k]*(1+.06*n[k])[:,None],0,255).astype(np.uint8);k=(N_=='t_tread')&(((x-SX+.018)%TR)<.055);im[k]=np.clip(np.array([250,196,46])*(g[k]*1.35+.12)[:,None],0,255).astype(np.uint8);k=(N_=='w_floor');q=k&((np.abs((x/.33)-np.round(x/.33))<.02)|(np.abs((z/.33)-np.round(z/.33))<.02));im[q]=(im[q]*.6).astype(np.uint8)
    return d
def lightw(d,amb=(.50,.56,.86),key=(1.02,.74,.34),lp=None,r=1.15):
    X=d['P'].astype(float);lp=LMP+np.array([0,-.1,.35]) if lp is None else np.array(lp);dd=np.linalg.norm(X-lp,axis=-1);k=(1/(1+(dd/r)**2))[...,None]*1.25;nm=np.array(d['names']+['']);F=d['im']*(np.array(amb)+k*np.array(key));hm=np.char.startswith(nm[d['pid']].astype(str),'h_');F[hm]*=1.16;q=nm[d['pid']]=='w_lamp';F[q]=d['im'][q];d['im']=np.clip(F,0,255).astype(np.uint8);return d
def snap_(P,cm,layers,who=None,aon=12,fx=(),k=0.,**f):
    who=him() if who is None else who;d=sprite([LAY[n] if isinstance(n,str) else n for n in layers]+who,deform=chest(P,k),aol=.12,aon=aon,**cm);paint(d,P,beard=f.pop('beard',True),**f);return d
def out(d,P):
    g=poser(P);pt=lambda q,n='h_shirt':[float(np.ravel(a)[0]) for a in d['pix'](g(np.array([q],float),n)[0])];o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],pts=dict(belly=pt((0,.17,.09)),knee=pt((-.14,-.415,.05)),shin=pt((-.155,-.62,.0)),foot=pt((-.17,-.87,.09)),head=pt((0,.80,0),'h_skinc'),mouth=pt((0,.7355,.10),'h_skinc'),kneeL=pt((.14,-.415,.05)),chest=pt((0,.42,.11))));return o
def inside(P,cm):
    """bowel and nerves of the same posed man, as separate layers in the same camera"""
    kw=dict(aol=.05,aon=14,deform=poser(P),**cm);a=sprite([('sbowel','.','gut','tube'),('colon','.','colon','haustra')],**kw);b=sprite([('n_all','.','nerve','x')],**kw);return dict(b=(a['im'],a['m']),n=(b['im'],b['m'],b['P'][...,1].astype(np.float32)))

# ------------------------------------------------ the clinic : him on the edge of a couch, knees hanging
CTY=-.36
add_('c_wall',BX(-4,4,FL-1,4,-1.0,-.95),'mint');add_('c_floor',BX(-4,4,FL-.55,FL-.5,-1.0,3),'conc');add_('c_couch',rbox(-1.2,.27,CTY-.13,CTY,-.75,.10,.04,4),'couch','cartilage');add_('c_leg',cat(BX(-1.2,.22,CTY-.20,CTY-.13,-.70,.05),*[cyl((x,CTY-.2,z),(x,FL-.5,z),.022) for x in(-.9,.12) for z in(-.62,-.02)]),'shoe','cartilage')
add_('c_rail',cat(BX(-4,4,CTY+.30,CTY+.36,-.95,-.925)),'shoe')
def sit(kn=86,x=0.,lean=0.,nod=0.):
    from arms import LAPL,LAPR
    P=dict(rroot=(0,90,0),root=(-.14,CTY+.085,-.32),hipL=(-88,0,-3),hipR=(-88,0,3),knL=(84,0,0),knR=(kn,0,0),anL=(14,0,0),anR=(14,0,0),waist=(6+lean,0,0),neck=(8+nod,0,0));P.update(LAPL);P.update(LAPR);return P
CKN=dict(yaw=-16,pitch=8,ext=1.85,cen=(.0,-.02,-.3),w=300,h=520)
CLN=['c_wall','c_floor','c_couch','c_leg','c_rail']
def paintc(d,wall='mint',tone=(1,1,1)):
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];N_=nm[d['pid']];h,w=x.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    k=N_=='c_wall';up=y>CTY+.33;v=.52+.02*vn(X*np.array([1,1,0]),60,4)+.10*np.clip((y-.3)/1.,-1,1)-.10*(~up)-.05*(((x/.12)%1)<.06)*(~up);p=Pq[wall];im[k]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+bb*.7),0,len(p)-1).astype(int)][k];return d
# ------------------------------------------------ blowing into the tube
BP0=dict(rroot=(0,48,0),root=(0,0,0),shL=(4,0,-12),elL=(-20,0,0),twL=60.)
CBL=dict(yaw=0,pitch=3,ext=1.02,cen=(.035,.725,.05),w=300,h=520)
def blowP(k):
    """k 0 full chest .. 1 empty"""
    P=dict(BP0,waist=(-5+15*k,0,0),neck=(-6+10*k,0,0));g=poser(P);a,b=g(np.array([[0,.7355,.108],[0,.7335,.208]]),'h_skinc');u=(b-a)/np.linalg.norm(b-a);return P,a,u
def tubeset(a,u):
    e=a+u*.17;M=cyl(tuple(a-u*.004),tuple(a+u*.13),.0155);M2=cyl(tuple(a+u*.125),tuple(a+u*.19),.021);h=[e+u*.02,e+u*.06+[0,-.004,0],e+u*.10+[.02,-.03,0],e+u*.12+[.05,-.12,0],e+u*.12+[.07,-.26,0],e+u*.12+[.08,-.5,0],e+u*.12+[.08,-.9,0]];C=spl_(h,150,3.);r=.0165;H=tube(C,r,r,12);n=np.arange(len(C)).repeat(12);v=np.asarray(H.vertices);v=C[n]+(v-C[n])*(1+.16*np.sign(np.sin(n*1.6)))[:,None];return M,M2,trimesh.Trimesh(v,H.faces,process=False)
