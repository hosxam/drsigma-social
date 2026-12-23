"""the pituitary as one small office: front lobe cut open, two desks, stalk coming in through the ceiling; workers are gland cells"""
import sys;sys.path.insert(0,'/home/claude/px/vid/overheard')
from bk_org import *
A_='/home/claude/px/vid/overheard/a/'
os.chdir('/home/claude/px');import art as ART;os.chdir('/home/claude/px/mesh')
S_=1300.;CW,CH_=460,600;CEN=(0,.030,0);CAM_=dict(w=CW,h=CH_,ext=CH_/S_,cen=CEN,yaw=0,pitch=15,aol=.03,edge=.006)
FL=-.070;TX_,MX=.077,-.077
GL=hx('2a0a1a 561630 842844 ae4458 cc666c e08c84 f0b0a0 f8cebc fee6d8 fff6ee ffffff');PO=hx('3a1a14 663420 90562e b67c4c d2a06c e6c090 f3d8b4 fceacc fff6e6 ffffff ffffff')
WD=hx('180a10 32181c 502a28 703e32 90563e ae724e c89066 dcae86 eccdaa f8e6d0 ffffff');BR_=hx('1e1006 442a0a 6e4812 98681c c08c2c deb048 f0cc6c fae49c fff6cc ffffff ffffff')
TE_=hx('041a1e 0a343a 125058 1c6e76 2e9096 4eb0b0 7ccac4 a8e0d8 d0f2ea f0fcf8 ffffff');PK=hx('30101e 5c2238 8a3a54 b45a70 d07e8c e4a2a6 f2c4c2 fadeda fef0ec ffffff ffffff')
VI=hx('140e30 261c50 3c3074 554a98 7268b8 928ad0 b2ace4 d0ccf2 e8e6fb f8f7ff ffffff')
CP=hx('200c08 46200e 703a1a 9a5828 be7c3e d8a05e eac286 f6deb2 fdf2da ffffff ffffff')
def shell_():
    N_=lambda Q,f,s:VN(Q.reshape(-1,3),f,s).reshape(Q.shape[:-1])
    def f(Q):
        o=ell(Q,(0,0,-.01),(.170,.120,.115));post=ell(Q,(.176,.010,-.060),(.050,.078,.060));st=cone(Q,(.020,.085,-.010),(.040,.240,-.010),.030,.024);tr_=cone(Q,(.150,.075,-.055),(.050,.200,-.020),.022,.018)
        o=smin(o,st,.035);p=smin(post,tr_,.03);o=smin(o,p,.012)+N_(Q,60,4)*.0022+N_(Q,190,6)*.0007
        cav=np.maximum(ell(Q,(0,0,-.01),(.153,.104,.098)),FL-Q[...,1]);ch=cone(Q,(.016,.050,-.004),(.040,.260,-.010),.017,.013);cav=smin(cav,ch,.012)
        o=np.maximum(o,-cav);k=np.clip((Q[...,1]-.074)/.030,0,1);k=k*k*(3-2*k);return np.maximum(o,Q[...,2]-(.030-.040*k))
    return mesh(f,(-.185,-.135,-.135),(.240,.243,.05),.0023)
def furn(x0,s,L):
    """desk with drawers, lamp, tray, blotter"""
    dy=FL+.040;J1=[bx((x0,dy,.002),(.047,.0028,.024),.002,4)]+[bx((x0+q*.036,(FL+dy)/2,.002),(.009,.0185,.021),.002,4) for q in(-1,1)]+[bx((x0,(FL+dy)/2+.004,.018),(.028,.013,.0016),.001,3)]
    reg('dk'+L,J(J1));reg('dr'+L,J([bx((x0+q*.036,FL+.010+.0115*i,.0235),(.0068,.0045,.0012),.001,2) for q in(-1,1) for i in(0,1)]));reg('kn'+L,J([ball_((x0+q*.036,FL+.010+.0115*i,.0255),(.0012,)*3,1) for q in(-1,1) for i in(0,1)]))
    lx=x0+s*.036;arm=spl([(lx,dy+.003,-.008),(lx+s*.004,dy+.022,-.010),(lx-s*.004,dy+.040,-.006),(lx-s*.014,dy+.040,.000)],24);reg('la'+L,J([tube(arm,.0014,10),cyl((lx,dy+.002,-.008),(lx,dy+.0052,-.008),.0068,20)]))
    th=np.linspace(0,2*np.pi,28,endpoint=False);c=np.array([lx-s*.0145,dy+.041,.001]);reg('ls'+L,loft([np.stack([c[0]+r*np.sin(th)-s*a*.35,np.full(28,c[1]-a),c[2]+r*np.cos(th)],1) for a,r in((-.003,.0002),(-.003,.0035),(.002,.0050),(.0125,.0115),(.0125,.0105),(.003,.0040))]));reg('lb'+L,ball_(c+[-s*.004,-.011,0],(.0048,)*3,2))
    reg('tr'+L,J([bx((x0-s*.030,dy+.0036,.004),(.0125,.0010,.014),.0008,2)]+[bx((x0-s*.030+q*.0125,dy+.0066,.004),(.0008,.0036,.014),.0006,2) for q in(-1,1)]+[bx((x0-s*.030,dy+.0066,.018),(.0125,.0036,.0008),.0006,2)]))
    reg('bk'+L,bx((x0,dy+.0034,.008),(.013,.0008,.011),.0006,2))
def misc():
    P=[];r=np.random.default_rng(6);Bt=[];Bm=[];S=[]
    for s,B in((1,Bt),(-1,Bm)):          # pigeon-holes: the stored grains
        x0=s*.077;z=-.088
        for j in range(4):S.append(bx((x0,.020+.0165*j,z),(.036,.0011,.013),.0008,3))
        for i in range(5):S.append(bx((x0-.036+.018*i,.020+.0248,z),(.0011,.0255,.013),.0008,3))
        for j in range(3):
            for i in range(4):
                for k in range(r.integers(2,5)):B.append(ball_((x0-.027+.018*i+(k%2-.5)*.0068,.0245+.0165*j+(k//2)*.0050,z+.006+r.uniform(-.002,.002)),(.0033,)*3,2))
    reg('sh',J(S));reg('gt',J(Bt));reg('gm',J(Bm))
    C=[]
    for s in(1,-1):                      # chutes through the floor
        x=s*.133;C+=[tube(spl([(x,-.022,.006),(x,-.050,.006),(x-s*.002,-.10,.008),(x-s*.020,-.150,.010),(x-s*.030,-.200,.010)],40),.0085,20)];th=np.linspace(0,2*np.pi,24,endpoint=False);C.append(loft([np.stack([x+q*np.sin(th),np.full(24,y),.006+q*np.cos(th)],1) for y,q in((-.026,.0085),(-.014,.0165),(-.011,.0170),(-.012,.0150),(-.026,.0070))]))
    reg('ch',J(C))
def zmap(d):v=d['view'];return (((d['P'].astype(float)-v['c'])@v['R'].T)[...,2]).astype(np.float32)
def room():
    reg('gl',shell_());print('shell',time.time()-t0,flush=True);furn(TX_,1,'T');furn(MX,-1,'M');misc()
    L=[('gl','.',GL,'smooth')]+[('dk'+q,'.',WD,'smooth') for q in'TM']+[('dr'+q,'.',WD,'smooth') for q in'TM']+[('kn'+q,'.',BR_,'x') for q in'TM']+[('la'+q,'.',BR_,'x') for q in'TM']+[('lsT','.',TE_,'x'),('lsM','.',PK,'x'),('lbT','.',BR_,'x'),('lbM','.',BR_,'x'),('trT','.',TE_,'x'),('trM','.',PK,'x'),('bkT','.',TE_,'x'),('bkM','.',PK,'x'),('sh','.',WD,'smooth'),('gt','.',TE_,'x'),('gm','.',PK,'x'),('ch','.',CP,'smooth')]
    d=sprite(L,aon=26,**CAM_);im=d['im'];P=d['P'];z=zmap(d);nm=np.array(d['names']+[''])[d['pid']];x,y,zz=P[...,0],P[...,1],P[...,2];g=(im@np.array([.3,.59,.11]))/255.;bb=np.tile(B8,(CH_//8+1,CW//8+1))[:CH_,:CW]
    R=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*.75),0,len(p)-1).astype(int)]
    gl=nm=='gl';ins=gl&(zz<.0275)&(((x)/.158)**2+((y)/.110)**2+((zz+.01)/.103)**2<1.06)
    fl=ins&(y<FL+.004)&(y>FL-.004);u=np.floor(zz/.012);j=((zz/.012)%1<.09)|(((x+.031*(u%3))/.07)%1<.018);w=R(np.where(j,g*.30,g*.80+.03*np.sin(u*7)+.03*VN(P*np.array([.25,1,3]),300,8)),WD);im[fl]=w[fl]
    wl=ins&~fl;st=((x/.016)%1<.5);w=R(g*.70+.045*st,hx('180a26 2c143a 44224e 603462 7e4a76 9c668a b8869e d2a8b4 e8ccce f8e8e4 ffffff'));w2=R(g*.92,GL);cut=y>.100;im[wl&~cut]=w[wl&~cut]
    sk=wl&(y<FL+.0085)&(y>FL);w=R(g*.75,WD);im[sk]=w[sk]
    # cut edge of the gland: rows of real cells
    kk=np.clip((y-.074)/.030,0,1);kk=kk*kk*(3-2*kk);ed=gl&(zz>.030-.040*kk-.0022);q,_,gap=ART.cells(CH_,CW,8,7,hx('842844 ae4458 cc666c e08c84 f0b0a0 f8cebc'),(70,14,34),3,nuc=(1.9,1.7,hx('4a1450 6e2a78 a868a8'),.92)) 
    q=np.clip(q.astype(float)*(.55+.65*g[...,None]),0,255).astype(np.uint8);im[ed]=q[ed];rim=ed&~(cv2.erode((ed|~d['m']).astype(np.uint8),np.ones((3,3)))>0);im[rim]=(255,226,214)
    Q=P.astype(float);po=gl&~ins&~ed&(np.minimum(ell(Q,(.176,.010,-.060),(.050,.078,.060)),cone(Q,(.150,.075,-.055),(.050,.200,-.020),.022,.018))+.004*bb<np.minimum(ell(Q,(0,0,-.01),(.170,.120,.115)),cone(Q,(.020,.085,-.010),(.040,.240,-.010),.030,.024)));w=R(g,PO);im[po]=w[po]
    e=ed&~cv2.erode(ed.astype(np.uint8),np.ones((3,3))).astype(bool);px=lambda a:tuple(float(b) for b in d['pix'](np.array(a)))
    o=KEEP(d);o['z']=z;o['ed']=ed;o['ins']=ins;o['nmk']={k:np.isin(nm,v) for k,v in dict(lampT=['lsT','lbT'],lampM=['lsM','lbM'],bulbT=['lbT'],bulbM=['lbM'],gt=['gt'],gm=['gm']).items()}
    dy=FL+.040;o['pt']=dict(T=px((TX_,dy+.03,-.028)),M=px((MX,dy+.03,-.028)),deskT=px((TX_,dy,.026)),deskM=px((MX,dy,.026)),trT=px((TX_-.030,dy+.008,.004)),trM=px((MX+.030,dy+.008,.004)),chT=px((.133,-.012,.006)),chM=px((-.133,-.012,.006)),outT=px((.103,-.200,.010)),outM=px((-.103,-.200,.010)),top=px((.040,.240,-.01)),mouth=px((.020,.090,-.010)),lT=px((TX_+.0175,dy+.030,0)),lM=px((MX-.0175,dy+.030,0)),sT=px((TX_,.082,-.09)),sM=px((MX,.082,-.09)))
    o['chP']=[np.stack(d['pix'](spl([(s*.133,-.012,.006),(s*.133,-.050,.006),(s*.131,-.10,.008),(s*.113,-.150,.010),(s*.103,-.200,.010)],40)),1) for s in(1,-1)]
    dump('room',o);print(o['pt']);return o
def cell(x0,s,pose,seed):
    """a round gland cell at its desk: body, two soft arms on the desk"""
    dy=FL+.040;sl,pk_,la,ra=pose;c=np.array([x0,dy+.0235-.010*sl+.007*pk_,-.034+.006*sl]);r=np.array([.0245*(1+.10*sl-.05*pk_),.0265*(1-.22*sl+.13*pk_),.0225])
    def f(Q):
        o=ell(Q,c,r)
        for q,a in((-1,la),(1,ra)):
            e=np.array([x0+q*.026,dy+.014+.010*a-.004*sl,-.022]);h=np.array([x0+q*.012,dy+.0065+.014*a,.004]);o=smin(o,cone(Q,c+[q*.017,.000,.004],e,.0078,.0062),.006);o=smin(o,cone(Q,e,h,.0060,.0048),.004)
        P=Q.reshape(-1,3)-c;return o+(VN(P,150,seed)*.0011+VN(P,420,seed+2)*.0004).reshape(o.shape)
    return mesh(f,c-[.052,.045,.036],c+[.052,.045,.058],.0013),c,r
POSE=dict(idle=(.15,0,0,0),sleep=(1.,0,-.1,-.1),perk=(0,1.,.15,.15),w1=(0,.35,.75,0),w2=(0,.35,0,.75),w3=(0,.35,.25,.25))
def workers():
    o={}
    for L,x0,s,pal,gc,seed in(('T',TX_,1,VI,((12,70,80),(60,200,190),(214,255,246)),5),('M',MX,-1,PK,((120,40,70),(255,226,222),(255,255,255)),11)):
        r_=np.random.default_rng(seed);G=r_.standard_normal((70,3));G/=np.linalg.norm(G,axis=1,keepdims=True);G=G[G[:,2]>-.1]
        for n,p in POSE.items():
            m,c,r=cell(x0,s,p,seed);reg('cl',m);d=sprite([('cl','.',pal,'smooth')],aon=18,**CAM_);im=d['im'];P=d['P'];k=d['m'];q=(P-c)/r;R_=np.linalg.norm(q,axis=-1);body=k&(R_<1.16)
            for g in G:
                D_=np.linalg.norm(q-g*1.0,axis=-1);a=body&(D_<.135);im[a]=gc[0];a=body&(D_<.100);im[a]=gc[1];a=body&(np.linalg.norm(q-g-np.array([-.03,.03,.02]),axis=-1)<.045);im[a]=gc[2]
            nc=np.array([.26,-.10,.93]);D_=np.linalg.norm((q-nc)*np.array([1,1.05,.6]),axis=-1);a=body&(D_<.40);im[a]=(30,10,44);g=(np.asarray(D_<.35)&body);v=np.clip(.50-.25*D_-.18*(q[...,0]-q[...,1])+.17*VN(P*1.,620,3),0,.99);pp=hx('3a1450 5a2474 7e3e98 a864b8 d29ad8 f4d6f4');bb=np.tile(B8,(CH_//8+1,CW//8+1))[:CH_,:CW];w=pp[np.clip(np.floor(v*6+bb*.7),0,5).astype(int)];im[g]=w[g]
            ys,xs=np.nonzero(k);bbx=(ys.min(),ys.max()+1,xs.min(),xs.max()+1);sl=np.s_[bbx[0]:bbx[1],bbx[2]:bbx[3]];o[L+n]=dict(im=im[sl].copy(),m=k[sl].copy(),z=zmap(d)[sl].copy(),o=(bbx[2],bbx[0]))
        print(L,time.time()-t0,flush=True)
    dump('cells',o);return o
if __name__=='__main__':
    A=sys.argv[1:]
    if 'room' in A:room()
    if 'cells' in A:workers()
    R=pickle.load(open(A_+'room.pkl','rb'));C_=pickle.load(open(A_+'cells.pkl','rb')) if os.path.exists(A_+'cells.pkl') else {}
    im=R['im'].copy();im[~R['m']]=(14,16,30)
    for k in('Tw1','Mperk'):
        if k in C_:c=C_[k];x,y=c['o'];h,w=c['m'].shape;q=np.s_[y:y+h,x:x+w];a=c['m']&((c['z']>R['z'][q])|~R['m'][q]);im[q][a]=c['im'][a]
    cv2.imwrite('/home/claude/px/vid/overheard/p_off.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
