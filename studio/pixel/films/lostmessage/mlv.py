from sec import *
BT=LD('bits');CR=LD('crew');FL=LD('floor');LN=LD('lin')
from math import sin,cos,pi
for _z,_l in BT['rb'].items():
    _g=[d for d in _l if d['m'].sum()>.52*max(e['m'].sum() for e in _l)];BT['rb'][_z]=(_g*8)[:8]
_R=np.array([[1,0,0],[0,cos(math.radians(38)),-sin(math.radians(38))],[0,sin(math.radians(38)),cos(math.radians(38))]])
pw=lambda p:((np.asarray(p,float))@_R.T*26.*[1,-1,1]+[150,250,0])[:2]
HO=np.array([-.2,0,4.3]);TH=np.radians([184,153,122,90,58,27,-4]);SPOT=[np.array([HO[0]+4.55*cos(a),0,HO[2]+.2-6.1*sin(a)]) for a in TH];GYf=lambda x:.030*x*x
SP_=[pw(p+[0,GYf(p[0])+.25,0]) for p in SPOT];HP=pw(HO)
BGT=ramp(np.clip(.25+.1*N3+.3*(Y_/60),0,.99),hx('16030e 2c0818 4c1022'),.9)
FLB=np.where(FL['m'][...,None],FL['im'],BGT).astype(np.uint8);HOLE=FL['hole'];HOLE=cv2.dilate(HOLE.astype(np.uint8),np.ones((3,3)))>0
def pc(im,d,x,y,mask=None,dark=0.,al=1.,tint=None):
    """sprite centred, optional clip mask"""
    h,w=d['m'].shape;x,y=int(round(x-w/2)),int(round(y-h/2));a,b,c,e=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if c<=a or e<=b:return
    m=d['m'][b-y:e-y,a-x:c-x]
    if mask is not None:m=m&mask[b:e,a:c]
    if al<1:m=m&(DM[b:e,a:c]<al)
    s=d['im'][b-y:e-y,a-x:c-x][m]
    if dark>0:s=(s*(1-dark)+np.array([24,3,12])*dark).astype(np.uint8)
    if tint is not None:s=np.clip(s*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    im[b:e,a:c][m]=s
_r=np.random.default_rng(21);NPL=46;PLG=[]
for i in range(NPL):
    rr=1.62*math.sqrt((i+.5)/NPL);a=i*2.39996;x,z=rr*cos(a),rr*sin(a);h=.10+1.05*max(0,1-(rr/1.75)**2)**.8;PLG.append((HO[0]+x,h,HO[2]+z,i))
PLG=[(pw((x,h+GYf(x),z)),z*1.+h*.6,i,h) for x,h,z,i in PLG];PLG.sort(key=lambda q:q[1]);TI=_r.permutation(NPL)/NPL
SHOLE=np.zeros((H,W),bool);SHOLE=HOLE.copy();SHOLE[int(HP[1]):]|=False
def plug(im,t,arr=1.,wash=0.,dull=0.,wob=0.,net=0.):
    """arr 0..1 platelets arrive; wash 0..1 they are carried down the hole; dull greys and loosens them"""
    late=[]
    for (p,dz,i,h) in PLG:
        k=cl((arr*1.35-TI[i]*.95)/.40);r1=sin(i*12.9);r2=sin(i*7.7+1)
        if k<=0:continue
        z=cl((wash*1.5-(.15+.85*((i*37)%NPL)/NPL)*.9)/.5)
        gr=dull>((i*17)%NPL)/NPL*.9+.02;d=BT['pl'][i%8][1 if gr else 0]
        if k<1:
            e=1-(1-k)**2;x=lp(-30+60*r1,p[0],e);y=lp(40+90*r2,p[1],e)-34*sin(pi*e);pc(im,BT['pr'][i%4][0] if k<.8 else d,x,y);continue
        x,y=p;w=wob*(1+.5*r1);x+=w*2.2*sin(t*13+i*1.7);y+=w*1.4*sin(t*11+i*2.3)
        if gr and not net:q=cl((dull-((i*17)%NPL)/NPL*.9-.05)*3.);sx=1 if x>HP[0] else -1;x+=sx*(18+20*abs(r1))*q;y+=16*q*q*(1+r2*.5)
        if z>0:
            x=lp(x,HP[0]+22*r1,min(1,z*1.6));y=y+(-8*sin(pi*min(1,z*2)) if z<.5 else 0)+max(0,z-.35)*92
            if z<.99:pc(im,d,x,y,HOLE if z>.38 else None,cl((z-.4)*1.5))
            continue
        pc(im,d,x,y)
CEL_=[(i,_r.uniform(0,1),_r.uniform(0,1),_r.uniform(.55,1.3)) for i in range(34)]
def drain(im,t,q):
    """red cells swept over the wall and down the hole"""
    if q<=0:return
    for i,a,b,s in CEL_:
        if a*.98>q:continue
        z=(t*s*.75+b)%1;an=lp(2.6,6.6,((i*.618)%1));R=(1-z)**1.25;x=HP[0]+R*185*cos(an+z*1.6);y=HP[1]-2+R*130*sin(an+z*1.6)
        d=BT['rb'][1. if i%3 else .7][(i+int(t*7))%8]
        if z<.84:
            if y<H-6 and y>20:shadow(im,x+3,y+9,8,3,.35)
            pc(im,d,x,y)
        else:pc(im,d,x,y+(z-.84)*170,HOLE,cl((z-.84)*5))
def stream(im,t,y0=66,n=16):
    for i in range(n):
        s=[.7,1.,1.35][i%3];x=(i*47.3+t*(34+16*(i%3)))%(W+60)-30;y=y0+34*sin(i*2.1)-.10*(x-150)+4*sin(t*1.7+i);shadow(im,x+5,y+26,10*s,4*s,.3);pc(im,BT['rb'][s][(i+int(t*5))%8],x,y)
def pose_of(p):return int(p*5.99) if 0<=p<1 else 7 if -.4<p<0 else 8 if 1<=p<1.35 else 6
def handpos(j,f):d=CR[j][f];return SP_[j]-d['foot']+d['hand']
def bucketpos(u,n=7):
    j=int(min(n-1,u));p=u-j;x=p*5;a=int(min(5,x));b=min(5,a+1);q=handpos(j,a)*(1-(x-a))+handpos(j,b)*(x-a)
    if j<n-1 and p>.86:q=q*(1-(p-.86)/.14*.5)+handpos(j+1,0)*((p-.86)/.14*.5)
    if j>0 and p<.14:q=q*(.5+p/.28)+handpos(j-1,5)*(.5-p/.28)
    return q
def mark(im,t,j,al=1.):
    """dashed outline of the man who is not there"""
    d=CR[j][6];m=d['m'];x,y=np.round(SP_[j]-d['foot']).astype(int);h,w=m.shape;e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;yy,xx=np.nonzero(e);k=((xx+yy+int(t*22))%10<6)&(DM[(yy+y).clip(0,H-1),(xx+x).clip(0,W-1)]<al);im[(yy+y)[k],(xx+x)[k]]=(255,250,226);yy,xx=np.nonzero(m);k=DM[yy+y,xx+x]<.30*al;im[yy[k]+y,xx[k]+x]=(40,14,44)
def crew(im,t,us=(),skip=None,drop=None,dim=0.,hold=None,only8=None,pop=1.):
    """us: bucket positions along the chain (0..7); drop=(progress) bucket falls from man 2 into the gap"""
    order=sorted(range(7),key=lambda j:SP_[j][1]);B=[]
    for u in us:
        if 0<=u<7:B.append((int(u),bucketpos(u),u))
    for j in order:
        x,y=SP_[j]
        if j==skip:continue
        dy=0;f=6;ph=[u-j for u in us];q=[p for p in ph if -.4<p<1.35]
        if q:q.sort(key=lambda p:abs(p-.5));f=pose_of(q[0])
        if hold and j==hold[0]:f=hold[1]
        if j==3 and only8 is not None:
            if only8<=0:continue
            dy=-150*(1-min(1,only8))**2
        d=CR[j][f];b=0 if f!=6 else int(round(.5+.5*sin(t*3+j*1.3)));shadow(im,x+4,y+1,22,8,.45);paste(im,d,x-d['foot'][0],y-d['foot'][1]+dy-b,1.,((18,6,26),dim) if dim>0 and j>3 else None)
        for jj,p,u in B:
            if jj==j:a=BT['bk'][True];glow(im,p[0],p[1]+16,30+4*sin(t*12),(255,214,80),.85);pc(im,a[int(round(2+1.6*sin(u*2*pi)))%5],p[0],p[1]+19)
    if drop is not None:
        p0=handpos(2,5);z=drop;fx=lp(p0[0]+3,SP_[3][0]-6,min(1,z*2.4));g_=SP_[3][1]-8;y=min(g_,p0[1]+19+260*z*z*2.2)
        if y<g_-1:glow(im,fx,y,28,(255,214,80),.8);pc(im,BT['bk'][True][int(z*14)%5],fx,y)
        else:
            on=cl(1-(z-.40)/.55);k=np.hypot((X_-fx-10)/(46*min(1,(z-.30)*4)+1),(Y_-g_-8)/(13*min(1,(z-.30)*4)+1))+.14*N2<1;im[k]=ramp(np.clip(.35+.45*on+.10*N1,0,.99),hx('3a2410 7c4c10 c88a14 f8cc3c fff0a0') if on>.05 else hx('2a1a20 42303a 5a4650 76626a'),.9)[k]
            if on>0:glow(im,fx+10,g_+4,52*on+4,(255,214,80),.8*on)
            a=BT['bk'][False][4];b=dict(im=np.rot90(a['im'],-1),m=np.rot90(a['m'],-1));pc(im,b,fx-6,g_-2)
def nett(im,q,t=0):
    """the net runs out from the last man and is pulled tight"""
    if q<=0:return
    n=BT['net'];x=n['x'].astype(float);R=np.hypot(X_-SP_[6][0]+14,Y_-SP_[6][1]+30);m=n['m']&(R<lp(6,300,q));im[m]=n['im'][m];e=n['m']&(np.abs(R-lp(6,300,q))<7)
    if q<1:im[e]=(255,252,214)
    elif t:k=m&(((X_+Y_-t*150)%240)<9);im[k]=(255,255,236)
FLC=np.clip(FLB*np.array([.70,.66,.86])+np.array([0,2,14]),0,255).astype(np.uint8)
def floorv(t,him=0):im=(FLC if him else FLB).copy();stream(im,t);return im
# ---------------------------------------------------------- the lining with a leaking vessel
LX,LY=LN['leak'];LNB=np.where(LN['m'][...,None],LN['im'],BGT).astype(np.uint8)
def lining(t,q):
    """q seconds since the wall gave way"""
    im=LNB.copy()
    for i in range(22):             # cells gliding in the big vessel: moving highlights
        x=(i*14.1+t*46)%310-5;c=int(np.clip(x,0,W-1));y=np.interp(c,[0,40,90,150,200,250,300],[283,280,268,264,250,236,240])+4*sin(i*2.2)
        if 0<=c<W and i%2==0:cv2.ellipse(im,(c,int(y)),(4,2),-8,0,360,(150,18,30),1)
    if q>0:
        r=np.random.default_rng(5);k=min(1,q/.12);cv2.ellipse(im,(int(LX),int(LY)),(int(8*k)+1,int(5*k)+1),-10,0,360,(255,190,160),-1);cv2.ellipse(im,(int(LX),int(LY)),(int(6*k)+1,int(4*k)),-10,0,360,(40,2,12),-1)
        a=min(1,q/1.3);d=np.hypot((X_-LX-8)/(92*a+1),(Y_-LY-44*a)/(64*a+1))+.22*N2+.10*N1;m=(d<1)&(DM<(1.05-d*.6));im[m]=ramp(np.clip(.62-.3*d+.10*N1,0,.99),hx('4c0410 7c0a18 aa1624 d02c34 ec5450'),.9)[m]
        for i in range(30):
            z=(t*1.05+i/30)%1
            if q<z/1.05:continue
            an=r.uniform(-.5,3.4);sp=r.uniform(50,120);x=LX+cos(an)*sp*z;y=LY-46*sin(pi*min(1,z*1.2))*r.uniform(.6,1.2)+sin(an)*46*z+34*z;pc(im,BT['rb'][[.7,1.][i%2]][(i+int(t*9))%8],x,y)
    return im
# ---------------------------------------------------------- needle into muscle
def _musc():
    im=np.zeros((H,W,3),np.uint8);y0=150+4*np.sin(X_*.03)
    im[:]=bgd('0a2238 123450 1c4c6c 2c6a88 4a90a6',5,(150,80,130));k=Y_>y0;d=Y_-y0
    im[k]=ramp(np.clip(.80-.028*d+.06*N1,0,.99),hx('5e2a20 98543a c88058 e8ac7c f8cea0 ffe8c8'),.8)[k];k=d>16;F_,_,_=art.cells(H,W,17,15,hx('8a4a14 c07a24 e4a83c f8cc64 ffe89c fff6cc'),(120,58,24),9,lw=1.4,jit=.5);im[k]=F_[k];im[np.abs(d-16)<.8]=(110,46,40)
    y1=212+5*np.sin(X_*.025+1);k=Y_>y1;d=Y_-y1;im[k]=ramp(np.clip(.7+.12*np.sin(X_*.7)-.05*d,0,.99),hx('7a5a5c b49a94 dccabc f8eee0'),.8)[k];k=d>6
    # bundles of muscle fibres in cross section
    M_,_,e=art.cells(H,W,44,38,hx('5a0e18 7c1a22 9a2a2c b43e38 cc5848'),(226,176,160),11,lw=3.2,jit=.42);f,_,_=art.cells(H,W,8,7,hx('5c0f1a 8a1e26 ae3230 cc4c40 e6715a f8a084'),(70,12,24),12,lw=1.,jit=.5);b=(np.abs(M_.astype(int)-np.array([226,176,160])).sum(-1)<30);o=f.copy();sh=ramp(np.clip(.7+.15*N1,0,.99),hx('a06058 cc9486 ecc4b4 fbe6da'),.8);o[b]=sh[b];im[k]=o[k]
    for x,y,c in((58,300,((60,6,20),(170,20,36),(240,90,80))),(70,306,((16,16,60),(56,70,160),(130,150,226))),(236,402,((60,6,20),(170,20,36),(240,90,80))),(248,396,((16,16,60),(56,70,160),(130,150,226))),(150,440,((60,6,20),(170,20,36),(240,90,80)))):cv2.circle(im,(x,y),9,c[0],-1);cv2.circle(im,(x,y),7,c[1],-1);cv2.circle(im,(x-2,y-2),3,c[2],-1)
    return im
MUS=_musc();NX,NY=150,318
def muscle(t,dep,bl):
    """dep 0..1 needle in; bl 0..1 blood spreading out of the hole"""
    im=MUS.copy();tip=lp(96,NY,dep)
    if bl>0:
        d=np.hypot((X_-NX)/(84*bl+3),(Y_-NY-6)/(66*bl+3))+.20*N2+.10*N1;k=(d<1)&(Y_>214);im[k]=ramp(np.clip(.72-.40*d+.08*np.sin(X_*.2+t*3)+.06*N1,0,.99),hx('30020c 5a0614 8c0f1e be2230 e24844'),.9)[k];e=(d>=1)&(d<1.07)&(Y_>214);im[e]=(60,4,18)
        r=np.random.default_rng(2)
        for i in range(26):
            a=r.uniform(0,2*pi);z=(t*.55+r.uniform())%1;x=NX+cos(a)*74*bl*z;y=NY+6+sin(a)*56*bl*z;pc(im,BT['rb'][.7][(i+int(t*6))%8],x,y)
    if bl>0:
        for yy in range(150,NY):cv2.line(im,(NX-2,yy),(NX+2,yy),(96,6,20) if yy%5 else (190,30,40),1)
    if dep>0:
        y=int(tip);im[max(0,y-190):y-4,NX-3:NX+4]=(26,26,38);im[max(0,y-190):y-4,NX-2:NX+3]=(150,166,184);im[max(0,y-190):y-4,NX-1:NX+1]=(238,246,252);cv2.line(im,(NX-2,y-4),(NX+1,y+4),(230,240,248),2)
        h=y-190;w=17
        if h>0:im[max(0,h-14):h,NX-8:NX+9]=(240,170,40);im[max(0,h-14):h,NX-8:NX-5]=(255,220,120)
        a,b=h-150,h-14
        if b>0:im[max(0,a):b,NX-w-1:NX+w+2]=(26,26,38);im[max(0,a):b,NX-w+1:NX+w]=(206,230,238);im[max(0,a):b,NX-w+3:NX-w+6]=(255,255,255);p=int(lp(a+30,b-8,cl((dep-.99)*100)*cl(bl*2)));im[max(0,p):b,NX-w+1:NX+w]=(170,206,226)
    return im
