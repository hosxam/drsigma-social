"""pushed air: why a ventilation bag feeds a tension pneumothorax. Orange = pushed air, teal = air he pulls in himself."""
from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/halfsentence')
import facepe as FP
D=os.path.dirname(os.path.abspath(__file__))+'/';_b=kit._b
pk=lambda n:pickle.load(open(D+'a/'+n+'.pkl','rb'))
C,DUR=cues('pushedair',dict(every=('every hand',0,-.06),one=('one doctor',0,-.08),wait=('wait',0,-.06),listens=('she listens',0,-.08),left=('the left',0,-.05),right=('the right',0,-.08),silent=('silent',0,-.06),now=('now when',0,-.08),pulls=('pulls',0,-.10),machine=('a machine',0,-.10),push=('pushes',0,-.10),torn=('and his',0,.36),tear=('the tear',0,-.08),slips=('air slips',0,-.06),around=('around the',0,-.08),cant=('and it',0,-.06),press=('its already',0,-.08),veins=('the big',0,-.05),
  so=('so put',0,-.08),sq=('and squeeze',0,.02),where=('where does',0,-.05),out=('out through',0,-.08),arent=('you arent',0,-.08),pump=('youre pumping',0,-.05),empty=('and his',1,-.05),sign=('one silent',0,-.08),drum=('hollow',0,-.05),fall=('and a',0,-.05),tens=('thats a',0,-.08),dont=('dont wait',0,-.06),let=('let the',0,-.08),needle=('a needle',0,-.10),finger=('finger',0,-.14),drain=('then a',0,-.08),climb=('his pressure',0,-.08),still=('and now',0,-.08),pas=('pass the',0,-.06)),1.0)
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(24,10,20)
PUSH=hx('5c1a04 c4560c ff9a30 ffe0a0');PULL=hx('08383c 1c8a88 5cd8c8 dcfff4');OR=(255,154,48);TL=(80,220,200);RD=(255,82,84)
HOOK,CHEST,TAP,WIDE,Q,Z,M,V,BAG=[pk(n) for n in('hook','chest','tap','wide','Q','Z','M','V','bag')]
HN=pickle.load(open('/home/claude/px/vid/coveredexit/a/hands.pkl','rb'));DOC=pickle.load(open('/home/claude/px/vid/halfsentence/a/doc.pkl','rb'))['li'][0]
def reramp(im,m,pal,ga=1.):
    g=np.clip((im@np.array([.3,.59,.11]))/255*ga,0,.999);h,w=g.shape;o=im.copy();b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];o[m]=pal[np.clip((g*len(pal)+b*.8).astype(int),0,len(pal)-1)][m];return o
GTE=hx('04181c 0a3238 145058 1e7278 2e9696 4cb8b0 7cd4c8 b0ebe0 defaf4 ffffff');GBL=hx('0a1440 162664 24408c 3860b0 5682cc 7ca4e0 a6c6f0 cfe2fa f0f8ff ffffff')
GVI=hx('180a30 321654 4e2a7c 6c44a4 8a64c4 a888dc c4ace8 dccdf4 f2eafc ffffff')
SCF=hx('060a22 0c1438 142052 1e3070 2c448c 3e5ca6 5676be 7492d0 98b0e0 c2d2f0');SCR=hx('04241c 0c4034 185c4c 287a66 3c9880 5cb69c 8ad0ba bce8da')
def _doc():
    d=DOC;im=d['im'].copy().astype(int);k=d['m']&(im[...,0]>im[...,1]+8)&(im[...,2]>im[...,1]+6)&(Y_>8);k=cv2.medianBlur(k.astype(np.uint8),3)>0;im=im.astype(np.uint8);o=reramp(im,k,SCF,1.35);o={w:FP.paint(o,d['P'],d['face'],o=op,worry=wr) for w,op,wr in(('a',.86,.55),('b',.12,.4))};return o,d['m']
DI,DM=_doc()
HD={n:(HN[n]['im'],HN[n]['m']) for n in('open','soft','point','g0','g1')}
GL={(n,c):reramp(HD[n][0],HD[n][1],p,1.0 if n=='point' else .86) for n in HD for c,p in(('t',GTE),('b',GBL),('v',GVI))}
def hand(im,n,c,x,y,sc,rot=0,flip=False,sleeve=None):
    a=GL[n,c];m=HD[n][1]
    if flip:a,m=a[:,::-1],m[:,::-1]
    mm=put(im,a,m,x,y,sc,rot)
    if sleeve is not None:                                # cuff of a scrub sleeve over the wrist end
        pass
    return mm
_BS={}
def ball(im,x,y,r,pal):
    key=(r,pal.tobytes())
    if key not in _BS:k=np.zeros((60,60,3),np.uint8);k[:]=(255,0,255);_b(k,30,30,r,pal,OL);k=k[18:43,18:43];_BS[key]=k,(k!=(255,0,255)).any(-1)
    a,m=_BS[key];x=int(round(x))-12;y=int(round(y))-12;ya,xa=max(0,-y),max(0,-x);yb,xb=min(25,im.shape[0]-y),min(25,im.shape[1]-x)
    if yb>ya and xb>xa:q=(slice(ya,yb),slice(xa,xb));s=im[y+ya:y+yb,x+xa:x+xb];s[m[q]]=a[q][m[q]]
def place(im,z,c,dx=0,dy=0,sel=None):
    y0,x0,a,m,d=c;y0+=dy;x0+=dx;h,w=m.shape;h_,w_=im.shape[:2];ya,xa=max(0,-y0),max(0,-x0);yb,xb=min(h,h_-y0),min(w,w_-x0)
    if yb<=ya or xb<=xa:return
    s=(slice(y0+ya,y0+yb),slice(x0+xa,x0+xb));q=(slice(ya,yb),slice(xa,xb));k=m[q]&(d[q]>z[s])
    if sel is not None:k=k&sel[s]
    im[s][k]=a[q][k];z[s][k]=d[q][k]
def full(c,h=520,w=300):
    M_=np.zeros((h,w),bool);y0,x0,a,m,d=c;M_[y0:y0+m.shape[0],x0:x0+m.shape[1]]=m;return M_
def arrow(v,x,y,dx,dy,c,L=26,w=6):
    n=math.hypot(dx,dy);u=np.array([dx,dy])/n;q=np.array([-u[1],u[0]]);p=np.array([x,y],float);s=[p,p-u*w*2+q*w*1.7,p-u*w*2+q*w*.7,p-u*L+q*w*.7,p-u*L-q*w*.7,p-u*w*2-q*w*.7,p-u*w*2-q*w*1.7];s=[np.array(s).round().astype(np.int32)];cv2.polylines(v,s,True,OL,4);cv2.fillPoly(v,s,c)
def tubeln(im,P,r,pal,dash=0):
    P=np.array(P,float)
    for w,i in((r*2+3,None),(r*2,1),(int(r*1.3),2),(max(1,int(r*.6)),3)):cv2.polylines(im,[(P-(0 if i is None else np.array([.3,.5])*i)).round().astype(np.int32)],False,OL if i is None else tuple(int(c) for c in pal[min(i,len(pal)-1)]),int(w))
CLR=hx('14444c 5ca0a8 a4d8da ecfcfa')
# ---------------------------------------------------------------- score
SQ=[C['sq']+.02,C['where']-.12,C['where']+.62,C['arent']+.10,C['pump']+.05,C['pump']+.62]
def BP(t):
    b=.90-.17*ss(t,.36,.7)-.17*ss(t,1.32,1.7)-.08*ss(t,C['press'],C['press']+1.4)
    for s in SQ:b-=.055*ss(t,s+.15,s+.45)
    b-=.09*ss(t,C['empty'],C['empty']+.9);b+=.20*ss(t,C['needle']+.45,C['finger']+.3)+.14*ss(t,C['finger']+.5,C['drain'])+.12*ss(t,C['drain']+.2,C['climb'])+.46*ss(t,C['climb']+.1,C['climb']+1.0);return cl(b,.05,.90)
def hud(v,t):
    b=BP(t);x,y,w,h=11,25,248,38;v[y+3:y+h+3,x+3:x+w+3]=(8,6,12);v[y:y+h,x:x+w]=(30,20,36);c=(94,226,150) if b>.7 else (255,190,70) if b>.42 else RD;v[y:y+h,x:x+4]=c;txt(v,(x+11,y+5),'BLOOD PRESSURE',SK,(236,214,220));n=30;k=int(round(b*n))
    for i in range(n):
        X0=x+11+i*8-(i*0);
        if X0+6>x+w-3:break
        v[y+18:y+32,X0:X0+6]=(58,42,64) if i>=k*29/n else c
        if i<k*29/n:v[y+18:y+20,X0:X0+6]=np.minimum(255,np.array(c)+50)
# ---------------------------------------------------------------- 3D bay shots
def sq_(t,s,d=.62):
    q=t-s;return ss(q,0,.18)*(1-ss(q,.30,d)) if q>=0 else 0.
def grip(im,x,y,q,sc=.50,rot=-78,c='t'):
    """gloved hand draped over the bag from above"""
    n='g1' if q>.35 else 'g0';a,m=GL[n,c],HD[n][1];put(im,a,m,x,y+5*q,sc,rot)
def bulge(im,x,y,r,k):
    """push the picture out round x,y: his right chest swelling under the jersey"""
    dx,dy=X_-x,(Y_-y)*1.15;d=np.hypot(dx,dy)/r;f=1-k*np.clip(1-d,0,1)**1.5;o=cv2.remap(im,(x+dx*f).astype(np.float32),(y+(Y_-y)*f).astype(np.float32),0);q=np.clip(1-d*1.1,0,1)*k;l=q*np.clip(-(dx*.6+dy*.8)/r*2.2+.15,-.6,1);return np.clip(o*(1+.75*l[...,None]),0,255).astype(np.uint8)
def hookim(t,ts=(.30,1.26),calm=False,off=0.):
    F=HOOK['F']
    if calm:i=0;q=0
    else:
        q=max(sq_(t,s) for s in ts);a,b=ts;i=0 if t<a+.05 else 1 if t<a+.13 else 2 if t<a+.42 else 3 if t<a+.55 else 4 if t<b+.05 else 5 if t<b+.13 else 6 if t<b+.45 else 7
    im=F[i].copy();w=0 if calm else .20*ss(t,ts[0]+.08,ts[0]+.34)+.26*ss(t,ts[1]+.08,ts[1]+.34);im=bulge(im,HOOK['sw'][0],HOOK['sw'][1]+14,74,w) if w>0 else im;b=HOOK['bag'][1];grip(im,b[0]+38+off*120,b[1]-58-off*110,q,.52,-122);return im
def steth(im,x,y,t,on):
    P=np.array(bez([(x,y),(x+20,y-46),(x+96,y-60),(x+190,y-190)],20));tubeln(im,P,4,hx('10101a 2c2c40 4c4c66 8c8caa'))
    for r,c in((17,OL),(15,(140,150,166)),(12,(208,218,228)),(9,(120,132,152)),(7,(236,242,248))):cv2.circle(im,(int(x),int(y)),r,c,-1)
    cv2.circle(im,(int(x)-3,int(y)-3),2,(255,255,255),-1)
    for i in range(3):
        q=((t*1.1+i/3)%1)
        if on:cv2.ellipse(im,(int(x),int(y)),(int(20+34*q),int(20+34*q)),0,0,360,TL if q<.7 else (40,140,136),2)
def wave(v,x,y,w,t,on):
    v[y-19:y+20,x-4:x+w+4]=(16,14,26);v[y-19:y-17,x-4:x+w+4]=TL if on else RD;xs=np.arange(w);r=np.sin(xs*1.9+t*31)*np.sin(xs*.83-t*17);e=np.clip(np.sin((xs/w*2-t*1.1)*6.283),0,1)**.8;yy=(y+(14*r*e if on else 0*r)).astype(int);cv2.polylines(v,[np.stack([xs+x,yy],1).astype(np.int32)],False,TL if on else RD,1 if on else 2)
# ---------------------------------------------------------------- the grab for the tube
def _tray():
    v=.42+.10*noise(H,W,18,3)+.05*noise(H,W,3,4)+.10*np.sin((X_+Y_*.5)/21+2*noise(H,W,40,5));im=ramp(np.clip(v,0,.99),hx('04201c 0a342c 124c40 1c6656 2c8270 48a08c 74beaa'),.9);e=(X_<26)|(X_>274);im[e]=ramp(np.clip(.6+.02*(X_%26-13)+.05*noise(H,W,2,6),0,.99),hx('2a3040 525a70 7e88a0 aeb8ca dfe6ee'),.8)[e];im[(np.abs(X_-26)<1.5)|(np.abs(X_-274)<1.5)]=OL;return im
TRAY=_tray()
def _tube():
    P=np.array(bez([(196,64),(206,190),(196,300),(112,396)],60));m=np.zeros((H,W),bool);im=np.zeros((H,W,3),np.uint8);d,_=polyd(X_,Y_,P)[:2];g=np.gradient(d);nx=np.sign(X_-np.interp(Y_,P[:,1],P[:,0]))
    v=.62-.30*nx*(d/9)+.10*np.sin(Y_/3.)*(d<9)*0+.05*noise(H,W,2,8);im=ramp(np.clip(v,0,.99),hx('2c6c78 5698a2 86bcc2 b4d8da dcf0ee ffffff'),.8);k=d<9;m|=k;im[k&(d<4.5)]=ramp(np.clip(v-.16,0,.99),hx('2c6c78 5698a2 86bcc2 b4d8da dcf0ee ffffff'),.8)[k&(d<4.5)]
    c=np.array([146,354]);a=np.radians(-46);u=(X_-c[0])*np.cos(a)-(Y_-c[1])*np.sin(a)*-1;w_=(X_-c[0])*np.sin(a)*-1+(Y_-c[1])*np.cos(a);q=(((X_-c[0])*.707-(Y_-c[1])*.707)/34)**2+(((X_-c[0])*.707+(Y_-c[1])*.707)/21)**2
    cu=q<1;im[cu]=ramp(np.clip(.75-.30*((X_-c[0])+(Y_-c[1]))/44+.05*noise(H,W,2,9),0,.99),hx('1c5a86 3a86b4 68b0d4 a0d4ea dcf4fc'),.8)[cu];im[cu&k&(d<5)]=(im[cu&k&(d<5)]*.8).astype(np.uint8);m|=cu
    k=(np.abs(X_-196)<15)&(np.abs(Y_-60)<17);im[k]=ramp(np.clip(.7-.03*(X_-196),0,.99),GBL,.7)[k];m|=k;k=(np.abs(X_-196)<21)&(np.abs(Y_-76)<4);im[k]=GBL[7];m|=k
    o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=OL;return im,m|o
TB,TBM=_tube()
def grab(t):
    a=C['every'];im=TRAY.copy();s=np.roll(np.roll(TBM,9,0),7,1);im[s]=(im[s]*.5).astype(np.uint8);im[TBM]=TB[TBM];k=ss(t,a+.05,a+1.0);j=3*math.sin(t*9)
    hand(im,'g1' if k>.8 else 'g0','v',lp(-150,78,k)+j,214,.72,8);k2=ss(t,a+.25,a+1.15);hand(im,'soft','t',lp(300,214,k2),lp(610,398,k2)+j,.80,24);k3=ss(t,a+.45,a+1.3);hand(im,'g1' if k3>.8 else 'g0','b',lp(450,240,k3)-j,lp(60,122,k3),.70,-14,True);return im
# ---------------------------------------------------------------- the doctor
WALL=bgd('0a2620 12382e 1c5042 2c6c5a 448a74',5,(60,90,130))
_t=(np.abs((Y_/34)%1-.5)>.47)|(np.abs((X_/34)%1-.5)>.47);WALL[_t&(Y_>210)]=(20,60,50)
def docim(t,hd=0.,x=150):
    im=WALL.copy();put(im,DI['b' if t%2.6>2.46 else 'a'],DM,x,300+1.5*math.sin(t*2.4),1.06)
    if hd>0:hand(im,'open','t',lp(330,204,hd),lp(660,372,hd),1.0,-4)
    return im
# ---------------------------------------------------------------- pull and push
def _halfbg(p,s):return bgd(p,s,(150,130,120))[:260]
BG1=_halfbg('06181c 0a262a 103a3c 1a5250 2a706a',3);BG2=_halfbg('1e0a08 341208 542008 783208 a04c10',4)
def half(i,bg):
    im=bg.copy();z=np.full((260,W),-8.);L=M['F'][i]
    for n in('back','dia','ll','rl','air','ijv','ht'):place(im,z,L[n])
    y0,x0,a,m,d=L['front'];r=im[y0:y0+m.shape[0],x0:x0+m.shape[1]];k=m&(RIM[y0:y0+m.shape[0],x0:x0+m.shape[1]]<.34);r[k]=a[k];return im
_HF={}
def hf(i,w):
    if (i,w) not in _HF:_HF[i,w]=half(i,BG1 if w==0 else BG2)
    return _HF[i,w].copy()
def pullpush(t):
    b1=.5-.5*math.cos(6.283*(t-C['now'])/1.25) if t<C['machine'] else .5-.5*math.cos(6.283*(t-C['machine'])/1.25);i=int(round(5*b1));A=hf(i,0);up=math.sin(6.283*(t-C['now'])/1.25)>0
    if t>C['pulls']-.5:
        o=7*b1
        for y,s in((92,.0),(128,.3)):arrow(A,68-o,y,-1,0,TL,24,6);arrow(A,232+o,y,1,0,TL,24,6)
        arrow(A,150,226+o,0,1,TL,24,6)
    for k in range(9):
        q=(t*.9+k/9)%1;ball(A,150+(14*math.sin(k*2.2))*(1-q),6+62*q,2 if k%2 else 3,PULL)
    q=sq_(t,C['push']-.02,.60)+sq_(t,C['push']+.68,.6) if t>C['push']-.1 else 0;Bm=hf(int(round(4*q)),1);tubeln(Bm,bez([(150,64),(150,14),(168,22),(196,22)],12),6,CLR);f=BAG[int(round(3*min(1,q)))];put(Bm,f['im'],f['m'],216,38,.62);grip(Bm,250,8,q,.40,-122)
    for k in range(12):
        u=(t*1.5+k/12)%1;p=np.interp(u,[0,.35,1],[190,150,150]),np.interp(u,[0,.35,1],[22,24,92])
        if q>.05:ball(Bm,p[0]+3*math.sin(k*2.),p[1]+2*math.cos(k*3.),3 if k%2 else 2,PUSH)
    if q>.05:arrow(Bm,150,104+6*q,0,1,OR,30,8)
    Bm=(Bm*(.30+.70*ss(t,C['machine']-.12,C['machine']+.15))).astype(np.uint8);im=np.concatenate([A,Bm],0);im[257:263]=(16,8,14);im[259:261]=(250,232,206);return im
# ---------------------------------------------------------------- inside: chest seen from his right front
QBG=bgd('12060e 220c18 381424 56202e 7a3438',7,(110,210,150));CAVB=ramp(np.clip(.30+.10*noise(H,W,16,3),0,.99),hx('10060c 220a14 3a121c 561e24'),.9)
_u=np.zeros((H,W),np.uint8)
for _j in range(9):_u|=full(Q['rl'][_j][1]).astype(np.uint8)
CAV=cv2.dilate(cv2.morphologyEx(_u,cv2.MORPH_CLOSE,np.ones((9,9))),np.ones((5,5)))>0;CAV&=~full(Q['dia'][3])|(Y_<330)
def _sp(n,md):
    r=np.random.default_rng(4);ys,xs=np.nonzero(cv2.erode(CAV.astype(np.uint8),np.ones((9,9))));o=[]
    for _ in range(8000):
        k=r.integers(len(ys));p=(xs[k],ys[k])
        if all((p[0]-a)**2+(p[1]-b)**2>md*md for a,b in o):o.append(p)
        if len(o)>=n:break
    return o
SPOT=_sp(110,10)
def pt(P,j):i=int(cl(j,0,7.99));return np.array(P[i])*(1-(j-i))+np.array(P[i+1])*(j-i)
def chest(t,j,b=0.,flow=0.,tube=0,front=.0,hole=1,hr=1.9,airc=None,blood=1.):
    """j 0 well .. 8 crushed; flow = pushed air running down the windpipe"""
    ji=int(round(cl(j,0,8)));bi=1 if b>.5 else 0;im=QBG.copy();z=np.full((H,W),-8.);place(im,z,Q['back'][bi*2]);g=z>-7;im[g]=(im[g]*.72+np.array([40,14,22])*.28).astype(np.uint8)
    place(im,z,Q['dia'][ji]);place(im,z,Q['ll'][ji][bi]);z1=z.copy();place(im,z,Q['rl'][ji][bi]);rm=z>z1+1e-6;cav=CAV&~rm;pr=cl(j/8)
    if airc is not None:pr*=airc
    if pr>.03:
        q=cav&(RIM<.10+.34*pr);im[q]=(im[q]*.35+np.array([255,150,54])*.62).astype(np.uint8);a=1.2+3*pr
        for i,(x,y) in enumerate(SPOT[:int(len(SPOT)*pr)]):
            x+=a*math.sin(t*(4+i%5)+i*2.1);y+=a*math.cos(t*(3+i%7)+i*1.3)
            if cav[int(cl(y,0,H-1)),int(cl(x,0,W-1))]:ball(im,x,y,3 if i%3 else 4,PUSH)
    place(im,z,Q['air'][ji]);place(im,z,Q['ijv'][ji]);place(im,z,Q['ht'][ji][int(t*hr*6)%6]);hx_,hy_=pt(Q['hole'],j)
    if hole:
        for r,c in((7,(255,150,120)),(6,(70,8,18)),(4,(14,4,12))):cv2.ellipse(im,(int(hx_),int(hy_)),(r,max(2,int(r*.7))),25,0,360,c,-1)
    T=pt(Q['tr'],j)
    if tube:
        P=np.concatenate([np.array(bez([(T[0][0]+34,14),(T[0][0]+8,20),(T[0][0],50),tuple(T[0])],10)),T[1:4]]);tubeln(im,P,4,CLR)
    if flow>0:
        P=np.concatenate([np.array([[T[0][0]+34,14],[T[0][0]+4,34]]),T,[[hx_,hy_]],[[hx_-22,hy_-6]]]);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        for i in range(int(26*flow)):
            u=((t*1.25+i/26)%1)*L[-1];ball(im,np.interp(u,L,P[:,0])+2*math.sin(i*2.6),np.interp(u,L,P[:,1])+2*math.cos(i*1.7),3 if i%3 else 4,PUSH)
    if front>0:
        y0,x0,a,m,d=Q['front'][bi*2];r=im[y0:y0+m.shape[0],x0:x0+m.shape[1]];k=m&(RIM[y0:y0+m.shape[0],x0:x0+m.shape[1]]<front);r[k]=a[k]
    return im,(hx_,hy_),T
def bagover(v,x,y,q,sc=.74):f=BAG[int(round(3*q))];put(v,f['im'],f['m'],x,y,sc);grip(v,x+36,y-34,q,.50,-122)
def slide(im,d):
    """make room beside his right side for needle and drain"""
    o=QBG.copy();k=(im!=QBG).any(-1)[:,:W-d];o[:,d:][k]=im[:,:W-d][k];return o
# ---------------------------------------------------------------- veins and heart close
SVX=14;ZBG=(QBG*.8).astype(np.uint8)
def _zb():
    im=ZBG.copy();z=np.full((H,W),-8.);place(im,z,Z['back']);g=z>-7;im[g]=(im[g]*.6+np.array([40,14,22])*.35).astype(np.uint8);place(im,z,Z['dia']);z1=z.copy();place(im,z,Z['ll']);place(im,z,Z['rl']);g=z>z1;im[g]=(im[g]*.74).astype(np.uint8);place(im,z,Z['air']);return im,z
Z['svc']=np.array(Z['svc'])+[SVX,0];ZI,ZZ=_zb();ZL=full(Z['rl'])|full(Z['ht'][0][0])
VEN=hx('24104c 4a2a8c 7c5cc8 c4b0f4')
def veins(t,lv,push,blood,hr=2.):
    """push 0..1 trapped air crowding in from his right; lv heart emptiness 0..4"""
    im=ZI.copy();z=ZZ.copy();place(im,z,Z['ht'][int(round(lv))][int(t*hr*6)%6]);fx=26+58*push
    q=~ZL&(X_<fx+10*np.sin(Y_/24+t*3))&(RIM<.16+.34*push);im[q]=(im[q]*.35+np.array([255,150,54])*.62).astype(np.uint8);r=np.random.default_rng(3)
    for i in range(34):
        x,y=r.uniform(4,fx),r.uniform(20,430);x+=3*math.sin(t*5+i);y+=3*math.cos(t*4+i*1.7)
        if not ZL[int(cl(y,0,H-1)),int(cl(x,0,W-1))]:ball(im,x,y,5 if i%3 else 4,PUSH)
    for P,n in((Z['svc'],10),(Z['ivc'],7)):
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        for i in range(int(round(n*blood))):
            u=((t*.8+i/n)%1)*L[-1]*(1 if push<.6 else .55);ball(im,np.interp(u,L,P[:,0])+5*math.sin(i*2.4)*(1-.6*push),np.interp(u,L,P[:,1]),4,VEN)
    return im
# ---------------------------------------------------------------- the tear, painted face on: lung surface with a flap
def _pleura():
    from scipy.spatial import cKDTree
    r=np.random.default_rng(8);gx,gy=np.meshgrid(np.arange(-1,9),np.arange(-1,14));P_=np.stack([(gx+.5*(gy%2))*42+r.uniform(-13,13,gx.shape),gy*42+r.uniform(-13,13,gx.shape)],-1).reshape(-1,2);U=X_+5*noise(H,W,9,1);Vv=Y_+5*noise(H,W,9,2)
    d,i=cKDTree(P_).query(np.stack([U,Vv],-1).reshape(-1,2),k=2);g=(d[:,1]-d[:,0]).reshape(H,W);c=P_[i[:,0]].reshape(H,W,2);dm=((U-c[...,0])*.6+(Vv-c[...,1])*.8)/30;v=.60-.20*dm+.05*noise(H,W,2,3)+.05*noise(H,W,26,4);al=noise(H,W,3.1,5);v-=.09*(al>.6)
    im=ramp(np.clip(v,0,.99),hx('5a1c30 843044 a8485a c86874 e08c90 f2b0aa fcd4ca'),.9);e=g<2.6;im[e]=ramp(np.clip(v-.30,0,.99),hx('4a1430 6e2444 8e3c5a b06078 d090a0'),.8)[e]
    cap=(np.abs(noise(H,W,11,6))<.055)&(g>4);im[cap]=(178,36,52);s=(noise(H,W,2.2,7)>2.3)&(g<8);im[s]=(62,36,60);h=((X_-74)/58)**2+((Y_-96)/26)**2;k=(h<1)&(RIM<.55*(1-h));im[k]=(255,238,226);return im
PLE=_pleura();TX,TY=152,250
_th=np.linspace(math.pi*.02,math.pi*.98,40);EDG=np.stack([np.cos(_th)*62*(1+.05*np.sin(_th*9)),np.sin(_th)*104*(1+.03*np.sin(_th*13))],1)    # free edge of the flap, hinge on top
def _hole():
    k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[(EDG+[TX,TY-44]).round().astype(np.int32)],1);k=k>0;s,_,_g=cells(H,W,17,15,hx('1a0612 32101e 52202c 74343c'),(150,70,76),5);v=(Y_-(TY-44))/104;im=(s*(.42+.50*np.clip(v,0,1))[...,None]).astype(np.uint8);d=((X_-TX)/30)**2+((Y_-TY-6)/40)**2;im[d<1]=(im[d<1]*.35).astype(np.uint8);im[d<.55]=(12,4,14);return im,k
HOI,HOM=_hole()
def flapim(t,a,flow=0.,back=0.,pal=PULL):
    """a: 0 shut .. 1 lifted; flow air streaming out at us, back = air trying to return"""
    im=PLE.copy();by=2.5*math.sin(t*2.2);im[HOM]=HOI[HOM];o=(cv2.dilate(HOM.astype(np.uint8),np.ones((5,5)))>0)&~HOM;im[o]=(120,24,40);r=np.random.default_rng(5)
    def out(front):
        for i in range(int(46*flow)):
            q=(t*1.05+i*.618)%1;an=r.uniform(.12,.88)*math.pi;R_=r.uniform(110,240);f=q>.30
            if f!=front:continue
            ball(im,TX+math.cos(an)*R_*q**1.3+8*math.sin(i),TY+14+math.sin(an)*R_*q**1.3*.95,int(3+5*q),pal)
    out(False);n=len(EDG);lift=1-.62*a;E=EDG*np.array([1+.10*a,lift]);E[:,1]-=26*a*np.sin(_th);E=E+[TX,TY-44];E[:,1]+=a*2*math.sin(t*21);sh=np.zeros((H,W),np.uint8);cv2.fillPoly(sh,[(E+[7,10+22*a]).round().astype(np.int32)],1);k=(sh>0)&(HOM|(RIM<.6));im[k]=(im[k]*.55).astype(np.uint8)
    f=np.zeros((H,W),np.uint8);cv2.fillPoly(f,[E.round().astype(np.int32)],1);f=f>0;y0=TY-44;sy=np.clip(((Y_-y0)/np.maximum(.2,lift-.2*a)+y0),0,H-1).astype(int);tx=PLE[sy,X_.astype(int)];im[f]=np.clip(tx*(1.+.22*a*np.sin(np.clip((Y_-y0)/70,0,1)*math.pi))[...,None],0,255).astype(np.uint8)[f]
    e=E.round().astype(np.int32)
    for w,c,dy in((11,OL,1),(8,(150,48,66),1),(5,(226,128,128),0),(2,(255,220,206),-1)):cv2.polylines(im,[e+[0,dy]],False,c,w)
    cv2.line(im,(TX-60,TY-44),(TX+60,TY-44),(120,34,52),2);out(True)
    if back>0:
        for i in range(16):
            q=(t*1.5+i*.618)%1;an=r.uniform(.15,.85)*math.pi;R0=lp(210,112,1-abs(1-2*q) if q>.5 else 2*q);R0=lp(220,104,min(1,q*2)) if q<.5 else lp(104,190,(q-.5)*2);ball(im,TX+math.cos(an)*R0*.9,TY-30+math.sin(an)*R0,5 if i%2 else 4,pal)
    return im
# ---------------------------------------------------------------- side of the chest
VBG=bgd('0c0a1e 16122e 241c46 382c62 544482',9,(170,220,140))
def _side(k):
    im=VBG.copy();z=np.full((H,W),-8.);L=V[k];hull=np.zeros((H,W),np.uint8);hull|=full(L['back']).astype(np.uint8)|full(L['front']).astype(np.uint8);hull=cv2.morphologyEx(hull,cv2.MORPH_CLOSE,np.ones((31,31)))>0;hull&=(Y_>70)&(Y_<420);im[hull]=CAVB[hull]
    b=V[k]['back'];zz=np.where(b[3],b[4],-9);place(im,z,L['dia']);far=(b[0],b[1],(b[2]*.55).astype(np.uint8),b[3]&(b[4]<-.0),b[4]);place(im,z,far);z2=z.copy();place(im,z,L['rl']);lm=z>z2;near=np.zeros((H,W,3),np.uint8);nz=np.full((H,W),-8.);place(near,nz,(b[0],b[1],b[2],b[3]&(b[4]>=-.0),b[4]));place(near,nz,L['front']);nm=nz>z;return im,near,nm,hull&~lm
SD={k:_side(k) for k in('bad','ok')}
SPV=[(int(x),int(y)) for x,y in zip(*np.random.default_rng(2).uniform([[70],[110]],[[290],[380]],(2,120)))]
r4,r5,r6=[np.array(V['mal'][i]) for i in(4,5,6)]
SITE=(r5+r6)/2
def side(t,air=1.,glow=0.,hd=0.,ok=0.,needle=0.):
    im,near,nm,gap=SD['bad'];im=im.copy()
    if ok>0:k=RIM<ok;im[k]=SD['ok'][0][k];gap=gap&~k|(SD['ok'][3]&k)
    q=gap&(RIM<.40*air);im[q]=(im[q]*.35+np.array([255,150,54])*.62).astype(np.uint8)
    for i,(x,y) in enumerate(SPV[:int(120*air)]):
        x+=4*math.sin(t*5+i);y+=4*math.cos(t*4+i*1.7)
        if gap[int(cl(y,0,H-1)),int(cl(x,0,W-1))]:ball(im,x,y,4 if i%3 else 3,PUSH)
    if glow>0:
        w=np.zeros((H,W),np.uint8)
        for a,b in((4,5),(5,6)):
            A,B=np.array(V['rib'][a]),np.array(V['rib'][b]);c=lambda P,s:P[np.abs(P[:,0]-SITE[0])<44]+[0,s];cv2.fillPoly(w,[np.concatenate([c(A,8),c(B,-8)[::-1]]).round().astype(np.int32)],1)
        k=(w>0)&(RIM<glow*.8);im[k]=(255,214,96)
    if hd>0:
        a,m=GL['point','t'],HD['point'][1];tip=HN['point']['tips'];x,y=lp(SITE[0]-180,SITE[0]-42,hd),lp(SITE[1]+180,SITE[1]+66,hd);put(im,a,m,x,y,.72,-38)
        near_=nm&((X_-SITE[0])**2+(Y_-SITE[1])**2<90**2);h=np.zeros((H,W),bool)
    im[nm]=near[nm]
    if hd>0:
        I=np.zeros_like(im);mm=put(I,a,m,x,y,.72,-38);k=mm&((X_-SITE[0])*.62-(Y_-SITE[1])*.79<-3);im[k]=I[k]
    return im
def needle(im,x,y,t,flow,L=120):
    """tip at x,y pointing right, slightly up"""
    I=Image.fromarray(im);d=ImageDraw.Draw(I);k=.16;p=lambda u,w:(x-u,y+u*k+w)
    d.polygon([p(L,-4),p(9,-4),p(0,2),p(L,4)],fill=(182,196,210),outline=OL);d.line([p(L,-2),p(9,-2)],fill=(250,252,255));d.polygon([p(L+34,-9),p(L,-7),p(L,7),p(L+34,9)],fill=(56,130,210),outline=OL);d.line([p(L+32,-6),p(L+3,-5)],fill=(180,220,255),width=2);im[:]=np.array(I)
    for i in range(int(22*flow)):
        q=(t*1.9+i*.618)%1;u=L+36+q*90;ball(im,*[a+b for a,b in zip(p(u,0),(0,(i%7-3)*5*q))],3 if i%2 else 4,PUSH)
def bottle(v,t,u):
    y0=int(lp(500,300,u));x0,w,h=184,72,122;v[y0+4:min(VH,y0+h+4),x0+4:x0+w+4]=(10,6,12);I=Image.fromarray(v);d=ImageDraw.Draw(I);d.rounded_rectangle((x0,y0,x0+w,y0+h),9,fill=(40,30,60),outline=OL,width=2);d.rectangle((x0+4,y0+56,x0+w-4,y0+h-6),fill=(56,96,170));d.rectangle((x0+4,y0+56,x0+w-4,y0+58),fill=(170,204,250));d.rectangle((x0+9,y0-9,x0+w-9,y0+5),fill=(236,226,230),outline=OL);d.rectangle((x0+33,y0-22,x0+39,y0+94),fill=(206,240,240),outline=OL);d.rectangle((x0+5,y0+10,x0+8,y0+h-12),fill=(130,116,170));v[:]=np.array(I)
    if u>.9:
        for i in range(12):
            q=(t*1.3+i/12)%1;y=y0+92-q*34;ball(v,x0+36+(8+18*q)*math.sin(i*2.4+t*2),y,2+int(2*q),PUSH)
def tiles(v,t,q3):
    for i,(s,t0) in enumerate((('AIR OUT',C['still']-.0),('DRAIN',C['still']+.28),('TUBE',C['pas']))):
        k=ss(t,C['still']-.06+i*.10,C['still']+.14+i*.10)
        if k<=0:continue
        x,y=int(lp(VW+10,132,k)),236+i*40;on=t>=t0+.1;v[y+3:y+36,x+3:x+129]=(10,6,12);v[y:y+33,max(0,x):x+126]=(246,234,212) if on else (84,70,96);v[y:y+33,max(0,x):max(0,x+26)]=(60,170,110) if on and i<2 else OR if on else (60,48,72);txt(v,(x+13,y+17),str(i+1),VT(32),(255,255,255),'mm');txt(v,(x+34,y+17),s,VT(32),(30,18,34) if on else (170,156,184),'lm')
# ---------------------------------------------------------------- film
def jt(t):
    j=2.4+.6*ss(t,C['slips'],C['cant'])+.5*ss(t,C['press'],C['press']+1)
    for s in SQ:j+=.75*ss(t,s+.10,s+.40)
    return min(8,j)
E_=('every','one','listens','now','torn','tear','around','cant','press','so','out','arent','empty','sign','tens','let','needle','finger','drain','climb','still')
def frame(t):
    c=C;t=float(t);h=True
    if t<c['every']:
        im=hookim(t);q0=min([t-s-.10 for s in(.30,1.26) if t>=s+.10] or [9]);dx,dy=shake(q0,3);x,y,z=keys(t,[(0,(150,286,1.12)),(.9,(142,296,1.20)),(c['every'],(128,312,1.36))]);v,p=view(im,x+dx,y+dy,z);LB(v,t,.04,c['every']-.05,"HE CAN'T",'BREATHE',None,RD)
        s=HOOK['sw']
        for a in(.36,1.32):
            if 0<t-a<.55:X,Y=p(*s);r=int(18+60*(t-a));cv2.ellipse(v,(int(X),int(Y)),(r,int(r*.7)),0,0,360,OL,5);cv2.ellipse(v,(int(X),int(Y)),(r,int(r*.7)),0,0,360,OR,3)
    elif t<c['one']:
        a=c['every'];v,p=view(grab(t),*keys(t,[(a,(160,240,1.12)),(c['one'],(168,262,1.40))]));LB(v,t,a+.05,c['one']-.05,'EVERY HAND WANTS','THE TUBE',None,OR)
    elif t<c['listens']:
        a=c['one'];w=c['wait'];im=docim(t,ss(t,w-.10,w+.10));dx,dy=shake(t-w-.08,5);x,y,z=keys(t,[(a,(150,226,1.16)),(w,(150,230,1.24)),(c['listens'],(158,246,1.34))]);v,p=view(im,x+dx,y+dy,z)
        if t<w+.62:q=card(v,t-a-.10,'INTUBATE','NOW',70);cross(v,t-w,*q)
        LB(v,t,w+.10,c['listens']-.05,'WAIT.','WHY?',None,RD)
    elif t<c['now']:
        a=c['listens'];b=.5-.5*math.cos(6.283*(t-a)/1.0);F=CHEST['F'][int(round(3*b))][1 if t%2.4>2.3 else 0];im=F.copy();e0,e1=CHEST['ear'];k=ss(t,c['right']-.10,c['right']+.22);on=t<c['right'];y_=lp(-40,0,ss(t,a+.05,a+.35));steth(im,lp(e0[0],e1[0],k),lp(e0[1],e1[1],k)+y_-10*math.sin(k*math.pi),t,on and t>a+.4)
        v,p=view(im,*keys(t,[(a,(160,196,1.16)),(c['left'],(178,226,1.44)),(c['right']-.1,(176,230,1.48)),(c['right']+.3,(130,230,1.48)),(c['now'],(126,234,1.56))]));wave(v,46,338,178,t,on)
        LB(v,t,a+.05,c['left']-.05,'SHE LISTENS','');LB(v,t,c['left'],c['right']-.05,'LEFT SIDE:','BREATH',None,TL);LB(v,t,c['right'],c['now']-.05,'RIGHT SIDE:','SILENT',None,RD)
    elif t<c['torn']:
        a=c['now'];im=pullpush(t);m=c['machine'];v,p=view(im,*keys(t,[(a,(150,186,1.30)),(m-.12,(150,184,1.34)),(m+.18,(150,372,1.42)),(c['torn']-.02,(150,372,1.46))]));h=False
        LB(v,t,a+.05,m-.05,'YOUR CHEST','PULLS AIR IN',None,TL);LB(v,t,m,c['torn']-.05,'A MACHINE','PUSHES',None,OR)
    elif t<c['tear']:
        a=c['torn'];im,H_,T=chest(t,2.4,.5+.5*math.sin(t*4),airc=.5);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(a+.5,(120,226,1.5)),(c['tear']-.2,(H_[0]+14,H_[1]+10,2.5)),(c['tear'],(H_[0],H_[1],4.2))]));LB(v,t,a+.05,c['tear']-.05,'HIS RIGHT LUNG','IS TORN',p(*H_),RD)
    elif t<c['around']:
        a=c['tear'];s=c['slips'];o=ss(t,s,s+.22);w=.22*ss(t,a+.45,a+.65)*(1-ss(t,a+.9,a+1.05));im=flapim(t,max(o,w),o);v,p=view(im,*keys(t,[(a,(150,240,1.75)),(s-.1,(150,250,1.45)),(c['around'],(150,272,1.12))]));LB(v,t,a+.05,s-.05,'LIKE A','ONE WAY VALVE',p(TX-6,TY+44),GOLD);LB(v,t,s,c['around']-.03,'AIR SLIPS OUT','',None,TL)
    elif t<c['cant']:
        a=c['around'];im,H_,T=chest(t,lp(2.5,3.2,ss(t,a,c['cant'])),.3,flow=0,airc=1.25);v,p=view(im,*keys(t,[(a,(84,226,1.9)),(c['cant'],(98,236,1.55))]));LB(v,t,a+.02,c['cant']-.03,'AROUND','THE LUNG',p(*SPOT[2]),OR)
    elif t<c['press']:
        a=c['cant'];im=flapim(t,.25*(1-ss(t,a,a+.10)),0,1);dx,dy=shake(t-a-.1,3);v,p=view(im,152+dx,266+dy,lp(1.30,1.45,(t-a)/1.4));LB(v,t,a+.03,c['press']-.05,"IT CAN'T",'COME BACK',None,RD,74)
        if t>a+.15:x,y=p(TX,TY+100);arrow(v,x,y+4+5*math.sin(t*9),0,-1,RD,34,9)
    elif t<c['so']:
        a=c['press'];u=ss(t,a+.2,a+1.4);im=veins(t,2*u,.25+.5*u,1-.45*u);S=Z['svc'][4];v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['veins'],(120,238,1.28)),(c['so'],(118,234,1.42))]));LB(v,t,a+.05,c['veins']-.05,'IT PRESSES ON','');LB(v,t,c['veins'],c['so']-.05,'THE BIG VEINS TO','HIS HEART',p(*S),OR)
        x,y=p(S[0]-22,S[1]);arrow(v,x-4+4*math.sin(t*8),y,1,0,OR,30,8)
    elif t<c['out'] or c['arent']<=t<c['empty']:
        q=max(sq_(t,s,.55) for s in SQ);j=jt(t);im,H_,T=chest(t,j,q,flow=max(q,.25) if t>SQ[0] else 0,tube=1);k=max([math.exp(-(t-s-.2)*8) if t>s+.2 else 0 for s in SQ]);a=c['so']
        if t<c['out']:
            cam=keys(t,[(a,(166,206,1.20)),(c['where'],(158,226,1.12)),(c['out'],(130,226,1.34))]);v,p=view(im,*cam);x,y=p(T[0][0]+34,14);bagover(v,min(x+44,200),98,q)
            LB(v,t,a+.05,c['where']-.05,'SO TUBE IN,','SQUEEZE THE BAG?',None,OR);LB(v,t,c['where'],c['out']-.05,'WHERE DOES','THAT AIR GO?',None,OR)
        else:
            dx=2.5*k*math.sin(t*50);cam=keys(t,[(c['arent'],(112,234,1.75)),(c['pump'],(110,236,1.55)),(c['empty'],(124,244,1.30))]);v,p=view(im,cam[0]+dx,cam[1],cam[2]);LB(v,t,c['arent']+.02,c['pump']-.05,"YOU AREN'T",'FILLING A LUNG',p(*(np.array(H_)+[14,6])));LB(v,t,c['pump'],c['empty']-.05,"YOU'RE PUMPING",'UP THE TRAP',None,RD)
    elif t<c['arent']:
        a=c['out'];im=flapim(t,ss(t,a,a+.15),1,0,PUSH);v,p=view(im,*keys(t,[(a,(160,232,1.55)),(c['arent'],(146,268,1.22))]));LB(v,t,a+.03,c['arent']-.05,'OUT THROUGH','THE TEAR',None,OR)
    elif t<c['sign']:
        a=c['empty'];u=ss(t,a+.1,a+1.0);im=veins(t,2+2*u,.8+.2*u,.5*(1-u),2.4);v,p=view(im,*keys(t,[(a,(168,270,1.45)),(c['sign'],(172,282,1.70))]));LB(v,t,a+.05,c['sign']-.05,'HIS HEART','RUNS EMPTY',None,RD)
    elif t<c['tens']:
        a=c['sign'];d=c['drum'];im=TAP['F'][int(t*1.2)%2].copy();e=TAP['ear'][0];T=[d+.12,d+.52,d+.92];k=max([math.exp(-abs(t-x)*16) for x in T]);hx_=e[0]-42;hy_=e[1]+90;on=ss(t,d-.3,d-.05)
        for x in T:
            if 0<t-x<.6:
                for g in(0,.10):
                    r=int(10+120*max(0,t-x-g));cv2.ellipse(im,tuple(int(i) for i in e),(r,int(r*.62)),-12,0,360,OL,4);cv2.ellipse(im,tuple(int(i) for i in e),(r,int(r*.62)),-12,0,360,GOLD,2)
        if on>0:hand(im,'point','t',lp(-80,hx_,on)-8*(1-k),lp(470,hy_,on)+10*(1-k),.74,-38)
        v,p=view(im,*keys(t,[(a,(160,210,1.14)),(d,(150,250,1.42)),(c['fall'],(150,250,1.36)),(c['tens'],(150,214,1.18))]));LB(v,t,a+.05,d-.05,'ONE SILENT SIDE','');LB(v,t,d,c['fall']-.05,'HOLLOW','AS A DRUM',None,GOLD);LB(v,t,c['fall'],c['tens']-.05,'A FALLING','PRESSURE',None,RD)
    elif t<c['needle']:
        a=c['tens'];d=c['dont'];l=c['let'];im=side(t,1.,ss(t,l+.15,l+.5)*(.8+.2*math.sin(t*6)));v,p=view(im,*keys(t,[(a,(170,250,1.14)),(d,(168,246,1.30)),(l,(166,240,1.22)),(c['needle'],(SITE[0],SITE[1],1.75))]))
        if d<=t<l:v[:]=(v*(1-.45*ss(t,d,d+.2)*(1-ss(t,l-.2,l)))).astype(np.uint8);q=card(v,t-d,'WAIT FOR','THE X-RAY',150);cross(v,t-d-.42,*q)
        LB(v,t,a+.03,d-.05,'TENSION','PNEUMOTHORAX',None,RD);LB(v,t,d+.45,l-.05,"DON'T WAIT",'');LB(v,t,l,c['needle']-.05,'LET THE AIR OUT','FIRST',None,TL)
    elif t<c['finger']:
        a=c['needle'];k=ss(t,a+.05,a+.32);o=ss(t,a+.36,a+.50);im,H_,T=chest(t,8-.9*o,0,airc=1-.25*o);im=slide(im,92);x,y=np.array(Q['mal'][5])+[106,-7];needle(im,lp(x-110,x,k),lp(y+18,y,k),t,o,56);v,p=view(im,*keys(t,[(a,(110,236,1.40)),(c['finger'],(100,238,1.58))]));LB(v,t,a+.02,c['finger']-.03,'A NEEDLE','',None,TL)
    elif t<c['drain']:
        a=c['finger'];k=ss(t,a,a+.35);o=ss(t,a+.40,c['drain']);im=side(t,1-.65*o,.55*(1-k),k,ok=0);
        if o>0:
            for i in range(26):
                q=(t*1.5+i*.618)%1;an=math.radians(195+(i*37)%130);ball(im,SITE[0]+math.cos(an)*110*q,SITE[1]+math.sin(an)*110*q,3+int(2*q),PUSH)
        v,p=view(im,*keys(t,[(a,(150,268,1.35)),(c['drain'],(158,250,1.60))]));LB(v,t,a+.05,a+.92,'OR A FINGER','',None,TL);LB(v,t,a+.97,c['drain']-.05,'THROUGH THE SIDE','OF THE CHEST',p(*SITE),TL)
    elif t<c['climb']:
        a=c['drain'];o=ss(t,a+.30,c['climb']);im,H_,T=chest(t,lp(7,.6,o),.5+.5*math.sin(t*4),airc=1-.4*o,hr=1.6,hole=0);im=slide(im,50);x,y=np.array(Q['mal'][5])+[56,-4];k=ss(t,a,a+.3);P=np.array(bez([(-10,y+120),(x-40,y+70),(x-26,y+8),(x+4,y),(x+20,y-40),(x+22,y-110)],40));n=max(2,int(40*k));tubeln(im,P[:n],5,CLR)
        for i in range(12):
            q=1-(t*1.4+i/12)%1
            if q*39<n:ball(im,*P[int(q*(n-1))],2,PUSH)
        v,p=view(im,*keys(t,[(a,(110,250,1.40)),(c['climb'],(140,256,1.14))]));bottle(v,t,ss(t,a+.05,a+.35));LB(v,t,a+.03,c['climb']-.05,'THEN A DRAIN','STRAIGHT AWAY',None,TL,74)
    elif t<c['still']:
        a=c['climb'];im=WIDE['F'][int(round(1-math.cos(t*4.4)))].copy();x,y=WIDE['bott']
        for i in range(5):q=(t*1.4+i/5)%1;ball(im,x+4*math.sin(i*2+t*3),y+14-26*q,2,PUSH)
        v,p=view(im,*keys(t,[(a,(140,292,1.13)),(c['still'],(134,290,1.24))]));LB(v,t,a+.03,c['still']-.05,'PRESSURE CLIMBS','',None,(94,226,150),74)
    else:
        a=c['still'];o=1-ss(t,a+.1,DUR-.75);im=hookim(0,calm=True,off=o);v,p=view(im,*keys(t,[(a,(150,262,1.24)),(DUR-.1,(150,286,1.12))]));tiles(v,t,0);LB(v,t,a+.03,c['pas']-.05,'IF HE STILL','NEEDS IT',None,TL);LB(v,t,c['pas'],DUR-.12,'NOW PASS','THE TUBE',None,TL)
    if h:hud(v,t)
    return cuts(v,t,C,E_[:-1]+('still',))
if __name__=='__main__':main('pushedair',frame,DUR,sys.argv)
