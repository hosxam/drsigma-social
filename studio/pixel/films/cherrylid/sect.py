"""mid-line cut through the girl's mouth and throat, facing right. real larynx / trachea / epiglottis meshes, soft tissue painted. units: z -> right, y -> up"""
import endo as E
from rend import *
import math
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
w,h=W,H
px=lambda z,y:((z-CZ)*SC+w/2,h/2-(y-CY)*SC)
Yg,Xg=np.mgrid[0:h,0:w]+.5
def setup(s=190.,cz=.75,cy=6.28):
    global SC,CZ,CY,U,Vv,_L,_B;SC,CZ,CY=s,cz,cy;U=(Xg-w/2)/SC+CZ;Vv=CY-(Yg-h/2)/SC;_L=_B=None
setup()
b=np.tile(B8,(66,38))[:h,:w]
def noise(s,seed=0):g=gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
n1,n2,n3=noise(9,3),noise(2.2,5),noise(1,6)
def rm(im,k,p,v):q=hx(p) if isinstance(p,str) else p;im[k]=q[np.clip(np.floor(np.clip(v,0,.999)*len(q)+b*.8),0,len(q)-1).astype(int)][k]
def smooth(pts):
    p=np.array([px(*q) for q in pts])
    for _ in range(3):q=np.roll(p,-1,0);p=np.stack([p*.75+q*.25,p*.25+q*.75],1).reshape(-1,2)
    return p
def poly(pts):k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[np.round(smooth(pts)).astype(np.int32)],1);return k>0
def dil(k,n):return cv2.dilate(k.astype(np.uint8),cv2.getStructuringElement(2,(n,n)))>0
def edge_(im,k,c=(38,8,20),lim=None):e=dil(k,3)&~k;e=e if lim is None else e&lim;im[e]=c
def solid(im,pts,p,v0=.5,st=0.,ang=0.,out=(38,8,20),k=None,fr=60):
    k=poly(pts) if k is None else k;dd=edt(k);g=np.gradient(gf(dd,2.));bev=np.clip(.5+.5*(g[0]*.75+g[1]*.6),0,1);v=v0+.30*(bev-.5)*np.exp(-dd/12)+.05*n1+.045*n3+.08*np.clip(1-dd/3,0,1)
    if st:v=v+st*np.sin((U*np.cos(ang)+Vv*np.sin(ang))*fr+n1*1.6)
    rm(im,k,p,v);edge_(im,k,out);return k
FL_='3a0e18 5c1c28 802e38 a44a4c c0685e d88c78 ecb498';BO='5a4630 8a7250 b49c74 d6c298 eee0be fff6e0';MU='3a0c1a 621828 8a2836 aa4044 c8605a e08a7a f2b6a0';AIR='080612 100a20 1a1230 281c44 3a2a5c';LIN='7a1c30 a4343e c85256 e47e76 f8b4a6'
SKO=[(-.6,7.9),(1.40,7.75),(1.47,7.40),(1.43,7.20),(1.50,7.05),(1.58,6.93),(1.55,6.86),(1.50,6.82),(1.54,6.73),(1.52,6.67),(1.46,6.67),(1.40,6.66),(1.30,6.56),(1.30,6.47),(1.37,6.47),(1.385,6.43),(1.34,6.38),(1.35,6.28),(1.29,6.16),(1.16,6.10),(.92,6.10),(.70,6.12),(.64,6.02),(.63,5.86),(.66,5.70),(.78,5.50),(.92,5.25),(1.02,4.8),(1.05,4.6),(-.6,4.6)]
NOSE=[(1.52,6.845),(1.46,6.845),(1.47,6.96),(1.40,7.16),(1.10,7.30),(.80,7.30),(.50,7.22),(.30,7.18),(.16,7.10),(.13,6.90),(.36,6.92),(.50,7.00),(.80,7.02),(1.15,7.01),(1.36,6.97)]
TRC=lambda y:np.interp(y,[4.6,4.96,5.4,5.81,5.95,6.05],[.14,.186,.27,.355,.33,.33])
def pharynx():return [(.36,7.10),(.16,7.06),(.13,6.80),(.13,6.40),(.135,6.12),(.165,5.98),(.22,5.94),(.40,6.05),(.47,6.12),(.50,6.30),(.52,6.50),(.50,6.72),(.42,6.95)]
LUM=[(.21,6.06),(.245,5.95),(.29,5.86),(.272,5.76),(.215,5.6),(.165,5.4),(.10,5.0),(.05,4.6),(.24,4.6),(.28,5.0),(.355,5.4),(.41,5.62),(.43,5.76),(.375,5.86),(.40,5.95),(.44,6.06)]
MOUTH=[(1.60,6.66),(1.46,6.67),(1.41,6.76),(1.28,6.86),(1.05,6.93),(.80,6.92),(.58,6.91),(.46,6.78),(.42,6.50),(.44,6.20),(.60,6.20),(.90,6.36),(1.20,6.42),(1.32,6.47),(1.60,6.47)]
def tongue(pr=0.,back=0.):
    P=np.array([(1.29,6.50),(1.24,6.60),(1.08,6.69),(.90,6.735),(.72,6.71),(.585,6.60),(.525,6.44),(.505,6.27),(.475,6.13),(.56,6.13),(.70,6.20),(.92,6.27),(1.12,6.34),(1.25,6.40)]);z,y=P.T;top=np.isin(np.arange(14),(1,2,3,4,5,6,7))
    y=y-top*pr*(.21*np.exp(-((z-.98)/.24)**2)+.05*np.exp(-((z-.62)/.2)**2));z=z-top*pr*.135*np.exp(-((y-6.42)/.17)**2)*(z<.75)-top*back*.085*np.exp(-((y-6.42)/.2)**2)*(z<.8);return list(zip(z,y))
_L=None
def lar():
    """half larynx + windpipe, inner side to us"""
    global _L
    if _L is not None:return _L
    os.chdir('/home/claude/px/mesh');from lib import load;M=dict(load('hra/larynx.glb'));T_=dict(load('hra/trachea.glb'));os.chdir('/');S=Scene()
    for i,(n,m) in enumerate(list(M.items())+[(k,v) for k,v in T_.items() if 'cartilage' in k or k.endswith('VH_M_trachea')]):
        if 'epigl' in n:continue
        mv=np.asarray(m.vertices).copy();ff=np.asarray(m.faces);ff=ff[(mv[ff][:,:,0]>-.0035).any(1)];mv[:,0]=np.maximum(mv[:,0],-.0035);q=trimesh.Trimesh(mv,ff,process=False);v=np.asarray(q.vertices);zu,yu=.22+(v[:,2]-.022)*8.5,6.02+(v[:,1]-.665)*8.5;zu=zu+np.clip(5.80-yu,0,9)*.21
        S.add(np.stack([(zu-CZ)*SC+w/2,h/2-(yu-CY)*SC,-(v[:,0]+.0035)*8.5*SC],1),q.faces,np.c_[v*1000,np.zeros(len(v))],1 if ('thyroid' in n or 'cricoid' in n) else 2 if ('aryt' in n or 'corn' in n) else 4 if n.endswith('VH_M_trachea') else 3)
    _L=S.cast(aon=24,aol=.085*SC);return _L
def base():
    """everything that does not move"""
    im=np.zeros((h,w,3));v=.35+.10*noise(26,4)+.10*(1-Yg/h);rm(im,np.ones((h,w),bool),'0c0a20 14122e 1e1c44 2c2a5a 3c3a72',v);sk=poly(SKO);D=edt(np.pad(sk,((1,1),(40,1)),mode='edge'))[1:-1,40:-1]
    rm(im,sk,FL_,.50+.06*n1+.07*n3-.07*(n2>1.1)+.05*np.sin(U*38+Vv*22+n1*2));k=sk&(D<9);rm(im,k,'f0a878 e8a070 d88c62 c0704c a85a40'[::1],.30+.08*n3+.07*D);k=sk&(D<3.2);rm(im,k,'9a5038 c07450 e09a70 f6c49a ffe2c4',.62+.1*n3);im[sk&(D<=1.3)]=(30,8,18)
    # skull base + palate bone
    solid(im,[(.10,8.6),(1.38,8.6),(1.415,7.45),(1.20,7.37),(.80,7.36),(.46,7.30),(.22,7.26),(.02,7.30),(-.3,7.5)],BO,.55);gy=np.abs(noise(7,17));K_=poly([(-.3,8.6),(1.32,8.6),(1.33,7.56),(1.15,7.47),(.80,7.45),(.5,7.40),(.24,7.36),(.0,7.40),(-.4,7.5)]);rm(im,K_,'2a1838 48285a 6a407a 8c5e98 b086b6 d4b2d2',.52+.10*n1-.36*(gy<.13)+.10*n3);edge_(im,K_)
    for i in range(9):
        y=7.08-.265*i;z=-.045-.004*i;solid(im,[(z-.16,y+.105),(z+.12,y+.115),(z+.135,y-.09),(z-.16,y-.10)],BO,.55);solid(im,[(z-.16,y-.105),(z+.128,y-.10),(z+.128,y-.145),(z-.16,y-.15)],'3a6474 6a9aac 9cc4d0 cce8ee',.55)
    # long muscle in front of the spine, hyoid, jaw bone, teeth
    solid(im,[(.075,7.1),(.105,7.1),(.115,6.2),(.10,5.6),(.05,4.6),(.0,4.6),(.07,5.6),(.08,6.2)],MU,.45,.08,.0)
    solid(im,[(1.12,6.33),(1.27,6.42),(1.325,6.36),(1.31,6.22),(1.22,6.165),(1.12,6.20)],BO,.58)
    solid(im,[(.585,6.115),(.635,6.10),(.63,6.045),(.585,6.035),(.565,6.07)],BO,.62)
    # food pipe : closed, behind the windpipe
    es=np.array([px(*q) for q in((.185,5.97),(.165,5.75),(.11,5.5),(.055,5.2),(.0,4.8),(-.03,4.6))]);es=np.round(es).astype(np.int32);f_=SC/190.;cv2.polylines(im,[es],False,(48,10,26),int(19*f_));cv2.polylines(im,[es],False,(170,64,72),int(19*f_)-4);cv2.polylines(im,[es-[2,0]],False,(206,98,96),int(9*f_));cv2.polylines(im,[es],False,(92,20,40),int(3*f_))
    a=(poly(NOSE)|poly(pharynx())|poly(LUM)|(poly(MOUTH)));lin=dil(a,int(11*SC/190)|1)&sk&~a;rm(im,lin,LIN,.50+.10*np.sin(U*70+Vv*46+n1*2)+.10*n3);edge_(im,lin|a,(70,10,28),sk);rm(im,a,AIR,.45+.10*n1+.06*n3)
    # turbinates, palate, uvula
    for pts in([(1.36,7.16),(1.10,7.235),(.70,7.215),(.72,7.165),(1.10,7.17),(1.34,7.09)],[(1.38,7.06),(1.10,7.105),(.62,7.10),(.64,7.06),(1.10,7.06),(1.36,7.02)]):solid(im,pts,'7c2038 a83a4c cc5c62 ea8c84 ffc4b4',.55,.04,.5)
    solid(im,[(1.43,6.955),(1.10,6.985),(.72,6.99),(.70,6.945),(1.10,6.945),(1.40,6.86)],BO,.62)
    solid(im,[(.75,6.995),(.55,6.98),(.40,6.88),(.345,6.70),(.355,6.585),(.40,6.57),(.425,6.68),(.52,6.83),(.75,6.925)],MU,.64,.03,.5)
    solid(im,[(1.405,6.82),(1.47,6.82),(1.455,6.655),(1.42,6.655)],'9a8c80 cabfb0 f0e8da ffffff',.78);solid(im,[(1.285,6.40),(1.335,6.41),(1.325,6.525),(1.295,6.525)],'9a8c80 cabfb0 f0e8da ffffff',.78)
    # real cartilage half
    q=lar();pt=q['part'];g=light(q['N'],q['ao'],.25*n3,.30,.16,.58);CA=hx('1c3440 34586a 5a8698 86b2c0 b2d6de dcf2f4 ffffff');WL=hx('24061a 440e28 6a1c36 923446 b85660 da8a84 f4c0b0')
    for i,p,o in((4,WL,.0),(3,CA,.06),(1,CA,.03),(2,hx('6a5038 a08258 d0b482 f0deb4 fffaea'),.05)):k=pt==i;rm(im,k,p,g+o)
    im[edges(q['P'],q['m'],5)]=(18,12,30);inn=(pt==4)|(poly(LUM)&(pt<0))
    k=inn&(pt==4);im[k]=im[k]*np.array([.62,.58,.80])                      # the far wall inside the pipe is in shade
    # vocal cord
    solid(im,[(.292,5.855),(.375,5.875),(.40,5.85),(.375,5.825),(.292,5.835)],'d8c0a8 f4e6d4 ffffff',.7)
    return im,a,sk,inn
_B=None
def lidlayer(im,sw,fold=0.,push=0.,al=None):
    v=E.lid(sw,push,fold);zu=.22+(v[:,2]+13)*.0085;yu=6.02+v[:,1]*.0085;S=Scene();S.add(np.stack([(zu-CZ)*SC+w/2,h/2-(yu-CY)*SC,-v[:,0]*.0085*SC],1),E.EP.faces,np.c_[E.EV,np.ones(len(v))],1);q=S.cast(aon=12,aol=.075*SC);A=q['A'];k=q['m'];x,y=A[...,0],A[...,1];nn=vn(A[...,:3],.55,7);g=light(q['N'],q['ao'],.4*nn*(.4+sw),.42,.16,.60)
    p=E.LEA if sw<=0 else np.array([a+(c-a)*ss(sw,0,.55) for a,c in zip(E.LEA,E.CHR)]);rm(im,k,p,g+.02);ix=np.clip(((x+18)*10).astype(int),0,359);iy=np.clip((y*10).astype(int),0,359);ve=k&(y>3)&(E.VES[iy,ix]>0);im[ve]*=np.array([.86,.60,.62]);edge_(im,k,(40,4,14));im[edges(q['P'],k,4)]=(40,4,14);return k
def frame(sw=0.,fold=-.25,push=0.,pr=0.,back=0.):
    global _B
    if _B is None:_B=base()
    im,a,sk,inn=_B;im=im.copy();T=tongue(pr,back);k=solid(im,T,'3a0c1a 621828 8a2836 aa4044 c45a58 dc8478 f2b6a0',.55,.06,2.3,fr=64);dd=edt(k);top=k&(dd<4)&(Vv>6.45);rm(im,top,'a84048 d06a68 ee9a90 ffd0c4',.55+.25*n2)
    if sw>0:                     # inlet swells with it
        for pts in([(.205,6.055),(.235,6.075),(.262,6.03),(.262,5.965),(.235,5.94),(.205,5.98)],):solid(im,pts,'540410 86081a b41020 d61e28 ec3c36 f86a54' if sw>.4 else MU,.5)
    l=lidlayer(im,sw,fold,push);air=(a|inn)&~k&~l;return dict(im=im.clip(0,255).astype(np.uint8),air=air,lid=l)
if __name__=='__main__':
    import time;t=time.time();o=[frame(),frame(fold=1),frame(1,-.2),frame(1,0,1,1)];setup(400,.40,6.17);o+=[frame(),frame(1,-.2),frame(1,0,1,1)];print(time.time()-t);cv2.imwrite(OUT+'ref/s.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
