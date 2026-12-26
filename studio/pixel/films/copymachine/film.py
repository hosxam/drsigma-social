"""Myeloma as a jammed copier: one plasma cell prints itself, its protein harms bone, blood and kidney. Corner shop in morning sun, the honeycomb of a real vertebra, a plain office copier in the dark."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/copymachine']
from micro_ import *
import kit
from micro_ import _b
pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
C,DUR=cues('copymachine',dict(blood=('the blood',0,-.16),kid0=('about his',1,-.04),what=('what connects',0,-.14),he=('hes 72',0,-.10),every=('so everyone',0,-.05),but=('but go',0,-.06),into=('into the',0,-.08),these=('these are',0,-.10),each=('each one',0,-.06),then=('then one',0,-.10),jams=('jams',0,-.02),like=('like a',0,-.06),copies=('it copies',0,-.12),itself=('itself',0,-.05),again=('again and',0,-.05),prints=('and every',0,-.10),same=('the same',0,-.05),wake=('they wake',0,-.10),eat=('that eat',0,-.05),off=('they switch',0,-.10),build=('that build',0,-.04),holes=('so holes',0,-.06),nobody=('and nobody',0,-.06),ache=('thats the',0,-.08),slow=('they slow',0,-.06),tired=('thats why',0,-.08),prot=('and that',0,-.04),pieces=('pieces of',0,-.10),wash=('wash into',0,-.06),sett=('and set',0,-.10),tiny=('its tiny',0,-.05),calc=('the calcium',0,-.10),makes=('makes it',0,-.12),three=('three problems',0,-.10),one=('one cell',0,-.10),cancer=('its a',0,-.06),mye=('called myeloma',0,-.05),so=('so from',0,-.08),pain=('with bone',0,-.06),check=('check his',0,-.12),cal=('his calcium',0,-.05),kids=('his kidneys',1,-.05),look=('and look',0,-.05),weak=('weak or',0,-.10),scan=('scan him',0,-.12),back=('his back',1,-.10),just=('wasnt just',0,-.05),it=('it was',0,-.10),rep=('report a',0,-.08),fault=('fault',0,.30)),1.0)
c=C;AMB=(250,176,44);PU=(170,80,230)
SH=pk('shop');GH=pk('ghost');CU=pk('cut');CO=pk('cop');MR=pk('mri');TU=pk('tube');KI=pk('kid')
def L_(v,t,a,b,s1,s2='',p=None,acc=PU,y=366):LB(v,t,a,b,s1,s2,p,acc,y)
pick=lambda F,k:F[int(cl(k)*(len(F)-1)+.5)]
def sput(im,s,dx=0,dy=0,sh=True):
    x,y=s['o'][0]+int(dx),s['o'][1]+int(dy);m=s['m'];h,w=m.shape
    if sh:
        g=im[max(0,y+h-9):y+h+3,max(0,x+4):x+w-2]
    stamp(im,s['im'],m,x+w//2,y+h//2)
def shadow(im,x,y,rx,ry=5):k=((X_-x)/rx)**2+((Y_-y)/ry)**2<1;im[k]=(im[k]*.55).astype(np.uint8)
MO=np.random.default_rng(3).uniform(0,1,(26,4))
def motes(im,t,n=22,col=(255,240,200)):
    for a,b,q,d in MO[:n]:
        x=int((a*W+t*(5+9*q)+7*math.sin(t+d*6))%W);y=int((b*H-t*9*(.4+q))%H)
        if math.sin(t*2+d*20)>-.2:im[y:y+2,x:x+1+(q>.6)]=np.clip(im[y:y+2,x:x+1+(q>.6)]*.35+np.array(col)*.65,0,255)
def ache(im,x,y,t,r=22,k=1.):
    d=np.hypot(X_-x,Y_-y);p=.5+.5*math.sin(t*5);q=(np.exp(-(d/(r*(.6+.25*p)))**2)*.95*k)>RIM+.03;im[q]=np.clip(im[q]*.40+np.array((255,64,44))*.66,0,255).astype(np.uint8)
    for o in(0,.5):z=(t*.9+o)%1;e=(np.abs(d-(6+z*r*1.6))<1.2)&(RIM>z*.95)&(k>.5);im[e]=(255,214,150)
# oranges that roll out of the bag
def orange(im,x,y,r,a):
    _b(im,x,y,r,hx('6a2404 a84408 dc6610 f88c24 ffb04c ffd68c'),INK);u,w=x+math.cos(a)*r*.5,y+math.sin(a)*r*.5;im[int(w):int(w)+2,int(u):int(u)+2]=(60,110,40)
ROLL=[(150,452,-1,.0,95),(140,446,-1,.06,62),(158,458,1,.10,60),(150,450,1,.16,36)]
def shop(t,mode,q):
    im=SH['bg'].copy();bk=SH['proj']['back']
    if mode in('hook','loop'):
        T=.30;sh_=q>=T;fall=ss(q,T-.02,T+.22)
        man=pick(SH['lift'],ss(q,0,T-.04)) if q<T else SH['hurt'][int(cl((q-T)/.20)*3)] if q<T+.20 else SH['hurt'][3+int((q*2.2)%2*2)%4]
        shadow(im,238,461,46,6);shadow(im,122,479,34,5)
        bagq=SH['bags'][int(ss(q,0,T)*3+.5)] if q<T else SH['bags'][4+int(cl(fall)*2)]
        a=(lambda:sput(im,man));b=(lambda:sput(im,bagq));(b(),a())
        if sh_:
            for x,y,s,d,ds in ROLL:
                u=q-T-d-.04
                if u>0:
                    k=1-math.exp(-u*2.3);xx=x-30+s*ds*k*1.25;yy=y+22*min(1,u*3)+12*k+(-26*abs(math.sin(min(u,.5)*6.28))*math.exp(-u*5));shadow(im,xx+2,min(500,y+34+12*k+6),7,2);orange(im,xx,yy,7,s*ds*k/7*1.2)
            ache(im,bk[0],bk[1],t,24,ss(q,T,T+.12))
    elif mode=='sit':shadow(im,240,462,60,7);sput(im,SH['sit'][int((t*1.6)%2*1.5)%3]);sput(im,SH['bags'][6])
    elif mode=='ache':
        d=SH['hurt'][int(cl(q)*3)] if q<1 else SH['hurt'][3+int((t*2.2)%2*2)%4];shadow(im,240,461,46,6);sput(im,SH['stand'][0] if q<=0 else d);sput(im,SH['bags'][0]);ache(im,bk[0],bk[1],t,22,q)
    elif mode=='stand':
        i=int(round(1.5-1.5*math.cos(t*2)));shadow(im,240,461,44,6);sput(im,SH['stand'][i]);sput(im,SH['bags'][0]);p=SH['proj']['sback'];ache(im,p[0],p[1],t,22,q)
    elif mode=='down':
        shadow(im,238,461,46,6);shadow(im,122,479,34,5);sput(im,SH['bags'][0]);sput(im,SH['down'][int(cl(q)*7+.5)])
    motes(im,t);return im
# ------------------------------------------------ lab sheet
def _sheet():
    w,h=228,268;im=np.zeros((h,w,3),np.uint8);im[:]=np.where((RT(h,w)>.5)[...,None],(252,250,242),(244,240,230));im[:5]=(40,150,160);txt(im,(14,14),'BLOOD TEST',VT(48),(24,30,48));im[62:64,14:w-14]=(60,70,96);r=np.random.default_rng(4)
    for i in range(3):y=78+i*32;im[y:y+7,14:14+int(r.uniform(56,96))]=(150,158,174);im[y+11:y+15,14:14+int(r.uniform(30,60))]=(200,204,212);cv2.polylines(im,[np.array([(182,y+5),(187,y+11),(199,y-3)],np.int32)],False,(40,160,110),4)
    im[0:1]=im[-1:]=(70,60,80);im[:,0]=im[:,-1]=(70,60,80);return im
SHEET=_sheet()
def sheetd(v,t,q,kq):
    """drops flat onto the picture, small bounce"""
    k=ss(q,0,.17);s=lp(1.9,1.,k)-.0;a=lp(-16,-3.5,k)+2.2*math.sin(q*30)*math.exp(-q*9)*(q>.17);p=SHEET.copy();h,w=p.shape[:2]
    if kq>0:
        n=int(ss(kq,0,.2)*(w-20));p[180:228,10:10+n]=(255,222,218);txt(p,(18,204),'KIDNEYS'[:int(1+kq*40)],VT(48),(214,24,44),'lm')
        if kq>.22:
            y=int(6*abs(math.sin(kq*5))*math.exp(-kq*2));p[186-y:210-y,188:195]=(214,24,44);p[214-y:221-y,188:195]=(214,24,44)
        l=ss(kq,.18,.42);e=np.linspace(-2.4,-2.4+6.6*l,60);cv2.polylines(p,[np.round(np.stack([112+108*np.cos(e),204+31*np.sin(e)],1)).astype(np.int32)],False,(214,24,44),3)
    A=cv2.getRotationMatrix2D((w/2,h/2),a,s);A[0,2]+=135-w/2;A[1,2]+=190-h/2;m=cv2.warpAffine(np.ones((h,w),np.uint8),A,(VW,VH),flags=0)>0;b=cv2.warpAffine(p,A,(VW,VH),flags=0);o=int(lp(26,6,k));sh=np.roll(np.roll(m,o,0),o//2+2,1)&~m;v[sh]=(v[sh]*.45).astype(np.uint8);v[m]=b[m];return v
# ------------------------------------------------ see-through man from behind
GP=hx('06182a 0a2c44 124a64 1f7088 3c9cae 78cad0 c8f2ee')
def _gb():
    im=ramp(np.clip(.22+.08*N30+.30*np.exp(-(((X_-150)/110)**2+((Y_-250)/170)**2)),0,.99),hx('050c18 0a1626 102238 18324c 224662'),.9).astype(np.uint8);d=GH['man'];m=d['m'];im[m]=ramp(np.clip(d['v']*.62-.02,0,.99),GP,.8)[m];o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(120,220,224);b=GH['bone'];o=(cv2.dilate(b['m'].astype(np.uint8),np.ones((3,3)))>0);im[o]=(8,16,28);im[b['m']]=b['im'][b['m']];return im
GB=_gb();GH['kid']['m']=GH['kid']['k']|(GH['kid']['m']&~GH['bone']['m']);KM=GH['kid']['m'];KK=GH['kid']['k'];VC_=GH['vc'];LSP=VC_[2];KCN=GH['kc']
def ghost(t,sp=0.,kd=0.,link=0.,dots=0.):
    im=GB.copy();k=GH['kid'];o=(cv2.dilate(k['m'].astype(np.uint8),np.ones((3,3)))>0)&(~GH['bone']['m']|(cv2.dilate(KK.astype(np.uint8),np.ones((3,3)))>0));im[o]=(8,14,26);im[k['m']]=k['im'][k['m']]
    if kd<1:q=KM;im[q]=np.clip(im[q]*(.45+.55*kd),0,255).astype(np.uint8)
    if sp>0:ache(im,LSP[0],LSP[1],t,17,sp)
    if kd>0:
        p=.5+.5*math.sin(t*5);o=(cv2.dilate(KK.astype(np.uint8),np.ones((5,5)))>0)&~(cv2.dilate(KK.astype(np.uint8),np.ones((3,3)))>0);im[o]=(255,int(120+80*p),90)
    if link>0:
        for x,y in KCN:
            n=22
            for i in range(int(n*link)):
                u=i/n
                if (i+int(t*8))%3:xx=lp(LSP[0],x,u);yy=lp(LSP[1],y,u)-26*math.sin(u*math.pi);im[int(yy)-1:int(yy)+1,int(xx)-1:int(xx)+1]=(255,240,190)
    if dots>0:
        for i in range(26):
            z=(t*.75+i*.618)%1;s=VC_[(i*3)%8];e=KCN[i%2];b=1-(1-z)**1.4
            if i/26<dots:xx=lp(s[0]+3*math.sin(i),e[0]+9*math.sin(i*2.3),b);yy=lp(s[1],e[1]+14*math.cos(i*1.7),b)-(4+16*((i*.37)%1))*math.sin(b*math.pi);crystal(im,xx,yy,2)
    return im
# ------------------------------------------------ the cut spine
@lru_cache(4)
def holes(which,ppm,seed=5):
    s=CU[which];r=np.random.default_rng(seed);H_=[]
    for i in range(400):
        x,y,R=r.uniform(40,260),r.uniform(0,H),r.uniform(.0021,.0042)*ppm
        if s['body'][int(y),int(x)] and s['dep'][int(y),int(x)]>R*.75 and all(math.hypot(x-a,y-b)>R+q+2 for a,b,q in H_):H_.append((x,y,R))
    H_.sort(key=lambda h:abs(h[1]-260)+20*((h[0]*7)%3));return H_[:26]
@lru_cache(60)
def drilled(which,ppm,st):
    """round punched-out holes: dark, clean edge, in steps"""
    s=CU[which];im=s['im'].copy()
    for (x,y,R),u in zip(holes(which,ppm),st):
        if u<=0:continue
        q=R*u/4;d=np.hypot(X_-x,Y_-y)+.7*N5;m=(d<q)&s['body'];v=.10+.30*((X_-x)*.5+(Y_-y)*.8)/max(q,1)*.6+.04*N2+.10*(d>q-3);im[m]=ramp(np.clip(v,0,.99),hx('08020a 16061a 2a0c2c 44163e 602450'),.8)[m];e=(d>=q)&(d<q+1.3)&s['body'];im[e]=(255,244,214);e=(d>=q-1.4)&(d<q)&s['body'];im[e]=(4,0,6)
    return im
def spine(which,k,t):
    s=CU[which];ppm=dict(col=2500,one=4900)[which];h=holes(which,ppm) if k>0 else [];im=drilled(which,ppm,tuple(math.floor(cl(k*1.9-i/26*.9)*4+.001) for i in range(len(h)))).copy()
    for i,(x,y,R) in enumerate(h):
        u=cl(k*1.9-i/26*.9)
        if u>=1 and R>11:
            for j in range(3):
                a=j*2.1+i+t*.4;cellp(im,x+math.cos(a)*R*.36,y+math.sin(a)*R*.36,max(4,R*.30),'pur',i+j)
    return im
# ------------------------------------------------ marrow, copying
CE=[(86,176,0,'teal'),(206,132,1,'gold'),(150,262,2,'pur'),(236,262,3,'cor'),(78,322,4,'grn'),(176,384,5,'blu')]
def _slots():
    r=np.random.default_rng(11);P=[(150.,262.)]
    for i in range(5000):
        a=r.uniform(0,6.28);q=r.uniform(0,250);x,y=150+q*math.cos(a)*.78,262+q*math.sin(a)*1.12
        if 12<x<288 and 14<y<506 and all(math.hypot(x-u,(y-w)*1.08)>31 for u,w in P):P.append((x,y))
    return sorted(P,key=lambda p:math.hypot((p[0]-150)*1.2,p[1]-262))
SL=_slots();NS=len(SL)
GEN=None
def gens():
    t0=c['copies']+.10;T_=[t0,c['itself']+.02,c['again']+.02,c['again']+.40,c['again']+.72,c['prints']-.02];return T_
def ncop(t):
    n=1
    for i,a in enumerate(gens()):
        if t>=a+.06:n=min(NS,2**(i+1))
    return n
def born(i):
    g=int(math.floor(math.log2(i))) if i>0 else -1;return (gens()[min(g,5)]+.06+.10*((i*7)%5)/5) if i>0 else -9
def scanb(im,x,y,w,h,k):
    """copier light passing over"""
    yy=y-h/2+h*k;d=np.abs(Y_-yy);q=(np.abs(X_-x)<w/2)&(d<9)&(np.exp(-(d/4.5)**2)>RIM*.95+.03);im[q]=np.clip(im[q]*.35+np.array((210,255,240))*.7,0,255).astype(np.uint8)
def crowd(im,t,r=17,ys=False):
    n=ncop(t);wob=lambda i:(1.2*math.sin(t*2.6+i),1.2*math.cos(t*2.2+i*1.7))
    for i in range(min(n,NS)-1,-1,-1):
        x,y=SL[i];u=1. if i==0 else ss(t,born(i),born(i)+.24)
        if u<=0:continue
        if i>0:p=SL[(i-2**int(math.floor(math.log2(i))))];x,y=lp(p[0],x,u),lp(p[1],y,u)
        w=wob(i);cellp(im,x+w[0],y+w[1],r,'pur',2)
    return n
def marrowA(t,mode):
    im=MA.copy();j=ss(t,c['then'],c['then']+.2)
    for x,y,s,col in CE:
        w=(1.5*math.sin(t*2+s),1.5*math.cos(t*1.7+s*2));u=ss(t,c['each']+.05+.11*s,c['each']+.25+.11*s)
        if s==2:continue
        al=1.
        if mode=='copy':
            z=ss(t,gens()[2],gens()[4]);w=(w[0]+(x-150)*z*1.3,w[1]+(y-262)*z*1.1)
        cellp(im,x+w[0],y+w[1],24,'nor',s)
        if u>0:
            Y(im,x+w[0],y+w[1]-40-4*u,col,4+8*u)
            if mode!='copy':
                for q in range(3):z=(t*.55+q/3+s*.17)%1;Y(im,x+w[0]+(18+20*z)*math.cos(q*2.1+s),y+w[1]-26-34*z,col,5,q*40-40,1-z)
    if mode=='cells':
        x,y=150,262;sh=0
        if t>c['then']:sh=j;x+=round(2.6*math.sin(t*52))*(t>c['jams']);y+=round(1.4*math.cos(t*43))*(t>c['jams']);glow(im,x,y,34,(196,92,255),.8*j)
        cellp(im,x,y,24+4*j,'pur' if t>c['then']-.02 else 'nor',2);u=ss(t,c['each']+.27,c['each']+.47)
        if u>0:Y(im,x,y-44-4*j,'pur',4+8*u)
    return im
def copych(t):
    im=marrowA(t,'copy');n=ncop(t)
    big=n<=2;crowd(im,t,24 if n<=2 else 20 if n<=8 else 17)
    for i,a in enumerate(gens()):
        k=(t-a+.14)/.26
        if 0<k<1:w=[70,130,170,230,290,300][i];h=[70,90,140,200,330,500][i];scanb(im,150,262,w,h,k)
    if t>c['prints']:
        for i in range(0,NS):
            x,y=SL[i];z=(t-c['prints'])*.95-.04*(i%5)
            for q in(0,.62):
                u=z-q
                if 0<u<1.1:Y(im,x+5*math.sin(i),y-14-46*u,'pur',7,0,1.3-u)
    return im
# ------------------------------------------------ bone surface
def bones(t):
    im=MB.copy();wk=ss(t,c['wake']+.30,c['wake']+.50);k=ss(t,c['eat']-.45,c['off']+.35);s=surf(k*.95)[None]
    un=Y_>SURF[None]-7;of=un&(X_>172)&(Y_<=SURF[None]);im[of]=(214,176,186);b=(Y_>s);im[b]=BB[b];e=np.abs(Y_-s)<1.3;im[e]=INK
    for i in range(26):
        x,y=SL[i];x,y=18+(i*61)%266,28+(i*37)%150;cellp(im,x+1.2*math.sin(t*2+i),y+1.2*math.cos(t*2.3+i),16,'pur',2)
    r=np.random.default_rng(5)
    for i in range(34):                                                         # messages from the clone
        z=(t*1.1+r.uniform())%1;a=r.integers(2);x0=r.uniform(30,270);x1=lp(60,130,k)+r.uniform(-30,30) if a else r.uniform(190,290);on=t>(c['wake'] if a else c['off'])-.1
        if on:x,y=lp(x0,x1,z),lp(176,256,z);cv2.circle(im,(int(x),int(y)),2,(90,30,130),-1);im[int(y)-1:int(y)+1,int(x)-1:int(x)+1]=(240,190,255)
    xo=lp(64,132,k);oclast(im,xo,float(s[0,int(xo)])-17,wk,t)
    if wk>.5:
        for i in range(9):z=(t*1.7+i/9)%1;x=xo-40+i*10+6*z;y=s[0,int(x)]-4-26*z;im[int(y):int(y)+2,int(x):int(x)+2]=(255,240,206)
    for i in range(4):x=192+i*32;oblast(im,x,SURF[min(W-1,x)]-23,t<c['off']+.38+.20*i,t,i)
    return im
# ------------------------------------------------ red cells
def redc(t):
    im=VES.copy();dn=lp(1.,.20,ss(t,c['slow']+.25,c['tired']));redcells(im,t,dn,1.)
    g=ss(t,c['slow']-.1,c['slow']+.7)
    for i in range(44):
        x=12+(i%11)*28+(i//11%2)*13;up=i<22;row=(i//11)%2;y=(VC(x)-84-row*31) if up else (VC(x)+84+row*31);y+=(-1 if up else 1)*(1-g)*70;cellp(im,x+1.2*math.sin(t*2+i),y+1.3*math.cos(t*2+i),16,'pur',2)
    return im
# ------------------------------------------------ the protein breaks
def breaks(t):
    q=t-c['prot'];im=dim(MA,.72,(.55,.35,.75));k=ss(q,.45,.78);s=62;x0,y0=150,240
    for i in range(16):z=(t*.22+i*.37)%1;Y(im,(i*53)%300,520-560*z,'pur',8,int(t*30+i*50)%360,.8)
    glow(im,x0,y0,90,(150,70,210),.5);r=lambda a,b:np.array([x0,y0])+np.array([a,b])*s
    def bar(p,d,w,c1,c2,off=(0,0)):
        a=(np.array(p)+off).round().astype(int);b=(np.array(d)+off).round().astype(int);cv2.line(im,tuple(a.tolist()),tuple(b.tolist()),INK,w+5);cv2.line(im,tuple(a.tolist()),tuple(b.tolist()),c1,w);cv2.line(im,tuple((a-[w//4,w//6]).tolist()),tuple((b-[w//4,w//6]).tolist()),c2,max(2,w//4))
    bob=np.array([0,4*math.sin(t*3)]);H1,H2=(150,64,214),(206,140,250);L1,L2=(214,150,252),(250,226,255)
    bar(r(0,1.25),r(0,.05),19,H1,H2,bob);bar(r(0,.05),r(-.78,-.92),16,H1,H2,bob);bar(r(0,.05),r(.78,-.92),16,H1,H2,bob)
    for sg in(-1,1):
        o=bob+np.array([sg*46*k,-16*k+150*max(0,q-.85)**1.3]);bar(r(sg*.52,-.12),r(sg*1.12,-.86),13,L1,L2,o)
    if 0<k<1:
        for i in range(14):a=i*.45;im[int(y0-10+(20+50*k)*math.sin(a)),int(x0+(30+60*k)*math.cos(a))]=(255,240,255)
    return im
# ------------------------------------------------ kidney
def _kb():
    im=ramp(np.clip(.24+.09*N30+.05*N5*.4+.28*np.exp(-(((X_-120)/120)**2+((Y_-250)/180)**2)),0,.99),hx('050c18 0a1828 0f263c 183a52 245068'),.9).astype(np.uint8);s=np.roll(np.roll(KI['m'],9,0),7,1);im[s]=(im[s]*.5).astype(np.uint8);im[KI['m']]=KI['im'][KI['m']];return im
KB=_kb()
def arc(P):P=np.asarray(P,float);return P,np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
def at(A,u):P,L=A;return np.interp(u*L[-1],L,P[:,0]),np.interp(u*L[-1],L,P[:,1])
KP_=arc(KI['path'])
def kidneyv(t):
    im=KB.copy();q=ss(t,c['pieces']+.3,c['sett'])
    for i in range(40):
        z=(t*.55+i*.618)%1;x,y=at(KP_,z);a=i*2.4
        if i%4==0:
            stamp(im,RBC[(i+int(t*3))%8][...,:3],RBC[(i+int(t*3))%8][...,3]>0,x+5*math.sin(a),y+5*math.cos(a),1.)
        else:frag(im,x+7*math.sin(a)*(1-.5*z),y+6*math.cos(a)*(1-.5*z),i*50+t*90,5)
    k=KI['kid']&(np.exp(-(((X_-KP_[0][-1][0])/70)**2+((Y_-KP_[0][-1][1])/90)**2))*q*.55>RIM);im[k]=np.clip(im[k]*.72+np.array((120,50,190))*.36,0,255).astype(np.uint8);return im
def tubs(t,cal=0.):
    p=ss(t,c['sett']+.05,c['tiny']+.55);k=ss(t,c['makes']-.1,c['three']) if cal else 0
    im=tubules(t,p,0,.35*p+.65*k,1-.7*p);fragflow(im,t,p,34)
    if cal:fragflow(im,t+.4,p,20,'cry')
    return im
# ------------------------------------------------ copier
def copier(v_,t,mode,q):
    lam=(.5+.5*math.sin(q*2*math.pi*1.05-1.2)) if mode!='go' else 0
    a,b=(CO['jam0'],CO['jam']);k=(lam>RIM);im=np.where(k[...,None],b,a).astype(np.uint8);sl=CO['q']['slot'];tr=CO['q']['tray']
    lx,ly=CO['q']['lamp'][:2];glow(im,lx,ly,26,(255,170,40),.8*lam)
    j=round(1.6*math.sin(t*50))*(mode=='jam')*math.exp(-q*1.2)
    if j:im=np.roll(im,int(j),1)
    return im
def paperY(im,x,y,s,rot):
    h,w=int(40*s),int(56*s);p=np.zeros((h,w,3),np.uint8);p[:]=(246,244,250);p[:1]=p[-1:]=(60,50,80);p[:,:1]=p[:,-1:]=(60,50,80);Y(p,w//2,h//2,'pur',int(9*s));A=cv2.getRotationMatrix2D((w/2,h/2),rot,1);A[0,2]+=w*.7-w/2;A[1,2]+=h-h/2;S=(int(w*1.4),2*h);m=cv2.warpAffine(np.ones((h,w),np.uint8),A,S,flags=0)>0;b=cv2.warpAffine(p,A,S,flags=0);sm=np.roll(np.roll(m,3,0),3,1);stamp(im,b*0,sm,x,y,.5);stamp(im,b,m,x,y)
def copierp(t,q):
    im=copier(None,t,'jam',q);x,y=CO['q']['slot'][:2]
    for i in range(6):
        u=(q-.18-.15*i)/.5
        if u>0:k=min(1,u);paperY(im,x-10-14*k*(i%3-1)*2,y+16+(60+22*i)*k*k+8*k,.7+.5*k,(-1)**i*(4+18*k))
    return im
# ------------------------------------------------ gauges
def lamps(v,t,a0=None,y=26):
    y0=y if a0 is None else int(lp(-46,y,ss(t,a0,a0+.18)));x=12
    if y0<-40:return
    for s,w,on in(('BONE',68,c['holes']+.12),('BLOOD',81,c['slow']+.9),('KIDNEY',90,c['sett']+.35)):
        k=ss(t,on,on+.12);a=max(0,y0);v[max(0,y0+3):y0+41,x+3:x+w+3]=(6,4,12);v[a:y0+38,x:x+w]=(24,18,38);v[a:max(0,y0+1),x:x+w]=(90,80,120);co=np.array(lp(np.array((62,54,84)),np.array(AMB),k)).astype(int)
        v[max(0,y0+4):max(0,y0+11),x+4:x+w-4]=co
        if k>.5:v[max(0,y0+4):max(0,y0+6),x+4:x+w-4]=(255,226,140)
        if y0>-8:txt(v,(x+w//2+1,y0+25),s,VT(32),(255,226,150) if k>.5 else (150,144,172),'mm')
        x+=w+3
def counter(v,t,a0):
    y0=int(lp(-50,26,ss(t,a0,a0+.18)));x,w,h=60,150,50;n=ncop(t);k=math.log2(max(1,n))/math.log2(NS)
    if y0<-46:return
    a=max(0,y0);v[max(0,y0+3):y0+h+3,x+3:x+w+3]=(6,4,12);v[a:y0+h,x:x+w]=(24,18,38);v[a:max(0,y0+2),x:x+w]=(196,132,244)
    if y0>-8:
        txt(v,(x+w//2,y0+15),'COPIES',VT(32),(240,226,255),'mm')
        for i in range(13):on=i<13*k+.6;xx=x+8+i*10;v[y0+30:y0+44,xx:xx+7]=(178,96,240) if on else (54,44,76);on and v[y0+30:y0+33,xx:xx+7].__setitem__(slice(None),(232,190,255))
# ------------------------------------------------ form and tubes
ROWS=[('BLOOD COUNT','check',0),('CALCIUM','cal',1),('KIDNEYS','kids',2),('PROTEIN','look',3)]
_dk=ramp(np.clip(.44+.10*N30+.04*N5*.4+.05*np.sin(Y_*.5+N14*2)*.5+.18*(1-Y_/H),0,.99),hx('0a2a30 10404a 185a62 24767a 3a9490 5cb0a4'),.9).astype(np.uint8)
def form(t):
    im=_dk.copy();x0,y0,w,h=42,66,216,250;q=ss(t,c['check']-.02,c['check']+.18);y0=int(lp(-270,66,q));k=slice(max(0,y0+7),max(0,y0+h+7));im[k,x0+6:x0+w+6]=(im[k,x0+6:x0+w+6]*.5).astype(np.uint8);p=np.zeros((h,w,3),np.uint8);p[:]=np.where((RT(h,w)>.5)[...,None],(252,250,242),(244,240,230));p[:4]=(196,92,220);p[:,:1]=p[:,-1:]=(70,60,80);p[-1:]=(70,60,80)
    for s,cu,i in ROWS:
        y=16+i*44;a=ss(t,c[cu]+.10,c[cu]+.22);on=t>c[cu]+.02
        if on:p[y-6:y+30,6:w-6]=(232,218,246) if i==3 else (222,240,236)
        cv2.rectangle(p,(14,y),(36,y+22),(50,50,74),2);txt(p,(50,y+11),s,VT(32),(24,26,44) if on else (150,148,160),'lm')
        if a>0:P=np.array([(17,y+10),(24,y+18),(38,y-4)],float);n=int(1+a*20);z=np.stack([np.interp(np.linspace(0,1,20),[0,.35,1],P[:,j]) for j in(0,1)],1)[:max(2,n)].astype(np.int32);cv2.polylines(p,[z],False,(20,150,120) if i<3 else (150,50,210),4)
    z=t-c['look']-.32
    if z>0:
        for j,s in enumerate(('ELECTROPHORESIS','+ LIGHT CHAINS')):txt(p,(12,192+j*26),s[:int(max(0,z*50-j*10))],VT(32),(122,40,180))
    a=max(0,-y0);im[y0+a:y0+h,x0:x0+w]=p[a:]
    for i,s in enumerate(TU):
        u=ss(t,c[ROWS[i][1]]+.02,c[ROWS[i][1]]+.22);x=60+i*60;yy=lp(660,446,u)-7*math.sin(cl((t-c[ROWS[i][1]]-.22)/.2)*math.pi)
        if u>0:stamp(im,s['im']*0,s['m'],x+5,yy+6,.5);stamp(im,s['im'],s['m'],x,yy)
    return im
def rack(im):
    im[446:460,20:280]=(46,34,66);im[446:448,20:280]=(150,130,190);im[460:462,20:280]=INK;return im
NUMB=noise(H,W,.8,44)
# ------------------------------------------------ frames
_bg=cv2.GaussianBlur(SH['bg'],(0,0),7);BLU=ramp(np.clip((_bg@np.array([.3,.59,.11]))/255*.9+.05,0,.99),hx('0c3038 154a52 226a6e 38888a 5caaa2 8ccabc c0e4d4'),.9).astype(np.uint8)
def bust(t):
    im=BLU.copy();motes(im,t,14);b=3 if (t%2.3)<.12 else [0,1,2,1][int(t*2.2)%4];s=SH['bust'][b];sput(im,s,-26,8);return im
GAUX=np.zeros((VH,VW,3),np.uint8)
def three(t):
    """three panels, then they fold back into the one cell"""
    k=ss(t,c['one']-.02,c['one']+.28);im=dim(MA,.8,(.45,.3,.7));v,_=view(im,150,262,1.2);h=108
    A=[(spine('one',1.,t),(150,262),c['three']),(None,None,c['three']+.10),(tubs(t,1),(150,290),c['three']+.20)]
    for i,(a,p,t0) in enumerate(A):
        q=ss(t,t0,t0+.15)*(1-k)
        if q<=.02:continue
        if a is None:a=VES.copy();redcells(a,t,.2);p=(150,258)
        z=view(a,p[0],p[1],1.15)[0][VH//2-h//2:VH//2+h//2];hh=max(2,int(h*q));y=66+i*(h+10);y0=int(lp(240,y+h//2,1-k))-hh//2;v[y0-3:y0+hh+3]=(250,240,220);v[y0:y0+hh]=z[h//2-hh//2:h//2-hh//2+hh]
    if k>0:
        r=int(lp(6,62,k));s,m=pcell(r,'pur',2);d=np.hypot(np.arange(VW)[None]-135,np.arange(VH)[:,None]-214);q=np.exp(-(d/86)**2)*k*.8>RV;v[q]=np.clip(v[q]*.5+np.array((130,50,190))*.55,0,255).astype(np.uint8);stamp(v,s,m,135+1.5*math.sin(t*3),214+2*math.cos(t*2.6));Y(v,135,214-r-28*k,'pur',int(6+16*k))
        for i in range(12):a=t*.7+i*.5236;e=1+.06*math.sin(t*3+i);Y(v,135+104*e*math.cos(a),214+122*e*math.sin(a),'pur',9,int(math.degrees(a))+90,k)
    return v
def frame(t):
    t=float(t);z=shake(t-.31,5) if t<1.4 else (0,0)
    if t<c['what']:
        im=shop(t,'hook',t);cx,cy,zz=keys(t,[(0,(178,372,1.42)),(.6,(188,326,1.40)),(1.2,(188,318,1.42)),(9,(180,312,1.42))]);v,p=view(im,cx+z[0],cy+z[1],zz);b=SH['proj']['back']
        L_(v,t,.12,c['blood']-.02,'HE CAME ABOUT','HIS BACK',p(b[0],b[1]) if t>.4 else None,RED,40)
        if t>=c['blood']:v=dim(v,.55*ss(t,c['blood'],c['blood']+.15));q=t-c['blood'];v=sheetd(v,t,q,t-c['kid0']+.0);L_(v,t,c['blood']+.22,c['kid0']+.25,'THE BLOOD TEST','CAME BACK...',None,RED);L_(v,t,c['kid0']+.27,c['what']-.02,'ABOUT HIS','KIDNEYS',None,RED)
    elif t<c['he']:
        q=t-c['what'];v,p=view(ghost(t,1,1,ss(q,.12,.6)),150,lp(262,272,ss(q,0,1.2)),lp(1.9,2.15,ss(q,0,1.2)));L_(v,t,c['what']+.04,c['he']-.02,'WHAT CONNECTS','THE TWO?',None,AMB)
    elif t<c['but']+.1:
        q=t-c['he'];v,p=view(bust(t),150,lp(250,238,ss(q,0,2.4)),lp(1.12,1.24,ss(q,0,2.4)))
        L_(v,t,c['he']+.03,c['every']-.02,"HE'S 72",'',None,AMB)
        if t>c['every']+.05:b=card(v,t-c['every']-.05,"HE'S 72,","IT'S HIS AGE",346);t>c['but']-.24 and cross(v,t-c['but']+.24,*b)
    elif t<c['into']+.2:
        q=t-c['but']-.1;k=ss(q,0,.5);v,p=view(ghost(t,1,.35),lp(150,LSP[0],k),lp(262,LSP[1],k),lp(2.0,5.2,k*k))
    elif t<c['these']:
        q=(t-c['into']-.2)/(c['these']-c['into']-.2);k=ss(q,0,1);v,p=view(spine('col',0,t),150,lp(262,258,k),lp(1.12,4.4,k*k));L_(v,t,c['into']+.24,c['these']-.03,'INTO THE BONE','',None,AMB)
    elif t<c['like']:
        k=keys(t,[(c['these'],(150,250,1.7)),(c['these']+.8,(150,250,1.14)),(c['then'],(150,256,1.14)),(c['jams']+.05,(150,256,2.3)),(c['like'],(150,256,2.4))]);v,p=view(marrowA(t,'cells'),*k)
        L_(v,t,c['these']+.08,c['each']-.02,'PLASMA CELLS','',p(86,176),AMB);L_(v,t,c['each']+.03,c['then']-.02,'EACH MAKES','ITS OWN ANTIBODY',None,(40,190,180));L_(v,t,c['then']+.05,c['like']-.02,'ONE OF THEM','JAMS',None)
    elif t<c['copies']:
        q=t-c['like'];v,p=view(copierp(t,q),166,lp(262,276,ss(q,0,.9)),lp(1.12,1.18,ss(q,0,.9)));L_(v,t,c['like']+.04,c['copies']-.02,'LIKE A','COPY MACHINE',None,AMB)
    elif t<c['wake']:
        zz=keys(t,[(c['copies'],(150,258,2.4)),(gens()[1],(150,258,2.1)),(gens()[3],(150,260,1.5)),(gens()[5],(150,260,1.11)),(c['wake'],(150,252,1.16))]);v,p=view(copych(t),*zz);counter(v,t,c['copies']+.02)
        L_(v,t,c['copies']+.05,c['again']-.02,'IT COPIES','ITSELF');L_(v,t,c['again']+.03,c['prints']-.02,'AGAIN','AND AGAIN');L_(v,t,c['prints']+.05,c['wake']-.02,'EVERY COPY PRINTS','THE SAME PROTEIN')
    elif t<c['holes']:
        k=keys(t,[(c['wake'],(110,276,1.62)),(c['eat']+.2,(118,290,1.68)),(c['off']-.02,(124,296,1.64)),(c['off']+.35,(206,250,1.62)),(c['holes'],(208,250,1.7))]);v,p=view(bones(t),*k);lamps(v,t,c['wake'])
        L_(v,t,c['wake']+.05,c['off']-.02,'BONE EATERS','WAKE UP',None,(230,120,30));L_(v,t,c['off']+.05,c['holes']-.02,'BONE BUILDERS','SWITCH OFF',None,(40,150,150))
    elif t<c['ache']:
        q=t-c['holes'];k=ss(q,.05,1.5);v,p=view(spine('one',k,t),150,lp(262,256,k),lp(1.3,1.12,ss(q,0,2)));lamps(v,t);L_(v,t,c['holes']+.05,c['nobody']-.02,'HOLES APPEAR','',None,AMB);L_(v,t,c['nobody']+.04,c['ache']-.02,'NOBODY','FILLS THEM',None,AMB)
    elif t<c['slow']:
        v,p=view(shop(t,'ache',1.),208,292,1.75);lamps(v,t);b=SH['proj']['back'];L_(v,t,c['ache']+.03,c['slow']-.02,"THAT'S THE ACHE",'',p(b[0],b[1]),RED)
    elif t<c['tired']:
        q=t-c['slow'];v,p=view(redc(t),lp(140,160,ss(q,0,1.4)),258,1.2);lamps(v,t);L_(v,t,c['slow']+.05,c['tired']-.02,'FEWER','RED CELLS',None,RED)
    elif t<c['prot']:
        v,p=view(shop(t,'sit',0),226,lp(372,380,ss(t,c['tired'],c['prot'])),1.9);v=dim(v,.18);lamps(v,t);L_(v,t,c['tired']+.03,c['prot']-.02,"THAT'S WHY",'HE IS TIRED',None,RED)
    elif t<c['wash']-.1:
        v,p=view(breaks(t),150,250,lp(1.12,1.24,ss(t,c['prot'],c['wash'])));lamps(v,t);L_(v,t,c['prot']+.05,c['pieces']-.10,'AND THAT','PROTEIN?');L_(v,t,c['pieces']-.08,c['sett']-.02,'PIECES WASH INTO','THE KIDNEY')
    elif t<c['sett']:
        k=ss(t,c['wash']-.1,c['sett']);v,p=view(kidneyv(t),lp(160,108,k),lp(236,262,k),lp(1.15,1.6,k));lamps(v,t);L_(v,t,c['pieces']-.08,c['sett']-.02,'PIECES WASH INTO','THE KIDNEY')
    elif t<c['calc']:
        k=ss(t,c['sett'],c['calc']);v,p=view(tubs(t),lp(130,152,k),lp(250,290,k),lp(1.7,1.2,k));lamps(v,t);L_(v,t,c['sett']+.05,c['calc']-.02,'AND SET INSIDE','ITS TINY PIPES')
    elif t<c['makes']:
        q=t-c['calc'];v,p=view(ghost(t,1,1,0,ss(q,0,.2)),150,274,lp(2.3,2.6,ss(q,0,1)));lamps(v,t);L_(v,t,c['calc']+.05,c['makes']-.02,'CALCIUM FROM','HIS BONES',None,(60,170,210))
    elif t<c['three']:
        v,p=view(tubs(t,1),150,280,lp(1.3,1.4,ss(t,c['makes'],c['three'])));lamps(v,t);L_(v,t,c['makes']+.04,c['three']-.02,'MAKES IT WORSE','',None,(60,170,210))
    elif t<c['so']:
        v=three(t);lamps(v,min(t,99)) if t<c['cancer'] else None;L_(v,t,c['three']+.04,c['one']-.02,'THREE PROBLEMS','',None,AMB,384);L_(v,t,c['one']+.05,c['cancer']-.02,'ONE CELL','');L_(v,t,c['cancer']+.03,c['mye']-.02,"IT'S A CANCER",'');L_(v,t,c['mye']+.0,c['so']-.02,"IT'S CALLED",'MYELOMA')
    elif t<c['check']:
        q=ss(t,c['pain'],c['pain']+.25);v,p=view(shop(t,'ache' if q>0 else 'stand',q),lp(206,222,ss(t,c['so'],c['check'])),lp(322,306,ss(t,c['so'],c['check'])),lp(1.45,1.7,ss(t,c['so'],c['check'])));b=SH['proj']['back'];L_(v,t,c['so']+.05,c['pain']-.02,'FROM AGE 60','',None,AMB);L_(v,t,c['pain']+.04,c['check']-.02,'WITH BONE PAIN','THAT STAYS',p(b[0],b[1]),RED)
    elif t<c['weak']:
        v,p=view(rack(form(t)),150,260,1.112)
    elif t<c['scan']:
        q=t-c['weak'];im=SH['legbg'].copy();s=pick(SH['legs'],ss(q,.10,.75)+.05*math.sin(t*9)*(q>.75));sput(im,s);r=np.random.default_rng(int(t*9))
        m=np.zeros((H,W),bool);x0,y0=s['o'];h_,w_=s['m'].shape;m[max(0,y0):y0+h_,max(0,x0):x0+w_]=s['m'][:H-max(0,y0),:W-max(0,x0)];sel=m&(Y_>150)&(np.roll(NUMB,(int(t*8)*7,int(t*8)*11),(0,1))>2.0-.3*ss(q,.2,.7))&(q>.2);im[sel]=(214,226,255);motes(im,t,10);v,p=view(im,lp(150,154,q),lp(288,298,ss(q,0,1.2)),lp(1.12,1.24,ss(q,0,1.2)));L_(v,t,c['weak']+.05,c['scan']-.02,'WEAK OR','NUMB LEGS?',None,RED,40)
    elif t<c['back']:
        q=ss(t,c['scan']-.1,c['back']+.05);im=pick(MR,q).copy();v,p=view(im,lp(160,140,q),lp(262,254,q),lp(1.12,1.24,q));L_(v,t,c['scan']+.05,c['back']-.02,'SCAN HIM','URGENTLY',None,RED)
    elif t<c['it']:
        q=t-c['back'];v,p=view(bust(t),150,238,lp(1.16,1.24,ss(q,0,1.4)));L_(v,t,c['back']+.04,c['it']-.02,"IT WASN'T JUST",'AN OLD BACK',None,AMB)
    elif t<c['fault']:
        q=t-c['it'];v,p=view(copier(None,t,'rep',q),lp(170,196,ss(q,0,1.3)),lp(250,226,ss(q,0,1.3)),lp(1.15,1.45,ss(q,0,1.3)));L_(v,t,c['it']+.04,c['fault']-.02,'IT WAS TRYING TO','REPORT A FAULT',None,AMB)
    else:
        q=(t-c['fault'])/(DUR-c['fault']-.06);v,p=view(shop(t,'down',ss(q,.05,1)),lp(196,178,ss(q,0,1)),lp(366,380,ss(q,0,1)),1.42)
    return cuts(v,t,C,CUTS_)
CUTS_=['what','he',c['but']+.1,c['into']+.2,'these','like','copies','wake','holes','ache','slow','tired','prot',c['wash']-.1,'sett','calc','makes','three','so','check','weak','scan','back','it','fault']
if __name__=='__main__':main('copymachine',frame,DUR,sys.argv)
