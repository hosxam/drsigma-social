"""His stones are made of calcium, so why the glass of milk? Two partners: where they meet decides everything."""
import sys;sys.path[:0]=['/home/claude/px/vid/lunchdate','/home/claude/px']
from scen import *
import world as WD
C,DUR=cues('lunchdate',dict(why=('so why',0,-.08),milk0=('milk',0,0),this=('this stone',0,-.10),ca=('calcium and',0,-.04),ox=('oxalate',0,-.35),spin=('spinach',0,-.12),nuts=('nuts',0,-.14),tea=('tea',0,-.12),apart=('apart',0,-.10),tog=('together',0,-.06),lock1=('lock',0,0),what=('so what',0,-.10),meet1=('meet',0,-.05),has=('he has',0,-.12),gut=('they meet in',0,-.12),lock2=('lock',1,0),most=('and most',0,-.05),cant=('cant get',0,0),leave=('so it',0,-.05),take=('now take',0,-.12),alone=('the oxalate',0,-.12),slip=('it slips',0,-.05),blood=('blood',0,-.12),kid=('down to',0,-.10),urine=('and in',0,0.02),wait=('calcium is',0,-.04),now=('now they',0,-.06),there=('there',0,-.05),stop=('so stopping',0,-.06),back=('backfire',0,.02),keep=('keep the',0,-.12),food=('from food',0,-.04),meals=('with meals',0,-.04),cut=('cut the',0,-.12),pull=('because salt',0,-.04),into=('into the urine',0,-.04),drink=('and drink',0,.12),enough=('enough to',0,-.12),two5=('two and',0,-.03),unless=('unless',0,-.10),same=('same two',0,-.12),they=('they were',0,-.08),going=('meet',3,-.02),make=('make sure',0,-.12),lunch=('over lunch',0,-.04),end=('lunch',1,.62)),tail=1.05)
c=C
def swing(q,k=9,w=26):return math.exp(-q*k)*math.sin(q*w) if q>0 else 0.
# ------------------------------------------------ gut
GW,GH=340,1300;VR=GUT['VR'];LUMY=None
_r=np.random.default_rng(4);CE=[(_r.uniform(234,271),_r.uniform(0,620),int(_r.integers(8)),_r.uniform(.8,1.2)) for _ in range(46)]
_r=np.random.default_rng(9);CRUMB=[(_r.uniform(66,146),_r.uniform(0,560),_r.uniform(.5,1.3),int(_r.integers(3))) for _ in range(30)]
def gutbg(t,oy):
    """a 340x520 slice of the long gut, oy = its top"""
    oy=int(cl(oy,0,GH-521));im=GUT['im'][oy:oy+520].copy()
    for x,y,s,k in CRUMB:
        yy=int((y-oy*.55+t*34*s)%560)-20;xx=int(x+4*math.sin(t*1.4+y))
        if 0<yy<514:im[yy:yy+2+(k==0),xx:xx+3]=((150,128,70),(80,170,140),(190,170,110))[k]
    for x,y,k,sp in CE:M.spr(im,RB[0][int(k+t*2.5)%8],x+1.5*math.sin(t*2+y),(y-oy+t*170*sp+10*math.sin(t*9))%560-20)
    return im,oy
NP=7
P0=[(-14,96),(20,150),(-22,214),(12,268),(-6,40),(24,330),(-20,350)]         # meeting place of each pair, relative to x=106 / slice y
MT=[c['gut']+.42+.14*j for j in(0,1,2,3,4,5,6)]
def run1(t):
    a=c['gut'];q=t-a;oy=40+46*q+60*max(0,t-c['leave'])**2;im,o=gutbg(t,oy);ev=[]
    for j,(dx,y) in enumerate(P0):
        x=106+dx;m=MT[j];w=6*math.sin(t*1.7+j*2);h=5*math.cos(t*1.3+j)
        if t<m:
            u=cl((m-t)/.85)**1.15;s=1 if j%2 else -1;bead(im,'ca',30,x-9-(x-9-62)*u*1.0+0*s,y-190*u,0);bead(im,'ox',33,x+9+(148-x-9)*u,y-150*u-40*u*u,t*8+j)
        else:
            z=t-m;b=c['cant']-.32+.13*j;xx=x+w*min(1,z);yy=y+h*min(1,z)
            if j in(1,3,5) and t>b:                         # bumps on the wall and comes back
                k=(t-b)/.30;R=147-x;xx=x+R*(math.sin(min(k,1)*math.pi/2) if k<1 else max(0,1-(k-1)*.55));ev.append((147,yy,t-b-.30))
            if t>c['leave']:yy+=330*max(0,t-c['leave']-.03*j)**1.7
            if yy<560:bead(im,'pr',50,xx,yy,(t*2.2+j*3)%12)
            spark(im,xx,yy,z,28)
    for x,y,z in ev:
        spark(im,x+8,y,z,20,(255,255,255),6)
    # one that never found a partner: a little still gets through
    m=c['most']+.25;u=t-m
    if u>-.6:
        x,y=keys(t,[(m-.6,(84,-20)),(m,(120,150)),(m+.5,(152,176)),(m+1.0,(214,180)),(m+1.35,(250,214)),(m+2.2,(252,420))]);bead(im,'ox',25,x,y,t*8)
    return im
SL=[(92,76,1),(128,128,2),(84,176,4),(122,226,5),(92,280,6),(126,322,8),(100,372,9)]
def run2(t):
    a=c['alone'];s0=c['slip'];oy=360+22*(t-a);im,o=gutbg(t,oy)
    for j,(x,y,k) in enumerate(SL):
        x0=x+6*math.sin(t*1.6+j*2);y0=y+7*math.sin(t*1.2+j)-60*(1-ss(t,a,a+.35));ts=s0+.09*j
        i=int(np.argmin(np.abs(VR[:,-1,1]-(o+y))));tip=VR[i][-1]-np.array([0,o]);bs=VR[i][2]-np.array([0,o])
        if t<ts:
            bead(im,'ox',33,x0,y0,t*5+j)
            g=ss(t,a+.45,a+.7)*(1-ss(t,s0-.2,s0))
            if g>.3:                                           # the empty place beside it
                X0,Y0=int(x0-20),int(y0+12);R=10
                for d in range(0,360,45):cv2.ellipse(im,(X0,Y0),(R,R),0,d+t*60,d+22+t*60,(232,240,255),2)
        else:
            u=(t-ts);x_,y_=keys(t,[(ts,(x0,y0)),(ts+.32,(tip[0]-12,tip[1])),(ts+.62,((tip[0]+bs[0])/2,(tip[1]+bs[1])/2)),(ts+.92,(bs[0]+6,bs[1])),(ts+1.12,(250,bs[1]+24)),(ts+2.4,(253,bs[1]+300))]);bead(im,'ox',33 if u<.3 else 25,x_,y_,t*9+j)
            if .3<u<.95:
                kx=int(x_);
    return im
# ------------------------------------------------ kidney
KW=pickle.load(open(HERE+'a/world.pkl','rb'))[0];KBB=np.tile(B8,(1000//8+1,460//8+1))[:1000,:460].ravel();YL=hx('5a2c06 8c5208 bc7c10 e0a424 f4c848 fee486 fffad4');PA=hx('5a5a1c 90903a bcbc5a dcda80 f0eea8 fbfad0 ffffff')
RA=WD.rs([(470,214),(400,222),(350,232),(306,226)]);RK=[WD.rs([(306,226),(290,200+j*22),(262,150+j*48),(238,120+j*62)],3.) for j in range(4)]
def along(P,u):i=cl(u)*(len(P)-1);k=int(min(i,len(P)-2));f=i-k;return P[k]*(1-f)+P[k+1]*f
def kidney(t,pale=0.):
    a=KW['im'].copy().reshape(-1,3);j=KW['j'];v=KW['v']+.07*np.sin(KW['S']*.16-t*7);b=KBB[j];z=YL[np.clip((v*7+b*.8).astype(int),0,6)];
    if pale>0:k=(b+.5)<pale;z[k]=PA[np.clip((v*7+b*.8).astype(int),0,6)][k]
    a[j]=z;return a.reshape(1000,460,3)
# ------------------------------------------------ the cup inside it
UI=np.flatnonzero(CAL['ur'].ravel());Ud=CAL['d'].ravel()[UI];Ux,Uy=X.ravel()[UI],Y.ravel()[UI];Ub=BM.ravel()[UI];DU=CAL['DU'];Un=noise(H,W,9,5).ravel()[UI]
UG=hx('7a3c06 a8600c d08a18 ecb030 f8cc58 fee48c');UP_=hx('8a8a30 b4b250 d6d47c ebeaa4 f6f5c8 fdfde6')
def calyx(t,pale=0.,flow=1.):
    im=CAL['im'].copy();f=im.reshape(-1,3);v=.60+.10*Un+.10*np.sin(Uy*.055-t*3.*flow+1.6*np.sin(Ux*.04+t))+.05*np.sin(Ux*.13+Uy*.09-t*2)-.34*np.clip(1-Ud/16,0,1)-.0008*(Ux-150);i=np.clip((v*6+(Ub-.5)*.8).astype(int),0,5);z=UG[i]
    if pale>0:k=Ub<pale;z[k]=UP_[i][k]
    f[UI]=z
    for n,P in enumerate(DU):                                   # trickle in each duct
        for q in range(5):p=along(P,(t*.42*flow+q/5+n*.13)%1);im[int(max(0,p[1])):int(max(0,p[1]))+4,int(p[0]):int(p[0])+2]=(255,232,140)
    return im
WAITC=[(74,130),(104,196),(222,150),(202,214),(120,262),(176,282),(150,250),(88,164),(226,118),(140,316),(166,330)]
PILE=[(178,214,44,0),(150,231,60,1),(122,214,44,2),(170,236,44,3),(132,238,44,1),(196,190,32,2),(106,188,32,3),(150,250,60,3),(168,256,44,2),(134,258,44,3)]
def pile(im,t,t0,dt,n=10,t1=99):
    for i,(x,y,s,k) in enumerate(PILE[:n]):
        q=t-t0-i*dt
        if q>0:
            kk=min(3,k);sz=[17,24,32,44,60];o=[z for z in sz if z<=s*ss(q,-.05,.25)+1];
            if o:L=SP['c%d'%kk,o[-1]];A,m=L[i%len(L)];paste(im,np.zeros_like(A)+np.array([60,26,10],np.uint8),m,x+2,y+3,.6);paste(im,A,m,x,y);spark(im,x,y,q,o[-1]*.75)
def waitw(im,t,n=11,a0=-9,taken=None):
    for j,(x,y) in enumerate(WAITC[:n]):
        g=ss(t,a0+.03*j,a0+.03*j+.2)
        if taken is not None and t>taken+.06*j:continue
        bead(im,'ca',30,x+5*math.sin(t*1.5+j),y+5*math.cos(t*1.2+j*2),0,g)
def meetin(t,a):
    """greens leave the ducts, find a white one each, and lock"""
    im=calyx(t);n0=c['now'];pile(im,t,n0+.34,.09,10)
    for j,(x,y) in enumerate(WAITC):
        tm=n0+.12+.07*j;px,py=PILE[j%10][:2];wx,wy=x+5*math.sin(t*1.5+j),y+5*math.cos(t*1.2+j*2)
        if t<tm:bead(im,'ca',30,wx,wy)
        elif t<tm+.22:u=ss(t,tm,tm+.22);bead(im,'ca',30,lp(wx,px,u),lp(wy,py,u))
        P=DU[j%7];t0=tm-.42;q=t-t0
        if 0<q<.64:
            if q<.30:p=along(P,.55+.45*q/.30)
            else:u=ss(q,.30,.62);p=(lp(P[-1][0],px,u),lp(P[-1][1]+4,py,u))
            bead(im,'ox',25,p[0],p[1],t*9+j)
    return im
# ------------------------------------------------ jug of a day's urine
JS=1.18;_h,_w=FD['jug'][1].shape;_A=np.float32([[JS,0,138-_w/2*JS],[0,JS,262-_h/2*JS]]);_wr=lambda a,bv=0:cv2.warpAffine(a,_A,(W,H),flags=0,borderValue=bv)
JI,JM,JY_,JX=_wr(FD['jug'][0]),_wr(FD['jug'][1].astype(np.uint8))>0,_wr(FD['jugy'],-9),_wr(FD['jugx'])
JC=JM&(np.abs(JX)<.95)&(JY_>-1);JF=JC&(JY_<1.98)
_k=JF&(np.abs(JX)<.12);_ys,_vs=Y[_k],JY_[_k];_o=_ys>250-60;_fit=np.polyfit(_vs[(_vs>.1)&(_vs<1.9)&(_ys>200)],_ys[(_vs>.1)&(_vs<1.9)&(_ys>200)],1);jrow=lambda v:float(np.polyval(_fit,v))
JX0=float(X[JF&(np.abs(JX)<.03)].mean());JR=float(X[JF].max()-X[JF].min())/2
def jug(t,lv,tk):
    """a day's urine in one jug: marks every half litre, 2.5 L is the fifth"""
    im=room(t);scol(im,JX0+26,jrow(0)+2,JR*1.35,30);im[dil(JM)]=(24,50,66);im[JM]=JI[JM];top=1.45*lv;yt=jrow(top);rx=JR*(.90+.05*lv);ry=rx*.20+1.2*math.sin(t*9)*(lv<.98)
    q=JF&(((Y>yt)&(np.abs(X-JX0)<rx))|(((X-JX0)/rx)**2+((Y-yt)/ry)**2<1));q&=JY_>.02;u=(X-JX0)/JR;v=.62-.20*(u+.25)**2+.05*np.sin(Y*.09-t*3+X*.05)+.02*N2;tile(im,q,v,'9a7a1c c8a838 e6cc5c f6e48c fdf4bc',.8)
    e=((X-JX0)/rx)**2+((Y-yt)/ry)**2;tile(im,JM&(e<1),.72+.05*np.sin(X*.2+t*6)-.1*u,'c8a838 e6cc5c f6e48c fdf4bc fffbe0',.7);im[JM&(e<1)&(e>.90)]=(255,253,226)
    g=JF&(np.abs(u+.66)<.03)&(Y>jrow(1.75))&(Y<jrow(.15));im[g]=(255,255,250)
    for i in range(1,7):
        if i!=5:yy=int(jrow(.29*i));L=26 if i%2==0 else 16;cv2.line(im,(int(JX0+JR*.78)-L,yy),(int(JX0+JR*.78),yy),(30,70,90),2)
    return im
def water(im,x,y,q):
    """a rope of falling liquid"""
    k=(np.abs(X-x-1.5*np.sin(Y*.12-q*20))<4.5)&(Y<y);im[dil(k)&(Y<y)]=(150,120,30);tile(im,k,.6-.10*(X-x),'c8a838 e6cc5c f6e48c fdf4bc fffef0',.6)
PLX,PLY=132,232
def hot(im,t,items,n=6):
    """pairs lock above the lunch plate"""
def frame(t):
    if t<c['why']:                                   # -------- stone drops, milk slams down
        im=table(t);h=.17;q=t-h;y=SY-24;hh=lp(130,0,cl(t/h)**2) if q<0 else 34*max(0,math.sin(min(q/.24,1)*math.pi))*(q<.24)+10*max(0,math.sin(cl((q-.24)/.14)*math.pi));k=int(t*22) if q<.38 else 8
        if hh<90:scol(im,SX+8,SY,30*(1-hh/200),11*(1-hh/200),.6)
        stone(im,SX+3*min(q,.4)*(q>0)*4,y-hh,k);spark(im,SX,SY-6,q,40,(255,255,255),8)
        g=.44;u=cl((t-.24)/(g-.24));z=t-g;gy=lp(-60,GY,u*u) if z<0 else GY-3*abs(swing(z,10,30));rl=ss(t,1.35,1.75)
        if t>.24:
            if rl<1 and rl>0:glass(im,GX,GY,.84);d=im.copy();im=glass(d,GX+150*rl,GY-30*rl,.84,True) if rl>.0 and False else im
            im=glass(im,GX,gy,.84,t<1.38);splash(im,GX,GY-124,z)
        if t>g and t<g+.3:cv2.ellipse(im,(GX,GY-2),(int(40+90*z/.3),int(14+30*z/.3)),0,0,360,(255,255,255),2)
        dx,dy=shake(q,3);ex,ey=shake(z,9);v,p=view(im,*keys(t,[(0,(140+dx,256+dy,1.34)),(.24,(146+dx,262+dy,1.26)),(g,(150+dx+ex,262+dy+ey,1.12)),(c['why'],(150+ex,266+ey,1.22))]));LB(v,t,.05,c['why']-.03,'HIS STONES ARE','MADE OF CALCIUM',None,GOLD)
    elif t<c['this']:                                # -------- he looks at one, then the other
        a=c['why'];lk=ss(t,a+.55,a+.75)-1*ss(t,a+1.35,a+1.5)*0;gx=lp(-3,3,lk);im=him(t,gaze=(gx,-3.0),open=(.86*blink(t),)*2,worry=.6,brow=(.15,.35*lk));scol(im,88,428,34,12);stone(im,82,408,8);im=glass(im,222,446)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['milk0']-.4,(154,256,1.16)),(c['this'],(150,250,1.20))]));LB(v,t,a+.05,c['this']-.04,'SO WHY KEEP','DRINKING MILK?',None,RED,34)
    elif t<c['spin']:                                # -------- one stone, two partners
        a=c['this'];im=bgd('1a0c2a 2c1444 44205e 62307c',4,(150,210,90));n=int(t*3);sp=c['ca']-.02
        r=np.random.default_rng(3)
        for i in range(26):x,y,s=r.uniform(10,290),(r.uniform(0,520)-t*14*r.uniform(.5,1.4))%520,r.uniform(1,3);im[int(y):int(y)+int(s),int(x):int(x)+int(s)]=(180,130,210)
        if t<sp:
            u=ss(t,a,a+.25);jit=2.4*ss(t,sp-.5,sp)*math.sin(t*70);A_,m=ST_['b'][int((t-a)*5)%6 if (int((t-a)*5)//6)%2==0 else 5-int((t-a)*5)%6];put(im,A_,m,150+jit,232,lp(.5,1.02,u));spark(im,150,232,t-a-.05,130,(255,220,150),12)
            if t>c['this']+.75:
                k=ss(t,a+.75,a+1.0)
                for s,cc in((-1,(230,238,255)),(1,(110,240,110))):
                    e=np.abs(np.hypot(X-150-s*26,Y-232)-(96+4*math.sin(t*9)))<1.6;im[e&((X-150)*s>0)&(BM<k)]=cc
        else:
            q=t-sp;u=1-math.exp(-q*7);
            for i in range(26):                              # crumbs of the broken stone
                an=i*2.399;R=(30+150*(i%7+3)/9)*(1-math.exp(-q*4));x,y=150+R*math.cos(an),232+R*math.sin(an)+120*q*q
                if q<1.2 and y<510:bead(im,'c%d'%(i%2),(17,24)[i%2],x,y,i+t*9,1,False)
            spark(im,150,232,q,120,(255,240,190),14)
            f=4*math.sin(t*2.4);put(im,*BD['ca',130][0],lp(150,84,u),lp(232,196,u)+f,.88*lp(.4,1,u))
            z=t-c['ox'];
            if z>-.3:u2=ss(z,-.3,.0);L=BD['ox',130];put(im,*L[int(t*7)%16],lp(330,214,u2),lp(330,262,u2)-f,.95);spark(im,214,262,z,80,(190,255,150),12)
        v,p=view(im,*keys(t,[(a,(150,232,1.12)),(sp-.05,(150,232,1.30)),(sp+.3,(150,232,1.14)),(c['spin'],(152,236,1.2))]));LB(v,t,a+.05,sp-.03,'THIS STONE NEEDS','TWO PARTNERS',None,GOLD);LB(v,t,sp+.03,c['ox']-.12,'CALCIUM','',p(84,240),BLU);LB(v,t,c['ox']-.06,c['spin']-.03,'OXALATE','',p(214,314),GRN)
    elif t<c['apart']:                               # -------- spinach, nuts, tea
        a=c['spin'];im=room(t);im=im.copy();T_=[(a,'spinach',94,196,'SPINACH',(94,196)),(c['nuts'],'nuts',204,268,'NUTS',(204,262)),(c['tea'],'tea',104,322,'TEA',(104,312))];sh=[0,0]
        for i,(t0,k,x,y,nm,o) in enumerate(T_):
            q=t-t0
            if q<-.12:continue
            u=cl((q+.12)/.14);yy=y-(1-u*u)*260;b=-5*abs(swing(q-.02,9,24));scol(im,x+8,y+(66 if k!='nuts' else 42),84 if k!='tea' else 56,24);m=stamp(im,k,x,yy+b,1.0 if k!='tea' else 1.15);j=shake(q-.02,4);sh=[sh[0]+j[0],sh[1]+j[1]]
            for n in range(4):                               # oxalate hops out of each
                z=q-.10-.10*n
                if z>0:an=-2.6+n*.7;R=62*(1-math.exp(-z*5));bead(im,'ox',33,o[0]+R*math.cos(an)*1.15,o[1]+R*math.sin(an)-6*math.sin(t*3+n)-10,t*7+n)
        v,p=view(im,*keys(t,[(a-.05,(130+sh[0],230+sh[1],1.22)),(c['nuts'],(160+sh[0],250+sh[1],1.22)),(c['tea'],(146+sh[0],262+sh[1],1.14)),(c['apart'],(150+sh[0],262+sh[1],1.12))]))
        LB(v,t,a,c['nuts']-.04,'SPINACH','',None,GRN);LB(v,t,c['nuts'],c['tea']-.04,'NUTS','',None,GRN);LB(v,t,c['tea'],c['apart']-.04,'TEA','',None,GRN)
    elif t<c['what']:                                # -------- apart / together
        a=c['apart'];tg=c['tog']+.05;lk=c['lock1'];im=bgd('06222e 0c3a46 145662 227a80',7,(150,220,110));k=(np.sin(X*.05+Y*.03+t*1.4)+np.sin(Y*.06-t*1.1+X*.02)>1.55)&(BM<.4);im[k]=(70,170,170)
        g=[(x,y) for y in range(-2,3) for x in range(-2,3)];R=np.random.default_rng(6)
        for i,(x,y) in enumerate(g):
            w='ca' if (x+y)%2==0 else 'ox';hx_,hy_=R.uniform(26,274),R.uniform(60,400);dx,dy=9*math.sin(t*1.8+i*2),9*math.cos(t*1.5+i);cx_,cy_=150+x*31,214+y*31+(x%2)*0;d=abs(x)+abs(y);u=ss(t,tg+.03*d,lk+.05*d);px,py=lp(hx_+dx,cx_,u),lp(hy_+dy,cy_,u);A_=ss(t,lk+.42,lk+.75)
            if A_<1:bead(im,w,40 if w=='ca' else 44,px,py,t*4+i if u<.95 else 3,1-A_)
        cq=t-lk-.42
        if cq>0:
            s=ss(cq,0,.35);L=BD['cr',2,200];put(im,*L[int(t*3)%6],150,214,lp(.3,.95,s),al=ss(cq,0,.25));spark(im,150,214,cq,130,(255,240,180),16);spark(im,150,214,cq-.12,100,(255,255,255),10)
        for d in range(5):spark(im,150,214,t-lk-.05*d,40+26*d,(255,255,255),10) if d==2 else None
        v,p=view(im,*keys(t,[(a,(150,232,1.10)),(c['tog'],(150,230,1.14)),(lk+.4,(150,222,1.36)),(c['what'],(150,222,1.46))]));LB(v,t,a+.04,c['tog']-.04,'APART, THEY','STAY DISSOLVED',None,BLU);LB(v,t,c['tog'],lk-.10,'TOGETHER','',None,GOLD);LB(v,t,lk-.08,c['what']-.04,'THEY LOCK','INTO A CRYSTAL',None,GOLD)
    elif t<c['has']:                                 # -------- where do they meet?
        a=c['what'];s=ss(t,a+.72,a+.88);im=body(t,lp(1,.12,s),lp(.12,1,s));v,p=view(im,*keys(t,[(a,(150,270,1.12)),(c['has'],(150,280,1.3))]));z=VW/270
        if s<.5:ring(v,*p(152,304),92,t);txt(v,p(152,170),'HERE?',VT(32),(255,236,160),'mm',(20,16,30))
        else:
            for x in(117,195):ring(v,*p(x,264),38,t,(255,150,130))
            txt(v,p(152,196),'OR HERE?',VT(32),(255,190,170),'mm',(20,16,30))
        LB(v,t,a+.04,c['has']-.04,'WHAT MATTERS IS','WHERE THEY MEET',None,GOLD)
    elif t<c['gut']:                                 # -------- milk with his lunch
        a=c['has'];u=ss(t,a,a+.38);lo=ss(t,a+.75,a+1.0);im=him(t,gaze=(0,-1.5),open=(.8*blink(t),)*2);paste(im,*FD['lunch'],92,430);im=glass(im,lp(232,150,u),lp(560,366,u)+3*math.sin(t*5)-4*lo,.62 if t>a+.62 else .84,True,lp(0,-15,u),False)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['gut'],(150,266,1.22))]));LB(v,t,a+.04,c['gut']-.04,'MILK WITH','HIS LUNCH',None,BLU,26)
    elif t<c['take']:                                # -------- run one
        a=c['gut'];im=run1(t);v,p=viewL(im,*keys(t,[(a,(140,214,1.5)),(a+.4,(142,226,1.26)),(c['most'],(146,232,1.22)),(c['cant'],(166,236,1.2)),(c['take'],(160,250,1.14))]));gauge(v,t,a+.2,lp(.07,.15,ss(t,c['most']+1.4,c['leave']+.4)))
        LB(v,t,a+.05,c['lock2']-.04,'THEY MEET','IN HIS GUT',None,GOLD);LB(v,t,c['lock2'],c['most']-.03,'THEY LOCK','',None,GOLD);LB(v,t,c['most']+.02,c['leave']-.03,"MOST CAN'T GET",'THROUGH THE WALL',None,GRN);LB(v,t,c['leave']+.02,c['take']-.03,'IT LEAVES','THE USUAL WAY',None,GRN)
    elif t<c['alone']:                               # -------- take the milk away
        a=c['take'];im=table(t,saucer=False);k=c['take']+.62;u=ss(t,k+.32,k+.62)
        im=glass(im,GX-30+230*u**2,GY-16,.84,t>k+.14 and True);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['alone'],(168,272,1.3))]))
        if u<.6:x,y=p(GX-30,GY-74);xx_(v,x,y,t-a-.36,42,1.2)
        LB(v,t,a+.04,c['alone']-.04,'NOW TAKE THE','MILK AWAY')
    elif t<c['kid']:                                 # -------- run two
        a=c['alone'];im=run2(t);v,p=viewL(im,*keys(t,[(a,(140,226,1.16)),(c['slip'],(146,226,1.24)),(c['blood'],(196,236,1.34)),(c['kid'],(206,262,1.5))]));gauge(v,t,a-1,lp(.07,.36,ss(t,c['slip']+.6,c['kid'])))
        LB(v,t,a+.04,c['slip']-.04,'THE OXALATE HAS','NO PARTNER',None,GRN);LB(v,t,c['slip'],c['blood']-.03,'IT SLIPS THROUGH','THE WALL');LB(v,t,c['blood'],c['kid']-.02,'INTO THE BLOOD','')
    elif t<c['urine']+.22:                           # -------- down to the kidney
        a=c['kid'];im=kidney(t)
        for j in range(16):
            u=(t-a)*1.55+.45-j*.085
            if u<0:continue
            if u<.55:p_=along(RA,u/.55);y=p_[1]+2*math.sin(j*2);x=p_[0]
            else:
                q_=(u-.55)/.4
                if q_>1:continue
                x,y=along(RK[j%4],q_)
            bead(im,'ox',25,x,y,t*9+j)
        keep=kidney(t).reshape(-1,3);im=im.reshape(-1,3);im[KW['j']]=keep[KW['j']];im=im.reshape(1000,460,3)   # vessels run behind the urine tree
        v,p=viewL(im,*keys(t,[(a,(330,236,1.22)),(a+.35,(300,240,1.12)),(c['urine'],(250,240,1.3)),(c['urine']+.22,(212,236,2.6))]));gauge(v,t,a-1,lp(.36,.55,ss(t,a,c['urine']+.2)));LB(v,t,a+.02,c['urine']+.18,'DOWN TO','THE KIDNEY')
    elif t<c['stop']+99 and t<c['keep']:             # -------- calcium is waiting ; they meet ; stop dairy?
        a=c['urine']+.22;n0=c['now'];im=meetin(t,a) if t<c['stop'] else calyx(t)
        if t>=c['stop']:
            pile(im,t,n0+.34,.09,10)
            for i in range(9):                               # it keeps growing
                q=t-c['stop']-.12*i
                if q>0:x,y,s,k=PILE[i%10];an=i*2.4;L=SP['c%d'%(i%4),(32,24,44)[i%3]];paste(im,*L[i%len(L)],x+18*math.cos(an),y+12*math.sin(an)+8)
        sx,sy=shake(t-n0-.40,3);v,p=view(im,*keys(t,[(a,(150+sx,214+sy,1.12)),(n0,(150+sx,222+sy,1.22)),(c['stop'],(150,234,1.42)),(c['keep'],(150,214,1.22))]));gauge(v,t,a-1,lp(.55,.97,ss(t,n0,c['stop'])))
        LB(v,t,a+.02,c['wait']-.03,'AND IN','THE URINE...',None,GOLD);LB(v,t,c['wait'],n0-.03,'CALCIUM','IS WAITING',p(120+5*math.sin(t*1.5+4),262+5*math.cos(t*1.2+8)),BLU);LB(v,t,n0,c['stop']-.03,'NOW THEY MEET','IN THERE')
        if t>n0+.4 and t<c['stop']+.1 and int(t*4)%2:edge(v,(190,40,30))
        if t>c['stop']:B=card(v,t-c['stop']-.02,'STOP','DAIRY',318);cross(v,t-c['back'],*B)
    elif t<c['cut']:                                 # -------- normal calcium, from food, with meals
        a=c['keep'];im=table(t,saucer=False);u=ss(t,a,a+.22);z=t-a-.24;m=c['meals'];g=ss(t,m-.05,m+.25);x0=GX-20
        im=glass(im,lp(x0+130,x0,u),GY-20-3*abs(swing(z,10,30)),.84,t<a+1.5);splash(im,x0,GY-140,z,8)
        if t>m-.05:                                          # the partners lock right over the plate
            for j in range(5):
                tm=m+.10+.09*j;x,y=70+j*34,160+14*(j%2)
                if t<tm:q=ss(t,m-.05,tm);bead(im,'ca',30,lp(x0,x-8,q),lp(GY-140,y,q));bead(im,'ox',33,lp(100,x+10,q),lp(230,y,q),t*8)
                else:bead(im,'pr',50,x,y+3*math.sin(t*4+j),t*3+j*2);spark(im,x,y,t-tm,26)
        sx,sy=shake(z,4);v,p=view(im,*keys(t,[(a,(156+sx,262+sy,1.16)),(m,(146,250,1.12)),(c['cut'],(140,246,1.2))]));chip3(v,t,a+.12,26,'milk','NORMAL CALCIUM');LB(v,t,c['food'],m-.03,'FROM FOOD','',None,GRN);LB(v,t,m,c['cut']-.03,'WITH MEALS','',None,GRN)
    elif t<c['pull']:                                # -------- cut the salt
        a=c['cut'];im=table(t,saucer=False,salt=False);k=ss(t,a,a+.22);st=ss(t,a+.52,a+.72);rot=lp(0,128,k)*(1-st*.75);sx_,sy_=lp(40,196,k),lp(176,120,k)-30*st
        fall_=1 if a+.16<t<a+.62 else 0
        r=np.random.default_rng(int(t*30))
        for i in range(70):
            q=t-(a+.16+i*.0066)
            if 0<q<.6 and q*400<118:x,y=142+((i*37)%21-10)*(.6+q),160+60*q+330*q*q;im[int(y):int(y)+2,int(x):int(x)+2]=(255,255,255)
        im=stamp(im,'salt',sx_,sy_,.86,rot);v,p=view(im,*keys(t,[(a,(146,236,1.22)),(c['pull'],(150,232,1.34))]));x,y=p(sx_,sy_);xx_(v,x,y,t-a-.5,38,1.2);chip3(v,t,a-1,26,'milk','NORMAL CALCIUM') if 0 else None;LB(v,t,a+.04,c['pull']-.04,'CUT THE SALT','',None,RED)
    elif t<c['drink']:                               # -------- salt pulls calcium into the urine
        a=c['pull'];im=calyx(t,0,1.6);waitw(im,t,4);pile(im,t,-9,0,5)
        for j in range(34):
            t0=a+.05+.052*j;q=t-t0
            if q<0:continue
            P=DU[(j*3)%7]
            if q<.42:p_=along(P,q/.42)
            else:z=q-.42;an=.25+2.64*((j*.618)%1);R=(44+(j*37)%92)*(1-math.exp(-z*3));p_=(150+(P[-1][0]-150)*math.exp(-z*3)+R*math.cos(an),P[-1][1]+12+R*math.sin(an)+16*z)
            if p_[1]<500 and p_[1]>-10:bead(im,'ca',22 if q<.42 else 30,p_[0]+2*math.sin(t*3+j),p_[1])
        for n,P in enumerate(DU):                             # salt grains lead the way down the ducts
            for q in range(4):p_=along(P,(t*1.3+q/4+n*.17)%1);bead(im,'ca',13,p_[0],p_[1],0,1,False) if 0 else None;im[int(max(0,p_[1])):int(max(0,p_[1]))+3,int(p_[0])-1:int(p_[0])+2]=(255,255,255)
        v,p=view(im,*keys(t,[(a,(150,180,1.22)),(c['into'],(150,214,1.14)),(c['drink'],(150,226,1.2))]));LB(v,t,a+.02,c['into']-.03,'SALT PULLS MORE','CALCIUM...',None,BLU);LB(v,t,c['into'],c['drink']-.03,'...INTO','THE URINE',None,BLU)
    elif t<c['enough']+.30:                          # -------- drink: the flush
        a=c['drink'];f=ss(t,a,a+.45);im=calyx(t,f,lp(1.6,2.2,f));pile(im,t,-9,0,3)
        for j,(x,y) in enumerate(WAITC+[(130,206),(188,250),(98,230),(210,186)]):
            q=max(0,t-a-.03*j);yy=y+430*q**1.6;xx=lp(x,150+(j%5-2)*11,ss(yy,240,350));k=('ca',30) if j%3 else ('c%d'%(j%3),32)
            if yy<540:bead(im,*k,xx,yy,t*8+j)
        for j in range(26):                                   # streaks of water
            u=((t*2.2+j*.077)%1);x=150+(j*47%180-90)*np.interp(100+u*420,[100,200,340,520],[1.1,1.0,.42,.36]);y=int(100+u*400);
            if CAL['ur'][min(519,y),int(cl(x,0,299))] and CAL['ur'][min(519,y+14),int(cl(x,0,299))]:im[y:y+14,int(x):int(x)+2]=(255,255,246)
        v,p=view(im,*keys(t,[(a,(150,220,1.16)),(c['enough']+.3,(150,262,1.24))]));LB(v,t,a+.02,c['enough']+.26,'AND DRINK','',None,BLU)
    elif t<c['unless']:                              # -------- two and a half litres
        a=c['enough']+.30;e=c['two5']+.45;lv=.10+.90*ss(t,a-.2,e);im=jug(t,lv,0)
        if t<e:water(im,JX0-20,jrow(1.45*lv)+4,t)
        y5=int(jrow(1.45));cv2.line(im,(int(JX0-JR*.1),y5),(int(JX0+JR*.80),y5),(200,30,44),4);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(e,(150,256,1.2)),(c['unless'],(150,254,1.26))]));x,y=p(JX0+JR*.46,y5+17);cv2.rectangle(v,(x-32,y-12),(x+32,y+12),(40,14,24),-1);cv2.rectangle(v,(x-30,y-10),(x+30,y+10),(255,250,236),-1);txt(v,(x,y+1),'2.5 L',VT(32),(200,30,44),'mm')
        if t>e:tick(v,*p(JX0-JR*.45,y5+20),cl((t-e)/.14))
        LB(v,t,a+.02,c['unless']-.03,'ENOUGH TO PASS','2.5 LITRES A DAY',None,GOLD)
    elif t<c['same']:                                # -------- the three rules, and the exception
        a=c['unless'];im=table(t,saucer=False);im=glass(im,GX-20,GY-20);im=(im*.62).astype(np.uint8);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['same'],(150,268,1.2))]));chip3(v,t,a-.02,40,'milk','NORMAL CALCIUM');chip3(v,t,a+.12,112,'salt','LESS SALT');chip3(v,t,a+.26,184,'water','WATER');LB(v,t,a+.42,c['same']-.03,'UNLESS TOLD TO','LIMIT FLUIDS',None,RED)
        if t>a+.5 and int(t*5)%2:cv2.rectangle(v,(12,180),(258,244),(226,40,56),2)
    elif t<c['make']:                                # -------- gut or kidney, they will meet
        a=c['same'];g,_=gutbg(t,300);g=g[:, 0:300];u_=calyx(t);sp=150;im=g.copy();gm=np.roll(g,-5,1);im[:,:sp]=gm[:,:sp];uu=np.roll(u_,75-0,1);im[:,sp:]=uu[:,sp:] if 0 else u_[:, 75:225];im[:,sp-2:sp+2]=(250,240,214);im[:,[sp-3,sp+2]]=(30,14,24)
        k=c['going']-.02;s=ss(t,a,a+.25);w=5*math.sin(t*3);q=ss(t,c['they'],k)
        for cx_,n in((89,0),(211,3)):
            y0=300 if n else 250
            if t<k:put(im,*BD['ca',130][0],cx_-lp(lp(36,16,s),14,q),y0-34+w-lp(0,-16,q),.36);put(im,*BD['ox',76][int(t*7+n)%16],cx_+lp(lp(36,16,s),14,q),y0+34-w+lp(0,-16,q),.68)
            else:
                z=t-k
                if n==0:put(im,*BD['pr',100][int(t*3)%8],cx_,y0,.98)
                else:put(im,*BD['cr',3,90][int(t*3)%6],cx_,y0,lp(.6,1.12,ss(z,0,.25)))
                spark(im,cx_,y0,z,66,(255,240,170),14)
        v,p=view(im,*keys(t,[(a,(150,246,1.12)),(c['make'],(150,244,1.16))]));
        for x,s_ in((89,'GUT'),(211,'KIDNEY')):px,py=p(x,86);cv2.rectangle(v,(px-46,py-13),(px+46,py+13),(16,14,26),-1);txt(v,(px,py+1),s_,VT(32),(255,240,200),'mm')
        LB(v,t,a+.04,c['they']-.03,'SAME TWO','PARTNERS',None,GOLD);LB(v,t,c['they'],c['make']-.04,'THEY WERE ALWAYS','GOING TO MEET',None,GOLD)
    else:                                            # -------- over lunch ; and back to the start
        a=c['make'];e=c['end'];im=table(t);u=ss(t,a,a+.24);z=t-a-.26;up=ss(t,e,DUR)**1.6
        im=glass(im,lp(GX+120,GX,u),GY-3*abs(swing(z,10,30))-430*up,.84,t<a+.75 or t>e-.12);splash(im,GX,GY-124,z,9) if t<e else None
        for j in range(5):
            tm=a+.34+.10*j;x,y=62+j*36,166+14*(j%2);f=1-ss(t,e-.05,e+.2)
            if t<tm:q=ss(t,a+.1,tm);bead(im,'ca',30,lp(GX,x-8,q),lp(GY-120,y,q));bead(im,'ox',33,lp(100,x+10,q),lp(230,y,q),t*8)
            elif f>0:bead(im,'pr',50,x,y+3*math.sin(t*4+j),t*3+j*2,f);spark(im,x,y,t-tm,26)
        sx,sy=shake(z,4);v,p=view(im,*keys(t,[(a,(150+sx,262+sy,1.12)),(c['lunch'],(144+sx,252+sy,1.18)),(e,(142,252,1.2)),(DUR,(140,256,1.34))]));LB(v,t,a+.05,e-.02,"MAKE SURE IT'S",'OVER LUNCH',None,GRN)
    return cuts(v,t,C,['why','this','spin','apart','what','has','gut','take','alone','kid',c['urine']+.22,'keep','cut','pull','drink',c['enough']+.30,'unless','same','make'])
if __name__=='__main__':main('lunchdate',frame,DUR,sys.argv)
