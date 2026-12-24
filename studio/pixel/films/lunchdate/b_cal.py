"""inside the kidney: the tip of one pyramid hanging in its cup of urine"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
OUT='/home/claude/px/vid/lunchdate/';X,Y=X_,Y_;n1=noise(H,W,1.2,6);n8=noise(H,W,9,5)
cx=150+4*np.sin(Y/60);hw=np.interp(Y[:,0],[0,60,120,170,200,218,226],[104,86,66,48,34,18,0])[:,None];pap=(np.abs(X-cx)<hw)&(Y<226)
ow=np.interp(Y[:,0],[0,64,74,100,150,200,250,300,350,420,520],[0,0,112,122,124,118,98,70,50,42,40])[:,None];ow=gf(ow,(7,0));cup=(np.abs(X-150-3*np.sin(Y/47))<ow)&(Y>66)
pap=gf(pap.astype(float),3)>.5;cup=gf((cup|pap).astype(float),3)>.5;ur=cup&~pap
d=edt(~cup);gy,gx=np.gradient(gf(d,1.5));lt=(gx*.55+gy*.75)
fat,_,_=cells(H,W,24,21,hx('6a4010 94641c bc8a30 daae4c eccc74 f8e6a6'),(60,30,12),8,jit=.4,lw=1.3);im=fat.copy()
med=(Y<92+10*np.sin(X/30))|(np.hypot(X-150,(Y+10)*1.0)<150)          # medulla / column tissue around the pyramid base
m=med&~cup;im[m]=ramp(np.clip(.46+.20*np.sin(np.arctan2(X-150,260-Y)*46+.6*n1)+.05*n8,0,.99),hx('4a1018 761c22 a43430 c85844 e48a62 f6bc90'),.75)[m]
def lay(a,b,f,p):
    m=(d>a)&(d<=b)&~cup;im[m]=ramp(np.clip(f,0,.99),hx(p),.75)[m];im[(np.abs(d-b)<.7)&~cup]=(56,10,28)
arc=np.arctan2(Y-190,X-150)*110+np.where(Y>300,Y*1.,0)
lay(22,40,.46+.26*np.sin(d*1.0+1.5*np.sin(arc/14)+.7*n1)+.2*lt,'4a0e1e 78202e a83c42 d0645a ee9a80')
lay(13,22,.60+.08*n1+.2*lt+.10*np.sin(d*1.4+arc/9),'8a3a4c b8606a dc9088 f6c4ae ffe6d0')
for a,b,w in((6.5,13,11.),(0,6.8,15.)):
    k=np.floor(arc/w+a);u=(arc/w+a-k-.5)*w;m=(d>a)&(d<=b)&~cup;im[m]=ramp(np.clip(.60+.30*lt-.03*np.abs(u)+.05*n1,0,.99),hx('8a2450 b84466 dc6e7c f4a094 fecaaa ffeccc'),.6)[m];im[m&(np.abs(u)>w/2-.7)]=(110,20,60);im[m&(np.hypot(u*.8,d-(a+b)/2)<2.)]=(96,28,120)
im[(d>0)&(d<1.5)]=(255,232,210)
# papilla: ducts running down and together to pores at the tip
dp=edt(pap);gy,gx=np.gradient(gf(np.minimum(dp,26),2.));lp_=-(gx*.6+gy*.7);u=(X-cx)/np.maximum(hw,6);v=.50+.55*lp_+.13*np.sin(u*24+.5*n1)+.04*n1-.0006*(Y-100);im[pap]=ramp(np.clip(v,0,.99),hx('4a0a24 761634 a42c48 cc4e5e e87c78 f8ac96 ffdabc'),.7)[pap]
DU=[]
for a in(-.72,-.46,-.22,.0,.22,.46,.72):
    ys=np.linspace(-6,214-34*abs(a),40);xs=150+4*np.sin(ys/60)+a*np.interp(ys,[0,60,120,170,200,218],[104,86,66,48,36,24]);P=np.stack([xs,ys],1);dd,_=polyd(X,Y,P[::3].tolist()+[P[-1].tolist()]);g=(dd<4.4)&pap;im[g]=(70,8,34);g=(dd<3.4)&pap;im[g]=(236,150,130);g=(dd<2.3)&pap;im[g]=(150,92,20);DU.append(P)
    e=((X-P[-1][0])/5.)**2+((Y-P[-1][1]-2)/3.4)**2;im[(e<1.5)&pap]=(255,206,180);im[(e<.8)&pap]=(70,20,20)
im[pap&(dp<1.6)]=(255,214,196);im[pap&(dp>=1.6)&(dp<2.6)]=(140,24,56)
pickle.dump(dict(im=im,ur=ur,d=edt(ur).astype('f4'),DU=np.array(DU)),open(OUT+'a/cal.pkl','wb'));z=im.copy();z[ur]=(220,160,40);cv2.imwrite(OUT+'t/cal.png',z[...,::-1])
