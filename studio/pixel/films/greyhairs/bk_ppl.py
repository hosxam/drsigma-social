"""the patient, the postman and the runner: real skin mesh with clothes, walking to the LEFT (so we see their left side, front of the body on the left)"""
import sys;sys.path[:0]=['/home/claude/px/vid/quietpressure']
from me import *
import me
from scipy.interpolate import CubicSpline
OUT='/home/claude/px/vid/greyhairs/'
BLKH=hx('060509 0c0a10 141118 1c1822 26222e 322e3c 423e4e 58546a 78748a a09cb0 d0ccdc')
SALT=hx('0c0c12 17171f 24242e 34343f 464653 5c5c6a 767684 94949f b2b2ba d0d0d6 ececf0')
GRNP=hx('04181a 08282a 0c3c3c 125450 1a6e66 268a7c 40a694 66c0ac 94d8c6 c4ece0 f0fbf6')
SKYB=hx('0c1c3a 142c56 1e4076 2c5898 3e74b6 5a92ce 7cb0e0 a2caee c6e0f7 e2f0fb ffffff')
INKB=hx('070a18 0d1228 161d3c 212b54 2f3c6e 40508a 5668a4 7486bc 9cacd4 c6d0e8 eef2fa')
ORG=hx('3a0e04 5e1a08 8a2c0c b84412 dc6218 f28228 fca044 ffbc6c ffd69c ffeccc ffffff')
CHAR=hx('0a0a10 13131c 1e1e2a 2b2b3a 3a3a4c 4c4c60 626278 7e7e94 a2a2b4 c8c8d4 f0f0f6')
LIME=hx('182604 2a400a 426010 5e8418 7ca824 9cc83a badf5e d2ee8a e6f8b8 f4fcde ffffff')
SKL2=('h_skinc','.',(P_['skin']*.75+P_['skindark']*.25).astype(np.uint8),'skin')
SKR=('h_skinc','.',(P_['skin']*.35+P_['skindark']*.65).astype(np.uint8),'skin')
reg('h_sho',shell(lambda c:(c[:,1]<-.800-.040*np.clip((c[:,2]-.0)/.05,0,1))&~isarm(c),.0125,5))
# postal cap : crown + peak
def cap():
    c=np.array([0,.846,-.008]);n=64;a=np.linspace(0,2*np.pi,n,endpoint=False);R=[]
    for r,y in((1.00,-.012),(1.02,.0),(1.02,.030),(1.10,.046),(1.14,.060),(1.06,.074),(.80,.082),(.4,.085),(.01,.086)):R.append(np.stack([c[0]+.096*r*np.sin(a),np.full(n,c[1]+y)+.010*np.cos(a)*(y>.04),c[2]+.118*r*np.cos(a)],1))
    crown=loft(R);b=loft(R[1:3]);b=trimesh.Trimesh((b.vertices-c)*[1.02,1,1.02]+c,b.faces,process=False);pk=[]
    t=np.linspace(-1.05,1.05,30)
    for q,dy in((0.,0.),(.5,-.010),(1.,-.022),(1.,-.027),(0,-.006)):pk.append(np.stack([c[0]+(.096+.004*q)*np.sin(t),np.full(30,c[1]+.004+dy),c[2]+.118*np.cos(t)+.052*q*np.cos(t*1.35)],1))
    V=np.concatenate(pk);F=[]
    for j in range(4):
        for i in range(29):p=j*30+i;F+=[[p,p+1,p+30],[p+1,p+31,p+30]]
    return crown,b,trimesh.Trimesh(V,np.array(F),process=False)
a,b,p=cap();reg('h_hair_c',a);reg('h_hair_b',b);reg('h_hair_p',p)
# satchel on his left hip, strap over the right shoulder
SA=np.array([.245,.02,.01]);reg('q_bag',rbox(SA[0]-.045,SA[0]+.045,SA[1]-.13,SA[1]+.10,SA[2]-.15,SA[2]+.15,.022,4));reg('q_flap',rbox(SA[0]-.050,SA[0]+.054,SA[1]-.03,SA[1]+.112,SA[2]-.156,SA[2]+.156,.02,4))
reg('q_let',cat(*[BX(SA[0]-.030+i*.018,SA[0]-.024+i*.018,SA[1]+.05,SA[1]+.165-.012*(i%2),SA[2]-.11+.03*i,SA[2]+.06+.02*i) for i in range(4)]))
def strap(s):
    P=[(.235,.06,s*.13),(.20,.17,s*.150),(.12,.33,s*.160+.004),(.01,.48,s*.158+.006),(-.09,.585,s*.105-.004),(-.118,.632,-.02)];return P
def ribbon(P,w=.020,n=30):
    from scipy.interpolate import CubicSpline as C;P=np.array(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];Q=C(d,P)(np.linspace(0,d[-1],n));return tube(Q,.0125)
reg('q_strap',cat(ribbon(strap(1)),ribbon(strap(-1))));reg('q_clip',cat(BX(SA[0]+.052,SA[0]+.062,SA[1]-.045,SA[1]-.005,SA[2]-.02,SA[2]+.02)))
reg('h_hair_h',loft([np.stack([.0955*r*np.sin(np.linspace(0,2*np.pi,60,endpoint=False)),y-.012*np.cos(np.linspace(0,2*np.pi,60,endpoint=False))*-1,-.012+.1175*r*np.cos(np.linspace(0,2*np.pi,60,endpoint=False))],1) for r,y in((.97,.846),(1.035,.850),(1.04,.866),(1.0,.872))]))
_po=me.poser
def poser(P):
    f=_po(P);B=np.array([[0,.30,0],[.1,.30,0],[0,.40,0],[0,.30,.1]])
    def go(v,n):
        if n.startswith('h_hair'):return f(v,'h_hair')
        if n.startswith('q_'):q=f(B,'h_x');M=np.stack([(q[i]-q[0])/.1 for i in(1,2,3)],1);return (np.asarray(v)-B[0])@M.T+q[0]
        return f(v,n)
    return go
me.poser=poser;room.poser=poser
me.V_={n:np.asarray(O._C[n][0][1].vertices,float)[::5] for n in('h_skinc','h_sho')};me.FL_=-.93
PH=[0,.12,.25,.38,.50,.62,.75,.88,1];cs=lambda y:CubicSpline(PH,y,bc_type='periodic');WH,WK,WA=map(cs,([-25,-15,-1,11,16,3,-18,-28,-25],[5,16,9,6,18,50,58,20,5],[-5,7,-2,-10,5,20,2,-7,-5]))
def walk(p,arm=1.,**k):
    a,b=p%1,(p+.5)%1;s=float(WH(a))+7;u=float(WH(b))+7;P=dict(rroot=(2,0,0),waist=(1,4*math.sin(2*np.pi*p),0),neck=(1,-3*math.sin(2*np.pi*p),0),hipL=(float(WH(a)),0,0),hipR=(float(WH(b)),0,0),knL=(float(WK(a)),0,0),knR=(float(WK(b)),0,0),anL=(float(WA(a)),0,0),anR=(float(WA(b)),0,0),shL=(u*.9*arm,0,-13),shR=(s*.9*arm,0,13),elL=(-20+u*.3,0,0),elR=(-20+s*.3,0,0));P.update(k);return me.gr(P)
POST=[SKL2,('h_brow','.',BLKH,'x'),('h_hair','.',BLKH,'skin'),('h_hair_c','.',INKB,'bone'),('h_hair_b','.',hx('8a5a0a b87c14 e0a828 f8d060 fff0a8'),'x'),('h_hair_p','.',CHAR,'cartilage'),('h_under','.',SKYB,'smooth'),('h_tee','.',SKYB,'bone'),('h_coll','.',INKB,'x'),('h_trou','.',INKB,'bone'),('h_sho','.',CHAR,'cartilage'),('q_bag','.',RD,'bone'),('q_flap','.',RD,'bone'),('q_let','.',WHT,'x'),('q_strap','.',RD,'x'),('q_clip','.',YEL,'x')]
RUNR=[SKR,('h_hair','.',BLKH,'skin'),('h_brow','.',BLKH,'x'),('h_hair_h','.',WHT,'x'),('h_under','.',ORG,'smooth'),('h_tee','.',ORG,'bone'),('h_trim','.',WHT,'x'),('h_trou','.',CHAR,'bone'),('h_sho','.',LIME,'bone')]
PAT=[SKL,('h_hair','.',SALT,'skin'),('h_brow','.',BLKH,'x'),('h_under','.',GRNP,'smooth'),('h_tee','.',GRNP,'bone'),('h_coll','.',WHT,'x'),('h_trim','.',WHT,'x'),('h_trou','.',INKB,'bone'),('h_sho','.',WHT,'bone')]
YW=-62
FULLV=dict(yaw=YW,pitch=4,w=300,h=360,ext=2.02,cen=(0,.0,0))
ACHE=dict(waist=(11,0,0),neck=(6,0,0),shL=(46,10,-16),elL=(-70,-46,0),shR=(-4,0,14),elR=(-22,0,0),hipL=(-4,0,0),hipR=(6,0,0),knL=(6,0,0),knR=(4,0,0))
if __name__=='__main__' and sys.argv[1]=='t':
    t=time.time();o=[spr(POST,walk(.0),aon=5,**FULLV),spr(POST,walk(.3),aon=5,**FULLV),spr(RUNR,gr(hbake.run(.1)),aon=5,**dict(FULLV,w=360)),spr(PAT,walk(.55),beard=True,aon=5,**FULLV)]
    for sh,el in(((46,10,-16),(-70,-46,0)),((56,0,-26),(-95,-30,0)),((40,-30,-20),(-85,-60,20)),((60,20,-10),(-100,0,30))):o.append(spr(PAT,gr(dict(ACHE,shL=sh,elL=el)),beard=True,SM=-.6,aon=5,**FULLV))
    print(time.time()-t);cv2.imwrite(OUT+'t/ppl.png',np.concatenate([np.where(x['m'][...,None],x['im'],np.uint8([200,150,130])) for x in o],1)[...,::-1])
# ------------------------------------------------ everything else
_p2=poser
def poser(P):
    f=_p2(P);return lambda v,n:(np.asarray(v,float) if n.startswith('b_') else f(v,n))
me.poser=poser;room.poser=poser
MATT=hx('1a1c3a 2a2e56 3e4474 565e92 727cae 929cc6 b2bada d0d6ea e8ecf6 fafbff ffffff');BLK_=hx('0c0a2a 18143e 262056 383070 4c448c 645ca6 807abe a09cd2 c2c0e4 e2e0f4 ffffff')
WHTG=hx('2c3440 4a5462 687484 8896a4 a8b4c0 c4ced6 dae2e6 ecf0f2 f8fafa ffffff ffffff');TEALG=hx('042028 083440 0e4c5c 166878 248696 3ca4b0 60c0c6 8cd8d8 b8ecea dcf8f6 ffffff')
def gantry():
    a=np.linspace(0,2*np.pi,80,endpoint=False);sq=lambda r,p:(np.sign(np.cos(a))*np.abs(np.cos(a))**p*r,np.sign(np.sin(a))*np.abs(np.sin(a))**p*r);R=[]
    for r,z,p in((.42,-.40,1.),(.42,.30,1.),(.46,.38,1.),(.54,.42,.95),(.86,.40,.72),(.92,.34,.70),(.92,-.36,.70),(.86,-.42,.72),(.42,-.42,1.)):x,y=sq(r,p);R.append(np.stack([x,y+.05,np.full(80,z)],1))
    ring=[np.stack([sq(r,1.)[0],sq(r,1.)[1]+.05,np.full(80,z)],1) for r,z in((.455,.380),(.50,.408),(.52,.414),(.50,.42),(.455,.390))];return loft(R),loft(ring)
def scanner():
    g,r=gantry();reg('b_gan',g);reg('b_rin',r);reg('b_tab',rbox(-.24,.24,-.27,-.20,-.35,1.9,.03,4));reg('b_ped',rbox(-.20,.20,-.95,-.27,.75,1.6,.05,4));o=[]
    for z in np.linspace(1.55,.62,8):
        P=dict(rroot=(-90,0,0),root=(0,-.09,z),neck=(6,0,0),shL=(0,0,-14),shR=(0,0,14),elL=(-6,0,0),elR=(-6,0,0));t_=rbox(-.24,.24,-.27,-.20,z-1.05,z+1.0,.03,4);reg('b_tab',t_)
        o.append(spr(PAT+[('b_gan','.',WHTG,'cartilage'),('b_rin','.',TEALG,'x'),('b_tab','.',TEALG,'x'),('b_ped','.',WHTG,'x')],P,beard=False,aon=10,yaw=-38,pitch=14,w=300,h=520,ext=3.1,cen=(-.0,-.05,.62)))
    return o
def bed():
    P=dict(rroot=(-90,0,0),root=(0,-.14,0),neck=(16,0,0),shL=(2,0,-10),shR=(2,0,10),elL=(-14,0,0),elR=(-14,0,0),anL=(30,0,0),anR=(30,0,0))
    reg('b_mat',rbox(-.50,.50,-.44,-.24,-1.02,1.02,.05,5));reg('b_pil',rbox(-.34,.34,-.25,-.13,-1.0,-.66,.055,5));reg('b_fr',cat(rbox(-.54,.54,-.56,-.44,-1.06,1.06,.02,4),rbox(-.54,.54,-.56,.12,-1.12,-1.05,.03,4)))
    xs=np.linspace(-.56,.56,60);zs=np.linspace(-.18,1.03,60);V=[];Z=vn(np.stack([np.repeat(xs,60),np.tile(zs,60),np.zeros(3600)],1),7,3)
    for i,x in enumerate(xs):
        for j,z in enumerate(zs):
            h=.27*np.exp(-(abs(x)/.27)**4)*(1-.30*ss_(z,.2,.8))+.03*Z[i*60+j]*.6;V.append((x,-.225+max(0,h) if abs(x)<.51 else -.225-(abs(x)-.51)*4.,z))
    F=[]
    for i in range(59):
        for j in range(59):a=i*60+j;F+=[[a,a+1,a+60],[a+1,a+61,a+60]]
    reg('b_blk',trimesh.Trimesh(np.array(V),np.array(F),process=False));o=[]
    for op in(1.,.0,):o.append(spr(PAT+[('b_mat','.',MATT,'x'),('b_pil','.',WHT,'bone'),('b_fr','.',WALN,'x'),('b_blk','.',BLK_,'bone')],P,beard=False,open=op,SM=-.8,aon=14,yaw=-62,pitch=24,w=300,h=360,ext=2.0,cen=(0,-.15,.0)))
    return o
def scale_():
    reg('b_sc',rbox(-.24,.24,-.99,-.945,-.17,.42,.03,5));a=np.linspace(0,2*np.pi,50,endpoint=False);reg('b_dl',loft([np.stack([r*np.sin(a),np.full(50,y),.285+r*np.cos(a)],1) for r,y in((.115,-.945),(.115,-.935),(.10,-.934),(.001,-.934))]))
    P=dict(ST,hipL=(0,0,-6.5),hipR=(0,0,6.5));f=me.gr(P);d=spr(PAT+[('b_sc','.',TEALG,'cartilage'),('b_dl','.',WHT,'x')],f,aon=14,yaw=-14,pitch=52,w=300,h=520,ext=.95,cen=(0,-.80,.10));v=d['view'];pr=lambda q:tuple(((np.array(q)-v['c'])@v['R'].T)[:2]*v['s']*np.array([1,-1])+np.array([150,260]));d['dial']=[pr((r*math.sin(q),-.932,.285+r*math.cos(q))) for r in(0,.09,.07) for q in np.linspace(-1.9,1.9,21)];return [d]
LAD=hx('3a2c08 5e480e 8a6c18 b49026 d6b03a eccc5c f8e28c fff2c0 ffffff')
def fall():
    r=[cyl((s*.20,-.93,.0),(s*.16,1.15,-.45),.024) for s in(-1,1)]+[cyl((-.19+.04*i/8,-.70+i*.235,-.05-.051*i),(.19-.04*i/8,-.70+i*.235,-.05-.051*i),.018) for i in range(8)];reg('b_lad',cat(*r));o=[]
    l=spr([('b_lad','.',LAD,'x')],{},yaw=-62,pitch=4,w=300,h=420,ext=2.3,cen=(0,.10,-.15),aon=8) if 0 else None
    d=sprite([('b_lad','.',LAD,'x')],yaw=-62,pitch=4,w=300,h=420,ext=2.3,cen=(0,.10,-.15),aon=8);o.append(dict(im=d['im'],m=d['m'],pts={}))
    for sh in(0,14,-10):
        P=dict(waist=(-10,0,0),neck=(-16,0,0),shL=(-120+sh,0,-30),shR=(-95-sh,0,34),elL=(-30,0,0),elR=(-40,0,0),hipL=(-62+sh,0,0),hipR=(-34-sh,0,0),knL=(58,0,0),knR=(40+sh,0,0),anL=(10,0,0),anR=(16,0,0));o.append(spr(PAT,P,beard=False,SM=-.9,mouth=.6,brow=.0,aon=10,yaw=-62,pitch=4,w=420,h=420,ext=2.3,cen=(0,0,0)))
    return o
def head(nm,n=10):
    o=[];HV2=dict(yaw=-38,pitch=0,w=300,h=360,ext=.42,cen=(.0,.775,.0),aon=18)
    W_=hx('3a3c48 5a5c6a 7c7e8c 9c9eaa b8bac4 d0d2d8 e2e4e8 f0f1f4 fafafc ffffff ffffff');Z_=[dict(neck=(0,0,0))]
    for i in range(n):
        k=i/(n-1);H_=(BLKH*(1-k)+W_*k).astype(np.uint8);L=[SKL,('h_hair','.',H_,'skin'),('h_brow','.',(BLKH*(1-k*.6)+W_*k*.6).astype(np.uint8),'x'),('h_under','.',GRNP,'smooth'),('h_tee','.',GRNP,'bone'),('h_coll','.',WHT,'x')]
        o.append(spr(L,{},beard=False,SM=.9,**HV2))
    return o
def glasst():
    P=dict(shL=(-62,0,-6),shR=(-62,0,6),elL=(-20,0,0),elR=(-20,0,0));o={}
    for n,L in(('post',[q for q in POST if not q[0].startswith('q_')]),('run',RUNR),('pat',PAT)):o[n]=spr(L,P,aon=10,yaw=-90,pitch=0,w=300,h=520,ext=.52,cen=(0,.20,.008))
    return o
WEAK=lambda k:dict(waist=(4+14*k,0,-5*k),neck=(4+12*k,0,0),hipL=(-6-42*k,0,0),knL=(8+74*k,0,0),anL=(-2+2*k,0,0),hipR=(2-8*k,0,0),knR=(4+22*k,0,0),anR=(-4-10*k,0,0),shL=(-6-20*k,0,-16-14*k),shR=(6-30*k,0,16+20*k),elL=(-20-20*k,0,0),elR=(-20-20*k,0,0))
BIG=dict(yaw=-58,pitch=3,w=300,h=520,ext=1.30,cen=(0,.30,.0))
J_=dict(post=lambda:[spr(POST,walk(i/12),SM=1.,mouth=.2,aon=10,**FULLV) for i in range(12)],run=lambda:[spr(RUNR,gr(hbake.run(i/12),.055*max(0,math.sin(4*np.pi*(i/12-.14)))),SM=1.,mouth=.3,aon=10,**dict(FULLV,w=380)) for i in range(12)],
 pat=lambda:[spr(PAT,walk(i/12),beard=False,SM=1.,mouth=.2,aon=10,**FULLV) for i in range(12)],ache=lambda:idle(PAT,ACHE,beard=False,SM=-.8,aon=14,**BIG),okb=lambda:idle(PAT,dict(neck=(2,-10,0),shL=(4,0,-14),shR=(0,0,14),elL=(-18,0,0),elR=(-18,0,0)),beard=False,SM=1.,mouth=.3,aon=14,**BIG),
 walkb=lambda:[spr(PAT,walk(i/12),beard=False,SM=1.,mouth=.2,aon=10,**dict(BIG,ext=1.5,cen=(0,.2,0))) for i in range(12)],
 front=lambda:idle(PAT,dict(ST,neck=(4,0,0)),beard=False,SM=-.7,yaw=0,pitch=2,w=300,h=520,ext=.80,cen=(0,.62,0),aon=14),weak=lambda:[spr(PAT,gr(WEAK(k)),beard=False,SM=-.9,mouth=.2,aon=10,**FULLV) for k in np.linspace(0,1,8)],
 frontok=lambda:idle(PAT,dict(ST,neck=(1,0,0)),beard=False,SM=1.,mouth=.35,yaw=0,pitch=2,w=300,h=520,ext=.80,cen=(0,.62,0),aon=14),scan=scanner,bed=bed,scale=scale_,fall=fall,head=lambda:head('pat'),glasst=glasst)
if __name__=='__main__' and sys.argv[1]!='t':
    for k in sys.argv[1:]:
        t=time.time();d=J_[k]();dl=list(d.values()) if isinstance(d,dict) else d
        for q in dl:
            if k!='glasst':q.pop('pid',None)
        pickle.dump(d,open(OUT+f'a/{k}.pkl','wb'));print(k,len(dl),round(time.time()-t),flush=True);z=[np.where(x['m'][...,None],x['im'],np.uint8([200,150,130])) for x in dl][:12];h=max(q.shape[0] for q in z);w=max(q.shape[1] for q in z);z=[np.pad(q,((0,h-q.shape[0]),(0,w-q.shape[1]),(0,0))) for q in z];n=6
        while len(z)%n and len(z)>n:z.append(z[0]*0)
        cv2.imwrite(OUT+f't/{k}.png',np.concatenate([np.concatenate(z[i:i+n],1) for i in range(0,len(z),n)],0)[...,::-1])
