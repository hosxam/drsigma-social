"""cut-away of womb, door and head. geometry is to scale: PX pixels per centimetre"""
from fet import *
import film3 as F3,time
from film3 import ramp
CORD_=hx('3a1a2c 603048 8c5068 b47888 d4a0a4 ecc4bc f8e0d4 fff4ea')
Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W]
MYO=hx('2a0618 500e28 7c1a36 a82c42 cc4450 e6665e f48c74 fcb296 fed8c0 fff0e2')
CXp=hx('30101e 5a2036 863650 ae5468 cc7a86 e4a0a2 f4c4be fce0d6 fff2ea ffffff')     # soft: pink, juicy
CXh=hx('2c1a26 523646 7c5866 a27e84 c2a29e dac2b6 ecdccc f8f0e2 fffaf2 ffffff')     # firm: pale, gristly
CAV=hx('100414 220a22 3a1230 561c3e 782a4a a03e54 c66064 e69080')
nz=lambda s,k,ax=1.:noise(H,W,s,k,ax)
N1,N2,N3,N4=nz(1.3,5),nz(5,6),nz(14,7),nz(2.4,8)
KEY=[(0.,.4,3.7,1.75,0.),(1.,1.0,3.3,1.65,1.),(2.,2.2,.95,.85,1.),(3.,5.,.75,.62,1.),(4.,7.,.60,.55,1.),(5.,9.2,.45,.50,1.)]
def par(u):k=[q[0] for q in KEY];return [float(np.interp(u,k,[q[i] for q in KEY])) for i in(1,2,3,4)]
def center(side,cx,cy,rx,ry,PX,d,L,th,bow=0.):
    """centre line of the wall, from the top round to the end of the lip. returns pts, half thickness, zone 0 body..1 cervix"""
    xo=d*PX/2+th*PX/2;a=np.linspace(-np.pi/2,np.pi/2,400);ex=rx*np.cos(a);ey=ry*np.sin(a);k=(a<0)|(ex>xo);P=np.stack([ex[k],ey[k]],1);e=P[-1];Lp=max(2.,L*PX-th*PX*.5)
    # round the corner into the canal
    q=[e+np.array([0,Lp])*s+np.array([bow*np.sin(s*np.pi),0]) for s in np.linspace(.08,1,24)];P=np.concatenate([P,q]);
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(s[-1]/3);t=np.linspace(0,s[-1],n);P=np.stack([np.interp(t,s,P[:,i]) for i in(0,1)],1)
    from scipy.ndimage import gaussian_filter1d
    P=gaussian_filter1d(P,2.2,axis=0,mode='nearest');se=s[len(s)-25]
    return P*[side,1]+[cx,cy],t,se,s[-1]
def polysd(P,h):
    """min over segments of |dist|-halfthick ; returns sdf, arclength, signed side"""
    out=np.full((H,W),1e9);S=np.zeros((H,W));D=np.zeros((H,W));a=P[:-1];b=P[1:];st=np.r_[0,np.cumsum(np.hypot(*(b-a).T))]
    for i in range(len(a)):
        x0,x1=int(max(0,min(a[i,0],b[i,0])-46)),int(min(W,max(a[i,0],b[i,0])+46));y0,y1=int(max(0,min(a[i,1],b[i,1])-46)),int(min(H,max(a[i,1],b[i,1])+46))
        if x1<=x0 or y1<=y0:continue
        x=X[y0:y1,x0:x1]-a[i,0];y=Y[y0:y1,x0:x1]-a[i,1];dx,dy=b[i]-a[i];l=dx*dx+dy*dy+1e-9;u=np.clip((x*dx+y*dy)/l,0,1);ds=np.hypot(x-u*dx,y-u*dy);hh=h[i]+(h[i+1]-h[i])*u;q=ds-hh;o=out[y0:y1,x0:x1];k=q<o
        o[k]=q[k];S[y0:y1,x0:x1][k]=(st[i]+u*(st[i+1]-st[i]))[k];D[y0:y1,x0:x1][k]=((x*dy-y*dx)/math.sqrt(l)/np.maximum(hh,1))[k]
    return out,S,D
def door(u,cx=150,cy=140,rx=118,ry=190,PX=17.,Tt=25,Tl=15,sq=0.,bag=True):
    d,L,th,so=par(u);ry=ry*(1-.05*sq);rx=rx*(1-.02*sq);im=np.zeros((H,W,3),np.uint8);wall=np.zeros((H,W),bool);rel=np.zeros((H,W));col=im.copy();ends=[];poly=[];best=np.full((H,W),1e9);SS=[]
    for side in(-1,1):
        P,t,se,sl=center(side,cx,cy,rx,ry,PX,d,L,th,bow=1.5*side*so)
        f=t/se;h=np.interp(f,[0,.45,.80,1.],[Tt*(1+.35*sq),Tt*(.92+.15*sq),Tl,Tl*.9])/2;c=np.clip((t-se+PX*.9)/(PX*.9),0,1);c=c*c*(3-2*c);h=h*(1-c)+th*PX/2*c
        bul=1+.10*np.sin((t-se)/(sl-se+1)*np.pi)*(t>se)*(L>1.5);h=h*bul
        s,S_,D=polysd(P,h);s=s+.7*N2*(.4+.6*so);SS.append(s);k=(s<0)&(s<=best);best=np.minimum(best,s);zone=np.interp(S_,t,c);
        e=np.clip(1-(1+s/np.maximum(np.interp(S_,t,h),1))**2,0,1);z=np.sqrt(e)*np.interp(S_,t,h)*.62;gy,gx=np.gradient(z);sh=(-gx*.62-gy*.72)
        fib=.12*np.sin(D*7+2.2*np.sin(S_/17+side)+N3*1.4)+.07*np.sin(D*17+S_/9)+.04*N1
        v=.44+.30*np.clip(sh,-1,1)+fib-.10*np.abs(D)**3+.05*sq;m=ramp(np.clip(v,0,.99),MYO,.8)
        # cervix texture: firm = tight cross-woven strands, soft = loose, wet
        cr=.13*(1-so)*np.sin((S_+D*9)/1.9)*np.sin((S_-D*9)/2.7+N2)+(1-so)*.05*N4+so*(.09*np.sin(D*5+N2*1.8+S_/11)+.05*np.sin(S_/4.2+N3*2));v2=.50+.32*np.clip(sh,-1,1)+cr+.03*N1;w1=ramp(np.clip(v2,0,.99),CXh,.8);w2=ramp(np.clip(v2+.02,0,.99),CXp,.8);ck=np.where((BB<so)[...,None],w2,w1)
        zz=(BB<zone)[...,None];m=np.where(zz,ck,m);gl=(np.hypot((D+.42*1)/.16,1*(np.sin(S_/19+side*1.3)-1)/.10)<1)&(zone>.5)&(so>.3)&(D*side<9);m[gl&(BB<.7*so)]=(255,246,238)
        col[k]=m[k];wall|=k;inn=k&(D*side*1.>0)
        ends.append(P[-1]);poly.append(P)
        # membrane-side bright line
        i2=k&(s<=-1.5)&(s>-3.2)&(D*side<0);col[i2]=(np.array([252,206,186])*.8+col[i2]*.2).astype(np.uint8)
    col[wall&(best>-1.5)]=(26,5,14)
    q=np.concatenate([poly[0],poly[1][::-1]]).round().astype(np.int32);ins=np.zeros((H,W),np.uint8);cv2.fillPoly(ins,[q],1);cav=(ins>0)&~wall
    g=np.exp(-(((X-cx+50)/80)**2+((Y-cy-20)/130)**2));yb=cy+ry;v=.20+.36*g+.05*np.sin(Y/10+X/21+N3)-.10*np.clip((np.abs(X-cx)/rx)**3,0,1);c=ramp(np.clip(v,0,.99),CAV,.9)
    # far wall of the canal, seen through the gap
    ro=d*PX/2+2;u_=(X-cx)/max(ro,3);bk=ramp(np.clip(.34+.16*np.sqrt(np.clip(1-u_**2,0,1))*-1+.10*np.sin(Y/3.3+N2)+.20*np.clip(-u_,-1,1)*.4,0,.99),CXp if so>.5 else CXh,.8);kk=cav&(Y>yb-6-.5*th*PX);c[kk]=bk[kk]
    bgm=cav
    # fore-waters: a thin blue skin bulging in the gap
    yo=float(max(ends[0][1],ends[1][1])+th*PX*.30);sag=float(np.interp(d,[0,5,7,9.2],[2,12,18,34]))
    lay=np.zeros((H,W,4),np.uint8)
    if bag:
        hh=max(ro,2);b=yo-4+sag*np.sqrt(np.clip(1-((X-cx)/hh)**2,0,1));k=(np.abs(X-cx)<hh)&(Y<b)&(Y>yb-18-d*2)&~wall
        g2=ramp(np.clip(.42-.30*(X-cx)/max(hh,8)*.6+.16*np.sin(X/6+Y/9+N3)-(b-Y)*.004,0,.99),hx('163454 28587c 4484a4 74b0c4 b0dce0 e8fafa'),.9);kd=k&(BB<np.clip(.62*np.clip(1-(b-Y)/(18+d*2.6),0,1)**1.2*np.clip(1.25-np.abs(X-cx)/hh*.55,0,1),0,.6));lay[kd]=np.dstack([g2,np.full((H,W),255,np.uint8)])[kd];e=k&(Y>b-2.2);lay[e]=(206,244,248,255);e=k&(np.abs(X-cx+hh*.45)<hh*.16)&(np.abs(Y-b+6+((X-cx+hh*.45)*.25))<1.3);lay[e]=(255,255,255,255)
    wl=np.dstack([col,(wall*255).astype(np.uint8)])
    return dict(cav=np.dstack([c,(cav*255).astype(np.uint8)]),wall=wl,bag=lay,os=(cx,yo),d=d,lip=[tuple(ends[0]),tuple(ends[1])],top=yb,ro=ro)
def comp(bg,D,f,bag=True):
    a=bg.copy();k=D['cav'][...,3]>0;a[k]=D['cav'][...,:3][k];k=f[...,3]>0;a[k]=f[...,:3][k]
    if bag:k=D['bag'][...,3]>0;a[k]=D['bag'][...,:3][k]
    k=D['wall'][...,3]>0;a[k]=D['wall'][...,:3][k];return a
def bgr(seed=2):
    v=.26+.10*nz(30,seed,3)+.05*nz(8,seed+1,4)+.26*np.exp(-(((X-60)/120)**2+((Y-60)/170)**2))+.10*np.exp(-(((X-150)/110)**2+((Y-420)/60)**2));return ramp(np.clip(v,0,.99),hx('08061c 120e34 1e1a50 302a70 483e94 6a5cb4 9a8cd4'),.95)
PLC=hx('24040e 460a1c 6c142a 942438 b83c48 d46060 ea8c80 f8baa6 ffe0d0')
def placenta(D,cx=150,cy=226,rx=122,ry=186,Tt=22):
    a=D['cav'];ins=a[...,3]>0;im=a[...,:3].copy();r=np.sqrt(((X-cx)/(rx-Tt/2))**2+((Y-cy)/(ry-Tt/2))**2);th=np.degrees(np.arctan2((Y-cy)/ry,(X-cx)/rx));q=np.clip(np.abs(th+112)/42,0,1.2);t=.27*np.sqrt(np.clip(1-q**3,0,1));p=ins&(r>1.02-t)&(q<1);d=(1.02-r)/np.maximum(t,1e-3)
    co=F3.cells(H,W,15,12,PLC,(40,6,18),4)[0];im[p]=co[p];k=p&(d>.86);im[k]=ramp(np.clip(.62+.2*N3,0,.99),CORD_,.8)[k];k=p&(d<.10);im[k]=(82,12,28);dd=cv2.distanceTransform(p.astype(np.uint8),cv2.DIST_L2,3);im[p&(dd<1.6)]=(26,4,14);D['cav'][...,:3]=im
    I=np.array([121.,97.])
    for i in range(8):
        a_=np.radians(-112+(i-3.5)*10);e=np.array([cx+math.cos(a_)*rx*.88,cy+math.sin(a_)*ry*.88]);P=bez([I,(I+e)/2+[0,10],e],14).astype(np.int32);im2=D['cav'][...,:3].copy();c_=((196,52,60),(70,96,190))[i%2]
        cv2.polylines(im2,[P],False,(26,4,16),4);cv2.polylines(im2,[P],False,c_,2);cv2.polylines(im2,[P-1],False,tuple(min(255,v+70) for v in c_),1);D['cav'][...,:3][p]=im2[p]
    return D

BNE=hx('3a2a2c 6a4e44 987658 c09c74 dcc094 f0dcb4 fbf0d6 fffcf0')
def bone(im,cx,cy,rx,ry,rot,seed=3):
    """sawn-through pelvic bone: hard rim, spongy middle"""
    a=math.radians(rot);x=(X-cx)*math.cos(a)+(Y-cy)*math.sin(a);y=-(X-cx)*math.sin(a)+(Y-cy)*math.cos(a);n=nz(9,seed)
    r=((np.abs(x)/rx)**2.5+(np.abs(y)/ry)**2.5)**(1/2.5)+.05*n*(1-.3*np.sin(3*np.arctan2(y,x)));m=r<1
    im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=(26,12,26);q=nz(2.2,seed+4);sp=(q>.25);v=np.where(r>.80,.80-.20*(x/rx)-.12*(y/ry)+.03*nz(1.2,seed+2),np.where(sp,.30+.05*q,.66-.12*(x/rx)-.08*(y/ry)));im[m]=ramp(np.clip(v,0,.99),BNE,.7)[m]
    e=m&(np.abs(r-.80)<.02);im[e]=(110,70,60);h=m&(r>.86)&(r<.95)&(x*.7+y*.7<-.3*ry);im[h]=(255,252,240);return im
def canal(im,cx,yl,ro,th,y1):
    """soft walls of the birth canal below the door, cut open"""
    g=8*th/11.;w=ro+g+3*np.sin((Y-yl)/(th*2.6));a=np.abs(X-cx);fade=BB<np.clip((y1-Y)/60.,0,1);k=(Y>yl-th)&fade
    q=k&(a<w);v=.30+.16*np.exp(-((X-cx+ro*.4)/(ro*.6))**2)+.07*np.sin(Y/(th*.36)+2*np.sin(X/14.)+N3)-.10*(a/w)**4;im[q]=ramp(np.clip(v,0,.99),CAV,.9)[q]
    q=k&(a>=w)&(a<w+th);d=(a-w)/th;v=.60-.22*(X>cx)*d-.10*d+.16*np.sin(Y/(th*.30)+3*np.sin(Y/19.)*0+d*2)+.05*N1;im[q]=ramp(np.clip(v,0,.99),CXp,.8)[q];e=k&((np.abs(a-w)<.9)|(np.abs(a-w-th)<1.1));im[e]=(30,8,24);return im
if __name__=='__main__':
    t=time.time();o=bgr();U=3.4;d0=[]
    near=[door(U,ry=190,sq=s,bag=False) for s in np.linspace(0,1,7)];nbg=o.copy();canal(nbg,150,312,52,11,520);[bone(nbg,150+s*107,326,33,52,-s*14,3 if s<0 else 5) for s in(-1,1)]
    far=[placenta(door(U,cy=226,rx=122,ry=186,PX=10.4,Tt=22,Tl=14,sq=s,bag=s==0)) for s in np.linspace(0,1,7)];fbg=o.copy();canal(fbg,150,406,32,7,516);[bone(fbg,150+s*67,420,21,33,-s*14,3 if s<0 else 5) for s in(-1,1)]
    print(time.time()-t,near[0]['lip'],near[0]['ro'],far[0]['lip'],far[0]['ro'],far[0]['os'])
    FF=[fetus(k,b,60,143,218,toe=w) for k,b,w in((0,0,0),(.15,.6,.5),(.3,1,1),(.35,.7,.4),(.25,.4,-.3),(.1,.1,-.6))]
    NF=[fetus(k,b,92,143,92,toe=w) for k,b,w in((0,0,0),(.12,.6,.6),(.2,1,1),(.1,.4,-.4))]
    TK=fetus(0,0,60,143,218,hang=0)
    # ordinary head-down baby from the other film, same womb
    import importlib.util as iu;sp=iu.spec_from_file_location('ofet','/home/claude/px/vid/slowdoor/fet.py');mo=iu.module_from_spec(sp);sp.loader.exec_module(mo);mo.SKN[:]=SKN
    mo.CORD[:]=mo.CORD
    HD=[mo.fetus(k,b,SC=60.,oy=252)[0] for k,b in((0,0),(.2,.6),(.35,1),(.2,.4))];HN=[mo.fetus(0,b,SC=108.,ox=160,oy=74)[0] for b in(0,.5,1.)]
    clo=placenta(door(1.9,cy=226,rx=122,ry=186,PX=10.4,Tt=22,Tl=14));cln=door(1.9+1.5,ry=190,bag=False)
    pickle.dump(dict(bg=o,nbg=nbg,fbg=fbg,near=near,far=far,FF=FF,NF=NF,HD=HD,HN=HN),open(AD+'womb.pkl','wb'));print(time.time()-t)
    def cp(b,D,f):
        q=dict(D);return comp(b,D,rgba(f['im'],f['m']) if isinstance(f,dict) else f,True)
    show([cp(fbg,far[0],FF[0]),cp(nbg,near[0],NF[0]),cp(fbg,far[0],HD[0]),cp(nbg,near[0],HN[0])],D+'tmp/w.png',k=1.3)
