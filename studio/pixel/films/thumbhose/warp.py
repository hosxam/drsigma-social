"""squeeze, thicken and dilate the real cut ventricle by moving its own pixels (rows across the long axis)"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter1d,gaussian_filter
ME='/home/claude/px/vid/thumbhose/'
S_=pickle.load(open(ME+'a/sec.pkl','rb'))
class Vent:
    def __init__(s,nm,p0,p1,s0,s1):
        """p0 base, p1 apex of the axis (px); weight rises from s0 to s1 (fractions of the axis)"""
        d=S_[(nm,2)];cut=d['cut'];s.p0,s.p1=np.array(p0,float),np.array(p1,float);L=np.linalg.norm(s.p1-s.p0);u=(s.p1-s.p0)/L;w=np.array([-u[1],u[0]])   # w: to the viewer's left/down side when u points down
        s.L=L;s.u=u;s.w=w;n=int(L*1.25);E={}
        for sg in(-1,1):
            en=np.full(n,np.nan);ep=np.full(n,np.nan)
            for i in range(n):
                q=s.p0+u*i;r=0;st=0
                for r in range(0,240):
                    x,y=q+w*sg*r
                    if not(0<=x<W and 0<=y<H):break
                    c=cut[int(y),int(x)]==0
                    if st==0 and c:en[i]=r;st=1
                    elif st==1 and not c:
                        if r-en[i]<6:st=0;continue
                        ep[i]=r;break
                if st==1 and np.isnan(ep[i]):ep[i]=r
            k=~np.isnan(en)&~np.isnan(ep);k&=(np.arange(n)<L*.99);f=lambda a:gaussian_filter1d(np.interp(np.arange(n),np.flatnonzero(k),a[k]),7);E[sg]=(f(en),f(ep))
        s.E=E;s.n=n
        X=X_-s.p0[0];Y=Y_-s.p0[1];s.A=X*u[0]+Y*u[1];s.R=X*w[0]+Y*w[1];a=s.A/L;s.wt=(lambda k:k*k*(3-2*k))(np.clip((a-s0)/(s1-s0),0,1))*(1-(lambda k:k*k*(3-2*k))(np.clip((a-.90)/.22,0,1)));ai=np.clip(s.A,0,n-1).astype(int);s.sg=np.where(s.R>=0,1,-1);s.en=np.where(s.sg>0,E[1][0][ai],E[-1][0][ai]);s.ep=np.where(s.sg>0,E[1][1][ai],E[-1][1][ai]);s.K={}
    def maps(s,q):
        """q>0 squeezes / thickens inwards (fraction of the cavity radius), q<0 dilates"""
        k=round(q*40)/40
        if k in s.K:return s.K[k]
        r=np.abs(s.R);f=k*s.wt;en,ep=s.en,s.ep;en2=en*(1-f);ep2=ep*(1-.16*f) if k>0 else ep*(1-.55*f*en/np.maximum(ep,1));out=ep+46
        src=np.where(r<en2,r*en/np.maximum(en2,1),np.where(r<ep2,en+(r-en2)*(ep-en)/np.maximum(ep2-en2,1),np.where(r<out,ep+(r-ep2)*(out-ep)/np.maximum(out-ep2,1),r)))
        dr=(src-r)*s.sg;s.K[k]=((X_+dr*s.w[0]).astype(np.float32),(Y_+dr*s.w[1]).astype(np.float32));return s.K[k]
    def __call__(s,im,q):
        if abs(q)<.012:return im
        return cv2.remap(im,*s.maps(q),0,borderMode=cv2.BORDER_REPLICATE)
    def move(s,x,y,q):
        """where a point of the cavity goes"""
        d=np.array([x,y])-s.p0;a=float(d@s.u);r=float(d@s.w);wt=s.wt[int(cl(y,0,H-1)),int(cl(x,0,W-1))];return s.p0+s.u*a+s.w*r*(1-q*wt)
MID=Vent('mid',(98,232),(193,452),.10,.42)
if __name__=='__main__':
    o=[]
    for q in(-.15,0,.2,.45,.6):
        a=S_[('mid',2)]['im'].copy();a[~S_[('mid',2)]['m']]=(10,30,26);a=a.copy();a=MID(a,q);
        if q==0:
            for sg in(-1,1):
                for e,c in zip(MID.E[sg],((0,255,0),(0,200,255))):
                    for i in range(0,int(MID.L),3):p=MID.p0+MID.u*i+MID.w*sg*e[i];cv2.circle(a,(int(p[0]),int(p[1])),1,c,-1)
        o.append(a)
    cv2.imwrite(ME+'t/w.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
