"""the small bowel cut lengthwise: villi on both sides, the blood vessel behind the right wall. 340 x 1300"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
OUT='/home/claude/px/vid/lunchdate/';w_,h_=340,1300;Y,X=np.mgrid[0:h_,0:w_].astype(float);r=np.random.default_rng(3)
wl=8+4*np.sin(Y/61)+2*np.sin(Y/23);wr=207+3*np.sin(Y/57+1);solid=(X<wl)|(X>wr);VL=[];VR=[]
for i,y in enumerate(np.arange(-10,h_+30,38)):
    y1=y+r.uniform(-4,4);L=r.uniform(44,56);b=r.uniform(-6,6);P=bez([(-10,y1),(20,y1+b*.4),(8+L-13,y1+b)],12);d,u=polyd(X,Y,P);solid|=d<13.5-1.2*u+.8*np.sin(u*15+i);VL.append(P)
    y2=y+19+r.uniform(-4,4);L=r.uniform(44,57);b=r.uniform(-6,6);P=bez([(232,y2),(190,y2+b*.4),(207-L+13,y2+b)],14);d,u=polyd(X,Y,P);solid|=d<13.5-1.2*u+.8*np.sin(u*15+i+2);VR.append(P)
S=gf(solid.astype(float),1.4)>.5;lum=~S;d,ind=edt(S,return_indices=True)
cs,_=cv2.findContours(lum.astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);arc=np.zeros((h_,w_));off=0
for q in cs:
    q=q[:,0].astype(float);a=np.r_[0,np.cumsum(np.hypot(*np.diff(np.stack([gf(q[:,0],2,mode='wrap'),gf(q[:,1],2,mode='wrap')],1),axis=0).T))]
    for (x,y),v in zip(q.astype(int),a):arc[y,x]=v+off
    off+=a[-1]+50
_,i2=edt(~(arc>0),return_indices=True);A=arc[i2[0],i2[1]];A=A[ind[0],ind[1]]
TH=9.;cw=6.4;k=np.floor(A/cw).astype(int);f=A/cw-k;rr=np.random.default_rng(7);nn=k.max()+2;gob=rr.random(nn)<.11;ton=rr.uniform(-.08,.08,nn);gy,gx=np.gradient(gf(d,1.));lt=-(gx*.6+gy*.7);n1=noise(h_,w_,1.2,6);n8=noise(h_,w_,9,5)
im,_,_=cells(h_,w_,9,7,hx('4a1026 701c38 9c3450 c4566a e07e84 f6aca2'),(56,8,30),seed=3,jit=.46,nuc=(2.2,2.,hx('30104a 541e70 8a50a8'),.55),tone=.09*n8)
for P in VL+VR:                                   # capillary loop in each villus
    dd,u=polyd(X,Y,P);g=(np.abs(dd-3.6)<1.5)&(d>TH-.5);im[g]=ramp(np.clip(.55+.10*n1,0,.99),hx('8a1420 c82a34 f05a50 ff9a80'),.7)[g];g=(dd<1.3)&(d>TH);im[g]=(250,220,150)
im[S&(d>TH)]=np.clip(im[S&(d>TH)],0,255)
ep=S&(d<=TH);v=.62+ton[k]+.30*lt-.040*d-.50*np.clip(np.abs(f-.5)*2-.55,0,1)**1.4+.05*n1;im[ep]=ramp(np.clip(v,0,.99),hx('7a1c4a b03c62 d86478 f08e88 fcb698 ffdab6 fff4de'),.6)[ep];im[ep&(f<.17)]=(140,34,70);g=ep&gob[k]&(((f-.55)/.36)**2+((d-3.8)/3.)**2<1);im[g]=(214,246,240);u=((f-.55)/.32)**2+((d-6.6)/1.7)**2;im[ep&(u<1)]=(86,28,120)
b=S&(d<1.8);im[b]=np.where((np.floor(A/1.4).astype(int)%2==0)[...,None],np.array([255,244,220]),np.array([246,184,170]))[b];im[S&(d<1.02)]=(60,12,44);im[S&(d>TH)&(d<TH+1.3)]=(80,10,44)
x=X+2.5*np.sin(Y/71)+1.2*np.sin(Y/17)                      # vessel 226..278
m=(x>217)&(x<=226);uu=(Y/44.)%1;im[m]=ramp(np.clip(.60-.45*np.abs(uu-.5)-.03*np.abs(x-221)+.05*n1,0,.99),hx('7a1028 a82440 d04a58 ee7e74 fcbca4'),.7)[m];im[m&((uu<.03)|(uu>.97))]=(60,6,24);im[m&((((uu-.5)*44/8)**2+((x-221)/2.6)**2)<1)]=(110,24,96)
ves=(x>226)&(x<=278);q=(x-252)/26;im[ves]=ramp(np.clip(.44-.26*np.abs(q)**2.4+.06*n8+.04*n1,0,.99),hx('2a0410 4a0816 700e1e 961a28 b82c34'),.9)[ves]
m=(x>278)&(x<=287);uu=(Y/44.+.4)%1;im[m]=ramp(np.clip(.60-.45*np.abs(uu-.5)-.03*np.abs(x-282)+.05*n1,0,.99),hx('7a1028 a82440 d04a58 ee7e74 fcbca4'),.7)[m];im[m&((((uu-.5)*44/8)**2+((x-282)/2.6)**2)<1)]=(110,24,96)
for z in(217,226,278,287):im[np.abs(x-z)<.7]=(50,4,22)
m=x>287;im[m]=ramp(np.clip(.44+.30*np.sin(x*.8+1.4*np.sin(Y/30)+.6*n1)+.05*n8,0,.99),hx('3a0c1c 641c2e 943a40 c05c54 e0887a f6b8a0'),.75)[m]
# lumen: warm teal chyme with soft rows of villi behind
vb=.36+.08*n8+.03*n1-.20*np.clip(1-edt(lum)/12,0,1)
for j,(x0,pp,am) in enumerate(((104,44,.10),)):
    s=np.abs(np.sin((Y+j*17)*math.pi/pp));e=np.abs(X-x0-6*np.sin(Y/90));vb+=-am*(e>30+9*s)+.05*((e>28+9*s)&(e<=30+9*s))
bk=ramp(np.clip(vb,0,.99),hx('04222e 08323e 0e4650 165c62 227472 34908a'),.9)
im[lum]=bk[lum]
pickle.dump(dict(im=im,lum=lum,VR=np.array(VR),VL=np.array(VL)),open(OUT+'a/gut.pkl','wb'));cv2.imwrite(OUT+'t/gut.png',np.concatenate([im[0:500],im[500:1000]],1)[...,::-1])
