"""places and props of the repair clock"""
import sys;sys.path.insert(0,'/home/claude/px/vid/repairclock')
from kit import *
import kit,facea as FA
D_='/home/claude/px/vid/repairclock/';pk=lambda n:pickle.load(open(D_+f'a/{n}.pkl','rb'))
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,38))[:H,:W];_b=kit._b;INK=(20,3,10)
n1,n2,n5,n20=noise(H,W,1,3),noise(H,W,2,4),noise(H,W,5,5),noise(H,W,20,6)
def shade(im,m,f):im[m]=(im[m]*f).astype(np.uint8)
def tint(im,a):return np.clip(im*np.array(a),0,255).astype(np.uint8)
def spr_(im,a,m,x,y,sc=1.,rot=0.,sh=(6,7,.55)):
    if sh:
        z=np.zeros((H,W,3),np.uint8);k=put(z,a,m,x+sh[0],y+sh[1],sc,rot);shade(im,k&(TL<.9),sh[2])
    return put(im,a,m,x,y,sc,rot)
# ------------------------------------------------ balcony over the city
def _sky(night=0):
    v=np.clip((Y-10)/250.,0,1)+.035*n20*(1+Y/300)+.03*np.sin(Y/9.+n20*2);p=hx('2a1a4a 4a2460 78306a a8406a d65c5a f0824e fcae5a ffd880 fff0b0') if not night else hx('060a1e 0a1230 101c46 182a5e 24407a 365a94 5078ac')
    im=ramp(np.clip(v*.98,0,.99),p,.9).astype(np.uint8);sx,sy=84,206
    if not night:
        d=np.hypot(X-sx,Y-sy);im[d<25]=(255,240,190);im[(d<25)&(Y>sy+6)&(Y.astype(int)%6<2)]=(255,196,110);k=(d>=25)&(d<40)&(TL<.45);im[k]=(255,214,130)
    else:
        r=np.random.default_rng(3)
        for i in range(60):x,y=r.integers(0,W),r.integers(0,180);im[y,x]=(200,214,255)
        d=np.hypot(X-226,Y-96);k=(d<15)&(np.hypot(X-219,Y-91)>14);im[k]=(250,240,206)
    r=np.random.default_rng(8)
    for lay,(c,l,y0,h) in enumerate((((150,66,96),(255,206,130),262,(30,86)),((70,30,66),(255,186,90),270,(14,60)))):
        if night:c=((22,34,76),(12,16,44))[lay]
        x=-6
        while x<W:
            w=int(r.integers(16,34));t=int(y0-r.integers(*h));im[t:y0+30,max(0,x):x+w]=c;im[t:y0+30,max(0,x):max(0,x)+2]=[min(255,int(q*1.35)) for q in c]
            if r.random()<.35:im[t-14:t,max(0,x+w//2):x+w//2+2]=c
            for wx in range(x+4,x+w-4,5):
                for wy in range(t+5,y0+6,7):
                    if r.random()<(.45 if night else .30) and 0<=wx<W-2:im[wy:wy+3,wx:wx+2]=l
            x+=w+int(r.integers(0,4))
    k=Y>288;g=np.clip((Y-288)/160.,0,1);v=.62-.5*g+.10*n5+.05*n2;im[k]=ramp(np.clip(v,0,.99),hx('160c22 26142e 3c1e3c 54284a 703656') if not night else hx('04060e 080c1c 0c142c 121e40 1a2a54'),.9)[k]
    return im
SKY,NSK=_sky(),_sky(1)
def rail(im,night=0):
    im=im.copy();c=np.array((44,24,40) if not night else (16,20,40));y0=272
    for x in range(8,W,26):im[y0:,x:x+5]=c;im[y0:,x:x+1]=np.minimum(255,c*2.6).astype(int)
    im[y0-8:y0+3]=c;im[y0-8:y0-6]=np.minimum(255,c*3.4+20).astype(int);im[y0-6:y0-4]=np.minimum(255,c*2).astype(int);return im
BALC,NBAL=rail(SKY),rail(NSK,1)
def _table(bg,y0=236,night=0):
    im=bg.copy();yy=(Y-y0);k=yy>=0;per=(X-150)/(1+np.maximum(yy,0)/210.);pl=np.floor(per/42.+50);gr=np.sin(per*1.1+2.4*np.sin(Y/37.+pl*2.1)+n20*1.6);v=.44+.10*gr+.05*n2+.10*np.sin(pl*2.7)-.00035*yy+.20*np.exp(-((X-96)/80.)**2-((yy-20)/70.)**2)
    im[k]=ramp(np.clip(v,0,.99),hx('1e0c10 3a1816 5c2a1c 824024 a85c30 cc8244 eab068 fcd898'),.8)[k];e=k&(np.abs((per/42.)%1-.5)>.485);im[e]=(40,14,16);im[y0:y0+2]=(255,206,130);im[y0+2:y0+7]=(110,50,30);im[y0+7]=(30,10,14)
    if night:im[k]=tint(im,(.42,.50,.86))[k]
    return im
TAB,NTAB=_table(BALC),_table(NBAL,night=1)
# ------------------------------------------------ cigarette, stubs, ashtray
def tube(im,P,r,pal,ends=None,bands=None):
    """bent paper tube lit from the upper left; bands: [(u0,u1,palette)]"""
    P=np.array(P,float);x0,y0=np.floor(P.min(0)-r-3).astype(int);x1,y1=np.ceil(P.max(0)+r+3).astype(int);x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d,u=polyd(X[s],Y[s],[tuple(p) for p in P]);j=np.clip((u*(len(P)-1)).astype(int),0,len(P)-2);T=P[1:]-P[:-1];T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;q=(X[s]-P[j,0])*-T[j,1]+(Y[s]-P[j,1])*T[j,0];nx,ny=-T[j,1]*q/r,T[j,0]*q/r
    v=np.clip(.62+.38*(-.6*nx-.7*ny)-.12*(np.abs(q)/r)**3+.05*n1[s],0,.99);b=TL[s];z=im[s];z[d<r+1.2]=INK;k=d<r;o=ramp(v,pal,.7)
    for a,e,p in(bands or []):w=(u>=a)&(u<=e);o2=ramp(v,p,.7);o[w]=o2[w]
    z[k]=o[k]
PAP=hx('5a5468 8a8494 b4aeb6 d6d0d0 ece8e2 faf8f2 ffffff');FIL=hx('5a2a0c 8a4a18 b8702a d8944a eeb872 fcdca6');CHA=hx('0a080c 1a161c 302a32 4a434a 6a6268');EMB=hx('6a0a08 b81c0c f04a14 ff8a2a ffc860 fff4c0')
def stub(im,x,y,a,l=20,b=.6,r=4.6):
    c,s=math.cos(a),math.sin(a);p=bez([(x-c*l*.7,y-s*l*.7),(x+s*b*6,y-c*b*6),(x+c*l*.5,y+s*l*.5)],7);tube(im,p,r,PAP,bands=[(0,.42,FIL),(.86,1.01,CHA)])
TR=pk('tray');TS=.92;TX,TY=150,300
def _tray(n):
    z=np.zeros((H,W,3),np.uint8);a=TR['im'].copy();fl=TR['floor'];h,w=fl.shape;P=TR['P'].astype(float);nn=noise(h,w,2,7)+.6*noise(h,w,6,8);k=fl&(nn>.95-.22*n);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=ramp(np.clip(.45+.16*noise(h,w,1,9)+.1*nn,0,.99),hx('2a262e 4a444c 70686e 9a9294 c4bcb8 e8e2da'),.8);a[k]=g[k]
    b=np.full((H,W,3),(1,2,3),np.uint8);put(b,a,TR['m'],TX,TY,TS);r=np.random.default_rng(4);S_=[(118,300,.3,.6),(178,306,2.7,-.5),(142,288,-.4,.5),(166,290,1.0,.4),(128,316,2.2,.7),(104,306,1.2,-.4),(190,292,.2,.6),(152,318,-.2,-.6),(140,302,1.9,.5),(170,300,-.9,.5),(122,288,2.9,.6),(156,296,.6,-.6)]
    for x,y,q,e in S_[:n]:shade(b,((X-x-3)/15)**2+((Y-y-5)/7)**2<1,.6);stub(b,x,y,q,19,e)
    m=(b!=(1,2,3)).any(-1);return b,m
TRAY={n:_tray(n) for n in(0,3,12)}
def trayscene(bg,n):
    im=bg.copy();shade(im,(((X-TX-16)/134)**2+((Y-TY-20)/82)**2<1)&(Y>237)&(TL<.93),.42);a,m=TRAY[n];im[m]=a[m];return im
HC=pk('cig');HO=(HC['tip'][0]-210,HC['tip'][1]-220)
def handcig(im,x,y,L=40,lit=1.,crush=0.,tw=0.,t=0.):
    """x,y = where the paper leaves the fingers; L visible length"""
    a=math.radians(97+tw);ex,ey=x+math.cos(a)*L,y+math.sin(a)*L
    if L>4:
        m=((x+ex)/2+11*crush,(y+ey)/2);p=bez([(x-1,y-6),m,(ex,ey)],8);r=5.2;tube(im,p,r,PAP,bands=[(.80,1.01,EMB if lit>.3 else CHA)])
        if crush>.2:
            for j in(.35,.55,.7):q=p[int(j*7)];cv2.line(im,(int(q[0]-4),int(q[1]-1)),(int(q[0]+3),int(q[1]+2)),(130,122,134),1)
        if lit>.3:
            g=np.hypot(X-ex,Y-ey);k=(g<20+3*math.sin(t*30))&(TL<.42*lit);im[k]=np.clip(im[k].astype(int)+[90,36,4],0,255).astype(np.uint8)
    put(im,HC['im'],HC['m'],x-HO[0],y-HO[1],1.);return ex,ey
def sparks(im,x,y,q,n=22,seed=2):
    if not 0<=q<.6:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-math.pi,0);s=r.uniform(60,230);px,py=x+math.cos(a)*s*q,y+math.sin(a)*s*.75*q+330*q*q
        if q<r.uniform(.25,.6) and 0<px<W-2 and 0<py<H-2:im[int(py):int(py)+2,int(px):int(px)+2]=(255,244,190) if q<.12 else (255,160,50) if q<.3 else (200,60,30)
# ------------------------------------------------ smoke
def paintsmoke(im,D,t,col=((236,226,240),(196,180,214)),k=1.):
    D=cv2.GaussianBlur(D,(0,0),2.2);o=int(t*26)%H;D=D*(.80+.28*np.roll(n5,-o,0));w=TL<D*1.05*k;im[w]=(im[w]*.32+np.array(col[0])*.68).astype(np.uint8);w=(TL<D*.75*k)&~w;im[w]=(im[w]*.5+np.array(col[1])*.5).astype(np.uint8)
def curl(D,x,y,t,h=230,q=1.,w=1.,seed=0.,al=.8):
    """rising ribbon"""
    P=[]
    for i in range(46):
        u=i/45*q;yy=y-h*u;xx=x+(4+30*u)*math.sin(u*6.5-t*2.1+seed)+10*u*math.sin(u*15-t*3.2+seed*2);P.append((xx,yy,u))
    for (a,b,u),(c,d,_) in zip(P,P[1:]):cv2.line(D,(int(a),int(b)),(int(c),int(d)),float(al*(1-.62*u)),max(1,int((3+13*u)*w)))
    for (a,b,u),(c,d,_) in zip(P[8:],P[9:]):cv2.line(D,(int(a+16*u*math.sin(u*9-t*1.5)),int(b)),(int(c+16*u*math.sin(u*9-t*1.5)),int(d)),float(al*.8*(1-.7*u)),max(1,int(2+4*u)))
def smokeclock(im,t,cx,cy,R,a,k,wedge=0.,back=.62):
    """dial made of smoke; a = minutes; k 0..1 appears"""
    if k<=0:return
    r=np.hypot(X-cx,Y-cy);th=(np.arctan2(X-cx,-(Y-cy))%(2*math.pi))
    q=(r<R)&(TL<back*k);im[q]=(im[q]*.38+np.array([22,14,40])*.62).astype(np.uint8)
    if wedge>0:
        q=(r<R-5)&(th<wedge/60*2*math.pi)&(TL<.80);im[q]=(im[q]*.30+np.array([40,214,160])*.70).astype(np.uint8)
    D=np.zeros((H,W),np.float32);n=int(72*k)
    for i in range(n):
        g=i/72*2*math.pi+.0;g2=(i+1)/72*2*math.pi;ro=R+2.2*math.sin(i*.9+t*3);cv2.line(D,(int(cx+ro*math.sin(g)),int(cy-ro*math.cos(g))),(int(cx+ro*math.sin(g2)),int(cy-ro*math.cos(g2))),1.15,6)
    for i in range(12):
        if i<12*k:g=i*math.pi/6;l=9 if i%3 else 15;cv2.line(D,(int(cx+(R-7)*math.sin(g)),int(cy-(R-7)*math.cos(g))),(int(cx+(R-7-l)*math.sin(g)),int(cy-(R-7-l)*math.cos(g))),1.15,3 if i%3 else 5)
    paintsmoke(im,D,t,((250,244,252),(206,192,222)))
    if k>.5:
        g=a/60*2*math.pi;e=(int(cx+(R-14)*math.sin(g)),int(cy-(R-14)*math.cos(g)));cv2.line(im,(cx,cy),e,(30,16,40),9);cv2.line(im,(cx,cy),e,(255,250,240),5);cv2.line(im,(cx,cy),e,(70,240,170) if wedge else (255,150,80),2);cv2.circle(im,(cx,cy),7,(30,16,40),-1);cv2.circle(im,(cx,cy),5,(255,250,240),-1)
# ------------------------------------------------ him
FA.LA=D_+'a/'
FA.PAL['R']=dict(SK=hx('260e0c 44201a 663626 885036 a86c48 c2865e d8a27a e8bc96 f4d4b4 fcead4'),LIP=hx('341014 64282a 8a443e a65c50 c07868 da9888 eebcac'),IR=hx('140a06 2a180c 442814 5e3a1e 7c5230 9c7046 c49c6c'),BR=hx('121016 24202a 3c3642 5a5462 7e7888'))
class Him(FA.Man):
    def __init__(s,n):
        super().__init__(n,'R');X_m,Ym=s.X,s.Y;ax=np.abs(X_m);b=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];s.K={};r=noise(s.h,s.w,.7,4);lum=(s.im@np.array([.3,.59,.11]))/255
        cheek=np.interp(ax,[0,10,24,36,46,56,64,70],[748,747,741,733,738,752,772,790]);lip=((X_m/27.)**2+((Ym-727.5)/8.5)**2)<1;fil=(ax<4.5)&(Ym>742);low=688+.0*ax+np.interp(ax,[0,30,55,68],[0,3,16,34]);e=np.clip(np.minimum((cheek-Ym)/9.,(Ym-low)/6.),0,1);gap=(np.abs(ax-29)<3.2)&(np.abs(Ym-727)<7)
        k=s.m&(ax<69)&~lip&~fil&(e>b*.9)&~(gap&(b>.35));hr=np.sin(X_m*1.9+np.sign(X_m)*Ym*.7+r*1.2);grey=np.exp(-(ax/20.)**2)*(Ym<722);v=np.clip(.16+.55*lum*.55+.13*hr+.07*r+.22*grey,0,.99);s.mu=k;s.mc=ramp(v,hx('0e0c12 1c1820 302a34 4a434e 6c6470 928a94 bcb4ba e2dce0'),.7).astype(np.uint8)
    def draw(s,**k):
        k.setdefault('smile',0.);key=str(sorted((a,str(np.round(b,1))) for a,b in k.items()))
        if key not in s.K:
            if len(s.K)>40:s.K.clear()
            im=super().face(**k).copy();mo=(((s.X/26.)**2+((s.Y-727-0*s.X)/ (7.5+9*k.get('mouth',0)))**2)<1);q=s.mu&~mo;im[q]=s.mc[q];s.K[key]=im
        return s.K[key]
BUST,HEAD=Him('bust'),Him('head')
def him(bg,which='bust',x=150,y=300,sc=1.,lum=None,**k):
    m=BUST if which=='bust' else HEAD;im=bg.copy();a=m.draw(**k)
    if lum is not None:a=tint(a,lum)
    z=np.zeros((H,W,3),np.uint8);q=put(z,a,m.m,x,y,sc);o=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,6,18);im[q]=z[q];return im
def blink(t,o=1.):return .06 if (t%2.3)>2.2 else o
# ------------------------------------------------ chest
CHS=pk('chest');BG_=ramp(np.clip(.28+.08*n20+.34*np.exp(-((X-150)**2+(Y-230)**2)/26000),0,.99),hx('080a1c 0e1430 162046 20305e 304878 466694'),.9).astype(np.uint8)
def _chestbg():
    im=BG_.copy()
    for i in range(9):   # ribs, faint
        y0=70+i*46
        for s in(-1,1):
            p=[np.round(bez([(150+s*8,y0),(150+s*90,y0-26),(150+s*170,y0+10),(150+s*150,y0+60)],14)).astype(np.int32)];cv2.polylines(im,p,False,(30,46,84),13);cv2.polylines(im,p,False,(66,92,136),9);cv2.polylines(im,[p[0]-[0,2]],False,(96,126,166),2)
    return (im*.8).astype(np.uint8)
CBG=_chestbg();L_=CHS['lung'];AR_=CHS['air']
def _lungs():
    im=CBG.copy();m=L_['m'];s=np.roll(m,(9,8),(0,1));shade(im,s,.5);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,4,12);im[m]=L_['im'][m];m=AR_['m'];im[m]=AR_['im'][m];return im
LUNGS=_lungs();CHO=(0,0)
def chest(t,ph,hot=0.):
    im=LUNGS.copy();a,m=CHS['beat'][int((ph%1)*14)%14];m=m&(Y<430+10*np.sin(X/9));s=np.roll(m,(7,7),(0,1))&~m;shade(im,s,.45);im[m]=a[m]
    if hot>0:
        o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;im[o&~m&(TL<hot)]=(255,120,60)
    return im
def nic(im,t,k,cx=182,cy=290):
    """nicotine beads (amber) stream from both lungs into the heart; whip marks round it"""
    r=np.random.default_rng(6)
    for i in range(int(40*k)):
        s=-1 if i%2 else 1;x0,y0=(r.uniform(10,80) if s<0 else r.uniform(230,292)),r.uniform(140,360);u=(t*r.uniform(1.0,1.7)+r.uniform())%1;e=u*u;x=lp(x0,cx+r.uniform(-32,32),e);y=lp(y0,cy+r.uniform(-42,34),e)-18*math.sin(math.pi*u)
        if u<.93:_b(im,x,y,3.4,hx('5a3404 a86a0c e8a828 ffe070 fffbd0'),(40,18,4))
        else:cv2.circle(im,(int(x),int(y)),int(4+90*(u-.93)),(255,236,130),1)
def whips(im,t,ph,k,cx=184,cy=290):
    q=(ph%1);
    if q<.34 and k>0:
        for i in range(5):
            a=-2.5+i*.62;r0=74+46*q;p=[np.round([(cx+math.cos(a+d*.05)*(r0+d*4.2),cy+math.sin(a+d*.05)*(r0+d*4.2)) for d in range(7)]).astype(np.int32)];cv2.polylines(im,p,False,(60,20,10),4);cv2.polylines(im,p,False,(255,222,110),2)
# ------------------------------------------------ haemoglobin and its four seats
SEAT=[(97,172),(203,172),(97,284),(203,284)];COP=hx('16141a 34303a 5c5660 8a848c bcb6ba e8e4e4')
def _hb():
    im=ramp(np.clip(.34+.10*n20+.05*n5,0,.99),hx('1a040c 2e0812 48101c 661a26 862834'),.9).astype(np.uint8);r=np.random.default_rng(12)
    for i in range(46):   # the cell is packed with others, out of focus
        x,y=r.uniform(0,W),r.uniform(0,H)
        for j in range(4):M.blob(im,x+(j%2)*17-8,y+(j//2)*17-8,11,11,hx('360a16 501220 6c1c2a 882a36'),(30,6,14))
    im=cv2.GaussianBlur(im,(0,0),1.2);z=np.zeros((H,W),bool);b0=im.copy()
    for s,(cx,cy) in enumerate(SEAT):
        pal=hx('3a0814 6a1220 9c2030 cc3a40 ec6a5c fca488 ffd8c0') if s in(0,3) else hx('2c0a2a 501448 7c2466 a83e82 cc689e ea9cbc fcd2dc');B=[]
        for i in range(150):
            a=r.uniform(0,2*math.pi);q=56*math.sqrt(r.uniform());B.append((q,a,r.uniform(9,13)))
        for q,a,rr in sorted(B,key=lambda v:-v[0]):
            f=1-.25*(q/56);M.blob(im,cx+q*math.cos(a),cy+q*math.sin(a)*1.0,rr*f+1,rr*f+1,pal,(40,4,18))
    d=(im!=b0).any(-1);s_=np.roll(d,(10,9),(0,1))&~d;shade(im,s_,.45)
    for cx,cy in SEAT:   # the pocket: a dark hollow with the haem disc on its floor
        for rx,ry,c in((31,24,(255,196,150)),(29,22,(60,6,20)),(27,20,(34,4,16))):cv2.ellipse(im,(cx,cy),(rx,ry),0,0,360,c,-1)
        k=((X-cx)/22)**2+((Y-cy-6)/11)**2<1;v=.55-.02*(X-cx)-.03*(Y-cy)+.06*n1;im[k]=ramp(np.clip(v,0,.99),hx('5a0c10 8c1a18 bc3420 e05a30 f88a4a'),.7)[k];cv2.ellipse(im,(cx,cy+6),(22,11),0,0,360,(255,170,100),1);_b(im,cx,cy+7,4.5,hx('6a3a08 b87414 f0b434 ffe88a fffce0'),(50,20,4))
    return im
HBI=_hb()
def gas(im,x,y,kind,rot,r=11,sc=1.):
    p=OX if kind else COP;l=(8,20,40) if kind else (4,2,8);c,s=math.cos(rot),math.sin(rot);d=r*.78
    for q in(-1,1):M.blob(im,x+q*c*d,y+q*s*d,r*(1 if kind or q<0 else .86),r*(1 if kind or q<0 else .86),p,l)
    if not kind and r>=9:
        k=np.array([[1,0,1],[0,1,0]])
# ------------------------------------------------ risk columns
def column(v,x,y0,y1,w,f,t,hot=True):
    """glass column of glowing embers, f 0..1"""
    v[y0-6:y1+7,x-6:x+w+6]=(14,10,22);v[y0-4:y1+5,x-4:x+w+4]=(150,170,190);v[y0-2:y1+3,x-2:x+w+2]=(16,18,34);h=y1-y0;yt=int(y1-h*f);yy,xx=np.mgrid[yt:y1,x:x+w];o=int(t*22)
    if yt<y1:
        n=noise_t(yy+o,xx);e=.42+.20*n+.25*np.exp(-(yy-yt)/14.)-.10*np.abs((xx-x-w/2)/(w/2))**3;v[yt:y1,x:x+w]=ramp_(np.clip(e,0,.99),hx('3a0a14 6a1018 a81e1c e04426 ff8434 ffc864 fff4c0'),yy,xx);v[yt:yt+2,x:x+w]=(255,250,214)
        r=np.random.default_rng(x)
        for i in range(12):
            q=(t*r.uniform(.4,.9)+r.uniform())%1;a=int(yt-34*q);b=int(x+4+r.uniform()*(w-8)+4*math.sin(t*4+i))
            if a>y0:v[a:a+2,b:b+2]=(255,190,80) if q<.5 else (190,70,40)
    v[y0:y1,x+5:x+9][::1]=np.minimum(255,v[y0:y1,x+5:x+9].astype(int)+44);v[y0:y1,x+w-5:x+w-3]=np.minimum(255,v[y0:y1,x+w-5:x+w-3].astype(int)+24)
    for i in range(1,4):yy=y1-h*i//4;v[yy:yy+2,x:x+(16 if i==2 else 8)]=(230,236,240)
def noise_t(y,x):return n5[y%H,x%W]
def ramp_(v,p,yy,xx):b=np.tile(B8,(66,38))[yy%8,xx%8];return p[np.clip(np.floor(v*len(p)+b*.9),0,len(p)-1).astype(int)]
# ------------------------------------------------ help: hand, box, tablets, patch, gum
HND=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'))['flat']
def _fri():
    a=HND['im'].astype(float);l=(a@np.array([.3,.59,.11]))/255;h,w=l.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];P=hx('1c0c0a 341a14 4e2a1e 6a3e2a 865438 a06c48 b8845c cc9e76 deb894 eed2b4');o=P[np.clip(np.floor(l*9.4+b*.7),0,9).astype(int)];x=np.mgrid[0:h,0:w][1];S_=hx('2e1604 5e300a 94560e c8821c ecae38 fcd46c fff2b4');n=noise(h,w,7,3);s=S_[np.clip(np.floor((l*.95-.05+.05*n)*7+b*.8),0,6).astype(int)];k=x>196;o[k]=s[k];o[(x>=194)&(x<197)]=(30,14,4);o[(x>=203)&(x<205)]=S_[1];return o.astype(np.uint8)
FRI=_fri();MED_OUT=(14,10,20)
def friend(im,k,t,k2=0.):
    """hand comes in from the right and rests on his shoulder"""
    A=cv2.getRotationMatrix2D((60,135),24,.80);x=lp(400,226,k)-60;y=lp(250,336-2*math.sin(t*2),k)-135;A[0,2]+=x;A[1,2]+=y;aa=cv2.warpAffine(FRI,A,(W,H),flags=0);mm=cv2.warpAffine(HND['m'].astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(mm,(8,-4),(0,1))&~mm;shade(im,s,.5);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,8,14);im[mm]=aa[mm]
def _carton():
    h,w=112,214;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),np.uint8);F=np.array([(8,26),(178,26),(178,106),(8,106)]);T=np.array([(8,26),(28,6),(200,6),(178,26)]);R=np.array([(178,26),(200,6),(200,84),(178,106)]);yy,xx=np.mgrid[0:h,0:w];b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];n=noise(h,w,2,4)
    for P,p,v in((F,'8a9aa8 b4c2cc d6e0e4 eef4f4 fcfefc ffffff',.70),(T,'b4c2cc d6e0e4 eef4f4 ffffff',.85),(R,'3a4a5e 566a80 7a90a4 9cb0c0 bccad4',.45)):
        k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[P],1);k=k>0;q=hx(p)[np.clip(np.floor(np.clip(v+.05*n-.0009*(yy-26),0,.99)*len(hx(p))+b*.6),0,len(hx(p))-1).astype(int)];a[k]=q[k];m|=k.astype(np.uint8)
    a[36:40,8:178]=(30,150,150);a[92:100,8:178]=(30,150,150);a[92:94,8:178]=(120,220,210);I=Image.fromarray(a);d=ImageDraw.Draw(I);d.fontmode='1';f=VT(32);t_='VARENICLINE';x0=int(8+(170-d.textlength(t_,font=f))/2);d.text((x0,48),t_,font=f,fill=(18,40,70));d.line([(178,26),(178,106)],fill=(255,255,255));
    for P in(F,T,R):d.polygon([tuple(map(int,q)) for q in P],outline=(16,20,34))
    a=np.array(I);return a,m>0
CART=_carton()
def _blister(n=5,r=2,gum=False):
    s=34;h,w=r*s+12,n*s+12;yy,xx=np.mgrid[0:h,0:w].astype(float);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];v=.56+.10*np.sin((xx+yy)*.16)+.04*noise(h,w,1,4);a=ramp_(np.clip(v,0,.99),hx('5a6a80 7e90a4 a4b4c2 c6d2da e4ecf0 ffffff'),yy.astype(int),xx.astype(int)).astype(np.uint8)
    for j in range(r):
        for i in range(n):
            cx,cy=6+s*(i+.5),6+s*(j+.5);rx,ry=(13,9.5) if not gum else (12.5,11);p=4 if gum else 2;g=np.abs((xx-cx)/rx)**p+np.abs((yy-cy)/ry)**p;a[g<1.5]=(70,84,104);a[(g<1.45)&(yy<cy)&(g>1.05)]=(236,244,250);l=np.clip(.62-.025*(xx-cx)-.035*(yy-cy),0,.99);c=ramp_(l,hx('5a82b0 86acd2 b4d2ea dceefa ffffff') if not gum else hx('8a9a86 b2c2a8 d6e2ca f0f6e6 ffffff'),yy.astype(int),xx.astype(int));k=g<1;a[k]=c[k]
            if gum:a[(np.abs(xx-cx)<9)&(np.abs(yy-cy)<.8)&k]=(140,156,134)
    m=np.ones((h,w),bool);a[:1]=a[-1:]=(16,20,34);a[:,:1]=a[:,-1:]=(16,20,34);return a,m
BLI,GUM=_blister(5,2),_blister(3,2,True)
ARM=pk('arm')
def _armbg():
    im=ramp(np.clip(.42+.08*n20+.25*np.exp(-((X-60)**2+(Y-200)**2)/30000),0,.99),hx('2a1a4a 5a2a62 96406a d8685a f8a058 ffd68a'),.9).astype(np.uint8);a,m=ARM['im'].copy(),ARM['m'];P=ARM['P'].astype(float)
    y=P[...,1];cu=.435+.10*(np.abs(P[...,0])-.2)+.004*np.sin(P[...,2]*60)
    for q in(.022,.034,.047):e=m&(np.abs(y-cu-q)<.0012);a[e]=(12,26,50);e=m&(np.abs(y-cu-q+.0024)<.0012);a[e]=np.minimum(255,a[e].astype(int)+40).astype(np.uint8)
    s=np.roll(m,(8,10),(0,1))&~m;shade(im,s,.55);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,6,14);im[m]=a[m];return im
ARMI=_armbg()
def patch(im,x,y,k,t,ang=8,s=54):
    """k 0 floating .. 1 stuck"""
    c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang));z=1+.35*(1-k);sx=8+24*(1-k)
    def m_(dx,dy,q):u=((X-x-dx)*c+(Y-y-dy)*s_)/(q*z);w=(-(X-x-dx)*s_+(Y-y-dy)*c)/(q*z);return np.abs(u)**5+np.abs(w)**5,u,w
    g,_,_=m_(sx*.4,sx*.6,s/2);shade(im,(g<1)&(TL<.9),.6);g,u,w=m_(0,0,s/2);k_=g<1;v=.58-.13*u-.16*w+.05*n1+.03*np.sin(u*40)*np.sin(w*40);im[g<1.18]=(60,28,20);im[k_]=ramp(np.clip(v,0,.99),hx('9a6448 bc8460 d6a47e ecc6a0 fae2c4 fff4e2'),.7)[k_];e=k_&(g>.80);im[e]=np.minimum(255,im[e].astype(int)+22).astype(np.uint8);g2,_,_=m_(0,0,s*.36);im[(g2<1)&(g2>.86)]=(190,134,98)
# ------------------------------------------------ the score: a running clock and the repair bar
def hud(v,t,txt_,turn,rep,up=1.,scar=0.,run=False,spin=0.):
    x,y,w,h=10,int(lp(-60,24,up)),250,52
    if y<-50:return
    a=lambda q:max(0,q);v[a(y+3):a(y+h+3),x+3:x+w+3]=(6,6,10);v[a(y-2):a(y+h+2),x-2:x+w+2]=(16,14,26);v[a(y):a(y+h),x:x+w]=(12,24,38);v[a(y):a(y+2),x:x+w]=(70,240,170)
    if y<20:return
    cx,cy=x+27,y+27
    for r,c in((22,(8,8,16)),(21,(176,130,60)),(19,(250,216,130)),(17,(70,40,30)),(16,(250,244,226))):cv2.circle(v,(cx,cy),r,c,-1)
    for i in range(12):g=i*math.pi/6;cv2.line(v,(int(round(cx+14*math.sin(g))),int(round(cy-14*math.cos(g)))),(int(round(cx+(12 if i%3 else 10)*math.sin(g))),int(round(cy-(12 if i%3 else 10)*math.cos(g)))),(40,26,40),1)
    if run:
        for j in range(4):
            g=(turn-spin*.05*j)*2*math.pi;cv2.line(v,(cx,cy),(int(round(cx+12*math.sin(g))),int(round(cy-12*math.cos(g)))),[(214,40,50),(232,120,110),(240,170,150),(246,206,184)][j],2 if j==0 else 1)
    else:g=turn*2*math.pi;cv2.line(v,(cx,cy),(int(round(cx+12*math.sin(g))),int(round(cy-12*math.cos(g)))),(214,40,50),2)
    cv2.circle(v,(cx,cy),2,(30,18,30),-1);txt(v,(x+56,y+17),txt_,VT(32),(255,246,214),'lm');txt(v,(x+w-7,y+9),'SINCE HE QUIT',SK,(150,200,200),'ra');txt(v,(x+56,y+37),'REPAIR',SK,(150,200,200))
    n=14;f=rep*n
    for i in range(n):
        x0=x+100+i*10;yy=y+36
        if scar>0 and i>=n-3:c=(150,142,152) if (scar<1 and int(t*8)%2) else (104,98,110)
        elif i<int(f):c=(70,240,170)
        elif i<f and int(t*8)%2:c=(40,130,104)
        else:c=(26,46,60)
        v[yy:yy+10,x0:x0+8]=c;v[yy:yy+2,x0:x0+8]=np.minimum(255,np.array(c)+50)
