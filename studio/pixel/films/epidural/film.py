import sys;sys.path.insert(0,'/home/claude/px/vid/epidural')
from sec import *
import kit,functools
noise=functools.lru_cache(64)(noise)
C,DUR=cues('epidural',dict(got=('he got up',0,-.06),walked=('he walked',0,-.08),why=('so why',0,-.06),look=('look under',0,-.08),here=('right here',0,-.04),artery=('an artery',0,-.05),crack=('when the',0,-.06),cracked=('the artery tore',0,-.45),tore=('the artery tore',0,-.02),
    now=('now every',0,-.08),between=('between the',0,-.04),skull=('and the skull',0,-.05),give=('so something',0,-.05),first=('at first',0,-.08),talks=('he talks',0,-.04),laughs=('he laughs',0,-.04),fine=('he says',0,-.04),calm=('that calm',0,-.05),minutes=('it can last',0,-.04),hours=('it can last',1,-.04),
    then=('then comes',0,-.08),vomits=('he vomits',0,-.05),sleepy=('he gets',0,-.05),pupil=('and one',0,-.08),stays=('and stays',0,-.06),pushed=('the brain is',0,-.08),nerve=('onto the',0,-.05),
    dont=('so dont',0,-.08),scan=('scan him',0,-.08),clot=('the clot',0,-.08),big=('a big',0,-.05),surgeon=('the surgeon',0,-.06),end=('he got up',1,-.08),good=('good',0,-.05),watch=('now watch',0,-.05),last=('clock',0,.0)),tail=1.15)
BUST,HEAD,EYES,EYER=Man('bust'),Man('head'),Man('eyes'),Man('eyeR');SK_,BO,DU=ld('side'),ld('side_bone'),ld('side_dura')
S1=Sec('big');SH_=Sec('cor');S2=Sec('temple');S3=Sec('uncus');SX=Sec('ax',161.,True)
BT=np.tile(B8+.5,(66,38))[:H,:W];HR=1.25;HIT=.20
def pasta(im,a,m,ax,ay,x,y,sc=1.,rot=0.,ol=None,shade_=1.):
    """paste with sprite point (ax,ay) landing on (x,y)"""
    A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;q=cv2.warpAffine(a,A,(W,H),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    if ol:o=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8))>0;im[o]=ol
    im[k]=(q[k]*shade_).astype(np.uint8) if shade_!=1 else q[k];return k
def pil(im):return Image.fromarray(im)
def poly(im,pts,pal,v,ol=(20,14,24)):
    k=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(k,[np.round(np.array(pts)).astype(np.int32)],1);k=k>0;im[k]=ramp(np.clip(v,0,.99)*np.ones(im.shape[:2]),hx(pal),.9)[k];cv2.polylines(im,[np.round(np.array(pts)).astype(np.int32)],True,ol,1);return k
# ------------------------------------------------------------ places
def mk_kerb():
    im=ramp(np.clip(.22+.55*np.clip((_Yk:=Y_)/330,0,1)+.07*noise(H,W,30,3),0,.99),hx('141430 24204a 3e2c60 6a3c6c 9c5068 cc7060 ee9c66 fcc884'),.9);r=np.random.default_rng(5)
    # far buildings, out of focus
    x=-10
    while x<W:
        w_=int(r.integers(26,52));h_=int(r.integers(70,190));y0=300-h_;im[y0:300,max(0,x):x+w_]=ramp(np.clip(.30+.05*noise(H,W,4,x+40)+.2*(Y_-y0)/200,0,.99),hx('120f26 1d1836 2b2246 3c2e54'),.9)[y0:300,max(0,x):x+w_]
        for yy in range(y0+8,292,14):
            for xx in range(max(0,x)+5,min(W,x+w_)-6,10):
                if r.random()<.42:im[yy:yy+6,xx:xx+5]=(255,206,110) if r.random()<.75 else (140,190,220)
        x+=w_+int(r.integers(0,6))
    pv=Y_>=296;im[pv]=ramp(np.clip(.60+.06*noise(H,W,1.2,8)-.25*(Y_-296)/40+.05*noise(H,W,9,2),0,.99),hx('3a3038 5c4c50 7c686a 9c8682 bca49a d8c2b2'),.9)[pv]
    for x in range(-40,W+40,38):cv2.line(im,(150+(x-150)*1,296),(150+int((x-150)*1.35),332),(70,56,62),1)
    im[312]=(74,60,66)
    # kerb stones, painted black and yellow
    top=(Y_>=330)&(Y_<346);fr=(Y_>=346)&(Y_<412);b=((X_+14)//64).astype(int)%2==0;g=noise(H,W,1.1,4);g2=noise(H,W,7,14)
    for k,v in((top,.78),(fr,.52)):
        im[k&b]=ramp(np.clip(v+.05*g+.06*g2-.002*(Y_-346)*(v<.6),0,.99),hx('5a3a08 8a5a0c b87e14 e0a820 f6cc48 ffe88c'),.9)[k&b];im[k&~b]=ramp(np.clip(v-.10+.05*g+.06*g2-.002*(Y_-346)*(v<.6),0,.99),hx('0c0c12 18181f 26262e 383840 505058 70707a'),.9)[k&~b]
    im[329]=(18,12,16);im[346]=(20,14,18);im[412:414]=(12,10,14)
    for x in range(50,W,64):im[330:412,x:x+2]=(22,16,20)
    ch=(g>2.1)&fr;im[ch]=(120,112,108)
    rd=Y_>=414;im[rd]=ramp(np.clip(.36+.09*noise(H,W,.8,6)+.05*noise(H,W,12,7),0,.99),hx('0e0e16 1a1a24 282834 383846 4c4c5a 666674'),.9)[rd];return im
def mk_sky():
    im=ramp(np.clip(.02+.20*(Y_/300)+.06*noise(H,W,4,11,7.),0,.99),hx('0c0c22 141430 24204a 3e2c60 6a3c6c 9c5068 cc7060'),.9);r=np.random.default_rng(6)
    for i in range(70):y,x=int(r.integers(4,270)),int(r.integers(2,W-3));im[y,x]=(236,232,255);
    for i in range(9):y,x=int(r.integers(10,200)),int(r.integers(4,W-5));im[y-2:y+3,x]=(255,246,214);im[y,x-2:x+3]=(255,246,214)
    return im
def mk_street():
    vx,vy=150,236;im=ramp(np.clip(.10+.80*np.clip(Y_/vy,0,1)**1.3+.05*noise(H,W,5,3,6.),0,.99),hx('17153a 2a2256 4a2f6c 7a3f72 b05a6c dc7c62 f6a768 ffd48c'),.9);r=np.random.default_rng(9)
    im[vy:]=ramp(np.clip(.34+.30*(Y_-vy)/280+.06*noise(H,W,1,5)+.05*noise(H,W,12,6),0,.99),hx('1a1622 2a242e 40363e 5a4c50 786662 98847a b8a292'),.9)[vy:]
    for k in np.linspace(-9,9,19):cv2.line(im,(vx,vy),(int(vx+k*62),H),(58,48,54),1)
    y=vy+3.
    while y<H:cv2.line(im,(0,int(y)),(W,int(y)),(58,48,54),1);y=vy+(y-vy)*1.33+1
    I=pil(im);d=ImageDraw.Draw(I)
    for sd in(-1,1):
        xs=[164,122,88,62,42,27,16]
        for i in range(6):
            a,b=vx+sd*xs[i],vx+sd*xs[i+1];ha,hb=xs[i]*(1.20+.32*((i*7+sd)%3)),xs[i+1]*(1.20+.32*((i*7+sd)%3));c=[(74,52,78),(98,66,82),(62,48,84)][(i+(sd>0))%3];dk=tuple(int(q*(.62 if sd>0 else .9)) for q in c);ba,bb=xs[i]*.42,xs[i+1]*.42
            d.polygon([(a,vy-ha),(b,vy-hb),(b,vy+bb),(a,vy+ba)],fill=dk,outline=(18,12,26));n=5 if i<2 else 3
            for yy in range(n):
                for xx in range(3):
                    if r.random()<.35:continue
                    f0,f1=(xx+.22)/3,(xx+.78)/3;g0,g1=(yy+.2)/(n+1.2),(yy+.72)/(n+1.2);P=lambda f,g:(lp(a,b,f),lp(lp(vy-ha,vy-hb,f),lp(vy+ba,vy+bb,f),g));d.polygon([P(f0,g0),P(f1,g0),P(f1,g1),P(f0,g1)],fill=(255,204,112) if r.random()<.7 else (120,150,190))
            P=lambda f,g:(lp(a,b,f),lp(lp(vy-ha,vy-hb,f),lp(vy+ba,vy+bb,f),g));d.polygon([P(.05,.80),P(.95,.80),P(.95,1),P(.05,1)],fill=(255,186,96) if (i+sd)%2 else (70,150,150),outline=(18,12,26));d.polygon([P(0,.74),P(1,.74),P(1,.80),P(0,.80)],fill=(196,60,64) if i%2 else (232,220,196),outline=(18,12,26))
    im=np.array(I)
    for sd,x,h_ in((-1,52,150),(1,250,150),(-1,112,62),(1,190,62)):    # lamps
        b=int(vy+h_*.55);cv2.line(im,(x,b),(x,b-h_*2+20),(16,12,22),4 if h_>100 else 2);cv2.line(im,(x,b-h_*2+20),(x-sd*int(h_*.2),b-h_*2+14),(16,12,22),3 if h_>100 else 1);gx,gy=x-sd*int(h_*.2),b-h_*2+18;k=np.hypot(X_-gx,Y_-gy);g=(k<h_*.32)&(BT<.42*(1-k/(h_*.32)));im[g]=(255,226,150);cv2.circle(im,(gx,gy),max(2,h_//24),(255,250,214),-1)
    return im
def mk_bed():
    im=ramp(np.clip(.40+.10*noise(H,W,22,2)+.05*noise(H,W,1,3)-.10*Y_/H,0,.99),hx('10122a 1a2042 28305c 384478 4c5c92 6a7cae'),.9)
    q=((X_-150)/134)**4+((Y_-176)/108)**4;pi=q<1;fl=.60-.0016*(X_-150)-.0014*(Y_-176)+.09*np.sin((X_*.5+Y_)*.09+noise(H,W,14,4)*1.6)+.10*np.exp(-((q-.8)/.2)**2)-.42*np.exp(-(((X_-150)/98)**2+((Y_-190)/86)**2)*1.1);im[(((X_-154)/138)**4+((Y_-184)/112)**4<1)]=(10,12,28);im[pi]=ramp(np.clip(fl,0,.99),hx('38406a 5a6694 8492ba acb8d6 d0d8ea ecf0f8'),.9)[pi];return im
def blanket(im,y0,t,pal='0b2f3a 124a56 1c6a74 2f8c90 58b0ac 94d4c8'):
    e=y0+7*np.sin(X_*.034+.8)+1.5*math.sin(t*1.7);k=Y_>e;v=.50+.16*np.sin(X_*.045+Y_*.03+noise(H,W,26,9)*1.3)+.10*np.sin(X_*.11-Y_*.05)-.0008*(X_-150)+.02*math.sin(t*1.7);im[k]=ramp(np.clip(v,0,.99),hx(pal),.9)[k];im[(np.abs(Y_-e)<1.6)]=(214,240,232);im[np.abs(Y_-e+3)<1]=(8,20,30)
NB=noise(H,W,26,9)
KERB,STREET,BEDR=mk_kerb(),mk_street(),mk_bed();SKY=mk_sky();DARK=bgd('080b14 0e1420 16202e 20303f 2c4152',3,(150,210,120));DRED=bgd('0a0610 170a18 260f20 38162a 4c1e34',5,(150,220,120));THEA=bgd('06141a 0b242c 123a42 1c545a 2c7474 4a9890',4,(60,190,120));GLOWM=np.exp(-((X_-150)**2+(Y_-220)**2)/(2*120.**2))
# ------------------------------------------------------------ bone paint: seams of the skull
def bone_paint():
    a=BO['im'].copy();P=BO['P'];m=BO['m'];y,z=P[...,1]*1000,P[...,2]*1000;n=noise(*m.shape,1.2,3);n2=noise(*m.shape,4,5);s_=(m)&(P[...,0]<.02)
    co=np.abs(z-(16+ (y-845)*-.36)-1.3*n-.8*n2)<.62;co&=(y>846);sq=np.hypot((z+8)/41,(y-806)/39);th=np.degrees(np.arctan2(y-806,z+8));sqm=(np.abs(sq-1)*40-.0+.7*n<.62)&(np.abs(sq-1)<.05)&(th>8)&(th<165);la=np.abs(z+62-(y-850)*-.55-1.5*n-1.*n2)<.62;la&=(y<884)&(y>812)
    for k in(co,sqm,la):
        k=k&s_;a[k]=(92,62,40);kk=np.roll(k,(1,1),(0,1))&~k&s_;a[kk]=np.minimum(255,a[kk].astype(int)+30).astype(np.uint8)
    thin=np.exp(-(((y-836)/19)**2+((z-22)/21)**2));k=s_&(thin>.35)&(np.tile(B8+.5,(60,38))[:m.shape[0],:m.shape[1]]<(thin-.3)*.55);a[k]=np.clip(a[k]*.66+np.array([224,120,96])*.34,0,255).astype(np.uint8);return a
BOIM=bone_paint();TM=apix(BO,(-.0735,.838,.024));SO=(0,50)   # sprite offset on the canvas
def sidebase():
    a=SK_['im'].copy();m=SK_['m'].copy()
    f=lambda x,y,z:tuple(int(round(float(q))) for q in apix(SK_,(x,y,z)))
    P=[f(-.0565,.822,.080),f(-.048,.8285,.092),f(-.036,.829,.101),f(-.024,.826,.107)];cv2.polylines(a,[np.array(P,np.int32)],False,(30,16,18),4);cv2.polylines(a,[np.array(P,np.int32)-[0,1]],False,(62,40,42),1)
    P=[f(-.052,.8075,.084),f(-.044,.805,.092),f(-.034,.8045,.097),f(-.026,.806,.099)];cv2.polylines(a,[np.array(P,np.int32)],False,(40,14,16),2);P=[f(-.026,.728,.094),f(-.014,.7285,.108),f(0,.7285,.113)];cv2.polylines(a,[np.array(P,np.int32)],False,(74,22,24),2)
    return a,m
SIM,SMK=sidebase();cx0,cy0=TM[0]+SO[0],TM[1]+SO[1]
_Ys,_Xs=np.mgrid[0:470,0:300];DT=np.hypot(_Xs-TM[0]+30,(_Ys-TM[1]+30)*1.03)+2.2*noise(470,300,7,8)
r_=np.random.default_rng(12);CR=[]
for a0,n_,st in((118,10,7),(200,3,6),(-46,6,6),(62,4,6)):
    p=np.array([TM[0]-2,TM[1]-2],float);P=[p.copy()];a=a0
    for i in range(n_):a+=r_.normal(0,22);a=lp(a,a0,.4);p=p+st*np.array([math.cos(math.radians(a)),-math.sin(math.radians(a))]);P.append(p.copy())
    CR.append(np.array(P))
ART=ld('mma');TEAR=int(np.argmin([abs(float(p[1])-.838) for p in ART['front']]))
def side(t,win=0.,thin=0.,ghost=0.,crack=0.,bleed=0.):
    """his right side. win: hole in the skin, ghost: bone fades to show the artery, crack 0..1, bleed 0..1"""
    im=DARK.copy();s=(slice(SO[1],SO[1]+min(470,H-SO[1])),slice(0,300));v=im[s];br=1.2*math.sin(t*1.6);A=SIM.copy();M_=SMK.copy();bt=np.tile(B8+.5,(60,38))[:470,:300]
    if win>0:
        R=win*76;k=(DT<R)&BO['m'];b=BOIM.copy()
        if thin>0:
            p=.5+.5*math.sin(t*7);g=np.hypot(_Xs-TM[0],_Ys-TM[1]);z=(np.abs(g-(17+3*p))<1.2)&BO['m'];b[z]=(255,226,120)
        if ghost>0:
            d=DU['im'];g=(bt<ghost)&DU['m'];edge_=ghost*.0;b[g]=d[g]
            if ghost<1:pass
            p=(t*HR)%1
            for nm,q in ART.items():     # a pulse of light runs up the artery
                if nm not in('stem','front','post','f2','p2'):continue
                P=np.array(apix(DU,np.array(q))).T;o={'stem':0,'front':.22,'post':.22,'f2':.45,'p2':.45}[nm];u=(p-o)/.35
                if 0<=u<1 and (bleed==0 or nm in('stem','post','p2')):
                    i=int(u*(len(P)-1));x,y=P[i];cv2.circle(b,(int(x),int(y)),3,(255,150,130),-1);cv2.circle(b,(int(x),int(y)),1,(255,244,226),-1)
        if bleed>0:
            x,y=[float(q) for q in apix(DU,ART['front'][TEAR])];g=np.hypot((_Xs-x)/1.0,(_Ys-y)/1.15)+4*noise(470,300,5,31);z=(g<bleed*58)&DU['m'];vv=.62-.0042*g+.12*noise(470,300,2,7)+.08*np.sin(g*.35-t*9);b[z]=ramp(np.clip(vv,0,.99),BLP,.9)[z];b[(np.abs(g-bleed*58)<1.3)&DU['m']]=(56,6,14)
            for i in range(20):
                q=((t*HR+(i%5)*.05)%1)/.55
                if q<1:a=i*2.4;rr=(4+30*bleed)*q;cv2.circle(b,(int(x+rr*math.cos(a)),int(y+rr*math.sin(a))),2 if q<.6 else 1,(255,120,100),-1)
        if crack>0 and ghost<.99:
            for P in CR:
                n_=max(2,int(math.ceil(len(P)*crack)));Q=np.round(P[:n_]).astype(np.int32);cv2.polylines(b,[Q],False,(34,10,12),2);cv2.polylines(b,[Q+[1,1]],False,(255,250,232),1);cv2.polylines(b,[Q],False,(120,14,22),1)
        A[k]=b[k];M_=M_|k;e=(np.abs(DT-R)<2.6)&(BO['m'])&(R<200);A[e]=(150,44,40);e=(np.abs(DT-R-3)<1.8)&BO['m'];A[e]=(250,196,168);e=(np.abs(DT-R+3)<1)&BO['m'];A[e]=(40,10,14)
    o=cv2.dilate(M_.astype(np.uint8),np.ones((3,3),np.uint8))>0;v[o]=(14,6,10);v[M_]=A[M_];return im
# ------------------------------------------------------------ hud
def clockf(v,x,y,r,ang,ang2=None,rim=(150,164,172)):
    x,y=int(x),int(y);cv2.circle(v,(x+2,y+3),r+2,(6,6,10),-1);cv2.circle(v,(x,y),r+2,(18,16,24),-1);cv2.circle(v,(x,y),r+1,rim,-1);cv2.circle(v,(x,y),max(2,r-max(1,r//9)),(18,16,24),-1);k=(np.hypot(np.arange(VW)[None]-x,np.arange(VH)[:,None]-y)<r-max(1,r//9)-.5);v[k]=CREAM[k]
    for i in range(12):
        a=i*math.pi/6;q=.80 if i%3 else .70;cv2.line(v,(int(x+r*q*math.sin(a)),int(y-r*q*math.cos(a))),(int(x+r*.84*math.sin(a)),int(y-r*.84*math.cos(a))),(60,52,66),1 if r<30 else (3 if i%3==0 else 1))
    a=ang/12;cv2.line(v,(x,y),(int(x+r*.46*math.sin(a)),int(y-r*.46*math.cos(a))),(22,18,30),max(1,r//11));cv2.line(v,(x,y),(int(x+r*.70*math.sin(ang)),int(y-r*.70*math.cos(ang))),(22,18,30),max(1,r//16))
    if ang2 is not None:cv2.line(v,(int(x-r*.16*math.sin(ang2)),int(y+r*.16*math.cos(ang2))),(int(x+r*.78*math.sin(ang2)),int(y-r*.78*math.cos(ang2))),(224,40,56),2)
    cv2.circle(v,(x,y),max(1,r//14),(224,40,56),-1)
def awake(t):
    c=C;return float(np.interp(t,[c['then'],c['vomits'],c['sleepy'],c['sleepy']+.6,c['pupil'],c['stays'],c['nerve']+.6,c['surgeon']+.2,c['end']-.1],[1,.86,.70,.42,.36,.28,.12,.12,1]))
def clk(t):
    c=C;return float(np.interp(t,[0,c['first'],c['calm'],c['minutes'],c['hours'],c['then'],c['dont'],DUR],[0,1.2,5,7,14,40,50,58]))
def hud(v,t,t0):
    a=awake(t);y=int(lp(-50,28,ss(t,t0,t0+.18)));x0,x1=14,256;h=38
    if y<0:return
    v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-1:y+h+1,x0-1:x1+1]=(150,164,172);v[y:y+h,x0:x1]=(10,20,28);clockf(v,x0+19,y+19,14,clk(t));col=(70,240,170) if a>.75 else (255,186,70) if a>.45 else (255,74,88)
    txt(v,(x0+40,y+4),'AWAKE',VT(32),col if a>.3 or int(t*6)%2 else (120,40,50));bx=x0+124
    for i in range(10):
        f=cl(a*10-i);v[y+10:y+28,bx+i*11:bx+i*11+9]=(34,46,54);hh=int(18*(1 if f>.5 else 0))
        if hh:v[y+10:y+28,bx+i*11:bx+i*11+9]=col;v[y+10:y+12,bx+i*11:bx+i*11+9]=tuple(min(255,q+70) for q in col)
# ------------------------------------------------------------ people
def dust(im,q,x,y,n=26,seed=3):
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-3.3,.15);v_=r.uniform(60,230);k=q*r.uniform(.8,1.3)
        if k>.75:continue
        px=x+math.cos(a)*v_*k;py=y+math.sin(a)*v_*k*.8+260*k*k;rr=max(1,int(r.uniform(2,5)*(1-k/.8)));cv2.circle(im,(int(px),int(py)),rr+1,(24,16,20),-1);cv2.circle(im,(int(px),int(py)),rr,[(250,214,120),(214,196,180),(255,240,214)][i%3],-1)
def star(v_,x,y,q):
    if not 0<=q<.17:return
    r=np.random.default_rng(int(q*30));k=1-q/.17;P=[]
    for i in range(18):a=i*math.pi/9+.1;R=(96 if i%2==0 else 34)*(.55+.6*k)*r.uniform(.8,1.15);P.append((x+R*math.cos(a),y+R*math.sin(a)*.8))
    P=np.array(P,np.int32);cv2.fillPoly(v_,[P],(255,214,90));cv2.fillPoly(v_,[((P-[x,y])*.62+[x,y]).astype(np.int32)],(255,252,236));cv2.polylines(v_,[P],True,(196,40,40),2)
def fall(t):
    im=KERB.copy();q=t-HIT
    if q<0:k=cl((t+.12)/(HIT+.12))**1.7;rot=lp(58,92,k);x,y=lp(196,164,k),lp(112,246,k);f=BUST.face(open=(1,1),pup=(1.7,1.7),mouth=.5,brow=1)
    else:
        b=abs(math.sin(q*13))*math.exp(-q*8)*17;rot=92-b*.5;x,y=164,246-b;f=BUST.face(open=(0,0),pain=1 if q<.8 else .5)
    if q<0:
        for j in(3,2,1):
            k2=cl((t+.12-.022*j)/(HIT+.12))**1.7;K=im.copy();pasta(K,f,BUST.m,190,168,lp(196,164,k2),lp(112,246,k2),1.,lp(58,92,k2));m=BT<.18+.06*(3-j);im[m]=K[m]
    sh=np.exp(-(((X_-(170))/150)**2+((Y_-333)/9)**2));im[(BT<sh*.8)&(Y_>322)&(Y_<346)]=(16,10,16)
    pasta(im,f,BUST.m,190,168,x,y,1.,rot,(16,8,12))
    if q>=0:
        im[330:346][:, :]=im[330:346];dust(im,q*1.2,120,330)
        if q>.1:   # red glow at the bruise
            p=.5+.5*math.sin(t*9);g=np.hypot((X_-120)/1.5,Y_-322);k=(g<20+4*p)&(BT<.5*(1-g/26))&(Y_<330);im[k]=np.clip(im[k]*.45+np.array([255,60,50])*.6,0,255).astype(np.uint8)
    return im
def street(t,z0,t0,f,sc=1.0,x=150,y=236,rot=0.):
    z=lp(1.75,1.,cl((t-t0)/6.));A=np.float32([[z,0,150-150*z],[0,z,236-236*z]]);im=cv2.warpAffine(STREET,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);pasta(im,f,BUST.m,190,168,x,y,sc,rot,(14,8,14));return im
def glowt(im,x,y,t,r=26,a=.6):
    p=max(0,1-((t*HR)%1)*2.2);g=np.hypot(X_-x,(Y_-y)*.8);k=(g<r+10*p)&(BT<(a+.35*p)*(1-g/(r+12*p+2)));im[k]=np.clip(im[k]*.35+np.array([255,44,40])*.72,0,255).astype(np.uint8)
    for j in range(2):
        q=((t*HR)-j*.5)%1;R=int(10+q*34)
        if q<.8:cv2.circle(im,(int(x),int(y)),R,(255,90,70),1)
def xhead(t,f,D,unc=0.,wr=1.,rot=0.,dx=0,dy=0,bg=DARK,sc=1.):
    """his head with a see-through dome: the section lines up with the face because both come from one body"""
    a=f.copy();q_a=a[:,60:360];hm=HEAD.m[:,60:360]
    if wr>0:
        s=SH_.render(D,unc,t);SH_.artery(s,t,True);SH_.crack(s)
        if D<24.5:SH_.jet(s,t,D)
        n=WN;k=(n<wr)&hm&(SH_.r<SH_.ro+7.5);e=(np.abs(n-wr)<.05)&hm&(SH_.r<SH_.ro+7.5);q_a[k]=s[k];q_a[e]=(255,214,180);e=(np.abs(n-wr-.065)<.03)&hm&(SH_.r<SH_.ro+7.5);q_a[e]=(120,34,32)
    im=bg.copy();pasta(im,a,HEAD.m,210,330,150+dx,330+dy,sc,rot,(12,6,10));return im
WN=np.where(SH_.Y>826,0,(826-SH_.Y)/9.)+.0*X_;WN=np.maximum(WN,0);WN=np.where(SH_.Y>818,(np.abs(SH_.X)*0+(np.clip(834-SH_.Y,0,99)/16.)),9.)+.02*noise(H,W,3,2)
def talk(t):return .5+.5*math.sin(t*21)*math.sin(t*7.3+1)
def blink(t):p=(t*.37)%1;return 0. if p>.965 else 1.
def tilt(im,a):A=cv2.getRotationMatrix2D((150,240),a,1.06);return cv2.warpAffine(im,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)
def Dt(t):
    """clot depth in mm, one small step with every heartbeat"""
    c=C;f=lambda T:float(np.interp(T,[c['tore'],c['now'],c['skull'],c['give'],c['first'],c['calm'],c['then'],c['pupil'],c['pushed'],c['dont']],[2.5,8.,11.5,13.2,14.5,16.5,19.5,21.5,22.5,25.]))
    n=math.floor(t*HR);p=t*HR-n;k=1-math.exp(-p*7)*math.cos(p*9);return lp(f(n/HR),f((n+1)/HR),k)
def onbg(im,bg):k=~im.any(-1);im[k]=bg[k];return im
S1BG=None
def big(t,D,unc=0.,jet=True,bg=DRED,ring=0.,squash=0.):
    im=onbg(S1.render(D,unc,t),bg);S1.artery(im,t,True);S1.crack(im)
    if jet:S1.jet(im,t,D)
    if ring>0:
        k=(S1.r>=S1.ri)&(S1.r<S1.ro)&(BT<ring);im[k]=np.clip(im[k]*.45+np.array([255,196,70])*.6,0,255).astype(np.uint8)
    return im
def torch(im,x,y,r=34,a=.55):
    g=np.hypot(X_-x,Y_-y);k=(g<r*2.1)&(BT<a*np.clip(1.25-g/(r*2.1),0,1));im[k]=np.clip(im[k].astype(int)+np.array([56,56,48]),0,255).astype(np.uint8);k=g<r*.9;im[k]=np.clip(im[k].astype(int)+np.array([22,22,18]),0,255).astype(np.uint8)
def pen(im,x,y):
    P=lambda a,b:(int(x+a*.80-b*.6),int(y+a*.6+b*.80))
    for (a0,a1,w_,c) in((10,26,9,(196,204,214)),(26,120,12,(40,52,76)),(120,132,9,(196,204,214))):
        q=np.array([P(a0,-w_),P(a1,-w_),P(a1,w_),P(a0,w_)],np.int32);cv2.fillPoly(im,[q],c);cv2.line(im,P(a0,-w_+3),P(a1,-w_+3),tuple(min(255,int(v_*1.5+20)) for v_ in c),2);cv2.polylines(im,[q],True,(12,12,20),2)
    cv2.circle(im,P(10,0),7,(255,252,220),-1);cv2.circle(im,P(10,0),8,(12,12,20),1)
def gantry(t,a):
    """seen from above: he slides into the scanner"""
    im=ramp(np.clip(.42+.06*noise(H,W,14,4)+.02*noise(H,W,1,2),0,.99),hx('16262e 20363f 2c4a53 3c606a 527c86'),.9);im[(X_%46<1)|(Y_%46<1)]=(26,44,52)
    k=(np.abs(X_-150)<92);v=.70-.0016*(X_-150)-.3*np.clip((np.abs(X_-150)-80)/12,0,1);im[(X_>62)&(X_<250)&~k]=(12,20,26);im[k]=ramp(np.clip(v,0,.99),hx('5a6a74 8494a0 aab8c2 ccd6dc e6ecf0 ffffff'),.9)[k]
    q=ss(t,a-.25,a+.8);y=lp(330,176,q);f=BUST.face(open=(.35*blink(t),.35*blink(t)),pup=(4.2,1.7),pale=.35);hr=np.abs(X_-150)<64;hh=(np.abs(Y_-(y-40))<70)&hr;im[hh]=ramp(np.clip(.5-.002*(X_-150)-.25*np.clip((np.abs(X_-150)-52)/12,0,1),0,.99),hx('10181e 1c2a34 2c404c 40586a'),.9)[hh]
    pasta(im,f,BUST.m,190,168,150,y,.86,0,(14,8,12))
    for yy in(y+150,):    # strap
        k=(np.abs(Y_-yy)<13)&(np.abs(X_-150)<112);im[k]=ramp(np.clip(.6+.1*np.sin(X_*.9)-.03*np.abs(Y_-yy),0,.99),hx('0c1c34 16305a 24487e 3a68a4'),.9)[k]
    # red positioning lines on the face
    ly=212;lk=(np.abs(Y_-ly)<1.2);im[lk]=np.clip(im[lk]*.3+np.array([255,40,40])*.8,0,255).astype(np.uint8);lk=(np.abs(X_-150)<.8)&(Y_>ly-6);im[lk]=np.clip(im[lk]*.4+np.array([255,40,40])*.65,0,255).astype(np.uint8)
    # scanner body
    b0,b1=20,204;k=(Y_>b0)&(Y_<b1);v=.80-.5*np.abs((Y_-(b0+b1)/2)/(b1-b0))**1.6*1.4+.02*noise(H,W,1,3)-.0005*X_;im[(Y_>=b1)&(Y_<b1+7)]=(im[(Y_>=b1)&(Y_<b1+7)]*.35).astype(np.uint8);im[k]=ramp(np.clip(v,0,.99),hx('4a5a66 74868f 9cacb4 c0ccd2 dfe7ea f6fafa ffffff'),.9)[k];im[b0-1:b0+1]=(16,20,28);im[b1-1:b1+1]=(16,20,28)
    sl=(Y_>92)&(Y_<136);im[sl]=ramp(np.clip(.25+.1*np.sin(X_*.5),0,.99),hx('05080e 0b121c 141f2e'),.9)[sl];im[91:93]=(40,50,60);im[135:137]=(230,238,240)
    for j in(0,1):
        th=(t-a)*7.5+j*math.pi;x=150+100*math.sin(th);fr=math.cos(th)>0;w_=int(26*(.55+.45*abs(math.cos(th))))
        if fr:
            x0,x1=int(x-w_),int(x+w_);cv2.rectangle(im,(x0,96),(x1,132),(20,30,46),-1);cv2.rectangle(im,(x0+2,98),(x1-2,130),(74,170,220) if j==0 else (90,104,128),-1);cv2.rectangle(im,(x0+2,98),(x1-2,103),(214,246,255) if j==0 else (160,174,196),-1)
    txt(im,(150,62),'CT',VT(48),(60,76,90),'mm');return im
def ct(t,D,k=1.,out=0.,mid=0.):
    im=SX.render(D,0,t);y0,y1=90,434;sc=int(lp(y0,y1,k));f=im.copy()
    im[sc:]=(im[sc:]*.0+np.array([6,10,16])).astype(np.uint8)
    if k<1:im[max(0,sc-3):sc]=(120,240,255);im[max(0,sc-10):sc-3]=np.clip(im[max(0,sc-10):sc-3].astype(int)+50,0,255)
    if out>0:
        A=np.linspace(161-34,161+34,90);d=np.interp(A,np.arange(720)/2,0*np.arange(720));hw=math.degrees(math.acos(1-.40*D/70.));A=np.linspace(161-hw,161+hw,80);R0=70.;m=R0-D;h_=math.radians(hw);Cq=(R0*R0-m*m)/(2*(R0*math.cos(h_)-m));a=np.radians(np.abs(A-161));dd=R0-(Cq*np.cos(a)-np.sqrt(np.maximum((Cq-m)**2-(Cq*np.sin(a))**2,0)));x,y=SX.rad(A,0);x2,y2=SX.rad(A,np.clip(dd,0,D));P=np.r_[np.c_[x,y],np.c_[x2,y2][::-1]];n=max(2,int(len(P)*out));Q=np.round(P[:n]).astype(np.int32);c_=(255,206,70) if int(t*5)%2 or out<1 else (255,240,170);cv2.polylines(im,[Q],out>=1,(60,30,4),4);cv2.polylines(im,[Q],out>=1,c_,2)
    if mid>0:
        x,ya=SX.px(0,66);x,yb=SX.px(0,-84)
        for yy in range(int(ya),int(lp(ya,yb,mid)),9):im[yy:yy+5,int(x)-1:int(x)+1]=(110,220,255)
    im[(Y_%3==0)]=(im[(Y_%3==0)]*.86).astype(np.uint8);return im
def surgery(t):
    c=C;a=c['surgeon'];op=ss(t,c['big']+.18,a-.05);dr=ss(t,a+.08,c['end']-.22);D=lp(25,1.2,dr);D+=1.4*math.sin((t-a)*9)*math.exp(-abs(t-(c['end']-.45))*5)*0;im=onbg(S1.render(max(0,D),1-dr,t),THEA);bg=THEA
    S1.artery(im,t,True)
    hw=11;w=(np.abs(S1.dt)<hw)&(S1.r>=S1.ri-.2);
    if op>0:
        fl=(np.abs(S1.dt)<hw-1.2)&(S1.r>=S1.ri)&(S1.r<S1.ro);src=im.copy();im[w]=bg[w];n=int(25*op);sh=np.roll(fl,(-int(10*op),-n),(0,1));sv=np.roll(src,(-int(10*op),-n),(0,1));o=cv2.dilate(sh.astype(np.uint8),np.ones((3,3),np.uint8))>0
        for sg in(-1,1):
            A=np.array([176+sg*hw]*2);x0,y0=S1.rad(A[0],-.0);x1,y1=S1.rad(A[0],-7.0,'rout');cv2.line(im,(int(x0),int(y0)),(int(x1),int(y1)),(40,16,14),2)
        if op<1 or True:im[o&(BT<1.5-op*.0)]=(24,12,12);im[sh]=sv[sh]
        lk=(np.abs(S1.dt)<hw-.5)&(S1.r>=S1.ri-.2)&(S1.r<S1.ri+2.0)&(D>4);
        # suction tube
        u=ss(t,a-.25,a+.08);xe,ye=S1.rad(176,2+D*.45);x0=lp(-60,xe,u);P=[(int(x0),int(ye)),(int(x0-60),int(ye+7)),(-70,int(ye+70))]
        if u>0:
            Q=np.array(bez([(x0,ye),(x0-34,ye+2),(x0-60,ye+30),(x0-74,ye+120)],20),np.int32)
            for w_,cc in((13,(12,16,24)),(10,(120,136,150)),(4,(214,226,232))):cv2.polylines(im,[Q],False,cc,w_)
            if .02<dr<.98:
                cv2.polylines(im,[Q],False,(150,20,32),4)
                for i in range(6):j=int(((t*2.6+i/6)%1)*19);cv2.circle(im,tuple(map(int,Q[j])),3,(244,80,66),-1);cv2.circle(im,tuple(map(int,Q[j]-[1,1])),1,(255,200,180),-1)
                R=np.random.default_rng(int(t*30))
                for i in range(12):A=176+R.normal(0,10);d=R.uniform(1,max(1.5,D));k_=R.uniform();x,y=S1.rad(A,d);x,y=lp(x,xe,k_),lp(y,ye,k_);cv2.circle(im,(int(x),int(y)),2,(255,120,96),-1)
    return im,dr
def smooth_scene(t):pass
# ------------------------------------------------------------ the film
def frame(t):
    c=C;v=None
    if t<c['walked']:
        g=c['got'];q=t-HIT
        if t<g:im=fall(t);sx,sy=shake(q,13);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,262,1.12)),(HIT,(150,262,1.12)),(HIT+.12,(136,280,1.24)),(g,(140,272,1.16))]),(sx,sy,0))]);star(v,*p(116,330),q);LB(v,t,.21,g-.03,'HE HIT','HIS HEAD',p(118,322));flash(v,q-.01) if 0<=q<.06 else 0
        else:
            k=ss(t,g,g+.55);b=math.sin(cl((t-g-.55)/.5)*math.pi)*4*(t>g+.55);oy=int(lp(0,300,k));im=KERB.copy()
            if oy>0:im[oy:]=KERB[:H-oy];im[:oy]=SKY[300-oy:300]
            f=BUST.face(open=(ss(t,g+.2,g+.5)*blink(t+1),)*2,pain=1-ss(t,g+.3,g+.7),smile=.5*ss(t,g+.6,g+.9),gaze=(2*math.sin((t-g)*9)*(t<g+.9),0));pasta(im,f,BUST.m,190,168,lp(164,150,k),lp(246,236,k)-18*math.sin(k*math.pi)+b,1.,lp(92,0,k)+3*math.sin((t-g)*14)*math.exp(-(t-g)*3)*(t>g+.4),(14,8,14));v,p=view(im,150,262,1.14);LB(v,t,g+.02,c['walked']-.05,'HE GOT UP','',None,GRN)
    elif t<c['look']:
        a,w=c['walked'],c['why'];st=(t-a)*6.4;f=BUST.face(open=(blink(t),)*2,smile=.8*(1-ss(t,w,w+.4)),mouth=0,brow=.2,gaze=(1.2*math.sin(t*1.7),0));bob=abs(math.sin(st))*6;sw=lp(.60,.94,ss(t,a-.4,w+.3));y0=lp(258,244,ss(t,a,w));im=street(t,0,a,f,sw,150+4*math.sin(st),y0-bob,2.*math.sin(st));tx,ty=150+4*math.sin(st)-86*sw,y0-bob-42*sw
        if t>w-.1:im=(im*lp(1,.80,ss(t,w-.1,w+.3))).astype(np.uint8);glowt(im,tx,ty+4,t,24)
        v,p=view(im,*keys(t,[(a,(150,262,1.10)),(w-.1,(150,256,1.14)),(w+.7,(122,236,1.55)),(c['look'],(104,214,1.85))]));LB(v,t,a+.05,w-.05,'HE WALKED','AWAY',None,GRN);LB(v,t,w,c['look']-.05,'SO WHY IS HE','DYING?',p(tx,ty+4));edge(v,(224,30,50)) if w<t<c['look']-.12 and int(t*5)%2==0 else 0
    elif t<c['tore']:
        a,h,r,k=c['look'],c['here'],c['artery'],c['crack'];cr=ss(t,c['cracked'],c['cracked']+.16);gh=ss(t,r,r+.45)*(1-ss(t,k-.05,k+.3));im=side(t,ss(t,a+.25,a+.95),float(h<t<r),gh,cr);q=t-c['cracked'];sx,sy=shake(q,8)
        if 0<=q<.13:star(im,cx0,cy0,q)
        v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,262,1.10)),(h-.1,(150,250,1.16)),(h+.45,(cx0,cy0+18,1.95)),(r,(cx0,cy0+18,2.0)),(r+.6,(cx0-22,cy0+20,1.6)),(k-.1,(cx0-22,cy0+20,1.62)),(k+.35,(cx0,cy0+22,2.1)),(c['tore'],(cx0,cy0+22,2.15))]),(sx,sy,0))]);tp=p(cx0,cy0);LB(v,t,a+.1,h-.05,'LOOK UNDER','THE BONE',None,GOLD);LB(v,t,h,r-.05,'RIGHT HERE','THE TEMPLE',tp,GOLD);xa,ya=apix(DU,ART['front'][8]);LB(v,t,r+.1,k-.05,'AN ARTERY','JUST INSIDE',p(float(xa),float(ya)+SO[1]));LB(v,t,k,c['tore']-.03,'THE BONE','CRACKED',p(cx0-2,cy0-2))
    elif t<c['now']:
        a=c['tore'];D=Dt(t);im=onbg(S2.render(D,0,t),DRED);S2.artery(im,t,True);S2.crack(im);S2.jet(im,t,max(D,7.),176.,2.4);x,y=S2.rad(176,2);q=t-a-.06;sx,sy=shake(q,9);v,p=view(im,*[q1+q2 for q1,q2 in zip(keys(t,[(a,(112,262,1.12)),(a+.5,(108,256,1.3)),(c['now'],(106,252,1.62))]),(sx,sy,0))]);star(v,*p(x,y),q);LB(v,t,a+.05,c['now']-.05,'THE ARTERY','TORE',p(x,y+13))
    elif t<c['first']:
        a,s,g=c['now'],c['skull'],c['give'];D=Dt(t);u=.35*ss(t,g,c['first']);p0=max(0,1-((t*HR)%1)*4);im=big(t,D,u,True,DRED,(.55+.35*math.sin(t*8)) if s<t<g else 0);j=(1.6*math.sin(t*50),0) if g<t<g+.5 else (0,0);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(110,226,1.55)),(a+.9,(150,222,1.12)),(c['between']-.1,(150,222,1.12)),(c['between']+.5,(96,206,1.7)),(s-.1,(98,206,1.7)),(s+.45,(150,222,1.13)),(g-.05,(150,222,1.13)),(c['first'],(140,226,1.32))]),(*j,.012*p0))])
        x,y=S1.rad(176,max(2,D*.5));LB(v,t,a+.05,c['between']-.05,'EVERY HEARTBEAT','PUMPS MORE BLOOD',p(x,y));LB(v,t,c['between'],s-.05,'TRAPPED BLOOD','PUSHES THE BRAIN',p(x,y));xs,ys=S1.rad(60,-3);LB(v,t,s,g-.05,'THE SKULL','CAN\'T STRETCH',p(xs,ys),GOLD);LB(v,t,g,c['first']-.05,'SOMETHING','HAS TO GIVE',p(*S1.px(-22,836)))
    elif t<c['then']:
        a,l,cm=c['first'],c['laughs'],c['calm'];D=Dt(t);tk=t>c['talks'];lau=l<t<c['fine'];m=0. if not tk or t>cm+.2 else (.45+.5*abs(math.sin(t*17)) if lau else .12+.55*talk(t));f=HEAD.face(open=((.45 if lau else blink(t)),)*2,smile=1. if lau else .75,mouth=round(m*8)/8,brow=.8 if lau else .35,gaze=(1.4*math.sin(t*1.3),0));
        mi,ho=c['minutes'],c['hours']
        if t>=mi:
            st=(t-mi)*6.4;z=lp(1.5,1.,cl((t-mi)/3.2));bg=cv2.warpAffine(STREET,np.float32([[z,0,150-150*z],[0,z,236-236*z]]),(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);u=ss(t,ho-.1,ho+.7);bg=(bg*(1-u*np.array([.62,.55,.28]))).astype(np.uint8);im=xhead(t,f,D,.15,1.,1.6*math.sin(st),3*math.sin(st),18-6*abs(math.sin(st)),bg,.80)
        else:im=xhead(t,f,D,.1,1.,(2.2*math.sin(t*17) if lau else 1.6*math.sin(t*2.2)),2*math.sin(t*1.9),(3*abs(math.sin(t*17)) if lau else 1.5*math.sin(t*3)));x,y=SH_.rad(176,max(2,D*.5))
        v,p=view(im,*keys(t,[(a,(150,250,1.10)),(c['talks'],(150,262,1.14)),(cm-.1,(150,262,1.14)),(cm+.5,(136,232,1.42)),(mi,(134,230,1.45))]) if t<mi else (150,262,1.10))
        hud(v,t,a+.05)
        if tk and t<cm:
            for i in range(3):
                x0=p(150,0)[0]+58+i*11;yy=p(0,352)[1]-6+int(5*math.sin(t*9+i));q=(t*4+i*.3)%1
                if q<.7:cv2.line(v,(x0,yy-4-i*4),(x0+7,yy-9-i*7),(18,16,24),4);cv2.line(v,(x0,yy-4-i*4),(x0+7,yy-9-i*7),(246,241,226),2);cv2.line(v,(x0,yy+5+i*4),(x0+7,yy+9+i*7),(18,16,24),4);cv2.line(v,(x0,yy+5+i*4),(x0+7,yy+9+i*7),(246,241,226),2)
        if t>mi:k=ss(t,mi,mi+.2);clockf(v,44,int(lp(-60,116,k)),32,(t-mi)*(5 if t<ho else 0)+(0 if t<ho else (ho-mi)*5+(t-ho)*14))
        LB(v,t,a+.1,c['talks']-.05,'AT FIRST','THE BRAIN COPES',None,GRN);LB(v,t,c['talks'],l-.05,'HE TALKS','',None,GRN);LB(v,t,l,c['fine']-.05,'HE LAUGHS','',None,GRN);LB(v,t,c['fine'],cm-.05,'\"I\'M FINE\"','',None,GRN);LB(v,t,cm,c['minutes']-.05,'THE CALM GAP','LUCID INTERVAL',None,GOLD);LB(v,t,c['minutes'],c['hours']-.05,'IT CAN LAST','MINUTES',None,GOLD);LB(v,t,c['hours'],c['then']-.05,'IT CAN LAST','HOURS',None,GOLD)
    elif t<c['pupil']:
        a,b,s=c['then'],c['vomits'],c['sleepy'];D=Dt(t);th=max(0,1-((t*HR)%1)*3)
        if t<b:op=.5+.2*math.sin(t*3);f=HEAD.face(open=(round(op,1),)*2,pain=1,pale=.2,brow=-.5);rot,dx,dy=2.5*math.sin(t*2.3),1.2*math.sin(t*37)*th,2
        elif t<s:q=t-b;f=HEAD.face(open=(.12,.12),pain=1,pale=.5,mouth=round((.25+.35*abs(math.sin(q*6)))*8)/8,brow=-.6);k=ss(t,b,b+.25);rot,dx,dy=5*math.sin(q*5),2*math.sin(q*30),30*k+9*math.sin(q*9)
        else:q=t-s;o=round(max(0,(.62-.55*ss(t,s,s+.9)+.18*math.exp(-((q-1.0)/.12)**2)))*10)/10;f=HEAD.face(open=(o,o),pale=.5,mouth=.12,brow=.3);rot,dx,dy=lp(0,-9,ss(t,s+.1,s+.9))+1*math.sin(t*2),0,lp(4,14,ss(t,s,s+1))
        im=xhead(t,f,D,.3,1.,rot,dx,dy,DRED)
        if t<b:
            for j in range(3):
                R=int(110+((t*HR+j/3)%1)*70);k=(np.abs(np.hypot(X_-150,(Y_-205)*1.0)-R)<2.2)&(BT<.7*(1-(R-110)/75))&(Y_<330);im[k]=(255,80,70)
        if b<=t<s:   # a steel basin, nothing more
            k=ss(t,b,b+.2);yb=int(lp(560,392,k));cv2.ellipse(im,(150,yb),(104,26),0,0,360,(18,20,30),-1);cv2.ellipse(im,(150,yb),(100,22),0,0,360,(206,216,224),-1);cv2.ellipse(im,(150,yb+2),(88,15),0,0,360,(58,70,84),-1);q=np.abs(X_-150)<100-(Y_-yb)*.42;kk=q&(Y_>yb+np.sqrt(np.clip(1-((X_-150)/101)**2,0,1))*22)&(Y_<yb+130);im[kk]=ramp(np.clip(.72-.004*(X_-70)+.12*np.sin(X_*.09),0,.99),hx('26303c 46545f 72828e a0b0ba ccd8de f4f8fa'),.9)[kk]
        if t>=s:im=(im*(1-.42*ss(t,s+.2,s+1))).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,240,1.18)),(b-.05,(150,236,1.24)),(b+.3,(150,268,1.12)),(s-.05,(150,268,1.12)),(s+.4,(150,256,1.14)),(c['pupil'],(134,238,1.3))]));hud(v,t,a-1);LB(v,t,a+.05,b-.05,'THEN THE','HEADACHE');LB(v,t,b,s-.05,'HE VOMITS','');LB(v,t,s,c['pupil']-.05,'HE GETS','SLEEPY',None,(120,90,170))
    elif t<c['pushed']:
        a,s=c['pupil'],c['stays'];w=ss(t,a+.12,a+.65)
        if t<s:
            tl=lp(300,64,ss(t,a-.05,s-.12));lR=cl(1-abs(tl-69)/26);lL=cl(1-abs(tl-231)/26);pl=lp(1.9,1.0,lL);pr=lp(1.9,4.6,w);f=EYES.face(open=(1.12,1.12),pup=(round(pr,1),round(pl,1)),pale=.3,light=(round(lR,1),round(lL,1)),brow=.1);im=f.copy();y=231;torch(im,tl,y,30);pen(im,tl+10,y+26);xb,yb=EYES.px(-36.5,810);v,p=view(im,*keys(t,[(a,(150,232,1.10)),(s-.35,(150,232,1.12)),(s,(120,232,1.3))]));LB(v,t,a+.05,s-.04,'ONE PUPIL','GOES WIDE',p(xb,yb+20))
        else:
            tl=150+58*math.cos((t-s)*3.0);l_=cl(1-abs(tl-150)/60);f=EYER.face(open=(.97,.97),pup=(4.6+.04*math.sin(t*9),1),pale=.3,light=(round(l_,1),0));im=f.copy();torch(im,tl,EYER.px(-36.5,810)[1],74,.5);pen(im,tl+30,EYER.px(0,810)[1]+66);xb,yb=EYER.px(-36.5,810);v,p=view(im,*keys(t,[(s,(150,252,1.10)),(c['pushed'],(150,244,1.32))]));LB(v,t,s,c['pushed']-.05,'IT STAYS WIDE','',p(xb,yb+38))
        hud(v,t,a-1)
    elif t<c['dont']:
        a,n=c['pushed'],c['nerve'];D=Dt(t);u=ss(t,a+.2,n+.6);p0=max(0,1-((t*HR)%1)*4)
        im=onbg(S3.render(D+.6*p0,.25+.75*u,t),DRED);S3.artery(im,t,True);bad=u*(1+.1*p0);xn,yn=S3.nerve(im,t,-1,min(1,bad));S3.nerve(im,t,1,.0)
        k=(.5+.5*math.sin(t*7))
        for i in range(3):    # push arrows
            q=((t*1.3+i/3)%1);x,y=S3.px(-56+q*20-3*i*0,832-13*i*0-q*22);x+=(i-1)*24;y-=(i-1)*-18
            if q<.85:P=np.array([(0,-14),(9,-3),(4,-3),(4,12),(-4,12),(-4,-3),(-9,-3)],float)*1.6;an=math.radians(140);R_=np.array([[math.cos(an),-math.sin(an)],[math.sin(an),math.cos(an)]]);P=(P@R_.T+[x,y]).astype(np.int32);cv2.fillPoly(im,[P],(255,226,120));cv2.polylines(im,[P],True,(40,14,16),2)
        if t>n:cv2.circle(im,(xn,yn),int(19+3*k),(40,10,16),4);cv2.circle(im,(xn,yn),int(19+3*k),(255,80,80),2)
        v,p=view(im,*keys(t,[(a,(128,240,1.10)),(n-.1,(140,258,1.16)),(n+.5,(xn+14,yn+26,1.75)),(c['dont'],(xn+14,yn+26,1.85))]));LB(v,t,a+.05,n-.05,'THE BRAIN IS','PUSHED DOWN',p(*S3.px(-31,811)));LB(v,t,n,c['dont']-.05,'ONTO THE NERVE','THAT CLOSES IT',p(xn,yn))
        # the eye that this nerve closes
        if t>n+.1:
            f=EYER.face(open=(.97,.97),pup=(4.6,1),pale=.3);e=f[178:318:1,68:232][::2,::2] if False else cv2.resize(f[170:326,58:242],(92,78),interpolation=0);y0=int(lp(-90,84,ss(t,n+.1,n+.3)));x0=164
            if y0>0:v[y0-3:y0+81,x0-3:x0+95]=(18,16,24);v[y0-2:y0+80,x0-2:x0+94]=(224,60,70);v[y0:y0+78,x0:x0+92]=e
        hud(v,t,a-1)
    elif t<c['scan']:
        a=c['dont'];im=BEDR.copy();q=.5+.5*math.sin(t*1.7);f=BUST.face(open=(0,0),pale=.25);pasta(im,f,BUST.m,190,168,150,196+1.2*q,.92,-3,(12,8,16));e=404+7*np.sin(X_*.034+.8)+2*q;k=Y_>e;im[k]=BLK[k];im[np.abs(Y_-e)<1.6]=(150,190,196);im=(im*np.array([.62,.68,.95])).astype(np.uint8);v,p=view(im,150,250,1.12+.04*ss(t,a,c['scan']));clockf(v,VW-50,64,26,clk(t)+ (t-a)*3,t*6.28);x=card(v,t-a+.02,'SEND HIM HOME','SLEEP IT OFF',214);cross(v,t-a-1.12,*x);LB(v,t,a+1.18,c['scan']-.04,'DON\'T','')
    elif t<c['clot']:
        a=c['scan'];im=gantry(t,a);v,p=view(im,*keys(t,[(a,(150,276,1.10)),(c['clot'],(150,226,1.24))]));LB(v,t,a+.05,c['clot']-.05,'CT SCAN','NOW',None,BLU)
    elif t<c['big']:
        a,b=c['clot'],c['big'];im=ct(t,25.,ss(t,a-.02,a+.36),ss(t,a+.42,a+.85),0);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(a+.3,(150,262,1.10)),(b,(124,238,1.45))]));txt(v,(16,30),'CT HEAD',VT(32),(150,190,206));x,y=SX.rad(161,12);LB(v,t,a+.12,b-.05,'THE CLOT','LOOKS LIKE A LENS',p(x,y),GOLD);
    elif t<c['end']:
        a=c['surgeon'];im,dr=surgery(t);v,p=view(im,*keys(t,[(c['big'],(112,222,1.36)),(a+.2,(108,220,1.26)),(c['end'],(140,222,1.17))]));hud(v,t,c['big']-1);x,y=S1.rad(176,9 if t<a else 5);LB(v,t,c['big'],a-.04,'A BIG ONE?','',p(x,y),GOLD);LB(v,t,a,c['end']-.05,'THE SURGEON','LETS IT OUT',p(x,y),GRN)
    else:
        a,g,w=c['end'],c['good'],c['watch'];st=(t-a)*6.4;e=DUR-.42;f=BUST.face(open=(blink(t),)*2,smile=.8,brow=.3,gaze=(-1.5*ss(t,w,w+.3),1.5*ss(t,w,w+.3)));bob=abs(math.sin(st))*6*(1-ss(t,g,g+.3));cx=lp(150,186,ss(t,w,w+.3));sw=lp(.66,1.,ss(t,a-.5,g+.3));im=street(t,0,a,f,sw,cx+4*math.sin(st)*(1-ss(t,g,g+.3)),lp(248,296,ss(t,w,w+.3))-bob,2*math.sin(st)*(1-ss(t,g,g+.3)))
        if t>w:glowt(im,cx-84,lp(240,296,ss(t,w,w+.3))-40,t,16,.35)
        v,p=view(im,*keys(t,[(a,(150,262,1.10)),(w,(150,262,1.12)),(w+.4,(150,262,1.12))]));LB(v,t,a+.05,g-.05,'HE GOT UP','AND WALKED?',None,GRN);LB(v,t,g,w-.05,'GOOD','',None,GRN)
        if t>w-.02:
            q=t-w;k=ss(t,w,w+.18);s_=math.floor(t*4)/4;j=math.exp(-((t*4)%1)*6);clockf(v,78,int(lp(-80,106,k)),58,s_*2.2+.05*j,s_*4*.5236+.10*j,(224,60,70) if int(t*4)%2 else (150,164,172));LB(v,t,w,e-.02,'NOW WATCH','THE CLOCK')
        if t>e:
            u=ss(t,e,DUR);v2,_=view(fall(min(-.03,t-DUR)),150,262,1.12);v=mosaic(v if u<.45 else v2,1-abs(2*u-.9) if u<.95 else 0)
    return cuts(v,t,c,['walked','look','tore','now','first','minutes','then','pupil','stays','pushed','dont','scan','clot','big','end'])
BLK=np.zeros((H,W,3),np.uint8);blanket(BLK,-60,0)
if __name__=='__main__':main('epidural',frame,DUR,sys.argv)
