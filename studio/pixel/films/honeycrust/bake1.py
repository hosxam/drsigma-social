"""room, hook spin, drawing on the wall"""
from girl import *
import wallart as WA
T_='t' in sys.argv;AO=5 if T_ else 16;ZW=-.225;t0=time.time()
def W1(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
FY_=-.56
def roomp():
    P=[(BX(-1.6,1.6,FY_,1.6,ZW-.05,ZW),None,Q['mint'],'x','wall'),(BX(-1.6,1.6,FY_-.05,FY_,ZW,2.),None,Q['wood'],'wood','floor'),(cat(BX(-1.6,1.6,FY_,FY_+.085,ZW,ZW+.018),BX(-1.6,1.6,FY_+.085,FY_+.10,ZW,ZW+.012)),None,Q['white'],'x','skirt')]
    P.append((flat(cyl((.05,FY_,.18),(.05,FY_+.012,.18),.46,60)),None,Q['cobalt'],'cloth','rug'));P.append((flat(cyl((.05,FY_+.004,.18),(.05,FY_+.018,.18),.36,60)),None,Q['white'],'cloth','rug2'));P.append((flat(cyl((.05,FY_+.008,.18),(.05,FY_+.024,.18),.26,60)),None,Q['plum'],'cloth','rug3'))
    r=np.random.default_rng(4)
    for i,p in enumerate(('coralp','cobalt','emer','plum','pink','cobalt')):
        x,z,a=[(-.36,.42,.4),(-.24,.30,1.2),(.46,.40,-.3),(.36,.52,.8),(-.12,.56,-.2),(.58,.22,1.5)][i];c,s=.05*math.cos(a),.05*math.sin(a);P.append((cyl((x-c,FY_+.012,z-s),(x+c,FY_+.012,z+s),.011,10),None,Q[p],'gloss','crx%d'%i))
    # toy shelf at the left
    x0,x1,z1=-.86,-.42,ZW+.20;P.append((cat(BX(x0,x1,FY_+.36,FY_+.39,ZW,z1),BX(x0,x1,FY_+.17,FY_+.19,ZW,z1),BX(x0,x0+.025,FY_,FY_+.38,ZW,z1),BX(x1-.025,x1,FY_,FY_+.38,ZW,z1)),None,Q['white'],'x','shelf'))
    for i,(x,y,w,p) in enumerate(((-.79,.19,.05,'coralp'),(-.68,.19,.05,'cobalt'),(-.735,.29,.045,'emer'),(-.54,.19,.055,'pink'),(-.78,.0,.06,'plum'),(-.60,.0,.06,'emer'))):P.append((rbox(x-w,x+w,FY_+y,FY_+y+2*w*.9,ZW+.06,ZW+.06+2*w,.008,3),None,Q[p],'gloss','bl%d'%i))
    # soft rabbit on the shelf, grey
    bx,by,bz=-.62,FY_+.39,ZW+.10;P.append((cat(ball((bx,by+.075,bz),(.062,.078,.055)),ball((bx,by+.185,bz+.01),(.052,.050,.048)),ball((bx-.024,by+.275,bz),(.016,.062,.014)),ball((bx+.028,by+.270,bz),(.016,.060,.014)),ball((bx-.05,by+.09,bz+.045),(.018,.036,.020)),ball((bx+.05,by+.09,bz+.045),(.018,.036,.020)),ball((bx-.034,by+.015,bz+.06),(.026,.020,.036)),ball((bx+.034,by+.015,bz+.06),(.026,.020,.036))),None,Q['slate'],'cloth','rab'));P.append((cat(ball((bx-.018,by+.193,bz+.058),(.006,.007,.004)),ball((bx+.018,by+.193,bz+.058),(.006,.007,.004)),ball((bx,by+.176,bz+.060),(.007,.005,.004))),None,Q['ink'],'gloss','reye'));return P
def wallbg(cam,parts,w=300):
    d=render(parts,cam,w,520,aon=AO,aol=.3,edge=.02,line=(16,40,44));im=d['im'];nm=np.array(d['names']+[''])[d['pid']];k=(nm=='wall');X=d['X'];b=np.tile(B8+.5,(66,58))[:520,:w]
    u=X[...,0]/.085;f=np.abs(u-np.round(u));st=(np.floor(u+.5)%2==0);yy=X[...,1]/.085;dot=(~st)&(np.hypot(u-np.round(u),(yy-np.round(yy)))<.13);v=.60+.05*st+.14*dot+.10*(X[...,1]-.2)-.13*(X[...,0])-.30*(1-d['ac'])+.03*vn(X*np.array([1,1,0]),40.,3);p=Q['mint'];im[k]=p[np.clip(np.floor(np.clip(v,0,.999)*11+(b-.5)*.8),0,10).astype(int)][k]
    full=im.copy();pj=lambda q:proj(cam,np.c_[q,np.full(len(q),ZW)],w)[:,:2];WA.doodles(full,pj,cam['ppm']);im[k]=full[k];return im,k
YAW=162
D0=dict(STP,rroot=(0,YAW,0),neck=(-6,0,0),waist=(0,0,0),shL=(6,0,-12),elL=(-24,0,0))
HC=camera(0,2,600,(.03,.27,0));HW_=400;WC=camera(0,7,300,(.02,.06,0))
def poses():
    f=A_+'poses.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    x0=(-88,28,-22,0,0);o=[]
    n=10
    for i in range(n):
        a=2*np.pi*i/n;x,y=.275+.055*np.cos(a),.365+.055*np.sin(a);g,_=aim(D0,np.array([x,y,ZW+.004]),x0);o.append(g)
    g,_=aim(D0,np.array([*WA.SUN[70],ZW+.004]),x0);r=dict(d=o,h=g);pickle.dump(r,open(f,'wb'));return r
def draw():
    p=poses();o=[]
    for g in p['d']:
        ex,tip=crayon(g);q=gshot(g,WC,lid=OP,aon=AO,extra=ex);q['tip']=proj(WC,tip[None])[0,:2];o.append(q)
    im,k=wallbg(WC,roomp());W1('wide',dict(bg=im,wall=k,d=o,cam=WC));show_([dict(im=im,m=np.ones_like(k),o=(0,0))]+o[::3],'wide')
    a=im.copy();q=o[2];y,x=q['o'][1],q['o'][0];h,w=q['m'].shape;a[y:y+h,x:x+w][q['m']]=q['ci'][q['m']];cv2.imwrite(HERE+'t/wide2.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0))
def hook():
    p=poses()['h'];F0=dict(STP,rroot=(0,-4,0),neck=(4,0,-4),waist=(3,0,0),shR=(-18,0,12),elR=(-112,10,0),shL=(4,0,-14),elL=(-22,0,0),twR=-60);o=[]
    ks=('rroot','neck','waist','shR','elR','shL','elL');tw0=p.get('twR',0)
    for i,u in enumerate((0,.12,.30,.48,.64,.78,.90,1.)):
        g=dict(p)
        for k in ks:g[k]=tuple(np.array(p.get(k,(0,0,0)),float)*(1-u)+np.array(F0.get(k,(0,0,0)),float)*u)
        g['twR']=tw0*(1-u)+(-60)*u;sw=math.sin(math.pi*u);g['neck']=(g['neck'][0],-34*sw,g['neck'][2]+6*sw);ex,tip=crayon(g);q=gshot(g,HC,w=HW_,lid=OP,aon=AO,extra=ex);q['tip']=proj(HC,tip[None],HW_)[0,:2];o.append(q);print(i,time.time()-t0,flush=True)
    fr={}
    for n,(dn,l,sm) in dict(a=(0,OP,1.3),b=(0,1.,1.3),c=(4,OP,1.3)).items():g=dict(F0,neck=(4,dn,-4-dn));ex,_=crayon(g);fr[n]=gshot(g,HC,w=HW_,lid=l,sm=sm,aon=AO,extra=ex)
    im,k=wallbg(HC,roomp()[:3],HW_);W1('hook',dict(bg=im,wall=k,s=o,f=fr,cam=HC));show_(o[::2]+[fr['a'],fr['b']],'hook')
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
