import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sieve']
from kit import *
import kit
from w_face import Man
from cap import ST as CST,gaps,xy
import functools
from scipy.ndimage import gaussian_filter as _gf
@functools.lru_cache(256)
def noise(h,w,s,seed=0):g=_gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
import w_face;w_face.LA='/home/claude/px/vid/sieve/a/'
D_='/home/claude/px/vid/sieve/a/';VID='/home/claude/px/vid/'
ld=lambda n:pickle.load(open(n if '/' in n else D_+n+'.pkl','rb'))
BT=np.tile(B8+.5,(66,38))[:H,:W];K3=np.ones((3,3),np.uint8);OL=(12,10,18)
GRY_=(96,246,160);GLD=(250,196,70);TEAL=(60,200,180)
WAT=hx('0c2a4a 1a4f80 2f7fb8 5cb0e0 9cd8f6 d8f2ff ffffff');URI=hx('4a2404 844a08 bc7a10 e4a828 f8cc4c ffe88a fffbd8');GLS=hx('16242c 263c48 3c5a68 5c808e 86a8b4 b4ccd4 dcecf0 ffffff')
DRSP=hx('4a4038 6a5e52 8a7e70 a89c8c c0b6a6 d4ccbe e4decf f0ebe0 f8f5ee fffdf8 ffffff');GLV=hx('0a1444 122066 1c308c 2a48b4 3e66d4 5c88ea 82aaf6 aacafc cfe2ff ecf5ff');SCR=hx('2a1206 44200a 6a3412 92501e b87030 d09048 e4b06c f2cc94 fae4c0 fff6e6')
def lum(a):return (a.astype(float)@np.array([.3,.59,.11]))/255
def bb(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def pmap(a,pal,g=1.,o=0.):v=np.clip(lum(a)*g+o,0,.99);return pal[np.clip(np.floor(v*len(pal)+bb(*v.shape)*.6),0,len(pal)-1).astype(int)]
def cell(im,x,y,r,a=0.,q=1.,dim=0.,mask=None):
    x,y=int(x),int(y)
    if not(-20<x<W+20 and -20<y<H+20) or r<1.5:return
    k=1-.45*dim;C_=lambda c:tuple(int(v*k) for v in c);b=max(1.2,r*q)
    for rr,cc,ox in((1.22,(34,4,14),0),(1.,C_((176,26,34)),0),(.86,C_((222,54,48)),-.08),(.46,C_((150,18,30)),.06)):cv2.ellipse(im,(int(round(x+ox*r)),int(round(y+ox*r))),(max(1,int(round(r*rr))),max(1,int(round(b*rr)))),a,0,360,cc,-1)
    if r>4:cv2.ellipse(im,(x,y),(int(r*.72),max(1,int(b*.72))),a,190,275,C_((255,150,126)),1 if r<9 else 2)
def drop(im,x,y,r,pal,st=1.):
    x,y,r=int(x),int(y),max(1,int(r))
    p=np.array([(0,-2.1*st)]+[(math.sin(a),-math.cos(a)) for a in np.linspace(.75,5.53,14)])*r+[x,y]
    cv2.fillPoly(im,[np.round((p-[x,y])*1.25+[x,y]).astype(np.int32)],tuple(int(v) for v in pal[0]));cv2.fillPoly(im,[np.round(p).astype(np.int32)],tuple(int(v) for v in pal[3]))
    if r>2:cv2.ellipse(im,(x,y+int(r*.25)),(int(r*.72),int(r*.6)),0,20,160,tuple(int(v) for v in pal[2]),max(1,r//3));cv2.ellipse(im,(x-int(r*.35),y-int(r*.1)),(max(1,int(r*.22)),max(1,int(r*.4))),20,0,360,(255,255,255),-1)
    else:im[max(0,min(H-1,y-1)),max(0,min(W-1,x-1))]=(255,255,255)
def rr_(im,x0,y0,x1,y1,r,pal,f,ol=OL,al=1.):
    """rounded box, f = shade field"""
    m=np.zeros((H,W),np.uint8);cv2.rectangle(m,(x0+r,y0),(x1-r,y1),1,-1);cv2.rectangle(m,(x0,y0+r),(x1,y1-r),1,-1)
    for a,b in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):cv2.circle(m,(a,b),r,1,-1)
    k=m>0;c=ramp(np.clip(f,0,.99)*np.ones((H,W)),pal,.9);im[k]=(im[k]*(1-al)+c[k]*al).astype(np.uint8);e=(cv2.dilate(m,np.ones((3,3)))>0)&~k;im[e]=ol;return k
def glass(x0,x1,b=.36):
    u=(X_-x0)/(x1-x0);return b+.40*np.exp(-((u-.16)/.05)**2)+.22*np.exp(-((u-.86)/.05)**2)+.20*np.exp(-((u-.24)/.02)**2)-.10*np.sin(np.pi*np.clip(u,0,1))+.02*noise(H,W,2,7)
# ---------------------------------------------------------------- bed
BED=ld('bed')
_bk=BED['mid']['F'][0];_q=cv2.resize(np.roll(_bk[:260],-60,1)[:,:230],(W,H),interpolation=0);NIGHT=(cv2.GaussianBlur(_q,(0,0),7).astype(float)*np.array([.50,.58,.66])+4);NIGHT=np.clip(NIGHT+(BT[...,None]-.5)*12,0,255);NIGHT=((NIGHT//9)*9).astype(np.uint8)
_q=cv2.resize(BED['low']['F'][0][600:860,:150],(W,H),interpolation=0);UNDER=np.clip(cv2.GaussianBlur(_q,(0,0),6).astype(float)*np.array([.62,.66,.70])+(BT[...,None]-.5)*12+4,0,255);UNDER=((UNDER//9)*9).astype(np.uint8)
# ---------------------------------------------------------------- the drip
CHX0,CHX1,CHY0,CHY1,CLV=120,180,104,238,186
_dpc={}
def dripbase():
    if 'b' in _dpc:return _dpc['b']
    im=NIGHT.copy()
    f=.52+.05*noise(H,W,(10,4),3)+.22*np.exp(-((X_-92)/8)**2)+.12*np.exp(-((X_-206)/7)**2)-.0012*(X_-150);rr_(im,72,-30,228,66,18,WAT,f)
    im[40:42,196:216]=(20,50,90);im[18:20,204:216]=(20,50,90)
    rr_(im,138,66,162,88,3,GLS,glass(138,162,.5));rr_(im,143,88,157,108,2,GLS,glass(143,157,.62))
    for k in(rr_(im,144,238,156,520,1,GLS,glass(144,156,.45)),):pass
    k=(np.abs(X_-150)<3.5)&(Y_>240);im[k]=WAT[3];im[(np.abs(X_-148.5)<1)&(Y_>240)]=WAT[5]
    _dpc['b']=im;return im
_HP=ld(VID+'kettleclock/a/hand_t.pkl')['pinL'];HPN=[]
for d in _HP:
    a,m=d['im'],d['m'];sk=a[...,0].astype(int)>a[...,2];o=np.where(sk[...,None],pmap(a,GLV,1.05,.02),pmap(a,SCR,1.25,.05)).astype(np.uint8);dk=a.max(-1)<48;o[dk]=(10,12,34);HPN.append((o,m))
def drip(t,f,wheel=None,hand=None,ph=0.):
    """f flow 0 drops .. 1 solid jet; wheel 0 shut .. 1 open; hand 0..1 in; ph drop phase"""
    im=dripbase().copy();r=np.random.default_rng(int(t*22))
    m=(X_>CHX0)&(X_<CHX1)&(Y_>CHY0)&(Y_<CHY1);im[m]=(im[m]*.55+np.array([40,70,86])*.45).astype(np.uint8)
    sy=CLV+(2.2+2*f)*np.sin(X_*.21+t*13)*(.35+.65*f)-6*f*np.exp(-((X_-150)/9)**2)*math.sin(t*40);w=m&(Y_>sy);im[w]=ramp(np.clip(.52+.20*np.exp(-((X_-130)/6)**2)-.0035*(Y_-CLV)+.05*noise(H,W,5,4),0,.99),WAT,.9)[w];im[w&(Y_<sy+2)]=(226,248,255)
    if f>.72:                                              # a solid stream
        wd=5.5+3.5*(f-.72)/.28;k=m&(np.abs(X_-150-1.2*np.sin(Y_*.13-t*34))<wd*(1+.16*np.sin(Y_*.32-t*46)))&(Y_<sy+3);im[k]=ramp(np.clip(.70+.055*(150-X_)+.15*np.sin(Y_*.4-t*60),0,.99),WAT,.9)[k];e=k&~(cv2.erode(k.astype(np.uint8),K3)>0);im[e]=WAT[1]
        for i in range(16):
            x=150+r.normal(0,14);y=CLV+r.uniform(-20,2)
            if CHX0+3<x<CHX1-3:cv2.circle(im,(int(x),int(y)),1+i%2,(210,240,255),-1)
        for i in range(12):x=150+r.normal(0,11);y=CLV+r.uniform(3,40);cv2.circle(im,(int(np.clip(x,CHX0+4,CHX1-4)),int(y)),1+i%3,(190,232,252),1)
    else:
        hz=1.1+5*f;p=(t*hz+ph)%1
        if p<.45:q=p/.45;drop(im,150,CHY0+6+5*q,2+5*q,WAT,.7)
        else:q=(p-.45)/.55;y=CHY0+12+(CLV-CHY0-14)*min(1,q*1.5)**1.8;(drop(im,150,y,6,WAT,1.1) if q*1.5<1 else cv2.ellipse(im,(150,CLV),(int(6+30*(q*1.5-1)),int(2+5*(q*1.5-1))),0,0,360,(226,248,255),1))
    g=glass(CHX0,CHX1,0.);hl=m&(g>.20)&(BT<.75);im[hl]=np.clip(im[hl].astype(int)+[70,84,90],0,255);cv2.rectangle(im,(CHX0,CHY0),(CHX1,CHY1),OL,2);cv2.rectangle(im,(CHX0+2,CHY0+2),(CHX1-2,CHY1-2),(150,190,204),1);rr_(im,CHX0-3,CHY0-4,CHX1+3,CHY0+5,2,GLS,glass(CHX0,CHX1,.55));rr_(im,CHX0-3,CHY1-5,CHX1+3,CHY1+4,2,GLS,glass(CHX0,CHX1,.55))
    for i in range(int(3+8*f)):y=244+((t*(60+260*f)+i*37)%290);im[int(min(H-3,y)):int(min(H-1,y+4)),149:151]=(255,255,255)
    if wheel is not None:
        wy=int(lp(382,322,wheel));rr_(im,126,296,174,410,6,hx('2a3a5a 46608c 6c8cb8 98b4d6 c4d8ec eef6ff'),.62-.010*(X_-150)+.03*noise(H,W,2,9));rr_(im,138,306,162,400,4,hx('0a1020 141c34 202c4c 2e3e66'),.5-.02*(X_-150));im[300:404,149:151]=WAT[3]
        cv2.circle(im,(150,wy),20,OL,-1);cv2.circle(im,(150,wy),18,(214,96,30),-1);cv2.circle(im,(150,wy),14,(244,140,52),-1);cv2.circle(im,(150,wy),6,(150,54,14),-1);a0=wheel*4.5
        for i in range(10):a=a0+i*.6283;c,s=math.cos(a),math.sin(a);cv2.line(im,(int(150+14*c),int(wy+14*s)),(int(150+18*c),int(wy+18*s)),(110,36,10),2)
        cv2.ellipse(im,(146,wy-5),(9,6),-30,190,290,(255,214,150),2)
        if hand:
            j=min(2,int((wheel*7)%3));a,mm=HPN[j];x=150+88+int(230*(1-hand));y=wy+82;s=np.zeros((H,W),bool)
            q=im.copy();mk=put(q,a,mm,x+8,y+12);im[mk]=(im[mk]*.55).astype(np.uint8);b=cv2.dilate(np.pad(mm,2).astype(np.uint8),K3)>0;aa=np.zeros(b.shape+(3,),np.uint8)+np.array(OL,np.uint8);aa[2:-2,2:-2][mm]=a[mm];put(im,aa,b,x,y)
    return im
# ---------------------------------------------------------------- his hand, a vein that flattens
HO,HM,HSK=ld(VID+'rentpaid/a/hands.pkl')['open']
def sheetbg():
    n=noise(H,W,(26,9),3);n1=noise(H,W,9,4);n2=noise(H,W,1.2,5);return ramp(np.clip(.50+.16*n+.07*n1+.03*n2-.0004*(X_-150),0,.99),hx('0a1230 121e4a 1c2e68 2a4288 3c5aa4 5274bc 6c90d0 8aaae0'),.9).astype(np.uint8)
SHB=sheetbg();VN=[bez([(118,196),(124,222),(144,236),(150,262)],24),bez([(150,186),(156,214),(146,236),(150,262)],24),bez([(150,262),(152,292),(146,322),(152,372)],30)]
VD=np.minimum.reduce([polyd(X_,Y_,v)[0] if isinstance(polyd(X_,Y_,v),tuple) else polyd(X_,Y_,v) for v in VN])
def handfr(t,full,run=1.):
    """full 1 = plump vein, 0 = flat"""
    im=SHB.copy();s=np.zeros((H,W),bool);s[14:,10:]=HM[:-14,:-10];im[s]=(im[s]*.5).astype(np.uint8);a=HO.copy();w=1.2+6.4*full
    k=HM&(VD<w+2.5);q=np.clip(1-VD/(w+1),0,1);sg=np.clip((np.roll(VD,(2,2),(0,1))-VD),-2,2)
    f=a.astype(float);f[k]=f[k]*(1-(.12+.46*full)*q[k][:,None])+np.array([84,112,158])*((.12+.46*full)*q[k])[:,None];f+=(sg*20*full*(VD<w+2)*HM)[...,None];
    if full<.6:g=HM&(VD<1.6);f[g]*=lp(.72,1,full/.6)
    a=np.clip(f,0,255).astype(np.uint8);im[HM]=a[HM]
    # cannula: tape, hub, line
    c=np.array([(118,246),(186,252),(184,288),(116,282)],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[c+[3,5]],1);im[m>0]=(im[m>0]*.6).astype(np.uint8);m[:]=0;cv2.fillPoly(m,[c],1);m=m>0;im[m]=(im[m]*.30+ramp(np.clip(.74+.06*noise(H,W,3,6)-.001*(X_-150),0,.99),DRSP,.9)[m]*.70).astype(np.uint8);cv2.polylines(im,[c],True,(70,66,70),1)
    cv2.line(im,(150,266),(151,300),OL,4);cv2.line(im,(150,266),(151,300),(230,236,240),2);p=bez([(150,262),(150,226),(196,236),(300,150)],40).round().astype(np.int32)
    cv2.polylines(im,[p+[6,8]],False,(24,34,70),7);cv2.polylines(im,[p],False,OL,9);cv2.polylines(im,[p],False,(150,196,216),6);cv2.polylines(im,[p],False,tuple(int(v) for v in WAT[3]),3)
    cv2.rectangle(im,(141,250),(160,276),OL,-1);cv2.rectangle(im,(143,252),(158,274),(236,120,150),-1);cv2.rectangle(im,(145,252),(148,274),(255,190,206),-1)
    for i in range(16):
        u=((i/16-0)+t*1.5)%1;x,y=p[int((1-u)*39)];cv2.circle(im,(int(x),int(y)),1,(255,255,255),-1)
    return im
# ---------------------------------------------------------------- face
class Mn(Man):
    def __init__(s):
        super().__init__(VID+'twistedlamp/a/bust') if 0 else None
def mkman():
    import shutil,os
    shutil.copy(VID+'wrongcalm/a/b0.pkl',D_+'bust.pkl');m=Man('bust');a=m.im;Y=m.Y;X=m.X;r=a.astype(int);sat=r.max(-1)-r.min(-1)
    sh=m.m&(Y<655)&(r[...,1]>r[...,0]-4);sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;sh&=m.m&(Y<640)
    hr=m.m&(sat<34)&(Y>800);hr=cv2.morphologyEx(hr.astype(np.uint8),cv2.MORPH_CLOSE,K3)>0;hr&=m.m;a[hr]=pmap(a,hx('0a0608 180e0e 281a18 3a2822 4e382e 66503e 7e6850'),.95,-.06)[hr]
    l=((Y*.075+np.abs(X)*.026)%3.2);v=.40+.50*lum(a)+.030*l+.05*np.random.default_rng(3).standard_normal(Y.shape)*.4;v=np.where(l<.16,v-.22,v);q=DRSP[np.clip(np.floor(np.clip(v,0,.99)*len(DRSP)+bb(*v.shape)*.7),0,len(DRSP)-1).astype(int)]
    a[sh]=q[sh];e=sh&~(cv2.erode(sh.astype(np.uint8),K3)>0);a[e]=(60,50,48);m.im=a;return m
MAN=mkman()
def pillow():
    n=noise(H,W,20,4);im=np.zeros((H,W,3),np.uint8);im[:]=(NIGHT*.9).astype(np.uint8);f=1-(np.abs((X_-150)/152)**3.4+np.abs((Y_-300)/250)**3.4);k=f>0;f1=noise(H,W,(5,16),7);v=.52+.16*np.clip(f*2.4,0,1)+.08*f1-.16*(X_-150)/150-.05*(Y_-260)/200;im[k]=ramp(np.clip(v,0,.99),hx('2a4050 46606e 6a8490 92aab2 b8cace d8e4e4 f2f6f2'),.9)[k];im[k&(f<.03)]=(16,24,34);return im
PIL=pillow()
def faceim(t,puff=0.,dry=1.,**k):
    im=PIL.copy();a=MAN.face(**k).copy()
    if dry>0:                                             # cracked, pale lips
        X,Y=MAN.X,MAN.Y;L=(np.abs(X)<23)&(np.abs(Y-728.5)<7.5*np.clip(1-(X/25)**2,0,1)**.6+.4);g=a[L].astype(float);a[L]=np.clip(g*.72+np.array([206,176,160])*.22,0,255).astype(np.uint8)
        cr=L&(np.abs(((X+1.1*np.sin(Y*1.3))%5.4)-2.7)<.42)&(np.abs(Y-728.5)>1.2);a[cr]=(112,48,44);fl=L&(np.abs(((X*.8+Y*.7+2)%7.3)-3)<.5)&(np.sin(X*2+Y)>.1);a[fl]=(238,220,204)
    sc=.92;x,y=150,322+1.5*math.sin(t*2.2);m=MAN.m
    if puff>0:                                            # face and eyelids puff up
        h,w=m.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);cx,cy=MAN.px(0,752);dx,dy=xx-cx,yy-cy;g=np.exp(-((dy/115)**2))*np.exp(-((np.abs(dx)/150)**4));s=1/(1+.33*puff*g);a=cv2.remap(a,(cx+dx*s).astype(np.float32),(cy+dy*(1/(1+.05*puff*g))).astype(np.float32),0);m=cv2.remap(m.astype(np.uint8),(cx+dx*s).astype(np.float32),(cy+dy*(1/(1+.05*puff*g))).astype(np.float32),0)>0
    s=np.roll(np.roll(m,12,0),10,1);z=im.copy();mm=put(z,a,s,x,y,sc);im[mm]=(im[mm]*.6).astype(np.uint8);b=cv2.dilate(m.astype(np.uint8),K3)>0;aa=a.copy();aa[b&~m]=OL;put(im,aa,b,x,y,sc);return im
# ---------------------------------------------------------------- capillary
OFFS=[-189.,-123.,-57.,9.,75.,141.,207.];CAP=[a for a,_ in ld('cap')];GP=gaps();CO=(math.cos(math.radians(15)),math.sin(math.radians(15)))
def cap(t,s,leak=0.,alarm=None,crowd=0.,speed=62,glow=None):
    """s = state index 0..14"""
    i=int(np.clip(round(s),0,15));g,R,sw,pf=CST[i];im=CAP[i].copy();r=np.random.default_rng(3)
    for j in range(int(46*pf)+4):                         # glints of plasma riding down
        a,b,c_=r.random(3);u=((a*620+t*speed*(1.2+.7*c_))%620)-310;w=(b*2-1)*(R-6);x,y=xy(u,w);x1,y1=xy(u+5+5*c_,w);cv2.line(im,(int(x),int(y)),(int(x1),int(y1)),(255,226,140),1)
    n=22
    for j in range(n):                                    # red cells stay in
        a,b=(j*.618)%1,r.uniform(-1,1);u=((a*620+t*speed*(1-.72*crowd))%620)-310;w=b*(R-15)+3*math.sin(t*1.7+j);x,y=xy(u,w);cell(im,x,y,12.5,75+r.uniform(-50,50)+t*24*(j%3-1),.55+.35*abs(math.sin(t*1.1+j)),.1*crowd)
    if leak>0:
        for j,(u0,sd) in enumerate(GP):                   # plasma streams out through the side gaps
            for q in range(6):
                p=(t*1.05+q/6+j*.37)%1
                if ((j*7+q*3)%10)/10>leak:continue
                w=sd*(R-16+p*86);u=u0+10*math.sin(j+p*4)*p+18*p*p;x,y=xy(u,w);rr=lp(6.5,3.4,p);cv2.circle(im,(int(x),int(y)),int(rr)+1,(110,60,8),-1);cv2.circle(im,(int(x),int(y)),int(rr),(252,204,84),-1);im[int(np.clip(y-1,0,H-1)),int(np.clip(x-1,0,W-1))]=(255,250,220)
    if alarm is not None:                                 # alarm signals drift in from the burn
        a=t-alarm;k=np.random.default_rng(9)
        for j in range(54):
            d0,b,c_=k.random(3);p=a*.95-d0*.9
            if p<0:continue
            sd=-1 if j%4 else 1;w=sd*lp(230,R+24-34*c_,cl(p*1.5));gu=OFFS[j%len(OFFS)];u=lp((b-.5)*470,gu+(b-.5)*34,cl(p*1.5))+3*math.sin(t*5+j);x,y=xy(u,w);x,y=int(x),int(y);z=5+(j%3)
            for q,cc in((z+2,(80,16,4)),(z,(255,112,28)),(z-3,(255,236,150))):cv2.fillPoly(im,[np.array([(x,y-q),(x+q,y),(x,y+q),(x-q,y)],np.int32)],cc)
    return im,R
# ---------------------------------------------------------------- the network of small vessels
def net():
    import os
    if os.path.exists(D_+'net.pkl'):return ld('net')
    r=np.random.default_rng(12);S=[]
    def br(x,y,a,w,L,n):
        p=[(x,y)]
        for i in range(8):a+=r.normal(0,.10);x+=L/8*math.sin(a);y+=L/8*math.cos(a);p.append((x,y))
        S.append((np.array(p,float),w))
        if n>0:
            for s in(-1,1):br(x,y,a*.55+s*r.uniform(.42,.72),w*.66,L*r.uniform(.68,.84),n-1)
    br(150,-60,0.05,17,175,4)
    im=ramp(np.clip(.36+.09*noise(H,W,12,3)+.06*noise(H,W,2,4),0,.99),hx('04141a 08222a 0e343a 16494c 226260 347e76'),.9).astype(np.uint8);b=np.full((H,W),9.);wd=np.zeros((H,W))
    for p,w in sorted(S,key=lambda q:q[1]):
        d=polyd(X_,Y_,p);d=d[0] if isinstance(d,tuple) else d;k=d<w+2;s_=k&(d>w);z=np.roll(np.roll(k,5,0),4,1)&~k;im[z]=(im[z]*.75).astype(np.uint8);im[s_]=(18,4,14);k=d<w;v=np.clip(.82-.62*(d/w)**2+.03*noise(H,W,1.2,8)+.0*w,0,.99);im[k]=ramp(v,hx('3a0a1c 681628 9c2a36 c84a48 e87a64 f8b494'),.9)[k]
    pickle.dump((im,S),open(D_+'net.pkl','wb'));return im,S
NET,NS=net()
def netfr(t):
    im=NET.copy()
    for j,(p,w) in enumerate(NS):
        for q in range(4):
            u=(t*1.3+q/4+j*.31)%1*7.99;i=int(u);x,y=p[i]*(1-u%1)+p[i+1]*(u%1);cell(im,x,y,max(2,w*.55),j*40+t*60,.7)
    return im
# ---------------------------------------------------------------- sieve
SV=ld('sieve')
def sievefr(t,q):
    im=SV['bg'].copy();cx,cy=SV['pt']['c'];ty=SV['pt']['tap'][1];by=SV['pt']['bot'][1]
    low=min(H,by+(q-.10)*1500);r=np.random.default_rng(5)
    for i in range(44):                                   # it runs straight through
        x=cx+(i/43-.5)*150+r.uniform(-3,3);y0=by-40*(abs(i/43-.5)*2)**2.2-6;L=r.uniform(14,46);v=r.uniform(330,470)
        for k in range(3):
            y=y0+((t*v+k*110+r.uniform(0,200))%300)
            if y>low:continue
            y2=min(H-1,y+L);cv2.line(im,(int(x),int(y)),(int(x),int(y2)),tuple(int(z) for z in WAT[2+i%3]),2);cv2.line(im,(int(x),int(y)),(int(x),int(min(y2,y+5))),(236,250,255),1)
    a,m,bk=SV['im'],SV['m'],SV['back'];im[bk]=a[bk]
    st=(np.abs(X_-cx-1.0*np.sin(Y_*.10-t*30))<15*(1+.05*np.sin(Y_*.25-t*40)))&(Y_>ty-4)&(Y_<cy+38);im[st]=ramp(np.clip(.60+.028*(cx-X_)+.12*np.sin(Y_*.23-t*52+X_*.1)+.05*noise(H,W,2,3),0,.99),WAT,.9)[st];e=st&~(cv2.erode(st.astype(np.uint8),K3)>0);im[e]=WAT[1]
    d=np.hypot((X_-cx)/(48+4*math.sin(t*22)),(Y_-cy-38)/18);sp=d<1;im[sp&(BT<1.15-d*.7)]=ramp(np.clip(.95-.5*d+.15*np.sin(d*14-t*30),0,.99),WAT,.9)[sp&(BT<1.15-d*.7)]
    rr=np.random.default_rng(int(t*24))
    for i in range(18):a_=rr.uniform(0,6.28);z=rr.uniform(10,46);cv2.circle(im,(int(cx+z*math.cos(a_)),int(cy+34+z*.4*math.sin(a_)-rr.uniform(0,22))),1+i%2,(222,244,255),-1)
    f=m&~bk;im[f]=a[f];return im
# ---------------------------------------------------------------- the urine meter
MX0,MX1,MY0,MY1=78,222,150,440;YL=lambda l:MY1-10-(MY1-MY0-30)*l
def meterbase():
    if 'm' in _dpc:return _dpc['m']
    im=UNDER.copy();im[96:112]=(30,40,54);im[98:110]=(140,156,172);im[99:102]=(226,234,240)
    for x in(100,200):cv2.line(im,(x,104),(x,MY0+4),OL,8);cv2.line(im,(x,104),(x,MY0+4),(196,208,218),4)
    m=rr_(im,MX0,MY0,MX1,MY1,12,GLS,glass(MX0,MX1,.34)+.03*noise(H,W,(12,4),5),al=.80);_dpc['mm']=m
    rr_(im,138,0,162,138,1,GLS,glass(138,162,.5));k=(np.abs(X_-150)<5)&(Y_<136);im[k]=URI[3];im[(np.abs(X_-148)<1)&(Y_<136)]=URI[5];rr_(im,130,132,170,160,4,GLS,glass(130,170,.6))
    _dpc['m']=im;return im
def meter(t,l,rate=1.,line=1.,ok=None):
    im=meterbase().copy();m=_dpc['mm'];top=YL(l)+1.5*np.sin(X_*.10+t*4);k=m&(Y_>top)&(X_>MX0+5)&(X_<MX1-5)&(Y_<MY1-5);im[k]=ramp(np.clip(.60+.24*np.exp(-((X_-100)/8)**2)+.05*noise(H,W,3,2)-(Y_-top)*.0012,0,.99),URI,.9)[k];im[k&(Y_<top+2)]=(255,250,214)
    for i in range(1,12):y=int(YL(i/12));im[y:y+2,MX1-(34 if i%3 else 48):MX1-12]=(24,44,64)
    if line>0:
        y=int(YL(.5));x1=int(lp(MX0-14,MX1+14,line));col=(70,230,150);cv2.rectangle(im,(MX0-14,y-3),(x1,y+3),OL,-1);cv2.rectangle(im,(MX0-14,y-2),(x1,y+2),col if ok is None or int(t*6)%2 else (220,255,230),-1);im[y-2:y-1,MX0-14:x1]=(214,255,232)
    hz=1.15*rate+.001;p=(t*hz)%1;ty=YL(l)
    if rate>0:
        if p<.4:drop(im,150,164+3*p/.4,1+5*p/.4,URI,.7)
        else:q=(p-.4)/.6*1.4;y=168+(ty-172)*min(1,q)**1.9;(drop(im,150,y,6,URI,1.15) if q<1 else cv2.ellipse(im,(150,int(ty)),(int(6+60*(q-1)),int(2+7*(q-1))),0,0,360,(255,250,214),1))
    return im
# ---------------------------------------------------------------- kidney
KD=ld(VID+'stone/a/kid.pkl')[0]
