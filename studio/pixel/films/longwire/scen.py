"""sunset quay, the rope-like wire and its signals, voice gauge, props"""
import sys;sys.path[:0]=['/home/claude/px/vid/longwire','/home/claude/px']
from kit import *
from man import Man
from scipy.ndimage import gaussian_filter as _gf
def noise(h,w,s,seed=0):g=_gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
A_='/home/claude/px/vid/longwire/a/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
BB9=BB(1200,700);RL=.602
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
RA=hx('3c1c10 7c4420 b87c38 e2b45a f6da96 fff6da');RB_=hx('30101e 662034 a04048 d4705e f0a88a ffdcc4');DA=hx('181624 2c2a3c 46445a 64627a 86849a aaa8b8');DB=hx('100e1a 201e2e 34324a 4e4c66 6a6884 8a88a0')
MINT=(130,255,214);MNT2=(240,255,248);DUST=(196,150,150);CORAL=(255,128,104);TEAL=(20,150,138);HOT=(255,70,120)
def viewL(im,cx,cy,z):
    H_,W_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,W_-w/2) if w<=W_ else W_/2;cy=cl(cy,h/2,H_-h/2) if h<=H_ else H_/2
    A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ------------------------------------------------------------ anatomy sets
def dusk(h,w,sd=3,glow=None,pal='0e0618 1c0c2c 301440 481e50 66305c 8c4664 b4686c'):
    n=cv2.resize(noise(260,200,14,sd).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR);y,x=np.mgrid[0:h,0:w].astype(float);v=.26+.09*n+.12*(1-y/h)
    if glow:v=v+.34*np.exp(-((x-glow[0])**2+(y-glow[1])**2)/(2*glow[2]**2))
    p=hx(pal);return p[np.clip(np.floor(np.clip(v,0,.97)*len(p)+(BB9[:h,:w]-.5)*.9),0,len(p)-1).astype(int)].astype(np.uint8)
class Set:
    def __init__(s,d,glow,sd=3):
        s.d=d;s.road=d['road'];s.pts=d['pts'];h,w=d['b']['m'].shape;s.h,s.w=h,w;bg=dusk(h,w,sd,glow)
        if d.get('g'):
            g=d['g'];m=g['m'];sh=g['Y']<.655-0*g['Y'];q=np.clip(.16+.55*g['rim']**2.2+.18*g['lit'],0,.99);A=ramp_(q,hx('1a0c30 2c1648 442262 66387c 9a5a90 d88c98 ffc4a4'));B=ramp_(q,hx('08202e 0e3444 164c5a 227070 3c9688 7cc4a4 d8f0c4'));k=m&(BB9[:h,:w]<.80);bg[k&~sh]=A[k&~sh];bg[k&sh]=B[k&sh]
        s.bg=bg;s.base={}
        for k in('b','bs'):
            if d.get(k):q=bg.copy();q[d[k]['m']]=d[k]['im'][d[k]['m']];s.base[k]=q
def ramp_(v,p):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(BB9[:h,:w]-.5)*.9),0,len(p)-1).astype(int)].astype(np.uint8)
def rope(im,w,bz,t,pulses=(),dead=None,pitch=.0050,wid=.013,hid=.42,dim=1.,L=RL):
    """two twisted strands, champagne and copper; mint signals run inside. dead=(u0,u1) grey stretch"""
    x,y=w['o'];h,ww=w['m'].shape;s=np.s_[y:y+h,x:x+ww];r=im[s];b=BB9[:h,:ww];vis=w['m']&(w['z']>=bz[s]);hd=w['m']&~vis
    ph=np.sin(w['u']*L/pitch*2*np.pi+w['np']*2.3);A=ph>0;v=np.clip(.10+.62*w['lit']+.26*np.abs(ph)**.7-.16*(np.abs(w['np'])>.86),0,.99)*dim;lv=lambda p:p[np.clip(np.floor(v*len(p)+(b-.5)*.7),0,len(p)-1).astype(int)]
    c=np.where(A[...,None],lv(RA),lv(RB_));dk=np.zeros(A.shape,bool)
    if dead is not None:dk=(w['u']>dead[0])&(w['u']<dead[1]);c=np.where(dk[...,None],np.where(A[...,None],lv(DA),lv(DB)),c)
    e=w['m']&~(cv2.erode(w['m'].astype(np.uint8),np.ones((3,3)))>0)
    g=np.zeros(A.shape)
    for p in pulses:d=(w['u']-p)/wid;g=np.maximum(g,np.where(d<0,np.exp(-(d/1.7)**2),np.exp(-(d*2.2)**2)))
    k=(g*1.15>b)&~dk&~hd;c[k]=MINT;k=(g>.62)&(np.abs(w['np'])<.62)&~dk&~hd;c[k]=MNT2
    r[vis]=c[vis];k=vis&e;r[k]=(24,8,20);k=hd&(b<hid);r[k]=u8(r[k]*.35+c[k]*.62);k=hd&(g*.55>b);r[k]=u8(r[k]*.6+np.array(MINT)*.35)
def at(S,u):i=cl(u)*(len(S.road)-1);j=int(i);k=i-j;a=S.road[j];b=S.road[min(j+1,len(S.road)-1)];return float(a[0]*(1-k)+b[0]*k),float(a[1]*(1-k)+b[1]*k)
def halo(im,x,y,R,col,a=.7):
    x0,x1,y0,y1=[int(q) for q in(max(0,x-R),min(im.shape[1],x+R+1),max(0,y-R),min(im.shape[0],y+R+1))]
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/R;k=BB9[y0:y1,x0:x1]<a*np.clip(1-d,0,1)**1.4;r=im[y0:y1,x0:x1];r[k]=u8(r[k]*.45+np.array(col)*.6)
def motes(im,t,n=26,sd=4,col=(226,150,140)):
    r=np.random.default_rng(sd);h,w=im.shape[:2]
    for i in range(n):
        x=(r.uniform(0,w)+9*math.sin(t*.8+i))%w;y=(r.uniform(0,h)-t*r.uniform(6,16))%h
        if i%3:im[int(y),int(x)]=col
        else:im[int(y):int(y)+2,int(x):int(x)+2]=u8(np.array(col)*.7)
def train(t,n=5,sp=.34,u1=1.):return [p for p in(((t*sp+i/n)%1) for i in range(n)) if p<u1]
def scene_(S,t,pulses,dead=None,which='b',pitch=.005,hl=None,trunk=True,wid=.013,R=16):
    im=S.base[which].copy();b=S.d[which]
    if hl is not None:                                     # light one part up
        pid,col,a=hl;k=(b['pid']==pid)&(BB9[:S.h,:S.w]<a);im[k]=u8(im[k]*.62+np.array(col)*.42)
    if trunk and S.d.get('tr'):rope(im,S.d['tr'],b['z'],t,(),None,pitch,dim=.62)
    for p in pulses:
        if dead is None or not dead[0]<p<dead[1]:halo(im,*at(S,p),R,MINT,.55)
    rope(im,S.d['w'],b['z'],t,pulses,dead,pitch,wid);motes(im,t);return im
# ------------------------------------------------------------ voice gauge
def gauge(v,t,k,y=26):
    w,h=164,40;x=(VW-w)//2;c=(130,255,214) if k>.6 else (255,190,90) if k>.25 else (255,82,96);v[y+3:y+h+3,x+3:x+w+3]=(8,4,12);v[y-1:y+h+1,x-1:x+w+1]=(12,6,18);v[y:y+h,x:x+w]=(30,16,44);v[y:y+2,x:x+w]=c;txt(v,(x+8,y+h//2+1),'VOICE',VT(32),(248,232,220),'lm')
    for i in range(11):
        X=x+w-88+i*7.4;X=int(X);a=(.25+.75*abs(math.sin(i*1.3+t*9)*math.cos(i*.7-t*5)))*k;hh=max(1,int(15*a));v[y+21-15:y+21+16,X:X+5]=(46,28,62);v[y+21-hh:y+21+hh,X:X+5]=c
# ------------------------------------------------------------ the voice: a ring that shatters
_r=np.random.default_rng(8);PN=90;PR_=_r.uniform(0,1,(PN,4))
def voice(im,x,y,t,t0,power=1.,brk=.30,sp=230,sc=1.):
    """rings leave the mouth, then break into falling dust"""
    q=t-t0
    if q<0 or q>1.5:return
    th=np.linspace(-2.75,-.39,PN) if False else np.linspace(0,2*np.pi,PN,endpoint=False)
    R=(12+sp*min(q,brk)+36*max(0,q-brk)**.6)*sc*(.4+.6*power);wob=4*np.sin(th*9+q*30)*sc*min(1,q*8);px=x+(R+wob)*np.cos(th)*1.12;py=y+(R+wob)*np.sin(th)*.92
    if q<brk:
        P=[np.round(np.stack([px,py],1)).astype(np.int32)];w=5 if power>.5 else 3
        for c,ww in(((40,10,40),w+3),((255,206,120) if power>.5 else (214,170,160),w),((255,250,226) if power>.5 else (240,214,200),max(1,w-3))):cv2.polylines(im,P,True,c,ww)
    else:
        z=q-brk;a=1-z/1.15
        if a<=0:return
        px=px+(PR_[:,0]-.5)*90*z;py=py+(PR_[:,1]-.6)*70*z+230*z*z;col=[(255,232,170),(236,176,140),(176,120,130),(110,76,104)]
        for i in range(PN):
            if PR_[i,2]>a*1.15:continue
            s=int(1+4.2*a*(.4+PR_[i,3])*power+.6);X,Y=int(px[i]),int(py[i]);k=min(3,int(z*4+PR_[i,3]*1.2))
            if 0<=X<im.shape[1]-s and 0<=Y<im.shape[0]-s:im[max(0,Y-1):Y+s+1,max(0,X-1):X+s+1]=(50,18,48);im[Y:Y+s,X:X+s]=col[k]
# ------------------------------------------------------------ the quay at sunset (380 x 600)
QW,QH=380,600
def _quay():
    Y,X=np.mgrid[0:QH,0:QW].astype(float);n=noise(QH,QW,2,3);n8=noise(QH,QW,(5,26),5);v=.10+Y/330.+.06*n8*(Y>60);im=ramp_(v,hx('3a1c5c 5c2a6e 8a3c78 b8527a dc6e72 f29468 fcbc74 ffe0a0'))
    d=np.hypot(X-318,Y-236);im[d<34]=(255,244,200);k=(d>=34)&(d<92)&(BB9[:QH,:QW]<.55*(1-(d-34)/58));im[k]=(255,226,150)
    for cy,cx,L in((96,70,60),(132,300,70),(70,250,40),(176,60,46)):
        c=(((X-cx)/L)**2+((Y-cy+3*np.sin(X*.1))/6)**2+.25*n)<1;im[c]=ramp_(np.clip(.75-.05*(Y-cy)+.06*n,0,.99),hx('8a3c78 dc6e72 fcbc74 ffecc0'))[c]
    sk=(Y>262-10*np.abs(np.sin(X*.021+1))-6*((X//17)%3==0)-14*((X//23)%5==1))&(Y<286);im[sk]=ramp_(.5+.1*n-.004*(Y-240),hx('4a2058 6a2e68 8c4272'))[sk]
    w=Y>=284;s=(Y-284)/316;im[w]=ramp_(.62-.60*s+.10*np.sin(Y*.9/(1+s*3)+n8*1.4)+.22*np.exp(-((X-318)/(24+60*s))**2),hx('1a1038 2c1a50 4c2866 7c3c74 b45878 e8846c fcc07c'))[w]
    # stone edge of the quay with a rope on a bollard
    q=Y>=470;c=np.floor((X+((Y-470)//34%2)*30)/62);im[q]=ramp_(.42+.09*np.sin(c*4.1+np.floor((Y-470)/34)*2.7)+.06*n-.0010*(Y-470),hx('1c1230 34204a 54365e 7c5272 a87884 d4a498'))[q];g=q&((((X+((Y-470)//34%2)*30)%62)<2)|(((Y-470)%34)<2));im[g]=(30,16,40);im[(Y>=468)&(Y<472)]=(255,196,150)
    return im
QU=_quay();_wy,_wx=np.mgrid[0:QH,0:QW]
def dhow(im,x,y,s=1.):
    p=lambda q:[np.round(np.array(q)*s+np.array([x,y])).astype(np.int32)]
    cv2.fillPoly(im,p([(-34,0),(-24,12),(24,12),(40,-8),(26,-2),(-26,-2)]),(60,24,58));cv2.polylines(im,p([(-34,0),(-24,12),(24,12),(40,-8)]),False,(150,70,90),1);cv2.line(im,*[tuple(q) for q in p([(2,-2),(6,-62)])[0]],(60,24,58),2);cv2.fillPoly(im,p([(-20,-14),(30,-66),(26,-10)]),(236,200,186));cv2.fillPoly(im,p([(4,-12),(30,-66),(26,-10)]),(206,146,150));cv2.polylines(im,p([(-20,-14),(30,-66),(26,-10)]),True,(80,30,66),1)
def quay(t):
    im=QU.copy();w=slice(286,468);o=(1.6*np.sin(np.arange(286,468)*.55+t*3.2)+1.2*np.sin(np.arange(286,468)*.21-t*2)).astype(int);r=im[w]
    ix=(np.arange(QW)[None]+o[:,None])%QW;im[w]=r[np.arange(182)[:,None],ix]
    for i in range(26):
        y=int(290+PR_[i,0]*172);x=int((PR_[i,1]*QW+t*(6+9*PR_[i,2]))%QW);L=int(4+10*(y-286)/180)
        if math.sin(t*3+i*2)>.0:im[y,x:x+L]=(255,214,150)
    dhow(im,56+t*2.0,292+1.4*math.sin(t*1.7),1.05);dhow(im,300-t*1.2,284+math.sin(t*1.4),.5)
    for i in range(3):
        x=(120+i*90+t*(16+3*i))%440-30;y=60+i*24+4*math.sin(t+i);f=4*math.sin(t*7+i*2);cv2.polylines(im,[np.array([(x-8,y-f),(x,y),(x+8,y-f)],np.int32)],False,(60,24,58),2)
    # lantern-lit bollard with a coil of rope, right foreground
    return im
MB,MH=Man('bust'),Man('head')
BGS=quay
def person(t,mouth=0.,worry=.5,brow=(.15,.15),gaze=(0,0),M_=None):
    M_=M_ or MB;im=quay(t);bl=1. if (t*.31+.4)%1<.965 else .05;f=M_.draw(mouth=mouth,worry=worry,brow=brow,gaze=gaze,open=(bl,bl));dy=int(round(1.3*math.sin(t*1.9)));h=min(QH,M_.h);x0=(QW-M_.w)//2;m=M_.m[:h];a=f[:h]
    if dy>=0:m,a,y0=m[:h-dy],a[:h-dy],dy
    else:m,a,y0=m[-dy:],a[-dy:],0
    if x0<0:m,a,x0=m[:,-x0:-x0+QW],a[:,-x0:-x0+QW],0
    e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;r=im[y0:y0+m.shape[0],x0:x0+m.shape[1]];r[e]=(30,10,34);r[m]=a[m]
    # rim of sunset on his left cheek and shoulder
    ed=m&~np.roll(m,-3,1);r[ed]=u8(r[ed]*.5+np.array([255,170,110])*.55);return im
MOU=(190,248)
def lens(v,src,cx,cy,R,sx,sy,k,z=1.):
    """round brass window; k 0..1 opens"""
    r=int(R*k)
    if r<3:return
    yy,xx=np.mgrid[-r-6:r+7,-r-6:r+7];d=np.hypot(xx,yy);Y,X=yy+cy,xx+cx;ok=(Y>=0)&(Y<v.shape[0])&(X>=0)&(X<v.shape[1]);k_=ok&(d<=r+6);v[Y[k_],X[k_]]=(26,10,24);k_=ok&(d<=r+5);a=np.arctan2(yy,xx);br=hx('5a2c18 9c5c28 d49a48 f6d88c fff4cc')[np.clip((2.4-1.9*np.sin(a+.8)).astype(int),0,4)];v[Y[k_],X[k_]]=br[k_];k_=ok&(d<=r+1);v[Y[k_],X[k_]]=(26,10,24)
    k_=ok&(d<=r);u=np.clip((sx+xx/z).astype(int),0,src.shape[1]-1);w=np.clip((sy+yy/z).astype(int),0,src.shape[0]-1);v[Y[k_],X[k_]]=src[w[k_],u[k_]]
    k_=k_&(np.abs(d-r+5)<1.2)&(a<-1.6)&(a>-2.7);v[Y[k_],X[k_]]=(255,250,236)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    a,b=ss(q,0,.10),ss(q,.08,.24);p=[(x-14*s,y),(x-4*s,y+11*s),(x+17*s,y-14*s)]
    for w,c in((int(11*s),(10,40,40)),(int(7*s),(40,196,150)),(max(1,int(2*s)),(190,255,220))):
        cv2.line(v,tuple(map(int,p[0])),(int(lp(p[0][0],p[1][0],a)),int(lp(p[0][1],p[1][1],a))),c,w)
        if b>0:cv2.line(v,tuple(map(int,p[1])),(int(lp(p[1][0],p[2][0],b)),int(lp(p[1][1],p[2][1],b))),c,w)
def arrow(v,x,y,dx,dy,col=(255,226,110)):
    for w,c in((8,(30,10,30)),(4,col)):cv2.arrowedLine(v,(int(x-dx),int(y-dy)),(int(x),int(y)),c,w,tipLength=.45)
def ring(v,x,y,r,t,col=CORAL):
    for i in range(2):q=(t*1.1+i/2)%1;cv2.circle(v,(int(x),int(y)),int(r*(.75+.45*q)),(30,10,30),5);cv2.circle(v,(int(x),int(y)),int(r*(.75+.45*q)),col if q<.7 else tuple(int(c*.6) for c in col),2)
def planks():
    n=noise(H,W,(9,1.2),3);n2=noise(H,W,(30,3),6);p=np.floor(X_/50);v=.44+.07*np.sin(p*2.9)+.035*n+.05*n2-.26*((X_%50)<2)+.05*np.exp(-((X_-90)/90)**2);return ramp(np.clip(v,0,.99),hx('0a1a30 10304a 1a4a64 2a6a80 4a8e9c 7cb4b8'),.85).astype(np.uint8)
PLK=planks()
def honey(im,x,y,s=1.):
    """jar of honey, no brand"""
    Y,X=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(float);X=(X-x)/s;Y=(Y-y)/s;j=(np.abs(X)<33-6*np.clip((-Y-26)/10,0,1)**2)&(Y>-36)&(Y<44)&~((np.abs(X)>27)&(Y>38));l=(np.abs(X)<30)&(Y>-52)&(Y<=-34);o=j|l;e=(cv2.dilate(o.astype(np.uint8),np.ones((5,5)))>0)&~o;im[e]=(30,10,24)
    im[j]=ramp_(np.clip(.62-.012*X-.004*Y+.22*np.exp(-((X+20)/4)**2)-.25*(np.abs(X)>29),0,.99),hx('5a2408 98480c d07c14 f4b030 ffdc74 fff6cc'))[j];im[l]=ramp_(np.clip(.6-.012*X+.10*np.sin(X*1.3),0,.99),hx('14303c 1e5860 348a86 74c0ac c8ecd4'))[l];lb=(np.abs(X)<24)&(Y>-12)&(Y<26);im[lb]=(250,238,214);cv2.ellipse(im,(int(x),int(y+7*s)),(int(8*s),int(11*s)),0,0,360,(222,140,30),-1);[cv2.line(im,(int(x-7*s),int(y+q*s)),(int(x+7*s),int(y+q*s)),(70,34,20),2) for q in(2,8,14)]
def clock(im,x,y,r,k):
    cv2.circle(im,(x,y),r+4,(30,10,24),-1);cv2.circle(im,(x,y),r+2,(214,150,70),-1);cv2.circle(im,(x,y),r-2,(250,240,220),-1)
    for i in range(12):a=i*math.pi/6;cv2.circle(im,(int(x+math.sin(a)*(r-8)),int(y-math.cos(a)*(r-8))),1,(90,50,70),-1)
    for a,L,w in((k*6.283,r-10,3),(k*6.283/12+.7,r-18,4)):cv2.line(im,(x,y),(int(x+math.sin(a)*L),int(y-math.cos(a)*L)),(60,24,50),w)
def sheetp():
    """the operation plan"""
    im=PLK.copy()[:, :];im=np.roll(im,90,0);im[78:436,40:270]=(8,16,30);n=noise(H,W,2,5);k=(X_>34)&(X_<262)&(Y_>70)&(Y_<428);im[k]=ramp(np.clip(.80+.04*n-.0003*(Y_-250),0,.99),hx('b0a494 cec2ae e8dcc6 f8efdc fffaee'),.8).astype(np.uint8)[k];im[70:112,34:262]=(34,110,114);txt(im,(148,92),'OPERATION PLAN' if 0 else 'OPERATION',VT(32),(255,248,230),'mm')
    for i in range(4):y=332+i*22;im[y:y+3,54:54+[180,150,186,110][i]]=(180,166,160)
    return im
