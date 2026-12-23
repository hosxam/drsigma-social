"""the bathroom: pistachio tiles, brass mirror, basin; and the man in front of it"""
from body import *
from facee import Man
BU=Man('bust','E');HE=Man('head','E');EY=Man('eyes','E');ON=Man('one','E');BK=pickle.load(open(HERE+'a/backE.pkl','rb'))
TIL=hx('1a3024 2c4c38 44704f 64946a 88b486 aed0a2 d2e8c2 eef8de');BRS=hx('2a1408 5a300e 8e5418 c08430 e0ac54 f6d48c fff2c8')
def tiles(h,w,tw,th,seed,lit=.0,ox=0,oy=0):
    Y,X=np.mgrid[0:h,0:w];r=np.random.default_rng(seed).uniform(-.05,.05,(80,80));j=((Y+oy)//th).astype(int);i=((X+ox+(j%2)*tw//2)//tw).astype(int);u=((X+ox+(j%2)*tw//2)%tw)/tw;v_=((Y+oy)%th)/th
    v=.52+r[j%80,i%80]+.05*noise2(h,w,3,seed)+.10*(1-u-v_)+lit-.16*(Y/h);g=(u<1.6/tw)|(v_<1.6/th);hi=((u>1.6/tw)&(u<3./tw))|((v_>1.6/th)&(v_<3./th));v=v+.14*hi;im=ramp(np.clip(v,0,.99),TIL,.8).astype(np.uint8);im[g]=(64,92,74);return im
def _room():
    im=tiles(H,W,44,26,3,.10);n=noise2(H,W,(9,1.6),5)
    # towel on a rail, right; door edge, left
    k=(X_>232)&(Y_>120)&(Y_<372+3*np.sin(X_*.3));f=.46+.24*np.sin((X_-232)*.33+.6*np.sin(Y_*.02))+.05*n;im[np.roll(k,(5,-5),(0,1))&~k]=(im[np.roll(k,(5,-5),(0,1))&~k]*.5).astype(np.uint8);im[k]=ramp(np.clip(f,0,.99),hx('1c1840 322c68 4e4894 7470ba a29ed8 d2d0f0'),.8)[k].astype(np.uint8);im[k&((np.abs(Y_-340)<5)|(np.abs(Y_-326)<2))]=(236,232,214);im[k&~er(k)]=(18,14,40)
    k=(np.abs(Y_-120)<4)&(X_>214);im[k]=ramp(np.clip(.75-(Y_-116)/9,0,.99),BRS,.6)[k].astype(np.uint8);im[(np.abs(np.abs(Y_-120)-4.5)<.8)&(X_>214)]=(30,14,8)
    k=X_<30;im[k]=ramp(np.clip(.50+.05*noise2(H,W,(16,1.4),8)-.006*X_,0,.99),hx('3a2018 5e382a 8a5a42 b48464 d8b08e f0d8b8'),.8)[k].astype(np.uint8);im[(X_>=30)&(X_<36)]=(236,226,200);im[(X_>=36)&(X_<38)]=(40,30,30)
    return im
ROOM=_room();NIGHT=np.clip(ROOM*np.array([.20,.24,.46])+np.array([2,3,12]),0,255).astype(np.uint8)
def eyefx(M_,o,k):
    '''the room goes dark but the eyes still catch some light'''
    X,Y=M_.X,M_.Y;q=np.zeros(X.shape)
    for i,sd in enumerate((-1,1)):
        u=(X-36.5*sd)/15.2;v=Y-808.5-1.1*u*sd;a=np.clip(1-np.abs(u)**2.3,0,1);q=np.maximum(q,(np.abs(u)<1)&(v<(-3.3+9.3*o[i])*a**.8-.5)&(v>-4.*a**.9))
    kk=k*(1-.62*q)[...,None]
    return lambda a:np.clip(a*(1-kk)+a*np.array([.24,.28,.52])*kk,0,255).astype(np.uint8)
def dark(im,k):return np.clip(im*(1-k)+im*np.array([.24,.28,.52])*k,0,255).astype(np.uint8) if k>0 else im
def person(M_,bg,y0,t,fx=None,flip=False,x0=None,**k):
    """returns world and px(mm x, mm y)"""
    a=M_.face(**k)
    if fx:a=fx(a.copy())
    m=M_.m;h,w=m.shape;br=int(round(1.2*math.sin(t*2.1)));im=bg.copy();x0=(w-W)//2 if x0 is None else x0
    if flip:a,m=a[:,::-1],m[:,::-1]
    q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);yy=y0+br;sy=max(0,-yy);dy=max(0,yy);n=min(h-sy,H-dy);sx=max(0,x0);dx=max(0,-x0);nw=min(w-sx,W-dx);q[dy:dy+n,dx:dx+nw]=m[sy:sy+n,sx:sx+nw];p[dy:dy+n,dx:dx+nw]=a[sy:sy+n,sx:sx+nw]
    s=np.roll(np.roll(q,8,1),6,0)&~q;im[s]=(im[s]*.6).astype(np.uint8);im[dil(q)]=(22,8,14);im[q]=p[q]
    def px(x,y):
        a,b=M_.px(x,y);a=w-1-a if flip else a;return a-x0,b+yy
    return im,px
def _mir():
    """wall with the mirror; returns picture and the glass mask"""
    im=tiles(H,W,44,26,9,.0,8,6);cx,ax,yt=150,122,150
    d=np.where(Y_<yt,np.hypot((X_-cx)/ax,(Y_-yt)/132.)*ax-ax,np.abs(X_-cx)-ax);d=np.maximum(d,Y_-404);gl=d<0;fr=(d>=0)&(d<13)
    sh=np.roll(np.roll(fr|gl,9,0),7,1)&~fr&~gl;im[sh]=(im[sh]*.5).astype(np.uint8);gy,gx=np.gradient(d);v=.52-.34*(gx*.6+gy*.7)*np.cos(np.clip(d/13,0,1)*np.pi)+.05*noise2(H,W,1.5,3);im[fr]=ramp(np.clip(v,0,.99),BRS,.8)[fr].astype(np.uint8);im[(np.abs(d)<1.)|(np.abs(d-13)<1.)]=(26,12,8);im[np.abs(d-6.5)<.8]=(96,54,18)
    # shelf with a cup, a brush and a tap
    k=(Y_>430);im[k]=ramp(np.clip(.80-.004*(Y_-430)-.10*(Y_>446)+.03*noise2(H,W,2,4),0,.99),hx('5a5a6c 8a8c9c b8bcc6 dce0e2 f4f6f2 ffffff'),.8)[k].astype(np.uint8);im[np.abs(Y_-430)<1.2]=(30,28,40)
    return im,gl
MIR,GLASS=_mir()
def _refl():
    im=tiles(H,W,30,18,5,-.06,3,2);k=(X_>40)&(X_<96)&(Y_>60);im[k]=ramp(np.clip(.44+.05*noise2(H,W,(16,1.4),8)-.12*(np.abs(X_-68)>20),0,.99),hx('3a2018 5e382a 8a5a42 b48464 d8b08e f0d8b8'),.8)[k].astype(np.uint8);im[(np.abs(X_-40)<2)|(np.abs(X_-96)<2)]=(214,200,170);return im
REFL=_refl()
_bk=BK['im'][:,::-1],BK['m'][:,::-1]
def cup(im,x,y,t):
    k=(np.abs(X_-x)<17-.05*(Y_-y+40))&(Y_>y-42)&(Y_<y);v=np.clip(.62-.022*(X_-x),0,.99)
    for dx,c in((-6,(224,70,84)),(5,(60,150,200))):cv2.line(im,(x+dx,y-36),(x+dx*3,y-84),(24,14,24),7);cv2.line(im,(x+dx,y-36),(x+dx*3,y-84),c,4);cv2.line(im,(int(x+dx*2.6),y-78),(int(x+dx*3.2),y-92),(24,14,24),9);cv2.line(im,(int(x+dx*2.6),y-78),(int(x+dx*3.2),y-92),(240,244,246),5)
    im[dil(k)&~k]=(24,14,24);im[k]=ramp(v,hx('3a1c48 6a3a78 9c62a6 c892cc ecc8ec'),.8)[k].astype(np.uint8)
def mirror(t,back=True,**k):
    """he looks into the mirror: the picture in the glass is flipped, as a mirror does it"""
    r,p=person(BU,REFL,40,t,flip=True,x0=44,**k);sw=1.1*math.sin(t*1.3)
    q=(np.abs(((X_+Y_*.55)%420)-118)<16)|(np.abs(((X_+Y_*.55)%420)-150)<5);q&=(BBH2<.20);r[q]=np.clip(r[q]*.6+110,0,255).astype(np.uint8);im=MIR.copy();im[GLASS]=r[GLASS];e=GLASS&~er(GLASS,5);im[e]=(im[e]*.6).astype(np.uint8);cup(im,282,470,t)
    if back:
        a,m=_bk;h,w=m.shape;x0,y0=int(-252+sw),int(286+round(1.4*math.sin(t*2.1+.4)));ys=slice(0,min(h,H-y0));xs=slice(-x0,min(w,W-x0));mm=m[ys,xs];aa=a[ys,xs];z=im[y0:y0+mm.shape[0],0:mm.shape[1]];o=dil(mm,5)&~mm;z[o]=(20,8,14);z[mm]=(aa[mm]*np.array([.62,.60,.66])).astype(np.uint8)
    return im,p
BBH2=BB(H,W)
if __name__=='__main__':
    a,_=mirror(0.,dress=1.);b,_=mirror(1.,dress=1.,open=(.68,1),pup=(1.2,2.6),brow=(.2,0));c,_=person(HE,ROOM,-10,0.,dress=1.,open=(.68,1.),pup=(1.2,2.8),brow=(.2,0));d,_=person(EY,ROOM,0,0.,open=(.68,1.),pup=(1.2,2.8),brow=(.2,0));e,_=person(ON,ROOM,0,0.,open=(.68,1.),pup=(1.2,2.8),brow=(.2,0))
    cv2.imwrite(HERE+'t/p.png',np.concatenate([a,b,c,dark(d,1.),e],1)[...,::-1])
