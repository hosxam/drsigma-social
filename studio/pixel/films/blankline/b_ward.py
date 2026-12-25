"""orthopaedic ward: deep green wall, rose curtain, amber bedside lamp, window; the man of sixty (gown, white sheet), the nurse. night and day are layers of light"""
import sys;sys.path.insert(0,'/home/claude/px/vid/blankline')
from pset import *
import room as RMM
import time;t0=time.time();HERE='/home/claude/px/vid/blankline/'
Q_='q' in sys.argv;AO=4 if Q_ else 11
G_=dict(wall=hx('05140f 0a2219 113326 1a4836 265f49 36785e 4b9276 69ab8f 92c5ac c0dfcd e8f5ec'),low=hx('0a1016 121c26 1c2c3a 283e50 365468 486c82 60879c 80a3b4 a8c2ce d0dfe6 f0f6f8'),
 rose=hx('24060e 400e1a 621a2a 86283a a63c4c c05660 d47878 e49c98 f2c0b8 fadfd8 fff4f0'),sheet=hx('2c3448 445068 62708a 8290a8 a2aec2 c0cad8 d6dee8 e8edf3 f5f8fa ffffff ffffff'),
 gown=hx('08202c 0e3244 16485e 21627a 307e96 459aae 64b4c2 8cccd4 b6e0e4 dcf1f2 f8fdfd'),coral=hx('2c0a08 4c1610 74261a 9c3a26 c05236 da6e4c ea9070 f4b094 fbd0ba feeade ffffff'),
 salt=hx('26262e 3c3c46 565660 727280 8e8e9c aaaab6 c2c2cc d8d8e0 eaeaf0 f8f8fc ffffff'),wood=hx('1a0a0c 2e1414 48221c 643426 824a34 9e6446 b8805c ce9e78 e2bc9a f2dac0 fcf0e2'),
 steel=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff'),amb=hx('4a2404 7a420a a86414 cf8a22 eaae3c f8cc62 fee28e fff0ba fffae0 ffffff ffffff'),
 floor=hx('0c1412 16221f 22322e 304640 405c54 54746a 6c8e84 8caaa0 b0c8c0 d4e4de f2faf6'),dark=P2['dark'],nav=hx('0a0a26 14143e 20205a 2e2e78 403f96 5654b0 706ec6 8f8dd8 b1b0e6 d3d2f2 f2f2fe'),
 scr=hx('1c0a2c 301446 482266 623488 7e4aa8 9864c2 b084d6 c8a6e6 dec8f2 f0e4fa ffffff'),hij=hx('3a2c38 584656 7a6474 9a8692 b8a6ae d0c2c6 e2d8da f0eaea f9f6f5 ffffff ffffff'))
SKH=(P_['skin']*.80+P_['skindark']*.20).astype(np.uint8);SKN_=(P_['skin']*.55+P_['skindark']*.45).astype(np.uint8)
WZ=-1.36;MT_=MT;BP=-.17;BA=46
DB=(-.36,.14,.90,1.32)                      # day board x0 x1 y0 y1
WN=(.66,1.42,.55,1.50)
LAMP=np.array([.86,.30,-.98])
def room5():
    X0,X1,Y0_,Y1=WN;P=[(BX(-3,3,FL_-.05,FL_,WZ,3.),None,G_['floor'],'floor','floor')]
    f=lambda y0,y1,x0,x1:BX(x0,x1,y0,y1,WZ-.08,WZ)
    P.append((cat(f(.28,3,-3,X0),f(.28,3,X1,3),f(.28,Y0_,X0,X1),f(Y1,3,X0,X1)),None,G_['wall'],'wall','wall'));P.append((f(FL_,.28,-3,3),None,G_['low'],'wall','dado'))
    P.append((cat(BX(-3,3,.25,.31,WZ,WZ+.03),BX(-3,3,FL_,FL_+.1,WZ,WZ+.02),BX(X0-.05,X0,Y0_-.05,Y1+.05,WZ-.05,WZ+.03),BX(X1,X1+.05,Y0_-.05,Y1+.05,WZ-.05,WZ+.03),BX(X0-.05,X1+.05,Y1,Y1+.05,WZ-.05,WZ+.03),BX(X0-.09,X1+.09,Y0_-.05,Y0_,WZ-.05,WZ+.08),BX((X0+X1)/2-.013,(X0+X1)/2+.013,Y0_,Y1,WZ-.05,WZ-.02)),None,G_['sheet'],'x','trim'))
    # service rail over the bed: outlets, a reading light that is off
    P.append((rbox(-.50,.46,.60,.74,WZ,WZ+.06,.015,3),None,G_['steel'],'gloss','svc'));P.append((cat(*[cyl((x,.67,WZ+.05),(x,.67,WZ+.085),.030,20) for x in(-.38,-.28,-.18)]),None,G_['coral'],'gloss','outl'));P.append((cat(*[rbox(x-.035,x+.035,.635,.705,WZ+.055,WZ+.07,.006,2) for x in(.10,.20,.30)]),None,G_['sheet'],'x','sock'))
    # day board
    x0,x1,y0,y1=DB;P.append((rbox(x0-.03,x1+.03,y0-.03,y1+.03,WZ,WZ+.035,.012,3),None,G_['wood'],'wood3','bfr'));P.append((BX(x0,x1,y0,y1,WZ+.036,WZ+.040),None,G_['sheet'],'x','board'))
    cur=lambda a,b,n:grid(lambda u,v:(lp(a,b,u)+.010*np.sin(v*5+u*30),lp(-.62,1.75,v),WZ+.16+.045*np.sin(u*n)+.015*np.sin(u*n*.37+v*2)),160,20);P.append((cat(cur(-2.3,-1.12,60),cur(1.56,2.4,44)),None,G_['rose'],'cloth','cur'));P.append((cyl((-2.4,1.78,WZ+.16),(2.4,1.78,WZ+.16),.016),None,G_['steel'],'gloss','rail'))
    # bedside cabinet with a lamp and a jug of water
    nx,nz=.90,-.95;P.append((cat(rbox(nx-.22,nx+.22,-.12,-.08,nz-.20,nz+.20,.01,2),rbox(nx-.20,nx+.20,FL_+.08,-.12,nz-.18,nz+.18,.01,2)),None,G_['wood'],'wood3','cab'));P.append((cat(cyl((nx-.05,-.22,nz+.19),(nx+.05,-.22,nz+.19),.010),cyl((nx-.05,-.46,nz+.19),(nx+.05,-.46,nz+.19),.010)),None,G_['steel'],'gloss','hnd'))
    P.append((lathe([(.001,0),(.07,0),(.07,.015),(.02,.035),(.016,.22),(.001,.22)],24,None,(nx+.02,-.08,nz-.05)),None,G_['steel'],'gloss','lbase'));P.append((lathe([(.125,.19),(.080,.37),(.001,.37)],36,None,(nx+.02,-.08,nz-.05)),None,G_['amb'],'x','shade'))
    P.append((lathe([(.030,0),(.036,.10),(.032,.10),(.028,.01),(.001,.01)],18,None,(nx-.13,-.08,nz+.10)),None,G_['sheet'],'gloss','cup'));return P
def back(q,ba=None):
    a=np.radians(BA if ba is None else ba);v=np.asarray(q,float).copy();y,z=v[:,1]-MT,v[:,2]-BP;w=ss_(-z,-.04,.10);aa=a*w;v[:,1]=MT+y*np.cos(aa)-z*np.sin(aa);v[:,2]=BP+y*np.sin(aa)+z*np.cos(aa);return v
def hbed(ba=None):
    W=.46;m=rbox(-W,W,MT-.13,MT,-1.02,1.04,.04,5);P=[(trimesh.Trimesh(back(m.vertices,ba),m.faces,process=False),None,G_['sheet'],'x','matt')]
    P.append((cat(rbox(-W-.02,W+.02,MT-.21,MT-.15,-.98,1.06,.012,2),rbox(-W-.03,W+.03,MT-.24,MT+.16,1.07,1.12,.03,3),rbox(-W-.03,W+.03,MT-.24,MT+.60,-1.10,-1.05,.03,3)),None,G_['wood'],'gloss','frame'))
    rl=lambda x:cat(cyl((x,MT+.20,.02),(x,MT+.20,.60),.014),cyl((x,MT+.05,.02),(x,MT+.05,.60),.010),*[cyl((x,MT-.16,z),(x,MT+.20,z),.011) for z in(.02,.31,.60)])
    P.append((cat(rl(-W-.045),rl(W+.045),*[cyl((sx*.30,MT-.2,sz*.86),(sx*.30,FL_+.09,sz*.86),.022) for sx in(-1,1) for sz in(-1,1)]),None,G_['steel'],'gloss','brail'))
    def pill(u,v):x=lp(-.33,.33,u);z=lp(-1.0,-.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.095*max(0,e)**.6-.050*np.exp(-((x/.12)**2+((z+.80)/.12)**2))+.005*np.sin(x*50+z*30),z)
    p=grid(pill,70,50);P.append((trimesh.Trimesh(back(p.vertices,ba),p.faces,process=False),None,G_['sheet'],'x','pill'))
    return P
def curl(v,a,side,b=None):
    """bend the fingers of a hanging hand (rest pose) towards the palm (+z)"""
    v=v.copy();b=a if b is None else b;s=-1 if side=='R' else 1
    for y0,an,sel in((.012,a,0),(-.028,b,0)):
        k=(v[:,0]*s>.30)&(v[:,1]<y0+.012);z0=CZ[side]-.006;w=ss_(v[k,1],y0+.010,y0-.010);r=np.radians(an)*w;y=v[k,1]-y0;z=v[k,2]-z0;c_,s_=np.cos(r),np.sin(r);v[k,1]=y0+y*c_+z*s_;v[k,2]=z0-y*s_+z*c_
    return v
_hv=np.asarray(RAW['h_skinc'].vertices);CZ={s:float(_hv[(_hv[:,0]*q>.33)&(_hv[:,1]<.02)&(_hv[:,1]>-.02)][:,2].mean()) for s,q in(('R',-1),('L',1))}
RAW['gown']=shell(lambda c:(isarm(c)&(c[:,1]>.255))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.630-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.016+.012*np.clip((.40-v[:,1])/.3,0,1)+.010*(np.abs(v[:,0])>.24),8)
def gownp(P,pal):
    m=RAW['gown'];v=np.asarray(m.vertices,float);q=trimesh.Trimesh(poser(P)(v,'gown'),m.faces,process=False);trimesh.smoothing.filter_laplacian(q,lamb=.5,iterations=9);return (q,v,pal,'cloth','gown')
def patient(P,legs=False,top=None,tr=None):
    P=dict(dict(sc=1.,sx=.94,twL=0.,twR=0.),**P);m=RAW['h_skinc'];v=np.asarray(m.vertices,float);v2=v
    for sd in 'RL':
        if P.get('cu'+sd):v2=curl(v2,P['cu'+sd],sd)
    R=[(trimesh.Trimesh(poser(P)(v2,'h_skinc'),m.faces,process=False),v,SKH,'skin','skin'),pose('h_hair',P,G_['salt'],'hair','hair'),pose('h_brow',P,G_['salt'],'x','brow'),gownp(P,G_['gown'] if top is None else top)]
    if legs:R+=[pose('h_trou',P,G_['nav'] if tr is None else tr,'cloth','trou'),pose('h_boot',P,G_['dark'],'x','shoe')]
    return R
def nurse(P,legs=True,seat=False):
    """nurse: scarf, long violet tunic, trousers"""
    P=dict(dict(sc=.95,sx=.80,twL=0.,twR=0.),**P);R=[pose('f_skin',P,SKN_,'skin','fskin'),pose('f_hijab',P,G_['hij'],'cloth','hijab'),armcut('h_skinc',P,SKN_,'skin',lambda c:isarm(c)&(c[:,1]<.13))[:4]+('nhand',),armcut('m_slv',P,G_['scr'],'cloth',lambda c:c[:,1]>-9)[:4]+('nslv',),bibm(P,G_['hij'],'hijab'),pose('b_tee',P,G_['scr'],'cloth','ntop')]
    if seat:
        s_=np.linspace(0,1,60);pth=lambda s:np.array([0,np.interp(s,[0,.15,.6,.78,1],[.17,.04,.045,.0,-.15]),np.interp(s,[0,.15,.6,.78,1],[-.01,.05,.35,.445,.475])]);C=gaussian_filter(np.array([pth(s) for s in s_]),(2.,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,80,endpoint=False);L=[]
        for i,s in enumerate(s_):n=np.cross(T[i],[1,0,0]);n/=np.linalg.norm(n);f=(.007*np.sin(th*8+s*5))*min(1,s*3);L.append(C[i]+np.outer((np.interp(s,[0,.2,1],[.20,.258,.268])+f)*np.sin(th),[1,0,0])+np.outer((np.interp(s,[0,.2,1],[.14,.138,.126])+f)*np.cos(th),n))
        m=loft(L);v=np.asarray(m.vertices);R.append((trimesh.Trimesh(P['sc']*((v*np.array([P['sx'],1,1]))@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False),v,G_['scr'],'cloth','nlap'))
    else:r=robe(P);k=np.asarray(r[1])[:,1].copy();R.append((r[0],r[1],G_['scr'],'cloth','nrobe'))
    if legs:R+=[pose('h_trou',P,G_['nav'],'cloth','ntrou'),pose('h_boot',P,G_['dark'],'x','nshoe')]
    return R
def cover(P,z0=-.05,seed=2.,pk=None,h=0.,arms=False,off=0.):
    """the white bedsheet over his legs; pk=(x,z) is pinched up by h"""
    o=quilt(P,z0,seed,0.,arms);m=o[0][0];v=np.asarray(m.vertices,float).copy()
    if pk is not None and h>0:
        dx,dz=v[:,0]-pk[0],v[:,2]-pk[1];r=np.hypot(dx,dz);a=np.arctan2(dz,dx);v[:,1]+=h*np.exp(-r/.085)*(1+.16*np.cos(a*7+1)*np.clip(r/.05,0,1))+.010*np.cos(a*9)*np.exp(-((r-.14)/.08)**2)*(h>.02)
    F=np.concatenate([np.asarray(q[0].faces) for q in o]);sh=trimesh.Trimesh(v,F,process=False)
    k=sh.triangles_center[:,2]>.60;w=v.copy();w[:,1]+=.016
    return [(trimesh.Trimesh(v,F[~k],process=False),None,G_['sheet'],'cloth','sheet'),(trimesh.Trimesh(w,F[k],process=False),None,G_['coral'],'cloth','blk')],sh
PLB=[((1.0,1.15,-.9),1.35,.25),(tuple(LAMP+np.array([0,.02,.16])),1.05,.22),((1.2,2.4,2.0),2.7,.35)]   # moon through the window, lamp, daylight
def hairy(d):
    """salt and pepper strands and a broken hairline, as overlay"""
    nm=np.array(d['names']+['']);p=nm[d['pid']];A=d['A'];hr=p=='hair';r=np.random.default_rng(3);ph=np.arctan2(A[...,0],A[...,2]+.02);rr=np.hypot(A[...,0],A[...,2]+.02);n=np.sin(ph*46+A[...,1]*70)+.9*np.sin(ph*97-A[...,1]*40+1)+.8*r.standard_normal(hr.shape)
    v=np.clip(.10+.80*d['v']+.075*n,0,.99);k=hr;d['ovm'][k]=True;d['ovc'][k]=G_['salt'][(v*11).astype(int)][k];q=cv2.dilate(hr.astype(np.uint8),np.ones((3,3)))>0;k=(p=='skin')&q&(A[...,1]>.79)&(r.random(hr.shape)<.5);d['ovm'][k]=True;d['ovc'][k]=G_['salt'][3]
    x,y,z=A[...,0],A[...,1],A[...,2];ax=np.abs(x);px=1/d['ppm'];k=(p=='skin')&(z>.045)&(ax<.031)&(y<.7535-7*x*x+max(0,px-.0026)*.6)&(y>.7400-10*x*x);w=np.clip(.62+.16*np.sin(x*1700+np.sign(x)*y*500)+.10*r.standard_normal(hr.shape)-.10*(ax/.031),0,.99);d['ovm'][k]=True;d['ovc'][k]=G_['salt'][(w*11).astype(int)][k]
def layw(d,cam):
    e=d['e'];o={};pl=d['PL']
    for k,L,c,amb in(('n',pl[0]*1.4,(.40,.58,.92),(.27,.33,.52)),('l',pl[1]*1.55,(1.35,.84,.40),(.05,.03,.01)),('d',pl[2]*1.4,(.62,.56,.42),(.56,.56,.56))):
        a=pal_(d,.17+.66*d['v']+.22*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,7,12]);o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=~d['m'];o['shade']=p=='shade';o['sheet']=np.isin(p,['sheet','matt','blk']);o['man']=np.isin(p,['skin','hair','brow','gown']);o['z']=d['z'].astype(np.float32);g=lambda q:[tuple(float(a) for a in v[:2]) for v in proj(cam,np.array(q,float))]
    x0,x1,y0,y1=DB;o['board']=g([(x0,y1,WZ+.04),(x1,y1,WZ+.04),(x1,y0,WZ+.04),(x0,y0,WZ+.04)]);o['lamp']=g([LAMP])[0];return o
def shot(parts,cam,man=None,nur=None,aon=None,pts=None):
    d=render(parts,cam,aon=aon or AO,aol=.3,edge=.02,pls=PLB);m=c=None
    for who,kw in(('skin',man),('fskin',nur)):
        if kw is None or who not in d['names']:continue
        paint(d,**dict(dict(o=1.,mouth=0.,brow=0.,bd=False,gaze=0.,gy=0.),**kw),who=who);k=d['ovm']
        if m is None:m,c=k.copy(),d['ovc'].copy()
        else:m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c;hairy(d) if man is not None else None
    o=layw(d,cam)
    if pts is not None:o['pts']=[tuple(float(a) for a in v[:2]) for v in proj(cam,np.array(pts,float))]
    return o
flw=lambda o,w=(1,1,0):np.clip(o['n']*float(w[0])+o['l']*float(w[1])+o['d']*float(w[2]),0,255).astype(np.uint8)
def pv(n,L,w=(1,1,0),k=1.5):cv2.imwrite(HERE+'t/'+n+'.png',cv2.resize(np.concatenate([flw(o,w) for o in L],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def dump(n,o):
    if not Q_:pickle.dump(o,open(A_+n+'.pkl','wb'))
    print(n,round(time.time()-t0),flush=True)
_X={}
if os.path.exists(A_+'ik.pkl'):_X=pickle.load(open(A_+'ik.pkl','rb'))
def h2(key,P,pt,side,down,palm,**k):
    kk=(key,str(np.round(pt,3)),side,str(sorted((a,str(np.round(b,2))) for a,b in P.items())))
    if kk not in _X:_X[kk]=hold2(P,np.array(pt,float),side,down,palm,**k);pickle.dump(_X,open(A_+'ik.pkl','wb'))
    return _X[kk]
S_=dict(sc=1.,sx=.94)
PRP=dict(S_,root=(0,.035,-.10),rroot=(-80,0,0),hipL=(-8,0,-3),hipR=(-8,0,3),waist=(42,0,0),neck=(24,-4,0),shL=(-6,0,-14),shR=(-4,0,13),elL=(-30,-14,0),elR=(-26,0,0))
CW=camera(26,21,196,(.16,.27,-.26));CM_=camera(20,15,380,(.02,.40,-.36))
def topy(sh,x,z):
    v=np.asarray(sh.vertices);r=np.hypot(v[:,0]-x,v[:,2]-z);k=np.argsort(r)[:12];return float(v[k,1].max())
def pick(k,side='R',x=-.075,z=.075):
    """k 0 = fingers on the sheet, 1 = sheet pulled up"""
    base,sh=cover(PRP);y=topy(sh,x,z);h=.015+.115*k;pt=(x-.012,y+h+.040,z-.012);P=h2('pick',PRP,pt,side,(.25,-.75,.60),(.1,-.75,-.35));P=h2('rest',P,(.17,topy(sh,.17,.14)+.03,.12),'L',(-.35,-.25,.9),(0,-1,0));c,sh=cover(PRP,pk=(x,z),h=h);return dict(P,cuR=34),c
MIDC=camera(20,15,380,(.02,.40,-.36))
CWA=camera(26,19,176,(-.02,.32,-.16))
def rest(P,key='rs',z=.13):
    b,sh=cover(P);P=h2(key,P,(.15,topy(sh,.15,z)+.028,z),'L',(-.35,-.25,.9),(0,-1,0));return h2(key+'R',P,(-.13,topy(sh,-.13,z)+.028,z),'R',(.35,-.25,.9),(0,-1,0)),b
def stand(b=0.):
    """nurse at the far side of the bed, one hand on the rail, leaning in a little"""
    P=dict(root=(-.80,FL_+.875,-.06),rroot=(0,72,0),waist=(24+3*b,0,0),neck=(14+3*b,8,0),sc=.95,sx=.80,twL=0.,twR=0.,shL=(-30,0,-10),shR=(-26,0,10),elL=(-40,0,0),elR=(-40,0,0))
    P=h2('nl',P,(-.52,MT+.235,.05),'L',(.6,-.4,.5),(0,-1,0));return h2('nr',P,(-.40,MT+.16,.22),'R',(.8,-.5,-.2),(0,-1,0))
# ---------------------------------------------------------------- Monday: two chairs by the window
def day_room():
    P=[q for q in room5() if q[4] not in('cab','hnd','lbase','shade','cup','svc','outl','sock')];return P
FT=FL_
def armchair(x,z,ry,pal):
    s=[rbox(-.27,.27,-.40-FT+FT,-.28,-.27,.27,.04,4),rbox(-.27,.27,-.30,.30,-.33,-.24,.045,5)];w=[rbox(sx*.29-.03,sx*.29+.03,-.12,-.07,-.28,.27,.015,3) for sx in(-1,1)]+[cyl((sx*.29,FT,sz),(sx*.29,-.10,sz*.95),.020) for sx in(-1,1) for sz in(-.26,.25)]
    R=rot(0,ry,0);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array([x,0,z]),m.faces,process=False);return [(f(cat(*s)),None,pal,'cloth','seat'),(f(cat(*w)),None,G_['wood'],'wood3','arm')]
SEATY=-.28
def sit(x,z,ry,**k):return dict(dict(root=(x,SEATY+.095,z),rroot=(0,ry,0),hipL=(-86,0,-6),hipR=(-86,0,6),knL=(80,0,0),knR=(80,0,0),anL=(4,0,0),anR=(4,0,0),waist=(4,0,0),neck=(4,0,0),shL=(-26,0,-8),shR=(-26,0,8),elL=(-46,-16,0),elR=(-46,16,0),twL=0.,twR=0.),**k)
SHRT_=hx('10142c 1c2446 2a3866 3c5088 526ca8 6c88c2 8aa4d6 aac0e6 cadaf2 e6eefa ffffff')
def clipb(c,n,up=(0,1,0)):
    n=np.array(n,float);n/=np.linalg.norm(n);u=np.array(up,float);u-=n*(u@n);u/=np.linalg.norm(u);R=np.stack([np.cross(u,n),u,n],1);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array(c),m.faces,process=False)
    return [(f(rbox(-.105,.105,-.15,.15,-.006,.004,.003,3)),None,G_['wood'],'wood3','cbrd'),(f(BX(-.092,.092,-.135,.115,.004,.008)),None,G_['sheet'],'flatc','cpap'),(f(rbox(-.045,.045,.115,.155,.004,.020,.005,2)),None,G_['steel'],'gloss','cclp'),(f(cat(*[BX(-.075,.02+.05*(i%2),.075-.045*i,.082-.045*i,.0082,.009) for i in range(4)])),None,G_['low'],'x','cln')]
CMJ=camera(-4,8,256,(.02,.46,-.35));CMO=camera(-6,9,214,(.03,.28,-.35));CMC=camera(8,8,430,(-.33,.44,-.35));CNC=camera(-22,8,430,(.40,.40,-.35))
def monday(m=0.,sm=0.,nod=0.,lean=0.,look=0.,hand=0.,laugh=0.,cam=None,oe=1.,nm=0.):
    """m his mouth, lean = nurse leans in, hand = his hand opens as he answers"""
    H=sit(-.40,-.42,34,neck=(2-10*laugh+3*nod,6+look,0),waist=(2-5*laugh,0,0),shR=(-30-6*hand,0,10),elR=(-56-26*hand,22-20*hand,0),shL=(-24,0,-8),elL=(-48,-14,0),sc=1.,sx=.94)
    N=sit(.44,-.36,-38,neck=(4+4*nod-3*laugh,-6,0),waist=(10+10*lean,0,0),sc=.95,sx=.80);cb=np.array([.20-.05*lean,.06,-.14]);nn=(.55,.75,.05)
    N=h2('cb1',N,cb+np.array([.02,-.035,.10]),'L',(-.7,.1,-.4),(-.1,1,0));N=h2('cb2',N,cb+np.array([.07,.05,-.06]),'R',(-.8,-.3,.4),(0,-1,0))
    P=day_room()+armchair(-.42,-.46,34,G_['coral'])+armchair(.46,-.40,-38,G_['low'])+patient(H,True,SHRT_)+nurse(N,True,True)+clipb(cb,(.35,.9,.1),(-1,0,0))
    return shot(P,cam or CMO,dict(o=oe,brow=.6 if laugh else .2,mouth=m,sm=sm),dict(o=1. if laugh<.6 else .55,brow=.5,mouth=nm))
if __name__=='__main__':
    A=sys.argv[1:]
    base=room5()+hbed();ks=(1,) if Q_ else (0,.35,.7,1.)
    if 'pick' in A:
        o={'w':[],'m':[]}
        for k in ks:
            P,c=pick(k);P=dict(P,neck=(26+2*k,-4,0));fc=dict(o=.72,brow=-.5,mouth=.12,gy=-.004)
            o['w'].append(shot(base+patient(P)+c,CW,fc));o['m'].append(shot(base+patient(P)+c,CM_,fc));print(k,round(time.time()-t0),flush=True)
        dump('pick',o);pv('pick',o['w'][-1:]+o['m'][-1:],(.8,1,0))
    if 'lost' in A:
        o=[]
        for i,(ny,nx,br) in enumerate(((-30,2,-.6),(4,-2,-.9),(34,2,-.6)) if not Q_ else ((30,2,-.8),)):
            P,c=rest(dict(PRP,neck=(nx,ny,0)));o.append(shot(base+patient(dict(P,cuR=18,cuL=18))+c,CM_,dict(o=1.12,brow=br,mouth=.25)))
        dump('lost',o);pv('lost',o,(.8,1,0))
    if 'watch' in A:
        o=[]
        for b in((0,1) if not Q_ else (0,)):
            P,c=rest(dict(PRP,neck=(6,-16,2)));o.append(shot(base+patient(dict(P,cuR=14,cuL=14))+c+nurse(stand(b)),CWA,dict(o=.2,brow=.1,mouth=0.),dict(o=1.,brow=.2)))
        dump('watch',o);pv('watch',o,(.8,1,0))
    if 'mon' in A:
        L=[dict(),dict(m=.7,sm=1,laugh=1.,nm=.5),dict(m=.45,sm=1,laugh=.6,nm=.3)] if not Q_ else [dict(m=.7,sm=1,laugh=1.,nm=.5)]
        o=[monday(cam=CMJ,**k) for k in L];dump('mon',o);pv('mon',o,(0,.12,1))
    if 'ask' in A:
        L=[dict(lean=1,nm=0),dict(lean=1,nm=.5),dict(lean=1,m=.35,hand=1),dict(lean=1,m=.0,hand=.6,nod=1)] if not Q_ else [dict(lean=1,m=.35,hand=1)]
        o=[monday(**k) for k in L];dump('ask',o);pv('ask',o,(0,.12,1))
