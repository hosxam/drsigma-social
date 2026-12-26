"""the ward of openchart: pistachio wall, aubergine curtain, red chart; man in bed, doctor in marigold scarf and white coat"""
import sys;sys.path.insert(0,'/home/claude/px/vid/openchart')
from bset import *
import ward as WD_,ent0 as EN,ppl as PP
from ward import PRP
from scipy.ndimage import maximum_filter
from trimesh.ray.ray_pyembree import RayMeshIntersector as RMI
import facepe as FPx
BR='/home/claude/px/vid/openchart/'
AO=4 if T else 13
hx=EN.hx if hasattr(EN,'hx') else hx
K_=dict(pis=hx('16281c 22402c 32583e 467252 5e8c68 78a47e 94ba94 b0ceaa cae0c2 e2f0d8 f8fcf0'),aub=hx('10061a 1e0c2e 301644 44225c 5a3074 70428a 885a9e a27ab4 bea0ca dac8e0 f4ecf6'),
 mar=hx('3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff2d4 fffcf2'),ind=hx('080a24 10143c 1a2056 262e72 36408e 4a56a8 6672be 8a94d2 b2b8e4 d8dcf2 f8f8fe'),
 gown=hx('0e2a40 18405a 265a76 387692 5092ac 6eacc2 90c4d4 b2d8e2 d2eaf0 ecf8fa ffffff'),blk=hx('4a2a3c 6c4254 8e5e6c ac7e86 c49ca0 d8b8b6 e8d0ca f4e4dc fcf4ee ffffff ffffff'),
 red=hx('240208 48060e 720c16 9c1420 c4202c e03a3e f05e56 f88a7a fcb8a6 fedcd0 ffffff'),pap=hx('5a4a44 7c6a5e 9e8c7a bcaa94 d2c2aa e2d4be eee4d2 f8f0e2 fefaf2 ffffff ffffff'),
 tile=hx('1e1a2a 2e2a3e 423e54 58546a 706c80 8a8696 a6a2ae c0bdc6 d8d6dc ecebee ffffff'),grey=G_['grey'],white=G_['white'],dark=G_['dark'],brass=G_['brass'],hair=hx('1c1c24 30303a 474752 5e5e6a 767682 8e8e9a a6a6b0 bebec6 d2d2d8 e4e4e8 f8f8fa'),
 scr=hx('02201a 08362c 0e4e40 166856 22846c 389e84 58b69c 82ccb4 aee0ce d8f2e8 f8fefc'),nav=hx('06081c 0c1030 141c48 1e2c62 2c407e 40589a 5a76b2 7c98c8 a4badc ccdaee f2f6fc'))
SKM_=hx('240e0c 42201a 643426 864a34 a46244 bc7a56 d0946c e0ae86 eec6a2 f8dec2 fff6e8')
WHO['D']=dict(sk=SKH,hj=K_['mar'],dr=K_['ind'],sc=.97,sx=.82);WHO['S']=dict(sk=SKB,hj=K_['scr'],dr=K_['aub'],sc=.97,sx=.84)
E_=dict(qh=K_['blk'],wht=K_['pap'])
WD_.V_.update(cur=K_['aub'],apri=K_['pis'],dado=K_['aub'],coral=K_['red'],floor=K_['tile'],navy=K_['nav']);PL_['peri']=K_['pap']
exec(open(BR+'t/bl.txt').read())
#
mvq=lambda q,R=np.eye(3),t=(0,0,0),s=1.:(mv(q[0],R,t,s),)+tuple(q[1:])
def chart(ang,R=np.eye(3),t=(0,0,0),s=1.,slip=True):
    """hospital chart: spine along z at the origin, back board to +x, cover turns by ang (0 shut .. 175 open). page plane y=0"""
    W_c,Hc=.23,.31;f=lambda m:mv(m,R,t,s);P=[(f(rbox(0,W_c,-.006,0,-Hc/2,Hc/2,.003,3)),None,K_['red'],'x','cbk')]
    P.append((f(cat(*[rbox(.008,W_c-.010-.002*i,.0+.003*i,.003+.003*i,-Hc/2+.010,Hc/2-.012-.002*(i%2),.001,2) for i in range(5)])),None,K_['pap'],'x','page'))
    a=rot(0,0,ang);g=lambda m:f(mv(m,a,(0,.018,0)));P.append((g(cat(rbox(0,W_c+.004,0,.006,-Hc/2-.002,Hc/2+.002,.003,3),rbox(-.006,.010,-.020,.006,-Hc/2,Hc/2,.005,3))),None,K_['red'],'x','cov'))
    P.append((g(rbox(.010,W_c-.012,-.003,.0,-Hc/2+.012,Hc/2-.014,.001,2)),None,K_['pap'],'x','cin'))
    P.append((g(rbox(.05,.185,.006,.0085,-.115,-.055,.002,2)),None,K_['pap'],'x','clab'))
    if slip:P.append((f(rbox(W_c-.10,W_c+.045,.006,.009,-.10,-.045,.001,2)),None,K_['mar'],'x','slip'))
    return P
XW=.92
def wardset(wall=True,bed=True):
    P=[]
    if wall:
        P+=[q for q in WD_.ward() if q[4] not in('clkf','clkh','unit','lcd')];X=XW
        P.append((rbox(X-.035,X,.86,1.30,-.30,.34,.012,3),None,K_['brass'],'gloss','frm'));P.append((BX(X-.040,X-.034,.90,1.26,-.26,.30),None,K_['pap'],'x','pict'))
        P.append((cat(cyl((X,1.02,-.80),(X-.20,1.10,-.80),.012,10),mv(lathe([(.001,.012),(.05,.010),(.05,-.004),(.001,-.004)],24),rot(0,0,90),(X-.004,1.02,-.80))),None,K_['brass'],'gloss','larm'))
        P.append((mv(lathe([(.040,.10),(.105,-.03),(.098,-.03),(.036,.09)],32),t=(X-.22,1.06,-.80)),None,K_['mar'],'gloss','lsh'));P.append((ball((X-.22,1.045,-.80),.034),None,K_['pap'][[10]*11],'flatc','bulb'))
    else:
        X=-1.5;P.append((BX(-6,3,FL_-.05,FL_,-2.8,2.8),None,K_['tile'],'floor','floor'));P.append((BX(X-.06,X,.30,3.,-2.8,2.8),None,K_['pis'],'wall','wall'));P.append((BX(X-.06,X,FL_,.30,-2.8,2.8),None,K_['aub'],'wall','dado'));P.append((cat(BX(X,X+.03,.27,.33,-2.8,2.8)),None,K_['pap'],'x','trim'))
        cur=lambda z0,z1,n:grid(lambda u,v:(X+.16+.045*np.sin(u*n)+.015*np.sin(u*n*.37+v*2),lp(-.62,1.72,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),150,20);P.append((cat(cur(-2.6,-1.35,44),cur(.55,1.9,50)),None,K_['aub'],'cloth','cur'));P.append((cyl((X+.16,1.76,-2.6),(X+.16,1.76,2.6),.018),None,K_['pap'],'gloss','rail'))
        a,b,y0,y1=-1.05,.25,.62,1.62;P.append((cat(BX(X,X+.05,y0-.05,y0,a-.05,b+.05),BX(X,X+.05,y1,y1+.05,a-.05,b+.05),BX(X,X+.05,y0,y1,a-.05,a),BX(X,X+.05,y0,y1,b,b+.05),BX(X,X+.04,y0,y1,(a+b)/2-.014,(a+b)/2+.014)),None,K_['pap'],'x','win'));P.append((BX(X,X+.01,y0,y1,a,b),None,K_['pap'],'x','tsky'))
    if bed:P+=WD_.hbed()
    return P
MANP=dict(PRP,root=(0,.035,-.10),shR=(4,0,14),elR=(-20,0,0),shL=(4,0,-14),elL=(-20,0,0),twL=0.,twR=0.,sc=1.,sx=.92,neck=(8,-32,4))
def patient(P=None,bl=True):
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**(P or MANP))
    R=[pose('h_skinc',P,SKM_,'skin','skin'),pose('h_hair',P,K_['hair'],'hair','hair'),pose('h_brow',P,K_['hair'],'x','brow'),armcut('m_slv',P,K_['gown'],'cloth',lambda c:c[:,1]>-9)[:4]+('hslv',),pose('b_tee',P,K_['gown'],'cloth','tee'),pose('h_trou',P,K_['gown'],'cloth','htrou')]
    return R+(blanket(patient(dict(P,waist=(0,0,0),shR=(4,0,12),shL=(4,0,-12),neck=(0,0,0)),False),'qh',-.04,1.,cap=.25) if bl else [])
def doctor(P,sit=False,ph=0):
    P=dict(dict(twL=-70.,twR=70.),**P)
    if not sit:r,P=EN.doctor(P,ph);r=hj(r)
    else:
        r,P=PP.woman('D',P,sit=True,extra=False) if hasattr(PP,'woman') else None
    o=[]
    for q in r:
        q=tuple(q)
        if q[4]=='badge':q=q[:2]+(K_['nav'],)+q[3:]
        if q[4]=='khimD':   # keep the scarf clear of the coat
            v=np.asarray(q[0].vertices);c=np.array(P['root'],float)[[0,2]];v=v.copy();v[:,[0,2]]=c+(v[:,[0,2]]-c)*1.09;q=(trimesh.Trimesh(v,q[0].faces,process=False),)+q[1:]
        o.append(q)
    return o,P
PLW_=[((-2.2,2.4,.9),2.7,.30),((-.6,1.7,1.9),2.1,.25),((.58,1.02,-.72),.95,.15)]
def litw(d,g=(1.1,1.05,.95),cols=((.66,.60,.50),(.42,.40,.40),(.85,.60,.28)),amb=(.52,.53,.60)):return lit3(d,g,cols,amb)
def scene2d(im,p):
    """painting on the wall: dunes, sea and a sun; window: evening sky"""
    for nm in('pict','tsky'):
        k=p==nm
        if k.sum()<20:continue
        ys,xs=np.nonzero(k);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];u=(yy-y0)/(y1-y0+1);w=(xx-x0)/(x1-x0+1.)
        if nm=='pict':
            a=ramp(np.clip(.95-.75*u,0,.99),hx('e88a5a f0a868 f8c882 fce2a4'),.9);a[np.hypot((w-.68)*1.3,u-.34)<.13]=(230,74,60);q=u>.52;a[q]=ramp(np.clip(.2+.6*np.sin(xx*.5+yy*1.7)*.5+.3,0,.99),hx('1a5a72 2a7a8e 46a0aa'),.9)[q];q=u>.72+.10*np.sin(w*5+.6);a[q]=ramp(np.clip(.9-.8*(u-.7)/.3,0,.99),hx('8a4a2a b8703a dc9c54 f4c480'),.9)[q]
        else:
            a=ramp(np.clip(.15+.75*u,0,.99),hx('3a3a80 6a4c9a a8609a e0808a f8ac80 fcd49a'),.9);r=np.random.default_rng(4);x=x0
            while x<x1:
                bw=int(r.integers(12,24));h=int(r.uniform(.10,.36)*(y1-y0));q=(xx>=x)&(xx<x+bw-1)&(yy>y1-h);a[q]=(66,44,96) if r.random()<.5 else (88,58,112);q=q&((xx-x)%5==2)&((yy-y1+h)%6==3)&(r.random(q.shape)<.6);a[q]=(255,220,130);x+=bw
        im[k]=(a[k]*(.75+.25*(im[k].mean(1,keepdims=True)/200.).clip(0,1.2))).clip(0,255).astype(np.uint8)
    return im
def stub(im,d,p):
    """short grey stubble on the man"""
    k=p=='skin';A=d['A']*1000;ax=np.abs(A[...,0]);Y=A[...,1];Z=A[...,2];top=np.interp(ax,[0,12,20,30,44,56,66],[719,718,714,704,706,728,768]);low=np.interp(ax,[0,20,40,56,66],[655,658,668,690,715]);lip=(ax/24)**2+((Y-699)/7.5)**2<1;b=k&(Y<top)&(Y>low)&(ax<72)&(Z>-62)&~lip&(np.random.default_rng(3).random(k.shape)<.42);im[b]=(im[b]*.5+np.array([120,120,130])*.42).astype(np.uint8);return im
def shoto(parts,cam,faces=(),aon=None,w=300,h=520,pls=PLW_,**k):
    d=render(parts,cam,w=w,h=h,aon=AO if aon is None else aon,aol=.3,edge=.014,pls=pls,line=(14,8,20));m=c=None
    for who,kw in faces:
        d2=dict(d);d2['names']=['skin' if (who=='skin' and n=='skin') else 'fskin' if n==who else 'zz' for n in d['names']];kk=dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw);sm=kk.pop('smile',0);paint(d2,**kk,who='skin' if who=='skin' else 'fskin')
        if sm:   # corners of the mouth go up
            A=d['A'];q=np.array(d['names']+[''])[d['pid']]==who;x,y=A[...,0]+(.006 if who!='skin' else 0),A[...,1]-(.699 if who!='skin' else .7355);u=np.abs(x)/.027;dv=y-.0085*u**2;L=q&(A[...,2]>.02)&(u<1.25)&(np.abs(y)<.02);d2['ovm']&=~(L&(np.abs(y)<.012));px=1/d['ppm'];z=L&(np.abs(dv+.001)<max(.0032,px*.62));d2['ovm']|=z;d2['ovc'][z]=(92,24,26)
        if m is None:m,c=d2['ovm'].copy(),d2['ovc'].copy()
        else:q=d2['ovm'];m|=q;c[q]=d2['ovc'][q]
    if m is not None:d['ovm'],d['ovc']=m,c
    im=litw(d,**k);nm=np.array(d['names']+['']);p=nm[d['pid']];im=stub(im,d,p);k=p=='hair';hn=gaussian_filter(np.random.default_rng(5).standard_normal(k.shape),(1.3,.5));hn/=hn.std();im[k]=np.clip(im[k]*(.72+.30*np.clip(hn[k],-1.4,1.6))[:,None],0,255).astype(np.uint8);im=scene2d(im,p);return dict(im=im,m=d['m'],name=p,z=d['z'].astype(np.float32),d=d)
def pic(n,L,k=2):cv2.imwrite(BR+'t/'+n+'.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def aim(a,b):
    """rotation whose x axis is a, y axis close to b"""
    a=np.array(a,float);a/=np.linalg.norm(a);b=np.array(b,float);b-=a*(a@b);b/=np.linalg.norm(b);return np.stack([a,b,np.cross(a,b)],1)
