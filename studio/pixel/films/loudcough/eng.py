"""shared parts for the 3-D sets of this film: the driver, the young pipe lagger, the taxi, the pipes"""
from wardx import *
AA='/home/claude/px/vid/loudcough/a/';TT='/home/claude/px/vid/loudcough/t/'
FL=-.915
SKD=hx('200c10 3c1a1a 5c2c26 7c4432 9a5e42 b47a56 ca966e dcb088 eccaa6 f6dfc4 fff4e4')
GREYH=hx('26262a 3c3c40 56565a 747474 90908e a6a6a2 b8b8b2 cacac2 dadad2 eaeae2 f8f8f0')
DARKH=hx('08060a 0e0b10 17121a 221a22 30252c 40323a 54444a 6c5a5e 88767a a8989a c8bcbc')
SHIRTW=hx('3c4660 56627e 74809a 929db2 aeb7c8 c6cdd9 d9dee6 e9ecf0 f5f6f8 ffffff ffffff')
VESTN=hx('0a0c22 10143a 181e52 222a6a 2e3882 3e4a9a 5462b0 7280c6 98a4da c2caec eceffa')
TROU=hx('14161e 1e222c 2c313e 3c4352 4e5668 626b80 7a8498 98a1b2 b6bdca d4d9e0 f0f2f5')
BOIL=hx('08202c 0e303e 164454 205a6a 2e7282 408a98 5aa2ac 7cbabe a2d0d0 c8e4e2 eef8f6')
HELM=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff')
BOOTS=hx('0a0a10 14141c 20202a 2e2e3a 3e3e4c 525262 6a6a7a 868694 a6a6b2 c8c8d0 ececf0')
MINT=hx('06262a 0c3a3e 145256 206c6e 308886 46a49e 64beb4 8ad4c8 b2e6dc d8f4ee ffffff')
IVOR=hx('4c4438 6e6452 928670 b0a48c c8bea6 dcd3be eae3d2 f4efe2 fbf8f0 ffffff ffffff')
GLASS=hx('060c18 0a1422 0e1e30 142a3e 1a384e 224860 2e5c74 3e748a 5a92a4 90bcc6 e0f2f4')
CHROM=hx('20242e 363c4a 505868 6e7788 8d96a6 aab2be c4cad3 dadee4 ecEef1 f8f9fa ffffff'.lower())
RUBB=hx('06060a 0c0c12 14141c 1e1e28 2a2a36 383846 4a4a5a 606072 7c7c8e a0a0ae cacad4')
AMBL=hx('4a1e02 7a3602 a85404 d47808 f09a18 fcb838 ffd060 ffe490 fff2c0 fffbe6 ffffff')
GREYB=hx('84848a 8c8c90 a0a09e bebeb8 d2d2ca e2e2d8 eeeee4 f8f8ee fcfcf4 ffffff ffffff')
def driver(P,legs=True):
    return [pose('h_skinc',P,SKD,'skin','skin'),pose('h_hair',P,GREYH,'hair','hair'),pose('h_brow',P,GREYH*.6,'x','brow'),pose('h_trou',P,TROU,'cloth','trou'),pose('h_boot',P,BOOTS,'gloss','boot'),pose('d_shirt',P,SHIRTW,'cloth','shirt'),pose('d_hem',P,SHIRTW,'cloth','hem'),pose('h_vest',P,VESTN,'cloth','vest')]
_drv=driver
def driver(P,legs=True):return [q for q in _drv(P) if legs or q[4] not in('trou','boot','hem')]
def lagger(P):
    return [pose('h_skinc',P,SKD,'skin','skin'),pose('h_hair',P,DARKH,'hair','hair'),pose('h_brow',P,DARKH*.5,'x','brow'),pose('h_trou',P,BOIL,'cloth','trou'),pose('h_boot',P,BOOTS,'gloss','boot'),pose('d_shirt',P,BOIL,'cloth','shirt'),pose('d_hem',P,BOIL,'cloth','hem'),armcut('m_slv',P,BOIL,'cloth',lambda c:c[:,1]>-9),pose('h_helm',P,HELM,'gloss','helm')]
def _hem(y0=.17,y1=-.13):
    """loose shirt tail, a plain tube: no body shape under it"""
    th=np.linspace(0,2*np.pi,90,endpoint=False);R_=[]
    for y in np.linspace(y0,y1,40):
        k=(y0-y)/(y0-y1);rx=np.interp(k,[0,.3,1],[.172,.226,.258]);rz=np.interp(k,[0,.3,1],[.140,.200,.248]);f=(.007*np.sin(th*9+y*6)+.004*np.sin(th*17-y*9))*k;R_.append(np.stack([(rx+f)*np.sin(th),np.full(90,y),(rz+f)*np.cos(th)-.008],1))
    return loft(R_)
RAW['d_hem']=_hem()
RAW['d_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.30))|(tors(c)&(c[:,1]>.10)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.016,6)
_vs=lambda c:tors(c)&(np.abs(c[:,0])<.185)&(c[:,1]>.045)&(c[:,1]<.618)&~((c[:,2]>.0)&(np.abs(c[:,0])<(c[:,1]-.36)*.36))
RAW['h_vest']=shell(_vs,.031,10);RAW['h_helm']=O._C['h_helm'][0][1]
# ------------------------------------------------ the taxi: nose to the left (-x), near side at z = 0
def _ring(x,z0,z1,y0,y1,n=150,p=5.):
    a=np.linspace(0,2*np.pi,n,endpoint=False);c,s=np.cos(a),np.sin(a);r=(np.abs(c)**p+np.abs(s)**p)**(-1/p);return np.stack([np.full(n,x),(y0+y1)/2+(y1-y0)/2*r*s,(z0+z1)/2+(z1-z0)/2*r*c],1)
CW=1.62;WX=(-1.32,1.30)
def _body():
    xs=np.linspace(-2.12,2.12,420);R_=[]
    for x in xs:
        top=np.interp(x,[-2.12,-2.05,-1.9,-1.2,-.80,1.05,1.5,1.98,2.08,2.12],[-.28,-.16,-.10,-.02,.055,.065,.03,-.01,-.09,-.24]);w=np.interp(abs(x),[0,1.4,1.9,2.05,2.12],[0,0,.05,.12,.26]);bot=np.interp(abs(x),[0,1.8,2.12],[-.70,-.68,-.52]);R_.append(_ring(x,-CW+w,-w,bot,top))
    m=loft(R_);cap=[trimesh.convex.convex_hull(r+np.random.default_rng(0).normal(0,1e-4,r.shape)) for r in(R_[0],R_[-1])];return cat(m,*cap)
def _cabin(gr=0.):
    ys=np.linspace(.04,.53,110);R_=[];n=420;a=np.linspace(0,2*np.pi,n,endpoint=False)
    for y in ys:
        k=(y-.04)/.49;e=max(0,(k-.86)/.14);x0=lp(-.98,-.42,k)+.10*e*e;x1=lp(1.28,.80,k)-.10*e*e;iz=lp(.05,.20,k)+.08*e*e;p=6.;c,s=np.cos(a),np.sin(a);r=(np.abs(c)**p+np.abs(s)**p)**(-1/p);R_.append(np.stack([(x0+x1)/2+(x1-x0)/2*r*c,np.full(n,y+.0*r),-CW/2+(CW/2-iz)*r*s],1)+0)
    R_.append(R_[-1]*np.array([.6,1,.6])+np.array([.08,.012,-CW/2*.4]));R_.append(R_[-1]*np.array([.1,1,.1])+np.array([.17,.003,-CW/2*.9]));return loft(R_)
DX=(-.60,.34)               # the driver's door, hinge at the front
def _split(m,sel):
    k=sel(m.triangles_center);a=trimesh.Trimesh(m.vertices,m.faces[k],process=False);b=trimesh.Trimesh(m.vertices,m.faces[~k],process=False);a.remove_unreferenced_vertices();b.remove_unreferenced_vertices();return a,b
_B=_body();_K=_cabin()
def _arch(c):return ((np.hypot(c[:,0]-WX[0],c[:,1]+.56)<.40)|(np.hypot(c[:,0]-WX[1],c[:,1]+.56)<.40))&(np.abs(c[:,2]+CW/2)>.45)
def _glass(c):
    y=c[:,1];k=(y-.04)/.49;x=c[:,0];g=(y>.085)&(y<.455);side=np.abs(c[:,2]+CW/2)>CW/2-lp(.05,.20,k)-.05;xf=lp(-.98,-.42,k);xb=lp(1.28,.80,k)
    return g&((side&(x>xf+.09)&(x<xb-.12)&~((x>DX[1]-.035)&(x<DX[1]+.045)))|(~side))
def taxi(door=0.,glass=True):
    """door = degrees the driver's door stands open"""
    body,_=_split(_B,lambda c:~_arch(c));near=lambda c:c[:,2]>-.22
    ind=lambda c:near(c)&(c[:,0]>DX[0])&(c[:,0]<DX[1])&(c[:,1]>-.58)
    gl,sh=_split(_K,_glass);P=[]
    dp,bp=_split(body,ind);dc,sc=_split(sh,lambda c:ind(c)&(c[:,1]<.47)&(c[:,0]>lp(-.98,-.42,(c[:,1]-.04)/.49)+.05));dg,sg=_split(gl,ind)
    hz=np.array([DX[0],0,-.03]);R=rot(0,-door,0)
    def sw(m):return trimesh.Trimesh((np.asarray(m.vertices)-hz)@R.T+hz,m.faces,process=False)
    low=lambda c:c[:,1]<-.17
    for q,s in((bp,''),(dp,'d')):
        a,b=_split(q,low);f=sw if s else (lambda m:m);P+=[(f(a),np.asarray(a.vertices),IVOR,'gloss','tlow'+s),(f(b),np.asarray(b.vertices),MINT,'gloss','tup'+s)]
    P+=[(sc,None,MINT,'gloss','tcab'),(sw(dc),None,MINT,'gloss','tcabd')]
    if glass:P+=[(sg,None,GLASS,'gloss','glass'),(sw(dg),None,GLASS,'gloss','glassd')]
    P.append((sw(rbox(DX[1]-.17,DX[1]-.05,-.045,-.015,-.005,.022,.010,2)),None,CHROM,'gloss','hand'));P.append((rbox(.50,.62,-.045,-.015,-.005,.022,.010,2),None,CHROM,'gloss','hand2'))
    P.append((BX(-1.0,1.0,-.62,.02,-CW+.12,-.10),None,RUBB,'x','inside'))
    for x in WX:
        T=trimesh.creation.torus(.245,.085,major_sections=48,minor_sections=16);T=trimesh.Trimesh(np.asarray(T.vertices)+np.array([x,-.585,-.13]),T.faces,process=False);P.append((cat(T,cyl((x,-.585,-.24),(x,-.585,-.09),.25,40)),None,RUBB,'x','tyre'));P.append((cat(cyl((x,-.585,-.13),(x,-.585,-.062),.165,32),cyl((x,-.585,-.10),(x,-.585,-.045),.05,16)),None,CHROM,'gloss','hub'));P.append((cat(*[ball((x+.115*np.cos(a),-.585+.115*np.sin(a),-.062),(.024,.024,.012)) for a in np.arange(6)*np.pi/3]),None,RUBB,'x','holes'))
    P.append((rbox(-.20,.36,.535,.70,-CW/2-.12,-CW/2+.12,.03,4),None,AMBL,'gloss','sign'))
    P.append((cat(rbox(-2.17,-1.98,-.52,-.42,-CW+.2,-.14,.03,3),rbox(1.98,2.17,-.52,-.42,-CW+.2,-.14,.03,3)),None,CHROM,'gloss','bump'));P.append((ball((-1.98,-.22,-.20),(.10,.085,.10)),None,IVOR,'gloss','lamp'));P.append((ball((2.02,-.18,-.18),(.06,.075,.08)),None,V_['coral'],'gloss','tail'))
    P.append((cat(rbox(-.80,-.66,.06,.15,.0,.13,.03,3)),None,MINT,'gloss','mirror'))
    CS=.90;f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*CS+np.array([0,FL*(1-CS),0]),m.faces,process=False)
    return [(f(q[0]),np.asarray(q[0].vertices) if q[1] is None else q[1])+q[2:] for q in P]
def lit(d,W_=((.98,.86,.70),(.44,.46,.58),(1.0,.55,.26))):
    """one finished picture: warm key, cool fill, rust bounce"""
    e=d['e'];L=d['PL'];k,a_,b_=[np.array(x) for x in W_];im=pal_(d,.12+.68*d['v']+.24*np.minimum(L[0]*1.4,1))*(a_+q8(np.minimum(L[0]*1.4,1.1))*k*.75+q8(np.minimum(L[1]*1.3,1.))*b_*.55);im[e]=im[e]*.1+np.array([10,6,14]);return np.clip(im,0,255).astype(np.uint8)
def shot2(parts,cam,pls,aon=10,edge=.02,w=300,h=520,face=None,grey=False,W_=None,aol=.3):
    d=render(parts,cam,w,h,aon=aon,aol=aol,edge=edge,pls=pls)
    if face is not None:
        import room;keep=P2['hair'];P2['hair']=GREYB if grey else DARKH;paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=grey),**face));P2['hair']=keep
        nm=np.array(d['names']+['']);d['ovm']&=nm[d['pid']]!='helm'
    h_=(np.array(d['names']+[''])[d['pid']]=='hair').astype(np.uint8);d['e']&=~(cv2.erode(h_,np.ones((3,3)))>0)
    im=lit(d) if W_ is None else lit(d,W_);nm=np.array(d['names']+['']);return dict(im=im,m=d['m'],pn=nm[d['pid']],X=d['X'].astype(np.float32),A=d['A'].astype(np.float32),v=d['v'].astype(np.float32),z=d['z'].astype(np.float32))
def keep(o,ks=('im','m')):return {k:o[k] for k in ks}
def strip_(L,f,bg=(120,150,170)):
    I=[]
    for o in L:a=o['im'].copy();a[~o['m']]=bg;I.append(a)
    cv2.imwrite(TT+f,np.concatenate(I,1)[...,::-1])

SGN=np.array([(-.17,.685,-CW/2+.122),(.33,.685,-CW/2+.122),(.33,.55,-CW/2+.122),(-.17,.55,-CW/2+.122)])*.90+np.array([0,FL*.10,0])
