"""drawing for unsentorder"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/unsentorder']
from kit import *
import kit
import col as K
from facepe import paint
HERE='/home/claude/px/vid/unsentorder/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
SIT_,CLO,WID,TEL,OK_,BAR,TLK,FC,PRP,BRN,WHO_,STR,MRI,GLS=[pk(n) for n in('sit','close','wide','tell','ok','bars','talk','face','props','brain','whole','strip','mri','glass')]
X,Y=X_,Y_;DZ=np.tile(B8+.5,(66,38))[:H,:W];AM=(255,206,96);GO=(255,214,90);AQ=(90,226,236);TEAL=(20,150,138);LIME=(60,214,150)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
RR=np.random.default_rng(11).random((400,6))
def glow(im,x,y,r,k,col=AM,mx=.55):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=B8[yy%8,xx%8]+.5<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mx)+np.array(col)*mx)
def dust(im,t,n=20,col=(255,226,232),vy=5):
    for a,b,c_,d,e,_ in RR[:n]:
        x=int((a*W+t*(4+8*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*vy*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
def orb(im,x,y,r,t,col=GO,rays=1.):
    """the spark: hot core, dithered halo, short rays"""
    glow(im,x,y,r*3.6,.95,col,.6);cv2.circle(im,(int(x),int(y)),max(1,int(r)),col,-1);cv2.circle(im,(int(x),int(y)),max(1,int(r*.6)),(255,255,236),-1)
    if rays>0:
        for i in range(8):
            a=i*math.pi/4+t*1.6;l=r*(1.6+.5*math.sin(t*17+i*2.1))*rays;p=(int(x+math.cos(a)*r*1.25),int(y+math.sin(a)*r*1.25));q=(int(x+math.cos(a)*(r*1.25+l)),int(y+math.sin(a)*(r*1.25+l)));cv2.line(im,p,q,(255,250,206),1)
def at(P,u):i=cl(u)*(len(P)-1);j=int(i);f=i-j;a=P[j];b=P[min(j+1,len(P)-1)];return float(a[0]*(1-f)+b[0]*f),float(a[1]*(1-f)+b[1]*f)
def runner(im,P,u,t,col=GO,r=4,tail=.10):
    """a spark running along a path with a tail"""
    if u<=0 or u>=1.02:return
    n=14
    for i in range(n,0,-1):
        v=u-tail*i/n
        if v>0:x,y=at(P,v);k=1-i/n;cv2.circle(im,(int(x),int(y)),max(1,int(r*.8*k+1)),tuple(int(c*(.45+.55*k)) for c in col),-1)
    x,y=at(P,u);orb(im,x,y,r,t,col,.8)
# ---------------------------------------------------------------- the film sheet
def _sheet():
    h,w=310,206;v=np.full((h,w),.16);a=ramp(v+.03*noise(h,w,3,4),hx('04060c 080c14 0e141e 16202c 22303e'),.8);b=MRI['big'];a[14:14+b.shape[0],13:13+b.shape[1]]=np.maximum(b,a[14:14+b.shape[0],13:13+b.shape[1]])
    for i,q in enumerate(MRI['tiles']):x=11+i*63;y=234;a[y:y+q.shape[0],x:x+q.shape[1]]=np.maximum(q,a[y:y+q.shape[0],x:x+q.shape[1]])
    a[:2]=a[-2:]=(86,102,126);a[:,:2]=a[:,-2:]=(86,102,126);return a
SHT=_sheet()
def _stamp():
    I=Image.new('L',(170,56),0);d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((2,2,167,53),outline=255,width=4);d.text((85,29),'NORMAL',font=VT(48),fill=255,anchor='mm');return np.array(I)>0
STM=_stamp()
def _st_im(k):
    """the sheet with the green stamp landing: k 0..1"""
    a=SHT.copy()
    if k<=0:return a
    s=1+1.6*(1-k)**2;m=cv2.warpAffine(STM.astype(np.uint8),cv2.getRotationMatrix2D((85,28),11,1.),(170,56),flags=0,borderValue=0);M_=cv2.getRotationMatrix2D((85,28),11,s);M_[0,2]+=103-85;M_[1,2]+=196-28
    pad=cv2.warpAffine(np.ones((56,170),np.uint8),M_,(206,310),flags=0)>0;q=cv2.warpAffine(STM.astype(np.uint8),M_,(206,310),flags=0)>0;a[pad]=u8(a[pad]*.30);a[q]=(70,232,160);return a
def _panel():
    n=noise(H,W,9,3);v=.86+.03*n-.16*np.clip(np.hypot((X-150)/200,(Y-250)/330),0,1)**2;im=ramp(np.clip(v,0,.99),hx('7a9ec0 98bcd6 b4d2e4 cce2ee deeef4 ecf6f8'),.7);f=(Y<42)|(Y>470)|(X<14)|(X>286);w=ramp(np.clip(.52+.20*np.sin(Y/6.)*(Y<42)+.04*n-.12*(Y>470),0,.99),K.STL[1:10],.8);im[f]=w[f];e=(np.abs(Y-42)<1.5)|(np.abs(Y-470)<1.5)|(np.abs(X-14)<1.3)|(np.abs(X-286)<1.3);im[e&(X>12)&(X<288)&(Y>40)&(Y<472)]=(18,14,34);return im
PAN=_panel()
def lightbox(t,y=0.,rot=0.,st=1.,dim=0.):
    im=PAN.copy();a=_st_im(st);m=np.ones(a.shape[:2],bool);cy=218+y;s=np.zeros_like(im);k=put(s,a,m,156,cy+8,1.12,rot);im[k]=u8(im[k]*.55);put(im,a,m,150,cy,1.12,rot)
    for x in(86,214):im[31:57,x-17:x+21]=u8(im[31:57,x-17:x+21]*.5);im[28:52,x-18:x+18]=(20,14,40);im[29:51,x-17:x+17]=(150,90,170);im[29:35,x-17:x+17]=(220,176,232);im[46:51,x-17:x+17]=(96,48,118)
    if dim>0:im=u8(im*(1-dim)+np.array([30,8,34])*dim*.7)
    return im
def onbox(im,o,box,y=0.,st=1.,b=1.):
    """the sheet hung on the light box inside the room (y in sheet heights, 0 = hung)"""
    a=_st_im(st);h,w=a.shape[:2];tl,tr,br,bl=[np.array(q,np.float32) for q in box];f=lambda u,v:(tl*(1-u)+tr*u)*(1-v)+(bl*(1-u)+br*u)*v;U0,U1=.20,.80;V0,V1=-.02+y,.94+y
    M_=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([f(U0,V0),f(U1,V0),f(U1,V1),f(U0,V1)]));q=cv2.warpPerspective(a,M_,(W,H),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.ones((h,w),np.uint8),M_,(W,H),flags=0)>0;nm=np.array(o['names']+['']);m&=nm[o['p']]=='panel';im[m]=u8(q[m]*b)
def room(o,t,sh=0.,st=1.,box=None,n=16):
    im=o['im'].copy()
    if sh is not None:onbox(im,o,box or SIT_['box'],sh,st)
    dust(im,t,n);return im
# ---------------------------------------------------------------- inside her: wine dark, glass body, gold wire
def _deep(h,w,seed=5):
    v=.30+.09*noise(h,w,24,seed)+.05*noise(h,w,7,seed+1);return ramp(np.clip(v,0,.99),hx('16040f 220818 300c22 42122e 56193c 6c234a'),.9)
def _base(o,seed):
    h,w=o['sm'].shape;im=_deep(h,w,seed).astype(float);bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];g=o['sm'];gl=ramp(np.clip(.16+.45*o['sv']*.6,0,.99),hx('0a1c2a 0e2a3a 143c4c 1c5262 286c78 3a8a90'),.8);im[g]=gl[g]
    k=o['bone']['m'];im[k]=o['bone']['im'][k]*.80;k=o['mus']['m'];im[k]=o['mus']['im'][k];k=o['brain']['m'];im[k]=o['brain']['im'][k]*.92;r=o['rim']>bb*.9+.05;im[r]=im[r]*.35+np.array([130,232,214])*.65;return u8(im)
def _uw(o,k,p):
    """for every pixel of the wire: how far along it is"""
    m=o[k]['m'];ys,xs=np.nonzero(m);P=o[p];u=np.zeros(m.shape,np.float32);d=((xs[:,None]-P[None,::2,0])**2+(ys[:,None]-P[None,::2,1])**2).argmin(1)*2/len(P);u[ys,xs]=d;return u
SB,WBs=_base(STR,5),_base(WHO_,7);SU,WU=_uw(STR,'w1','p1'),_uw(WHO_,'w1','p1')
def wire(im,o,U,lit,t,y0=0,dim=.42,sheen=0.):
    h=im.shape[0];m=o['w1']['m'][y0:y0+h];a=o['w1']['im'][y0:y0+h];u=U[y0:y0+h];on=m&(u<=lit);off=m&~on;e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(34,12,10);im[on]=a[on];im[off]=u8(a[off]*np.array([.42,.36,.46])+8)
    if sheen>0:q=on&(((u*9-t*2.2)%1)<.14);im[q]=(255,253,226)
def motes(im,t,n=22):
    for i in range(n):a,b,c,d,e,f=RR[100+i];x=(a*W+t*(5+9*c))%W;y=(b*H-t*(6+12*d))%H;cv2.circle(im,(int(x),int(y)),1+int(e*2),[(96,32,66),(70,30,84),(40,84,92)][i%3],-1)
def ride(t,u,mus=0.):
    x,y=at(STR['p1'],u);y0=int(np.clip(y-235,0,1200-H));im=SB[y0:y0+H,10:310].copy();wire(im,dict(w1=dict(m=STR['w1']['m'][:,10:310],im=STR['w1']['im'][:,10:310])),SU[:,10:310],u,t,y0)
    if mus>0:
        m=STR['mus']['m'][y0:y0+H,10:310];k=m&(DZ<mus*(.75+.25*math.sin(t*16)));im[k]=np.clip(im[k]*1.05+np.array([70,46,20]),0,255)
    orb(im,x-10,y-y0,6,t);return im,(x-10,y-y0)
def whole(t,lit=1.,sheen=1.,pad=0.):
    im=WBs.copy();motes(im,t);wire(im,WHO_,WU,lit,t,0,.42,sheen);return im
DEEP=_deep(H,W,9)
def brain(t,key='side',ring=1.,wl=0.):
    """the brain close; wl = how much of the wire is lit"""
    d=BRN[key];im=DEEP.copy();motes(im,t,30);glow(im,150,250,170,.55,(120,40,84),.5);m=d['m'];b=int(round(1.0*math.sin(t*1.7)));
    P=d['w']
    Q=np.round(P).astype(np.int32)
    cv2.polylines(im,[Q],False,(30,10,12),9);cv2.polylines(im,[Q],False,(150,104,30),5);im[m]=d['im'][m]
    # the wire seen through the brain
    z=np.zeros((H,W),np.uint8);cv2.polylines(z,[Q],False,1,7);k=(z>0)&m&(DZ<.55);im[k]=u8(im[k]*.4+np.array([214,160,60])*.6);z[:]=0;cv2.polylines(z,[Q],False,1,3);k=(z>0)&(DZ<.8);im[k]=(255,216,110)
    if wl>0:n=max(2,int(len(Q)*wl));cv2.polylines(im,[Q[:n]],False,(255,236,150),5);cv2.polylines(im,[Q[:n]],False,(255,255,236),2)
    x,y=P[0]
    if ring>0:
        for r,c in((15,(40,14,20)),(14,(255,206,96)),(11,(40,14,20)),(9,(120,72,40))):cv2.ellipse(im,(int(x),int(y)),(r,int(r*.62)),0,0,360,c,2 if r>10 else -1)
        for i in range(4):a=i*math.pi/2+t*.8;cv2.circle(im,(int(x+15*math.cos(a)),int(y+9.5*math.sin(a))),2,(255,244,190),-1)
    return im,(float(x),float(y))
def fail(im,x,y,q,t):
    """one failed launch, q seconds in: swells, lifts a little, shivers, sinks back. about 1.0 s"""
    if q<0 or q>1.05:return
    r=13*ss(q,0,.34)*(1-ss(q,.58,.95));h=16*ss(q,.18,.42)*(1-ss(q,.55,.85));s=2.2*math.sin(q*62)*ss(q,.32,.42)*(1-ss(q,.75,.9))
    if r>1:orb(im,x+s,y-h,r,t,GO if q<.55 else (232,150,70),1-ss(q,.5,.7))
    if q>.55:
        for i in range(10):
            a,b,c,d,e,f=RR[200+i];p=(q-.55)*2.2
            if p<1:im[int(y-8+26*p*p+4*b-3):int(y-8+26*p*p+4*b-1),int(x+(a-.5)*34*(.4+p)):int(x+(a-.5)*34*(.4+p))+2]=(236,150,70) if p<.5 else (150,80,60)
# ---------------------------------------------------------------- people
def _cut(d):return d['im'],d['m']
BGF=bgd('2c0c22 481632 662444 843656 a04c68 b8647a',4,(100,150,130))
def face(t,eye=1.,worry=.7,smile=0.,gaze=(0,0),dx=0.):
    if (t*.41)%1<.045:eye=min(eye,.06)
    a=paint(FC['im'],FC['P'],FC['face'],eye,worry,gaze,1.,0.,smile,0.,.10);im=BGF.copy();b=int(round(1.2*math.sin(t*2.1)));m=FC['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;o=np.roll(np.roll(o,b,0),int(dx),1);im[o]=(16,8,24);m2=np.roll(np.roll(m,b,0),int(dx),1);im[m2]=np.roll(np.roll(a,b,0),int(dx),1)[m2]
    if b<0:im[b:]=im[b-1:b]
    return im
def close(i,t):
    im=CLO[i]['im'].copy();dust(im,t,14);return im
def interp(L,f):return L[int(round(cl(f)*(len(L)-1)))]
MUSG=dict(quadL=(255,196,90),hamR=(90,232,236),quadR=(255,196,90))
def wide(i,t,g=0.,ql=0.,hr=0.,u2=0.):
    """room, or (g>0) the room goes dark and she turns to glass"""
    o=(GLS if g>=0 else WID)[i];im=o['im'].copy()
    if g>0:
        nm=np.array(o['names']+['']);p=nm[o['p']];her=np.isin(p,['fskin','hijab','h_skinc','m_slv','bib','top','trou','sock']);l=(im@np.array([.3,.59,.11]))/255.;b=u8(im*.30+np.array([24,6,26]));k=DZ<g*1.02;im[k]=b[k]
        G_=ramp(np.clip(l*.75,0,.99),hx('0a1c2a 0e2a3a 143c4c 1c5262 286c78 3a8a90 62b4b0'),.8);k=her&(DZ<g);im[k]=G_[k];e=her&~(cv2.erode(her.astype(np.uint8),np.ones((3,3)))>0);im[e]=(130,232,214)
        q=o['in'];n2=np.array(q['names']+[''])[q['p']];k=q['m']&(DZ<g);a=q['im'].copy();a[n2=='quadR']=u8(a[n2=='quadR']*.62);im[k]=a[k]
        for nme,v in(('quadL',ql),('hamR',hr)):
            if v>0:k=(n2==nme)&(DZ<v*(.8+.2*math.sin(t*15)));im[k]=u8(im[k]*.55+np.array(MUSG[nme])*.55)
        for P,c in((o['w1'],(180,130,40)),(o['w2'],(40,140,156))):cv2.polylines(im,[np.round(P).astype(np.int32)],False,(20,8,20),4);cv2.polylines(im,[np.round(P).astype(np.int32)],False,c,2)
        cv2.polylines(im,[np.round(o['w3'][250:]).astype(np.int32)],False,(180,130,40),2)
        if u2>0:
            n=max(2,int(len(o['w2'])*cl(u2)));Q=np.round(o['w2'][:n]).astype(np.int32);cv2.polylines(im,[Q],False,(8,40,54),6);cv2.polylines(im,[Q],False,(60,206,222),4);cv2.polylines(im,[Q],False,(214,255,252),1)
    dust(im,t,14);return im
# ---------------------------------------------------------------- the dial
def dial(v,x,y,r,val,t,on=1.,hot=False,face_=True):
    """round pressure gauge without numbers except zero; val 0..1"""
    if on<=0:return
    r=max(3,int(r*on));x,y=int(x),int(y);S_=lambda c,rr,th=-1:cv2.circle(v,(x,y),max(1,int(rr)),c,th)
    cv2.circle(v,(x+3,y+4),r+4,(14,6,18),-1);S_((18,14,28),r+4);S_((158,168,186),r+3);S_((232,238,246),r+2);S_((74,86,108),r);S_((18,14,28),r-1);S_((246,241,226),r-2)
    if r<14:return
    A0,A1=math.radians(215),math.radians(-35);ang=lambda k:A0+(A1-A0)*k
    for i in range(41):
        k=i/40;a=ang(k);c=(150,158,172) if k<.16 else (60,200,170) if k<.75 else (30,160,140)
        p=(x+math.cos(a)*(r*.80),y-math.sin(a)*(r*.80));cv2.circle(v,(int(p[0]),int(p[1])),max(1,int(r*.07)),c,-1)
    for i in range(9):a=ang(i/8);p=(int(x+math.cos(a)*r*.70),int(y-math.sin(a)*r*.70));q=(int(x+math.cos(a)*r*.56),int(y-math.sin(a)*r*.56));cv2.line(v,p,q,(40,30,50),2 if r>50 else 1)
    a=ang(0);txt(v,(int(x-r*.30)+1,int(y+r*.62)),'0',VT(48) if r>70 else VT(32) if r>30 else SK,(40,30,50),'mm')
    val=cl(val+.012*math.sin(t*23)*(val>.05));a=ang(val);n=(-math.sin(a),-math.cos(a));tip=(x+math.cos(a)*r*.72,y-math.sin(a)*r*.72);w=max(1.5,r*.05);b=(x-math.cos(a)*r*.18,y+math.sin(a)*r*.18)
    P=np.array([tip,(b[0]+n[0]*w,b[1]+n[1]*w),(b[0]-n[0]*w,b[1]-n[1]*w)],np.int32);cv2.fillPoly(v,[P+1],(120,110,110));cv2.fillPoly(v,[P],(224,40,60));S_((18,14,28),r*.12+1);S_((200,208,220),r*.12-1)
    if hot:
        for q in(0,.5):
            p=(t*1.6+q)%1;cv2.circle(v,(x,y),int(r+5+p*r*.5),(90,232,200) if p<.6 else (40,120,120),1)
    cv2.ellipse(v,(x-int(r*.32),y-int(r*.42)),(max(1,int(r*.26)),max(1,int(r*.10))),-38,0,360,(255,255,252),-1)
def tube(v,a,b,t,sag=30):
    """rubber tube from the pad to the dial"""
    P=bez([a,(a[0]+18,a[1]+sag*.2),(b[0]+30,b[1]+70),b],30);P=np.round(np.array(P)).astype(np.int32);cv2.polylines(v,[P],False,(18,14,28),5);cv2.polylines(v,[P],False,(214,160,36),3);cv2.polylines(v,[P-[1,0]],False,(252,226,120),1)
def bigdial(t,val,hot=False,sh=0.,r=104):
    im=ramp(np.clip(.42+.06*noise(H,W,5,8)+.05*np.sin(X*.12+Y*.02),0,.99),K.MINT[1:9],.9).copy();k=((X-160)/126)**2+((Y-256)/124)**2<1;im[k&(DZ<.8)]=u8(im[k&(DZ<.8)]*.45)
    P=bez([(250,560),(270,430),(180,420),(150,340)],30);P=np.round(np.array(P)).astype(np.int32)
    for w,c in((17,(18,14,28)),(13,(190,136,28)),(5,(250,220,110))):cv2.polylines(im,[P],False,c,w)
    dial(im,150+sh,240,r,val,t,1.,hot);return im
def tick(v,x,y,k,r=13):
    if k<=0:return
    r=int(r*(1+.6*(1-k)));cv2.circle(v,(int(x)+1,int(y)+2),r+2,(14,6,20),-1);cv2.circle(v,(int(x),int(y)),r+1,(255,255,255),-1);cv2.circle(v,(int(x),int(y)),r-1,(24,160,108),-1);q=r/13;cv2.polylines(v,[np.array([(x-6*q,y),(x-2*q,y+5*q),(x+7*q,y-6*q)],np.int32)],False,(255,255,255),max(2,int(3*q)))
def workup(t,q):
    """scan, hammer, blood tube land on the couch one after another"""
    im=ramp(np.clip(.46+.05*noise(H,W,3,8)+.04*np.sin(Y*.09+noise(H,W,30,3)*2),0,.99),K.MINT[1:9],.9).copy();L=[(92,150,.0),(204,196,.24),(110,318,.48)];s=cv2.resize(SHT,(103,155),interpolation=cv2.INTER_AREA)
    for i,(x,y,t0) in enumerate(L):
        u=cl((q-t0)/.20)
        if u<=0:continue
        h=(1-u*u)*170;d=[dict(im=s,m=np.ones(s.shape[:2],bool)),PRP['ham'],PRP['tube']][i];sc=(1.,1.15,1.05)[i];a=(-6,0,74)[i];sh=np.zeros_like(im);k=put(sh,d['im'],d['m'],x+5+h*.2,y+7,sc,a);im[k]=u8(im[k]*.5);put(im,d['im'],d['m'],x,y-h,sc,a)
        tick(im,x+(40,20,58)[i],y+(58,34,26)[i],cl((q-t0-.26)/.12))
    return im
def plate(v,q,s,y,acc,w=246):
    """a word on a big cream plate"""
    if q<=0:return
    h=max(3,int(44*ss(q,0,.12)));x=(VW-w)//2;y0=y+(44-h)//2;v[y0+4:y0+h+4,x+4:x+w+4]=(12,6,16);v[y0-2:y0+h+2,x-2:x+w+2]=(18,16,24);v[y0:y0+h,x:x+w]=np.resize(np.array([246,241,226],np.uint8),(h,w,3));v[y0:y0+min(4,h),x:x+w]=acc
    if q>.11:txt(v,(VW//2,y+25),s,VT(48),(22,18,30),'mm')
def chipw(v,s,x,y,col):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+14;v[y+3:y+31,x+3:x+w+3]=(12,6,16);v[y-2:y+30,x-2:x+w+2]=(18,16,24);v[y:y+28,x:x+w]=(38,16,44);v[y:y+2,x:x+w]=col;txt(v,(x+7,y+15),s,f,(250,244,236),'lm')
