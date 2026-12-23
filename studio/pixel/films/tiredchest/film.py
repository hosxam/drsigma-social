import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/tiredchest')
from kit import *
import kit;_b=kit._b
AA='/home/claude/px/vid/tiredchest/a/';ld=lambda n:pickle.load(open(AA+n+'.pkl','rb'))
C,DUR=cues('tiredchest',dict(now=('now hes',0,-.05),lap=('his mothers',0,-.05),why=('why does',0,-.06),six=('hes six',0,-.06),pipes=('the pipes',0,-.06),swol=('swollen',0,-.05),sqz=('squeezed',0,-.05),full=('full of',0,-.05),inn=('getting air',0,-.05),out=('getting it',0,-.05),help=('so he',0,-.06),neck=('the muscles',0,-.05),skin=('the skin',0,-.06),belly=('his belly',0,-.05),hill=('like running',0,-.06),top=('with no',0,-.04),then=('then the',0,-.06),pull=('the pulling',0,-.05),whis=('the whistle',0,-.06),eyes=('his eyes',0,-.06),sett=('hes settling',0,-.06),look=('look again',0,-.04),now2=('theres no',0,-.06),hard=('theres hardly',0,-.05),co2=('the carbon',0,-.06),blow=('he cant',0,-.05),sleepy=('is making',0,-.04),win=('he didnt',0,-.06),tired=('hes too',0,-.06),dont=('so dont',0,-.06),sleep=('to sleep',0,.05),oxy=('oxygen',0,-.10),salb=('salbutamol',0,-.10),again=('again',1,-.05),ster=('a steroid',0,-.08),call=('and call',0,-.06),care=('intensive',0,-.05),whil=('now while',0,-.05),home=('at home',0,-.06),amb=('call an',0,-.05),better=('a child',0,-.06),sits=('sits up',0,-.05),talks=('and talks',0,-.05),this=('this one',0,-.06),quiet=('and quiet',0,-.06)),tail=1.0)
c=C;ORG=(240,130,40);CYA=(40,150,190);PUR=(130,90,200)
RM,LM,LW,CLO,NU,AW,MA,RC,HD,RU,MK_,PR,ST=[ld(n) for n in('rooms','lapM','lapW','close','nurse','airw','mach','ribc','head','run','mask','props','street')]
BY8=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];VB=BY8[:VH,:VW]
def paste(im,q,dx=0,dy=0,m=None):
    x,y=q['o'];x+=int(round(dx));y+=int(round(dy));m=q['m'] if m is None else m;h_,w_=m.shape;ya,yb,xa,xb=max(0,y),min(H,y+h_),max(0,x),min(W,x+w_)
    if ya>=yb or xa>=xb:return
    s=(slice(ya-y,yb-y),slice(xa-x,xb-x));D=(slice(ya,yb),slice(xa,xb));k=m[s];im[D][k]=q['im'][s][k]
def heave(t,f=.84):
    """hard, jerky breathing: quick pull in, long push out"""
    p=(t*f+.02)%1;return .5-.5*math.cos(math.pi*p/.38) if p<.38 else .5+.5*math.cos(math.pi*(p-.38)/.62)
idx=lambda k,n:int(round(cl(k)*(n-1)))
SKYD=ramp(np.clip(.25+Y_/330,0,.99),hx('4a86c8 78aede a8d0ee f0dcc0 fcc88c f8a868'),.9);SKYN=ramp(np.clip(.1+Y_/330,0,.99),hx('050a20 0a1434 14224e 203468 344c84'),.9)
_r=np.random.default_rng(5)
for _ in range(60):x,y=_r.integers(0,W),_r.integers(0,200);SKYN[y,x]=(230,236,255)
def night(v,k):
    if k<=0:return v
    n=v.astype(float)*np.array([.60,.68,.98])+np.array([0,2,10]);return (v*(1-k)+n*k).clip(0,255).astype(np.uint8)
def clock(im,r,h):
    x,y=r['clock'];R=r['rad'];x,y=float(x),float(y)
    if y<-R:return
    for i in range(12):a=i*math.pi/6;q=(int(x+R*.86*math.sin(a)),int(y-R*.86*math.cos(a)));cv2.circle(im,q,2 if i%3==0 else 1,(40,50,80),-1)
    for a,L,w,co in((h*math.pi/6,.50,4,(30,40,70)),(h*2*math.pi,.76,3,(30,40,70))):cv2.line(im,(int(x),int(y)),(int(x+R*L*math.sin(a)),int(y-R*L*math.cos(a))),co,w)
    cv2.circle(im,(int(x),int(y)),4,(214,50,56),-1)
def scene(n,q,h=None,nk=0.):
    r=RM[n];im=r['im'].copy();w=r['win'];sky=SKYD if nk<.5 else SKYN;im[w]=sky[w]
    if h is not None and n=='W':clock(im,r,h)
    paste(im,q);return im
def motes(im,t,n=22,col=(255,236,190),seed=5):
    r=np.random.default_rng(seed)
    for i in range(n):x=int((r.uniform(0,W)+t*r.uniform(-6,9))%W);y=int((r.uniform(0,H)-t*r.uniform(3,12))%H);im[y,x]=col if math.sin(t*2+i)>0 else im[y,x]
def sleepq(L,t):return L['G'][idx(.5-.5*math.cos(t*1.7),3)]
def closeb(k,q):im=CLO['bg'+k].copy();paste(im,q);return im
kv=lambda t,K,s=(0,0):[a+b for a,b in zip(keys(t,K),(s[0],s[1],0))]
# ---------------- the score : two bars
def P_(t,L):return float(np.interp(t,[a for a,_ in L],[b for _,b in L]))
EF=[(0,.2),(c['help'],.22),(c['neck'],.25),(c['neck']+.3,.52),(c['skin'],.52),(c['skin']+.3,.76),(c['belly'],.76),(c['belly']+.25,.95),(c['top']+.2,1.),(c['then'],1.),(c['pull'],.72),(c['whis'],.36),(c['eyes'],.15),(c['tired'],.12),(c['better'],.12),(c['better']+.02,.34),(c['this'],.34),(c['this']+.02,.10),(99,.10)]
AR=[(0,.4),(c['help'],.36),(c['belly'],.46),(c['then'],.44),(c['pull'],.32),(c['whis'],.20),(c['eyes'],.09),(c['oxy'],.07),(c['whil'],.10),(c['home']-.1,.26),(c['home'],.09),(c['better'],.09),(c['better']+.02,.5),(c['sits']+.3,.92),(c['this'],.92),(c['this']+.02,.07),(99,.07)]
def hud(v,t,t0=None):
    t0=c['help'] if t0 is None else t0
    if t<t0:return
    y=int(lp(-70,24,ss(t,t0,t0+.16)))
    if y<0:return
    x,w,h_=14,242,58;v[y+3:y+h_+3,x+3:x+w+3]=(8,8,16);v[y-1:y+h_+1,x-1:x+w+1]=(4,6,14);v[y:y+h_,x:x+w]=(18,24,44);br=heave(t) if P_(t,EF)>.4 else .5+.5*math.sin(t*1.7)
    for i,(n,L,p,lo) in enumerate((('EFFORT',EF,hx('8a3a08 e87a1c ffb648'),0),('AIR MOVED',AR,hx('0c4c78 2a9ad8 9ae4ff'),1))):
        a=P_(t,L);a=cl(a*(1-.10*br) if i==0 else a*(.86+.14*br));yy=y+4+i*26;txt(v,(x+8,yy+13),n,VT(32),(255,214,160) if i==0 else (190,234,255),'lm');bx,bw=x+128,w-138;v[yy+4:yy+21,bx:bx+bw]=(40,46,74);k=int(bw*a);red=a<.14 and t>c['whis']
        if k>0:q=p if not red else hx('7a0c20 e02a44 ff96a0');v[yy+4:yy+21,bx:bx+k]=q[1];v[yy+4:yy+7,bx:bx+k]=q[2];v[yy+18:yy+21,bx:bx+k]=q[0]
        v[yy+4:yy+21,bx+bw//4::bw//4]=(18,24,44)
        if red and int(t*5)%2:v[yy+3,bx-1:bx+bw+1]=v[yy+21,bx-1:bx+bw+1]=(224,40,60);v[yy+3:yy+22,bx-1]=v[yy+3:yy+22,bx+bw]=(224,40,60)
def wavebox(v,t,amp,y=290,h_=62):
    x,w=18,234;v[y+3:y+h_+3,x+3:x+w+3]=(8,8,16);v[y-2:y+h_+2,x-2:x+w+2]=(150,164,180);v[y:y+h_,x:x+w]=(10,22,34);v[y+h_//2,x:x+w]=(24,60,72)
    r=np.random.default_rng(3).random(400);n=w//4
    for i in range(n):
        T=t-(n-i)*.022;a=amp(T)*(.25+.75*heave(T))*(.35+.65*r[int(T*46)%400]);g=max(1,int((h_/2-5)*a));co=(255,190,80) if a>.05 else (226,60,74);xx=x+2+i*4;v[y+h_//2-g:y+h_//2+g+1,xx:xx+2]=co
WV=lambda t:P_(t,[(0,1.),(c['then'],1.),(c['whis'],.75),(c['eyes']-.12,.0),(99,0)])
# ---------------- airway with air
PB=bgd('0a1c26 103040 184658 22607220'[:27],7,(150,240,140));_p=ld('rooms') if 0 else None
from art import cells
_c,_,_=cells(H,W,40,36,hx('0a1a2a 0e2434 143242 1c4452 265866'),(60,110,120),8,jit=.4,lw=1.5);ABG=(_c*.80).astype(np.uint8)
AIR={r:None for r in(2.6,3.4,4.4)}
def _spr(r,pal,ol):
    n=int(r)+3;a=np.zeros((H,W,3),np.uint8);b=np.full((H,W,3),255,np.uint8);_b(a,40,40,r,pal,ol);_b(b,40,40,r,pal,ol);m=(a==b).all(-1);s=slice(40-n,41+n);return a[s,s].copy(),m[s,s].copy(),n
AIR={r:_spr(r,OX,(8,20,40)) for r in(2.6,3.4,4.4)}
def _co():
    n=8;a=np.zeros((H,W,3),np.uint8);b=np.full((H,W,3),255,np.uint8);G1,G2=hx('2a2c34 5c606c 9498a4 ccd0d8 ffffff'),hx('1c1c24 44464e 6e727c a8acb6 eceef2')
    o=[]
    for an in(0,.8,1.6,2.4):
        a[:]=0;b[:]=255
        for q in(a,b):
            for s in(-1,1):_b(q,40+s*4.6*math.cos(an),40+s*4.6*math.sin(an),3.2,G1,(10,10,16))
            _b(q,40,40,3.4,G2,(10,10,16))
        m=(a==b).all(-1);s=slice(40-9,41+9);o.append((a[s,s].copy(),m[s,s].copy(),9))
    return o
CO=_co()
def bl(im,s,x,y,ok=None):
    a,m,n=s;x,y=int(round(x)),int(round(y))
    if n<x<W-n-1 and n<y<H-n-1:
        k=m if ok is None else m&ok[y-n:y+n+1,x-n:x+n+1];im[y-n:y+n+1,x-n:x+n+1][k]=a[k]
SC=[(150,341,44),(89,388,34),(211,386,34),(118,440,32),(185,441,32)]
R_=np.random.default_rng(12).random((90,5))
def airway(t,q,mode,n=26,co=0.):
    im=ABG.copy();im[q['m']]=q['im'][q['m']];ri=q['ri'];ok=q['air']|q['mu'] if 0 else ~q['mu'];sz=(2.6,3.4,4.4)
    def X(y,u,left=0):y=int(cl(y,0,519));w=max(1.,min(ri[y],56)-7);return 150-(w if left else 0)*(.86 if left else 1)+(0 if left else (u*2-1)*w)
    for i in range(n):
        a,b,d,e,g=R_[i];s=AIR[sz[int(g*2.99)]] if mode=='free' else AIR[sz[int(g*1.99)]]
        if mode=='free':
            p=(a+t*.62*(.8+.4*b))%1;y=lp(6,330,p);bl(im,s,X(y,d)+2*math.sin(t*4+i*2),y,ok)
        elif mode=='in':
            if i%6==0:p=(a+t*.30)%1;y=lp(60,330,p);bl(im,s,X(y,.5,1 if 100<y<272 else 0),y)
            else:y=lp(20,104,b**.5)+3*math.sin(t*7+i)+4*heave(t);bl(im,s,X(y,d)+1.5*math.sin(t*9+i*3),min(y,106),ok)
        elif mode in('out','stuck'):
            j=i%5;x0,y0,r0=SC[j];an=6.283*a+(.9 if mode=='out' else .25)*t*(1 if i%2 else -1);rr=r0*math.sqrt(b)*.86;x,y=x0+rr*math.cos(an),y0+rr*math.sin(an)
            if mode=='out' and i%3==0:p=(t*.9+a)%1;y=lp(330,274,math.sin(math.pi*p));x=150+(d*2-1)*14
            if mode=='out' and i%11==0:p=(t*.33+a)%1;y=lp(300,20,p);x=X(y,.5,1 if 100<y<272 else 0)
            bl(im,s,x,y)
    if co>0:
        for i in range(int(34*co)):
            a,b,d,e,g=R_[-1-i];x0,y0,r0=SC[i%5];an=6.283*a+.3*t*(1 if i%2 else -1);rr=r0*math.sqrt(b)*.84;bl(im,CO[i%4],x0+rr*math.cos(an),y0+rr*math.sin(an)-6*heave(t))
    return im
def arrow(v,x,y,a,k=1.,col=(255,226,90),s=1.):
    """block arrow, tip at x,y pointing along a (deg)"""
    A=math.radians(a);R=np.array([[math.cos(A),-math.sin(A)],[math.sin(A),math.cos(A)]]);P=np.array([(0,0),(-13,-11),(-13,-5),(-28,-5),(-28,5),(-13,5),(-13,11)],float)*s@R.T+[x,y];P=[np.round(P).astype(np.int32)];cv2.fillPoly(v,P,(20,10,24));cv2.polylines(v,P,True,(20,10,24),5);cv2.fillPoly(v,P,col)
# ---------------- the breathing machine in him
GBG=bgd('060c20 0a1430 101e44 182c5c',4,(150,230,130));GRY=hx('1a1622 2e2838 463e50 60566a 7c7284 9a909e bab2ba')
def machine(t,b,act=(1,1,1),tired=0.,lung=0,hue=1.):
    q=MA[idx(b,6)];im=GBG.copy();motes(im,t,18,(90,140,200));k=q['gm'];im[k]=q['g'][k]
    if lung:
        k=q['lm'];im[k]=(q['lim'][k]*lung).clip(0,255).astype(np.uint8);k=q['tm'];im[k]=(q['tim'][k]*min(1,lung+.1)).clip(0,255).astype(np.uint8);return im
    cc=q['c'];k=cc>0;im[k]=q['im'][k]
    for j,a in zip((2,3,4),act):
        m=cc==j;p=q['im'][m].astype(float);l=(p@np.array([.3,.59,.11]))/255;g=GRY[np.clip(l*7,0,6).astype(int)].astype(float);dm=p*(.50+.62*a);tk=cl(tired*1.0+.45*(1-a));im[m]=(dm*(1-tk)+g*tk).clip(0,255)
    return im
def headco(t,k,lid):
    im=GBG.copy();motes(im,t,14,(90,140,200));n='o' if lid<.35 else 'h' if lid<.8 else 'c';g=HD['gm'+n];im[g]=HD['g'+n][g];im[HD['am']]=HD['aim'][HD['am']]
    m=HD['m'];d=HD['im'][m].astype(float);l=lp(1.,.36,k);im[m]=(d*l*np.array([1,lp(1,.97,k),lp(1,1.22,k)])).clip(0,255);
    ys,xs=np.nonzero(m);bx,by=xs.mean(),ys.mean()
    if k<.9:                          # glow of a brain that is awake
        gl=np.clip(1-np.hypot(X_-bx,(Y_-by)*1.1)/lp(150,70,k),0,1)*(1-k)*(.75+.25*math.sin(t*6));e=~m&(BY8<gl*.8);im[e]=np.clip(im[e]*.5+np.array([255,206,110])*.42,0,255)
    for j,A in enumerate(HD['path']):
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))]
        for i in range(9):u=(R_[i+20*j,0]+t*.55)%1;x=np.interp(u*L[-1],L,A[:,0]);y=np.interp(u*L[-1],L,A[:,1]);bl(im,CO[i%4],x+1.5*math.sin(t*5+i),y)
    for i in range(int(44*k)):
        a,b,d,e,g=R_[i+40 if i<50 else i];an=6.283*a+.2*t;rr=math.sqrt(b);bl(im,CO[i%4],bx+rr*58*math.cos(an),by-4+rr*46*math.sin(an))
    return im,(bx,by)
# ---------------- hill without a top
def hillscene(t,k):
    a=c['hill'];im=ramp(np.clip(.10+.85*Y_/H-.0+.05*np.sin(X_/40+Y_/23),0,.99),hx('5a2a78 9a3c80 d85a72 f48a5e fcb85c ffe08c'),.9).copy();sx,sy=226-60*k,96+30*k;im[np.hypot(X_-sx,Y_-sy)<26]=(255,246,196)
    for i in range(4):x=(i*97-t*14)%(W+90)-45;y=70+40*i-50*(i==3);[cv2.ellipse(im,(int(x+d),int(y+e)),(r,int(r*.5)),0,0,360,(255,206,170),-1) for d,e,r in((-20,4,20),(6,0,26),(28,5,16))]
    an=math.radians(lp(20,52,k));fx,fy=lp(118,92,k),lp(392,404,k);S=lp(.80,.50,k);tn=math.tan(an);d=Y_-(fy-(X_-fx)*tn);sc=t*210*S;u=X_*math.cos(an)-(Y_-fy)*math.sin(an)+sc;q=d>0;v=.62-.0022*d+.10*np.sin(u/9+d/13)*np.clip(d/40,0,1)+.06*np.sin(u/3.1);im[q]=ramp(np.clip(v,0,.99),hx('0a2418 123c24 1e5a30 327a3a 54a048 86c85a b8e47a'),.9)[q];e=(d>-3-3*np.abs(np.sin(u*.55)))&(d<=2);im[e]=(30,84,44);e=(d>0)&(d<2);im[e]=(196,238,130)
    for i in range(12):                        # stones and tufts go by
        U=(i*61-sc)%(12*61)-150;x=fx+U*math.cos(an);y=fy-U*math.sin(an)+14+(i*37%70);
        if 0<x<W and 0<y<H:cv2.ellipse(im,(int(x),int(y)),(int(7*S+2),int(4*S+1)),-math.degrees(an),0,360,(30,40,44),-1);cv2.ellipse(im,(int(x),int(y)-1),(int(6*S+1),int(3*S+1)),-math.degrees(an),0,360,(150,150,140),-1)
    r=RU[int(t*13)%10];h_,w_=r['m'].shape;ox,oy=r['o'];cx=ox+w_/2;foot=300;put(im,r['im'],r['m'],fx+(cx-150)*S,fy+20*S-(410-(oy+h_/2))*S,S,lp(3,10,k));return im
# ---------------- treatments
TBG=bgd('241038 38184e 542468 743a86',21,(150,230,120));TBR=bgd('0c2a2a 124242 1c6060 2c8280',22,(150,230,120));TBO=bgd('2c1408 4e240c 7a3c14 a85a22',23,(150,230,120))
def shad(im,m,dx=8,dy=9):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*.55).astype(np.uint8)
def full(q):m=np.zeros((H,W),bool);a=np.zeros((H,W,3),np.uint8);x,y=q['o'];h_,w_=q['m'].shape;m[y:y+h_,x:x+w_]=q['m'];a[y:y+h_,x:x+w_]=q['im'];return a,m
FU={k:full(PR[k]) for k in('sp0','sp1','sp2','ster','ph')}
def _fm(q,k):m=np.zeros((H,W),bool);x,y=q['o'];h_,w_=q['m'].shape;m[y:y+h_,x:x+w_]=q[k];return m
CHM=_fm(PR['sp0'],'ch');SCR=_fm(PR['ph'],'scr')
def oxygen(t):
    im=MK_['bg'].copy();q=MK_[idx(.5-.5*math.cos(t*2.6),3)];paste(im,q);T=MK_['tube'];L=np.r_[0,np.cumsum(np.hypot(*np.diff(T,axis=0).T))]
    for i in range(10):u=1-(i/10+t*.55)%1;x=np.interp(u*L[-1],L,T[:,0]);y=np.interp(u*L[-1],L,T[:,1]);bl(im,AIR[3.4],x,y)
    x0,y0=T[0]
    for i in range(12):a=(R_[i,0]+t*.9)%1;bl(im,AIR[2.6],x0+(R_[i,1]-.5)*52*a-3,y0-6-42*a)
    return im
def salbut(t,ps):
    im=TBG.copy();motes(im,t);q=max([x for x in ps if x<=t] or [-9]);k=t-q;i=2 if k<.10 else 1 if k<.18 else 0;a,m=FU['sp%d'%i];shad(im,m);im[m]=a[m]
    ys,xs=np.nonzero(CHM);x0,x1,y0,y1=xs.min()+8,xs.max()-6,ys.min()+14,ys.max()-14
    for x in ps:
        k=t-x
        if 0<=k<2.2:
            for j in range(26):
                a_,b,d,e,g=R_[j];u=cl(k*(1.7+.9*b));X=lp(x1,x0-26*(d>.5),u**.7);Y=(y0+y1)/2+(e-.5)*(y1-y0)*min(1,u*2.2)+math.sin(t*4+j)
                if CHM[int(cl(Y,0,519)),int(cl(X,0,299))] or X<x0:_dr(im,X,Y,1.6+1.6*g)
    return im
DRG={r:_spr(r,hx('0a5a3a 1ca86a 6aeea8 d8ffe8'),(4,30,24)) for r in(1.8,2.6,3.2)}
def _dr(im,x,y,r):bl(im,DRG[min(DRG,key=lambda q:abs(q-r))],x,y)
def steroid(t,a):
    im=TBO.copy();motes(im,t);A,m=FU['ster'];q=t-a;dy=int(lp(-190,0,ss(q,0,.22))+5*math.exp(-max(0,q-.22)*9)*math.sin(q*40)*(q>.22));M_=np.roll(m,dy,0);B=np.roll(A,dy,0)
    if dy<0:M_[dy:]=False
    shad(im,M_);im[M_]=B[M_];return im
def phone(t,a):
    im=TBR.copy();motes(im,t,18,(170,240,230));A,m=FU['ph'];s=(1.6*math.sin(t*46)) if (t*2.4)%1<.6 else 0;im2=im;M_=np.roll(m,int(round(s)),1);B=np.roll(A,int(round(s)),1);shad(im,M_);im[M_]=B[M_];S=np.roll(SCR,int(round(s)),1);ys,xs=np.nonzero(S);cx,cy=(xs.min()+xs.max())//2,(ys.min()+ys.max())//2
    if int(t*5)%3 or 1:I=im;w=t-a;txt(I,(cx,cy-13),'INTENSIVE',VT(32),(120,255,190),'mm');txt(I,(cx,cy+13),'CARE',VT(32),(120,255,190),'mm')
    for j in range(3):
        p=(t*1.5+j/3)%1
        for s_ in(-1,1):cv2.ellipse(im,(150,225),(int(110+46*p),int(90+46*p)),0,-24 if s_>0 else 156,24 if s_>0 else 204,(255,226,120) if p<.6 else (120,150,120),2)
    return im
def street(t,k):
    a=c['home'];im=SKYN.copy();b=ST['bg'];m=b['m'];im[m]=(b['im'][m]*np.array([.46,.52,.86])).astype(np.uint8);(x0,y0),(x1,y1)=ST['win'];x0,x1=sorted((int(x0),int(x1)));y0,y1=sorted((int(y0),int(y1)));w=np.zeros((H,W),bool);w[y0:y1,x0:x1]=True;w&=~m;im[w]=(255,206,110)
    if w.any():                     # she holds him at the window
        z=LW['G'][1];a_,m_=full(z);cv=np.zeros((H,W,3),np.uint8);oy,ox=z['o'][1],z['o'][0];S=.36;mm=put(cv,a_,m_,(x0+x1)/2+(150-ox-z['m'].shape[1]/2)*S,y1+4+(260-oy-150)*S,S);im[mm&w]=(74,34,40)
    g=np.clip(1-np.hypot(X_-(x0+x1)/2,(Y_-(y0+y1)/2)*.9)/90,0,1)*m;e=BY8<g*.6;im[e]=np.clip(im[e]*1.25+np.array([44,26,4]),0,255)
    dx=lp(330,6,ss(t,k,k+.75)) if t>k-.05 else 400;s=(t*3.2)%1;A=ST['amb']
    if dx<330:
        q=dict(A);J=A['im'].astype(float)*np.array([.80,.82,.95]);J[A['lb']]=(90,170,255) if s<.5 else (20,30,90);J[A['lr']]=(255,70,70) if s>=.5 else (90,14,24);q['im']=J.clip(0,255).astype(np.uint8);paste(im,q,dx,1.2*math.sin(t*30)*(t<k+.75));lx=A['o'][0]+dx+A['m'].shape[1]*.62;ly=A['o'][1]+4;gg=np.clip(1-np.hypot(X_-lx,Y_-ly)/170,0,1)*.62;e=BY8<gg;co=np.array([70,130,255]) if s<.5 else np.array([255,60,60]);im[e]=np.clip(im[e]*.72+co*.34,0,255)
    return im
_dx,_dy=[int(q) for q in RM['W']['toy']];_dq=RM['W']['im'][_dy-26:_dy+22,_dx-24:min(300,_dx+22)].copy();_g=_dq.astype(int);_dm=((_g[...,1]>_g[...,0]+14)&(_g[...,1]>_g[...,2]+6))|((_g[...,0]>_g[...,1]+60)&(_g[...,2]<140)&(np.arange(48)[:,None]<34))|(_g.sum(-1)<120);_dm=cv2.morphologyEx(_dm.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))
def bubble(v,t,a):
    """he is telling you about his dinosaur"""
    q=ss(t,a+.10,a+.24)
    if q<.2:return
    cx,cy=214,132+int(2*math.sin(t*9));w,h_=int(44*q),int(34*q)
    for o,co in((3,(24,14,24)),(0,(250,246,232))):
        cv2.ellipse(v,(cx,cy),(w+o,h_+o),0,0,360,co,-1);cv2.fillPoly(v,[np.array([(cx-34-o,cy+12),(cx-12+o,cy+24+o),(cx-46-o,cy+48+o*2)])],co)
    if q>.95:
        d=cv2.resize(_dq,None,fx=1.35,fy=1.35,interpolation=0);m=cv2.resize(_dm,None,fx=1.35,fy=1.35,interpolation=0)>0;y0,x0=cy-m.shape[0]//2,cx-m.shape[1]//2;v[y0:y0+m.shape[0],x0:x0+m.shape[1]][m]=d[m]
def talk(v,x,y,t):
    for j,a in enumerate((-38,-12,14)):
        A=math.radians(a);r0,r1=8,16+5*(j==1);k=(255,250,220) if int(t*7+j)%3 else (255,206,110);cv2.line(v,(int(x+r0*math.cos(A)),int(y+r0*math.sin(A))),(int(x+r1*math.cos(A)),int(y+r1*math.sin(A))),(30,16,20),5);cv2.line(v,(int(x+r0*math.cos(A)),int(y+r0*math.sin(A))),(int(x+r1*math.cos(A)),int(y+r1*math.sin(A))),k,2)
HS=1.22;LOOP=DUR-.30
def hook(t):
    b=heave(t);im=scene('M',LM['F'][idx(b,6)]);motes(im,t);j=1.4*math.sin(t*39)*b;v,p=view(im,*kv(t,[(-1,(180,262,1.36)),(0,(180,262,1.38)),(HS,(186,250,1.62))],(j,-3.5*b)));return v
def tile(v,f,x,y,w=122,h_=132):
    q=f[100:100+2*h_:2,12:12+2*w:2] if 0 else cv2.resize(f[78:78+int(h_*2),13:13+2*w],(w,h_),interpolation=0);v[y+3:y+h_+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h_+2,x-2:x+w+2]=(240,236,220);v[y:y+h_,x:x+w]=q
def frame(t):
    t=float(t);e=c
    if t<HS or t>=LOOP:
        if t>=LOOP:v=hook(t-DUR);return mosaic(v,max(0,1-(t-LOOP)/.13))
        v=hook(t);LB(v,t,.03,e['now']-.05,'AN HOUR AGO','FIGHTING FOR AIR',None,ORG)
    elif t<e['now']:
        b=heave(t);im=scene('W',LW['F'][idx(b,6)],4+HS*.02);motes(im,t);v,p=view(im,*kv(t,[(HS,(140,232,1.16)),(e['now'],(146,238,1.26))],(math.sin(t*41)*b,-2*b)));LB(v,t,.03,e['now']-.05,'AN HOUR AGO','FIGHTING FOR AIR',None,ORG)
    elif t<e['why']:
        a=e['now'];k=ss(t,a,a+.55);im=scene('W',sleepq(LW,t),4+.98*k+.02,k);motes(im,t,12);v,p=view(im,*kv(t,[(a,(140,232,1.16)),(a+.55,(140,234,1.18)),(e['why'],(172,276,1.95))]));v=night(v,k);LB(v,t,a+.05,e['lap']-.04,"NOW HE'S QUIET",'',None,CYA);LB(v,t,e['lap'],e['why']-.05,'ON HIS',"MOTHER'S LAP",None,CYA)
    elif t<e['six']:
        a=e['why'];s=a+.30;im=scene('W',sleepq(LW,t),5.,1);im=(np.roll(im,44,1)*.72).astype(np.uint8);i=0 if t<s else min(5,int((t-s)/.045)+1);i=6 if (a+1.02<t<a+1.10) and 0 else i;i=7 if a+1.0<t<a+1.09 else i;j=6*math.exp(-max(0,t-s-.2)*8)*math.sin((t-s)*44) if t>s+.2 else 0;paste(im,NU[i],-58+j,34+1.5*math.sin(t*2.5));v,p=view(im,*kv(t,[(a,(140,262,1.13)),(s,(140,262,1.14)),(s+.25,(124,240,1.40)),(e['six'],(122,238,1.5))],shake(t-s-.2,5)));v=night(v,.62);LB(v,t,a+.03,e['six']-.05,'WHY IS THE NURSE','WORRIED?')
    elif t<e['pipes']:
        a=e['six'];im=closeb('G',sleepq(CLO,t));v,p=view(im,*kv(t,[(a,(172,220,1.3)),(e['pipes'],(170,300,1.55))]));v=night(v,.8);LB(v,t,a+.03,e['pipes']-.04,"HE'S SIX",'',None,ORG)
    elif t<e['swol']:
        a=e['pipes'];z=a+.62
        if t<z:im=machine(t,.4+.3*math.sin(t*3),lung=1.);v,p=view(im,*kv(t,[(a,(150,236,1.25)),(z,(178,250,4.6))]))
        else:im=airway(t,AW['sw'][0],'free',30);v,p=view(im,*kv(t,[(z,(150,150,1.7)),(e['swol'],(150,220,1.22))]))
        LB(v,t,a+.03,e['swol']-.03,'THE PIPES','IN HIS LUNGS',None,CYA)
    elif t<e['help']:
        s,q,f,i_,o_=[e[x] for x in('swol','sqz','full','inn','out')]
        if t<q:Q=AW['sw'][idx(ss(t,s,s+.55),6)];m='free'
        elif t<f:Q=AW['sq'][idx(ss(t,q,q+.5),6)];m='free'
        elif t<i_:Q=AW['mu'][idx(ss(t,f,f+.8),6)];m='free' if t<f+.3 else 'in'
        elif t<o_:Q=AW['mu'][5];m='in'
        else:Q=AW['tr'][idx(ss(t,o_,o_+1.),4)];m='out'
        im=airway(t,Q,m,{'free':26,'in':34,'out':56}[m]);v,p=view(im,*kv(t,[(s,(150,214,1.24)),(q,(150,200,1.34)),(f,(150,196,1.42)),(i_,(150,190,1.5)),(i_+.25,(150,176,1.40)),(o_,(150,190,1.36)),(o_+.3,(150,296,1.24)),(e['help'],(150,298,1.30))],(1.5*math.sin(t*60)*(q<t<q+.5),0)))
        if q<t<q+.6:
            for y in(150,196,242):
                for s_ in(-1,1):X,Y=p(150+s_*(66-12*ss(t,q,q+.5)),y);arrow(v,X,Y,180 if s_>0 else 0,s=.8)
        if t>i_ and t<o_:X,Y=p(150,76+8*heave(t));arrow(v,X,Y,90,s=1.0,col=(140,220,255))
        if t>o_:X,Y=p(150,286-10*heave(t));arrow(v,X,Y,-90,s=1.0,col=(255,120,110))
        LB(v,t,s,q-.03,'SWOLLEN','',None,RED,366);LB(v,t,q,f-.03,'SQUEEZED','',None,RED,366);LB(v,t,f,i_-.03,'FULL OF MUCUS','',p(156,200),(170,150,20),366);LB(v,t,i_,o_-.03,'GETTING AIR IN','IS HARD',None,CYA,366);LB(v,t,o_,e['help']-.04,'GETTING IT OUT','IS HARDER',None,RED,40)
    elif t<e['hill']:
        n,s,b_=e['neck'],e['skin'],e['belly'];b=heave(t)
        if s+.18<=t<b_:
            q=RC[idx(b,7)];im=q['im'].copy();mm=~q['m'];im[mm]=GBG[mm];v,p=view(im,*kv(t,[(s+.18,(96,236,1.25)),(b_,(100,250,1.62))],(0,-2*b)))
            for x,y in((70,176),(66,232),(74,290)):X,Y=p(x+10*b,y);arrow(v,X,Y,8,s=.85)
        else:
            act=(ss(t,n,n+.2),ss(t,s,s+.15),ss(t,b_,b_+.15));act=(act[0]*(1 if t<s else .45),act[1]*(1 if t<b_ else .45),act[2]);im=machine(t,b if t>e['help']+.2 else .4,act)
            v,p=view(im,*kv(t,[(e['help'],(150,250,1.14)),(n,(150,236,1.2)),(n+.3,(150,186,1.62)),(s,(150,186,1.7)),(s+.18,(110,250,2.2)),(b_-.01,(150,330,1.2)),(b_,(150,318,1.45)),(e['hill'],(150,322,1.62))],(math.sin(t*47)*b*.8,-2*b)))
            if n+.1<t<s:
                for x in(-1,1):X,Y=p(150+x*62,150-9*b);arrow(v,X,Y,-90,s=.9)
            if t>b_:
                for x in(-1,1):X,Y=p(150+x*(52+7*b),330);arrow(v,X,Y,0 if x>0 else 180,s=.9)
        LB(v,t,e['help']+.02,n-.04,'HE CALLS FOR HELP','',None,ORG);LB(v,t,n,s-.05,'NECK MUSCLES','PULL',None,ORG);LB(v,t,s,b_-.04,'SKIN BETWEEN','RIBS SUCKS IN',None,ORG);LB(v,t,b_,e['hill']-.04,'BELLY PUMPS','',None,ORG)
    elif t<e['then']:
        a=e['hill'];k=ss(t,e['top']-.2,e['top']+.75);im=hillscene(t,k);v,p=view(im,*kv(t,[(a,(140,300,1.25)),(e['top'],(146,290,1.2)),(e['then'],(150,262,1.10))]));LB(v,t,a+.02,e['top']-.03,'LIKE RUNNING','UP A HILL',None,ORG);LB(v,t,e['top'],e['then']-.04,'WITH NO TOP','',None,ORG)
    elif t<e['eyes']:
        a=e['then'];w=e['whis'];k=P_(t,[(a,0),(a+.25,.1),(e['pull'],.5),(w,.95),(99,1.)]);b=lp(.2,heave(t,lp(.84,.55,k)),1-.85*k)
        if t<w:
            im=machine(t,b,(1-.7*k,)*3,k);v,p=view(im,*kv(t,[(a,(150,234,1.36)),(w,(150,238,1.16))],(math.sin(t*47)*b*.8*(1-k),-2*b)));x=lp(0,8,k)
            if t<e['pull']+.5:
                for s_ in(-1,1):
                    g=(255,226,90) if k<.35 else (170,160,150);X,Y=p(150+s_*62,150+10*k);arrow(v,X,Y+26*k*k,-90,s=.9*(1-.55*k),col=g);pass
        else:im=machine(t,b,lung=.85);v,p=view(im,*kv(t,[(w,(150,262,1.5)),(e['eyes'],(150,258,1.4))]));wavebox(v,t,WV,288)
        LB(v,t,a+.03,e['pull']-.04,'THEN THE MUSCLES','RUN OUT',None,PUR);LB(v,t,e['pull'],w-.04,'THE PULLING FADES','',None,PUR);LB(v,t,w,e['eyes']-.04,'THE WHISTLE FADES','',None,PUR)
    elif t<e['sett']:
        a=e['eyes'];im=closeb('T',CLO['T'][idx(ss(t,a+.05,a+.80),6)]);v,p=view(im,*kv(t,[(a,(160,226,1.35)),(e['sett'],(160,216,1.75))]));v=night(v,.75);LB(v,t,a+.03,e['sett']-.04,'HIS EYES CLOSE','',None,PUR)
    elif t<e['now2']:
        a=e['sett'];l=e['look'];im=scene('M',sleepq(LM,t),None,1);motes(im,t,12);v,p=view(im,*kv(t,[(a,(150,240,1.13)),(l,(156,250,1.24)),(l+.25,(190,252,1.72)),(e['now2'],(190,256,1.85))]));v=night(v,.8);B=card(v,t-a-.02,"HE'S",'SETTLING',330 if t<l else 330);cross(v,t-l-.02,*B)
        if t>l:edge(v,(224,40,60)) if int(t*7)%2 else None
    elif t<e['blow']:
        a=e['now2'];h=e['hard'];o=e['co2'];im=airway(t,AW['tr'][3],'stuck',18 if t<o else 8,0 if t<o-.1 else ss(t,o-.1,o+.7));v,p=view(im,*kv(t,[(a,(150,170,1.5)),(h,(150,190,1.38)),(o,(150,220,1.24)),(o+.35,(150,344,1.30)),(e['blow'],(150,352,1.5))]))
        if t<o:wavebox(v,t,lambda T:0.,300,50)
        LB(v,t,a+.03,h-.04,'NO WHISTLE','',None,RED);LB(v,t,h,o-.04,'HARDLY ANY AIR','TO MAKE ONE',None,RED);LB(v,t,o,e['blow']-.04,'CARBON DIOXIDE','',None,(110,116,130),90)
    elif t<e['win']:
        a=e['blow'];s=e['sleepy'];k=ss(t,a+.2,e['win']-.2);im,(bx,by)=headco(t,k,lp(.1,1.,ss(t,s-.3,s+.6)));v,p=view(im,*kv(t,[(a,(150,226,1.16)),(s,(140,210,1.26)),(e['win'],(130,196,1.52))]));LB(v,t,a+.02,s-.04,'HE CAN\'T','BLOW IT OUT',None,(110,116,130));LB(v,t,s,e['win']-.04,'IT MAKES HIM','SLEEPY',None,PUR)
    elif t<e['dont']:
        a=e['win'];b=e['tired']
        if t<b:im=machine(t,.12+.10*math.sin(t*2.2),(.1,.1,.1),1.);v,p=view(im,*kv(t,[(a,(150,220,1.5)),(b,(150,240,1.18))]))
        else:im=scene('W',sleepq(LW,t),5.,1);v,p=view(im,*kv(t,[(b,(172,270,2.1)),(e['dont'],(150,250,1.35))]));v=night(v,1.);g=np.hypot(np.arange(VW)[None]-p(168,290)[0],(np.arange(VH)[:,None]-p(168,290)[1])*.8);q=VB<np.clip((g-85)/110,0,.75);v[q]=(v[q]*.45).astype(np.uint8)
        LB(v,t,a+.03,b-.04,"HE DIDN'T WIN",'THE FIGHT',None,PUR);LB(v,t,b,e['dont']-.04,"HE'S TOO TIRED",'TO GO ON',None,PUR)
    elif t<e['oxy']:
        a=e['dont'];im=scene('M',sleepq(LM,t),None,1);v,p=view(im,*kv(t,[(a,(160,250,1.18)),(e['oxy'],(186,262,1.5))],shake(t-e['sleep'],6)));v=night(v,.8);B=card(v,t-a-.02,'LET HIM','SLEEP',330);cross(v,t-e['sleep'],*B)
    elif t<e['salb']:
        a=e['oxy'];v,p=view(oxygen(t),*kv(t,[(a,(150,262,1.12)),(e['salb'],(148,236,1.42))]));LB(v,t,a+.03,e['salb']-.04,'OXYGEN','',None,GRN)
    elif t<e['ster']:
        a=e['salb'];ps=(a+.18,e['again']+.10);v,p=view(salbut(t,ps),*kv(t,[(a,(160,232,1.12)),(e['ster'],(150,236,1.22))],shake(t-(ps[1] if t>=ps[1] else ps[0]),4)));LB(v,t,a+.03,e['again']-.03,'SALBUTAMOL','',None,GRN);LB(v,t,e['again'],e['ster']-.03,'SALBUTAMOL','AGAIN',None,GRN)
    elif t<e['call']:
        a=e['ster'];v,p=view(steroid(t,a),*kv(t,[(a,(150,246,1.12)),(e['call'],(150,250,1.24))]));LB(v,t,a+.03,e['call']-.04,'A STEROID','',None,GRN)
    elif t<e['whil']:
        a=e['call'];v,p=view(phone(t,a),*kv(t,[(a,(150,240,1.11)),(e['whil'],(156,226,1.22))]));LB(v,t,a+.03,e['whil']-.04,'CALL','INTENSIVE CARE',None,RED)
    elif t<e['home']:
        a=e['whil'];v=np.zeros((VH,VW,3),np.uint8);v[:]=ramp(np.clip(.3+.2*np.sin((X_+Y_)/34+t*3),0,.99),hx('0a1024 101a38 182650 22366c'),.9)[:VH,:VW];S=((oxygen(t),(148,236,1.2)),(salbut(t,(a+.1,a+.75)),(158,226,1.12)),(steroid(t,a-9),(150,246,1.16)),(phone(t,a-9),(150,226,1.12)))
        for i,(im,K_) in enumerate(S):
            k=ss(t,a-.02+i*.05,a+.16+i*.05);f,_=view(im,*K_);x=9+(i%2)*130;y=94+(i//2)*140;y=int(lp(VH+4,y,k)) if k<1 else y
            if y<VH-140:tile(v,f,x,y)
        LB(v,t,a+.05,e['home']-.05,'NOW, WHILE','YOU TREAT HIM',None,GRN,380)
    elif t<e['better']:
        a=e['home'];im=street(t,e['amb']-.25);v,p=view(im,*kv(t,[(a,(122,252,1.5)),(e['amb'],(134,262,1.22)),(e['better'],(150,268,1.14))]));LB(v,t,a+.03,e['amb']-.04,'AT HOME?','',None,GOLD);LB(v,t,e['amb'],e['better']-.05,'CALL AN','AMBULANCE',None,RED)
    elif t<e['this']:
        a=e['better'];s=e['sits'];k=e['talks'];ch=int(t*6.5)%4
        if t<k:q=LW['G'][1] if t<a+.30 else LW['T'][max(0,4-int((t-a-.30)/.13))] if t<s else LW['U'][(0,1,2,1)[ch]];im=scene('W',q,6.4,0);motes(im,t);v,p=view(im,*kv(t,[(a,(204,272,1.40)),(s,(210,276,1.52)),(k,(218,280,1.72))]))
        else:q=CLO['U'][(1,2,3,0)[ch]];im=closeb('U',q);motes(im,t);v,p=view(im,*kv(t,[(k,(160,240,1.18)),(e['this'],(156,220,1.42))]));bubble(v,t,k)
        LB(v,t,a+.03,s-.03,'A CHILD WHO IS','GETTING BETTER',None,GRN);LB(v,t,s,k-.03,'SITS UP','',None,GRN);LB(v,t,k,e['this']-.05,'AND TALKS TO YOU','',None,GRN)
    else:
        a=e['this'];z=e['quiet']
        if t<z:im=scene('M',sleepq(LM,t),None,1);v,p=view(im,*kv(t,[(a,(160,246,1.18)),(z,(178,256,1.45))]))
        else:im=closeb('G',sleepq(CLO,t));v,p=view(im,*kv(t,[(z,(172,240,1.18)),(LOOP,(172,206,1.55))]))
        v=night(v,.85);LB(v,t,a+.03,z-.04,'THIS ONE','IS ONLY QUIET',None,PUR);LB(v,t,z,LOOP-.04,"QUIET ISN'T CALM",'')
    hud(v,t) if not(e['home']<=t<e['better']) and not e['hill']<=t<e['hill'] else None
    return cuts(v,t,C,[HS,'now','why','six','pipes',e['pipes']+.62,'help',e['skin']+.18,'belly','hill','then','whis','eyes','sett','now2','blow','win','tired','dont','oxy','salb','ster','call','whil','home','better','talks','this','quiet']) if t<LOOP-.1 else mosaic(v,max(0,1-(LOOP-t)/.1))
if __name__=='__main__':main('tiredchest',frame,DUR,sys.argv)
