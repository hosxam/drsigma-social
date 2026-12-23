"""stage pieces: paper roll, cream, cells, colon map, long section"""
import sys;sys.path.insert(0,'/home/claude/px/vid/hiddenbump');sys.path.insert(0,'/home/claude/px')
from kit import *
import man as MN
from sect import D as DD,S0,SDD,Rad,pt,TS,TSD,PS,PSD,SH
HERE='/home/claude/px/vid/hiddenbump/'
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
X,Y=X_,Y_;RIM=np.tile(B8+.5,(140,80));R0=RIM[:H,:W]
T_={k:pk('t_'+k) for k in('enter','swell','ride','grow','clean','reveal')}
T_['reveal']=[np.clip(f.astype(float)*1.22+6,0,255).astype(np.uint8) for f in T_['reveal']];SEC=pk('sect');COL=pk('colon');_q=COL['cm']&(X<113)&(Y>262)&(Y<333)&(COL['w']<.4);COL['w'][_q]=.97;GL=pk('gl');HD0=pk('hand0')
def _rec():
    a=HD0['im'].copy();k=HD0['m']&(a[...,2].astype(int)>a[...,0].astype(int)+4);l=(a@np.array([.3,.59,.11]))/255.;q=ramp(np.clip(l*1.12,0,.99),hx('200e04 3c1c06 5e300a 824810 a4641a c08228 d89e40 eaba62 f6d48c fdeabc'),.5);a[k]=q[k];return a
HD0['im']=_rec();MB,MH=MN.Man('bust'),MN.Man('head')
# ---- bathroom wall
def tiles():
    n=noise(H,W,10,3);n2=noise(H,W,1.2,4);s=34;gx,gy=X%s,(Y+8)%s;r=np.random.default_rng(3).uniform(-.05,.05,(20,12));ton=r[((Y+8)//s).astype(int),(X//s).astype(int)];v=.52+ton+.05*n+.02*n2-.10*Y/H-.12*np.abs(X-120)/150;v+=np.where((gx<5)|(gy<5),.12,0)-np.where((gx>s-5)|(gy>s-5),.14,0);v+=.10*np.exp(-((gx-9)**2+(gy-9)**2)/14);im=ramp(np.clip(v,0,.99),hx('06201f 0c3432 144c49 1f6662 2f827b 4a9d93 74b9ab a6d6c6 d8f0e4'),.8).copy();g=(gx<1.6)|(gy<1.6);im[g]=ramp(np.clip(.4+.1*n,0,.99),hx('0a1a1c 16302f 28494a 3f6664'),.8)[g];return im.astype(np.uint8)
WALL=tiles()
PW,PL_=168,460
def papertex():
    y,x=np.mgrid[0:PL_,0:PW].astype(float);n=noise(PL_,PW,1.1,6);n3=noise(PL_,PW,18,2);u=(x+y)%22-11,(x-y)%22-11;e=np.minimum(np.abs(u[0]),np.abs(u[1]));v=.80+.05*n+.05*n3-.13*np.exp(-(e/1.3)**2)+.07*np.exp(-((e-3)/1.6)**2)-.10*np.clip((x-PW*.62)/70,0,1);im=ramp(np.clip(v,0,.99),hx('7a6e6a a4968c c6bbae ddd4c6 ece5d8 f7f2e8 fffdf8'),.8).copy()
    for yy in(PL_-190,):
        im[yy:yy+1,::6]=(130,118,110);im[yy:yy+1,1::6]=(130,118,110);im[yy+1:yy+2,:]=np.minimum(255,im[yy+1:yy+2,:].astype(int)+20)
    return im.astype(np.uint8)
PTX=papertex();MKP=(84,PL_-92)
_my,_mx=np.mgrid[0:PL_,0:PW].astype(float);_ma=np.arctan2(_my-MKP[1],_mx-MKP[0]);MKD=np.hypot(_mx-MKP[0],(_my-MKP[1])*.92)-15*(1+.10*np.sin(_ma*3+1)+.09*np.sin(_ma*7)+.05*np.sin(_ma*13))-1.0*noise(PL_,PW,1.2,9)
def paperim(k=1.):
    im=PTX.copy()
    if k>0:
        d=MKD+17*(1-k);b=np.tile(B8+.5,(PL_//8+1,PW//8+1))[:PL_,:PW];m=d<0;q=ramp(np.clip(.60+.03*d+.10*noise(PL_,PW,2,8),0,.99),hx('5a0610 8a0c18 b61a26 d83038 ec5a58'),.8);im[m]=q[m];h=(d>=0)&(d<5)&(b<.7*(1-d/5));im[h]=(236,150,146)
    return im
def paper(im,t,L,k=1.,f=0.,x0=66,top=92):
    """roll on the wall; L = length hanging; f = lower part folded up"""
    tx=paperim(k);h=150;bot=top+L-h*f;ys=np.arange(max(0,top),min(H,int(bot)))
    def row(y,src,sh=1.,dx=0):
        o=int(round(2.2*math.sin(y*.03+t*4)*min(1,(y-top)/120)))+dx;a=x0+o;im[y,a:a+PW]=np.clip(src*sh,0,255).astype(np.uint8);im[y,a-1]=im[y,a+PW]=(60,40,44)
        e=min(W,a+PW+10);im[y,a+PW+1:e]=(im[y,a+PW+1:e]*.5).astype(np.uint8)
    for y in ys:
        i=int(PL_-(top+L-y))
        if 0<=i<PL_:row(y,tx[i])
    if f>0:
        fh=int(h*f)
        for j in range(fh):
            y=int(bot)-1-j
            if 0<=y<H:row(y,PTX[(PL_-h+j)%PL_][::-1],.90-.16*(j/max(1,fh))**3+(.08 if j<3 else 0),1)
        y=int(bot)-fh
        if 0<y<H:im[y,x0:x0+PW]=(90,74,74);im[max(0,y-4):y,x0:x0+PW]=(im[max(0,y-4):y,x0:x0+PW]*.7).astype(np.uint8)
    y=int(bot)
    if y<H-6:im[y,x0:x0+PW]=(60,40,44);im[y+1:y+8,x0+8:x0+PW+8]=(im[y+1:y+8,x0+8:x0+PW+8]*.55).astype(np.uint8)
    # roll
    q=(np.abs(X-150)<PW/2+4)&(Y>30)&(Y<112);sh=np.sin(np.clip((Y-30)/82,0,1)*np.pi);rr=ramp(np.clip(.38+.48*sh**.8-.18*(Y-60)/60+.05*np.sin((Y+L*1.)*.9),0,.99),hx('6a5e5c 94877f b8aca0 d6ccbe e8e0d2 f6f1e6 fffdf8'),.8);im[q]=rr[q];e=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[e&~q]=(30,18,24);im[112:117,x0:x0+PW]=(im[112:117,x0:x0+PW]*.6).astype(np.uint8)
    q=(np.abs(X-150)<118)&(Y>64)&(Y<74)&~(np.abs(X-150)<PW/2+4);im[q]=ramp(np.clip(1-(Y-64)/11,0,.99),hx('3a4650 74848e aebcc4 e2ecf0 ffffff'),.6)[q]
    for sx in(-1,1):q=np.hypot(X-150-sx*112,Y-66)<13;im[q]=ramp(np.clip(.8-.03*(X-150-sx*112)-.045*(Y-66),0,.99),hx('28323c 566670 8c9ca6 c2d0d6 f4fafc'),.7)[q];q2=np.abs(np.hypot(X-150-sx*112,Y-66)-13)<1;im[q2]=(16,18,28)
    return im,(x0+MKP[0],top+L-(PL_-MKP[1]))
def handon(im,x,y,sc=.9,rot=0.,flip=False):
    a,m=HD0['im'],HD0['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;put(im,a*0+np.array([18,8,12],np.uint8),o,x,y,sc,rot);put(im,a,m,x,y,sc,rot)
# ---- man
MBG=cv2.GaussianBlur(WALL,(0,0),4)[::2,::2].repeat(2,0).repeat(2,1)[:H,:W];MBG=(MBG*np.array([.62,.66,.74])).astype(np.uint8)
def manim(t,which='bust',dx=0,dy=0,bg=None,**k):
    m=MB if which=='bust' else MH;bl=(t*.41)%1;k.setdefault('open',(1.,1.));
    if bl<.035:k['open']=(.05,.05)
    a=m.draw(**k);im=(MBG if bg is None else bg).copy();h,w=m.m.shape;ox=(w-W)//2+int(dx);oy=int(round(-1.5*math.sin(t*2.1)))-int(dy);yy=np.clip(np.arange(H)+oy,0,h-1);xx=np.clip(np.arange(W)+ox,0,w-1);mm=m.m[yy][:,xx]&((np.arange(H)+oy)>=0)[:,None];aa=a[yy][:,xx];o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(16,6,12);im[mm]=aa[mm];return im
# ---- cream tube
def cream(im,x,y,rot=-18,sq=0.):
    I=Image.new('RGB',(200,300),(1,2,3));d=ImageDraw.Draw(I);ol=(18,12,24);d.polygon([(44,20),(156,20),(140,226),(60,226)],fill=(226,232,236),outline=ol);d.rectangle((40,8,160,24),fill=(178,190,200),outline=ol)
    for i in range(46,158,6):d.line((i,10,i,22),fill=(120,134,148))
    d.polygon([(50,92),(150,92),(146,150),(54,150)],fill=(150,64,140));d.polygon([(54,150),(146,150),(145,162),(55,162)],fill=(236,160,70));d.polygon([(50,24),(66,24),(76,224),(64,224)],fill=(252,255,255));d.polygon([(138,24),(153,24),(138,224),(130,224)],fill=(170,182,196));d.rectangle((72,226,128,240),fill=(200,208,216),outline=ol);d.rectangle((64,240,136,284),fill=(150,64,140),outline=ol)
    for i in range(70,134,8):d.line((i,243,i,281),fill=(96,34,96),width=2)
    d.line((68,243,68,281),fill=(210,130,200),width=2);a=np.array(I);txt(a,(100,121),'CREAM',VT(32),(255,240,250),'mm');m=(a!=(1,2,3)).any(-1);b=np.tile(B8+.5,(38,25))[:300,:200];k=m&(b>.8);a[k]=(a[k]*.9).astype(np.uint8)
    sh=np.zeros_like(a)+np.array([4,18,20],np.uint8);put(im,sh,m,x+9,y+11,1.,rot,.6);put(im,a,m,x,y,1.,rot)
# ---- tidy cells and wild cells
def _cell(w,h,pal,nuc,nr,ny,seed,wild=0.):
    n=noise(h,w,1.4,seed);y,x=np.mgrid[0:h,0:w].astype(float);u=(x-w/2+.5)/(w/2-1);v=(y-h/2+.5)/(h/2-1);an=np.arctan2(v,u);r=(np.abs(u)**(2.2 if wild else 5)+np.abs(v)**(2.2 if wild else 9))**(1/(2.2 if wild else 5))
    if wild:r=r/(1+.05*np.sin(an*3+seed)+.04*np.sin(an*5+seed*2))/.90
    m=r<1;im=ramp(np.clip(.60-.20*u-.10*v+.06*n-.25*np.clip(r-.75,0,1),0,.99),pal,.8).copy();e=m&(r>1-2.2/(w/2));im[e]=(26,4,18);hl=(r>.62)&(r<.80)&(u<-.1)&(v<.4);im[hl&m]=pal[-2]
    q=np.hypot((x-w/2)/nr[0],(y-h*ny)/nr[1])
    if wild:q=q/(1+.12*np.sin(an*4+seed*3))
    k=q<1;im[k&m]=ramp(np.clip(.5-.22*(x-w/2)/nr[0]-.16*(y-h*ny)/nr[1]+.14*n,0,.99),nuc,.8)[k&m];im[m&(np.abs(q-1)<.10)]=(14,2,18)
    for j in range(2 if wild else 1):
        k=np.hypot(x-w/2+2-6*j,y-h*ny+1+3*j)<(2.4 if wild else 1.5);im[k&m]=(255,206,220) if wild else (210,180,236)
    return im.astype(np.uint8),m
TID=[_cell(21,132,hx('5a1a34 8a3450 b4546c d47c88 eca6a4 fccfc4 fff0e4'),hx('1c1040 34206a 54388e 7a5cae a68ad0'),(7,12),.78,i) for i in range(5)]
WLD=[_cell(w,h,hx('3a0418 6a0c28 981c38 c03448 de5c5c f48e80 ffc6b4'),hx('0c0214 220628 3c0e40 5e2058 863c74'),(w*.23,h*.24),.5,20+i,1.) for i,(w,h) in enumerate(((46,42),(40,50),(52,46),(44,44),(56,48),(38,40)))]
def _mbg():
    a,_,_=cells(H,W,17,13,hx('2a0c2c 46183e 6a2a52 8c4064 ae5e78 cc8690'),(18,4,20),seed=6,nuc=(4,3,hx('1c0c34 3c2062 7452a0'),.6));n=noise(H,W,20,3);L=ramp(np.clip(.30+.10*n+.10*(1-Y/300),0,.99),hx('0c0412 1a0820 2c1032 401a46 58285a'),.9);im=a.copy();im[Y<330]=L[Y<330];return im.astype(np.uint8)
CBG=_mbg();_wr=np.random.default_rng(12)
base=lambda x:398+9*math.sin(x*.022+.6)
WC=[]
for r_ in range(6):
    for c_ in range(6-r_//2):
        x=152+(c_-(5-r_//2)/2)*31+_wr.uniform(-6,6);y=395-r_*32+_wr.uniform(-7,7);WC.append((x,y,r_+_wr.uniform(0,1.6),_wr.integers(6),_wr.uniform(-40,40)))
WC+=[(118,428,5.5,2,20),(166,436,6.2,4,-30),(196,424,6.8,0,60)];WC.sort(key=lambda c:c[2])
def cellscene(t,k):
    """k 0..1 how many cells broke out of line"""
    im=CBG.copy();n=int(round(k*len(WC)))
    for i in range(16):
        x=-4+i*20.6;hit=k*1.6-abs(x-152)/70.
        a,m=TID[i%5];sw=.8*math.sin(t*2+i);y=base(x)-64
        if hit>.45:continue
        put(im,a,m,x+(np.sign(x-152)*k*7 if abs(x-152)<130 else 0),y+sw,1.,(np.sign(x-152)*k*5 if abs(x-152)<120 else 0))
        for j in range(5):yy=int(y-68+sw);xx=int(x-8+j*4);im[max(0,yy-5):yy,cl(xx,0,W-2).__int__():int(cl(xx,0,W-2))+1]=(255,214,206)
    p=np.array([(x,base(x)+4) for x in range(-5,306,6)]).round().astype(np.int32);cv2.polylines(im,[p],False,(30,6,22),7);cv2.polylines(im,[p],False,(236,196,150),3)
    for i,(x,y,_,s,r) in enumerate(WC[:n]):
        q=cl(k*len(WC)-i) if i==n-1 else 1.;a,m=WLD[s];age=min(1,(k*len(WC)-i)/2.5);put(im,a,m,x+1.8*math.sin(t*5+i*1.7),y+1.6*math.cos(t*4.3+i),max(.25,.35+.72*age),r+5*math.sin(t*3+i))
    return im
# ---- colon map
def colon_bg():
    n=noise(H,W,22,4);v=.26+.09*n+.30*np.exp(-((X-150)**2+(Y-240)**2)/26000);im=ramp(np.clip(v,0,.99),hx('050a18 0a142a 12203e 1c3054 2a4670'),.9).copy();g=((X.astype(int)%30==0)|(Y.astype(int)%30==0))&(R0<.35);im[g]=(44,74,112);return im.astype(np.uint8)
CMB=colon_bg()
def colmap(t,lit,scope=False,stop=False,sb=False,all_=False):
    im=CMB.copy();m=COL['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,4,14);a=COL['im'];g=(a@np.array([.3,.59,.11]))[...,None];dk=np.clip(g*np.array([.36,.44,.70])+np.array([6,8,20]),0,255).astype(np.uint8);im[m]=dk[m];k=COL['cm']&(COL['w']<lit+.02*(R0-.5));im[k]=np.clip(a[k]*1.03,0,255).astype(np.uint8);e=COL['cm']&(np.abs(COL['w']-lit)<.012);im[e]=np.clip(im[e].astype(int)+[70,64,20],0,255).astype(np.uint8)
    L=COL['line'];n=max(2,int(lit*(len(L)-1)));P=L[:n+1].round().astype(np.int32);tip=(float(P[-1][0]),float(P[-1][1]))
    if scope:
        P=np.concatenate([[[147,530]],P]);cv2.polylines(im,[P],False,(8,8,14),9);cv2.polylines(im,[P],False,(44,52,66),6);cv2.polylines(im,[P-[1,1]],False,(120,136,152),2)
        for j in range(4,len(P),7):cv2.circle(im,tuple(int(q) for q in P[j]),1,(200,214,224),-1)
        d=np.hypot(X-tip[0],Y-tip[1]);kk=(R0<.85*np.exp(-(d/26)**2));im[kk]=np.clip(im[kk]*.5+np.array([255,244,170])*.55,0,255).astype(np.uint8);cv2.circle(im,(int(tip[0]),int(tip[1])),6,(10,10,16),-1);cv2.circle(im,(int(tip[0]),int(tip[1])),4,(255,252,220),-1)
    return im,tip
# ---- long section, any crop
def stool(im,y0,lo,hi,t,thin=None,sp=0.):
    """fills the hollow between arc lengths lo..hi; squeezed by whatever stands in the way"""
    s=S0[y0:y0+H];d=DD[y0:y0+H];mt=SEC['full']['mat'][y0:y0+H];sd=SDD[y0:y0+H];R=Rad(s,sd);w=R-5
    if thin is not None:
        q=np.clip((TS-20-s)/40,0,1);w=w*(1-q)+np.minimum(w,thin+1.5*np.sin((s+sp)*.13)+1.2*np.sin((s+sp)*.31))*q
    e=np.clip(np.minimum((s-lo),(hi-s))/26,0,1);w=w*np.sqrt(np.clip(1-(1-e)**2,0,1));m=(d<w)&(mt==1)&(s>lo)&(s<hi);m=cv2.erode(m.astype(np.uint8),np.ones((3,3)))
    if not m.any():return m>0
    dt=cv2.distanceTransform(m,cv2.DIST_L2,5);m=m>0;gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(dt,26).astype(np.float32),(0,0),2));u=((s+sp)*.9).astype(int)%512;v_=((d*sd)+100).astype(int)%256;val=.42-.42*gy*-1*-1-.30*gx*-1*-1;val=.40+.34*(gx*.7+gy*.7)+.07*NB1[v_,u]+.06*NB2[v_,u]-.10*(np.abs(NB1[v_,u])<.12)
    im[m]=ramp(np.clip(val,0,.99),hx('1c0e06 34200e 523418 724c24 926834 b08648 cca866'),.8)[m];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;o&=~m;im[o]=(16,6,8);return m
NB1=noise(256,512,5,31);NB2=noise(256,512,1.4,32)
def drop(im,x,y,r=5.,trail=None):
    if trail:
        p=np.array(trail).round().astype(np.int32);cv2.polylines(im,[p],False,(110,8,20),3);cv2.polylines(im,[p],False,(206,30,44),1)
    kit_b(im,x,y+r*.3,r);cv2.line(im,(int(x),int(y-r*1.5)),(int(x),int(y)),(200,26,40),2);cv2.circle(im,(int(x-r*.35),int(y)),max(1,int(r*.25)),(255,210,206),-1)
def kit_b(im,x,y,r):M.blob(im,x,y,r,r,hx('5c0610 960f1c c41f2c e84a4a ff9484'),(36,2,10))
def section(t,yc,which='full'):
    y0=int(cl(yc-H/2,0,SH-H));return SEC[which]['im'][y0:y0+H].copy(),y0
# ---- gauge
def gauge(v,t,q,y=24,name='DISTANCE LOOKED',ok=False):
    x,w,h=11,182,42;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);cc=(255,186,70) if q<.97 else (70,240,170);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+6),name,SK,(150,200,200));n=max(1,int(round(18*cl(q))))
    for i in range(18):
        a=x+7+int(i*9.4);v[y+19:y+34,a:a+7]=cc if i<n else (34,52,60)
        if i<n:v[y+19:y+21,a:a+7]=np.minimum(255,np.array(cc)+60)
    if q<.97 and int(t*5)%2:a=x+7+int((n-1)*9.4);v[y+17:y+36,a+8]=(255,240,200)
def scopeview(v,fr,cx,cy,r,ring=True):
    """a round live picture on the screen"""
    d=np.hypot(np.arange(VW)[None]-cx,np.arange(VH)[:,None]-cy);h=2*r+2;s=cv2.resize(fr[250-140:250+140,10:290],(h,h),interpolation=cv2.INTER_NEAREST);y0,x0=int(cy-r-1),int(cx-r-1);k=d<r;ys,xs=np.nonzero(k);v[(d<r+6)]=(10,10,16);v[(d<r+4)&(d>=r+1)]=(150,166,180);v[ys,xs]=s[np.clip(ys-y0,0,h-1),np.clip(xs-x0,0,h-1)]
def tick(v,x,y,q,s=1.):
    if q<=0:return
    P=[(-20,0),(-6,16),(24,-20)];P=[(x+a*s,y+b*s) for a,b in P];k=cl(q/.22);A=[P[0]];
    A+= [(lp(P[0][0],P[1][0],cl(k*3)),lp(P[0][1],P[1][1],cl(k*3)))]
    if k>.33:A+=[(lp(P[1][0],P[2][0],(k-.33)/.67),lp(P[1][1],P[2][1],(k-.33)/.67))]
    A=np.array(A).round().astype(np.int32)
    for th,c in((int(15*s),(6,30,26)),(int(10*s),(28,190,130)),(int(3*s),(190,255,220))):cv2.polylines(v,[A],False,c,max(1,th))
def forceps(im,x,y,ang,op):
    """tiny jaws at x,y pointing along ang"""
    c,s=math.cos(ang),math.sin(ang);bx,by=x-c*26,y-s*26;ex,ey=x-c*400,y-s*400
    for th,col in((13,(10,8,16)),(9,(96,110,126)),(3,(214,226,234))):cv2.line(im,(int(ex),int(ey)),(int(bx),int(by)),col,th)
    for i in range(0,300,9):q=(bx-c*i,by-s*i);cv2.line(im,(int(q[0]-s*4),int(q[1]+c*4)),(int(q[0]+s*4),int(q[1]-c*4)),(54,64,78),1)
    for sg in(-1,1):
        a=ang+sg*op;p=[(bx,by),(bx+math.cos(a+sg*.35)*15,by+math.sin(a+sg*.35)*15),(bx+math.cos(a)*30,by+math.sin(a)*30)];p=np.array(p).round().astype(np.int32);cv2.polylines(im,[p],False,(10,8,16),9);cv2.polylines(im,[p],False,(178,192,204),5);cv2.polylines(im,[p-[1,1]],False,(246,252,255),1)
    cv2.circle(im,(int(bx),int(by)),5,(20,18,28),-1);cv2.circle(im,(int(bx),int(by)),3,(220,230,238),-1)
if __name__=='__main__':
    o=[];a=WALL.copy();paper(a,0,330,1.,0);o.append(a);a=WALL.copy();_,_q=paper(a,0,330,1.,.7);handon(a,236,310);o.append(a);o.append(manim(.5,'bust',brow=(.2,.6)));o.append(manim(.5,'head',worry=.8))
    a=WALL.copy();cream(a,150,230);o.append(a);o+=[cellscene(0,0),cellscene(0,.45),cellscene(0,1)];o.append(colmap(0,.05)[0]);o.append(colmap(0,.7,True)[0]);a,y0=section(0,360);stool(a,y0,560,900,0,12);o.append(a);a,y0=section(0,560);stool(a,y0,300,900,0,12);o.append(a);a=T_['grow'][-1].copy();forceps(a,110,240,-2.5+3.14*.0+1.2,.5);o.append(a)
    o=[i[:520] for i in o];o+=[o[0]*0]*(14-len(o));cv2.imwrite(HERE+'t/m.png',np.concatenate([np.concatenate(o[:7],1),np.concatenate(o[7:],1)],0)[...,::-1])
