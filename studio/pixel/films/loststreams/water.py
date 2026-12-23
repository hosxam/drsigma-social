"""moving bile on the baked terrain"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loststreams')
from kit import *
Q='/home/claude/px/vid/loststreams/';A_=Q+'a/'
os.chdir('/home/claude/px/mesh')
import ter as TE
os.chdir('/home/claude/px')
_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
GLD=hx('4a1c04 7c3806 b06008 dc8c14 f6b42c ffd458 ffec94 fff9d0 ffffff');SLU=hx('241408 3e260e 5c3c16 7c5822 9c7834 bc9a50 d8bc78 f0dca8')
def dq(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
_g=np.random.default_rng(7).standard_normal((512,40));from scipy.ndimage import gaussian_filter as _gf
ST1=_gf(_g,(5,1.6),mode='wrap');ST1/=ST1.std()
class Terr:
    def __init__(s,o):
        s.o=o;h,w=o['v'].shape;s.h,s.w=h,w;s.b=dq(h,w);s.live=TE.paint(o,0,0);s.sick=TE.paint(o,1,1.);s.n=noise(h,w,2.2,5);s.n2=noise(h,w,7,6);s.c=(o['D']<0)&~o['lk']&~o['e'];s.rel=np.clip(-o['D']/np.maximum(o['R'],1e-5),0,1);s.lat=o['sd']*(1-s.rel)
    def draw(s,t,y0,y1,opn,sick,back=None,fr=6.,sp=1.,glow=0.,ov=.22,reach=.4):
        """opn,back : arrays per stream ; sick 0..1 or map (rows y0:y1)"""
        o=s.o;sl=slice(y0,y1);b=s.b[sl];im=np.where((b<sick)[...,None] if np.ndim(sick)==0 else (b<sick[sl])[...,None],s.sick[sl],s.live[sl]).copy();I=o['I'][sl];op=opn[I];rel=s.rel[sl];c=s.c[sl]
        T=o['T'][sl];n=s.n[sl];lat=s.lat[sl];wet=c&(rel>(1-op)*1.02+.02*n)&(op>.02)
        ph=(T*fr-t*sp*(.35+.65*op)*2.2);s1=ST1[(np.floor((T*fr-t*sp*(.4+.6*op)*2.2)*22)%512).astype(int),np.clip((lat+1)*20,0,39).astype(int)];v=.50+.14*rel+.13*s1+.05*np.sin(ph*6.283+lat*1.5)-.10*(lat>.55)+.16*(lat<-.45)*(rel>.12)+glow
        G=ramp(np.clip(v,0,.99),GLD,.8).astype(np.uint8);im[wet]=G[wet]
        k=wet&(s1>1.75);im[k]=(255,252,220)
        dry=c&~wet;D_=ramp(np.clip(o['v'][sl]*.62+.05*n,0,.99),hx('120a10 2a1a1c 46302a 64483a 82624c a08464 c0a684'),.8).astype(np.uint8);im[dry]=D_[dry]
        e=wet&~cv2.erode(wet.astype(np.uint8),np.ones((3,3))).astype(bool)&(op<.97);im[e]=(70,30,8)
        if back is not None:
            B=back[I];D=o['D'][sl];k=(D>=o['lin']*1.05)&(D<B*reach)&(o['edge'][sl]<ov*np.clip(1.5*(1-D/(B*reach+1e-6)),0,1)+.008*n);u=ramp(np.clip(.50+.12*np.sin(T*20-t*2+n)+.10*n,0,.99),GLD if glow>=0 else SLU,.8).astype(np.uint8);im[k]=u[k];d=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[d]=(im[d]*.6).astype(np.uint8)
        return im
if __name__=='__main__':
    F=Terr(_l('far'));n=len(F.o['S']);op=np.ones(n);op2=np.random.default_rng(1).random(n);bk=1-op2
    a=[F.draw(.3,200,720,op,0.),F.draw(.3,200,720,op2,.35,bk)];N=_l('near');L=[Terr(q) for q in N['L']]
    for i,k,s_ in((0,1.,0.),(2,.6,.3),(4,.25,.8),(5,.0,1.)):a.append(L[i].draw(.3,10,530,np.array([k]),s_,np.array([1-k]),fr=1.6,sp=.7,ov=.24,reach=1.1))
    cv2.imwrite(Q+'t/w.png',np.concatenate(a,1)[...,::-1])
