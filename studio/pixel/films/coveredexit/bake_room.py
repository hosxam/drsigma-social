import sys;sys.path.insert(0,'/home/claude/px/vid/coveredexit')
from bake_people import *
def relief(z,pal,base=.5,amp=.42,tint=0.,d=.8):
    gy,gx=np.gradient(z);N=np.stack([-gx,-gy,np.ones_like(z)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);return ramp(np.clip(base+amp*(N@np.array([-.55,-.62,.56])-.56)+tint,0,.99),pal,d)
def edge_(im,k,c=OL):e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=c
PEACH=hx('5a2c34 8a4a48 b87058 dc9a74 f0c09a fcdcbc fff0dc')
def room():
    """maternity bay in the evening: blue tiles below, slate wall, peach curtain, wall lamp"""
    gl=np.exp(-(((X-176)/92)**2+((Y-150)/120)**2));v=.26+.035*nz(26,3)+.015*nz(1.5,4)+.42*gl;im=ramp(np.clip(v,0,.99),hx('141c3c 202c56 304072 465c90 6480ac 90aac8 c8d8e4'),.9)
    k=(Y>250)&(Y<404);tx,ty=(X%30),(Y-250)%22;v2=.44+.05*nz(9,8)+.10*(tx<2)+.10*(ty<2)-.16*((tx>28)|(ty>20))+.16*gl;t=ramp(np.clip(v2,0,.99),hx('0c2a40 144058 1e5c74 2e7c90 50a0aa 88c8c8 d0ece4'),.85);im[k]=t[k]
    im[243:251]=OL;im[244:250]=(232,214,188);im[248:250]=(170,140,130)
    f=Y>=404;fl=ramp(np.clip(.40+.05*nz(18,8,3)-.0012*(Y-404)+.07*(np.sin((X-150)/(np.abs(Y-330)+1)*24)>.94)+.10*gl,0,.99),hx('1a1430 2c2248 443664 625088 8a78ac b8a8cc'),.9);im[f]=fl[f];im[401:405]=OL
    # head wall unit: outlets, call light
    im[196:226,96:300]=OL;im[198:224,98:300]=(150,166,190);im[198:201,98:300]=(220,230,240);im[220:224,98:300]=(96,108,140)
    for x,c in((112,(64,170,110)),(134,(240,240,236)),(156,(236,190,70)),(262,(210,60,70))):cv2.circle(im,(x,211),8,OL,-1);cv2.circle(im,(x,211),7,c,-1);cv2.circle(im,(x,211),3,(36,34,54),-1);cv2.circle(im,(x-3,208),1,(255,255,255),-1)
    # lamp
    q=(np.abs(X-176)<(11+(Y-96)*.55))&(Y>96)&(Y<122);im[(np.abs(X-176)<13+(Y-96)*.55)&(Y>94)&(Y<125)]=OL;im[q]=ramp(np.clip(.92-.014*np.abs(X-170),0,.99),hx('b06428 e09a48 fccf78 fff0c0 fffbe6'),.7)[q];im[0:95,174:178]=(40,34,58);im[0:95,175:176]=(120,120,150)
    r=np.hypot((X-176)/1.1,(Y-128)*.8);k=(Y>124)&(r<100)&(BB<.40*(1-r/100));im[k]=np.minimum(255,im[k].astype(int)+[54,38,12]).astype(np.uint8)
    # curtain on a rail, left; and a strip on the right
    for a,b in((-4,84),(270,304)):
        k=(X>a)&(X<b+2.5*np.sin(Y/31))&(Y>46)&(Y<392+3*np.sin(X/4.));z=8*np.abs(np.sin((X+3*np.sin(Y/70)+nz(40,6)*2)/8.))**.6;c=relief(z,PEACH,.50+.0*X,.46,.012*nz(1.5,7)-.0004*(Y-150));im[k]=c[k];st=k&((Y.astype(int)//1-60)%46<3);im[st]=(im[st]*.55+np.array([70,120,150])*.45).astype(np.uint8);edge_(im,k)
    im[38:47,0:300]=OL;im[40:45,0:300]=(196,204,218);im[40:42,0:300]=(250,252,255);[cv2.circle(im,(x,48),3,(120,130,156),-1) for x in list(range(4,84,12))+[276,290]]
    return im
def bed(p):
    """bed from the side with her on it. transparent elsewhere"""
    im=np.full((H,W,3),(1,2,3),np.uint8);y=376
    for x in(30,262):im[y+34:y+74,x-1:x+9]=OL;im[y+34:y+74,x:x+8]=(150,160,186);im[y+34:y+74,x+1:x+3]=(226,234,244);cv2.circle(im,(x+4,y+80),9,OL,-1);cv2.circle(im,(x+4,y+80),7,(76,80,110),-1);cv2.circle(im,(x+4,y+80),2,(210,216,230),-1)
    im[y+20:y+38,2:300]=OL;im[y+22:y+36,3:300]=(118,132,168);im[y+22:y+25,3:300]=(204,214,232)
    k=(X>4)&(Y>y-3)&(Y<y+23);im[(X>2)&(Y>y-5)&(Y<y+24)]=OL;z=ramp(np.clip(.82-.016*(Y-y)+.05*np.sin(X/9+Y/5),0,.99),LIN,.7);im[k]=z[k]
    k=(X<14)&(Y>300)&(Y<y+30);im[(X<16)&(Y>298)&(Y<y+32)]=OL;c=ramp(np.clip(.7-.03*X,0,.99),LIN,.7);im[k]=c[k]                       # head board
    a,m=p;dy=y+4-int(np.nonzero(m[:,90])[0].max())+8;A=np.float32([[1,0,10],[0,1,dy]]);aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    # blanket hanging over the edge
    x0=136;k=(X>x0+2*np.sin(Y/9))&(X<296)&(Y>y-26)&(Y<y+44+4*np.sin(X/13.)+3*np.sin(X/5.));z=5*np.abs(np.sin((X+4*np.sin(Y/25)+nz(30,6)*2)/9.))**.7*np.clip((Y-y+10)/24,0,1);c=relief(z,P_['coral'],.52,.5,.01*nz(1.5,7)-.002*(Y-y));h=(Y>y+33+4*np.sin(X/13.)+3*np.sin(X/5.))&(Y<y+39+4*np.sin(X/13.)+3*np.sin(X/5.))
    im[mm]=aa[mm];cl=mm&(X>x0)&(Y>y-14);yw=y+3*np.sin(X/12.)+2*np.sin(X/5.+1);im[k&((Y>yw)|~mm)]=c[k&((Y>yw)|~mm)];im[k&h]=(255,240,226)
    o=k|mm;o2=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k&~mm;im[o2]=OL
    return im,(im!=np.array([1,2,3])).any(-1)
def stand(im,s,x,y,sc):
    a,m=s;h,w=m.shape;A=np.float32([[sc,0,x-w*sc/2],[0,sc,y-h*sc]]);b=cv2.warpAffine(a,A,(W,H),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0]=OL;im[k]=b[k];q=k&(Y>y-33*sc);im[q]=(im[q]*.16+np.array([16,18,44])).astype(np.uint8)
def blurbg(im):
    a=cv2.resize(im[60:320,30:180],(75,130),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(W,H),interpolation=0);return (a*.62).astype(np.uint8)
def padv(on=1):
    """a folded pad on a steel tray: one small red patch"""
    im=ramp(np.clip(.46+.05*nz(20,3)+.2*np.exp(-(((X-110)/90)**2+((Y-180)/120)**2)),0,.99),hx('0c2a40 144058 1e5c74 2e7c90 50a0aa 88c8c8'),.9)
    def rr(x0,y0,x1,y1,r):dx=np.maximum(np.maximum(x0+r-X,X-x1+r),0);dy=np.maximum(np.maximum(y0+r-Y,Y-y1+r),0);return np.hypot(dx,dy)-r
    sh=rr(36,158,280,404,30)<0;im[sh]=(im[sh]*.4).astype(np.uint8);d=rr(24,140,270,386,30);k=d<0;v=.58+.18*np.sin((X+Y)/33.)+.05*np.sin(X*1.7)-.12*(d>-14)*1.+.25*((d>-16)&(d<-12));im[d<2]=OL;im[k]=ramp(np.clip(v,0,.99),hx('3c4460 6470 8c98b4 b4c0d4 dce4ee ffffff'.replace('6470','646e90')),.8)[k]
    if not on:return im
    ro=math.radians(-16);u=(X-147)*math.cos(ro)+(Y-262)*math.sin(ro);w=-(X-147)*math.sin(ro)+(Y-262)*math.cos(ro);g=np.maximum(np.abs(u)-52,0);d=np.hypot(g,w)-(44-10*np.exp(-(u/34)**2));k=d<0;s2=np.roll(np.roll(k,9,0),8,1)&~k;im[s2]=(im[s2]*.55).astype(np.uint8);im[d<2]=OL
    z=np.sqrt(np.clip(-d,0,16))*4+1.2*np.sin(u*.8)*np.sin(w*.8)*(d<-12);c=relief(z,hx('7a7ea0 a8accc cfd4e6 ecf0f8 ffffff'),.72,.5,.02*nz(1.5,3));im[k]=c[k];im[k&(np.abs(d+11)<1)]=(150,156,190)
    e=(u-6)**2/15**2+(w+1)**2/10**2+.16*nz(5,7)+.12*np.sin(np.arctan2(w,u)*5);b=k&(e<1);c=ramp(np.clip(.62-.32*e+.04*nz(2,5),0,.99),hx('5a0818 8c1424 b8222e d83c3c'),.8);im[b]=c[b];im[k&(e>=1)&(e<1.35)&(BB<.55)]=(226,130,130);return im
if __name__=='__main__':
    P=pickle.load(open(AD+'people.pkl','rb'));R=room();O=dict(wall=R,bed=[bed(p) for p in P['her']],blur=blurbg(R),pad=padv(),tray=padv(0));pickle.dump(O,open(AD+'room.pkl','wb'))
    a=R.copy();stand(a,P['mid'][5],206,470,.92);f,m=O['bed'][0];a[m]=f[m];b=R.copy();stand(b,P['mid'][2],214,470,.92);b[m]=f[m];show([a,b,O['blur'],O['pad']],D+'tmp/r.png',k=1.5)
