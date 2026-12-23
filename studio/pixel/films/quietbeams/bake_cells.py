"""the two crews: bone-removing cells (big, many nuclei, ruffled edge towards the bone) and bone-building cells (small, one nucleus), each with a site helmet; oestrogen beads, tablet, milk, weekly pack"""
import sys;sys.path[:0]=['/home/claude/px/vid/quietbeams']
from bones import HXB,B8,sm
import numpy as np,cv2,pickle,math
from scipy.ndimage import gaussian_filter
A_='/home/claude/px/vid/quietbeams/a/'
L=np.array([-.50,-.62,.60]);L/=np.linalg.norm(L);HV=L+[0,0,1];HV/=np.linalg.norm(HV)
def ry(v,p,di=.8):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*di),0,len(p)-1).astype(int)]
def lit(z,k=1.):gy,gx=np.gradient(z);n=np.stack([-gx*k,-gy*k,np.ones_like(z)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return np.clip(n@L,0,1),np.clip(n@HV,0,1)
def nz(h,w,s,seed):q=gaussian_filter(np.random.default_rng(seed).standard_normal((h,w)),s);return q/q.std()
def add(im,m,v,p,line=(24,6,20)):
    im[m,:3]=ry(v,p)[m];im[m,3]=255;e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0);im[e,:3]=line
def el(X,Y,x,y,a,b,p=2.):return (np.abs((X-x)/a)**p+np.abs((Y-y)/b)**p)**(1/p)
CLA=HXB('1e0622 3c0c3e 601658 862470 ac3a82 cc5a94 e480a8 f4aac2 fcd6de');NUC=HXB('14041e 280a3c 40145c 5c227c 7c3a9c 9c5cb8 c08cd4');BLA=HXB('041a22 0a3440 12525c 1e747a 32989a 58b8b4 8ad4ca bcecdc ecfcf4');NUB=HXB('061430 0e2654 1c407e 325fa6 5486c6 86b2e0')
HOR=HXB('3a0e04 6e1e06 a8380a dc5a10 f8801e ffa444 ffc87c ffe8b8');HWH=HXB('3a4458 667288 94a2b4 bccad6 dce6ec f2f8fa ffffff');GRY=HXB('16141e 2a2834 423f4e 5c586a 787486 9692a0 b4b0ba d0cdd2 e8e6e8')
GOL=HXB('4a2202 86480a c47a14 f0ae2a ffd85a fff0a0 ffffe6')
def helmet(im,cx,cy,r,pal,rot=0.,stripe=None):
    h,w=im.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(float);c,s=math.cos(rot),math.sin(rot);x=(X-cx)*c+(Y-cy)*s;y=-(X-cx)*s+(Y-cy)*c
    q=np.hypot(x/r,y/(r*.92));d=(q<1)&(y<=0);z=np.where(d,np.sqrt(np.clip(1-q*q,0,1))*r,0);z+=np.where(d&(np.abs(x+r*.05)<r*.16),r*.10,0);a,b=lit(gaussian_filter(z,.6));v=.18+.62*a+.4*b**24;add(im,d,v,pal)
    if stripe is not None:k=d&(y>-r*.30)&(y<-r*.12);im[k,:3]=stripe
    br=(np.abs(x-r*.10)<r*1.28)&(np.abs(y-r*.06-.0*x)<max(1.6,r*.13));add(im,br,.75-.35*(y/r),pal)
def clast(ph,grey=0.,flat=0.,w=112,h=96):
    Y,X=np.mgrid[0:h,0:w].astype(float);cx,cy=w/2,h*.60;a=np.arctan2((Y-cy),(X-cx));wob=1+.035*np.sin(a*3+ph)+.025*np.sin(a*5-ph*2);rx,ry_=43*wob,(27-5*flat)*wob;q=((np.abs(X-cx)/rx)**2.5+(np.abs(Y-cy)/ry_)**2.4)**(1/2.45);base=cy+17-3*flat
    im=np.zeros((h,w,4),np.uint8);r=Y>base-3;vil=.5+.5*np.sin((X-cx)*.95+1.2*np.sin(ph+X*.11));low=base+(7+4*np.sin(ph*1.+X*.35))*vil*(1-flat*.7);m=(q<1)&(Y<=base)|((Y>base-1)&(Y<low)&(np.abs(X-cx)<rx*.84))
    z=np.where(q<1,np.sqrt(np.clip(1-q**2,0,1))*24,0);z=np.where(Y>base-2,2+3*vil,z)+.55*nz(h,w,1.6,3);A,B=lit(gaussian_filter(z,.7));v=.10+.66*A+.35*B**20+.03*nz(h,w,2,5);pal=CLA*(1-grey)+GRY*grey;add(im,m,v,pal)
    dk=m&(Y>base-1)&(vil<.38);im[dk,:3]=(pal[1]).astype(np.uint8)
    for i,(x,y) in enumerate(((-25,1),(-12,-9),(-11,7),(2,0),(13,-10),(15,7),(27,-1))):
        x=cx+x+1.4*math.sin(ph+i);y=cy+y-2+1.2*math.cos(ph*1.+i*2);d=el(X,Y,x,y,7.2,6.2);k=d<1;z=np.sqrt(np.clip(1-d*d,0,1))*6;A,B=lit(z);N=NUC*(1-grey)+GRY[:7]*.8*grey;add(im,k,.16+.6*A+.4*B**16,N,tuple((N[0]).astype(int)));im[int(y)-1:int(y)+1,int(x)+1:int(x)+3,:3]=N[1]
    helmet(im,cx-1+math.sin(ph)*.8,cy-19+3.5*flat+math.cos(ph)*.8,19,HOR*(1-.6*grey)+np.linspace(60,220,8)[:,None]*.6*grey,-.06+.16*flat,(40,20,24));return im
def blast(ph,w=44,h=56):
    Y,X=np.mgrid[0:h,0:w].astype(float);cx,cy=w/2,h*.64;a=np.arctan2(Y-cy,X-cx);wob=1+.03*np.sin(a*2+ph);q=((np.abs(X-cx)/(14*wob))**3+(np.abs(Y-cy)/(16/wob))**3)**(1/3);im=np.zeros((h,w,4),np.uint8);z=np.sqrt(np.clip(1-q**2,0,1))*13+.4*nz(h,w,1.4,2);A,B=lit(gaussian_filter(z,.6));add(im,q<1,.12+.68*A+.35*B**20,BLA,(4,16,24));d=el(X,Y,cx+1,cy-4,6.5,5.6);z=np.sqrt(np.clip(1-d*d,0,1))*6;A,B=lit(z);add(im,d<1,.15+.65*A+.3*B**16,NUB,(4,10,30))
    helmet(im,cx+.4*math.sin(ph),cy-13+.6*math.cos(ph),12,HWH,.04);return im
def bead(r=6):
    n=2*r+5;Y,X=np.mgrid[0:n,0:n].astype(float);c=n/2-.5;d=np.hypot(X-c,Y-c)/r;im=np.zeros((n,n,4),np.uint8);z=np.sqrt(np.clip(1-d*d,0,1))*r;A,B=lit(z);add(im,d<1,.2+.7*A+.5*B**14,GOL,(70,30,4));return im
def tablet(w=170,h=120,a=66,b=36,t=17):
    Y,X=np.mgrid[0:h,0:w].astype(float);cx,cy=w/2,h/2-6;W_=HXB('4a5068 78809a a4acc0 c8cedc e2e6ee f6f8fc ffffff');im=np.zeros((h,w,4),np.uint8);d1=el(X,Y,cx,cy,a,b);side=((d1<1)|(el(X,Y,cx,cy+t,a,b)<1)|((np.abs(X-cx)<a)&(Y>cy)&(Y<cy+t)));add(im,side,.62-.40*(X-cx+a)/(2*a)-.012*(Y-cy)+.02*nz(h,w,1,3),W_,(30,34,54));top=d1<1;add(im,top,.93-.16*d1**6-.06*(X-cx)/a+.012*nz(h,w,1,4),W_,(96,104,128));k=top&(np.abs((X-cx)*.5+(Y-cy)*1.)<2.2);im[k,:3]=(150,158,180);k=top&(np.abs((X-cx)*.5+(Y-cy)*1.-2.4)<1);im[k,:3]=(255,255,255);return im
def milk(w=130,h=190):
    Y,X=np.mgrid[0:h,0:w].astype(float);cx=w/2;im=np.zeros((h,w,4),np.uint8);u=(Y-20)/(h-40);hw=46-9*u;G=HXB('24405a 3e6480 6890a8 9abccc c8dfe6 eef8fa ffffff');ML=HXB('8a8498 b2aeba d4d0d4 ece8e4 faf6ee ffffff');m=(np.abs(X-cx)<hw)&(Y>20)&(Y<h-18);m|=el(X,Y,cx,h-19,37,8)<1;x=(X-cx)/hw;add(im,m,.38-.25*x+.5*(np.abs(x+.72)<.07)+.3*(np.abs(x)>.93),G,(14,24,44));k=m&(np.abs(x)<.90)&(Y>52)&(Y<h-22);im[k,:3]=ry(.82-.30*x-.25*np.clip(x,0,1)**2+.25*(np.abs(x+.70)<.06),ML)[k];d=el(X,Y,cx,52,hw.mean()*.98,9)<1;im[d,:3]=ry(.92-.1*x,ML)[d];r=el(X,Y,cx,20,46,9);im[(r<1)&(r>.90)]=(238,248,250,255);im[(r<=.90)]=(96,128,150,150);im[(r<1.03)&(r>=1)]=(14,24,44,255);return im
if __name__=='__main__':
    o=dict(clast=[clast(2*math.pi*i/8) for i in range(8)],sleep=[clast(2*math.pi*i/8,.75,1.) for i in range(8)],slow=[clast(2*math.pi*i/8,.4,.5) for i in range(8)],blast=[blast(2*math.pi*i/8) for i in range(8)],bead=[bead(r) for r in(3,4,6)],tab=tablet(),milk=milk());pickle.dump(o,open(A_+'cells.pkl','wb'))
    B=np.full((200,900,3),(60,16,34),np.uint8);x=6
    for s in(o['clast'][0],o['clast'][3],o['slow'][0],o['sleep'][0],o['blast'][0],o['blast'][4],o['bead'][2],o['tab'],o['milk']):h,w=s.shape[:2];q=B[4:4+h,x:x+w];k=s[...,3]>200;q[k]=s[k][:,:3];x+=w+4
    cv2.imwrite('/home/claude/px/vid/quietbeams/t/cells.png',cv2.resize(B[:,:x],None,fx=2,fy=2,interpolation=0)[...,::-1])
