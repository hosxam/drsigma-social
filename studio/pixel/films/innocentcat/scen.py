"""pieces shared by the scenes: sprites, the wall between mother and baby, the kitchen, the garden bed"""
import sys;sys.path[:0]=['/home/claude/px/vid/innocentcat','/home/claude/px']
from kit import *
import kit;_b=kit._b
from common import arr,tick,ring,spline
A_='/home/claude/px/vid/innocentcat/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
HM_,MT,MI,CT,RB_,FT,LF,AN,GH=[ld(n) for n in('home','meat','micro','cat','rbc','fet','leaf','anat','ghost')]
RM,RM2=ld('room')['im'],ld('room2')['im'];HS,HSIT,MAN,FACE=ld('stand'),ld('sit'),ld('man'),ld('face')
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
MINT=(70,204,196);GO=(255,196,84);OKG=(96,220,130)
def sp(im,q,x,y,sc=1.,rot=0.,al=None,mul=None,sh=0):
    """rgba sprite, centre at x,y"""
    a,m=q[...,:3],q[...,3]>0;h,w=m.shape
    if sc==1. and rot==0:
        x0,y0=int(round(x-w/2)),int(round(y-h/2));aa=a;mm=m
    else:
        s=int(math.ceil(math.hypot(h,w)*sc))+2;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=s/2-w/2;A[1,2]+=s/2-h/2;aa=cv2.warpAffine(a,A,(s,s),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(s,s),flags=0)>0;h=w=s;x0,y0=int(round(x-s/2)),int(round(y-s/2))
    ya,yb,xa,xb=max(0,y0),min(im.shape[0],y0+h),max(0,x0),min(im.shape[1],x0+w)
    if ya>=yb or xa>=xb:return
    S_=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=mm[S_]
    if al is not None and al<1:k=k&(BB[ya%8:ya%8+yb-ya,xa%8:xa%8+xb-xa]<al)
    p=aa[S_][k];im[D][k]=p if mul is None else u8(p*np.array(mul))
def shadow(im,x,y,rx,ry,d=.5):k=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(BB<.75);im[k]=u8(im[k]*d)
def rbc(im,x,y,r,i,mul=None):q,m=RB_[r][i%6];sp(im,np.dstack([q,m*255]).astype(np.uint8),x,y,mul=mul)
R0=np.random.default_rng(3)
# ------------------------------------------------ the wall between mother and baby
BLD=hx('14020e 2c0616 4a0a20 6c122a 8e1c34 b02e40 cc4a50');AMN=hx('080a24 0e1640 182660 26408a 3c62ae 6090ca 98c4e0 d8f0f0');CEL=hx('2c0c34 4e1a52 7a2e70 a4488a c86a9e e290b2 f4bac8 fee2e0')
WT,WB=226,306                                   # top and bottom of the wall
def _wall(gate):
    im=np.zeros((H,W,3),np.uint8);v=.30+.10*nz(16,3,2)+.05*nz(4,5,3)+.30*np.exp(-(((X-90)/150)**2+((Y-70)/110)**2))-.0009*(Y-40)
    a=ramp(np.clip(v,0,.99),BLD,.9);im[:]=a
    g=np.exp(-(((X-150)/120)**2+((Y-400)/90)**2));a=ramp(np.clip(.14+.46*g+.05*nz(20,8,2),0,.99),AMN,.9);k=Y>WB;im[k]=a[k]
    c=cells(H,W,46,40,CEL,(34,8,40),11)
    c=c[0] if isinstance(c,tuple) else c
    r=np.random.default_rng(5);top=WT+5*np.sin(X/21.)+3*np.sin(X/9.+1);k=(Y>top)&(Y<WB);im[k]=c[k]
    # nuclei
    for j,(y0,o) in enumerate(((248,10),(286,34))):
        for i in range(-1,8):
            x=int(o+i*46+r.uniform(-5,5));y=int(y0+r.uniform(-3,3));cv2.ellipse(im,(x,y),(11,8),8,0,360,(40,10,52),-1);cv2.ellipse(im,(x,y),(9,6),8,0,360,(104,54,150),-1);cv2.ellipse(im,(x-2,y-2),(5,3),8,0,360,(160,108,200),-1);cv2.circle(im,(x+2,y+1),2,(56,20,86),-1)
    k=(Y>top-1)&(Y<top+4);im[k&(BB<.7)]=(255,214,214)
    for x in range(2,W,5):                        # brush border on the blood side
        t0=int(top[0,x]);h=9+int(3*math.sin(x*.7));cv2.line(im,(x,t0),(x,t0-h),(60,16,60),3);cv2.line(im,(x,t0),(x,t0-h),(226,136,176),1);im[t0-h-1:t0-h+1,x:x+2]=(255,226,226)
    k=(Y>=WB-1)&(Y<WB+3);im[k]=(255,206,140);k=(Y>=WB+3)&(Y<WB+5);im[k]=(60,16,40)
    if gate:
        for th,cc in((34,(24,8,24)),(31,(150,92,24)),(27,(238,184,70)),(24,(255,232,150)),(22,(24,8,24))):
            cv2.ellipse(im,(150,250),(th,th),0,180,360,cc,-1);cv2.rectangle(im,(150-th,250),(150+th,WB+4),cc,-1)
        q=(((X-150)**2+(Y-250)**2<21**2)|((np.abs(X-150)<21)&(Y>=250)&(Y<WB+5)));a=ramp(np.clip(.12+.55*np.clip((Y-240)/80,0,1)+.05*nz(6,2),0,.99),AMN,.9);im[q]=a[q]
        for i in range(5):
            y=258+i*11
            for s in(-1,1):im[y:y+1,150+s*28-3:150+s*28+3]=(120,70,20)
    return im
WALLG=_wall(True)
RCS=[(R0.uniform(0,1),R0.uniform(40,205),R0.uniform(.5,1.3),int(R0.integers(6)),[8,10,12,14][R0.integers(4)]) for _ in range(26)]
def blood(im,t,sp_=1.,n=26,y1=205):
    for u,y,v,i,r in RCS[:n]:x=((u*360+t*46*v*sp_)%370)-35;rbc(im,x,y*y1/205.+4*math.sin(t*1.3+u*9),r,i+int(t*2+u*6),(.82,.72,.80))
def grille(im,up):
    """barred gate, up 0 shut .. 1 raised"""
    o=int(62*up);yb=WB+2-o
    for x in range(132,170,9):
        y0=236
        if yb>y0:im[y0:yb,x-2:x+3]=(30,16,20);im[y0:yb,x-1:x+2]=(214,222,236);im[y0:yb,x+1:x+2]=(110,120,150);cv2.circle(im,(x,yb),2,(214,222,236),-1)
    for y in range(250,310,14):
        y-=o
        if y>238:im[y-2:y+3,130:171]=(30,16,20);im[y-1:y+1,130:171]=(190,200,220)
def baby(im,t,y=398,al=1.,sc=.92):
    i=int(3+2.99*math.sin(t*1.1))%6;q=FT['small'][i];h=np.exp(-(((X-150)/110)**2+((Y-y)/44)**2));k=BB<h*.40;im[k]=u8(im[k]*.8+np.array([70,52,24]))
    sp(im,q,150+2*math.sin(t*.8),y+2*math.sin(t*1.2),1.,0,None,(.74,.74,.98))
TOPY=lambda x:WT+5*math.sin(x/21.)+3*math.sin(x/9.+1)
GX=[36,84,216,264]
def crescent(im,x,y,ang,sz='sm',mul=None,al=None):
    q=MI[sz][int(round((ang%360)/30))%12];sp(im,q,x,y,al=al,mul=mul)
def frame_pic(im,x,y,rot=0.,s=1.):
    """the framed portrait the guards know"""
    w,h=54,60;a=np.zeros((h+4,w+4,4),np.uint8);a[...,3]=255;a[...,:3]=(26,14,20);a[2:-2,2:-2,:3]=(222,164,58);a[3:5,3:-3,:3]=(255,232,150);a[3:-3,3:5,:3]=(255,232,150);a[8:-8,8:-8,:3]=(26,14,20);a[9:-9,9:-9,:3]=(236,222,190);b=a[...,:3].copy();sp2=MI['mid'][0];q=sp2;hh,ww=q.shape[:2];oy,ox=(h+4-hh)//2,(w+4-ww)//2
    m=q[...,3]>0;ys,xs=np.nonzero(m);cy,cx=int((ys.min()+ys.max())/2),int((xs.min()+xs.max())/2)
    for yy,xx in zip(ys,xs):
        Y0,X0=yy-cy+(h+4)//2,xx-cx+(w+4)//2
        if 9<=Y0<h-5 and 9<=X0<w-5:a[Y0,X0,:3]=q[yy,xx,:3]
    sp(im,a,x,y,s,rot)
# ------------------------------------------------ garden bed, kitchen wall, tiled corner
def _soil():
    v=.36+.06*nz(9,3,1.6)+.09*nz(2.6,4)+.06*nz(1.,5)-.10*np.sin((Y+.12*X)/19.);im=ramp(np.clip(v,0,.99),hx('140808 2a120e 432016 603220 80482c a0643e c08858 dcb084'),.8).astype(np.uint8);r=np.random.default_rng(2)
    for i in range(70):
        x,y,q=int(r.uniform(0,W)),int(r.uniform(0,H)),r.integers(2,6);cv2.ellipse(im,(x,y),(int(q),int(q*.7)),0,0,360,(26,10,10),-1);c=[(150,130,130),(116,84,66),(180,160,150)][i%3];cv2.ellipse(im,(x-1,y-1),(int(q-1),max(1,int(q*.7)-1)),0,0,360,c,-1)
    return im
SOIL=_soil()
def _tiles(pal,sz,y1,cp,sz2=None):
    """tiled wall over a worktop starting at y1"""
    u=X%sz;w=Y%sz;v=.60+.03*nz(26,3)+.012*nz(2,8)+.22*np.exp(-(((X-70)/130)**2+((Y-90)/130)**2))-.16*(Y/H);r=np.random.default_rng(4).uniform(-.05,.05,(40,40));v=v+r[(Y//sz).astype(int),(X//sz).astype(int)]
    v=np.where((u<2)|(w<2),v-.26,v);v=np.where(((u>=2)&(u<4))|((w>=2)&(w<4)),v+.12,v);im=ramp(np.clip(v,0,.99),pal,.8).astype(np.uint8);k=Y>y1
    c=.60-.0012*(Y-y1)+.05*nz(3,9,6)+.16*np.exp(-(((X-90)/120)**2+((Y-y1-30)/60)**2));a=ramp(np.clip(c,0,.99),cp,.8);im[k]=a[k];k=(Y>y1)&(Y<y1+4);im[k]=cp[-1];k=(Y>y1-7)&(Y<=y1);im[k]=u8(im[k]*.6);return im
KIT=_tiles(hx('102a3a 1c4a5a 2e6e7a 4a9298 74b4b0 a4d2c6 d2ecdc f4fcf0'),38,352,hx('4a2a3a 7a4a52 a8706c cc9a86 e8c4a4 f8e4c8 fffaf0'))
UTL=_tiles(hx('3a1c44 5a2e62 824a82 a86c9e c894b8 e2bcd0 f4dee4 fffafa'),46,402,hx('1c2440 2e3c62 4a5c88 6c82aa 96aac8 c4d2e2 f0f6fa'))
COOK=_tiles(hx('4a1c10 74301a a04c28 c87040 e29a62 f4c492 fce6c4 fffaea'),38,330,hx('14141e 242432 383a4c 545a70 7c869c acb8c8 e0e8ee'))
CLIN=_tiles(hx('0a1c3a 12305a 1e4a80 3468a4 588cc2 88b2da bcd8ee eef8fc'),52,372,hx('2a3448 4a5870 7484a0 a0b0c8 c8d4e2 e8f0f6 ffffff'))
def _glove():
    g=(HA.astype(float)@np.array([.3,.59,.11]))/255.;hh,ww=g.shape;a=ramp(np.clip(g*1.25-.02,0,.99),hx('061a3e 0c3270 1650a4 2478d0 48a4ec 88ccfa c4e8ff ffffff'),.5) if (hh,ww)==(H,W) else None
    if a is None:
        p=hx('061a3e 0c3270 1650a4 2478d0 48a4ec 88ccfa c4e8ff ffffff');b=np.tile(B8+.5,(hh//8+1,ww//8+1))[:hh,:ww];a=p[np.clip(np.floor(np.clip(g*.98-.14,0,.99)*8+(b-.5)*.5),0,7).astype(int)]
    ys,xs=np.nonzero(HMk);q=np.dstack([a,HMk*255]).astype(np.uint8)[ys.min():ys.max()+1,xs.min():xs.max()+1];return q
GLV=_glove();GLM=GLV[:,::-1].copy()
def lens(im,x,y,r,draw):
    """round magnifier showing what is inside"""
    k=(X-x)**2+(Y-y)**2<r*r;b=ramp(np.clip(.30+.30*np.exp(-(((X-x+r*.4)/r)**2+((Y-y+r*.4)/r)**2))+.05*nz(3,6),0,.99),hx('0c1826 16324a 24566e 3c8494 70b8b8 c0e8dc'),.8);t_=im.copy();t_[k]=b[k];draw(t_);im[k]=t_[k]
    cv2.circle(im,(int(x),int(y)),int(r)+2,(24,12,24),6);cv2.circle(im,(int(x),int(y)),int(r)+2,(255,206,96),3);cv2.ellipse(im,(int(x),int(y)),(int(r)+2,int(r)+2),0,190,260,(255,246,206),2)
def chipx(v,x,y,s,col,ink=(20,16,30)):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+12;x0=int(x-w/2);y=int(y);v[max(0,y-2):y+30,max(0,x0-2):x0+w+2]=(16,14,24);v[max(0,y):y+28,max(0,x0):x0+w]=col;txt(v,(int(x)+1,y+14),s,VT(32),ink,'mm')
