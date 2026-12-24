import sys;sys.path[:0]=['/home/claude/px/vid/sleepvirus','/home/claude/px']
from kit import *
import kit
X,Y=X_,Y_;TL=np.tile(B8+.5,(80,60));INK=(20,8,20);dclip=lambda a:np.clip(a,0,255).astype(np.uint8)
def rp(v,p,d=.85):
    h,w=v.shape;n=len(p);return p[np.clip(np.floor(np.clip(v,0,.999)*n+(TL[:h,:w]-.5)*d),0,n-1).astype(int)].astype(np.uint8)
def vw(im,cx,cy,z):
    h,w=im.shape[:2];xs=np.clip((cx+(np.arange(VW)+.5-VW/2)/z).astype(int),0,w-1);ys=np.clip((cy+(np.arange(VH)+.5-VH/2)/z).astype(int),0,h-1);return im[ys][:,xs].copy(),lambda x,y:(int((x-cx)*z+VW/2),int((y-cy)*z+VH/2))
def paste(im,q,dx=0,dy=0,al=1.,tint=None):
    x,y=q['o'][0]+int(dx),q['o'][1]+int(dy);h,w=q['m'].shape;y0,y1,x0,x1=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w)
    if y1>y0 and x1>x0:
        m=q['m'][y0-y:y1-y,x0-x:x1-x]
        if al<1:m=m&(TL[y0:y1,x0:x1]<al)
        a=q['im'][y0-y:y1-y,x0-x:x1-x][m];im[y0:y1,x0:x1][m]=a if tint is None else dclip(a*np.array(tint))
    return im
def st(im,q,x,y,sx=1.,sy=None,al=1.,rot=0.,tint=None,line=None):
    """sprite centred at x,y"""
    sy=sx if sy is None else sy;a,m=q['im'],q['m']
    if rot:
        h,w=m.shape;n=int(math.hypot(h,w))+2;M=cv2.getRotationMatrix2D((w/2,h/2),rot,1.);M[0,2]+=n/2-w/2;M[1,2]+=n/2-h/2;a=cv2.warpAffine(a,M,(n,n),flags=0);m=cv2.warpAffine(m.astype(np.uint8),M,(n,n),flags=0)>0
    if sx!=1 or sy!=1:
        h,w=m.shape;s=(max(1,int(w*sx)),max(1,int(h*sy)));a=cv2.resize(a,s,interpolation=0);m=cv2.resize(m.astype(np.uint8),s,interpolation=0)>0
    if line is not None:a=np.pad(a,((2,2),(2,2),(0,0)));m=np.pad(m,2);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;a=a.copy();a[o&~m]=line;m=o
    h,w=m.shape;return paste(im,dict(im=a,m=m,o=(int(round(x-w/2)),int(round(y-h/2)))),al=al,tint=tint)
def halo(im,x,y,r,col,a=.5):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)),max(0,int(y-r)),min(im.shape[0],int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)*a;w=im[y0:y1,x0:x1];k=TL[y0:y1,x0:x1]<d;w[k]=dclip(w[k]*.35+np.array(col)*.65)
def ln(im,p,q,c,w=1):cv2.line(im,(int(round(p[0])),int(round(p[1]))),(int(round(q[0])),int(round(q[1]))),c,w)
def arrow(v,x,y,a,s=1.,col=(255,226,96)):
    c,n=np.array([math.cos(a),math.sin(a)]),np.array([-math.sin(a),math.cos(a)]);P=[c*13*s,c*2*s+n*9*s,c*2*s+n*4*s,-c*12*s+n*4*s,-c*12*s-n*4*s,c*2*s-n*4*s,c*2*s-n*9*s];P=np.round(np.array(P)+[x,y]).astype(np.int32);cv2.polylines(v,[P],True,(20,10,20),4);cv2.fillPoly(v,[P],col)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    k=ss(q,0,.16)*(1+.25*math.exp(-q*9));P=[(x+int(a*s*k),y+int(b*s*k)) for a,b in((-13,0),(-4,10),(15,-13))]
    for w,c in((10,(10,30,24)),(6,(40,200,120)),(2,(190,255,214))):cv2.polylines(v,[np.array(P,np.int32)],False,c,w)
def shadow(im,cx,cy,rx,ry,a=.6):
    y0,y1,x0,x1=max(0,int(cy-ry)),min(im.shape[0],int(cy+ry)),max(0,int(cx-rx)),min(im.shape[1],int(cx+rx))
    if y1<=y0 or x1<=x0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];k=TL[y0:y1,x0:x1]<np.clip(1.4-1.4*np.hypot((xx-cx)/rx,(yy-cy)/ry),0,1)*a;w=im[y0:y1,x0:x1];w[k]=dclip(w[k]*.55)
