"""parkedcar: car park, cars, two older women (hijab, long dress), daughter, librarian"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
from ward import *
from ward import _c
import time;t0=time.time();FL0=-.915
PC=dict(
 conc=hx('120e1c 211a2c 332a3e 483c50 5f5062 786676 927e88 ac989a c6b4ac dfd0c2 f4eadc'),
 floor=hx('100e1c 1c1a2c 2a283e 3a3850 4c4a62 605e74 767486 8e8c9a a8a6ae c4c2c4 e2e0dc'),
 yel=hx('3a1c04 5e3006 8c4e0a b87010 dc941c f2b434 fccc5a ffdf88 ffedb4 fff8dc ffffff'),
 green=hx('04140f 08241b 0c382a 124e3a 1a664c 288062 44997a 6ab496 96ceb4 c2e4d2 eaf8f0'),
 cream=hx('43342e 624e42 82695a a28874 bea68e d4bfa6 e6d5be f2e6d4 faf3e8 fffcf6 ffffff'),
 blue=hx('070f30 0c1a4c 12286c 1a3a90 2650b4 3c6cd0 5e8ce2 88aeee b0ccf6 d6e6fc f6faff'),
 rose=hx('2a0c1c 48162e 682442 883658 a64e6e c06a86 d48aa0 e6acba f2cad2 fae4e6 fff6f6'),
 sand=hx('2c1c14 4a3020 6a4830 8a6444 a8805a c29c74 d8b892 e8d0b2 f4e4ce fcf4e8 ffffff'),
 red=hx('24040a 460812 700e1a 9c1622 c4242c de4238 f06a54 f89a80 fcc4b0 fee4d8 ffffff'),
 navy=hx('06081c 0c1030 141c48 1e2c62 2c407e 40589a 5a76b2 7c98c8 a4badc ccdaee f2f6fc'),
 oran=hx('300c04 541a08 7e2c0c a84414 cc6020 e67e34 f69c54 fcbc80 fed8ae fff0da ffffff'),
 grey=hx('16141c 26242e 383642 4c4a58 64626e 7e7c88 9a98a2 b6b4bc d0ced4 e8e6ea ffffff'),
 teal=hx('04161c 08262e 0e3a44 16505c 206a74 34868c 52a2a2 7abeb8 a6d8ce ceece2 f2fbf6'),
 glass=hx('060a16 0a1224 101e36 182c4a 223e60 34567a 4c7294 6e94ae 98b8c8 c8dce2 f4fafa'),
 tyre=hx('040408 08080e 0e0e16 16161e 20202a 2c2c36 3a3a46 4a4a56 5e5e6a 767682 9a9aa4'),
 white=hx('2a2a38 44465a 60647a 80869a a0a6b6 bcc2ce d2d6de e4e6ec f2f4f6 ffffff ffffff'))
SKA=hx('3c1a14 5e2e22 844a36 a86850 c68a6c dca688 ecc0a2 f6d4ba fce6d2 fff4e8 ffffff');SKB=hx('261009 442012 64341e 844c2e a2663e bc8254 d29e70 e4ba90 f2d4b0 fceacf ffffff')
# ------------------------------------------------ one generic car: nose at +z, centre 0, wheels on y=FL0
def car(pal,x,z,rot_=0,kind=0,lamp=False):
    """no badge, no plate"""
    L=2.02;ry=.0
    if kind==0:zz=[-2.02,-1.98,-1.7,-1.45,-.85,.42,.98,1.35,1.75,1.98,2.02];top=[.62,.80,.90,.93,.96,.94,.90,.86,.78,.68,.55];bot=[.42,.32,.24,.20,.18,.18,.18,.20,.24,.30,.40];cz=[-1.62,-1.02,-.25,.35,1.02];ch=[.92,1.36,1.45,1.38,.90]
    else:zz=[-1.9,-1.86,-1.7,-1.45,-.85,.42,.98,1.35,1.72,1.92,1.98];top=[.70,.92,1.02,1.03,1.03,1.02,.99,.95,.88,.74,.58];bot=[.42,.32,.26,.24,.22,.22,.22,.24,.27,.32,.42];cz=[-1.80,-1.60,-.30,.30,1.0];ch=[1.0,1.58,1.68,1.60,.98]
    ny=26;th=np.linspace(0,2*np.pi,48,endpoint=False);R_=[]
    for z_ in np.r_[zz[0]-.001,np.linspace(zz[0],zz[-1],70),zz[-1]+.001]:
        a,b=np.interp(z_,zz,top),np.interp(z_,zz,bot);w=.86*(1-.16*(abs(z_)/2.0)**6)
        if z_<zz[0] or z_>zz[-1]:w*=.02;m=(a+b)/2;a=m+.01;b=m-.01
        s,c=np.sin(th),np.cos(th);p=.34;xx=w*np.sign(s)*np.abs(s)**p;yy=(a+b)/2+(a-b)/2*np.sign(c)*np.abs(c)**p;xx=xx*(1-.05*np.clip((yy-.62)/.3,0,1));R_.append(np.stack([xx,yy,np.full(48,z_)],1))
    body=loft(R_)
    def cab(off,y0=0,grow=0):
        R_=[]
        for z_ in np.linspace(cz[0],cz[-1],170):
            h=np.interp(z_,cz,ch)+grow;b=.86;k=np.linspace(-1,1,90);hw=.74+grow;P=[]
            for u in k:
                q=abs(u);y=b+(h-b)*(1-max(0,q-.62)/.38)**.55 if q>.62 else h+.012*(1-(q/.62)**2);xw=np.sign(u)*(min(q/.62,1)*.60*(hw/.74)+(max(0,q-.62)/.38)*(.20)*(hw/.74));P.append((xw,y,z_))
            R_.append(P)
        V=np.array(R_);n,m=V.shape[:2];F=[]
        for i in range(n-1):
            for j in range(m-1):a=i*m+j;F+=[[a,a+1,a+m],[a+1,a+m+1,a+m]]
        return trimesh.Trimesh(V.reshape(-1,3),np.array(F),process=False)
    g=cab(0);c=g.triangles_center;ax=np.abs(c[:,0]);H=np.interp(c[:,2],cz,ch);roof=(c[:,1]>H-.075)&(c[:,2]>cz[1]-.04)&(c[:,2]<cz[3]+.03)
    pil=((np.abs(c[:,2]-cz[1]-.30*(H-c[:,1]))<.05)|(np.abs(c[:,2]-.02)<.045)|(np.abs(c[:,2]-(cz[3]+(1.40-c[:,1])*1.25))<.055))&(ax>.60)|((ax>.56)&(ax<.66)&(c[:,2]>cz[3]))
    paintk=roof|pil;ca=trimesh.Trimesh(g.vertices,g.faces[paintk],process=False);gl=trimesh.Trimesh(g.vertices,g.faces[~paintk],process=False)
    wz=(-1.22,1.24);wh=cat(*[cyl((s*.66,.32,w),(s*.875,.32,w),.32,30) for s in(-1,1) for w in wz]);hub=cat(*[cyl((s*.86,.32,w),(s*.885,.32,w),.20,14) for s in(-1,1) for w in wz]);arch=cat(*[cyl((s*.80,.35,w),(s*.866,.35,w),.385,30) for s in(-1,1) for w in wz])
    zn=zz[-1];hl=cat(*[ball((s*.62,(top[-3]+.62)/2+.02,zn-.085),(.17,.072,.10)) for s in(-1,1)]);tl=cat(*[ball((s*.66,.80,zz[0]+.06),(.13,.07,.08)) for s in(-1,1)]);gr=cat(rbox(-.40,.40,.55,.65,zn-.06,zn+.012,.012,2),rbox(-.62,.62,.34,.43,zn-.10,zn+.006,.012,2));mi=cat(*[ball((s*.90,.98,.62),(.085,.06,.05)) for s in(-1,1)]);wip=cat(cyl((-.45,.925,.99),(.05,.96,.93),.010,6))
    A=rot(0,rot_,0)
    f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@A.T+np.array([x,FL0,z]),m.faces,process=False)
    return [(f(cat(body,ca,mi)),None,pal,'gloss','car'),(f(gl),None,PC['glass'],'gloss','glass'),(f(arch),None,PC['tyre'],'x','arch'),(f(wh),None,PC['tyre'],'x','tyre'),(f(hub),None,PC['grey'],'gloss','hub'),(f(hl),None,PC['white'],'gloss','lampon' if lamp else 'lamp'),(f(tl),None,PC['red'],'gloss','tail'),(f(cat(gr,wip)),None,PC['tyre'],'x','grille')]
# ------------------------------------------------ the deck
def deck(n0=-3,n1=3,wide=2.55,zc=-3.3,num=True):
    Z0=-5.8;CE=1.86;ZF=-1.12;P=[(BX(-9,9,FL0-.05,FL0,Z0-.2,11.),None,PC['floor'],'wall','floor')]
    ln=[BX(i*wide-.045,i*wide+.045,FL0,FL0+.004,Z0+.2,-1.05) for i in range(n0,n1+1)];P.append((cat(*ln),None,PC['yel'],'flatc','line'))
    P.append((cat(BX(-9,9,FL0,.12,Z0-.2,Z0)),None,PC['conc'],'wall','para'));P.append((cat(BX(-9,9,.12,.18,Z0-.24,Z0+.04)),None,PC['yel'],'x','rail0'))
    P.append((cat(BX(-9,9,CE,CE+.34,Z0-.2,ZF),BX(-9,9,CE+.34,CE+1.05,ZF-.16,ZF)),None,PC['conc'],'wall','ceil'));P.append((cat(BX(-9,9,CE+.30,CE+.36,ZF-.02,ZF+.02),BX(-9,9,CE+1.03,CE+1.10,ZF-.2,ZF+.04)),None,PC['yel'],'x','rail1'))
    for i in(-2,-1,0,1):
        x=i*wide*2+wide;P.append((BX(x-.20,x+.20,FL0+.9,CE,-1.55,-1.15),None,PC['conc'],'wall','pil'));P.append((BX(x-.205,x+.205,FL0,FL0+.9,-1.555,-1.145),None,PC['yel'],'x','pily'));P.append((cat(BX(x-.207,x+.207,FL0+.18,FL0+.34,-1.557,-1.143),BX(x-.207,x+.207,FL0+.52,FL0+.68,-1.557,-1.143)),None,PC['tyre'],'x','band'))
    P.append((cat(*[rbox(i*wide*2-.72+dx,i*wide*2+.72+dx,CE-.02,CE+.42,ZF+.02,ZF+.07,.03,3) for i in(-1,0,1) for dx in(0,)]),None,PC['navy'],'x','board'));P.append((cat(*[rbox(x-.62,x+.62,CE-.09,CE-.03,ZF-.32,ZF-.20,.02,2) for x in(-6.4,-3.83,-1.28,1.28,3.83,6.4)]),None,PC['white'],'flatc','tube'));P.append((cat(cyl((-9,CE-.12,-2.6),(9,CE-.12,-2.6),.05,12)),None,PC['red'],'gloss','pipe'));return P
# ------------------------------------------------ people
RAW['shawl']=shell(lambda c:((isarm(c)&(c[:,1]>.30+.03*np.sin(c[:,2]*50)))|(tors(c)&(c[:,1]>.17+.02*np.sin(c[:,0]*40)-.10*(c[:,2]<0))&(c[:,1]<.645)))&~((c[:,2]>-.01)&(np.abs(c[:,0])<.035+.10*np.clip((.62-c[:,1])/.4,0,1))),lambda v:.044-.012*ss_(v[:,1],.56,.64),12)
def shawl(P,pal):
    """wide woven shawl over both shoulders, open at the front"""
    m=RAW['shawl'];v=np.asarray(m.vertices,float).copy();n=np.asarray(m.vertex_normals);v2=v+n*(.007*np.sin(v[:,0:1]*46+v[:,1:2]*18)*ss_(.60-v[:,1:2],0,.2));return (trimesh.Trimesh(poser(P)(v2,'h_skinc'),m.faces,process=False),v,pal,'cloth','shawl')
_PC={}
def hands_(P,**kw):
    """IK both hands, cached. kw R/L=(point relative to root, fingers dir[, palm dir])"""
    k=repr((sorted(P.items()),sorted(kw.items())));f=A_+'pose.pkl'
    if not _PC and os.path.exists(f):_PC.update(pickle.load(open(f,'rb')))
    if k not in _PC:
        for s,q in kw.items():
            pt=np.array(P['root'],float)+np.array(q[0])@rot(*P['rroot']).T;u=np.array(q[1],float)@rot(*P['rroot']).T
            P=hold2(P,pt,s,u,np.array(q[2],float)@rot(*P['rroot']).T) if len(q)>2 else hold(P,pt,s,down=u)
        _PC[k]=P;pickle.dump(_PC,open(f,'wb'))
    return _PC[k]
def base(who,**kw):w=WHO[who];return dict(dict(sc=w['sc'],sx=w['sx'],twL=0.,twR=0.,rroot=(0,0,0),root=(0,0,0)),**kw)
def hpt(P,side,o=(0,0,0)):
    """middle of the palm in the room"""
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);return poser(P)(H_.mean(0)[None]+np.array(o),'h_skinc')[0]
def bag(c,s=1.):
    """red handbag hanging from a point"""
    x,y,z=c;b=rbox(-.135,.135,-.40,-.20,-.05,.05,.035,4);v=b.vertices.copy();v[:,0]*=1+.18*np.clip((-.2-v[:,1])/.2,0,1);b=trimesh.Trimesh(v,b.faces,process=False)
    th=np.linspace(0,np.pi,26);h=[cyl((.095*np.cos(a)*1.,-.215+.215*np.sin(a),0),(.095*np.cos(b_),-.215+.215*np.sin(b_),0),.011,8) for a,b_ in zip(th,th[1:])];fl=rbox(-.142,.142,-.285,-.195,.03,.062,.02,3);cl=ball((0,-.285,.064),(.020,.020,.012));T=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*s+np.array([x,y,z]),m.faces,process=False)
    return [(T(cat(b,fl)),None,PC['red'],'gloss','bag'),(T(cat(*h)),None,PC['oran'],'gloss','strap'),(T(cl),None,PC['yel'],'gloss','clasp')]
WHO=dict(A=dict(sk=SKA,hj=PC['cream'],dr=PC['green'],sc=.93,sx=.80),B=dict(sk=SKB,hj=PC['rose'],dr=PC['sand'],sc=.90,sx=.76),D=dict(sk=SKB,hj=PC['navy'],dr=PC['oran'],sc=.97,sx=.78))
def scl(m,P):return m
def woman(who,P,ph=None,amp=0.,sit=False,extra=True):
    w=WHO[who];P=dict(dict(sc=w['sc'],sx=w['sx'],twL=0.,twR=0.,rroot=(0,0,0),root=(0,0,0)),**P);dr=w['dr'];R=[pose('f_skin',P,w['sk'],'skin','fskin'),pose('f_hijab',P,w['hj'],'cloth','hijab'),armcut('h_skinc',P,w['sk'],'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,dr,'cloth',lambda c:c[:,1]>-9),bibm(P,w['hj'],'bib')]
    m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>-9],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,dr,'cloth','top'))
    if sit:r=lowrobe(P);R.append((r[0],r[1],dr,'cloth','robe'));R.append(pose('h_boot',P,PC['tyre'],'x','shoe'))
    else:
        r=robe(P,ph,amp);R.append((r[0],r[1],dr,'cloth','robe'))
        for s in(-1,1):
            k=math.sin((ph or 0)*2*math.pi)*s;lf=max(0,math.cos((ph or 0)*2*math.pi)*s);b=rbox(s*.085-.045,s*.085+.045,-.905+.05*lf*amp,-.845+.05*lf*amp,-.09+.17*k*amp,.15+.17*k*amp,.025,3);R.append((trimesh.Trimesh(P['sc']*(np.asarray(b.vertices)@rot(*P.get('rroot',(0,0,0))).T)+np.array(P.get('root',(0,0,0)),float),b.faces,process=False),None,PC['tyre'],'x','shoe'))
    if extra and who=='B':R.append(shawl(P,PC['blue']))
    if extra and who=='A':
        # over the forearm
        e=poser(P)(np.array([[.325,.20,-.02]]),'h_skinc')[0];R+=bag(e+np.array([0,.012,0]))
    return R,P
PLS=[((-3.2,2.4,3.0),4.2,.30),((2.6,1.2,-4.6),3.6,.10)]
def lit(d,cam,mood='park',keep=()):
    """mood lighting baked to one picture"""
    M=dict(park=((.60,.56,.74),(.62,.50,.36),(1.05,.50,.22)),night=((.40,.46,.78),(.30,.36,.62),(1.1,.70,.34)),day=((.72,.70,.78),(.52,.46,.36),(.8,.56,.34)),room=((.66,.58,.64),(.66,.50,.32),(.6,.36,.2)))[mood]
    e=d['e'];L0=np.minimum(d['PL'][0]*1.5,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);a=pal_(d,.16+.68*d['v']+.22*np.minimum(L0,1)+.12*L1);a=a*(np.array(M[0])+q8(L0)*np.array(M[1])+q8(L1)*np.array(M[2]));a[e]=a[e]*.12+np.array([7,4,14]);nm=np.array(d['names']+['']);p=nm[d['pid']];o=dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'])
    for k in keep:o[k]=p==k
    return o
def people(L,cam,faces=(),w=300,h=520,aon=12,mood='park',pts=None,extra=(),pls=PLS):
    """L list of part lists -> one cut-out sprite"""
    P=[q for l in L for q in l]
    d=render(P,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    o=lit(d,cam,mood);o['pt']=None if pts is None else [tuple(float(a) for a in proj(cam,np.array([p]),w,h)[0,:2]) for p in pts];return o
def showim(L,f,k=1.5,bg=(70,60,90)):
    o=[]
    for a in L:
        if isinstance(a,dict):
            b=a['im'].copy()
            if 'cam' not in a:b[~a['m']]=bg
            a=b
        o.append(a)
    h=max(a.shape[0] for a in o);cv2.imwrite(HERE+f,cv2.resize(np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in o],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
