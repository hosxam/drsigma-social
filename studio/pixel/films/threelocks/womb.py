from fet import *
import film3 as F3
from scipy.ndimage import gaussian_filter1d
Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W]
MYO=hx('260812 48101e 701c2e 98303c bc4c4a d86e5e ec9678 f8bc9c fee0c8 fff4e6')
CAV=hx('0e0818 1c0e2c 30163e 481e4c 662c58 884060 ac5c6c cc8480')
nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);N1,N2,N3=nz(1.3,5),nz(5,6),nz(14,7)
def line(sq=0.,lip=0.,n=320):
    """centre line of the womb wall in u, from one lip round the top to the other. lip>0 = drawn further back over the head"""
    ex=.965-.035*sq;ey=.99-.02*sq
    front=[(1.16,-1.46+lip),(1.23,-1.05),(1.42,-.40),(1.72,.45),(1.76,1.35),(1.46,2.25),(.78,2.90),(0,3.05)]
    back=[(-.72,2.92),(-1.24,2.30),(-1.50,1.45),(-1.46,.55),(-1.24,-.25),(-1.13,-.85),(-1.17,-1.30),(-1.14,-1.62+lip)]
    P=np.array(front+back,float);k=np.clip((P[:,1]+1.0)/1.6,0,1)[:,None];P=P*(1-k)+(P*[ex,ey])*k
    from scipy.interpolate import splprep,splev
    t=splprep(P.T,s=0)[0];q=np.stack(splev(np.linspace(0,1,n),t),1);return q
def wall(V,sq=0.,lip=0.,plac=True):
    sc=U*V['px'];q=line(sq,lip);P=u2s(q,V);y=q[:,1];h=np.interp(y,[-1.6,-1.2,-.2,1.2,3.],[.060,.085,.125,.17,.175])*(1+.32*sq*np.clip((y+.6)/1.4,0,1))*sc
    s=np.full((H,W),1e9);S_=np.zeros((H,W));D=np.zeros((H,W));HH=np.ones((H,W));m=70;st=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];x0,x1=int(max(0,min(a[0],b[0])-m)),int(min(W,max(a[0],b[0])+m));y0,y1=int(max(0,min(a[1],b[1])-m)),int(min(H,max(a[1],b[1])+m))
        if x1<=x0 or y1<=y0:continue
        x=X[y0:y1,x0:x1]-a[0];yy=Y[y0:y1,x0:x1]-a[1];dx,dy=b-a;l=dx*dx+dy*dy+1e-9;u=np.clip((x*dx+yy*dy)/l,0,1);r=np.hypot(x-u*dx,yy-u*dy);hh=h[i]+(h[i+1]-h[i])*u;z=r-hh;k=z<s[y0:y1,x0:x1]
        s[y0:y1,x0:x1][k]=z[k];S_[y0:y1,x0:x1][k]=(st[i]+u*(st[i+1]-st[i]))[k];D[y0:y1,x0:x1][k]=((x*dy-yy*dx)/math.sqrt(l)/np.maximum(hh,1))[k];HH[y0:y1,x0:x1][k]=hh[k]
    s=s+.6*N2;w=s<0;g=sc/46.;e=np.clip(1-(1+s/np.maximum(HH,1))**2,0,1);z=np.sqrt(e)*HH*.62;gy,gx=np.gradient(z);sh=-gx*.62-gy*.72
    fib=.12*np.sin(D*7+2.2*np.sin(S_/17/g)+N3*1.4)+.07*np.sin(D*17+S_/9/g)+.04*N1;v=.44+.30*np.clip(sh,-1,1)+fib-.10*np.abs(D)**3+.05*sq;col=ramp(np.clip(v,0,.99),MYO,.8)
    q=np.round(P).astype(np.int32);ins=np.zeros((H,W),np.uint8);cv2.fillPoly(ins,[q],1);cav=(ins>0)
    # which side of the centre line is the inside
    sd=np.sign(np.median(D[cav&w&(np.abs(D)>.3)])) if (cav&w).any() else 1
    k=w&(s<=-1.2)&(s>-3.)&(D*sd>0);col[k]=(np.array([252,206,186])*.8+col[k]*.2).astype(np.uint8);col[w&(s>-1.3)]=(26,5,14)
    c0=u2s((0,1.0),V);v=.22+.34*np.exp(-(((X-c0[0]+20)**2+(Y-c0[1]+40)**2)/(2*(1.5*sc)**2)))+.05*np.sin(Y/10+X/21+N3);C=ramp(np.clip(v,0,.99),CAV,.9)
    if plac:
        # placenta on the top of the womb
        iu=((np.stack([X-V['at'][0],V['at'][1]-Y],-1)/sc)@r2(ANG))+np.array(HC);th=np.degrees(np.arctan2((iu[...,1]-.9)/2.1,(iu[...,0])/1.6));r=np.hypot((iu[...,1]-.9)/2.1,iu[...,0]/1.6);qq=np.clip(np.abs(th-103)/40,0,1.2);t_=.25*np.sqrt(np.clip(1-qq**3,0,1));p=cav&(r>1.02-t_)&(qq<1);co=F3.cells(H,W,max(9,int(13*g)),max(8,int(10*g)),hx('24040e 460a1c 6c142a 942438 b83c48 d46060 ea8c80 f8baa6 ffe0d0'),(40,6,18),4)[0];C[p]=co[p];dd=cv2.distanceTransform(p.astype(np.uint8),cv2.DIST_L2,3);C[p&(dd<1.6)]=(26,4,14);k=p&(dd>=1.6)&(dd<3.4)&(r<1.0);C[k]=(214,150,160)
    return dict(cav=np.dstack([C,(cav&~w).astype(np.uint8)*255]),wall=np.dstack([col,w.astype(np.uint8)*255]))
BGP=hx('050818 0a1030 121b4c 1c2c6c 2c4490 4464b4 6c90d2')
def bgr(seed=2,gx=70,gy=120):
    v=.24+.10*nz(30,seed,3)+.05*nz(8,seed+1,4)+.24*np.exp(-(((X-gx)/120)**2+((Y-gy)/170)**2))+.08*np.exp(-(((X-200)/110)**2+((Y-440)/70)**2));return ramp(np.clip(v,0,.99),BGP,.95).astype(np.uint8)
def over(a,*L):
    a=a.copy()
    for f in L:k=f[...,3]>0;a[k]=f[...,:3][k]
    return a
if __name__=='__main__':
    B=pickle.load(open(AD+'bone.pkl','rb'));o=bgr();L=[]
    for n,V in(('far',FAR),('near',NEAR)):
        for sq,e in((0,-8),(1,28)):
            w=wall(V,sq);L.append(over(o,w['cav'],B[n],fetus(V,e),w['wall']))
    show(L,D+'tmp/t.png',k=1)
