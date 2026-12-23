from kit import *
import art,functools
from scipy.ndimage import gaussian_filter as gfl
D_='/home/claude/px/vid/missinglink/';LD=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
DM=np.tile(B8+.5,(66,38))[:H,:W];S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
N1=noise(H,W,2.0,21);N2=noise(H,W,7,22);N3=noise(H,W,20,23);NV=noise(H,W,1.2,5,8);NH=noise(H,W,1.,6,14)
def glow(im,x,y,r,c,a,mask=None):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=np.clip(1-d,0,1)*a>DM[y0:y1,x0:x1]*.9
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.6,0,255).astype(np.uint8)
def paste(im,d,x,y,al=1.,tint=None):
    h,w=d['m'].shape;x,y=int(round(x)),int(round(y));a,b,c,e=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if c<=a or e<=b:return
    m=d['m'][b-y:e-y,a-x:c-x]
    if al<1:m=m&(DM[b:e,a:c]<al)
    s=d['im'][b-y:e-y,a-x:c-x][m]
    if tint is not None:s=np.clip(s*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    im[b:e,a:c][m]=s
def shadow(im,cx,cy,rx,ry,a=.5):
    k=(np.hypot((X_-cx)/rx,(Y_-cy)/ry)<1)&(DM<a+.2);im[k]=(im[k]*.5).astype(np.uint8)
def ringout(m,n=1):return (cv2.dilate(m.astype(np.uint8),np.ones((2*n+1,2*n+1)))>0)&~m
def meter(v,t,t0,val,x=14,y=28,name='JOINT FILLING',stop=False):
    if t<t0:return
    y=int(lp(-50,y,ss(t,t0,t0+.16)));w,h=242,34
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(26,12,22);v[y:y+2,x:x+w]=(60,210,170) if stop else (230,60,60);txt(v,(x+9,y+18),name,VT(32),(244,226,226),'lm');n=6;x1=x+w-4-n*9
    for i in range(n):
        a=x1+i*9;on=i<val*n-.01;c=(70,220,170) if stop else (236,54,60);edge_=on and not stop and i>=val*n-1 and int(t*6)%2
        v[y+8:y+26,a:a+7]=((255,150,130) if edge_ else c) if on else (62,36,48)
        if on:v[y+8:y+10,a:a+7]=(190,255,226) if stop else (255,176,160)
def tag(v,t,t0,s,col,x=14,y=28):
    """small dark chip: whose blood are we looking at"""
    if t<t0:return
    w=int(VT(32).getlength(s))+20;y=int(lp(-40,y,ss(t,t0,t0+.14)));h=30
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(16,18,34);v[y:y+h,x:x+4]=col;v[y:y+2,x:x+w]=col;txt(v,(x+w//2+2,y+16),s,VT(32),(246,240,226),'mm')
