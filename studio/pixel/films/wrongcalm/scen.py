import sys;sys.path.insert(0,'/home/claude/px/vid/wrongcalm');sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
from w_face import Man
_BC={}
def _b(im,x,y,r,p,l):
    r=max(1,int(round(r)));k=(r,p[2].tobytes(),tuple(l))
    if k not in _BC:c=np.zeros((H,W,3),np.uint8);c[:]=(1,2,3);kit._b(c,40,40,r,p,l);c=c[40-r-3:40+r+4,40-r-3:40+r+4].copy();_BC[k]=(c,(c!=(1,2,3)).any(-1))
    c,m=_BC[k];n=r+3;x0,y0=int(round(x))-n,int(round(y))-n;h,w=m.shape;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return
    m=m[Y0-y0:Y1-y0,X0-x0:X1-x0];im[Y0:Y1,X0:X1][m]=c[Y0-y0:Y1-y0,X0-x0:X1-x0][m]
D_='/home/claude/px/vid/wrongcalm/a/'
ld=lambda n:pickle.load(open(D_+n+'.pkl','rb'))
BT=np.tile(B8+.5,(66,38))[:H,:W];K3=np.ones((3,3),np.uint8);OL=np.array([14,8,16],np.uint8)
AMB=hx('3a1404 7a3408 b85c0c e88a18 fcb83c ffe08a fffbe0');GRNP=hx('02241a 063c2c 0c6a4c 18a070 46d0a0 a0f4d4 f4fffa');GRYP=hx('10141a 2c343e 525e6c 7e8c9c a8b6c4 d6e0e8 ffffff')
def poly(im,pts,pal,v,ol=(16,10,20)):
    k=np.zeros(im.shape[:2],np.uint8);q=np.round(np.array(pts)).astype(np.int32);cv2.fillPoly(k,[q],1);k=k>0;im[k]=ramp(np.clip(v,0,.99)*np.ones(im.shape[:2]),hx(pal) if isinstance(pal,str) else pal,.9)[k]
    if ol:cv2.polylines(im,[q],True,ol,1)
    return k
def rect(im,x0,y0,x1,y1,pal,v,ol=(16,10,20)):return poly(im,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],pal,v,ol)
def oput(im,a,m,x,y,sc=1.,rot=0,al=None):
    """paste with a dark outline"""
    m2=np.pad(m,2);a2=np.pad(a,((2,2),(2,2),(0,0)));o=cv2.dilate(m2.astype(np.uint8),K3)>0;b=np.zeros_like(a2)+OL;b[m2]=a2[m2];return put(im,b,o,x,y,sc,rot,al)
# ------------------------------------------------ plasma: the storm inside the cell
P1=[noise(1040,300,s,40+s,1.) for s in(26,11,5)];_pc=hx('04101c 08202e 0c3240 124854 1a626a 2c8084 54a6a4 9ad0c8');_ps=hx('1a0420 3e0830 74103c b02038 e44a28 fc8a2c ffcc5c fff6c8')
def plasma(t,l,y0=0,y1=H):
    """t time, l 0 calm .. 1 storm; returns rows y0..y1"""
    h=y1-y0;s=.4+1.9*l;f=lambda n,vy,vx:np.roll(P1[n][(lambda o:slice(o,o+h))(int(t*vy*s)%520)],int(t*vx*s),1)
    a=f(0,46,18)+.55*f(1,-0+90,-34);v=np.where(np.abs(a)<.0,0,1-np.abs(a)*.9);v=np.clip(v,0,1)**2*(.35+.5*l)+.16+.05*f(2,130,20)+.10*l*math.sin(t*23)*(l>.6)
    b=BT[y0:y1];c=np.clip(np.floor(np.clip(v,0,.99)*8+(b-.5)*.9),0,7).astype(int);q=np.clip(l*1.25-.12+.22*f(1,40,10),0,1)>b;return np.where(q[...,None],_ps[c],_pc[c])
def bolts(im,t,l,y0,y1,x0=0,x1=W,n=7):
    r=np.random.default_rng(int(t*9))
    for i in range(int(round(n*max(0,l-.25)))):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1);a=r.uniform(0,6.28);q=[(x,y)]
        for s in range(9):a+=r.normal(0,.7);x+=13*math.cos(a);y+=11*math.sin(a);q.append((x,y))
        q=np.array(q);q[:,1]=np.clip(q[:,1],y0,y1);q[:,0]=np.clip(q[:,0],x0,x1);q=[q.astype(np.int32)];cv2.polylines(im,q,False,(196,40,120),6);cv2.polylines(im,q,False,(255,190,90),3);cv2.polylines(im,q,False,(255,255,240),1)
def sparks(im,t,l,x0,x1,yb,yt,n=36):
    for i in range(int(n*l)):
        r=np.random.default_rng(i+90);p=(t*r.uniform(.5,1.3)+r.uniform())%1;x=r.uniform(x0,x1)+9*math.sin(t*6+i);y=yb+(yt-yb)*p;cv2.circle(im,(int(x),int(y)),2 if p<.5 else 1,(255,226,130) if p<.4 else (255,140,50) if p<.75 else (170,40,50),-1)
# ------------------------------------------------ the membrane with two switches
MY=262
def mk_mem():
    o=ramp(np.clip(.30+.12*noise(H,W,26,21)+.05*noise(H,W,4,22)+.22*np.exp(-(((X_-90)/120)**2+((Y_-60)/110)**2)),0,.99),hx('070c22 0d1836 16284e 213c68 305482 48709c 6e94b6'),.9);r=np.random.default_rng(5)
    for i in range(26):
        x,y=r.uniform(-10,W),r.uniform(20,210);q=bez([(x,y),(x+20,y-14),(x+44,y+12),(x+70,y-4)],14).astype(np.int32);cv2.polylines(o,[q],False,(16,28,58),3);cv2.polylines(o,[q-[0,1]],False,(56,88,130),1)
    m=np.zeros((H,W),bool);b=o.copy();LP=hx('2a0a1a 661a34 a83a4c dc6c60 f8a884 ffe0c0')
    for x in range(-4,W+8,5):
        for y0,y1 in((MY-20,MY-2),(MY+22,MY+3)):cv2.line(b,(x,y0),(x+int(2*math.sin(x*1.3)),y1),(58,18,42),3);cv2.line(b,(x,y0),(x+int(2*math.sin(x*1.3)),y1),(206,120,120),1)
    m[MY-22:MY+24]=True;b[MY-20:MY+22][(b[MY-20:MY+22]==o[MY-20:MY+22]).all(-1)]=(40,14,36)
    for row,dy,off in((0,-34,0),(1,-27,5),(2,-20,0)):
        for x in range(-6+off,W+10,11):_b(b,x,MY+dy,6,LP,(34,8,22));cv2.circle(k_:=np.zeros((H,W),np.uint8),(x,MY+dy),7,1,-1);m|=k_>0
    for x in range(-6,W+10,11):_b(b,x,MY+24,6,LP,(34,8,22));cv2.circle(k_:=np.zeros((H,W),np.uint8),(x,MY+24),7,1,-1);m|=k_>0
    return o,b,m
EXO,MEMB,MEMM=mk_mem();SW=ld('sw');CX=dict(calm=(90,236),other=(214,240))
def ghostfloat(im,t):
    for i in range(16):
        r=np.random.default_rng(i+7);x=(r.uniform(0,W)+t*r.uniform(-16,16))%W;y=r.uniform(20,205)+6*math.sin(t*1.6+i);_b(im,x,y,3,hx('122046 2c4a86 5c88c4 b4d4f4'),(8,12,30))
def cube(im,x,y,r,pal=GRYP,ol=(8,10,14)):
    x,y=int(round(x)),int(round(y));h=int(r*.55);top=np.array([(x,y-r-h//2),(x+r,y-r//2-h//2),(x,y-h//2),(x-r,y-r//2-h//2)]);cv2.fillPoly(im,[top],tuple(int(q) for q in pal[5]));L=np.array([(x-r,y-r//2-h//2),(x,y-h//2),(x,y+r-1),(x-r,y+r//2-1)]);R=np.array([(x+r,y-r//2-h//2),(x,y-h//2),(x,y+r-1),(x+r,y+r//2-1)]);cv2.fillPoly(im,[L],tuple(int(q) for q in pal[4]));cv2.fillPoly(im,[R],tuple(int(q) for q in pal[2]))
    for q in(top,L,R):cv2.polylines(im,[q],True,ol,1)
    im[np.clip(y-h//2-r//2,0,H-1),np.clip(x-r//3,0,W-1)]=(255,255,255)
SLc=[(-38,-9),(-19,-14),(2,-16),(22,-13),(40,-8),(-29,1),(-9,-1),(12,-1),(31,1),(-20,-26),(1,-28),(21,-25),(-10,-12),(11,-13)]
SLo=[(-33,-8),(-11,-9),(11,-9),(33,-8),(-22,0),(0,1),(22,0),(-22,-20),(0,-21),(22,-20)]
def switch(im,kind,k,t,beads=(),sh=(0,0)):
    """k 0 up..1 pressed. beads: (pal|'cube', t0, t1|None, n)"""
    f=SW[kind][int(round(cl(k)*6))];x,y=CX[kind];x+=sh[0];y+=sh[1];M_=oput(im,f[0],f[1],x,y);cx,cy=x+f[2][0],y+f[2][1];any_=False
    for pal,t0,t1,n in beads:
        S=SLo if isinstance(pal,str) else SLc
        for i in range(min(n,len(S))):
            a=t0+i*.045
            if t<a-.30:continue
            bx,by=cx+S[i][0],cy-12+S[i][1]
            if t<a:q=(t-a+.30)/.30;by=lp(-30,by,q*q);bx+=(1-q)*26*math.sin(i*2.1)
            else:q=t-a;by-=5*math.exp(-q*9)*abs(math.sin(q*22))
            if t1 is not None:
                b=t1+((i*5)%n)*.03
                if t>b:q=t-b;by-=60*q+420*q*q;bx+=34*math.sin(i*2.4)*q*3
            if by<-20:continue
            any_=True
            if isinstance(pal,str):cube(im,bx,by,10)
            else:_b(im,bx,by,9,pal,tuple(int(z)//2 for z in pal[0]))
    if any_:   # front lip of the cup goes back over the beads
        if kind=='calm':rim=cy-23+18*np.sqrt(np.clip(1-((X_-cx)/65)**2,0,1));z=M_&(np.abs(X_-cx)<65)&(Y_>rim)&(Y_<cy+40)
        else:z=M_&(np.abs(X_-cx)<54)&(Y_>cy-7)&(Y_<cy+40)
        A=np.float32([[1,0,x-f[1].shape[1]/2],[0,1,y-f[1].shape[0]/2]]);aa=cv2.warpAffine(f[0],A,(W,H),flags=0);mm=cv2.warpAffine(f[1].astype(np.uint8),A,(W,H),flags=0)>0;z&=mm;im[z]=aa[z]
    return cx,cy
def plate(im,x,y,s,on,col):
    w=len(s)*11+34;rect(im,x-w//2,y,x+w//2,y+26,'2a3040 4a5468 707c90 9ca8b8 ccd6e0 f4f8fc',.62-.004*(X_-x)-.008*(Y_-y));im[y+1:y+2,x-w//2+2:x+w//2-2]=(255,255,255);cv2.circle(im,(x-w//2+11,y+13),6,(16,14,24),-1);cv2.circle(im,(x-w//2+11,y+13),4,col if on else (70,30,36),-1);im[y+11:y+13,x-w//2+9:x-w//2+11]=(255,255,255) if on else (150,90,96)
    txt(im,(x+9,y+13),s,VT(32),(20,18,30),'mm')
def inside(t,l,calm=0.,other=0.,bc=(),bo=(),lit=(0,0),shk=0.):
    im=EXO.copy();ghostfloat(im,t);y0=MY+16;im[y0:]=plasma(t,l,y0,H);bolts(im,t,l,y0+34,H-6);sparks(im,t,l*.8,0,W,H-20,MY+40);im[MEMM]=MEMB[MEMM]
    if l>.5:
        z=(Y_>MY-34)&(Y_<MY+30)&MEMM&(BT<(l-.5)*.8*(.6+.4*math.sin(t*21)));im[z]=np.clip(im[z]*.7+np.array([255,120,40])*.32,0,255).astype(np.uint8)
    j=(1.4*shk*math.sin(t*61),1.2*shk*math.cos(t*53));p1=switch(im,'other',other,t,bo,j);p0=switch(im,'calm',calm,t,bc,j)
    plate(im,CX['calm'][0],298,'CALM',lit[0],(70,240,150));plate(im,CX['other'][0]+2,298,'OTHER',lit[1],(236,120,255));return im,p0,p1
# ------------------------------------------------ neurons
def mk_cells():
    im=ramp(np.clip(.26+.11*noise(H,W,24,3)+.05*noise(H,W,3,4),0,.99),hx('050a1a 0a142c 10203e 183050 224464 34607e'),.9);r=np.random.default_rng(12);pts=[(84,120),(226,196),(74,300),(212,392),(284,60),(22,452)];AX=[];BR=[]
    for i,p in enumerate(pts):
        for k in range(7):
            a=k*6.283/7+.4*i+r.uniform(-.25,.25);L=r.uniform(56,92);w=8.;q=np.array(p,float);S=[]
            def grow(q,a,L,w,d):
                n=int(L/3)
                for s in range(n):
                    a+=r.normal(0,.10);q=q+3*np.array([math.cos(a),math.sin(a)]);S.append((q[0],q[1],max(1,w*(1-.75*s/n))))
                    if d<2 and s==int(n*.55):
                        for sg in(-1,1):grow(q.copy(),a+sg*r.uniform(.45,.8),L*.5,w*.55,d+1)
            grow(q,a,L,w,0);BR.append((i,S))
    for i,j in((0,1),(1,2),(2,3),(0,2),(1,3),(4,1),(5,2),(5,3)):
        a,b=np.array(pts[i],float),np.array(pts[j],float);n=np.array([-(b-a)[1],(b-a)[0]])*r.uniform(-.3,.3);AX.append((bez([a,a+(b-a)*.33+n,a+(b-a)*.7-n*.7,b],40),i,j))
    for q,i,j in AX:
        Q=[np.round(q).astype(np.int32)];cv2.polylines(im,Q,False,(6,6,18),8);cv2.polylines(im,Q,False,(120,96,60),5);cv2.polylines(im,[Q[0]-[1,1]],False,(214,190,130),2)
        for s in range(3,38,5):cv2.circle(im,tuple(Q[0][s]),4,(60,44,34),-1)
    PN=hx('06182c 0c3048 145068 207888 3aa4ac 7cd0cc d4f6ec')
    for off,(dw,sel) in enumerate(((2,(4,10,22)),(0,None),(-1,1))):
        for i,S in BR:
            for x,y,w in S:
                if off==0:cv2.circle(im,(int(x),int(y)),int(w)+1,sel,-1)
                elif off==1:cv2.circle(im,(int(x),int(y)),int(w),tuple(int(z) for z in PN[3]),-1)
                elif w>1.6:cv2.circle(im,(int(x-w*.3),int(y-w*.35)),max(0,int(w*.45)),tuple(int(z) for z in PN[4 if w<5 else 5]),-1)
    for i,p in enumerate(pts):
        M.blob(im,p[0],p[1],24,22,PN,(4,10,22),i,rot=.4*i) if False else M.blob(im,p[0],p[1],24,22,PN,(4,10,22),i);cv2.circle(im,p,10,(10,40,60),-1);cv2.circle(im,p,9,(30,110,130),-1);cv2.circle(im,(p[0]-3,p[1]-3),4,(150,230,226),-1)
    M_=[]
    for i,p in enumerate(pts):
        k=np.zeros((H,W),np.uint8);cv2.circle(k,p,24,1,-1)
        for j,S in BR:
            if j==i:
                for x,y,w in S:cv2.circle(k,(int(x),int(y)),int(w),1,-1)
        M_.append(k>0)
    return im,pts,AX,M_
CELL,CP,CAX,CM=mk_cells();_hot=hx('4a0a20 a02030 f0582c ffb040 fff0b0')
def cells_(t,l,ph,dim=1.):
    """ph = integrated firing phase"""
    im=CELL.copy()
    for i,p in enumerate(CP):
        q=(ph+i*.37)%1
        if q<.42 and (l>.35 or i%3==int(ph)%3):
            g=(1-q/.42);z=CM[i]&(BT<g*1.1);lm=im[z].mean(-1)/255;im[z]=_hot[np.clip((lm*3.4+1.2*g+.4).astype(int),0,4)];d=np.hypot(X_-p[0],Y_-p[1]);z=(d<70)&~CM[i]&(BT<.55*g*(1-d/70));im[z]=np.clip(im[z]*.5+np.array([255,110,40])*.5,0,255).astype(np.uint8)
    for e,(q,i,j) in enumerate(CAX):
        for w in range(1+int(3*l)):
            p=(ph*.8+e*.29+w/3)%1
            if l<.35 and w+e%3:continue
            n=int(p*39);s=q[max(0,n-5):n+1].astype(np.int32);cv2.polylines(im,[s],False,(255,120,40),5);cv2.circle(im,tuple(int(z) for z in s[-1]),5,(255,190,80),-1);cv2.circle(im,tuple(int(z) for z in s[-1]),3,(255,252,230),-1)
    return im
# ------------------------------------------------ the wall that holds the storm
BRK=hx('24121a 46222a 6e3438 984c44 bc6a54 d88e6e ecb894 fae0c4')
_bn=.10*noise(H,W,2,9)+.06*noise(H,W,9,10);NIGHT=(CELL*np.array([.50,.56,.80])).astype(np.uint8)
def brick(im,x,y,w,h,s,rot=0.):
    if rot==0:
        x,y=int(round(x)),int(round(y));Y0,Y1=max(0,y),min(H,y+h)
        if Y1<=Y0:return
        r=.50+.13*math.sin(s*12.9);yy=np.arange(Y0,Y1)[:,None]-y;xx=np.arange(w)[None];v=r+_bn[Y0:Y1,x:x+w]-.010*yy-.004*xx;v=np.where((yy<2)|(xx<2),v+.20,v);v=np.where((yy>h-3)|(xx>w-3),v-.20,v);im[Y0:Y1,x:x+w]=BRK[np.clip(np.floor(v*8+(BT[Y0:Y1,x:x+w]-.5)*.8),0,7).astype(int)];cv2.rectangle(im,(x-1,y-1),(x+w,y+h),(22,10,18),1)
    else:
        c=np.array([x+w/2,y+h/2]);q=cv2.boxPoints(((float(c[0]),float(c[1])),(w,h),rot)).astype(np.int32);cv2.fillPoly(im,[q],tuple(int(z) for z in BRK[4]));cv2.polylines(im,[q],True,(22,10,18),2);cv2.line(im,tuple(q[1]),tuple(q[2]),tuple(int(z) for z in BRK[6]),1)
WX,BWd,BHt,NR=146,30,19,22       # wall left edge, brick size, rows in full wall (from the floor)
def dam(t,l,rows,fall=None,surf=None,grow=None):
    """rows = courses standing (22 full, top y about 92). fall=(t0, from_row) bricks tumbling; surf = y of storm surface"""
    im=NIGHT.copy();lf=(BT<(178-X_)/50)&((X_<WX+12)|(Y_<H-18-rows*BHt+6));sf=surf+(6*np.sin(X_[0]*.06+t*5)+4*np.sin(X_[0]*.13-t*8))*(.3+l);pl=plasma(t,l);k=(X_<WX+12)&(Y_>sf[None]);im[~k&lf]=ramp(np.clip(.30+.09*P1[1][:H]+.35*l*np.exp(-((Y_-surf)/70)**2)-.0004*Y_,0,.99),hx('0c0a20 1c1436 34204e 582c5e 8a4260 c4664e'),.9)[~k&lf];im[k]=pl[k];e=k&(np.abs(Y_-sf[None]-2)<2.2);im[e]=(255,240,180) if l>.5 else (150,226,220)
    bolts(im,t,l,int(surf)+14,H-10,2,WX-2,8)
    # spray against the wall
    for i in range(int(26*max(0,l-.3))):
        r=np.random.default_rng(i);p=(t*r.uniform(1.,2.)+r.uniform())%1;x=WX-4-r.uniform(0,30)*p;y=surf-r.uniform(30,70)*4*p*(1-p)*l;cv2.circle(im,(int(x),int(y)),2,(255,220,120),-1)
    top=H-18-rows*BHt
    for j in range(rows):
        y=H-18-(j+1)*BHt
        for i in range(-1,3):
            x=WX+i*(BWd+1)+(15 if j%2 else 0);x0=max(WX,x);x1=min(WX+2*BWd+18,x+BWd)
            if x1-x0<5:continue
            yy=y
            if grow is not None:
                a=grow+(j-(rows-5))*.10+i*.03
                if j>=rows-5 and t<a+.16:
                    if t<a:continue
                    yy=y-90*(1-(t-a)/.16)**2
            brick(im,x0,yy,x1-x0,BHt-1,j*7+i)
    im[H-18:H]=(16,12,26)
    if fall is not None and t>fall[0]-.02:
        for n in range(15):
            j=fall[1]+n//3;i=n%3;a=fall[0]+(4-n//3)*.05+i*.035;q=t-a
            x=WX+i*(BWd+1)-(8 if j%2 else 0)+6;y=H-18-(j+1)*BHt
            if q<0:brick(im,min(WX+50,max(WX,x)),y,BWd-4,BHt-1,n);continue
            y2=y+520*q*q-60*q;x2=x+(46+22*i)*q*1.4
            if y2<H:brick(im,x2,y2,BWd-4,BHt-1,n,rot=q*220*(1 if i else -.6)+1)
        q=t-fall[0]
        if 0<q<.5:
            for i in range(30):r=np.random.default_rng(i);x=WX+30+r.normal(0,30)*(1+q*3);y=H-18-fall[1]*BHt+r.normal(0,16)+40*q;cv2.circle(im,(int(x),int(y)),int(3+7*q),(120,92,100) if BT[int(y)%H,int(x)%W]>.5 else (70,50,70),1)
    return im,top
# ------------------------------------------------ fire
def mk_fire(n=40,h=130,w=100):
    """tongues of flame, seamless loop"""
    o=[];y,x=np.mgrid[0:h,0:w].astype(float);N=[noise(2*h,w,q,60+i,1.) for i,q in enumerate((3,7))]
    N=[np.concatenate([a[:h]*np.linspace(1,0,h)[:,None]+a[h:]*np.linspace(0,1,h)[:,None]]*3)/.75 for a in N]
    for i in range(n):
        o1,o2=int(i/n*h*2),int(i/n*h);u=1-y/h;a=N[0][o1:o1+h];b=N[1][o2:o2+h];ph=2*np.pi*i/n;xx=x+(5*np.sin(u*7-ph*2)+3*np.sin(u*15-ph*3))*u
        env=np.zeros((h,w))
        for c,wd,ht,p in((50,20,.88,0),(27,14,.62,2),(74,14,.68,4),(12,9,.38,1),(89,9,.42,3)):t_=ht*(1+.14*np.sin(ph*2+p));q=np.clip(1-u/t_,0,1);env=np.maximum(env,np.clip(1.25-np.abs(xx-c)/(wd*np.maximum(q,1e-3)**.55),0,1)*q**.45*(q>0))
        o.append(np.clip(env*(.86+.20*a+.16*b),0,1).astype(np.float32))
    return o
FIRE=mk_fire();FP=hx('200610 5a0c14 a01c14 dc4414 f87c1c ffb43c ffe27c fffbe0')
def fire(im,t,x,y,sc=2.,al=1.,sd=0):
    """base centre x,y"""
    a=FIRE[(int(t*24)+sd)%40];a=cv2.resize(a,None,fx=sc,fy=sc*.9,interpolation=0);h,w=a.shape;x0,y0=int(x-w/2),int(y-h);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(im.shape[1],x0+w),min(im.shape[0],y0+h);a=a[Y0-y0:Y1-y0,X0-x0:X1-x0]*al;b=BT[Y0:Y1,X0:X1];k=a>.10+.12*b;c=FP[np.clip((a*8+(b-.5)*.9).astype(int),0,7)];im[Y0:Y1,X0:X1][k]=c[k]
# ------------------------------------------------ hall with the alarm, kitchen behind the door
KITN=pickle.load(open('/home/claude/px/vid/smokealarm/a/house.pkl','rb'))['kit'];AL=ld('alarm');DX,DY,DW_,DH_=62,272,176,248
def mk_hall():
    im=ramp(np.clip(.42+.03*noise(H,W,2,6)+.08*noise(H,W,30,7)+.05*np.sign(np.sin(X_*.42))-.0006*np.abs(X_-120),0,.99),hx('10241e 1a3a30 265244 366c5a 4c8872 6aa48c 94c4ac'),.9)
    for x in range(12,W,30):
        for y in range(18,H,34):
            yy=y+(17 if (x//30)%2 else 0);cv2.ellipse(im,(x,yy),(4,7),0,0,360,(38,84,70),-1);cv2.ellipse(im,(x-1,yy-1),(2,4),0,0,360,(120,176,150),-1)
    for a,p in((12,'2a1410 4c281c 70402a 94603e b88458 dcb084'),(8,'4c281c 70402a 94603e b88458 dcb084 f4d4ac')):rect(im,DX-a,DY-a,DX+DW_+a,H+9,p,.6+.05*noise(H,W,1,8,8.))
    return im
HALL=mk_hall();kn=np.clip(KITN['n'][152:152+DH_,52:52+DW_].astype(float),0,255);kr=np.clip(KITN['r'][152:152+DH_,52:52+DW_].astype(float),0,255);WIRE=bez([(150,186),(150,210),(160,226),(150,250)],24)
def hall(t,cut=0.,open_=1.,on=True,glow=1.):
    """cut: 0 before the snip; >0 seconds after"""
    im=HALL.copy();fl=.8+.2*math.sin(t*19)*math.sin(t*7.3);room=np.clip(kn*.55*np.array([1.2,.8,.6])+kr*2.6*fl+np.array([60,20,0])*fl,0,255).astype(np.uint8);tmp=im.copy();tmp[DY:DY+DH_,DX:DX+DW_]=room;fire(tmp,t,DX+72,DY+117,1.15,1.,3);fire(tmp,t,DX+118,DY+262,1.5,1.,11);fire(tmp,t,DX+32,DY+262,1.25,.95,22)
    im[DY:DY+DH_,DX:DX+DW_]=tmp[DY:DY+DH_,DX:DX+DW_]
    # smoke curls out over the lintel
    for i in range(16):
        r=np.random.default_rng(i);p=(t*.35+r.uniform())%1;x=DX+DW_/2+r.uniform(-70,70)+14*math.sin(t*2+i);y=DY+4-120*p;R=int(6+16*p);k=((X_-x)**2+(Y_-y)**2<R*R)&(BT<.40*(1-p));im[k]=(im[k]*.45+np.array([70,58,66])*.5).astype(np.uint8)
    g=(BT<.30*fl*np.exp(-(((X_-150)/110)**2+((Y_-DY)/90)**2)))&~((X_>DX)&(X_<DX+DW_)&(Y_>DY));im[g]=np.clip(im[g]*.7+np.array([255,110,30])*.36,0,255).astype(np.uint8)
    # wire
    if cut<=0:L=[WIRE]
    else:
        q=min(1,cut*3);sw=7*math.exp(-cut*3)*math.sin(cut*17);a=WIRE[:11]+np.linspace(0,1,11)[:,None]*[-10*q+sw,-5*q];b=WIRE[13:]+np.linspace(1,0,11)[:,None]*[12*q-sw,9*q];L=[a,b]
    for w in L:
        q=[np.round(w).astype(np.int32)];cv2.polylines(im,q,False,(16,8,14),8);cv2.polylines(im,q,False,(200,46,54),5);cv2.polylines(im,[q[0]-[1,0]],False,(255,150,140),1)
    if cut>0:
        for w,i in((L[0],-1),(L[1],0)):cv2.circle(im,tuple(int(z) for z in w[i]),2,(255,196,90),-1)
    oput(im,*AL['al'],150,112)
    if on:
        cv2.circle(im,(150,104),10,(255,60,60),-1);cv2.circle(im,(148,101),4,(255,220,210),-1)
        for i in range(4):
            R=((t*1.8+i/4)%1)
            for s in(0,180):cv2.ellipse(im,(150,112),(int(84+70*R),int(60+50*R)),0,s-42,s+42,(255,96,84) if R<.6 else (190,60,70),3 if R<.5 else 2)
    else:cv2.circle(im,(150,104),10,(60,24,32),-1);cv2.circle(im,(148,101),3,(120,80,86),-1)
    return im
# ------------------------------------------------ clock + upturned glass
def mk_shelf():
    im=ramp(np.clip(.40+.03*noise(H,W,2,6)+.06*noise(H,W,30,7)+.26*np.exp(-(((X_-236)/110)**2+((Y_-330)/120)**2)),0,.99),hx('140a1e 20122e 321e46 482e60 624280 80609c a488b8'),.9);v=(Y_%44<1)|((X_+((Y_//44)%2)*32)%64<1);im[v]=(im[v]*.66).astype(np.uint8)
    im[396:]=ramp(np.clip(.50+.10*np.sin(Y_*.9+noise(H,W,3,12,14.)*1.3)+.05*noise(H,W,2,3,12.)-.0016*(Y_-396)+.18*np.exp(-((X_-230)/90)**2),0,.99),hx('241008 46220e 6c3816 925222 b87234 dc9c58 f6cc90'),.9)[396:];im[394:397]=(18,8,10);im[397]=(240,200,140);return im
SHELF=mk_shelf();VI=ld('vial')
def _top(k,cx,cy,rx,ry,p):
    a,m=VI[k];y,x=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(float);e=((x-cx)/rx)**2+((y-cy)/ry)**2<1;b=np.tile(B8,(40,40))[:a.shape[0],:a.shape[1]];p=hx(p);a[e]=p[np.clip((((x-cx)/rx*-.25+.6)*len(p)+b*.8).astype(int),0,len(p)-1)][e];m|=e
_top('vial',74.5,19,31,5.6,'b8761c dc9e2a f4c448 ffe68a');_top('glass',69.5,22,37,9,'8aa4b4 a8c0ce c8dce6 e8f4f8')
def clock(im,cx,cy,r,hrs,t):
    cv2.circle(im,(cx+5,cy+7),r+8,(18,10,26),-1)
    d=np.hypot(X_-cx,Y_-cy);k=d<r+8;im[k]=ramp(np.clip(.60-.005*(X_-cx)-.005*(Y_-cy),0,.99),hx('2a1a10 5a3818 90601e c89030 f0c860 fff0b8'),.9)[k];k=d<r;im[k]=ramp(np.clip(.80-.0022*(X_-cx)-.0022*(Y_-cy),0,.99),hx('8a7c74 b8aa9c dccfbc f4ead8 fffaf0'),.8)[k];cv2.circle(im,(cx,cy),r+8,(16,8,14),2);cv2.circle(im,(cx,cy),r,(50,28,20),2)
    for i in range(60):
        a=i*math.pi/30;q=.90 if i%5 else .82;cv2.line(im,(int(cx+r*.95*math.sin(a)),int(cy-r*.95*math.cos(a))),(int(cx+r*q*math.sin(a)),int(cy-r*q*math.cos(a))),(40,28,40),1 if i%5 else 3)
    for n in(12,3,6,9):a=n*math.pi/6;txt(im,(int(cx+r*.62*math.sin(a)),int(cy-r*.62*math.cos(a))),str(n),VT(32),(36,24,40),'mm')
    for a,L,w,c in((hrs*math.pi/6,.50,6,(30,20,36)),(hrs*2*math.pi,.74,4,(30,20,36))):cv2.line(im,(cx+2,cy+3),(int(cx+2+r*L*math.sin(a)),int(cy+3-r*L*math.cos(a))),(170,156,146),w);cv2.line(im,(cx,cy),(int(cx+r*L*math.sin(a)),int(cy-r*L*math.cos(a))),c,w)
    a=t*2*math.pi/8;cv2.line(im,(int(cx-10*math.sin(a)),int(cy+10*math.cos(a))),(int(cx+r*.8*math.sin(a)),int(cy-r*.8*math.cos(a))),(214,40,52),1);cv2.circle(im,(cx,cy),6,(214,40,52),-1);cv2.circle(im,(cx-1,cy-1),2,(255,190,180),-1)
def shelf(t,hrs,night):
    im=SHELF.copy();im=np.clip(im*(np.array([1.35,1.15,.80])*(1-night)+np.array([.80,.80,1.05])*night),0,255).astype(np.uint8);clock(im,150,138,92,hrs,t)
    # sheen of passing hours on the wall: a band of window light slides by
    if night<1:
        k=(np.abs((X_*.8+Y_*.4)-(60+300*night)%420)<26)&(BT<.35*(1-night));im[k]=np.clip(im[k].astype(int)+[60,44,10],0,255).astype(np.uint8)
    k=((X_-128)/74)**2+((Y_-446)/12)**2<1;im[k]=(im[k]*.55).astype(np.uint8);a,m=VI['glass'];A=np.zeros((H,W),bool);bg=im.copy();o=oput(im,a,m,118,388,.92);z=o&((np.abs(X_-118)<44));k2=z&(BT<.45);im[k2]=np.clip(bg[k2]*.9+20,0,255).astype(np.uint8);cv2.ellipse(im,(118,341),(32,8),0,0,360,(236,246,250),1);cv2.line(im,(98,352),(92,432),(255,255,255),2);return im
# ------------------------------------------------ drip stand: thiamine, then sugar
def mk_ward2():
    im=ramp(np.clip(.36+.03*noise(H,W,2,6)+.08*noise(H,W,30,7)+.30*np.exp(-(((X_-60)/120)**2+((Y_-130)/130)**2)),0,.99),hx('140a1e 20122e 2e1c40 443058 5e4678 7c6498 a08ab8'),.9);v=(Y_%40<1)|((X_+((Y_//40)%2)*30)%60<1);im[v]=(im[v]*.70).astype(np.uint8)
    im[392:]=ramp(np.clip(.55-.0018*(Y_-392)+.04*noise(H,W,2,9)+.12*np.exp(-((X_-90)/80)**2),0,.99),hx('28344c 3c4c68 566a88 7c8eaa a4b4ca d0dcea'),.9)[392:];im[390:393]=(14,10,20);im[393]=(240,246,252)
    rect(im,206,30,213,392,'2a3040 4a5468 707c90 9ca8b8 ccd6e0 f4f8fc',.75-.09*(X_-206));rect(im,170,34,250,40,'2a3040 4a5468 707c90 9ca8b8 ccd6e0 f4f8fc',.7);return im
WRD=mk_ward2()
def badge(im,x,y,s,k,col):
    if k<=0:return
    r=int(17*(k+.35*math.sin(math.pi*min(1,k))*(k<1)));cv2.circle(im,(x+2,y+3),r,(14,8,20),-1);cv2.circle(im,(x,y),r,(250,246,232),-1);cv2.circle(im,(x,y),max(1,r-3),col,-1)
    if k>.6:txt(im,(x+1,y),s,VT(32),(255,255,255),'mm')
def drip(t,a,s):
    """a: thiamine arrives, s: sugar drip opens"""
    im=WRD.copy();k=ss(t,a,a+.30);u=ss(t,s,s+.35);sw=2*math.sin(t*1.8)
    # sugar bag on the stand: closed clamp until s
    x,y=226,50;pts=[(x-44+sw*.2,y),(x+40+sw*.2,y),(x+42+sw,y+116),(x+14+sw,y+134),(x-18+sw,y+134),(x-46+sw,y+116)];v=.56+.24*np.exp(-((X_-x+22)/12)**2)-.004*(X_-x);poly(im,pts,'2c5468 4e7c90 7aa6b6 a8ccd6 d4ecf0 ffffff',v);lv=y+22+16*cl((t-s)*.35);z=(Y_>lv)&(Y_<y+130)&(np.abs(X_-x-sw*.6+2)<38-np.clip(Y_-y-112,0,30)*1.0);im[z]=ramp(np.clip(v-.05,0,.99),hx('1c4a86 2e6cae 4e94d2 80bcec b8e0fc f0fbff'),.9)[z];im[(np.abs(Y_-lv)<1)&(np.abs(X_-x)<38)]=(240,252,255)
    rect(im,x-34,y+42,x+32,y+78,'c8c4b4 e4dece f6f0e0 fffcf2',.7);txt(im,(x,y+61),'SUGAR',VT(32),(22,18,30),'mm');rect(im,x-5,y+134,x+5,y+160,'3c5468 6a8898 a0bcc8 d8ecf2 ffffff',.6)
    tb=bez([(x,y+160),(x,250),(x-30,300),(x-6,400)],30);q=[np.round(tb).astype(np.int32)];cv2.polylines(im,q,False,(16,14,26),8);cv2.polylines(im,q,False,(170,196,208),5)
    if u>0:n=max(2,int(30*u));cv2.polylines(im,[q[0][:n]],False,(90,170,236),5);cv2.polylines(im,[q[0][:n]-[1,0]],False,(200,232,255),1)
    if u>.3:p=(t*2.6)%1;cv2.circle(im,(x,int(y+138+18*p*p)),2,(70,150,230),-1)
    c=(70,230,150) if u>.2 else (230,60,70);cy=y+176;cv2.rectangle(im,(x-16,cy-10),(x+15,cy+10),(16,14,26),-1);cv2.rectangle(im,(x-14,cy-8),(x+13,cy+8),c,-1);cv2.line(im,(x-9,cy),(x+8,cy),(255,255,255),2);
    if u>.2:cv2.line(im,(x,cy-6),(x,cy+6),(255,255,255),2)
    # thiamine vial slides in to the front
    if k>0:
        q_=t-a;vx,vy=lp(-90,92,k),296-abs(6*math.exp(-q_*6)*math.sin(q_*16));z=((X_-vx-6)/62)**2+((Y_-408)/10)**2<1;im[z]=(im[z]*.55).astype(np.uint8);oput(im,*VI['vial'],vx,vy,1.0);ty=vy-14
        for i,w in enumerate(('VITAMIN','B1')):txt(im,(int(vx),int(ty+18+i*24)),w if i else 'VIT',VT(32),(30,24,40) if i==0 else (196,96,10),'mm')
        gl=(t*.6)%1;z=(np.abs((X_-vx)+(Y_-vy)*.3-lp(-70,70,gl*1.6))<4)&(np.abs(X_-vx)<30)&(Y_>vy-60)&(Y_<vy+96)&(BT<.4);im[z]=np.clip(im[z].astype(int)+70,0,255).astype(np.uint8)
    badge(im,50,172,'1',ss(t,a+.30,a+.50),(224,120,20));badge(im,160,96,'2',ss(t,s+.08,s+.28),(40,120,200));return im
