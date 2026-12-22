import sys;sys.path.insert(0,'/home/claude/px/vid/alcohol')
from kit import *
from face import Man,SKP
import functools,kit
_b=kit._b
noise=functools.lru_cache(64)(noise)
A_='/home/claude/px/vid/alcohol/a/'
ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BT=np.tile(B8+.5,(66,38))[:H,:W]
AMB=hx('3a1404 7a3408 b85c0c e88a18 fcb83c ffe08a fffbe0');TEA=hx('02241e 06483c 0c7a64 18ac88 48d8ae a0f6d8 f4fffa');BLU_=hx('06163a 103474 2060b8 4a94e8 9accfc f0faff');ORN=hx('3a0c02 7a2406 c04a0a f07c1c fcb050 ffe8b8')
def poly(im,pts,pal,v,ol=(20,14,24)):
    k=np.zeros(im.shape[:2],np.uint8);q=np.round(np.array(pts)).astype(np.int32);cv2.fillPoly(k,[q],1);k=k>0;im[k]=ramp(np.clip(v,0,.99)*np.ones(im.shape[:2]),hx(pal) if isinstance(pal,str) else pal,.9)[k]
    if ol:cv2.polylines(im,[q],True,ol,1)
    return k
def rect(im,x0,y0,x1,y1,pal,v,ol=(16,10,18)):return poly(im,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],pal,v,ol)
def cyl(im,x0,x1,y0,y1,pal,base=.5):
    u=(X_-(x0+x1)/2)/((x1-x0)/2+.01);return rect(im,x0,y0,x1,y1,pal,base+.34*np.exp(-((u+.42)/.28)**2)-.30*np.clip(u,0,1)-.12*np.abs(u))
# ------------------------------------------------ kitchen
WOOD='1c0c0a 36180e 562a16 7a4020 9e5a2e c07a42 dc9e62 f0c48c'
def mk_kitchen():
    g=np.exp(-(((X_-120)/120)**2+((Y_-110)/130)**2))
    im=ramp(np.clip(.16+.50*g+.05*noise(H,W,20,3),0,.99),hx('10141e 1a2430 263a44 38545a 527470 749488 9cb49c c8d0b0'),.9)
    # tiles
    v=np.zeros((H,W),bool);v[(Y_%22<1)]=True;v|=((X_+((Y_//22)%2)*17)%34<1);v&=(Y_>150)&(Y_<332);im[v]=(im[v]*.62).astype(np.uint8);hl=np.roll(v,(1,1),(0,1))&~v&(Y_>151)&(Y_<332);im[hl]=np.clip(im[hl]*1.18+6,0,255).astype(np.uint8);im[149:152]=(22,20,30);im[152]=(150,160,140)
    # window with a night city
    rect(im,196,40,284,146,'2a1a18 4a2e26 6e4836 94664a b88a66 dcb68c',.55);rect(im,203,47,277,139,'080c24 101a3e 1c2c5e 2c4480 4064a0',.18+.55*(Y_-47)/92+.05*noise(H,W,8,5));r=np.random.default_rng(4)
    for x,w,h in((204,16,40),(221,13,62),(235,18,34),(254,12,54),(267,10,44)):
        rect(im,x,138-h,x+w,138,'060814 0c1022 141a32',.4,None)
        for yy in range(141-h,136,7):
            for xx in range(x+2,x+w-2,5):
                if r.random()<.45:im[yy:yy+3,xx:xx+2]=(255,206,110)
    for i in range(14):im[int(r.integers(50,78)),int(r.integers(205,276))]=(220,230,255)
    cv2.circle(im,(262,60),7,(236,236,214),-1);cv2.circle(im,(259,58),6,(24,34,72),-1);im[91:94,203:278]=(120,82,58);im[47:140,239:242]=(120,82,58);im[146:153,190:290]=(150,108,76);im[153]=(20,14,18)
    # shelf left
    rect(im,-2,96,74,103,WOOD,.62);im[104:109,0:74]=(im[104:109,0:74]*.5).astype(np.uint8)
    for x,w,h,p in((4,15,28,'1c0a0a 4c1a16 8a3424 c05c3c e89a6c ffdcb0'),(22,12,36,'0c1c14 1c4028 386a40 60985a 98c488 dcf0c0'),(37,16,22,'1a1a22 3a3a48 646478 9494a6 c6c6d2 f4f4fa'),(56,12,31,'241a06 5a4010 98701c d0a438 f0d478 fff4c8')):cyl(im,x,x+w,95-h,95,p);rect(im,x+2,95-h-5,x+w-2,95-h,'141018 2c2430 4a3e50',.6)
    # lamp
    cv2.line(im,(96,0),(96,28),(14,10,14),2);poly(im,[(82,28),(110,28),(130,50),(62,50)],'3a1008 7a2410 b84420 e87038 ffb070',.75-.006*(X_-70));k=((X_-96)/34)**2+((Y_-50)/4)**2<1;im[k]=(255,240,190)
    k=(Y_>50)&(Y_<330)&(np.abs(X_-96)<34+(Y_-50)*.55)&(BT<.20*(1-(Y_-50)/290));im[k]=np.clip(im[k].astype(int)+np.array([60,46,18]),0,255).astype(np.uint8)
    # floor behind and in front of the table
    f=Y_>=332;im[f]=ramp(np.clip(.34-.0008*(Y_-332)+.06*noise(H,W,1,8)+.05*noise(H,W,10,9)+.08*(((X_-150)*160/np.maximum(Y_-250,20)+((Y_-332)//26)*20)//40%2),0,.99),hx('0c0a12 181420 28202e 3c3040 544456 705e6c'),.9)[f];im[331:333]=(12,8,14);im[322:331]=ramp(np.full((H,W),.3),hx('241612 3c241a 5a3828'),.9)[322:331];return im
def mk_table():
    """returns image + mask"""
    im=np.zeros((H,W,3),np.uint8);T=[(-10,322),(231,322),(244,374),(-10,374)];gr=np.sin(Y_*.95+noise(H,W,3,12,14.)*1.3)*.07+.05*noise(H,W,1.2,13,18.)+.03*noise(H,W,16,14)
    gl=.22*np.exp(-(((X_-96)/80)**2+((Y_-338)/22)**2));k1=poly(im,T,WOOD,.50+gr+gl,(14,6,8));k2=poly(im,[(-10,374),(244,374),(244,388),(-10,388)],WOOD,.26+gr,(14,6,8));im[375,0:243]=(236,190,130)
    for y in(334,350):im[y,:int(231+13*(y-322)/52)]=(im[y,:int(231+13*(y-322)/52)]*.62).astype(np.uint8)
    k3=cyl(im,222,238,388,H-1,WOOD,.36);return im,k1|k2|k3
KIT_,(TAB,TABM)=mk_kitchen(),mk_table()
def mk_glass(full=1.):
    s=np.zeros((64,48,3),np.uint8);m=np.zeros((64,48),bool);y,x=np.mgrid[0:64,0:48].astype(float);yy=(y-8)/48;hw=17-3.2*yy;u=(x-24)/hw;b=(np.abs(u)<1)&(yy>=0)&(yy<=1);bt=np.tile(B8,(8,6))
    v=.50+.36*np.exp(-((u+.55)/.16)**2)-.16*np.abs(u)**3+.10*np.exp(-((u-.6)/.1)**2);P=hx('36465a 5a7088 8aa4b8 bcd2de e6f4fa ffffff');s[b]=P[np.clip(np.floor(v*6+bt*.8),0,5).astype(int)][b]
    li=b&(yy>.30)&(yy<.92)&(np.abs(u)<.90)
    if full:
        v=.46+.36*np.exp(-((u+.5)/.2)**2)-.25*(yy-.3)+.14*np.exp(-((u-.55)/.14)**2);s[li]=AMB[np.clip(np.floor(v*7+bt*.8),0,6).astype(int)][li];s[li&(np.abs(yy-.32)<.03)]=(255,232,150)
    m=b.copy();o=cv2.dilate(b.astype(np.uint8),np.ones((3,3),np.uint8))>0;s[o&~b]=(14,16,28);m|=o;s[(np.abs(((x-24)/17)**2+((y-8)/3.2)**2-1)<.30)]=(240,250,255);m|=((x-24)/17)**2+((y-8)/3.2)**2<1.1
    return s,m
GLS=mk_glass()
def glass(im,x,y,rot=0.,sc=.92):
    """x,y = centre of the base"""
    a=math.radians(rot);cy=24*sc;put(im,GLS[0],GLS[1],x+math.sin(a)*-cy,y-math.cos(a)*cy,sc,rot)
def shards(im,q,x,y):
    """glass breaking on the floor"""
    if q<0:return
    r=np.random.default_rng(7)
    k=((X_-x)/(8+44*min(1,q*5)))**2+((Y_-y-4)/(3+8*min(1,q*5)))**2+.25*noise(H,W,3,31)<1;im[k]=ramp(np.clip(.42+.1*noise(H,W,4,5)-.01*(Y_-y),0,.99),AMB,.9)[k]
    for i in range(54):
        a=r.uniform(-3.05,-.09);v=r.uniform(60,250);dr=r.uniform(.25,.6);p=min(q,dr);px=x+math.cos(a)*v*p;py=y+math.sin(a)*v*p*1.0+430*p*p;fl=y+r.uniform(-5,16);py=min(py,fl);s=r.uniform(2.5,8);ro=r.uniform(0,6)+(p*14)
        if i%3==0:
            if q<dr:_b(im,px,py,max(1,int(s*.45)),AMB,(60,20,4))
            continue
        Q=np.array([(px+s*math.cos(ro),py+s*math.sin(ro)*.8),(px+s*.8*math.cos(ro+2.2),py+s*.8*math.sin(ro+2.2)*.8),(px+s*.7*math.cos(ro+4),py+s*.7*math.sin(ro+4)*.8)],np.int32);cv2.fillPoly(im,[Q],[(196,224,236),(236,250,255),(130,166,190)][i%3]);cv2.polylines(im,[Q],True,(24,34,50),1)
    if q<.13:
        P=[]
        for i in range(18):a=i*math.pi/9;R=(52 if i%2==0 else 20)*(1.1-q*3);P.append((x+R*math.cos(a),y+R*math.sin(a)*.8))
        P=np.array(P,np.int32);cv2.fillPoly(im,[P],(255,226,130));cv2.fillPoly(im,[((P-[int(x),int(y)])*.55+[int(x),int(y)]).astype(np.int32)],(255,255,244))
# ------------------------------------------------ brain tissue + neurons
def mk_net():
    im=ramp(np.clip(.22+.10*noise(H,W,24,3)+.05*noise(H,W,3,4),0,.99),hx('0a0716 130d28 1e153c 2b1f52 3b2c68 4e3c80'),.9);r=np.random.default_rng(11);S_=[];E_=[]
    for i in range(160):   # faint far fibres
        x,y=r.uniform(-20,W+20),r.uniform(-20,H+20);a=r.uniform(0,6.28);p=bez([(x,y),(x+40*math.cos(a),y+40*math.sin(a)),(x+80*math.cos(a+.6),y+80*math.sin(a+.6))],10).astype(np.int32);cv2.polylines(im,[p],False,(52,36,86) if i%2 else (34,24,64),1)
    pts=[(62,96),(196,70),(262,168),(130,190),(40,262),(214,286),(120,346),(268,390),(48,424),(186,452),(290,60),(150,20),(10,170),(110,500),(250,500)]
    nb=[]
    for i,a in enumerate(pts):
        d=sorted((math.dist(a,b),j) for j,b in enumerate(pts) if j!=i)[:3]
        for _,j in d:
            if (j,i) not in nb:nb.append((i,j))
    for i,j in nb:
        a,b=np.array(pts[i],float),np.array(pts[j],float);n=np.array([-(b-a)[1],(b-a)[0]])*r.uniform(-.28,.28);E_.append((bez([a,a+(b-a)*.33+n,a+(b-a)*.66-n*.6,b],26),i,j))
    D=[]
    for i,p in enumerate(pts):
        for k in range(8):
            a=k*6.28/8+r.uniform(-.3,.3);L=r.uniform(24,52);q=[np.array(p,float)]
            for s in range(6):a+=r.uniform(-.35,.35);q.append(q[-1]+L/6*np.array([math.cos(a),math.sin(a)]))
            D.append((np.array(q),i));
            for b in(3,4):aa=a+r.choice([-1,1])*r.uniform(.5,1.);D.append((np.array([q[b],q[b]+.3*L*np.array([math.cos(aa),math.sin(aa)])]),i))
    for off,c,dw in((0,(10,6,20),3),(0,(96,72,150),1),(-1,(160,130,210),-1)):
        for q,i in D:
            for s in range(len(q)-1):w=max(1,int(3.2-s*.6 if len(q)>2 else 1.2)+(dw+1)//2);cv2.line(im,tuple(np.round(q[s]+off).astype(int)),tuple(np.round(q[s+1]+off).astype(int)),c,w) if dw>=0 or s<2 else None
        for q,i,j in E_:
            if dw>=0:cv2.polylines(im,[np.round(q+off).astype(np.int32)],False,c,3+dw)
    for q,i,j in E_:   # myelin beads
        for s in range(2,24,3):cv2.circle(im,tuple(np.round(q[s]).astype(int)),4,(10,6,20),-1);cv2.circle(im,tuple(np.round(q[s]).astype(int)),3,(150,120,196),-1);im[int(np.clip(q[s][1]-1,0,H-1)),int(np.clip(q[s][0]-1,0,W-1))]=(230,214,250)
    PN=hx('1a1036 34205e 543a8c 7a5cb8 a488da d2bcf4 fbf4ff')
    for i,p in enumerate(pts):M.blob(im,p[0],p[1],17,15,PN,(10,6,20),i);cv2.circle(im,p,6,(40,20,70),-1);cv2.circle(im,p,5,(96,60,150),-1);cv2.circle(im,(p[0]-1,p[1]-2),2,(196,160,236),-1)
    return im,pts,E_,D
NET,NP,NE,ND=mk_net();_nbk=[[(q,i) for q,i in ND if i==k] for k in range(len(NP))]
def net(t,act):
    """act 0..1: how many cells fire"""
    im=NET.copy();rate=.5+4.2*act**1.6
    for e,(q,i,j) in enumerate(NE):
        for w in range(1+int(act*3)):
            p=(t*rate*(.6+.1*(e%5))+e*.37+w/3)%1.6
            if p<1 and (act>.45 or (e*7+int(t*rate))%5<2+6*act):
                n=int(p*25);c=(255,150,60) if act>.62 else (120,220,255);s=q[max(0,n-4):n+1].astype(np.int32)
                if len(s)>1:cv2.polylines(im,[s],False,c,3)
                cv2.circle(im,tuple(s[-1]),4,c,-1);cv2.circle(im,tuple(s[-1]),2,(255,250,230),-1)
    for k,p in enumerate(NP):
        ph=(t*rate*.8+k*.618)%1
        if ph<.12+.5*act:
            c=(255,120,40) if act>.62 else (90,190,250);f=1-ph/(.12+.5*act);g=np.hypot(X_-p[0],Y_-p[1]);z=(g<34)&(BT<f*(1-g/34)*1.1);im[z]=np.clip(im[z]*.45+np.array(c)*.62,0,255).astype(np.uint8)
            if act>.5:
                for q,_ in _nbk[k]:cv2.polylines(im,[q.astype(np.int32)],False,(255,206,120) if act>.62 else (170,230,255),1)
    return im
# ------------------------------------------------ footwell in the brain
PED={k:ld(k) for k in('brake','weak','acc')}
def mk_well():
    im=(NET*.70).astype(np.uint8);x0,x1,y0,y1=12,288,96,402
    im[y0+7:y1+9,x0+5:x1+7]=(im[y0+7:y1+9,x0+5:x1+7]*.3).astype(np.uint8)
    v=.36+.10*noise(H,W,20,8)+.035*noise(H,W,.8,9,6.)-.0007*(X_-60)-.0006*(Y_-120)+.20*np.exp(-(((X_-80)/90)**2+((Y_-150)/70)**2));P='0a0e18 131a28 1e2839 2b384b 3b4b60 50637a 6c8096 8ea0b2'
    k=rect(im,x0,y0,x1,y1,P,v);im[y0+1:y0+3,x0+1:x1]=(140,158,176);im[y0+1:y1,x0+1:x0+3]=(120,138,158);im[y1-3:y1,x0+1:x1]=(12,16,26)
    fl=rect(im,x0+3,338,x1-2,y1-3,P,.24+.05*noise(H,W,3,5)+.10*(((X_+Y_)%16<3)|((X_-Y_)%16<3)));im[336:339,x0+3:x1-2]=(10,12,20);im[339,x0+3:x1-2]=(110,128,146)
    im[y0+8:y1-6,149:152]=(12,16,26);im[y0+8:y1-6,152]=(100,118,138)
    for x in list(range(x0+10,x1,38)):
        for y in(y0+10,y1-11):cv2.circle(im,(x,y),4,(10,12,20),-1);cv2.circle(im,(x,y),3,(116,134,150),-1);im[y-2:y,x-2:x]=(222,234,240)
    # nerve cables leaving the panel
    CB=[]
    for x,c,c2,ex in((70,(24,72,150),(110,180,250),20),(92,(24,72,150),(110,180,250),96),(206,(150,60,14),(252,166,80),188),(228,(150,60,14),(252,166,80),290)):
        q=bez([(x,y0+4),(x,y0-34),(ex,60),(ex,-8)],24);Q=[np.round(q).astype(np.int32)];cv2.polylines(im,Q,False,(8,8,18),12);cv2.polylines(im,Q,False,c,9);cv2.polylines(im,[Q[0]-[2,1]],False,c2,2);CB.append(q);rect(im,x-9,y0-4,x+9,y0+8,P,.72)
    return im,CB
WELL,CAB=mk_well()
def pedal(im,kind,k,x,y,sc=1.,sh=(0,0)):
    """returns pad centre and phase"""
    d=PED[kind][int(round(cl(k)*7))];m=d['m'];z=np.zeros((H,W),bool);A=cv2.getRotationMatrix2D((100,150),0,sc);A[0,2]+=x-100+7;A[1,2]+=y-150+6;z=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[z]=(im[z]*.45).astype(np.uint8)
    put(im,d['im'],m,x+sh[0],y+sh[1],sc);return x+(d['top'][0]-100)*sc+sh[0],y+(d['top'][1]-150)*sc+sh[1]
r_=np.random.default_rng(3);SL=[(-46+18.5*i+(4 if j%2 else 0),-23+13*j+2.0*i*.45) for j in range(4) for i in range(6)];r_.shuffle(SL)
def pile(im,cx,cy,t,t0,n,pal,line,w=1.,t1=None,r=8,dt=.045):
    """beads rain down on a pad and stay; from t1 they float off"""
    for i in range(n):
        a=t0+i*dt;x,y=SL[i%24];x=x*w+(i//24)*5;y=y*w-(i//24)*7
        if t<a-.28:continue
        X,Y=cx+x,cy+y
        if t<a:q=(t-a+.28)/.28;Y=lp(-20,Y,q*q);X+=(1-q)*(18*math.sin(i*2.1))
        if t1 is not None:
            b=t1+((i*7)%n)*.016
            if t>b:q=t-b;Y-=620*q*q;X+=26*math.sin(i*2.4)*q*3
        if Y>-14:_b(im,X,Y,r,pal,line)
def cablepulse(im,t,which,rate):
    for c in((0,1) if which=='b' else (2,3)):
        for j in range(3):
            p=(t*rate+j/3+c*.2)%1;n=int(p*23);x,y=CAB[c][n].astype(int);cv2.circle(im,(int(x),int(y)),5,(190,226,255) if which=='b' else (255,220,150),-1);cv2.circle(im,(int(x),int(y)),2,(255,255,255),-1)
# ------------------------------------------------ membrane with doors
DB,DO,DG=ld('dblue'),ld('dor'),ld('dgrey');MY=262
def mk_mem():
    o=ramp(np.clip(.34+.13*noise(H,W,24,21)+.05*noise(H,W,4,22)+.14*(1-Y_/H),0,.99),hx('061420 0a2432 103a4a 185264 266e7e 3c8c98'),.9)
    r=np.random.default_rng(5)
    i_=ramp(np.clip(.30+.13*noise(H,W,18,23)+.07*noise(H,W,3,24),0,.99),hx('1c0818 34102a 501c3e 702c50 924462 b46476'),.9)
    for j in range(26):
        x,y=r.uniform(0,W),r.uniform(MY+60,H);a=r.uniform(-.5,.5);p=bez([(x-50,y),(x-10,y+26*a),(x+20,y-22*a),(x+60,y+10*a)],14).astype(np.int32);cv2.polylines(i_,[p],False,(40,12,34),4);cv2.polylines(i_,[p],False,(150,84,104),1)
    k=Y_>MY;o[k]=i_[k]
    LP=hx('2a1c06 5e4210 9c7420 d4a640 f4d47c fff6d0')
    for x in range(-4,W+8,5):
        for y0,y1 in((MY-13,MY-2),(MY+13,MY+2)):cv2.line(o,(x,y0),(x+int(1.5*math.sin(x)),y1),(84,52,30),2);cv2.line(o,(x,y0),(x+int(1.5*math.sin(x)),y1),(176,122,66),1)
    for row,dy in((0,-26),(1,-20),(2,-14)):
        for x in range(-6+4*(row%2),W+10,9):_b(o,x,MY+dy,5,LP,(40,24,6))
    for x in range(-6,W+10,9):_b(o,x,MY+15,5,LP,(40,24,6))
    return o
MEM=mk_mem()
SLOT=[(34,'B'),(80,'O'),(127,'B'),(173,'B'),(219,'O'),(266,'B')]
def membrane(t,wk,bl,act,alc=1.):
    """wk 0..1 brake doors fail; bl 0..1 new accelerator doors"""
    im=MEM.copy();pu=.5+.5*math.sin(t*9)
    if act>.3:
        g=(Y_>MY+20)&(BT<(act-.3)*.7*(1-(Y_-MY)/300)*(.7+.3*pu));im[g]=np.clip(im[g]*.6+np.array([255,140,70])*.36,0,255).astype(np.uint8)
    def drift(n,pal,line,seed,y0,y1,r):
        R=np.random.default_rng(seed)
        for i in range(n):x=(R.uniform(0,W)+t*R.uniform(-14,14)+6*math.sin(t*2+i))%W;y=lp(y0,y1,R.uniform())+5*math.sin(t*1.7+i*2);_b(im,x,y,r,pal,line)
    drift(16,BLU_,(4,10,30),1,60,MY-60,4);drift(16,ORN,(40,10,2),2,70,MY-60,4);drift(5,BLU_,(4,10,30),3,MY+60,470,4);drift(6+int(8*act),ORN,(40,10,2),4,MY+60,470,4)
    for s,(x,k) in enumerate(SLOT):
        go=k=='B' and s in(2,5);dull=k=='B' and s==0
        if k=='B':
            u=ss(wk,.15+.2*(s==5),.65+.2*(s==5)) if go else 0
            if u<1:
                op=int(round(4*(.5+.5*math.sin(t*4+s))))*(1-(wk if dull else 0)*.0);o_=DB[int(op)] if not(dull and wk>.3) else DG[0]
                if u>0:o_=DG[0]
                put(im,o_['im'],o_['m'],x,MY-4+u*70,1,18*u,1-u*.9)
                if alc>0 and u<.1 and not(dull and wk>.6):_b(im,x-9,MY-44+2*math.sin(t*5+s),7,AMB,(60,20,4));_b(im,x+9,MY-42+2*math.sin(t*5+s+1),7,AMB,(60,20,4))
                if o_ is not DG[0]:
                    p=(t*1.5+s*.3)%1;_b(im,x,lp(MY-50,MY+80,p),4,BLU_,(4,10,30)) if (p<.3 or p>.62) else 0
        n=0
        if k=='O':n=1
        elif go:n=cl((bl-(.0 if s==2 else .4))/.4)
        if n>0:
            e=1+.30*math.sin(math.pi*min(1,n))*(n<1);op=int(round(4*(.5+.5*math.sin(t*(4+7*act)+s*1.3))));o_=DO[op];put(im,o_['im'],o_['m'],x,lp(MY-90,MY-4,ss(n,0,.6)),e,0,min(1,n*2))
            if n>=1:
                for j in range(1+int(act*2)):
                    p=(t*(1.4+act)+s*.27+j*.5)%1;_b(im,x+3*math.sin(p*9),lp(MY-54,MY+110,p),4,ORN,(40,10,2)) if (p<.25 or p>.52) else 0
            elif n>.4:cv2.circle(im,(x,MY-4),int(20+50*n),(255,214,130),2)
    return im
# ------------------------------------------------ bed from above
def mk_bed(pal='38344c 585272 80799c aca6c2 d2cede f0eef6'):
    im=ramp(np.clip(.30+.05*noise(H,W,1,3)+.03*np.sin(X_*.5),0,.99),hx('140c10 26161a 3e2426 5a3634 784c44'),.9)
    k=(X_>14)&(X_<286)&(Y_>30);f=.52+.09*np.sin((X_*.7+Y_*.4)*.07+noise(H,W,16,4)*1.7)-.0008*(X_-150)+.05*noise(H,W,6,6);im[(X_>10)&(X_<292)&(Y_>26)]=(12,8,16);im[k]=ramp(np.clip(f,0,.99),hx(pal),.9)[k]
    k=(Y_<30)&(X_>8)&(X_<292);im[k]=ramp(np.clip(.5+.06*noise(H,W,3,8,12.)-.01*(Y_-10),0,.99),hx(WOOD),.9)[k];im[29:32,8:292]=(14,6,8)
    q=((X_-150)/104)**4+((Y_-118)/72)**4;im[((X_-154)/108)**4+((Y_-125)/75)**4<1]=(30,24,44);pi=q<1;fl=.66-.0014*(X_-150)-.0016*(Y_-118)+.08*np.sin((X_*.5+Y_)*.09+noise(H,W,14,4)*1.6)-.32*np.exp(-(((X_-150)/62)**2+((Y_-130)/62)**2)*1.1);im[pi]=ramp(np.clip(fl,0,.99),hx('4a4460 7a7494 a8a2bc d0ccdc ecebf2 ffffff'),.9)[pi];im[(q>1)&(q<1.07)]=(60,52,78);return im
BED=mk_bed();_bw=.10*np.sin(X_*.11-Y_*.05)+.12*np.sin(X_*.045+Y_*.03+noise(H,W,26,9)*1.3)
_st=((np.abs((X_+10*np.sin(Y_*.02))%62-31)<5)).astype(float)
BLK=ramp(np.clip(.52+_bw-.0008*(X_-150)-.16*_st,0,.99),hx('0c1c3c 17305c 26487e 3c669e 5c88bc 8cb0d6 c4daee'),.9)
def blanket(im,y0,t,br=1.):
    e=y0+6*np.sin(X_*.034+.8)+br*1.6*math.sin(t*2.2)+5*np.exp(-((X_-150)/70)**2)*-1;k=(Y_>e)&(X_>2)&(X_<298);im[(Y_>e-3)&(Y_<=e)&(X_>2)&(X_<298)]=(16,12,28);im[k]=BLK[k];k=(Y_>e)&(Y_<e+15)&(X_>2)&(X_<298);v=.72+_bw*.8-.03*(Y_-e);im[k]=ramp(np.clip(v,0,.99),hx('4a5a7c 8496b4 b8c6da dfe8f2 ffffff'),.9)[k];k=(np.abs(Y_-e-15)<1)&(X_>2)&(X_<298);im[k]=(18,26,48)
def bug(im,x,y,a,ph,s=1.,al=1.):
    """a beetle: a = heading"""
    if al<1 and (int(x*3+ph*10)%7)/7>al:return
    c,sn=math.cos(a),math.sin(a);P=lambda u,v:(int(round(x+(u*c-v*sn)*s)),int(round(y+(u*sn+v*c)*s)))
    for i,u in enumerate((4,0,-4)):
        for sd in(-1,1):
            w=1.8*math.sin(ph*9+i*2.1+(0 if sd>0 else 3.1));k=P(u+w*.6+(2-i*2)*.6,sd*6);f=P(u+w+(2-i*2)*1.4,sd*9.5);cv2.line(im,P(u,sd*2),k,(20,8,10),1);cv2.line(im,k,f,(20,8,10),1)
    for sd in(-1,1):cv2.line(im,P(8,sd*1),P(12.5,sd*4),(20,8,10),1)
    an=math.degrees(a)
    cv2.ellipse(im,(int(x)+2,int(y)+3),(int(9*s),int(6*s)),an,0,360,(60,50,70),-1)if False else None
    cv2.ellipse(im,(int(x),int(y)),(int(8*s),int(5*s)),an,0,360,(14,6,10),-1);cv2.ellipse(im,P(-1.2,0),(int(6*s),int(3.6*s)),an,0,360,(92,30,24),-1);cv2.line(im,P(5,0),P(-7,0),(14,6,10),1);cv2.circle(im,P(6.4,0),max(1,int(2.4*s)),(34,14,16),-1);h=P(-1.5,-1.8);cv2.circle(im,h,1,(226,130,96),-1)
# ------------------------------------------------ ward with a drip
def mk_ward():
    im=ramp(np.clip(.40+.05*noise(H,W,22,31)-.0006*Y_+.20*np.exp(-(((X_-80)/110)**2+((Y_-150)/140)**2)),0,.99),hx('0c1c26 14303c 1e4854 2e6470 48848c 70a6a8 a4cac6'),.9)
    im[0:H,(np.arange(W)%50)==0]=(24,56,66);k=(Y_>290);im[k]=ramp(np.clip(.35+.05*noise(H,W,3,5)-.001*(Y_-330),0,.99),hx('0a1620 12242e 1c3640 2a4c56'),.9)[k];im[286:291]=(16,32,40)
    k=Y_>324;v=.72+.10*np.sin(X_*.05+Y_*.06+noise(H,W,20,3)*1.4)-.0010*(X_-100)-.001*(Y_-324);im[k]=ramp(np.clip(v,0,.99),hx('4c6474 7c96a6 acc2ce d6e4ea f4fafc'),.9)[k];im[322:325]=(18,26,36)
    cyl(im,146,152,60,324,'2a343e 58666f 8c9aa2 c2ccd2 f4f8fa');rect(im,72,56,226,62,'2a343e 58666f 8c9aa2 c2ccd2 f4f8fa',.7);
    for x in(88,212):cv2.line(im,(x,62),(x,74),(200,210,216),2)
    return im
WARD=mk_ward()
