"""one tall cut: shirt, skin, fat, muscle, thin lining, belly space, FRONT wall of the first part of the duodenum, its lumen"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from kit import _b
AA='/home/claude/px/vid/woodenbelly/a/'
pk=lambda n:pickle.load(open(AA+n+'.pkl','rb'))
SW,SH_=360,860;YS,XS=np.mgrid[0:SH_,0:SW].astype(float)
BMt=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
BS=BMt(SH_,SW);nz=lambda s,k,a=1.:noise(SH_,SW,s,k,a)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
n1,n2,n3,n9=nz(1.2,1),nz(2.6,2),nz(7,3),nz(20,4)
CX=180.;TH=92.
TOP=lambda x:432+.0024*(x-CX)**2+1.5*np.sin(x/19.)
yT=TOP(XS);yB=yT+TH;F=(yB-YS)/TH          # 0 lumen side, 1 outside
# ---------------- backdrop: belly space with real liver edge and bowel, dimmed; lumen with folds
def _base():
    v=.26+.09*n9+.20*np.exp(-((XS-190)**2+(YS-320)**2)/(2*110**2));im=ramp(np.clip(v,0,.99),hx('04100f 081c1a 0e2a27 163a35 204c44 2e6056'),.9).astype(np.uint8)
    g=pickle.load(open('/home/claude/px/vid/nightbiscuit/a/glass.pkl','rb'))['near']
    for n,dx,dy,sc in(('jej',10,60,1.5),('colon',30,90,1.25),('liver',-30,40,1.35)):
        d=g[n];h,w=d['m'].shape;A=np.float32([[sc,0,dx],[0,sc,dy]]);a=cv2.warpAffine(d['im'],A,(SW,SH_),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(SW,SH_),flags=0)>0;q=(a.astype(float)@np.array([.4,.4,.2]))/255;b=ramp(np.clip(q*.62,0,.99),hx('050f0e 0a1f1b 122f29 1c4139 2a564a 3e6e5e 587f6c'),.8);im[m]=b[m]
        e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e&~m]=(3,9,8)
    # lumen
    k=F<0;fo=np.abs(np.sin((XS-CX)*.055+.9*n3*.3+.0035*(YS-560)*(XS-CX)*.06))**.6;v=.30+.34*fo-.20*np.exp(F*TH/16.)*1.+.05*n1+.05*n3-.0004*(YS-520);w=ramp(np.clip(v,0,.99),hx('1a0610 34101e 52202e 743440 965050 b87468 dca08c'),.85);im[k]=w[k];gy,gx=np.gradient(fo);sp=k&(gx<-.030)&(n1>2.1);im[sp]=(250,206,186)
    return im
BASE=_base()
# ---------------- duodenal wall texture
def _wall():
    im=np.zeros((SH_,SW,3),np.uint8);lt=.10*np.clip(1-(XS/200),-1,1)
    vil=.5+.5*np.sin(XS*.62+1.2*n3);k=F<.34;v=.60+.16*np.sin(XS*.62+1.2*n3)-.40*np.clip(.16-F,0,1)+.05*n1+lt;im[k]=ramp(np.clip(v,0,.99),hx('5a0e26 8c2038 b83c4c dc6664 f49484 ffc4aa ffe8d4'),.75)[k]
    k=(F>=.34)&(F<.54);v=.62+.10*n2+.07*n1+lt;im[k]=ramp(np.clip(v,0,.99),hx('8a5a4a b88468 dcb08e f4d4b0 fff0d4'),.7)[k]
    for x0,s in((60,1),(118,-1),(246,1),(306,-1)):
        d=np.hypot((XS-x0)/1.35,(F-.44)*TH);im[d<6.2]=(70,14,30);im[d<5]=(170,40,52) if s>0 else (62,74,140);im[np.hypot((XS-x0+1.6)/1.2,(F-.44)*TH+1.4)<1.6]=(255,170,150) if s>0 else (160,176,230)
    k=(F>=.54)&(F<.76);v=.46+.22*np.sin(F*TH*1.55+.5*np.sin(XS*.09)+.5*n2)+.05*n1+lt;im[k]=ramp(np.clip(v,0,.99),hx('30060c 5a0e16 86222a b03c3c d25c50 ec8a70'),.75)[k]
    k=(F>=.76)&(F<.945);v=.44+.24*np.sin(XS*.55+.8*n2)*np.sin(F*TH*.7+XS*.11)+.05*n1+lt;im[k]=ramp(np.clip(v,0,.99),hx('30060c 5a0e16 86222a b03c3c d25c50 ec8a70'),.75)[k]
    k=(F>=.945)&(F<=1);im[k]=ramp(np.clip(.70+.2*np.sin(XS*.05+1)+.06*n1,0,.99),hx('b0665c dc9a88 f8ccb8 fff0e4 ffffff'),.6)[k]
    for z,c in((.34,(120,30,44)),(.54,(84,16,26)),(.76,(66,12,22)),(.945,(92,30,34))):im[np.abs(F-z)<.010]=c
    m=(F>=-.10*(.5+.5*np.sin(XS*.62+1.2*n3))**1.5)&(F<=1);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);k=m&(F<0);im[k]=ramp(np.clip(.52+.8*F*3+.05*n1,0,.99),hx('5a0e26 8c2038 b83c4c dc6664 f49484'),.7)[k];im[e]=(22,4,10);return im,m
WALL,WM=_wall()
ND=np.where(np.abs(XS-CX)<43,(np.clip(F,0,2)+.045*n2+.02*n1+.10)/np.clip(1-(np.abs(XS-CX)/44.)**2.7,.001,1),99.)
R0Y,R1Y,R0X,R1X=400,560,110,250
def duo(im,g,heal=0.,t=0.):
    """g: 0 whole wall .. 1.1 breaks through .. 1.32 hole wide open"""
    im[WM]=WALL[WM]
    if g<=0:return
    sl=(slice(R0Y,R1Y),slice(R0X,R1X));T=im[sl];m=WM[sl];nd=ND[sl];b=BS[sl];hole=m&(nd<g)
    k=m&~hole&(nd<g+.55)&(b<1.05*(1-(nd-g)/.55));T[k]=np.clip(T[k]*.45+np.array([236,40,30])*.55,0,255).astype(np.uint8)
    k=m&~hole&(nd<g+.12);v=.72+.10*n2[sl]+.08*n1[sl]-1.8*(nd-g);T[k]=ramp(np.clip(v,0,.99),hx('7a5a20 b08c3c dcc068 f6e6a4 fffbe0'),.7)[k];k=m&~hole&(np.abs(nd-g-.125)<.014);T[k]=(110,12,20)
    f=F[sl];back=ramp(np.clip(.34-.22*f+.06*n1[sl]+.05*n3[sl],0,.99),hx('160410 2e0a1a 4c1624 6e2830'),.9);T[hole]=back[hole]
    pass
    e=hole&(cv2.dilate((m&~hole).astype(np.uint8),np.ones((3,3)))>0);T[e]=(40,6,14)
def patch(im,k):
    """a neat plug of the patient's own fat laid over the hole and tied down"""
    if k<=0:return
    y=TOP(CX)-2-120*(1-k);d=np.hypot((XS-CX)/46.,(YS-y)/17.)+.035*np.sin(XS*.45)+.02*n2;m=d<1;s=np.roll(m,7,0)&~m;im[s]=(im[s]*.5).astype(np.uint8);v=.86-.45*d**2-.012*(XS-CX)*.5-.016*(YS-y)+.10*PTX;im[m]=ramp(np.clip(v,0,.99),hx('6a3c08 a06a14 cc9628 eec04c fce08a fff6cc'),.75)[m];e=(d>=1)&(d<1.07);im[e]=(30,12,6)
_,_,_=0,0,0;PTX=np.sin(XS*.8+n2)*np.sin(YS*.75+n3)
def stitches(im,q):
    y=TOP(CX)-2
    for i,x in enumerate((-26,0,26)):
        k=cl(q*3-i)
        if k<=0:continue
        P=np.array([(CX+x-3,y+26),(CX+x-5,y+2),(CX+x-1,y-17),(CX+x+4,y-2),(CX+x+4,y+26)],float);n=max(2,int(5*k));p=[P[:n].round().astype(np.int32)];cv2.polylines(im,p,False,(14,20,50),4);cv2.polylines(im,p,False,(96,150,250),2)
        if k>=1:
            for s in(-1,1):cv2.line(im,(int(CX+x-1),int(y-17)),(int(CX+x-1+7*s),int(y-25)),(96,150,250),2)
# ---------------- belly wall as a depth strip : soft and hard
def _strip(hard):
    HH=170;yy,xx=np.mgrid[0:HH,0:SW].astype(float);a,b,c,d=noise(HH,SW,1.2,11),noise(HH,SW,2.6,12),noise(HH,SW,8,13),noise(HH,SW,18,14);im=np.zeros((HH,SW,3),np.uint8);S_=np.array([0,11,21,62,140,147]);lt=.10*(1-xx/200)
    # checked shirt cloth
    k=yy<11;v=.55+.10*np.sin(xx*1.5)*np.sign(np.sin(yy*2.2))-.18*((xx%40)<12)+.12*(np.abs(xx%40-26)<2)+.05*a+lt;im[k]=ramp(np.clip(v,0,.99),hx('34140c 6c3016 a85c2c d49a62 f4dab6'),.7)[k]
    k=(yy>=11)&(yy<21);v=.62-.035*(yy-11)+.05*a+lt;im[k]=ramp(np.clip(v,0,.99),hx('5e2a1a 8c4c30 b87248 dc9c6c f6c89c ffe8cc'),.7)[k]
    ce,_,_=cells(HH,SW,15,13,hx('7a4a0c a87018 d09a2a eec04a fce084 fff4c0'),(88,46,10),21,jit=.45);k=(yy>=21)&(yy<62);im[k]=ce[k]
    # muscle: bundles; tight and bright when hard
    fr=(xx*(.30 if not hard else .30))+(1.6 if not hard else .4)*c*.6;ban=np.sin((yy-62)*(2*np.pi/19.5)+(.9*np.sin(xx*.035+c*.4) if not hard else 0));v=(.40 if not hard else .56)+.20*ban+(.10 if not hard else .16)*np.sin(xx*(.9 if not hard else 1.5)+b*.5)+.05*a+lt
    k=(yy>=62)&(yy<140);im[k]=ramp(np.clip(v,0,.99),hx('2a060c 541018 822428 ac3e38 d0604e ee9272 ffc8a4') if not hard else hx('3a0408 74101a ac242a d8443a f4705a ffa884 ffe2c0'),.75)[k];e=k&(ban<-.93);im[e]=(56,10,18) if not hard else (255,214,170) 
    k=(yy>=140)&(yy<147);im[k]=ramp(np.clip(.66+.26*np.sin(xx*.045+.6)+.05*a-.05*(yy-140),0,.99),hx('4a7c88 7cb0b8 b4dcdc e4f8f4 ffffff'),.6)[k]
    for z in S_[1:-1]:im[int(z)]=(40,12,14)
    im[62]=im[139]=(250,206,170);im[147:149]=(8,20,22);return im
STR=[_strip(False),_strip(True)]
NRV=[(34,0),(82,1),(130,2),(180,3),(230,4),(280,5),(328,6)]
def lining(t,hard=0.,push=0.):
    """y of the shirt surface for every x"""
    x=XS[0];return 40+22*(1-hard)*((x-CX)/180.)**2+(1-hard)*(3.*np.sin(x/38.+t*1.1))+hard*1.0*np.sin(x*.5+t*75)-push
def bwall(im,t,hard=0.,flare=0.,hot=CX,wet=0.):
    """belly wall; the muscle strip gets thicker when it clenches; returns y of the lining (inner sheet)"""
    ys=lining(t,hard);D=YS[:260]-ys[None];thick=lp(58.,78.,hard);u=D.copy();k1=(D>=62)&(D<62+thick);u=np.where(D>=62,np.where(D<62+thick,62+(D-62)*78/thick,D+78-thick),D);m=(D>=0)&(u<149);S_=STR[1 if hard>.5 else 0];Z=im[:260];xi=XS[:260].astype(int)
    a=S_[np.clip(u.astype(int),0,169),xi];Z[m]=a[m];lin=ys+62+thick;air=D<0
    if air.any():w=ramp(np.clip(.30+.10*n9[:260]+.25*np.exp(-((XS[:260]-190)**2+(YS[:260]-10)**2)/9000),0,.99),hx('0b1f18 1b4433 285a45 3a7259 528b70'),.9);Z[air]=w[air]
    Z[(D>=-1.5)&(D<0)]=(16,6,8);sh=(u>=149)&(u<160);Z[sh]=(Z[sh]*.55).astype(np.uint8)
    if flare>0:                                       # the lining is hot
        dx=np.abs(XS[:260]-hot);dy=YS[:260]-(lin[None]+4);R=190*flare;k=(np.hypot(dx/R,dy/(9+16*flare))<1)&(BS[:260]<1.15*(1-np.hypot(dx/R,dy/(9+16*flare))));Z[k]=np.clip(Z[k]*.35+np.array([255,70,40])*.72,0,255).astype(np.uint8);k=(dx<R)&(u>=140)&(u<147)&(BS[:260]<.8+.4*math.sin(t*22));Z[k]=(255,226,150)
    for nx,i in NRV:                                  # nerve endings in the lining, running up through the muscle
        y1=lin[nx]+3;on=flare>0 and abs(nx-hot)<190*flare and (int(t*15)+i)%3<2;P=bez([(nx,y1),(nx+7*(-1)**i,y1-22),(nx-8,y1-46),(nx+4,y1-72)],14).round().astype(np.int32)
        for th,c in((5,(50,28,8)),(3,(255,236,130) if on else (214,164,60))):cv2.polylines(im,[P],False,c,th)
        for d in(-14,-7,0,7,14):cv2.line(im,(nx,int(y1)-5),(nx+d,int(y1)+2),(255,246,180) if on else (214,164,60),1)
        if on:
            q=(t*3.2+i*.37)%1;p=P[int(q*13)];cv2.circle(im,tuple(int(z) for z in p),5,(255,120,60),-1);cv2.circle(im,tuple(int(z) for z in p),3,(255,255,220),-1)
    return lin
# ---------------- acid
ACD=hx('24380a 4a6e10 7aa01c acd038 daf06a faffc0');ADR=hx('3a5a0a 78a018 b4d834 e4f878 ffffe0')
def pool(im,t,lv=640,up=0.):
    x=XS[0];y=lv+2.6*np.sin(x*.07+t*3.1)+1.6*np.sin(x*.16-t*4.3)-up*34*np.exp(-((x-CX)/36)**2);D=YS-y[None];k=(D>0)&(F<-.02);v=.60-.0022*D+.10*np.sin(XS*.06+YS*.05+t*1.6+n3)+.05*n1;w=ramp(np.clip(v,0,.99),ACD,.85);im[k]=np.clip(w[k]*.86+im[k]*.14,0,255).astype(np.uint8);im[(np.abs(D)<1.4)&(F<-.02)]=(250,255,190)
    for i in range(16):
        q=(t*(.35+.03*(i%5))+i*.37)%1;X0=(i*61)%SW;yy=850-q*(850-lv);cv2.circle(im,(int(X0+5*math.sin(t*2+i)),int(yy)),2+i%3,(230,248,140),1)
def _mk(r):
    n=int(r*2+7)|1;a=np.zeros((H,W,3),np.uint8);_b(a,100,100,r,ADR,(30,50,8));h=n//2;q=a[100-h:101+h,100-h:101+h].copy();return q,q.any(-1),h
DR={i:_mk(i/2) for i in range(2,17)}
def drop_(im,x,y,r):
    q,m,h=DR[int(cl(round(r*2),2,16))];x,y=int(round(x)),int(round(y))
    if h<=x<SW-h-1 and h<=y<SH_-h-1:T=im[y-h:y+h+1,x-h:x+h+1];T[m]=q[m]
def splash(im,t,g):
    """acid licking the sore"""
    for i in range(9):
        q=(t*1.5+i/9.)%1;x=CX+(i-4)*7+3*math.sin(i*5+t);top_=float(yB[0,int(CX)])-min(g,1.)*TH*.8+8;y=lp(640,top_,min(1,q/.55)) if q<.55 else lp(top_,640,((q-.55)/.45)**1.7);drop_(im,x+(q-.5)*10*((i%3)-1),y,3+i%3)
def jet(im,t,t0,lin,pw=1.,spread=1.):
    """spray through the hole on to the lining"""
    y0=float(TOP(CX))+20;q0=t-t0
    if q0<0:return
    # core stream
    L=min(1.,q0/.22);ye=float(lin[int(CX)])+6;YB_=612.;yt=lp(YB_,ye,L);a_,b_=int(yt),int(YB_);yy=YS[a_:b_,90:270];xx=XS[a_:b_,90:270];u=(YB_-yy)/(YB_-ye);c=CX+3.5*np.sin(yy*.045+t*17)*u+1.5*np.sin(yy*.13+t*29)*u;w=(5+10*u+1.6*np.sin(yy*.21+t*37)+20*np.clip(u-.90,0,1)/.1*(L>=1))*pw;d=(xx-c)/w;k=np.abs(d)<1;v=.80-.42*np.abs(d+.25)**1.5+.16*np.sin(yy*.16+t*44+2*np.sin(xx*.6))+.05*n1[a_:b_,90:270];T=im[a_:b_,90:270];T[(np.abs(d)<1+1.6/w)]=(40,62,8);T[k]=ramp(np.clip(v,0,.99),ACD,.7)[k]
    for i in range(64):
        a=((i*.6180339)%1-.5)*2;T_=.34+.22*((i*.37)%1);p=((t-t0)/T_+i*.137);
        if (t-t0)<((i*.137)%1)*T_:continue
        u=p%1;xx=CX+a*150*spread*u*(.6+.4*u);ye=float(lin[int(cl(xx,0,SW-1))])+8;y=lp(y0,ye,1-(1-u)**1.4)
        drop_(im,xx,y,(2.2+2.6*((i*.71)%1))*pw)
    # it lands and runs along the lining, then drips
    R=min(170,q0*150)*spread;x=XS[0];k=(np.abs(x-CX)<R);
    for xx in range(0,SW,3):
        if k[xx]:
            h=4+3*math.sin(xx*.3+t*5)+2*math.sin(xx*.11-t*3);yy=int(lin[xx])+6;im[yy:yy+int(h),xx:xx+3]=(196,234,80);im[yy+int(h)-1:yy+int(h),xx:xx+3]=(74,110,16)
    for i in range(12):
        xx=CX+((i*.6180339+.21)%1-.5)*2*R;q=(t*.9+i*.31)%1
        if q0>.5:drop_(im,xx,float(lin[int(cl(xx,0,SW-1))])+10+q*q*210,2.5+i%2)
def tablet(im,x,y,rot,r=17):
    c,s=math.cos(rot),math.sin(rot);U=(XS-x)*c+(YS-y)*s;V=-(XS-x)*s+(YS-y)*c;w=.55+.45*abs(math.cos(rot*1.3));d=np.hypot(U/r,V/(r*w));side=np.hypot(U/r,(V-6)/(r*w));k=(side<1);im[(side<1.09)|(d<1.09)]=(24,20,30);im[k]=(168,170,190);k=d<1;v=.86-.012*(XS-x)-.014*(YS-y)-.25*(np.abs(d-.86)<.05)+.03*n1;im[k]=ramp(np.clip(v,0,.99),hx('9a9cb0 c4c6d4 e4e6ee f8f8fc ffffff'),.6)[k];k=(np.abs(V/w)<1.2)&(np.abs(U)<r*.72);im[k]=(150,152,172)
def world(t,g=0.,hard=0.,flare=0.,leak=None,pw=1.,acid=True,lv=640,wet=False,up=0.):
    im=BASE.copy();duo(im,g,t=t)
    if acid:pool(im,t,lv,up)
    lin=bwall(im,t,hard,flare)
    return im,lin
if __name__=='__main__':
    import time;o=[];T=time.time()
    for a in(dict(t=1.),dict(t=2.,g=.6),dict(t=3.,g=1.3,flare=.8,leak=2.2),dict(t=4.,g=1.3,hard=1.,flare=1.,leak=2.2)):
        lk=a.pop('leak',None);im,l=world(**a)
        if lk:jet(im,a['t'],lk,l)
        elif a.get('g'):splash(im,a['t'],a['g'])
        print(time.time()-T);T=time.time();o.append(im)
    im,l=world(5.,1.3,0,0);patch(im,1);stitches(im,1);tablet(im,180,620,.5);o.append(im);cv2.imwrite('/home/claude/px/vid/woodenbelly/t/sec.png',np.concatenate(o,1)[...,::-1])
