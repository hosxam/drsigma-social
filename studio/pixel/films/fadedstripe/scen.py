"""drawing for the faded stripe"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/fadedstripe']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/fadedstripe/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
HN,LP,SL,CT,GL,CE_,FC=pk('hand'),pk('lap'),pk('slice'),pk('cut'),pk('glass'),pk('cell'),pk('face')['RA']
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;TE=(20,150,138);AM=(236,170,40);u8=lambda a:np.clip(a,0,255).astype(np.uint8);LG=np.array([.3,.59,.11])
RR=np.random.default_rng(7).random((600,5))
def paste(im,a,m,x=0,y=0,al=1.):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def shade_(im,m,x,y,lim,k=np.array([.50,.48,.62])):
    z=np.zeros((H,W),np.uint8);paste(z,m.astype(np.uint8),m,x,y);z=(z>0)&lim&(DZ<.72);im[z]=u8(im[z]*k)
def glow(im,x,y,r,k,col=(255,206,96)):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    d=np.hypot(X[:y1-y0,:x1-x0]+x0-x,Y[:y1-y0,:x1-x0]+y0-y)/r;q=np.tile(B8+.5,(h//8+1,w//8+1))[y0:y1,x0:x1]<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*.45+np.array(col)*.6)
def dust(im,t,n=24,col=(255,226,170)):
    for a,b,c_,d,e in RR[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
def steam(im,x,y,t,k=1.):
    for i in range(16):
        q=(t*.42+i/16)%1;yy=y-q*62;xx=x+(7*q+2)*math.sin(q*7+t*1.7+i*.9)+(i%3-1)*4
        glow(im,xx,yy,5+7*q,k*.42*(1-q),(236,232,240))
# ------------------------------------------------- his lap
REST=(206,244);HO_=HN['hold'];GF=(57,262);GRAB=(GF[0]+HO_['wr'][0]-HO_['foot'][0],GF[1]+HO_['wr'][1]-HO_['foot'][1]);UP=(258,168)
def recol(pal,swap):
    im=LP['im'].copy();k=(LP['lap']|LP['front'])
    if swap:im=im[...,[2,1,0]] if swap==1 else im[...,[1,2,0]]
    if swap==2:im=u8(im*.45+(im@LG)[...,None]*np.array([.50,.56,.62]))
    c=pal[np.clip(LP['pal_ix'],0,len(pal)-1)]*LP['light']*1.0;im=im.copy();im[k]=u8(c)[k];im[k&LP['e']]=(16,8,30);return im
GRNP=hx('04181a 082c2c 0e4440 165e54 227a6a 389684 5cb0a0 88c8b8 b4dfd2 dcf2ea f4fffa');PURP=hx('14061e 280e3a 3e1a58 562878 703a98 8a50b4 a26aca ba88dc d0a8ea ecd6f8 f8ecfc')
BGL=dict(man=LP['im'],her=recol(GRNP,1),oth=recol(PURP,2))
def handat(im,d,wx,wy,bg,shadow=True,glass=True):
    x,y=wx-d['wr'][0],wy-d['wr'][1];lim=LP['lap']
    if shadow:shade_(im,d['m']|d['sm'],x+9,y+12,lim)
    paste(im,d['im'],d['m'],x,y)
    if 'g' in d and glass:g=HN['glass'];paste(im,g[0],g[1],x+d['foot'][0]-60,y+d['foot'][1]-110);paste(im,d['im'],d['front'],x,y)
    paste(im,d['s'],d['sm'],x,y);f=LP['front'];im[f]=bg[f]
def pillf(t,k=1.):
    p=t*5.;d=HN['pill'][int(p*6)%6];return d,k*2.6*math.sin(2*math.pi*p),k*1.7*math.cos(2*math.pi*p)
def lap(t,q=0.,trem=1.,bg='man'):
    """q 0 hand in the lap, 1 at the glass, 2 glass lifted"""
    B_=BGL[bg];im=B_.copy();dust(im,t,20)
    if q<1.:
        g=HN['glass'];
        if bg=='man':shade_(im,g[1],GF[0]-60+10,GF[1]-110+3,~LP['lap']);paste(im,g[0],g[1],GF[0]-60,GF[1]-110);steam(im,GF[0],GF[1]-84,t,.8)
    if q<=.02:
        d,dx,dy=pillf(t,trem)
        if trem<=0:d=HN['pill'][0]
        handat(im,d,REST[0]+dx,REST[1]+dy,B_)
    elif q<1.:
        k=ss(q,0,1);x=lp(REST[0],GRAB[0],k);y=lp(REST[1],GRAB[1],k)-44*math.sin(math.pi*k)**1.0;i=[0,0,1,2,2,3][min(5,int(q*6))];d=HN['pill'][0] if q<.10 else HN['reach'][i];d_=(1-q)**3*2*math.sin(t*31)*trem;handat(im,d,x+d_,y,B_)
    else:
        k=ss(q,1,2);x,y=lp(GRAB[0],UP[0],k),lp(GRAB[1],UP[1],k)-10*math.sin(math.pi*k);y+=1.2*math.sin(t*1.9)*k;handat(im,HO_,x,y,B_);steam(im,x-HO_['wr'][0]+HO_['foot'][0],y-HO_['wr'][1]+HO_['foot'][1]-84,t,.8)
    return im
def hercup(t,k=1.):
    """a different hand: green sleeve, shakes while it holds the cup"""
    B_=BGL['her'];im=B_.copy();dust(im,t,20,(180,230,255));d=HN['herh'];p=t*6.2;x,y=252+k*3.4*math.sin(2*math.pi*p),176+k*2.6*math.sin(2*math.pi*p*1.0+1.3);handat(im,d,x,y,B_);fx,fy=x-d['wr'][0]+d['foot'][0],y-d['wr'][1]+d['foot'][1]-82
    for i in range(7):                       # tea jumps over the rim
        q=(t*1.7+i/7)%1;s=(-1)**i;xx=fx+s*(20+22*q*RR[i][0]+6);yy=fy-26*math.sin(math.pi*min(1,q*1.6))*(.6+.6*RR[i][1])+100*max(0,q-.45)**1.6;r=2 if q<.8 else 1;cv2.circle(im,(int(xx),int(yy)),r+1,(60,16,6),-1);cv2.circle(im,(int(xx),int(yy)),r,(244,138,44),-1)
    return im
def still(t):
    B_=BGL['oth'];im=B_.copy();dust(im,t,26,(230,220,255));handat(im,HN['rest'][0],REST[0]-2,REST[1]-2+.8*math.sin(t*1.6),B_);return im
# ------------------------------------------------- the woman
def _room(src):
    a=cv2.resize(src[0:270,0:290],(W,H),interpolation=cv2.INTER_LINEAR);a=cv2.GaussianBlur(a.astype(np.float32),(0,0),7);s=14.;return u8(np.floor(a/s+DZ[...,None])*s)
RMH=_room(BGL['her']);RMM=u8(_room(BGL['man'])*.78)
def face(t,worry=.5,gaze=(0,0),eye=1.):
    if (t*.37+.2)%1<.05:eye=.06
    im=RMH.copy();dust(im,t,20,(200,230,255));a=paint(FC['im'],FC['P'].astype(float),FC['face'],eye,worry,gaze,1.,0.,0.);m=FC['m'];b=int(round(1.2*math.sin(t*2)));o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros((H,W,3),np.uint8)+np.array([26,12,34],np.uint8),o,0,b);paste(im,a,m,0,b);return im
# ------------------------------------------------- down through the brain
NAV=bgd('060a1c 0a122c 101c40 182a58 22396e',3,(150,250,150));_h=CT['head'];_e=_h['m']&(cv2.erode(_h['m'].astype(np.uint8),np.ones((3,3)))==0)
_v=CT['view'];MBP=(np.array([0,.817,.0])-_v['c'])@_v['R'].T;MBP=(MBP[0]*_v['s']+150,260-MBP[1]*_v['s'])
def descend(t,q):
    im=NAV.copy();dust(im,t,26,(130,170,255));f=_h['m']&(DZ<.16+.75*np.clip(1-_h['n'],0,1)**1.6);im[f]=u8(im[f]*.4+np.array([70,130,220])*.55);im[_e]=(130,200,255)
    L=CT['cut'];x=cl(q)*(len(L)-1);i=int(x);u=x-i;d=L[min(i+(u>.0 and i<len(L)-1),len(L)-1)] if q>0 else L[0];paste(im,d['im'],d['m'],0,80)
    if 0<q<1:
        p=L[i];up=int(u*46);z=p['m'].copy();z&=~d['m']|(p['cap']>0);
        paste(im,u8(p['im']*.7+np.array([40,70,110])*.5),z,0,80-up-6,.55*(1-u))
        c=(d['cap']>0).astype(np.uint8);e=(cv2.dilate(c,np.ones((3,3)))>0)&(c==0);paste(im,np.zeros((360,300,3),np.uint8)+np.array([255,226,120],np.uint8),e,0,80)
    return im
def stripe(t,l,r,pulse=0.):
    im=SL['im'].copy()
    for s,q in SL['sn'].items():
        a=r if q['cen'][0]>150 else l;k=q['k'];im[k]=q['bare'][k];g=k&(q['th']<a);im[g]=q['dark'][g];im[q['e']]=u8(im[q['e']]*.62)
        if pulse>0:
            n=int(3+3*pulse+1.5*math.sin(t*7));o=(cv2.dilate(k.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)))>0);o2=cv2.dilate(k.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n-1,2*n-1)))>0;im[o&~o2]=(255,214,90)
    m=SL['mid'];d=np.hypot(X-(150+200*math.sin(t*.9)),Y-120)/170;g=m&(DZ<.20*np.clip(1-d,0,1));im[g]=u8(im[g]*1.12+16)
    for i in range(16):                      # spinal fluid drifting round it
        a,b,c_,d_,e=RR[60+i];x,y=int((a*W+t*7*(c_-.5))%W),int((b*H+t*6)%H)
        if not m[y,x] and SL['im'][y,x].sum()<90:im[y,x]=(120,170,230)
    return im
SNC={('r' if q['cen'][0]>150 else 'l'):q['cen'] for q in SL['sn'].values()}
# ------------------------------------------------- the cells
PLB=bgd('12061a 200c2c 321440 482056 5e2e6a',6,(130,200,150))
def _fib():
    im=PLB.copy();r=np.random.default_rng(5)
    for i in range(30):p=bez([(r.uniform(-40,340),-10),(r.uniform(0,300),160),(r.uniform(0,300),340),(r.uniform(-40,340),530)],40);cv2.polylines(im,[p.astype(np.int32)],False,tuple(int(v) for v in np.array([84,42,98])+r.integers(-14,14)),1+(i%3==0))
    return im
FIB=_fib();CP=[(11,-104,-20,0),(23,96,-66,1),(3,72,168,2),(11,-70,262,3)]
def sparkb(im,x,y,r=3):cv2.circle(im,(int(x),int(y)),r+1,(110,50,6),-1);cv2.circle(im,(int(x),int(y)),r,(255,196,60),-1);im[int(np.clip(y-1,0,H-1)),int(np.clip(x-1,0,W-1))]=(255,250,220)
def cells(t,q=0.,flow=1.):
    """q 0 alive .. 1 dying, one after another"""
    im=FIB.copy();dust(im,t,30,(220,150,240))
    for n,(sd,x,y,o) in enumerate(CP):
        k=cl(q*1.9-o*.30);L=CE_[sd];d=L[int(round(k*(len(L)-1)))];al=1-.62*ss(k,.60,1.);x_,y_=x+1.6*math.sin(t*1.3+o),y+1.6*math.cos(t*1.1+o);im_=d['im']
        if k>0:g=(im_@LG)[...,None];im_=u8(im_*(1-.8*k)+g*np.array([.74,.70,.86])*.8*k)
        paste(im,im_,d['m'],x_,y_,al)
        for i in range(int(9*(1-k)*flow+.5)):           # dopamine leaves along the fibre
            u=(t*.75+i/9+o*.2)%1;xx=x_+150+62*np.interp(u,[0,.25,.6,1],[.15,.3,.15,.35]);yy=y_+190+62*(.8+3.2*u);sparkb(im,xx+4*math.sin(u*20+i),yy,3 if i%2 else 2)
    return im
# ------------------------------------------------- inside his head
def _gb():
    im=NAV.copy();a=GL['ctx'];g=(a['im']@LG/255)[...,None];o=u8(g*np.array([80,120,205])+np.array([8,14,46]));z=np.zeros((H,W),bool);k=a['m'];paste(im,o,k&(np.tile(B8+.5,(50,38))[:400,:W]<.62),0,60)
    for n in('stem','tha','str','gp','nig'):paste(im,GL[n]['im'],GL[n]['m'],0,60)
    return im
GB=_gb();_s=lambda L:np.array([[np.interp(s,range(len(L)),[p[i] for p in L]) for i in(0,1)] for s in np.linspace(0,len(L)-1,60)])+[0,60]
def sm_(p):return np.stack([np.convolve(np.pad(p[:,i],8,'edge'),np.ones(17)/17,'valid') for i in(0,1)],1)
PW={s:[sm_(_s(GL['P'][s][k])) for k in('w1','w2')] for s in 'LR'}
def _loop(s):
    q=GL['P'][s];sg=-1 if s=='L' else 1;m,p,g,h=[np.array(q[k])+[0,60] for k in('mot','put','gp','tha')];return np.concatenate([bez([m,m+[sg*24,50],p+[sg*26,-46],p],30),bez([p,p+[0,12],g+[4*sg,14],g],12),bez([g,g+[-8*sg,-4],h+[-6*sg,22],h],14),bez([h,h+[-6*sg,-44],m+[-sg*26,40],m],30)])
LO={s:_loop(s) for s in 'LR'}
# his right hand is run by the left half of the brain: x>150 in this front view
SD='R'
def inside(t,dop=1.,loop=0.,beat=0.,reach=0.):
    """dop = sparks up the pathway; loop = the circuit drawn; beat = 5 a second; reach 0..1 = a real movement runs through"""
    im=GB.copy();dust(im,t,26,(130,170,255))
    for s in 'LR':
        dp=dop*(1. if s!=SD else .55) if dop<1 else 1.
        for p in PW[s]:
            cv2.polylines(im,[p.astype(np.int32)],False,(70,36,10),3);cv2.polylines(im,[p.astype(np.int32)],False,(180,120,40) if dp>.5 else (104,84,84),1);n=int(round(9*dp))
            for i in range(n):u=(t*.8+i/max(1,n))%1;x,y=p[int(u*59)];sparkb(im,x,y,2)
    if loop>0:
        q=LO[SD];n=int(len(q)*cl(loop));pt=[q[:n].astype(np.int32)];on=max(0,math.cos(2*math.pi*5*t))**2*beat*(1-reach)
        c=tuple(int(v) for v in lp(np.array([70,120,170]),np.array([255,92,70]),min(1,.35*beat*(1-reach)+on)))
        cv2.polylines(im,pt,False,(10,12,30),5 if beat<.1 else 7);cv2.polylines(im,pt,False,c,2 if beat<.1 else 3)
        if beat>.05:
            for k in range(4):i=[0,29,41,55][k];x,y=q[i];glow(im,x,y,12+16*on,.35*beat*(1-reach)+.6*on,(255,110,70));cv2.circle(im,(int(x),int(y)),int(4+3*on),(40,10,20),-1);cv2.circle(im,(int(x),int(y)),int(3+3*on),(255,220,190) if on>.4 else (230,80,64),-1)
        else:
            for k in range(4):i=[0,29,41,55][k];x,y=q[min(i,n-1)];cv2.circle(im,(int(x),int(y)),4,(10,12,30),-1);cv2.circle(im,(int(x),int(y)),3,(110,170,210),-1)
        if reach>0:
            cv2.polylines(im,[q.astype(np.int32)],False,(255,210,90),2);m=q[0]
            pth=bez([tuple(m),(m[0]-30,m[1]+80),(190,300),(150,470)],50)
            for i in range(9):u=(t*1.7+i/9)%1;x,y=pth[int(u*49)];sparkb(im,x,y,4)
            glow(im,m[0],m[1],40,.8*reach,(255,220,110))
    return im
def trace(v,t,y,h,amp,k=1.):
    """the rhythm as a line, newest at the right"""
    v[y:y+h]=(8,10,26);v[y:y+2]=v[y+h-2:y+h]=(214,176,96);n=VW;tt=t-(n-np.arange(n))/n*1.6;a=np.array([amp(z) for z in tt]);p=np.stack([np.arange(n),y+h/2-(h/2-7)*a*np.cos(2*np.pi*5*tt)],1);v[y+6:y+h-6:6,::3]=(24,32,60);cv2.polylines(v,[p.astype(np.int32)],False,(110,30,30),5);cv2.polylines(v,[p.astype(np.int32)],False,(255,110,84),2);cv2.circle(v,(n-5,int(p[-5][1])),3,(255,240,220),-1)
def gauge(v,t,t0,L,y=24):
    u=ss(t,t0,t0+.18);x,w,h=12,246,34;y=int(lp(-50,y,u))
    if y<2:return
    c=(240,180,50) if L>.5 else (255,96,80);v[y+3:y+h+3,x+3:x+w+3]=(5,5,12);v[y-2:y+h+2,x-2:x+w+2]=(214,176,96);v[y:y+h,x:x+w]=(12,14,34);txt(v,(x+8,y+h//2+1),'DOPAMINE',VT(32),(250,236,206),'lm');n=12
    for i in range(n):
        a=x+128+i*9;f=L*n-i;col=c if f>=1 or (f>0 and int(t*8)%2) else (38,40,66);v[y+8:y+h-8,a:a+7]=col
        if f>=1:v[y+8:y+10,a:a+7]=(255,236,180)
# ------------------------------------------------- tapping
def taps_(t0,t1,per,amp):
    o=[];t=t0;i=0
    while t<t1:p=per(i);o.append((t,p,amp(i)));t+=p;i+=1
    return o
def ap(L,t):
    for a,p,m in L:
        if a<=t<a+p:u=(t-a)/p;return m*math.sin(math.pi*u)**1.2
    return 0.
def tapv(t,L,who='tap',rise=1.,bg=None):
    im=(RMM if who=='tap' else RMH).copy();dust(im,t,24);S_=HN[who];d=S_[int(round(cl(ap(L,t))*(len(S_)-1)))];y=lp(330,58,rise);y+=1.4*math.sin(t*2.2);x=-6;sh=d['m']|d['sm'];z=np.zeros((H,W),np.uint8);paste(z,sh.astype(np.uint8),sh,x+16,y+14);k=(z>0)&(DZ<.6);im[k]=u8(im[k]*.55)
    paste(im,d['im'],d['m'],x,y);paste(im,d['s'],d['sm'],x,y);return im,d,(x,y)
def arcs(v,t,L,y=30,h=74,x=12,w=246,win=3.4,col=(255,206,80),t0=None,name=None):
    """each tap leaves an arch: height = how wide, length = how long it took"""
    v[y+3:y+h+3,x+3:x+w+3]=(5,5,12);v[y-2:y+h+2,x-2:x+w+2]=(214,176,96);v[y:y+h,x:x+w]=(12,14,34);v[y+h-9:y+h-8,x+4:x+w-4]=(90,96,130);t0=L[0][0] if t0 is None else t0;s0=max(t0,t-win);px=lambda q:int(x+6+(q-s0)/win*(w-14))
    for a,p,m in L:
        if a>t or a+p<s0:continue
        u=np.linspace(0,1,22);u=u[(a+u*p<=t)&(a+u*p>=s0)]
        if len(u)>1:q=[np.stack([[px(a+z*p) for z in u],y+h-9-(h-20)*m*np.sin(np.pi*u)],1).astype(np.int32)];cv2.polylines(v,q,False,tuple(c//3 for c in col),5);cv2.polylines(v,q,False,col,2)
# ------------------------------------------------- handwriting
def _paper():
    im=ramp(np.clip(.66+.05*noise(H,W,30,2)+.03*noise(H,W,3,3)-.10*(X/W-.4),0,.99),hx('8a7458 b09a7a d2bf9c e8d9ba f4ead2 fbf5e6'),.8)
    for y in range(100,H,62):im[y:y+1]=(150,170,200)
    im[:,34:35]=(214,110,110);return im
PAPR=_paper()
def _script():
    """a line of looped writing that shrinks as it goes"""
    P=[]
    for r in range(3):
        x=46.;y0=224+62*r;i=0
        while x<252:
            k=(x-46)/206;a=lp(38,6,k**.6)*(1-.16*r);w=a*.50;tall=(1.,.52,.55,.9,.5,.5)[(i*5+r)%6];u=np.linspace(0,1,14);xx=x+w*u+a*.20*np.sin(2*np.pi*u)*-1;yy=y0-3-a*tall*(.5-.5*np.cos(2*np.pi*u));P+=list(zip(xx,yy));x+=w;i+=1
        P.append((None,None))
    return P
SCR=_script()
def writing(t,q):
    im=PAPR.copy();n=int(cl(q)*(len(SCR)-1));seg=[];last=(46,221)
    for p in SCR[:n+1]:
        if p[0] is None:
            if len(seg)>1:cv2.polylines(im,[np.round(seg).astype(np.int32)],False,(28,34,88),2)
            seg=[]
        else:seg.append(p);last=p
    if len(seg)>1:cv2.polylines(im,[np.round(seg).astype(np.int32)],False,(28,34,88),2)
    d=HN['pill'][3];j1,j2=np.array(d['jp'][1][3]),np.array(d['jp'][2][3]);pc=(j1+j2)/2;tip=pc+np.array([-9,30]);k0=np.array(d['jp'][2][0]);u=(k0-pc)/np.linalg.norm(k0-pc);u=np.array([.52,-.86]);end=pc+u*150;x,y=last[0]-tip[0],last[1]-tip[1];O=np.array([x,y]);sh=d['m']|d['sm'];z=np.zeros((H,W),np.uint8);paste(z,sh.astype(np.uint8),sh,x+14,y+10);k=(z>0)&(DZ<.6);im[k]=u8(im[k]*np.array([.62,.60,.70]))
    I=lambda a:tuple(int(round(v)) for v in a+O)
    for th,c in((9,(16,20,50)),(6,(40,70,150)),(2,(150,184,236))):cv2.line(im,I(pc+np.array([-2,4])),I(end),c,th)
    paste(im,d['im'],d['m'],x,y)
    for th,c in((8,(16,20,50)),(5,(40,70,150))):cv2.line(im,I(tip+(pc-tip)*.35),I(pc+(pc-tip)*.05),c,th)
    cv2.line(im,I(tip),I(tip+(pc-tip)*.35),(60,60,70),4);cv2.line(im,I(tip),I(tip+(pc-tip)*.3),(214,176,96),2);paste(im,d['s'],d['sm'],x,y);return im
