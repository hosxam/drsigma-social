"""the tall world: her back wall, the cut kidney, the long thin pipe, the bladder. painted by hand on 460 x 1000"""
import time
from kit import *
from scipy.ndimage import distance_transform_edt as edt
HERE='/home/claude/px/vid/dammedkidney/'
WW,HH=460,1000
Yw,Xw=np.mgrid[0:HH,0:WW].astype(float);BB=np.tile(B8,(HH//8+1,WW//8+1))[:HH,:WW]
def cache(f,fn):
    p=HERE+'a/'+f
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
def pal(v,p,m,im,d=.8):
    p=hx(p) if isinstance(p,str) else p;im[m]=p[np.clip(np.floor(np.clip(v[m],0,.99)*len(p)+BB[m]*d),0,len(p)-1).astype(int)]
def nz(s,k,ax=1.):return noise(HH,WW,s,k,ax)
def rs(P,step=3.):
    P=np.array(P,float);from scipy.interpolate import CubicSpline
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];f=CubicSpline(u,P);q=np.linspace(0,u[-1],500);Q=f(q);u2=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];n=max(3,int(u2[-1]/step));s=np.linspace(0,u2[-1],n);return np.stack([np.interp(s,u2,Q[:,i]) for i in(0,1)],1)
KCEN=np.array([235.,245.]);SIN=np.array([286.,255.]);PV=np.array([314.,264.]);STONE=np.array([349.,470.]);BL=np.array([262.,905.])
URE=rs([(314,264),(334,292),(345,332),(351,390),(345,440),(349,470),(357,520),(356,580),(346,650),(330,720),(326,780),(322,826),(312,858)],2.5)
iST=int(np.argmin(np.hypot(*(URE-STONE).T)));LU=2.5
AN=np.radians([98,130,158,184,210,236,264])
TIPS=np.stack([SIN[0]+66*np.cos(AN),SIN[1]-96*np.sin(AN)],1);MAJ=np.array([(276,206),(276,206),(264,232),(262,256),(264,280),(276,306),(276,306)],float)
def crv(a,b,c,n=14):return np.array(bez([a,b,c],n))
def ksd(k):
    g=1+.10*k;x=(Xw-318)/g+318;y=(Yw-250)/(1+.07*k)+250;t=np.arctan2(-(y-245),x-235);u=np.hypot((x-235)/106,(y-245)/166);r=1+.03*np.cos(3*t+.4)-.0;n=np.exp(-(((x-344)/44)**2+((y-257)/50)**2));m=(u<r)&(n<.42);m=cv2.GaussianBlur(m.astype(np.float32),(0,0),5)>.5
    return m
def smin(a,b,q):return -q*np.log(np.exp(-np.clip(a/q,-50,50))+np.exp(-np.clip(b/q,-50,50)))
def lumen(k,open_=False):
    """signed distance of the cut tree and distance along the stream"""
    sd=np.full((HH,WW),99.);S=np.zeros((HH,WW));bd=np.full((HH,WW),99.);sl=np.s_[40:480,120:420];X,Y=Xw[sl],Yw[sl];q=np.full(X.shape,99.);s_=np.zeros(X.shape);b_=np.full(X.shape,99.)
    for i in range(7):
        d_=TIPS[i]-MAJ[i];d_/=np.linalg.norm(d_);tp=TIPS[i]+d_*(1+5*k);P=np.r_[crv(tp,(tp+MAJ[i])/2,MAJ[i],8),crv(MAJ[i],(MAJ[i]+PV)/2+np.array([0,(PV[1]-MAJ[i][1])*-.12]),PV,8)[1:]];d,T=polyd(X,Y,[tuple(p) for p in P]);L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()
        r=np.interp(T,[0,.10,.30,.6,1],[4.5+11*k,3.8+9*k,3.2+7*k,4.6+9*k,7+13*k]);cup=np.hypot(X-tp[0],Y-tp[1])-(4.5+12.5*k)
        # papilla dents the cup
        c2=tp+d_*(7+9*k);e=np.minimum(smin(d-r,cup,3+2*k),99);e=np.maximum(e,-(np.hypot(X-c2[0],Y-c2[1])-(6.5+4*k*(1-k))));q=smin(q,e,2.5+4*k);v=d<b_;b_[v]=d[v];s_[v]=(-(1-T)*L)[v]
    q=smin(q,np.hypot((X-PV[0]+5*k)/1.,(Y-PV[1])/1.35)-(10+20*k),4+4*k);sd[sl]=q;S[sl]=s_
    d,T=polyd(Xw,Yw,[tuple(p) for p in URE[::2]]);i=T*(len(URE)-1);ab=i<iST
    if open_:r=5.6+0*i
    else:r=np.where(i<iST+2,np.interp(i,[0,20,iST-14,iST-3,iST+2],[7+12*k,5.6+9*k,5.8+9*k,9.5+4*k,9.]),np.interp(i,[iST+2,iST+9,len(URE)],[8.,2.0,2.0]))
    u=d-r;nr=(i>1);sd2=smin(sd,u,3.);v=(u<sd)|(Yw>300);S=np.where(v&nr,i*LU,S);return sd2,S,i
def bgw():
    im=np.zeros((HH,WW,3),np.uint8);n1,n2,n3=nz(1.2,1),nz(9,2),nz(30,3);al=np.ones((HH,WW),bool)
    # deep soft space with dim fat lobules
    cim,ci,gap=cells(HH,WW,26,22,hx('0c1026 121836 1a2348 242f5a 303e6e'),(7,8,20),5,jit=.45,lw=1.4);im[:]=cim;dk=np.clip(.62+.10*n3+.0*Xw,0,1);im[:]=(im*dk[...,None]).astype(np.uint8)
    # spine on the right, dim blue bone
    for j,y0 in enumerate(range(-30,1000,128)):
        cx=446+4*np.sin(y0/200);h=(np.abs(Yw-y0-46)/45.)**4+(np.abs(Xw-cx)/(50-8*np.cos((Yw-y0-46)/45*1.5)))**4;m=h<1;v=.30+.34*(1-h)+.0035*(cx-Xw)*-1*-1+.10*n1*.6+.04*n2-.004*(Xw-400);im[h<1.22]=(6,7,18);pal(v,'161c3e 222c58 324074 465892 6274ae 8698c8 b0bede',m,im)
        d=(np.abs(Yw-y0-110)/15.)**4+(np.abs(Xw-cx)/45)**4;m=d<1;im[d<1.3]=(6,7,18);pal(.4+.3*np.sin((Yw-y0)*1.1+np.sin(Xw/9))*.5+.1*n1,'0e2a3e 164056 225a70 38788a 5a9aa6',m,im)
    # psoas: long muscle under the pipe
    L=np.interp(Yw[:,0],[0,120,300,600,1000],[430,404,372,318,250])[:,None];R_=np.interp(Yw[:,0],[0,200,600,1000],[452,432,410,392])[:,None];m=(Xw>L)&(Xw<R_);u=(Xw-L)/(R_-L);im[(Xw>L-2)&(Xw<R_+2)]=(8,5,18)
    v=.30+.34*np.sin(np.clip(u,0,1)*3.14)**.7-.10*u+.16*np.sin(u*46+2.2*np.sin(Yw/60.+u*4)+n1*.7)+.05*n1;pal(v,'1c0a24 301236 481c4a 64285c 80386e 9c4e80',m,im)
    # back wall on the left: air, skin, fat, muscle (cut edge)
    w=Xw+3*np.sin(Yw/70.)+1.2*np.sin(Yw/19.);m=w<20;pal(.3+.12*n3+.0006*Yw,'050a14 08121e 0c1c2c 12283c',m,im)
    m=(w>=20)&(w<24);pal(.72-.03*(w-20)+.05*n1,'5e2220 86392c aa553c c87350 e8a880 fbd4b0',m,im);m=(w>=24)&(w<33);pal(.55-.03*(w-24)+.08*n1+.10*np.sin(Yw/3.3+w),'6a2830 8c4040 ae6054 cc8470 e4a88e f6ccb0',m,im)
    fim,_,g=cells(HH,WW,13,15,hx('6a4010 94641c bc8a30 daae4c eccc74 f8e6a6'),(60,30,12),8,jit=.4,lw=1.1);m=(w>=33)&(w<66);im[m]=fim[m]
    m=(w>=66)&(w<108);v=.44+.22*np.sin(w*1.25+2*np.sin(Yw/40.)+n1*.8)+.10*np.sin(Yw/2.6+w*.4)+.06*n2-.010*(np.abs((w-66)%21-10.5)-3);pal(v,'2c0614 4c0c1e 72182a 9a2c38 bc4848 d86c60 ee9880',m,im)
    for a in(20,33,66,87,108):im[np.abs(w-a)<.8]=(26,8,18)
    m=(w>=108)&(w<112);pal(.5+.2*n1,'8c5a64 b88890 dcb4b4 f4dcd4',m,im)
    # soft light pool behind the kidney
    g=np.exp(-(((Xw-235)/170)**2+((Yw-240)/210)**2));m=w>112;im[m]=np.clip(im[m]*(.85+.5*g[m][:,None]),0,255).astype(np.uint8);return im
def bladder(im,fill):
    """thick muscular bag cut open at the bottom of the world"""
    th=np.arctan2(Yw-BL[1],Xw-BL[0]);u=np.hypot((Xw-BL[0])/112,(Yw-BL[1])/82);n1=nz(1.2,4);im[u<1.02]=(24,6,16);m=(u<1)&(u>=.80);v=.46+.22*np.sin(u*150+2*np.sin(th*9))*.7+.10*np.sin(th*70+u*20)-.16*((Xw-BL[0])/112+(Yw-BL[1])/82)+.06*n1;pal(v,'3a0a1c 5c142a 822640 a83e56 c8606e e28a8a f6b8ac',m,im)
    m=(u<.80)&(u>=.745);pal(.66-.2*((Xw-BL[0])/112)+.10*np.sin(th*60)+.05*n1,'8a3a58 b0607a d48c9c f0b8bc fde0da',m,im);im[np.abs(u-.80)<.009]=(48,8,26);m=u<.745;pal(.26+.14*np.sin(Xw/7+3*np.sin(Yw/17))+.05*n1,'2a0a20 40122e 5a1e40 783052',m,im);im[np.abs(u-.745)<.008]=(255,222,214);return u<.735
CTXp='300822 4c0e30 6e1a40 922c50 b44660 d0666e e68c80 f6b69c'
def state(k,open_=False):
    im=BGW.copy();n1,n2,n3=nz(1.2,11),nz(5,12),nz(2.4,13);m=ksd(k);D=edt(m);lt=cv2.GaussianBlur(np.clip(D,0,26).astype(np.float32),(0,0),3);gy,gx=np.gradient(lt);L=(gx*.6+gy*.75)
    # vessels to the gate, behind the pelvis
    for P,p,r in((rs([(470,214),(400,222),(350,232),(306,226)]),'2a0610 540c18 8a1a24 c0343a e66058 ffa890',7),(rs([(470,250),(410,250),(356,246),(300,252)]),'0a0e34 14205a 243a86 3e5eb0 6688cc a0bce8',9)):
        d,_=polyd(Xw,Yw,[tuple(q) for q in P[::4]]);im[d<r+1.6]=(10,5,16);g=np.gradient(cv2.GaussianBlur(np.clip(r-d,0,r).astype(np.float32),(0,0),1.2));pal(.45+.42*(g[0]*.8+g[1]*.4)+.04*n1,p,d<r,im)
    im[cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0]=(16,4,14)
    # capsule rim, cortex with rays and little filters
    v=.50+.26*L+.05*n1+.04*n2-.0012*(Xw-160)-.0007*(Yw-120);pal(v,CTXp,m,im);ang=np.arctan2(Yw-250,Xw-292);ry=m&(np.sin(ang*150+n2)>.55)&(D>7);im[ry]=(im[ry]*.82).astype(np.uint8);gl=m&(n3>1.55)&(D>5);im[gl]=(96,10,44);gl=np.roll(gl,(-1,-1),(0,1))&m&(n3>1.9);im[gl]=(255,150,140);il=m&(np.sin(ang*52+.7*n2)>.985)&(D>4);im[il]=(214,40,58)
    # pyramids
    who=np.full((HH,WW),-1);best=np.full((HH,WW),9.);cth=30-8*k;g_=1+.10*k
    for i,a in enumerate(AN):
        ap=TIPS[i]+np.array([np.cos(a),-np.sin(a)])*(4+3*k);d=ap-MAJ[i];d=np.array([np.cos(a)*1.05,-np.sin(a)]);d/=np.linalg.norm(d);al=(Xw-ap[0])*d[0]+(Yw-ap[1])*d[1];la=-(Xw-ap[0])*d[1]+(Yw-ap[1])*d[0];hw=6+np.clip(al,0,99)*(.40 if i in(0,6) else .34);q=np.abs(la)/hw;z=m&(D>cth+7*q**2.4+1.2*n1*0)&(al>-3)&(q<1)&(q<best);best[z]=q[z];who[z]=i
        st=np.sin(la/hw*20+n1*.5);v=np.where(who==i,.44+.17*st+.16*L-.004*np.clip(al,0,60)+.04*n1-.12*(q>.86),0);pal(v,'1e0626 360a38 541450 742466 98407a bc668e dc94a6',who==i,im)
    ed=(who>=0)&(edt(who>=0)<1.8);
    for i in range(7):
        z=who==i;e=z&(edt(z)<=1.2);im[e]=(30,4,30)
    ac=m&(who<0)&(edt(who<0)<2.6)&(D>cth-8);im[ac&(np.sin(ang*40)>-.3)]=(226,52,58);im[ac&(np.sin(ang*40)<-.6)]=(86,92,196)
    # sinus fat
    s_=((Xw-300)/(46+12*k))**2+((Yw-256)/(96+8*k))**2;si=m&(s_<1)&(who<0);fim=FATW;im[si]=fim[si];im[si&(edt(si)<1.6)]=(70,24,26)
    im[m&(D<2.2)]=(255,196,176);im[m&(D>=2.2)&(D<3.4)]=(120,24,56)
    inn=bladder(im,0)
    sd,S,i=lumen(k,open_);wall=4.6-1.0*k
    im[sd<wall+1.6]=(22,4,18);w=(sd<wall);g=np.gradient(cv2.GaussianBlur(np.clip(wall-sd,0,wall).astype(np.float32),(0,0),1.0));v=.52+.40*(g[1]*.6+g[0]*.75)+.05*n1+.10*np.sin(S/2.4)*(Yw>300)-.12*(sd>wall-1.5);pal(v,'4a1030 78203e a83e54 d06a6e ec9c90 fccab6 fff0e2',w,im);lu=(sd<0);pal(.24+.14*np.sin(S/5+Xw/5)+.05*n1,'1e0618 320c26 4a1636 66244a',lu,im);im[(sd<1)&(sd>-.4)]=(255,224,206)
    liq=lu&((i<iST+1)|open_|(Yw<300));dp=np.clip(-sd/(6+13*k),0,1);g=np.gradient(cv2.GaussianBlur(np.clip(-sd,0,8+11*k).astype(np.float32),(0,0),1.4+1.2*k));v0=.30+.34*dp+.34*(g[1]*.62+g[0]*.78);v0+=.03*n2
    liq2=inn&(Yw>(872 if open_ else 884));u=np.clip((Yw-870)/80,0,1);v0=np.where(liq2,.62-.25*u+.03*n2,v0);S=np.where(liq2,Xw*.7+Yw*1.6,S);j=np.flatnonzero((liq|liq2).ravel());f=(liq2.ravel()[j]).astype(np.int8)
    return dict(im=im,j=j.astype(np.int32),v=v0.ravel()[j].astype(np.float32),S=S.ravel()[j].astype(np.float32),b=f,dp=dp.ravel()[j].astype(np.float32),sd=sd.astype(np.float16) if k in(0,1.) else None)
def _bake():
    global BGW,FATW
    BGW=bgw();FATW=cells(HH,WW,11,10,hx('5a3414 845424 ac7838 cc9c54 e2be7a f4dea6'),(64,30,20),9,jit=.42,lw=1.0)[0];o=[state(0,True)]
    for i in range(9):o.append(state(i/8))
    return o
if __name__=='__main__':
    t0=time.time() if 'time' in globals() else 0
    if len(sys.argv)>1:os.path.exists(HERE+'a/world.pkl') and os.remove(HERE+'a/world.pkl')
    o=cache('world.pkl',_bake);R=[]
    YL=hx('5a2c06 8c5208 bc7c10 e0a424 f4c848 fee486 fffad4')
    for q in(o[0],o[1],o[9]):a=q['im'].copy().reshape(-1,3);a[q['j']]=YL[np.clip((q['v']*7+BB.ravel()[q['j']]*.8).astype(int),0,6)];R.append(a.reshape(HH,WW,3))
    cv2.imwrite(HERE+'t/w.png',np.concatenate(R,1)[...,::-1])
