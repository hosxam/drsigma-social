"""live faces: the patient (P), the doctor (K), the wife"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
from kit import *
import facea as FA, facepe
from scipy.ndimage import gaussian_filter as gf
Q='/home/claude/px/vid/yellowlunch/';A_=Q+'a/'
FA.PAL['P']=dict(SK=hx('2a120c 4c2214 703820 945030 b46c42 cc8656 e0a274 eebc92 f8d6b2 fdeacc'),LIP=hx('341014 64282a 8c4440 aa5e54 c47a6c dc9a88 efbeac'),IR=hx('140a06 2c180c 4a2a14 6a401e 8a5a2e a87a48 cca878'),BR=hx('141218 25232a 3c3a44 5a5864 84828e'))
FA.PAL['K']=dict(SK=hx('1c0c08 34180e 502818 6e3c24 8c5232 a66a44 be845a d29e74 e4ba94 f2d6b8'),LIP=hx('240c0c 48201c 6e3630 8e4e42 a8685a c2887a dcaea0'),IR=hx('0a0604 1a0e08 2e1a0e 462a16 604024 7e5a38 a68460'),BR=hx('060508 0e0c12 1a1820 2c2a34 484652'))
WHT=FA.SCP.copy();YEL=hx('5c3a0c 8c6414 bc921c dcb62c f0d048 fae682 fff6bc')
class Man(FA.Man):
    def __init__(s,n,who):
        super().__init__(n,who);s.K={};X,Y=s.X,s.Y;ax=np.abs(X);b=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];n=noise(s.h,s.w,max(.6,.75/s.e*.7),4);s.b=b
        if who=='P':
            # tired hollows and a grey shadow of stubble
            d=np.exp(-(((ax-46)/9.)**2+((Y-752)/16.)**2));k=s.m&(b<d*.75-.02);s.im[k]=(s.im[k]*np.array([.80,.72,.70])).astype(np.uint8)
            jaw=(ax<66)&(Y<741-.30*np.clip(ax-30,0,40)+.75*np.clip(ax-38,0,40))&(Y>688)&s.m;mo=(ax/29)**2+((Y-729)/9)**2<1;k=jaw&~mo&(n>.45);s.im[k]=(s.im[k]*.66+np.array([70,70,80])*.18).astype(np.uint8);k=jaw&~mo&(n<-1.4);s.im[k]=np.clip(s.im[k]*.8+np.array([176,176,186])*.24,0,255).astype(np.uint8)
        else:
            hr=np.sin(X*1.9+np.sign(X)*(745-Y)*.35+1.3*np.sin(Y*.55+X*.12));top=np.interp(ax,[0,12,24,30,40,50,60,68,76],[742,741,737,731,732,741,754,770,790]);low=686+20*np.clip(ax/60,0,1.4)**2.6;mo=(ax/27.)**2+((Y-729)/8.5)**2<1;q=np.clip(np.minimum((top-Y)/4.,(Y-low)/3.),0,1);k=s.m&~mo&(q>.04)&(q*1.2+.16*n+.12*hr>b);s.beard=k;s.bc=ramp_(np.clip(.36+.14*hr+.09*n+.10*(Y-705)/40-.0045*np.maximum(0,ax-30),0,.99),hx('08070b 121016 1e1b24 2e2a34 423e4a 5e5966 827d8a'),b)
    def draw(s,yel=0.,glass=False,**k):
        key=(round(yel*24),glass,tuple(sorted((a,str(np.round(v,2))) for a,v in k.items())))
        if key in s.K:return s.K[key]
        y=round(yel*24)/24;s.C.clear();FA.SCP=WHT*(1-y)+YEL*y;im=super().face(**k).copy();FA.SCP=WHT;X,Y=s.X,s.Y;b=s.b
        if s.who=='K':im[s.beard]=s.bc[s.beard]
        else:   # moustache
            sm=k.get('smile',0.);u=np.abs(X)/30.;top=743.4-3.4*u**2;bot=731.4-5.2*np.clip(u-.3,0,1)**1.3+sm*2.*u**2;hr=np.sin(X*2.0+np.sign(X)*(742-Y)*(.5+1.2*u)*1.1+np.sin(Y*1.7)*.8);q=np.minimum((top-Y)/2.2,np.minimum((Y-bot)/1.6,(1.04-u)*9));m=(q+.32*hr>b*.7)&(u<1.06)&s.m;sh=np.roll(m,(max(1,int(1.2/s.e)),1),(0,1))&~m&s.m;im[sh]=(im[sh]*.62).astype(np.uint8);im[m]=ramp_(np.clip(.40+.24*hr+.10*(Y-bot)/8-.10*u,0,.99),hx('121016 24222a 3a3842 585662 7e7c88 aaa8b2'),b)[m]
        if y>0:
            a=im.astype(int);warm=s.m&(a[...,0]>a[...,2]+26)&(a[...,0]>=a[...,1])&(Y>640)&(b<1.0)&(Y>s_col(X));g=(a@np.array([.3,.59,.11]))[warm][:,None];w=.34*y
            t_=np.clip(g*np.array([1.16,1.0,.34])+np.array([14,8,0]),0,255);im[warm]=np.clip(im[warm]*(1-w)+t_*w,0,255).astype(np.uint8)
        if len(s.K)>50:s.K.clear()
        s.K[key]=im;return im
def s_col(X):x=np.abs(X)/1000;return (.655+1.15*x**1.35-.03*np.exp(-(X/1000/.03)**2))*1000
def ramp_(v,p,b):return p[np.clip(np.floor(v*len(p)+(b-.5)*.75),0,len(p)-1).astype(int)].astype(np.uint8)
WF=pickle.load(open(A_+'wife.pkl','rb'));_wk={}
def wife(o=.95,smile=.8,worry=0.,gaze=(0,0)):
    k=(round(o*8),round(smile*10),round(worry*10),gaze)
    if k not in _wk:_wk[k]=facepe.paint(WF['im'],WF['P'],WF['face'],o=max(.05,o),smile=smile,worry=worry,gaze=gaze)
    return _wk[k]
def blink(t,p=2.7,o=1.):b=max(0,1-abs(((t+o)%p)-.10)/.10);return 1-b
if __name__=='__main__':
    o=[]
    for who,n,kw in(('P','bust',dict()),('P','head',dict(yel=1.)),('P','eyes',dict()),('P','eyes',dict(yel=1.,lag=2.6)),('K','bust',dict(brow=(-.2,-.2),worry=.3)),('K','head',dict())):
        m=Man(n,who);a=m.draw(**kw).copy();a[~m.m]=(20,60,120);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    a=wife().copy();a[~WF['m']]=(20,60,120);o.append(a[:520,40:340]);cv2.imwrite(Q+'t/m.png',np.concatenate(o,1)[...,::-1])
