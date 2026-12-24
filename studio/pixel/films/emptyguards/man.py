"""live face of our nineteen year old"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
from kit import *
import facea as FA
D_='/home/claude/px/vid/emptyguards/'
pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
FA.PAL['J']=dict(SK=hx('341610 5a2a1c 824630 a66444 c4825a d89e76 e8b894 f3ceae fbe2ca fff2e4'),LIP=hx('3a1210 6a2c26 90463a ae6250 c88068 dca08a f0c6b2'),IR=hx('1a0c06 38200e 583616 7a5024 a07038 c4965a e6c48c'),BR=hx('100c0e 221c1e 38302f 564c4a 786c68'))
BE=[1]
class Man(FA.Man):
    def __init__(s,d):
        s.who='J';s.p=FA.PAL['J'];s.im,s.m,vw=d['im'].copy(),d['m'],d['view'];s.s=vw['s'];s.h,s.w=s.m.shape;s.c=vw['c'];y,x=np.mgrid[0:s.h,0:s.w];s.X=((x+.5-s.w/2)/s.s+s.c[0])*1000;s.Y=(s.c[1]-(y+.5-s.h/2)/s.s)*1000;s.C={};s.xx,s.yy=x.astype(np.float32),y.astype(np.float32);s.e=1/s.s*1000
        X,Y=s.X,s.Y;n1=noise(s.h,s.w,.7,4);ax=np.abs(X);dn=0 if len(BE)==0 else 0;lum=s.im@np.array([.3,.59,.11])/255.
        top=np.interp(ax,[0,12,20,30,44,56,66],[748,747,743,730,732,752,790]);low=np.interp(ax,[0,20,40,56,66],[686,689,699,718,740]);jaw=s.m&(ax<66)&(Y<top)&(Y>low);sh=np.clip(np.minimum((top-Y)/5.,(Y-low)/7.),0,1)*np.clip((67-ax)/6,0,1)
        lipz=(ax/27)**2+((Y-728)/(8.5))**2<1;k=jaw&~lipz&(np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w]<sh*1.05+.10*n1*(sh<1)-.02);v=np.clip(.10+.62*lum+.10*n1,0,.99);k=jaw&~lipz&(np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w]<sh*.16);p=0;s.im[k]=(s.im[k]*np.array([.80,.80,.86])).astype(np.uint8);pass
        g=np.clip((ax-np.interp(Y,[770,800,835,870],[63,57.5,52,40]))/7.,0,1)*np.clip((Y-776)/14,0,1)*np.clip((905-Y)/8,0,1);k=s.m&(lum>.12)&(Y>774)&(Y<900)&(np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w]<g*.95);s.im[k]=hx('1e181c 2e262a 40383c 544c52 6c646a 867e82')[(v*6).astype(int)][k]
MN=[Man(d) for d in pk('face')];OS=[0,.2,.4]
q_=FA.q_
TNG=hx('4a1020 7a2236 a83e50 cc6470 e6908e f8c0b4 ffe0d6');MUC=hx('1a0410 3c0c1a 6a1826 962c36 ba463e d66c58 ec987e f8c0a4');TTH=hx('8a8488 c4bcb2 e8e0d0 f8f4e8 ffffff')
MB=(slice(180,460),slice(60,270))
def mouth(im,M_,o,t=0.,light=0.,red=0.,sq=0.):
    """o 0..1 opening. closed teeth line at .1, a finger's width near .3. sq pain stretch of the corners"""
    if o<.04:return im
    r=im[MB];X_q,Y_q=M_.X[MB],M_.Y[MB];b=np.tile(B8,(40,38))[:X_q.shape[0],:X_q.shape[1]];hw=26.5-1.5*sq-1.5*o;x=X_q/hw;ax=np.abs(x);a=np.clip(1-ax**2.3,0,1);dr=5.2*sq*ax**2;top=729.5+1.5*o*a-dr;bot=728-31*o*a**.62-dr;ul=5.8*a**.75*(1-.2*np.exp(-(x/.13)**2));ll=7.4*a**.7;s=ax<1;L=FA.PAL['J']['LIP']
    k=s&(Y_q<top+ul)&(Y_q>=top);r[k]=q_(np.clip(.34+.05*(Y_q-top)-.12*x,0,.99),L,b)[k];k=s&(Y_q<=bot)&(Y_q>bot-ll);r[k]=q_(np.clip(.64-.075*np.abs(Y_q-bot+ll*.45)-.14*x+.05*np.sin(X_q*1.9),0,.99),L,b)[k]
    e=s&(np.abs(Y_q-top-ul)<.5)|s&(np.abs(Y_q-bot+ll)<.5);r[e]=(r[e]*.74).astype(np.uint8)
    O=s&(Y_q<top)&(Y_q>bot);g=light*np.exp(-((X_q)**2+(Y_q-713)**2)/(2*12**2));Lm=.12+.55*g;r[O]=q_(.10+Lm*.8+.03*np.sin(X_q*1.3+Y_q),MUC,b)[O]
    if o>.45:
        hole=O&(((X_q)/9.5)**2+((Y_q-713.5)/9.5)**2<1);r[hole]=q_(-.02+.62*g*np.clip(1-(714-Y_q)/13,0,1)+.04,MUC,b)[hole]
        for sd in(-1,1):
            for r0,dv in((10.2,.14),(13.6,.24)):d=np.hypot(X_q,(Y_q-712)*.86);k=O&(np.abs(d-r0)<1.15)&(X_q*sd>1.6)&(Y_q>705);r[k]=q_(.18+Lm*1.05+dv+.18*(r0-d),MUC,b)[k]
            k=O&(((X_q-sd*11.9)/2.6)**2+((Y_q-711.0)/5.2)**2<1);r[k]=q_(.24+Lm*1.0+np.clip((X_q-sd*11.9)*-.12+(Y_q-711)*.05,-.3,.3),MUC if red<.5 else hx('2c0610 5c0e1a 921a26 c4303a e2564e f48a70 ffbc9c'),b)[k];e=k&~(((X_q-sd*11.9)/2.1)**2+((Y_q-711.0)/4.7)**2<1);r[e]=(r[e]*.5).astype(np.uint8)
        k=O&(np.abs(X_q)<2.1-.05*np.abs(Y_q-719))&(Y_q>715)&(Y_q<726);r[k]=q_(.36+Lm*1.0-.12*X_q,MUC,b)[k];k=O&(np.abs(X_q)>1.7)&(np.abs(X_q)<2.6)&(Y_q>715)&(Y_q<722);r[k]=(r[k]*.5).astype(np.uint8)
        ty=705.8-4.6*(X_q/16.5)**2-.9*np.exp(-(X_q/2.)**2);k=O&(Y_q<ty)&(np.abs(X_q)<19);r[k]=q_(.30+.55*Lm+.16*np.clip(1-(ty-Y_q)/3,0,1)-.012*X_q-.24*np.exp(-(X_q/.7)**2)+.06*np.sin(X_q*3.1)*np.sin(Y_q*2.7),TNG,b)[k];e=k&(ty-Y_q<.6);r[e]=(70,14,30)
    else:
        k=O&(Y_q<bot+.55*(top-bot))&(ax<.8);r[k]=q_(.30-.25*ax+.05*np.sin(X_q*2.5),TNG,b)[k]
    th=7.0*np.clip(o*2.6,.25,1) if o>.4 else np.clip(12*o,.8,4.);tt=O&(Y_q>top-th)&(ax<.90);r[tt]=q_(.86-.40*ax-.035*(top-Y_q),TTH,b)[tt];r[tt&(np.abs((X_q+3.8)%7.6-3.8)<.36)]=(146,132,126);r[O&(np.abs(Y_q-top+th+.3)<.5)&(ax<.91)]=(34,6,16)
    lt=O&(Y_q<bot+(4.6*a*np.clip(o*2.4,.3,1) if o>.4 else a*np.clip(8*o,.5,2.4)))&(ax<.80);r[lt]=q_(.74-.4*ax,TTH,b)[lt];r[lt&(np.abs(X_q%5.4-2.7)<.33)]=(146,132,126)
    k=s&((np.abs(Y_q-top)<.45)|(np.abs(Y_q-bot)<.45));r[k]=(48,10,18);return im
def glasses(im,M_):
    """thin dark frames, a little shine on the lenses"""
    X_q,Y_q=M_.X,M_.Y;e=max(1.1,M_.e*1.0)
    for sd in(-1,1):
        u=(X_q-sd*36.)/23.5;v=(Y_q-806.)/17.5;d=(np.abs(u)**3.2+np.abs(v)**3.2)**(1/3.2);fr=np.abs(d-1)*19<1.35;sh=np.roll(np.roll(fr,3,0),1,1)&~fr;im[sh]=(im[sh]*.72).astype(np.uint8);g=(d<.93)&(np.abs(u*.8+v*.9-.55*(-1))<.07);im[g]=np.clip(im[g].astype(int)+46,0,255);im[fr]=(28,26,44);h=fr&(v>.2)&(np.roll(~fr,1,0));im[h]=(120,124,160)
        k=(X_q*sd>59)&(X_q*sd<72)&(np.abs(Y_q-812.)<1.7)&M_.m;im[k]=(28,26,44)
    k=(np.abs(X_q)<13.)&(np.abs(Y_q-811.+.018*X_q**2)<1.5);im[k]=(28,26,44);return im
_FC={}
def face(t,o=0.,eye=(1.,1.),gaze=(0,0),brow=(0,0),worry=0.,smile=0.,light=0.,red=0.,sq=0.,blink=True):
    if blink and ((t+1.25)%2.7)<.13:eye=(.03,.03)
    j=int(np.argmin([abs(o-q) for q in OS]));M_=MN[j];f=M_.face(open=eye,gaze=gaze,brow=brow,worry=worry,smile=smile if o<.04 else 0,mouth=0.).copy();return glasses(mouth(f,M_,o,t,light,red,sq),M_),M_.m
SC=MN[0].s/1000.
def pt(x,y,dx=0,dy=0):
    """face mm to canvas"""
    return (150+x*SC+dx,260-(y-745)*SC+dy)
def onto(im,t,o=0.,dx=0,dy=0,rot=0.,sc=1.,**k):
    f,m=face(t,o,**k);A=cv2.getRotationMatrix2D((165,430),rot,sc);A[0,2]+=150-165+dx;A[1,2]+=260-280+dy;ff=cv2.warpAffine(f,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_CONSTANT)>0
    if dy<0:mm[-int(-dy)-14:]|=mm[-int(-dy)-16]
    e=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[e]=(16,8,18);im[mm]=ff[mm];return im
if __name__=='__main__':
    o=[]
    for kw in(dict(),dict(o=.14,worry=.8,sq=.6),dict(o=.3,worry=1.,sq=1.,brow=(.2,.2)),dict(o=.6,light=1.),dict(o=1.,light=1.,red=1.),dict(smile=.7)):
        im=np.zeros((H,W,3),np.uint8);im[:]=(120,190,200);o.append(onto(im,1.,**kw))
    cv2.imwrite(D_+'t/man.png',np.concatenate(o,1)[...,::-1])
