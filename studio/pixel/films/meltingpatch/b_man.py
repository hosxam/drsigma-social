"""the man of sixty, sitting up on a trolley and talking; sage tiles, the red box on the wall behind him"""
import sys;sys.path[:0]=['/home/claude/px/vid/quietpressure']
from me import *
import me
OUT='/home/claude/px/vid/meltingpatch/';T='test' in sys.argv;AON=4 if T else 14
FL=-.88;MT=-.115;HZ=-.16;BW=.34;BK=60
lp_=lambda a,b,k:a+(b-a)*k
def trol():
    R=rot(BK,0,0);h=np.array([0,MT-.02,HZ]);TT=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-h)@R.T+h,m.faces,process=False)
    reg('b_matt',cat(rbox(-BW,BW,MT-.09,MT,HZ+.005,.96,.03,4),TT(rbox(-BW,BW,MT-.09,MT,-.99,HZ-.005,.03,4))))
    sh=lambda z0,z1,n:grid(lambda u,v:(lambda x,z:(x,MT+.010+.004*np.sin(x*37+z*15+2*np.sin(z*9))+.003*np.sin(z*46+x*9),z))(lp_(-BW+.015,BW-.015,u),lp_(z0,z1,v)),50,n)
    reg('b_sheet',cat(sh(HZ+.02,.94,90),TT(sh(-.97,HZ,70))))
    def pill(u,v):x=lp_(-.25,.25,u);z=lp_(-.99,-.66,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);d=.022*np.exp(-((x/.12)**2+((z+.82)/.12)**2));return (x,MT+.012+.085*max(0,e)**.6-d*1.6,z)
    reg('b_pill',TT(grid(pill,46,30)))
    reg('b_frame',cat(rbox(-BW+.02,BW-.02,MT-.15,MT-.095,-.55,.95,.01,1),*[cyl((sx*.24,MT-.14,sz*.55),(sx*.24,FL+.14,sz*.72),.02) for sx in(-1,1) for sz in(-1,1)],rbox(-.20,.20,FL+.24,FL+.32,-.70,.70,.02,2),*[cyl((sx*.24,FL+.16,-.74),(sx*.24,FL+.16,.74),.016) for sx in(-1,1)]))
    reg('b_wheel',cat(*[trimesh.creation.cylinder(radius=.075,segment=[(sx*.25-.02,FL+.075,sz*.72),(sx*.25+.02,FL+.075,sz*.72)],sections=20) for sx in(-1,1) for sz in(-1,1)]))
    RY=MT+.20;rl=lambda x:cat(*[cyl((x,MT-.10,z),(x,RY,z),.0095) for z in np.linspace(.10,.62,6)],cyl((x,RY,.06),(x,RY,.66),.0165),cyl((x,MT-.10,.06),(x,MT-.10,.66),.013),cyl((x,MT-.10,.06),(x,RY,.06),.0165),cyl((x,MT-.10,.66),(x,RY,.66),.0165))
    reg('b_railn',rl(BW+.045));reg('b_railf',rl(-BW-.045))
    def f(u,v):
        z=lp_(-.10,.93,v);x=lp_(-1,1,u);X=x*(BW+.022);a=abs(x);leg=.275*(1-.10*v)*(np.exp(-(abs(X-.10)/.11)**3)+np.exp(-(abs(X+.10)/.11)**3))-.05*math.exp(-(X/.05)**2);leg=min(leg,.27)
        y=MT+.035+leg+.05*math.exp(-((z+.09)/.07)**2)+.012*math.sin(z*31+X*13+2*math.sin(X*9+z*5))+.007*math.sin(z*61-X*22)
        if a>.90:k=(a-.90)/.10;X=np.sign(x)*(BW+.012+.02*k);y=MT+.045-.20*k**1.2+.010*math.sin(z*40)
        return (X,y,z)
    reg('b_blk',grid(f,80,100))
WX=-1.10
def roomg():
    reg('m_wall',BX(WX-.05,WX,.10,3.,-3,3));reg('m_dado',BX(WX-.05,WX,FL,.10,-3,3));reg('m_strip',cat(BX(WX,WX+.03,.08,.13,-3,3),BX(WX,WX+.02,FL,FL+.1,-3,3)));reg('m_floor',BX(-3,3,FL-.05,FL,-3,3))
    y0,y1,z0,z1=.70,1.20,-.50,-.10;d=.17;x=WX
    reg('k_box',cat(rbox(x,x+d,y0-.03,y0,z0-.03,z1+.03,.008,2),rbox(x,x+d,y1,y1+.03,z0-.03,z1+.03,.008,2),rbox(x,x+d,y0,y1,z0-.03,z0,.008,2),rbox(x,x+d,y0,y1,z1,z1+.03,.008,2)))
    reg('k_back',BX(x,x+.012,y0,y1,z0,z1));reg('k_cart',rbox(x+.03,x+.13,y0+.02,y0+.30,z0+.07,z1-.09,.006,2));reg('k_band',BX(x+.1301,x+.132,y0+.10,y0+.18,z0+.07,z1-.09));reg('k_hd',cyl((x+d+.02,.89,z0+.0),(x+d+.02,1.01,z0+.0),.014))
    reg('m_pole',cat(cyl((-.62,FL,-.95),(-.62,1.45,-.95),.013),cyl((-.75,1.43,-.95),(-.49,1.43,-.95),.010)));reg('m_bag',rbox(-.70,-.54,1.06,1.36,-.96,-.90,.028,4))
SAGE=hx('0c1812 16281e 223a2c 30503c 40674e 548064 6c997c 88b296 a6c9b0 c6dfcc e6f3e8');SAGD=hx('081210 0e1f1c 16302b 20433c 2c584f 3b6e63 508879 6ca292 8cbcac b2d6c8 dcf0e6');CRIM=hx('1e0206 3e060e 640c16 8c141e b42028 d23632 e8564a f48070 fcac9a fed8cc ffffff')
GWN=hx('0a0c34 141a52 202a74 303e98 4456b8 5e72d0 7c90e2 9caeee bccaf6 dce4fc ffffff');MUST=hx('3a1c04 5e3406 8a520a b27414 d49624 eab43e f8ce62 fee38e fff2bc fffae0 ffffff');SHT=hx('28344c 3c4c68 566a88 7488a4 92a4bc aebed0 c8d4e2 dce6ee ecf2f8 f8fbfe ffffff');STL=hx('1c2230 2e3648 465064 606c82 7c8aa0 98a6ba b4c0d0 ced8e4 e4ecf4 f6fafc ffffff');BLKK=hx('060608 0c0c12 14141c 1e1e28 2a2a36 383846 4a4a58 62626e 80808a a4a4aa d0d0d4');CLR=hx('1a3040 28465a 3a6076 527c92 6e98ac 8cb2c4 aacad8 c6dee8 deeef4 f0f8fc ffffff')
SALT=hx('1c1c24 2c2c36 40404c 585864 72727e 8c8c98 a6a6b0 bebec6 d4d4da e8e8ec ffffff');SKM_=(P_['skin']*.62+P_['skindark']*.38).astype(np.uint8)
trol();roomg()
PAT=[('h_skinc','.',SKM_,'skin'),('h_hair','.',SALT,'skin'),('h_brow','.',SALT,'x'),('h_under','.',GWN,'smooth'),('h_tee','.',GWN,'bone'),('h_coll','.',WHT,'x'),('h_trim','.',WHT,'x')]
reg('h_skinc',shell(lambda c:~top(c)&((c[:,1]>.40)|isarm(c)),0.));reg('h_tro3',trimesh.Trimesh(O._C['h_trou'][0][1].vertices,O._C['h_trou'][0][1].faces[O._C['h_trou'][0][1].triangles_center[:,1]>.03],process=False));PAT.append(('h_tro3','.',NAV,'bone'))
BED=[('b_matt','.',BLKK,'x'),('b_sheet','.',SHT,'bone'),('b_pill','.',SHT,'bone'),('b_frame','.',STL,'cartilage'),('b_wheel','.',BLKK,'cartilage'),('b_railn','.',STL,'cartilage'),('b_railf','.',STL,'cartilage'),('b_blk','.',MUST,'bone')]
RM=[('m_wall','.',SAGE,'x'),('m_dado','.',SAGD,'x'),('m_strip','.',WHT,'x'),('m_floor','.',SAGD,'x'),('k_box','.',CRIM,'cartilage'),('k_back','.',CRIM,'x'),('k_cart','.',WHT,'x'),('k_band','.',GWN,'x'),('k_hd','.',STL,'cartilage'),('m_pole','.',STL,'cartilage'),('m_bag','.',CLR,'cartilage')]
_po=me.poser
def poser(P):
    f=_po(P);return lambda v,n:(np.asarray(v,float) if n[:2] in('b_','m_','k_') else f(v,n))
me.poser=poser;room.poser=poser
def lit(d,warm=1.):
    X=d['P'].astype(float);im=d['im'].astype(float);nm=list(d['names'])+[''];y,z=X[...,1],X[...,2]
    wl=d['pid']==nm.index('m_wall');r=np.floor((y-.13)/.15);u=(z+.11*(r%2))/.22;g=wl&((np.abs(((y-.13)/.15)%1-.5)>.465)|(np.abs(u%1-.5)>.478));k=wl&~g;im[wl]*=1.45;im[g]*=.62;im[k]*=(.93+.04*((r*3+np.floor(u)*5)%4))[k][:,None];hl=k&((u%1)<.16)&(((y-.13)/.15)%1>.70);im[hl]=np.clip(im[hl]*1.16,0,255)
    D=lambda p,q:np.exp(-((X-np.array(p))**2).sum(-1)/(2*q*q))[...,None];L=np.array([.92,.98,.98])+D((.3,1.0,-.3),.6)*np.array([.50,.42,.26])+D((WX+.2,1.0,-.3),.42)*np.array([.55,.40,.28]);return np.clip(im*L,0,255).astype(np.uint8)
SITB=dict(rroot=(-90,0,0),root=(0,.0,.0),waist=(BK-1,0,0),neck=(-4,34,0),shL=(12,0,-13),shR=(8,0,15),elL=(-46,0,0),elR=(-38,0,0))
CM=dict(yaw=-52,pitch=13,ext=520/385.,cen=(-.165,.43,-.33),w=300,h=520)
CW=dict(yaw=-52,pitch=17,ext=520/205.,cen=(-.10,.22,.02),w=300,h=520)
_bg={}
def one(P,cm,k=0.,**f):
    d=spr2(PAT+BED+RM,P,k,cm,**f);return d
def spr2(L,P,k,cm,SM=0.,mouth=0.,open=.9,brow=0.,pale=0.):
    d=sprite(L,deform=chest(P,k),aol=.10,aon=AON,**cm);paint(d,P,SM=SM,mouth=mouth,open=open,brow=brow,beard=False,pale=pale);d['im']=lit(d);g=poser(P);px=lambda q:tuple(float(np.ravel(a)[0]) for a in d['pix'](np.array(q,float)))
    return dict(im=d['im'],chest=px(g(np.array([[0,.47,.11]]),'h_tee')[0]),head=px(g(np.array([[0,.80,.09]]),'h_hair')[0]),box=px((WX+.17,.95,-.30)),skin=np.isin(np.array(d['names']+[''])[d['pid']],['h_skinc']))
if __name__=='__main__':
    t=time.time();o={}
    if T:o['mid']=[one(SITB,CM,mouth=.6,SM=.3)];o['wide']=[one(SITB,CW)]
    else:
        TALK=[(0,.0),(1,.35),(2,.75),(3,.35)]
        o['mid']=[one(dict(SITB,waist=(BK-1+.8*math.cos(math.pi*i/2),0,0),neck=(-4+1.5*math.sin(math.pi*i/2),34-3*(i==2),2*(i%2))),CM,k=.5+.5*math.cos(math.pi*i/2),mouth=m,SM=.5) for i,m in TALK];print(time.time()-t,flush=True)
        o['wide']=[one(SITB,CW,k=i) for i in(0,1.)]
        DWN=dict(SITB,waist=(BK-3,0,-7),neck=(24,-4,-20),shL=(14,0,-20),shR=(14,0,24),elL=(-16,0,0),elR=(-14,0,0))
        o['fall']=[one(mix(SITB,DWN,q*q*(3-2*q)),CM,open=.9-.62*q,mouth=.25,SM=-.4,brow=0,pale=.35*q) for q in np.linspace(0,1,7)];print(time.time()-t,flush=True)
        o['low']=[one(DWN,CM,k=k,open=.28,mouth=.25,SM=-.5,pale=.35) for k in(0,.5,1.)]
        pickle.dump(o,open(OUT+'a/man.pkl','wb'))
    z=[q['im'] for k in o for q in o[k]][:12];cv2.imwrite(OUT+'t/man.png',np.concatenate(z,1)[...,::-1]);print(time.time()-t,[ (q['chest'],q['box']) for k in o for q in o[k][:1]])
