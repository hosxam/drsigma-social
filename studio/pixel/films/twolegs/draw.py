"""pictures of this film: the two-man stage, one leg see-through, the narrow artery, the scales, the door"""
from reuse import *
import reuse,pickle
S=use('scen',("hx('062c34 0c4a52 167078 28989a 50bcb4 8adacc c4f2e4'),.8);im[m]=q[m]","hx('3c4668 66749a 929fc0 bcc6de dde3f0 f2f5fb ffffff'),.8);zz=np.abs(f-.5)<.11;q[zz]=ramp(np.clip(v,0,.99),hx('0c1a5a 1a3490 2c56c8 4c80e8 88b0f8 c4dcff'),.8)[zz];im[m]=q[m]"))
from scen import *
from kit import *
_b=sys.modules['scen']._b
PK_=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
T,MM,FF,PR,PT,ROLL,ARM=[PK_(n) for n in('T','M','F','P','pts','roll','arm')]
DB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
BLUW='0a1638 14285c 224488 3a68b4 6498d8 a4ccf4';WINW='22061a 460e2c 721c40 9c3452 c45c6c eaa09c';YLW='4a2408 8a4c0c c8841c f0b83c fcdc7c fff4c8'
def wall(im,pal,k,gx,gy):
    v=.50+.05*N3+.02*N1-.05*(np.sin(X_*.42)>.93)+.30*np.exp(-((X_-gx)**2+(Y_-gy)**2)/16000)-.10*(Y_>250);im[k]=ramp(np.clip(v,0,.99),hx(pal),.9)[k]
def stool(im,y0,x0=-5,x1=305):
    k=(Y_>=y0)&(Y_<y0+44)&(X_>x0)&(X_<x1);v=.86-.014*(Y_-y0)+.05*N2+.03*N1-.22*(np.abs((X_-150)%62-31)<1.2);im[k]=ramp(np.clip(v,0,.99),hx(YLW),.9)[k];im[y0-2:y0+1,max(0,x0):x1]=(255,246,206);im[y0+43:y0+47,max(0,x0):x1]=(40,18,10)
def _stage():
    im=np.zeros((H,W,3),np.uint8);wall(im,BLUW,X_<150,60,150);wall(im,WINW,X_>=150,240,150);im[:,148:152]=(246,236,214);im[:,147]=im[:,152]=(18,14,28)
    k=(Y_>=300)&(Y_<312);im[k&(X_<148)]=(180,206,240);im[k&(X_>151)]=(240,196,190);im[312:314,:148]=(14,20,48);im[312:314,152:]=(40,8,24);stool(im,FT-14);k=Y_>=FT+33;im[k]=ramp(np.clip(.5+.05*N1+.05*N3-.001*(Y_-FT),0,.99),hx('140c1c 2a1c34 463250 665070 8c7898'),.9)[k];return im
FT=356                       # sole level on the stage
def solo(pal,gx=150):
    im=np.zeros((H,W,3),np.uint8);wall(im,pal,X_>=0,gx,200);return im
STG=_stage();SOB=solo(BLUW);SOW=solo(WINW)
INB=ink((150,300,190),'050a1e 0a1434 122250 1c3470 2c4c94');INR=ink((150,300,190),'14040e 280a1c 42122c 601e3c 80304c')
def flip(d):return {k:(v[:,::-1] if isinstance(v,np.ndarray) else v) for k,v in d.items()}
def tint(a,toe,g):
    """toes: g 0 pink and warm .. 1 grey"""
    h,w=toe.shape;f=toe.astype(float)/255*g;q=np.round((f+(DB(h,w)-.5)*.22)*5)/5;q=np.clip(q,0,1)[...,None];l=(a.astype(float)@[.3,.59,.11])[...,None];return np.clip(a*(1-q)+(l*.72*np.array([.92,.96,1.12])+44)*q,0,255).astype(np.uint8)
def sore(a,d,s,br=0.):
    if br>0:
        b=d['br'].astype(float)/255*br+(DB(*d['br'].shape)-.5)*.4;k=b>.42;a[k]=(a[k]*np.array([.80,.68,.66])).astype(np.uint8)
    if s<=.05:return
    u=d['ul'].astype(float)/s;h,w=u.shape;n=np.pad(N1,((0,0),(0,0)))[:h,:w]
    k=u<1.30;a[k]=(a[k]*.62).astype(np.uint8);k=u<1.12;a[k]=(150,70,66);k=u<.95;v=.66-.28*u+.14*n;p=hx('c87a72 e09a8a eeb4a0 f8ccba fde2d4');a[k]=p[np.clip((v*5).astype(int),0,4)][k].astype(np.uint8)
def man(im,d,who,x,y,grey=0.,so=1.,br=0.,dress=0.,mir=None,m=None):
    """who 1 green trousers, 2 purple; man 1 is drawn mirrored"""
    a=(d['im'] if who==1 else d['im2']).copy();a=tint(a,d['toe'],grey) if grey>.02 else a;sore(a,d,so,br)
    if dress>0:
        r=d['dr'];k=r<1.02*dress;a[k]=ramp(np.clip(.84+.05*np.sin(X_*1.5)*np.sin(Y_*1.5),0,.99),hx('8890a8 b4bcd2 dce2ec f6f8fc ffffff'),.6)[:r.shape[0],:r.shape[1]][k];k=(r>=1.02*dress)&(r<1.14*dress);a[k]=(70,50,60)
    q=dict(im=a,m=d['m'] if m is None else m)
    if (who==1) if mir is None else mir:q=flip(q)
    paste(im,q,x,y)
def see(im,sil,ins,mir,x=0,y=0,tone=(150,140,232)):
    """see-through leg"""
    s,i=(flip(sil),flip(ins)) if mir else (sil,ins);h,w=s['m'].shape;c=im[y:y+h,x:x+w] if (h,w)!=(H,W) else im
    hh,ww=c.shape[:2];sm,nz=s['m'][:hh,:ww],s['nz'][:hh,:ww];D=DB(hh,ww);k=sm&(D<.62);c[k]=np.clip(c[k]*.66+np.array([24,18,44]),0,255).astype(np.uint8);b=i['m'][:hh,:ww];c[b]=i['im'][:hh,:ww][b]
    f=np.clip(1-nz.astype(float),0,1)**1.3;lv=np.round((f*1.25+(D-.5)*.25)*5)/5;k=sm&(lv>.2);c[k]=np.clip(c[k]*(1-.6*lv[k][:,None])+np.array(tone)*lv[k][:,None]*.95,0,255).astype(np.uint8);e=(cv2.dilate(sm.astype(np.uint8),np.ones((3,3)))>0)&~sm;c[e]=(236,228,255)
def P2(cam,n,mir,x=0,y=0):
    p=PT[cam][n].copy();w={'T':150,'M':300,'F':300}[cam]
    if mir:p[:,0]=w-1-p[:,0]
    return p+[x,y]
def tube(im,P,cols,k0=0.,k1=1.):
    n=len(P);q=np.round(P[int(n*k0):max(int(n*k0)+2,int(n*k1))]).astype(np.int32)
    for w,c in cols:cv2.polylines(im,[q],False,c,w)
BLD=((9,(20,6,40)),(6,(120,24,92)),(2,(206,70,140)))
def cells(im,P,t,n,sp,red,k0=0.,k1=1.,r=3,seed=0):
    """cells along a vessel path; sp share of the path per second, sign = direction in list order"""
    for i in range(n):
        q=(i/n+t*sp+.013*((i*7+seed)%5))%1
        if k0<=q<=k1:
            x,y=P[int(q*(len(P)-1))];x,y=int(round(x)),int(round(y));cv2.circle(im,(x,y),r,(36,4,20),-1);cv2.circle(im,(x,y),r-1,(238,54,56) if red else (196,60,140),-1);im[min(H-1,max(0,y-1)),min(W-1,max(0,x-1))]=(255,206,200)
# ---------------------------------------------------------------- the narrow artery, standing up : blood comes down from the top
_yy=np.arange(1200)[:,None]*1.
def _acoat():
    o=[]
    for sd in(0,1):
        d=np.arange(60)[None]*1.;s=_yy+0*d;dd=d+0*s;n=noise(1200,60,2,61+sd);v=.50+.26*np.sin(dd*1.15+1.8*np.sin(s*.05+sd)+2*n)+.06*n-.004*dd;im=ramp2(v,'2c0612 5c1222 90222e bc403e e06a58 f8a084 ffd2b4',s,dd);c=ramp2(v+.12,'4a4238 7c7260 aea48a d4ccb0 eee8d2 fffbec ffffff',s,dd);
        for a in(im,c):a[:,:2]=(255,222,206);a[np.abs(dd-2.5)<.6]=(60,10,22);a[(dd>27)&(dd<30)]=(24,4,14)
        o.append((im,c))
    return o
AC=_acoat();PLQ=art.cells(1200,W,13,11,hx('7a4a10 b07a1c d8a838 f2d06c fcecac fffbe0'),(90,44,20),6,lw=1.4)[0]
CH_=art.cells(1200,W,11,9,hx('6a6a72 94949a bcbcc0 dcdcdc f4f4f0 ffffff'),(80,78,92),7,lw=1.3)[0]
def ahw(y):return 15+5*np.sin(y/37.)+4*np.sin(y/83.+1)-6*np.exp(-((y-560)/60.)**2)-4*np.exp(-((y-820)/50.)**2)
def artery(t,Y0,sq=0.,stiff=0.,flow=1.,n=16,band=0.,cuff=0.):
    """sq 0 trickle .. 1 shut. stiff: chalk wall that will not give"""
    yw=(np.arange(H)+int(Y0))[:,None]*1.;R=58*(1-.34*sq*(1-stiff))+2*np.sin(yw/47.);hw=ahw(yw)*(1-.99*sq) if not stiff else 26+3*np.sin(yw/50.);xx=(X_-150);a=np.abs(xx);y=np.clip(yw.astype(int),0,1199)+0*X_.astype(int);d=a-R;L=xx<0
    di=np.clip(d,0,59).astype(int);j=1 if stiff else 0;im=np.where(L[...,None],AC[0][j][y,di],AC[1][j][y,di]);m=d>=30;dm=np.clip(d-3,27,189).astype(int);mu=np.where(L[...,None],TL[y,dm],TR[y,dm]);im[m]=mu[m]
    k=d<0;src=(CH_ if stiff else PLQ);xs=np.clip((150+np.sign(xx)*(a*58/R)).astype(int),0,W-1);im[k]=src[y,xs][k];k=np.abs(a-hw)<2;im[k&(d<0)]=(255,226,200);lu=a<hw-1.5;v=np.clip(.72-.5*(a/np.maximum(hw,1))**2+.05*N2,0,.99);im[lu]=ramp(v,hx('1c0408 3c0812 64101e 8c1c2a'),.9)[lu]
    for i in range(n):
        q=(i/n+t*.20*flow)%1;yy=q*(H+40)-20;w=float(ahw(yy+Y0))*(1-.99*sq) if not stiff else 24
        if w>6:M.spr(im,RB[0][int(i+t*2.4)%8],150+((i*37)%11/5.5-1)*max(0,w-10),yy)
        elif sq>.6 and i<5:M.spr(im,RB[0][int(i+t)%8],150+(i-2)*4,26+8*(i%2)+4*math.sin(t*3+i))
    if band>0:bandedge(im,band,int(Y0),t)
    if cuff>0:
        for sd in(-1,1):
            q=(X_ if sd<0 else W-1-X_);e=44+16*cuff-((Y_-260)/150.)**4*40;m=q<e;im[m]=ramp(np.clip(.50+.30*np.sin((e-q)*.10)+.05*N1+.06*np.sin(Y_*.4),0,.99),hx('140a24 2a1844 44286a 623e90 8460b2 ac8cd2 d8c4ee'),.8)[m];g=np.abs(q-e)<1.4;im[g]=(16,8,26)
    return im
# ---------------------------------------------------------------- brass scales comparing the two pressures
BRS_='2a1406 5a3208 94601a c8923a ecc468 fbe8a8 fffbe0'
def rod(im,a,b,w,pal=BRS_):
    """shaded metal rod"""
    p=hx(pal);a=np.array(a,float);b=np.array(b,float);u=(b-a)/(np.linalg.norm(b-a)+1e-6);n=np.array([-u[1],u[0]]);n=n if n[1]<0 or (n[1]==0 and n[0]<0) else -n
    cv2.line(im,tuple(np.round(a).astype(int).tolist()),tuple(np.round(b).astype(int).tolist()),(26,10,14),int(w+4))
    for f,i in((-.36,1),(-.2,2),(0,3),(.16,4),(.28,5)):q=n*w*f;cv2.line(im,tuple(np.round(a+q).astype(int).tolist()),tuple(np.round(b+q).astype(int).tolist()),tuple(int(e) for e in p[i]),max(1,int(w*.34)))
def scales(t,ank,wob=0.):
    """ank: ankle pressure as a share of the arm's, drawn as weights (arm = 10)"""
    im=SCB.copy();tl=math.radians(19)*np.clip((1-ank)*1.6,0,1)+wob;px,py=150,136
    rod(im,(150,136),(150,404),12);k=np.hypot((X_-150)/62,(Y_-410)/15)<1;im[k]=ramp(np.clip(.8-.006*(X_-90)+.02*N1,0,.99),hx(BRS_),.8)[k];cv2.ellipse(im,(150,410),(62,15),0,0,360,(26,10,14),2)
    L=(150-78*math.cos(tl),py-78*math.sin(tl));R=(150+78*math.cos(tl),py+78*math.sin(tl));rod(im,L,R,9);cv2.circle(im,(px,py),13,(26,10,14),-1);_b(im,px,py,11,hx(BRS_),(26,10,14))
    for (x,y),n,c,s in((L,ank*10,(72,206,150),1),(R,10,(92,164,250),2)):
        x,yb=int(round(x)),int(round(y))+140
        for dx in(-35,35):cv2.line(im,(x,int(y)),(x+dx,yb),(26,10,14),3);cv2.line(im,(x,int(y)),(x+dx,yb),(240,206,120),1)
        _b(im,x,int(y),6,hx(BRS_),(26,10,14));k=(np.abs(X_-x)<39)&(Y_>=yb)&(Y_<yb+14*np.sqrt(np.clip(1-((X_-x)/39)**2,0,1))+2);im[k]=ramp(np.clip(.85-.05*(Y_-yb)-.004*(X_-x),0,.99),hx(BRS_),.8)[k];cv2.line(im,(x-39,yb),(x+39,yb),(26,10,14),3);cv2.line(im,(x-38,yb-1),(x+38,yb-1),(255,236,170),1)
        nn=int(math.floor(n+1e-6));col=np.array(c)
        for i in range(nn):
            q=yb-3-(i+1)*11;im[q:q+10,x-23:x+24]=col*.35;im[q+1:q+9,x-22:x+23]=col;im[q+1:q+3,x-22:x+23]=np.minimum(255,col+60);im[q+7:q+9,x-22:x+23]=col*.7
    return im,L,R
SCB=solo('06201e 0c3a36 165a52 2a8072 54aa92 a0dcbc',150);k=Y_>=412;SCB[k]=ramp(np.clip(.6-.004*(Y_-412)+.05*N1+.05*NH,0,.99),hx('1c0c10 3c1c1c 643428 94583a c08a5a e8c08c'),.9)[k];SCB[410:413]=(250,226,180)
# ---------------------------------------------------------------- the vascular team's door
def seat(im,x,y):
    """the thigh in the same purple trousers, going back to the chair, and the seat under it"""
    kx,ky=x+52,y+84;k=(X_<kx)&(np.abs(Y_-ky-5-(X_-kx)*.10)<44+3*np.sin(X_*.13));u=(Y_-ky+(X_-kx)*-.10)/44;v=np.clip(.68-.42*u-.18*u*u+.05*N1+.05*np.sin(X_*.23+2*N2),0,.99);im[(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k]=(20,3,10);im[k]=ramp(v,hx('140c30 241a54 382c7c 5044a4 6e64c4 968ede c2bcf0 eae6ff'),.9)[k]
    q=(X_<kx-24)&(Y_>ky+48)&(Y_<ky+66);im[q]=ramp(np.clip(.7-.03*(Y_-ky-48)+.04*N1,0,.99),hx('0a0e16 1c2434 34405a 566884 8898b0'),.8)[q];im[(X_<kx-23)&(np.abs(Y_-ky-48)<1.2)]=(10,8,18)
def door(t,op,lx,roll):
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.62+.04*N3+.02*N1-.0009*np.abs(X_-150)*1.4,0,.99),hx('1a2c34 34525a 5a8084 88b0ac bcdccf f0faee'),.9);k=Y_>=374;im[k]=ramp(np.clip(.5+.0016*(Y_-372)+.03*N1+.10*np.exp(-((X_-150)/50)**2),0,.99),hx('1c2430 343f52 56647c 8090a6 b0bece e0eaf0'),.9)[k];im[366:372]=(40,60,70)
    x0,x1,y0,y1=96,292,146,372;im[y0-10:y1,x0-10:x1+11]=(24,34,44);im[y0-8:y1,x0-8:x1+9]=(206,220,224);im[y0:y1,x0:x1+1]=ramp(np.clip(.60+.4*np.exp(-((X_-194)**2+(Y_-230)**2)/9000),0,.99),hx('8a4a14 c88428 f0bc58 fde6a4 fffbe4'),.8)[y0:y1,x0:x1+1]
    # the lit room behind: a blood-flow scanner with a pulsing trace
    q=(np.abs(X_-194)<50)&(np.abs(Y_-222)<40);im[(np.abs(X_-194)<56)&(np.abs(Y_-222)<46)]=(24,26,44);im[(np.abs(X_-194)<53)&(np.abs(Y_-222)<43)]=(196,206,222);im[q]=(10,12,26);k=q&(np.abs(Y_-212-.18*(X_-194)-4*np.sin(X_*.08))<11);im[k]=ramp(np.clip(.35+.55*np.sin(X_*.16-t*9)**2+.1*N1,0,.99),hx('4a0812 981a20 dc4030 fc9048 ffe08c'),.8)[k];P=[(146+i,int(254-15*max(0,math.sin((i*.13)-t*7))**6)) for i in range(97)];cv2.polylines(im,[np.array(P,np.int32)],False,(110,240,180),1)
    rod(im,(194,266),(194,346),9,'141a28 34405a 667894 a2b2c6 dce6ee ffffff ffffff');im[300:316,150:239]=(24,26,44);im[302:314,152:237]=(206,216,230);im[304:306,154:235]=(255,255,255)
    for i in range(7):im[308:312,158+i*11:165+i*11]=[(90,130,220),(70,200,150),(240,180,60)][i%3]
    im[344:350,160:229]=(24,26,44)
    for sd in(-1,1):         # leaves swing away: they get narrower
        w=int(98*(1-.80*op));a=(x0 if sd<0 else x1-w);q=slice(y0,y1),slice(a,a+w);u=(X_[q]-a)/max(1,w);u=u if sd<0 else 1-u;v=.62-.12*u+.03*N1[q]-.25*(u>.96)-.3*(u<.03);im[q]=ramp(np.clip(v-.15*op,0,.99),hx('3a1024 6a1c3c a03454 cc5c70 ee98a0 fcd4d0'),.8)
        cx=a+w*(.60 if sd<0 else .40);wx=max(2,int(27*(1-.8*op)));g=(np.hypot((X_-cx)/wx,(Y_-234)/36)<1)&(X_>=a)&(X_<a+w);
        if op<.9:im[(np.hypot((X_-cx)/(wx+4),(Y_-234)/40)<1)&(X_>=a)&(X_<a+w)]=(30,20,34);im[g]=ramp(np.clip(.66+.20*(((X_+Y_)%60)<16),0,.99),hx('8a5a20 c88c34 f0c468 fdeab0 ffffff'),.8)[g]
        im[y0+140:y0+152,a+3:a+w-3]=(212,220,228);im[y0+140:y0+142,a+3:a+w-3]=(255,255,255);im[y1-26:y1-3,a+2:a+w-2]=(176,188,200)
    im[y0:y1,193:196]=(24,16,28) if op<.05 else im[y0:y1,193:196]
    im[102:134,101:288]=(16,26,60);im[104:132,103:286]=(28,60,140);txt(im,(194,119),'VASCULAR TEAM',VT(32),(255,250,236),'mm')
    # wheelchair: rear wheel, footplate, the leg resting on it, no bandage
    wx,wy=lx-48,412;shadow(im,lx+20,478,120,10,.6)
    for r,c in((66,(16,18,28)),(62,(52,58,74)),(57,(16,18,28)),(54,(170,182,200)),(51,(16,18,28))):
        cv2.circle(im,(int(wx),wy),r,c,3)
    for i in range(12):an=roll+i*math.pi/6;cv2.line(im,(int(wx),wy),(int(wx+51*math.cos(an)),int(wy+51*math.sin(an))),(150,162,184),1)
    cv2.circle(im,(int(wx),wy),7,(210,218,230),-1);rod(im,(wx+8,wy-60),(lx+44,wy+44),6,'141a28 34405a 667894 a2b2c6 dce6ee ffffff ffffff');seat(im,int(lx-10),int(wy+44-335));mk=T['leg']['m']&~((np.mgrid[0:430,0:150][0]<78)&(np.hypot(np.mgrid[0:430,0:150][1]-52,(np.mgrid[0:430,0:150][0]-84)*1.0)>46));man(im,T['leg'],2,int(lx-10),int(wy+44-335),.55,0,0,1.,mir=False,m=mk);rod(im,(lx+20,wy+49),(lx+142,wy+49),9,'141a28 34405a 667894 a2b2c6 dce6ee ffffff ffffff');cv2.circle(im,(int(lx+30),wy+60),9,(16,18,28),-1);cv2.circle(im,(int(lx+30),wy+60),5,(150,160,180),-1)
    return im
