"""One gland, two ways out: papillary by the slow lymph drain, follicular through its broken capsule into the blood river."""
import sys;sys.path.insert(0,'/home/claude/px/vid/twoexits')
from scen import *
import kit
from facep import paint
C,DUR=cues('twoexits',dict(both=('both are',0,-.05),why=('so why',0,-.06),next=('turn up next',0,-.02),other=('and the other',0,-.08),bone=('in a bone',0,-.02),dep=('it depends',0,-.08),out=('way out',0,-.05),thy=('the thyroid has',0,-.08),drain=('a drain',0,-.05),river=('and a river',0,-.05),lym=('the drain is',0,-.08),thin=('thin',0,-.05),chk=('with checkpoints',0,-.08),nodes=('those are',0,-.05),pap=('the first cancer',0,-.08),common=('the common one',0,-.05),takes=('it usually',0,-.08),third=('in about a',0,-.08),near=('its in the nodes',0,-.05),fol=('the second is',0,-.08),grows=('it grows',0,-.05),cap=('a capsule',0,-.05),brk=('if it breaks',0,-.05),into=('into a blood',0,-.05),inr=('its in the river',0,-.05),goes=('and the river',0,-.08),lungs=('the lungs',0,-.05),bones=('the bones',0,-.05),so=('so a neck',0,-.08),clear=('doesnt clear',0,-.05),needle=('and for this',0,-.08),ndl=('a needle',0,-.05),brings=('it brings',0,-.08),cant=('it cant show',0,-.06),surg=('for that the',0,-.08),tk=('takes out',0,-.05),gl=('of the gland',0,-.02),most=('most thyroid',0,-.08),get=('get a new',0,-.08),chd=('checked',0,-.05),p2=('papillary',1,-.08),f2=('follicular',1,-.08),same=('same gland',0,-.06),two=('two exits',0,-.05)),tail=1.2)
c=C;LOOP=round(DUR-.45,3)
WA,WB,WN=pk('w_a'),pk('w_b'),pk('w_n');NK=pk('neck');BD=pk('body');SY=pk('syr');DR,RV=pk('drain'),pk('river');PT=NK['pt']
GRN=(92,226,150);REDR=(255,92,84);LILA=(226,130,236);AMB=(255,186,74);LN=(167,348)
def tint(im,k,col,a):im[k]=TW(im[k]*(1-a)+np.array(col)*a)
def paste(im,a,m,x0,y0):
    x0,y0=int(x0),int(y0);h,w=m.shape;H_,W_=im.shape[:2];a0,b0,a1,b1=max(0,-y0),max(0,-x0),min(h,H_-y0),min(w,W_-x0)
    if a0<a1 and b0<b1:q=im[y0+a0:y0+a1,x0+b0:x0+b1];k=m[a0:a1,b0:b1];q[k]=a[a0:a1,b0:b1][k]
def viewT(im,cx,cy,z,w0=VW,h0=VH):
    h_,w_=im.shape[:2];w,h=w0/z,h0/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(w0,h0),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def spr(im,d,x,y,sc=1.,rot=0.,anchor=None):
    a,m=d['im'],d['m'];h,w=m.shape;ax,ay=anchor if anchor else (w/2,h/2);H_,W_=im.shape[:2];A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;aa=cv2.warpAffine(a,A,(W_,H_),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W_,H_),flags=0)>0;s=np.roll(np.roll(mm,6,0),5,1)&~mm&(dz(H_,W_)<.7);im[s]=(im[s]*.5).astype(np.uint8);im[mm]=aa[mm];return mm
# ================================================================= the two women
def wall(pal,seed,side):
    X,Y=grid(960,300);im=rp(.44+.10*nz(960,300,30,seed)+.04*nz(960,300,2,seed+1)+.30*np.exp(-((X-(70 if side<0 else 230))**2+(Y-150)**2)/26000)-.12*Y/960,pal)
    if side<0:
        k=(X.astype(int)%34<2);im[k]=(im[k]*.72).astype(np.uint8);k=(X.astype(int)%34==2);im[k]=TW(im[k]*1.15)
    else:
        k=((X+Y).astype(int)%46<2)|((X-Y).astype(int)%46<2);im[k]=(im[k]*.74).astype(np.uint8)
    return im
WL=dict(a=wall('0e2a3a 163e50 22566a 347286 5492a2 86b6be b8d8d8',31,-1),b=wall('2a1024 40193a 5a2850 783c68 985684 b87ca2 d6a8c4',41,1))
SET=dict(a=WA,b=WB)
def eyepix(d,ex,ey):
    P=d['P'][:420];k=d['face'][:420];q=np.where(k,(P[...,0]-ex)**2+(P[...,1]-ey)**2,9);i=np.unravel_index(q.argmin(),q.shape);return i[1],i[0]
def glasses(a,d):
    p,q=eyepix(d,-.0425,.763),eyepix(d,.0305,.763)
    for x,y in(p,q):cv2.rectangle(a,(x-16,y-10),(x+16,y+13),(24,16,30),3);cv2.rectangle(a,(x-16,y-10),(x+16,y+13),(146,118,150),1);cv2.line(a,(x-11,y-6),(x-6,y-6),(255,240,236),1)
    cv2.line(a,(p[0]+17,p[1]-3),(q[0]-17,q[1]-3),(24,16,30),3);cv2.line(a,(p[0]+17,p[1]-4),(q[0]-17,q[1]-4),(146,118,150),1);cv2.line(a,(p[0]-17,p[1]-4),(p[0]-23,p[1]-5),(24,16,30),2);cv2.line(a,(q[0]+17,q[1]-4),(q[0]+21,q[1]-5),(24,16,30),2)
FC={}
def girl(w,k=1.,blink=False,gaze=(0,0),worry=.8,smile=0.,hand=True):
    """whole tall picture of one woman, eyes painted"""
    i=int(round(cl(k)*7)) if hand else -1;key=(w,i,blink,round(gaze[0]*6),round(gaze[1]*6),round(worry*3),round(smile*2))
    if key not in FC:
        if len(FC)>40:FC.clear()
        d=SET[w][i] if hand else WN[w];a=d['im'].copy();a[:420]=paint(d['im'][:420],d['P'][:420],d['face'][:420],o=.10 if blink else 1.0,worry=worry,gaze=gaze,smile=smile)
        if w=='b':glasses(a,d)
        m=d['m'];im=WL[w].copy();s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.55).astype(np.uint8);im[m]=a[m];FC[key]=(im,d['hand'])
    im,h=FC[key];return im.copy(),h
NKG=np.array(NK['full']['names']+[''])[NK['full']['pid']]
def lens(im,cx,cy,r,keep,t,kind,k2=0.,col=(210,240,255)):
    """a round look through scarf and cloth. kind neck: the gland in its place; hip: the pelvis"""
    if r<2:return
    x0,x1,y0,y1=int(cx-r-6),int(cx+r+7),int(cy-r-6),int(cy+r+7);x0,y0=max(0,x0),max(0,y0);X,Y=np.meshgrid(np.arange(x0,min(300,x1)),np.arange(y0,min(960,y1)));q=im[y0:y1,x0:x1];R=np.hypot(X-cx,Y-cy);k=R<r;kp=keep[y0:y1,x0:x1] if keep is not None else np.zeros_like(k);k&=~kp;q[k]=TW(q[k]*.12+np.array([14,16,44]))
    if kind=='neck':
        s=1.95;u=((X-LN[0])*s+PT['nod'][0]).astype(int);v=((Y-LN[1])*s+PT['nod'][1]).astype(int);ok=k&(u>=0)&(u<300)&(v>=0)&(v<520);u,v=np.clip(u,0,299),np.clip(v,0,519);d=NK['full'];z=ok&d['m'][v,u];q[z]=d['im'][v,u][z];n=NKG[v,u]=='nod';p=.5+.5*math.sin(t*8);tint(q,z&n,(255,216,120),.30+.25*p)
        if k2>0:
            x,y=PT['N'][1][4];x,y=(x-PT['nod'][0])/s+LN[0],(y-PT['nod'][1])/s+LN[1];g=k&(np.hypot(X-x,Y-y)<6.5*k2);q[g]=LILA;g=k&(np.hypot(X-x+1,Y-y+1)<3*k2);q[g]=(255,236,255);g=k&(np.abs(np.hypot(X-x,Y-y)-(8+6*((t*1.6)%1)))<1);q[g]=LILA
    else:
        d=BD['bone'];z=k&d['m'][y0:y1,x0:x1];q[z]=d['im'][y0:y1,x0:x1][z]
        if k2>0:
            x,y=HIP;dd=np.hypot(X-x,Y-y);g=z&(dd<26)&(dz(*dd.shape)<k2*(1-dd/27));tint(q,g,REDR,.7);g=k&(dd<8*k2);q[g]=(255,150,40);g=k&(np.hypot(X-x+2,Y-y+2)<3.5*k2);q[g]=(255,244,200);g=k&(np.abs(dd-(10+12*((t*1.4)%1)))<1.1);q[g]=AMB
    g=(np.abs(R-r)<1.6)&~kp;q[g]=col;g=(np.abs(R-r-2.8)<1.1)&~kp;q[g]=(20,20,44)
HIP=(216,694)
BLN=lambda t,o:2.75<(t+o)%4.1<2.87
def pair(t,ka,kb,y=0.,la=0.,lb=0.,nd=0.,hp=0.,lh=0.,ga=(0,0),gb=(0,0),z=1.,extra=None,smile=0.):
    """both women side by side; y slides hers (right) down to the hip"""
    v=np.zeros((VH,VW,3),np.uint8);P=[]
    for i,w in enumerate('ab'):
        im,h=girl(w,(ka,kb)[i],BLN(t,i*1.7),(ga,gb)[i],.8 if smile<=0 else .2,smile);lens(im,LN[0],LN[1],(la,lb)[i],None,t,'neck',nd if i==0 else 0)
        if i:lens(im,HIP[0]-8,HIP[1]+4,lh,None,t,'hip',hp)
        if extra:extra(im,w)
        bob=1.2*math.sin(t*2.1+i*2);q,p=viewT(im,152+(42*ss(y,60,300) if i else 0),282+(y if i else 0)+bob,z,134,VH);v[:,i*136:i*136+134]=q;P.append(lambda a,b,p=p,i=i:(p(a,b)[0]+i*136,p(a,b)[1]))
    v[:,133:137]=(18,14,28);v[:,134:136]=(240,232,214);return v,P
# ================================================================= score: how far from home each cancer is
def dist(t):
    a=[(0,0),(c['next'],0),(c['next']+.3,.30),(c['dep'],.30),(c['dep']+.35,0),(c['takes']+.1,0),(c['third']-.1,.30),(99,.30)];b=[(0,0),(c['bone'],0),(c['bone']+.35,1),(c['dep'],1),(c['dep']+.35,0),(c['into']+.1,0),(c['goes'],.16),(c['lungs']+.1,.66),(c['bones']-.02,.66),(c['bones']+.25,1.),(99,1.)]
    e=1-ss(t,LOOP-.05,LOOP+.3);return tuple(float(np.interp(t,*zip(*q)))*e for q in(a,b))
def hud(v,t):
    y=24;x0,w,h=14,242,60;v[y+4:y+h+4,x0+3:x0+w+3]=(6,6,10);v[y-2:y+h+2,x0-2:x0+w+2]=(236,228,210);v[y:y+h,x0:x0+w]=(16,16,34);txt(v,(x0+34,y+3),'DISTANCE FROM HOME',SK,(196,200,226))
    for i,(d,hj,sk,col) in enumerate(zip(dist(t),((84,182,160),(178,50,78)),((240,196,152),(168,104,70)),(GRN,REDR))):
        yy=y+21+i*24;cv2.circle(v,(x0+13,yy),8,(6,6,12),-1);cv2.circle(v,(x0+13,yy),7,hj,-1);cv2.ellipse(v,(x0+13,yy),(3,4),0,0,360,sk,-1)
        a,b=x0+38,x0+176;cv2.fillPoly(v,[np.array([(a-12,yy),(a-6,yy-6),(a,yy),(a-2,yy),(a-2,yy+6),(a-10,yy+6),(a-10,yy)],np.int32)],(250,226,170));v[yy-2:yy+3,a+4:b]=(48,50,82);e=int(lp(a+4,b,d));v[yy-2:yy+3,a+4:e]=col
        for q in(.30,.66,1.):xx=int(lp(a+4,b,q));v[yy-4:yy+5,xx-1:xx+1]=(120,124,160)
        cv2.circle(v,(e,yy),5,(6,6,12),-1);cv2.circle(v,(e,yy),4,col,-1);v[yy-2:yy,e-2:e]=(255,255,255)
        s='HOME' if d<.15 else 'NODE' if d<.45 else 'LUNG' if d<.85 else 'BONE'
        if i and .15<=d<.5:s='BLOOD'
        txt(v,(x0+w-4,yy+1),s,VT(32) if len(s)<5 else VT(32),col if d>=.15 else (214,214,230),'rm')
# ================================================================= the neck and its exits
_X,_Y=grid(520,300)
NBG=rp(.30+.10*nz(520,300,24,71)+.05*nz(520,300,3,72)+.25*np.exp(-((_X-110)**2+(_Y-170)**2)/20000),'0a0a20 121434 1e2050 2e3070 444890')
def names(k):return np.array(NK[k]['names']+[''])[NK[k]['pid']]
NM={k:names(k) for k in('full','plain','rest','lobe')}
def neck(t,which='full',g=0.,r=0.,dim=0.,flow=1.,nk=1.):
    """g lights the lymph drain, r lights the veins"""
    d=NK[which];im=NBG.copy();m=d['m'];s=np.roll(np.roll(m,8,0),7,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=d['im'][m];n=NM[which];L=np.isin(n,['lym','nds']);J=np.isin(n,['jug','tve','tv1','tv2'])
    if dim>0:k=m&~((L&(g>0))|(J&(r>0)));im[k]=TW(im[k]*(1-.62*dim)+np.array([14,14,44])*.62*dim)
    if r>0:
        K=np.isin(n,['car','tar']);l_=(im[K]@np.array([.3,.59,.11]))[:,None];im[K]=TW(im[K]*(1-.85*r)+(l_*np.array([.9,.95,1.5])+12)*.85*r)
        lum=(im[J]@np.array([.3,.59,.11]))/255.;q=rp(np.clip(lum*1.05,0,.99)[None],'2a0410 5a0a18 941a28 cc3436 f06452 ffa88c ffe4d2')[0];im[J]=TW(im[J]*(1-r)+q*r)
        if flow:
            for s_ in(-1,1):
                for i in range(16):
                    a,b,_,_=RS[i+20*(s_>0)];y=(a*560+t*300*(.8+.4*b))%560-20;x0=np.interp(y,[p[1] for p in PT['jugR']],[p[0] for p in PT['jugR']]);x=(x0 if s_>0 else 2*PT['isth'][0]-x0)+(b-.5)*11;xi,yi=int(x),int(y)
                    if 0<=yi<520 and 0<=xi<300 and J[yi,xi]:cv2.ellipse(im,(xi,yi),(4,3),0,0,360,(80,6,16),-1);cv2.ellipse(im,(xi,yi),(3,2),0,0,360,(255,132,104),-1)
    if g>0:
        tint(im,L&(dz(520,300)<g),(150,255,160),.30);p=.5+.5*math.sin(t*5);ed=cv2.dilate(L.astype(np.uint8),np.ones((3,3)))>0;k=ed&~L&(dz(520,300)<g*(.5+.4*p));im[k]=(190,255,180)
        for key,P in PT['P'].items():
            for i in range(3):u=(t*.28+i/3+.1*key[1])%1;j=int(u*(len(P)-1));x,y=P[j];cv2.circle(im,(int(x),int(y)),3,(16,50,24),-1);cv2.circle(im,(int(x),int(y)),2,(246,255,214),-1)
    return im
def ringat(v,x,y,r,q,col):
    if q<0:return
    e=int(r+36*(1-ss(q,0,.28))+1.5*math.sin(q*6));cv2.circle(v,(int(x),int(y)),e,(16,10,26),5);cv2.circle(v,(int(x),int(y)),e,col,2)
def tick(v,x,y,s,k,col=(70,240,150)):
    if k<=0:return
    P=[(x-s,y),(x-s*.3,y+s*.7),(x+s,y-s*.8)];n=k*2
    for w_,cc in((7,(10,30,22)),(3,col)):
        for i in range(2):
            e=cl(n-i)
            if e>0:a,b=P[i],P[i+1];cv2.line(v,(int(a[0]),int(a[1])),(int(lp(a[0],b[0],e)),int(lp(a[1],b[1],e))),cc,w_)
# ================================================================= the drain, travelling
_q=np.random.default_rng(4).random((60,4))
def drain(t,run=None,lodge=0.):
    """run: progress 0..1 of the cancer cells down the pipe; lodge: how many have stopped in the node"""
    im=DR.copy()
    for i in range(26):
        a,b,e,f=_q[i];u=(a+t*.030*(.7+.6*b))%1;x,y=pip(u);nx,ny=pnorm(u);o=(e-.5)*34;stamp(im,LYC[i%2],x+nx*o+2*math.sin(t+i),y+ny*o)
    if run is not None:
        for i in range(13):
            u=run-i*.045+.012*math.sin(t*1.3+i*2)
            if u<=0:continue
            if u<1:x,y=pip(u);nx,ny=pnorm(u);o=13*math.sin(i*2.6);x,y=x+nx*o,y+ny*o
            else:k=ss(u,1,1.09);a=pip(1);b=LODGE[i];x,y=lp(a[0],b[0],k),lp(a[1],b[1],k)+(1.1*math.sin(t*3+i) if k>=1 else 0)
            stamp(im,CP[(9,7,9,11,7)[i%5]],x,y)
    return im
# ================================================================= the capsule and the river
ESC=[]
for i in range(26):
    a,b,e,f=_q[30+i%30];ESC.append((i*.115,b,e,(9,7,9,11,7)[i%5]))
def river(t,k,esc=None,push=0.):
    im=RV.copy();stream(im,t)
    if push>0:                                     # the ball strains against its wall
        x0,x1,y0,y1=118,204,190,310;X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));w=np.exp(-((Y-BY_)/26.)**2)*np.clip((X-118)/60.,0,1)*push*5*(1+.25*math.sin(t*21));im[y0:y1,x0:x1]=cv2.remap(RV,(X-w).astype(np.float32),Y.astype(np.float32),0)
    breach(im,k,t)
    for i,(dl,b,e,r) in enumerate(ESC):
        if esc is None or esc<dl:continue
        q=esc-dl;s=ss(q,0,.42);x=lp(150,212+66*b,s);y=lp(BY_+(e-.5)*34,BY_+(e-.5)*22,s)+230*max(0,q-.34)*(.7+.5*b)
        if y<RH+20:stamp(im,CF[r],x+1.5*math.sin(t*6+i),y)
    return im
# ================================================================= her body as glass, the river through it
def _glass():
    d=WN['b'];g=(d['im'].astype(float)@np.array([.3,.59,.11]))/255.;im=rp(.30+.08*nz(960,300,24,91)+.04*nz(960,300,3,92),'0a0618 140a28 20103c 301a54');m=d['m'];q=rp(g*.62,'0c1034 161c50 242e70 38468e 5464aa 7c8cc6 b0bce2');im[m]=q[m];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(170,190,250)
    b=BD['bone'];bi,bm=b['im'].copy(),b['m'].copy()
    seg=(slice(585,632),slice(118,182));ai,am=bi[seg].copy(),bm[seg].copy();y=slice(632,679);k=am&~bm[y,seg[1]];bi[y,seg[1]][k]=ai[k];bm[y,seg[1]][k]=True      # the two lowest vertebrae reach the pelvis
    b['im'],b['m']=bi,bm;im[bm]=TW(bi*.62+np.array([20,24,70])*.38)[bm]
    return im
ART=[bez([(160,640),(162,662),(182,690),(206,728),(214,780),(216,960)],60),bez([(160,640),(156,662),(130,690),(100,728),(90,780),(86,960)],60)]
TRK=np.array(bez([(168,352),(186,346),(190,366),(176,376),(148,384),(134,404),(136,434)],40),float)
def _body():
    im=_glass()
    def tb(P,r,pal):
        P=np.array(P,float)[:,:2]
        for w_,cc in((r+2,pal[0]),(r,pal[1])):cv2.polylines(im,[P.astype(np.int32)],False,cc,int(w_*2))
        cv2.polylines(im,[(P-[r*.35,0]).astype(np.int32)],False,pal[2],max(1,int(r*.5)))
    for k in('vein','art'):m=BD[k]['m'];im[m]=BD[k]['im'][m]
    for P in ART:tb(P,3.5,((50,6,16),(196,44,44),(255,140,110)))
    m=BD['lung']['m'];im[m]=BD['lung']['im'][m]
    h=pickle.load(open('/home/claude/px/vid/pe/a/long.pkl','rb'))['heart'][0];s=760/890.4;y0,x0=h[0],h[1];hh,ww=h[2].shape[:2];cx,cy=(x0+ww/2-230)/890.4+.035,-((y0+hh/2-650)/890.4)-.10;px,py=150+cx*760,480-((cy+.005)/1.045-.418)*760;spr(im,dict(im=h[2],m=h[3]),px,py,s)
    tb(TRK,4.5,((20,12,50),(74,104,186),(170,196,238)));return im,(px,py)
BODY,HRT=_body();LUM=BD['lung']['m'];BOM=BD['bone']['m']&~LUM
MET=[(90,420),(108,476),(206,410),(222,462),(84,462)];BMET=[HIP,(150,608),(92,690),(152,662)]
FLOW=np.vstack([TRK,np.array(bez([(136,434),(138,450),(156,462),(158,440),(150,420)],14),float)]);TOB=np.vstack([np.array(bez([HRT,(160,430),(160,560),(160,640)],30),float),np.array(ART[0],float)[:28]])
def glow(im,m,k,col,a=.55):
    if k>0:z=m&(dz(*m.shape)<k);tint(im,z,col,a)
def spot(im,x,y,k,t):
    if k<=0:return
    r=int(9*k);cv2.circle(im,(int(x),int(y)),r+2,(70,20,6),-1);cv2.circle(im,(int(x),int(y)),r,(255,160,50),-1);cv2.circle(im,(int(x-2),int(y-2)),max(1,r//2),(255,240,190),-1);cv2.circle(im,(int(x),int(y)),int(12+9*((t*1.3+x*.01)%1)),(255,206,120),1)
def body(t):
    im=BODY.copy();l,b=c['lungs'],c['bones'];lk,bk=ss(t,l,l+.25),ss(t,b,b+.25);p=.5+.5*math.sin(t*6);glow(im,LUM,lk*(.45+.2*p),(255,120,70),.5)
    hz=np.zeros(BOM.shape,bool);hz[560:830]=True;glow(im,BOM&hz,bk*(.5+.2*p),(255,130,60),.55)
    for (x,y),i in zip(MET,range(9)):spot(im,x,y,ss(t,l+.05+i*.07,l+.2+i*.07),t)
    for (x,y),i in zip(BMET,range(9)):spot(im,x,y,ss(t,b+.05+i*.08,b+.2+i*.08),t)
    for P,n,v_,t0 in((FLOW,14,1.1,c['goes']-.3),(TOB,18,1.0,l+.25)):
        for i in range(n):
            u=(t-t0)*v_-i/n
            if u<0:continue
            j=int((u%1)*(len(P)-1));x,y=P[j];stamp(im,CF[5],x+3*math.sin(i*2.1),y)
    return im
# ================================================================= small things
GH=HA.astype(float);_l=(GH@np.array([.3,.59,.11]))/255.;GLV=dict(im=rp(np.clip(_l*1.05-.05,0,.99),'06142c 0e2850 1c4680 3068ac 508ed0 86b8ea c6e2fa'),m=HMk[...]>0)
FI=[]
def _faces():
    for w,sh,tn in(('a',0,0),('a',95,-22),('b',40,6)):
        d=WN[w];a=d['im'].copy();a[:420]=paint(d['im'][:420],d['P'][:420],d['face'][:420],o=1.,worry=.5);hj=d['cl']
        if sh:hs=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);hs[...,0]=np.where(hj,(hs[...,0].astype(int)+sh)%180,hs[...,0]);a=cv2.cvtColor(hs,cv2.COLOR_HSV2RGB)
        a[d['face']]=TW(a[d['face']].astype(float)+tn);x=WL[w].copy();x[d['m']]=a[d['m']];FI.append(x[118:358,48:252])
_faces()
def patients(v,t,t0,t1):
    """three patients; in one of them it is already in a neck node"""
    for i in range(3):
        k=ss(t,t0+i*.12,t0+.2+i*.12)
        if k<=0:continue
        on=i==1;l=ss(t,t1,t1+.2);cx,cy,r=48+i*87,int(lp(-60,178,k)),40;a=FI[i];s=2*r/240;A=np.float32([[s,0,cx-102*s],[0,s,cy-r]]);q=cv2.warpAffine(a,A,(VW,VH),flags=0);Y,X=np.mgrid[0:VH,0:VW];R=np.hypot(X-cx,Y-cy);m=R<r;v[(R<r+5)]=(14,12,26);v[m]=q[m]
        if not on and l>0:v[m]=TW(v[m]*(1-.55*l)+np.array([20,24,50])*.55*l)
        col=LILA if on and l>0 else (150,170,190);v[np.abs(R-r-2)<1.8]=col
        if on and l>0:cv2.circle(v,(cx+15,cy+24),int(6*l),(60,10,70),-1);cv2.circle(v,(cx+15,cy+24),int(5*l),LILA,-1);cv2.circle(v,(cx+15,cy+24),int(8+8*((t*1.6)%1)),(250,200,255),1)
def slide(v,t,t0,x,y,r,mode):
    """what the needle holds: loose cells (mode 0) ; the whole lump under the lens with its broken wall (mode 1)"""
    k=ss(t,t0,t0+.2);r=int(r*k)
    if r<3:return
    Y,X=np.mgrid[0:VH,0:VW];R=np.hypot(X-x,Y-y);m=R<r;v[R<r+7]=(12,10,24);v[(R<r+5)&(R>=r)]=(206,214,232);v[(np.abs(R-r-4.4)<.7)]=(90,100,130)
    if mode==0:
        q=np.zeros((VH,VW,3),np.uint8);q[:]=(236,224,240);n=nz(VH,VW,6,77);q[:]=rp(.7+.12*n,'c8a8cc dcc4e0 ecdcf0 f8f0fa');g=_q
        for i in range(17):
            a=i*2.4;d=(r-14)*math.sqrt((i+.5)/17);stamp(q,CF[(11,9,11,7)[i%4]],x+d*math.cos(a+.08*math.sin(t+i))+2*math.sin(t*1.7+i),y+d*math.sin(a)+2*math.cos(t*1.4+i*2))
        v[m]=q[m]
        q=t-c['cant']
        if q>0:                                    # the wall is not in the sample
            for i in range(36):
                a0=i*10
                if i%2==0 and i<q*90:cv2.ellipse(v,(x,y),(r-22,r-22),0,a0,a0+7,(60,30,70),4);cv2.ellipse(v,(x,y),(r-22,r-22),0,a0,a0+7,(250,250,255),2)
    else:
        im=river(1.3,1.,None);s=2*r/206.;A=np.float32([[s,0,x-128*s],[0,s,y-250*s]]);q=cv2.warpAffine(im,A,(VW,VH),flags=0);v[m]=q[m]
def grid10(v,t,t0):
    """ten lumps: ticks run over nearly all of them"""
    v[:]=BG10;d=NK['full'];s=.235
    for i in range(10):
        k=ss(t,t0+i*.03,t0+.14+i*.03);cx,cy=48+(i%3)*87,int(lp(-50,120+(i//3)*66,k))
        if i==9:cx=135
        y0,y1,x0,x1=cy-29,cy+29,cx-36,cx+36
        if y0<0:continue
        v[y0+3:y1+3,x0+3:x1+3]=(8,8,16);v[y0-1:y1+1,x0-1:x1+1]=(96,104,150);v[y0:y1,x0:x1]=TH10[i%2]
        q=c['get'];g=ss(t,t0+.36+i*.05,t0+.5+i*.05)
        if i<9:tick(v,cx+25,cy+20,9,g)
        else:
            if g>0:cv2.circle(v,(cx+26,cy+18),11,(20,14,30),-1);cv2.circle(v,(cx+26,cy+18),9,AMB,-1);txt(v,(cx+27,cy+19),'?',VT(32),(30,16,30),'mm')
        if t>q and i<9:a=ss(t,q,q+.2)*.6;v[y0-1:y1+4,x0-1:x1+4]=TW(v[y0-1:y1+4,x0-1:x1+4]*(1-a)+np.array([14,16,40])*a)
BG10=rp(.35+.10*nz(480,270,20,61),'0c1c30 14304a 1e4866 2e6484 4c88a4')
_t=neck(0.,'full');TH10=[cv2.resize(x[190:372,46:254],(72,58),interpolation=0) for x in(_t,_t[:,::-1])]
# ================================================================= the film
_YT,_XT=np.mgrid[0:960,0:300];NDP=(LN[0]+(PT['N'][1][4][0]-PT['nod'][0])/1.95-3,LN[1]+(PT['N'][1][4][1]-PT['nod'][1])/1.95)
def pipeA(im,w,t,k):
    """end picture: her exit drawn on her"""
    if k<=0:return
    if w=='a':
        P=np.array(bez([(LN[0]+4,LN[1]),(LN[0]+12,LN[1]-9),NDP],20),float);n=int(len(P)*k);[cv2.polylines(im,[P[:max(2,n)].astype(np.int32)],False,cc,ww) for ww,cc in((6,(8,40,30)),(4,(110,230,140)),(1,(240,255,224)))]
    else:
        z=LUM&(dz(960,300)<.9*k);z[:LN[1]+46]&=np.hypot(_XT-LN[0],_YT-LN[1])[:LN[1]+46]>46;im[z]=TW(BD['lung']['im']*.9)[z]
        for (x,y),j in zip(MET,range(9)):spot(im,x,y,ss(t,c['f2']+.5+j*.06,c['f2']+.65+j*.06)*(k>.98),t)
        for P in(np.array(bez([(168,356),(158,380),(150,430),(153,540)],40),float),np.array(bez([(154,392),(136,404),(122,408),(108,424)],20),float),np.array(bez([(151,410),(170,424),(182,428),(198,452)],20),float)):
            n=max(2,int(len(P)*k));[cv2.polylines(im,[P[:n].astype(np.int32)],False,cc,ww) for ww,cc in((13,(60,4,16)),(10,(196,36,44)),(2,(255,150,120)))]
            for i in range(5):
                u=(t*1.6+i/5)%1
                if u<k:x,y=P[int(u*(len(P)-1))];stamp(im,CF[5],x,y)
def frame(t):
    t=float(t)
    if t<c['dep']:
        e,n,o,b=c['why'],c['next'],c['other'],c['bone'];h=ss(t,-.12,.28);y=316*ss(t,o+.02,b+.02);la=36*ss(t,.36,.56)
        v,P=pair(t,h,h,y,la,la,ss(t,n,n+.15),ss(t,b,b+.18),42*ss(t,b-.28,b-.05),(.10,-.10) if t<e else (.16,.0),(-.02,-.10) if t<e else (-.16,0))
        for p in P[:1] if t>o else P:
            for q0 in(.26,1.35):
                q=t-q0
                if 0<q<.45:x,yy=p(*LN);cv2.circle(v,(x,yy),int(38+44*q),(255,226,150),2)
        LB(v,t,.04,c['both']-.04,'TWO WOMEN','THE SAME LUMP',None,GRN);LB(v,t,c['both'],e-.04,'BOTH ARE','CANCER',None,RED);LB(v,t,e,n-.04,'SO WHY DOES','ONE TURN UP',None,GOLD);LB(v,t,n,o-.02,'NEXT DOOR',"IN A NODE",None,LILA);LB(v,t,o+.02,c['dep']-.05,'AND THE OTHER','IN A BONE?',None,RED)
    elif t<c['lym']:
        a,o,th,d,r=c['dep'],c['out'],c['thy'],c['drain'],c['river'];g=ss(t,d,d+.25);rr=ss(t,r,r+.25);im=neck(t,'full',g,rr,.55*ss(t,d,d+.2)*(1-.0*rr));v,p=view(im,*keys(t,[(a,(150,262,2.1)),(a+.5,(150,262,1.12)),(th,(150,262,1.14)),(d,(156,268,1.5)),(d+.3,(178,262,1.55)),(r,(180,262,1.6)),(r+.3,(206,262,1.42)),(c['lym'],(202,272,1.34))]))
        q=t-a
        if t<th-.1:card(v,q-.05,'CANCER SPREADS','THE SAME WAY',96) if q>.05 else 0;cross(v,t-o,16,96,238,74)
        LB(v,t,o,th-.05,'IT DEPENDS ON','THE WAY OUT',None,GOLD);LB(v,t,th,d-.04,'THE THYROID','HAS TWO',p(150,300),GOLD);LB(v,t,d,c['lym']-.05,'A DRAIN','AND A RIVER',None,RED)
    elif t<c['pap']:
        a,th,k,n=c['lym'],c['thin'],c['chk'],c['nodes']
        if t<k:v,p=viewT(drain(t),*keys(t,[(a,(150,560,1.12)),(k,(150,668,1.32))]));LB(v,t,a+.04,th-.04,'THE DRAIN','IS THE LYMPH',None,GRN);LB(v,t,th,k-.04,'THIN','SLOW PIPES',None,GRN)
        else:
            im=neck(t,'full',1.,0,.75);v,p=view(im,*keys(t,[(k,(196,200,1.6)),(n,(192,330,1.6)),(c['pap'],(186,300,1.45))]))
            for i,(x,y) in enumerate(PT['N'][1]):
                q=t-k-.12-i*.19
                if q>0:X_1,Y1=p(x,y);cv2.circle(v,(X_1,Y1),int(19+30*(1-ss(q,0,.2))),(16,30,20),4);cv2.circle(v,(X_1,Y1),int(19+30*(1-ss(q,0,.2))),(236,255,190),2)
            LB(v,t,k+.03,n-.04,'CHECKPOINTS','ALONG THE NECK',None,GRN);LB(v,t,n,c['pap']-.05,'THE LYMPH','NODES',None,GRN)
    elif t<c['third']:
        a,m,k,e=c['pap'],c['common'],c['takes'],c['third'];run=.03+.10*ss(t,a,k)+1.62*max(0,t-k)/(e-k)*(1-.14*max(0,t-k)/(e-k));run=min(run,1.55);cy=pip(min(1,max(0,run-.1)))[1]+110*ss(run,.95,1.15)
        v,p=viewT(drain(t,run if t>a+.3 else .06),*keys(t,[(a,(150,150,1.9)),(a+.6,(150,210,1.12)),(m,(150,230,1.2)),(k,(150,330,1.3)),(k+.18,(150,cy,1.3)),(e,(150,cy,1.22))]))
        LB(v,t,a+.05,m-.04,'THE FIRST','PAPILLARY',None,LILA);LB(v,t,m,k-.04,'THE COMMON ONE','',None,LILA);LB(v,t,k,e-.05,'USUALLY TAKES','THE DRAIN',None,GRN)
    elif t<c['fol']:
        a,n=c['third'],c['near'];v,p=viewT(drain(t,1.55),*keys(t,[(a,(150,1190,1.12)),(n,(150,1170,1.16)),(c['fol'],(150,1130,1.4))]));v[:]=TW(v*.62);w=ss(t,n,n+.3)
        if w>0:q,_=viewT(drain(t,1.55),*keys(t,[(a,(150,1190,1.12)),(n,(150,1170,1.16)),(c['fol'],(150,1130,1.4))]));q=TW(q*lp(.62,1,w));v[240:]=q[240:]
        patients(v,t,a+.05,n);LB(v,t,a+.05,n-.04,'IN ABOUT','A THIRD',None,LILA);LB(v,t,n,c['fol']-.05,"IT'S IN THE","NODES NEARBY",None,LILA)
    elif t<c['goes']:
        a,g,cp,b,i_,r=c['fol'],c['grows'],c['cap'],c['brk'],c['into'],c['inr'];k=.0+ss(t,b+.10,b+.55);es=t-b-.42 if t>b+.42 else None;im=river(t,k,es,ss(t,cp+.3,b)*(1-ss(t,b+.1,b+.25)));dx,dy=shake(t-b-.12,6);z=keys(t,[(a,(98,250,2.3)),(a+.5,(104,250,1.2)),(g,(104,250,1.25)),(b-.1,(150,250,1.5)),(b+.12,(182,250,2.0)),(i_,(200,262,1.9)),(r,(226,330,1.5)),(c['goes'],(236,640,1.4))]);v,p=viewT(im,z[0]+dx,z[1]+dy,z[2])
        q=t-cp
        if 0<q<b-cp:
            x,y=p(BX_,BY_);R=int((BR+6)*z[2]);cv2.ellipse(v,(x,y),(R,int(R*1.02)),0,-90,-90+360*ss(q,0,.4),(255,250,220),3)
        LB(v,t,a+.05,g-.04,'THE SECOND','FOLLICULAR',None,AMB);LB(v,t,g,b-.04,'GROWS INSIDE','A CAPSULE',None,AMB);LB(v,t,b,i_-.04,'IF IT BREAKS','THROUGH',None,RED);LB(v,t,i_,r-.04,'INTO A','BLOOD VESSEL',None,RED);LB(v,t,r,c['goes']-.05,"IT'S IN","THE RIVER",None,RED)
    elif t<c['so']:
        a,l,b=c['goes'],c['lungs'],c['bones'];v,p=viewT(body(t),*keys(t,[(a,(160,352,2.0)),(a+.45,(152,380,1.35)),(l,(150,420,1.12)),(b-.12,(150,440,1.14)),(b+.22,(150,660,1.12)),(c['so'],(156,672,1.2))]));LB(v,t,a+.04,l-.04,'AND THE RIVER','GOES EVERYWHERE',None,RED);LB(v,t,l,b-.04,'THE LUNGS','',None,AMB);LB(v,t,b,c['so']-.05,'THE BONES','',None,AMB)
    elif t<c['needle']:
        a,k=c['so'],c['clear'];im,h=girl('b',1.,BLN(t,.3),(-.05,-.05),.7,hand=False);lens(im,LN[0]-8,LN[1]-2,46,None,t,'neck');lens(im,HIP[0]-14,HIP[1]+4,54*ss(t,k+.1,k+.35),None,t,'hip',ss(t,k+.3,k+.5));y=ss(t,k+.12,k+.5);v,p=viewT(im,*keys(t,[(a,(160,300,1.12)),(k+.1,(160,308,1.22)),(k+.5,(178,690,1.22)),(c['needle'],(184,706,1.3))]))
        x,yy=p(LN[0]+38,LN[1]+38);tick(v,x,yy,15,ss(t,a+.35,a+.6));card(v,t-a-.12,'NECK FEELS CLEAR','SO SHE IS CLEAR',362);cross(v,t-k-.02,16,362,238,74)
    elif t<c['brings']:
        a,n=c['needle'],c['ndl'];im=neck(t,'full');v,p=view(im,*keys(t,[(a,(196,300,1.3)),(n+.25,(206,300,1.8)),(c['brings'],(208,302,1.95))]));x,y=p(PT['nod'][0]+6,PT['nod'][1]-6);u=ss(t,n-.1,n+.16);j=2*math.sin((t-n)*40)*math.exp(-(t-n)*5) if t>n+.16 else 0;spr(v,dict(im=SY['im'],m=SY['m']),lp(x+130,x,u)+j,lp(y-90,y,u)+j,.62,34,SY['tip']);LB(v,t,a+.04,n-.04,'AND FOR','THIS ONE',None,AMB);LB(v,t,n,c['brings']-.05,"A NEEDLE CAN'T","SETTLE IT",None,RED)
    elif t<c['surg']:
        b,k=c['brings'],c['cant'];im=neck(t,'full',dim=.6);v,p=view(im,*keys(t,[(b,(206,300,1.9)),(k,(200,290,1.6)),(c['surg'],(200,290,1.7))]));x,y=p(PT['nod'][0],PT['nod'][1]);u=ss(t,b,b+.25);cv2.line(v,(x,y),(int(lp(x,135,u)),int(lp(y,212,u))),(230,236,250),2);slide(v,t,b+.05,int(lp(x,135,u)),int(lp(y,212,u)),102,0);q=t-k-.5
        if q>0:r=int(24*min(1,q/.12));cv2.circle(v,(135,212),r+3,(20,12,28),-1);cv2.circle(v,(135,212),r,(250,244,226),-1);txt(v,(137,213),'?',VT(48),(206,44,58),'mm') if r>20 else 0
        LB(v,t,b+.04,k-.04,'IT BRINGS','BACK CELLS',None,AMB);LB(v,t,k,c['surg']-.05,'IT CAN\'T SHOW A','BROKEN WALL',None,RED)
    elif t<c['most']:
        a,k,g=c['surg'],c['tk'],c['gl'];o=ss(t,k,k+.75);im=neck(t,'rest' if t>k-.02 else 'full');L=NK['lobe'];ox,oy=int(16*o),int(-64*o);w=ss(t,a+.05,k-.02)
        if t>k-.02:s=np.roll(L['m'],(oy+10,ox+8),(0,1))&(dz(520,300)<.6);im[s]=(im[s]*.5).astype(np.uint8);z=np.roll(L['m'],(oy,ox),(0,1));im[z]=np.roll(L['im'],(oy,ox),(0,1))[z]
        else:
            z=L['m'];e=z&(cv2.erode(z.astype(np.uint8),np.ones((3,3)))==0)&(((_X+_Y).astype(int)//5)%2==0);im[e]=(255,250,220)
        v,p=view(im,*keys(t,[(a,(170,280,1.3)),(k,(176,280,1.3)),(k+.6,(184,240,1.2)),(c['most'],(186,232,1.24))]));x,y=p(PT['nod'][0]+ox,PT['nod'][1]+oy);spr(v,GLV,lp(x+190,x+26,w),lp(y+130,y+6,w),.62,-8,(24,96))
        slide(v,t,g-.28,84,196,66,1);LB(v,t,a+.04,k-.04,'FOR THAT','THE SURGEON',None,GOLD);LB(v,t,k,g-.2,'TAKES OUT THAT','HALF OF IT',None,GOLD);LB(v,t,g-.16,c['most']-.05,'NOW THE BROKEN','WALL SHOWS',None,RED)
    elif t<c['p2']:
        a,g,k=c['most'],c['get'],c['chd'];v=np.zeros((VH,VW,3),np.uint8);grid10(v,t,a+.02);LB(v,t,a+.05,g-.04,'MOST LUMPS','ARE HARMLESS',None,GRN) if 0 else None
        if t>g:ringat(v,135,318,42,t-g,AMB)
        if t>k:tick(v,196,318,15,ss(t,k,k+.25))
        s=('MOST THYROID','LUMPS ARE HARMLESS') if 0 else None
        LB(v,t,a+.05,g-.04,'MOST LUMPS','ARE HARMLESS',None,GRN);LB(v,t,g,c['p2']-.05,'GET A NEW ONE','CHECKED',None,GOLD)
    else:
        p_,f,s,w=c['p2'],c['f2'],c['same'],c['two'];h=1-ss(t,LOOP-.35,LOOP+.25);e=1-ss(t,LOOP-.2,LOOP+.2);la=45*e;v,P=pair(t,h,h,0,la,la,ss(t,p_+.3,p_+.5)*e,ga=(.10,-.10) if t>s else (0,0),gb=(-.02,-.10) if t>s else (0,0),extra=lambda im,q:pipeA(im,q,t,(ss(t,p_+.05,p_+.6) if q=='a' else ss(t,f+.05,f+.7))*e))
        LB(v,t,p_+.03,f-.04,'PAPILLARY','THE DRAIN',None,GRN);LB(v,t,f,s-.04,'FOLLICULAR','THE RIVER',None,RED);LB(v,t,s,LOOP-.05,'SAME GLAND','TWO EXITS',None,GOLD)
    hud(v,t);return cuts(v,t,C,CUTS)
CUTS=['dep','lym','chk','pap','third','fol','goes','so','needle','brings','surg','most','p2']
if __name__=='__main__':main('twoexits',frame,DUR,sys.argv)
