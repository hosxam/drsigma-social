from scen2 import *
from scen2 import _NB,_PN
from oldman import Man as Old
OLD=Old('head');XRY=pk('xray')
_WB=rp(np.clip(.34+.08*_NB+.24*np.exp(-((X-60)**2+(Y-120)**2)/16000),0,.99),'100c16 1c1622 2c222e 40323c 58464c 74605c')
def oldface(t,dy=0,**k):
    im=_WB.copy();a=OLD.draw(**k);put(im,a,OLD.m,150,258+dy);return im
def sweat(im,t,n=9):
    r=np.random.default_rng(6)
    for i in range(n):
        x=r.uniform(100,200);y0=r.uniform(168,196);u=(t*.5+r.uniform())%1;y=y0+26*u;cv2.circle(im,(int(x),int(y)),3,(30,70,110),-1);cv2.circle(im,(int(x),int(y)),2,(150,214,244),-1);im[int(y)-1,int(x)-1]=(255,255,255)
def thermo(v,x,y,k,h=150):
    """tall thermometer, k 0..1"""
    cv2.rectangle(v,(x-9,y-3),(x+9,y+h+2),(8,8,16),-1);cv2.circle(v,(x,y+h+8),15,(8,8,16),-1);cv2.rectangle(v,(x-7,y-1),(x+7,y+h),(226,236,240),-1);cv2.circle(v,(x,y+h+8),13,(226,236,240),-1);cv2.rectangle(v,(x-3,y+4),(x+3,y+h),(60,40,54),-1);cv2.circle(v,(x,y+h+8),10,(214,30,48),-1);yy=int(lp(y+h,y+12,k));cv2.rectangle(v,(x-3,yy),(x+3,y+h+4),(236,44,60),-1);cv2.line(v,(x-2,yy),(x-2,y+h),(255,150,150),1);cv2.circle(v,(x-4,y+h+4),3,(255,180,180),-1)
    for i in range(9):cv2.line(v,(x+4,y+10+i*16),(x+7,y+10+i*16),(60,60,80),1)
def xray(t,q=1.):
    im=np.full((H,W,3),(8,12,18),np.uint8);x=XRY['sick'];yy=int(lp(-10,H+10,q));im[:max(0,yy)]=x[:max(0,yy)]
    if 0<yy<H:im[max(0,yy-4):yy]=(220,244,255)
    return im
CP=(hx('0a3a5c 12608c 2a90bc 62c0dc b4ecf6 ffffff'),hx('6a5a40 a8946a dcc898 f8ecc8 ffffff ffffff'))
def capsule(im,x,y,L,r,ang):
    c,s=math.cos(ang),math.sin(ang);U=(X-x)*c+(Y-y)*s;V=-(X-x)*s+(Y-y)*c;d=np.hypot(np.maximum(np.abs(U)-L,0),V);im[(d<r+2)]=(8,12,28);k=d<r;v=np.clip(.56-.42*V/r-.10*(V/r)**2,0,.99)
    for sd,p in((-1,CP[0]),(1,CP[1])):
        q=k&(U*sd>0);im[q]=rp(v,p)[q]
    im[k&(np.abs(U)<1)]=(30,60,80);im[k&(np.abs(V+r*.45)<1.3)&(np.abs(U)<L*.8)]=(255,255,255)
def vcard(im,t,q,ticks,y0=112):
    """vaccine card on a table"""
    x0,x1,y1=44,256,y0+196;dy=int(lp(420,0,ss(q,0,.18)));y0+=dy;y1+=dy;cv2.rectangle(im,(x0+6,y0+7),(x1+6,y1+7),(8,8,16),-1);cv2.rectangle(im,(x0,y0),(x1,y1),(240,236,220),-1);cv2.rectangle(im,(x0,y0),(x1,y0+34),(28,110,120),-1);cv2.rectangle(im,(x0,y0),(x1,y0+4),(80,180,180),-1);cv2.rectangle(im,(x0,y0),(x1,y1),(14,14,26),2)
    if y0<420:
        txt(im,(150,y0+19),'VACCINES',VT(32),(240,250,244),'mm')
        for i,s in enumerate(('FLU','PNEUMOCOCCAL')):
            y=y0+56+i*62;cv2.line(im,(x0+12,y+42),(x1-12,y+42),(170,166,150),1);cv2.rectangle(im,(x0+12,y+4),(x0+38,y+30),(250,250,244),-1);cv2.rectangle(im,(x0+12,y+4),(x0+38,y+30),(60,60,80),2);txt(im,(x0+48,y+17),s,VT(32),(34,32,48),'lm')
            k=ticks-i
            if k>0:
                P=[(x0+16,y+16),(x0+23,y+25),(x0+42,y-2)];pl(im,P[:2] if k<.4 else P,(12,60,50),7);pl(im,P[:2] if k<.4 else P,(40,190,130),4)
_TB=rp(np.clip(.44+.10*np.sin(Y/9+2.2*noise(H,W,(20),5,2.))+.05*noise(H,W,1.2,6,9.)-.0004*Y,0,.99),'1a0e14 301a1e 4a2a28 683e34 885644 a87458')
def desk():return _TB.copy()
def clump(im,x,y,r,t,rot=0.):
    """a sticky lump: slime, dust and germs"""
    for i,(a,q,s) in enumerate(((0,.0,1.),(1.,.62,.62),(2.4,.66,.56),(3.7,.60,.66),(5.2,.70,.54))):pass
    n=int(r*1.9);x0,x1,y0,y1=max(0,int(x-n)),min(W,int(x+n)),max(0,int(y-n)),min(H,int(y+n))
    if x1<=x0 or y1<=y0:return
    dx,dy=X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y;th=np.arctan2(dy,dx)-rot;R=r*(1+.13*np.sin(3*th+1)+.09*np.sin(5*th+t*4)+.05*np.sin(8*th));d=np.hypot(dx,dy)/R;p=im[y0:y1,x0:x1];b=BT[y0:y1,x0:x1];p[(d>=1)&(d<1+2.4/r)]=(20,28,10);k=d<1;v=.52+.32*(-dx*.5-dy*.75)/r+.24*(np.sqrt(np.clip(1-d*d,0,1))-.6)+1.0*(_PN[y0:y1,x0:x1]-.46);p[k]=rp(np.clip(v,0,.99),'26300e 4c5c1a 7c8e2c aebc4e d8e084 f8fac8',.8,b)[k]
    g=np.random.default_rng(8)
    for i in range(12):a,q=g.uniform(0,6.28)+rot,g.uniform(0,.8)*r;cv2.circle(im,(int(x+q*math.cos(a)),int(y+q*math.sin(a))),1+i%2,(40,34,26),-1)
    for i in range(5):a=i*1.256+rot;germ(im,x+.52*r*math.cos(a),y+.52*r*math.sin(a),4.6 if r>18 else 3.4,a+1,False)
    cv2.ellipse(im,(int(x-r*.36),int(y-r*.46)),(max(1,int(r*.2)),max(1,int(r*.1))),-30,0,360,(255,255,240),-1)
