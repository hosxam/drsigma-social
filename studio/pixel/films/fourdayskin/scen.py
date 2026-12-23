"""outside pictures: the terrazzo table with two arms, close-ups, the man, microscope, props"""
from towers import *
import towers as TW,facea as FA
FA.LA=D_+'a/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
TEAL=(20,150,138);SUNF=(230,160,30);VIOL=(96,78,200)
AR=pk('arms');PR=pk('props');OL=(26,18,40)
def _terr(seed,base,chips):
    v=.55+.10*noise(H,W,30,seed)+.05*noise(H,W,1.0,seed+1)+.10*(1-Y_/H);im=ramp(np.clip(v,0,.99),hx(base),.9);r=np.random.default_rng(seed)
    for i in range(330):
        x,y=r.uniform(0,W),r.uniform(0,H);R=r.uniform(2,9)*(.6+.8*(r.uniform()<.3));n=int(r.integers(5,8));a=np.sort(r.uniform(0,6.28,n));q=np.round(np.stack([x+R*np.cos(a)*r.uniform(.6,1.1,n),y+R*.8*np.sin(a)*r.uniform(.6,1.1,n)],1)).astype(np.int32);c=np.array(chips[int(r.integers(len(chips)))]);cv2.fillPoly(im,[q],tuple(int(z) for z in c));
        if R>4:cv2.polylines(im,[q],True,tuple(int(z*.72) for z in c),1);cv2.line(im,tuple(int(z) for z in q[0]),tuple(int(z) for z in q[1]),tuple(int(min(255,z*1.18+14)) for z in c),1)
    return im
HXC=lambda s:[tuple(int(c) for c in z) for z in hx(s)]
TER=_terr(5,'b4c6c4 c8d8d2 d9e6de e8f1e8 f4f8f0',HXC('e88a78 f0b85c 4c9c94 7c70c8 f6f6f2 3e5a7a e9b0b4 9ec8a8'))
DRK=_terr(9,'141a3c 1a2248 222c58 2c386a 38467e',HXC('e88a78 f0b85c 4cb0a4 8c80dc e6e6f2 5a7aa8 b46ca0'))
def past(im,a,m,x,y,sh=(9,12),f=.62):
    h,w=m.shape
    if sh:
        x0,y0=x+sh[0],y+sh[1];a0,b0,c0,d0=max(0,y0),min(H,y0+h),max(0,x0),min(W,x0+w)
        if a0<b0 and c0<d0:q=im[a0:b0,c0:d0];k=m[a0-y0:b0-y0,c0-x0:d0-x0];q[k]=(q[k]*np.array([f,f,min(1,f*1.12)])).astype(np.uint8)
    a0,b0,c0,d0=max(0,y),min(H,y+h),max(0,x),min(W,x+w)
    if a0<b0 and c0<d0:q=im[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x];q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
# shine that glides over things so that nothing is ever still
def light(im,t):
    u=(X_*.8+Y_*.45-t*46)%360;k=(u<26)&(BMW<.30);im[k]=np.minimum(255,im[k].astype(int)+14).astype(np.uint8)
def motes(im,t,n=16,col=(255,255,255),s=5):
    r=np.random.default_rng(s)
    for i in range(n):
        x=(r.uniform(0,W)+t*r.uniform(3,9)+6*math.sin(t*1.1+i))%W;y=(r.uniform(0,H)-t*r.uniform(5,13))%H
        if math.sin(t*2.2+i*1.9)>-.4:im[int(y):int(y)+1+i%2,int(x):int(x)+1+(i+1)%2]=col
_x=lambda m:np.flatnonzero(m[40:].any(0));DXY=40-int(_x(AR['you']['m']).min());DXH=260-int(_x(AR['himm']).max())
def arms(t,k=0.,bump=0.,you=0.):
    """k 0..9 state of his plaque; bump 0..1 elbows move to touch"""
    im=TER.copy();light(im,t);b=1.2*math.sin(t*1.7);dx=int(round(10*bump));i=int(np.clip(round(k),0,9))
    past(im,AR['you']['im'],AR['you']['m'],DXY+dx,int(round(40+b)));past(im,AR['him'][i],AR['himm'],DXH-dx,int(round(40-1.2*math.sin(t*1.7+1.1))));motes(im,t);return im
YE=(100,238);HE=(200,238)
def close(t,k,which='him'):
    im=TER.copy();light(im,t);y=int(round(1.4*math.sin(t*1.6)));f=int(np.clip(round(k),0,9))
    past(im,AR['cl'][f] if which=='him' else AR['ycl'],AR['clm'] if which=='him' else AR['yclm'],0,y,(12,14));return im
PC_=(168,236)
def edgetrace(im,u,t):
    sd=AR['clsd'];an=(np.arctan2(Y_-PC_[1],X_-PC_[0])+np.pi*2.5)%(2*np.pi)/(2*np.pi);k=(np.abs(sd)<.022)&(an<u);im[k]=(255,250,210);k2=(np.abs(sd)<.040)&(np.abs(sd)>=.022)&(an<u);im[k2]=(110,20,40)
    a=u*2*np.pi-np.pi*.5
    if u<1:
        q=np.abs(((an-u+.5)%1)-.5)<.012;z=q&(np.abs(sd)<.05)
        if z.any():yy,xx=np.nonzero(z);x,y=int(xx.mean()),int(yy.mean());cv2.circle(im,(x,y),8,(255,240,150),2);cv2.circle(im,(x,y),4,(255,255,255),-1)
def cream(im,u,t,fade=0.,c=PC_,s=1.,col='white'):
    """squiggle of cream, u 0..1 squeezed out"""
    if u<=0:return None
    q=np.array([(c[0]+s*(-46+92*i/60),c[1]+s*(26*math.sin(i*.52)+ -4+ i*.10)) for i in range(61)]);n=max(2,int(u*60)+1);p=[np.round(q[:n]).astype(np.int32)];L=np.zeros((H,W),np.uint8)
    def dl(w,cc,o=(0,0)):
        L[:]=0;cv2.polylines(L,[p[0]+np.array(o,np.int32)],False,1,max(1,int(w*s)));k=(L>0)&(BMW>fade);im[k]=cc
    dl(19,(120,90,110),(2,3));dl(17,(110,100,130));dl(14,(222,226,236));dl(10,(246,247,250),(-1,-1));dl(3,(255,255,255),(-2,-4));return tuple(q[n-1])
def ring(im,x,y,r,t,col=(255,240,190)):
    q=(t*1.3)%1
    for a in(q,(q+.5)%1):cv2.circle(im,(int(x),int(y)),int(r*(.75+.6*a)),(60,20,40),3);cv2.circle(im,(int(x),int(y)),int(r*(.75+.6*a)),col,2 if a<.6 else 1)
def prop(im,n,x,y,sc=1.,rot=0.):
    d=PR[n] if isinstance(n,str) else n;q=im.copy();k=put(q,d['im'],d['m'],x+8,y+11,sc,rot);im[k]=(im[k]*.62).astype(np.uint8);put(im,d['im'],d['m'],x,y,sc,rot)
def cal(v,x,y,head,big,col=(224,60,70),q=9.,pg=0.,w=62):
    """tear-off calendar leaf on the screen. q: seconds since it popped up; pg 0..1 page flying off"""
    if q<=0:return
    h=int(54*ss(q,0,.12)) or 1;y0=y+(54-h)//2;v[y0+4:y0+h+4,x+4:x+w+4]=(60,60,84);v[y0-2:y0+h+2,x-2:x+w+2]=OL;v[y0:y0+h,x:x+w]=(250,246,232)
    if h>50:
        v[y:y+16,x:x+w]=col;v[y+16:y+18,x:x+w]=OL;txt(v,(x+w//2,y+8),head,SK,(255,250,236),'mm')
        for i in(12,w-13):v[y-5:y+4,x+i:x+i+3]=OL;v[y-4:y+3,x+i+1]=(220,224,232)
        txt(v,(x+w//2+1,y+36),big,VT(32),(28,20,40),'mm')
        if 0<pg<1:
            Q=np.array([(x,y+18),(x+w,y+18),(x+w+20*pg,y+52-40*pg),(x+14*pg,y+52-46*pg)],np.int32);cv2.fillPoly(v,[Q],(228,222,206));cv2.polylines(v,[Q],True,OL,1)
def tag(v,x,y,s,q=9.,col=TEAL):
    if q<=0:return
    d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+12;u=ss(q,0,.12);h=max(2,int(28*u));y0=y+(28-h)//2;x=int(cl(x,14,VW-14-w));v[y0+3:y0+h+3,x+3:x+w+3]=(14,12,20);v[y0-1:y0+h+1,x-1:x+w+1]=OL;v[y0:y0+h,x:x+w]=(246,241,226)
    if u>.95:v[y+25:y+28,x:x+w]=col;txt(v,(x+w//2,y+12),s,VT(32),(22,18,30),'mm')
def tick(v,x,y,q,s=1.):
    if q<=0:return
    k=1+.5*max(0,1-q/.12);p=[(x-9*s*k,y),(x-2*s*k,y+8*s*k),(x+11*s*k,y-9*s*k)];p=[np.round(np.array(p)).astype(np.int32)]
    for w,c in((9,OL),(5,(60,200,130)),(2,(190,255,214))):cv2.polylines(v,p,False,c,w)
# ---- the man
FA.PAL['Z']=dict(SK=hx('3a1618 5e261f 86402e aa5c40 c67a56 da976e e8b088 f2c8a4 f9dcc0 ffeeda'),LIP=hx('3a1214 6a2a2a 943f3a b85a50 d0786a e49a8a f4bcac'),IR=hx('140a04 2a180a 462a12 684018 8a5a24 ae7e40 d0a468'),BR=hx('08060a 141016 241c26 3a2e3a 584a56'))
HEAD=FA.Man('head','Z');BUST=FA.Man('bust','Z')
def _room():
    v=.52+.10*noise(H,W,30,2)+.10*(1-Y_/H);im=ramp(np.clip(v,0,.99),hx('74a8a8 8cbcb8 a4cec6 bce0d4 d4eee2'),.9);u=(X_*.9+Y_*.55)
    for a,b in((210,268),(286,344)):k=(u>a)&(u<b)&(BMW<.62)&(Y_<470);im[k]=np.clip(im[k].astype(int)+np.array([34,28,6]),0,255).astype(np.uint8)
    k=Y_>470;im[k]=ramp(np.clip(.5+.12*noise(H,W,2,4),0,.99),hx('5a4a8a 7462a4 9280be b0a0d4'),.9)[k];im[(Y_>468)&(Y_<472)]=(60,40,90);return im
ROOM=_room();ROOMB=ramp(np.clip(.5+.16*noise(H,W,40,7)+.12*(1-Y_/H),0,.99),hx('74a8a8 8cbcb8 a4cec6 bce0d4 d4eee2 eaf8f0'),.9)
def man(t,M_,dy=0,**k):
    im=ROOMB.copy();light(im,t);a=M_.face(**k);x=(W-M_.w)//2;y=int(round(dy+1.6*math.sin(t*1.8)));past(im,a,M_.m,x,y,(12,8),.72);return im,(lambda mx,my:(M_.px(mx,my)[0]+x,M_.px(mx,my)[1]+y))
def blink(t):q=(t+.9)%2.7;return 1-.95*max(0,1-abs(q-.1)/.09)
BD=PR['body'];BH,BW=BD['m'].shape
_bbg=cv2.resize(ROOM,(BW,BH),interpolation=0)
def bodyv(t,cx,cy,z,on):
    """on: dict spot->seconds since it lit"""
    im=_bbg.copy();m=BD['m'];s=np.roll(m,(10,14),(0,1))&~m;im[s]=(im[s]*.74).astype(np.uint8);im[m]=BD['im'][m]
    if on.get('s',-1)>0:k=BD['hair']&(np.tile(B8+.5,(BH//8+1,BW//8+1))[:BH,:BW]<.62+.18*math.sin(t*8));im[k]=np.clip(im[k]*.35+np.array([255,150,140])*.65,0,255).astype(np.uint8)
    for n,q in on.items():
        if q<=0:continue
        for p in (('eL','eR') if n=='e' else ('kL','kR') if n=='k' else ('s',)):
            x,y=BD['pts'][p];r=(44 if n=='s' else 30)*(1+.9*max(0,1-q/.18));cv2.circle(im,(int(x),int(y)),int(r+2*math.sin(t*7)),(70,20,50),5);cv2.circle(im,(int(x),int(y)),int(r+2*math.sin(t*7)),(255,236,150),3)
    w,h=VW/z,VH/z;cx=cl(cx,w/2,BW-w/2);cy=cl(cy,h/2,BH-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ---- microscope: flakes of scale under the lens, clean cells and nothing else
def _mic():
    a,_,_=cells(420,420,34,30,hx('6a9a86 86b49c a2ccb2 bfe0c8 d8f0dc eefaee'),(70,120,104),21,nuc=None);b,_,_=cells(420,420,40,34,hx('6a9a86 86b49c a2ccb2 bfe0c8 d8f0dc eefaee'),(84,136,118),4,nuc=None,rot=.6);return ((a.astype(int)*3+b*2)//5).astype(np.uint8)
MIC=_mic();_RR=np.hypot(X_-150,Y_-232)
def micro_(t):
    im=DRK.copy();dx,dy=int(60+18*math.sin(t*1.1)),int(4+18*math.cos(t*.9));sub=np.zeros_like(im);sub[22:442,:]=MIC[:,dx:dx+W] if MIC.shape[1]>=dx+W else np.pad(MIC[:,dx:],((0,0),(0,dx+W-MIC.shape[1]),(0,0)),mode='edge')
    k=_RR<122;im[k]=sub[k];k=(_RR<122)&(_RR>100)&(BMW<(_RR-100)/26);im[k]=(im[k]*.6).astype(np.uint8)
    for a,b,c in((122,126,(12,12,26)),(126,140,(92,98,128)),(127,131,(206,212,232)),(140,143,(12,12,26))):im[(_RR>=a)&(_RR<b)]=c
    cv2.line(im,(150,112),(150,134),(20,40,50),1);cv2.line(im,(150,330),(150,352),(20,40,50),1)
    for i in range(7):
        x=150+80*math.sin(t*.5+i*2.1);y=232+76*math.cos(t*.43+i*1.7);cv2.circle(im,(int(x),int(y)),4+i%3,(120,170,150),1)
    return im
# ---- one finished and one unfinished cell, big
BIG_H=[cellspr(166,17,PAL[3],(96,56,50),v,0,None,0,2.,.02) for v in range(3)];BIG_P=cellspr(150,118,PAP[1],(60,10,34),3,.58,NPp,0,2.7)
def two(t,q):
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.5+.12*noise_a,0,.99),hx('8cc4bc a6d6ca c0e6d8 dcf4e8'),.9);k=Y_>232;im[k]=ramp(np.clip(.45+.14*noise_a,0,.99),hx('5a1c50 7a2a62 9c3c74 b85684'),.9)[k];im[(Y_>230)&(Y_<235)]=OL
    for i in range(5):stamp(im,BIG_H[i%3],150+(i%2*2-1)*9+2*math.sin(t*2+i),124+i*15+1.5*math.sin(t*2.3+i))
    s=1+.02*math.sin(t*6);a,m=BIG_P;put(im,a,m,158+1.5*math.sin(t*3),306+2*math.sin(t*2.6),s*.86);return im
noise_a=noise(H,W,18,3)

def hud(v,t,s,col,w=150):
    x=(VW-w)//2;y=34;v[y+3:y+39,x+3:x+w+3]=(14,12,20);v[y:y+36,x:x+w]=(20,22,46);v[y:y+2,x:x+w]=col;v[y+34:y+36,x:x+w]=(60,64,104);txt(v,(x+10,y+18),'CELL AGE',SK,(180,190,226),'lm');txt(v,(x+w-9,y+18),s,VT(32),col,'rm')
