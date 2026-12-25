"""friday lunch: teal majlis, carved lattice window, sadu cloth, two boys behind the table"""
from bk_boy import *
from ik import solve
from trimesh.creation import icosphere
Q.update(teal=hx('04181c 08262a 0c363a 12484a 1a5c5a 26726c 3a8c80 58a698 84c2b2 b8dccc e6f4ea'),brass=hx('2a1406 4c280c 704216 946024 b48036 cea04c e2be68 f0d68a f8e8b0 fdf6d8 ffffff'),sadu=hx('1c0408 380a10 5c101a 821824 a62430 c43a3e da5c54 ec8a7c f8bcae fee4da ffffff'),bowl=hx('0a1838 12285a 1c3e84 2c5cae 4480cc 6ea6e2 a2caf2 d0e6fa f0f8fe ffffff'),bean=hx('1c0c08 361a0c 543014 74481e 94642c b08444 caa466 e0c694 f4e6c8 fffaf0'),bread=hx('5a3214 8a5424 b47c3c d6a860 eccb8a f8e2b2 fff2d2 fffbee'),sofa=hx('140a24 22123c 341e58 483076 5e4692 7660aa 907ec0 aca0d2 c8c0e4 e2def2 f8f6fc'))
ZW=-.62;TY=.085;TZ0,TZ1=.10,.62
def lat(pr,n=44):
    a=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([np.stack([r*np.cos(a),np.full(n,y),r*np.sin(a)],1) for r,y in pr]);F=[];
    for j in range(len(pr)-1):
        for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[(p,p+n,q),(q,p+n,q+n)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
def mv(m,t,s=1.):return trimesh.Trimesh(np.asarray(m.vertices)*s+np.array(t),m.faces,process=False)
def tubeP(P,r,k=10):return cat(*[cyl(tuple(P[i]),tuple(P[i+1]),r if not hasattr(r,'__len__') else r[i],k) for i in range(len(P)-1)])
def dallah(t,s):
    b=lat([(.001,0),(.34,0),(.40,.08),(.42,.22),(.34,.44),(.20,.60),(.17,.68),(.24,.78),(.23,.80),(.16,.86),(.10,.98),(.04,1.02),(.05,1.08),(.001,1.14)]);sp=tubeP([(-.36,.30,0),(-.50,.42,0),(-.60,.60,0),(-.72,.70,0)],[.09,.07,.05]);h=tubeP([(.22,.74,0),(.42,.76,0),(.54,.62,0),(.52,.40,0),(.38,.22,0)],.035);return mv(cat(b,sp,h),t,s)
def bowlP(x,z,r=.085,lvl=1.,seed=0,y=TY):
    o=[(mv(lat([(.55,0),(.62,.03),(.90,.30),(1.0,.55),(1.03,.57),(1.0,.60),(.95,.56),(.86,.32),(.001,.22)]),(x,y,z),r),None,Q['bowl'],'gloss','bowl')]
    g=np.random.default_rng(seed);B=[]
    n=int(46*lvl)
    for i in range(n):
        a,q=g.uniform(0,6.28),math.sqrt(g.random())*.80;h=.30+.34*lvl*(1-q*q)+.05*g.random();B.append(ball((x+r*q*math.cos(a),y+r*h,z+r*q*math.sin(a)),(r*.15,r*.10,r*.105)))
    if B:o.append((cat(*B),None,Q['bean'],'gloss','beans'))
    return o
def roomparts(extra=()):
    P=[(BX(-1.2,1.2,-.6,1.6,ZW-.05,ZW),None,Q['teal'],'wall','wall'),(BX(-.34,.34,.50,1.22,ZW,ZW+.006),None,Q['white'],'x','win'),(cat(BX(-.40,-.34,.46,1.26,ZW,ZW+.05),BX(.34,.40,.46,1.26,ZW,ZW+.05),BX(-.42,.42,.42,.48,ZW,ZW+.08),BX(-.40,.40,1.22,1.28,ZW,ZW+.05)),None,Q['wood'],'wood','wfr')]
    P+=[(rbox(-1.1,1.1,-.10,.33,-.46,-.24,.06,5),None,Q['sofa'],'cloth','sofa')]
    P+=[(cat(BX(-1.0,1.0,TY-.02,TY,TZ0,TZ1),BX(-1.0,1.0,-.6,TY,TZ1,TZ1+.012)),None,Q['sadu'],'cloth','cloth')]
    P+=[(dallah((.40,TY,.26),.16),None,Q['brass'],'gloss','dal')]
    P+=[(cat(*[mv(lat([(.001,0),(.98,.0),(1.02,.05),(.96,.10),(.5,.13),(.001,.12)]),(-.415+.02*i,TY+.013*i,.30-.02*i),.085) for i in range(3)]),None,Q['bread'],'x','bread')]
    return P+list(extra)
def finish(d,t=0):
    im=d['im'].copy();nm=np.array(d['names']+[''])[d['pid']];X=d['X'];h,w=im.shape[:2];b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];ac=d['ac']
    k=nm=='win';u,v=(X[...,0]+.34)/.68*4,(X[...,1]-.50)/.72*4.24;fu,fv=u%1-.5,v%1-.5;sky=hx('fff2c8 ffe6a4 e8ecd0 b6e0ec 86c8ec');q=np.clip((X[...,1]-.5)/.72,0,1);im[k]=sky[np.clip((q*5+(b-.5)).astype(int),0,4)][k]
    a1=np.maximum(np.abs(fu),np.abs(fv));a2=(np.abs(fu)+np.abs(fv))/1.414;L=(np.abs(a1-.29)<.040)|(np.abs(a2-.29)<.040)|(a1>.455)|((np.abs(fu)<.03)&(np.abs(fv)>.40))|((np.abs(fv)<.03)&(np.abs(fu)>.40));L|=(np.abs(np.abs(fu)-np.abs(fv))<.045)&(a2>.42);p=Q['wood'];im[k&L]=p[np.clip((3.2-1.6*q+(b-.5)).astype(int),0,10)][k&L];hl=k&L&~np.roll(L,1,0);im[hl]=(206,142,92)
    # light patches of the lattice on the wall and cloth are left out; a frieze of tiles runs over the sofa
    k=(nm=='wall')&(X[...,1]>1.34)&(X[...,1]<1.44);z=(X[...,0]/.05);s=np.abs(z%1-.5)+np.abs((X[...,1]-1.39)/.05);im[k&(s<.42)]=(226,178,84);im[k&(s<.20)]=(140,30,42);im[k&((X[...,1]>1.43)|(X[...,1]<1.35))]=(226,178,84)
    k=nm=='cloth';top=X[...,2]<TZ1-.001;s_=np.where(top,X[...,2]-TZ0,TZ1-TZ0+(TY-X[...,1]));sadu(im,k,X[...,0],s_,ac,b,top);im[d['e']&k]=(40,6,14)
    k=nm=='beans';e=k&(vn(X,150,3)>.9);im[e]=(60,34,16);k=(nm=='bread')&(vn(X,70,5)>.75);im[k]=(150,92,44)
    im[~d['m']]=(8,30,34);return im
def sadu(im,k,x,s,ac,b,top=True):
    """woven bands: red ground, black, white and ochre triangles and diamonds"""
    per=.235;q=(s%per)/per;c=np.zeros(im.shape,float);c[:]=(168,30,42);u=x/.052;tri=np.abs(u%1-.5)*2
    def bn(a,e,f):
        m=(q>=a)&(q<e);v=(q-a)/(e-a);c[m]=f(v)[m]
    C_=lambda m,a,z:np.where(m[...,None],np.array(a,float),np.array(z,float))
    bn(.00,.05,lambda v:C_(v<.5,(24,14,24),(240,230,214)));bn(.05,.22,lambda v:C_(v>tri,(240,230,214),(24,14,24)));bn(.22,.27,lambda v:C_(v<.5,(24,14,24),(226,150,40)))
    bn(.42,.70,lambda v:np.where((np.abs(v-.5)*2+np.abs((x/.075)%1-.5)*2<.92)[...,None],C_(np.abs(v-.5)*2+np.abs((x/.075)%1-.5)*2<.42,(226,150,40),(240,230,214)),C_(((np.abs(v-.5)*2+np.abs((x/.075+.5)%1-.5)*2)<.4),(24,14,24),(168,30,42))))
    bn(.86,.91,lambda v:C_((x/.02)%1<.5,(240,230,214),(24,14,24)))
    sh=np.where(top,.62+.42*ac,.50+.30*ac)+(b-.5)*.16;sh=np.floor(sh*8)/8;im[k]=np.clip(c*sh[...,None],0,255).astype(np.uint8)[k]
OCC=[(cat(BX(-1.0,1.0,TY-.02,TY,TZ0,TZ1),BX(-1.0,1.0,-.6,TY,TZ1-.3,TZ1+.012)),None,Q['sadu'],'x','occ')]
BP=dict(SITC,sc=.60,hipL=(-86,0,-5),hipR=(-86,0,5),waist=(6,0,0),neck=(4,0,0),shL=(-30,0,-10),shR=(-30,0,10))
B1=dict(BP,root=(-.20,.0,-.10));B2=dict(BP,root=(.21,.0,-.12),neck=(4,-14,0))
RC=camera(0,13,420,(0,.335,.1))
def spoonm(a,b_):
    """spoon from the fist a to the mouth end b"""
    a,b_=np.array(a,float),np.array(b_,float);d=(b_-a);L=np.linalg.norm(d);d/=L;m=cyl(tuple(a-d*.03),tuple(b_-d*.02),.0045,10);e=icosphere(3);R=np.eye(3);v=np.asarray(e.vertices)*np.array([.017,.007,.026]);z=d;x=np.cross([0,1.,0],z);x/=np.linalg.norm(x);y=np.cross(z,x);B=np.stack([x,y,z]);return cat(m,trimesh.Trimesh(v@B+b_,e.faces,process=False))
def table():
    o={};lv=(1.,.8,.55,.3,.0)
    H0=solve(B1,1,np.array([-.02,TY+.035,.16]),True,(-36,4,-46,20));H0=solve(H0,-1,np.array([-.20,TY+.10,.20]),True,(-36,4,-46,20))
    HM=solve(H0,-1,np.array([-.29,.315,.13]),True,(-40,10,-110,30))
    G2=solve(B2,1,np.array([.33,TY+.03,.17]),True,(-36,4,-46,20));G2=solve(G2,-1,np.array([.12,TY+.03,.16]),True,(-36,4,-46,20))
    # room without anyone, bowls by level
    d=render(roomparts(),RC,aon=AO,aol=.25,edge=.02,line=(20,8,20));o['bg']=finish(d)
    f=lambda P,a,b,k:dict(P,**{q:tuple(np.array(a[q])*(1-k)+np.array(b[q])*k) for q in('shR','elR')})
    n=2 if T_ else 7;o['eat']=[]
    for i in range(n):
        k=i/(n-1);P=dict(f(H0,H0,HM,k),neck=(12-8*k,0,0),waist=(9-3*k,0,0));cam=RC;hp=poser(ks0(P))(np.array([[-.355,.03,.0]]*2),'h_skinc')[0]
        hd=tow(P,np.array([[0,6.58,1.6]]))[0];bw=np.array([-.20,TY+.07,.27]);tip=bw*(1-k)+hd*k;ex=[(spoonm(hp+np.array([0,.012,.02]),tip),None,Q['steel'],'gloss','spoon')]
        if k>.1:ex.append((cat(*[ball(tuple(tip+np.array([.008*a,.010,.012*b])),(.010,.007,.008)) for a,b in((0,0),(1,.5),(-1,.6),(.2,-1))]),None,Q['bean'],'gloss','beans'))
        o['eat'].append(grab(nshot(P,cam,ex+OCC,lid=OP,jaw=.45*max(0,k*2-1),gaze=(0,-.25*(1-k)),sm=0,aon=AO),KEEP))
    for nme,P,kw in(('s0',H0,dict(sm=1.,lid=OP)),('s1',dict(H0,neck=(2,10,3)),dict(sm=1.,lid=OP,gaze=(.12,0))),('sb',H0,dict(sm=1.,lid=1.)),('n0',H0,dict(lid=OP))):o[nme]=grab(nshot(P,RC,OCC,aon=AO,**kw),KEEP)
    for nme,P,kw in(('f0',G2,dict(sm=1.,lid=OP,gaze=(-.12,0))),('f1',dict(G2,neck=(1,-18,-3)),dict(sm=1.,lid=OP,gaze=(-.12,0))),('fb',G2,dict(sm=1.,lid=1.))):o[nme]=grab(nshot(P,RC,OCC,who=1,aon=AO,**kw),KEEP)
    o['bw']=[]
    for i,l in enumerate(lv):
        e=[(BX(-1.0,1.0,TY-.02,TY,TZ0,TZ1),None,Q['sadu'],'cloth','cloth')]+bowlP(-.20,.29,.105,l)
        q=render(e,RC,aon=AO,aol=.2,edge=.008,line=(16,10,24));z=np.array(q['names']+[''])[q['pid']];q['m']=np.isin(z,['bowl','beans']);o['bw'].append(grab(q))
    e=[(BX(-1.0,1.0,TY-.02,TY,TZ0,TZ1),None,Q['sadu'],'cloth','cloth')]+bowlP(.21,.29,.105,.8,3);q=render(e,RC,aon=AO,aol=.2,edge=.008,line=(16,10,24));z=np.array(q['names']+[''])[q['pid']];q['m']=np.isin(z,['bowl','beans']);o['bwf']=grab(q)
    # table edge must cover the bodies
    d=render(roomparts(),RC,aon=4,aol=.2,edge=.02);z=np.array(d['names']+[''])[d['pid']];o['fr']=np.isin(z,['cloth','dal','bread'])&(d['X'][...,2]>.20)
    W1('table',o)
    def c(L):a=o['bg'].copy();[paste(a,q) for q in L];return a
    A=[c([o['eat'][0],o['bw'][0],o['f0'],o['bwf']]),c([o['eat'][-1],o['bw'][2],o['f1'],o['bwf']]),c([o['s0'],o['bw'][4],o['fb'],o['bwf']])];cv2.imwrite(HERE+'t/table.png',cv2.resize(np.concatenate(A,1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))
def ks0(P):P=dict(dict(sc=.60,sx=.86),**P);P.pop('hs',0);return P
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
