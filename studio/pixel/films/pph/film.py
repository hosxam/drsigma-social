import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
_X,_Y=X_,Y_
AD='/home/claude/px/vid/pph/assets_local/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
CE=_l('cells');WO=_l('womb');WA=_l('wall');PR=_l('props');HD=_l('hands');PT=_l('point')['point']
C,DUR=cues('pph',dict(why=('so why',0,-.06),look=('look at',0,-.08),nine=('for nine',0,-.08),big=('big open',0,-.05),fed=('fed the',0,-.05),now=('now the',0,-.08),away=('peeled away',0,-.05),every=('every one of',0,-.08),tap=('open tap',0,-.05),noti=('theres no',0,-.08),so=('so the body',0,-.08),clev=('something clever',0,-.05),fib=('the muscle',0,-.08),crs=('like crossed',0,-.05),sq=('and when the',0,-.08),sq2=('squeezes',0,-.05),pinch=('they pinch',0,-.08),shut=('shut',0,-.05),but=('but this',0,-.08),isnt=('it isnt',0,-.08),soft=('its soft',0,-.08),open2=('and all the',0,-.08),dont=('dont guess',0,-.08),loss=('loss',0,-.05),eyes=('your eyes',0,-.08),lie=('lie',0,-.02),meas=('measure it',0,-.08),v5=('500',0,-.05),act=('thats when',0,-.05),v3=('300',0,-.08),pul=('if her',0,-.05),onet=('and dont',0,-.08),wait=('then wait',0,-.05),all_=('do it all',0,-.08),tog=('together',0,-.05),rub=('rub the',0,-.08),oxy=('give oxytocin',0,-.08),txa=('give tranexamic',0,-.08),flu=('give fluids',0,-.08),tears=('check for',0,-.08),help_=('and call',0,-.08),feel=('feel it',0,-.08),hard=('hard',0,-.05),ball=('like a',0,-.05),taps=('the taps are',1,-.08),most=('thats why',0,-.08),mus=('a muscle',0,-.08),fist=('making a',0,-.05)),tail=.95) if True else None
c=C;LOOP=DUR-.34;BM=np.tile(B8+.5,(66,38))[:H,:W];MINT=(60,214,180)
SURF=206+5*np.sin(_X/43+.6)+2*np.sin(_X/17);S1=SURF[0];VX=(42,114,186,258);vx=lambda i,y:VX[i]+6*math.sin(y/27+i*1.7)
RN=np.random.default_rng(11).random((90,4))
def sp(im,s,x,y,al=1.,white=0.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BM[y0+b:y0+d,x0+a:x0+e]<al)
    T[k]=q[...,:3][k] if white<=0 else (q[...,:3][k]*(1-white)+np.array([255,250,240])*white).astype(np.uint8)
rsz=lambda s,k:cv2.resize(s,None,fx=k,fy=k,interpolation=0)
CS=CE['hisps'];CM=CE['hispm'];CT=[rsz(s,.62) for s in CS];CU=[rsz(s,.42) for s in CS]
def motes(im,t,n=34,col=(110,140,214)):
    for i in range(n):a,b,e,f=RN[(i*7+3)%90];x=int((a*W+t*9*(1+e))%W);y=int(b*510+5*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=col
# ---------- the wall of the womb, from the side
COL=np.clip((np.arange(W)//72),0,3)
def wallim(ks):
    im=np.empty((H,W,3),np.uint8);lm=np.empty((H,W),bool)
    for i,k in enumerate(ks):q=COL==i;j=int(round(cl(k)*8));a,b=np.nonzero(q)[0][[0,-1]];im[:,a:b+1]=WA['wall'][j][:,a:b+1];lm[:,a:b+1]=WA['wlum'][j][:,a:b+1]
    return im,lm
def stream(im,x,y0,g,t,seed=0,y1=H):
    """a clean ribbon of blood with cells, g 0..1 strength"""
    if g<=.03:return
    u=np.clip((_Y-y0)/240,0,1);w=(8.5+8*u)*g**.7+1.8*np.sin(_Y/15-t*17+seed)*u+1.2*np.sin(_Y/7-t*25+seed);d=_X-x-3*np.sin(_Y/38-t*6+seed)*u
    x0,x1=max(0,int(x-34)),min(W,int(x+34));s=(slice(int(y0),int(y1)),slice(x0,x1));k=(np.abs(d[s])<w[s]);v=.50-.030*d[s]+.10*np.sin(_Y[s]/9-t*26+seed+d[s]*.25)-.10*u[s];R=im[s];z=ramp(np.clip(v,0,.99),STP,.8);q=k&(BM[s]<(.96-.30*u[s]));R[q]=z[q];e=(np.abs(d[s])>=w[s])&(np.abs(d[s])<w[s]+1.2)&(BM[s]<.9-.5*u[s]);R[e]=(48,4,24)
    for i in range(int(3+7*g)):
        a,b,e_,f=RN[(i*5+seed*17)%90];q=(t*(1.0+.25*b)+a)%1;y=y0+4+q*(330);sp(im,(CS if i%3 else CM)[int(t*9+f*12)%12],x+(b-.5)*(14+40*q)*g+3*math.sin(y/38-t*6+seed)*q,y)
STP=hx('5a0a18 86121e b01c26 d43830 ee6a4c ff9e78')
def vcells(im,lm,t,sp_=1.,ks=(0,)*4):
    b=im.copy()
    for i in range(4):
        if ks[i]>.75:continue
        for j in range(8):
            a,g,e,f=RN[j+i*9];y=((a+j/8+t*.62*sp_)%1)*236-14;sp(b,CS[int(t*6+f*12)%12],vx(i,y)+(g-.5)*8,y)
    im[lm]=b[lm]
def placen(im,drop,t=0.,dx=0.):
    """drop : px per column (array W)"""
    P=WA['pl'];yy=np.round(_Y-(S1-3)-drop).astype(int);xx=np.clip(np.round(_X-dx).astype(int),0,W-1);k=(yy>=0)&(yy<P.shape[0]);q=P[np.clip(yy,0,209),xx];k&=q[...,3]>0;im[k]=q[...,:3][k]
def threads(im,drop,t):
    for i in range(26):
        x=int(6+i*11.5);d=drop[min(x,W-1)]
        if 3<d<34:
            y=int(S1[x]);cv2.line(im,(x,y-1),(x+int(3*math.sin(i)),int(y+d)),(60,6,26),3);cv2.line(im,(x,y-1),(x+int(3*math.sin(i)),int(y+d)),(240,150,130),1)
def tapp(im,i,a,wh=0.):sp(im,WO['tap'][int(round(cl(a)*7))],vx(i,206),S1[VX[i]]+34,1,wh)
def wallsc(t,ks=(0,)*4,drop=None,g=None,taps=None,sp_=1.):
    im,lm=wallim(ks);motes(im,t) if False else None;vcells(im,lm,t,sp_,ks)
    if g is not None:
        for i in range(4):stream(im,vx(i,206),S1[VX[i]]-3 if taps is None else S1[VX[i]]+66,g[i],t,i+1)
    if drop is not None:threads(im,drop,t);placen(im,drop,t)
    if taps is not None:
        for i in range(4):
            if taps[i] is not None:tapp(im,i,taps[i])
    return im
def peel(q,fr=.30,acc=900.):z=np.maximum(0,q-fr*np.arange(W)/W);return acc*z*z+10*np.minimum(1,z*14)
def hook(t):
    q=t-.10;d=peel(q);g=[cl((q-.30*x/W-.03)/.16) for x in VX];im=wallsc(t,drop=d if d.min()<330 else None,g=g)
    return im
# ---------- whole womb
def flowin(im,t,qi,cx,cy,g,sc=1.):
    if g<=0:return
    st=WO['site'][qi]
    for i,(x,y,w) in enumerate(st):
        x0,y0=cx+(x-150)*sc,cy+(y-200)*sc
        for j in range(int(16*g)):
            a,b,e,f=RN[(i*13+j*3)%90];q=(t*(.55+.12*b)+a+j/16)%1;y=lp(y0,cy+190*sc,q);x=lp(x0,cx+(b-.5)*16*sc,ss(q,.0,.62))+(e-.5)*7;sp(im,(CT if j%3 else CU)[int(t*8+f*12)%12],x,y,1 if q<.9 else (1-q)*10)
def whole(t,q,flow=0.,cut=True,cx=150,cy=262,sc=1.,bg=True,im=None,br=.012,al=None):
    if im is None:im=WA['cav'].copy();motes(im,t)
    i=int(round(cl(q)*8));s=WO['cut' if cut else 'ext'][i];z=sc*(1+br*math.sin(t*2.6));sh=np.zeros((H,W),bool)
    put(im,s[...,:3],s[...,3]>0,cx,cy,z,0,al)
    if cut:flowin(im,t,i,cx,cy,flow,sc)
    return im
# ---------- looking straight at the fibres
CEN=((92,138),(214,214),(92,322),(220,392))
def fibs(t,s=0.,slack=False,gold=0.,dr=1.):
    if slack:i=int(t*4)%6;im=WA['slk'][i].copy();lm=WA['slkl'][i]
    else:i=int(round(cl(s)*15));im=WA['fib'][i].copy();lm=WA['flum'][i]
    b=im.copy()
    for n,(x,y) in enumerate(CEN):
        for j in range(6):
            a,g,e,f=RN[n*6+j];q=(t*.8+a+j/6)%1;an=f*6.28+q*1.5;R=4+30*q;sp(b,(CU if q<.25 else CT if q<.5 else CS if q<.8 else CM)[int(t*7+e*12)%12],x+math.cos(an)*R,y+math.sin(an)*R)
    im[lm]=b[lm]
    if gold>0:
        for j in range(34):
            a,g,e,f=RN[(j*5+2)%90];n=j%4;q=cl(gold*1.7-a*.7);x0,y0=CEN[n];an=f*6.28;R=lp(0,46+40*g,ss(q,0,1))
            if q>0:x,y=x0+math.cos(an)*R,y0+math.sin(an)*R;cv2.circle(im,(int(x),int(y)),6,(60,30,6),-1);cv2.circle(im,(int(x),int(y)),5,(240,176,40),-1);cv2.circle(im,(int(x)-1,int(y)-1),2,(255,246,190),-1)
    return im
# ---------- clot at one open vessel
NET=[(x,y) for y in range(5) for x in range(6)]
def clot(t,ts,hold=False):
    """fibrin threads across the mouth of vessel 1. ts = start"""
    q=t-ts;im=wallsc(t,g=(1,1,1,1) if not hold else (1,lp(1,.0,ss(q,.15,.8)),1,1));x0,y0=vx(1,206),S1[114]
    def P(i,j):
        a,b,e,f=RN[i*7+j];x=x0+(i-2.5)*(14-2.2*j)+(a-.5)*11;y=y0+3+j*12+(b-.5)*7-2.2*(i-2.5)**2*(j>1)*.6
        if not hold:
            z=max(0,q-.30-.35*e);y+=620*z*z;x+=(a-.5)*90*z
        else:x+=1.0*math.sin(t*9+i);y+=1.2*math.sin(t*11+j)
        return x,y
    k=ss(q,0,.28);L=[]
    for i,j in NET:
        if RN[i*3+j][2]<k*1.2:sp(im,CS[int(i*3+j)%12],*[u+v for u,v in zip(P(i,j),(5,5))])
        for a,b in((1,0),(0,1),(1,1)) if (i+j)%2 else ((1,0),(0,1),(1,-1)):
            if 0<=i+a<6 and 0<=j+b<5:
                p,r=P(i,j),P(i+a,j+b)
                if math.dist(p,r)<70 and RN[(i*11+j*5+a)%90][3]<k*1.1:L.append((p,r))
    for w,col in((3,(84,34,30)),(1,(250,220,150))):
        for p,r in L:cv2.line(im,tuple(int(v) for v in p),tuple(int(v) for v in r),col,w)
    if hold:                                     # tranexamic acid sits on the threads
        for n,(i,j) in enumerate(NET):
            z=ss(q,.30+.012*n,.52+.012*n)
            if z>0 and n%2==0:
                x,y=P(i,j);x,y=lp(x+(120 if i>2 else -120),x,z),lp(y+70,y,z);w=6;h=np.array([(x+w*math.cos(a*1.047+.5),y+w*math.sin(a*1.047+.5)) for a in range(6)],np.int32);cv2.fillPoly(im,[h],MINT);cv2.polylines(im,[h],True,(4,60,56),1);im[int(cl(y-3,0,H-2)):int(cl(y-1,0,H-1)),int(cl(x-3,0,W-2)):int(cl(x,0,W-1))]=(226,255,246)
    return im
# ---------- hand on the sheet
def hand(im,d,x,y,sc=1.,rot=0.,sh=8):
    m=np.zeros((H,W),bool);t_=im.copy();m=put(t_,d['im'],d['m'],x,y,sc,rot);s=np.roll(np.roll(m,sh,0),int(sh*.7),1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=t_[m];return m
def belly(t,q,rubk=1.,x=None,glow=0.):
    im=PR['belly'].copy();cx,cy=150,250;z=(1+.03*math.sin(t*3));i=int(round(cl(q)*8));R=lp(104,86,q)
    k=((_X-cx)/(R*1.12))**2+((_Y-cy)/(R*1.36))**2;w=k<1;im[w]=WA['cav'][w]
    s=WO['ext'][i];put(im,s[...,:3],s[...,3]>0,cx,cy+12,.66*z,0)
    e=(k>=1)&(k<1.05);im[e]=(250,255,246);e=(k>=1.05)&(k<1.10);im[e]=(20,60,66)
    if glow>0:e=(k>=1.10)&(k<1.10+.35*glow)&(BM<.6);im[e]=(255,226,120)
    a=t*7.5;px,py=(205+17*math.cos(a)*rubk,262+13*math.sin(a)*rubk);hand(im,HD['rub'],px+30,py+20,.96,3*math.sin(a)*rubk);return im
# ---------- on-screen furniture
def stamp(v,q,s,cx,y,col=(226,34,52)):
    if q<0:return
    k=lp(1.9,1,ss(q,0,.12));f=VT(48);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+18;h=46;L=np.zeros((h,w,3),np.uint8);L[:]=col;L[2:-2,2:-2]=(255,240,226);L[4:-4,4:-4]=col;txt(L,(w//2,h//2+1),s,f,(255,244,230),'mm')
    if k>1.02:L=cv2.resize(L,None,fx=k,fy=k,interpolation=0)
    h,w=L.shape[:2];x0,y0=cx-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,VW-x0),min(h,VH-y0)
    if k<=1.02:v[y0+4:y0+h+4,x0+4:x0+w+4]=(12,8,16);v[y0-1:y0+h+1,x0-1:x0+w+1]=(12,8,16)
    v[y0+b:y0+d,x0+a:x0+e]=L[b:d,a:e]
def tag(v,x,y,s,col):w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+12;v[y-1:y+31,x-1:x+w+1]=(8,8,14);v[y:y+30,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=col;txt(v,(x+w//2,y+16),s,VT(32),col,'mm')
def _ic():
    o=[];INK=(14,20,40)
    def new():I=Image.new('RGB',(26,26),(1,2,3));return I,ImageDraw.Draw(I)
    h=HD['rub'];a=h['im'].copy();a[~h['m']]=(1,2,3);a=cv2.resize(a[36:266,60:290],(26,26),interpolation=0);o.append(a)
    I,d=new();d.line((3,22,9,16),fill=(220,232,240),width=2);d.polygon([(8,13),(13,18),(22,9),(17,4)],fill=(240,190,60),outline=(255,248,210));d.line((19,2,24,7),fill=(220,232,240),width=2);d.line((20,6,23,3),fill=(220,232,240),width=2);o.append(np.array(I))
    I,d=new()
    for p in((2,6,24,18),(2,18,24,6),(2,12,24,13),(8,2,14,24),(18,2,11,24)):d.line(p,fill=(238,196,120),width=1)
    for x,y in((6,8),(16,8),(10,15),(19,17),(5,20)):d.ellipse((x-3,y-3,x+3,y+3),fill=(214,48,48),outline=(110,12,24))
    o.append(np.array(I));I,d=new();d.rounded_rectangle((6,3,20,18),3,fill=(150,214,236),outline=(240,252,255));d.rectangle((8,8,18,13),fill=(246,241,226));d.line((13,18,13,25),fill=(190,220,240),width=2);o.append(np.array(I))
    I,d=new();d.ellipse((3,3,17,17),fill=(60,90,150),outline=(255,230,140),width=2);d.line((16,16,23,23),fill=(255,230,140),width=3);d.line((7,8,11,13),fill=(226,34,52),width=2);o.append(np.array(I))
    I,d=new();d.ellipse((3,3,22,22),fill=(214,34,48),outline=(255,170,150),width=2);d.rectangle((11,7,14,18),fill=(255,250,240));d.rectangle((7,11,18,14),fill=(255,250,240));o.append(np.array(I));return o
IC=_ic();NMS=('RUB','OXYTOCIN','TXA','FLUIDS','TEARS?','HELP')
def tile(v,x,y,w,h,i,on,cur=False,big=False):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-1:y+h+1,x-1:x+w+1]=(255,236,150) if cur else (8,8,16);v[y:y+h,x:x+w]=(22,94,96) if on else (24,28,46);v[y:y+2,x:x+w]=MINT if on else (60,66,92)
    s=IC[i];k=2 if big else 1;s=cv2.resize(s,None,fx=k,fy=k,interpolation=0);n=26*k;xx=x+(w-n)//2;yy=y+(9 if big else (h-n)//2+1);q=v[yy:yy+n,xx:xx+n];m=(s!=(1,2,3)).any(-1);q[m]=s[m] if on else (s[m]@np.array([.12,.22,.06]))[:,None].astype(np.uint8)+30
    if big:txt(v,(x+w//2,y+h-13),NMS[i],SK,(236,255,248) if on else (110,118,150),'mm')
def strip(v,t,i,t0):
    y=int(lp(-40,28,ss(t,t0-.3,t0)));
    if y<2:return
    for j in range(6):tile(v,12+j*42,y,36,34,j,True,j==i and int(t*6)%4!=3)
def dim(v,k=.45):return (v*k).astype(np.uint8)
def redge(v,t):return edge(v,(224,30,50)) if int(t*5)%2==0 else v
YV=lambda v:372-226*math.sqrt(max(0,v)/700)
def pouch(t,lv,pour=1.,ln=None):
    im=PR['p0'].copy();y=YV(lv);k=PR['pm']&(_Y>y+1.6*np.sin(_X/9+t*8)*pour);im[k]=PR['p1'][k];e=PR['pm']&(np.abs(_Y-y-1.6*np.sin(_X/9+t*8)*pour)<1.6);im[e]=(255,150,120)
    if pour>0:
        x=150+2*math.sin(t*7);k=(np.abs(_X-x-1.4*np.sin(_Y/9-t*22))<3.4)&(_Y>126)&(_Y<y);z=ramp(np.clip(.6-.07*(_X-x)+.1*np.sin(_Y/7-t*26),0,.99),STP,.8);im[k]=z[k]
        for i in range(5):a=RN[i];q=(t*2.2+a[0])%1;r=int(3+14*q);cv2.ellipse(im,(int(x),int(y)+1),(r,max(1,r//4)),0,0,360,(255,170,140),1)
    if ln:line(im,ln,(255,226,120),t)
    for v_,s in((300,'300'),(500,'500')):yy=int(YV(v_));x=int(150+100*(1-((yy-122)/250)**1.5)**.72)-36;txt(im,(x,yy-1),s,VT(32),(255,250,232),'rm',(20,14,40))
    return im
def line(im,v_,col,t):
    y=int(YV(v_));
    if int(t*8)%3:im[y-1:y+3,30:270]=np.where((np.arange(240)//6%2==0)[None,:,None],np.array(col,np.uint8),im[y-1:y+3,30:270])
def bagsc(t):
    im=PR['bag'].copy();txt(im,(146,164),'FLUIDS',SK,(18,30,60),'mm')
    for i in range(9):a,b,e,f=RN[i];q=(t*.4+a)%1;y=int(226-112*q);x=int(104+b*84);im[y:y+2,x:x+2]=(250,255,255)
    q=(t*2.6)%1;y=int(288+50*q*q);cv2.circle(im,(150,y),4,(20,50,90),-1);cv2.circle(im,(150,y),3,(190,236,250),-1)
    if q<.3:cv2.ellipse(im,(150,340),(int(4+40*q),2),0,0,360,(255,255,255),1)
    for y in range(int((t*90)%24)+376,H,24):im[y:y+6,149:151]=(255,255,255)
    return im
def tearsc(t,q):
    im=whole(t,.55,0,False,150,170,1.);y=lp(100,322,ss(q,0,.42));x=150+34*math.sin(q*7)*(1-ss(q,.35,.5));R=46;d=np.hypot(_X-x,_Y-y)
    if q>.10:                                   # a small split at the edge of the cervix
        p=bez([(160,304),(168,314),(162,324),(171,334)],8).astype(np.int32);cv2.polylines(im,[p],False,(255,196,170),5);cv2.polylines(im,[p],False,(70,4,20),3)
    k=d>=R;im[k]=(im[k]*.42).astype(np.uint8);k=(d<R)&(BM<.22);im[k]=np.clip(im[k].astype(int)+60,0,255).astype(np.uint8)
    for r,cc in((R+3,(30,16,10)),(R+1,(248,208,96)),(R-1,(120,70,10))):cv2.circle(im,(int(x),int(y)),r,cc,3 if r==R+1 else 1)
    a=np.array([x+36,y+36]);b=a+[52,62];
    for w,cc in((15,(24,12,10)),(11,(24,130,122)),(3,(150,244,226))):cv2.line(im,tuple(int(v) for v in a),tuple(int(v) for v in b),cc,w)
    return im
def callsc(t,q):
    im=PR['ward'].copy();im[:,:]=ramp(np.clip(.34+.05*np.sin(_X/60)+.32*np.exp(-((_X-150)**2+(_Y-220)**2)/9000)*(.6+.4*(int(q*6)%2 if q>.3 else 0)),0,.99),hx('0a0c22 121638 1c2250 2a326c 4a4488 7a4a8c b0586c e88060'),.9)
    pr=ss(q,.18,.28);b=PR['but'][int(round(pr*2))];sp(im,b,150,214)
    if q>.3:
        for j in range(3):r=int(96+((q-.3)*170+j*46)%138);cv2.circle(im,(140,222),r,(255,150,120),2)
    d=PT;tp=d['tip'];x,y=lp(230,144,ss(q,0,.24)),lp(330,226,ss(q,0,.24));hand(im,d,x+150-tp[0],y+150-tp[1],1.,0);return im
def final(t):
    a=c['mus'];f=c['fist'];q=ss(t,f+.02,f+.42);im=WA['cav'].copy();motes(im,t);z=q+.10*math.sin(max(0,t-f-.45)*9)*math.exp(-max(0,t-f-.45)*3)*(q>.98);
    s=WO['ext'][int(round(cl(z)*8))];put(im,s[...,:3],s[...,3]>0,92,230,.60)
    h=HD['fist'][int(round(cl(q)*8))];x=lp(340,200,ss(t,a,a+.30));hand(im,h,x,304,.90,0);return im
def frame(t):
    t=float(t)
    if t>=LOOP:
        q=t-LOOP;im=hook(0.);return cuts(view(im,150,lp(236,232,q/.34),lp(1.22,1.14,ss(q,0,.34)))[0],t,C,[LOOP])
    if t<c['why']:
        im=hook(t);dx,dy=shake(t-.14,7);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,232,1.14)),(.45,(150,240,1.16)),(c['why'],(150,262,1.30))]),(dx,dy,0))])
        if t>.45:v=redge(v,t)
        LB(v,t,.12,c['why']-.03,'THE BABY IS OUT','THE PLACENTA TOO',None,GOLD)
    elif t<c['look']:
        a=c['why'];im=whole(t,0,1.);v,p=view(im,*keys(t,[(a,(150,250,1.42)),(a+.5,(150,268,1.12)),(c['look'],(150,262,1.16))]));v=redge(v,t);LB(v,t,a+.05,c['look']-.04,"WHY DOESN'T EVERY",'MOTHER BLEED?',None,RED)
    elif t<c['nine']:
        a=c['look'];im=whole(t,0,1.);v,p=view(im,*keys(t,[(a,(150,250,1.16)),(a+.25,(150,240,1.2)),(c['nine'],(150,128,2.9))]));LB(v,t,a+.05,c['nine']-.05,'LOOK AT THE WALL','OF THE WOMB',None,GOLD)
    elif t<c['now']:
        a=c['nine'];im=wallsc(t,drop=np.zeros(W))
        for i in range(30):                      # her blood fans out in the placenta
            u,b,e,f=RN[i];n=i%4;q=(t*.42+u)%1;an=(b-.5)*2.2;R=92*q;x,y=vx(n,206)+math.sin(an)*R*.6,S1[VX[n]]+4+math.cos(an)*R;sp(im,CT[int(t*7+f*12)%12],x,y,1 if q<.75 else (1-q)*4)
        v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['big'],(150,238,1.2)),(c['big']+.25,(122,190,1.62)),(c['fed']+.2,(150,216,1.45)),(c['now'],(150,262,1.22))]))
        LB(v,t,a+.08,c['big']-.05,'FOR 9 MONTHS','',None,GOLD);LB(v,t,c['big'],c['now']-.05,'BIG OPEN VESSELS','FED THE PLACENTA',p(vx(1,200),200),RED)
    elif t<c['every']:
        a=c['now'];q=t-c['away']+.42;d=peel(q,.75,420);g=[cl((q-.75*x/W-.05)/.25) for x in VX];im=wallsc(t,drop=d if d.min()<330 else None,g=g);dx,dy=shake(q,4);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,246,1.12)),(c['away'],(140,240,1.26)),(c['every'],(150,244,1.14))]),(dx,dy,0))]);LB(v,t,a+.05,c['every']-.05,'THE PLACENTA','HAS PEELED AWAY',None,RED)
    elif t<c['noti']:
        a=c['every'];T=[]
        for i in range(4):T.append(0 if t>a+.12+.16*i else None)
        im=wallsc(t,g=(1,)*4,taps=(0,)*4) if T[3]==0 else wallsc(t,g=(1,)*4)
        if T[3] is None:
            for i in range(4):
                if T[i]==0:tapp(im,i,0,.8 if t-a-.12-.16*i<.06 else 0)
        dy=3*sum(math.exp(-(t-a-.12-.16*i)*16) for i in range(4) if t>a+.12+.16*i);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,250,1.12)),(c['tap'],(150,256,1.18)),(c['noti'],(118,262,1.55))]),(0,dy,0))]);LB(v,t,a+.08,c['noti']-.05,'EVERY VESSEL IS','AN OPEN TAP',None,RED);v=redge(v,t)
    elif t<c['so']:
        a=c['noti'];im=clot(t,a+.05);v,p=view(im,*keys(t,[(a,(118,226,1.75)),(a+.45,(118,232,1.75)),(c['so'],(124,262,1.45))]));LB(v,t,a+.08,c['so']-.05,'NO TIME','FOR CLOTS',None,RED)
    elif t<c['fib']:
        a=c['so'];im=whole(t,0,1.);k=ss(t,c['clev']-.2,c['clev']+.1);s=WO['cut'][0]
        if k>0:
            e=np.hypot((_X-150)/lp(60,128,(t*1.4)%1),(_Y-214)/lp(80,150,(t*1.4)%1));r=(np.abs(e-1)<.035);m=np.zeros((H,W),bool);m[62:462]=s[...,3]>0;im[r&m]=(255,236,150)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['clev'],(150,258,1.18)),(c['fib'],(82,250,2.7))]));LB(v,t,a+.05,c['fib']-.05,'THE BODY DOES','SOMETHING CLEVER',None,GRN)
    elif t<c['sq']:
        a=c['fib'];x_=c['crs'];im=fibs(t,0);v,p=view(im,*keys(t,[(a,(92,138,2.3)),(a+.7,(120,190,1.5)),(x_,(150,260,1.14)),(c['sq'],(150,260,1.14))]))
        if t<x_:LB(v,t,a+.05,x_-.05,'MUSCLE WRAPS','EVERY VESSEL',p(vx(0,0)*0+126,138),GRN)
        else:
            q=t-x_;im=(im*.5).astype(np.uint8);hand(im,HD['cross'],150,lp(560,300,ss(q,0,.24))+2*math.sin(t*5),1.);v,p=view(im,*keys(t,[(x_,(150,250,1.12)),(c['sq'],(146,214,1.34))]));LB(v,t,x_+.05,c['sq']-.05,'LIKE CROSSED','FINGERS',None,GOLD)
    elif t<c['pinch']:
        a=c['sq'];b=c['sq2'];s=ss(t,b-.05,c['pinch']+.05);im=whole(t,ss(t,a+.1,b+.05),1-ss(t,a+.2,b)) if t<b-.05 else fibs(t,s)
        if t<b-.05:v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(150,258,1.24))]))
        else:sh=1.4*math.sin(t*60)*(s<1);v,p=view(im,150+sh,262,lp(1.12,1.2,s))
        LB(v,t,a+.05,c['pinch']-.05,'THE WOMB SQUEEZES','',None,GRN)
    elif t<c['but']:
        a=c['pinch'];ks=[ss(t,a+.08+.22*i,a+.38+.22*i) for i in range(4)];im=wallsc(t,ks,g=[1-k for k in ks],taps=ks);v,p=view(im,*keys(t,[(a,(110,232,1.42)),(c['shut'],(180,232,1.42)),(c['but'],(150,240,1.14))]));LB(v,t,a+.05,c['but']-.05,'EVERY TAP','PINCHED SHUT',None,GRN)
    elif t<c['soft']:
        a=c['but'];b=c['isnt'];im=whole(t,.0+.12*max(0,math.sin((t-a)*4))*(t<b),1.,False,150,262+2*math.sin(t*1.7),1.) if t<b else fibs(t,slack=True)
        if t<b:v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(150,258,1.2))]));LB(v,t,a+.05,b-.05,'BUT THIS WOMB','IS TIRED',None,RED)
        else:v,p=view(im,*keys(t,[(b,(150,260,1.14)),(c['soft'],(170,240,1.36))]));LB(v,t,b+.05,c['soft']-.05,"IT ISN'T",'SQUEEZING',None,RED)
    elif t<c['open2']:
        a=c['soft'];q=t-a;im=whole(t,0,0,False);w=5*math.exp(-q*2.2)*math.sin(q*20);k=math.exp(-((q-.25)/.16)**2);d=np.hypot(_X-196,_Y-190);g=8*k*np.exp(-(d/38)**2)+w*.5*np.sin(d/13);xx=np.clip(_X+g*(_X-196)/np.maximum(d,1),0,W-1).astype(int);yy=np.clip(_Y+g*(_Y-190)/np.maximum(d,1),0,H-1).astype(int);im=im[yy,xx];tp=PT['tip'];hand(im,PT,lp(300,192,ss(q,0,.22))+150-tp[0]+30*ss(q,.5,.75),lp(280,194,ss(q,0,.22))+150-tp[1]+30*ss(q,.5,.75));v,p=view(im,*keys(t,[(a,(158,240,1.18)),(c['open2'],(160,232,1.3))]));LB(v,t,a+.05,c['open2']-.05,"IT'S SOFT",'',None,RED)
    elif t<c['dont']:
        a=c['open2'];im=wallsc(t,g=(1,)*4,taps=(0,)*4,sp_=1.4);v,p=view(im,*keys(t,[(a,(186,262,1.5)),(a+.6,(150,250,1.12)),(c['dont'],(150,262,1.16))]));v=redge(v,t);LB(v,t,a+.05,c['dont']-.05,'ALL THE TAPS','ARE OPEN',None,RED)
    elif t<c['meas']:
        a=c['dont'];s=lp(.24,.31,ss(t,a,c['eyes']-.1)) if t<c['eyes'] else lp(.31,.86,ss(t,c['eyes'],c['lie']+.4));f=PR['padf'];im=PR['pad'].copy()
        k=f<(s if t>=c['eyes'] else .31);
        if t<c['eyes']:k&=_Y<SURF-10+0*_Y
        im[k]=PR['padr'][k];
        if t<c['eyes']:u=np.zeros((H,W),bool);yt=196+5*np.sin(_X/37)+4*np.cos((_X-150)/60);u=_Y>yt;im[u]=(im[u]*.34).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,186,1.34)),(c['eyes'],(150,196,1.4)),(c['eyes']+.4,(150,214,1.2)),(c['meas'],(150,218,1.28))]))
        z=card(v,t-a-.05,"SHE'LL STOP",'BY HERSELF',34) if t>a+.05 else None
        if z:cross(v,t-c['loss'],*z)
        LB(v,t,a+.08,c['eyes']-.05,"DON'T GUESS",'THE LOSS',p(150,172),RED);LB(v,t,c['eyes'],c['meas']-.05,'YOUR EYES','WILL LIE TO YOU',p(150,262),RED)
    elif t<c['onet']:
        a=c['meas'];b=c['v5'];d=c['v3'];lv=lp(120,500,ss(t,a-.1,b+.25)) if t<d else lp(500,300,ss(t,d-.05,d+.25));im=pouch(t,lv,1 if not(d-.05<t<d+.25) else 0,500 if b+.2<t<d-.05 else 300 if t>d+.2 else None)
        dx,dy=shake(t-(c['act'] if t<d else c['pul']+.55),5);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,240,1.12)),(b+.2,(156,232,1.24)),(c['act'],(156,232,1.27)),(d,(150,244,1.14)),(d+.3,(156,246,1.26)),(c['onet'],(156,248,1.32))]),(dx,dy,0))])
        LB(v,t,a+.05,b-.03,'MEASURE IT','',None,GRN);LB(v,t,b,d-.05,'500 ML:',"THAT'S YOUR CUE",None,RED);LB(v,t,d+.02,c['onet']-.05,'300 ML PLUS','A RACING PULSE',None,RED)
        if t<d:stamp(v,t-c['act'],'ACT NOW',135,66)
        elif t>c['pul']:
            chip2(v,t,c['pul'],'112','PULSE',(255,74,88),73,30);n=int(t*3.6);q=(t*3.6)%1
            pts=[(80+i,60-int(9*max(0,1-abs(((i/14+t*3.6)%1)-.5)*9))) for i in range(44)];cv2.polylines(v,[np.array(pts,np.int32)],False,(255,120,120),1) if t>c['pul']+.15 else 0
            stamp(v,t-c['pul']-.55,'ACT NOW',135,104);v=redge(v,t)
    elif t<c['rub']:
        a=c['onet'];b=c['all_'];g=c['tog'];im=PR['ward'].copy() if t<b else PR['ward'].copy();im=(im*.8).astype(np.uint8)
        if t<b:im=pouch(t,lp(300,430,ss(t,a,b)));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(152,258,1.25))]));v=dim(v,.62);z=card(v,t-a-.05,'DO ONE THING,','THEN WAIT',150) if t>a+.05 else None;cross(v,t-c['wait']-.05,*z) if z else 0;LB(v,t,a+.4,b-.05,"SHE'S STILL",'LOSING BLOOD',None,RED)
        else:
            v,p=view(im,*keys(t,[(b,(120,240,1.14)),(c['rub'],(160,250,1.22))]))
            for i in range(6):
                u=ss(t,b-.05+.03*i,b+.14+.03*i);x=18+(i%3)*81;y=int(lp(500,64+(i//3)*108,u));
                if y<VH-100:tile(v,x,y,72,96,i,t>g,False,True)
            v=flash(v,t-g) if t>g else v;LB(v,t,b+.1,c['rub']-.05,'ALL SIX,','ALL TOGETHER',None,GRN)
    elif t<c['feel']:
        K=['rub','oxy','txa','flu','tears','help_','feel'];i=max(j for j in range(6) if t>=c[K[j]]);a,b=c[K[i]],c[K[i+1]];q=t-a
        if i==0:im=belly(t,.1+.1*math.sin(t*9));v,p=view(im,*keys(t,[(a,(160,262,1.12)),(b,(160,254,1.22))]));L=('RUB THE WOMB','')
        elif i==1:im=fibs(t,.62*ss(t,a+.45,b),gold=ss(t,a-.1,a+.8));v,p=view(im,*keys(t,[(a,(100,170,1.7)),(b,(150,246,1.16))]));L=('OXYTOCIN','INTO THE VEIN')
        elif i==2:im=clot(t,a,True);v,p=view(im,*keys(t,[(a,(118,232,1.5)),(a+.7,(116,226,1.9)),(b,(122,230,1.7))]));L=('TRANEXAMIC ACID','WITHIN 3 HOURS')
        elif i==3:im=bagsc(t);v,p=view(im,*keys(t,[(a,(150,226,1.14)),(b,(150,262,1.3))]));L=('GIVE FLUIDS','')
        elif i==4:im=tearsc(t,q);v,p=view(im,*keys(t,[(a,(150,220,1.12)),(b,(156,268,1.42))]));L=('CHECK FOR TEARS','')
        else:im=callsc(t,q);v,p=view(im,*keys(t,[(a,(156,246,1.12)),(b,(150,240,1.24))]));L=('CALL FOR HELP','')
        strip(v,t,i,c['rub']);LB(v,t,a+.05,b-.05,*L,None,GRN)
    elif t<c['taps']:
        a=c['feel'];h=c['hard'];b=c['ball']
        if t<b:q=ss(t,h-.12,h+.12);dx,dy=shake(t-h,4);im=belly(t,q,1-ss(t,a+.2,a+.4),glow=math.exp(-max(0,t-h)*3)*(t>h));v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(160,262,1.14)),(h,(156,256,1.3)),(b,(156,256,1.36))]),(dx,dy,0))]);LB(v,t,a+.05,h-.05,'FEEL IT NOW','',None,GOLD);LB(v,t,h,b-.05,'HARD','',None,GRN)
        else:
            im=WA['cav'].copy();motes(im,t);im=whole(t,1,0,False,92,226,.74,im=im,br=0);y=226-26*abs(math.cos((t-b)*7))*math.exp(-(t-b)*3.5)+0;s=WO['ball'];k=(np.hypot((_X-226)/50,(_Y-300)/9)<1)&(BM<.6);im[k]=(8,10,30);sp(im,rsz(s,.82),226,y+12);v,p=view(im,*keys(t,[(b,(156,240,1.24)),(c['taps'],(152,236,1.12))]));LB(v,t,b+.03,c['taps']-.05,'LIKE A','CRICKET BALL',None,GRN)
    elif t<c['most']:
        a=c['taps'];im=wallsc(t,(1,)*4,taps=(1,)*4);
        for i in range(4):
            q=((t-a)*.8+i*.27)%1.4
            if t-a<.5:y=S1[VX[i]]+72+420*max(0,t-a-.05*i)**2;sp(im,CU[int(t*8)%12],vx(i,206),y)
        v,p=view(im,*keys(t,[(a,(130,236,1.36)),(c['most'],(150,240,1.12))]));LB(v,t,a+.05,c['most']-.05,'THE TAPS','ARE SHUT',None,GRN)
    elif t<c['mus']:
        a=c['most'];im=whole(t,1.,0.,True,150,262,1.);v,p=view(im,*keys(t,[(a,(150,190,1.8)),(a+.8,(150,256,1.14)),(c['mus'],(150,254,1.24))]));LB(v,t,a+.05,c['mus']-.05,'WHY MOST MOTHERS',"DON'T BLEED OUT",None,GRN)
    else:
        a=c['mus'];im=final(t);dx,dy=shake(t-c['fist']-.36,4);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,262,1.12)),(DUR,(150,258,1.18))]),(dx,dy,0))]);LB(v,t,a+.05,c['fist']-.04,'A MUSCLE','',None,GRN);LB(v,t,c['fist'],LOOP-.04,'MAKING A FIST','',None,GRN)
    return cuts(v,t,C,['why','look','nine','every','noti','so','fib','crs','sq','sq2','pinch','but','isnt','soft','open2','dont','meas','onet','all_','rub','oxy','txa','flu','tears','help_','feel','ball','taps','most','mus'])
if __name__=='__main__':main('pph',frame,DUR,sys.argv)
