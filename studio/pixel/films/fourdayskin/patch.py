"""the plaque, painted from rest coordinates so it sticks to the skin: red base with a sharp edge, silver plates stacked on it"""
import numpy as np,cv2
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from skin import vn,B8,hx
RED=hx('5a1a22 822a30 a63c3e c05250 d46a62 e2847a ee9f92 f6bcae')
SIL=hx('5a5670 787690 9694a8 b0b0be c8c8d0 dcdce0 ecebea fbfaf6')
_r=np.random.default_rng(11);LAY=[]
for i,(n,j) in enumerate(((2600,.0),(1900,.0),(1300,.0))):LAY.append((_r.uniform(-.75,.75,(n*3,3)),_r.uniform(0,1,n*3),_r.uniform(-1,1,(n*3,2))))
def geom(d,OLE,a_,LATE,ANT,R0=.36,st=1.30):
    """signed distance to the edge of the patch, <0 inside (dm)"""
    q=np.asarray(d['A'],float)*10-OLE;al=q@a_;la=q@LATE;an=q@ANT;r=np.sqrt((al/st)**2+la**2+(an*.9)**2);n=vn(q,5.,4)*.045+vn(q,14.,9)*.022;return q,r-R0-n
def paint(d,G,red=1.,scale=1.,extra=0.,cream=0.):
    """red 0..1 : patch grows from the middle; scale 0..1 : plates arrive one after another; extra raises the pile"""
    q,sd=G;im=d['im'].copy();h,w=d['m'].shape;sk=d['m']&(d['pid']==0);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];v=d['v'];s=d['ppm']*.1    # px per dm
    if red<=0:return im
    e=sd+(1-red)*.42;In=sk&(e<0);vv=np.clip(v*.95+.02,0,.99);im[In]=RED[np.clip(np.floor(vv*8+b*.7),0,7).astype(int)][In]
    rim=sk&(e>=0)&(e<1.1/s);im[rim]=(96,18,28);lt=In&(e>-2.2/s);im[lt]=RED[np.clip(np.floor(vv*8+b*.7)+1,0,7).astype(int)][lt]
    if scale>0:
        for L,(P,o,tl) in enumerate(LAY):
            k=np.clip(scale*2.4-L*.55,0,1)
            if k<=0:continue
            sh=1.6*L*s/160*(1+extra);qq=q
            if sh>=.5:n=int(round(sh));qq=np.roll(q,(-n,-n),(0,1));ee=np.roll(e,(-n,-n),(0,1));ii=np.roll(sk,(-n,-n),(0,1))
            else:ee=e;ii=sk
            dn,ix=cKDTree(P/np.array([1,1,1])).query(np.where(ii[...,None],qq,9).reshape(-1,3)*[1,1,1],k=2);i0=(ix[:,0]%len(P)).reshape(h,w);gap=((dn[:,1]-dn[:,0])*s).reshape(h,w);c=P[i0]
            # plates only well inside; the red rim stays free
            cr=np.linalg.norm(c/np.array([1,1,1]),axis=-1)/.5;on=ii&(ee<-(.055+.045*L))&(o[i0]*.55+cr*.45<k*1.02)
            t=qq-c;u=(t@np.array([.6,.5,.6]))*tl[i0][...,0]*1.6+(t@np.array([.2,-.8,.5]))*tl[i0][...,1]*1.3
            val=.16+.62*v+.05*L+u*1.7+.05*vn(q*1.,60,3+L)-.05;pl=on&(gap>1.1)
            sd_=np.roll(pl,(2,2),(0,1))&~pl&sk&(e<0);im[sd_]=(im[sd_]*.62).astype(np.uint8)
            al=.30-.13*L;im[pl]=(im[pl]*al+(1-al)*SIL[np.clip(np.floor(np.clip(val,0,.99)*8+b*.7),0,7).astype(int)][pl]).astype(np.uint8)
            ed=pl&~np.roll(pl,(-1,-1),(0,1));im[ed]=(im[ed]*.66+np.array([40,20,40])*.3).astype(np.uint8);hl=pl&~np.roll(pl,(1,1),(0,1));im[hl]=np.clip(im[hl]*.4+np.array([246,246,250])*.6,0,255).astype(np.uint8)
    im[d['e']&(d['pid']!=1)&sk]=(34,10,20);return im

def wrinkle(d,G,P9,amt=1.):
    """fine folds of loose skin over the point of the elbow"""
    q,sd=G;a_,LATE,ANT=P9;al=q@a_;la=q@LATE;n=vn(q,4.,3);r=np.sqrt((al/1.2)**2+la**2+(q@ANT*.8)**2);w=np.clip(1-r/.50,0,1)
    f=np.sin((al+.16*la*la/.1*.2+.030*n)*2*np.pi/.095);k=(d['pid']==0)&d['m'];b=np.tile(B8,(k.shape[0]//8+1,k.shape[1]//8+1))[:k.shape[0],:k.shape[1]];im=d['im']
    z=k&(f>.80)&(w*1.35*amt+.22*vn(q,7.,6)>b+.5);im[z]=(im[z]*.87).astype(np.uint8);z=k&(f<-.55)&(w*1.2*amt>b+.5);im[z]=np.clip(im[z]*1.05+6,0,255).astype(np.uint8)
    z=k&(w*.55>b+.5);im[z]=(im[z]*np.array([.985,.93,.91])).astype(np.uint8)
