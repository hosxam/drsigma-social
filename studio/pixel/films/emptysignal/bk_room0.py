"""the breakfast kitchen: her at the table, her with the newborn, the clinic desk, the table seen from above, tablets"""
from pset import *
import pset
from kit import noise
import kit as K_
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
PK=dict(coral=hx('300a10 541420 7c2430 a63a40 cc584e e67a62 f59c7c fcbc9c fed8be fff0e2 ffffff'),
 ivory=hx('3a3040 5c5060 7e7078 a0908e beaea2 d6c8b6 e8dccA f4ecdc fcf7ec ffffff ffffff'),
 sage=hx('0c1c1c 16302e 224842 326258 467c6c 609684 7eb09c 9ec8b4 c0dece e0f0e4 f8fcf6'),
 mint=hx('16343a 20484c 2e6062 40797a 569290 70aaa4 8cc0b6 aad4c8 c8e6da e4f4ea f8fdf8'),
 butter=hx('4a2c10 704818 986a26 be8c38 dcac50 f0c86c fadc8e feeab0 fff4d0 fffbea ffffff'),
 oak=hx('2a1210 44201a 623426 824c34 a26644 be8256 d49e6e e6b98a f3d2a8 fce8c8 fff8e4'),
 plum=hx('140a22 241238 381c52 4e2a6c 663c86 8052a0 9a6cb8 b68ace d0ace2 e8d0f2 f8ecfc'),
 blue=PC['blue'],navy=PC['navy'],white=PC['white'],steel=PC['grey'])
PK['blue2']=hx('0a1a2c 10283e 183a54 224e6a 306480 427a94 5890a4 76a8b4 9ac0c4 c0d8d6 e6f0ea')
WHO['M']=dict(sk=SKA,hj=PK['coral'],dr=PK['sage'],sc=.95,sx=.78)
WHO['N']=dict(sk=SKB,hj=PK['navy'],dr=PK['white'],sc=.95,sx=.78)
HP,WP=520,300
def mlit(d,mood='am'):
    M=dict(am=((.52,.55,.70),(.50,.44,.34),(.90,.66,.34)),tb=((.46,.46,.60),(.42,.34,.22),(.46,.34,.18)),cl=((.50,.55,.70),(.42,.40,.36),(.5,.4,.28)),ev=((.58,.54,.66),(.66,.52,.36),(1.0,.62,.34)))[mood]
    e=d['e'];L0=np.minimum(d['PL'][0]*1.5,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);a=pal_(d,.12+.64*d['v']+.18*np.minimum(L0,1)+.12*L1);a=a*(np.array(M[0])+q8(L0)*np.array(M[1])+q8(L1)*np.array(M[2]));a[e]=a[e]*.12+np.array([10,5,16]);return np.clip(a,0,255).astype(np.uint8)
def sky(w,h,y0,y1):
    yy,xx=np.mgrid[0:h,0:w].astype(float);n=cv2.resize(noise(520,300,12,3).astype(np.float32),(w,h));v=np.clip((yy-y0)/(y1-y0),0,1);im=K_.ramp(np.clip(.10+.80*v+.05*n+.4*np.exp(-(((xx-60)/60)**2+((yy-y1+16)/40)**2)),0,.99),hx('6ab4dc 8accE4 b0dee6 d6eadc f6eec4 fee0a0 ffd084'),.9)
    r=np.random.default_rng(6);x=0
    while x<w:                                            # palms and low roofs
        bw=int(r.integers(18,34));bh=int(r.integers(10,34));im[int(y1)-bh:int(y1)+90,x:x+bw]=(196,170,150) if r.random()<.5 else (214,190,164);im[int(y1)-bh:int(y1)-bh+2,x:x+bw]=(250,232,204)
        for yy_ in range(int(y1)-bh+5,int(y1),7):
            for xx_ in range(x+3,min(w-2,x+bw-3),6):im[yy_:yy_+3,xx_:xx_+2]=(120,130,150)
        x+=bw+int(r.integers(0,8))
    return im
F=FL0
def table(z0=-.02,z1=.70,x0=-.95,x1=.95):return [(cat(*[rbox(x0,x1,-.235,-.19,z,z+.118,.008,2) for z in np.arange(z0,z1-.05,.12)]),None,PK['oak'],'wood3','table'),(cat(rbox(x0+.03,x1-.03,-.31,-.235,z0+.04,z1-.04,.01,2),*[rbox(x-.035,x+.035,F,-.24,z-.035,z+.035,.008,2) for x in(x0+.10,x1-.10) for z in(z0+.10,z1-.10)]),None,PK['oak'][:9],'wood3','tleg')]
def chair(x,z):return [(cat(rbox(x-.25,x+.25,-.44,-.40,z-.24,z+.24,.012,2),*[rbox(x+a-.02,x+a+.02,F,.24,z-.26,z-.22,.008,2) for a in(-.23,.23)],*[rbox(x-.23,x+.23,y,y+.07,z-.26,z-.23,.01,2) for y in(-.10,.06,.20)]),None,PK['butter'],'wood3','chair')]
WX0,WX1,WY0,WY1=-1.0,-.02,.36,1.36
def kitchen(pl=True):
    Z=-1.25;P=[(BX(-4,4,F-.05,F,Z,6),None,PK['ivory'][:9],'floor','floor')]
    P.append((cat(BX(-4,WX0,-.02,2.6,Z-.06,Z),BX(WX1,4,-.02,2.6,Z-.06,Z),BX(WX0,WX1,-.02,WY0,Z-.06,Z),BX(WX0,WX1,WY1,2.6,Z-.06,Z)),None,PK['mint'],'wall','wall'))
    P.append((BX(-4,4,F,-.02,Z-.06,Z),None,PK['sage'],'brick','dado'));P.append((cat(BX(WX0-.05,WX0,WY0-.05,WY1+.05,Z-.05,Z+.03),BX(WX1,WX1+.05,WY0-.05,WY1+.05,Z-.05,Z+.03),BX(WX0-.05,WX1+.05,WY1,WY1+.05,Z-.05,Z+.03),BX(WX0-.09,WX1+.09,WY0-.06,WY0,Z-.05,Z+.12),BX((WX0+WX1)/2-.014,(WX0+WX1)/2+.014,WY0,WY1,Z-.05,Z-.01),BX(WX0,WX1,.92,.945,Z-.05,Z-.01)),None,PK['white'],'x','win'))
    cur=lambda a,b:grid(lambda u,v:(lp(a,b,u),lp(1.02,1.42,v)+.02*np.cos(u*30),Z+.07+.022*np.sin(u*30)),90,12);P.append((cat(cur(WX0-.06,WX1+.06)),None,PK['coral'],'cloth','cur'))
    # hanging shelf with cups, tiles behind the worktop
    P.append((cat(*[BX(x,x+.145,y,y+.145,Z,Z+.008) for x in np.arange(.16,2.0,.152) for y in np.arange(.02,.42,.152)]),None,PK['ivory'],'gloss','tile'))
    P.append((cat(rbox(.18,1.6,.92,.955,Z,Z+.24,.008,2)),None,PK['oak'],'wood3','shelf'))
    for i,(x,p) in enumerate(((.30,'coral'),(.46,'butter'),(.62,'blue'),(.80,'ivory'))):P.append((lathe([(.001,0),(.045,0),(.056,.02),(.060,.10),(.054,.10),(.050,.02),(.001,.015)],26,None,(x,.955,Z+.12)),None,PK[p],'gloss','cup'))
    P.append((cat(rbox(.10,3,-.12,-.07,Z,Z+.52,.01,2)),None,PK['ivory'],'gloss','top'));P.append((cat(*[rbox(x,x+.44,F+.09,-.13,Z+.44,Z+.49,.01,2) for x in(.12,.58,1.04)]),None,PK['sage'],'x','unit'));P.append((cat(BX(.10,3,F+.05,-.12,Z,Z+.44)),None,PK['sage'][:8],'x','unit2'))
    k=lathe([(.001,0),(.10,0),(.115,.02),(.105,.12),(.07,.18),(.03,.195),(.001,.20)],36,None,(.52,-.07,Z+.28));P.append((cat(k,ball((.52,.14,Z+.28),(.016,.016,.016)),cyl((.60,.03,Z+.28),(.70,.10,Z+.28),.018)),None,PK['coral'],'gloss','kettle'))
    r=np.random.default_rng(2);lv=[]                       # basil on the sill
    P.append((lathe([(.001,0),(.05,0),(.065,.10),(.055,.10),(.001,.09)],24,None,(-.16,WY0,Z+.05)),None,PK['coral'][:9],'x','pot'))
    for i in range(22):a=r.uniform(0,6.28);b=r.uniform(.02,.10);lv.append(ball((-.16+b*math.cos(a),WY0+.12+r.uniform(0,.10),Z+.05+b*.5*math.sin(a)),(.032,.018,.026)))
    P.append((cat(*lv),None,PC['green'],'gloss','leaf'));return P if pl else [q for q in P if q[4] not in('leaf','pot')]
CK=camera(-8,13,232,(-.02,.10,0));PL=[((-1.0,1.3,2.4),2.6,.30),((-.6,1.5,-.55),1.15,.25)]
S_=dict(hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(80,0,0))
def comp(P,cam,pls,mood,skyf=None,aon=12,face={},w=WP,h=HP,edge=.02,names=('fskin',)):
    d=render(P,cam,w=w,h=h,aon=aon,aol=.3,edge=edge,pls=pls);mm=None
    for who in names:
        nm=list(d['names'])
        if who not in nm:continue
        d['names']=['fskin' if n==who else ('_' if n=='fskin' else n) for n in nm];paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False),**(face.get(who,face) if who in face else face if len(names)==1 else {})),who='fskin');d['names']=nm
        if mm is None:mm,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];mm|=k;c[k]=d['ovc'][k]
    if mm is not None:d['ovm'],d['ovc']=mm,c
    im=mlit(d,mood);
    if skyf is not None:im[~d['m']]=skyf[~d['m']]
    return dict(im=im,m=d['m'],d=d)
def tabpose(who='M',x=-.10):
    b=base(who,root=(x,-.34,-.42),rroot=(0,6,0),waist=(7,0,0),neck=(6,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S_);return hands_(b,L=((.13,.185,.50),(-.8,-.05,.6)),R=((-.15,.185,.50),(.8,-.05,.6)))
def bkit():
    bg=kitchen()+table()+chair(-.10,-.44);pr=lambda *p:tuple(float(q) for q in proj(CK,np.array([p],float),WP,HP)[0,:2]);sk=sky(WP,HP,40,190);o=dict(her=[])
    b=tabpose()
    for f,n in((dict(o=1.,brow=1.1),(4,0,0)),(dict(o=.05,brow=1.1),(4,0,0)),(dict(o=.62,brow=1.1),(17,10,0)),(dict(o=.05,brow=1.1),(17,10,0))):
        L,_=woman('M',dict(b,neck=n),sit=True,extra=False);q=comp(bg+L,CK,PL,'am',sk,11,f);o['her'].append(q['im'])
    o['pt']=dict(gl=pr(.30,-.19,.34),glt=pr(.30,-.02,.34),test=pr(-.02,-.185,.56),box=pr(.55,-.19,.20),face=pr(-.10,.36,-.30));dump('kit',o);return o['her'][::2]
def swad(c,R0,s=1.):
    """a newborn wrapped in a blanket; only the calm sleeping face shows. local x = along the body, z = the way the face looks"""
    T=lambda m:trimesh.Trimesh((np.asarray(m.vertices)*s)@R0.T+np.array(c),m.faces,process=False)
    def wrap(u,v):
        a=u*2*math.pi;x=lp(-.10,.36,v);r=np.interp(v,[0,.08,.25,.5,.8,.95,1],[.05,.080,.096,.100,.078,.045,.002]);f=1+.03*math.sin(a+v*16)+.018*math.sin(a*3-v*24);return (x,r*f*math.cos(a)*.95-.01,r*f*math.sin(a)-.02)
    def fold(u,v):
        w=lp(-.016,.016,v);t=lp(-1.25,1.25,u);x=.02+.19*u;return (x+w,.095*math.sin(t)*1.0-.01,.103*math.cos(t)*np.interp(x,[0,.1,.25],[1.,1.,.93])-.018+.006*math.cos(v*3.14-1.57))
    hood=ball((-.055,.006,-.030),(.092,.090,.075));rim=grid(lambda u,v:(-.055+(.070+.014*math.cos(v*6.2832))*math.cos(u*6.2832),.004+(.072+.014*math.cos(v*6.2832))*math.sin(u*6.2832),.014+.014*math.sin(v*6.2832)),60,12);hd=ball((-.055,.004,.004),(.066,.066,.056))
    return [(T(cat(grid(wrap,60,50),hood)),None,PK['butter'],'cloth','wrap'),(T(cat(rim,grid(fold,40,6))),None,PK['ivory'],'cloth','rim'),(T(hd),np.asarray(hd.vertices),SKA,'skin','bskin')]
def bbaby():
    """after the birth: same kitchen, she stands by the window with the baby on her arm"""
    CB=camera(-6,7,372,(-.03,.42,0));bg=kitchen(False);sk=sky(WP,HP,0,250);b=base('M',root=(-.02,F+.915*.95,-.35),rroot=(0,6,0),waist=(3,0,0),neck=(16,-16,0),shL=(-22,0,-8),shR=(-22,0,8),elL=(-70,0,0),elR=(-70,0,0))
    b=hands_(b,L=((-.02,.315,.33),(-.97,-.12,.05)),R=((.03,.245,.22),(.97,.05,.05)));L,PB=woman('M',b,extra=False);c=np.array(PB['root'])+np.array([-.105,.345,.20]);R0=rot(-24,0,0)@rot(0,-6,0)@rot(0,0,-13);o=[];SB=.98
    for f in(dict(o=.62,brow=1.1),dict(o=.05,brow=1.1)):
        q=comp(bg+L+swad(c,R0,SB),CB,PL,'am',sk,11,f);d=q['d'];im=q['im'];A=d['A'];k=np.array(d['names']+[''])[d['pid']]=='bskin';x,y=A[...,0]+.055,A[...,1]-.004
        for s_ in(-1,1):e=(x-s_*.022);im[k&(np.abs(e)<.0125)&(np.abs(y-.006+.35*np.maximum(0,.010-np.abs(e)))<.0020)]=(84,36,34);im[k&(np.abs(e)<.011)&(np.abs(y-.021)<.0014)]=(176,120,92)
        im[k&(np.hypot(x/.0062,(y+.008)/.0045)<1)]=(222,146,116);im[k&(np.abs(x)<.0095)&(np.abs(y+.0235-.5*np.abs(x)*.3)<.0026)]=(178,74,70)
        for s_ in(-1,1):m=k&(np.hypot((x-s_*.034)/.011,(y+.012)/.009)<1)&(np.tile(B8+.5,(66,38))[:HP,:WP]<.45);im[m]=(232,140,120)
        o.append(im)
    dump('baby',dict(im=o));return o[:1]
def bclin():
    """clinic desk: doctor on the right (navy scarf, white coat), the woman on the left"""
    CC=camera(-6,12,238,(.02,.08,0));Z=-1.2;P=[(BX(-4,4,F-.05,F,Z,6),None,PC['floor'][2:],'floor','floor'),(BX(-4,4,.0,2.6,Z-.06,Z),None,PK['blue2'],'wall','wall'),(BX(-4,4,F,.0,Z-.05,Z+.01),None,PK['ivory'],'wall','dado'),(BX(-4,4,-.01,.03,Z,Z+.03),None,PK['oak'],'wood3','rail')]
    P.append((cat(rbox(-.42,.08,.34,.90,Z,Z+.03,.01,2)),None,PK['oak'],'wood3','cfr'))
    P+=[(cat(rbox(-1.05,1.05,-.235,-.19,.0,.66,.012,2)),None,PK['ivory'],'gloss','table'),(cat(rbox(-1.0,1.0,F+.05,-.235,.05,.60,.01,2)),None,PK['sage'],'x','tleg')]+chair(-.38,-.40)+chair(.40,-.40)
    a=base('M',root=(-.36,-.34,-.38),rroot=(0,30,0),waist=(6,0,0),neck=(4,14,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S_);a=hands_(a,L=((.10,.19,.45),(-.8,-.05,.6)),R=((-.13,.19,.45),(.8,-.05,.6)))
    n=base('N',root=(.38,-.34,-.38),rroot=(0,-30,0),waist=(6,0,0),neck=(4,-14,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0),**S_);n0=hands_(n,L=((.13,.19,.45),(-.8,-.05,.6)),R=((-.13,.19,.45),(.8,-.05,.6)));n1=hands_(n0,R=((-.30,.36,.42),(-.35,.75,.5)))
    o=[]
    for q,m in((0.,0.),(1.,.0),(1.,.6)):
        L1,_=woman('M',a,sit=True,extra=False);nn=mix(n0,n1,q);L2,PN=woman('N',nn,sit=True,extra=False);L2=[(x[0],x[1],PK['white'] if x[4] in('m_slv','top','robe') else x[2],x[3],'n'+x[4]) for x in L2];c=hpt(PN,'R')
        r=comp(P+L1+L2,CC,[((-1.4,1.9,1.9),2.4,.25),((.0,1.5,.2),1.0,.2)],'cl',None,11,dict(fskin=dict(brow=1.1,gaze=.002),nfskin=dict(brow=1.1,mouth=m,gaze=-.002)),names=('fskin','nfskin'));o.append(r['im']);hp=tuple(proj(CC,c[None],WP,HP)[0,:2])
    pr=lambda *p:tuple(float(q) for q in proj(CC,np.array([p],float),WP,HP)[0,:2]);dump('clin',dict(im=o,hand=hp,cal=[pr(-.39,.87,Z+.03),pr(.05,.87,Z+.03),pr(.05,.37,Z+.03),pr(-.39,.37,Z+.03)],desk=pr(0,-.19,.42)));return o[:3]
# ---------------------------------------------------------------- the table from above
CT=camera(0,62,1500,(0,0,0));TL_=[((-.35,.55,-.25),.80,.25),((.3,.4,.4),.5,.2)]
def wedge(a0,a1,r,h,gap=.0,n=22,bev=.12):
    """tablet sector with a bevelled rim"""
    a=np.linspace(a0,a1,n);m=(a0+a1)/2;o=np.array([math.cos(m),0,math.sin(m)])*gap;R_=[]
    for rr,y in((1,-h*.7),(1,h*.7),(1-bev*.5,h*.93),(1-bev,h)):R_.append(np.array([[0,y,0]]+[[rr*r*math.cos(q),y,rr*r*math.sin(q)] for q in a]))
    V=np.concatenate(R_)+o;k=n+1;F_=[]
    for j in range(3):
        for i in range(k):b=(i+1)%k;p,q=j*k+i,j*k+b;F_+=[[p,p+k,q],[q,p+k,q+k]]
    t=3*k
    for i in range(1,k-1):F_.append([t,t+i+1,t+i]);F_.append([0,i,i+1])
    return flat(trimesh.Trimesh(V,F_,process=False))
def tabm(c,r,gap=0.):return [(trimesh.Trimesh(np.asarray(cat(*[wedge(i*math.pi/2+.785,(i+1)*math.pi/2+.785,r,r*.30,gap) for i in range(4)]).vertices)+np.array(c),cat(*[wedge(i*math.pi/2+.785,(i+1)*math.pi/2+.785,r,r*.30,gap) for i in range(4)]).faces,process=False),None,PK['tab'],'x','tab')]
PK['tab']=hx('3a3454 5c5474 827a94 a89eb0 c8bec8 dcd4d8 ece6e6 f6f2ee fcfaf6 ffffff ffffff')
TX,TZ=.034,-.030
def btop():
    P=[(cat(*[rbox(x,x+.058,-.02,0,-.6,.6,.0016,2) for x in np.arange(-.36,.36,.06)]),None,PK['oak'][:9],'wood3','table'),(BX(-.4,.4,-.03,-.004,-.6,.6),None,PC['tyre'],'x','gap')]
    P.append((grid(lambda u,v:(lp(-.088,.30,u),.0048+.0010*math.sin(u*70)*math.sin(v*60)+.0008*math.sin(v*9+u*4),lp(-.118,.060,v)),110,110),None,PK['sage'],'cloth','mat'))
    # test stick: body, grip, well
    st=lambda x0,x1,y0,y1,z0,z1,r:rbox(x0,x1,y0,y1,z0,z1,r,3)
    P.append((cat(st(-.050,-.024,.002,.013,-.096,.040,.0055)),None,PK['white'],'gloss','test'));P.append((cat(st(-.0480,-.0260,.002,.0128,.030,.082,.005)),None,PK['coral'],'gloss','cap'))
    P.append((cat(st(-.0445,-.0295,.0118,.0140,-.066,-.022,.0012)),None,PK['steel'],'x','frame'));P.append((BX(-.0430,-.0310,.0138,.0142,-.0640,-.0240),None,PK['ivory'][4:],'flatc','win'))
    # tablet box and blister
    P.append((rbox(-.004,.086,.002,.026,-.112,-.070,.002,2),None,PK['white'],'x','box'));P.append((BX(-.004,.086,.0262,.0266,-.090,-.080),None,PK['blue'],'x','bband'))
    P.append((rbox(-.012,.088,.002,.004,.012,.050,.001,2),None,PK['steel'],'gloss','blis'));P.append((cat(*[ball((x,.004,z),(.0062,.004,.0062)) for x in np.arange(-.002,.084,.0158) for z in(.022,.040)]),None,PK['white'],'gloss','bub'))
    d=render(P,CT,w=WP,h=HP,aon=16,aol=.03,edge=.004,pls=TL_);im=mlit(d,'tb');X=d['X']
    # window light on the wood: slanted panes
    u=(X[...,0]*.94+X[...,2]*.34)/.085;v=(X[...,2]*.94-X[...,0]*.34)/.115;k=(np.abs(u-np.round(u))>.07)&(np.abs(v-np.round(v))>.05)&(u>-3)&(u<2)&(v<1.0)&(v>-2);bb=np.tile(B8+.5,(66,38))[:HP,:WP];w=np.clip(1.15-.0*u,0,1);sh=k;im=im.astype(float);im[sh]*=np.array([1.22,1.12,.90]);im[~sh]*=np.array([.70,.72,.88]);im=np.clip(im,0,255).astype(np.uint8)
    pr=lambda *p:tuple(float(q) for q in proj(CT,np.array([p],float),WP,HP)[0,:2]);o=dict(im=im,win=[pr(-.0430,.0142,-.0640),pr(-.0310,.0142,-.0640),pr(-.0310,.0142,-.0240),pr(-.0430,.0142,-.0240)],pill=pr(TX,.004,TZ));dump('top',o);return [im]
def btab():
    """tablet: five sizes on the table, then the big one with its fifth quarter"""
    o={};T_=[]
    for k in(0,.2,.4,.6,.8,1.):
        r=.0165*(1+.25*k);d=render(tabm((0,0,0),r),CT,w=80,h=80,aon=16,aol=.02,edge=.004,pls=TL_);T_.append(dict(im=mlit(d,'am'),m=d['m']))
    CL=camera(0,64,2700,(0,0,0));d=render(tabm((0,0,0),.026,.0007),CL,w=200,h=190,aon=18,aol=.02,edge=.0024,pls=TL_);o['big']=dict(im=mlit(d,'am'),m=d['m'])
    q=wedge(math.pi*.25,math.pi*.75,.026,.026*.30);q=trimesh.Trimesh(np.asarray(q.vertices)-np.array([0,0,.014]),q.faces,process=False);d=render([(q,None,PK['butter'],'x','q')],CL,w=140,h=130,aon=18,aol=.02,edge=.0024,pls=TL_);o['q']=dict(im=mlit(d,'am'),m=d['m'])
    CS=camera(20,24,2100,(0,0,0));o['side']=[]
    for k in(1.,1.25):d=render(tabm((0,0,0),.0085*k),CS,w=70,h=60,aon=16,aol=.01,edge=.0024,pls=TL_);o['side'].append(dict(im=mlit(d,'am'),m=d['m']))
    o['t']=T_;dump('tab',o);return [T_[0],T_[5],o['big'],o['q'],o['side'][0],o['side'][1]]
if __name__=='__main__':
    for k in sys.argv[1:]:
        L=dict(kit=bkit,baby=bbaby,clin=bclin,top=btop,tab=btab)[k]();o=[]
        for a in L:
            if isinstance(a,dict):b=a['im'].copy();b[~a['m']]=(70,60,90);a=b
            o.append(a)
        h=max(a.shape[0] for a in o);cv2.imwrite(HERE+'t/r_%s.png'%k,cv2.resize(np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
