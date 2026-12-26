"""He breathed in chlorine. The loud cough is the throat; the quiet danger drips into the air sacs hours later."""
import sys;sys.path[:0]=['/home/claude/px/vid/loudcough','/home/claude/px']
from kit import *
import kit,os
from scipy.ndimage import gaussian_filter as _gf
from scipy.spatial import cKDTree
os.chdir('/home/claude/px');ME='/home/claude/px/vid/loudcough/'
C,DUR=cues('loudcough',dict(ward=('the wheeze',0,-.06),why=('so why',0,-.06),he=('he cleans',0,-.08),two=('this morning',0,-.10),cloud=('a yellow',0,-.10),out=('he stumbled',0,-.08),eyes=('eyes streaming',0,-.10),right=('they did',0,-.10),fresh=('fresh air',0,-.05),oxy=('then oxygen',0,-.08),wat=('and water',0,-.05),joke=('two hours',0,-.10),fine=('hes joking',0,-.06),but=('but follow',0,-.10),cl=('when chlorine',0,-.12),acid=('it makes',0,-.05),thr=('his throat',0,-.10),burn=('so it',0,-.05),cough=('and he',0,-.05),loud=('that was',0,-.05),some=('some of',0,-.10),sacs=('down to',0,-.10),wall=('a burned',0,-.08),sting=('doesnt sting',0,-.05),leak=('it leaks',0,.12),d1=('a drop',0,-.02),d2=('then another',0,-.02),now=('and now',0,-.08),cross=('has to',0,-.05),hours=('that can',0,-.10),day=('up to',0,-.05),xr=('and an',0,-.10),clean=('still look',0,-.05),anti=('theres no',0,-.10),prot=('what protects',0,-.10),some1=('someone watching',0,-.08),br=('his breathing',0,-.10),ox2=('and his',0,-.06),night=('through the',0,-.08),home=('he goes',0,-.10),well=('stayed well',0,-.10),noisy=('the cough',0,-.10),wait=('theyre waiting',0,-.10),quiet=('the quiet',0,-.05)),tail=1.05)
c=C;END=DUR-.62
GAS=hx('1e2408 3c4a0c 647812 90a81c b8d02e dcec52 f2fa92 fdffd0');AQ=hx('0c3048 14506e 1e7898 34a2be 64c8d8 a4e6ea e2fcfa');ACD=hx('5a1404 9a2c06 d8560e fa8a22 ffc05a fff0b0');OXP=hx('0c2868 1c50a8 3c84dc 74b8f8 c4e8ff ffffff');RBCP=hx('3a0610 6d0f1c a81e2a d63f3f f07a66 ffb9a0')
INK=(14,8,20);GRN=(150,176,30);TEA=(24,150,140);RED_=(206,52,52);AMB=(232,150,40);BLU=(60,140,220)
TB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];BW=TB(H,W);BV=TB(VH,VW);cl8=lambda a:np.clip(a,0,255).astype(np.uint8)
def nz(h,w,s,sd=0):g=_gf(np.random.default_rng(sd).standard_normal((h,w)),s,mode='wrap');return g/g.std()
pk=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
DO,PLN,PO,CU,WA,WK,NF,GL,SA,CS_=[pk(n) for n in('door','plant','pool','cu','ward','walk','nface','glass','sac','case')];XR=pickle.load(open('/home/claude/px/vid/loudfilm/a/xrayv.pkl','rb'))['clear']
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED_,y=366):LB(v,t,a+.03,b-.04,s1,s2,ptr,acc,y)
def paste(im,s,m,x=0,y=0):
    h,w=m.shape;x,y=int(round(x)),int(round(y));a,b=max(0,-y),max(0,-x);e,f=min(h,im.shape[0]-y),min(w,im.shape[1]-x)
    if e>a and f>b:q=im[y+a:y+e,x+b:x+f];k=m[a:e,b:f];q[k]=s[a:e,b:f][k]
_BS={}
def ball(im,x,y,r,pal,ol=INK):
    k=(r,pal.tobytes())
    if k not in _BS:n=int(r+3);yy,xx=np.mgrid[-n:n+1,-n:n+1];d=np.hypot(xx,yy);v=np.clip(.62-.36*(xx+yy)/max(1,r)/1.4-.10*(d/r)**2,0,.99);a=pal[np.clip((v*len(pal)+TB(2*n+1,2*n+1)*.7).astype(int),0,len(pal)-1)].astype(np.uint8);a[d>r-.2]=ol;_BS[k]=(a,d<=r+.8)
    a,m=_BS[k];paste(im,a,m,x-m.shape[1]//2,y-m.shape[0]//2)
def pair(im,x,y,an,r,pal):
    for s in(-1,1):ball(im,x+s*r*.85*math.cos(an),y+s*r*.85*math.sin(an),r,pal)
_cn=[nz(H//2,W//2,s,i) for i,s in enumerate((9,4,2))];_hx,_hy=np.meshgrid(np.arange(W//2)*2.,np.arange(H//2)*2.)
def cloud(im,P,al=1.,t=0.,mask=None):
    """billowing yellow-green gas from soft puffs; one light from the upper left"""
    if not P:return
    F=np.zeros((H//2,W//2),np.float32)
    for x,y,r in P:F=np.maximum(F,1.15-np.hypot(_hx-x,_hy-y)/max(1,r)) if r>4 else F
    n=.22*np.roll(_cn[0],(int(-t*14),int(t*9)),(0,1))+.13*np.roll(_cn[1],(int(-t*22),int(-t*7)),(0,1))+.05*_cn[2];D=F+n*np.clip(F*3,0,1);S=_gf(np.clip(D,0,1.1),2.);gy,gx=np.gradient(S);v=.42+3.6*(gx+gy)*1.+.20*np.clip(D,0,1)+.12*n
    D=cv2.resize(D.astype(np.float32),(W,H));v=cv2.resize(v.astype(np.float32),(W,H));k=(BW<np.clip(D*2.3-.35,0,1)*al)
    if mask is not None:k&=mask
    im[k]=ramp(np.clip(v,0.02,.99),GAS,.95).astype(np.uint8)[k]
def steps(x,n):return int(cl(x,0,n-1))
# ---------------------------------------------------------------- score: oxygen bars and the 24 hour clock
def bars(t):return 10. if t<c['two'] else keys(t,[(c['oxy'],(6,)),(c['wat'],(10,)),(c['now'],(10,)),(c['cross']+.5,(8,)),(c['day']+.5,(5.6,)),(c['xr']-.05,(5.6,)),(c['xr'],(10,)),(99,(10,))])[0]
def hours(t):return keys(t,[(c['ward']-.01,(0,)),(c['ward'],(2,)),(c['two']-.01,(2,)),(c['two'],(0,)),(c['joke'],(0,)),(c['joke']+.45,(2,)),(c['but'],(2,)),(c['but']+.2,(0,)),(c['some'],(0,)),(c['now']+.4,(4,)),(c['hours'],(5,)),(c['day']+.55,(24,)),(c['xr'],(24,)),(c['xr']+.35,(2,)),(c['prot'],(2,)),(c['br'],(6,)),(c['night'],(10,)),(c['home'],(20,)),(c['home']+.45,(24,)),(99,(24,))])[0]
def hud(v,t,ox=True,plus=False):
    h=hours(t);y0,y1=24,64
    def box(x0,x1,col):v[y0+3:y1+3,x0+3:x1+3]=(8,6,12);v[y0:y1,x0:x1]=(18,26,30);v[y0:y0+2,x0:x1]=col
    if ox:
        b=bars(t);n=int(round(b));col=(98,226,150) if n>8 else (255,196,70) if n>6 else (255,120,84);box(12,148,col);txt(v,(19,31),'OXYGEN',SK,(206,222,214))
        for i in range(10):q=v[43:58,19+i*12:28+i*12];q[:]=col if i<n else (48,60,64);q[:2]=np.minimum(255,np.array(col)+46) if i<n else (60,74,78)
    box(156,258,(240,214,130));X0,Y0=177,45;cv2.circle(v,(X0,Y0),15,(50,58,62),-1);cv2.ellipse(v,(X0,Y0),(14,14),-90,0,360*min(1,h/24),(240,214,130),-1);cv2.circle(v,(X0,Y0),15,(8,6,12),1);a=2*math.pi*h/24-math.pi/2;cv2.line(v,(X0,Y0),(int(X0+13*math.cos(a)),int(Y0+13*math.sin(a))),(20,16,24),2)
    txt(v,(225,45),f'{int(h+.02)}'+('+' if plus else '')+'H',VT(32) if plus else VT(48),(250,240,214),'mm')
# ---------------------------------------------------------------- the pump-room door
def door(t,T,slam=False):
    b=DO['b'];i=(0 if T<.07 else 1 if T<.13 else 2 if T<.20 else 3) if not slam else (3 if T<.30 else 2 if T<.36 else 1 if T<.42 else 0);B=b[i];im=B['im'].copy();q=max(0,T-.05) if not slam else 1.4-T*.5;r=np.random.default_rng(4);P=[];F=[]
    if i or not slam:
        for j in range(20):
            a,sp,s,o=r.uniform(2.3,4.4),r.uniform(30,120),r.uniform(.6,1.2),r.uniform(0,.35);u=max(0,q-o*.6);g=1-math.exp(-u*2.6);(P if j%3 else F).append((166+math.cos(a)*sp*g*1.1+4*math.sin(t*2+j),250-130*(j/20-.35)*(1+.2*g)+math.sin(a)*sp*g*.7-26*u,(20+54*s*g)*min(1,u*7)))
    else:F=[]
    cloud(im,P,.95,t);k=T/.24 if not slam else 3+T/.30
    if T>.10 or slam:
        j=steps(k,5);s=DO['s'][j];m=s['m']&(s['z']>B['z']-.03);bob=1.5*math.sin(t*22) if j>2 else 0;yy=int(448-(4-j)*13);x_=int(np.nonzero(s['m'][-160:].any(0))[0].mean());kk=(((X_-x_)/52)**2+((Y_-yy+6)/8)**2<1)&(BW<.55)&(Y_>400);im[kk]=(im[kk]*.45).astype(np.uint8);paste(im,s['im'],m,0,bob)
    cloud(im,F[:2],.34,t);return im
def leakdoor(t):
    im=DO['b'][0]['im'].copy();cloud(im,[(94+7*math.sin(t*3+j*1.7),424-j*17-(t*20%17),19+6*math.sin(j*1.3+t*4)) for j in range(21)]+[(100+j*13,426+3*math.sin(j*2+t*5),17) for j in range(12)],.58,t);return im
# ---------------------------------------------------------------- pool, pump room, faces
_sky=ramp(np.clip(.98-Y_/520*.75+.03*nz(H,W,(5,40),2),0,.99),hx('f6f4d8 d8ecdc a8dce0 78c4dc 50a4cc 3482b4')[::-1],.95).astype(np.uint8);_ca=[nz(H,W,(3,7),31),nz(H,W,(4,9),32)]
def pool(t):
    q=t-c['he'];o=PO[(0,1,2,1)[int(q*3.1)%4]];im=o['im'].copy();im[o['sky']]=np.roll(_sky,int(t*3),1)[o['sky']];w=o['wat'];a=np.roll(_ca[0],(int(t*7),int(t*16)),(0,1));b=np.roll(_ca[1],(int(-t*5),int(-t*12)),(0,1));v=np.abs(a+b);L=im@np.array([.3,.5,.2])/255;k=w&(v<.20);im[k]=(222,250,246);k=w&(v>=.20)&(v<.42)&(BW<.6);im[k]=(120,222,226);k=w&(v>1.9);im[k]=(im[k]*.82).astype(np.uint8);return im
def plant(t):
    im=PLN['im'].copy();q=t-c['cloud'];r=np.random.default_rng(6);P=[]
    if q>0:
        for j in range(24):a,sp,o=r.uniform(0,6.28),r.uniform(20,170),r.uniform(0,.5);u=max(0,q-o);g=1-math.exp(-u*1.9);P.append((150+math.cos(a)*sp*g,372-70*g*r.uniform(.4,2.6)+math.sin(a)*sp*g*.6,(16+62*g*r.uniform(.6,1.2))*min(1,u*8)))
        cloud(im,P,.96,t)
    return im
_dk=ramp(np.clip(.34+.10*nz(H,W,30,41)+.04*nz(H,W,2,42)-.0004*(Y_-200),0,.99),hx('0c1408 1a2a0c 2e4412 48641a 6a8a26 92b038'),.95).astype(np.uint8)
def streaks(im,e,t,n=3,col=(190,236,246)):
    for s,(x,y) in enumerate(e):
        for j in range(n):
            u=(t*1.5+j/n+s*.3)%1;yy=y+7+70*u;xx=x+(-5 if s==0 else 5)*(.4+u)+2*math.sin(u*9);cv2.line(im,(int(xx),int(yy-9)),(int(xx),int(yy)),(108,170,196),3);cv2.line(im,(int(xx),int(yy-9)),(int(xx),int(yy)),col,1);im[int(yy)-1:int(yy)+1,int(xx)-1:int(xx)+1]=(255,255,255)
def eyes(t):
    q=t-c['eyes'];im=_dk.copy();cloud(im,[(40+j*62+9*math.sin(t+j),150+80*math.sin(j*2.2),78) for j in range(5)],.8,t);o=CU[1 if (q%.62)>.40 else 0];y=3*math.sin(t*19)*(1 if q<.3 else .4);paste(im,o['im'],o['m'],0,y);streaks(im,[(a,b+int(y)) for a,b in o['e']],t,4);cloud(im,[(20+14*math.sin(t),420,70),(290,120+10*math.sin(t*2),60),(280,440,64)],.55,t+3);return im
_out=_sky.copy();_k=Y_>322+3*np.sin(X_/13.);_out[_k]=ramp(np.clip(.55+.14*nz(H,W,4,51),0,.99),hx('0a2c1c 124428 1e6236 32844a 56a662'),.9).astype(np.uint8)[_k];cv2.circle(_out,(52,86),24,(255,250,214),-1)
def frond(im,x,y,a0,L,t,s=1):
    for i in range(40):
        u=i/40;a=a0+s*u*1.2+.04*math.sin(t*2+u*3);px=x+L*u*math.cos(a0+s*u*.6);py=y+L*u*math.sin(a0+s*u*.6)+30*u*u;l=40*math.sin(math.pi*min(1,u*.9+.1))
        for q in(-1,1):b=a+q*1.0;cv2.line(im,(int(px),int(py)),(int(px+l*math.cos(b)),int(py+l*math.sin(b)+l*.3)),(24,92,52) if q>0 else (52,140,72),2)
def outside(t):
    a=c['oxy'];im=_out.copy()
    for j,(x,y,g) in enumerate(((312,40,2.5),(318,30,2.0),(300,0,2.9))):frond(im,x,y,g,150,t+j)
    for i in range(7):
        u=(t*.55+i/7)%1;y=120+i*46;x=-60+420*u;l=int(46*math.sin(math.pi*u));cv2.line(im,(int(x),int(y+6*math.sin(u*6))),(int(x+l),int(y+6*math.sin(u*6+.6))),(240,252,250),2)
    q=t-c['wat'];wash=q>.12;i=(2 if (t%1.2)<.62 and t<c['fresh']+.35 else 3) if t<a+.12 else (5 if wash and (q%.8)<.62 else 4);o=CU[i];y=3*math.sin(t*3.4);paste(im,o['im'],o['m'],0,y)
    if a<t<a+.12:s=CU[4];d=(1-(t-a)/.12)*90;paste(im,s['im'],s['m']&(np.abs(X_-0)<0),0,d)
    if i>=4:
        m=o['m'];mx,my=o['e'][0][0]+26,o['e'][0][1]+72
        for j in range(5):u=(t*1.3+j/5)%1;k=(np.hypot(X_-mx-46*u-12,Y_-my+30*u)<5+9*u)&(BW<.5*(1-u));im[k]=cl8(im[k]*.4+np.array([236,252,248])*.6)
    if q>0:
        ex,ey=o['e'][1];ey+=int(y);bx,by=lp(330,ex+34,ss(q,0,.14)),lp(20,ey-92,ss(q,0,.14))
        if wash:
            for (tx,ty),w in((((ex),ey),7),):
                P=bez([(bx-6,by+20),(bx-22,by+30),(tx+4,ty-30),(tx,ty)],14).astype(np.int32)
                for l,cc in((w+4,(24,84,120)),(w,(120,206,232)),(2,(240,254,255))):cv2.polylines(im,[P],False,cc,l)
                r=np.random.default_rng(int(t*18))
                for _ in range(16):a_=r.uniform(-3.0,.0);d=r.uniform(4,30);cv2.circle(im,(int(tx+d*math.cos(a_)),int(ty+d*math.sin(a_)*.7)),int(r.integers(1,3)),(226,250,255),-1)
            for j,(dx,ph) in enumerate(((3,0),(9,.4),(-6,.7))):
                P=np.array([(ex+dx+j*2+3*math.sin(u*7+t*9+ph)+46*u,ey+4+120*u) for u in np.linspace(0,1,12)],np.int32);cv2.polylines(im,[P],False,(70,150,186),4);cv2.polylines(im,[P],False,(206,244,252),2)
        R=np.array([[math.cos(.9),-math.sin(.9)],[math.sin(.9),math.cos(.9)]]);f=lambda p:(np.array(p,float)@R.T+(bx,by)).astype(np.int32)
        bt=f([(-9,14),(9,14),(9,2),(22,-10),(22,-72),(-22,-72),(-22,-10),(-9,2)]);cv2.fillPoly(im,[bt],(196,226,236));cv2.fillPoly(im,[f([(-20,-44),(20,-20),(20,-10),(9,2),(9,12),(-9,12),(-9,2),(-20,-10)])],(110,196,226));cv2.polylines(im,[bt],True,INK,2);cv2.polylines(im,[f([(-15,-66),(-15,-14)])],False,(255,255,255),3)
    return im
# ---------------------------------------------------------------- the ward
def lcd(im,o,t,k=1.):
    g=np.zeros((78,124,3),np.uint8);g[:]=(8,28,30);txt(g,(6,5),'OXYGEN',SK,(150,220,196));b=int(round(bars(t)))
    for i in range(10):g[18:34,6+i*11:15+i*11]=(96,230,150) if i<b else (30,60,60)
    p=np.array([(x,60-int(11*math.sin(x*.10-t*2.4))) for x in range(5,120)],np.int32);cv2.polylines(g,[p],False,(110,214,250),2);A=cv2.getPerspectiveTransform(np.float32([[0,0],[124,0],[124,78],[0,78]]),o['lcd'].astype(np.float32));z=cv2.warpPerspective(g,A,(W,H),flags=0);im[o['mlcd']]=z[o['mlcd']]
def clockf(im,o,h):
    c0,u,r=o['clk'];u=u-c0;r=r-c0;f=lambda a,l:tuple(int(i) for i in c0+(u*math.cos(a)+r*math.sin(a))*l);cv2.line(im,tuple(int(i) for i in c0),f((h/12)*2*math.pi,.62),INK,3);cv2.line(im,tuple(int(i) for i in c0),f(h*2*math.pi,.92),INK,2)
    for i in range(12):q=f(i*math.pi/6,1.06);im[q[1]:q[1]+2,q[0]:q[0]+2]=(60,50,80)
def wd(k,i,t,L='day'):
    o=WA[k][i];im=o[L].copy();lcd(im,o,t);clockf(im,o,9+hours(t));return im,o
# ---------------------------------------------------------------- glass man
_gb=ramp(np.clip(.30+.30*np.exp(-(((X_-150)/130)**2+((Y_-250)/190)**2))+.05*nz(H,W,24,61),0,.99),hx('0c0a10 1a1412 2c2014 44321a 624a24 86682f'),.95).astype(np.uint8)
def _gman():
    im=_gb.copy();m=GL['m'];r=GL['rim'];v=np.clip(.10+.16*GL['sv']+.95*r,0,.99);im[m]=ramp(v,hx('1a1820 2a2a30 40423e 62644e 929068 c8c088 f4ecb8 fffbe4'),.95).astype(np.uint8)[m];im[GL['e']]=(236,222,160);return im
GM=_gman();TR=GL['tr'];_lm=GL['lung']['m'];_lb=[int(np.nonzero(_lm[:,x])[0].max()) for x in(92,208)]
BR=[[(150,TR[1][1]),(118,TR[1][1]+26),(98,TR[1][1]+44),(92,_lb[0]-26)],[(150,TR[1][1]),(184,TR[1][1]+24),(202,TR[1][1]+42),(208,_lb[1]-26)]]
PATH=bez([(150,170),(151,205),(150,TR[0][1]-20),(150,TR[0][1])],16);PATH=np.concatenate([PATH,np.linspace(TR[0],TR[1],16)])
def gman(t,reach,glow=0.,n=40,lun=.9):
    im=GM.copy();s=1+.012*math.sin(t*2.2)
    for k in('lung','tree','lar'):paste(im,(GL[k]['im']*lun).astype(np.uint8) if k=='lung' else GL[k]['im'],GL[k]['m'])
    if glow>0:
        x,y=TR[0][0],TR[0][1]-34;y+=22;d=np.hypot((X_-x)/20,(Y_-y)/34);k=(d<1.5)&GL['m']&(BW<glow*(1.4-d));im[k]=cl8(im[k]*.35+np.array([255,110,50])*.7)
    P=[]
    for i in range(n):
        u=((t*.8+i/n)%1)*reach;
        if u<1:p=PATH[steps(u*32,32)]
        else:b=bez(BR[i%2],24);p=b[steps((u-1)*24,24)]
        P.append((p[0]+3*math.sin(i*2.1+t*5),p[1],11 if u<1 else 9))
    cloud(im,P,.62,t);return im
def rings(v,x,y,t0,t,k=1.,r0=16):
    for j in range(3):
        q=t-t0-j*.11
        if 0<q<.62:
            R=int(r0+190*q*k);w=int((9 if r0<30 else 4)*(1-q/.62))+2
            for a0 in(-58,122):cv2.ellipse(v,(x,y),(R,int(R*.86)),0,a0,a0+116,INK,w+3);cv2.ellipse(v,(x,y),(R,int(R*.86)),0,a0,a0+116,(255,214,110) if j else (255,244,206),w)
# ---------------------------------------------------------------- the wet lining: chlorine + water = acid
YS=lambda t:262+4*np.sin(np.arange(W)/23.+t*2.1)+2*np.sin(np.arange(W)/9.-t*3)
def _squam():
    r=np.random.default_rng(8);P=[];y=292
    while y<560:
        s=np.interp(y,[292,360,470,540],[1.,.8,.5,.36]);wd_=np.interp(y,[292,400,520],[46,30,20]);hh=np.interp(y,[292,400,520],[9,15,20])
        for x in np.arange(-30,330,wd_):P.append((x+r.uniform(-.3,.3)*wd_+(int(y)%2)*wd_*.5,y+r.uniform(-2,2),wd_/hh))
        y+=hh
    P=np.array(P);asp=np.interp(Y_,[292,400,520],[5.1,2.0,1.0]);ys=np.interp(np.arange(H),[0,292,400,520],[0,292*4.2,292*4.2+108*3.0,292*4.2+108*3+120*1.25]);py=np.interp(P[:,1],np.arange(H),ys);T_=cKDTree(np.stack([P[:,0],py],1));Q=np.stack([X_.ravel(),ys[Y_.ravel().astype(int)]],1);d,i=T_.query(Q,2);e=((d[:,1]-d[:,0])/2).reshape(H,W);i=i[:,0].reshape(H,W);dx=X_-P[i,0];dy=(ys[Y_.astype(int)]-py[i])
    v=.44+.10*np.random.default_rng(1).standard_normal(len(P))[i]*.5+.20*np.clip(-(dx+dy)/60,-1,1)+.03*nz(H,W,1.2,7)-.0006*(Y_-292);im=ramp(np.clip(v,0,.99),hx('3a0c16 641a24 943036 c04e4a de7660 f4a282 ffceae ffeed8'),.9).astype(np.uint8);im[e<1.6]=(66,12,26);nu=np.hypot(dx/6.5,dy/7.)<1;im[nu]=ramp(np.clip(.6-.3*(dx+dy)/14,0,.99),hx('3a0c3a 5e1c58 8a3c7e b468a4'),.8).astype(np.uint8)[nu];return im
SQ=_squam();_ab=ramp(np.clip(.36+.10*nz(H,W,34,71)+.32*np.exp(-((Y_-250)/70.)**2)*.6+.03*nz(H,W,1.5,72),0,.99),hx('1a060e 32101a 54202a 7a3438 a04e48 c46e5c'),.95).astype(np.uint8);_r9=np.random.default_rng(9).uniform(0,1,(46,4))
def film_(t):
    a=c['cl'];im=_ab.copy();ys=YS(t);yf=292+3*np.sin(np.arange(W)/31.);tis=Y_>=yf[None];im[tis]=SQ[tis];w=(Y_>=ys[None])&~tis;v=.40+.012*(yf[None]-Y_)+.10*np.sin(X_/11+t*3+Y_*.2);im[w]=ramp(np.clip(v,0,.99),AQ,.95).astype(np.uint8)[w];k=np.abs(Y_-ys[None])<1.4;im[k]=(236,254,250)
    fr=.18 if t<c['acid']-.6 else .5
    for i,(p,q,r,s) in enumerate(_r9):
        t0=a-.55+i*.062;x=20+260*((i*.618+p*.1)%1);u=t-t0;fa=.52+.2*r
        if u<0:continue
        yy=ys[int(x)]
        if u<fa:y=lp(-30,yy,(u/fa)**1.2);pair(im,x+5*math.sin(u*8+i),y,u*6+i,8,GAS)
        elif u<fa+.35:
            g=(u-fa)/.35;cv2.ellipse(im,(int(x),int(yy)),(int(6+26*g),int(2+5*g)),0,0,360,(240,255,240),2)
            for s_ in(-1,1):ball(im,x+s_*16*g,yy-24*g*(1-g)*4*.6-2,3,AQ)
        if u>fa:
            g=u-fa;y=min(yf[int(x)]+3,yy+6+26*g)
            for s_ in(-1,0,1):ball(im,x+s_*(6+7*min(g,1)),y+2*math.sin(t*7+s_+i),5,ACD)
            b=ss(g,.35,1.2)
            if b>0:d=np.hypot((X_-x)/30,(Y_-yf[int(x)]-8)/26);k=tis&(BW<b*(1.05-d));im[k]=cl8(im[k]*.45+np.array([255,226,170])*.55);k=tis&(np.abs(d-.92*b)<.07)&(BW<.7);im[k]=(236,96,30)
    return im
_tn,_tn2=nz(400,400,(3,2),81),nz(400,400,(9,5),82)
def throat(t):
    """down the wet throat: rings of cartilage under a coral lining, burning where the gas has touched"""
    q=(t-c['thr'])*.30;cx=150+20*math.sin(q*5);cy=236+14*math.cos(q*4);z=np.full((H,W),4.)
    for _ in range(2):ex=cx+40*np.sin(z*.30+q*3)*(z/8);ey=cy-30*np.cos(z*.26+q*2)*(z/8);r=np.hypot(X_-ex,Y_-ey)+1e-3;z=np.clip(235/r,.8,16)
    a=np.arctan2(Y_-ey,X_-ex);s=z+q*17;rg=np.cos(s*4.2);i,j=(s*36).astype(int)%400,(a*63.6).astype(int)%400;T=_tn[i,j];T2=_tn2[i,j];f=np.clip(1.25-z/11,0,1);v=(.36+.17*rg*np.clip(1.6-z/6,0,1)+.05*T+.07*T2+.20*np.cos(a+2.2))*f**1.2+.03;im=ramp(np.clip(v,0,.99),hx('16050e 380c1a 641c2a 94363a be5a50 e08872 f6b89a ffe0c4'),.9).astype(np.uint8)
    g=(rg>.72)&(T2+.5*np.sin(a*5+t*2.2)>.75)&(np.sin(a+2.2)*0+np.cos(a+2.2)>-.35);k=g&(f>.3)&(BW<.75);im[k]=(206,236,238);b=ss(t,c['burn']-.05,c['cough']);k=(T2*.5+.5*np.sin(a*3+s*.8)>1.35-.85*b)&(f>.15);im[k]=ramp(np.clip(v+.22+.06*np.sin(t*9+s),0,.99),hx('5a1006 a02c0a e0601a fc9a3c ffd486 fff4cc'),.95).astype(np.uint8)[k];im[z>13.5]=(36,10,14)
    cloud(im,[(150+(60+34*math.sin(j*3))*math.cos(j*1.3+t*1.4),236+(70+30*math.cos(j*5))*math.sin(j*1.3+t*1.4),34) for j in range(12)],.5,t);return im
# ---------------------------------------------------------------- the little glass rooms
def _prep(s):
    I=s['id'];s['mk']={};s['rg']={}
    for i in np.unique(I[I>=0]):
        m=I==i
        if m.sum()<500:continue
        ys,xs=np.nonzero(m);y=s['F'][...,1][m];s['mk'][i]=(m,y.min(),y.max(),xs.mean(),ys.mean());cx,cy=xs.mean(),ys.mean();R=[]
        for a in np.linspace(0,2*math.pi,72,endpoint=False):
            r=np.arange(4,240);x_=np.clip((cx+r*math.cos(a)).astype(int),0,W-1);y_=np.clip((cy+r*math.sin(a)).astype(int),0,H-1);R.append(r[np.argmax(~m[y_,x_])] if (~m[y_,x_]).any() else 240)
        s['rg'][i]=np.array(R,float)
    return s
SW,SB=_prep(SA['w']),_prep(SA['b']);BIG=int(SB['id'][262,150]) if SB['id'][262,150]>=0 else int(SB['id'][240,140])
def edge_(s,i,a,off=0.):m,_,_,cx,cy=s['mk'][i];r=np.interp((a%(2*math.pi))/(2*math.pi)*72,np.arange(73),np.r_[s['rg'][i],s['rg'][i][:1]])+off;return cx+r*math.cos(a),cy+r*math.sin(a)
def water(im,s,i,f,t,amp=.004):
    """level seen as a cut face in front and a shining surface behind it"""
    if f<=0 or i not in s['mk']:return None
    m,y0,y1,cx,cy=s['mk'][i];L=y0+(y1-y0)*f;yf=s['F'][...,1]+amp*np.sin(X_*.16+t*4);b=m&(yf<L);k=m&(yf>=L)&(s['yb']<L);im[b]=cl8(im[b]*.34+ramp(np.clip(.66-(L-yf)*1.5+.05*np.sin(X_*.2+Y_*.13+t*2),0,.99),AQ,.95)[b]*.70)
    im[k]=cl8(im[k]*.22+ramp(np.clip(.70+.16*np.sin(X_*.13+t*3+Y_*.5),0,.99),AQ,.95)[k]*.80);e=m&(np.abs(yf-L)<1.1/s['ppm']);im[e]=(244,255,252);yy=np.nonzero(e.any(1))[0];return yy.mean() if len(yy) else None
def blood(im,s,t,rooms,sp=1.,r=3,n=15,dk=None):
    for i in rooms:
        if i not in s['mk']:continue
        for j in range(n):a=2*math.pi*(j/n)+t*.30*sp*(1 if i%2 else -1);x,y=edge_(s,i,a,(s.get('hw',7)));xi,yi=int(x),int(y);(0<=xi<W and 0<=yi<H and s['cut'][yi,xi]) and ball(im,x,y,r,RBCP,(40,4,14))
SB['hw']=8.;SW['hw']=4.
BRN=[(BIG,3.95,1.),(BIG,5.35,.85),(BIG,.35,.75)]
def burns(im,s,t,k):
    for i,a,z in BRN:
        x,y=edge_(s,i,a,-4);d=np.hypot((X_-x)/(24*z),(Y_-y)/(19*z))+.10*np.sin(X_*.3+Y_*.2);m=(d<k)&(BW<1.25-d*.6);im[m]=cl8(im[m]*.35+np.array([250,226,150])*.62);e=(np.abs(d-k)<.09)&(k>.1)&(BW<.7);im[e]=(222,150,84)
def fall(im,t0,t,yw,a=3.95,r=6):
    """a drop swells on the burned wall, falls, runs down the sloping floor into the pool"""
    x,y=edge_(SB,BIG,a,-2);x+=10 if a<4.7 else -8;m,_,_,cx,cy=SB['mk'][BIG];q=t-t0;yf=np.nonzero(m[:,int(x)])[0].max()-4;yl=min(yf,yw)
    if q<0:
        if q>-.5:ball(im,x,y+4+5*(1+q*2),max(2,int(r*(1+q*2))),AQ,(8,40,64))
        return
    tf=math.sqrt(max(.01,(yl-y-8)/520))
    if q<tf:yy=y+8+520*q*q;ball(im,x,yy,r,AQ,(8,40,64));cv2.line(im,(int(x),int(yy-r-9)),(int(x),int(yy-r-2)),(200,244,248),1);return
    u=q-tf
    if u<.25:
        for s_ in(-1,0,1):ball(im,x+s_*50*u,yl-6-90*u+360*u*u,3,AQ,(8,40,64))
    if yf<yw-2:
        xs=[X for X in range(int(min(x,cx)),int(max(x,cx))+1) if m[:,X].any()];yy=lambda X:min(yw,np.nonzero(m[:,X])[0].max()-3);k=cl(u/.32);X=int(lp(x,cx,k**1.3))
        if k<1:ball(im,X,yy(X),4,AQ,(8,40,64))
        u-=.30;x=lp(x,cx,.9)
    for d in(0,.12):
        if 0<u-d<.7:o=np.zeros((H,W),np.uint8);cv2.ellipse(o,(int(x),int(yw-3)),(int(6+80*(u-d)),int(2+13*(u-d))),0,0,360,1,2 if u<.35 else 1);im[(o>0)&m]=(240,255,252)
def lvl(t):return keys(t,[(c['leak'],(0,)),(c['d1']+.35,(.0,)),(c['d1']+.6,(.07,)),(c['d2']+.40,(.09,)),(c['d2']+.7,(.17,)),(c['now'],(.20,)),(c['cross']+.3,(.34,)),(99,(.40,))])[0]
def room(t,wat=None,oxy=0.,burn=1.,gas=0.,drops=()):
    im=SB['im'].copy();blood(im,SB,t,list(SB['mk'])[:9]);burns(im,SB,t,burn) if burn>0 else None;f=lvl(t) if wat is None else wat;yw=water(im,SB,BIG,f,t);m,_,_,cx,cy=SB['mk'][BIG];yb=yw if yw else edge_(SB,BIG,math.pi/2)[1]-3
    for t0,a in drops:fall(im,t0,t,yb,a)
    if gas>0:cloud(im,[(cx+60*math.cos(j*1.7+t*.9),cy-20+50*math.sin(j*2.3+t*1.1),24*gas) for j in range(6)],.62*gas,t,m)
    if oxy>0:
        r=np.random.default_rng(5)
        for j in range(22):
            wet=j%2==0;a=r.uniform(.9,2.3) if wet else (r.uniform(-.5,.35) if j%4==1 else r.uniform(2.8,3.7));T=3.2 if wet else 1.25;u=((t-c['now'])/T+r.random())%1;ex,ey=edge_(SB,BIG,a,0);sx,sy=cx+r.uniform(-34,34),cy-64+r.uniform(-16,16);ox,oy=edge_(SB,BIG,a,9)
            if wet:
                yw_=(yw or ey)-2;g=.18
                if u<g:x,y=lp(sx,ex*.5+sx*.5,u/g),lp(sy,yw_,u/g)
                elif u<.88:k=(u-g)/(.88-g);x,y=lp(ex*.5+sx*.5,ex,k)+4*math.sin(t*5+j),lp(yw_,ey,k)+1.5*math.sin(t*7+j)
                else:x,y=lp(ex,ox,(u-.88)/.12),lp(ey,oy,(u-.88)/.12)
            else:x,y=(lp(sx,ex,u/.7),lp(sy,ey,u/.7)) if u<.7 else (lp(ex,ox,(u-.7)/.3),lp(ey,oy,(u-.7)/.3))
            pair(im,x,y,j+t*(1.2 if wet else 4),4,OXP)
    return im
_o=sorted(SW['mk'],key=lambda i:((SW['mk'][i][3]-150)**2+(SW['mk'][i][4]-260)**2));_ord={i:(k*.37)%1 for k,i in enumerate(_o)}
def rooms(t,fill=0.,gas=0.):
    im=SW['im'].copy();blood(im,SW,t,_o[:14],r=2,n=9)
    if fill>0:
        for i in _o[:26]:
            if _ord[i]<.62:water(im,SW,i,.62*cl((fill-_ord[i]*.7)/.45),t,.005)
        for j,i in enumerate(_o[:16]):
            if _ord[i]<.62 and fill<.97:
                m,_,_,cx,cy=SW['mk'][i];u=(t*1.5+j*.31)%1;y0=edge_(SW,i,-1.6,-3)[1];y1=edge_(SW,i,1.57,-4)[1]-26*cl(fill*1.2);y=lp(y0,y1,u*u);ball(im,cx,y,3,AQ,(8,40,64)) if y<y1-2 else 0
    if gas>0:
        r=np.random.default_rng(3);q=t-c['sacs'];cloud(im,[(150+r.uniform(-150,150)*ss(q,-.1,.9),lp(-60,r.uniform(60,440),ss(q,-.1,.9+.3*(j%3))),r.uniform(14,30)) for j in range(16)],.72*gas,t)
    return im
# ---------------------------------------------------------------- film on the light box, the empty case
def xray(t):
    im=ramp(np.clip(.22+.05*nz1+.0*X_,0,.99),hx('0a0e18 141c2c 223048 34486a'),.9).astype(np.uint8);q=t-c['xr'];y=int(lp(-330,0,1-(1-cl(q/.22))**3));im[74:452,24:276]=(12,12,20);im[80:446,30:270]=(232,244,250);a=XR[96:456,33:267] if XR.shape==(520,300) else XR;a=a[:min(a.shape[0],354)];h,w=a.shape;y0=86+y;ya=max(0,-y0)
    if y0+h>0:im[max(0,y0):y0+h,33:33+w]=ramp(np.clip(a[ya:],0,.99),hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc'),.9)
    return im
nz1=nz(H,W,12,91)
def lens(v,x,y,R,t):
    s=cv2.resize(room(t,wat=.16,burn=.7,drops=((c['clean']-.1,3.95),)),None,fx=.42,fy=.42,interpolation=0);m,_,_,cx,cy=SB['mk'][BIG];cx,cy=int(cx*.42),int(cy*.42);h,w=s.shape[:2]
    for yy in range(-R,R+1):
        q=int(math.sqrt(R*R-yy*yy));Y0=cy+yy
        if 0<=Y0<h and 0<=y+yy<VH:
            for a,b in((max(-q,-cx,-x),min(q,w-1-cx,VW-1-x)),):
                if b>a:v[y+yy,x+a:x+b]=s[Y0,cx+a:cx+b]
    cv2.line(v,(x+int(R*.7),y+int(R*.7)),(x+R+26,y+R+26),INK,13);cv2.line(v,(x+int(R*.7),y+int(R*.7)),(x+R+26,y+R+26),(196,96,50),7);cv2.circle(v,(x,y),R,INK,7);cv2.circle(v,(x,y),R,(240,206,120),3)
def case(t):
    im=CS_['im'].copy();g=np.zeros((90,220,3),np.uint8);txt(g,(110,45),'ANTIDOTE',VT(48),(255,255,255),'mm');A=cv2.getPerspectiveTransform(np.float32([[0,0],[220,0],[220,90],[0,90]]),CS_['lid'].astype(np.float32));z=cv2.warpPerspective(g,A,(W,H),flags=0)[...,0]>90;im[z]=(190,40,52);q=t-c['anti'];x=-80+460*cl(q/.9);k=(np.abs(X_+Y_*.5-x-130)<16)&(BW<.30);im[k]=cl8(im[k]*1.0+34);return im
def view_(im,k,sx=0,sy=0):return view(im,k[0]+sx,k[1]+sy,k[2])
def frame(t):
    t=float(t)
    if t>=END:                                                               # back at the closed door
        v,p=view(leakdoor(t-DUR),*keys(t,[(END,(150,250,1.24)),(DUR,(150,250,1.12))]))
    elif t<c['ward']:                                                        # the door bursts open
        T=t;im=leakdoor(t) if T<.05 else door(t,T);sx,sy=shake(T-.10,7);z=shake((T-.62)%.40,3) if T>.6 else (0,0);v,p=view_(im,keys(t,[(0,(150,250,1.12)),(.35,(150,252,1.14)),(.6,(116,246,1.22)),(c['ward'],(106,238,1.30))]),sx+z[0],sy+z[1])
        if T>.35:x,y=p(*[(0,0),(134,170),(112,176),(104,186),(96,196)][steps(T/.24,5)]);[rings(v,x-14,y,a,t,.36,42) for a in(.62,1.02)]
        lb(v,t,.08,c['ward'],'HE BREATHED IN','CHLORINE',None,GRN)
    elif t<c['he']:                                                          # two hours later he is quiet, bag packed
        i=int(t*1.9)%2 if t<c['why'] else (0 if t<c['why']+.9 else 1);im,o=wd('sit',i,t);v,p=view_(im,keys(t,[(c['ward'],(136,276,1.14)),(c['why'],(140,270,1.22)),(c['why']+.3,(188,250,1.40)),(c['he'],(192,246,1.50))]));hud(v,t);lb(v,t,c['ward'],c['why'],'NO COUGH NOW','NO WHEEZE',None,TEA);lb(v,t,c['why'],c['he'],"WHY WON'T THEY",'LET HIM GO HOME?')
    elif t<c['two']:
        v,p=view(pool(t),*keys(t,[(c['he'],(140,240,1.12)),(c['two'],(150,262,1.26))]));lb(v,t,c['he'],c['two'],'HE CLEANS','SWIMMING POOLS',None,BLU)
    elif t<c['out']:                                                         # two blank containers, one cloud
        im=plant(t);v,p=view_(im,keys(t,[(c['two'],(150,220,1.12)),(c['cloud'],(150,352,1.62)),(c['cloud']+.5,(150,330,1.40)),(c['out'],(150,270,1.12))]),*shake(t-c['cloud'],3));hud(v,t,False);lb(v,t,c['two'],c['cloud'],'TWO CHEMICALS MET','IN A CLOSED ROOM',None,STL);lb(v,t,c['cloud'],c['out'],'A YELLOW-GREEN','CLOUD',None,GRN)
    elif t<c['eyes']:                                                        # out, and the door slams behind him
        T=t-c['out'];im=door(t,T,True);sx,sy=shake(T-.42,6);v,p=view_(im,keys(t,[(c['out'],(168,250,1.12)),(c['eyes'],(140,232,1.30))]),sx,sy);hud(v,t,False);lb(v,t,c['out'],c['eyes'],'HE STUMBLED OUT','',None,GRN)
    elif t<c['right']:
        v,p=view(eyes(t),*keys(t,[(c['eyes'],(150,236,1.14)),(c['right'],(150,226,1.36))]));hud(v,t,False);lb(v,t,c['eyes'],c['right'],'EYES STREAMING','',None,BLU)
    elif t<c['joke']:                                                        # air, oxygen, water
        im=outside(t);v,p=view(im,*keys(t,[(c['right'],(150,232,1.11)),(c['oxy'],(150,238,1.18)),(c['oxy']+.2,(146,262,1.36)),(c['wat'],(146,262,1.38)),(c['wat']+.25,(156,206,1.30)),(c['joke'],(158,206,1.42))]));hud(v,t,t>c['oxy']);lb(v,t,c['right'],c['fresh'],'THEY DID','IT RIGHT',None,TEA);lb(v,t,c['fresh'],c['oxy'],'FRESH AIR','FIRST',None,TEA);lb(v,t,c['oxy'],c['wat'],'THEN OXYGEN','',None,TEA);lb(v,t,c['wat'],c['joke'],'WATER FOR','HIS EYES',None,BLU)
    elif t<c['but']:                                                         # joking
        q=t-c['joke'];i=0 if q<.35 else (1,2)[int(q*7)%2];im,o=wd('joke',i,t);v,p=view(im,*keys(t,[(c['joke'],(110,262,1.28)),(c['fine'],(92,262,1.62)),(c['but'],(88,262,1.74))]));hud(v,t);lb(v,t,c['joke'],c['fine'],'TWO HOURS LATER','HE IS JOKING',None,TEA)
        if t>c['fine']:bx=card(v,t-c['fine'],"HE'S FINE,",'SEND HIM HOME',364);cross(v,t-c['fine']-.40,*bx)
    elif t<c['cl']:                                                          # follow the gas down
        q=ss(t,c['but'],c['cl']);im=gman(t,.35+.75*q);v,p=view(im,*keys(t,[(c['but'],(150,220,1.12)),(c['but']+.4,(150,216,1.3)),(c['cl'],(150,TR[0][1]-30,3.0))]));lb(v,t,c['but'],c['cl'],'FOLLOW THAT','GAS DOWN',None,GRN)
    elif t<c['thr']:
        im=film_(t);v,p=view(im,*keys(t,[(c['cl'],(150,226,1.12)),(c['acid'],(150,270,1.36)),(c['thr'],(146,286,1.60))]));lb(v,t,c['cl'],c['acid'],'CHLORINE TOUCHES','SOMETHING WET',None,GRN,40);lb(v,t,c['acid'],c['thr'],'IT MAKES','ACID',None,AMB,40)
    elif t<c['cough']:
        v,p=view(throat(t),*keys(t,[(c['thr'],(150,240,1.12)),(c['cough'],(150,238,1.34))]));lb(v,t,c['thr'],c['burn'],'HIS THROAT','IS WET',None,BLU);lb(v,t,c['burn'],c['cough'],'SO IT BURNED','',None,AMB)
    elif t<c['some'] or c['noisy']<=t<c['wait']:                             # the loud part
        a=c['cough'] if t<c['some'] else c['noisy'];e=c['some'] if t<c['some'] else c['wait'];hit=[a+.12,a+.62,a+1.12] if t<c['some'] else [a+.10,a+.50];last=max([h for h in hit if h<=t],default=9e9);im=gman(t,1.02,.35+.55*math.exp(-3*max(0,t-last)) if last<9e8 else .3,24,.62);sx,sy=shake(t-last,8);z=(1.36,1.5) if a==c['cough'] else (1.16,1.34);v,p=view_(im,[150,lp(214,222,ss(t,a,e)),lp(*z,ss(t,a,e))],sx,sy);x,y=p(150,TR[0][1]-18);[rings(v,x,y,h,t,1.15) for h in hit]
        if a==c['cough']:lb(v,t,a,c['loud'],'SO HE COUGHED','',None,AMB);lb(v,t,c['loud'],e,'THAT WAS','THE LOUD PART',None,AMB)
        else:lb(v,t,a,e,'THE COUGH WAS','THE NOISY PART',None,AMB)
    elif t<c['sacs']:                                                        # deeper
        q=ss(t,c['some'],c['sacs']+.1);im=gman(t,1.1+.85*q,0,56);v,p=view(im,*keys(t,[(c['some'],(150,TR[1][1],1.5)),(c['sacs']+.05,(207,_lb[1]-34,3.2))]));hud(v,t);lb(v,t,c['some'],c['sacs'],'SOME OF IT','WENT DEEPER',None,GRN)
    elif t<c['wall']:
        v,p=view(rooms(t,0,1.),*keys(t,[(c['sacs'],(150,240,1.12)),(c['wall'],(150,262,1.55))]));hud(v,t);lb(v,t,c['sacs'],c['wall'],'DOWN TO','THE AIR SACS',None,GRN)
    elif t<c['hours']:                                                       # one room: burn, drop, drop, water
        b=ss(t,c['wall']-.1,c['sting']);g=1-ss(t,c['wall'],c['sting']+.1);im=room(t,burn=b,gas=g,oxy=1 if t>c['now'] else 0,drops=((c['d1']+.02,3.95),(c['d2']+.02,5.35),(c['now']+.5,3.95),(c['cross']+.7,5.35)))
        ex,ey=edge_(SB,BIG,3.95);bx,by=edge_(SB,BIG,1.57);v,p=view(im,*keys(t,[(c['wall'],(150,250,1.14)),(c['sting'],(lp(150,ex,.55),lp(250,ey,.5),1.75)),(c['leak'],(lp(150,ex,.5),lp(250,ey,.35),1.6)),(c['d1']+.3,(150,262,1.22)),(c['now'],(150,266,1.30)),(c['cross'],(150,lp(260,by,.55),1.72)),(c['hours'],(150,lp(260,by,.6),1.84))]));hud(v,t)
        lb(v,t,c['wall'],c['sting'],'A BURNED WALL','DOWN HERE',p(int(ex)+4,int(ey)+4),AMB);lb(v,t,c['sting'],c['leak'],"DOESN'T",'STING',None,AMB);lb(v,t,c['leak'],c['d1'],'IT LEAKS','',None,BLU);lb(v,t,c['d1'],c['d2'],'A DROP','',None,BLU);lb(v,t,c['d2'],c['now'],'THEN ANOTHER','',None,BLU);lb(v,t,c['now'],c['hours'],'NOW OXYGEN HAS','TO CROSS WATER',None,BLU)
    elif t<c['xr']:                                                          # hours
        f=ss(t,c['hours']-.2,c['day']+.7);v,p=view(rooms(t,.12+.88*f),*keys(t,[(c['hours'],(140,280,1.50)),(c['xr'],(150,255,1.12))]));hud(v,t);lb(v,t,c['hours'],c['day'],'THAT CAN','TAKE HOURS',None,BLU);lb(v,t,c['day'],c['xr'],'UP TO A DAY','',None,BLU)
    elif t<c['anti']:
        v,p=view(xray(t),*keys(t,[(c['xr'],(150,262,1.11)),(c['anti'],(150,268,1.20))]));k=c['clean']
        if t>k-.35:lens(v,int(lp(330,190,ss(t,k-.35,k-.05))),262,46,t)
        hud(v,t);lb(v,t,c['xr'],k,'AN EARLY X-RAY','',None,STL)
        if t>k:bx=card(v,t-k,'CLEAN X-RAY,','SO GO HOME',364);cross(v,t-k-.36,*bx)
    elif t<c['prot']:
        v,p=view(case(t),*keys(t,[(c['anti'],(166,240,1.25)),(c['prot'],(162,250,1.13))]));hud(v,t);lb(v,t,c['anti'],c['prot'],"THERE'S NO",'ANTIDOTE')
    elif c['some1']<=t<c['br']:                                              # her face, watching
        q=t-c['some1'];o=NF[1 if .52<q<.62 else (0 if q<.36 else 2)];im=_nb.copy();paste(im,o['im'],o['m'],0,2*math.sin(t*2));v,p=view(im,*keys(t,[(c['some1'],(150,240,1.12)),(c['br'],(150,222,1.28))]));hud(v,t);lb(v,t,c['some1'],c['br'],'SOMEONE','WATCHING',None,TEA)
    elif t<c['home']:                                                        # the first night
        i=(0,1,2,1)[int(t*2.6)%4] if t<c['night'] else 3;im,o=wd('night',i,t,'night');L=o['lcd'].mean(0);v,p=view(im,*keys(t,[(c['prot'],(150,262,1.12)),(c['some1'],(156,258,1.18)),(c['br']-.01,(156,258,1.18)),(c['br'],(91,262,1.50)),(c['ox2'],(92,258,1.56)),(c['ox2']+.18,(L[0],L[1]+50,1.80)),(c['night'],(L[0],L[1]+50,1.9)),(c['night']+.25,(160,250,1.15)),(c['home'],(152,258,1.12))]));hud(v,t);lb(v,t,c['prot'],c['some1'],'WHAT PROTECTS HIM','',None,TEA);lb(v,t,c['br'],c['ox2'],'HIS BREATHING','',None,TEA);lb(v,t,c['ox2'],c['night'],'HIS OXYGEN','',None,TEA);lb(v,t,c['night'],c['home'],'THROUGH THE','FIRST NIGHT',None,TEA)
    elif t<c['noisy']:                                                       # morning, home
        o=WA['empty'];im=o['morn'].copy();lcd(im,o,t);clockf(im,o,9+hours(t));q=t-c['home'];x=lp(-60,120,q/(c['noisy']-c['home']));s=WK[int(q*8.5)%8];kk=(((X_-150-x)/50)**2+((Y_-404)/8)**2<1)&(BW<.55);im[kk]=(im[kk]*.5).astype(np.uint8);paste(im,s['im'],s['m'],x,-10)
        v,p=view(im,*keys(t,[(c['home'],(130,262,1.14)),(c['noisy'],(168,262,1.22))]));hud(v,t,True,q>.45);lb(v,t,c['home'],c['noisy'],"HOME WHEN HE'S",'STAYED WELL',None,TEA)
    else:                                                                    # waiting for the quiet one: a drop that hangs
        a=c['wait'];x,y=edge_(SB,BIG,3.95);im=room(t,wat=0.,burn=.8);y+=0;g=ss(t,a,END-.1);ball(im,x+10,y+6+6*g+1.2*math.sin(t*5),int(4+6*g),AQ,(8,40,64));v,p=view(im,*keys(t,[(a,(lp(150,x,.3),250,1.2)),(END,(lp(150,x,.85),lp(250,y,.75),2.2))]));lb(v,t,a,END,'THEY WAIT FOR','THE QUIET ONE',None,BLU)
    KS=['ward','he','two','out','eyes','right','joke','but','cl','thr','cough','some','sacs','wall','hours','xr','anti','prot','some1','br','home','noisy','wait']
    return cuts(v,t,C,KS+[END])
STL=(96,150,176)
_nb=ramp(np.clip(.26+.22*np.exp(-(((X_-250)/90)**2+((Y_-190)/120)**2))+.07*nz(H,W,30,95)+.02*nz(H,W,1.2,96),0,.99),hx('0c0a20 181638 282656 3a3c78 4e5c98 6c8cb4'),.95).astype(np.uint8)
if __name__=='__main__':main('loudcough',frame,DUR,sys.argv)
