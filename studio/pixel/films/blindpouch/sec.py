"""side cut-away of a newborn's throat, windpipe (front = left) and food pipe (behind), painted at any scale. units = pixels of the wide side picture"""
from kit import *
from scipy.interpolate import CubicSpline
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
OUT='/home/claude/px/vid/blindpouch/a/'
TR=[(131,197),(133,207),(136,222),(140,245),(145,270),(150,298),(153,318)]
EU=[(140,180),(144,196),(152,212),(159,232),(165,250),(167,259)]
EN=[(140,180),(144,196),(152,212),(159,236),(166,262),(172,296),(178,334),(174,372),(163,392)]
EL=[(150,297),(160,300),(170,309),(177,327),(179,350),(174,374),(163,392)]
PH=[(128,150),(135,158),(139,172),(141,186),(143,200)]
MO=[(60,167),(80,163),(100,162),(118,166),(132,176),(139,186)]
CUT=[(70,160),(78,148),(100,141),(135,136),(168,143),(192,170),(212,208),(226,270),(226,350),(212,420),(160,448),(112,436),(92,390),(86,320),(87,262),(94,226),(90,210),(80,200),(73,188),(70,174)]
def spl(p,n=100):p=np.array(p,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];return CubicSpline(s/s[-1],p)(np.linspace(0,1,n))
def tb(U,V,p,r,n=100):
    P=spl(p,n);R=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
    b=np.full(U.shape,1e9);k=np.zeros(U.shape,int)
    for i in range(n):d=np.hypot(U-P[i,0],V-P[i,1])-R[i];q=d<b;b[q]=d[q];k[q]=i
    lat=((U-P[k,0])*T[k,1]-(V-P[k,1])*T[k,0])/R[k];return b,k/(n-1),lat      # lat <0 front (left), >0 back
try:HEART=pickle.load(open(OUT+'ht.pkl','rb'))
except Exception:HEART=None
rp=lambda v,p,d=.85:ramp(np.clip(v,0,.99),hx(p),d)
TIS='160a22 2a1236 42204a 5c3058 784464 945c70 b27a80'
MUS='2c0612 520e20 7e1e30 a83844 cc5c5c e88a7c fab8a0';MUC='4a0a20 7a1a36 ac3450 d45a6c ee8890 fbb6b0 ffe0d4'
CAR='2c4468 4a6c94 7a9cbc a8c6da d2e6ee f4fcff';BON='5a4030 8c6a4c b89670 dabe96 f2e0bc fffae6'
def paint(s=1.,x0=0.,y0=0.,kind='ea',whole=True):
    U=X_/s+x0;V=Y_/s+y0;N=lambda a,sd:noise(H,W,a,sd);im=np.zeros((H,W,3),np.uint8);L=1.25/s
    n1,n2,n3=N(1.5,3),N(4,5),N(16,7)
    fl=.34+.05*n2+.05*n3+.13*np.sin((V*.55+U*.16)*1.0*min(s,1.6)+n3*1.6)*.5+.03*n1;im[:]=rp(fl,TIS)
    def body(k,v,pal,ln=(20,4,14)):
        im[k]=rp(v,pal)[k];e=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[e&~k]=ln
    ball=lambda cx,cy,rx,ry,p=2.:(lambda q:(q<1,.62-.24*((U-cx)/rx+(V-cy)/ry)*.8-.16*q))((np.abs((U-cx)/rx)**p+np.abs((V-cy)/ry)**p))
    # spine: cream blocks, blue discs, cord behind
    sp=spl([(176,150),(188,186),(198,222),(205,262),(208,310),(207,360),(200,410),(190,440)],17);sd=polyd(U,V,spl([(196,146),(208,186),(217,222),(224,262),(227,310),(225,360),(217,420)],40))[0]
    if whole or s>1:k=sd<4.2;body(k,.70-.09*sd+.05*n1,'6a5a20 a08c3a d0be66 f0e4a4 fffbe0')
    for i,(cx,cy) in enumerate(sp):
        a=.30-.028*i if i<9 else .02+.03*(i-9);a=-a*.9;c_,s_=math.cos(a),math.sin(a);u=(U-cx)*c_+(V-cy)*s_;v=-(U-cx)*s_+(V-cy)*c_
        q=np.abs(u/9.5)**4+np.abs(v/6.0)**4;body(q<1,.60-.026*u-.045*v+.09*n1*.8-.10*(q>.72),BON,(40,20,16));w=v-9.1;k=(np.abs(u/8.6)**4+np.abs(w/2.0)**4)<1;body(k,.62-.03*u,CAR,(20,24,50))
    # heart, breast bone, liver under the diaphragm
    dia=np.interp(U,[70,92,112,136,160,185,205,240],[362,352,344,343,350,364,376,384])
    k,v=ball(117,312,25,31)
    if HEART is None:body(k&(V<dia-3),v+.05*n2+.04*n1-.12*(np.abs((U-117)*.8+(V-312)*.6-2+n3*2)<1.6),'2a0410 560c1c 8a1e2a b83a3a d8605a f09488 ffccbc')
    else:
        z=.30*s;A=np.float32([[z,0,(117-x0)*s-z*150],[0,z,(313-y0)*s-z*150]]);a=cv2.warpAffine(HEART['im'],A,(W,H),flags=0);m=cv2.warpAffine(HEART['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[m]=a[m]
    k,v=ball(112,262,17,24);body(k,v-.04+.06*n2+.05*np.sin((U+V)*.7),'4a2a26 7a4a3c a87058 cc987c e8c0a2 fae2cc')      # thymus
    for i in range(6):k,v=ball(92.5+.4*i-(i>3)*1.2*(i-3),246+17*i,3.6,6.6,3);body(k,v,BON,(40,20,16))
    k=(V>dia+1)&(np.abs((U-112)/46)**2.4+np.abs((V-372+.35*(U-112))/42)**2.4<1);body(k,.52-.006*(U-118)-.006*(V-386)+.05*n2+.03*n1,'240810 48121a 742424 9c3c34 c05c48 dc8868')
    dd=np.abs(V-dia);body((dd<2.6)&(U>78)&(U<232),.62-.10*(V-dia)+.08*np.sin(U*1.4),MUS)
    # stomach, opened: folds
    st=[(168,386),(176,398),(168,412),(148,418),(128,414)];sb,sk,sl=tb(U,V,st,[7,15,17,14,9]);sl_=np.clip(sl,-1,1)
    if kind=='no':eb,ek,el=tb(U,V,EN,[7.5,7,5.6,5,5,5,5,5,5]);lb=np.full(U.shape,99.);lk=lb*0;ll=lb*0
    else:eb,ek,el=tb(U,V,EU,[7.5,7,6.6,8.4,10.4,10.8]);lb,lk,ll=tb(U,V,EL,[4.6,4.3,4.4,5,5,5,5])
    tb_,tk,tl=tb(U,V,TR,[5.5,5.2,7,7.2,7.2,7.2,7.2]);b1,_,l1=tb(U,V,[(153,318),(147,330),(140,344)],[6,5,4.4]);b2,_,l2=tb(U,V,[(153,318),(158,330),(161,340)],[5.6,4.6,3.8])
    pb,pk,pl=tb(U,V,PH,[6,6.4,7,7.4,7]);mb,mk,ml=tb(U,V,MO,[1.6,2.2,2.4,2.8,4,5]);nb,_,nl=tb(U,V,[(56,151),(74,149),(100,149),(128,152)],[2.4,5,6.4,6])
    lumE=eb<0;lumL=lb<0;lumT=(tb_<0)|(b1<0)|(b2<0);lumS=sb<0;lumP=(pb<0)|(mb<0)|(nb<0);lum=lumE|lumL|lumT|lumS|lumP
    def wall(b,k,l,w,pal,fr=9.):
        q=(b>=0)&(b<w)&~lum;f=b/w;v=np.where(f<.34,.80-.3*f,.44+.17*np.sin(k*fr*14+b*3.0+n2)+.08*n1)-.12*l*(f>.2);o=(b>=w)&(b<w+L)&~lum;im[o]=(24,4,16);im[q]=rp(v,pal)[q];im[q&(np.abs(f-.36)<.10)]=(96,18,40)
    wall(sb,sk,sl,4.2,MUS,5);wall(nb,sk,nl,2.2,MUC);wall(mb,mk,ml,1.8,MUC);wall(pb,pk,pl,3.2,MUS,6);wall(eb,ek,el,3.9,MUS,9)
    if kind!='no':wall(lb,lk,ll,3.4,MUS,9)
    # windpipe wall: blue-white gristle in front, thin soft wall behind
    def air(b,l,yy,w=3.6):
        q=(b>=0)&(b<w)&~lum;im[(b>=w)&(b<w+L)&~lum]=(18,10,34);f=b/w;im[q]=rp(.62-.35*f+.06*n1-.1*l,MUC)[q];ph=((yy/6.4)%1);c=q&(l<.1)&(f>.12)&(((ph-.5)/.36)**4+((f-.56)/.46)**4<1);im[c]=rp(.80-.5*(f-.3)-.7*(ph-.5),CAR)[c];e=q&(l<.1)&~c&(cv2.dilate(c.astype(np.uint8),np.ones((3,3)))>0);im[e]=(40,40,84)
    air(b1,l1,V,2.6);air(b2,l2,V,2.6);air(tb_,tl,V)
    # lumens, seen as half pipes: lit on the right
    def hol(k,l,v,pal):im[k]=rp(v,pal)[k]
    rib=lambda l,yy:.50+.24*l+.13*np.sin(yy/6.4*2*np.pi)*(1-.4*np.abs(l))+.04*n1
    hol(b1<0,l1,rib(l1,V)-.10,'1a2450 34487c 5a78a4 88a4c2 b8ced8 e6f0f0');hol(b2<0,l2,rib(l2,V)-.06,'1a2450 34487c 5a78a4 88a4c2 b8ced8 e6f0f0');hol(tb_<0,tl,rib(tl,V)+.03,'1a2450 34487c 5a78a4 88a4c2 b8ced8 e6f0f0')
    gut='30061c 5a1030 8a2444 b84660 da7480 f2a8a4 ffd6cc';fold=lambda l,k,b:.36+.17*l+.15*np.abs(np.sin(l*4.2+np.sin(k*11)*.6+n2*.3))**.7+.04*n1-.20*np.clip(1+b/2.2,0,1)
    lumL&=~lumS;lumE&=~lumS
    hol(lumP,pl,fold(np.where(pb<0,pl,.1),pk,np.minimum(np.minimum(pb,mb),nb))+.02,gut);hol(lumS,sl,fold(sl_*1.3,sk,sb)+.06,'3a0c14 6a2020 9c3e30 c86848 e89a70 f8c8a0 ffe8d0')
    if kind!='no':hol(lumL&~(tb_<-.6),ll,fold(ll,lk,lb)+.06,gut)
    hol(lumE,el,fold(el,ek,eb)+.05,gut)
    # dark inner rims so every pipe reads
    din=edt(lum);im[lum&(din<=1)]=(44,8,34)
    # tongue, jaw bone, palate bone, epiglottis, voice cord
    k,v=ball(99,177,27,11.5,2.4);k2,v2=ball(121,190,10,16,2.2);body((k|k2)&~lum,np.where(k,v,v2)-.02+.10*np.sin(U*.9+V*.5+n2)+.03*n1,'5a1024 8a2438 b8485a d87078 f0a09c ffd0c4')
    k,v=ball(77,192,7,6.4,2.6);body(k,v,BON,(40,20,16));k=(np.abs(V-156.6-.0016*(U-95)**2)<1.7)&(U>70)&(U<114)&~lumP;body(k,.7+0*V,BON,(40,20,16))
    q,_,_=tb(U,V,[(127,203),(126.5,195),(129,187),(133,182)],[2.2,2.0,1.6,1.0]);body(q<0,.72-.2*q,'8a5a54 c08a70 e8bc92 fce4c0 fff6e0')
    q,_,_=tb(U,V,[(125,214),(130,215.5)],[2.4,1.0]);body(q<0,.7-.2*q,CAR,(20,24,50))
    A=dict(E=lumE|((pb<0)&(V>182)),T=lumT,L=lumL,S=lumS,P=lumP,lum=lum)
    return im,U,V,A
def wide(kind,side):
    im,U,V,A=paint(1.,0,0,kind);P=spl(np.r_[CUT,[CUT[0]]],240);c=np.zeros((H,W),np.uint8);cv2.fillPoly(c,[np.round(P).astype(np.int32)],1);c=c>0;o=np.zeros((H,W,3),np.uint8);m=side['m'].copy();o[m]=side['im'][m];ed=edt(~c);n=noise(H,W,2,9)
    k=(ed<7)&~c&m;o[k]=rp(.55+.25*np.sin(ed*1.1)+.1*n,'8a4a20 c8862e ecb850 fbe08c fff6cc')[k];k=(ed>=6)&(ed<8.4)&m;o[k]=(255,214,196);k=(ed>=8.4)&(ed<9.8)&m;o[k]=(60,14,30)
    o[c]=im[c];k=c&(edt(c)<=1.2);o[k]=(30,6,20)
    for a in A:A[a]&=c
    return dict(im=o,m=m|c,V=V.astype('f4'),U=U.astype('f4'),**A)
CS,CX,CY=2.15,86.,170.
if __name__=='__main__':
    side=pickle.load(open(OUT+'baby.pkl','rb'))['side'];O={}
    for k in('ea','no'):O['w'+k]=wide(k,side)
    im,U,V,A=paint(CS,CX,CY,'ea');O['c']=dict(im=im,U=U.astype('f4'),V=V.astype('f4'),**A)
    pickle.dump(O,open(OUT+'sec.pkl','wb'))
    a=[];
    for k in('wea','wno','c'):b=np.full((H,W,3),(20,60,66),np.uint8);q=O[k].get('m',np.ones((H,W),bool));b[q]=O[k]['im'][q];a.append(b)
    cv2.imwrite('/home/claude/px/vid/blindpouch/t/sec.png',cv2.resize(np.concatenate(a,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
