"""labour room by the sea, morning: butter wall, one wide window over the bay, white bed, coral blanket; her (violet scarf, white-blue gown), always covered"""
import sys;sys.path.insert(0,'/home/claude/px/vid/luckyslice')
import ward as WM;from ward import *
import time;t0=time.time();HERE='/home/claude/px/vid/luckyslice/'
from trimesh.ray.ray_pyembree import RayMeshIntersector as RMI
SKW=hx('34150f 5a2a1e 7e402c a25c40 be7a54 d6966c e8b086 f4c8a2 fcdebe fff0dc ffffff')
E_=dict(vio=hx('12062a 200c40 32165c 46247a 5c3698 744eb2 8e6cc8 aa8edA c6b2e8 e0d4f4 f8f2ff'.lower()),gown=hx('2a3c5a 44597a 627a9c 8299b8 a2b6ce bccde0 d2dfec e4ecf4 f2f6fa ffffff ffffff'),
 but=hx('a88858 b89a66 c8ac74 d6bc82 e0ca90 dac084 ead49a f4e4b2 faeec8 fff6de ffffff'),wht=hx('3c4458 5a6478 7a8496 98a2b0 b2bac6 c8ced8 dce0e6 eceef2 f8f8f8 ffffff ffffff'),
 cor=hx('3a0a14 5c1420 82202a a83238 c8484a e0625c f08072 f8a08c fcc0aa ffdece fff4ec'),sea=hx('04222e 083644 0e4c5c 166474 227e8c 369aa2 54b4b4 7ccac4 a8dcd4 d0ece6 f2fbf8'),
 wood=hx('2a1410 44241a 643826 845036 a26a48 bc865e d2a27a e4bc98 f0d4b8 faeada fffaf2'),dark=hx('060814 0c1020 141a2e 1e263e 2a3450 384464 4a587a 607092 7c8cac a0aec8 ccd6e6'),steel=Q['steel'],
 ink=hx('1c0a10 2c1016 40181e 582428 723436 8e4a48 aa6660 c48880 dcaea4 eed2c8 fff2ec'))
WX=1.02;WZ0,WZ1,WY0,WY1=-1.18,1.20,.50,1.62
RAW['m_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.010+.008*(1-ss_(v[:,1],.12,.25))-.004*ss_(v[:,1],.50,.58),10)
RAW['b_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.006+.016*np.clip((.40-v[:,1])/.3,0,1),12)
AMP=.19
def bump(v,A=None):
    A=AMP if A is None else A;v=np.asarray(v,float).copy();k=np.clip((v[:,2]+.04)/.05,0,1);w=np.exp(-((v[:,0]/.140)**2+((v[:,1]-.175)/.140)**2))*k;v[:,2]+=A*w;return v
def room(end=False):
    X=WX;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1)
    P=[(BX(-6,X,FL_-.05,FL_,-3,3),None,E_['wood'],'wood2','floor')]
    P.append((cat(wx(0,.08,FL_,WY0,-3,3),wx(0,.08,WY1,3.2,-3,3),wx(0,.08,WY0,WY1,-3,WZ0),wx(0,.08,WY0,WY1,WZ1,3)),None,E_['but'],'wall','wall'))
    P.append((cat(wx(-.02,0,FL_,.10,-3,3)),None,E_['sea'],'x','dado'));P.append((cat(wx(-.035,0,.10,.14,-3,3)),None,E_['wht'],'x','rail'))
    fr=[wx(-.03,.09,WY0-.05,WY0,WZ0-.05,WZ1+.05),wx(-.03,.09,WY1,WY1+.05,WZ0-.05,WZ1+.05),wx(-.03,.09,WY0,WY1,WZ0-.05,WZ0),wx(-.03,.09,WY0,WY1,WZ1,WZ1+.05),wx(-.11,.0,WY0-.08,WY0-.045,WZ0-.1,WZ1+.1)]+[wx(.02,.06,WY0,WY1,z-.018,z+.018) for z in(-.39,.41)]
    P.append((cat(*fr),None,E_['wht'],'x','win'))
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.10+.030*np.sin(u*n)+.010*np.sin(u*n*.37+v*2),lp(.30,1.82,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),90,20)
    P.append((cat(cur(-1.62,-1.12,34),cur(1.14,1.62,34)),None,E_['wht'],'cloth','cur'));P.append((cyl((X-.10,1.84,-1.8),(X-.10,1.84,1.8),.016),None,E_['wood'],'gloss','rod'));return P
def bedset(ba,pole=True):
    WM.BA=ba;W=W_-.02;m=rbox(-W,W,MT-.13,MT,-1.04,1.06,.04,5);m=trimesh.Trimesh(back(m.vertices),m.faces,process=False);P=[(m,None,E_['wht'],'x','matt')]
    P.append((cat(rbox(-W-.02,W+.02,MT-.22,MT-.15,-1.0,1.08,.012,2),rbox(-W-.03,W+.03,MT-.24,MT+.22,1.10,1.15,.03,3),rbox(-W-.03,W+.03,MT-.24,MT+.50,-1.13,-1.08,.03,3)),None,E_['wood'],'wood3','frame'))
    P.append((cat(*[cyl((sx*.32,MT-.2,sz*.88),(sx*.32,FL_+.09,sz*.88),.024) for sx in(-1,1) for sz in(-1,1)],cyl((-.32,FL_+.2,-.88),(-.32,FL_+.2,.88),.014)),None,E_['wht'],'gloss','leg'));P.append((cat(*[ball((sx*.32,FL_+.055,sz*.88),(.026,.055,.055)) for sx in(-1,1) for sz in(-1,1)]),None,E_['dark'],'gloss','wheel'))
    def pill(u,v):x=lp(-.36,.36,u);z=lp(-1.02,-.56,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.10*max(0,e)**.6-.050*np.exp(-((x/.13)**2+((z+.78)/.13)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices),p.faces,process=False),None,E_['sea'],'x','pill'));return P
def pole(x=.62,z=-1.0,bag=True):
    P=[(cat(cyl((x,FL_,z),(x,1.72,z),.012),cyl((x,1.72,z-.10),(x,1.72,z+.10),.010)),None,E_['steel'],'gloss','pole')]
    return P+[(rbox(x-.02,x+.02,1.34,1.66,z+.02,z+.20,.018,3),None,E_['sea'],'gloss','ivb')]
def cart(x=.55,z=.86):
    """heart monitor on a stand by the foot of the bed; the screen looks at us"""
    P=[(cat(cyl((x,FL_,z),(x,.18,z),.022),rbox(x-.16,x+.16,FL_+.03,FL_+.07,z-.18,z+.18,.012,2)),None,E_['wht'],'gloss','cst'),(rbox(x-.10,x+.10,.18,.62,z-.27,z+.27,.035,4),None,E_['wht'],'gloss','cbody'),(BX(x-.112,x-.10,.27,.57,z-.22,z+.22),None,E_['dark'],'x','lcd')]
    return P+[(cat(*[cyl((x-.115,.225,z+a),(x-.09,.225,z+a),.014,14) for a in(-.16,-.10)]),None,E_['cor'],'gloss','btn')]
SCR=[(.55-.112,.57,.64),(.55-.112,.57,1.08),(.55-.112,.27,1.08),(.55-.112,.27,.64)]
def lady(P):
    P=dict(dict(sc=.97,sx=.86,twL=0.,twR=0.),**P);R=[pose('f_skin',P,SKW,'skin','fskin'),pose('f_hijab',P,E_['vio'],'cloth','hijab'),armcut('h_skinc',P,SKW,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,E_['gown'],'cloth',lambda c:c[:,1]>-9),bibm(P,E_['vio'],'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(bump(v),'b_tee'),m.faces,process=False),v,E_['gown'],'cloth','top'));R.append(pose('h_trou',P,E_['gown'],'cloth','trou'));return R
def blanket(P,z0=-.20,seed=0.,br=0.,pal='cor',arms=False,skew=0.,smooth=2.):
    """coral blanket thrown over whatever lies there: rays from above find the surface, a sheet settles on it"""
    from scipy.ndimage import maximum_filter
    L=[q[0] for q in lady(P) if q[4] in('top','trou')+(('m_slv','h_skinc') if arms else ())];m=trimesh.util.concatenate(L);I=RMI(m);xs=np.arange(-.65,.65,.01);zs=np.arange(-1.15,1.2,.01);XX,ZZ=np.meshgrid(xs,zs);o=np.stack([XX.ravel(),np.full(XX.size,3.),ZZ.ravel()],1);loc,ir,_=I.intersects_location(o,np.tile([0,-1.,0],(len(o),1)),multiple_hits=False)
    HM=np.zeros(XX.size);HM[ir]=np.maximum(loc[:,1]-MT,0);HM=HM.reshape(XX.shape);HM=maximum_filter(HM,5);A=HM.copy()
    for _ in range(24):A=np.maximum(gaussian_filter(A,smooth),HM)
    D=gaussian_filter(A,1.5)+.010;W=W_
    def f(u,v):
        x=lp(-W-.12,W+.12,u);zz=z0+.03*np.sin(u*9+seed)+skew*x;z=lp(zz,1.09,v);i=(z+1.15)*100;j=(np.clip(x,-.6,.6)+.65)*100;i0=int(np.clip(i,0,len(zs)-2));j0=int(np.clip(j,0,len(xs)-2));a=np.clip(i-i0,0,1);b=np.clip(j-j0,0,1);h=(D[i0,j0]*(1-a)+D[i0+1,j0]*a)*(1-b)+(D[i0,j0+1]*(1-a)+D[i0+1,j0+1]*a)*b
        h=h*min(1,max(0,(1.05-z)/.06))+.022+br*.012*np.exp(-((z-.02)/.18)**2)*(abs(x)<.3);w=.006*np.sin(x*20+z*9+2.2*np.sin(z*5+x*3)+seed)+.005*np.sin(z*26+x*13+1.5*np.sin(x*9)+seed*2)
        ov=max(0,abs(x)-W+.015);h=h+w-3.4*ov-1.2*max(0,z-1.0);r=.030*np.exp(-(v/.03)**2);return (np.sign(x)*min(abs(x),W+.075+.014*np.sin(z*24)),MT+max(h+r,-.46),z)
    n=150;m=grid(f,n,n);F_=np.asarray(m.faces);vj=(F_%n).max(1);hem=vj<8;st=((vj>14)&(vj<18))|((vj>22)&(vj<25))
    return [(trimesh.Trimesh(m.vertices,F_[~hem&~st],process=False),None,E_[pal],'cloth','blk'),(trimesh.Trimesh(m.vertices,F_[hem|st],process=False),None,E_['wht'],'cloth','hem')]
PRE=dict(root=(0,.040,-.10),rroot=(-82,0,0),hipL=(-6,0,-3),hipR=(-6,0,3),waist=(36,0,0),neck=(8,-52,6),shL=(-4,0,-14),shR=(-4,0,14),elL=(-26,0,0),elR=(-26,0,0),sc=.97,sx=.86,twL=0.,twR=0.)
def belp(P,x,y,o=0.):f=poser(dict(dict(sc=.97,sx=.86),**P));return f(bump(np.array([[x,y,.135]]))+[0,0,o],'b_tee')[0]
def hands_on(P):
    f=A_+'hb.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    nr=belp(P,0,.2,.1)-belp(P,0,.2,0);nr/=np.linalg.norm(nr);a=hold2(P,belp(P,-.045,.20,.055),'R',(.9,-.05,.25),-nr);b=hold2(P,belp(P,.05,.12,.060),'L',(-.9,-.05,.1),-nr);q=dict(a,shL=b['shL'],elL=b['elL'],twL=b['twL']);pickle.dump(q,open(f,'wb'));return q
PLS_=[((-2.2,2.4,.9),2.6,.35),((.85,1.45,.1),1.55,.25)]
CA=camera(74,9,268,(.40,.40,-.36))
def lay(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('f',d['PL'][0]*1.25,(.52,.52,.56),(.44,.46,.56)),('s',d['PL'][1]*1.5,(.62,.52,.36),(.0,.0,.0))):
        a=pal_(d,.20+.64*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([14,6,20])*(k=='f');o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=~d['m'];o['skin']=np.isin(p,['fskin','h_skinc'])&~e&~d['ovm'];o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','trou','bib','blk','hem']);o['lcd']=p=='lcd';o['z']=d['z'].astype(np.float32);o['scr']=proj(cam,np.array(SCR))[:,:2];return o
def shot2(ps,cam,aon=10,who=(('fskin',{}),),pts=()):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLS_);m=c=None
    for w,kw in who:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=w)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    d['ovm'],d['ovc']=m,c;o=lay(d,cam);o['pt']=[tuple(float(a) for a in proj(cam,np.array([p]))[0,:2]) for p in pts];return o
flt=lambda o,s=.9:np.clip(o['f'].astype(float)+o['s']*s,0,255).astype(np.uint8)
def showb(L,f,k=1.5):
    r=[]
    for o in L:a=flt(o);a[o['sky']]=(120,200,220);r.append(a)
    cv2.imwrite(HERE+f,cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
# ---- from above: rolling onto her left side
CT=camera(0,86,232,(.0,.0,-.16))
def rollp(k):
    P=dict(PRE,root=(-.02-.07*k,.040+.10*k,-.10),rroot=(-90,0,-78*k),waist=(6+8*k,0,0),neck=(14+4*k,0,0),hipL=(-4-38*k,0,-3),hipR=(-4-58*k,0,3),knL=(6+50*k,0,0),knR=(6+66*k,0,0),shL=(2-62*k,0,-16),shR=(2-50*k,0,16),elL=(-14-86*k,0,0),elR=(-14-70*k,0,0));return P
if __name__=='__main__':
    q='q' in sys.argv;n=4 if q else 12;W_A=sys.argv[1:]
    PB=hands_on(PRE);print('hands',time.time()-t0,flush=True)
    if 'side' in W_A:
        base=room()+bedset(44)+pole()+cart();BL=blanket(PRE);o=[]
        L=[(0,dict(o=.05,mouth=.35,brow=-1.)),(1,dict(o=.05,mouth=.10,brow=.3,smile=.6)),(0,dict(o=.9,mouth=0,brow=.3,smile=1.)),(1,dict(o=.9,mouth=0,brow=.3,smile=1.)),(0,dict(o=.05,mouth=0,brow=.3,smile=1.)),(0,dict(o=.75,mouth=.05,brow=-1.)),(1,dict(o=.55,mouth=.2,brow=-1.))]
        if q:L=[L[0],L[2]]
        for b,kw in L:
            P=dict(PB,waist=(36+1.6*b,0,0));o.append(shot2(base+lady(P)+blanket(PRE,br=b),CA,n,(('fskin',kw),),pts=(poser(PRE)(np.array([[0,.73,.09]]),'f_skin')[0],belp(PRE,0,.2),(.62,1.45,-.9))));print(time.time()-t0,flush=True)
        showb(o[:3],'t/side.png');
        if not q:pickle.dump(o,open(A_+'side.pkl','wb'))
    if 'top' in W_A:
        base=[(BX(-3,3,FL_-.05,FL_,-3,3),None,E_['wood'],'wood3','floor')]+bedset(0);o=[]
        for k in((0,1.) if q else (0,.14,.30,.46,.62,.78,.90,1.)):
            P=rollp(k);o.append(shot2(base+lady(P)+blanket(P,-.215+.05*k),CT,n,(('fskin',dict(o=.8,brow=-.6)),),pts=(belp(P,0,.2),)));print(time.time()-t0,flush=True)
        showb([o[0],o[len(o)//2],o[-1]],'t/top.png')
        if not q:pickle.dump(o,open(A_+'top.pkl','wb'))
