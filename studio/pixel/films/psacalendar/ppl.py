"""the man (61, grey hair, always dressed): on his bike, walking to a door, sliding into the MRI ring; plus the rooms"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from world import *
import world as WO,math,time
HERE='/home/claude/px/vid/psacalendar/';t0=time.time()
SG=hx('0c1c18 163028 22463a 32604e 447a62 5a9478 76ac90 98c4aa bcdac6 dcece0 f4faf4');PLUM=hx('100a14 1c1222 2a1c34 3a2846 4c365a 604870 785e86 94789c b298b4 d0bccc eee2ea')
SKX=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8)
def ST(P):O._C[P[0]]=[(P[0],P[1])]
def him(shirt=SG,tr=PLUM,helm=False):
    L=[('h_under','.',shirt,'bone'),('h_skinc','.',SKX,'skin'),('h_hair','.',HAIRS,'skin'),('h_brow','.',HAIRS,'x'),('h_trou','.',tr,'bone'),('h_boot','.',P2['walnut'],'bone'),('h_shirt','.',shirt,'bone'),('h_coll','.',shirt,'x')]
    return L+([('b_hel','.',hx('4a2004 7a3a08 ac5a0c d67e14 f0a028 fac04c ffd878 ffeaa8 fff6d4 ffffff'),'cartilage'),('b_hin','.',P2['dark'],'x'),('b_strap','.',P2['dark'],'x')] if helm else [])
# ---- bicycle helmet: dark inner shell, bright ribs
def ell(a0,a1,off,nu=60,nv=26,y0=.0):
    """patch of the helmet shell; a = angle across, along the head front to back"""
    c=np.array([0,.822,-.006]);R_=[]
    V=[];F=[]
    for i in range(nv):
        a=np.radians(lp_(a0,a1,i/(nv-1)))
        for j in range(nu):
            b=np.radians(lp_(-8,192,j/(nu-1)));x=np.sin(a);r=np.cos(a);bump=off*(1-abs(2*i/(nv-1)-1)**4);V.append(c+np.array([(.101+bump)*x,(.104+bump)*np.sin(b)*r+ .004,(.135+bump)*np.cos(b)*r]))
    for i in range(nv-1):
        for j in range(nu-1):p=i*nu+j;F+=[[p,p+1,p+nu],[p+1,p+nu+1,p+nu]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
ST(('b_hel',cat(*[ell(a,b,.022,nv=9) for a,b in((-78,-56),(-48,-30),(-20,20),(30,48),(56,78))])));ST(('b_hin',ell(-80,80,.004)))
ST(('b_strap',cat(*[cyl((s*.088,.82,.03),(s*.050,.700,.045),.004) for s in(-1,1)])))
_ps=WO.poser
def poserX(P):
    f=_ps(P);return lambda v,n:f(v,'h_helm' if n in('b_hel','b_hin','b_strap') else n) if n[:2]=='h_' or n in('b_hel','b_hin','b_strap') else v
# ---- bicycle, faces +x, ground at y=0
WR=.335;RW,FW=(-.46,WR),(.56,WR);BB=np.array([.02,.285,0]);SEAT_=np.array([-.17,.90,0]);HB=np.array([.46,.98,0])
def bike(q,hide=False):
    t=lambda a,b,r=.016:cyl(tuple(a),tuple(b),r)
    P=[];T=[];S=[];K=[]
    for (x,y) in(RW,FW):
        m=trimesh.creation.torus(WR-.02,.020,major_sections=60,minor_sections=10);T.append(trimesh.Trimesh(m.vertices+[x,y,0],m.faces,process=False));m=trimesh.creation.torus(WR-.045,.010,major_sections=60,minor_sections=8);S.append(trimesh.Trimesh(m.vertices+[x,y,0],m.faces,process=False))
        for i in range(9):a=q*2*np.pi*-1.*1.0+i*2*np.pi/9;S.append(cyl((x,y,.0),(x+(WR-.045)*np.cos(a),y+(WR-.045)*np.sin(a),0),.0035))
        S.append(cyl((x,y,-.045),(x,y,.045),.022))
    ST0=SEAT_+[0.018,-.10,0];HT=np.array([.40,.78,0]);HTb=np.array([.435,.66,0]);r=np.array([RW[0],RW[1],0]);f=np.array([FW[0],FW[1],0])
    P+=[t(BB,ST0,.018),t(ST0+[.01,-.06,0],HT,.018),t(BB,HTb,.021),t(HT,HTb,.022)]
    for s in(-1,1):P+=[t(BB+[0,0,s*.02],r+[0,0,s*.04],.010),t(ST0+[0,-.06,s*.015],r+[0,0,s*.04],.009),t(HTb+[0,-.02,s*.035],f+[0,0,s*.045],.013)]
    S+=[t(ST0,SEAT_+[0,-.03,0],.013),t(HT,HT+[-.02,.11,0],.013),t(HT+[-.02,.11,0],HB+[-.02,-.05,0],.013),cyl((HB[0]-.02,HB[1]-.05,-.19),(HB[0]-.02,HB[1]-.05,.19),.013)]
    for s in(-1,1):K+=[cyl((HB[0]-.02,HB[1]-.05,s*.19),(HB[0]+.05,HB[1]-.03,s*.19),.018)]
    v=rbox(-.15,.13,-.025,.022,-.075,.075,.022,4);w=v.vertices.copy();w[:,2]*=1-.68*ss_(w[:,0],-.03,.11);w[:,1]+=.018*ss_(-w[:,0],.02,.14);K.append(trimesh.Trimesh(w+SEAT_,v.faces,process=False))
    c=BB+[0,0,.05];S.append(cyl(tuple(BB+[0,0,.04]),tuple(BB+[0,0,.048]),.085))
    for s,ph in((1,0),(-1,np.pi)):
        a=-q*2*np.pi+ph;e=BB+[.165*np.cos(a),.165*np.sin(a),s*.06];S.append(t(BB+[0,0,s*.06],e,.011));K.append(rbox(e[0]-.045,e[0]+.045,e[1]-.012,e[1]+.012,s*.13-.05,s*.13+.05,.008,2))
    ST(('k_fr',cat(*P)));ST(('k_ty',cat(*T)));ST(('k_st',cat(*S)));ST(('k_bl',cat(*K)))
BK=[('k_fr','.',hx('2c040c 560a18 861224 b61e30 da3a3c f0604e fc8c6c ffb898 ffdcc8 fff4ea ffffff'),'cartilage'),('k_ty','.',P2['dark'],'x'),('k_st','.',P_l['steel'],'cartilage'),('k_bl','.',P2['dark'],'cartilage')]
def ride(q):
    """q = crank phase 0..1, clockwise seen from his left?? -> he faces +x, turning forward"""
    a=-q*2*np.pi;hy=SEAT_[1]+.075;hx_=SEAT_[0]+.03;P=dict(rroot=(0,90,0),root=(hx_,hy,0),waist=(40+1.*math.sin(4*math.pi*q),0,0),neck=(-30,0,0))
    ped=lambda ph:(BB[0]+.165*math.cos(a+ph)-hx_-.065,BB[1]+.165*math.sin(a+ph)+.115)
    WO.legs(P,hy,ped(math.pi),ped(0),8,8)
    P.update(armik());return P
_AK=None
def armik():
    """palm on the grip; solved once"""
    global _AK
    if _AK is None:
        from scipy.optimize import minimize
        v=SKN.vertices;k=(v[:,0]>.40)&isarm(v);h=v[k];tip=h[np.argsort(h[:,1])[:60]].mean(0);palm=np.array([h[(h[:,1]>tip[1]+.07)&(h[:,1]<tip[1]+.12)].mean(0)])[0];wr=h[(h[:,1]>tip[1]+.17)&(h[:,1]<tip[1]+.20)].mean(0) if ((h[:,1]>tip[1]+.17)&(h[:,1]<tip[1]+.20)).any() else palm+[0,.09,0]
        Q=np.array([palm,wr,tip]);B=dict(rroot=(0,90,0),root=(SEAT_[0]+.03,SEAT_[1]+.075,0),waist=(40,0,0),neck=(0,0,0));tg=np.array([HB[0]+.02,HB[1]-.015,-.19])
        def f(x):
            P=dict(B,shL=(x[0],x[1],x[2]),elL=(x[3],x[4],0),twL=x[5]);q=_ps(P)(Q,'h_skinc');d=q[2]-q[1];d/=np.linalg.norm(d)+1e-9;return 400*((q[0]-tg)**2).sum()+.35*((d-np.array([.93,-.36,0]))**2).sum()+1.2e-4*(x[1]**2+(x[2]*1.6)**2+(x[4]*.6)**2)+4e-5*(x[5]-85)**2+1e-4*max(0,x[3])**2
        b=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=2500,xatol=.05,fatol=1e-5)) for x0 in([-50,0,-5,-20,0,85],[-70,0,-5,-10,10,60],[-30,0,-5,-50,-10,85])),key=lambda r:r.fun);x=b.x;print('ik',b.fun,x.round(1))
        _AK=dict(shL=(x[0],x[1],x[2]),elL=(x[3],x[4],0),twL=x[5],shR=(x[0],-x[1],-x[2]),elR=(x[3],-x[4],0),twR=x[5])
    return _AK
CB=dict(yaw=-14,pitch=8,ext=520/182.,cen=(.05,.80,0),w=300,h=520)
def rs(P,L,cm,aon=14,**f):
    d=sprite(L,deform=(lambda g:(lambda v,n:g(v,n)))(poserX(P)) if P else None,aol=.12,aon=aon,**cm)
    if P:paint(d,P,beard=False,**f)
    return dict(im=d['im'],m=d['m'],view=d['view'],pix=None,P=d['P'].astype(np.float16),pid=d['pid'].astype(np.int8),names=d['names'])
# ---- MRI room
def se(rx,ry,z,p,n=72,cy=0.):
    a=np.linspace(0,2*np.pi,n,endpoint=False);c,s=np.cos(a),np.sin(a);return np.stack([rx*np.sign(c)*np.abs(c)**p,cy+ry*np.sign(s)*np.abs(s)**p,np.full(n,z)],1)
CYM=.98
def mri():
    R_=[se(.36,.36,-1.2,1,cy=CYM),se(.36,.36,.30,1,cy=CYM),se(.38,.38,.38,1,cy=CYM),se(.44,.44,.44,1,cy=CYM),se(.60,.60,.46,.92,cy=CYM),se(.86,.84,.42,.62,cy=CYM),se(.94,.92,.34,.55,cy=CYM),se(.96,.94,.20,.52,cy=CYM),se(.96,.94,-1.2,.52,cy=CYM)];m=loft(R_);m.fix_normals();ST(('m_body',m))
    th=trimesh.creation.torus(.452,.016,major_sections=70,minor_sections=8);ST(('m_glow',trimesh.Trimesh(th.vertices+[0,CYM,.452],th.faces,process=False)))
    ST(('m_foot',rbox(-.86,.86,0,.12,-1.1,.36,.03,3)));ST(('m_floor',BX(-4,4,-.05,0,-2.4,4)));ST(('m_wall',BX(-4,4,0,4,-2.2,-2.1)))
    ST(('m_strip',cat(*[BX(x,x+.02,0,4,-2.1,-2.08) for x in np.arange(-3.2,3.2,.8)],BX(-4,4,1.05,1.10,-2.1,-2.07))))
    ST(('m_ped',rbox(-.20,.20,0,.66,.75,2.3,.05,4)));ST(('m_btn',cat(*[cyl((.66,CYM+.42-i*.10,.36),(.66,CYM+.42-i*.10,.44),.026) for i in range(3)])))
def tab(z):ST(('m_tab',cat(rbox(-.25,.25,.70,.75,z-1.15,z+1.05,.02,3))));ST(('m_pil',rbox(-.17,.17,.75,.81,z-1.02,z-.72,.025,3)))
WHT=hx('2a3050 444c70 626c90 828cae a2acc8 bfc8dc d6dcea e8ecf4 f6f8fc ffffff ffffff')
MR=[('m_floor','.',hx('10102a 1a1a3e 262852 343868 464c80 5c6498 7680b0 98a2c8 bcc4de dce2f0 f6f8fe'),'x'),('m_wall','.',hx('14102c 201a42 2e285a 3e3a74 524e8e 6a68a6 8886be aaa8d4 cccae8 e6e4f6 ffffff'),'x'),('m_strip','.',hx('241c4a 383070 504a92 6c68b0 8e8cca b2b0e0 d2d0f0 ecebfa ffffff'),'x'),('m_body','.',WHT,'cartilage'),('m_glow','.',hx('2a8cb0 4ab8d4 78dcec b0f2f8 e4ffff'),'x'),('m_foot','.',PLUM,'x'),('m_ped','.',WHT,'cartilage'),('m_tab','.',hx('121830 1e2848 2e3c64 425482 5a70a0 7a90bc a0b2d4 c6d2e8 e8eef8 ffffff'),'x'),('m_pil','.',WHT,'x')]
CM=dict(yaw=-27,pitch=17,ext=520/190.,cen=(.08,.92,.55),w=300,h=520)
def lying(z):
    # rroot x=-90: head toward -z, face up
    return dict(rroot=(-90,0,0),root=(0,.75+.115,z-.02),neck=(10,0,0),shL=(2,0,-16),shR=(2,0,16),elL=(-14,0,0),elR=(-14,0,0),hipL=(-3,0,0),hipR=(-3,0,0),knL=(5,0,0),knR=(5,0,0))
# ---- corridor and the door
def corridor():
    ST(('c_floor',BX(-4,4,-.05,0,-1.9,4)));ST(('c_wall',cat(BX(-4,.10,.95,4,-1.05,-1),BX(1.02,4,.95,4,-1.05,-1),BX(.10,1.02,2.1,4,-1.05,-1))));ST(('c_dado',cat(BX(-4,.10,0,.92,-1.05,-1),BX(1.02,4,0,.92,-1.05,-1))));ST(('c_rail',cat(BX(-4,.04,.92,.97,-1.05,-.97),BX(1.08,4,.92,.97,-1.05,-.97),BX(-4,.04,0,.10,-1.05,-.985),BX(1.08,4,0,.10,-1.05,-.985))))
    ST(('c_frame',cat(BX(.03,.10,0,2.17,-1.05,-.95),BX(1.02,1.09,0,2.17,-1.05,-.95),BX(.03,1.09,2.1,2.17,-1.05,-.95))));ST(('c_in',BX(-.2,1.6,0,2.3,-1.9,-1.85)));ST(('c_plate',rbox(-.92,-.06,1.62,1.86,-1.0,-.975,.01,2)));ST(('c_pot',lathe([(.10,0),(.15,.30),(.16,.30),(.16,.34),(.13,.34),(.001,.32)],(-.42,0,-.74))))
    r=np.random.default_rng(2);L_=[]
    for i in range(16):
        a=r.uniform(0,6.28);b=r.uniform(.12,.30);h=r.uniform(.35,.72);p=np.array([-.42,.32,-.74]);e=p+[b*math.cos(a),h,b*math.sin(a)*.6];L_.append(grid(lambda u,v:tuple(p+(e-p)*u+np.array([(v-.5)*.10*math.sin(math.pi*u)**.7,-.10*u*u*0+.05*math.sin(math.pi*u),0])),14,5))
    ST(('c_leaf',cat(*L_)))
def leaf(a):
    m=cat(rbox(.105,1.015,.005,2.095,-1.02,-.98,.006,2));g=cat(BX(.20,.92,1.15,1.9,-.982,-.975),BX(.20,.92,.18,.95,-.982,-.975));h=cat(cyl((.20,1.03,-.93),(.32,1.03,-.93),.014),cyl((.20,1.03,-.98),(.20,1.03,-.93),.012));j=np.array([1.015,0,-1.]);R0=rot(0,a,0);f=lambda m:trimesh.Trimesh((m.vertices-j)@R0.T+j,m.faces,process=False)
    ST(('c_door',f(m)));ST(('c_pan',f(g)));ST(('c_han',f(h)))
SAND=hx('2a1810 442a1c 62402c 805a40 9c7656 b6926e ccac88 dec4a4 ecdac0 f6ecdc ffffff');TEA=hx('04181c 08282c 0e3c40 165256 20696c 308284 4a9c9c 6eb6b4 9acecb c8e6e2 f0faf8')
CO=[('c_floor','.',hx('1a1614 2c2622 403832 584e46 72665c 8c7e72 a6988a beb2a4 d4cabe e8e0d6 f8f4ee'),'x'),('c_wall','.',SAND,'x'),('c_dado','.',TEA,'x'),('c_rail','.',P2['cream'],'x'),('c_frame','.',P2['walnut'],'x'),('c_in','.',hx('8a5c14 c08a28 e8b848 fcdc7c fff2b8 ffffff'),'x'),('c_plate','.',P2['brass'],'x'),('c_pot','.',hx('2c0e08 4e1a10 742c1a 9a4226 bc5c36 d67c4e eaa070 f6c49c fce2cc ffffff'),'x'),('c_leaf','.',hx('061c0c 0c3016 164a22 226630 348442 50a05a 78ba78 a4d2a0 d0e8cc ffffff'),'x'),('c_door','.',P2['walnut'],'bone'),('c_pan','.',P2['walnut'],'bone'),('c_han','.',P2['brass'],'cartilage')]
CC_=dict(yaw=-20,pitch=8,ext=520/158.,cen=(.12,1.20,-.6),w=300,h=520)
def walk(q,x,z=-.40):
    """q step phase 0..1 = two steps"""
    s=math.sin(2*math.pi*q);c=math.cos(2*math.pi*q);hy=.900-.016*abs(s);P=dict(rroot=(0,112,0),root=(x,hy,z),waist=(4,3*s,0),neck=(2,0,0));L=(.21*s,.085+.07*max(0,c));R=(-.21*s,.085+.07*max(0,-c));WO.legs(P,hy,L,R,0,0);P.update(shL=(4+20*s,0,-7),shR=(4-20*s,0,7),elL=(-22,0,0),elR=(-22,0,0),twL=85,twR=85);return P
def sv(n,o):pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));print(n,round(time.time()-t0),flush=True)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'test' in A:
        o=[];bike(.1);o.append(rs(ride(.1),BK+him(helm=True),CB,8,open=.9));bike(.6);o.append(rs(ride(.6),BK+him(helm=True),CB,8,open=.9));mri();tab(.9);o.append(rs(lying(.9),MR+him(),CM,8,open=.8));tab(0.1);o.append(rs(lying(.1),MR+him(),CM,8,open=.8));corridor();leaf(0);o.append(rs(walk(.2,-.55),CO+him(),CC_,8,open=.9));leaf(-60);o.append(rs(walk(.75,.35),CO+him(),CC_,8,open=.9));cv2.imwrite(HERE+'w/ppl.png',np.concatenate([np.where(d['m'][...,None],d['im'],60) for d in o],1).astype(np.uint8)[...,::-1]);print(time.time()-t0)

    if 'ride' in A:
        o=[]
        for i in range(12):bike(i/12);o.append({k:v for k,v in rs(ride(i/12),BK+him(helm=True),CB,14,open=.9).items() if k in('im','m')})
        bike(.1);o.append({k:v for k,v in rs(None,BK,CB,16).items() if k in('im','m')});sv('ride',o)
    if 'mri' in A:
        mri();o=[]
        for i in range(9):z=1.0-.92*ss_(i/8,0,1);tab(z);o.append(rs(lying(z),MR+him(),CM,12,open=.9 if i!=4 else .1)['im'])
        sv('mri',o)
    if 'walk' in A:
        corridor();o=[]
        for i in range(16):q=i/15;leaf(-62*ss_(i,3,8));x=-.95+1.45*q;o.append(rs(walk(q*2.0,x,-.42 if 1 else 0),CO+him(),CC_,12,open=.9)['im'])
        sv('walk',o)
    cv2.imwrite(HERE+'w/ppl.png',np.concatenate([np.where(d['m'][...,None],d['im'],60) if isinstance(d,dict) else d for d in o[::max(1,len(o)//5)]],1).astype(np.uint8)[...,::-1])
