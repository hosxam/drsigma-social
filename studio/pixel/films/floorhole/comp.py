"""brain states on the section: swelling s 0..1, sliding down h 0..1"""
import numpy as np,cv2
from scipy.ndimage import distance_transform_edt
from sect import YF,FM,rmp,CBL
S01=lambda x:(lambda k:k*k*(3-2*k))(np.clip(x,0,1))
def comp(L,s,h,rows=None,drop=0.):
    """-> rgb (rows,w,3), fluid mask"""
    r=slice(0,rows or L['h']);Z,Y=L['Z'][r],L['Y'][r];S=L['S'];im=L['im'][r].copy();fl=L['fl'][r].copy();can,cav=L['can'][r],L['cav'][r]
    k=1+.050*s;z=(Z-.0)/k;y=.835+(Y-.835)/k
    A=.0265*h;g=np.exp(-np.maximum(0,Y-YF)/.050)*np.exp(-((Z+.024)/np.where(Z<-.024,.032,.0145))**2);g=np.where(Y<YF,np.exp(-((Z+.024)/np.where(Z<-.024,.09,.0145))**2),g)
    y=y+A*g+(drop+.0030*h)*S01((Y-.74)/.05)
    zc=-.0125+.0015*h;W=1+1.15*h*S01((YF+.012-Y)/.016);z=np.where(Z<zc,zc+(z-zc)*W,z)
    px=((z-L['z0'])*S-.5).astype(np.float32);py=((L['yt']-y)*S-.5).astype(np.float32);R=lambda a:cv2.remap(a,px,py,0,borderMode=cv2.BORDER_REPLICATE)
    b=R(L['bim']);c=R(L['cls'].astype(np.int16));m=c>=0;base=L['base'][r]
    m&=(cav|can)&~base;m&=~((c==2)&(y<.7592))|(Y>YF+.012)
    # fluid spaces inside the brain shrink
    ve=(c==0)&m
    if s>.05:
        n=int(round(s*.0034*S));e=cv2.erode(ve.astype(np.uint8),cv2.getStructuringElement(2,(2*(n//2)+1,)*2))>0 if n>1 else ve
        gone=ve&~e;y0,y1=np.flatnonzero(ve.any(1))[[0,-1]];x0,x1=np.flatnonzero(ve.any(0))[[0,-1]];q_=(slice(max(0,y0-4),y1+5),slice(max(0,x0-4),x1+5));ii=distance_transform_edt(ve[q_],return_indices=True)[1];bb=b[q_];nb=bb[ii[0],ii[1]].astype(np.float32);nb=cv2.GaussianBlur(nb,(0,0),.0016*S)*.93;nb+=(np.random.default_rng(1).random(nb.shape[:2])[...,None]-.5)*16;b[q_]=np.where(gone[q_][...,None],np.clip(nb,0,255).astype(np.uint8),bb);ve=e
    # cord, pushed forward by what comes down behind it
    sh=(.0034*h*np.exp(-((Y-.7440)/.012)**2)*S).astype(np.float32);yy,xx=np.mgrid[0:Z.shape[0],0:Z.shape[1]].astype(np.float32);cd=cv2.remap(L['cord'][r].astype(np.uint8),xx-sh,yy,0)>0;ci=cv2.remap(L['cim'][r],xx-sh,yy,0);cd&=(can|cav)
    stem=(c==2)&m;cb=m&~(cd&(Y<YF+.004)&~stem);
    im[cd]=ci[cd]
    q=cb&~ve&((Y>YF)|(c!=2)|stem)
    if s>0:
        lum=b.mean(-1,keepdims=True)/255.;b=np.clip(b+(np.array([236,150,146])-b)*np.clip(.62-lum,0,1)*.75*s+np.array([10,-8,-8])*s,0,255).astype(np.uint8)
    im[q]=b[q]
    low=q&(Y<YF+.004);e=low&~(cv2.erode(q.astype(np.uint8),np.ones((3,3)))>0);im[e]=(70,16,34)
    e=(cd&(Y<YF))&~(cv2.erode(cd.astype(np.uint8),np.ones((1,3)))>0);im[e]=(120,74,44)
    t=L['tail'][r];im[t]=L['tim'][r][t]
    f=(fl&~q&~cd&~t)|ve
    return im,f,q
