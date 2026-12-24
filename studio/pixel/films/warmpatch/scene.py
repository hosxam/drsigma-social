"""moving macro world: cut window of the eye, tears, germs, lid and gauze ; plus slit lamp, dish, finger, bed"""
from folk import *
import macro as MA
ST,(LT,LTM,_)=(lambda o:(o['st'],o['lid']))(MA.load());GAP=46
EDGE=250+MA.drop(np.arange(W)+.5)                                   # canvas row of the cut edge per column
YG,XG=np.mgrid[0:H,0:W].astype(float)
def _sky():
    n=noise(H,W,30,3);v=.30+.55*np.exp(-(((XG-60)/150)**2+((YG-60)/150)**2))+.05*n;im=ramp(np.clip(v,0,.99),hx('1c1a4a 2e2c6e 4a4694 7a64ac b084b4 e0a4a4 f6c698 fee6b4 fff6dc'),.9);r=np.random.default_rng(4)
    for i in range(13):
        x,y,R=r.uniform(0,W),r.uniform(-10,180),r.uniform(9,30);d=np.hypot(XG-x,YG-y);k=(d<R)&(BT<.34+.3*(d>R-2.5));im[k]=np.clip(im[k]*.55+np.array([[255,226,160],[190,220,255],[255,180,150]][i%3])*.45,0,255).astype(np.uint8)
    return im
SKY=_sky();GP=hx('0a2410 145020 1e7a2c 34a63c 62cc50 a2ea76 e2ffb4');GP2=hx('3a0a3a 6a1a5a 9a2e7a c84e96 ea84b0 ffc0d0 fff0f0')
def rod(im,x,y,a,t=0.,sc=1.,pinch=0.,L=9.,al=1.,seed=0):
    """one germ: rounded rod with a single whip. pinch 0..1 = about to split"""
    L=L*(1+.75*pinch)*sc;r=4.7*sc;ca,sa=math.cos(a),math.sin(a);P=[]
    for i in range(12):u=i/11;d=L+r+u*20*sc;w=math.sin(u*9-t*13+seed)*(1.2+2.4*u)*sc;P.append((x-ca*d-sa*w,y-sa*d+ca*w))
    P=np.round(np.array(P)).astype(np.int32);cv2.polylines(im,[P],False,(10,34,16),2);cv2.polylines(im,[P],False,(126,206,112),1)
    R=int(L+r+3);x0,x1,y0,y1=max(0,int(x)-R),min(im.shape[1],int(x)+R+1),max(0,int(y)-R),min(im.shape[0],int(y)+R+1)
    if x1<=x0 or y1<=y0:return
    Y,X=np.mgrid[y0:y1,x0:x1];dx,dy=X-x,Y-y;u=dx*ca+dy*sa;w=-dx*sa+dy*ca;rr=r*(1-.78*pinch*np.exp(-(u/(2.6*sc))**2));du=np.maximum(np.abs(u)-L,0);d=np.hypot(du,w)-rr;b=np.tile(B8,((y1-y0)//8+2,(x1-x0)//8+2))[:y1-y0,:x1-x0];q=im[y0:y1,x0:x1]
    m=d<1.2;q[m]=(6,22,10);m=d<0;h=np.sqrt(np.clip(1-(w/r)**2-(du/r)**2,0,1));v=.22+.46*h-.055*(dx*.45+dy*.75)/sc*.9+.08*np.sin(u*1.7+seed);v=np.where((np.abs(w+r*.38)<.9*sc)&(np.abs(u+1)<L*.72),v+.35,v);q[m]=GP[np.clip(np.floor(np.clip(v,0,.99)*7+b*.7),0,6).astype(int)][m]
def drop(im,x,y,r,kind='med',st=1.):
    """falling drop, stretched"""
    pal={'med':hx('0a3a5a 1674a4 34aee0 86daf8 dcf8ff ffffff'),'ster':hx('3a0c4a 6e1e86 a840c0 d480e4 f4ccfa ffffff'),'tear':hx('2a5a78 5a98b8 92cce0 c8ecf6 f2feff ffffff')}[kind];R=int(r*2.6)+2;x0,x1,y0,y1=max(0,int(x)-R),min(W,int(x)+R),max(0,int(y)-R),min(H,int(y)+R)
    if x1<=x0 or y1<=y0:return
    Y,X=np.mgrid[y0:y1,x0:x1].astype(float);dy=Y-y;rr=np.where(dy<0,r*np.clip(1+dy/(r*(1.2+st)),0,1)**.75,np.sqrt(np.clip(r*r-dy*dy,0,None)));d=np.abs(X-x)-rr;b=np.tile(B8,((y1-y0)//8+2,(x1-x0)//8+2))[:y1-y0,:x1-x0];q=im[y0:y1,x0:x1];m=(d<1.3)&(dy<r+1.4)&(dy>-r*(1.2+st)-1);q[m]=(10,18,40);m=(d<0)&(dy<r);v=.62-.30*(X-x)/r-.16*dy/r+.25*((X-x+r*.35)**2+(dy+r*.1)**2<(r*.28)**2);v=np.where((X-x>r*.35)&(dy>0),v+.22,v);q[m]=pal[np.clip(np.floor(np.clip(v,0,.99)*6+b*.6),0,5).astype(int)][m]
def splash(im,x,y,q,kind='med',n=10,pw=1.,seed=0):
    """q seconds after impact"""
    if not 0<=q<.55:return
    r=np.random.default_rng(seed);c={'med':(134,218,248),'ster':(212,128,228),'tear':(200,236,246)}[kind]
    for i in range(n):
        a=r.uniform(-2.7,-.44);v=r.uniform(50,130)*pw;X=x+math.cos(a)*v*q;Y=y+math.sin(a)*v*q+260*q*q;R=max(1,int(3.4*(1-q/.6)*r.uniform(.6,1.2)));cv2.circle(im,(int(X),int(Y)),R+1,(14,30,60),-1);cv2.circle(im,(int(X),int(Y)),R,c,-1);cv2.circle(im,(int(X)-1,int(Y)-1),max(0,R-2),(255,255,255),-1)
    if q<.3:cv2.ellipse(im,(int(x),int(y)),(int(8+110*q),int(3+22*q)),0,0,360,(240,252,255),1)
def lens(im,oy,lift=0.):
    """thin clear shell lying just above the surface"""
    x=np.arange(W);y=EDGE+oy-GAP*.92-lift-.0011*(x-150)**2*0;h=np.zeros(W)
    for j,(dy,al,c) in enumerate(((0,1,(210,250,255)),(1,1,(120,214,238)),(2,.85,(90,196,232)),(3,.7,(100,200,236)),(4,.7,(120,210,240)),(5,.7,(110,204,236)),(6,.8,(120,214,238)),(7,1,(60,140,190)),(8,1,(20,50,90)))):
        Y=(y+dy).astype(int);k=(Y>=0)&(Y<H);k&=BT[np.clip(Y,0,H-1),x]<=al;im[Y[k],x[k]]=c
    k=(np.abs(x-86)<24);im[(y[k]+3).astype(int),x[k]]=(255,255,255);im[(y[k]+4).astype(int),x[k]]=(255,255,255)
GRC=hx('06240c 0c4a16 148020 34b82c 7ee63c c8ff6a f6ffc0')
def mac(t,k=0.,lid=None,pad=None,oy=0,wet=0.,dye=0.,still=0.,back=None):
    """k hole stage 0..1 ; lid = left end of the lid in px (None = away) ; pad = gap px between gauze and lid (None = away) ; wet extra tear height"""
    s=ST[int(round(cl(k)*(MA.NS-1)))];a=80-oy;sl=np.s_[a:a+H];m=s['m'][sl];im=np.empty((H,W,3),np.uint8);sk=SKY if back is None else back;im[:]=sk;c=s['im'][sl];im[m]=c[m];hit=s['hit'][sl];top=hit>0;E=EDGE+oy
    if dye>0:
        d=s['dye'][sl]&(BT<dye*1.1);g=c.mean(-1)/255;im[d]=ramp(np.clip(g*.85+.12+.08*math.sin(t*5),0,.99),GRC,.6)[d]
    # light sliding over the wet surface
    if still<1:
        w=np.sin(hit*.11-t*3.4+XG*.045+1.2*np.sin(XG*.03+t));k_=top&(w>.90)&(BT<.75*(1-still));im[k_]=np.clip(im[k_].astype(int)+54,0,255)
    # tear layer standing on the cut edge
    amp=(1.6+wet*.10)*(1-still);lv=5+wet+amp*np.sin(np.arange(W)*.055+t*5)+amp*.6*np.sin(np.arange(W)*.13-t*7);ye=(E-lv)[None];ed=E[None]
    if still>0:ye=lp(ye,(E-GAP)[None],still)
    f=(YG>ye)&(YG<ed);c1=np.array([150,214,232]) if still<.5 else np.array([255,206,140]);al=.40 if still<.5 else .22;im[f]=(im[f]*(1-al)+c1*al).astype(np.uint8);l=f&(YG<ye+1.2)&(still<.5);im[l]=(248,255,255)
    if lid is not None:
        u=np.round(XG-lid).astype(int);h=np.floor(ed-GAP-YG).astype(int);sh=top&(u>-6)&(hit>0);im[sh]=(im[sh]*.66).astype(np.uint8);k_=(h>=0)&(h<MA.LH)&(u>=0)&(u<MA.LW);q=np.zeros((H,W),bool);q[k_]=LTM[h[k_],u[k_]];im[q]=LT[h[q],u[q]]
        k_=(h<0)&(h>-7)&(u>14)&(BT<.6);im[k_]=(im[k_]*.6).astype(np.uint8)
        if lid>-60:                                    # lashes on the outer corner of the rim
            for i in range(9):
                x0=lid+3+i*2.2;j=int(cl(x0,0,W-1));y0=E[j]-GAP-34-i*4.2;P=bez([(x0,y0),(x0-24,y0-2+i),(x0-44-3*i,y0-30-2*i)],9);cv2.polylines(im,[np.round(P).astype(np.int32)],False,(18,8,16),2)
        if pad is not None:
            hp=np.floor(ed-GAP-MA.LH-pad-YG).astype(int);k_=(hp>=0)&(hp<MA.GH);uu=(u+40)%MA.LW;im[k_]=LT[hp[k_]+MA.LH,uu[k_]];k_=(hp<0)&(hp>-pad*.6-1)&(h>=MA.LH)&(BT<.5);im[k_]=(im[k_]*.6).astype(np.uint8)
    return im
def warm(v,k,t=0.):
    """hot still air under the patch"""
    if k<=0:return v
    d=np.hypot((np.arange(VW)[None]-135)/200,(np.arange(VH)[:,None]-215)/300);g=np.clip(1.16-.42*d**2,.4,1.2)[...,None]*np.array([1.16,.82,.50])*(1+.03*math.sin(t*2.6));return np.clip(v*(1-k)+(v*g+np.array([20,4,0]))*k,0,255).astype(np.uint8)
def heat(v,t,k):
    """slow shimmer: rows slide by a pixel"""
    if k<=0:return v
    o=np.round(1.25*k*np.sin(np.arange(VH)*.16-t*4.2)).astype(int);x=(np.arange(VW)[None]+o[:,None]).clip(0,VW-1);return v[np.arange(VH)[:,None],x]
def motes(im,t,n,oy,speed,seed=5,col=(236,214,190)):
    """loose dirt in the tear layer"""
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform()*W+speed*t*r.uniform(.6,1.2))%W;y=EDGE[int(x)]+oy-r.uniform(8,GAP-6)+1.2*math.sin(t*1.5+i);cv2.circle(im,(int(x),int(y)),1+int(r.random()<.3),(90,60,50),-1);im[int(y),int(x)]=col
# ------------------------------------------------ eyeball
EY=pickle.load(open(A_+'eye.pkl','rb'));BGE=bgd('140c2e 22164a 382768 57408c 7c62ac',6,(90,150,120))
def ball(t,i,spot=1.,ln=(0.,0.),lensa=1.,green=0.,blue=0.,slit=None):
    """real eye mesh; ln = lens shift, slit = x of a light slit"""
    f=EY[int(round(cl(i,0,12)))];im=BGE.copy();dust(im,t,18,0,300);y0=112;yb=int(round(1.4*math.sin(t*2)));R=np.s_[y0+yb:y0+yb+300,0:300];q=im[R];b=BT[:300,:300];e,em=f['e'];q[em]=e[em];c,cm=f['c'];q[cm]=np.clip(q[cm]*.74+c[cm]*.26,0,255).astype(np.uint8)
    k=cm&(f['sp']<1.0+.10*np.sin(np.arange(300)*.6)[None])&(spot>.1);h=cm&(f['sp']<1.75)&(b<.42)&(spot>.1);q[h]=(q[h]*.4+np.array([232,228,214])*.6).astype(np.uint8);q[k]=np.where((b[k]<.5)[:,None],(250,246,232),(234,226,206))
    if blue>0:im[:]=np.clip(im*np.array([.34,.46,1.02])*blue+im*(1-blue),0,255).astype(np.uint8)
    if slit is not None:
        x=np.arange(300)[None]-slit-.0012*(np.arange(300)[:,None]-150)**2;k=em&(np.abs(x)<4);q[k]=np.clip(q[k]*1.25+np.array([60,80,120]),0,255).astype(np.uint8)
    if green>0:
        k=cm&(f['sp']<1.15)&(b<green*1.1);q[k]=np.where((b[k]<.55)[:,None],(150,255,60),(224,255,130));k=cm&(f['sp']<2.1)&(f['sp']>1.15)&(b<.40*green);q[k]=(70,210,70)
    if lensa>0:
        l,lm=f['l'];M_=np.float32([[1,0,ln[0]],[0,1,ln[1]+y0+yb]]);L_=cv2.warpAffine(l,M_,(W,H),flags=0);K=cv2.warpAffine(lm.astype(np.uint8),M_,(W,H),flags=0);kk=K>0;im[kk&(BT<.95)]=np.clip(im[kk&(BT<.95)]*.80+L_[kk&(BT<.95)]*.14+np.array([6,22,30]),0,255).astype(np.uint8);e_=kk&~(cv2.erode(K,np.ones((3,3)))>0);im[e_]=(130,240,255);e_=(cv2.dilate(K,np.ones((3,3)))>0)&~kk;im[e_]=(16,40,70)
    return im,(f['px'][0][0],f['px'][0][1]+y0+yb),(f['px'][1][0],f['px'][1][1]+y0+yb)
# ------------------------------------------------ night: asleep with lenses in
def _bed():
    im=ROOM.copy().astype(float);im=im*np.array([.42,.50,.86]);im=np.clip(im,0,255).astype(np.uint8);n1=noise(H,W,1.1,3);n3=noise(H,W,12,7)
    PL=hx('1c2450 2e3a74 46569a 6478b8 88a0d2 b0c4e6 d8e4f6 f4f8ff');yt=262+22*((XG-70)/120)**2*np.sign(1)+3*np.sin(XG/23);k=(YG>yt)&(XG<206+8*np.sin(YG/20));v=.70+.05*n1+.09*n3-.0030*(YG-262)-.0012*XG;im[k]=ramp(np.clip(v,0,.99),PL,.8)[k];im[k&(YG<yt+2)]=(236,244,255)
    k=YG>366+4*np.sin(XG/31);im[k]=ramp(np.clip(.60+.10*n3+.05*n1+.10*np.sin((XG+YG*.6)/17)-.0022*(YG-366),0,.99),hx('181a44 262c66 3a4688 5466a8 7690c6 a0b8de cadcf2'),.8)[k];return im
BEDIM=_bed();NB=np.array([.70,.76,1.08])
def _case():
    """plain two-well lens case on the night table"""
    im=np.zeros((H,W,3),np.uint8);m=np.zeros((H,W),bool);n1=noise(H,W,1.1,3);k=YG>452;im[k]=ramp(np.clip(.6+.10*np.sin(YG*.9+3*np.sin(XG/40))+.05*n1-.004*(YG-452),0,.99),hx('2a1230 482048 6a3458 8c4e66 ae7078'),.8)[k];m|=k;im[(YG>=452)&(YG<454)]=(220,160,170)
    WP=hx('2a3560 4a5c8c 7288b4 9cb2d4 c4d6ec e8f2fc ffffff')
    for cx,c in((196,hx('0a3a5a 1674a4 34a6d8 7ed2f2 d6f4ff')),(256,hx('5a1a4a 96306e cc5490 ee90b4 ffd8e4'))):
        d=((XG-cx)/29)**2+((YG-436)/12)**2;k=(np.abs(XG-cx)<29)&(YG>436)&(YG<452)&(((XG-cx)/29)**2+((YG-446)/12)**2<1.0)|(d<1);im[k]=ramp(np.clip(.60-.012*(XG-cx)-.014*(YG-436)+.03*n1,0,.99),WP,.7)[k];m|=k;k=((XG-cx)/23)**2+((YG-435)/8.5)**2<1;im[k]=ramp(np.clip(.55+.012*(XG-cx)+.03*(YG-435),0,.99),c,.7)[k];k=((XG-cx+7)/6)**2+((YG-432)/2)**2<1;im[k]=(255,255,255)
    k=(np.abs(XG-226)<5)&(np.abs(YG-442)<5);im[k]=WP[3];m|=k;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(14,10,34);m|=o;return im,m
CASE=_case()
def bed(t):
    im=BEDIM.copy();b=.8*math.sin(t*2.2);a=np.clip(MB.face(open=(0,0),red=.5)*NB,0,255).astype(np.uint8);m=MB.m;dx,dy=172-200,262-150;x0=max(0,-dx);y1=300;q=im[dy:dy+300,0:W];A=a[:,x0:x0+W];K=m[:,x0:x0+W].copy()
    if K.shape[1]<W:K=np.pad(K,((0,0),(0,W-K.shape[1])));A=np.pad(A,((0,0),(0,W-A.shape[1]),(0,0)))
    o=(cv2.dilate(K.astype(np.uint8),np.ones((3,3)))>0)&~K;q[o]=(12,10,34);q[K]=A[K]
    # blanket over the chest, breathing
    bl=(XG>196+18*np.sin(YG/33)+.10*(YG-300))&(YG>300+b*1.5+.9*(228-XG)*.0+10*np.sin(XG/29));v=.62+.12*np.sin((XG*.8-YG*.5)/13+b*.2)+.03*noise(H,W,1.1,3)-.0012*(YG-300);c=ramp(np.clip(v,0,.99),hx('3a1650 5c2672 843c92 aa5cac cc88c6 e8bcde fbe6f4'),.8);im[bl]=c[bl];cs,cm=CASE;im[cm]=cs[cm];return im
def bedeye():
    k=np.hypot(MB.X+36.5,MB.Y-806);j=np.unravel_index(np.argmin(k),k.shape);return j[1]-28,j[0]+112
# ------------------------------------------------ the specialist at the slit lamp
def _doc():
    d=pickle.load(open(A_+'doc.pkl','rb'));im=d['im'].copy();i=im.astype(int);k=d['m']&(i[...,1]>i[...,0]+12)&(i[...,1]>i[...,2]-4);g=i.max(-1)/255.;WT=hx('3a4468 5c6a94 8494b8 aab8d2 ccd6e6 e6ecf4 f8fafd ffffff');c=ramp(np.clip(g*1.02-.02,0,.97),WT,.7);im[k]=c[k];return im,d['m']
DIM,DMK=_doc()
def _clin():
    n1=noise(H,W,1.1,3);n3=noise(H,W,20,8);im=ramp(np.clip(.36+.06*n3+.02*n1+.30*np.exp(-(((XG-150)/80)**2+((YG-190)/90)**2)),0,.99),hx('06141e 0a2430 103846 18505e 266c78 3c8c94 62aeb0'),.9)
    for x in range(-10,310,38):k=np.abs(XG-x)<.7;im[k]=(im[k]*.7).astype(np.uint8)
    # chart of light on the wall
    k=(np.abs(XG-150)<26)&(np.abs(YG-70)<34);im[k]=ramp(np.clip(.8+.03*n1,0,.99),hx('7a9aa0 a8c4c4 d8e8e2 f6fcf4'),.6)[k];
    for j,(y,w) in enumerate(((50,12),(66,9),(80,7),(92,5))):
        for i in range(-j//2-0,j//2+2):
            x=150+i*(w+6)-(w+6)//2*(j%2==0)*0;kk=(np.abs(XG-x)<w/2)&(np.abs(YG-y)<w/2)&~((np.abs(XG-x-1)<w/4)&(np.abs(YG-y)<w/6));im[kk&k]=(20,40,50)
    return im
CLIN=_clin();ME=hx('0c1420 1c2a3c 34465c 566a82 8296ac b2c2d0 e0e8ee ffffff')
def met(im,x0,y0,x1,y1,vert=True):
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1));im[y0-1:y1+1,x0-1:x1+1]=(8,12,20);h,w=y1-y0,x1-x0;u=(np.arange(w)[None]/w if vert else np.arange(h)[:,None]/h)*np.ones((h,w));im[y0:y1,x0:x1]=ramp(np.clip(.30+.62*np.exp(-((u-.3)/.22)**2)-.15*(u>.8),0,.99),ME,.7)
MS=.84
def lamp(t,on=0.):
    im=CLIN.copy();yb=int(round(math.sin(t*2)))
    e=np.argwhere((np.abs(MP.Y-806)<3)&MP.f);px,py=e[:,1].max(),e[e[:,1].argmax(),0];mx,my=36,262;ex,ey=mx+(px-150)*MS,my+(py-170)*MS
    met(im,ex-18,112,ex-11,392);met(im,ex-18,112,ex+4,119,False);met(im,ex-24,ey+66,ex+8,ey+74,False)
    pa=MP.face(open=(1.,1.),red=.8);put(im,pa,MP.m,mx,my,MS);im[int(ey)+58:int(ey)+67,int(ex)-26:int(ex)+2]=(238,240,246);im[int(ey)+66,int(ex)-26:int(ex)+2]=(90,100,120);met(im,ex-30,ey-46,ex-4,ey-39,False)
    put(im,DIM,DMK,246,262+yb,.80)
    k=YG>388;im[k]=ramp(np.clip(.60-.005*(YG-388)+TBN,0,.99),ME,.7)[k];im[388:390]=(236,244,250)
    ey=int(ey);x0=int(ex)+30;met(im,x0+22,ey+12,x0+30,390);met(im,x0-6,380,x0+60,390,False);met(im,x0+4,ey-13,x0+44,ey+13,False);met(im,x0+42,ey-8,x0+56,ey+8,False);met(im,x0-5,ey-9,x0+5,ey+9,False);met(im,x0-14,ey+34,x0-2,ey+92);met(im,x0-14,ey+84,x0+30,ey+92,False);im[ey+37:ey+46,x0-12:x0-4]=(120,220,255)
    cv2.circle(im,(x0+44,352),9,(8,12,20),-1);cv2.circle(im,(x0+44,352),7,(90,110,134),-1);cv2.circle(im,(x0+42,350),3,(224,234,242),-1)
    if on>0:
        P=np.array([(x0-12,ey+34),(x0-3,ey+34),(ex+1,ey+5),(ex+1,ey-6)],np.int32);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[P],1);k=(k>0)&(BT<.68*on);im[k]=np.clip(im[k]*.45+np.array([90,150,190]),0,255).astype(np.uint8);cv2.circle(im,(int(ex)-1,ey),int(2+2*on+math.sin(t*6)),(226,248,255),-1)
    return im,(ex,ey)
TBN=.03*noise(H,W,1.1,3)
# ------------------------------------------------ the sample: swab on a plate
def _dish():
    im=bgd('0c1c26 14303c 204a56 306a72 4a8c90',9,(100,150,120));n1=noise(H,W,1.1,3);n3=noise(H,W,9,5);dx,dy=(XG-150)/122,(YG-262)/112;d=np.hypot(dx,dy);s=np.hypot((XG-158)/124,(YG-274)/114);im[(s<1)&(d>=1)]=(im[(s<1)&(d>=1)]*.5).astype(np.uint8);k=d<1;im[k]=ramp(np.clip(.52-.5*(dx+dy)*.5+.03*n1,0,.99),hx('4a6a80 7898ac a8c4d0 d4e6ec f6fcfe'),.7)[k];k=d<.93;im[k]=ramp(np.clip(.62-.16*(dx+dy)+.05*n3+.02*n1+.2*np.clip(d-.8,0,1),0,.99),hx('7a1420 9c2028 bc3032 d44c44 e8705c f49a80'),.8)[k];k=np.abs(d-.93)<.008;im[k]=(80,16,30);k=np.abs(d-1)<.008;im[k]=(20,30,44);k=(np.abs(d-.965)<.012)&(dx+dy<-.4);im[k]=(255,255,255);return im
DISH=_dish()
def sample(t,u):
    im=DISH.copy();q=np.linspace(0,1,150);px=150+82*np.sin(q*21)*(.55+.45*q)*1.;py=196+136*q;n=int(u*150)
    if n>2:P=np.stack([px,py],1)[:n];cv2.polylines(im,[np.round(P).astype(np.int32)],False,(150,30,40),6);cv2.polylines(im,[np.round(P-[0,1]).astype(np.int32)],False,(250,196,170),3)
    r=np.random.default_rng(7)
    for i in range(0,max(0,n-14),3):x,y=px[i]+r.uniform(-3,3),py[i]+r.uniform(-3,3);R=int(cl((n-14-i)/40)*r.uniform(1.5,4));cv2.circle(im,(int(x),int(y)),R+1,(110,60,30),-1);cv2.circle(im,(int(x),int(y)),R,(196,236,130),-1);im[int(y)-1,int(x)-1]=(255,255,230)
    x,y=px[min(n,149)],py[min(n,149)];e=(x+150,y-170);cv2.line(im,(int(x)+5,int(y)+6),(int(e[0])+5,int(e[1])+10),(110,24,34),6);cv2.line(im,(int(x),int(y)),(int(e[0]),int(e[1])),(30,30,50),8);cv2.line(im,(int(x),int(y)),(int(e[0]),int(e[1])),(224,232,240),5);cv2.line(im,(int(x)-1,int(y)-1),(int(e[0])-1,int(e[1])-1),(255,255,255),1)
    for j in range(9):cx,cy=x+j*2.1,y-j*2.4;cv2.circle(im,(int(cx),int(cy)),7-abs(j-3)//2,(70,66,96) if j==8 else (240,240,248),-1)
    for j in range(40):a=r.uniform(0,6.28);R=r.uniform(3,8);cv2.line(im,(int(x+6),int(y-7)),(int(x+6+R*math.cos(a)*1.2),int(y-7+R*math.sin(a)*1.3)),[(250,250,255),(206,206,224),(255,255,255)][j%3],1)
    return im
# ------------------------------------------------ sore finger
_f=pickle.load(open(A_+'hpt.pkl','rb'))['pt'];FIM,FM=_f['im'],_f['m'];BGF=bgd('2a1030 441c48 663064 8c4c80 b4709a',12,(110,150,130))
def finger(t,q,sore=1.):
    """q 0..1 plaster wraps round the finger"""
    im=BGF.copy();dust(im,t,20,0,300);yb=int(round(1.5*math.sin(t*2.4)));f=FIM.copy();hs=((XG-137)/22)**2+((YG-176)/26)**2;k=FM&(BT<np.clip(1.15-hs,0,.7)*sore);f[k]=np.clip(f[k]*np.array([1.08,.66,.60]),0,255).astype(np.uint8);put(im,f,FM,W/2,H/2+yb+20)
    if q>0:
        th=math.radians(14);cx,cy=135,196+yb+lp(-46,0,ss(q,0,.55));u=(XG-cx)*math.cos(th)+(YG-cy)*math.sin(th);v=-(XG-cx)*math.sin(th)+(YG-cy)*math.cos(th);hw=lp(56,31,ss(q,.5,1.));bend=lp(0,.007,ss(q,.5,1.));vv=v-bend*u*u;k=(np.abs(vv)<17)&(np.abs(u)<hw);o=(np.abs(vv)<18.5)&(np.abs(u)<hw+1.5)&~k;s=(np.abs(vv-5)<18)&(np.abs(u-4)<hw+1)&~k&~o;im[s]=(im[s]*.6).astype(np.uint8);im[o]=(16,30,56)
        c=ramp(np.clip(.70-.007*(u+20)-.012*vv-.22*np.clip(np.abs(u)/hw-.7,0,1)*(q>.6),0,.99),hx('103a6a 1a5a9a 2c80c8 56a8e4 94d0f6 d6f0fe'),.7);im[k]=c[k];p=k&(np.abs(u)<13);im[p]=ramp(np.clip(.8-.007*(u+10)-.01*vv,0,.99),hx('2c80c8 6cb6ea a4d8f8 d8f0fe f6fcff'),.7)[p];h=k&(np.abs(u)>17)&((np.round(u)%6)<1.6)&((np.round(vv)%6)<1.6);im[h]=(16,70,130)
    return im
