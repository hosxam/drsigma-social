import sys;sys.path.insert(0,'/home/claude/px/vid/loosecork')
from r3 import *
from bake_people import P_,rec
from film3 import ramp
from PIL import Image,ImageDraw
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);OL=(22,14,30)
def relief(z,pal,base=.5,amp=.42,tint=0.,d=.8):
    gy,gx=np.gradient(z);N=np.stack([-gx,-gy,np.ones_like(z)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);v=base+amp*(N@np.array([-.55,-.62,.56])-.56)+tint;return ramp(np.clip(v,0,.99),pal,d)
def edge_(im,k,c=OL):e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=c
def poly(p):k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.array(p).round().astype(np.int32)],1);return k>0
def room(day):
    WL=hx('3a3a5e 4c5078 646c90 8088a4 9ca6ba b8c4cc') if not day else hx('7a3c48 a4545a c87468 e09880 f0bc9c fadcc0')
    glow=np.exp(-(((X-150)/120)**2+((Y-150)/130)**2));v=.40+.04*nz(30,3)+.015*nz(1.5,4)+(.10 if not day else .40)*glow-.12*Y/H;im=ramp(np.clip(v,0,.99),WL,.9)
    im[(X%50<1)&(Y<372)&(Y>268)]=(im[(X%50<1)&(Y<372)&(Y>268)]*.8).astype(np.uint8)
    k=(Y>268)&(Y<372);im[k]=(im[k]*(np.array([.62,.60,.78]))).astype(np.uint8);im[(Y>264)&(Y<268)]=(236,226,206) if day else (150,150,184);im[(Y>=268)&(Y<270)]=(60,50,70)
    fl=ramp(np.clip(.36+.05*nz(18,8,3)-.0009*(Y-372)+.10*day+.05*(np.sin((X-150)/(np.abs(Y-300)+1)*28)>.95),0,.99),hx('2c1a2c 4c2c3a 744a4a 9c6c5c c49478 e4bc98'),.9);k=Y>=372;im[k]=fl[k];im[(Y>=368)&(Y<373)]=(52,42,66)
    # window
    x0,y0,x1,y1=96,44,214,214;im[y0-8:y1+10,x0-8:x1+8]=OL;im[y0-7:y1+9,x0-7:x1+7]=(232,222,206) if day else (142,144,186)
    S_=hx('060a22 0c1238 161e54 24306e 344488 4a5a9c') if not day else hx('2c74c4 4090d8 60aee6 88c8f0 b4e0f6 dcf2fa f6fcff');s=ramp(np.clip(.12+.75*((Y-y0)/(y1-y0))+.06*nz(10,9,4),0,.99),S_,1.);im[y0:y1,x0:x1]=s[y0:y1,x0:x1]
    if day:
        r=np.hypot(X-200,Y-60);k=(r<17)&(Y<y1);im[k]=(255,250,214);k=(r>=17)&(r<30)&(BB<(30-r)/14)&(X<x1)&(X>x0)&(Y<y1);im[k]=(255,232,160)
    else:
        q=np.random.default_rng(3)
        for i in range(40):im[int(q.integers(y0+2,y0+110)),int(q.integers(x0+2,x1-2))]=(230,234,255)
        k=(np.hypot(X-188,Y-80)<12)&~(np.hypot(X-182,Y-76)<11);im[k]=(250,244,214)
    sea=(Y>172)&(Y<y1)&(X>x0)&(X<x1);g=ramp(np.clip(.35+.10*np.sin(Y*1.1+np.sin(X/7)*2)+.2*(Y-172)/40,0,.99),hx('0c4a78 146a98 2090b4 48b4c8 8cd8dc'),.9);im[sea]=g[sea];im[171:173,x0:x1]=(220,244,250)
    for px,ph,ln in((116,92,1),(190,112,-1)):
        q=bez([(px+4*ln,214),(px-2*ln,(214+ph)/2),(px+3*ln,ph)],16).astype(np.int32);cv2.polylines(im,[q],False,(40,44,60),4);cv2.polylines(im,[q],False,(120,84,66),2)
        for a in range(8):
            t=math.radians(-200+a*32);e=[(px+3*ln,ph),(px+3*ln+14*math.cos(t),ph+13*math.sin(t)-4),(px+3*ln+25*math.cos(t),ph+20*math.sin(t)+8)];q=bez(e,8).astype(np.int32);cv2.polylines(im,[q],False,(14,50,48),4);cv2.polylines(im,[q],False,(40,130,86),2)
    im[y1:y1+1,x0:x1]=OL
    fr=(226,214,196) if day else (142,144,186);im[y0:y1,153:157]=fr;im[y0:y1,157]=OL;im[126:130,x0:x1]=fr;im[130,x0:x1]=OL;im[y1+9:y1+16,x0-14:x1+14]=OL;im[y1+10:y1+15,x0-13:x1+13]=fr
    for sd,a,b in((-1,62,104),(1,206,248)):
        e=a if sd<0 else b;w=(X-a) if sd<0 else (b-X);k=(X>a+2*np.sin(Y/19))&(X<b+2*np.sin(Y/23+1))&(Y>34)&(Y<250+2*np.sin(X/3.));z=6*np.abs(np.sin((X+3*np.sin(Y/60)+nz(40,6)*2)/6.5))**.6;c=relief(z,hx('3c4a6c 5a6c90 8094b4 a6b8d0 c8d6e4 e4ecf4 fbfdff') if day else hx('140e28 241a40 38285a 503a72 6c5088 8c6c9e'),.52,.42,.01*nz(1.5,7));im[k]=c[k];edge_(im,k)
    im[30:34,54:256]=OL;im[31:33,54:256]=(214,178,110)
    # locker and lamp on the left
    k=(X>4)&(X<46)&(Y>330)&(Y<432);im[(X>2)&(X<48)&(Y>328)&(Y<434)]=OL;w=ramp(np.clip(.55-.006*(X-4)+.05*np.sin(Y/3+nz(9,2,6)*2),0,.99),hx('3a2028 5e3834 8a5844 b47e5c d8a87c f2d0a4'),.8);im[k]=w[k];im[378:380,6:45]=OL;im[352:356,20:31]=(240,214,150);im[402:406,20:31]=(240,214,150)
    k=(np.abs(X-25)<(10+(Y-286)*.32))&(Y>286)&(Y<312);g=ramp(np.clip(.8-.02*(X-20),0,.99),hx('a06428 d89a48 f8cc78 fff0c0'),.7);im[(np.abs(X-25)<12+(Y-286)*.32)&(Y>284)&(Y<314)]=OL;im[k]=g[k];im[314:329,23:28]=(120,90,70)
    if not day:
        r=np.hypot(X-25,(Y-300)*.9);k=(r<92)&(BB<.42*(1-r/92));im[k]=np.minimum(255,im[k].astype(int)+[60,40,14]).astype(np.uint8)
    return im
def bed(im,pp,day,br=0):
    """bed with raised back, her, and the sheet over bump and legs"""
    im=im.copy();dy=196;a,m=pp
    for x in(66,262):im[418:452,x-1:x+9]=OL;im[418:452,x:x+8]=(150,160,186);im[418:452,x+1:x+3]=(216,224,236);cv2.circle(im,(x+4,456),8,OL,-1);cv2.circle(im,(x+4,456),6,(76,80,110),-1);cv2.circle(im,(x+4,456),2,(200,206,220),-1)
    im[404:420,48:300]=OL;im[405:419,49:300]=(126,138,170);im[406:409,49:300]=(204,214,232)
    k=poly([(34,268),(62,250),(160,378),(150,396),(110,396)]);z=relief(6*noise(H,W,12,4),hx('4a5078 6e76a0 98a2c4 c0c8de e0e6f2 fafcff'),.62,.4,-.0035*(X-60));im[k]=z[k];edge_(im,k)
    k=(((X-66)*.62+(Y-272)*.78)/36.)**4+((-(X-66)*.78+(Y-272)*.62)/15.)**4<1;z=relief(5*nz(9,8),hx('8a86b0 b0aed0 d2d2ea ecedf8 ffffff'),.66,.4);im[k]=z[k];edge_(im,k)
    k=(X>70)&(Y>376)&(Y<406);z=ramp(np.clip(.80-.014*(Y-376)+.04*np.sin(X/9+Y/5),0,.99),hx('4a5078 6e76a0 98a2c4 c0c8de e0e6f2 fafcff'),.7);im[k]=z[k];edge_(im,k)
    A=np.zeros((H,W,3),np.uint8);M_=np.zeros((H,W),bool);A[dy:dy+300,8:]=a[:,:292];M_[dy:dy+300,8:]=m[:,:292];o=cv2.dilate(M_.astype(np.uint8),np.ones((3,3)))>0;im[o]=OL;im[M_]=A[M_]
    b=br
    from scipy.interpolate import splprep,splev
    top=np.array([(136,306),(141,290-b),(154,278-b),(174,270-1.5*b),(194,275-1.2*b),(210,291-b),(222,310),(236,322),(254,318),(274,322),(292,330),(302,332)],float);t_=splprep(top.T,s=0)[0];tp=np.stack(splev(np.linspace(0,1,120),t_),1)
    k=poly(np.concatenate([tp,[(302,424),(280,428),(250,423),(222,429),(190,424),(168,428),(152,420),(150,392),(146,366),(138,336)]]));k|=False
    # belly dome plus hanging folds
    dm=np.hypot((X-180)/48.,(Y-308)/44.);z=34*np.exp(-dm**2*.95)+6*np.exp(-(((X-256)/40)**2+((Y-338)/22)**2))*2
    fo=4.2*np.abs(np.sin((X+3*np.sin(Y/19)+nz(26,6)*3)/8.5))**.6*np.clip((Y-366)/30,0,1)+3.*np.sin((X*.5+Y*1.1+nz(18,5)*9)/7.)*np.clip(dm-.8,0,.6)*np.clip((380-Y)/20,0,1)+.12*np.sin(X*1.57)*np.sin(Y*1.57)
    s=relief(z+fo,hx('5c3410 8c5818 b88026 dca83c f0c85c fae088 fef0b8 fffae4'),.60,.62,.01*nz(1.4,6)-.0006*(Y-300));im[k]=s[k];edge_(im,k)
    e=k&((np.abs(Y-412-2*np.sin(X/9))<1.3)|(np.abs(Y-407-2*np.sin(X/9))<.8));im[e]=(255,255,255)
    # folded top hem
    P=np.array([(136,306),(140,336),(146,364)]);q=bez([tuple(p) for p in((139,302),(134,330),(146,366))],20).astype(np.int32);cv2.polylines(im,[q],False,OL,9);cv2.polylines(im,[q],False,(255,250,226),6);cv2.polylines(im,[q-[1,0]],False,(255,255,255),2)
    sh=(BB<.5)&(Y>424)&(Y<446)&(X>60);im[sh&(Y>452)]=(im[sh&(Y>452)]*.6).astype(np.uint8);return im
def stand(im,s,x,y,sc=.80):
    a,m=s;h,w=m.shape;A=np.float32([[sc,0,x-w*sc/2],[0,sc,y-h*sc]]);b=cv2.warpAffine(a,A,(W,H),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=OL;im[k]=b[k];q=k&(Y>y-21*sc/.8);im[q]=(im[q]*.16+np.array([14,18,40])).astype(np.uint8);return im

if __name__=='__main__':
    P=pickle.load(open(AD+'people.pkl','rb'));O={};O['wall']=room(1);L=[]
    im=O['wall']                                                       # steel trolley with a glove box instead of the bedside lamp
    c=room(1);sl=slice(284,434);
    yy=ramp(np.clip(.55+.03*nz(12,2),0,.99),hx('3a2028 5e3834 8a5844 b47e5c d8a87c f2d0a4'),.8)
    for b in(0,1,2):
        f=bed(np.full((H,W,3),(1,2,3),np.uint8),P['bed'][1],1,b);L.append((f,(f!=np.array([1,2,3])).any(-1)))
    O['bed']=L;pickle.dump(O,open(AD+'room.pkl','wb'));T=[]
    for i in(5,2):
        a=stand(O['wall'].copy(),P['mid'][i],236,446);f,m=L[0];a[m]=f[m];T.append(a)
    F=P['face'][0];show(T+[F['ims']['mum'],F['ims']['mid']],D+'tmp/r.png',k=1.3)
