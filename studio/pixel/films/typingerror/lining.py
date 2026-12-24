"""the lining under the microscope: crypts of columnar cells on a gold floor, a clone that piles up, tongues through the floor"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as gf
BM_=np.tile(B8+.5,(66,38))[:H,:W]
SY,BY,HC,CWD,RT=206,322,25.,10.,15.       # y of the surface floor, crypt base centre, cell height, cell width, rounding
def _poly():
    # half a crypt: x offset from the crypt axis 0..50, from base centre to the top of the pillar
    R=33.;a=np.linspace(np.pi/2,0,60);p=[(R*np.cos(q),BY+R*np.sin(q)) for q in a];p+=[(R,y) for y in np.arange(BY-1,SY+RT,-.8)];a=np.linspace(np.pi,np.pi/2*3,30);p+=[(R+RT+RT*np.cos(q),SY+RT+RT*np.sin(q)) for q in a];p+=[(x,SY) for x in np.arange(R+RT+.5,50.01,.8)];return np.array(p)
PL=_poly();_s=np.r_[0,np.cumsum(np.hypot(*np.diff(PL,axis=0).T))];UM=_s[-1]
_wx=X_+3.2*np.sin(Y_/31+X_/60)+1.6*noise(H,W,16,3);_wy=Y_+3.*np.sin(X_/37+1)+1.6*noise(H,W,16,9)
_cr=np.round((_wx-150)/100).astype(int);_xo=_wx-150-100*_cr;SD=np.where(_xo>=0,1,-1);_ax=np.abs(_xo)
_d,_i=cKDTree(PL).query(np.stack([_ax,_wy],-1).reshape(-1,2));_d=_d.reshape(H,W);U=_s[_i].reshape(H,W)
# inside the stroma?
_in=(_wy>SY)&(((_ax>33)&~((_ax<33+RT)&(_wy<SY+RT)&(np.hypot(_ax-33-RT,_wy-SY-RT)>RT)))|((_wy>BY)&(np.hypot(_ax,_wy-BY)>33)))
HH=np.where(_in,-_d,_d);_t=PL[np.clip(_i.reshape(H,W)+1,0,len(PL)-1)]-PL[np.clip(_i.reshape(H,W)-1,0,len(PL)-1)];_t/=np.linalg.norm(_t,axis=-1,keepdims=True)+1e-9
NX,NY=-_t[...,1]*-1*-1,_t[...,0]*1.        # normal pointing into the lumen
_f=np.sign(-(NX*(_ax-PL[_i.reshape(H,W)][...,0])+NY*(_wy-PL[_i.reshape(H,W)][...,1]))+1e-9)*np.where(_in,1,-1);NX=NX*_f*SD;NY=NY*_f
LT=np.clip(-.55*NX-.75*NY,-1,1)            # light from the upper left
PN=hx('2a1030 5a2850 8c4870 b86c8c d892a4 eeb6bc f9d6d2 fff0ea');NU=hx('140a34 241656 3a2a86 5a48b4 8674d6 b8a8ee')
AM=hx('3a1402 7a3404 b45c08 e08a12 f8b42c ffd45c ffec9c fffbe0');MG=hx('30041e 660c40 a0145c d62a78 f4549a ff8cbc ffc0da fff0f6');LI=hx('122a06 28540a 468414 6cb41e 9adc34 c4f45e e4fe9c faffe0')
PCELL=np.stack([PN,AM,MG,LI]);NP=8
NUM=np.stack([NU,hx('2a0a10 4a141a 701e1e 963026 bc4c34 e07a54'),hx('1c0430 380a54 581478 7c289a a44cbc d08ae0'),hx('04201c 083a34 0e564c 167866 2a9c84 64c8ac')])
MUCUS=hx('6a4a70 9a7a9c c4a8c4 e2cede f4e8f2 ffffff')
_n1,_n2,_n3=noise(H,W,2.2,5),noise(H,W,9,6),noise(H,W,30,7)
# ---- what lies under the floor (static)
def _under():
    v=.33+.05*_n2+.05*_n1+.10*np.exp(-(((X_-90)/120)**2+((Y_-300)/130)**2));w=np.sin(Y_/3.1+2.2*_n2+1.3*np.sin(X_/23))*np.sin(X_/19+_n3);v+=.07*(w>.55)-.06*(w<-.6);im=ramp(np.clip(v,0,.99),hx('061a24 0a2c38 114450 1b606a 2c8086 4ca4a2 84c8be'),.85)
    r=np.random.default_rng(4)
    for k in range(90):                              # small support cells
        x,y=r.uniform(0,W),r.uniform(214,H);
        if HH[int(y),int(x)]>-7 or 384<y<412:continue
        an=r.uniform(-.6,.6)+(1.5 if y<350 else 0);M.blob(im,x,y,5.5,2.4,hx('0a1830 18305a 2a4e84 4a7ab0 86b0d8'),(4,12,22),k,None,math.degrees(an)) if 0 else cv2.ellipse(im,(int(x),int(y)),(5,2),math.degrees(an),0,360,(8,20,40),-1);cv2.ellipse(im,(int(x),int(y)),(4,1),math.degrees(an),0,360,(70,110,170),-1)
    yb=_wy+3*np.sin(X_/26);k=(yb>388)&(yb<408);q=np.sin((yb-388)*.95+.8*np.sin(X_/11+yb/5))*.22+.5+.05*_n1;a=ramp(np.clip(q,0,.99),hx('2a0a1c 4e1630 7a2a44 a44658 c86e74 e6a094'),.8);im[k]=a[k];e=k&~(np.roll(k,2,0)&np.roll(k,-2,0));im[e]=(20,6,18)
    for x0,y0,r0,pal in((40,462,19,'20040a 5c0c18 981c26 cc3c38 ee7c66 ffc0a8'),(258,470,22,'0a0a2a 1c1c56 34388c 5a62ba 8e98de c8d0f6'),(150,486,13,'20040a 5c0c18 981c26 cc3c38 ee7c66 ffc0a8')):
        d=np.hypot((X_-x0)/1.25,Y_-y0)+1.2*_n2;p=hx(pal);k=d<r0;a=ramp(np.clip(.55+.3*((x0-X_)+(y0-Y_))/r0/1.6+.05*_n1,0,.99),p,.8);im[k]=a[k];k=d<r0-5;a=ramp(np.clip(.22-.2*((x0-X_)+(y0-Y_))/r0/1.6+.05*_n1,0,.99),p,.8);im[k]=a[k];im[np.abs(d-r0)<.9]=(10,4,14);im[np.abs(d-r0+5)<.7]=(10,4,14)
    return im
UND=_under()
LUM=ramp(np.clip(.20+.06*_n3+.05*_n2+.42*np.exp(-(((X_-110)/170)**2+((Y_-40)/120)**2)),0,.99),hx('12061e 260c34 401648 60245a 86386c b0567e d8809a'),.9)
FLO=ramp(np.clip(.62+.22*LT+.06*_n1,0,.99),hx('5a2c06 9a5c10 d8982a f8cc54 ffeb9a fffbe0'),.8)
# ---- the clone: irregular cells
_r=np.random.default_rng(11);SP=11.5
_sx,_sy=np.meshgrid(np.arange(-SP,W+SP,SP),np.arange(40,H+SP,SP*.9));_sx=_sx+(np.arange(_sx.shape[0])%2)[:,None]*SP/2
SX=(_sx+_r.uniform(-3.4,3.4,_sx.shape)).ravel();SYY=(_sy+_r.uniform(-3.2,3.2,_sy.shape)).ravel();NS=len(SX)
_D,_I=cKDTree(np.stack([SX,SYY],1)).query(np.stack([X_,Y_],-1).reshape(-1,2),k=2);D1=_D[:,0].reshape(H,W);D2=_D[:,1].reshape(H,W);ID=_I[:,0].reshape(H,W)
VX,VY=X_-SX[ID],Y_-SYY[ID];VLT=np.clip(-(VX*.6+VY*.75)/7.,-1,1);EDG=D2-D1;RJ=_r.random(NS);RK=_r.random(NS)
_nx=SX+2*(RJ-.5);NUD=np.hypot(VX-3*(RJ[ID]-.5),(VY-3*(RK[ID]-.5))*(.8+.5*RJ[ID]))-(2.5+1.1*RK[ID])
_sh=HH[np.clip(SYY.astype(int),0,H-1),np.clip(SX.astype(int),0,W-1)]
_ns=noise(H,W,17,21)[np.clip(SYY.astype(int),0,H-1),np.clip(SX.astype(int),0,W-1)]
_dy=np.where(SYY<205,(205-SYY)/112,(SYY-205)/165);TU=np.hypot((SX-150)/np.where(SYY<205,88,44),_dy)+.055*_ns;TU=np.where(_sh>-1,TU,9.)
def _tong():
    T=np.full(NS,9.);C_=np.stack([SX,SYY],1)
    for pts,w0,t0,t1 in(([(150,340),(148,372),(156,410),(146,452),(152,500)],21,0,1.),([(142,350),(112,384),(100,424),(88,462)],15,.18,1.),([(160,350),(192,380),(204,414),(218,436)],15,.25,1.),([(120,300),(104,330),(100,372)],12,.35,.8),([(180,300),(197,330),(200,372)],12,.42,.85)):
        p=np.array(pts,float);q=np.concatenate([np.linspace(p[i],p[i+1],24) for i in range(len(p)-1)]);d,i=cKDTree(q).query(C_);u=i/len(q);k=d<w0*(1.05-.35*u)+2.5*_ns;T=np.where(k,np.minimum(T,t0+(t1-t0)*u+.05*d/w0),T)
    return T
TD=np.where(_sh<=2,_tong(),9.);TD=np.where((TD>8)&(_sh<=-1)&(np.hypot(SX-150,(SYY-280)*.7)<62),.55+.4*RJ,TD)
CL2=np.hypot(SX-168,SYY-170)/75+.10*_ns;CL3=np.hypot(SX-158,SYY-196)/92+.10*_ns
def lining(t,drift=0.,mut=None,g=0.,g2=0.,g3=0.,inv=0.,shed=True,glow=0.):
    """drift = pixels the cells have moved up; mut=fn(id,side,crypt)->bool for amber columnar cells; g size of the clone 0..1; g2,g3 share of 2nd,3rd mistake; inv 0..1 through the floor"""
    im=LUM.copy()
    for i in range(26):                              # slime and dust in the lumen
        a=RJ[i];x=int((RK[i]*W+t*(4+5*a))%W);y=int(30+150*RJ[i+40]+4*math.sin(t+i));im[y,x:x+1+i%3]=(190,130,170)
    im[_in]=UND[_in]
    q=(U-drift)/CWD;cid=np.floor(q).astype(int);f=q-cid;on=(HH>0)&(HH<HC+1.2*np.sin(cid*2.4))
    r1=np.abs(np.sin(cid*12.9898+_cr*7.7+SD*3.1)*43758.5)%1;gob=(r1>.72)&(cid%2==0)
    v=.52+.16*LT*0+.17*(.5-np.abs(f-.5))*2-.10+.10*np.where(SD*(f-.5)<0,1,-1)*.7+.10*LT+.05*_n1+.10*(HH>HC-4);v=np.where((HH>HC-3.2)&(HH<HC-1.4),v+.18,v)
    st=np.zeros((H,W),int)
    if mut is not None:st=np.where(mut(cid,SD,_cr),1,0)
    lv=np.clip(np.floor(np.clip(v+(.10*glow*(st>0)),0,.999)*NP+(BM_-.5)*.8),0,NP-1).astype(int);c=PCELL[st,lv]
    mu=gob&(st==0)&(((f-.5)*CWD/3.7)**2+((HH-16.5)/6.2)**2<1);c[mu]=MUCUS[np.clip(np.floor((.55+.25*LT-.2*(f-.5)+.06*_n1)*6+BM_-.5),0,5).astype(int)][mu]
    nd=((f-.5)*CWD/3.5)**2+((HH-7.6-1.6*np.sin(cid*1.7))/4.9)**2;k=nd<1;nl=np.clip(np.floor((.42+.30*LT-.35*(f-.5)*SD-.10*nd+.08*_n1)*6+BM_-.5),0,5).astype(int);c[k]=NUM[st,nl][k];k=(nd>=1)&(nd<1.35);c[k]=(c[k]*.55).astype(np.uint8)
    k=(np.abs(f-.5)>.44);c[k]=(c[k]*.42).astype(np.uint8);im[on]=c[on];e=(HH>HC-1)&(HH<HC+1.4)&(_wy<BY+20);im[e&(~on)]=(30,8,34)
    fl=(HH<=1.2)&(HH>-2.0);fe=(HH<=2.0)&(HH>-3.2)&~fl
    im[fe]=(26,10,14);im[fl]=FLO[fl]
    if shed:                                         # old cells leave from the top of the pillars
        for j,x0 in enumerate((0,100,200,300)):
            for s in range(3):
                z=((drift/CWD+s*2.3+j*.7)/7.)%1;y=SY-HC-4-70*z;x=x0+14*math.sin(j+s*2+z*3)+(s-1)*9;r=5.4*(1-.5*z)
                if BM_[int(y)%8,int(x)%8]<1.2-z and 0<=x<W:cv2.circle(im,(int(x),int(y)),int(r)+1,(30,8,34),-1);cv2.circle(im,(int(x),int(y)),int(r),(206,140,160) if z<.6 else (140,90,124),-1);cv2.circle(im,(int(x),int(y)),max(1,int(r*.45)),(70,54,150),-1)
    if g>0 or inv>0:
        pu=np.clip((g*1.12-TU)/.07,0,1);pd=np.clip((inv*1.06-TD)/.07,0,1) if inv>0 else 0*pu;pp=np.maximum(pu,pd);kd=np.zeros(NS,int)
        kd[pp>0]=1;kd[(pp>0)&(CL2+.06<g2)&(g2>0)]=2;kd[(pp>0)&(CL3+.06<g3)&(g3>0)&(kd==2)]=3
        if inv>0:kd[(pd>0)&(kd<2)]=2;kd[(pd>0)&(RJ>.45)]=3
        p=pp[ID];w=.35*np.sin(t*2.4+RJ[ID]*6.3);k=(p>0)&(D1<2+9.5*p+w);
        if inv>0 or g>0:                            # dark bed so the pile reads as solid
            pass
        kk=kd[ID];v=.58+.24*VLT+.06*_n1+.03*np.sin(t*2+RK[ID]*6)-.03;lv=np.clip(np.floor(np.clip(v,0,.999)*NP+(BM_-.5)*.8),0,NP-1).astype(int);c=PCELL[kk,lv]
        n=NUD<0;nl=np.clip(np.floor((.40+.26*VLT+.10*_n1)*6+BM_-.5),0,5).astype(int);c[n]=NUM[kk,nl][n];n=(NUD>=0)&(NUD<1);c[n]=(c[n]*.5).astype(np.uint8)
        k&=~(fl&(inv<=0));ed=(EDG<1.5)|(D1>1+9.5*p+w);c[ed]=(c[ed]*.30).astype(np.uint8);im[k]=c[k]
        o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=(24,6,20)
        if inv>0:                                    # torn floor: gold crumbs pushed aside
            br=fl&(np.hypot(X_-150,(Y_-352)*1.2)<20+70*inv)&(np.sin(U*1.1+3)>.2)&(np.roll(k,3,0)|np.roll(k,-3,0));im[br]=FLO[br]
    return im
if __name__=='__main__':
    import time;t0=time.time();I=[lining(.5,20)];t1=time.time();print('ms',(t1-t0)*1000)
    I+=[lining(1,40,mut=lambda c,s,r:(r==0)&(s>0)&(c==3)),lining(1,60,mut=lambda c,s,r:(r==0),g=.35),lining(1,60,mut=lambda c,s,r:(r==0),g=.7,g2=.5,g3=.0),lining(1,60,mut=lambda c,s,r:(r==0),g=1,g2=.9,g3=.6),lining(1,60,mut=lambda c,s,r:(r==0),g=1,g2=.9,g3=.7,inv=1)]
    cv2.imwrite('/home/claude/px/vid/typingerror/t/lin.png',np.concatenate(I,1)[...,::-1])
