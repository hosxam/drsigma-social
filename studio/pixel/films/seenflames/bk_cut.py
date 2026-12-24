"""cut-away of the womb and its neck, outline taken from the real mesh; one raised growth on the lip of the cervix. two scales: whole, and the neck close up"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
from scipy.ndimage import distance_transform_edt as edt
AD='/home/claude/px/vid/seenflames/'
os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px');from film3 import ramp,noise,polyd,bez;os.chdir('/home/claude/px/mesh')
b=np.array([m.bounds for _,m in O._load('uterus')]);C0=(b[:,0].min(0)+b[:,1].max(0))/2;PIT=-56
V=np.concatenate([np.asarray(m.vertices) for n,m in O._load('uterus')]);R0=nview(0,PIT);Q=(V-C0)@R0.T;print('span',Q.min(0),Q.max(0))
CV=[(m.vertices-C0)@R0.T for n,m in O._load('uterus') if n=='VH_F_cervix'][0];BOT=CV[:,1].min();cw=CV[CV[:,1]<BOT+.012];CXM=(cw[:,0].min()+cw[:,0].max())/2;print('cervix',BOT,cw[:,0].min(),cw[:,0].max())
UTP=hx('200616 40101f 681a30 903040 b44c50 d06c66 e89080 f6b69c ffd8c0 fff0e0')
def shot(ppm,cy,w=300,h=520,ox=0.,plain=False):
    """ppm px per metre; cy = view height (metres, view frame) at the picture centre"""
    cen=C0+R0.T@np.array([(CXM+ox),cy,0]);d=sprite([('uterus','.','uterus','lobe')],w,h,ext=h/ppm,cen=cen,yaw=0,pitch=PIT,aon=14);m=d['m'];Y,X=np.mgrid[0:h,0:w].astype(float)
    mx=lambda x:(x-(CXM+ox))*ppm+w/2;my=lambda y:h/2-(y-cy)*ppm;D=edt(np.pad(m,1,constant_values=0))[1:-1,1:-1] if m[0].sum()==0 else edt(m)
    vx=(X-w/2)/ppm+(CXM+ox);vy=(h/2-Y)/ppm+cy                                 # metres
    im=d['im'].copy();s=ppm/4000.
    # cut face: everything but a thin outer shell
    face=m&(D>2.2*max(1,s));n1=noise(h,w,1.4,3,3.);n2=noise(h,w,9,5);n3=noise(h,w,3,7);top=Q[:,1].max();cv=1/(1+np.exp((vy-(BOT+.026))/.0016))      # 1 in the cervix
    v=.50+.05*n1+.09*np.sin(D/ (2.6*max(1,s*.9))+n2*1.4)+.03*n3+.06*(1-X/w)-.10*np.clip(1-D/9,0,1);A=ramp(np.clip(v,0,.99),hx('3a0c1e 6a1a2e 98323e bc5250 d87868 eea284 fcc8a2 ffe6c6'),.8);v2=.58+.05*n1+.07*np.sin(X/(2.2*max(1,s))+n2*1.5)+.03*n3-.10*np.clip(1-D/9,0,1);B=ramp(np.clip(v2,0,.99),hx('4a1428 7e2c40 ae5058 d07c74 e8a48e f8c8aa ffe4c8 fff6e6'),.8)
    k=np.where(np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]<cv,1,0);im[face]=np.where(k[...,None]>0,B,A)[face]
    # cavity: thin triangle, then the canal
    yt=top-.017;yb=BOT+.030;hw=np.interp(vy,[BOT,BOT+.003,BOT+.012,BOT+.022,yb,yb+.004,yt-.004,yt],[.0017,.0010,.0014,.0011,.0007,.0013,.0125,.0140]);cxl=np.interp(vy,[BOT,yb,top],[CXM,CXM,Q[:,0].mean()*.0+ (Q[:,0].min()+Q[:,0].max())/2])
    e=np.abs(vx-cxl)-hw*(1+.05*n3);roof=yt+.0025-.004*(1-np.clip(np.abs(vx-cxl)/.014,0,1)**2);cav=m&(e<0)&(vy<roof);dc=edt(~cav);lin=face&(dc<max(2.,.0011*ppm))&~cav;q=ramp(np.clip(.72-.5*dc/max(2.,.0011*ppm)+.05*n1,0,.99),hx('8a1c34 b83244 dc5454 f4846e ffb894 ffe2c0'),.7);im[lin]=q[lin]
    im[cav]=ramp(np.clip(.25+.25*(X/w)+.05*n3,0,.99),hx('16020c 2c0616 480c20 68162a'),.8)[cav];im[cav&(edt(cav)<1.3)]=(30,3,14)
    # skin of the outer lip
    lip=m&(D<max(2.,.0009*ppm))&(vy<BOT+.012);im[lip]=ramp(np.clip(.80-.25*(X/w)+.05*n1,0,.99),hx('a83a48 cc5e5a e8866e f8ae88 ffd2a8 fff0d2'),.7)[lip]
    # the growth: knobbly cap standing off the right lip, tongues going up into the wall
    gx,gy=CXM+.0078,BOT+.0030;k_=m&(np.abs(vx-gx)<.001);gy=vy[k_].min()+.0005 if k_.any() else gy
    rr=np.random.default_rng(4);cap=np.zeros((h,w));lab=np.zeros((h,w));
    for i in range(17):
        a=rr.uniform(-2.9,-.2);q=rr.uniform(.0,1.);cx,cyy=gx+.0052*q*np.cos(a),gy+.0014+.0030*q*np.sin(a);r_=rr.uniform(.0017,.0028);z=1-((vx-cx)/r_)**2-((vy-cyy)/r_)**2;kk=z>cap;cap=np.where(kk,z,cap);lab=np.where(kk,(-.55*(vx-cx)+.6*(vy-cyy))/r_,lab)
    root=(((vx-gx)/(.0056+.0007*n3))**2+((vy-gy-.0022)/(.0074+.0010*n3))**2<1)&m
    for c_,l_ in((-.0032,.0092),(.0006,.0125),(.0036,.0078)):root|=m&(np.abs(vx-gx-c_-.0004*np.sin(vy*2500))<.0011*np.clip((l_-(vy-gy))/.004,0,1)**.5)&(vy-gy<l_)&(vy>gy)
    cap*=(not plain)
    capm=cap>0;root[:]=False;gm=capm;ol=gm&~(cv2.erode(gm.astype(np.uint8),np.ones((3,3)))>0);xx=X/(.00062*ppm);yy=Y/(.00062*ppm);cell=np.abs(np.sin(xx*1.7+n2)+np.sin(yy*1.9+n3*.6))
    im[root]=ramp(np.clip(.42+.16*(cell-1)+.06*n1,0,.99),hx('120e3a 20205e 323a8a 4c58b4 7480d4 a4aeec'),.8)[root]
    im[capm]=ramp(np.clip(.44+.42*lab+.12*cap+.05*n1,0,.99),hx('1e0c38 3c1a54 64286a 923c70 bc586e de8472 f4b088 ffd8ae fff2d8'),.7)[capm];im[ol]=(18,4,28);hl=capm&(lab>.62)&(cap>.12);im[hl]=(255,246,228)
    M=m|capm;o=(cv2.dilate(M.astype(np.uint8),np.ones((3,3)))>0)&~M;im[o]=(20,3,10);M|=o
    return dict(im=im,m=M,g=(float(mx(gx)),float(my(gy-.001))),os=(float(mx(CXM)),float(my(BOT))),gm=gm,cx=float(mx(CXM)))
o=dict(all=shot(4700,-.006,ox=-CXM*.35),plain=shot(4700,-.006,ox=-CXM*.35,plain=True),near=shot(10000,BOT+.0095,ox=.0025));pickle.dump(o,open(AD+'a/cut.pkl','wb'));print({k:(v['g'],v['os']) for k,v in o.items()});show([o['all'],o['near']],AD+'t/cut.png',k=1.7,bg=(12,26,44))
