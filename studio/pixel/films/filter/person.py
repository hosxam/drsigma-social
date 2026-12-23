"""our man, live: eyes / brows / mouth, shaving foam, open mouth with a real view of the throat"""
import sys;sys.path.insert(0,'/home/claude/px/vid/filter')
from kit import *
import facea as FA
from scipy.ndimage import gaussian_filter as gf
A_='/home/claude/px/vid/filter/a/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
FA.PAL['C']=dict(SK=hx('2a0f0e 4e2018 763828 9a5438 b87048 d08c60 e2a87e f0c29c f9dabc feeccf'),LIP=hx('341014 64282a 8c4440 aa5e54 c47a6c dc9a88 efbeac'),IR=hx('140a06 2c180c 4a2a14 6a401e 8a5a2e a87a48 cca878'),BR=hx('0e0c10 1e1c22 34323a 52505a 7a7882'))
FA.PAL['C']={k:v for k,v in FA.PAL['C'].items()}
class Man(FA.Man):
    def __init__(s,d):
        s.who='C';s.p=FA.PAL['C'];s.im,s.m,vw=d['im'].copy(),d['m'],d['view'];s.s=vw['s'];s.h,s.w=s.m.shape;s.c=vw['c'];y,x=np.mgrid[0:s.h,0:s.w];s.X=((x+.5-s.w/2)/s.s+s.c[0])*1000;s.Y=(s.c[1]-(y+.5-s.h/2)/s.s)*1000;s.C={};s.xx,s.yy=x.astype(np.float32),y.astype(np.float32);s.e=1/s.s*1000;s.P=d.get('P');s.lp=d.get('lp')
        if s.P is not None:s.P=s.P.astype(np.float32)*1000
FW=Man(pk('frontW'));NR=[Man(d) for d in pk('near')]+[Man(pk('nearS'))]
b8=lambda M_:np.tile(B8+.5,(M_.h//8+1,M_.w//8+1))[:M_.h,:M_.w]
def beard(M_):
    X,Y,Z=M_.P[...,0],M_.P[...,1],M_.P[...,2];ax=np.abs(X)
    up=Y<742-.18*np.clip(ax-26,0,14)+1.25*np.clip(ax-42,0,40);lo=Y>672+.10*np.abs(X-5);mo=((X-0)/31)**2+((Y-729)/12.5)**2>1;return M_.m&up&lo&mo&(Z>-26)
FCOL=hx('6c7890 8e9cb4 b0bccc ccd6e0 e2eaf0 f2f6fa ffffff ffffff')
class Foam:
    """foam laid on the beard; clear(x,w,y) = the strip a razor has already taken"""
    def __init__(s,M_,seed=3):
        s.M=M_;b=beard(M_);k=M_.s/2150;d=cv2.distanceTransform(b.astype(np.uint8),2,5);n=noise(M_.h,M_.w,4.5*k,seed)*.5+noise(M_.h,M_.w,2.*k,seed+1)*.3;s.hf=np.clip(np.sqrt(np.clip(d,0,16*k)/(16*k))*1.15+.26*n,0,2);g_=(b&(d+2.4*n*k>2.2*k)).astype(np.uint8);cc=cv2.connectedComponentsWithStats(g_);s.b=cc[1]==1+np.argmax(cc[2][1:,4]);s.n=n
    def put(s,im,clear=None):
        M_=s.M;m=s.b if clear is None else s.b&~clear;h=np.where(m,s.hf,0);h=gf(h,.8*M_.s/2150)*7;gy,gx=np.gradient(h);v=.60+.50*(gx*.55+gy*.83)+.04*s.n;sh=np.roll(np.roll(m,3,0),2,1)&~m&M_.m;im[sh]=(im[sh]*.66).astype(np.uint8);q=ramp(np.clip(v,0,.99),FCOL,.7);im[m]=q[m];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m&M_.m;im[e]=(74,52,64);return m
TNG=hx('4a1020 7a2236 a83e50 cc6470 e6908e f8c0b4 ffe0d6');MUC=hx('2a0612 54101e 86242e b2443e d26a58 ea9680 fac4ae');TTH=hx('7a7478 b8b0a8 e0d8c8 f6f0e2 ffffff')
q_=FA.q_
def mouth(im,M_,o,t=0.,lx=0.,ly=0.,lr=0.,flat=1.):
    """open mouth: teeth, tongue lying flat, uvula, tonsils at both sides, dark throat. light pool at lx,ly (mm), radius lr"""
    if o<.12:return im
    X_q,Y_q=M_.X,M_.Y;b=np.tile(B8,(M_.h//8+1,M_.w//8+1))[:M_.h,:M_.w];x=X_q/(29-1.5*o);ax=np.abs(x);a=np.clip(1-ax**2.3,0,1);top=730.5+1.5*o*a;bot=727-29*o*a**.62;ul=6.4*a**.75*(1-.2*np.exp(-(x/.13)**2));ll=7.6*a**.7;s=ax<1;L=FA.PAL['C']['LIP']
    k=s&(Y_q<top+ul)&(Y_q>=top);im[k]=q_(np.clip(.36+.05*(Y_q-top)-.12*x,0,.99),L,b)[k];k=s&(Y_q<=bot)&(Y_q>bot-ll);im[k]=q_(np.clip(.64-.075*np.abs(Y_q-bot+ll*.45)-.14*x+.05*np.sin(X_q*1.9),0,.99),L,b)[k]
    O=s&(Y_q<top)&(Y_q>bot);g=np.exp(-((X_q-lx)**2+(Y_q-ly)**2)/(2*max(lr,.1)**2)) if lr>0 else 0*X_q;L_=.05+.55*g;cy=lp(bot,top,.60) if 0 else bot*.40+top*.60
    # back wall, arches, uvula, tonsils
    n=.05*np.sin(X_q*1.3+Y_q*.7);im[O]=q_(np.clip(.10+L_*.95+n,0,.99),MUC,b)[O]
    hole=O&(((X_q)/9.5)**2+((Y_q-714.5)/9.5)**2<1);im[hole]=q_(np.clip(-.04+.62*g*np.clip(1-(714-Y_q)/13,0,1)+n*.6,0,.99),MUC,b)[hole]
    for sd in(-1,1):
        for r0,dv in((10.2,.10),(13.6,.20)):      # two arches each side, the tonsil sits between them
            d=np.hypot((X_q)/1.0,(Y_q-712)*.86);k=O&(np.abs(d-r0)<1.15)&(X_q*sd>1.6)&(Y_q>705);im[k]=q_(np.clip(.16+L_*1.05+dv+.18*(r0-d),0,.99),MUC,b)[k]
        k=O&(((X_q-sd*11.9)/2.5)**2+((Y_q-711.0)/5.2)**2<1);dd=np.clip((X_q-sd*11.9)*-.12+(Y_q-711)*.05,-.3,.3);im[k]=q_(np.clip(.22+L_*1.1+dd+.10*np.sin(X_q*4)*np.sin(Y_q*3.1),0,.99),MUC,b)[k];e=k&~(((X_q-sd*11.9)/2.1)**2+((Y_q-711.0)/4.8)**2<1);im[e]=(im[e]*.55).astype(np.uint8)
    k=O&(np.abs(X_q)<2.0-.05*np.abs(Y_q-719))&(Y_q>714.6)&(Y_q<725);im[k]=q_(np.clip(.26+L_*1.1-.12*X_q,0,.99),MUC,b)[k];k=O&(np.abs(X_q)>1.6)&(np.abs(X_q)<2.5)&(Y_q>714.6)&(Y_q<722);im[k]=(im[k]*.5).astype(np.uint8)
    # tongue, flat, reaching back
    ty=705.8-4.6*(X_q/16.5)**2+.9*np.exp(-(X_q/2.)**2)*-1;k=O&(Y_q<ty)&(np.abs(X_q)<17.2);im[k]=q_(np.clip(.22+.50*L_/.6+.10*np.clip((Y_q-bot)/12,0,1)*-1+.16*np.clip(1-(ty-Y_q)/3,0,1)-.012*X_q-.24*np.exp(-(X_q/.7)**2)+.07*np.sin(X_q*3.1)*np.sin(Y_q*2.7),0,.99),TNG,b)[k];e=k&(ty-Y_q<.55);im[e]=(70,14,30)
    tt=O&(Y_q>top-5.4*min(1,o*1.6))&(ax<.88);im[tt]=q_(np.clip(.80-.35*ax-.05*(top-Y_q)+.2*g,0,.99),TTH,b)[tt];im[tt&(np.abs((X_q+3.8)%7.6-3.8)<.30)]=(150,134,128);im[O&(np.abs(Y_q-top+5.6)<.45)&(ax<.9)]=(40,8,18)
    lt=O&(Y_q<bot+3.3*a)&(ax<.78);im[lt]=q_(np.clip(.72-.4*ax,0,.99),TTH,b)[lt];im[lt&(np.abs(X_q%5.4-2.7)<.28)]=(150,134,128)
    k=s&((np.abs(Y_q-top)<.4)|(np.abs(Y_q-bot)<.4));im[k]=(50,12,20);return im
def crop(im,M_,x,y,w=W,h=H):return im[y:y+h,x:x+w]
if __name__=='__main__':
    o=[];F_=Foam(NR[0]);M_=NR[0]
    a=M_.face(open=(.9,.9),gaze=(3,-2)).copy();F_.put(a);o.append(a)
    a=M_.face(open=(.95,.95),brow=(.3,.3),worry=.5,gaze=(3,-3)).copy();P=M_.P;F_.put(a,(np.abs(P[...,0]-54)<11)&(P[...,1]>684));o.append(a)
    M2=NR[3];a=M2.face(open=(.9,.9),brow=(.2,.2)).copy();a=mouth(a,M2,1.,0,0,712,14);o.append(a);a=M2.face(open=(.9,.9)).copy();a=mouth(a,M2,1.,0,60,690,10);o.append(a)
    w_=FW.face(open=(.95,.95),smile=.4).copy();Foam(FW).put(w_);w_=w_[:540,10:330];o.append(w_)
    for q,m in zip(o,(M_.m,M_.m,M2.m,M2.m,FW.m[:540,10:330])):q[~m]=(60,120,120)
    cv2.imwrite('/home/claude/px/vid/filter/t/pe.png',np.concatenate(o,1)[...,::-1])
