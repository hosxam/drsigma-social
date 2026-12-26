"""painted sets and moving pieces of the seed wind film"""
import sys,importlib.util;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/pearlstring"]
from kit import *
import kit
from facepe import paint
AD='/home/claude/px/vid/seedwind/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
_t=open('/home/claude/px/vid/latebubble/scen.py').read();_t=_t[_t.index('PI2=2'):_t.index('def _clinic')]+_t[_t.index('MS=Scan'):_t.index('def her(')]
import types;Z=types.SimpleNamespace();_n=dict(globals());exec(_t,_n);Z.__dict__.update(_n)          # painter's helpers, speckle scan and monitor from the late bubble film
fillr,rect,poly,gl,shadow=Z.fillr,Z.rect,Z.poly,Z.gl,Z.shadow
KIT,FOOD,STAND,FACE=_l('kit'),_l('food'),_l('stand'),_l('face');WIDE,TALL,END,LOOP,CL=_l('wide'),_l('tall'),_l('end'),_l('loop'),_l('cl')
PI2=2*math.pi;BB=np.tile(B8,(H//8+1,W//8+1))[:H,:W];RIM=BB+.5;RN=np.random.default_rng(9).random((160,4));INK=(18,14,34)
n1,n3,n8,n24=noise(H,W,1.2,3),noise(H,W,3,5),noise(H,W,8,6),noise(H,W,24,7)
CRM='7a6a5c a89880 d0c2a4 ece0c6 f8f0dc fffaf0';WALL='8a6a3c b8935a dcb87c f0d49c fae6b8 fff4d4';WD='2a1210 542a1a 82482a ac6c3e d0945a ecbc82 fce0b0'
R_=lambda v,pal,d=.8:ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,d)
# ------------------------------------------------------------------ inside air: an evening sky, warm light from the upper left
AIR=hx('0a1430 0e2044 14305c 1c4676 285f8c 3c7ca0 5c9ab0');GOLDA=hx('2a2450 5a3a62 94566a cc7c66 f0a868 fcd088 ffeeb4')
def air(h,w,gx,gy,gr,seed=5):
    y,x=np.mgrid[0:h,0:w].astype(float);n=cv2.resize(noise(H,W,30,seed),(w,h));m=cv2.resize(noise(H,W,9,seed+1),(w,h));b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];q=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)]
    v=.50-.34*y/h+.09*n+.03*m;im=q(v,AIR);g=1.12*np.exp(-np.hypot((x-gx),(y-gy)*.9)/gr)+.05*n;k=g>(b+.5)*.62+.10;im[k]=q(g*.95,GOLDA)[k];return im.astype(np.uint8)
BGN=air(H,W,40,30,190)
def streaks(im,t,k=1.,n=9,sp=70):
    """the wind: long soft curls"""
    for i in range(n):
        a,b,e,f=RN[i+20];x0=(a*460+t*sp*(1+.5*e))%460-110;y0=60+b*400;xs=np.linspace(0,60+50*f,24);ys=y0+7*np.sin(xs*.045+e*6+t*1.5)-xs*.18;P=np.stack([x0+xs,ys],1).round().astype(int)
        for j,(x,y) in enumerate(P):
            if 0<=x<W-3 and 0<=y<H and (j%3!=2) and RIM[y,x]<k:im[y,x:x+3]=(im[y,x:x+3]*.45+np.array([232,240,236])*.55).astype(np.uint8)
def motes(im,t,n=22):
    for i in range(n):a,b,e,f=RN[i+60];x=int((a*W+t*10*(1+e))%W);y=int((b*H+5*math.sin(t+f*6))%H);im[y,x:x+1+(i%4==0)]=(250,232,180)
def spr(im,d,x,y,sc=1.,rot=0.,al=None,sh=False):
    if sh:put(im,(d['im']*0).astype(np.uint8),d['m'],x+4*sc,y+5*sc,sc,rot,.45)
    return put(im,d['im'],d['m'],x,y,sc,rot,al)
def seed(im,x,y,s=1.,rot=0.,t=0.,fl=0.,kind=7,i=0):
    """a loose clump of cells; fl = the seed's parachute that shows how it travels"""
    if fl>0:
        a0=math.radians(-62+rot*.3);u=np.array([math.cos(a0),math.sin(a0)]);n=np.array([-u[1],u[0]]);b=np.array([x,y])+u*10*s;top=b+u*34*s*fl;cv2.line(im,tuple(int(q) for q in b),tuple(int(q) for q in top),(60,60,90),3 if s>.6 else 1);cv2.line(im,tuple(int(q) for q in b),tuple(int(q) for q in top),(250,238,206),1)
        for j in range(13):
            w=-1.25+2.5*j/12+.05*math.sin(t*5+j);d=u*math.cos(w)+n*math.sin(w);L=(30+4*(j%2))*s*fl;e=top+d*L;cv2.line(im,tuple(int(q) for q in top),tuple(int(q) for q in e),(255,248,226) if j%2 else (222,226,226),1)
            for k in(-.5,0,.5):f=e+(d*math.cos(k*2)+np.array([-d[1],d[0]])*math.sin(k*2))*6*s*fl;cv2.line(im,tuple(int(q) for q in e),tuple(int(q) for q in f),(255,255,246),1)
    c=CL[kind][i%6];sc=s*.62;put(im,(c['im']*0+np.uint8([20,14,40])).astype(np.uint8),cv2.dilate(c['m'].astype(np.uint8),np.ones((5,5)))>0,x,y,sc,rot);put(im,c['im'],c['m'],x,y,sc,rot)
def nod(im,x,y,g,s=1.,rot=0.,i=0):
    """a landed clump that grows"""
    if g<=0:return
    c=CL[22][min(4,int(g*4.99))];sc=s*(.35+.45*g);put(im,(c['im']*0).astype(np.uint8),c['m'],x+3*s,y+4*s,sc,rot+i*70,.5);put(im,c['im'],c['m'],x,y,sc,rot+i*70)
# ------------------------------------------------------------------ the whole open belly
_dx,_dy=X-150,Y-262;_an=np.arctan2(_dy/1.8,_dx);_wv=.012*np.sin(_an*7+1)+.010*np.sin(_an*13)
MUSC=hx('3a0614 6a1020 98222e bc3c3c d8605a ec8c7c f8b8a0');FATP=hx('7a4a14 a8701e d09a34 ecc058 fadc88 fff0bc');LINP=hx('5a1e38 94465a c87a80 eaaaa0 fcd2c0 fff0e4')
_fc=np.random.default_rng(4).uniform(0,1,(H//11+2,W//11+2,2))
def _fat():
    gx,gy=(X//11).astype(int),(Y//11).astype(int);d1=np.full((H,W),9.);d2=d1.copy()
    for i in(-1,0,1):
        for j in(-1,0,1):
            cx,cy=np.clip(gx+i,0,W//11+1),np.clip(gy+j,0,H//11+1);q=np.hypot(X/11-cx-_fc[cy,cx,0],Y/11-cy-_fc[cy,cx,1]);d2=np.where(q<d1,d1,np.minimum(d2,q));d1=np.minimum(d1,q)
    return R_(np.where(d2-d1<.10,.08,.86-.62*d1-.1*(X/W)),FATP)
FATI=_fat();MUSI=R_(.50+.16*np.sin(_an*150+3*n8)+.10*n3-.14*(_dx/150)*.6-.1*_dy/260,MUSC)
def rim(im,sw=0.):
    """the cut edge of the belly wall: shiny lining, muscle, fat"""
    e=np.hypot(_dx/(112+sw),_dy/(212+sw*.6))+_wv;px=(e-1)*(112+90*np.abs(np.sin(_an)))
    k=(px<0)&(px>-9)&(RIM<.6*(1+px/9));im[k]=(im[k]*.45).astype(np.uint8);a=px>=0;im[a]=R_(.80-.16*px/6-.22*(_dx/120)*.5-.10*n3,LINP)[a];k=px>=6;im[k]=MUSI[k];k=px>=19;im[k]=FATI[k];k=px>=37;im[k]=(BGN[k]*.38).astype(np.uint8)
    for q in(0,6,19,37):im[np.abs(px-q)<.75]=(34,8,24)
    k=np.abs(px-2.6)<.7;im[k&(_dx<0)|(k&(_dy>120))]=(255,246,236)
WC_=WIDE['c'];BLUEB=hx('0c1830 142846 1e3c60 2a527a 3c6c92 5688a8')
def belly(t,g=0.,fluid=None,fl_=0.,nods=0.):
    im=BGN.copy();b=WIDE['b'];k=b['m'];im[k]=R_((b['im']@np.array([.3,.59,.11])/255.)*.85,BLUEB)[k];o=WIDE['g'] if g>.5 else WIDE;m=o['m'];s=np.roll(np.roll(m,6,0),4,1)&~m;im[s]=(im[s]*.55).astype(np.uint8);im[m]=o['im'][m];motes(im,t)
    if nods>0:
        for i,(x,y) in enumerate(TGT):nod(im,x,y,cl(nods*1.3-i*.03),.26,0,i)
    if fluid is not None:
        ly=fluid+1.8*np.sin(X*.07+t*2.4)+1.2*np.sin(X*.13-t*3);u=Y>ly;z=np.where(m,WIDE['z'].astype(float),-.2);al=np.where(m,np.clip(.33-3.0*(z+.02),.12,.52),.62);c=np.array([255,228,140.]);sh=1+.10*np.sin(X*.09+Y*.13+t*2)+.08*n8;k=u&(RIM*0+1>0);q=im.astype(float)*(1-al[...,None])+(c*sh[...,None])*al[...,None]*.97;im[k]=np.clip(np.floor((q[k]+BB[k][:,None]*10)/10)*10,0,255).astype(np.uint8);k=np.abs(Y-ly)<1.2;k&=~(m&(z>.055));im[k]=(255,250,214)
    rim(im,fl_);return im
def _targets():
    """landing places: on the front of the loops, on the colon, and on the lining"""
    r=np.random.default_rng(6);o=[];m=cv2.erode(WIDE['m'].astype(np.uint8),np.ones((9,9)))>0
    while len(o)<11:
        x,y=int(r.uniform(70,232)),int(r.uniform(210,385))
        if m[y,x] and all(math.hypot(x-a,y-b)>27 for a,b in o):o.append((x,y))
    for a in(-.35,.25,.8,2.5,3.3,2.95):o.append((150+107*math.cos(a),262+203*math.sin(a)))
    return o
TGT=_targets()
def flight(im,t,a,b,fl=1.):
    """clumps leave the growth and ride across the open space"""
    for i,(x1,y1) in enumerate(TGT):
        d=a+(b-a)*.40*(i*7%17)/17.;u=cl((t-d)/((b-a)*.62))
        if u<=0:continue
        x0,y0=WC_;q=ss(u,0,1);w=math.sin(u*math.pi);x=lp(x0,x1,q)+w*(26*math.sin(i*2.4)+7*math.sin(t*3+i));y=lp(y0,y1,q)-w*(34+12*(i%3))+5*math.sin(t*2.6+i*1.7)*w
        if u<1:seed(im,x,y,.34,20*math.sin(t*2+i),t,fl*min(1,w*2),4,i)
        else:nod(im,x1,y1,.12,.26,0,i)
# ------------------------------------------------------------------ down past the bowel to the womb
def _tall():
    h,w=880,560;im=air(h,w,60,-40,300,8);b=TALL['b'];k=b['m'];pal=BLUEB;v=(b['im']@np.array([.3,.59,.11])/255.)*.85;im[k]=pal[np.clip(np.floor(v*6+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8),0,5).astype(int)][k];m=TALL['m'];s=np.roll(np.roll(m,11,0),7,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=TALL['im'][m];return im
TALLI=_tall()
def travel(x,y):x0,y0=int(cl(x-150,0,260)),int(cl(y-260,0,360));return TALLI[y0:y0+H,x0:x0+W].copy(),(x0,y0)
# ------------------------------------------------------------------ the open end of the tube
def tube_end(t,g):
    im=air_e.copy();motes(im,t);d=END[int(round(cl(g)*7))];m=d['m'];s=np.roll(np.roll(m,12,0),8,1)&~m;im[s]=(im[s]*.6).astype(np.uint8);im[m]=d['im'][m];return im,d['c']
air_e=air(H,W,30,40,230,11)
def _loopbg(k=1.,bl=5):
    z=BGN.copy();z[LOOP['m']]=(LOOP['im'][LOOP['m']]*k).astype(np.uint8);z=cv2.GaussianBlur(z,(0,0),bl);return (np.floor((z+BB[...,None]*14)/12)*12).clip(0,255).astype(np.uint8)
LBG=_loopbg(.62,6)
def loopsc(t):
    im=BGN.copy();m=LOOP['m'];s=np.roll(np.roll(m,9,0),6,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=LOOP['im'][m];motes(im,t);return im
# ------------------------------------------------------------------ the lining, seen like ground
def _soil():
    im=air(H,W,40,30,200,14);g=330+16*np.sin(X*.018+.6)+5*np.sin(X*.05);d=Y-g;v=.86-.10*np.clip(d/16,0,1)+.05*n3-.12*(X/W);k=d>=0;im[k]=R_(v,LINP)[k];tx=np.abs(np.sin(X*.10+2*n24)*8+22-d)<1;im[k&tx]=(200,120,120)
    k=d>=30;im[k]=R_(.56+.22*np.sin(d*.62+2.4*np.sin(X*.03)+n8)+.08*n3-.0015*d,MUSC)[k];k=d>=92;im[k]=FATI[k]
    for q in(0,30,92):im[np.abs(d-q)<1]=(40,8,26)
    k=(np.abs(d-5)<1.3)&(np.sin(X*.06+1)>-.6);im[k]=(255,250,242)
    for i in range(4):
        P=[(20+80*i,420),(40+80*i,392),(30+80*i,368),(52+80*i,350)];p=bez(P,40).round().astype(np.int32);cv2.polylines(im,[p],False,(70,6,20),6);cv2.polylines(im,[p],False,(214,52,54),3);cv2.polylines(im,[p-[1,1]],False,(255,150,130),1)
    return im
SOIL=_soil();gy=lambda x:330+16*math.sin(x*.018+.6)+5*math.sin(x*.05)
def ground(t,a,b):
    """seeds come down on the lining and take hold: fine feeding vessels reach up"""
    im=SOIL.copy();streaks(im,t,.7,6,50);motes(im,t)
    for i,(x,s) in enumerate(((150,1.15),(82,.8),(222,.9),(262,.6),(40,.6))):
        d=a+.10*i;u=cl((t-d)/.55);y1=gy(x)-14*s;g=ss(t,b+.08*i,b+1.15+.08*i)
        if u<1:seed(im,x-60*(1-u)**1.5,y1-190*(1-u)**1.6,s,18*math.sin(t*3+i),t,1.-.0*u,7,i)
        else:
            for j in range(5):
                L=g*(46+10*(j%2))*s;q=-.9+.45*j;p=bez([(x+q*52*s,y1+58*s+10*(j%2)),(x+q*34*s,y1+42*s),(x+q*16*s,y1+30*s),(x+q*6*s,y1+8*s)],30);n=int(30*g)
                if n>2:z=p[:n].round().astype(np.int32);cv2.polylines(im,[z],False,(80,6,24),4);cv2.polylines(im,[z],False,(236,74,66),2)
            nod(im,x,y1-8*g*s,max(.05,g),s*1.25*(1+.05*math.sin(max(0,t-d-.55)*18)*math.exp(-max(0,t-d-.55)*7)),0,i)
    return im
# ------------------------------------------------------------------ cloth, waistband, button
GRNP=hx('04180e 08281a 0e3c26 165236 206a46 2e8258 469a6e 68b28a 92caa8 bee0c8');SLIP=hx('5a6488 8a96b4 b4bed4 d6deea eef2f8 ffffff');BTN=hx('3a1e08 744410 b47c20 e4b440 fce08a fff8d8')
def button(im,x,y,r,rot=0.,sq=1.):
    s=Z.win(x,y,r+3);dx,dy=X[s]-x,(Y[s]-y)/max(.15,sq);d=np.hypot(dx,dy)/r;Q=im[s];k=d<1.10;Q[k]=(24,12,10);k=d<1;v=.62-.30*(dx+dy)/r*.7+np.where((d>.72)&(d<.82),-.28,0)+np.where(d>.82,.10,0);Q[k]=R_(v,BTN)[k] if v.shape==(H,W) else hx('3a1e08 744410 b47c20 e4b440 fce08a fff8d8')[np.clip(np.floor(np.clip(v,0,.99)*6+BB[s]*.8),0,5).astype(int)][k]
    for i in range(4):a=rot+math.pi/4+i*math.pi/2;hx_,hy=x+.30*r*math.cos(a),y+.30*r*math.sin(a)*sq;cv2.ellipse(im,(int(hx_),int(hy)),(max(1,int(r*.11)),max(1,int(r*.11*sq))),0,0,360,(40,18,12),-1)
def macro(t,pop):
    """her waistband from close: the cloth pulls, the thread gives, the button flies"""
    q=t-pop;st=ss(t,pop-.45,pop) if q<0 else 1.;g=0. if q<0 else 1-math.exp(-q*16)*math.cos(q*34);br=1.5*math.sin(t*2.2)
    U=(X-150)/150;yb=246+20*U*U+br;dy=Y-yb;pull=np.exp(-(dy/60)**2)*np.exp(-(U/.75)**2)*st
    v=.60-.20*U*.6-.0006*(Y-120)+.10*np.sin(X*.075+2.2*np.sin(Y*.012)+1.)*(dy>34)+.05*np.sin(X*.16+Y*.01)*(dy>34)+.16*pull*np.sin(np.arctan2(dy,np.abs(X-150)+6)*17)*(np.abs(dy)>30)+.028*np.sin(X*2.1)*np.sin(Y*2.1)+.03*n3;im=R_(v,GRNP)
    b=np.abs(dy)<32;vb=.50-.18*U*.6+.22*np.sqrt(np.clip(1-(dy/33)**2,0,1))-.12+.07*pull*np.sin(X*.22)*np.exp(-(U/.35)**2)+.03*np.sin(X*2.1)*np.sin(Y*2.1);im[b]=R_(vb,GRNP)[b];im[np.abs(np.abs(dy)-32)<1.3]=(4,20,14);k=(np.abs(np.abs(dy)-26)<.9)&(((X+dy*0).astype(int)%9)<5);im[k]=(150,214,170)
    im[(dy>32)&(dy<44)&(RIM<.55*(1-(dy-32)/12))]=(8,40,26)
    # the opening
    w=(4+46*g)*np.exp(-(dy/74)**2)-1.5*(np.abs(dy)>90);x0=150+4*np.sin(Y*.03);o=np.abs(X-x0)<w;vs=.72-.004*(X-x0)+.05*np.sin(X*.8)+.03*n3-.35*np.exp(-((w-np.abs(X-x0))/6)**2);im[o]=R_(vs,SLIP)[o];e=np.abs(np.abs(X-x0)-w)<1.6;im[e&(w>2)]=(4,20,14);k=(np.abs(np.abs(X-x0)-w-4)<1.0)&(w>2)&((Y.astype(int)%7)<4);im[k]=(150,214,170)
    if q<0:
        for s in(-1,1):cv2.line(im,(150+s*30,246),(150+s*14,246),(4,20,14),3)
        j=1.6*math.sin(t*90)*st;button(im,150+j,246+br,23+1.5*st,.1*j)
    else:
        for i in range(9):a,b_,e_,f=RN[i+100];L=20+22*a;an=-2.6+2.0*b_+(i%2)*3;x,y=150-52*g+(i%3)*3,244+br+(i-4)*3;cv2.line(im,(int(x),int(y)),(int(x+L*.35*math.cos(an)),int(y+L*.35*math.sin(an)+3*math.sin(t*20+i))),(250,232,170),1)
        u=q/.55
        if u<1:button(im,150+120*u,246-150*u+90*u*u,23+66*u*u,q*11,.35+.65*abs(math.cos(q*13)))
        for i in range(14):
            a,b_,e_,f=RN[i+110];r=q*(160+240*a);x,y=int(150+r*math.cos(b_*6.28)),int(246+r*math.sin(b_*6.28)+160*q*q)
            if q<.5 and 0<=x<W-2 and 0<=y<H-2:im[y:y+2,x:x+2]=(255,240,190)
    return im
# ------------------------------------------------------------------ kitchen
FY=dict(bread=0,milk=0,beans=0)
def food(im,k,x,dy=0,b='s',rot=0,al=None):
    d=FOOD[k+b];h,w=d['m'].shape;cx,cy=d['c'];X0=x+(d['o'][0]+w/2-cx);Y0=cy+dy+(d['o'][1]+h/2-cy);shadow(im,x+5,cy+dy+3,w*.52,9 if b=='s' else 18,.6,.7);put(im,d['im'],d['m'],X0,Y0,1.,rot,al);return X0,Y0
def kitchen(t,pose,foods,front=True):
    im=KIT[pose]['im'].copy();o=im.copy()
    for k,x,dy,rot in foods:food(im,k,x,dy,'s',rot)
    k=KIT[pose]['hand'];im[k]=o[k];return im
def redx(im,x,y,r,q):
    for a,b,d in(((-1,-1),(1,1),0),((1,-1),(-1,1),.09)):
        u=cl((q-d)/.09)
        if u>0:A=(int(x+a[0]*r),int(y+a[1]*r));B=(int(lp(x+a[0]*r,x+b[0]*r,u)),int(lp(y+a[1]*r,y+b[1]*r,u)));cv2.line(im,A,B,(60,6,16),8);cv2.line(im,A,B,(226,34,52),5);cv2.line(im,A,B,(255,130,130),1)
# ------------------------------------------------------------------ her face
FBG=cv2.GaussianBlur(cv2.resize(KIT['bg'][60:300,60:240],(W,H)),(0,0),8);FBG=(np.floor((FBG*.92+BB[...,None]*16)/14)*14).clip(0,255).astype(np.uint8)
def face(t,i=0,eye=1.,worry=0.,gaze=(0,0),smile=0.,x=150,y=262,sc=1.,bg=None):
    d=FACE[i];P=d['P'].astype(float);sk=d['face']&(P[...,2]>-.045);x_,y_=P[...,0],P[...,1];mx=-.0075
    if (t*.40)%1>.95:eye=.05
    a=paint(d['im'],P,d['face'],eye,worry,gaze,.85,0.,smile,0.,0.,.08)
    def ln(k,f):a[k&sk]=(a[k&sk]*f).astype(np.uint8)
    for j,yy in enumerate((.7950,.8030)):ln((np.abs(y_-yy-.0012*np.cos((x_+.004)*120+j)+.9*(x_+.004)**2)<.0006)&(np.abs(x_+.004)<.028-.004*j),.80)
    for s,ex in((-1,-.0425),(1,.0305)):
        q=(x_-mx)*s;yy=np.clip((.7225-y_)/.030,0,1);ln((np.abs(q-(.0190+.0135*yy**.8+.002*smile))<.0009)&(y_<.7225)&(y_>.6945),.78);u=(x_-ex)*s-.0195
        for k in(-1,0,1):ln((u>0)&(u<.0095)&(np.abs(y_-.7625-k*(.0030+u*.35)+.1*u)<.0006),.74)
        ln((np.abs(y_-(.7490-.0040*np.clip(1-((x_-ex)/.0155)**2,0,1)))<.0008)&(np.abs(x_-ex)<.0140),.76)
        bu=(x_-ex)/.0172*s+.10;by=.86+.10*worry*(1-bu)-.30*np.clip(bu,0,2)**2+.18*worry*np.clip(-bu,0,1);br=sk&(bu>-1.02)&(bu<1.18)&(np.abs((y_-.7640)/.0172-by)<.13*np.clip(1.25-np.abs(bu)*.75,.25,1));n=((x_*3000).astype(int)+(y_*1900).astype(int))%3;a[br&(n==0)]=(168,156,152);a[br&(n==1)]=(112,96,94)
    im=(FBG if bg is None else bg).copy();put(im,(a*0+np.uint8([16,10,30])).astype(np.uint8),cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0,x,y,sc);put(im,a,d['m'],x,y,sc);return im
# ------------------------------------------------------------------ hall with the wall calendar; standing figure
def _hall():
    im=R_(.66-.10*(X/W)+.03*n3+.05*n24-.12*(Y/H),WALL);k=(X.astype(int)%30)<1;im[k]=(im[k]*.93).astype(np.uint8);fillr(im,-5,396,305,430,'0c1a4c 1a3a90 3c6cd0 88aeee d6e6fc',.75,.45);fl=Y>430;im[fl]=R_(.60-.003*(Y-430)+.06*np.sin(X*.05+n8),WD)[fl];return im
HALL=_hall()
def her(im,k,x,yfoot,sc=1.,t=0.,flip=False):
    d=STAND[k];h,w=d['m'].shape;m=d['m'][:,::-1] if flip else d['m'];a=d['im'][:,::-1] if flip else d['im'];b=1.2*math.sin(t*2.1);shadow(im,x+8,yfoot-3,w*.5*sc,11,.55,.6);put(im,a,m,x,yfoot-h*sc/2+b,sc)
CX_,CY_=20,20
def _cal():
    o=np.zeros((196,176,3),np.uint8);o[:]=ramp(np.clip(.86+.02*noise(196,176,3,4),0,.99),hx(CRM),.8);o[:36]=ramp(np.clip(.72-.008*np.mgrid[0:36,0:176][0],0,.99),hx('2c1c5a 4c3492 7258bc a08ade d4c8f8'),.8);txt(o,(88,19),'BLOATED?',VT(32),(255,250,238),'mm')
    for r in range(5):
        for c in range(5):x,y=9+c*32,43+r*30;cv2.rectangle(o,(x,y),(x+29,y+26),(206,194,182),1)
    cv2.rectangle(o,(0,0),(175,195),INK,2);return o
CAL=_cal()
def calendar(n,q=9.):
    o=CAL.copy()
    for i in range(int(min(25,n))):x,y=9+(i%5)*32+14,43+(i//5)*30+13;[cv2.line(o,(x-8*f,y-8),(x+8*f,y+8),c,w) for c,w in(((90,8,24),5),((226,40,58),3)) for f in(1,-1)]
    return o
def hang(im,o,x,y,sc=1.,rot=0.):m=np.ones(o.shape[:2],bool);put(im,(o*0).astype(np.uint8),m,x+6,y+7,sc,rot,.45);put(im,o,m,x,y,sc,rot)
# ------------------------------------------------------------------ table from above the plate
def plate(t,a):
    """two bites, and the fork goes down"""
    im=R_(.60+.05*np.sin(X*.02+Y*.16+2*n8)+.03*n1+.04*n24-.0006*Y,WD);k=(Y.astype(int)%87)<2;im[k]=(im[k]*.6).astype(np.uint8);cx,cy=150,236;shadow(im,cx+10,cy+14,122,122,.5,.7)
    d=np.hypot(X-cx,Y-cy);k=d<118;im[k]=R_(.86-.0012*((X-cx)+(Y-cy))-.20*np.exp(-((d-84)/4)**2)+.10*np.exp(-((d-112)/4)**2),'5a6488 8a96b4 b4bed4 d6deea eef2f8 ffffff')[k];im[np.abs(d-118)<1.5]=INK;k=(np.abs(d-101)<2.6);im[k]=(70,110,196)
    r=np.random.default_rng(5)
    for i in range(330):                                                     # rice
        q=60*math.sqrt(r.random());an=r.uniform(0,6.28);x,y=cx-22+q*math.cos(an),cy-6+q*.92*math.sin(an);w=r.uniform(0,3.14)
        if math.hypot(x-(cx-60),y-(cy+36))<20:continue
        e=(4*math.cos(w),4*math.sin(w));A_=(int(x-e[0]),int(y-e[1]));B_=(int(x+e[0]),int(y+e[1]));cv2.line(im,(A_[0]+1,A_[1]+1),(B_[0]+1,B_[1]+1),(150,120,70),3);cv2.line(im,A_,B_,(255,246,216) if i%3 else (244,222,166),2)
    for i,(x,y) in enumerate(((186,196),(206,222),(196,256),(170,280),(214,250),(184,232))):
        c=[(214,86,30),(60,140,70)][i%2];cv2.circle(im,(x+2,y+3),14,(60,50,40),-1);cv2.circle(im,(x,y),14,INK,-1);cv2.circle(im,(x,y),12,c,-1);cv2.circle(im,(x-4,y-4),5,tuple(min(255,q+70) for q in c),-1);cv2.circle(im,(x,y),7,tuple(int(q*.82) for q in c),1)
    q=ss(t,a+.45,a+.75);x,y=lp(100,64,q),lp(270,330,q);R=math.radians(lp(-35,-78,q));u=np.array([math.cos(R),math.sin(R)]);n=np.array([-u[1],u[0]])
    for off,col,w in((4,(30,16,12),11),(0,INK,11),(0,(206,214,226),7),(-1,(255,255,255),2)):
        p=np.array([x,y])+off;h=p-u*120;cv2.line(im,tuple(int(z) for z in p),tuple(int(z) for z in h),col,w);cv2.line(im,tuple(int(z) for z in p),tuple(int(z) for z in p+u*16),col,w+9 if w>2 else w)
        for j in(-1.5,-.5,.5,1.5):cv2.line(im,tuple(int(z) for z in p+u*14+n*j*6),tuple(int(z) for z in p+u*44+n*j*6),col,max(1,w//2))
    return im
def wc(t,a,b):
    """night, and the same door again"""
    im=(R_(.44-.08*(X/W)+.03*n3+.05*n24,'141a40 222c5e 36447e 5064a0 7488be a4b4da'));fl=Y>420;im[fl]=R_(.45-.003*(Y-420)+.05*n8,'141030 2a1e4a 463466 66508a')[fl];u=(t-a)/(b-a);op=.5-.5*math.cos(u*4*math.pi)
    rect(im,84,110,216,424,(250,220,150));fillr(im,88,114,212,422,'8a6a3c dcb87c fae6b8 fffbe8',.75,.95,.02,None)
    fillr(im,100,300,200,420,'5a8a9a 9cc4cc dcf0f0',.8,.5);w=int(lp(124,34,op));fillr(im,212-w,114,212,422,'0c2c30 14484a 246a68 40908a 74b8ac',.80,.45,.03);cv2.circle(im,(int(212-w+10),276),5,INK,-1);cv2.circle(im,(int(212-w+10),275),4,(250,210,110),-1)
    if w>70:rect(im,212-w/2-26,160,212-w/2+26,196,(246,240,222));txt(im,(int(212-w/2)+1,179),'WC',VT(32),INK,'mm')
    poly(im,[(212-w,424),(84,424),(40,520),(212-w-10,520)],(250,226,160),None) if op>.15 else None
    cv2.circle(im,(252,170),24,INK,-1);cv2.circle(im,(252,170),21,(246,240,222),-1);h=u*9;[cv2.line(im,(252,170),(int(252+L*math.sin(q)),int(170-L*math.cos(q))),INK,w_) for L,q,w_ in((16,h*2*math.pi/3,2),(10,h*math.pi/6,3))];rect(im,28,150,68,216,(20,24,70));cv2.circle(im,(48,176),9,(250,244,210),-1);return im
# ------------------------------------------------------------------ age line, tube, slip, doors
def ages(t,a):
    im=R_(.80+.03*n3+.04*n24,CRM);k=((X.astype(int)%16)<1)|((Y.astype(int)%16)<1);im[k]=(im[k]*np.array([.90,.95,.97])).astype(np.uint8);x=lambda y:36+(y-15)*4.35;y0=300;k=X>x(50);kk=k&(Y>150)&(Y<y0);im[kk]=(im[kk]*np.array([1.,.88,.84])).astype(np.uint8)
    txt(im,(150,134),'AGE IT FIRST STARTS',VT(32),(50,34,70),'mm');cv2.line(im,(32,y0),(276,y0),INK,4)
    for g in(20,30,40,50,60):cv2.line(im,(int(x(g)),y0),(int(x(g)),y0+8),INK,3);txt(im,(int(x(g)),y0+20),str(g),VT(32),(50,34,70),'mm')
    r=np.random.default_rng(3);n=0
    for i in range(58):
        g=np.clip(r.gamma(9,3.4),17,49) if i<54 else (53,57,64,59)[i-54];h=(i*37%100)/100.;q=ss(t,a+.05+.010*i,a+.16+.010*i);yy=y0-12-118*h*math.exp(-((g-30)/14)**2)-6*h
        if q>0:_=kit._b(im,x(g),lp(100,yy,q),6,hx('3a1c6a 6a4cb0 a48ae0 dccdfa'),INK)
    q=ss(t,a+.75,a+1.0)
    if q>0:X1=x(62);yy=lp(60,y0-14,q);poly(im,[(X1,yy),(X1-11,yy-22),(X1+11,yy-22)],(226,40,58));rect(im,X1-24,yy-56,X1+24,yy-22,(226,40,58));txt(im,(int(X1)+1,int(yy-38)),'62',VT(32),(255,246,236),'mm')
    return im
LAB=_=R_(.52+.05*n24+.02*n3+.22*np.exp(-(((X-70)/110)**2+((Y-120)/150)**2)),'08222c 0e3844 18525e 286e78 448e92 74b2ae');LAB=LAB.copy();LAB[Y>400]=R_(.72-.003*(Y-400)+.03*n3,'5a7c8a 86a8b2 b4cfd4 dcebea f8fffc')[Y>400]
def tubeb(im,x,y0,y1,r,q,cap='7a4a10 b47c20 e4b440 fce08a'):
    """a plain blood tube, q = how full"""
    shadow(im,x+16,y1+4,r*1.6,10,.5,.7);B=(Y>y0)&(np.where(Y<y1-r,np.abs(X-x),np.hypot(X-x,Y-(y1-r)))<r);u=(X-x)/r;o=(Y>y0-3)&(np.where(Y<y1-r,np.abs(X-x),np.hypot(X-x,Y-(y1-r)))<r+3);im[o]=INK;im[B]=(im[B]*0+R_(.70-.35*u,'4a7084 7ca4b4 b4d2da e4f2f4 ffffff')[B]);l=lp(y1,y0+44,q);k=B&(Y>l)&(np.abs(u)<.90);im[k]=R_(.55-.42*u+.05*n3,'30040a 6a0a16 a41822 d63a36 f0705c')[k];k=(((X-x)/(r*.9))**2+((Y-l)/5)**2<1)&(q>.02);im[k]=(226,84,76)
    rect(im,x-r+4,y0+70,x+r-4,y0+148,(250,246,234));txt(im,(int(x)+1,int(y0+96)),'CA',VT(32),INK,'mm');txt(im,(int(x)+1,int(y0+122)),'125',VT(32),INK,'mm');fillr(im,x-r-6,y0-40,x+r+6,y0+8,cap,.85,.35,.03,INK,1);k=B&(np.abs(u+.62)<.09)&(Y>y0+12);im[k]=(255,255,255)
def meter(im,x,y0,y1,q,lim=.52):
    rect(im,x-17,y0-5,x+17,y1+5,(238,230,210));rect(im,x-11,y0,x+11,y1,(40,50,70));h=lp(y1,y0,q);yl=lp(y1,y0,lim);c=(226,40,58) if q>lim else (60,190,130);cv2.rectangle(im,(int(x-9),int(h)),(int(x+9),int(y1-2)),c,-1);cv2.rectangle(im,(int(x-9),int(h)),(int(x-5),int(y1-2)),tuple(min(255,z+70) for z in c),-1);cv2.line(im,(int(x-26),int(yl)),(int(x+26),int(yl)),INK,6);cv2.line(im,(int(x-26),int(yl)),(int(x+26),int(yl)),(255,214,90),3);return yl
SC_=Z.Scan(244,204,122,6,10,206,.74,126,112,.95);_k=SC_.k;_g=SC_.g
def _mass():
    s=SC_;E=s.E.copy();x,y=s.x-s.cx,s.y-s.cy;d=np.hypot(x/(56*_k),y/(42*_k))+.07*_g;E=np.where(d<1.35,.02,E);E=np.where(np.abs(d-1)<.06,.72,E);E=np.where(d<.94,.40+.10*_g,E)
    for a,b,r in((-22,-8,15),(20,10,12),(10,-20,9)):q=np.hypot(x-a*_k,(y-b*_k)*1.2)/(r*_k)+.12*_g;E=np.where(q<1,.03,E);E=np.where(np.abs(q-1)<.12,.62,E)
    s.E=E;s.ov=s.ov*0+9
_mass()
def scan(t,mark=0.):
    im=LAB.copy();s=SC_.img(t,0);
    if mark>0:cv2.ellipse(s,(126,112),(int(68*mark),int(52*mark)),0,0,360,(255,214,90),2)
    Z.monitor(im,s,t,28,96);return im
def slip(t,a,head,line,ok=True):
    o=np.zeros((150,190,3),np.uint8);o[:]=ramp(np.clip(.88+.02*noise(150,190,3,4),0,.99),hx(CRM),.8);o[:32]=(36,96,110);txt(o,(95,17),head,VT(32),(255,250,238),'mm')
    for i in range(3):cv2.line(o,(18,112+i*11),(150-30*i,112+i*11),(180,168,160),2)
    cv2.rectangle(o,(0,0),(189,149),INK,2);q=t-a
    if q>0:c=(30,140,84) if ok else (200,36,52);cv2.rectangle(o,(24,48),(166,92),c,3);txt(o,(95,71),line,VT(48),c,'mm')
    return o
def _corr():
    """the bright corridor behind the doors, with a last door at its end"""
    im=R_(.80+.03*n3-.0006*Y,'5a7c8a 86a8b2 b4cfd4 dcebea f8fffc');vx,vy=150,262;u=np.abs(X-vx)/96.;w=(Y-vy)/160.;d=np.maximum(u,np.abs(w));fl=(w>u)&(d>.25);ce=(-w>u)&(d>.25);wl=(u>=np.abs(w))&(d>.25)
    im[fl]=R_(.35+.45*d+.10*np.sign(np.sin(16/np.maximum(d,.1))*np.sin((X-vx)/np.maximum(d,.1)*.16)),'3a5a6a 5c8290 8cb0b8 c0d8da ecf6f4')[fl];im[ce]=R_(.95-.35*d+.02*n3,'86a8b2 b4cfd4 dcebea f8fffc ffffff')[ce];im[wl]=R_(np.where(X<vx,.52,.72)+.20*d+.03*n3,'1c5a64 2c7c84 54a4a4 94ccc4 d4ece2')[wl];k=wl&(np.abs(w/np.maximum(u,.01)-.35)<.07);im[k]=(250,214,110)
    for q in(.34,.5,.75):cv2.ellipse(im,(150,int(262-160*q*.97)),(int(40*q),int(8*q)),0,0,360,INK,-1);cv2.ellipse(im,(150,int(262-160*q*.97)),(int(37*q),int(6*q)),0,0,360,(255,252,226),-1)
    cv2.rectangle(im,(126,222),(174,302),INK,2);fillr(im,128,226,172,302,'dcb87c fae6b8 fffbe8',.6,.9,.02,None);fillr(im,134,234,166,302,'5a0a1a 8c1828 c03440 e87068',.8,.5,.02);rect(im,143,244,157,262,(200,230,240),INK,1)
    for s in(-1,1):fillr(im,150+s*62-14,352,150+s*62+14,362,'0c1a4c 1a3a90 3c6cd0 88aeee',.9,.6,.02);[cv2.line(im,(150+s*62+e,362),(150+s*62+e,384),INK,3) for e in(-11,11)]
    return im
CORR=_corr()
def doors(t,sign,op=0.,pal='0c1a4c 1a3a90 3c6cd0 88aeee d6e6fc'):
    im=R_(.72+.03*n3+.05*n24-.0005*Y,'5a7c8a 86a8b2 b4cfd4 dcebea f8fffc');fl=Y>420;im[fl]=R_(.62-.002*(Y-420)+.05*np.sin(X*.2+n8),'3a5a6a 5c8290 8cb0b8 c0d8da ecf6f4')[fl];rect(im,50,138,250,424,(30,40,60));im[142:422,54:246]=CORR[142:422,54:246]
    for s in(-1,1):w=96*(1-.86*op);x0=54 if s<0 else 246-w;fillr(im,x0,142,x0+w,422,pal,.80,.45,.03);(rect(im,x0+w/2-15,190,x0+w/2+15,260,(200,230,240)) if w>50 else None)
    fillr(im,34,84,266,132,pal,.40,.18,.02);txt(im,(151,109),sign,VT(48) if len(sign)<9 else VT(48),(255,250,238),'mm');return im
def arrows(im,t,y=452,c=(255,214,90)):
    for i in range(5):x=int((i*64+t*170)%320)-20;poly(im,[(x-12,y+26),(x+12,y+8),(x+4,y+4),(x+34,y-10),(x+30,y+18),(x+22,y+12),(x-2,y+30)],c,INK,2)
def hud(v,n):
    """the score: days bloated, always there"""
    x,y,w,h=12,22,246,34;v[y+3:y+h+3,x+3:x+w+3]=(6,6,14);v[y-1:y+h+1,x-1:x+w+1]=(8,8,18);v[y:y+h,x:x+w]=(30,26,58);v[y:y+2,x:x+w]=(176,160,212);txt(v,(x+7,y+18),'DAYS BLOATED',VT(32),(232,224,250),'lm')
    for i in range(8):
        a=x+163+int(i*10.1);on=i<n;v[y+9:y+27,a:a+8]=(226,40,58) if on else (62,54,96)
        if on:v[y+9:y+11,a:a+8]=(255,140,140);[cv2.line(v,(a+2,y+(14 if f>0 else 22)),(a+6,y+(22 if f>0 else 14)),(255,240,236),1) for f in(1,-1)]
