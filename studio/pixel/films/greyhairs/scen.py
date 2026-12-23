"""places and pieces for greyhairs"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
HERE='/home/claude/px/vid/greyhairs/'
X,Y=X_,Y_;TL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];XV,YV=X[:VH,:VW],Y[:VH,:VW];TV=TL[:VH,:VW];INK=(18,8,30);WH=(246,241,226)
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
n2,n7,n20=noise(H,W,2,3),noise(H,W,7,4),noise(H,W,20,5)
FILM=pk('film');SECT=pk('sect');AGE=pk('age');SQ=pk('squash');CAU=pk('cauda');PEL=pk('pelv');GT=pk('glasst');GT['her']=pk('herg');ROOM=pk('room')
POST,HER,RUN,PAT,ACHE,OKB,WALKB,FRONT,FROK,WEAK,SCAN,BED,SCALE,FALL,HEAD=[pk(n) for n in('post','her','run','pat','ache','okb','walkb','front','frontok','weak','scan','bed','scale','fall','head')]
LAB=dict(ANN=9,NUC=10,ROOT=7,CSF=5)
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
def box(v,x0,y,w,h,col):v[y+3:y+h+3,x0+3:x0+w+3]=(6,6,10);v[y-2:y+h+2,x0-2:x0+w+2]=(18,16,24);v[y:y+h,x0:x0+w]=(20,16,44);v[y:y+2,x0:x0+w]=col
def shade(im,k,f):im[k]=(im[k]*f).astype(np.uint8)
def floorsh(im,x,y,rx,ry,al=.75):k=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(TL<al);im[k]=(im[k]*np.array([.42,.38,.55])).astype(np.uint8)
# ---- lane
LANE=pk('lane').astype(float);LW=LANE.shape[1]
_y,_x=np.mgrid[0:520,0:LW];_g=(_y>407)&(LANE.sum(-1)>560);_n=noise(520,LW,3,2)
_gy=np.maximum(_y-405,0);_row=np.floor(np.sqrt(_gy*2.2));_j=(np.abs(np.sqrt(_gy*2.2)%1)<.13)|(np.abs(((_x+(_row%2)*34)/68)%1)<.022)
LANE[_g]=(LANE*np.array([.90,.80,.76])*(1+.05*_n[...,None]))[_g];_k=_g&_j;LANE[_k]=(LANE*np.array([.80,.76,.84]))[_k];LANE=LANE.clip(0,255).astype(np.uint8)
def lane(o):o=int(o)%(LW-300);return LANE[:,o:o+300].copy()
_dk=LANE.astype(float);_gr=(_dk@np.array([.3,.59,.11]))[...,None];DUSK=np.clip(_dk*np.array([.26,.26,.46])+_gr*np.array([.05,.08,.20]),0,255).astype(np.uint8)
_bl=cv2.resize(cv2.resize(DUSK,None,fx=1/7,fy=1/7,interpolation=cv2.INTER_AREA),(LW,520),interpolation=0)
def dusk(o):o=int(o)%(LW-300);return DUSK[:,o:o+300].copy()
def blur(o):o=int(o)%(LW-300);return _bl[:,o:o+300].copy()
PS=140/(360/2.02)
def walker(im,d,x,sc=PS,foot=424,al=None):
    y=foot-(345.7-180)*sc if d['m'].shape[0]==360 else foot;floorsh(im,x-4,foot,46*sc/PS,7);return put(im,d['im'],d['m'],x,y,sc,al=al),y
def spinepos(d,x,y,sc):
    h,w=d['m'].shape;p=d['pts']
    if 'navel' in p:px,py=p['navel'][0]+14,p['navel'][1]-14
    else:px,py=p['sp'][0]-6,p['sp'][1]-5
    return x+(px-w/2)*sc,y+(py-h/2)*sc
BL=hx('0a1444 10246a 1c3c94 2c5cbc 4a88d6 7ebaec b8e2fa')
def glassim(a,m,dark=.95):
    l=(a@np.array([.3,.59,.11]))/255.;h,w=l.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];z=BL[np.clip((np.clip(l*dark,0,.99)*7+bb*.8).astype(int),0,6)];z[(a.max(-1)<44)]=(150,214,250);return z
_sm={}
def smallspine(k,sc):
    q=(k,round(sc,3))
    if q not in _sm:
        s=SECT[k];L=s['L'];keep=np.isin(L,(9,10,11,12,5,7,8,6,15));a=s['im'].astype(np.float32);a=a*1.35+25;m=keep.astype(np.float32);f=1000*sc/ (520/.52)/1.;w,h=max(4,int(300*f)),max(4,int(520*f));A=cv2.resize(a*m[...,None],(w,h),interpolation=cv2.INTER_AREA);M_=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA);_sm[q]=((A/np.maximum(M_,.01)[...,None]).clip(0,255).astype(np.uint8),M_>.35)
    return _sm[q]
def people(im,L,glass=None,t=0):
    """L: [(kind,sprite,x)] ; glass = mask of the canvas where the scanner looks through them"""
    G=None
    for k,d,x in L:
        M_,y=walker(im,d,x)
        if glass is not None:
            if G is None:G=blurdark(im)
            g=np.zeros_like(im);mm=put(g,glassim(d['im'],d['m']),d['m'],x,y,PS);G[mm]=g[mm];sx,sy=spinepos(d,x,y,PS);a,m=smallspine(k,.140);put(G,a,m,sx,sy,1.)
    if glass is not None and G is not None:im[glass]=G[glass]
    return im
def blurdark(im):a=im.astype(float);g=(a@np.array([.3,.59,.11]))[...,None];return np.clip(g*np.array([.10,.20,.42])+np.array([4,10,34]),0,255).astype(np.uint8)
def scanframe(im,x0,y0,x1,y1,t):
    """the scanner window: steel rim, corner lamps, running light"""
    x0,y0,x1,y1=[int(a) for a in(x0,y0,x1,y1)];I,d=ID_(im)
    for w,c in((7,(14,18,44)),(6,(206,220,236)),(4,(140,160,190)),(2,(40,220,230)),(1,(210,255,255))):d.rectangle((x0-w,y0-w,x1+w,y1+w),outline=c)
    for a,b in((x0,y0),(x1,y0),(x0,y1),(x1,y1)):d.rectangle((a-9,b-9,a+9,b+9),fill=(236,242,248),outline=(14,18,44));d.rectangle((a-4,b-4,a+4,b+4),fill=(255,190,60) if int(t*8)%2 else (255,240,170),outline=(90,50,10))
    im[:]=np.array(I);yy=int(y0+((t*1.4)%1)*(y1-y0));k=(np.abs(Y-yy)<5)&(X>x0)&(X<x1)&(TL<.9-np.abs(Y-yy)*.16);im[k]=np.clip(im[k]*.4+np.array([110,240,255])*.7,0,255)
def ring(v,x,y,r,t,col=(255,214,90),k=1.):
    for w,c in((5,(30,12,30)),(3,col)):cv2.ellipse(v,(int(x),int(y)),(int(r),int(r*.72)),-14,0,int(360*k),c,w)
# ---- close look into one body from the side; front on the left
CK=dict(post=(3,1),her=(4,0),run=(3,1),pat=(3,1))
TINT=dict(post=(70,150,255),her=(170,90,250),run=(255,140,50),pat=(40,210,170));_gb={}
def gbody(k):
    """glass body: bright rim, dark clear middle, a breath of the shirt colour"""
    if k not in _gb:
        g=GT[k];h=cv2.morphologyEx(g['m'].astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;d=cv2.distanceTransform(np.pad(h,((1,1),(1,1)),mode='edge').astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1];l=gf((g['im']@np.array([.3,.59,.11]))/255.,1.2);v=.10+.80*np.exp(-d/13.)+.30*(l-.35)*np.exp(-d/50.)+.02*n2;z=ramp(np.clip(v,0,.99),BL.astype(np.uint8),.85).astype(float);t_=np.array(TINT[k],float);z=z*.72+t_*(.10+.42*np.clip(v,0,1)[...,None]);e=(cv2.dilate(h.astype(np.uint8),np.ones((3,3)))>0)&~h;_gb[k]=(z.clip(0,255).astype(np.uint8),h,e)
    return _gb[k]
def torso(k,t,scroll,glow=0.):
    im=blur(scroll);z,h,e=gbody(k);im[h]=z[h];im[e]=(214,242,255)
    s=SECT[k];m=(s['L']!=0)&~np.isin(s['L'],(2,));mm=(s['L']==2)&(TL<.55);kk=m|mm;im[kk]=s['im'][kk]
    if glow>0:
        q=s['q'][1];D=np.hypot((X-q[0]-26)*.9,(Y-q[1]+26)*.62);p=.75+.25*math.sin(t*9);kg=h&(TL<glow*p*np.clip(1.15-D/92,0,1));im[kg]=np.clip(im[kg]*.45+np.array([255,64,50])*.62,0,255)
    f=(s['L']==7)&(((Y*1.0+X*.3-t*90)%34)<5);im[f]=(255,250,200);return im
def dq(k):return SECT[k]['q'][CK[k][1]]
# ---- the discs close
def deep(d,t,seed=0):
    im=DEEP.copy()
    for i in range(26):
        r=np.random.default_rng(i);x=(r.uniform(0,300)+t*r.uniform(-8,8))%300;y=(r.uniform(0,520)-t*r.uniform(5,16))%520;cv2.circle(im,(int(x),int(y)),int(r.integers(1,4)),[(60,40,120),(90,60,160),(40,90,150)][i%3],-1)
    m=d['m'];im[m]=d['im'][m];L=d['lab'];f=(L==7)&(((Y+X*.4-t*70)%46)<6);im[f]=(255,252,214);k=(L==10)&(((X+Y*.6+t*26)%70)<7)&(TL<.4);im[k]=np.clip(im[k].astype(int)+34,0,255);return im
DEEP=bgd('0c0824 1a1040 2c1a5e 40287e 5a3a9c',5,(60,420,140))
def arrow(v,x,y,dy,col=(255,226,110)):
    s=1 if dy>0 else -1;L=abs(dy);P=np.array([(x-6,y),(x+6,y),(x+6,y+s*(L-14)),(x+14,y+s*(L-14)),(x,y+s*L),(x-14,y+s*(L-14)),(x-6,y+s*(L-14))],np.int32);cv2.fillPoly(v,[P+2],(16,8,30));cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(40,18,30),1)
# ---- light box close
def _panel():
    v=.90+.02*n7-.10*np.clip(np.abs(X-150)/190,0,1)**2;im=ramp(np.clip(v,0,.99),hx('8ec4e0 b4dcee d2eef8 e8f8fc f6fdfe ffffff'),.6);k=(Y<34)|(Y>478)|(X<10)|(X>290);im[k]=ramp(np.clip(.55+.22*np.sin(Y/7.)*(Y<34)-.15*(Y>478)+.05*n2,0,.99),hx('1a2034 2a3350 3d496c 536286 6c7c9e 8898b4 a6b4ca'),.8)[k]
    e=(np.abs(Y-34)<1.5)|(np.abs(Y-478)<1.5)|(np.abs(X-10)<1.2)|(np.abs(X-290)<1.2);im[e&(X>8)&(X<292)&(Y>32)&(Y<480)]=(14,16,34);return im
PANEL=_panel()
def _film():
    a=FILM['im'];h,w=a.shape[:2];o=np.zeros((h+26,w+20,3),np.uint8)+np.uint8([8,10,18]);o[14:14+h,10:10+w]=a;o[:2]=o[-2:]=(60,72,96);o[:,:2]=o[:,-2:]=(60,72,96);return o
FLM=_film();FQ=[(x+10,y+14) for x,y in FILM['q']]
def film_at(im,cx,cy,sc,rot=0.,circ=0.,sh=True):
    a=FLM;h,w=a.shape[:2]
    if circ>0:
        a=a.copy();x,y=FQ[1];x-=-10
        for wd,c in((6,(120,8,20)),(4,(255,48,58))):cv2.ellipse(a,(int(x),int(y)),(36,25),-18,-60,-60+int(385*circ),c,wd)
    m=np.ones((h,w),bool)
    if sh:s=np.zeros_like(im);k=put(s,a,m,cx+5,cy+7,sc,rot);im[k]=(im[k]*.55).astype(np.uint8)
    put(im,a,m,cx,cy,sc,rot);r=math.radians(-rot);x,y=FQ[1];x,y=(x-w/2)*sc,(y-h/2)*sc;return cx+x*math.cos(r)-y*math.sin(r),cy+x*math.sin(r)+y*math.cos(r)
def clips(im,y=30):
    for x in(84,216):im[y+3:y+25,x-15:x+19]=(im[y+3:y+25,x-15:x+19]*.5).astype(np.uint8);im[y:y+22,x-16:x+16]=(10,40,60);im[y+1:y+21,x-15:x+15]=(24,140,150);im[y+1:y+6,x-15:x+15]=(120,224,220);im[y+17:y+21,x-15:x+15]=(10,84,100)
# ---- the pain gauge, and years
def pain(v,t,n,y=26,x=14,w=150):
    n=float(n);c=(60,214,150) if n<1.5 else (255,176,50) if n<5 else (255,64,76);box(v,x,y,w,34,c);txt(v,(x+7,y+18),'PAIN',VT(32),(232,226,246),'lm')
    for i in range(8):
        a=x+62+i*10.6;on=i<round(n);v[y+9:y+27,int(a):int(a)+8]=c if on else (44,40,84)
        if on:v[y+9:y+12,int(a):int(a)+8]=tuple(min(255,q+70) for q in c)
    if n<.5 and int(t*3)%2:v[y+9:y+27,x+62]=c;v[y+9:y+27,x+147-1]=c;v[y+9,x+62:x+147]=c;v[y+26,x+62:x+147]=c
def years(v,k,t,x=172,y=26,w=84):
    """sun and moon racing over, a small strip fills"""
    box(v,x,y,w,34,(255,214,90));a=t*9;cx,cy=x+w/2,y+30
    for j in(0,1):
        u=a+j*math.pi;px,py=cx+30*math.cos(u),cy-20*math.sin(u)
        if py<y+30 and px>x+7 and px<x+w-7:
            if j==0:cv2.circle(v,(int(px),int(py)),6,(255,206,70),-1);cv2.circle(v,(int(px)-1,int(py)-1),3,(255,244,180),-1)
            else:cv2.circle(v,(int(px),int(py)),6,(214,224,250),-1);cv2.circle(v,(int(px)+3,int(py)-1),5,(20,16,44),-1)
    v[y+28:y+32,x+4:x+w-4]=(44,40,84);v[y+28:y+32,x+4:x+4+max(1,int((w-8)*k))]=(255,214,90)
def tick(v,x,y,r=13,col=(24,160,108)):
    r=int(r)
    cv2.circle(v,(int(x)+1,int(y)+2),r+2,(8,6,20),-1);cv2.circle(v,(int(x),int(y)),r+1,(255,255,255),-1);cv2.circle(v,(int(x),int(y)),r-1,col,-1);k=r/13;P=[(x-6*k,y),(x-2*k,y+5*k),(x+7*k,y-6*k)];cv2.polylines(v,[np.array(P,np.int32)],False,(255,255,255),max(2,int(3*k)))
def lens(v,k,x,y,r,t,col):
    r=int(r)
    if r<5:return
    a=SECT[k+'_l']['im'];a=np.where(a.sum(-1,keepdims=True)==0,np.uint8([58,34,112]),a);a=cv2.resize(a,(2*r,2*r),interpolation=0);D=np.hypot(XV-x,YV-y);v[np.hypot(XV-x-2,YV-y-3)<r+4]=(14,8,34);v[D<r+4]=INK;v[D<r+3]=col;v[D<r+.5]=INK;ys,xs=np.nonzero(D<r-.8);v[ys,xs]=a[np.clip(ys-int(y)+r,0,2*r-1),np.clip(xs-int(x)+r,0,2*r-1)]
# ---- red flags
def flag(v,x,y,t,up,dim=0,s=1.):
    """pole at x, cloth flying to the right; up 0..1 raised"""
    if up<=0:return
    h=int(40*s);w=int(27*s);cv2.line(v,(x,y),(x,y+h),(12,8,24),5);cv2.line(v,(x,y),(x,y+h),(214,222,236),3);cv2.line(v,(x-1,y),(x-1,y+h),(255,255,255),1);cv2.circle(v,(x,y-1),3,(255,214,90),-1);y0=y+2+int((1-up)*(h-14*s))
    for i in range(w):
        k=i/w;o=int(round(2.6*k*math.sin(t*9-i*.42+x)));hh=int(19*s)
        if up<.98:hh=int(hh*(.5+.5*up))
        sh=.82+.24*math.cos(t*9-i*.42+x);c=np.array([226,30,48])*sh if not dim else np.array([70,58,96])*sh;a,b=y0+o,y0+o+hh;X_v=x+2+i
        if 0<=X_v<VW:v[a:b,X_v]=np.clip(c,0,255);v[a:a+2,X_v]=np.clip(c*1.35+20,0,255);v[a-1,X_v]=(24,6,18);v[b,X_v]=(24,6,18)
    v[y0:y0+int(19*s),min(VW-1,x+2+w)]=(24,6,18)
def flags(v,t,T,down=None):
    """six places along the top; T = times each one goes up"""
    for i,t0 in enumerate(T):
        up=ss(t,t0,t0+.16)
        if down is not None:up*=1-ss(t,down+i*.04,down+.16+i*.04)
        x=16+i*42;cv2.line(v,(x,28),(x,68),(12,8,24),5);cv2.line(v,(x,28),(x,68),(150,160,186),3);cv2.circle(v,(x,27),3,(200,170,80),-1);flag(v,x,28,t,up)
# ---- backdrops for the six questions
def back(p,seed,glow):return bgd(p,seed,glow)
BFEV=back('2a0818 4c1024 7a1c30 a83440 d05a50 ee8a66',3,(150,200,120));BWEI=None
def _tiles():
    u,w_=((X+Y*.24)/54)%1,((Y-X*.10)/46)%1;q=(np.floor((X+Y*.24)/54)+np.floor((Y-X*.10)/46))%2;v=.50+.16*q+.06*n2+.10*(1-Y/520);im=ramp(np.clip(v,0,.99),hx('2a1a4a 40296a 5a3e8c 785aac 9a7cc8 bca4de dccdf0'),.8);im[(u<.035)|(w_<.04)]=(38,24,66);return im
BWEI=_tiles()
def _desk():
    v=.42+.14*np.sin(Y*.55+5*n20+.5*n7)+.10*n7+.08*(1-Y/520);return ramp(np.clip(v,0,.99),hx('081c2a 0e2c3e 164056 205870 30748a 4c94a6 78b6c2'),.8)
BDES=_desk()
def _night():
    im=ramp(np.clip(.34+.08*n20+.03*n2+.18*np.exp(-(((X-86)**2+(Y-120)**2)/9000.)),0,.99),hx('060a24 0c1438 142050 1e306e 2e4690 4664b4'),.9);z=(X>34)&(X<136)&(Y>52)&(Y<184);im[z]=ramp(np.clip((Y-52)/150+.04*n2,0,.99),hx('0a1034 141e54 22327a 384ea0'),.9)[z];r=np.random.default_rng(3)
    for i in range(24):im[int(r.uniform(58,178)),int(r.uniform(38,132))]=(230,236,255)
    d=np.hypot(X-98,Y-96);im[d<19]=(246,240,210);im[(np.hypot(X-104,Y-101)<5)|(np.hypot(X-92,Y-88)<3)]=(214,204,170)
    for a,b,c_,e in((28,40,46,190),(130,142,46,190),(28,142,46,56),(28,142,180,196),(82,88,56,180),(34,136,112,118)):im[c_:e,a:b]=(196,206,232);im[c_:c_+2,a:b]=(240,246,255)
    k=(Y>380);im[k]=ramp(np.clip(.4+.05*n7-.2*(Y-380)/140,0,.99),hx('0a0828 140f3c 201a56 322a74'),.8)[k];return im
BNIG=_night();BSCN=back('031a26 06303e 0c4a58 146a74 2a9094 54b8b4',8,(130,190,130));BCAU=back('16061c 2a0a30 440f42 641a52 86305e',9,(150,280,150))
def _folder():
    """old hospital file, tab and stamp"""
    w,h=214,236;I=Image.new('RGB',(w,h),(0,0,0));d=ImageDraw.Draw(I);m=Image.new('L',(w,h),0);e=ImageDraw.Draw(m);e.polygon([(0,26),(8,2),(92,2),(102,26),(w-1,26),(w-1,h-1),(0,h-1)],fill=1);yy,xx=np.mgrid[0:h,0:w];nn=noise(h,w,3,5);a=ramp(np.clip(.60+.06*nn+.10*(1-yy/h)-.12*(yy>h-10),0,.99),hx('8a5a14 b47c20 d8a236 f0c45a fadc88 fff0ba'),.8);a[26:28]=(255,244,200);a[28:29]=(130,84,20)
    I=Image.fromarray(a);d=ImageDraw.Draw(I);d.rectangle((16,46,w-16,88),fill=(250,246,232),outline=(70,44,20));
    for i in range(3):d.line((24,56+i*11,w-(26 if i<2 else 90),56+i*11),fill=(150,150,176),width=2)
    d.text((14,3),'OLD',font=VT(32),fill=(70,40,16)) if 0 else None
    S=Image.new('RGBA',(170,64),(0,0,0,0));q=ImageDraw.Draw(S);q.rectangle((2,2,167,61),outline=(196,24,44,255),width=4);q.text((85,33),'CANCER',font=VT(48),fill=(196,24,44,255),anchor='mm');S=S.rotate(9,expand=True,resample=0);I.paste(S,(16,120),S);a=np.array(I);m=np.array(m)>0;k=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));a[k]=(40,22,14);return a,m
FOLD=_folder()
def thermo(im,x,y,k,t):
    I,d=ID_(im);ol=(30,8,22);d.rounded_rectangle((x-13,y-120,x+13,y+30),13,fill=(238,244,250),outline=ol,width=2);d.ellipse((x-22,y+14,x+22,y+58),fill=(238,244,250),outline=ol,width=2);d.rectangle((x-10,y+6,x+10,y+24),fill=(238,244,250));top=int(y+20-126*k);d.rectangle((x-5,top,x+5,y+30),fill=(230,30,48));d.ellipse((x-15,y+21,x+15,y+51),fill=(230,30,48));d.rectangle((x-5,top,x-3,y+30),fill=(255,130,130));d.ellipse((x-10,y+25,x-3,y+32),fill=(255,170,170))
    for i in range(9):d.line((x+6,y-104+i*13,x+(12 if i%2 else 10),y-104+i*13),fill=ol)
    im[:]=np.array(I)
