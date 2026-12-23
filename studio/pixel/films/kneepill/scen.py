"""places and moving parts for the knee pill film"""
import sys;sys.path[:0]=['/home/claude/px/vid/kneepill','/home/claude/px']
from kit import *
import facea as FA
HERE='/home/claude/px/vid/kneepill/';FA.LA=HERE+'a/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'));X,Y=X_,Y_
TL=np.tile(B8+.5,(160,60));BMW=TL[:H,:W];BV=TL[:VH,:VW]
dclip=lambda a:np.clip(a,0,255).astype(np.uint8)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
KIT,HOS,PHA,HAN,TWO,BAC,KNE,FI,PR,KP,KCT,STO,KDN=[pk(n) for n in('kit','hosp','phar','hand','two','back','knee','filt','prop','kt_props','kcut','sto','b_kidney')]
def vw(im,cx,cy,z):
    """camera on a canvas of any size; returns frame, world->screen"""
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=min(max(cx,w/2),w_-w/2);cy=min(max(cy,h/2),h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def stamp(v,a,m,x,y,al=None):
    """x,y = centre"""
    h,w=m.shape;x,y=int(round(x-w/2)),int(round(y-h/2));a0,b0,c0,d0=max(0,y),min(v.shape[0],y+h),max(0,x),min(v.shape[1],x+w)
    if a0<b0 and c0<d0:
        q=v[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x]
        if al is not None and al<1:k=k&(TL[a0:b0,c0:d0]<al)
        q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
def big(im,d,x,y,sc=1.,rot=0.,sh=None,al=None,f=None,at=None):
    """scaled/rotated sprite on any canvas; at = the sprite point that lands on x,y"""
    a,m=d['im'],d['m'];h,w=m.shape;p=at or (w/2,h/2);A=cv2.getRotationMatrix2D(p,rot,sc);A[0,2]+=x-p[0];A[1,2]+=y-p[1];s=(im.shape[1],im.shape[0]);a=cv2.warpAffine(a,A,s,flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
    if al is not None and al<1:m&=TL[:s[1],:s[0]]<al
    if sh:k=np.roll(np.roll(m,sh[1],0),sh[0],1)&~m;im[k]=(im[k]*.55).astype(np.uint8)
    im[m]=a[m] if f is None else dclip(a[m]*np.array(f));return m
def halo(im,x,y,r,col,k):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)+1),max(0,int(y-r)),min(im.shape[0],int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=(d<1)&(TL[y0:y1,x0:x1]<k*(1-d**1.4));s=im[y0:y1,x0:x1];s[q]=dclip(s[q]*.45+np.array(col)*.62)
def along(Q,u):
    u=cl(u)*(len(Q)-1);i=int(u);j=min(len(Q)-1,i+1);return Q[i]*(1-u+i)+Q[j]*(u-i)
def k1(t,K):
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:return lp(p,q,ss(t,a,b))
    return K[-1][1]
# ------------------------------------------------ small things: lithium = round silver bead, salt = white cube
def ballspr(r,pal,line):
    n=int(r)+3;z=np.zeros((2*n+1,2*n+1,3),np.uint8);M.blob(z,n,n,r,r,hx(pal),line);yy,xx=np.mgrid[-n:n+1,-n:n+1];return z,np.hypot(xx,yy)<=r+.9
LI={r:ballspr(r,'2a2c44 4c5068 7a8098 a8aec2 d4d8e4 fafcff',(12,10,30)) for r in range(3,19)}
def li(im,x,y,r=5,glow=0.):
    if glow>0:halo(im,x,y,r*2.6,(200,220,255),glow)
    a,m=LI[int(min(18,max(3,round(r))))];stamp(im,a,m,x,y);R=int(max(1,r*.28));xx,yy=int(round(x-r*.35)),int(round(y-r*.4))
    if 0<=xx<im.shape[1]-R and 0<=yy<im.shape[0]-R:im[yy:yy+R,xx:xx+R]=255
def scal(L,sc):
    o=[]
    for a,m in L:h,w=m.shape;s=(max(1,int(w*sc)),max(1,int(h*sc)));o.append((cv2.resize(a,s,interpolation=0),cv2.resize(m.astype(np.uint8),s,interpolation=0)>0))
    return o
SALT={s:scal(KP['salt'] if s<1.3 else KP['saltL'],s if s<1.3 else s*.42) for s in(.6,.8,1.,1.6,2.4)};RBC={s:scal(KP['rbc'],s) for s in(.45,.6,.75,.9,1.2,1.7,2.4)}
def salt(im,x,y,j,s=.8):L=SALT[s];stamp(im,*L[int(j)%len(L)],x,y)
def rbc(im,x,y,j,s=.75):L=RBC[min(RBC,key=lambda q:abs(q-s))];stamp(im,*L[int(j)%len(L)],x,y)
# ------------------------------------------------ the filter
def _tis():a,_,_=cells(600,370,32,25,hx('0a0826 120e38 1c164c 281f62 362a7a 483a94'),(4,3,18),seed=6,nuc=(6,4,[(24,14,60),(60,44,130),(130,110,210)],.8));return a
FBG=_tis();_yy,_xx=np.mgrid[0:600,0:370];FBG=dclip(FBG*np.clip(1.12-.0012*np.hypot(_xx-170,_yy-300),.45,1.15)[...,None])
wp=lambda q:np.stack([185+100*np.asarray(q)[...,0],300-100*np.asarray(q)[...,1]],-1)
AF,EF,TU=wp(FI['aff']),wp(FI['eff']),wp(FI['tub']);TAP=wp(FI['tap']);CUP=wp(FI['cup'])
def nrm2(Q,u,d=.02):a=along(Q,min(1,u+d))-along(Q,max(0,u-d));a=a/(np.linalg.norm(a)+1e-6);return np.array([-a[1],a[0]])
def _bases():
    o=[]
    for s in FI['fr']:im=FBG.copy();m=s['m'];q=np.roll(np.roll(m,7,0),5,1)&~m;im[q]=(im[q]*.45).astype(np.uint8);im[m]=s['im'][m];o.append(im)
    return o
FB=_bases()
def filt(t,op=1.,run=1.,jam=0.,ph=None,keep=True,hi=None):
    """op 1 open..0 tight; run = share that is filtered; jam = beads left in the blood"""
    i=int(np.argmin([abs(op-o) for o in FI['o']]));im=FB[i].copy();pid=FI['fr'][i]['pid'];rd=FI['rads'][i]*100;ph=t*.30 if ph is None else ph
    pu=.5+.5*math.sin(t*6.6);q=(pid==3)&(TL[:600,:370]<.28*pu*(.35+.65*op));im[q]=dclip(im[q]*1.18+16);r=np.random.default_rng(7)
    tight=op<.4;N=40
    for j in range(N):                    # red cells coming down
        a=r.uniform(-1,1);u=(j/N+ph)%1
        if tight and u>.32 and j%3:continue
        p=along(AF,u*.95);k=min(59,int(u*.95*59));p=p+nrm2(AF,u*.95)*a*max(0,rd[k]-8);rbc(im,p[0],p[1],j+int(t*5+j)%3,.75 if rd[k]>20 else .45)
    nb=16+int(44*jam)                     # beads and cubes in the blood; behind a tight gate they pile up
    for j in range(nb):
        a=r.uniform(-1,1);b=r.uniform()
        if tight or jam>0:u=.005+.27*b if j%5 else (b+ph)%1
        else:u=(j/nb+ph)%1
        k=min(59,int(u*59));p=along(AF,u)+nrm2(AF,u)*a*max(0,rd[k]-6)+np.array([1.6*math.sin(t*5+j),1.4*math.cos(t*4+j*2)])
        if j%5<2 and jam<.05 or j%5==1:salt(im,p[0],p[1],j,.6)
        else:li(im,p[0],p[1],4)
    for j in range(20):                   # and on, down the vessel beside the tubule
        u=(j/20+ph*.8)%1;p=along(EF,.10+.90*u)+nrm2(EF,.10+.9*u)*6*math.sin(j*2.4)
        if tight and j%2:continue
        rbc(im,p[0],p[1],j,.45)
    if jam>0:
        for j in range(int(26*jam)):u=(j/26+ph*.8+.013*j)%1;p=along(EF,.12+.88*u)+nrm2(EF,.12+.88*u)*7*math.sin(j*1.7+1);li(im,p[0],p[1],4)
    n=44;no=int(n*run+.5)
    for j in range(n):                    # filtered: into the cup, down the tube; some are taken back
        a=r.uniform(.2,2.94);off=r.uniform(-1,1)
        if j>=no:continue
        u=(j/n+t*.21)%1;st=CUP+np.array([math.cos(a),math.sin(a)*.9])*62;isl=j%2==0;back=keep and j%4<2 and True
        if u<.24:q=u/.24;md=CUP+np.array([math.cos(a)*.62,1.0])*82;p=st*(1-q)**2+2*q*(1-q)*md+q*q*TU[0]
        else:
            v=(u-.24)/.76*1.0
            if back and v>.46:            # through the wall, into the blood beside it
                w=(v-.46)/.54;s0=along(TU,.46);e0=along(EF,.62);c_=ss(w,0,.42);p=s0*(1-c_)+e0*c_+np.array([0,-10*math.sin(math.pi*c_)])
                if w>.42:p=along(EF,.62+.38*(w-.42)/.58)+nrm2(EF,.62+.38*(w-.42)/.58)*6*off
            else:p=along(TU,v)+nrm2(TU,v)*off*13
        if isl:li(im,p[0],p[1],5,.4 if hi else 0)
        else:salt(im,p[0],p[1],j+int(t*3),.8)
    return im
# ------------------------------------------------ inside the vessel, looking at the gate
TCX,TCY=150,236;_dx,_dy=X-TCX,Y-TCY;TR=np.hypot(_dx,_dy*.94)+1e-3;TA=np.arctan2(_dy,_dx);_nw=noise(256,256,9,3,.45);_nf=noise(256,256,5,4,.32);_n0=noise(H,W,10,6)
WP=hx('12030c 28060f 480b16 701420 982230 bc3a3e d85c50 ee8a6e fcb898');LPp=hx('2a0418 540c30 861c4c b63468 d85684 ee80a2 fab0c2 ffdce2')
def tun(t,op,speed=1.):
    rg=lerp_(26,86,op);wob=1+.035*np.sin(TA*3+t*2)+.02*np.sin(TA*5-t*3);R=TR/wob;lipw=lerp_(66,30,op);z=np.log(np.maximum(R,1)/40.);zz=z*3.2+t*speed*.8
    ai=((TA/np.pi*.5+.5)*256*3).astype(int)%256;zi=(zz*46).astype(int)%256;cel=_nw[zi,ai];edge_=np.abs(cel)<.13;fi=_nf[zi,(ai*2)%256]
    dep=np.clip((R-rg)/170,0,1);v=.16+.62*dep**.7+.07*fi-.14*edge_+.13*np.cos(TA+2.4)*dep;im=ramp(np.clip(v,0,.99),WP,.9)
    e=(R-rg)/lipw;lip=(e>0)&(e<1);fo=np.cos(TA*11+1.5*np.sin(TA*2)+.6*np.sin(t*2));pr=np.sin(np.pi*np.clip(e,0,1))**.6;v=.20+.52*pr+.16*fo*lerp_(1.,.35,op)*(1-e*.5)+.16*np.cos(TA+2.35)-.12*(1-pr)+.03*_n0;L=ramp(np.clip(v,0,.99),LPp,.9);im[lip]=L[lip]
    im[(np.abs(e-1)<.05)|(np.abs(e)<1.6/lipw)]=(26,4,18)
    ho=R<rg;g=np.exp(-((TR/(rg+1))**2)*1.6);v=.10+.50*g*(.6+.4*op)+.05*_n0;hp=ramp(np.clip(v,0,.99),hx('0a0420 1c0c30 40143c 742440 a83c40 d8683c f6a452'),.9);im[ho]=hp[ho]
    return im.astype(np.uint8)
lerp_=lambda a,b,k:a+(b-a)*k
def flow(im,t,op,n=30,beads=True,jam=0):
    """cells and beads carried away from us, through the hole"""
    rg=lerp_(26,86,op);r=np.random.default_rng(5);L=[]
    for j in range(n):
        a=r.uniform(0,6.28);o_=r.uniform(.25,.95);u=(t*lerp_(.40,.62,op)+r.uniform())%1;L.append((u,j,a,o_))
    for u,j,a,o_ in sorted(L):             # far ones first
        d=(1-u);R=rg*.75*o_+ (230*o_)*d**1.7;x,y=TCX+R*math.cos(a+.3*u),TCY+R*math.sin(a+.3*u);s=.42+2.0*d**1.5
        if u<.02:continue
        kd=j%5
        if kd<3:rbc(im,x,y,j+int(t*4),s)
        elif beads and kd==3:li(im,x,y,3+9*d**1.3)
        elif beads:salt(im,x,y,j,.6 if d<.3 else 1. if d<.55 else 1.6)
    for j in range(jam):                   # beads that cannot get through
        a=j*2.39996;R=rg+14+ (j*7.3)%46;x=TCX+R*math.cos(a)+2*math.sin(t*6+j);y=TCY+R*math.sin(a)+2*math.cos(t*5+j);li(im,x,y,7+j%4)
# ------------------------------------------------ the lithium gauge
def hud(v,t,lev,t0=None,dose=None,y=24):
    if t0 is not None:
        q=ss(t,t0,t0+.18)
        if q<=0:return
        y=int(lp(-44,y,q))
    x,w,h=12,246,34;a,b=max(0,y),max(0,y+h);bad=lev>.52
    if b<=0:return
    s=v[max(0,y+3):y+h+3,x+3:x+w+3];s[:]=(s*.4).astype(np.uint8);v[max(0,y-2):y+h+2,x-2:x+w+2]=(16,12,34);v[max(0,y-1):y+h+1,x-1:x+w+1]=(120,130,190);v[a:b,x:x+w]=(20,18,52) if not(bad and int(t*7)%2) else (70,14,34)
    if y>10:
        txt(v,(x+8,y+17),'LITHIUM',VT(32),(236,240,255),'lm');bx0=x+112;bw=126
        for i in range(18):f=(i+.5)/18;c=(46,190,130) if f<.52 else (240,176,50) if f<.64 else (226,52,62);on=f<=lev+.03;xx=bx0+i*7;v[y+9:y+25,xx:xx+6]=c if on else tuple(int(q*.28) for q in c);v[y+9:y+11,xx:xx+6]=tuple(min(255,int(q*1.25)) for q in c) if on else tuple(int(q*.4) for q in c)
        li(v,bx0+126*lev,y+17+math.sin(t*5)*.8,9)
    if dose is not None:
        q=ss(t,dose,dose+.16);yy=int(lp(-60,y+h+8,q))
        if yy>0:
            v[yy+3:yy+31,x+3:x+137]=(v[yy+3:yy+31,x+3:x+137]*.4).astype(np.uint8);v[yy-1:yy+29,x-1:x+135]=(120,130,190);v[yy:yy+28,x:x+134]=(20,18,52);txt(v,(x+8,yy+14),'DOSE',VT(32),(236,240,255),'lm');stamp(v,*CAPS,x+96,yy+14)
def mini(d,sc):
    a,m=d['im'],d['m'];ys,xs=np.nonzero(m);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];s=(int(m.shape[1]*sc),int(m.shape[0]*sc));return cv2.resize(a,s,interpolation=0),cv2.resize(m.astype(np.uint8),s,interpolation=0)>0
CAPS=mini(PR['li'][0],.42);IBS=mini(PR['ibu'][0],.36)
# ------------------------------------------------ his face
FA.PAL['K']=dict(SK=hx('2a100e 4c1e18 743826 985036 b66a48 cc845a dea074 eebc96 f8d6b6 feeacc'),LIP=hx('300c10 5e2024 883a34 a8544a c27464 da9680 eeb8a2'),IR=hx('140a06 2a160c 44260f 64391a 865026 a86c36 c8904e'),BR=hx('0e0808 1c1210 2e1e18 463026 604638'))
BHR=hx('0c0608 180e0e 261614 36201c 482c24 5c3a2e 74503e 906a54')
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'K');Xq,Yq=s.X,s.Y;ax=np.abs(Xq);b=np.tile(B8,(s.h//8+1,s.w//8+1))[:s.h,:s.w]+.5;n_=noise(s.h,s.w,1.5,8,.4);top=np.interp(ax,[0,10,22,29,38,48,58,66,74],[752,750,745,733,722,731,752,778,806]);low=682+15*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/27.)**2+((Yq-728)/8.)**2<1;q=np.clip(np.minimum((top-Yq)/5.,(Yq-low)/4.),0,1);k=s.m&~mo&(q>.05)&(q*1.35+.22*n_>b);lum=(s.im@np.array([.3,.59,.11]))/255.;v=.10+.42*lum+.075*n_;s.im[k]=FA.q_(v,BHR,b-.5)[k]
HEAD=Man('head')
def _bk():a=cv2.resize(KIT['wall']['im'][60:400,60:256],(W,H),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),5);return dclip(np.floor(a/20.+BMW[...,None]*.9)*20)
BACK=_bk()
SWT=[(np.random.default_rng(i).uniform(96,204),np.random.default_rng(i+50).uniform(120,170),np.random.default_rng(i+90).uniform(6,24)) for i in range(16)]
def face(t,dx=0,dy=0,bg=None,shade=None,sc=1.,**k):
    im=(BACK if bg is None else bg).copy();a=HEAD.face(**{q:(tuple(round(z,1) for z in w) if isinstance(w,tuple) else round(w,1)) for q,w in k.items()});br=1.3*math.sin(t*2.2);o=dil(np.pad(HEAD.m,2));stamp(im,np.zeros(o.shape+(3,),np.uint8)+np.array([20,8,14],np.uint8),o,150+dx,260+dy+br);stamp(im,a,HEAD.m,150+dx,260+dy+br)
    return im if shade is None else dclip(im*np.array(shade))
# ------------------------------------------------ the floor and the fall
def floorimg(h=520,tile=132.,sq=.80,oy=0):
    yy,xx=np.mgrid[0:h,0:W].astype(float);u=(xx+.10*yy)/tile+.35;w=(yy+oy)/(tile*sq)+.2;a=u-np.floor(u)-.5;b=w-np.floor(w)-.5;r=np.hypot(a,b);th=np.arctan2(b,a);c=np.hypot(np.abs(a)-.5,np.abs(b)-.5);n1=noise(h,W,20,4);n2=noise(h,W,1.2,5);id_=(np.sin(np.floor(u)*12.9+np.floor(w)*78.2)*437.5)%1
    v=.70+.06*n1+.03*n2+.05*(id_-.5)-.00035*yy;cr=np.minimum(np.abs(np.abs(a)-.5),np.abs(np.abs(b)-.5));v=v+.16*((a+.5<.03)|(b+.5<.035))-.10*((a>.465)|(b>.46));im=ramp(np.clip(v,0,.99),hx('5a5a86 7c80ac a0a6ca c0c6de dadfee eef1f7 fbfcfe'),.8)
    B=ramp(np.clip(v-.10,0,.99),hx('0c1040 141c66 1e3090 2c4cb8 4068d4 6088e6 8cacf2'),.8);G=ramp(np.clip(v,0,.99),hx('5c3208 8a5010 b87820 dca03a f4c860 fde49a'),.8)
    pet=(r<.30+.10*np.cos(4*th))&(r>.12);ring=np.abs(c-.32)<.030;ring2=np.abs(c-.25)<.012;dot=c<.13;lf=(np.abs(np.cos(2*th))<.33)&(r>.24)&(r<.36)
    for k in(pet,ring,ring2,dot,lf):im[k]=B[k]
    for k in(r<.075,c<.055):im[k]=G[k]
    ed=(np.abs(r-.30-.10*np.cos(4*th))<.010)|(np.abs(r-.12)<.010)|(np.abs(c-.13)<.009);im[ed]=(16,20,70);im[cr<.013]=(70,74,110)
    s=((xx+.55*yy)%190<120)&((yy-.12*xx)%150<118)&((xx+.55*yy)>150)&((xx+.55*yy)<520);im=im.astype(float);im[s]=im[s]*np.array([1.10,1.04,.90])+np.array([12,8,-6]);im[~s]*=np.array([.76,.77,.88]);return dclip(im)
FLOOR=floorimg()
def _tall():
    a=cv2.resize(KIT['wall']['im'][40:420,30:249],(W,H),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),3.2);a=dclip(np.floor(a/16.+BMW[...,None]*.9)*16);o=np.zeros((1180,W,3),np.uint8);o[:H]=a
    g=ramp(np.clip(np.linspace(.62,.40,140)[:,None]+.05*noise(140,W,14,3),0,.99),hx('4a2c08 744c10 a0741c c89a30 e4bc4c f4d468 fce488'),.9);o[H:H+140]=g;o[H-10:H+10]=np.where((TL[:20,:W]<np.linspace(0,1,20)[:,None])[...,None],o[H+10:H+30],o[H-10:H+10])
    b=ramp(np.clip(np.linspace(.95,.55,30)[:,None]+.03*noise(30,W,5,3),0,.99),hx('5a5a86 8084ac b0b6d0 d8dcea f6f8fc'),.8);o[H+140-30:H+140]=b;o[H+110:H+112]=(60,50,60);o[H+138:H+142]=(50,40,60);o[660:]=FLOOR;return o
TALL=_tall();FY0=660
TEAp=hx('3a1004 662008 943c10 bc5e1c dc8a34 f2b860 fee0a4')
def puddle(im,cx,cy,g,t,seed=3):
    if g<=0:return
    R=lerp_(8,128,g**.6);y0,y1=max(0,int(cy-R)),min(im.shape[0],int(cy+R)+1);yy,xx=np.mgrid[y0:y1,0:W].astype(float);a=np.arctan2((yy-cy)/.62,xx-cx);d=np.hypot(xx-cx,(yy-cy)/.62)/(R*(1+.10*np.sin(a*3+seed)+.07*np.sin(a*5+1)+.04*np.sin(a*9+2)));k=d<1;q=im[y0:y1];gr=(q@np.array([.3,.55,.15]))/255.;v=.20+.46*gr+.13*np.sin(xx/13+t*2+np.sin(yy/9))*np.sin(yy/8-t*1.4)*.6+.10*(1-d);w=ramp(np.clip(v,0,.99),TEAp,.8);q[k]=dclip(q[k]*.22+w[k]*.80)
    e=k&(d>.955);q[e]=(255,226,170) if False else dclip(q[e]*.4+np.array([250,200,130])*.6);e=(d>=1)&(d<1.03);q[e]=(q[e]*.5).astype(np.uint8);h_=k&(np.abs(d-.72)<.035)&(a>-2.7)&(a<-1.7);q[h_]=(255,248,226)
def drops(im,cx,cy,q,n=34,seed=9,vy=420,vx=230,g=900):
    r=np.random.default_rng(seed)
    for j in range(n):
        a,b,s=r.uniform(-1,1)*vx,-r.uniform(.25,1)*vy,r.uniform(2,6.5);x,y=cx+a*q,cy+b*q+.5*g*q*q
        if y>cy+26+30*r.uniform():continue
        s=max(1.5,s*(1-.35*q));c=(int(round(x)),int(round(y)));cv2.circle(im,c,int(s)+1,(40,12,6),-1);cv2.circle(im,c,int(s),(176,84,26),-1);cv2.circle(im,(int(x-s*.3),int(y-s*.35)),max(1,int(s*.4)),(255,214,140),-1)
def tea(im,d,x,y,sc,t,shk):
    """shimmer on the tea in his cup; at = cup centre"""
    m=d['tea'];ys,xs=np.nonzero(m);cx,cy=xs.mean(),ys.mean();return (x+(cx-d['cc'][0])*sc,y+(cy-d['cc'][1])*sc,(xs.max()-xs.min())/2*sc,(ys.max()-ys.min())/2*sc)
def held(im,d,x,y,sc,t,shk,rot0=0.,spill=0.):
    jx=shk*(4.2*math.sin(t*57)+2.2*math.sin(t*83+1));jy=shk*(3.*math.sin(t*69+2)+1.4*math.sin(t*41));ro=rot0+shk*4.*math.sin(t*61+.6);big(im,d,x+jx,y+jy,sc,ro,(8,10),at=d['cc']);ex,ey,rx,ry=tea(im,d,x+jx,y+jy,sc,t,shk)
    for i in range(3):
        q=(t*(1.2+1.6*shk)+i/3)%1;cv2.ellipse(im,(int(ex),int(ey)),(max(1,int(rx*.86*q)),max(1,int(ry*.86*q))),ro*-1,0,360,(250,186,96) if q<.6 else (190,96,34),1)
    if shk>.2:
        r=np.random.default_rng(int(t*9))
        for j in range(int(7*shk)):
            p=(t*3.1+j*.37)%1;s=-1 if j%2 else 1;xx=ex+s*(rx*.8+20*p*(1+j%3));yy=ey-26*p*(1+.4*(j%3))+70*p*p;c=(int(xx),int(yy));cv2.circle(im,c,3,(40,12,6),-1);cv2.circle(im,c,2,(206,110,40),-1)
    return ex,ey
# ------------------------------------------------ cards
def paper(v,x,y,w,h,k=1.):
    hh=max(3,int(h*k));y0=y+(h-hh)//2;q=v[y0+5:y0+hh+5,x+5:x+w+5];q[:]=(q*.5).astype(np.uint8);v[y0-2:y0+hh+2,x-2:x+w+2]=(22,18,40);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w] if y0+hh<=VH else (240,234,214);return y0,hh
def yearcard(v,x,y,n,k,t,w=108,h=92):
    y0,hh=paper(v,x,y,w,h,k)
    if k<.9:return
    v[y:y+28,x:x+w]=(44,84,190);v[y+27:y+29,x:x+w]=(20,30,90);txt(v,(x+w//2,y+14),f'YEAR {n}',VT(32),(250,250,255),'mm');cx,cy,R=x+w//2,y+78,40;yy,xx=np.mgrid[y+32:y+86,x+4:x+w-4];d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(cy-yy,xx-cx));k_=(d<R)&(d>R-13)&(yy<=cy);q=v[y+32:y+86,x+4:x+w-4]
    q[(d<R+2)&(d>R-15)&(yy<=cy+2)]=(30,24,50);g=(180-a)/180
    for lo,hi,c in((0,.55,(46,180,124)),(.55,.70,(236,172,50)),(.70,1.01,(220,56,60))):q[k_&(g>=lo)&(g<hi)]=c
    b=math.pi*(1-(.30+.03*math.sin(n*2.1)+.008*math.sin(t*9+n)));e=(int(cx+33*math.cos(b)),int(cy-33*math.sin(b)));cv2.line(v,(cx,cy),e,(30,20,40),3);cv2.circle(v,(cx,cy),4,(30,20,40),-1)
def tick(v,x,y,q,s=1.):
    a=[(x-12*s,y),(x-3*s,y+10*s),(x+15*s,y-12*s)];n=cl(q/.14)
    if n<=0:return
    for th,col in((9,(8,50,36)),(6,(40,200,130)),(2,(200,255,226))):
        p=[a[0],a[1] if n>.4 else (lp(a[0][0],a[1][0],n/.4),lp(a[0][1],a[1][1],n/.4))]
        if n>.4:p.append((lp(a[1][0],a[2][0],(n-.4)/.6),lp(a[1][1],a[2][1],(n-.4)/.6)))
        cv2.polylines(v,[np.array(p).round().astype(np.int32)],False,col,th)
# ------------------------------------------------ table cloth
def _cloth():
    u,w=X+.06*Y,Y-.05*X;a=(u%44<22).astype(float);b=(w%44<22).astype(float);n=noise(H,W,16,8);v=.80+.05*n+.03*np.sin(X*1.6)*np.sin(Y*1.6)-.15*a-.15*b+.04*noise(H,W,1.,2)-.0003*(Y-200);im=ramp(np.clip(v,0,.99),hx('2c4cac 4066c6 6a8cdc 98b2ea c4d4f4 e6edf9 fafbfe'),.8).astype(float);s=((X+.7*Y)%230<150)&((X+.7*Y)>120);im[s]=im[s]*np.array([1.04,1.0,.90])+np.array([8,4,0]);im[~s]*=np.array([.74,.76,.90]);return dclip(im)
CLOTH=_cloth();CLOTHN=dclip(CLOTH*np.array([.34,.36,.62])+np.array([4,4,20]))
def boxlab(d,s,scl_=1.):
    """write the drug name on the slanted front of the box"""
    im=d['im'].copy();t_=np.zeros((40,190,3),np.uint8);txt(t_,(95,20),s,VT(32),(255,255,255),'mm');q=t_.max(-1)>110;(x0,y0),(x1,y1)=d['fr'][0],d['fr'][1];cx,cy=(d['fr'][0][0]+d['fr'][1][0])/2+0,(y0+y1)/2+20;sl=(y1-y0)/(x1-x0);ys,xs=np.nonzero(q);yy=(ys-20+cy+(xs-95)*sl).round().astype(int);xx=(xs-95+cx-8).round().astype(int);im[yy,xx]=(60,24,40);return dict(im=im,m=d['m'])
IBOX=boxlab(PR['box'],'IBUPROFEN')
# ------------------------------------------------ see-through back
GPB=hx('0a0a2a 14143e 20205a 303078 44489a 6470c0 90a0e0')
def _backbase():
    im=bgd('070618 0d0b28 16123c 221c54 30286e',3,(150,250,120));im[::26]=dclip(im[::26]*1.14+4);im[:,::26]=dclip(im[:,::26]*1.14+4);s=BAC['skin'];m=s['m'];g=(s['im']@np.array([.3,.55,.15]))/255.;im[m]=dclip(im[m]*.3+ramp(np.clip(g*.74,0,.99),GPB,.9)[m]*.72)
    tr=m&(Y>316);im[tr]=ramp(np.clip(.30+.04*noise(H,W,12,3)+.03*np.sin(X*1.3),0,.99),hx('0a0a24 101034 181846 20205a'),.9)[tr];rim=dil(m)&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[rim]=(150,170,240);im[dil(tr)&~tr&m]=(130,150,230)
    for i in range(12):                       # spine, softly, down the middle
        y=60+i*20;q=((X-150)/9.)**2+((Y-y)/7.)**2<1;im[q]=dclip(im[q]*.7+np.array([60,64,110])*.6);q=(np.abs(Y-y-2)<2.5)&(np.abs(X-150)<17);im[q]=dclip(im[q]*.7+np.array([60,64,110])*.55)
    k=BAC['kid'];o=dil(k['m']);im[o]=(16,8,30);im[k['m']]=k['im'][k['m']];return im
BKB=_backbase();KC1,KC2=[np.array(q) for q in BAC['kc']];AOP=np.array(BAC['ao'],float);ULP,URP=np.array(BAC['ul'],float),np.array(BAC['ur'],float)
_ys,_xs=np.nonzero(BAC['skin']['m']&~BAC['trou']&(Y<310)&(Y>50)&(X>40)&(X<260));_r=np.random.default_rng(4);_i=_r.integers(0,len(_ys),64);SPR=np.stack([_xs[_i],_ys[_i]],1).astype(float)
def back(t,go,out,kg=0.):
    """go = time since the beads are called to the kidneys; out = kidneys glow"""
    im=BKB.copy();q=.5+.5*math.sin(t*7)
    if kg>0:
        for c in(KC1,KC2):halo(im,c[0],c[1],46+4*q,(255,190,110),.6*kg);k=BAC['kid'];
        z=np.isin(BAC['kidpid'],[0,1]);im[z]=dclip(BAC['kid']['im'][z]*(1.1+.2*q*kg))
        for c in(KC1,KC2):rr=(t*1.4)%1;cv2.circle(im,(int(c[0]),int(c[1])),int(24+26*rr),(255,226,150),2 if rr<.5 else 1)
    for j in range(64):
        s=SPR[j]+np.array([5*math.sin(t*1.3+j),5*math.cos(t*1.1+j*2)]);u=go*.95-(j%16)*.055
        if u<=0:p=s
        else:
            sd=j%2;c=(KC1,KC2)[sd];ur=(ULP,URP)[sd]
            if u<.5:q_=ss(u,0,.5);a0=AOP[min(39,int(28+(j%5)))];p=s*(1-q_)+a0*q_
            elif u<.8:q_=(u-.5)/.3;p=AOP[min(39,int(28+(j%5)))]*(1-q_)+c*q_
            else:q_=((u-.8)*.75)%1;p=along(ur,q_)
        li(im,p[0],p[1],4)
    return im
# ------------------------------------------------ knee from the side
KBGi=bgd('0a0a2c 12123e 1c1c56 2a2a72 3a3c90',9,(160,250,110));KBGi[::26]=dclip(KBGi[::26]*1.12+4);KBGi[:,::26]=dclip(KBGi[:,::26]*1.12+4)
def _kf():
    o=[]
    for f in KNE:
        im=KBGi.copy();s=f['s'];m=s['m'];g=(s['im']@np.array([.3,.55,.15]))/255.;im[m]=dclip(im[m]*.35+ramp(np.clip(g*.74+.02*np.sin(X*.9+Y*.9),0,.99),hx('0c1236 162052 223274 324a98 4a68ba 7090d6'),.9)[m]*.62);r=dil(m)&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[r]=(150,180,250);b=f['b'];im[dil(b['m'])]=(16,10,30);im[b['m']]=b['im'][b['m']];o.append(im)
    return o
KF=_kf()
def knee(t,i,hot):
    im=KF[i].copy();x,y=KNE[i]['pt'];x+=14;y-=6
    if hot>0:
        pu=.75+.25*math.sin(t*9);d=np.hypot(X-x,Y-y)/92;q=BMW<hot*pu*np.clip(1.15-d,0,.85);im[q]=dclip(im[q]*.5+np.array([255,60,40])*.65);q=(d<.5)&(BMW<hot*.6*pu*(1-d*1.6));im[q]=dclip(im[q]*.5+np.array([255,196,80])*.65)
        for j in range(3):
            rr=((t*.9+j/3)%1);cv2.circle(im,(int(x),int(y)),int(20+100*rr),(255,int(170*(1-rr)),70),2 if rr<.5 else 1) if hot>rr*.8 else None
    return im,(x,y)
# ------------------------------------------------ stomach, clock, night
SY0,SX0=np.mgrid[0:H,0:W].astype(np.float32)
STG=dclip(STO['im']*np.array([1.,.96,1.08]))
def stomach(t):
    w=6*np.sin(SY0/34.-t*9)*np.exp(-((SX0-190)/90)**2);z=5*np.sin(SX0/30.+t*7);im=cv2.remap(STG,SX0+w.astype(np.float32),SY0+z.astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);lum=cv2.remap(STO['lum'].astype(np.uint8),SX0+w.astype(np.float32),SY0+z.astype(np.float32),0)>0
    a=.30*math.sin(t*8);yl=226+(X-150)*a+5*np.sin(X/9.+t*12);k=lum&(Y>yl);v=.42+.16*np.sin(X/14.+t*5)*np.sin(Y/11.-t*6)+.10*np.sin((np.hypot(X-180,Y-270))/7.-t*10);im[k]=dclip(im[k]*.30+ramp(np.clip(v,0,.99),hx('2c3a06 4e6410 76921e a4bc38 d0dc6c f2f4b4'),.9)[k]*.74);e=k&(Y<yl+3);im[e]=(248,252,200)
    r=np.random.default_rng(3)
    for j in range(18):
        u=(t*r.uniform(.8,1.6)+r.uniform())%1;x=r.uniform(130,240);y=lp(310,226+(x-150)*a,u)
        if lum[int(y),int(x)]:cv2.circle(im,(int(x),int(y)),2+j%3,(238,246,180),1)
    return im
CKX,CKY=[float(q) for q in KIT['clock']]
def clockwall(t,blur=0.):
    im=KIT['wall']['im'].copy();R=32
    for i in range(12):a=i*math.pi/6;p=lambda r_:(int(round(CKX+r_*math.sin(a))),int(round(CKY-r_*math.cos(a))));cv2.line(im,p(R*.80),p(R*.98),(40,30,60),3 if i%3==0 else 1)
    for a,l,w in((t*.02+5.1,.52,4),(t*.25+1.0,.80,3)):cv2.line(im,(int(CKX),int(CKY)),(int(CKX+R*l*math.sin(a)),int(CKY-R*l*math.cos(a))),(40,24,50),w)
    a=int(t*4)*math.pi/8;cv2.line(im,(int(CKX),int(CKY)),(int(CKX+R*.8*math.sin(a)),int(CKY-R*.8*math.cos(a))),(220,50,60),1);cv2.circle(im,(int(CKX),int(CKY)),3,(220,50,60),-1)
    return im
def double(v,k,t):
    """two pictures that will not come together, softer and softer"""
    if k<=0:return v
    a=v.astype(np.float32);dx=int(round(k*(16+5*math.sin(t*5))));dy=int(round(k*5*math.cos(t*4)));o=(np.roll(a,(dy,dx),(0,1))+np.roll(a,(-dy,-dx),(0,1)))/2
    if k>.2:o=cv2.GaussianBlur(o,(0,0),.6+3.2*k)
    return dclip(np.floor(o/14.+BV[...,None]*.95)*14)
def _night():
    v=.12+.5*np.clip(Y/330,0,1)+.05*noise(H,W,30,4);im=ramp(np.clip(v,0,.99),hx('05051c 0a0c30 121a4c 1e2c6c 304690'),.9);r=np.random.default_rng(4)
    for i in range(70):x,y=int(r.uniform(4,296)),int(r.uniform(4,240));im[y:y+1+(i%5==0),x:x+1+(i%5==0)]=(250,246,220) if i%3 else (150,170,230)
    r=np.random.default_rng(9);x=0
    while x<300:
        w=int(r.uniform(16,34));h=int(r.uniform(26,84));im[272-h:272,x:x+w]=(12,14,40);im[272-h:272-h+1,x:x+w]=(50,60,110)
        for yy in range(272-h+6,268,9):
            for xx in range(x+4,x+w-4,7):
                if r.random()<.4:im[yy:yy+4,xx:xx+3]=(250,206,110)
        x+=w
    im[272:]=CLOTHN[272:]
    for a,b in(((0,0),(300,0)),((0,268),(300,268))):cv2.rectangle(im,(a[0],a[1]),(b[0],b[1]+12),(60,56,96),-1);cv2.line(im,(0,b[1]+12),(300,b[1]+12),(16,12,36),2);cv2.line(im,(0,b[1]+1),(300,b[1]+1),(130,130,180),1)
    cv2.rectangle(im,(146,0),(154,268),(60,56,96),-1);im[0:268,145]=(16,12,36);im[0:268,155]=(16,12,36);im[0:268,147]=(130,130,180);return im
NIGHT=_night()
