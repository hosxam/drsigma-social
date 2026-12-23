"""her bedroom before dawn: plum walls, a wide window over the city, a flip clock, the woman (always clothed, scarf on)"""
from room import *
import geo,sys
A_='/home/claude/px/vid/emptyfactory/a/'
PL_=dict(plum=hx('100818 1c0f28 2a183a 3a2350 4c3166 60427e 785a96 9478ac b29ac4 d0c0dc ece4f2'),honey=hx('2e1604 4e2a08 744410 9a6218 bc8226 d8a23c ecbe5c f8d684 fdeab0 fff7da ffffff'),
 coral=hx('2a0812 480f1c 6c1a28 922a34 b4403e d05c4c e67e62 f4a080 fbc4a6 fee4d0 fff6ec'),sea=hx('04141c 08242e 0e3844 16505c 226a74 34868c 50a2a2 78bcb6 a4d6cc ceebe2 f0faf6'),
 peri=hx('0c1230 16204a 243266 364884 4c62a2 667ebc 859bd0 a6b8e0 c6d3ee e2eaf8 ffffff'),
 linen=hx('241c34 3c3050 584a6e 766890 9688ac b4a8c4 cec6d8 e2dce8 f2eef4 fcfafc ffffff'))
WZ_=-1.32;W=W_;WX0,WX1,WY0,WY1=-.62,.62,.52,1.56
def room3():
    P=[(cat(*[BX(-1.9,1.9,FL_-.05,FL_,z,z+.142) for z in np.arange(WZ_,1.9,.15)]),None,P2['plank'],'wood2','floor'),(BX(-1.9,1.9,FL_-.08,FL_-.02,WZ_,1.9),None,P2['dark'],'x','gap')]
    P.append((cat(BX(-1.9,WX0,FL_,2.7,WZ_-.06,WZ_),BX(WX1,1.9,FL_,2.7,WZ_-.06,WZ_),BX(WX0,WX1,FL_,WY0,WZ_-.06,WZ_),BX(WX0,WX1,WY1,2.7,WZ_-.06,WZ_)),None,PL_['plum'],'wall','wall'))
    P.append((cat(BX(WX0-.05,WX0,WY0-.05,WY1+.05,WZ_-.05,WZ_+.03),BX(WX1,WX1+.05,WY0-.05,WY1+.05,WZ_-.05,WZ_+.03),BX(WX0-.05,WX1+.05,WY1,WY1+.05,WZ_-.05,WZ_+.03),BX(WX0-.09,WX1+.09,WY0-.06,WY0,WZ_-.05,WZ_+.08),BX(-.014,.014,WY0,WY1,WZ_-.05,WZ_-.01),BX(-1.9,1.9,FL_,FL_+.10,WZ_,WZ_+.02)),None,PL_['linen'],'x','win'))
    P.append((BX(WX0-.02,WX1+.02,WY0-.02,WY1+.02,WZ_-.08,WZ_-.07),None,PL_['linen'],'x','tsky'))
    cur=lambda a,b:grid(lambda u,v:(lp(a,b,u)+.012*np.sin(v*7+u*20),lp(-.55,1.76,v),WZ_+.075+.028*np.sin(u*34)+.012*np.sin(u*14+v*3)),110,20);P.append((cat(cur(-1.02,-.56),cur(.56,1.02)),None,PL_['sea'],'cloth','cur'));P.append((cyl((-1.12,1.78,WZ_+.08),(1.12,1.78,WZ_+.08),.016),None,P2['brass'],'gloss','rail'))
    # night table with a flip clock and a glass
    nx,nz=.80,-.90;P.append((cat(rbox(nx-.24,nx+.24,-.14,-.10,nz-.22,nz+.22,.01,2),rbox(nx-.21,nx+.21,-.42,-.14,nz-.19,nz+.19,.008,2),*[BX(nx+a-.018,nx+a+.018,FL_,-.40,nz+b-.018,nz+b+.018) for a in(-.18,.18) for b in(-.16,.16)]),None,P2['beam'],'wood3','ntab'));P.append((ball((nx,-.28,nz+.21),.018),None,P2['brass'],'gloss','knob'))
    P.append((rbox(nx-.22,nx+.20,-.10,.10,nz-.02,nz+.13,.035,4),None,PL_['honey'],'gloss','clk'));P.append((BX(nx-.19,nx+.17,-.075,.078,nz+.125,nz+.134),None,P2['dark'],'x','cface'))
    P.append((grid(lambda u,v:(1.45*math.cos(6.2832*u)*v,FL_+.012,.5+.95*math.sin(6.2832*u)*v),90,24),None,PL_['sea'],'rug','rug'))
    return P
CPT=[(.61,.078,-.766),(.97,.078,-.766),(.97,-.075,-.766),(.61,-.075,-.766)]
def bedp():
    P=[(rbox(-W,W,MT-.17,MT,-1.04,1.04,.045,4),None,PL_['linen'],'x','matt')]
    hb=grid(lambda u,v:(lp(-W-.08,W+.08,u),lp(MT-.35,.40+.10*math.sin(math.pi*u),v),-1.10+.022*abs(math.sin(u*math.pi*5))**.5*abs(math.sin(v*math.pi*3.2))**.5),90,60);P.append((cat(hb,rbox(-W-.10,W+.10,MT-.35,.40,-1.17,-1.11,.03,3)),None,PL_['sea'],'x','head'))
    P.append((cat(rbox(-W-.03,W+.03,MT-.28,MT-.15,-1.10,1.10,.012,2),*[BX(sx*(W+.01)-.035,sx*(W+.01)+.035,FL_,MT-.1,sz*1.06-.035,sz*1.06+.035) for sx in(-1,1) for sz in(-1,1)]),None,P2['beam'],'wood3','frame'))
    def pill(u,v):x=lp(-.36,.36,u);z=lp(-1.05,-.64,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.006+.15*max(0,e)**.6-.045*np.exp(-((x/.12)**2+((z+.82)/.12)**2))+.005*np.sin(x*50+z*30),z)
    P.append((grid(pill,70,50),None,PL_['linen'],'x','pill'));return P
def quilt1(P,z0,seed=0.,br=0.,arms=False,col=None):
    """one quilt, sea green, with a turned linen hem"""
    o=quilt(P,z0,seed,br,arms);b=[q[0] for q in o if q[4]!='q_hem'];h=[q for q in o if q[4]=='q_hem'][0];return [(cat(*b),None,PL_['sea'] if col is None else col,'cloth','quilt'),(h[0],None,PL_['linen'],'cloth','hem')]
def herb(P,legs=False):
    P=dict(dict(sc=.97,sx=.88),**P);R=[pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,PL_['honey'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,PL_['peri'],'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>(.50 if legs else -9)],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,PL_['peri'],'cloth','top'))
    if legs:r=robe(P);R.append((r[0],r[1],PL_['peri'],'cloth','robe'))
    return R
LYH=dict(root=(0,.045,-.03),rroot=(-90,0,0),waist=(8,0,0),neck=(26,0,0),shL=(2,0,-12),shR=(2,0,12),elL=(-14,0,0),elR=(-14,0,0))
SITH=dict(root=(0,.0,-.10),rroot=(-74,0,0),hipL=(-14,0,-3),hipR=(-14,0,3),waist=(66,0,0),neck=(16,0,0),shL=(-10,0,-14),shR=(-92,0,-8),elL=(-22,0,0),elR=(-128,30,0))
PLS=[((-1.5,1.9,1.3),1.7,.25),((.0,1.15,-1.10),1.35,.30),((.5,1.5,1.9),2.0,.3)]     # night fill, dawn window, morning
CB=camera(-16,23,205,(.12,.26,-.35))
def layers(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('n',d['PL'][0]*1.3,(.42,.52,.92),(.30,.32,.56)),('d',d['PL'][1]*1.5,(1.25,.62,.42),(.05,.02,.03)),('m',d['PL'][2]*1.25,(.86,.74,.56),(.36,.30,.30))):
        a=pal_(d,.22+.62*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([8,5,14]);o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=(p=='tsky')|~d['m'];o['X']=d['X'].astype(np.float32) ;o['pt']=proj(cam,np.array(CPT))[:,:2];return o

# hand to the forehead: solve the right arm so the palm lies on the brow
_sk=np.asarray(RAW['h_skinc'].vertices,float);_c=_sk[(_sk[:,0]<-.33)&(_sk[:,1]<.10)]
from scipy.optimize import minimize
def reach(P,target,side='R',w0=None,across=(1,.25,0),dn=.5,seed=0):
    """target in rest head coordinates. returns pose with solved arm"""
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);mid=lp(wr,tip,.52)
    tgt=poser(P)(np.array([target,[target[0],target[1],target[2]-.1]],float),'f_skin');nrm=tgt[0]-tgt[1];nrm/=np.linalg.norm(nrm);ac=np.array(across,float);ac/=np.linalg.norm(ac)
    A=np.stack([wr,mid,tip]);x0=np.array([-95,0,s*0,-120,-30*s,0,0],float) if w0 is None else np.array(w0,float)
    def f(x):
        q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}))(A,'h_skinc');d=q[2]-q[0];d/=np.linalg.norm(d);return 900*((q[1]-tgt[0])**2).sum()+dn*(1-d@ac)+.00002*((x-x0)**2).sum()+.6*max(0,-(q[0]-tgt[0])@nrm)
    r=min((minimize(f,x0+np.random.default_rng(seed+i).normal(0,22,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=2600,maxfev=2600,adaptive=True)) for i in range(4)),key=lambda r:r.fun);x=r.x;print('reach',r.fun.round(4),x.round(0).tolist(),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})

def lowrobe(P):
    s_=np.linspace(0,1,60);pth=lambda s:np.array([0,np.interp(s,[0,.12,.5,.62,1],[.16,.03,.035,-.03,-.44]),np.interp(s,[0,.12,.5,.62,1],[-.01,.03,.40,.47,.49])]);C=gaussian_filter(np.array([pth(s) for s in s_]),(2.5,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,70,endpoint=False);R_=[]
    for i,s in enumerate(s_):
        n=np.cross(T[i],[1,0,0]);n/=np.linalg.norm(n);rx=np.interp(s,[0,.15,.5,1],[.185,.215,.215,.25]);rn=np.interp(s,[0,.15,.5,1],[.14,.125,.105,.13]);f=(.010*np.sin(th*8+s*5)+.006*np.sin(th*15-s*9))*min(1,s*3);R_.append(C[i]+np.outer((rx+f)*np.sin(th),[1,0,0])+np.outer((rn+f)*np.cos(th),n))
    m=loft(R_);v=np.asarray(m.vertices);return trimesh.Trimesh(P.get('sc',1.)*(v@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False),v

def hold(P,pt,side,dn=.25,down=(0,-1,.2)):
    """put the palm of one hand on a point of the room"""
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);A=np.stack([wr,lp(wr,tip,.5),tip]);d0=np.array(down,float);d0/=np.linalg.norm(d0);x0=np.array([-45,0,0,-60,-10*s,0,0],float)
    def f(x):q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}))(A,'h_skinc');d=q[2]-q[0];d/=np.linalg.norm(d);return 900*((q[1]-pt)**2).sum()+dn*(1-d@d0)+.00004*((x-x0)**2).sum()
    r=min((minimize(f,x0+np.random.default_rng(i).normal(0,20,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=2200,maxfev=2200,adaptive=True)) for i in range(3)),key=lambda r:r.fun);x=r.x;print('hold',side,round(r.fun,4),x.round(0).tolist(),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})
