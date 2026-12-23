"""kitchen corner with the week on the wall, his face, meter, cell, drip, kidneys, list"""
import sys;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import facea as FA,functools
HERE='/home/claude/px/vid/mondaytablet/';FA.LA=HERE+'a/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'));X,Y=X_,Y_
BMW=np.tile(B8+.5,(66,38))[:H,:W]
FA.PAL['T']=dict(SK=hx('240e0c 42201a 6a3828 8c5036 ac6c48 c8885e dca47c ecc09a f6d8b8 fcecd4'),LIP=hx('30100e 5e2826 86423a a65c4e c07a68 d89a86 eebca8'),IR=hx('0c0604 1e1008 382010 543418 72501f 966e34 c09a58'),BR=hx('0c0c10 1c1c22 34343c 54545e 7c7c86'))
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def stamp(v,a,m,x,y):
    h,w=m.shape;x,y=int(round(x)),int(round(y));a0,b0,c0,d0=max(0,y),min(v.shape[0],y+h),max(0,x),min(v.shape[1],x+w)
    if a0<b0 and c0<d0:q=v[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x];q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
def dith(im,k,col,a,s=.55):k=k&(BMW[:im.shape[0],:im.shape[1]]<a);im[k]=np.clip(im[k]*(1-s)+np.array(col)*s,0,255).astype(np.uint8)
def ballspr(r,pal,line):
    n=int(r)+3;z=np.zeros((2*n+1,2*n+1,3),np.uint8);M.blob(z,n,n,r,r,hx(pal),line);yy,xx=np.mgrid[-n:n+1,-n:n+1];return z,np.hypot(xx,yy)<=r+.9
def ball_(im,S_,r,x,y):a,m=S_[r];n=(m.shape[0]-1)//2;stamp(im,a,m,x-n,y-n)
INS_={r:ballspr(r,'04303a 0a6878 18a4b0 40dcd8 9cf8ec e8fffa',(2,20,34)) for r in(3,4,5,6,7)};ADR={r:ballspr(r,'5a1c04 a03c08 e0701c ffa040 ffd48c fff4dc',(40,10,4)) for r in(4,5,6,8)}
def putd(im,d,x,y,sc=1.,rot=0.,sh=True,al=None,f=None):
    """sprite dict with a soft hard-edged shadow"""
    a,m=d['im'],d['m']
    if f is not None:a=np.clip(a*np.array(f),0,255).astype(np.uint8)
    if sh:q=im.copy();k=put(q,a,m,x+7,y+9,sc,rot,al);im[k]=(im[k]*.55).astype(np.uint8)
    return put(im,a,m,x,y,sc,rot,al)
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'T');s.K={};X_q,Y_q=s.X,s.Y;b=np.tile(B8,(s.h//8+1,s.w//8+1))[:s.h,:s.w]+.5;ax=np.abs(X_q);n_=noise(s.h,s.w,.7,8);top=np.interp(ax,[0,10,22,29,38,48,58,66,74],[750,748,742,730,722,732,750,772,796]);low=688+17*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/28.)**2+((Y_q-729)/9.)**2<1;q=np.clip(np.minimum((top-Y_q)/7.,(Y_q-low)/4.),0,1);k=s.m&~mo&(q>.03)&(q*.62+.20*n_>b);s.im[k]=(s.im[k]*.34+np.array([26,24,30])).astype(np.uint8);g=np.random.default_rng(4).random(k.shape)<.16;s.im[k&g]=(150,148,156)
    def draw(s,o=0.,chew=0.,pale=0.,**k):
        """o: how wide the mouth is open 0..1 (jaw really drops); pale 0..1"""
        o=round(o*8)/8;chew=round(chew*4)/4;pale=round(pale*8)/8;key=(o,chew,pale,tuple(sorted((a,str(np.round(b,2))) for a,b in k.items())))
        if key in s.K:return s.K[key]
        im=super().face(**k).copy();Xq,Yq=s.X,s.Y;b=np.tile(B8,(s.h//8+1,s.w//8+1))[:s.h,:s.w];p=s.s/1000
        dr=17*o+4*chew
        if dr>0:
            w=1/(1+np.exp((Yq-726+dr*.5)/2.2))*np.clip((Yq-655)/32,0,1)*np.clip(1.30-np.abs(Xq)/80,0,1);dy=dr*w*p;q=cv2.remap(im,s.xx.astype(np.float32),(s.yy-dy).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);q[~s.m]=im[~s.m];im=q
        if pale>0:
            sk=s.m&(im[...,0]>im[...,2].astype(int)+18)&(Yq>655+1150*(np.abs(Xq)/1000)**1.35-30*np.exp(-(Xq/30)**2)+1);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([1.06,1.01,.84]);im[sk]=np.clip(im*(1-.44*pale)+g*.44*pale,0,255).astype(np.uint8)[sk]
        if o>0:
            LIP,SK=s.p['LIP'],s.p['SK'];TE=hx('7a7478 b8b0a8 e0d8c8 f6f0e2 ffffff');TN=hx('4a1020 7a2236 a83e50 cc6470 e6908e f8c0b4');x=Xq/(25.5-1.5*o);a=np.clip(1-np.abs(x)**2.3,0,1);tp=730+1.*o*a;bt=727.5-23*o*a**.62;ul=6.0*a**.75*(1-.2*np.exp(-(x/.13)**2));ll=7.2*a**.7;S=np.abs(x)<1
            K=S&(Yq<tp+ul)&(Yq>=tp);im[K]=FA.q_(.36+.05*(Yq-tp)-.12*x,LIP,b)[K];K=S&(Yq<=bt)&(Yq>bt-ll);im[K]=FA.q_(.64-.075*np.abs(Yq-bt+ll*.45)-.14*x+.05*np.sin(Xq*1.9),LIP,b)[K]
            O=S&(Yq<tp)&(Yq>bt);im[O]=FA.q_(.25+.02*(Yq-bt),hx('14020a 24060f 380c18 4e1420'),b)[O];K=O&(Yq>tp-5.4*min(1,o*1.6))&(np.abs(x)<.86);im[K]=FA.q_(.95-.35*np.abs(x)-.06*(tp-Yq),TE,b)[K];im[K&(np.abs((Xq+3.8)%7.6-3.8)<.36)]=(150,134,128)
            K=O&(((Xq)/(17.))**2+((Yq-bt-1)/(11*o+.1))**2<1);im[K]=FA.q_(.66-.02*np.abs(Xq)-.03*(Yq-bt),TN,b)[K];K=K&(np.abs(Xq)<.5);im[K]=(150,50,66)
        if len(s.K)>90:s.K.clear()
        s.K[key]=im;return im

HEAD=Man('head');PR=pk('prop');CUP=pk('cup');PRK=pk('prick');OPN=pk('open');ISL=pk('islet');ORG=pk('org');BODY=pk('bodyT');KDC=pickle.load(open('/home/claude/px/vid/stone/a/kid.pkl','rb'))[0][0]
_sm={}
def tabm(im,x,y,r,a=0.):
    """the magenta tablet, flat on, radius r"""
    r=max(3,int(round(r)));a=int(a/12)*12
    if (r,a) not in _sm:
        d=PR['tab'];s=2*r/160.;A=cv2.getRotationMatrix2D((100,80),a,s);n=r+3;A[0,2]+=n-100;A[1,2]+=n-80;z=2*n+1;b=cv2.warpAffine(d['im'],A,(z,z),flags=cv2.INTER_AREA if r>12 else 1);yy,xx=np.mgrid[-n:n+1,-n:n+1];dd=np.hypot(xx,yy);b[dd>r-.6]=(96,16,60);u=xx*math.sin(math.radians(a))+yy*math.cos(math.radians(a));b[(np.abs(u)<max(.6,r*.07))&(dd<r-1)]=(130,26,80);_sm[(r,a)]=(b,dd<=r+.5)
    b,m=_sm[(r,a)];n=(m.shape[0]-1)//2;stamp(im,b,m,x-n,y-n)
def sugar(im,x,y,r,a=1.):
    x,y=int(x),int(y);r=max(3,int(r));h=max(2,int(r*.58));T=np.array([(x,y-h-r//2),(x+r,y-r//2),(x,y+h-r//2),(x-r,y-r//2)]);L=np.array([(x-r,y-r//2),(x,y+h-r//2),(x,y+h+r//2),(x-r,y+r//2)]);R=np.array([(x+r,y-r//2),(x,y+h-r//2),(x,y+h+r//2),(x+r,y+r//2)])
    for q,c in((T,(255,255,250)),(L,(206,220,240)),(R,(150,168,206))):cv2.fillPoly(im,[q],c)
    O_=np.array([T[0],T[1],R[3],R[2],L[3],T[3]]);cv2.polylines(im,[O_],True,(34,34,66),1)
    if r>5:im[max(0,min(H-1,y-r//2)),max(0,min(W-1,x))]=(214,226,244);im[max(0,min(H-1,y+r//3)),max(0,min(W-1,x-r//2))]=(170,190,220)
def cell_(im,x,y,r,a,q):
    x,y=int(x),int(y);b=max(1.2,r*q)
    for rr,cc,ox in((1.22,(34,4,14),0),(1.,(176,26,34),0),(.86,(222,54,48),-.08),(.46,(150,18,30),.06)):cv2.ellipse(im,(int(round(x+ox*r)),int(round(y+ox*r))),(max(1,int(round(r*rr))),max(1,int(round(b*rr)))),a,0,360,cc,-1)
    cv2.ellipse(im,(x,y),(int(r*.72),max(1,int(b*.72))),a,190,275,(255,150,126),1)
# ------------------------------------------------ the kitchen corner
def _wall():
    n=noise(H,W,18,3);n2=noise(H,W,1.2,5);v=.40+.045*n+.02*n2-.0006*(Y-200);im=ramp(np.clip(v,0,.99),hx('06201e 0a302c 10423a 18564a 246c5c 358472 50a08a'),.9).astype(np.uint8)
    u=(Y+.42*X);k=(np.abs(((u)%30)-15)<9.5)&(u>40)&(u<410)&(X>20+.10*Y);w=ramp(np.clip(v+.30,0,.99),hx('5a4a18 8a7424 b89a34 dcbc4e f2d878 fceeb0'),.9)
    im=np.where((k)[...,None],np.clip(im*.42+w*.52,0,255).astype(np.uint8),im);ed=(np.abs(np.abs(((u)%30)-15)-9.5)<.8)&(u>40)&(u<410)&(X>20+.10*Y)&(BMW<.5);im[ed]=(im[ed]*.8).astype(np.uint8)
    t=Y>404;gr=noise(H,W,1.5,8,14.);vv=.50+.10*gr+.05*noise(H,W,9,2,4.)-.0016*(Y-404)-.0006*(X-150);im[t]=ramp(np.clip(vv,0,.99),hx('220c08 401a0e 632c16 884220 ac5e30 cc8048 e6a66c'),.9)[t];im[(Y>=402)&(Y<406)]=(240,190,126);im[(Y>=406)&(Y<408)]=(60,24,14);return im
WALL=_wall();DARK=np.clip(cv2.GaussianBlur(WALL,(0,0),5)*np.array([.52,.56,.66]),0,255).astype(np.uint8);DARK=((DARK//8)*8).astype(np.uint8)
DAYS=('MON','TUE','WED','THU','FRI')
def calendar(im,x,y,ring=1.,today=-1.,tab=1.,t=0.):
    w,h=104,212;x,y=int(x),int(y);im[y+7:y+h+7,x+6:x+w+6]=(im[y+7:y+h+7,x+6:x+w+6]*.5).astype(np.uint8);im[y-2:y+h+2,x-2:x+w+2]=(24,14,20);im[y:y+h,x:x+w]=ramp(np.clip(.80+.04*noise(H,W,6,9)-.0006*(Y-y),0,.99),hx('b8a888 d6c8a8 ece0c4 f8f0dc fffaf0'),.7)[y:y+h,x:x+w]
    im[y:y+26,x:x+w]=(196,58,50);im[y:y+3,x:x+w]=(236,112,92);im[y+24:y+26,x:x+w]=(120,26,30)
    for i in range(6):a=x+11+i*16;cv2.circle(im,(a,y+13),4,(70,14,20),-1);cv2.line(im,(a,y-6),(a,y+11),(214,220,228),3);cv2.line(im,(a,y-6),(a,y+11),(250,252,255),1)
    for i,s in enumerate(DAYS):
        yy=y+30+i*36
        if i:im[yy-1,x+6:x+w-6]=(190,172,144)
        if today>=0 and i==int(round(today)):im[yy+1:yy+34,x+4:x+w-4]=(250,196,72)
        txt(im,(x+12,yy+18),s,VT(32),(40,24,34) if i>=today-.5 or today<0 else (150,132,120),'lm')
        if 0<i<today-.4:cv2.line(im,(x+10,yy+20),(x+54,yy+14),(196,58,50),2)
    if tab>0:tabm(im,x+80,y+48,13*tab,20)
    if ring>0:
        P=[(x+53+48*math.cos(a)*(1+.02*math.sin(a*3)),y+48+18*math.sin(a)+2*math.sin(a*2)) for a in np.linspace(-2.6,-2.6+6.7*ring,40)];cv2.polylines(im,[np.array(P).astype(np.int32)],False,(222,30,46),3)
    return im
def rimdrops(im,t,t0,cx,cy,g):
    """coffee thrown over the rim"""
    for i in range(int(max(0,(t-t0))*22)+1):
        r=np.random.default_rng(i+11);a=t0+i/22.;q=t-a
        if q<0 or q>.9:continue
        sd=-1 if i%2 else 1;vx=sd*r.uniform(20,120);vy=-r.uniform(110,250)*g;x=cx+sd*r.uniform(20,56)+vx*q;y=cy+vy*q+520*q*q;R=r.uniform(2,5.5)
        if y>H-6:continue
        cv2.circle(im,(int(x),int(y)),int(R)+1,(20,6,6),-1);cv2.circle(im,(int(x),int(y)),int(R),(96,46,22),-1);cv2.circle(im,(int(x-R*.3),int(y-R*.4)),max(1,int(R*.35)),(226,170,110),-1)
def hold(im,t,shk,x=0,y=0,sc=1.,f=None,spill=None):
    """his hand round the cup; shk 0..1 tremor"""
    jx=shk*(4.6*math.sin(t*57)+2.6*math.sin(t*83+1));jy=shk*(3.4*math.sin(t*69+2)+1.6*math.sin(t*41));ro=shk*4.2*math.sin(t*61+.6);a=CUP['im'].copy();c=CUP['cof'];ys,xs=np.nonzero(c);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();yy,xx=np.mgrid[0:440,0:440]
    u=(xx-(x0+x1)/2)/((x1-x0)/2);w=(yy-(y0+y1)/2)/((y1-y0)/2);sw=shk*math.sin(t*61);v=.36+.20*np.exp(-((w+.35+sw*.5*u)/.22)**2)*(np.abs(u)<.8)+.10*np.sin(u*9+w*5+t*(5+30*shk))*(.35+shk)-.10*np.abs(u);pal=hx('140406 260a0a 3e160e 5c2814 80421e aa6a34 dca468');b=np.tile(B8+.5,(55,55));a[c]=pal[np.clip((v*7+(b-.5)*.8).astype(int),0,6)][c]
    if f is not None:a=np.clip(a*np.array(f),0,255).astype(np.uint8)
    X0,Y0=150+x+jx,300+y+jy;q=im.copy();k=put(q,a,CUP['m'],X0+10,Y0+14,sc,ro);im[k]=(im[k]*.55).astype(np.uint8);put(im,a,CUP['m'],X0,Y0,sc,ro)
    rx,ry=X0+((x0+x1)/2-220)*sc,Y0+(y0-220+6)*sc
    if shk>.3:                                            # the coffee heaps up against one side
        s=np.sign(sw);h=int(abs(sw)*15*sc);px=rx+s*44*sc
        if h>4:P=np.array([(px-22,ry+8),(px-10,ry-h*.6),(px+s*8,ry-h),(px+16,ry-h*.3),(px+18,ry+8)]).astype(np.int32);cv2.fillPoly(im,[P],(92,44,20));cv2.polylines(im,[P[:4]],False,(224,166,104),2)
    if spill is not None and t>spill:
        g=min(1,(t-spill)*1.6)
        for i,(dx,l) in enumerate(((-42,92),(-18,140),(20,70),(41,118))):         # runs down the outside
            e=l*min(1,g*(1.2-.15*i));xa,ya=rx+dx*sc,ry+(20+6*(1-(dx/50)**2))*sc;cv2.line(im,(int(xa),int(ya)),(int(xa+(2 if dx<0 else -2)),int(ya+e*sc)),(44,16,10),7);cv2.line(im,(int(xa),int(ya)),(int(xa+(2 if dx<0 else -2)),int(ya+e*sc)),(112,56,26),4);cv2.line(im,(int(xa-1),int(ya)),(int(xa-1),int(ya+e*sc*.8)),(196,130,76),1);cv2.circle(im,(int(xa+(2 if dx<0 else -2)),int(ya+e*sc)),4,(112,56,26),-1)
        rimdrops(im,t,spill,rx,ry,1.)
    return rx,ry
def kitchen(t,shk,today=-1.,ring=1.,x=0,y=0,spill=None,bx=1.):
    im=WALL.copy();r=np.random.default_rng(2)
    for i in range(24):                                   # dust in the light
        px=(r.uniform(20,300)+t*r.uniform(-7,7))%W;py=(r.uniform(20,390)-t*r.uniform(3,10))%390;im[int(py),int(px)]=(236,220,150)
    calendar(im,40,112,ring,today,1.,t);putd(im,PR['strip'],150,458,.62,-6);putd(im,PR['box'],70,398,.72,0)
    if spill is not None:                                 # puddle on the table
        g=ss(t,spill+.35,spill+1.6);k=((X-196)/(6+66*g))**2+((Y-462+3*np.sin(X*.2))/(2+13*g))**2<1;im[k]=(74,32,16);e=k&~dil(~k,3);im[k&~e]=(150,92,50)
    hold(im,t,shk,x+122,y+4,.80,None,spill);return im
# ------------------------------------------------ face
def _back():
    im=cv2.resize(WALL[60:330,20:176],(W,H),interpolation=0);return (cv2.GaussianBlur(im,(0,0),1.2)[::2,::2]).repeat(2,0).repeat(2,1)[:H,:W]
BACK=_back()
SW=[((np.random.default_rng(i).uniform(84,216) if i%4 else 150+(-1)**(i//4)*np.random.default_rng(i).uniform(46,60)),(np.random.default_rng(i+50).uniform(168,214) if i%4 else np.random.default_rng(i+50).uniform(256,296)),np.random.default_rng(i+90).uniform(6,30)) for i in range(26)]
def face(t,dx=0,dy=0,sweat=0.,shk=0.,shade=None,sc=None,bg=None,**k):
    im=(BACK if bg is None else bg).copy();a=HEAD.draw(**k);m=HEAD.m;br=1.3*math.sin(t*2.2);jx,jy=shk*(2.8*math.sin(t*59)+1.4*math.sin(t*83)),shk*(1.8*math.sin(t*71+1));x0,y0=-60+dx+jx,dy+br+jy
    o=dil(np.pad(m,2));s=np.zeros((H,W),bool);stamp(s[...,None].repeat(3,2).astype(np.uint8),a,m,0,0);stamp(im,np.zeros(o.shape+(3,),np.uint8)+np.array([12,10,16],np.uint8),o,x0-2,y0-2);stamp(im,a,m,x0,y0)
    if sweat>0:
        for j,(sx,sy,v) in enumerate(SW[:int(26*sweat)]):
            run=(t*v*1.6+j*17)%(64 if (sx<92 or sx>208) else 26);x,y=int(sx+dx+jx),int(sy+run+dy+jy);L=int(3+min(run,26)*.35) if j%3==0 else 0
            if L:cv2.line(im,(x,y-L-6),(x,y),(224,206,196),1)
            cv2.ellipse(im,(x,y),(3,4),0,0,360,(74,70,96),-1);cv2.ellipse(im,(x,y),(2,3),0,0,360,(190,222,240),-1);im[max(0,y-2):y,max(0,x-1):x+1]=(255,255,255)
    if shade is not None:im=np.clip(im*np.array(shade),0,255).astype(np.uint8)
    return im
# ------------------------------------------------ prick + meter
def meter(im,x,y,sc,t,val=None,col=(255,96,90),graph=None,blink=False):
    d=PR['meter'];putd(im,d,x,y,sc);w0,h0=220,360;P=[(x+(a-w0/2)*sc,y+(b-h0/2)*sc) for a,b in d['scr']];q=np.array(P).astype(np.int32);c=np.array(P).mean(0);cv2.fillPoly(im,[q],(8,30,34));cv2.polylines(im,[q],True,(80,130,130),1)
    if val:
        if not blink or int(t*7)%4:f=VT(64 if sc>.9 else 48);txt(im,(int(c[0]),int(c[1]-12*sc)),val,f,col,'mm')
        txt(im,(int(c[0]),int(c[1]+24*sc)),'mmol/L',VT(32),(190,230,220),'mm')
    if graph is not None:
        x0,x1=P[0][0]+7,P[1][0]-7;y0,y1=P[0][1]+9,P[3][1]-7;im[int((y0+y1)/2+8):int((y0+y1)/2+9),int(x0):int(x1)]=(60,140,110);L=[(x0+(x1-x0)*i/(len(GR)-1),y1-(y1-y0)*v) for i,v in enumerate(GR)];n=int(graph*len(GR)+.001)
        for i in range(n):
            if i:cv2.line(im,tuple(int(z) for z in L[i-1]),tuple(int(z) for z in L[i]),(150,220,210),1)
        for i in range(n):g=GR[i]<.36;cv2.circle(im,tuple(int(z) for z in L[i]),4,(4,14,18),-1);cv2.circle(im,tuple(int(z) for z in L[i]),3,(255,96,90) if g else (110,240,170),-1)
    return c
GR=(.18,.62,.44,.20,.50,.40,.60,.62,.61)
def blood(im,x,y,r):
    if r<1:return
    cv2.circle(im,(int(x),int(y)),int(r)+1,(50,2,10),-1);cv2.circle(im,(int(x),int(y)),int(r),(196,16,34),-1);cv2.circle(im,(int(x-r*.35),int(y-r*.35)),max(1,int(r*.3)),(255,170,160),-1)
FTIP=(14,130)
def finger(im,x,y,sc=1.,f=None):
    """his fingertip lands on x,y"""
    putd(im,PRK,x-(FTIP[0]-220)*sc,y-(FTIP[1]-220)*sc,sc,0,True,None,f)
# ------------------------------------------------ inside
_ci=np.array(ISL['cell'])
def vessel(im,t,sug,ins,sp=70):
    """red cells, sugar, insulin riding in the small vessel; sug 0..1 , ins 0..1"""
    r=np.random.default_rng(4);wv=lambda x:3*math.sin(x*.045+1)
    for i in range(11):x=(i*31+r.uniform(-8,8)+t*sp)%350-25;y=332+wv(x)+r.uniform(-17,17)+2*math.sin(t*2+i);cell_(im,x,y,11,20*math.sin(t+i*2),.55+.3*abs(math.sin(t*.9+i)))
    n=24;o=r.permutation(n)
    for i in range(n):
        x=((o[i]*14.6)+r.uniform(-5,5)+t*sp*1.05)%350-25;y=332+wv(x)+r.uniform(-20,20);g=cl(sug*n-i)
        if g>.05:sugar(im,x,y,3+5*g)
    for i in range(int(26*ins)):x=(i*13.7+t*sp*1.1)%350-25;y=332+wv(x)+24*math.sin(i*2.4);ball_(im,INS_,4,x,y)
VES=[(196,214),(180,240),(212,250),(172,196),(238,204),(150,256),(236,256),(180,262),(132,194),(218,228),(196,234),(150,214),(160,236),(252,230)]
GX,GY=158,282
def betacell(t,press,flow,sug=.5,tab=None,ins=.3,glow=0.):
    """press 0..1 button; flow 0..1 insulin leaving; tab = (x,y,rot) tablet lying on the button"""
    im=_ci.copy();vessel(im,t,sug,ins)
    # gate in the membrane
    op=int(13*min(1,press*1.4));cv2.rectangle(im,(GX-24,GY-12),(GX+24,GY+14),(40,14,30),-1);cv2.rectangle(im,(GX-22,GY-10),(GX+22,GY+12),(96,104,128),-1);cv2.rectangle(im,(GX-22,GY-10),(GX+22,GY-7),(190,200,216),-1);cv2.rectangle(im,(GX-15,GY-8),(GX+15,GY+12),(20,8,24),-1)
    for s in(-1,1):a,b=sorted((GX+s*15,GX+s*(1+op)));im[GY-7:GY+11,a:b+1]=(226,176,72);im[GY-7:GY-5,a:b+1]=(255,232,150);im[GY-7:GY+11,(a if s<0 else b)]=(110,70,16)
    # wire from button to gate
    P=np.array(bez([(150,142),(112,170),(236,176),(118,262),(GX-20,GY-4)],40)).astype(np.int32);P=np.array(bez([(150,160),(134,180),(124,226),(128,262),(GX-22,GY-2)],40)).astype(np.int32);cv2.polylines(im,[P],False,(40,18,20),6);cv2.polylines(im,[P],False,(206,150,54) if press<.5 else (255,226,110),3)
    if press>.5:
        for j in range(3):q=P[int(((t*2.2+j/3)%1)*39)];cv2.circle(im,tuple(int(z) for z in q),4,(255,255,226),-1)
    for i,(x,y) in enumerate(VES):                        # stored insulin
        x+=2*math.sin(t*1.7+i);y+=2*math.cos(t*1.4+i*2);cv2.circle(im,(int(x),int(y)),9,(120,44,60),-1);cv2.circle(im,(int(x),int(y)),8,(255,236,214),-1);ball_(im,INS_,4,x,y)
    if flow>0:
        n=16
        for i in range(n):
            u=(t*1.15+i/n)%1
            if i/n>flow:continue
            j=i%len(VES);sx,sy=VES[(i*5)%len(VES)]
            if u<.5:k=ss(u,0,.5);x,y=lp(sx,GX,k),lp(sy,GY-14,k)
            else:k=(u-.5)/.5;x,y=GX+6*math.sin(i*2)+k*k*90,lp(GY-14,328+10*math.sin(i*3),min(1,k*1.5))
            ball_(im,INS_,5,x,y)
    d=PR['btn'][min(3,int(press*3.4))];dy=18*press*.35;putd(im,d,150,142,.98,0,False)
    if glow>0:
        k=np.hypot(X-150,(Y-138)*1.8);dith(im,(k>58)&(k<58+22*glow),(255,214,120),.5*glow,.6)
    if tab is not None:x,y,ro=tab;putd(im,PR['tab3'],x,y,.62,ro,True)
    return im
BY=lambda press:130+7*press                              # top of the button cap
def islet(t):
    im=ISL['islet'].copy()
    for j,P in enumerate(ISL['caps']):
        for i in range(9):u=(t*.42+i/9+j*.3)%1;q=P[int(u*(len(P)-1))];cell_(im,q[0],q[1],4,t*60+i*40,.7)
    return im
PLATE=pickle.load(open('/home/claude/px/vid/steaksoup/a/food.pkl','rb'))
def _empty():
    d=PLATE['bread'];a,m=d['im'].copy(),d['m'];h,w=m.shape;ys,xs=np.nonzero(m);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;rx,ry=(xs.max()-xs.min())/2,(ys.max()-ys.min())/2;yy,xx=np.mgrid[0:h,0:w];u=np.hypot((xx-cx)/rx,(yy-cy+3)/ry);k=m&(u<.80);v=.70-.10*((xx-cx)/rx*.6+(yy-cy)/ry)-.14*np.exp(-((u-.70)/.035)**2)+.10*np.exp(-((u-.76)/.03)**2);pal=hx('8296b0 a8bacc c8d6e2 e2eaf0 f4f7fa ffffff');b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];a[k]=pal[np.clip((v*6+b*.8).astype(int),0,5)][k];a[m&~k&(xx>cx)]=a[:,::-1][m&~k&(xx>cx)];z=a.astype(int);bad=m&~k&((z[...,0]>z[...,2]+12));a[bad]=a[:,::-1][bad];bad=m&~k&(a[...,0].astype(int)>a[...,2].astype(int)+12);a[bad]=(214,226,236);return dict(im=a,m=m)
EMPTY=_empty()
# ------------------------------------------------ drip
def _hosp():
    n=noise(H,W,20,8);im=ramp(np.clip(.40+.06*n+.05*np.cos(X/26.)-.0004*(Y-250),0,.99),hx('0c1430 141f46 1e2e5e 2c4278 3e5a94 5a7ab0'),.9).astype(np.uint8);return im
HOSP=_hosp()
def drip(t,lv,rate=1.):
    im=HOSP.copy();cv2.line(im,(150,-5),(150,104),(20,20,34),7);cv2.line(im,(150,-5),(150,104),(200,210,222),3)
    d=PR['bag'];sc=.74;cx,cy=150+1.5*math.sin(t*1.6),186;k=putd(im,d,cx,cy,sc,.8*math.sin(t*1.6));yb,yt=cy+83,cy-90;yl=lp(yb,yt+26,lv);w=k&(Y<yl)&(Y>yt+14)&(Y<yb);im[w]=(im[w]*np.array([.80,.80,.86])).astype(np.uint8);e=k&(np.abs(Y-yl-1.4*np.sin(X*.12+t*4))<1.2)&(np.abs(X-cx)<70);im[e]=(255,255,255)
    lx,ly=cx+(d['lab'][0]-110)*sc,cy+(d['lab'][1]-180)*sc;txt(im,(int(lx)+1,int(ly)-11),'SUGAR',VT(32),(30,60,96),'mm');[sugar(im,lx-22+i*22,ly+16,7) for i in range(3)]
    px=int(cx+(d['port'][0]-110)*sc);y0=int(cy+(d['port'][1]-180)*sc);cv2.line(im,(px,y0-4),(px,y0+20),(20,40,60),6);cv2.line(im,(px,y0-4),(px,y0+20),(170,214,230),4)
    a,b=y0+18,y0+92;cv2.rectangle(im,(px-20,a),(px+20,b),(16,30,50),-1);cv2.rectangle(im,(px-18,a+2),(px+18,b-2),(70,110,136),-1);sy=b-28;cv2.rectangle(im,(px-18,sy),(px+18,b-2),(130,200,232),-1);cv2.rectangle(im,(px-18,sy),(px+18,sy+2),(236,252,255),-1);cv2.line(im,(px-13,a+6),(px-13,b-8),(214,240,248),3);cv2.rectangle(im,(px-22,a-3),(px+22,a+3),(220,232,240),-1);cv2.rectangle(im,(px-22,b-3),(px+22,b+3),(220,232,240),-1)
    if rate>0:
        p=(t*2.6*rate)%1;y=a+6+(sy-a-6)*p*p;cv2.circle(im,(px,int(y)),4,(20,50,80),-1);cv2.circle(im,(px,int(y)),3,(236,250,255),-1)
        if p<.25:cv2.ellipse(im,(px,sy),(int(5+40*p),3),0,0,360,(255,255,255),1)
    cv2.line(im,(px,b+3),(px,H),(20,40,60),7);cv2.line(im,(px,b+3),(px,H),(150,206,230),4)
    if rate>0:
        for i in range(6):y=b+6+((t*120+i*44)%240);im[int(min(H-6,y)):int(min(H-1,y+6)),px-1:px+1]=(255,255,255)
    return im,(px,b)
def veinhand(t):
    im=HOSP.copy();n=noise(H,W,12,4,2.5);k=Y>-1;im=ramp(np.clip(.60+.10*n+.03*noise(H,W,2,5),0,.99),hx('28406a 3c5a88 567aa6 7a9cc2 a4c0da cadcec'),.9).astype(np.uint8);putd(im,OPN,150,262,1.)
    p=np.array(bez([(158,196),(156,250),(206,262),(310,180)],40)).round().astype(np.int32);c=np.array([(124,176),(190,182),(188,220),(122,216)],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[c],1);m=m>0;im[m]=(im[m]*.35+np.array([236,240,240])*.65).astype(np.uint8);cv2.polylines(im,[c],True,(90,96,110),1)
    cv2.line(im,(157,196),(157,232),(20,16,24),4);cv2.line(im,(157,196),(157,232),(236,240,244),2);cv2.polylines(im,[p+[6,8]],False,(60,80,110),7);cv2.polylines(im,[p],False,(16,20,34),9);cv2.polylines(im,[p],False,(150,206,230),6)
    cv2.rectangle(im,(147,182),(168,210),(16,16,26),-1);cv2.rectangle(im,(149,184),(166,208),(60,150,220),-1);cv2.rectangle(im,(151,184),(154,206),(170,220,250),-1)
    for i in range(7):q=p[int((1-((i/7+t*.9)%1))*39)];sugar(im,q[0],q[1],6)
    return im
# ------------------------------------------------ kidneys
_kb=bgd('0c0a1e 16122e 221c44 32295e 463a7c',7,(150,220,120));PT_=ORG['paths']
def along(P,u):q=P[int(cl(u)*(len(P)-1))];return float(q[0]),float(q[1])
def kidneys(t,weak,n=20):
    """tablets come down the big artery; good kidneys pass them to the bladder, weak ones send them back"""
    im=_kb.copy();b=BODY;a=b['im'].astype(float)@np.array([.3,.59,.11]);d=ORG['kid'];im2=d['im']
    if weak>0:k=ORG['kidm'];g=grey(im2,.75*weak);g=(g*(1-.22*weak)).astype(np.uint8);im2=im2.copy();im2[k]=g[k]
    k=dil(d['m'],5)&~d['m'];im[k]=(8,5,18);im[d['m']]=im2[d['m']]
    for i in range(n):
        s='LR'[i%2];u=(t*.40+i/n)%1;back=((i*7)%10)/10<.85*weak
        A,Vv,U=PT_['A'+s],PT_['V'+s],PT_['U'+s];r=7
        if u<.34:x,y=along(PT_['AO'],u/.34*(.62 if s=='L' else .64));w=0
        elif u<.46:x,y=along(A,(u-.34)/.12)
        elif u<.60:x,y=along(A,1);sg=1 if s=='L' else -1;q=(u-.46)/.14;x+=sg*22*math.sin(q*math.pi);y+=10*math.sin(q*6.28)
        elif back:
            if u<.74:x,y=along(Vv,1-(u-.60)/.14)
            else:x,y=along(PT_['VC'],.52+(u-.74)/.26*.5)
        else:x,y=along(U,(u-.60)/.40);r=5
        tabm(im,x,y,r,i*30)
    return im
_K,_Km,_Kk=KDC
def _kcut():
    im=_K.copy();s=_K.astype(int);sat=s.max(-1)-s.min(-1);k=dil(_Kk>0,3)|(sat>70);k2=k|((X<64)&(Y>245)&(Y<295)&(sat>50));l=(_K@np.array([.3,.59,.11]))/255.;im[~k2]=ramp(np.clip(l*1.3+.10+.05*noise(H,W,12,3),0,.99),hx('0c0a1e 16122e 221c44 32295e 463a7c 6a5aa4 9a8cd0'),.9)[~k2];return im
KCUT=_kcut();KCW=np.where((dil(_Kk>0,1))[...,None],(grey(KCUT,.62)*.86).astype(np.uint8),KCUT)
def kidcut(t,t0):
    im=KCW.copy();r=np.random.default_rng(5);q=t-t0
    for i in range(30):                                   # stuck in the filter, still in the blood
        a=r.uniform(-2.2,2.0);R=r.uniform(.72,.92);x,y=140+94*R*math.cos(a),252+168*R*math.sin(a);u=cl((q+.9-i*.05)/.8);x0,y0=-10,259;x=lp(x0,x,ss(u,0,1));y=lp(y0,y,ss(u,.3,1));tabm(im,x+1.6*math.sin(t*3+i),y+1.6*math.cos(t*2.6+i),7,i*30)
    for i in range(7):u=(t*.6+i/7)%1;tabm(im,lp(64,-14,u),274-3*math.sin(u*3),7,i*40)     # and back out by the vein
    u=(t*.45)%1;P=bez([(98,284),(60,296),(52,330),(52,540)],30);x,y=P[int(u*29)];tabm(im,x,y,5,0);return im
# ------------------------------------------------ brain, alarm, body
BRA=asset('brain_side')
def brain(t,k):
    im=bgd('0a0818 14102a 201a40 30285a 443a78',5,(150,210,110)).copy() if False else _bb.copy();a,m=BRA['im'],BRA['m'];al=a.copy();h,w=m.shape;n=_bn[:h,:w];d=n<k*1.25-.1;al[d]=(al[d]*np.array([.30,.30,.46])).astype(np.uint8)
    e=(np.abs(n-(k*1.25-.1))<.03);al[e&m]=(255,200,120)
    s=1.02+.006*math.sin(t*5);put(im,np.zeros_like(al)+np.array([10,6,18],np.uint8),dil(m,5),150,236,s);put(im,al,m,150,236,s);r=np.random.default_rng(3)
    for i in range(22):
        g=cl((1-k)*22-i+1)
        if g<=0:continue
        u=(t*.55+i/22)%1;P=bez([(168,540),(160,440),(170,380),(150+r.uniform(-90,70),r.uniform(150,290))],24);x,y=P[int(u*23)];sugar(im,x,y,7*g*(1-.4*u)+1)
    return im
_bb=bgd('0a0818 14102a 201a40 30285a 443a78',5,(150,210,110)).astype(np.uint8);_bn=noise(H,W,16,12);_bn=(_bn-_bn.min())/(_bn.max()-_bn.min())
_ar=ramp(np.clip(.40+.05*noise(H,W,14,3)+.03*noise(H,W,1.3,4)-.0005*(Y-220),0,.99),hx('1c0a14 38121e 5a1e28 7e3034 a24a44 c46c5c'),.9).astype(np.uint8)
def alarm(t,p,on):
    im=_ar.copy()
    if on>0:
        a=t*9;an=np.arctan2(Y-118,X-150);k=(np.cos(an-a)>.80)|(np.cos(an-a)<-.80);dith(im,k,(255,90,60),.8*on,.55)
    for r_,c in((26,(20,8,14)),(23,(214,40,40) if on<=0 or int(t*10)%2 else (255,170,120)),(12,(255,150,130) if on<=0 or int(t*10)%2 else (255,255,240))):cv2.circle(im,(150,118),r_,c,-1)
    if on>0:
        for j in range(3):cv2.circle(im,(150,118),int(30+((t*2.4+j/3)%1)*150),(255,170,130),2)
    d=PR['alarm'][int(round(p*5))];jx=on*3*math.sin(t*80);putd(im,d,150+jx,276,.90);txt(im,(int(143+jx),276-67),'ALARM',VT(48),(180,24,36),'mm')
    r=np.random.default_rng(6);hx_,hy_=136+jx,lp(272,344,p)
    for i in range(20):                                   # adrenaline beads hang on the handle and pull
        u=cl((t*1.4+i/20)%1) if p<.05 else 1;gx=hx_-46+(i%10)*11;gy=hy_-14-9*(i//10)-3*abs(math.sin(i));sx=-20 if i%2 else 320;x,y=lp(sx,gx,ss(u,0,.9)),lp(120+r.uniform(-60,200),gy,ss(u,0,.9));ball_(im,ADR,6 if i%3 else 5,x,y+(2*math.sin(t*30+i)))
    return im
PC=ORG['pc'];_lb=bgd('0a1024 121a36 1c284e 2a3a6a 3c5288',4,(150,240,120)).astype(np.uint8)
def bodyv(t,op,sug):
    """the man in his jumper; op 0..1 opens a window on the belly"""
    im=_lb.copy();putd(im,BODY,150,260,1.);f=HEADSM;r=np.random.default_rng(8)
    if op>0:
        cx,cy=PC;R=74*op;D=np.hypot(X-cx,Y-cy);k=D<R;im[k]=ramp(np.clip(.4+.08*noise(H,W,9,4),0,.99),hx('1a0612 300c1e 4a162a 66223a'),.8)[k];q=ORG['liv'];g=(grey(q['im'],.55)*np.array([.52,.52,.72])).astype(np.uint8);z=k&q['m'];im[z]=g[z];q=ORG['panc'];z=k&dil(q['m'],5)&~q['m'];im[z]=(255,244,190) if int(t*6)%2 else (20,8,10);z=k&q['m'];im[z]=q['im'][z];im[(D>=R)&(D<R+4)]=(16,10,20);im[(D>=R+1)&(D<R+3)]=(246,226,170)
    for i in range(26):
        x0,y0=r.uniform(70,230),r.uniform(200,470);g=cl(sug*26-i)
        if g>0:sugar(im,x0+3*math.sin(t*2+i),y0-14*(1-g),8*g)
    return im
HEADSM=None
def bigpan(t):
    im=_kb.copy();im=(im*np.array([1.1,.8,.8])).astype(np.uint8);d=ORG['big'];k=putd(im,d,150-4,250,1.0);r=np.random.default_rng(2);ys,xs=np.nonzero(ORG['bigp'])
    for i in range(46):
        j=r.integers(len(ys));x,y=xs[j]-64,ys[j]+60
        if ORG['bigp'][min(379,ys[j]+3),xs[j]] and 0<=x<W and (int(t*5)+i)%5:cv2.circle(im,(int(x),int(y)),3,(110,40,50),-1);cv2.circle(im,(int(x),int(y)),2,(255,226,204),-1)
    return im
# ------------------------------------------------ list, score
def druglist(t,scan,ring,kid):
    im=DARK.copy();x,y,w,h=36,112,228,312;im[y+8:y+h+8,x+7:x+w+7]=(im[y+8:y+h+8,x+7:x+w+7]*.5).astype(np.uint8);im[y-10:y+h+6,x-8:x+w+8]=(70,36,20);im[y-8:y+h+4,x-6:x+w+6]=(150,88,46);im[y:y+h,x:x+w]=ramp(np.clip(.82+.03*noise(H,W,6,9),0,.99),hx('c8bca0 e2d8c0 f2ecdc fcf8f0 ffffff'),.6)[y:y+h,x:x+w]
    cv2.rectangle(im,(118,y-18),(182,y+8),(30,34,46),-1);cv2.rectangle(im,(120,y-16),(180,y+6),(170,184,198),-1);cv2.rectangle(im,(120,y-16),(180,y-12),(240,246,250),-1)
    txt(im,(150,y+28),'HIS DRUG LIST',VT(32),(40,30,50),'mm');im[y+44:y+46,x+12:x+w-12]=(180,60,60)
    for i in range(5):
        yy=y+70+i*48;on=scan>i;new=i==3
        if on and scan<5.2 and int(scan)==i:im[yy-20:yy+22,x+4:x+w-4]=(im[yy-20:yy+22,x+4:x+w-4]*np.array([1.,.94,.62])).astype(np.uint8)
        im[yy+23,x+10:x+w-10]=(200,190,170)
        if new:tabm(im,x+26,yy,13,20);txt(im,(x+48,yy),'MONDAY: NEW',VT(32),(150,20,70),'lm')
        else:
            c=((90,140,200),(230,170,60),(90,170,120),(0,0,0),(170,120,190))[i];cv2.circle(im,(x+26,yy),12,(50,40,60),-1);cv2.circle(im,(x+26,yy),10,c,-1);cv2.circle(im,(x+23,yy-3),3,tuple(min(255,v+70) for v in c),-1)
            for j,(a,b) in enumerate(((50,120-10*i%30),(130,190-14*(i%3)))):cv2.line(im,(x+a,yy-3+j*0),(x+b,yy-3),(120,112,128),4)
            cv2.line(im,(x+50,yy+8),(x+104+9*i,yy+8),(176,168,180),3)
    if ring>0:
        yy=y+70+144;P=[(x+w/2+(w/2+2)*math.cos(a),yy+25*math.sin(a)+2*math.sin(2*a)) for a in np.linspace(-2.7,-2.7+6.7*ring,46)];cv2.polylines(im,[np.array(P).astype(np.int32)],False,(222,30,46),4)
    return im
def bar(v,t,lv,y=22):
    """BLOOD SUGAR, the score of the film"""
    x,w,h=39,192,50;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,36);low=lv<.36;c=(240,70,76) if low else (250,190,70) if lv<.46 else (80,220,150);c2=(255,190,180) if low else (255,240,190) if lv<.46 else (206,255,226);v[y:y+2,x:x+w]=c;txt(v,(x+w//2,y+16),'BLOOD SUGAR',VT(32),c2 if not(low and int(t*5)%2) else (255,110,110),'mm');n=18;k=int(round(cl(lv)*n))
    for i in range(n):
        a=x+7+i*10;on=i<k;v[y+31:y+44,a:a+8]=c if on else (34,50,64)
        if on:v[y+31:y+33,a:a+8]=c2
    return v
