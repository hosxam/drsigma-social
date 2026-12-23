"""places: nursery, her face, glass chest, x-ray box, the night street of the lung, two doors, scan"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/emptyroad']
from kit import *
import kit
from facepe import paint,LP
_X,_Y=X_,Y_;AD='/home/claude/px/vid/emptyroad/a/';pk=lambda n,d=AD:pickle.load(open(d+n+'.pkl','rb'))
BT=np.tile(B8+.5,(66,38))[:H,:W];OL=(14,8,22);RN=np.random.default_rng(7).random((400,5));spr=M.spr;SKT=kit.SK
AMB=(255,190,80);RD=(255,74,88);MNT=(70,240,170)
def ball(r,pal,line=(20,3,10)):
    n=int(r*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n//2,n//2,r,r,hx(pal) if isinstance(pal,str) else pal,line);a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
def mat(im,k,v,pal,ol=OL,di=.8):
    if ol is not None:o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=ol
    ys,xs=np.nonzero(k)
    if len(ys)==0:return
    p=hx(pal) if isinstance(pal,str) else pal;vv=np.broadcast_to(v,k.shape)[ys,xs];im[ys,xs]=p[np.clip(np.floor(np.clip(vv,0,.999)*len(p)+(BT[ys%8,xs%8]-.5)*di),0,len(p)-1).astype(int)]
def rbx(x0,y0,x1,y1,r):
    q=np.hypot(np.clip(np.abs(_X-(x0+x1)/2)-(x1-x0)/2+r,0,None),np.clip(np.abs(_Y-(y0+y1)/2)-(y1-y0)/2+r,0,None));return (q<=r)&(np.abs(_X-(x0+x1)/2)<=(x1-x0)/2)&(np.abs(_Y-(y0+y1)/2)<=(y1-y0)/2)
STEEL='1c2230 465064 7c8aa0 b4c0d0 e4ecf4 ffffff'
BD_=[ball(r,OX,(8,20,40)) for r in(3.0,4.2,5.6)]
rsz=lambda s,k:cv2.resize(s,None,fx=k,fy=k,interpolation=0)
RBR=[rsz(s,.86) for s in RB[0]];RBB=[]
for s in RBR:q=s.copy();g=q[...,:3].astype(float);q[...,:3]=np.clip(g*[.62,.46,.92]+[6,0,34],0,255);RBB.append(q)
DRG=[ball(r,'06343a 0b6a68 14a890 46e8b8 b4ffe0 ffffff',(4,24,30)) for r in(2.6,3.6,4.4)]
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),(10,12,24),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
# ------------------------------------------------ nursery
RM=pk('room')
def nursery(t,q=1.,br=0.,lung=0.,air=0.):
    """q 0 bent over the cot .. 1 upright; br breath 0..1; lung: glow through the dress"""
    d=RM['rise'][int(q*5)] if q<.99 else RM['br'][int(round(cl(br)*2))];im=d['im'].copy()
    for i in range(16):                                   # dust in the sunrise
        a,b,e,f,_=RN[i];x=int(120+a*175+5*math.sin(t+f*6));y=int((b*300+t*7*(1+e))%300)+40
        if not d['cot'][y,min(W-1,x)]:im[y,min(W-1,x)]=(255,240,206)
    if lung>0:
        L=d['lung'];k=np.zeros((H,W),bool)
        for x,y in L[:2]:k|=((_X-x)/11.5)**2+((_Y-y-4)/25.)**2+.25*np.clip((y+4-_Y)/25,0,1)*((_X-x)/11.5)**2<1
        k&=~d['hand']&~d['cot'];g=k&(BT<lung*.9);im[g]=np.clip(im[g]*.35+np.array([120,205,255])*.65,0,255).astype(np.uint8);e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(236,252,255)
    # star mobile over the cot
    px=70;cv2.line(im,(px,0),(px,40),(90,50,50),2)
    for i in(-1,0,1):
        a=.10*math.sin(t*2+i);x=int(px+i*30+20*a);y=int(58+8*abs(i)+3*math.sin(t*1.7+i*2));cv2.line(im,(px,40),(px+i*30,44),(90,50,50),2);cv2.line(im,(px+i*30,44),(x,y),(120,80,70),1);p=np.array([(x+(9 if j%2==0 else 4)*math.sin(j*math.pi/5+a),y+9-(9 if j%2==0 else 4)*math.cos(j*math.pi/5+a)) for j in range(10)]).round().astype(np.int32);cv2.fillPoly(im,[p],((250,206,96),(150,226,206),(250,206,96))[i+1]);cv2.polylines(im,[p],True,(90,40,40),1)
    return im
# ------------------------------------------------ face
FACE=pk('face');_w=.40+.07*noise(H,W,18,3)+.05*noise(H,W,2,5)+.22*np.exp(-((_X-280)**2+(_Y-110)**2)/16000);FBG=ramp(np.clip(_w,0,.99),hx('46222c 643440 844c50 a46a62 c08a78 d6a890 ecc8a8 fce6c4'),.9).astype(np.uint8)
_fc={}
def face(t,o=0.,eye=1.,worry=.8,gaze=(0,0),pale=.35,dy=0):
    i=int(round(cl(o)*4));q=(i,round(eye,1),round(worry,1),tuple(np.round(gaze,2)),round(pale,1))
    if q not in _fc:
        d=FACE[i];P=d['P'];a=paint(d['im'],P,d['face'],eye,worry,gaze,1.,0.,0.,0.,0.,pale);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262;g=(d['im']@np.array([.3,.59,.11]))/255.
        if i>0:
            z_=i/4.;bot=my-.0004-.0150*z_*np.clip(1-np.abs(u)**2.3,0,1)**.65;k=sk&(np.abs(u)<1)&(y<my+.0002)&(y>bot-.0085*np.clip(1-np.abs(u)**2.4,0,1)**.7);w=ramp(np.clip(g*.9+.10,0,.99),LP,.7);a[k]=w[k];z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y<bot+.004*z_)&(np.abs(u)<.6)]=(150,52,60);tq=.0036 if i>1 else -1;a[z&(y>my-tq)&(np.abs(u)<.72)]=(238,230,218)
        if len(_fc)>30:_fc.clear()
        _fc[q]=a
    a=_fc[q];m=FACE[i]['m'];im=FBG.copy();s=np.roll(m,dy,0);a=np.roll(a,dy,0);ol=cv2.dilate(s.astype(np.uint8),np.ones((3,3)))>0;im[ol]=(12,6,18);im[s]=a[s];return im
# ------------------------------------------------ glass chest
CHS=pk('chest','/home/claude/px/vid/silentchest/a/');_g=lambda im:(im@np.array([.3,.59,.11]))/255.
_sk=CHS['skin'];_nm=list(_sk['names']);CBG=ramp(np.clip(.18+.06*noise(H,W,26,4)+.34*np.exp(-((_X-150)**2+(_Y-290)**2)/(2*130**2)),0,.99),hx('0a0710 170f1c 281a2a 3e2838 583a48 755060'),.9).astype(np.uint8)
_q=ramp(np.clip(_g(_sk['im'])*.62,0,.99),hx('140c18 2a1a2c 44303f 644a56 866a70 aa9090 d0babA'),.9);_h=ramp(np.clip(_g(_sk['im'])*1.05,0,.99),hx('031613 0a332c 13574a 1f7a68 34a08a 68c8b0 b4ecd8'),.9);_hn=_sk['pid']==_nm.index('hijab');_q[_hn]=_h[_hn];CBG[_sk['m']]=_q[_sk['m']];_o=(cv2.dilate(_sk['m'].astype(np.uint8),np.ones((3,3)))>0)&~_sk['m'];CBG[_o]=(238,196,170)
_tb=CHS['tube'];_ly,_lx=np.nonzero(CHS['lung'][0]['m']);_ty,_tx=np.nonzero(_tb['m']);TOP=(float(np.median(_tx)),float(_ty.min()+16));CAR=(float(np.median(_tx[_ty>np.percentile(_ty,72)])),float(np.percentile(_ty,78)))
BRP=[]
for s,tips in((-1,((-62,20),(-70,70),(-44,104),(-34,-34))),(1,((60,12),(72,66),(48,108),(36,-38)))):
    for dx,dy in tips:BRP.append(np.array(bez([TOP,(TOP[0],TOP[1]+40),CAR,(CAR[0]+s*24,CAR[1]+14),(CAR[0]+dx*.7,CAR[1]+dy*.6+10),(CAR[0]+dx,CAR[1]+dy+14)],40)))
_fd=np.full((H,W),1e9)
for p in BRP:
    for j in range(14,40):_fd=np.minimum(_fd,np.hypot(_X-p[j][0],_Y-p[j][1])+(j-14)*3.2)
_n6=noise(H,W,3,12);_fd=_fd+5*_n6;FMAX=np.percentile(_fd[CHS['lung'][7]['m']],99.5)
LDK=hx('0a1022 14203c 22345a 344c78 4e6a96 7890b4');LLT=hx('1a5a94 2c86c0 4cb2e0 86d8f2 c2f2fc f4ffff')
def chest(t,fill=0.,k=0.,beads=1.,inn=None,gl=0.):
    """fill 0..1 : how far bright air has spread; k breath 0..1"""
    im=CBG.copy();L_=CHS['lung'][int(round(cl(k)*7))];m=L_['m'];im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=OL;g=_g(L_['im']);v=np.clip((g-.12)*1.35,0,.99);D=ramp(v,LDK,.8);im[m]=D[m]
    for p in BRP:cv2.polylines(im,[np.round(p[12:]).astype(np.int32)],False,(16,26,50),7)
    R=fill*FMAX*1.02;a=m&(_fd<R)
    if fill>0:
        B=ramp(np.clip((g-.22)*1.18+gl*.10,0,.93),LLT,.8);im[a]=B[a];e=m&(np.abs(_fd-R)<3)&(fill<.995);im[e]=(255,255,255)
    for p in BRP:q=[np.round(p[12:]).astype(np.int32)];cv2.polylines(im,q,False,(196,226,238),4);cv2.polylines(im,[q[0]-[1,1]],False,(250,255,255),1)
    im[cv2.dilate(_tb['m'].astype(np.uint8),np.ones((3,3)))>0]=OL;im[_tb['m']]=_tb['im'][_tb['m']]
    inn=(t*1.05)%1<.4 if inn is None else inn
    for i in range(int(60*beads)):
        b,e,f=RN[i][:3];p=BRP[i%8];u=(t*(.7+.3*f)+b)%1;u=u if inn else 1-u;x,y=p[int(u*39)];spr(im,BD_[0 if u>.6 else 1],x+4*(e-.5),y+4*(f-.5))
    return im
def stetho(im,x,y,press=0.):
    P=bez([(x,y-20),(x+6,y-84),(x+84,y-70),(x+96,y-170),(x+150,y-250)],30);q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,OL,15);cv2.polylines(im,q,False,(120,40,60),11);cv2.polylines(im,[q[0]-[2,1]],False,(196,84,96),4);cv2.polylines(im,[q[0]-[3,2]],False,(255,190,180),1)
    d=np.hypot(_X-x,_Y-y);R=34-2*press;s=(np.hypot(_X-x-7,_Y-y-9)<R+3);im[s]=(im[s]*.45).astype(np.uint8);l=((_X-x)*-.55+(_Y-y)*-.83)/R;mat(im,rbx(x-9,y-R-14,x+9,y-R+8,4),.5+.35*(x-_X)/9,STEEL);mat(im,d<R,.52+.42*l,STEEL);mat(im,d<R-7,.50-.30*l+.05*np.sin(d*1.2),'22283c 4a546c 8490a8 c0cad8 eef4fa',(30,36,52));g=(d<R-10)&(np.abs((_X-x)+(_Y-y)*.6+8)<4);im[g]=(250,253,255)
def waves(v,t,x=20,y=70,w=230,h=44):
    """breath sounds: soft, even, no crackle"""
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=MNT;txt(v,(x+8,y+5),'BREATH SOUNDS',SKT,(150,200,200))
    for i in range(0,w-60,3):
        q=t*1.1+i/110;e=max(0,math.sin(q*2*math.pi))**.7;a=int(1+12*e*(.6+.4*abs(math.sin(i*1.7+int(t*12)))));c=y+27;v[c-a:c+a+1,x+8+i:x+10+i]=MNT
    p=np.array([(x+w-38,y+24),(x+w-29,y+33),(x+w-12,y+13)],np.int32);cv2.polylines(v,[p],False,(10,60,46),8);cv2.polylines(v,[p],False,MNT,4)
# ------------------------------------------------ x-ray on a light box
XR=pk('xray','/home/claude/px/vid/pe/a/')
def _box():
    im=ramp(np.clip(.22+.05*noise(H,W,20,8)+.05*noise(H,W,2,9)+.36*np.exp(-(np.clip(np.abs(_X-150)-116,0,None)**2+np.clip(np.abs(_Y-236)-170,0,None)**2)/(2*22**2)),0,.99),hx('120c14 22161e 38242a 543838 78544a a07a62 ccaa86'),.9).astype(np.uint8)
    mat(im,rbx(28,56,272,420,8),.55+.3*(_Y<62)-.3*(_Y>414),'2a2c38 4a4e5e 747a8c a2a8b8 d2d6e0 f4f6fa');k=rbx(36,66,264,410,3);mat(im,k,.86+.04*np.sin(_Y/9),'8ab0c4 b4d4e0 d8eef2 f6ffff')
    a=XR[18:18+330,36:264].copy();f=np.zeros((H,W),bool);f[74:404,36:264]=True;f&=rbx(40,74,260,404,5);T=np.zeros((H,W,3),np.uint8);T[74:404,36:264]=a;im[f]=T[f]
    for x in(80,220):mat(im,rbx(x-13,50,x+13,80,3),.7-.03*(_Y-50),STEEL)
    return im
XBX=_box()
def xray(t,sweep=None):
    im=XBX.copy();f=1+.025*math.sin(t*47)*(math.sin(t*3)>.6);im[66:410,36:264]=np.clip(im[66:410,36:264]*f,0,255).astype(np.uint8)
    if sweep is not None:
        y=int(lp(80,400,sweep%1));im[y-1:y+1,42:258]=(150,255,226);g=im[max(74,y-26):y-1,42:258];g[:]=np.clip(g.astype(int)+np.array([6,34,30]),0,255).astype(np.uint8)
    return im
# ------------------------------------------------ the street
S=pk('street');SI,SH=S['im'],S['shelf'];CH,CW=SI.shape[:2];PA,PB,PT=S['PA'],S['PB'],S['PT'];LT=S['LT'];CA,CB_=S['CA'],S['CB'];_shk=SH[...,3]>0;SBT=np.tile(B8+.5,(CH//8+1,CW//8+1))[:CH,:CW];SY,SX=np.mgrid[0:CH,0:CW].astype(np.float32)
def _path(P):
    P=np.array(P,float);u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(u[-1]);q=np.stack([np.interp(np.arange(n),u,P[:,i]) for i in(0,1)],1);T=np.gradient(q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;return q,T
QB,TB=_path(np.concatenate([PT[:-1],PB]));QA,TA=_path(np.concatenate([PT[:-1],PA]));DU,_=_path(S['DUA']);DUb,_=_path(S['DUB'])
HWF=lambda s:np.interp(s,[0,230,265,345,465,595,735],[34,34,29,27,23,19,19])
CLS=LT+178                                                          # where the clot sits on the left road
CPOS=tuple(QA[int(CLS)])
# clot: baked into the map (dark, knotted red cells and fibrin)
import art
_c,_,_=art.cells(CH,CW,10,9,hx('14020a 2c0410 4a0a18 6c121e 8e1c26 ae3230 cc5846 e89474'),(34,4,14),8,jit=.45);_a,_b2,_d=S['n'];_z=np.abs(_d+.5*_b2)
def rps(v,p,d=.8):p=hx(p);return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(SBT-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
CT=rps(.38+.12*_d+.09*_a,'14020a 2c0410 4a0a18 6c121e 8e1c26 ae3230 cc5846');CT=np.where((SBT<.55)[...,None],_c,CT).astype(np.uint8);CT[_z<.10]=(236,176,144);CT[(np.roll(_z,1,0)<.10)&(_z>=.10)]=(40,6,16)
_sa=S['sA'];CM=S['LUM']&(S['eA']<-.5)&(S['dA']<40)&(np.abs(_sa+LT-CLS+4*_d+2.5*_b2)<37-7*(S['dA']/24)**2)&(SX<289)
def _bev(im,m,tex):
    d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(d,8).astype(np.float32),(5,5),0));l=np.clip((gx+gy)*70,-60,60)*(d<8);t=np.clip(tex.astype(int)+(l[...,None]*[1,.62,.55]).astype(int),0,255).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(14,2,8);im[m]=t[m]
SC=SI.copy();_bev(SC,CM,CT)
class St:
    """a window on the map; draw in map coordinates"""
    def __init__(s,cx,cy,z):
        w,h=VW/z,VH/z;s.z=z;s.cx=cl(cx,w/2,CW-w/2);s.cy=cl(cy,h/2,CH-h/2);s.x0=max(0,int(s.cx-w/2)-3);s.y0=max(0,int(s.cy-h/2)-3);s.x1=min(CW,int(s.cx+w/2)+4);s.y1=min(CH,int(s.cy+h/2)+4);s.sl=(slice(s.y0,s.y1),slice(s.x0,s.x1));s.im=SC[s.sl].copy()
    def spr(s,a,x,y):spr(s.im,a,x-s.x0,y-s.y0)
    def p(s,x,y):return int((x-s.cx)*s.z+VW/2),int((y-s.cy)*s.z+VH/2)
    def out(s):
        A=np.array([[1/s.z,0,s.cx-VW/2/s.z-s.x0],[0,1/s.z,s.cy-VH/2/s.z-s.y0]],np.float32);return cv2.warpAffine(s.im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
DOOR=lambda C:(C[0],C[1]+78)
def shopfit(s,C,sh=1.,door=1.,sign=1.,t=0.):
    """shelves, doorway, sign"""
    if sh>0:
        k=_shk[s.sl].copy();k&=(np.abs(SX[s.sl]-C[0])<80)
        if sh<1:k&=np.abs(SX[s.sl]-C[0])<80*sh
        s.im[k]=SH[s.sl][k][:,:3]
    ox,oy=s.x0,s.y0;x,y=int(C[0]-ox),int(C[1]+78-oy)
    if door>0:
        # light falls out on to the road
        X,Y=SX[s.sl],SY[s.sl];q=(Y-C[1]-80)/42;k=(q>0)&(q<1)&(np.abs(X-C[0])<14+20*q)&(SBT[s.sl]<(.80-.45*q)*door);s.im[k]=np.clip(s.im[k]*.45+np.array([250,186,96])*.55,0,255).astype(np.uint8)
        k=(np.abs(X-C[0])<17)&(np.abs(Y-C[1]-78)<8);s.im[k]=(255,238,186)
    cv2.rectangle(s.im,(x-21,y-34),(x-17,y+8),(24,10,8),-1);cv2.rectangle(s.im,(x+17,y-34),(x+21,y+8),(24,10,8),-1);cv2.rectangle(s.im,(x-21,y-38),(x+21,y-33),(24,10,8),-1)
    for a in(-20,18):cv2.rectangle(s.im,(x+a,y-33),(x+a+2,y+7),(176,104,48),-1)
    cv2.rectangle(s.im,(x-20,y-37),(x+20,y-34),(232,164,84),-1)
    if door>0:k=s.im[max(0,y-33):max(0,y+8),max(0,x-16):x+17];k[:]=np.clip(k*(1-.6*door)+np.array([255,206,116])*.6*door,0,255).astype(np.uint8)
    for sd in(-1,1):                                                 # two leaves
        a=door*1.9;h=np.array([x+sd*17,y+6]);e=h+17*np.array([-sd*math.cos(a),math.sin(a)]);n=np.array([0,-38*(1-min(1,door*1.1))]);
        if door<.95:p=np.array([h,e,e+n,h+n]).round().astype(np.int32);cv2.fillPoly(s.im,[p],(56,140,132));cv2.polylines(s.im,[p],True,(10,30,34),1)
        else:cv2.line(s.im,tuple(h.round().astype(int)),tuple(e.round().astype(int)),(10,30,34),6);cv2.line(s.im,tuple(h.round().astype(int)),tuple(e.round().astype(int)),(70,176,160),3);cv2.line(s.im,tuple((h-[1,0]).round().astype(int)),tuple((e-[1,0]).round().astype(int)),(170,240,220),1)
    if sign>0:
        y1=int(C[1]-58-oy-30*(1-sign));on=sign>=1 and (math.sin(t*23)>-.96)
        cv2.rectangle(s.im,(x-24,y1-8),(x+24,y1+9),(10,8,18),-1);cv2.rectangle(s.im,(x-23,y1-7),(x+23,y1+8),(70,240,190) if on else (40,90,84),1);txt(s.im,(x,y1+1),'OPEN',VT(16),(190,255,230) if on else (60,120,110),'mm')
BEA=[(i,x,y) for (c_,i,x,y) in S['beads'] if c_==0];BEB=[(i,x,y) for (c_,i,x,y) in S['beads'] if c_==1];NB=len(BEA)
_r=np.random.default_rng(5);FREE=[]
while len(FREE)<NB:
    a,b=_r.uniform(-60,60,2)
    if a*a+b*b<62**2 and all((a-c_)**2+(b-d_)**2>8.2**2 for c_,d_ in FREE):FREE.append((a,b))
DUM=float(np.argmin(np.abs(DU[:,1]-722)))
def duct(u,j,P=DU):q=P[int(cl(u,0,1)*(DUM))];return q[0]+9*math.sin(j*7.1),q[1]
def beadsA(s,t,mode,k=None):
    """mode free(k arrived 0..1) / shelf(k 0..1 settling) / wait / leave(k 0..1)"""
    for j,(i,x,y) in enumerate(BEA):
        a,b=FREE[j];fx=CA[0]+a+3*math.sin(t*1.7+j);fy=CA[1]+b+3*math.cos(t*1.5+j*1.3);r=RN[j][0]
        if mode=='free':
            q=cl((k-.62*(j/NB))/.38)
            if q<=0:continue
            if q<.55:x_,y_=duct(.55+.45*q/.55,j)
            else:w=ss(q,.55,1);x0,y0=duct(1,j);x_,y_=lp(x0,fx,w),lp(y0,fy,w)
        elif mode=='shelf':w=ss(k,.55*r,.55*r+.45);x_=lp(fx,x,w);y_=lp(fy,y,w)-14*math.sin(math.pi*w)
        elif mode=='wait':x_=x+.9*math.sin(t*19+j*2)*(math.sin(t*2.3+j)>.3);y_=y-2.2*max(0,math.sin(t*5+j*1.9))**6
        elif mode=='leave':
            q=cl((k-.55*r)/.45)
            if q<.4:w=ss(q,0,.4);x0,y0=duct(1,j);x_,y_=lp(x,x0,w),lp(y,y0,w)
            else:x_,y_=duct(1-.62*(q-.4)/.6,j)
        s.spr(BD_[2],x_,y_)
def streamin(s,t,n=22,P=DU,f=1.,u0=0.):
    for j in range(n):
        a,b,e=RN[j+60][:3];u=(t*(.42+.12*b)*f+a)%1
        if u>=u0:x,y=duct(u,j*1.7,P);s.spr(BD_[1 if e<.6 else 2],x+1.5*math.sin(t*5+j),y)
NC=104;LB=len(QB);VEL=190.
def traffic(s,t,B=True):
    """healthy road: dark cells arrive, pass the open door, take a bead and leave bright"""
    dm=LT+585+162
    for j in range(NC):
        r0,r1,r2,r3=RN[j+100][:4];u=(t*VEL+j*LB/NC+5*r0)%LB;i=int(u);q=QB[i];T=TB[i];o=(((j*2)%5)/2-1)*(HWF(u)-11)+2*math.sin(t*3+j);x,y=q[0]-T[1]*o,q[1]+T[0]*o
        if not(s.x0-14<x<s.x1+14 and s.y0-14<y<s.y1+14):continue
        s.spr((RBR if u>dm else RBB)[int(t*7*(.6+.7*r2)+8*r3)%8],x,y)
        g=(u-dm+70)/70.
        if 0<g<1:dx,dy=DOOR(CB_);s.spr(BD_[1],lp(dx+20*(r1-.5),x,g),lp(dy-24,y,g))
        elif g>=1:s.spr(BD_[0],x+1,y-1)
def shelfB(s,t):
    for j,(i,x,y) in enumerate(BEB):
        q=(t*.9+RN[j][1]*4)%4
        if q>.35:s.spr(BD_[2],x,y-3*max(0,1-(q-.35)*5))
def jam(s,t,n=30):
    """cells crowd above the clot"""
    be=2*max(0,math.sin(t*7.4))**4
    for j in range(n):
        r0,r1,r2=RN[j+200][:3];u=CLS-46-92*(j/n)**1.0+be+1.5*math.sin(t*5+j);i=int(u);q=QA[i];T=TA[i];o=(((j*3)%5)/2-1)*(HWF(u)-12)*.95;x=min(q[0]-T[1]*o,289-9);s.spr(RBB[int(j+t*1.1)%8],x,q[1]+T[0]*o)
def thin(s,t,k):
    """blood thinner runs in and coats the clot, new threads stop growing"""
    for j in range(16):
        a=-1+2*j/15;L=(9+9*RN[j][0])*(.6+.4*math.sin(t*2+j))*cl(1.3-k*1.6)
        if L>2:x=CPOS[0]+8+a*19;y=CPOS[1]-33+7*a*a;p=np.array([(x,y),(x+3*math.sin(t*3+j),y-L*.6),(x+5*math.sin(j*2.),y-L)])-[s.x0,s.y0];p=[p.round().astype(np.int32)];cv2.polylines(s.im,p,False,(60,30,8),3);cv2.polylines(s.im,p,False,(250,206,110),1)
    for j in range(64):
        r0,r1,r2=RN[j+240][:3];q=k*1.5-r0*.75
        if q<=0:continue
        ue=CLS-34+7*(2*r1-1)**2+5*(r2-.5);u=min(ue,60+q*420);i=int(u);p=QA[i];T=TA[i];o=(2*r1-1)*(HWF(u)-6);s.spr(DRG[j%3],p[0]-T[1]*o+(math.sin(t*5+j) if u<ue else 0),p[1]+T[0]*o)
def street(t,cam,A='shelf',k=1.,sh=1.,door=1.,sign=1.,B=True,dA=0,kth=None,jm=True,flow=1.,u0=0.):
    s=St(*cam);
    if s.x1>70 and s.y1>690 and s.x0<240:
        if sh>0 or door>0 or sign>0:shopfit(s,CA,sh,door,sign,t)
        if A:beadsA(s,t,A,k)
    if flow:streamin(s,t,22,DU,flow,u0) if s.x0<190 else None
    if B and s.x1>300:
        if s.y1>690:shopfit(s,CB_,1.,1.,1.,t+3);shelfB(s,t)
        streamin(s,t,20,DUb);traffic(s,t)
    if jm and s.y0<400 and s.x1>210:
        if kth is not None:thin(s,t,kth)
        jam(s,t)
        k_=CM[s.sl]
        if kth is not None:
            pass
    return s
# ------------------------------------------------ likelihood dial
def dial(t,k,ticks):
    """k 0..1 needle; ticks: list of (label,on)"""
    im=ramp(np.clip(.24+.05*noise(H,W,20,18)+.03*noise(H,W,2,19)+.34*np.exp(-((_X-150)**2+(_Y-170)**2)/(2*110**2)),0,.99),hx('031210 082420 0e3a34 185650 2a766c 4a9a8c'),.9).astype(np.uint8) if '_d' not in dial.__dict__ else dial._d.copy()
    if '_d' not in dial.__dict__:
        cx,cy=150,214;r=np.hypot(_X-cx,_Y-cy);a=np.arctan2(cy-_Y,_X-cx)
        mat(im,(r<112)&(_Y<cy+18),.62-.3*(r>104)+.12*(_Y<130),'1a1c28 3a3e50 666c80 9ca2b4 d4d8e2 f6f8fc');mat(im,(r<102)&(_Y<cy+10),.86-.0010*r,'8a7e6a c4baa2 e8e0cc faf6ea ffffff')
        u=1-a/math.pi;k_=(r<94)&(r>66)&(_Y<cy);seg=np.floor(u*6);
        for i,c in enumerate(('2a9a70 4cc890 8eecbc','5aa050 86c860 bce890','b09020 e0c040 f8e488','c06a18 ee9a34 fcc87c','b83a1c e8603c fca080','96162a d83046 ff8080')):
            z=k_&(seg==i);q=ramp(np.clip(.5+.4*((r-66)/28),0,.99),hx(c),.7);im[z]=q[z]
        im[k_&(np.abs(u*6-np.round(u*6))<.03)]=(40,20,30);txt(im,(86,232),'LOW',VT(32),(140,250,200),'mm',(6,20,20));txt(im,(212,232),'HIGH',VT(32),(255,130,130),'mm',(30,6,10));dial._d=im.copy()
    cx,cy=150,214;a=math.pi*(1-cl(k+.012*math.sin(t*21)));e=(int(cx+84*math.cos(a)),int(cy-84*math.sin(a)))
    cv2.line(im,(cx,cy),e,(30,10,20),9);cv2.line(im,(cx,cy),e,(214,44,60),5);cv2.line(im,(cx-1,cy-1),(e[0]-1,e[1]-1),(255,150,140),1);cv2.circle(im,(cx,cy),12,(20,16,26),-1);cv2.circle(im,(cx,cy),9,(150,158,176),-1);cv2.circle(im,(cx-2,cy-3),4,(236,240,248),-1)
    for i,(s,on) in enumerate(ticks):
        y=250+i*33
        if on<=0:continue
        x=int(lp(320,34,on));im[y+3:y+31,x+3:min(W,x+236)]=(4,10,12);im[y:y+28,x:min(W,x+232)]=(18,16,24);im[y+2:y+26,x+2:max(x+2,min(W,x+230))]=(246,240,224)
        if on>=1:cv2.rectangle(im,(x+9,y+6),(x+25,y+21),(50,40,60),2);p=[np.array([(x+11,y+14),(x+17,y+21),(x+31,y+2)],np.int32)];cv2.polylines(im,p,False,(90,10,20),6);cv2.polylines(im,p,False,(226,44,60),4);txt(im,(x+38,y+14),s,VT(32),(30,22,40),'lm')
    return im
# ------------------------------------------------ two doors
def _hall():
    im=ramp(np.clip(.46+.04*noise(H,W,20,28)+.03*noise(H,W,2,29)+.22*np.exp(-((_Y-60)/70)**2)-.10*(_Y>260),0,.99),hx('16202c 243444 385062 547286 789aa8 a6c4c8 d6e8e4'),.9).astype(np.uint8)
    im[262:268]=(230,238,236);im[268:271]=(30,40,52);fl=ramp(np.clip(.40+.05*noise(H,W,2,31)+.09*((np.floor((_X-150)/(1+np.maximum(_Y-392,0)/70)/34)+np.floor((_Y-396)/24))%2)+.18*np.exp(-((_X-150)/90)**2),0,.99),hx('141826 222a3c 38445a 566880 8096a8 b0c2cc'),.9);k=_Y>=396;im[k]=fl[k];im[394:397]=(14,16,26);return im
HALL=_hall()
def _tube(im,cx,cy,sc,t):
    w,h=int(17*sc),int(120*sc);k=rbx(cx-w,cy-h//2,cx+w,cy+h//2,w-1);u=(_X-cx)/w;mat(im,k,.75-.35*np.abs(u+.3),'5a7c90 94b8c6 cae4ea f2fcff');b=k&(_Y>cy-h*.12+1.5*np.sin(_X*.4+t*6))&(np.abs(u)<.80);mat(im,b,.62-.42*np.abs(u+.25)**1.3,'3a0610 6d0f1c a81e2a d63f3f f07a66',None);mat(im,rbx(cx-w-4,cy-h//2-14,cx+w+4,cy-h//2+16,4),.62-.35*np.abs(u+.3)+.1*np.sin(_X*1.2),'0a2a5a 164a94 2c74cc 60a4ee aed6ff');g=k&(np.abs(u+.55)<.08)&(_Y>cy-h*.3);im[g]=(255,255,255)
def _gantry(im,cx,cy,sc,t):
    d=np.hypot(_X-cx,_Y-cy);R=62*sc;l=((cx-_X)*.55+(cy-_Y)*.83)/R;mat(im,d<R,.66+.30*l,'4a566c 7c8aa0 aebac8 d6dee6 f4f8fa ffffff');mat(im,d<R*.62,.45-.30*l,'1a2230 344254 5a6c82 8a9cb0');mat(im,d<R*.52,.10+.12*l,'04060c 0c1220 18243a 28405a');a=t*7;
    for i in range(10):q=a-i*.11;cv2.circle(im,(int(cx+math.cos(q)*R*.57),int(cy+math.sin(q)*R*.57)),2,(120,255,230) if i<4 else (40,130,130),-1)
    mat(im,(np.abs(_X-cx)<R*.40)&(np.abs(_Y-cy-R*.26)<5*sc),.7-.06*(_Y-cy-R*.26),'5a3040 a05a64 d89088 f8c8b8')
def hall(t,o1,o2,hi=0):
    im=HALL.copy()
    for i,(cx,o,n1_,n2_) in enumerate(((78,o1,'BLOOD','TEST'),(222,o2,'SCAN',''))):
        x0,x1,y0,y1=cx-56,cx+56,184,396;im[y0-8:y1,x0-8:x1+8]=(20,24,36);im[y0-6:y1,x0-6:x1+6]=(196,208,212);im[y0-6:y0-4,x0-6:x1+6]=(246,250,250);k=(_X>=x0)&(_X<x1)&(_Y>=y0)&(_Y<y1);g=np.exp(-((_X-cx)**2/(2*46**2)+(_Y-250)**2/(2*90**2)));q=ramp(np.clip(.18+.70*g,0,.99),hx('2a140c 5c2c14 94501e cc8434 f0bc62 ffe8a8') if i==0 else hx('04202a 0a4450 14707a 34a4a4 7cd8cc d4fff0'),.9);im[k]=q[k]
        sub=im.copy();(_tube if i==0 else _gantry)(sub,cx,290,.86,t);im[k]=sub[k]
        w=int(112*(1-.84*o))                                         # sliding leaf
        if w>0:
            k2=(_X>=x0)&(_X<x0+w)&(_Y>=y0)&(_Y<y1);xx=_X-(x0+w-112);v=.60-.10*np.abs(xx/112-.5)+.03*noise(H,W,2,33)-.14*(np.abs(xx-56)<1)-.0003*(_Y-132);q=ramp(np.clip(v,0,.99),hx('2e1a30 54304c 80506a ac7a86 d6aca8 f6dcd0'),.8);im[k2]=q[k2];z=k2&(xx>34)&(xx<78)&(_Y>210)&(_Y<270);im[z]=(26,30,44);z=k2&(xx>37)&(xx<75)&(_Y>213)&(_Y<267);im[z]=(250,206,120) if i==0 else (120,226,214);z=k2&(np.abs(xx-100)<3)&(_Y>290)&(_Y<334);im[z]=(236,242,246);im[y0:y1,min(W-1,x0+w-1)]=(20,16,28)
        h=54 if n2_ else 32;ys=y0-14-h;on=(hi==i+1);im[ys-2:ys+h+2,cx-44:cx+44]=(12,14,24);im[ys:ys+h,cx-42:cx+42]=(196,40,60) if i==0 else (18,120,120)
        if on:cv2.rectangle(im,(cx-44,ys-2),(cx+43,ys+h+1),(255,236,150),2)
        txt(im,(cx,ys+15),n1_,VT(32),(255,250,236),'mm')
        if n2_:txt(im,(cx,ys+39),n2_,VT(32),(255,250,236),'mm')
        k=(_Y>=396)&(np.abs(_X-cx-0)<56+(_Y-396)*.4)&(BT<o*.45*np.clip(1-(_Y-396)/90,0,1));im[k]=np.clip(im[k]*.6+(np.array([255,200,110]) if i==0 else np.array([120,236,220]))*.4,0,255).astype(np.uint8)
    return im
# ------------------------------------------------ the scan
_ct=pk('ctim','/home/claude/px/vid/pe/a/');CTI=_ct['im'];PLG=_ct['plug']
def _scan():
    im=ramp(np.clip(.20+.05*noise(H,W,20,38)+.04*noise(H,W,2,39)+.30*np.exp(-((_X-150)**2+(_Y-230)**2)/(2*150**2)),0,.99),hx('060c14 0c1a28 163040 244c5c 3a6c78'),.9).astype(np.uint8);mat(im,rbx(8,92,292,384,10),.55+.35*(_Y<98)-.3*(_Y>376),'14161e 2a2e3a 4a505e 767e8e aab2be');im[104:372,18:282]=(4,6,10);return im
SCN=_scan();CTB=cv2.resize(CTI[14:282,18:282],(264,268),interpolation=0);_pl=PLG[14:282,18:282];PLC=(18+float(np.nonzero(_pl)[1].mean()),104+float(np.nonzero(_pl)[0].mean()))
def scan(t,k):
    """k 0..1 the slice appears"""
    im=SCN.copy();h=int(268*cl(k));a=CTB.copy();q=_pl;a[cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0]=np.maximum(a[cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0],200);a[q]=(44+18*BT[:268,:264][q][:,None]*np.array([1,1.1,1.3])+0).astype(np.uint8);im[104:104+h,18:282]=a[:h]
    if k<1:im[104+h-2:104+h,18:282]=(150,255,230)
    return im
