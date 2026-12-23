"""Two men, one voice, two calendars: psychosis told apart by how long it lasts."""
import sys;D_='/home/claude/px/vid/twocalendars/';sys.path.insert(0,D_)
from kit import *
import functools
from face import Man
sys.path.insert(0,'/home/claude/px/vid/turnedpage')
from facepe import paint,LP as LPP
sys.path.remove('/home/claude/px/vid/turnedpage')
C,DUR=cues('twocalendars',dict(words=('it says',0,-.06),why=('so why',0,-.06),leave=('two different',0,-.10),real=('first the',0,-.06),part=('the part',0,-.08),on=('is switched',0,-.02),silent=('in a',0,-.06),nobody=('nobody is',0,-.08),watch=('both believe',0,-.08),work=('and both',0,-.08),look=('now look',0,-.08),three=('one has',0,-.08),eight=('the other',0,-.08),diff=('thats the',0,-.08),u1=('under one',0,-.08),brief=('called a',0,-.02),f1=('from one',0,-.08),six=('six months',0,-.08),scz=('or more',0,.40),so=('so hearing',0,-.08),mean=('mean',0,-.10),also=('it can',0,-.08),drugs=('drugs',0,-.12),ill=('a medical',0,-.06),mood=('a severe',0,-.04),check=('you check',0,-.06),ask=('and you',0,-.08),began=('when it',0,-.05),loud=('not only',0,-.08),quiet=('the quiet',0,-.08),dont=('but dont',0,-.08),fill=('for the',0,-.05),name=('the name',0,-.08),treat=('the treatment',0,-.08),same=('same voice',1,-.08),two=('two calendars',0,-.08),both=('and both',1,-.08)),1.0)
c=C;LOOP=DUR-.40;X,Y=X_,Y_
ld=lambda n:pickle.load(open(D_+'a/%s.pkl'%n,'rb'))
HV,LI,CU,WK,CB,CLN,BU,BR,PR=[ld(n) for n in('halves','listen','curtain','work','cabinet','clinic','bust','brain','props')]
TEAL=(48,190,186);HON=(240,180,60);ROSE=(226,92,120);CREAMC=(246,241,226)
PAP=hx('8a7f78 b8aca0 d8ccbc ece2d0 f6eee0 fdf8ee ffffff');P_T=hx('04181c 0e3e46 165860 20747c 30929a 4cb0b4 76cacb a4e0de');P_H=hx('2c1606 6e4010 965c18 bc7c24 d89c38 ecb958 f6d182 fce4ae');P_R=hx('24060e 4e1020 741c34 9a2e4c be4a66 da6e84 eea0ac fad0d2');P_U=hx('0c0820 1a1238 2a1e52 3e2e6e 56428c 7460aa 988ac8 c2b6e2')
RIM=np.tile(B8+.5,(H//8+2,W//8+2))
nz1=noise(H,W,1,6);nz9=noise(H,W,9,3);nz26=noise(H,W,26,4)
def sp(im,a,m,x,y):
    """paste centred, no scaling"""
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if a1<=a0 or b1<=b0:return
    q=im[y0+b0:y0+b1,x0+a0:x0+a1];k=m[b0:b1,a0:a1];q[k]=a[b0:b1,a0:a1][k]
@functools.lru_cache(200)
def bigt(s,k):
    f=VT(48);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+4;I=Image.new('1',(w,50));ImageDraw.Draw(I).text((2,0),s,font=f,fill=1);m=np.array(I);y=np.flatnonzero(m.any(1));x=np.flatnonzero(m.any(0));m=m[y[0]:y[-1]+1,x[0]:x[-1]+1];return np.repeat(np.repeat(m,k,0),k,1)
def stampt(im,s,k,cx,cy,col,ol=(24,12,24),al=1.):
    m=np.pad(bigt(s,k),3);o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0
    if al<1:r=RIM[:m.shape[0],:m.shape[1]]<al;m=m&r;o=o&r
    a=np.zeros(m.shape+(3,),np.uint8);a[:]=ol;a[m]=col;sp(im,a,o,cx,cy)
# ---------------------------------------------------------------- calendars on the wall
def _box(m):y,x=np.nonzero(m);return x.min(),x.max(),y.min(),y.max()
def wallcal(im,who,n=0,glow=0.):
    """month sheet painted on the ray-traced board; n = crossed days"""
    m=HV[who]['cal'];x0,x1,y0,y1=_box(m);x0+=3;x1-=3;y0+=3;y1-=3;col=(150,56,34) if who=='A' else (26,104,116);q=im[y0:y0+20,x0:x1+1];q[:]=(q*.25+np.array(col)*.75).astype(np.uint8);im[y0+20,x0:x1+1]=(40,24,36)
    for i in range(3):cv2.circle(im,(int(lp(x0+12,x1-12,i/2)),y0),2,(230,220,200),-1)
    for i in range(3):cv2.line(im,(x0+14+i*18,y0+10),(x0+24+i*18,y0+10),(250,236,214),2)
    cw=(x1-x0-6)/7.;ch=(y1-y0-28)/5.
    for r in range(5):
        for k in range(7):
            a=(int(x0+4+k*cw),int(y0+25+r*ch));b=(int(a[0]+cw-2),int(a[1]+ch-3));cv2.rectangle(im,a,b,(150,136,140),1)
            if r*7+k<n:cv2.line(im,(a[0]+2,a[1]+2),(b[0]-2,b[1]-2),(206,40,56),2);cv2.line(im,(b[0]-2,a[1]+2),(a[0]+2,b[1]-2),(206,40,56),2)
HC={}
def halfim(who,i,n):
    k=(who,i,n)
    if k not in HC:
        if len(HC)>90:HC.clear()
        a=HV[who]['f'][i].copy();wallcal(a,who,n);HC[k]=a
    return HC[k]
def hidx(k,t,ph=0.):
    if k<.12:return 9 if ((t+ph)%2.6)>2.5 else int(round(1+math.sin(t*2.1+ph)))
    if k>.9:return 6+int(round(1+math.sin(t*2.1+ph)))
    return 3+min(2,int((k-.12)/.78*3))
def room(t,k=0.,nA=0,nB=0,k2=None):
    im=np.concatenate([halfim('A',hidx(k,t),nA),halfim('B',hidx(k if k2 is None else k2,t,1.1),nB)],1);im[:,148:152]=(10,8,16);im[:,149:151]=(232,222,200);return im
def ripple(im,cx,cy,q,col=(255,232,160),n=4,sp_=.24,v=250,R1=250,seg=True):
    """soft broken rings; the same sound for both"""
    d=np.hypot(X-cx,Y-cy);an=np.arctan2(Y-cy,X-cx)
    for i in range(n):
        u=q-i*sp_
        if u<=0:continue
        R=u*v
        if R>R1:continue
        g=1-R/R1;k=(np.abs(d-R-2.2*np.sin(an*18+i))<(2.0+1.2*g))&(RIM[:H,:W]<.35+.65*g);im[k]=np.clip(im[k]*.35+np.array(col)*.65,0,255).astype(np.uint8)
def wv(x,t):   # the one voice: same shape wherever it is drawn
    return (.55+.45*math.sin(x*1.7+t*9))*(.35+.65*abs(math.sin(x*.53+t*3.1)))*(.6+.4*math.sin(x*3.1-t*5))
def voice(v,x0,x1,y,t,amp,col,bg=True):
    if bg:v[y-amp-5:y+amp+6,x0-5:x1+5]=(10,8,16);v[y-amp-4:y+amp+5,x0-4:x1+4]=(26,22,40);v[y-amp-4:y-amp-2,x0-4:x1+4]=col
    for i,x in enumerate(range(x0,x1-1,4)):
        h=max(1,int(abs(wv(i,t))*amp));v[y-h:y+h+1,x:x+2]=col
        v[y-h:y-h+1,x:x+2]=(255,250,230)
# ---------------------------------------------------------------- faces
MEN={k:Man(BU[k]) for k in('Abig','Amid','Bbig','Bmid')}
TNT=np.array([.80,.72,.70])
_ol={k:cv2.dilate(BU[k]['m'].astype(np.uint8),np.ones((3,3)))>0 for k in BU}
def head(n,**k):
    a=MEN[n].face(**k)
    if n[0]=='B':
        a=a.copy();s=BU[n]['sk'];a[s]=(a[s]*TNT).astype(np.uint8)
    return a
def blink(t,o=.9):return .06 if (t%2.7)>2.58 else o
def wallbg(who,seed=3):
    p='1a2416 283620 3a4a2c 4e613a 667a4c 829462 a0ae80' if who=='A' else '140a20 20122e 301c42 442a5a 5a3a74 72508e 8c6aa6';gx=20 if who=='A' else 280
    return ramp(np.clip(.36+.06*nz26+.04*nz1+.42*np.exp(-((X-gx)**2+(Y-210)**2)/16000),0,.99),hx(p),.9).astype(np.uint8)
WB={k:wallbg(k) for k in'AB'}
def bust(im,n,x,y,a):
    m=BU[n]['m'];b=np.zeros(m.shape+(3,),np.uint8);b[:]=(16,8,18);sp(im,b,_ol[n],x,y);sp(im,a,m,x,y)
def duo(t,g=0.,smile=0.,dy=0,brow=.2,**k):
    """both faces side by side; g gaze towards the middle"""
    o=[]
    for w,s in(('A',1),('B',-1)):
        im=WB[w][:, 0:150].copy() if w=='A' else WB[w][:,150:].copy();a=head(w+'mid',open=(blink(t+(.9 if s<0 else 0)),)*2,gaze=(round(3.4*s*g,1),round(1.2*g,1)),smile=smile,brow=brow,**k);bust(im,w+'mid',75+s*0,290+dy+1.4*math.sin(t*2.2+s),a);o.append(im)
    im=np.concatenate(o,1);im[:,148:152]=(10,8,16);im[:,149:151]=(232,222,200);return im
def solo(t,w,g=(0,0),smile=0.,brow=.1,mouth=0.):
    im=WB[w].copy();bust(im,w+'big',150,284+1.6*math.sin(t*2.1),head(w+'big',open=(blink(t),)*2,gaze=g,smile=smile,brow=brow,mouth=mouth));return im
# ---------------------------------------------------------------- the sister
FC=pickle.load(open('/home/claude/px/vid/turnedpage/a/face.pkl','rb'));FC=[FC[i] for i in range(6)]
RUST=hx('240a06 3e120a 5e1e0e 802e14 a2421e be5a2c d4783f e69a5e f2bc88 fadcb8');SAGE=hx('10160e 283620 4e613a 829462 bec8a4 f2f4e6')
def _sis(d):
    a=d['im'].copy();m=d['m'];r,g,b=[a[...,i].astype(int) for i in range(3)];l=(a@np.array([.35,.45,.2]))/255;hj=m&~d['face']&(b>r-6)&(l>.02);q=ramp(np.clip(l*1.25+.03,0,.99),RUST,.7);a[hj]=q[hj];tn=m&~d['face']&~hj&(r>g+18)&(Y>380);q=ramp(np.clip(l*.95,0,.99),P_T,.7);a[tn]=q[tn];return dict(d,im=a)
FC=[_sis(d) for d in FC];FK=[cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0 for d in FC]
SBG=ramp(np.clip(.46+.07*nz26+.03*nz1+.26*np.exp(-((X-40)**2+(Y-150)**2)/14000),0,.99),hx('2c1606 4a280a 6e4010 965c18 bc7c24 d89c38 ecb958'),.9).astype(np.uint8)
def sister(t,o,gaze=(0,0)):
    i=int(round(cl(o)*5));d=FC[i];P=d['P'];im=SBG.copy();a=paint(d['im'],P,d['face'],blink(t,.86),.25,gaze,1.,0.,.15,0.,.15,0.);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);my=.6985;u=(x+.0075)/.0262;g=(d['im']@np.array([.3,.59,.11]))/255.
    if i>0:
        q=i/5.;bot=my-.0004-.0150*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;k=sk&(np.abs(u)<1)&(y<my+.0002)&(y>bot-.0085*np.clip(1-np.abs(u)**2.4,0,1)**.7);w=ramp(np.clip(g*.9+.10,0,.99),LPP,.7);a[k]=w[k];z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y<bot+.004*q)&(np.abs(u)<.6)]=(150,52,60);a[z&(y>my-(.0036 if i>2 else -1))&(np.abs(u)<.72)]=(238,230,218)
    dy=int(round(1.5*math.sin(t*2.3)));k=np.roll(FK[i],dy,0);im[k]=(14,6,14);k=np.roll(d['m'],dy,0);im[k]=np.roll(a,dy,0)[k];return im
# ---------------------------------------------------------------- the hearing strip in a real brain
_g=lambda a:(a@np.array([.3,.59,.11]))/255.
HDm=BR['head']['m'];BRm=BR['brain']['m'];STG=BR['stg'];GH=ramp(np.clip(_g(BR['head']['im'])*.62+.02,0,.99),hx('060a1e 0c1636 142450 1e3870 2c5090 4270ac 6496c4'),.9).astype(np.uint8)
HDO=(cv2.dilate(HDm.astype(np.uint8),np.ones((5,5)))>0)&~HDm;BRO=(cv2.dilate(BRm.astype(np.uint8),np.ones((3,3)))>0)&~BRm
BBG=ramp(np.clip(.30+.09*nz26+.25*np.exp(-((X-150)**2+(Y-200)**2)/22000),0,.99),hx('05061a 0a0c2a 12163e 1c2456 283670'),.9).astype(np.uint8)
_e=(cv2.dilate(STG.astype(np.uint8),np.ones((3,3)))>0)&~STG&BRm;SY,SXx=np.nonzero(STG);SC=(SXx.mean(),SY.mean());gd=np.exp(-((X-SC[0])**2/2600+(Y-SC[1])**2/900))
STL=np.clip(_g(BR['brain']['im']),0,1)
def ear():
    v=BR['head']['view'];q=(np.array([-.074,.788,-.012])-v['c'])@v['R'].T;return q[0]*v['s']+W/2,H/2-q[1]*v['s']
EAR=(139.,268.)
def _ear():
    """painted ear, facing right: rim, inner fold, bowl, canal, lobe"""
    ex,ey=EAR[0]+3,EAR[1]+2;f=lambda p:np.round(bez([(ex+a*1.12,ey+b*1.12) for a,b in p],60) if 0 else np.array([(ex+a*1.12,ey+b*1.12) for a,b in p])).astype(np.int32)
    def sm(p,c=True):
        p=np.array(p,float)
        for _ in range(3):
            q=np.roll(p,-1,0);r=np.stack([p*.75+q*.25,p*.25+q*.75],1).reshape(-1,2);p=r if c else np.concatenate([p[:1],r[1:-3],p[-1:]])
        return f(p)
    m=np.zeros((H,W),np.uint8);out=sm([(9,-14),(4,-25),(-7,-28),(-16,-21),(-18,-6),(-14,8),(-9,20),(-1,28),(6,25),(7,15),(9,6),(10,-4)]);cv2.fillPoly(m,[out],1);m=m>0
    im=ramp(np.clip(.62-.010*(X-ex)-.007*(Y-ey)+.03*nz1,0,.99),hx('142450 1e3870 2c5090 4270ac 6496c4 9cc4e0 d8ecf6'),.8).astype(np.uint8)
    cv2.polylines(im,[sm([(4,-19),(-5,-22),(-11,-15),(-12,-3),(-8,9),(-4,15)],False)],False,(24,46,96),3);cv2.polylines(im,[sm([(3,-13),(-4,-14),(-7,-5),(-6,5),(0,13)],False)],False,(160,204,230),2)
    cv2.fillPoly(im,[sm([(4,-9),(-3,-8),(-5,0),(-3,8),(3,11),(6,6),(5,0)])],(18,34,78));cv2.circle(im,(int(ex+3),int(ey+2)),3,(4,6,20),-1);cv2.ellipse(im,(int(ex+8),int(ey+2)),(3,5),0,0,360,(130,180,214),-1)
    return m,im
EARM,ERI=_ear();EARO=(cv2.dilate(EARM.astype(np.uint8),np.ones((3,3)))>0)&~EARM
def brain(t,see,on,er=0.):
    """see 0 skin .. 1 brain visible inside a quiet blue head; on = the hearing strip"""
    im=BBG.copy();sk=BR['head']['im'];im[HDO]=(120,190,230) if see>.5 else (14,8,18);k=HDm;im[k]=np.where((RIM[:H,:W]<see)[...,None],GH,sk)[k]
    k=BRm&(RIM[:H,:W]<see);b=BR['brain']['im'].astype(float)*np.array([.80,.74,.90]);im[k]=b.astype(np.uint8)[k];im[BRO&(RIM[:H,:W]<see)]=(16,8,28)
    if on>0:
        pu=.72+.28*math.sin(t*9);w=np.sin((X-SC[0])*.20-t*13+np.sin(Y*.2));q=ramp(np.clip(STL*.75+.22+.13*w,0,.99),hx('6e2a04 a85008 dc8412 ffb42a ffd860 fff2a8 ffffff'),.8);z=STG&(RIM[:H,:W]<on);im[z]=q[z];im[_e&(RIM[:H,:W]<on)]=(255,240,170)
        z=~STG&(HDm)&(RIM[:H,:W]<on*pu*.62*gd-.05);im[z]=np.clip(im[z]*.6+np.array([255,180,60])*.45,0,255).astype(np.uint8)
    if er>0:
        k=EARM&(RIM[:H,:W]<er);im[k]=ERI[k];im[EARO&(RIM[:H,:W]<er)]=(150,214,240)
    return im
def meter(v,x,y,w,name,t,act,col,q):
    if q<=0:return
    y=int(lp(-60,y,ss(q,0,.15)))
    if y<2:return
    h=48;v[y+3:y+h+3,x+3:x+w+3]=(4,4,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,16);v[y:y+h,x:x+w]=(14,18,36);v[y:y+2,x:x+w]=col;txt(v,(x+6,y+5),name,SK,(210,214,232));cy=y+31
    if act:voice(v,x+8,x+w-6,cy,t,12,col,False)
    else:v[cy:cy+2,x+8:x+w-8]=col;p=int((t*60)%(w-20));v[cy-1:cy+3,x+8+p:x+11+p]=(240,250,255)
# ---------------------------------------------------------------- a quiet street outside, nobody there
def street(night):
    im=np.zeros((H,W,3),np.uint8);u=np.clip((Y-60)/330,0,1);im[:]=ramp(np.clip(.15+.75*u+.03*nz9,0,.99),hx('0a1236 1a1e54 382c74 6a4488 a8628c e09080') if night else hx('4a90cc 78b4de a8d4ea d0e8ee f0ecd8'),.9);r=np.random.default_rng(5)
    for x0,w_,y0 in((0,74,170),(78,66,140),(150,70,160),(224,80,130)):
        k=(X>=x0)&(X<x0+w_)&(Y>y0);im[k]=ramp(np.clip(.4+.05*nz26+.03*nz1-.2*((X-x0)/w_),0,.99),hx('10122e 1a1c40 282a58 3a3c70') if night else hx('6a4a3a 946a50 b88c6c d6b08c'),.9)[k];im[(np.abs(X-x0)<1)&(Y>y0)]=(12,10,30) if night else (90,60,50)
        for yy in range(y0+14,380,30):
            for xx in range(x0+9,x0+w_-14,20):
                lit=night and r.random()<.35;cv2.rectangle(im,(xx,yy),(xx+10,yy+15),(250,206,110) if lit else ((34,38,80) if night else (92,140,170)),-1);cv2.rectangle(im,(xx,yy),(xx+10,yy+15),(14,12,34) if night else (244,232,210),1)
    k=Y>390;im[k]=((30,28,58) if night else (150,146,150));k=np.abs(Y-392)<3;im[k]=(90,84,130) if night else (214,206,196);return im
STR=dict(A=street(False),B=street(True))
def curtains(t,q):
    o=[]
    for w in'AB':
        i=min(4,int(cl(q)*4.99));a,wi=CU[w][i];a=a.copy();s=STR[w];s=s[:,(20 if w=='A' else 130):(170 if w=='A' else 280)];a[wi]=s[wi];
        k=wi&(((X[:,:150]+Y[:,:150]*.6)%90)<9);a[k]=np.clip(a[k].astype(int)+26,0,255);o.append(a)
    im=np.concatenate(o,1);im[:,148:152]=(10,8,16);im[:,149:151]=(232,222,200);return im
def workbag(t,q):
    """days of light sweep over things nobody picks up"""
    o=[];r=np.random.default_rng(5)
    for j,w in enumerate('AB'):
        d=WK[w];b=((d['s']*.9-q*2.6+j*.1)%1.3);k=(b<.55)&(RIM[:H,:150]<1.2-np.abs(b-.27)*2.4);a=np.where(k[...,None],d['b'],d['a']).astype(np.uint8);o.append(a)
    im=np.concatenate(o,1)
    for i in range(80):
        x=int((r.uniform(0,W)+6*math.sin(t+i))%W);y=int((r.uniform(0,H)+t*r.uniform(6,18))%H);im[y,x]=np.minimum(255,im[y,x].astype(int)+r.integers(50,130))
    im[:,148:152]=(10,8,16);im[:,149:151]=(232,222,200);return im
# ---------------------------------------------------------------- big calendars
@functools.lru_cache(60)
def page(w,h,col,title,n,shade=0,num=None):
    """one month sheet -> rgb,mask"""
    nn=noise(h,w,1.2,4+shade);y,x=np.mgrid[0:h,0:w].astype(float);a=ramp(np.clip(.70-.16*shade+.03*nn+.10*(1-y/h)-.05*(x/w),0,.99),PAP,.8).astype(np.uint8);hd=int(h*.19);P={'T':P_T,'H':P_H,'R':P_R,'U':P_U}[col];a[:hd]=ramp(np.clip(.52-.12*shade+.05*nn[:hd]+.2*(1-y[:hd]/hd),0,.99),P,.8);a[hd:hd+2]=(40,22,34);m=np.ones((h,w),bool)
    for i in range(5):
        cx=int(lp(w*.12,w*.88,i/4));cv2.circle(a,(cx,5),3,(30,18,30),-1)
    if title:txt(a,(w//2,hd//2+4),title,VT(32),(255,248,232),'mm')
    cw=(w-14)/7.;ch=(h-hd-12)/5.
    for r in range(5):
        for k in range(7):
            p=(int(7+k*cw),int(hd+7+r*ch));q=(int(p[0]+cw-3),int(p[1]+ch-3))
            if r*7+k>=30:continue
            cv2.rectangle(a,p,q,(178,164,156),1)
            if r*7+k<n:
                for th,cc in((4,(120,16,34)),(2,(226,52,70))):cv2.line(a,(p[0]+3,p[1]+3),(q[0]-3,q[1]-3),cc,th);cv2.line(a,(q[0]-3,p[1]+3),(p[0]+3,q[1]-3),cc,th)
    a[0]=a[-1]=(24,14,24);a[:,0]=a[:,-1]=(24,14,24);return a,m
def shadow(im,x,y,w,h,d=6):
    x0,y0=int(x-w/2+d),int(y-h/2+d);q=im[max(0,y0):y0+h,max(0,x0):x0+w];q[:]=(q*.5).astype(np.uint8)
def calA(t,q):
    im=WB['A'].copy();n=int(cl(q/.85)*21);shadow(im,150,215,222,236);a,m=page(222,236,'H','MONTH 1',n);sp(im,a,m,150,215);return im
def calB(t,q):
    """eight pages tear away one after another"""
    im=WB['B'].copy();k=cl(q/.85)*7.0;i=int(k);f=k-i;shadow(im,150,215,222,236)
    for j in(3,2,1):sp(im,*page(222,236,'T','',0,1),150+j*2,215+j*3)
    sp(im,*page(222,236,'T','MONTH %d'%min(8,i+(2 if f>0 and i<7 else 1)),30),150,215)
    for j in(0,1):
        u=f+j;p=i-j
        if 0<=p<7 and 0<u<1.7 and k<7+.9:
            a,m=page(222,236,'T','MONTH %d'%(p+1),30);e=u/1.7;put(im,a,m,150+(-1)**p*170*e,215-60*math.sin(e*3.1)+330*e*e,1-.25*e,(-1)**p*-55*e)
    return im,min(8,i+1)
def two_cals(t,q=9.):
    im=np.concatenate([WB['A'][:,:150],WB['B'][:,150:]],1)
    for x,col,n,s in((89,'H',21,-1),(211,'T',30,1)):
        y=138+2*math.sin(t*2.4+s);
        if col=='T':
            for j in(3,2,1):sp(im,*page(108,134,col,'',0,1),x+j*2,y+j*3)
        else:shadow(im,x,y,108,134)
        sp(im,*page(108,134,col,'',n),x,y)
    k1,k2=ss(q,.0,.14),ss(q,.12,.26);
    stampt(im,'3',4,89,264,HON,al=k1);stampt(im,'WEEKS',1,89,322,CREAMC,al=k1);stampt(im,'8',4,211,264,TEAL,al=k2);stampt(im,'MONTHS',1,211,322,CREAMC,al=k2)
    im[:,148:152]=(10,8,16);im[:,149:151]=(232,222,200);return im
# ---------------------------------------------------------------- the tower of months
MH=92;TB=1010;TH=1300;my_=lambda m:TB-m*MH
def _tower():
    y,x=np.mgrid[0:TH,0:W].astype(float);n26=noise(TH,W,26,8);n1=noise(TH,W,1.1,9);v=np.clip(.12+.70*(y/TH)+.05*n26,0,.99);sky=ramp(v,hx('0a0a26 141240 221a5a 382674 583488 86488e b8607e e08a70'),.9).astype(np.uint8);r=np.random.default_rng(3)
    for i in range(150):a,b=int(r.uniform(0,TH*.6)),int(r.uniform(0,W));sky[a,b]=(230,226,255)
    # far city
    for i in range(46):
        x0=int(r.uniform(-10,W));w_=int(r.uniform(14,34));h_=int(r.uniform(40,170));k=(x>=x0)&(x<x0+w_)&(y>TH-60-h_);sky[k]=(52,32,92) if i%2 else (66,40,104)
        for a in range(TH-52-h_,TH-60,9):
            for b in range(x0+3,x0+w_-3,6):
                if r.random()<.3 and 0<=b<W-1:sky[a:a+3,b:b+2]=(250,200,120)
    dim=sky.copy();lit=sky.copy()
    for m in range(-1,9):
        y1=my_(m);y0=y1-MH;P=P_T if m<1 else P_H if m<6 else P_R
        if m<0:P=P_U
        for T_,g in((dim,.30),(lit,.98)):
            k=(x>=58)&(x<196)&(y>=y0+2)&(y<y1);q=ramp(np.clip((.52+.05*n1+.12*(1-(y-y0)/MH)-.14*((x-58)/138))*(g if g<.5 else 1.),0,.99),P if g>.5 else P_U,.8);T_[k]=q[k]
            k=(x>=196)&(x<222)&(y>=y0+2-(x-196)*.55)&(y<y1-(x-196)*.55);q=ramp(np.clip((.26+.04*n1)*(g if g<.5 else 1.),0,.99),P if g>.5 else P_U,.8);T_[k]=q[k]
            k=(y>=y0+2-(222-58)*0)&(y<y0+8)&(x>=58)&(x<196);T_[k]=np.clip(T_[k].astype(int)+(46 if g>.5 else 16),0,255)
            cv2.rectangle(T_,(58,y0+1),(196,y1),(14,8,22),1);cv2.line(T_,(196,y0+1),(222,y0-13),(14,8,22),1);cv2.line(T_,(222,y0-13),(222,y1-14),(14,8,22),1)
            if m>=0:
                pc=np.array([(70,y0+16),(184,y0+16),(184,y1-10),(70,y1-10)]);cv2.fillPoly(T_,[pc],(244,236,220) if g>.5 else (62,54,92));cv2.polylines(T_,[pc],True,(30,16,30),1);cv2.rectangle(T_,(70,y0+16),(184,y0+26),tuple(int(z) for z in P[3 if g>.5 else 1]),-1)
                for a in range(4):
                    for b in range(7):q0=(78+b*14,y0+32+a*12);cv2.rectangle(T_,q0,(q0[0]+9,q0[1]+7),tuple(int(z) for z in P[4]) if g>.5 else (84,76,116),-1 if g>.5 else 1)
    return dim,lit
TD,TL=_tower()
TILE={}
for w,x0 in(('A',75),('B',75)):
    a=(WB[w][120:260,40:180] if w=='A' else WB[w][120:260,120:260]).copy();s=BU[w+'mid'];b=head(w+'mid',smile=0.,brow=.2);k=s['m'][120:260,5:145];a[k]=b[120:260,5:145][k];TILE[w]=cv2.resize(a,(62,62),interpolation=cv2.INTER_AREA)
def mark(t):
    P=[(c['u1'],0.),(c['u1']+.15,0.),(c['brief']+.25,.69),(c['f1']-.12,.78),(c['f1']+.12,1.),(c['f1']+.45,1.25),(c['six']-.10,5.80),(c['six']+.12,6.),(c['six']+.55,6.4),(c['scz']+.55,8.),(99,8.)]
    for (a,x),(b,y) in zip(P,P[1:]):
        if t<b:return x+(y-x)*(cl((t-a)/(b-a)) if y-x>2 else ss(t,a,b))
    return 8.
def tower(t):
    m=mark(t);ym=my_(m);top=int(np.clip(ym-262,0,TH-H));im=TD[top:top+H].copy();yy=int(ym-top);im[yy:]=TL[top+yy:top+H]
    for b in(1,6):
        y=int(my_(b)-top)
        if -20<y<H+20:
            on=m>=b-.02;cc=(HON if b==1 else ROSE) if on else (120,112,150);cv2.line(im,(46,y),(236,y),(14,8,22),5);cv2.line(im,(46,y),(236,y),cc,3);im[max(0,y-15):max(0,y+15),70:186]=(14,8,22);im[max(0,y-13):max(0,y+13),72:184]=cc if on else (58,50,84);txt(im,(128,y+1),'1 MONTH' if b==1 else '6 MONTHS',VT(32),(30,14,26) if on else (150,142,176),'mm')
    for w,b in(('A',.69),('B',8.)):
        y=int(my_(b)-top)
        if -50<y<H+50:
            x=238;on=m>=b-.05;a=TILE[w] if on else (TILE[w]*.4).astype(np.uint8);z=(HON if w=='A' else TEAL) if on else (110,104,140);y2=y-(0 if w=='A' else -6);cv2.rectangle(im,(x-34,y2-34),(x+33,y2+33),(12,8,20),-1);cv2.rectangle(im,(x-33,y2-33),(x+32,y2+32),z,2);sp(im,a,np.ones((62,62),bool),x,y2);cv2.line(im,(196,y),(x-34,y2),(12,8,20),4);cv2.line(im,(196,y),(x-34,y2),z,2)
    pu=int(2*math.sin(t*12));cv2.line(im,(40,yy),(214,yy),(60,20,10),7);cv2.line(im,(40,yy),(214,yy),(255,236,150),3);k=np.exp(-((Y-yy)/14)**2)*(X>40)*(X<214);z=RIM[:H,:W]<k*.5;im[z]=np.clip(im[z].astype(int)+60,0,255).astype(np.uint8)
    p=np.array([(20-pu,yy-10),(42-pu,yy),(20-pu,yy+10)]);cv2.fillPoly(im,[p],(255,220,90));cv2.polylines(im,[p],True,(40,14,10),2);return im,m
def clockbar(v,t,m,q):
    """score: the whole line, three zones, where we are now"""
    y=int(lp(-40,26,ss(q,0,.15)))
    if y<2:return
    x0,x1=22,248;v[y-2:y+26,x0-6:x1+6]=(8,6,16);v[y:y+24,x0-4:x1+4]=(24,18,42);f=lambda b:int(lp(x0,x1,b/8.4))
    for a,b,col in((0,1,TEAL),(1,6,HON),(6,8.4,ROSE)):
        v[y+5:y+19,f(a)+1:f(b)-1]=tuple(int(z*.30) for z in col);e=f(min(b,max(a,m)))
        if m>a:v[y+5:y+19,f(a)+1:max(f(a)+1,e-1)]=col;v[y+5:y+7,f(a)+1:max(f(a)+1,e-1)]=tuple(min(255,int(z*1.25)) for z in col)
    e=f(m);v[y+1:y+23,e-1:e+3]=(20,10,20);v[y+2:y+22,e:e+2]=(255,250,225)
# ---------------------------------------------------------------- three small doors
DY=[(110,200),(215,305),(320,410)]
def cabinet(t,qs):
    im=CB[0][0].copy()
    for (y0,y1),q in zip(DY,qs):
        i=int(round(cl(q)*7));im[y0-5:y1+6]=CB[i][0][y0-5:y1+6]
    for j,((y0,y1),q) in enumerate(zip(DY,qs)):
        i=int(round(cl(q)*7));k=CB[i][1].copy();k[:y0-5]=False;k[y1+6:]=False
        if i==0:continue
        d=PR[('drugs','ill','mood')[j]];a=d['im'].copy()
        if j==2:
            an=1.05*math.sin(t*3.4);cx,cy=45,38;n=np.hypot(X[:84,:90]-cx,Y[:84,:90]-cy);th=np.arctan2(X[:84,:90]-cx,-(Y[:84,:90]-cy));z=(n<26)&(n>17)&(np.abs(th)<1.45);a[z]=ramp(np.clip((th+1.5)/3,0,.99),hx('2c5aa8 5e94d0 d8d0b0 f0b040 e07020'),.6)[:84,:90][z] if 0 else np.array([(60,110,190),(110,160,210),(214,206,176),(240,180,70),(226,112,40)])[np.clip(((th+1.5)/3*5).astype(int),0,4)][z];cv2.line(a,(cx,cy),(int(cx+22*math.sin(an)),int(cy-22*math.cos(an))),(40,16,30),3);cv2.circle(a,(cx,cy),4,(40,16,30),-1)
        z=im.copy();y=(y0+y1)/2+3;sh=np.roll(d['m'],(3,5),(0,1));sm=np.zeros((84,90,3),np.uint8);sm[:]=(70,40,14);sp(z,sm,sh&~d['m'],92,y);sp(z,a,d['m'],92,y);im[k]=z[k]
    return im
def tick(v,x,y,q,s=1.):
    if q<=0:return
    P=[(x,y),(x+int(8*s),y+int(9*s)),(x+int(24*s),y-int(12*s))]
    for w,cc in((8,(8,20,22)),(4,(110,250,190))):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.08:cv2.line(v,P[1],P[2],cc,w)
# ---------------------------------------------------------------- the quiet months count too
@functools.lru_cache(40)
def sheetq(i,lit):
    """one month of a life: 0..5 quiet, 6..7 loud"""
    w,h=92,76;loud=i>5;y,x=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,1.2,i);a=ramp(np.clip((.80 if lit else .40)+.03*n-.08*(y/h),0,.99),PAP if lit or loud else hx('4a4458 6a6276 8a8090 a89cA4 c4b8b8 dcd0c8'.lower()),.7).astype(np.uint8);hd=20;a[:hd]=ramp(np.clip((.50 if lit else .22)+.04*n[:hd],0,.99),P_R if loud else P_H,.7);txt(a,(w//2,hd//2+1),'%d'%(i+1),VT(32),(255,248,230) if lit else (190,180,184),'mm');ink=(58,36,62) if lit else (108,98,120);ac=(214,74,96) if loud else ((40,140,146) if lit else (124,116,136));L=lambda *p,c_=ink,k=2:cv2.line(a,p[0],p[1],c_,k);cx,cy=46,47
    if i==0:   # phone ringing, not answered
        cv2.rectangle(a,(cx-9,cy-19),(cx+9,cy+19),ink,-1);cv2.rectangle(a,(cx-6,cy-14),(cx+6,cy+11),ac,-1);[L(*p) for s in(-1,1) for p in(((cx+s*14,cy-8),(cx+s*17,cy)),((cx+s*17,cy),(cx+s*14,cy+8)))]
    elif i==1: # closed door
        cv2.rectangle(a,(cx-14,cy-22),(cx+14,cy+22),ink,-1);cv2.rectangle(a,(cx-10,cy-18),(cx+10,cy+22),ac,-1);cv2.circle(a,(cx+5,cy+3),2,(250,230,160),-1)
    elif i==2: # empty chair
        cv2.rectangle(a,(cx-12,cy-20),(cx+12,cy-2),ac,-1);cv2.rectangle(a,(cx-12,cy-20),(cx+12,cy-2),ink,2);cv2.rectangle(a,(cx-15,cy+2),(cx+15,cy+7),ink,-1);L((cx-13,cy+7),(cx-13,cy+22),k=3);L((cx+13,cy+7),(cx+13,cy+22),k=3)
    elif i==3: # curtain shut
        L((cx-24,cy-20),(cx+24,cy-20),k=3);[cv2.rectangle(a,(cx-22+j*8,cy-17),(cx-16+j*8,cy+18),ac if j%2 else ink,-1) for j in range(6)]
    elif i==4: # plate not touched
        cv2.circle(a,(cx,cy),19,ink,2);cv2.circle(a,(cx,cy),12,ac,-1);L((cx-28,cy-14),(cx-28,cy+16),k=3);L((cx+28,cy-14),(cx+28,cy+16),k=3)
    elif i==5: # awake at night
        cv2.circle(a,(cx,cy),18,ac,-1);cv2.circle(a,(cx+8,cy-6),15,tuple(int(z) for z in a[24,6]),-1);[cv2.circle(a,p,1,ink,2) for p in((cx+22,cy-14),(cx+18,cy+10))]
    a[0]=a[-1]=(24,14,24);a[:,0]=a[:,-1]=(24,14,24);return a,np.ones((h,w),bool)
QX=(84,184);QY=[88,170,252,334]
HP=pickle.load(open('/home/claude/px/vid/stucktraveller/a/point.pkl','rb'))['point']
def handp(im,x,y,sc=.62):
    a,m=HP['im'].copy(),HP['m'].copy();yy,xx=np.mgrid[0:300,0:300];ys,xs=np.nonzero(m);tx,ty=xs.min(),ys[xs==xs.min()].mean();k=m&(xx>205);cu=(xx>200)&(np.abs(yy-(150+(xx-200)*.22))<40+2*np.sin(xx*.22))
    q=ramp(np.clip(.62-.45*(np.pad(yy,((0,220),(0,0)))[:520]-110-(np.pad(xx,((0,220),(0,0)))[:520]-200)*.22)/95+.10*np.sin(np.pad(xx,((0,220),(0,0)))[:520]*.20),0,.99),RUST,.8)[:300,:300];a[cu]=q[cu];m=m|cu;e=(cv2.dilate(cu.astype(np.uint8),np.ones((3,3)))>0)&~m;a[e]=(24,8,14);a[cu&(xx<206)]=(70,22,14);m|=e
    put(im,a,m,x+(150-tx)*sc,y+(150-ty)*sc,sc)
def months(t,lit,pt):
    im=ramp(np.clip(.42+.06*nz26+.03*nz1+.2*np.exp(-((X-120)**2+(Y-200)**2)/20000),0,.99),hx('04181c 08282e 0e3e46 165860 20747c 30929a'),.9).astype(np.uint8)
    for i in range(8):
        x,y=QX[i%2],QY[i//2];on=i>5 or i<lit;dy=0;loud=i>5
        if not loud and 0<=lit-i<1:dy=-int(5*math.sin(math.pi*(lit-i)))
        shadow(im,x,y,92,76,4);sp(im,*sheetq(i,on),x,y+dy)
        if loud:
            for j in range(3):
                R=(t*34+j*11)%33;a=int(R*.0);cv2.ellipse(im,(x,y+11),(int(4+R),int(3+R*.72)),0,0,360,(214,54,84),2 if R<20 else 1) if R<26 else None
            cv2.circle(im,(x,y+11),4,(120,16,40),-1)
        elif on:cv2.rectangle(im,(x-47,y-39+dy),(x+46,y+38+dy),HON,2)
    for i in range(7):
        a=(QX[i%2],QY[i//2]);b=(QX[(i+1)%2],QY[(i+1)//2])
    handp(im,*pt);return im
# ---------------------------------------------------------------- the clinic, the tag
def clinic(t,q):
    i=min(11,int(cl(q)*11.99));im,s=CLN[i];im=im.copy();x0,x1,y0,y1=_box(s);txt(im,((x0+x1)//2,(y0+y1)//2+1),'CLINIC',VT(32),(250,244,226),'mm');return im
def nametag(t,q):
    im=np.concatenate([WB['A'][:,:150],WB['B'][:,150:]],1);im=(im*.62).astype(np.uint8);d=PR['tag'];a=d['im'].copy();txt(a,(107,60),'DIAGNOSIS',VT(32),(90,70,90),'mm');txt(a,(107,90),'?',VT(48),(200,50,80),'mm');m=d['m'].copy();m[17:26,102:112]&=np.hypot(X[:9,:10]-4.5,Y[:9,:10]-4)>4;an=8*math.exp(-q*1.0)*math.sin(q*6.5+1.2);px=150;L=170;ax,ay=px+math.sin(math.radians(an))*L,20+math.cos(math.radians(an))*L
    cv2.line(im,(px,-5),(int(ax+math.sin(math.radians(an))*-44),int(ay-44)),(20,10,20),5);cv2.line(im,(px,-5),(int(ax+math.sin(math.radians(an))*-44),int(ay-44)),(230,200,140),2);sh=im.copy();z=np.zeros_like(a);k=put(sh,z,m,ax+8,ay+10,1.,-an);im[k]=(im[k]*.5).astype(np.uint8);put(im,a,m,ax,ay,1.,-an);return im
def listeners(t):
    j=int(t*3.2)%4;o=[]
    for w,ph in(('A',0),('B',2)):
        a,win=LI[w][(j+ph)%4];a=a.copy();s=STR['A'][150:412];a[win]=np.clip(s[win]*1.05,0,255).astype(np.uint8);o.append(a[1:261])
    im=np.concatenate(o,0);im[258:262]=(10,8,16);im[259:261]=(232,222,200);return im
def letter(v,x,y,col,n,q,rot):
    """a folded sheet with a different result for each"""
    if q<=0:return
    k=ss(q,0,.2);a,m=slip(col);b=np.zeros((H,W,3),np.uint8);b[:VH,:VW]=v;put(b,a,m,x,lp(VH+80,y,k)+2*math.sin(q*5),1.,rot);v[:]=b[:VH,:VW]
@functools.lru_cache(4)
def slip(col):
    h,w=112,104;y,x=np.mgrid[0:h,0:w].astype(float);a=ramp(np.clip(.74+.03*noise(h,w,1.2,3)-.10*(y/h),0,.99),PAP,.8).astype(np.uint8);P={'H':P_H,'T':P_T}[col];a[:26]=ramp(np.clip(.5+.05*noise(26,w,1.2,3),0,.99),P,.7);txt(a,(w//2,14),'RESULT',VT(32),(255,250,235),'mm');txt(a,(w//2,58),'?',VT(48),tuple(int(z) for z in P[3]),'mm')
    for i in range(3):a[84+i*8:86+i*8,14:w-14-i*16]=(170,156,154)
    a[0]=a[-1]=(24,14,24);a[:,0]=a[:,-1]=(24,14,24);return a,np.ones((h,w),bool)
# ================================================================ the film
CAM0=(150,262,1.12)
def frame(t):
    t=float(t)
    if t<c['why'] or t>=LOOP:
        T=t if t<LOOP else 0.
        if t<c['words']:
            k=ss(T,.16,.52);im=room(t,k);
            if t<LOOP:ripple(im,150,150,T+.02,v=310,R1=330,n=6,sp_=.20)
            v,p=view(im,*keys(T,[(0,CAM0),(.5,CAM0),(c['words'],(150,235,1.30))]));LB(v,t,.10,c['words']-.05,'THE SAME VOICE','',None,GOLD)
        elif t>=LOOP:v,p=view(room(t,1-ss(t,LOOP,LOOP+.3)),*CAM0)
        else:
            a=c['words'];im=duo(t,ss(t,a-.2,a+.1));ripple(im,150,120,t-a+.3,v=260,R1=300,n=9,sp_=.26);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['why'],(150,250,1.20))]))
            for x in(18,152):voice(v,x+6,x+94,46,t,16,(255,214,110))
            LB(v,t,a+.02,c['why']-.05,'THE SAME WORDS','',None,GOLD)
    elif t<c['real']:
        a=c['why'];b=c['leave'];v,p=view(duo(t,-.0,brow=.5),*keys(t,[(a,(150,252,1.16)),(b,(150,248,1.22)),(c['real'],(150,262,1.14))]));letter(v,68,310,'H',0,t-b,-4);letter(v,202,310,'T',0,t-b-.14,4);LB(v,t,a+.02,c['real']-.05,'WHY TWO DIFFERENT','DIAGNOSES?',None,RED,30)
    elif t<c['part']:
        a=c['real'];q=t-a;im=solo(t,'A',(round(3.2*ss(t,a+.1,a+.4),1),0),brow=.5);ripple(im,292,150,q+.35,v=230,R1=330,n=9,sp_=.24);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['part'],(166,226,1.36))]));LB(v,t,a+.02,c['part']-.05,'THE VOICE IS REAL','TO THEM',None,GOLD)
    elif t<c['nobody']:
        a=c['part'];s=c['silent'];see=ss(t,a+.05,a+.5);on=ss(t,c['on']-.10,c['on']+.25);im=brain(t,see,on,ss(t,s-.05,s+.25));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.5,(150,246,1.16)),(c['on']-.05,(SC[0],SC[1]+16,1.7)),(s-.05,(SC[0],SC[1]+20,1.95)),(s+.35,(154,238,1.30)),(c['nobody'],(154,238,1.36))]))
        if t<s:LB(v,t,a+.05,c['on']-.05,'THE PART','THAT HEARS',p(*SC),GOLD);LB(v,t,c['on'],s-.05,'IS SWITCHED ON','',None,GOLD)
        else:
            x,y=p(*EAR);cv2.line(v,(66,76),(x-6,y-34),(8,8,20),4);cv2.line(v,(66,76),(x-6,y-34),(130,190,220),2);meter(v,14,28,116,'SOUND IN THE ROOM',t,False,(130,190,220),t-s+.02);meter(v,140,28,116,'HEARING AREA',t,True,(255,200,80),t-s-.08);LB(v,t,s,c['nobody']-.05,'IN A SILENT ROOM','',None,BLU)
    elif t<c['watch']:
        a=c['nobody'];v,p=view(solo(t,'B',(0,0),brow=.3),*keys(t,[(a,(150,250,1.14)),(c['watch'],(150,240,1.28))]));LB(v,t,a+.02,c['watch']-.05,'NOBODY IS','PRETENDING',None,GOLD)
    elif t<c['work']:
        a=c['watch'];v,p=view(curtains(t,(t-a-.25)/.75),*keys(t,[(a,(150,200,1.12)),(c['work'],(150,206,1.22))]));LB(v,t,a+.02,c['work']-.05,'BOTH FEEL WATCHED','',None,ROSE)
    elif t<c['look']:
        a=c['work'];v,p=view(workbag(t,t-a),*keys(t,[(a,(150,232,1.12)),(c['look'],(150,206,1.24))]));LB(v,t,a+.02,c['look']-.05,'BOTH STOPPED','GOING TO WORK',None,ROSE)
    elif t<c['three']:
        a=c['look'];v,p=view(room(t,0.,int(21*ss(t,a+.2,a+.8)),int(30*ss(t,a+.2,a+.8))),*keys(t,[(a,(150,262,1.12)),(a+.2,(150,255,1.13)),(c['three']-.1,(150,186,1.28)),(c['three'],(146,180,1.36))]));LB(v,t,a+.05,c['three']-.05,'LOOK AT','THE CALENDARS',None,GOLD)
    elif t<c['eight']:
        a=c['three'];q=t-a-.10;v,p=view(calA(t,q),*keys(t,[(a,(150,214,1.14)),(c['eight'],(150,222,1.20))]));LB(v,t,a+.02,c['eight']-.05,'THREE WEEKS','',None,HON)
    elif t<c['diff']:
        a=c['eight'];im,n=calB(t,t-a-.12);v,p=view(im,*keys(t,[(a,(150,214,1.14)),(c['diff'],(150,222,1.20))]));LB(v,t,a+.02,c['diff']-.05,'EIGHT MONTHS','',None,TEAL)
    elif t<c['u1']:
        a=c['diff'];v,p=view(two_cals(t,t-a-.05),*keys(t,[(a,(152,238,1.10)),(c['u1'],(152,250,1.10))]));LB(v,t,a+.02,c['u1']-.05,"THAT'S THE",'DIFFERENCE',None,GOLD)
    elif t<c['so']:
        im,m=tower(t);v,p=view(im,*keys(t,[(c['u1'],(146,258,1.12)),(c['f1'],(152,250,1.18)),(c['f1']+.6,(150,250,1.12)),(c['six'],(150,250,1.12)),(c['so'],(154,256,1.18))]));clockbar(v,t,m,t-c['u1'])
        LB(v,t,c['u1']+.02,c['brief']-.05,'UNDER 1 MONTH','',None,TEAL);LB(v,t,c['brief'],c['f1']-.05,'BRIEF PSYCHOTIC','DISORDER',None,TEAL);LB(v,t,c['f1'],c['six']-.05,'1 MONTH UP TO 6','SCHIZOPHRENIFORM',None,HON);LB(v,t,c['six'],c['so']-.05,'6 MONTHS OR MORE','SCHIZOPHRENIA',None,ROSE)
    elif t<c['also']:
        a=c['so'];im=duo(t,ss(t,a+.05,a+.3)*(1-ss(t,c['mean'],c['mean']+.3)));ripple(im,150,110,t-a+.2,v=240,R1=280,n=8,sp_=.28);v,p=view(im,*keys(t,[(a,(150,254,1.12)),(c['also'],(150,248,1.2))]));z=card(v,t-a-.05,'VOICES MEAN','SCHIZOPHRENIA',312);cross(v,t-c['mean'],*z)
    elif t<c['ask']:
        a=c['also'];k=[ss(t,c[n]-.08,c[n]+.30) for n in('drugs','ill','mood')];im=cabinet(t,k);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['drugs'],(150,232,1.17)),(c['mood'],(150,262,1.17)),(c['check'],(150,250,1.12)),(c['ask'],(150,250,1.15))]))
        for (y0,y1),q,s in zip(DY,k,(('DRUGS',''),('MEDICAL','ILLNESS'),('CHANGE','IN MOOD'))):
            if q>.75:
                x,y=p(184,(y0+y1)/2)
                for j,w in enumerate(s):
                    if w:yy=y+(0 if not s[1] else (-15 if j==0 else 15));txt(v,(x+2,yy+2),w,VT(32),(90,48,10),'mm');txt(v,(x,yy),w,VT(32),(255,250,232),'mm')
        LB(v,t,a+.02,c['check']-.05,'IT CAN COME FROM','',None,GOLD,34);LB(v,t,c['check'],c['ask']-.04,'CHECK THOSE FIRST','',None,GRN,40)
        for i,(y0,y1) in enumerate(DY):x,y=p(238,(y0+y1)/2);tick(v,x-8,y,t-c['check']-.12-.16*i)
    elif t<c['loud']:
        a=c['ask'];e=c['loud']-.25;o=(.15+.75*abs(math.sin(t*10.5))*(.5+.5*math.sin(t*4.3+1))) if a+.1<t<e else 0;v,p=view(sister(t,o,(-.10*math.sin(t*1.5),0)),*keys(t,[(a,(150,236,1.13)),(c['loud'],(150,232,1.26))]));LB(v,t,a+.02,c['began']-.05,'ASK THE FAMILY','',None,HON);LB(v,t,c['began'],c['loud']-.05,'WHEN DID IT','REALLY BEGIN?',None,HON)
    elif t<c['dont']:
        a=c['loud'];b=c['quiet'];n=ss(t,b,b+.12)*.01+cl((t-b-.02)/1.0)*6.99;k=ss(t,a,a+.2);j=min(5,int(n)) if t>b else 7
        tg=(214,360) if t<b-.05 else (QX[j%2]+30,QY[j//2]+10);u=ss(t,b-.05,b+.15);pt=(lp(330,212,k),358) if t<b-.05 else (lp(212,212+(8 if j%2 else -6),u),lp(358,lp(QY[0]+14,QY[2]+14,cl((t-b)/1.0)),u));im=months(t,n if t>b else 0,pt)
        v,p=view(im,*keys(t,[(a,(160,296,1.24)),(b-.1,(160,300,1.30)),(b+.3,(150,246,1.12)),(c['dont'],(150,246,1.13))]));LB(v,t,a+.02,b-.05,'NOT ONLY','THE LOUD PART',None,ROSE,30);LB(v,t,b,c['dont']-.05,'THE QUIET MONTHS','COUNT TOO',None,HON,366)
    elif t<c['name']:
        a=c['dont'];q=t-a;im=room(t,0.,int(cl(q/2.0)*30),int(cl(q/2.0)*30));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['name'],(150,196,1.32))]));z=card(v,q-.05,'WAIT','SIX MONTHS',284);cross(v,t-c['fill'],*z);LB(v,t,a+.02,c['name']-.05,"DON'T SIT",'AND WAIT',None,RED)
    elif t<c['treat']:
        a=c['name'];v,p=view(nametag(t,t-a),*keys(t,[(a,(150,240,1.12)),(c['treat'],(150,226,1.2))]));LB(v,t,a+.02,c['treat']-.05,'THE NAME CAN WAIT','',None,GOLD)
    elif t<c['same']:
        a=c['treat'];v,p=view(clinic(t,(t-a)/(c['same']-a)),*keys(t,[(a,(150,250,1.14)),(c['same'],(150,226,1.36))]));LB(v,t,a+.02,c['same']-.05,"THE TREATMENT","CAN'T",None,GRN)
    elif t<c['two']:
        a=c['same'];im=duo(t,.6);ripple(im,150,120,t-a+.3,v=260,R1=300,n=6,sp_=.24);v,p=view(im,*keys(t,[(a,(150,256,1.12)),(c['two'],(150,250,1.2))]));[voice(v,x+6,x+94,46,t,16,(255,214,110)) for x in(18,152)];LB(v,t,a+.02,c['two']-.05,'SAME VOICE','',None,GOLD)
    elif t<c['both']:
        a=c['two'];v,p=view(two_cals(t),*keys(t,[(a,(152,250,1.10)),(c['both'],(152,238,1.10))]));LB(v,t,a+.02,c['both']-.05,'TWO CALENDARS','',None,GOLD)
    else:
        a=c['both'];v,p=view(listeners(t),*keys(t,[(a,(150,258,1.11)),(LOOP,(150,254,1.14))]));LB(v,t,a+.02,LOOP-.06,'BOTH GET SEEN NOW','',None,GRN,218)
    return cuts(v,t,C,['words','why','real','part','nobody','watch','work','look','three','eight','diff','u1','so','also','ask','loud','dont','name','treat','same','two','both',LOOP])
if __name__=='__main__':main('twocalendars',frame,DUR,sys.argv)
