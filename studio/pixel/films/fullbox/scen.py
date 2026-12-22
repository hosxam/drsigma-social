"""hand painted: eye cut open, back of the eye, a brain artery that opens, flip clock"""
from boxv import *
RIMB=BB
def blur(a,s):return cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
# ------------------------------------------------ eye from the side, looking left; nerve leaves on the right
EC=(128.,232.);ER=88.
def _eye():
    im=ramp(np.clip(.26+.10*noise(H,W,24,5)+.20*np.exp(-((Xg-210)**2+(Yg-230)**2)/16000),0,.99),hx('12060e 220c18 381624 522434 703648'),.9)
    # orbital fat behind the eye
    from art import cells
    f=cells(H,W,12,11,hx('a86c28 c88c3c e0ac54 f0c874 f8dc98 fdeec4'),(150,88,34),6,jit=.55)[0].astype(np.uint8);k=(Xg>EC[0]-10+14*np.sin(Yg/40.))&(np.hypot(Xg-EC[0],Yg-EC[1])>ER+4);f=f*.55+np.array([222,176,96])*.45;im[k]=(f[k]*.86).astype(np.uint8)
    dx,dy=Xg-EC[0],Yg-EC[1];r=np.hypot(dx,dy);n=noise(H,W,1.4,2);n3=noise(H,W,6,3)
    # muscles above and below
    for s in(-1,1):
        yc=EC[1]+s*(ER+7+ (Xg-EC[0])*.05*-1*1.0*0+ -np.clip(Xg-EC[0]-10,0,200)*.30+0);d=np.abs(Yg-yc);k=(d<9)&(Xg>EC[0]-26)&(r>ER+1);v=.5-.035*(Yg-yc)*1+.12*np.sin((Yg-yc)*1.5+Xg*.03)+.05*n;im[k]=ramp(np.clip(v,0,.99),hx('3a0a12 6a1a20 9a3030 c4524a e08470'),.8)[k];e=(d>=9)&(d<10.4)&(Xg>EC[0]-26)&(r>ER+1);im[e]=(30,6,12)
    # cornea bulge
    cr=np.hypot(Xg-(EC[0]-52),Yg-EC[1]);co=(cr<49)&(r>ER-6)&(Xg<EC[0]-50);sh=co&(cr>43);im[co]=ramp(np.clip(.6+.004*(Yg-EC[1])+.05*n,0,.99),hx('123a5c 2a6c98 58a6cc a0daee e8fbff'),.8)[co];im[sh]=ramp(np.clip(.75-.004*(Yg-200),0,.99),hx('6a94ac a4cad8 d8f0f6 ffffff'),.8)[sh]
    sc=(r<ER)&(r>ER-7)&~(co);v=.68-.0035*dx-.004*dy+.05*n;im[sc]=ramp(np.clip(v,0,.99),hx('8a7c84 b4a8a8 d8cec6 f2ece0 ffffff'),.8)[sc]
    ch=(r<=ER-7)&(r>ER-11)&(Xg>EC[0]-52);im[ch]=ramp(np.clip(.5+.12*n,0,.99),hx('4a1016 7a1e20 a83430'),.8)[ch];re=(r<=ER-11)&(r>ER-17)&(Xg>EC[0]-44);im[re]=ramp(np.clip(.6-.003*dy+.08*n,0,.99),hx('b8562e e08a4c f8b876 ffe0ac'),.8)[re]
    vi=(r<=ER-17)|((r<=ER-7)&(Xg<=EC[0]-44)&~co);v=.40+.10*n3+.20*np.exp(-((Xg-90)**2+(Yg-200)**2)/3000)-.0012*dy;im[vi]=ramp(np.clip(v,0,.99),hx('0a1c34 123454 1e5278 3478a0 60a4c4'),.9)[vi]
    # lens, iris
    lx=EC[0]-50;L=((Xg-lx)/13.)**2+((Yg-EC[1])/27.)**2;k=L<1;im[k]=ramp(np.clip(.78-.35*L-.10*np.abs(np.sin(np.sqrt(L)*9))-.004*(Yg-EC[1]),0,.99),hx('5a7a9a 90b4cc c8e2ec f4fcff ffffff'),.8)[k];e=(L>=1)&(L<1.13);im[e]=(18,20,40)
    for s in(-1,1):
        k=(np.abs(Xg-(lx-15-0*Yg))<4)&((Yg-EC[1])*s>13)&((Yg-EC[1])*s<44);im[k]=ramp(np.clip(.6+.2*np.sin(Yg*1.3)-.004*(Yg-232),0,.99),hx('1e0c06 4a2410 7e4620 b47a40'),.8)[k];k=(np.abs(Xg-lx+2)<8)&((Yg-EC[1])*s>30)&((Yg-EC[1])*s<50)&(r<ER-6);im[k]=ramp(np.clip(.5+.2*np.sin(Yg*1.1+Xg),0,.99),hx('3a0e14 6a2224 9a443c'),.8)[k]
    e=np.abs(r-ER)<1.;im[e&~co]=(26,8,16);e=(np.abs(cr-49)<1)&(Xg<EC[0]-50)&(r>ER-4);im[e]=(16,14,34);return im
EYE=_eye()
def eyecut(t,sw):
    """sw 0 flat .. 1 the nerve head bulges into the eye"""
    im=EYE.copy();ny=lambda x:EC[1]+6+.16*np.maximum(0,x-EC[0]-ER)+6*np.sin((x-200)/38.);c=ny(Xg);d=np.abs(Yg-c);nx=EC[0]+ER-8;hw=13+2.5*sw*np.exp(-((Xg-nx-14)/18.)**2);k=(Xg>nx-8)
    a=k&(d<hw+7);im[a]=ramp(np.clip(.62-.02*(Yg-c),0,.99),hx('5a4a54 9a8a90 cfc4c0 f0eae0'),.8)[a];a=k&(d<hw+4.5);im[a]=hx('0e52a4 1c7cd4 46aaf0 92dcff')[np.clip((2+1.4*np.sin(Xg*.22+t*8)+BB).astype(int),0,3)][a]
    a=k&(d<hw);v=.60+.16*np.sin((Yg-c)*1.25)-.018*(Yg-c)+.03*np.sin(Xg*.5);im[a]=ramp(np.clip(v,0,.99),hx('8a5a1c b8842e dcae50 f4d684 fff2c0'),.8)[a];e=k&(np.abs(d-hw-7)<1);im[e]=(26,10,18);e=k&(np.abs(d-hw)<.8);im[e]=(70,40,16)
    # central vessels
    for o_,col in((-2.5,(206,30,44)),(2.5,(70,70,170))):b=k&(np.abs(Yg-c-o_)<1.3);im[b]=col
    bul=3+15*sw+1.*math.sin(t*7)*sw;hy=17+9*sw;u=(Yg-ny(nx))/hy;xe=nx-6-bul*np.clip(1-u*u,0,1)**.8;a=(np.abs(u)<1)&(Xg>xe)&(Xg<nx+3);v=.62-.10*u+.02*(Xg-xe)*-1+.05*np.sin(Yg*1.1);im[a]=ramp(np.clip(v,0,.99),hx('a83a2e dc6a48 f8a070 ffd0a0 fff0d0') if sw>.3 else hx('b8842e dcae50 f4d684 fff2c0'),.8)[a];e=(np.abs(u)<1)&(np.abs(Xg-xe)<1.);im[e]=(120,24,24)
    # light through the pupil
    x0,x1=0,xe.min()-1;tt=np.clip((Xg-(EC[0]-62))/(x1-EC[0]+62),0,1);hwid=np.where(Xg<EC[0]-62,11,10-4*tt);yc=np.where(Xg<EC[0]-62,EC[1]-1,EC[1]-1+tt*7);l=(np.abs(Yg-yc)<hwid)&(Xg<x1)&(BB<.62+.08*math.sin(t*13));im[l]=np.clip(im[l]*.38+np.array([255,236,150])*.64,0,255).astype(np.uint8);return im,(nx-6,ny(nx))
# ------------------------------------------------ the back of the eye
def _fund(sw):
    cx,cy=150.,232.;R=126;r=np.hypot(Xg-cx,Yg-cy);n=noise(H,W,2,7);n3=noise(H,W,9,8);im=np.zeros((H,W,3),np.uint8);im[:]=(8,6,14)
    k=r<R;v=.56+.07*n3+.045*n-.22*(r/R)**2+.05*np.sin(np.arctan2(Yg-cy,Xg-cx)*40+n3)*(r/R);dc=(116.,230.);md=np.hypot(Xg-212,Yg-240);v-=.26*np.exp(-(md/19)**2);im[k]=ramp(np.clip(v,0,.99),hx('4a0c08 7c1c0e ac3416 d2541e ee7c34 fca858 ffd088'),.85)[k]
    d=np.hypot((Xg-dc[0])/1.,(Yg-dc[1])/1.08);th=np.arctan2(Yg-dc[1],Xg-dc[0])
    rr=np.random.default_rng(3);V=[]
    for s in(-1,1):
        for (x1,y1,x2,y2,x3,y3,w) in((130,232+s*52,176,232+s*84,246,232+s*70,5),(104,232+s*50,84,232+s*88,60,232+s*104,4),(124,232+s*40,150,232+s*50,186,232+s*36,2.6),(96,232+s*20,66,232+s*30,34,232+s*24,3)):V.append((bez([dc,(x1,y1),(x2,y2),(x3,y3)],60),w))
    B_=[]
    for P,w in V:
        for q in(.45,.62,.8):i=int(q*59);p=P[i];t_=P[min(59,i+2)]-P[i-2];a=math.atan2(t_[1],t_[0])+rr.choice([-1,1])*.7;L=rr.uniform(20,44);B_.append((bez([tuple(p),(p[0]+L*.5*math.cos(a),p[1]+L*.5*math.sin(a)),(p[0]+L*math.cos(a+.3),p[1]+L*math.sin(a+.3))],20),w*.45))
    def vess(im,P,w,c0,c1,of=0):
        n_=len(P)
        for i in range(n_-1):
            ww=max(1,int(round(w*(1-.55*i/n_))));a,b=tuple(np.round(P[i]+of).astype(int)),tuple(np.round(P[i+1]+of).astype(int))
            if math.hypot(a[0]-cx,a[1]-cy)<R-3:cv2.line(im,a,b,(70,8,10),ww+2)
        for i in range(n_-1):
            ww=max(1,int(round(w*(1-.55*i/n_))));a,b=tuple(np.round(P[i]+of).astype(int)),tuple(np.round(P[i+1]+of).astype(int))
            if math.hypot(a[0]-cx,a[1]-cy)<R-3:cv2.line(im,a,b,c0,ww);(cv2.line(im,(a[0]-1,a[1]-1),(b[0]-1,b[1]-1),c1,1) if ww>2 else None)
    def disc(im):
        if sw:
            dd=d+3.2*np.sin(th*9+1)+2.5*n3*.8+1.6*n;a=np.clip((56-dd)/26,0,1);k=(BB<a)&(r<R);v=.60-.006*d+.07*np.sin(th*46+n)+.004*(-(Xg-dc[0])-(Yg-dc[1]));im[k]=ramp(np.clip(v,0,.99),hx('c84a34 e87650 f89c74 ffc4a0 ffe2c8'),.85)[k]
            sh=(BB<.45*np.exp(-((dd-56)/8)**2))&(r<R)&(Xg+Yg>dc[0]+dc[1]);im[sh]=(im[sh]*.62).astype(np.uint8)
        else:
            k=d<31;v=.74-.004*(Xg-dc[0])-.003*(Yg-dc[1])+.03*n;im[k]=ramp(np.clip(v,0,.99),hx('d88a4a f0b46c fcd694 fff0c4 fffce8'),.8)[k];k=np.hypot(Xg-dc[0]-3,Yg-dc[1])<12;im[k]=ramp(np.clip(.8-.02*d,0,.99),hx('f4dca8 fff4d4 ffffff'),.8)[k];e=np.abs(d-31.5)<1.4;im[e]=(120,34,14);e=(np.abs(np.hypot(Xg-dc[0]-3,Yg-dc[1])-12)<.8);im[e]=(214,158,96)
    disc(im)
    for P,w in B_:vess(im,P,w,(168,22,22),(230,90,70))
    for i,(P,w) in enumerate(V):vess(im,P,w*(1.35 if sw else 1),(128,14,40) if i%2 else (190,26,26),(214,96,110) if i%2 else (246,118,92));vess(im,P[4:],w*.6,(196,30,28),(250,130,100),np.array([5,3]))
    if sw:                       # vessels dive under the swollen edge
        dd=d+2.5*n3;k=(BB<.72*np.exp(-((dd-40)/9)**2));im[k]=ramp(np.clip(.62-.004*d+.05*n,0,.99),hx('d8603e f0895e fcb088 ffd4b4'),.85)[k]
    k=r>=R;im[k]=(8,6,14);e=np.abs(r-R)<1.6;im[e]=(60,30,40);return im,dc
FUN=[_fund(0),_fund(1)]
def fundus(t,i,small=False):
    im,dc=FUN[i];im=im.copy();p=max(0,1-((t*1.25)%1)*3);r=np.hypot(Xg-150,Yg-232);gx,gy=150+20*math.sin(t*1.9),232+16*math.cos(t*1.5);k=(r<125)&(np.hypot(Xg-gx,Yg-gy)<74)&(BB<.34);im[k]=np.minimum(255,im[k].astype(int)+[30,24,14]).astype(np.uint8);return im,dc
# ------------------------------------------------ a small artery on the brain, cut along; it opens
def _wall():
    """flat strip: distance from the lumen edge -> colours, along y"""
    n=noise(H,W,1.6,3);n3=noise(H,W,6,4);d=Xg.astype(float);s=Yg.astype(float);im=np.zeros((H,W,3),np.uint8);p=(s/29)%1
    k=d<9;im[k]=ramp(np.clip(.62+.20*np.cos((p-.5)*6.28)+.04*n-.03*d,0,.99),hx('8a2c44 bc5058 e4847c f8b8a4 ffe2d2'),.7)[k];nu=(np.abs(p-.5)<.2)&(np.abs(d-5)<1.8);im[nu]=(110,44,112);im[d<1.6]=(255,232,220);im[(d>=8.5)&(d<10.5)]=(70,10,28)
    k=(d>=10.5)&(d<40);q=((s+np.sin(d*.3)*2)/13)%1;row=np.floor((s+np.sin(d*.3)*2)/13);v=.30+.48*np.sin(np.pi*q)**.8+.05*n-.004*(d-10);im[k]=ramp(np.clip(v,0,.99),hx('2c0612 5c1220 8c222e b83c3e da6656 f49c80'),.75)[k];im[k&(q<.08)]=(36,6,16);nu=k&(np.abs(d-24-6*np.sin(row*2.3))<4.5)&(np.abs(q-.5)<.17);im[nu]=(96,26,78)
    k=(d>=40)&(d<52);im[k]=ramp(np.clip(.5+.25*np.sin(d*.9+2*np.sin(s*.05)+n3)+.05*n,0,.99),hx('5a3a2c 906444 c4986a e8c89a'),.75)[k];im[(d>=52)&(d<54)]=(26,10,18);return im
WALL=_wall()
def _br():
    n=noise(H,W,1,5);n3=noise(H,W,8,6);im=ramp(np.clip(.48+.10*n3+.08*n,0,.99),hx('7a3040 a84c58 cc7470 e89e8c f8c4ae'),.85);r=np.random.default_rng(8)
    for i in range(58):
        x,y=int(r.integers(0,W)),int(r.integers(0,H));R_=r.uniform(4,7);P=[]
        for j in range(5):
            a=j*1.257+r.uniform(-.3,.3);L=r.uniform(12,26);cv2.polylines(im,[np.round(bez([(x,y),(x+L*.5*math.cos(a),y+L*.5*math.sin(a)),(x+L*math.cos(a+.4),y+L*math.sin(a+.4))],8)).astype(np.int32)],False,(120,64,130),2 if j<2 else 1)
        _b(im,x,y,R_,hx('4a2464 7a4694 aa74be d8b0e2 f8e8fc'),(40,14,46));cv2.circle(im,(x,y),2,(50,20,70),-1)
    return im
from kit import _b
BRT=_br();LUMc=hx('1c0208 38060e 5a0c16 7e1620 a02a2c')
def co2(im,x,y,a=0.,s=1.):
    """one carbon, two oxygens in a line"""
    dx,dy=math.cos(a)*5.2*s,math.sin(a)*5.2*s
    for sg in(-1,1):_b(im,x+sg*dx,y+sg*dy,3.9*s,hx('5a0a10 a81e22 ee4a40 ff9a80 ffe4d8'),(30,4,8))
    _b(im,x,y,4.3*s,hx('14141c 34343e 62626e 9c9ca8 e4e4ec'),(6,6,10))
_vr=np.random.default_rng(5);CELLS=[(_vr.uniform(-1,1),_vr.uniform(0,H+60),int(_vr.integers(8)),_vr.uniform(.85,1.2),_vr.uniform(0,6.3)) for _ in range(150)];COS=[(_vr.uniform(-.92,.92),_vr.uniform(0,H+40),_vr.uniform(0,6.3),_vr.uniform(.7,1.1)) for _ in range(64)]
def artery(t,hw,ncells,nco,trav,push=0.):
    """hw lumen half width in px"""
    wv=4*np.sin(Yg/43.)+2*np.sin(Yg/21.+1);d=np.abs(Xg-150-wv)-hw;im=BRT.copy();k=(d>=0)&(d<54);im[k]=WALL[Yg.astype(int)[k],np.clip(d[k]*(1+.35*(hw-34)/50),0,53).astype(int)];sh=(d>=54)&(d<62)&(BB<.5);im[sh]=(im[sh]*.5).astype(np.uint8)
    k=d<0;u=(Xg-150-wv)/hw;v=.72-.42*u*u+.05*np.sin(Yg*.05+t)-.08*u;im[k]=ramp(np.clip(v,0,.99),LUMc,.9)[k]
    for i,(a,y0,q,s,ph) in enumerate(CELLS[:int(ncells)]):
        y=H+30-((y0+trav*s*(1-.35*a*a))%(H+60));x=150+4*math.sin(y/43)+2*math.sin(y/21+1)+a*(hw-12);M.spr(im,RB[0][int(q+t*2+ph)%8],x,y)
    for i,(a,y0,ph,s) in enumerate(COS[:int(nco)]):
        y=H+20-((y0+trav*.8*s)%(H+40));x=150+4*math.sin(y/43)+2*math.sin(y/21+1)+a*(hw-7)+2*math.sin(t*3+ph);co2(im,x,y,ph+t*1.4,1.05)
    return im
# ------------------------------------------------ flip clock
def bigtxt(s,k,f=48):
    fo=VT(f);d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=fo))+2;I=Image.new('1',(w,f+4));ImageDraw.Draw(I).text((1,0),s,font=fo,fill=1);a=np.array(I);ys=np.flatnonzero(a.any(1));xs=np.flatnonzero(a.any(0));a=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];return np.kron(a,np.ones((k,k),bool)) if k>1 else a
_D={(c,k):bigtxt(c,k) for c in'0123456789' for k in(1,2,3)}
def leaf(im,x,y,w,h,c,q,k,nxt=None):
    """one flap: c old digit, nxt new digit, q 0..1 the flap falling"""
    pal=hx('0a0a12 16161f 24242e 34343e');g=(np.mgrid[0:h,0:w][0]/h);b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    def face(ch):
        z=pal[np.clip((1.2+1.4*(1-g)+b*.9).astype(int),0,3)].astype(np.uint8);m=_D[(ch,k)];a,e=(h-m.shape[0])//2,(w-m.shape[1])//2;z[a:a+m.shape[0],e:e+m.shape[1]][m]=(255,240,206);sh=np.zeros((h,w),bool);sh[a:a+m.shape[0],e:e+m.shape[1]]=m;lo=sh&(np.arange(h)[:,None]>h//2);z[lo]=(226,206,168);return z
    A=face(c);Bf=face(nxt if nxt is not None else c);hh=h//2;z=A.copy()
    if nxt is not None and q>0:
        z[:hh]=Bf[:hh]
        if q<.5:n=max(1,int(hh*(1-q*2)));z[hh-n:hh]=cv2.resize(A[:hh],(w,n),interpolation=0)
        else:n=max(1,int(hh*(q*2-1)));z[hh:]=A[hh:];z[hh:hh+n]=cv2.resize(Bf[hh:],(w,n),interpolation=0)
        if q>=1:z=Bf
    z[hh-1:hh+1]=(4,4,8);z[:1]=z[-1:]=(4,4,8);z[:,:1]=z[:,-1:]=(4,4,8);im[y:y+h,x:x+w]=z
def flip(im,x,y,old,new,q,k=3,body=True):
    """HH:MM; x,y top-left"""
    w,h={1:(17,30),2:(34,60),3:(48,92)}[k];g=k+1;cw=6*k//2+2;W_=4*w+3*g+cw+2*g
    if body:
        p=5*k if k<3 else 9;cv2.rectangle(im,(x-p+3,y-p+4),(x+W_+p+3,y+h+p+4),(6,4,12),-1);X0,Y0,X1,Y1=x-p,y-p,x+W_+p,y+h+p;v=.75-.45*(np.arange(Y1-Y0)/(Y1-Y0));z=HON[np.clip((v[:,None]*9+np.tile(B8+.5,((Y1-Y0)//8+1,(X1-X0)//8+1))[:Y1-Y0,:X1-X0]*.8).astype(int),0,8)];im[Y0:Y1,X0:X1]=z;cv2.rectangle(im,(X0,Y0),(X1-1,Y1-1),(24,12,10),2);cv2.rectangle(im,(x-3,y-3),(x+W_+2,y+h+2),(10,8,14),-1);cv2.line(im,(X0+4,Y0+3),(X1-6,Y0+3),(255,244,200),1)
    o=[c for c in old if c!=':'];n=[c for c in new if c!=':'];xx=x
    for i in range(4):
        leaf(im,xx,y,w,h,o[i],q if o[i]!=n[i] else 0,k,n[i] if o[i]!=n[i] else None);xx+=w+g
        if i==1:
            for yy in(h//3,2*h//3):im[y+yy-k//2:y+yy+k//2+2,xx+1:xx+1+k+1]=(255,214,120)
            xx+=cw+g
    return W_,h
