"""the two big arteries with the duct between them, front walls cut open so you see which way the blood runs"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,micro as M
from scipy.ndimage import gaussian_filter
from scipy.interpolate import CubicSpline
D_='/home/claude/px/vid/closingpipe/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
X,Y=X_,Y_;BMF=np.tile(B8+.5,(66,38))[:H,:W]
Q=lambda x,y:((x-150)*.912+164,(y-260)*.912+230)
RCS=[cv2.resize(s,(17,17),interpolation=0) for s in RB[0]]
def tone(s,k):                        # k 0 bright red .. 1 dusky violet-blue
    q=s.copy();g=q[...,:3].astype(float);d=g*np.array([.52,.50,.98])+np.array([14,4,52]);q[...,:3]=np.clip(g*(1-k)+d*k,0,255);return q
CEL={k:[tone(s,k/4) for s in RCS] for k in range(5)}
CELS={k:[cv2.resize(s,(12,12),interpolation=0) for s in CEL[k]] for k in range(5)}
CELL={k:[tone(s,k/4) for s in RB[0]] for k in range(5)}
def sm(P,n=220,s=3.):
    P=np.array([Q(*p) for p in P],float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];c=CubicSpline(t,P);u=np.linspace(0,t[-1],n);return c(u)
def rad(rs,n=220):return np.interp(np.linspace(0,1,n),np.linspace(0,1,len(rs)),np.array(rs,float)*.912)
def tube(P,r):
    """signed distance to a tube with changing radius, and the position along it"""
    d=np.full((H,W),1e9);u=np.zeros((H,W))
    for i in range(0,len(P)-1,3):
        a,b=P[i],P[min(len(P)-1,i+3)];v=b-a;L=(v**2).sum()+1e-9;t=np.clip(((X-a[0])*v[0]+(Y-a[1])*v[1])/L,0,1);e=np.hypot(X-a[0]-t*v[0],Y-a[1]-t*v[1])-(r[i]*(1-t)+r[min(len(r)-1,i+3)]*t);k=e<d;d[k]=e[k];u[k]=(i/len(P)+t[k]*3/len(P)) if True else 0
    return d,u
HD=pk('hero');_hp=HD['pid'];AOm=np.isin(_hp,(11,18,19));PAm=np.isin(_hp,(8,9,10));RVm=_hp==2
AO=sm([(34,330),(38,270),(48,205),(76,158),(118,138),(162,148),(200,178),(226,225),(238,290),(240,380),(240,470),(240,560)]);AOr=rad([27,28,29,30,30,28,27,23,20,19,19,19])
PA=sm([(44,345),(56,312),(74,278),(104,256),(142,258),(178,262),(212,268),(244,290),(268,326)]);PAr=rad([22,24,23,20,17,17,19,17,14])
RV=sm([(18,452),(24,415),(34,378),(44,345)]);RVr=rad([26,27,24,22])
DU=sm([(108,254),(122,234),(146,212),(172,192),(196,172)])
dAO,uAO=tube(AO,AOr);dPA,uPA=tube(PA,PAr);dRV,uRV=tube(RV,RVr)
dDU0,uDU=tube(DU,np.zeros(220))
VAL=np.array(Q(46,338))                  # where the way out is shut
VT_=np.array([Q(56,312)[0]-Q(34,378)[0],Q(56,312)[1]-Q(34,378)[1]]);VT_/=np.hypot(*VT_);VN=np.array([-VT_[1],VT_[0]])
def duct_r(n):
    """inner radius along the duct; n 0 wide open .. 1 shut"""
    u=uDU;b=np.exp(-((u-.42)/.30)**2);return 12.5*(1-n)*(1-.35*n*b)-1.5*n*b*1.0-(.6 if n>.97 else 0)
_n1=noise(H,W,5,31);_n2=noise(H,W,1.6,32);_n3=noise(H,W,12,3)
LR=hx('16030a 2c0812 480e18 6a1820 8e2a2c b2483e d06e56');LP=hx('0e0620 1e0e36 32184e 4a2866 663e82 8658a0 a87cba');LV_=hx('14040c 280a18 401226 5c1e36 7c3048 9c4a5c be6c74')
BGH=ramp(np.clip(.30+.10*noise(H,W,24,6)+.26*np.exp(-((X-120)**2+(Y-170)**2)/17000),0,.99),hx('08050f 140a1e 241434 38204a 503062'),.9).astype(np.uint8)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def static(n,shut,squash=0.):
    im=np.where(HD['m'][...,None],HD['im'],BGH).astype(np.uint8);r=duct_r(n);di=dDU0-r;rim=lp(10.5,10.,n);do=dDU0-np.maximum(r,0)-rim+2.*n
    # duct, outside: a muscular tube, fibres winding round it
    end=np.clip(np.minimum(uDU,1-uDU)*9,0,1);k=(do<0)&~((dAO<-3)&AOm&False);wd=np.maximum(np.maximum(r,0)+rim-2.*n,2)
    gy,gx=np.gradient(dDU0);nx=np.clip(dDU0/wd,0,1);nz=np.sqrt(np.clip(1-nx**2,0,1));sh=.16+.50*np.clip(-gx*nx*.48-gy*nx*.60*1.+nz*.64,0,1)+.30*np.clip(-gx*nx*.33-gy*nx*.41+nz*.85,0,1)**22+.05*np.sin(uDU*120+dDU0*.35*np.sign(gx))+.02*_n2
    q=ramp(np.clip(sh,0,.99),hx('2c0a1e 541630 822a44 ae465a d06c70 e8968a f6bea8 fde0ce fff6ee'),.8)
    o=(do<1.6)&(do>=0)&(uDU>.10)&(uDU<.90);sd=np.roll(np.roll(do<0,7,0),4,1)&(do>=0)&HD['m'];im[sd]=(im[sd]*.62).astype(np.uint8);im[k]=q[k];im[o]=(22,4,14)
    # inside of the vessels
    A=np.where(AOm|(do<0),dAO,99);P=np.where(PAm|RVm|(do<0),dPA,99);D=np.where((uDU>.02)&(uDU<.98),di,99)
    ins=smin(smin(A,D,5),P,.1) if False else np.minimum(np.minimum(A,P),D);ins=np.minimum(np.where(A<8,smin(A,D,7),99),np.where(P<8,smin(P,D,7),99));ins=np.minimum(ins,D)
    ok=AOm|PAm|(do<2);RVo=np.where((RVm|PAm)&(uRV<.985),dRV,99);w=(ins<3.4)&ok
    gy,gx=np.gradient(gaussian_filter(np.minimum(ins,20),1.0));e=np.clip(1+ins/11.,0,1)
    v=.40+.30*e*(gx*.55+gy*.75)-.16*e+.05*_n1+.03*_n2-.03*np.sin(ins*.9)
    aoz=np.where(PAm,False,np.where(AOm&(do>0),True,uDU*1.0+.16*(BMF-.5)>.62));a=ramp(np.clip(v+.05,0,.99),LR,.9);b=ramp(np.clip(v+.06,0,.99),LP,.9);col=np.where(aoz[...,None],a,b)
    im[w]=(20,4,12);k=w&(ins<2.4);im[k]=(255,206,186);k=w&(ins<2.4)&(ins>1.2);im[k]=(226,120,112);lum=w&(ins<0);im[lum]=col[lum]
    # right side of the heart: thick muscle, cut
    m=(dRV<9)&RVm&(uRV<.985);f=.52+.25*np.sin(dRV*1.1+2.*np.sin(uRV*16)+_n1)+.06*_n2;q=ramp(np.clip(f,0,.99),hx('4a0e18 7a1c26 a83436 cc5648 e8826a f8b49a'),.8);im[m]=q[m];k=(dRV>=9)&(dRV<10.6)&RVm&(uRV<.985);im[k]=(20,4,12)
    k=(dRV<1.4)&(dRV>=0)&RVm&(uRV<.985);im[k]=(255,196,172);rv=(dRV<0)&(RVm|PAm)&(uRV<.985);gy,gx=np.gradient(dRV);e=np.clip(1+dRV/12.,0,1);v=.38+.28*e*(gx*.55+gy*.75)-.14*e+.10*np.sin(uRV*26+3*np.sin(X/6))*.8+.05*_n1;q=ramp(np.clip(v,0,.99),LV_,.9);im[rv]=q[rv]
    g_=RVm&(dPA<0)&(uRV>=.985);im[g_]=ramp(np.clip(.34+.05*_n1+.10*np.clip(-dPA/12,0,1),0,.99),LV_,.9)[g_];k=RVm&(dPA>=0)&(dPA<2.4)&(uRV>=.985);im[k]=(255,206,186);rv=rv|g_
    # the way out: s along the road, c across it
    s=(X-VAL[0])*VT_[0]+(Y-VAL[1])*VT_[1];c=(X-VAL[0])*VN[0]+(Y-VAL[1])*VN[1];R=23.
    CU_=hx('7a4a3c a87460 cca088 e6c8b0 f6e4d2 fffaf0')
    if shut:
        s1=s-6*np.cos(np.clip(c/R,-1,1)*1.45)+2;k=(np.abs(c)<R)&(np.abs(s1)<6);o=(np.abs(c)<R+1)&(np.abs(s1)<7.6);im[o]=(24,6,12);v=.62-.07*s1*1.0-.012*c+.05*_n2+.06*np.sin(c*.8);q=ramp(np.clip(v,0,.99),CU_,.8);im[k]=q[k];block=o|((s>-2)&(s<8)&(np.abs(c)<R))
    else:
        block=np.zeros((H,W),bool)
        for g in(-1,1):
            cc=g*c;cv=R-3-10*np.sin(np.clip((s+4)/26,0,1)*2.2)**1.;k=(s>-4)&(s<22)&(np.abs(cc-cv)<2.6);o=(s>-5.4)&(s<23.4)&(np.abs(cc-cv)<4);im[o]=(24,6,12);v=.70-.02*s-.08*(cc-cv)*g;q=ramp(np.clip(v,0,.99),CU_,.8);im[k]=q[k]
    return dict(im=im,lum=lum,rv=rv&~block,duct=do<0)
_S={}
def st(n,shut):
    i=int(round(cl(n)*16));k=(i,bool(shut))
    if k not in _S:_S[k]=static(i/16,shut)
    return _S[k],i/16
_r=np.random.default_rng(12);RN=_r.random((200,5))
def at(P,u):i=cl(u)*(len(P)-1);j=int(i);k=min(len(P)-1,j+1);p=P[j]*(1-i+j)+P[k]*(i-j);a,b=P[max(0,j-2)],P[min(len(P)-1,j+3)];d=b-a;n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6);return p,n
def _join(*S):return np.concatenate(S)
AOin=AO[:];iD=int(np.argmin(np.hypot(AO[:,0]-DU[-1][0],AO[:,1]-DU[-1][1])));iP=int(np.argmin(np.hypot(PA[:,0]-DU[0][0],PA[:,1]-DU[0][1])))
def resamp(P,n=260,s=5.):
    t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,t[-1],n);q=np.stack([np.interp(u,t,P[:,i]) for i in(0,1)],1);return np.stack([gaussian_filter(q[:,i],s,mode='nearest') for i in(0,1)],1)
W_A2P=resamp(_join(AO[:iD-4],DU[::-1][8:-6],PA[iP+6:]))         # aorta -> duct -> lung artery (this boy)
W_P2A=resamp(_join(RV,PA[8:iP-4],DU[8:-6],AO[iD+4:]))            # lung artery -> duct -> aorta (womb)
W_AO=resamp(AO);W_PA=resamp(_join(RV,PA[6:]));W_BACK=resamp(_join(DU[::-1][60:-6],PA[:iP][::-1][4:-26]))
WU=lambda P:np.hypot(*np.diff(P,axis=0).T).sum()
LEN={id(P):WU(P) for P in(W_A2P,W_P2A,W_AO,W_PA,W_BACK)}
def isduct(p):return float(dDU0[int(cl(p[1],0,H-1)),int(cl(p[0],0,W-1))])
def run(im,L,t,P,n,seed,ton,v=70.,wd=13.,r=None,frac=1.,nmax=15.5,narrow=1.):
    """cells along a road. frac: how many of them are on it; narrow: duct inner radius / full"""
    Ln=LEN[id(P)];sp=t*v/Ln
    for i in range(n):
        a,b,c,d,e=RN[(i+seed)%200]
        if d>frac:continue
        u=(i/n+.02*a+sp)%1;p,nn=at(P,u);w=(b*2-1)*wd;q=isduct(p)
        if q<14 and np.hypot(p[0]-DU[110][0],p[1]-DU[110][1])<44:w*=min(1,max(0,(12.5*narrow-8)/wd)) if wd>0 else 1
        x,y=p+nn*w;x+=1.2*math.sin(t*3+c*6);y+=1.2*math.cos(t*2.6+c*6);iy,ix=int(cl(y,0,H-1)),int(cl(x,0,W-1))
        s=CEL if 12.5*narrow>8 or q>=16 else CELS;f=s[int(round(cl(ton if not callable(ton) else ton(i,u))*4))][int(c*8+t*3)%8];spr_in(im,f,x,y,L)
def spr_in(im,s,x,y,mask):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);c,d=min(w,W-x0),min(h,H-y0)
    if c<=a or d<=b:return
    q=s[b:d,a:c];sl=(slice(y0+b,y0+d),slice(x0+a,x0+c));k=(q[...,3]>0)&mask[sl];im[sl][k]=q[...,:3][k]
def hero(t,mode,n=0.,mix=.35,beads=None,spd=1.):
    """mode womb: heart -> lung artery -> duct -> aorta; born: normal baby after birth; boy: blocked, aorta -> duct -> lungs. n duct narrowing"""
    S_,nn=st(n,mode=='boy');im=S_['im'].copy();L=S_['lum'];RVL=S_['rv'];nr=max(0,1-nn)*(1-.35*nn);al=L|RVL
    if mode=='womb':
        run(im,al,t,W_AO,20,0,.35,62,17);run(im,al,t,W_PA,13,60,.8,60,12,frac=.4);run(im,al,t,W_P2A,34,90,.8,74,9,narrow=1)
    elif mode=='born':
        run(im,al,t,W_AO,34,0,0.,66,17);run(im,al,t,W_PA,34,60,.95,70,12)
    else:
        run(im,al,t,W_AO,30,0,lambda i,u:cl(mix+.25*(RN[i][4]-.5)),62*spd,17)
        for i in range(17):              # blood that cannot get out: crowds under the closed door
            a,b,c,d,e=RN[(i+40)%200];u=(.55+.45*(i/17))*.93;p,q=at(RV,u);bm=abs(math.sin(t*4.2+i*.2));x,y=p+q*(b*2-1)*15;x+=2.2*math.sin(t*2+c*6);y+=-3*bm*u+2*math.cos(t*2.3+c*6);spr_in(im,CEL[4][int(c*8+t*2)%8],x,y,RVL)
        fl=cl((nr-.10)/.8)
        if fl>0:
            run(im,al,t,W_A2P,36,90,lambda i,u:cl(mix+.25*(RN[i][4]-.5)),70*spd,9,frac=.12+.88*fl,narrow=nr)
        for i in range(8):               # the blind end fills from the duct, slowly
            a,b,c,d,e=RN[(i+70)%200]
            if d>.25+.75*fl:continue
            p,q=at(PA,.05+.24*a);x,y=p+q*(b*2-1)*12;spr_in(im,CEL[int(round(cl(mix)*4))][int(c*8+t)%8],x+4*math.sin(t*.9+c*6),y+4*math.cos(t*.8+c*6),L)
    if beads:beads(im)
    return im
def ptr(name):return dict(duct=DU[110],pa=PA[62],ao=AO[88],door=VAL,lpa=PA[170],dend=DU[205])[name]
if __name__=='__main__':
    import time;o=[hero(0,'womb'),hero(1.,'born',.0),hero(1,'born',1.),hero(1,'boy',0),hero(1,'boy',.55),hero(1,'boy',1.)];t0=time.time();hero(1.2,'boy',0);print(time.time()-t0)
    cv2.imwrite(D_+'w/he.png',cv2.resize(np.concatenate([np.concatenate(o[:3],1),np.concatenate(o[3:],1)],0)[...,::-1],None,fx=2,fy=2,interpolation=0))
