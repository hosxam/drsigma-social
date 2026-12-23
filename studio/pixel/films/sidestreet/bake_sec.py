"""lengthwise cut of the lowest food pipe, seen from the front: tunnel in the middle, big vein under the thin lining of the right-hand wall, a smaller one left, more under the back wall. World 300x520, stomach below"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
D_='/home/claude/px/vid/sidestreet/'
X,Y=X_,Y_;y1=np.arange(H).astype(float);bb=np.tile(B8+.5,(66,38))[:H,:W]
MUC=hx('4a1024 7a2238 a63e50 c8606a e0868a f0aca8 fccfc6 ffeae2');SUB=hx('4a1c2c 74384a 9c5a68 be8088 daa6a6 eecac2 fbe6da');CIR=hx('26060e 460c16 6c1620 92262c b43e3a d05e4e e88a70 f8b89a');LON=hx('2a0810 4c101a 741c24 9c3032 bc4c42 d8705a eea084');CON=hx('3a1c30 5a3048 7c4a60 a06a7a c49098 e2bcb8')
BLU_=hx('0a0626 160c42 241662 382486 5038a8 7058c8 9a86e4 cabcf8');BACK=hx('220814 401024 641c36 8a2e48 ae4a5c cc6e76 e49a98 f6c8c0')
n1=noise(H,W,1.1,2);n2=noise(H,W,4,5);n3=noise(H,W,11,6)
def tx(sx,sy,p,l,seed,**k):a,_,_=cells(H,260,sy,sx,p,l,seed,**k);return a
mu,_,_=cells(H,260,4.6,6.5,MUC,(120,34,54),3,nuc=(1.5,2.1,[(96,24,66),(130,46,96),(170,84,130)],.7));ci=tx(10,9,CIR,(28,4,12),5,jit=.35);lo=tx(46,6,LON,(36,6,14),7,warp=4*noise(H,260,9,4));fa=tx(15,14,CON,(50,20,40),11)
XC=150+4*np.sin(y1*.012);YB=236.   # the vein that will burst: height YB on the right
def sec(s,sq=0.,slim=0.):
    """s 0..1 swelling of the veins ; slim: veins emptied"""
    half=46-6*s+2*np.sin(y1*.03);G=[]
    prof=lambda c,w:np.exp(-np.abs((y1-c)/w)**2.4)
    wR=5+s*(11*prof(120,46)+41*prof(YB,46)+16*prof(352,48)+6)+1.2*np.sin(y1*.11);wL=4+s*(17*prof(168,44)+15*prof(306,50)+4)+1.*np.sin(y1*.13+1)
    out={}
    im=np.zeros((H,W,3),np.uint8)
    for sd,w in((-1,wL),(1,wR)):
        w=gf(w,3);m=np.clip(8.5-6.0*s*np.clip(w/34,0,1),2.6,9);push=(w-4.5)*.80;edge=XC+sd*(half-push);out[sd]=(edge,m,w)
        d=(X-edge[:,None])*sd;k=d>=0;M_=m[:,None];w_=w[:,None];yi=(Y.astype(int)+(sd>0)*133)%H
        sh=.0
        # tissue behind the vein
        u=d-M_-w_;T=lambda t,q:t[yi,np.clip(q,0,259).astype(int)]
        a=ramp(np.clip(.60+.13*n2+.07*n1-.10*np.sin(u*.9+n2),0,.99),SUB,.8);b1=13+1.8*np.sin(Y*.07)+1.2*np.sin(Y*.19+sd);b2=b1+19+1.5*np.sin(Y*.05);b3=b2+22+1.6*np.sin(Y*.04+2);im[k]=a[k]
        q=k&(u>b1);im[q]=T(ci,u-b1)[q];q=k&(np.abs(u-b1)<.9);im[q]=(40,6,16);q=k&(u>b2);im[q]=T(lo,u-b2)[q];q=k&(np.abs(u-b2)<1.1);im[q]=(226,170,150);q=k&(u>b3);im[q]=T(fa,u-b3)[q];q=k&(np.abs(u-b3)<1.1);im[q]=(30,8,22)
        # vein: dark blue-violet blood, thin wall
        q=k&(d>M_)&(u<0);z=(d-M_)/np.maximum(w_,1);v=.30+.20*np.sin(np.pi*np.clip(z,0,1))-.16*z*sd+.05*n2;im[q]=ramp(np.clip(v,0,.99),BLU_,.8)[q]
        wt=2.4-1.0*s*np.clip(w_/34,0,1);q=k&(np.abs(d-M_)<wt);im[q]=(150,140,232);q=k&(np.abs(d-M_-wt)<.7);im[q]=(26,12,58);q=k&(np.abs(u)<1.6);im[q]=(122,110,214);q=k&(np.abs(u+1.9)<.6);im[q]=(26,12,58)
        # lining: stretched = paler, shinier
        q=k&(d<M_-.6);t=T(mu,d*1.2+3).astype(float);t=t+(np.array([255,214,222])-t)*np.clip(s*w_/52,0,.42)[...,None];im[q]=t.clip(0,255).astype(np.uint8)[q];q=k&(d<1.5);im[q]=(255,226,220);q=(d>-1.4)&(d<.2);im[q]=(60,8,26)
    eL,eR=out[-1][0][:,None],out[1][0][:,None];lum=(X>eL+1)&(X<eR-1)
    # back wall with folds and raised cords
    c=(X-XC[:,None])/np.maximum((eR-eL)/2,1);v=.30+.20*np.clip(1-c**2,0,1)+.13*np.sin((X-XC[:,None])*.42+1.6*np.sin(Y*.03)+n3*.6)+.03*n1+.03*n2-.12*np.clip(np.abs(c)-.6,0,1)*2-.05*(np.sin(Y*.11+.6*n3)>.9)
    A=ramp(np.clip(v,0,.99),BACK,.8);im[lum]=A[lum]
    for x0,ph,wd,am in((-15,0.,6.5,1.),(13,2.1,5.0,.8)):
        cx=XC+x0*(1-.25*s)+(3+4*s)*np.sin(y1*.052+ph)+2*np.sin(y1*.11+ph);r=(1.3+s*wd*am*(.72+.28*np.sin(y1*.075+ph*2)))*np.clip((y1-26)/60,0.25,1);z=(X-cx[:,None])/r[:,None];q=lum&(np.abs(z)<1);v=.36+.42*np.sqrt(np.clip(1-z*z,0,1))*np.clip(.66-.5*z,0,1.2)+.03*n1+.10*s;sd_=lum&(np.abs(z-.35)<1.35)&~q;im[sd_]=(im[sd_]*.62).astype(np.uint8);im[q]=ramp(np.clip(v,0,.99),hx('1a0e3c 2e1c5c 473080 6248a0 8068bc a490d4 ccbeec f4ecff'),.8)[q]
    # shade from the walls
    q=lum&((X-eL<7)|(eR-X<4))&(bb<.55);im[q]=(im[q]*.6).astype(np.uint8)
    return im,dict(eL=out[-1][0].astype('f4'),eR=out[1][0].astype('f4'),mL=out[-1][1].astype('f4'),mR=out[1][1].astype('f4'),wL=out[-1][2].astype('f4'),wR=out[1][2].astype('f4'))
if __name__=='__main__':
    o=[sec(s) for s in np.linspace(0,1,25)];pickle.dump(o,open(D_+'a/sec.pkl','wb'),4)
    cv2.imwrite(D_+'t/sec.png',cv2.resize(np.concatenate([o[0][0],o[12][0],o[24][0]],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
