import sys;sys.path[:0]=['/home/claude/px/vid/latebill','/home/claude/px']
from kit import *
import kit
D_='/home/claude/px/vid/latebill/';A_=D_+'a/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
HK,FC,CL,RM,GH_,TH_,KC,FI,PR=[pk(n) for n in('hook','face','clinic','room','ghost','thr','kcut','filt','prop')]
KID=pickle.load(open('/home/claude/px/vid/kidneytap/a/b_kidney.pkl','rb'))['kid']
X,Y=X_,Y_;TL=np.tile(B8+.5,(80,60));INK=(20,8,20);dclip=lambda a:np.clip(a,0,255).astype(np.uint8)
def rp(v,p,d=.85):
    h,w=v.shape;n=len(p);return p[np.clip(np.floor(np.clip(v,0,.999)*n+(TL[:h,:w]-.5)*d),0,n-1).astype(int)].astype(np.uint8)
def vw(im,cx,cy,z):
    h,w=im.shape[:2];xs=np.clip((cx+(np.arange(VW)+.5-VW/2)/z).astype(int),0,w-1);ys=np.clip((cy+(np.arange(VH)+.5-VH/2)/z).astype(int),0,h-1);return im[ys][:,xs].copy(),lambda x,y:(int((x-cx)*z+VW/2),int((y-cy)*z+VH/2))
def paste(im,q,dx=0,dy=0,al=1.,tint=None):
    x,y=q['o'][0]+int(dx),q['o'][1]+int(dy);h,w=q['m'].shape;y0,y1,x0,x1=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w)
    if y1>y0 and x1>x0:
        m=q['m'][y0-y:y1-y,x0-x:x1-x]
        if al<1:m=m&(TL[y0:y1,x0:x1]<al)
        a=q['im'][y0-y:y1-y,x0-x:x1-x][m];im[y0:y1,x0:x1][m]=a if tint is None else dclip(a*np.array(tint))
    return im
def st(im,q,x,y,sx=1.,sy=None,al=1.,rot=0.,tint=None,line=None):
    """sprite centred at x,y"""
    sy=sx if sy is None else sy;a,m=q['im'],q['m']
    if rot:
        h,w=m.shape;n=int(math.hypot(h,w))+2;M=cv2.getRotationMatrix2D((w/2,h/2),rot,1.);M[0,2]+=n/2-w/2;M[1,2]+=n/2-h/2;a=cv2.warpAffine(a,M,(n,n),flags=0);m=cv2.warpAffine(m.astype(np.uint8),M,(n,n),flags=0)>0
    if sx!=1 or sy!=1:
        h,w=m.shape;s=(max(1,int(w*sx)),max(1,int(h*sy)));a=cv2.resize(a,s,interpolation=0);m=cv2.resize(m.astype(np.uint8),s,interpolation=0)>0
    if line is not None:a=np.pad(a,((2,2),(2,2),(0,0)));m=np.pad(m,2);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;a=a.copy();a[o&~m]=line;m=o
    h,w=m.shape;return paste(im,dict(im=a,m=m,o=(int(round(x-w/2)),int(round(y-h/2)))),al=al,tint=tint)
near=lambda D,s:D[min(D,key=lambda q:abs(q-s))]
def rbc(im,x,y,j,s=26,**k):L=near(PR['rbc'],s);st(im,L[int(j)%len(L)],x,y,**k)
def dys(im,x,y,j,s=26,**k):L=near(PR['dys'],s);st(im,L[int(j)%len(L)],x,y,**k)
def germ(im,x,y,s=14,**k):st(im,near(PR['st'],s)[0],x,y,**k)
def ab(im,x,y,j,s=24,**k):L=near(PR['ab'],s);st(im,L[int(j)%len(L)],x,y,**k)
def c3(im,x,y,j=0,s=12,**k):L=near(PR['c3'],s);st(im,L[int(j)%len(L)],x,y,**k)
def halo(im,x,y,r,col,a=.5):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)),max(0,int(y-r)),min(im.shape[0],int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)*a;w=im[y0:y1,x0:x1];k=TL[y0:y1,x0:x1]<d;w[k]=dclip(w[k]*.35+np.array(col)*.65)
def ln(im,p,q,c,w=1):cv2.line(im,(int(round(p[0])),int(round(p[1]))),(int(round(q[0])),int(round(q[1]))),c,w)
def arrow(v,x,y,a,s=1.,col=(255,226,96)):
    c,n=np.array([math.cos(a),math.sin(a)]),np.array([-math.sin(a),math.cos(a)]);P=[c*13*s,c*2*s+n*9*s,c*2*s+n*4*s,-c*12*s+n*4*s,-c*12*s-n*4*s,c*2*s-n*4*s,c*2*s-n*9*s];P=np.round(np.array(P)+[x,y]).astype(np.int32);cv2.polylines(v,[P],True,(20,10,20),4);cv2.fillPoly(v,[P],col)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    k=ss(q,0,.16)*(1+.25*math.exp(-q*9));P=[(x+int(a*s*k),y+int(b*s*k)) for a,b in((-13,0),(-4,10),(15,-13))]
    for w,c in((10,(10,30,24)),(6,(40,200,120)),(2,(190,255,214))):cv2.polylines(v,[np.array(P,np.int32)],False,c,w)
# ---------------------------------------------- the sample cup and a glass of cola
PALE=hx('8a6410 b48a1c d4ae34 ecca54 f8e080 fdf0b0 fffbe0');COLA=hx('0e0503 1e0a05 32120a 4e1e0c 742f12 a34d1e d88442')
CN=noise(260,220,9,11);CN2=noise(260,220,3,12)
def cup(im,cx,by,s,mix,t,level=.74,kind='cup',al=1.):
    h=int(s*(1.12 if kind=='cup' else 1.45));x0,x1,y0,y1=int(cx-s*.62),int(cx+s*.62),int(by-h-s*.2),int(by+s*.18);X0,X1,Y0,Y1=max(0,x0),min(im.shape[1],x1),max(0,y0),min(im.shape[0],y1)
    if X1<=X0 or Y1<=Y0:return
    yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(float);w=im[Y0:Y1,X0:X1];d=TL[Y0:Y1,X0:X1]-.5;vv=np.clip((by-yy)/h,0,1);a,b=(.40,.50) if kind=='cup' else (.33,.44);hw=lambda q:s*(a+(b-a)*q)
    H_=hw(vv);u=(xx-cx)/H_;c=np.sqrt(np.clip(1-u*u,0,1));bot=by+s*.085*c;top=by-h;body=(np.abs(u)<1)&(yy<bot)&(yy>top);rb,rt=s*.085,s*.105
    er=np.hypot((xx-cx)/hw(1),(yy-top)/rt);sil=body|(er<1);o=np.hypot((xx-cx)/(hw(1)+2.2),(yy-top)/(rt+2.2))<1;o|=(np.abs(xx-cx)<H_+2.2)&(yy>top)&(yy<bot+2.2)&(yy<by+s*.085*np.sqrt(np.clip(1-((xx-cx)/(H_+2))**2,0,1))+2.5)
    w[o]=(24,30,62)
    w[sil]=dclip(w[sil]*.25+rp_(.62-.25*u+.10*c,hx('5c84b0 86acd0 b0cfe6 d4e8f4 f0f9fd ffffff'),d)[sil]*.75)
    ys=by-h*level+.6*math.sin(t*7);rs=s*.095;es=np.hypot((xx-cx)/(hw(level)-3),(yy-ys)/rs);liq=(np.abs(xx-cx)<H_-3.5)&(yy<bot-3)&(yy>ys)|(es<1)
    n=CN[(yy-Y0).astype(int)%260,(xx-X0).astype(int)%220];n2=CN2[(yy-Y0).astype(int)%260,(xx-X0).astype(int)%220];q=np.clip((yy-ys)/(h*level),0,1)
    val=.44-.30*u*.8+.18*c+.10*n2*.6-.12*q+.28*np.exp(-((u+.55)/.13)**2)
    val2=.30-.22*u+.10*c+.05*n2-.10*q+.42*np.exp(-((u+.58)/.12)**2)+.22*np.exp(-((u-.72)/.10)**2)+.16*np.exp(-((q-.9)/.12)**2)
    br=(.5+d*.22+.20*n+.35*(q-.5)*(1 if mix<1 else 1))<mix*1.75-.38;pa=rp_(val,PALE,d);co=rp_(val2,COLA,d);w[liq]=np.where(br[...,None],co,pa)[liq]
    sf=es<1;v3=.62-.28*(xx-cx)/s-.3*(yy-ys)/rs*.4;w[sf]=np.where(br[...,None],rp_(v3*.92,COLA,d),rp_(v3+.18,PALE,d))[sf];e=(es<1)&(es>.90);w[e]=np.where(br[...,None],np.array([222,140,72]),np.array([255,250,214]))[e]
    if kind!='cup':
        for j in range(3):
            ix,iy=cx+(-.18,.12,-.02)[j]*s,ys+(2,-1,14)[j]+1.2*math.sin(t*2+j);k=(np.abs((xx-ix)*.94+(yy-iy)*(.34,-.3,.2)[j])<s*.10)&(np.abs((yy-iy)*.94-(xx-ix)*(.34,-.3,.2)[j])<s*.09);w[k]=dclip(w[k]*.35+np.array([190,220,236])*.65);e=k&((np.abs((yy-iy)*.94-(xx-ix)*(.34,-.3,.2)[j])>s*.07));w[e]=(238,250,255)
        for j in range(16):
            p=(t*.5+j*.137)%1;bx,b_y=cx+math.sin(j*4.1)*s*.30,by-h*level*p
            if Y0+1<b_y<Y1-1 and X0<bx<X1:w[int(b_y)-Y0,int(bx)-X0]=(255,206,150)
    else:
        for i in range(1,8):
            q_=i/9;yl=by-h*q_;k=(np.abs(yy-(yl+s*.085*c*.9))<.8)&(u>(.46 if i%2 else .30))&(u<.74)&body;w[k]=(244,250,255)
    gl=body&(np.abs(u+.80)<.05)&(d<.3);w[gl]=(255,255,255);gl=body&(np.abs(u-.86)<.03)&(d<.0);w[gl]=(230,244,255)
    ri=(er<1.0)&(er>.90);w[ri]=(250,253,255);ri=(er<.90)&(er>.85)&(yy<top);w[ri]=(110,140,180)
def rp_(v,p,d,k=.85):n=len(p);return p[np.clip(np.floor(np.clip(v,0,.999)*n+d*k),0,n-1).astype(int)].astype(np.uint8)
def shadow(im,cx,cy,rx,ry,a=.6):
    y0,y1,x0,x1=max(0,int(cy-ry)),min(im.shape[0],int(cy+ry)),max(0,int(cx-rx)),min(im.shape[1],int(cx+rx))
    if y1<=y0 or x1<=x0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];k=TL[y0:y1,x0:x1]<np.clip(1.4-1.4*np.hypot((xx-cx)/rx,(yy-cy)/ry),0,1)*a;w=im[y0:y1,x0:x1];w[k]=dclip(w[k]*.55)
def _room():
    b=RM['bg'].astype(float);a=cv2.GaussianBlur(b,(0,0),2.2);a=np.floor(a/14+TL[:H,:W,None]*.9)*14;return dclip(a*np.array([.92,.95,1.0]))
ROOM=_room()
def _counter(y0=306,bk=ROOM):
    im=bk.copy();n=noise(H,W,2,5,14);n2=noise(H,W,1,6,8);v=.66-.12*(X/W)+.05*n+.03*n2-.10*((Y-y0)/90)
    k=(Y>=y0)&(Y<y0+92);im[k]=rp(v,hx('5a3420 7e4e2e a26c42 c28c5a d8ab78 e8c89c f4e0c0 fcf2e0'))[k];k=(Y>=y0+92);im[k]=rp(.50-.10*X/W-.12*(Y-y0-92)/120+.02*n,hx('2a0a18 4c1024 761a30 9e263c c23c48 de5e5a f08a7a'))[k];im[y0:y0+2]=(255,246,226);im[y0-2:y0]=(70,40,40);im[y0+91:y0+95]=(255,240,214);im[y0+95:y0+98]=(60,16,26);return im
CTR=_counter()
def counter_over(im,y0=306):im[y0-2:]=CTR[y0-2:]
def hookroom(t,face,dy=-34,mix=1.,cups=(150,362,112),cola=0.,shade=1.):
    im=ROOM.copy();paste(im,HK[face],1.2*math.sin(t*1.3),dy+1.4*math.sin(t*2.1));counter_over(im);cx,by,s=cups
    shadow(im,cx+16,by+4,s*.72,s*.16,.75)
    if cola>0:
        gx=lp(360,228,cola);shadow(im,gx+12,by-4,50,13,.7);cup(im,gx,by-8,88,1.,t,.80,'glass')
    cup(im,cx,by,s,mix,t)
    return im
# ---------------------------------------------- fourteen days on a strip
def calendar(v,k,y=66,x=15,al=1,pop=0.):
    """k 0..14 days gone since the throat"""
    w,h=240,104;v[y+5:y+h+5,x+5:x+w+5]=(v[y+5:y+h+5,x+5:x+w+5]*.4).astype(np.uint8);v[y-2:y+h+2,x-2:x+w+2]=(24,20,44);v[y:y+h,x:x+w]=(250,244,226);v[y:y+24,x:x+w]=(206,34,46);v[y:y+2,x:x+w]=(246,110,104);txt(v,(x+w//2,y+13),'2 WEEKS',VT(32),(255,250,236),'mm')
    for i in range(6):cx=x+22+i*39;v[y-7:y+5,cx-2:cx+2]=(60,60,84);v[y-6:y+4,cx-1:cx+1]=(214,222,236)
    for i in range(14):
        cx,cy=x+9+(i%7)*32,y+30+(i//7)*36;on=i<k;c=(255,216,110) if on else (232,222,204);v[cy:cy+31,cx:cx+29]=(150,130,130);v[cy+1:cy+30,cx+1:cx+28]=c
        if on and i<k-1 and 0<i<13:
            for a,b in(((7,8),(21,22)),((21,8),(7,22))):cv2.line(v,(cx+a[0],cy+a[1]),(cx+b[0],cy+b[1]),(190,60,40),2)
        if i==0:
            for j in range(3):germ(v,cx+7+j*7,cy+17-(j%2)*4,9)
        if i==13:cv2.rectangle(v,(cx+8,cy+8),(cx+20,cy+23),(60,30,30),-1);cv2.rectangle(v,(cx+9,cy+12),(cx+19,cy+22),(92,40,16),-1);v[cy+8:cy+12,cx+9:cx+20]=(240,248,255)
    i=int(min(13,max(0,k-1)));cx,cy=x+9+(i%7)*32,y+30+(i//7)*36
    if k>0:cv2.rectangle(v,(cx-1,cy-1),(cx+29,cy+31),(226,40,50),2)
# ---------------------------------------------- score
def hud(v,t,c,p,x=10,y=24):
    """gold C3 beads on the left, pressure needle on the right"""
    w,h=250,40;v[y+4:y+h+4,x+4:x+w+4]=(v[y+4:y+h+4,x+4:x+w+4]*.35).astype(np.uint8);v[y-2:y+h+2,x-2:x+w+2]=(14,8,20);v[y:y+h,x:x+w]=(38,16,42);v[y:y+2,x:x+w]=(150,90,140);v[y+4:y+h-4,x+145:x+147]=(96,54,92)
    txt(v,(x+7,y+21),'C3',VT(32),(255,232,140),'lm');n=c*7
    for i in range(7):
        cx=x+44+i*14;cv2.circle(v,(cx,y+20),6,(18,8,22),-1);cv2.circle(v,(cx,y+20),5,(66,40,62),-1)
        if n>i+.05:st(v,PR['c3'][12][(i+int(t*3))%4],cx,y+20,1. if n>=i+1 else max(.4,n-i))
    if c<.32 and int(t*6)%2:cv2.rectangle(v,(x-1,y-1),(x+143,y+h),(255,190,60),2)
    cx,cy=x+172,y+33;cv2.ellipse(v,(cx,cy),(24,24),0,180,360,(12,8,18),-1)
    for a0,a1,cc in((180,246,(60,200,140)),(246,300,(246,186,60)),(300,360,(236,60,66))):cv2.ellipse(v,(cx,cy),(20,20),0,a0,a1,cc,4)
    a=math.radians(188+164*cl(p)+1.5*math.sin(t*9));cv2.line(v,(cx,cy),(int(cx+18*math.cos(a)),int(cy+18*math.sin(a))),(250,250,255),2);cv2.circle(v,(cx,cy),3,(250,250,255),-1);txt(v,(x+w-5,y+10),'BLOOD',SK,(226,200,226),'rt');txt(v,(x+w-5,y+23),'PRESSURE',SK,(226,200,226),'rt')
# ---------------------------------------------- the filter
FW,FH=360,600;fY,fX=np.mgrid[0:FH,0:FW].astype(float)
def _tis():a,_,_=cells(FH,FW,30,24,hx('22061a 340c26 4a1534 602044 762e54'),(12,3,12),seed=8,nuc=(6,4,[(40,12,50),(92,36,96),(160,84,150)],.8));return dclip(a*np.clip(1.10-.0013*np.hypot(fX-170,fY-300),.45,1.1)[...,None])
FBG=_tis();wp=lambda q:np.stack([180+100*np.asarray(q)[...,0],300-100*np.asarray(q)[...,1]],-1)
AF,EF,TU=wp(FI['aff']),wp(FI['eff']),wp(FI['tub']);CUP=wp(FI['cup']);CRP=FI['CR']*100
def along(P,u):
    u=cl(u)*(len(P)-1);i=min(len(P)-2,int(u));return P[i]*(1-(u-i))+P[i+1]*(u-i)
def nrm(P,u,d=.02):a=along(P,min(1,u+d))-along(P,max(0,u-d));a=a/(np.linalg.norm(a)+1e-6);return np.array([-a[1],a[0]])
def _maps():
    d,tt=polyd(fX,fY,TU[::4]);c=np.hypot(fX-CUP[0],fY-CUP[1]);ch=(d<25.5)&(c>CRP-6);cu=(c<CRP-1);p=np.where(ch,.36+.64*tt,.36*np.clip((fY-CUP[1]+CRP)/(2*CRP),0,1));return cu|ch,p+.02*noise(FH,FW,5,4),ch
FM,FP,FCH=_maps();FB=[];FL=[]
STG=hx('2a0c44 48187a 7030b0 a050dc cc88f2 ecc6fc')
for s in FI['fr']:
    im=FBG.copy();m=s['m'];q=np.roll(np.roll(m,8,0),6,1)&~m;im[q]=(im[q]*.42).astype(np.uint8);im[m]=s['im'][m];FB.append(im);L=im.copy();L[m]=s['iml'][m];g=(s['iml']@np.array([.4,.5,.1]))/255;V=rp(np.clip(g*1.1,0,.99),STG);FL.append((L,s['ml'],V))
AMBF=hx('5a3a08 8a600e b88a1c deb438 f4d566 fdeea0');BRNF=hx('120604 26100a 421c0c 662e12 924a1c c07232')
def filt(t,sw=0.,gold=0.,lum=1.,run=1.,br=0.,leak=0.,flow=1.,ph=None):
    """sw swelling 0..1; lum how many lumps show; gold 0 bare germ crumbs .. 1 coated; run urine flow; br brown front 0..1"""
    i=int(round(cl(sw)*4));f=FI['fr'][i];im=FB[i].copy();L,ml,V=FL[i]
    if lum>0:k=ml&(TL[:FH,:FW]<lum);g=TL[:FH,:FW][::-1]<gold;im[k]=np.where(g[...,None],L,V)[k];e=(f['iml'].sum(-1)<60)&~k&(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&f['m'];im[e]=INK
    # fluid in the cup and the tube
    fl=FM&(f['pid']==1);g=(im@np.array([.2,.6,.2]))/255.;w=.05*np.sin(fY*.12-t*7*run+fX*.05);a=rp(.30+.80*g+w*FCH,AMBF);b=rp(.12+.80*g+w*FCH,BRNF);k=fl&(TL[:FH,:FW]<np.where(FCH,.88,.78));im[k]=np.where((FP<br)[...,None],b,a)[k]
    ph=t*.30 if ph is None else ph;r=np.random.default_rng(7)
    for j in range(int(26*flow)):
        a=r.uniform(-1,1);u=(j/26+ph)%1;p=along(AF,u*.90)+nrm(AF,u*.9)*a*15;rbc(im,p[0],p[1],j+int(t*5+j)%3,18)
    for j in range(int(16*flow)):u=(j/16+ph*.8)%1;p=along(EF,.12+.88*u)+nrm(EF,.12+.88*u)*7*math.sin(j*2.4);rbc(im,p[0],p[1],j,18,sx=.8)
    # droplets on their way out
    for j in range(22):
        if j>=22*run:break
        a=r.uniform(.2,2.94);u=(j/22+t*.42*(.4+.6*run))%1;s_=CUP+np.array([math.cos(a)*64,math.sin(a)*62])
        if u<.26:q=u/.26;p=s_*(1-q)**2+2*q*(1-q)*(CUP+np.array([math.cos(a)*50,92]))+q*q*TU[0]
        else:p=along(TU,(u-.26)/.74)+nrm(TU,(u-.26)/.74)*r.uniform(-14,14)
        dk=br>.36+.64*(u-.26)/.74 if u>.26 else br>.25;c0,c1=((58,24,10),(196,112,52)) if dk else ((150,110,20),(255,246,190));cv2.circle(im,(int(p[0]),int(p[1])),4,c0,-1);cv2.circle(im,(int(p[0]),int(p[1])),3,c1,-1);im[int(p[1])-1,int(p[0])-1]=(255,255,240)
    if leak>0:
        for j in range(int(18*leak)):
            a=(j*2.4)%2.9+.12;u=(j/18+t*.33)%1;s_=CUP+np.array([math.cos(a)*(70+12*sw),math.sin(a)*(70+12*sw)])
            if u<.35:q=u/.35;p=s_*(1-q)**2+2*q*(1-q)*(CUP+np.array([math.cos(a)*70,98]))+q*q*TU[0]
            else:p=along(TU,(u-.35)/.65)+nrm(TU,(u-.35)/.65)*10*math.sin(j*1.9)
            dys(im,p[0],p[1],j+int(t*4),18)
    return im
# ---------------------------------------------- the wall of the filter, close
HXP=np.array([46.,112.,178.,246.]);GXP=np.array([79.,146.,212.]);N1=noise(H,W,3,21);N2=noise(H,W,7,22);N3=noise(H,W,1.2,23,3.);NX=noise(1,W,5,24)[0]
YC=228+9*np.sin(X/47+.6)+4*np.sin(X/21)
LUMP=hx('16020a 2a0410 440818 621020 80182a 9c2836');ENDP=hx('3a0a14 6a1822 983234 c25248 e07c62 f6aa86 fdd6b4');GBMP=hx('5a3a5c 86608a b08cb0 d0b0cc e8d2e2 f8ecf2 ffffff');PODP=hx('04201e 083a36 0e5a54 1a7e74 30a294 5ec6b2 a0e6d2 e2fbf0');HUMP=hx('4a2c04 7c500a b07c14 dcac2a f4d255 fdeE9c fffbdc'.lower())
_WC={}
def wallbase(h,lk,br):
    k_=(int(round(h*10)),int(round(lk*5)),int(round(br*8)))
    if k_ in _WC:return _WC[k_]
    h,lk,br=k_[0]/10,k_[1]/5,k_[2]/8;th=6.5+5*h;d=Y-YC;im=rp(.40+.10*N2-.14*(np.abs(Y-120)/120)+.05*N1,LUMP)
    urn=np.where((((.5+.18*N2+.15*(Y-300)/200)<br*1.5-.25))[...,None],rp(.40+.10*N2+.0012*(Y-260)+.05*N1,BRNF),rp(.60+.08*N2-.0012*(Y-260)+.04*N1,AMBF));k=d>0;im[k]=urn[k]
    gw=np.zeros((H,W));dx=np.min(np.abs(X[...,None]-GXP),-1);gap=dx<15.5*lk+2.2*NX[None]*(lk>0)*1. if lk>0 else np.zeros((H,W),bool)
    rx,ry=3+19*h,3+20*h;push=np.zeros((H,W))
    for hxp in HXP:push=np.maximum(push,1.9*ry*np.exp(-np.abs((X-hxp)/(rx+9))**2.6)*(h>.02))
    # podocyte: arm, feet, bodies
    arm=th+33+push;da=np.abs(d-arm);
    for cx,cy,r in((86,418,40),(222,436,46)):
        q=np.hypot((X-cx)/(r*1.25),(Y-cy)/r)+.05*N2;leg=np.abs(X-cx-14*np.sin((Y-cy)/30))<(9+4*np.abs(Y-cy)/90);m=((q<1)|(leg&(Y<cy)&(d>arm)));o=((q<1.06)|((np.abs(X-cx-14*np.sin((Y-cy)/30))<(11+4*np.abs(Y-cy)/90))&(Y<cy)&(d>arm)));im[o]=(3,20,24);im[m]=rp(np.clip(.56-.20*(X-cx)/r-.17*np.clip((Y-cy)/r,-.9,1)+.06*N1,.1,.80),PODP)[m];q=np.hypot((X-cx-4)/(r*.55),(Y-cy-2)/(r*.42));m=q<1;im[m]=rp(.55-.3*(X-cx)/r-.3*(Y-cy)/r+.08*N1,hx('160a34 2c1a5c 4a3488 7258b4 a48cd8'))[m];im[(q>=1)&(q<1.10)]=(10,6,30)
    fu=(np.mod(X,22)-11)/8.3;ft=(np.abs(fu)<1)&(d>th+push*.96+1+4*np.abs(fu)**3)&(d<arm)&~gap;fo=(np.abs(fu)<1.22)&(d>th+push*.96-1)&(d<arm)&~gap;im[fo]=(3,22,26);im[ft]=rp(.60-.34*fu+.05*N1,PODP)[ft]
    m=(da<9.5)&~gap;im[m]=(3,22,26);m=(da<7.6)&~gap;im[m]=rp(.58-.052*(d-arm)+.06*N1,PODP)[m]
    # membrane
    m=(np.abs(d)<th+1.6)&~gap;im[m]=(44,20,50);m=(np.abs(d)<th)&~gap;im[m]=rp(.62-.028*d+.10*N3+.05*N1-.18*lk*(dx<24),GBMP)[m]
    # humps on the outer side
    if h>.02:
        for hxp in HXP:
            i=int(hxp);cy=YC[0,i]+th+ry*.72;q=np.hypot((X-hxp)/rx,(Y-cy)/ry)*(1+.05*N1*h);o=q<1+1.8/rx;im[o&(d>th*.4)]=(50,24,4);m=(q<1)&(d>th*.4);im[m]=rp(.60-.24*(X-hxp)/rx-.26*(Y-cy)/ry+.09*N1,HUMP)[m];s=m&(N1>1.15)&(q<.86);im[s]=(150,62,206);s=m&(np.hypot((X-hxp+rx*.35)/rx,(Y-cy+ry*.35)/ry)<.16);im[s]=(255,255,240)
    # lining of the vessel, with its small windows
    te=9+7*h;y0=-(th+3+te/2);fe=np.mod(X+7,26)<4.6;dd=np.abs(d-y0-1.5*np.sin(X/4.1)*h);m=(dd<te/2+1.8)&~fe&~gap;im[m]=(36,4,12);m=(dd<te/2)&(np.abs(np.mod(X+7,26)-2.3)>3.6)&~gap;im[m]=rp(.60-.060*(d-y0)+.07*N1+.05*N3,ENDP)[m]
    for cx in(34,164,290):q=np.hypot((X-cx)/17,(d-y0+3+2*h)/(6.2+2*h));im[(q<1.14)&~gap]=(60,10,26);m=(q<1)&~gap;im[m]=rp(.55-.3*(X-cx)/17-.3*(d-y0+3)/7,hx('2a0c44 4a2070 7440a0 a470c8 d4a8ea'))[m]
    if lk>0:e=(dx>15.5*lk+2.2*NX[None]-.2)&(dx<15.5*lk+2.2*NX[None]+2)&(d>-th)&(d<th+8);im[e]=(200,70,60)
    _WC[k_]=im
    if len(_WC)>60:_WC.pop(next(iter(_WC)))
    return im
def wall(t,h=0.,lk=0.,br=0.,seek=0.,land=0.,thru=0.,beads=1.,crumbs=0.,flow=1.):
    """seek: antibodies drifting; land 0..1: how many sit on the lumps; beads: free C3 in the blood"""
    im=wallbase(h,lk,br).copy();r=np.random.default_rng(3);th=6.5+5*h;rx,ry=3+19*h,3+20*h
    for j in range(15):
        x=(r.uniform(0,380)+t*(58+r.uniform(-14,22))*flow)%380-40;y=52+r.uniform(0,120)+3*math.sin(t*2+j);s=38 if j%3 else 26;rbc(im,x,y,j+int(t*2.4+j*.7),s)
    for j in range(int(26*beads)):
        x=(r.uniform(0,340)+t*(44+r.uniform(-14,22)))%340-20;y=44+r.uniform(0,146)+4*math.sin(t*3+j*1.7);c3(im,x,y,j+int(t*4),12)
    if crumbs>0:
        for j in range(12):
            hxp=HXP[j%4];tx,ty=hxp+(-12,0,12)[j//4],YC[0,int(hxp)]+th+5+(j//4==1)*4;q=ss(crumbs,j*.05,.45+j*.05);sx,sy=hxp-90+j*7,70+j*4;x,y=lp(sx,tx,q),lp(sy,ty,q*q);germ(im,x,y,(14,9,14)[j//4],sx=1.)
    n=12
    for j in range(n):
        hxp=HXP[j%4];side=(-1,1,0)[j//4];tx,ty=hxp+side*rx*.75,YC[0,int(hxp)]+th+ry*(.30 if side else -.1);q=ss(land,j*.07,j*.07+.32);x0=(r.uniform(0,330)+t*40)%330-15;y0=90+r.uniform(0,90)+5*math.sin(t*2.6+j)
        if seek<=0 and land<=0:break
        x,y=lp(x0,tx,q),lp(y0,ty,q);ab(im,x,y,(int(t*3+j)%8) if q<.6 else 4+(-side),24 if q<.99 else 24,al=1. if seek>=1 else cl(seek*n-j))
        if .75<q<1 or (q>=1 and (t*1.7+j*.31)%1<.3):halo(im,tx,ty+8,20,(255,226,110),.8)
    nb=int(28*land)
    for j in range(nb):                       # beads that came down and stayed on the lumps
        hxp=HXP[j%4];a=(j*2.399);q=.35+.6*((j*7)%10)/10;x=hxp+math.cos(a)*rx*q;y=YC[0,int(hxp)]+th+ry*.72+math.sin(a)*ry*q;c3(im,x,y+.6*math.sin(t*5+j),j,12)
    if thru>0:
        for g,gx in enumerate(GXP):
            gy=YC[0,int(gx)]
            for j in range(2):
                u=(t*.62+g*.29+j*.5)%1
                if u*1.0>thru*1.6 and thru<1:continue
                if u<.34:q=u/.34;x=lp(gx-52,gx,q*q);y=lp(gy-86,gy-42,q);rbc(im,x,y,g+j+int(t*3),38)
                elif u<.62:q=(u-.34)/.28;sq=math.sin(math.pi*q);rbc(im,gx+math.sin(t*9)*1,lp(gy-42,gy+46,q),0,38,sx=1-.42*sq,sy=1+.45*sq)
                else:q=(u-.62)/.38;dys(im,gx+10*math.sin(q*4+g),lp(gy+46,gy+215,q),g*2+j+int(t*3),38)
    return im
# ---------------------------------------------- strep in the throat, and the fight
def chain(im,x,y,n,s,t,ph=0.,a0=0.,al=1.,hat=False,curl=.32):
    sp=near({q:q for q in PR['st']},s)*.78;px,py,a=x-math.cos(a0)*sp*n/2,y-math.sin(a0)*sp*n/2,a0;P=[]
    for j in range(n):P.append((px,py));a=a0+curl*math.sin(j*.9+t*2.4+ph);px+=sp*math.cos(a);py+=sp*math.sin(a)
    for q in P:germ(im,q[0],q[1],s,al=al)
    for j,q in enumerate(P):
        if hat and j%2==0:
            c=[(240,190,50),(60,190,220),(236,90,110)][j//2%3];h=np.array([(q[0]-5,q[1]-sp*.45),(q[0]+5,q[1]-sp*.45),(q[0],q[1]-sp*.45-15)],np.int32);cv2.fillPoly(im,[h],c);cv2.polylines(im,[h],True,(30,10,30),1);cv2.circle(im,(int(q[0]),int(q[1]-sp*.45-15)),2,(255,255,240),-1)
    return P
def throat(t,red=1.):return TH_[('r' if red else 'c')+str((0,1,0,2)[int(t*2.4)%4])].copy()
def _tb():a,_,_=cells(H,W,44,34,hx('3e0a1a 621628 8a2a3a ae444c cc6660 e48e7e'),(34,4,16),seed=5,nuc=(9,6,[(60,14,46),(110,40,92),(176,96,150)],.85));return dclip(a*np.clip(1.05-.0016*np.hypot(X-140,Y-230),.5,1.05)[...,None])
TIS=_tb()
def wcell(im,x,y,j,s=1.,t=0.):
    q=PR['wb'][90][j%4];w=1+.06*math.sin(t*5+j);shadow(im,x+7,y+10,42*s,38*s,.7);st(im,q,x,y,s*1.15*w,s*1.15/w)
    for k,(dx,dy) in enumerate(((-13,-5),(3,-11),(13,5))):
        a,b=int(x+dx*s),int(y+dy*s);cv2.ellipse(im,(a,b),(int(12*s),int(9*s)),40*k,0,360,(48,24,92),-1);cv2.ellipse(im,(a,b),(int(10*s),int(7*s)),40*k,0,360,(104,66,168),-1);cv2.ellipse(im,(a-2,b-3),(int(5*s),int(3*s)),40*k,0,360,(158,122,214),-1)
def fight(t,k,won):
    """k: how close the white cells are; won: chains break up"""
    im=TIS.copy();C_=((142,150,7,.3),(172,240,7,-.4),(146,336,7,.15))
    for i,(x,y,n,a) in enumerate(C_):
        if won<=0:chain(im,x+(2*math.sin(t*40+i) if k>.7 else 0),y,n,30,t,i*2,a)
        else:
            r=np.random.default_rng(i)
            for j in range(26):
                g=r.uniform(-3.14,3.14);v=r.uniform(20,105);u=1-math.exp(-won*3.2);px,py=x+(r.uniform(-.5,.5)*n*20)+math.cos(g)*v*u,y+math.sin(g)*v*u;germ(im,px,py,(9,14,9)[j%3],sx=(.8,.7,1)[j%3])
    for i,(x,y,n,a) in enumerate(C_):
        s=(-1,1,-1)[i];hx_,hy=x-s*0+s*lp(230,38,k),y+lp(-40,26,k)
        for j in range(2):wcell(im,hx_+s*j*34-(0 if won<=0 else 0),hy-j*52+3*math.sin(t*4+i+j),i+j,.92,t+j)
        for j in range(5):q=cl(k*1.4-j*.08);ax,ay=x+(j-2)*22,y-22 if j%2 else y+22;ab(im,lp(x+s*140,ax,q),lp(y-120+j*40,ay,q),4 if j%2 else 0,24,al=1 if won<=0 else cl(1-won*2))
    return im
def _ves():
    im=rp(.42+.10*N2-.10*np.abs(Y-250)/160+.05*N1,LUMP);
    for s in(-1,1):
        yw=250+s*(150+8*np.sin(X/40+s));d=(Y-yw)*s;k=d>-3;im[k]=(30,4,12);k=d>0;im[k]=rp(.72-.012*d+.10*N3+.05*N1,ENDP)[k];k=(d>13)&(d<16);im[k]=(60,14,26);k=d>=16;im[k]=rp(.5-.004*d+.16*np.sin(d/3+N2)+.04*N1,hx('4a0c1a 7a1e28 a83a38 cc5e4e e68a6e'))[k]
        for cx in range(20,300,64):q=np.hypot((X-cx-s*14)/15,(d-6)/4.4);k=q<1;im[k]=rp(.6-.3*(X-cx)/15,hx('2a0c44 4a2070 7440a0 a470c8'))[k]
    return im
VES=_ves()
def stream(t,crumb=1.):
    im=VES.copy();r=np.random.default_rng(6)
    for j in range(20):x=(r.uniform(0,420)+t*(150+r.uniform(-30,60)))%420-60;y=122+r.uniform(0,256)+4*math.sin(t*3+j);rbc(im,x,y,j+int(t*5+j*.7),58 if j%4==0 else 38)
    for j in range(int(18*crumb)):x=(r.uniform(0,380)+t*(135+r.uniform(-20,40)))%380-40;y=130+r.uniform(0,240)+6*math.sin(t*4+j*2);germ(im,x,y,(20,14,14,9)[j%4]);
    return im
# ---------------------------------------------- the glass boy
def _gb():
    v=.34+.05*N2+.35*np.exp(-((X-150)**2+(Y-250)**2)/2/120**2);im=rp(v,hx('060a20 0a1230 101c46 182a60 22407e'));im[(X.astype(int)%30==0)|(Y.astype(int)%30==0)]=dclip(im[(X.astype(int)%30==0)|(Y.astype(int)%30==0)]*1.25+4);return im
GB=_gb()
def ghost(t,crumbs=0.,water=0.,kid=1.,thr=0.):
    im=GB.copy();g=GH_['g'];paste(im,g);x,y=g['o'];h,w=g['m'].shape
    if water>0:
        yy=np.arange(y,y+h)[:,None];lv=lp(y+h,y+75,water);k=g['m']&(yy+2.5*np.sin(np.arange(w)[None]/7+t*5)>lv)&(TL[y:y+h,x:x+w]<.62);sub=im[y:y+h,x:x+w];q=(sub@np.array([.3,.5,.2]))/255;sub[k]=rp(.42+.9*q,hx('0a4a80 1a78b4 3aa8dc 78d2f4 c2f2ff'))[k];k=g['m']&(np.abs(yy+2.5*np.sin(np.arange(w)[None]/7+t*5)-lv)<1.6);sub[k]=(230,252,255)
    if thr>0:p=GH_['path'][0];halo(im,p[0],p[1]-4,24,(255,60,60),thr*(.7+.3*math.sin(t*9)))
    b=1+.03*math.sin(t*7);paste(im,GH_['k'],tint=(b,b,b))
    if crumbs>0:
        P=[GH_['path'],GH_['path2']]
        for pp in P:cv2.polylines(im,[np.round(pp).astype(np.int32)],False,(150,30,50),4);cv2.polylines(im,[np.round(pp).astype(np.int32)],False,(226,70,80),2)
        for j in range(20):
            u=crumbs*1.35-j*.03;Q_=P[j%2]
            if 0<u:p=along(Q_,min(u,1));germ(im,p[0]+(2.5*math.sin(j*3) if u>=1 else 1.5*math.sin(j)),p[1]+(2.5*math.cos(j*2) if u>=1 else 0),9)
    return im
# ---------------------------------------------- morning, dial, microscope, small sets
def _morn():
    v=.62-.0009*(Y-60)+.03*N2;im=rp(v,hx('7a4a6a a86a7e d08e88 eeb694 fbd8a8 fff0cc'));k=(X>176)&(X<288)&(Y>34)&(Y<214);im[k]=rp(.95-.0032*(Y-34)-.0016*np.hypot(X-232,Y-150)*1.0+.25*np.exp(-((X-232)**2+(Y-160)**2)/2/26**2),hx('4a9ad4 7cc0e6 b4def2 ffe9b8 fff6d8 ffffff'))[k];f=(((np.abs(X-176)<4)|(np.abs(X-288)<4)|(np.abs(X-232)<2.4))&(Y>32)&(Y<216))|(((np.abs(Y-34)<4)|(np.abs(Y-214)<4)|(np.abs(Y-124)<2.4))&(X>172)&(X<292));im[f]=(255,252,244);e=np.roll(f,3,0)&np.roll(f,2,1)&~f;im[e]=(120,70,90);return im
MORN=_morn()
def rays(im,t):
    a=np.abs(np.mod((X-232)*.6+(Y-60)*.9+t*6,64)-32)<13;k=a&(X+Y*.3<330)&(Y>40)&(TL[:H,:W]<.20);im[k]=dclip(im[k]*.6+np.array([255,240,190])*.4)
def dial(v,cx,cy,R,p,t):
    for r,c in((R+9,(12,14,30)),(R+7,(120,134,160)),(R+4,(214,224,236)),(R+1,(40,48,76)),(R,(250,248,238))):cv2.circle(v,(cx,cy),r,c,-1)
    for a0,a1,cc in((140,250,(60,190,130)),(250,320,(246,190,60)),(320,400,(228,48,58))):cv2.ellipse(v,(cx,cy),(R-9,R-9),0,a0,a1,cc,9)
    for i in range(27):a=math.radians(140+i*10);k=.70 if i%3==0 else .77;ln(v,(cx+R*k*math.cos(a),cy+R*k*math.sin(a)),(cx+R*.82*math.cos(a),cy+R*.82*math.sin(a)),(40,40,64),2 if i%3==0 else 1)
    a=math.radians(140+260*cl(p)+2.2*math.sin(t*11));q=(cx+R*.72*math.cos(a),cy+R*.72*math.sin(a));b=(cx-R*.18*math.cos(a),cy-R*.18*math.sin(a));ln(v,(b[0]+2,b[1]+3),(q[0]+2,q[1]+3),(190,184,176),4);ln(v,b,q,(26,24,44),5);ln(v,b,q,(222,40,52),3);cv2.circle(v,(cx,cy),8,(26,24,44),-1);cv2.circle(v,(cx-2,cy-2),3,(200,210,226),-1);cv2.ellipse(v,(cx,cy),(int(R*.86),int(R*.86)),0,205,238,(255,255,255),2)
SC_=noise(H,W,14,31)
def scope(t,k=1.):
    im=np.zeros((H,W,3),np.uint8);im[:]=(12,10,20);q=np.hypot(X-150,Y-236);v=.78+.05*SC_-.0022*q+.03*N1;a=rp(v,hx('5a2c10 8a4a1c b87430 dca050 f2c880 fce8b8'));k_=q<122;im[k_]=a[k_];im[(q>=122)&(q<131)]=rp(.7-.004*(X-60),hx('1c2234 3e4a62 6c7c96 9cacc2 cad6e2 eef4fa'))[(q>=122)&(q<131)]
    r=np.random.default_rng(9)
    for j in range(17):
        a=j*2.4+.05*t;d=101*math.sqrt((j+.6)/17);x=150+d*math.cos(a)+3*math.sin(t*1.6+j);y=236+d*math.sin(a)+3*math.cos(t*1.3+j)
        shadow(im,x+4,y+5,20,16,.5);(dys if j%4 else rbc)(im,x,y,j+int(t*.7+j*.3),38)
    return im
def cardp(v,q,y,col=(250,244,226),h=104):
    """cream panel popping open; returns its box"""
    w=236;x=(VW-w)//2;hh=max(3,int(h*ss(q,0,.14)));y0=y+(h-hh)//2;v[y0+5:y0+hh+5,x+5:x+w+5]=(v[y0+5:y0+hh+5,x+5:x+w+5]*.4).astype(np.uint8);v[y0-2:y0+hh+2,x-2:x+w+2]=(24,18,40);v[y0:y0+hh,x:x+w]=col;return x,y,w,h
SKY=rp(.52+.06*N2-.0009*(Y-200)+.25*np.exp(-((X-120)**2+(Y-200)**2)/2/110**2),hx('1a4a80 2a6aa6 3e86c0 5aa0d4 7ab8e2 9accec b8def4'));_s=(np.floor((X+Y*.5)/46)%2==0);SKY[_s]=dclip(SKY[_s]*.93)
WINE=rp(.40+.08*N2+.35*np.exp(-((X-150)**2+(Y-230)**2)/2/120**2),hx('1a0818 2c1028 441a3c 602852 7e3c68 9c5680'))
FLAG=[(240,186,44),(54,182,214),(236,84,104),(120,200,100),(250,240,220)]
def bunting(im,t,k=1.,y0=112):
    for y,s,o_ in((y0,30,0),(y0+44,24,2)):
        P=[(x,int(y+s*math.sin(math.pi*x/300)*k+3*math.sin(t*4+x/40))) for x in range(0,301,4)];cv2.polylines(im,[np.array(P,np.int32)],False,(40,14,30),4);cv2.polylines(im,[np.array(P,np.int32)],False,(255,246,226),2)
        for i in range(10):
            x=14+i*30;q=P[x//4];w=4*math.sin(t*6+i);T_=np.array([(q[0]-10,q[1]+1),(q[0]+10,q[1]+1),(q[0]+w,q[1]+25)],np.int32);cv2.fillPoly(im,[T_],FLAG[(i+o_)%5]);cv2.polylines(im,[T_],True,(40,14,30),1)
def confetti(im,t,n=70,seed=3):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=int((r.uniform(0,W)+9*math.sin(t*3+i))%W);y=int((r.uniform(0,H)+t*r.uniform(70,130))%H);a=int(2+2*abs(math.sin(t*7+i)));im[y:y+a+1,x:x+4]=FLAG[i%5]
def bill(im,x,y,h,t):
    """paper till roll, h pixels of it out"""
    w=196;x0=int(x-w/2);h=int(h)
    if h<6:return
    y=int(y);a=max(0,y);b=min(im.shape[0],y+h)
    im[a+6:min(im.shape[0],b+6),x0+7:x0+w+7]=dclip(im[a+6:min(im.shape[0],b+6),x0+7:x0+w+7]*.45);im[a:b,x0-2:x0+w+2]=(40,24,40);v=.80+.10*np.sin((Y[a:b,x0:x0+w]-y)/26+.6)-.0012*(X[a:b,x0:x0+w]-x0);im[a:b,x0:x0+w]=rp(v,hx('b8a890 d4c6ac e8dcc4 f6eedc fdf9ee ffffff'))
    for i in range(0,w,10):T_=np.array([(x0+i,b),(x0+i+10,b),(x0+i+5,b+7)],np.int32);cv2.fillPoly(im,[T_],(244,236,216));cv2.line(im,(x0+i,b),(x0+i+5,b+7),(40,24,40),1);cv2.line(im,(x0+i+5,b+7),(x0+i+10,b),(40,24,40),1)
    def row(s,yy,f=32,c=(40,26,46)):
        if a<b-yy-12 and b-yy-12>y:txt(im,(x,b-yy),s,VT(f),c,'mm')
    row('2 WEEKS LATE',26,32,(206,34,46));row('1 SORE THROAT',84);row('THE BILL',132,48)
    for yy in(54,108):
        if b-yy>y+2:
            for i in range(8,w-8,8):im[b-yy:b-yy+2,x0+i:x0+i+4]=(120,104,110)
if __name__=='__main__':
    import time
    def tm_(f,*a,**k):t=time.time();r=f(*a,**k);t2=time.time();r=f(*a,**k);print(f.__name__,round(t2-t,3),round(time.time()-t2,3));return r
    v0=vw(tm_(hookroom,.3,'d0',mix=.5),150,240,1.14)[0];hud(v0,1,.3,.8);calendar(v0,9,80)
    L=[v0]+[vw(q,150,240,1.12)[0] for q in(tm_(hookroom,1,'u0',cola=1.),tm_(wall,1.,.0,0,0,1,0,crumbs=.6),tm_(wall,1.,1.,0,0,1,1),tm_(wall,1.3,1.,1.,.6,1,1,1.,.2),tm_(fight,1.,.6,0.),tm_(fight,1.,1.,.4),tm_(stream,1.))]+[vw(q,180,300,.85)[0] for q in(tm_(filt,1,0,0),tm_(filt,1,1,1,1,1,.7,1))]+[vw(q,150,240,1.12)[0] for q in(tm_(ghost,1,.6,0,1,1),tm_(ghost,1,0,.8),tm_(scope,1))]
    q=throat(1);bunting(q,1);[chain(q,x,y,5,20,1,i,.2,hat=True) for i,(x,y) in enumerate(((70,240),(226,250),(150,330)))];confetti(q,1);L.append(vw(q,150,240,1.12)[0])
    q=WINE.copy();paste(q,dict(KID,o=(0,0)));bill(q,170,60,220,1);L.append(vw(q,150,240,1.12)[0]);q=MORN.copy();rays(q,1);paste(q,FC['p4'],0,20);w=vw(q,150,240,1.12)[0];L.append(w);q=SKY.copy();w=vw(q,150,240,1.12)[0];dial(w,135,150,80,.7,1);L.append(w);L.append(w*0)
    R=[np.concatenate(L[i:i+6],1) for i in range(0,18,6)]
    for i,r in enumerate(R):cv2.imwrite(D_+f't/s{i}.png',cv2.resize(r,None,fx=1.25,fy=1.25,interpolation=0)[...,::-1])
