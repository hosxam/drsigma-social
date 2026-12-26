"""places and props: home kitchen, corridor, theatre doors, drip pole, scan screen, whole womb on the dark tiled wall, the two tile rows of the score"""
from sec import *
def ldx(n):
    try:return ld(n)
    except FileNotFoundError:return ld('hook')
HOOK,BEL,STA,TEAM,RUSH,RIDE,FACE,WOM,PLAC=[ldx(n) for n in('hook','belly','stand','team','rush','ride','face','womb','pla')]
TL=lambda T,s,ox=0.,oy=0.,h=H,w=W:u8(tile((np.arange(w)[None]+ox)/T+0*np.arange(h)[:,None],-(np.arange(h)[:,None]+oy)/T+0*np.arange(w)[None],s,np.tile(B8,(h//8+1,w//8+1))[:h,:w]))
PLP=hx('10122e 1a1e44 262c5a 343c70 444e86 58649a 7280ae 92a0c4');WDP=hx('1e0c0a 361814 50281e 6c3a28 885036 a26a48 bc865e d2a27a e4bc98')
def rect(im,x0,y0,x1,y1,p,v=None,line=INK):
    k=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);v=.62-.25*(Y-y0)/max(1,y1-y0) if v is None else v;im[k]=ramp(np.clip(v,0,.99)+0*X,hx(p) if isinstance(p,str) else p,.85)[k]
    if line is not None:e=k&~((X>=x0+1.5)&(X<x1-1.5)&(Y>=y0+1.5)&(Y<y1-1.5));im[e]=line
    return k
# ------------------------------------------------ backdrop of the inside: the same tiles, in the dark
_s=.02+.16*np.exp(-(((X-70)/130)**2+((Y-90)/170)**2));DARKT=u8(TL(60,_s,8,20)*np.array([.30,.34,.52])+[4,4,14])
def motes(im,t,n=20,c=(150,170,230)):
    r=np.random.default_rng(5)
    for i in range(n):x=(r.uniform(0,W)+7*math.sin(t*.7+i))%W;y=(r.uniform(0,H)-t*r.uniform(5,14))%H;im[int(y):int(y)+2,int(x):int(x)+2]=c
def lay(im,a):k=a[...,3]>0;im[k]=a[...,:3][k]
WO=WOM['w'];WF=WOM['f'];CRV=(WO[0]['os'][0],WO[0]['os'][1]+26)
def along(P,u):i=cl(u)*(len(P)-1.001);j=int(i);return P[j]+(P[j+1]-P[j])*(i-j)
PCX,PCY=WO[0]['c']
def wide(t,lift,oxy=1.,dim=0.,scanf=False):
    """whole womb. lift 0..1, dim: how much of the baby's light has gone"""
    im=DARKT.copy();motes(im,t);i=int(round(cl(lift)*(len(WO)-1)));k=WO[i];lay(im,k['back']);f=WF[int(t*1.1)%len(WF)];b=2*math.sin(t*1.2);z=np.zeros((H,W),bool);A=np.float32([[1,0,0],[0,1,b]]);mm=cv2.warpAffine(f['m'].astype(np.uint8),A,(W,H),flags=0)>0;aa=cv2.warpAffine(f['im'],A,(W,H),flags=0)
    c=(170,214+b);g=np.hypot(X-c[0],(Y-c[1])*.8);q=(1-dim)*(.92+.08*math.sin(t*4))
    gl=(k['back'][...,3]>0)&(BB<.85*q*np.exp(-(g/78.)**2));im[gl]=u8(im[gl]*.45+np.array([255,244,190])*.58)
    P=spline([(PCX+22+14*lift,PCY-4),(PCX+44,PCY-26),(PCX+78,PCY-34),(PCX+104,PCY-8),(PCX+100,PCY+30),(f['navel'][0]+6,f['navel'][1]+b)],20);P=P+np.stack([1.5*np.sin(np.arange(len(P))/14.+t*1.4),0*np.arange(len(P))],1)
    rope(im,P,5.2,t*16*(1-.8*dim));im[mm]=u8(aa[mm]*np.array([1.06-.46*dim,1.0-.34*dim,.97-.07*dim]))
    lay(im,k['pl'])
    if lift>.05:
        dk=k['plm']&(k['pw']<lift);z=dk&(BB<.8);im[z]=u8((im[z]@np.array([.3,.59,.11]))[:,None]*np.array([.62,.56,.86])+[14,10,34])
        gm=k['gap'];im[gm]=k['gapim'][gm]
        ys,xs=np.nonzero(gm);r=np.random.default_rng(4)
        if len(ys)>60:
            for j in range(18):n=r.integers(len(ys));cv2.circle(im,(int(xs[n]+1.5*math.sin(t*5+j)),int(ys[n]+2*math.cos(t*4+j*2))),2,(216,62,54),-1);
    lay(im,k['wall'])
    if oxy>0:
        for j in range(22):
            u=(t*.34+j/22)%1;yy=PCY+62*(((j*.618)%1)-.5)*2
            if u<.25:
                if lift>.05 and abs(yy-PCY)<62*.8*min(1,lift*1.6):continue
                q=u/.25;x=lp(PCX-34,PCX+10,q);y=yy
            elif u<.36:
                if lift>.05 and abs(yy-PCY)<62*.8*min(1,lift*1.6):continue
                q=(u-.25)/.11;x=lp(PCX+10,P[0][0],q);y=lp(yy,P[0][1],q)
            else:
                if dim>0 and (j*.377)%1<dim:continue
                x,y=along(P,(u-.36)/.64)
                if mm[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]:continue
            ball(im,x,y,3,OXY,(14,30,70))
    return im
for i_,k_ in enumerate(WO):
    ys_=np.abs(Y-PCY)/62.;k_['pw']=ys_
# ------------------------------------------------ the scan of the same womb
def _scan():
    k=WO[0];L=np.full((H,W),.10);L[k['wall'][...,3]>0]=.50;L[k['back'][...,3]>0]=.05;f=WF[0];g=(f['im']@np.array([.3,.59,.11]))/255.;L[f['m']]=(.16+.55*g)[f['m']];pl=k['plm'];L[pl]=.47
    for m in(f['m'],pl,k['back'][...,3]>0):e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);L[e]+=.25*(np.gradient(gaussian_filter(m.astype(float),2),axis=0)[e]>.0)+.12
    r=np.random.default_rng(2);n=gaussian_filter(r.standard_normal((H,W)),(.7,1.3));n/=n.std();n2=nz(6,4);L=L*(1+.42*n+.18*n2)+.03*np.abs(n);d=np.hypot(X-150,(Y+70));a=np.degrees(np.arctan2(X-150,Y+70));fan=(d>95)&(d<530)&(np.abs(a)<36)
    im=ramp(np.clip(L*(1.05-.0006*(d-95)),0,.99),hx('04070c 101820 22303a 3a4c58 566c78 78909a a0b6bc cadadc f2fafa'),.9).astype(np.uint8);im[~fan]=(4,7,12);e=np.abs(np.abs(a)-36)<.25;im[e&(d>95)&(d<530)]=(60,80,92);return im,fan
SCAN,FAN=_scan()
def bezel(v,col=(206,214,224)):
    v[:, :8]=col;v[:,-8:]=col;v[:8]=col;v[-26:]=col;v[8:-26,8:10]=INK;v[8:-26,-10:-8]=INK;v[8:10,8:-8]=INK;v[-28:-26,8:-8]=INK
    v[-26:-24]=(240,244,248);v[:, :2]=(150,160,176);v[:,-2:]=(120,130,150);cv2.circle(v,(VW-22,VH-13),5,INK,-1);cv2.circle(v,(VW-22,VH-13),3,(70,220,150),-1)
# ------------------------------------------------ home kitchen
def _kit():
    im=np.zeros((H,W,3),np.uint8);sh=.40+.20*np.exp(-(((X-210)/110)**2+((Y-90)/150)**2));im[:]=u8(TL(38,sh,6,12)*np.array([.86,.88,1.0]));k=Y<70;im[k]=ramp(np.clip(.52+.06*nz(20,3),0,.99),PLP,.9)[k];rect(im,-2,68,302,76,hx('04241c 083a2c 0e523c 176c4e 288864 46a47e'))
    # window with a dusk sky
    rect(im,14,96,96,214,hx('6a7286 9aa2b2 c8ced8 eceef2 ffffff'),.8);kk=rect(im,21,103,89,207,hx('2a2c68 4a3e80 7c5490 b8708c e8967c fcc07c'),(Y-103)/118.);
    for i,(x,h) in enumerate(((22,26),(34,40),(47,22),(58,50),(70,30),(80,38))):
        z=(X>=x)&(X<x+11)&(Y>207-h)&(Y<207);im[z]=(34,28,66)
        for a in range(3):
            if (i+a)%2:im[int(207-h+6+a*8):int(209-h+6+a*8),x+3:x+6]=(255,214,120)
    im[103:207,53:57]=(224,228,236);im[153:157,21:89]=(224,228,236)
    # shelf and jars
    rect(im,196,196,302,204,WDP)
    for x,w,h,p in((206,20,30,'4a2404 9c580e de9a26 fad068 fff2c8'),(232,16,24,'04241c 0e523c 288864 70c09c d0eedc'),(254,22,34,'0a1650 183690 3a68c8 88ace8 e8f2ff'),(280,18,26,'5a5a74 9c9aa8 d0cac8 f8f3e6 ffffff')):rect(im,x,196-h,x+w,196,p,.72-.03*np.abs(X-x-w*.35));rect(im,x+2,190-h,x+w-2,197-h,WDP)
    # counter, kettle, cups
    rect(im,176,318,302,330,hx('5a5a74 9c9aa8 d0cac8 f8f3e6 ffffff'),.75);rect(im,182,330,302,450,hx('0a1238 0e1c52 162a6e 223c8c 3454a8 5072c0'),.55+.04*nz(12,4));rect(im,190,342,240,440,hx('0a1238 0e1c52 162a6e 223c8c 3454a8 5072c0'),.68);rect(im,248,342,298,440,hx('0a1238 0e1c52 162a6e 223c8c 3454a8 5072c0'),.68);rect(im,226,380,236,396,'9c580e f0b840 fff2c8');rect(im,252,380,262,396,'9c580e f0b840 fff2c8')
    r=((X-262)/22.)**2+((Y-298)/20.)**2;k=r<1;im[k]=ramp(np.clip(.8-.5*r+.02*(262-X),0,.99),hx('28343e 566474 8c9aa8 c2ccd4 f4f8fa'),.85)[k];im[np.abs(r-1)<.10]=INK;cv2.ellipse(im,(262,280),(15,14),0,180,360,INK,5);cv2.ellipse(im,(262,280),(15,14),0,180,360,(60,48,60),2)
    k=Y>=450;im[k]=ramp(np.clip(.52+.08*nz(18,6,3)+.10*(np.sin(X/1.+0)*0)-.12*(np.abs(((X+.6*(Y-450)*np.sign(X-150))%46)-23)<1),0,.99),WDP,.9)[k];im[448:451]=INK;return im
KIT=_kit()
def clock(im,x,y,h,m,r=26):
    cv2.circle(im,(x+2,y+3),r+3,(20,20,46),-1);cv2.circle(im,(x,y),r+3,INK,-1);cv2.circle(im,(x,y),r+1,(226,150,38),-1);cv2.circle(im,(x,y),r-3,(252,248,236),-1)
    for i in range(12):a=i*math.pi/6;cv2.line(im,(int(x+(r-8)*math.sin(a)),int(y-(r-8)*math.cos(a))),(int(x+(r-5)*math.sin(a)),int(y-(r-5)*math.cos(a))),INK,2 if i%3==0 else 1)
    for a,l,w in(((h+m/60.)*math.pi/6,r*.45,4),(m*math.pi/30,r*.68,2)):cv2.line(im,(x,y),(int(x+l*math.sin(a)),int(y-l*math.cos(a))),(34,40,110),w)
    cv2.circle(im,(x,y),2,(230,70,60),-1)
# ------------------------------------------------ corridor rushing past, ride past the wall
_dx,_dy=X-150.,Y-196.;_A,_B=78.,118.;_wl=np.abs(_dx)/_A>np.abs(_dy)/_B;_D=np.where(_wl,_A/np.maximum(np.abs(_dx),1),_B/np.maximum(np.abs(_dy),1));_V=np.where(_wl,_dy*_D/_B,_dx*_D/_A)
def corridor(z):
    d=_D*3.2;im=np.zeros((H,W,3));sh=np.clip(.72-.62*np.clip(_D,0,1)**.8,0,1);tw=tile(d*1.1+z*1.1,-_V*1.45,sh*.8,BB-.5);im[:]=tw;k=_wl&(_V<-.30);im[k]=ramp(np.clip(sh*.85,0,.99),PLP,.9)[k];k=_wl&(np.abs(_V+.30)<.035);im[k]=(40,150,108)
    k=~_wl&(_dy>0);im[k]=ramp(np.clip(.30+.55*sh+.10*(((d+z)%1)<.5),0,.99),hx('1c2238 2e3850 48566e 687a92 8ea0b4 b8c6d2 e2eaf0'),.9)[k];k=~_wl&(_dy<=0);im[k]=ramp(np.clip(.2+.6*sh,0,.99),PLP,.9)[k]
    k=~_wl&(_dy<=0)&(np.abs(_V)<.34)&(((d+z*1.)%1.6)<.62);im[k]=ramp(np.clip(.55+.5*sh,0,.99),hx('8ea0c4 c8d4ec f4f8ff ffffff'),.8)[k];k=_D>.93;im[k]=(226,236,250);return u8(im)
def _strip():
    w=900;y,x=np.mgrid[0:H,0:w].astype(float);b=np.tile(B8,(H//8+1,w//8+1))[:H,:w];R=lambda v,p:hx(p).astype(float)[np.clip(np.floor(np.clip(v,0,.99)*len(hx(p))+b*.85+.0),0,len(hx(p))-1).astype(int)]
    im=TL(48,.55+.08*np.sin(x/90.),0,-8,H,w).astype(float);k=y<150;im[k]=R(.60+.10*np.sin(x/70.)-.0008*y,'343c70 444e86 58649a 7280ae 92a0c4 b6c2da')[k];k=(y>=146)&(y<154);im[k]=(36,140,100);im[(np.abs(y-146)<1)|(np.abs(y-154)<1)]=INK
    k=y>=350;im[k]=R(.8-.4*(y-350)/40,'0e523c 176c4e 288864 46a47e')[k];k=y>=372;im[k]=R(.62-.0022*(y-372)+.05*np.sin(x/60.+y/9.),'3a4660 56657e 788aa0 9eb0c0 c6d2dc eaf0f4')[k];im[np.abs(y-350)<1.2]=INK;im[np.abs(y-372)<1.2]=INK
    for x0 in(60,360,660):
        im[24:36,x0:x0+110]=(120,130,170);im[26:34,x0+2:x0+108]=(255,252,236)
    im=u8(im)
    for x0 in(150,600):                                    # signs
        cv2.rectangle(im,(x0,74),(x0+176,122),INK,-1);cv2.rectangle(im,(x0+3,77),(x0+173,119),(22,118,86),-1);cv2.line(im,(x0+20,50),(x0+20,74),INK,3);cv2.line(im,(x0+156,50),(x0+156,74),INK,3);txt(im,(x0+12,98),'MATERNITY',VT(32),(255,255,248),'lm');q=np.array([(x0+140,92),(x0+152,92),(x0+152,84),(x0+167,98),(x0+152,112),(x0+152,104),(x0+140,104)],np.int32);cv2.fillPoly(im,[q],(255,224,120))
    return im
STRIP=_strip()
# ------------------------------------------------ theatre doors
def theatre(t,g):
    """g 0..1 warm light behind the round windows"""
    im=u8(TL(44,.34,3,9)*np.array([.80,.84,1.]));x0,x1,y0=34,266,120;rect(im,x0-9,y0-9,x1+9,H,hx('6a7286 9aa2b2 c8ced8 eceef2'),.62)
    for a,b in((x0,150),(150,x1)):
        rect(im,a,y0,b,H,hx('04342c 0a5044 147060 24907a 42ae94 6ac8ac'),.60+.04*nz(16,5)-.0004*(Y-y0));cx=(a+b)//2;cv2.circle(im,(cx,222),36,INK,-1);cv2.circle(im,(cx,222),34,(206,214,224),-1);cv2.circle(im,(cx,222),29,INK,-1);z=np.hypot(X-cx,Y-222)<28;im[z]=ramp(np.clip(.20+.72*g*np.exp(-((np.hypot(X-150,Y-222)-30)/90.)**2)+.05*np.sin(X/7.+Y/9.+t*2),0,.99),hx('1a2a4a 5a5668 b8845a f0b858 fce08c fff6cc fffef2'),.9)[z]
        rect(im,a+14,330,b-14,360,hx('566474 8c9aa8 c2ccd4 f4f8fa'),.75);rect(im,(b-22 if a==x0 else a+8),262,(b-8 if a==x0 else a+22),312,hx('8c9aa8 c2ccd4 f4f8fa'),.8)
    k=(np.abs(X-150)<3)&(Y>y0);im[k]=u8(im[k]*(1-g)+np.array([255,240,180])*g)
    gl=(BB<.55*g*np.exp(-(np.hypot(X-150,(Y-222)*.9)/115.)**2));im[gl]=u8(im[gl]*.55+np.array([255,226,140])*.5)
    rect(im,62,56,238,102,hx('0a1238 0e1c52 162a6e'),.6);txt(im,(150,80),'THEATRE',VT(32),(255,250,230),'mm');cv2.circle(im,(82,79),8,INK,-1);cv2.circle(im,(82,79),6,(255,90,76),-1);cv2.circle(im,(218,79),8,INK,-1);cv2.circle(im,(218,79),6,(255,90,76),-1)
    return im
# ------------------------------------------------ two bags on one pole: clear drip, and blood in a white pressure sleeve
_NB=TL(56,.30,4,0);NB=cv2.resize(cv2.resize(_NB,(50,87),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);NB=u8(NB*np.array([.62,.68,.92]))
def bags(t,a,b):
    im=NB.copy();im[52:60,20:280]=(150,162,178);im[52:54,20:280]=(230,236,242);im[59:61,20:280]=INK;im[0:56,146:154]=(170,180,196);im[0:56,146:148]=(236,240,244)
    s=2*math.sin(t*2.2)
    def shp(cx):x=X-cx;return np.hypot(np.maximum(np.abs(x)-34,0),np.maximum(np.abs(Y-168)-66,0))-20
    d=shp(82+s);m=(d<0)|((np.abs(X-82-s)<9)&(Y>250)&(Y<276));lv=lp(96,150,cl(a))+1.6*np.sin(X/9.+t*5);v=.70-.004*(X-82)-.0012*(Y-168)+.04*nz(12,3)-.2*np.clip((d+12)/12,0,1)**2;im[m]=ramp(np.clip(v,0,.99),hx('4a7c94 74a8b8 a2ced4 cceae8 ecfaf6 ffffff'),.85)[m];k=m&(Y>lv);im[k]=u8(im[k]*np.array([.70,.92,1.0]));k=m&(np.abs(Y-lv)<1.2);im[k]=(255,255,255)
    e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=INK;rect(im,58+int(s),150,108+int(s),200,'d8e4ea f4f8fa ffffff',.8)
    for i in range(3):im[162+i*12:165+i*12,64+int(s):(100,92,96)[i]+int(s)]=(60,130,190)
    s2=2*math.sin(t*2.2+1);d=shp(212+s2);m=d<4;v=.80-.0045*(X-212)-.001*(Y-168)+.05*np.sin((Y+3*np.sin(X/8.))/5.)-.25*np.clip((d+14)/18,0,1)**2;im[m]=ramp(np.clip(v,0,.99),hx('5a6480 8088a0 a8b0c2 ccd2de e8ecf2 ffffff'),.85)[m];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=INK
    for yy in(112,224):im[yy:yy+7,int(162+s2):int(262+s2)]=(34,60,140);im[yy:yy+1,int(162+s2):int(262+s2)]=INK;im[yy+7:yy+8,int(162+s2):int(262+s2)]=INK
    cx=212+s2;yy=170;x=(X-cx);r=np.where(Y>yy,np.hypot(x,Y-yy)-17,np.abs(x)-17*np.clip((Y-(yy-34))/34.,0,1)**1.0);k=(r<0)&(Y>yy-34);im[k]=ramp(np.clip(.7-.02*x-.012*(Y-yy),0,.99),hx('5a0c18 9a1c26 d03a3c f07060'),.8)[k];e=k&(cv2.erode(k.astype(np.uint8),np.ones((3,3)))==0);im[e]=(60,8,20);cv2.circle(im,(int(cx-6),yy+2),3,(255,196,180),-1)
    for cx,on,c in((82+s,a,(170,226,240)),(212+s2,b,(196,206,222))):
        cx=int(cx);im[52:88,cx-2:cx+2]=(200,208,220);k=(np.abs(X-cx)<13)&(Y>276)&(Y<330);im[k]=u8(im[k]*.4+np.array([210,236,244])*.55);e=((np.abs(np.abs(X-cx)-13)<1.2)&(Y>276)&(Y<330))|((np.abs(X-cx)<14)&((np.abs(Y-276)<1.2)|(np.abs(Y-330)<1.2)));im[e]=INK;im[330:H,cx-4:cx+5]=INK;im[330:H,cx-2:cx+3]=c
        k=(np.abs(X-cx)<12)&(Y>312)&(Y<329);im[k]=c
        if on>0:
            for j in range(2):u=(t*3.6+j*.5)%1;ball(im,cx,284+26*u*u,3,hx('4a90b0 90d0e4 f0ffff'))
            for y in range(int(336+(t*150)%26),H-6,26):im[y:y+7,cx-1:cx+2]=(255,255,255)
    return im
# ------------------------------------------------ the score: two rows of small tiles
def _cell(c,s=13):
    a=np.zeros((s,s,3),np.uint8);c=np.array(c,float);a[:]=u8(c*.86);a[:2]=u8(c*1.15+30);a[:,:2]=u8(c*1.1+22);a[-2:]=u8(c*.55);a[:,-2:]=u8(c*.6);m=s//2;yy,xx=np.mgrid[0:s,0:s];d=np.abs(yy-m)+np.abs(xx-m);a[d<4]=u8(c*1.2+44);a[d<2]=u8(c*.8);return a
CEL={k:_cell(c) for k,c in dict(g=(60,200,160),a=(240,176,60),r=(232,70,64),b=(150,20,36),o=(120,206,250),e=(30,34,62)).items()}
CEL['e'][:]=(24,28,54);CEL['e'][1:-1,1:-1]=(38,44,78)
def plate(v,x,y,name,n,k,al=1.,extra=None):
    w,h=126,44;v[y+3:y+h+3,x+2:min(VW,x+w+2)]=(6,6,16);v[y:y+h,x:x+w]=(236,226,204);v[y+2:y+h-2,x+2:x+w-2]=(14,18,46);txt(v,(x+7,y+12),name,VT(32),(255,246,226),'lm')
    for i in range(8):c=CEL[k] if i<n else CEL['e'];cx=x+6+i*14+1;v[y+27:y+40,cx:cx+13]=c
HX,HY=6,24
def fallers(v,t,times,x,y,k):
    """a lost tile really drops out of its row"""
    for n,ti in times:
        q=t-ti
        if 0<=q<.75:
            cx=x+7+n*14+6+22*q*(1 if n%2 else -1);cy=y+33+620*q*q-40*q
            if cy<VH-12:
                a=cv2.getRotationMatrix2D((9,9),q*420*(1 if n%2 else -1),1.2);z=np.zeros((19,19,3),np.uint8);z[3:16,3:16]=CEL[k];m=np.zeros((19,19),np.uint8);m[3:16,3:16]=1;z=cv2.warpAffine(z,a,(19,19),flags=0);m=cv2.warpAffine(m,a,(19,19),flags=0)>0;x0,y0=int(cx-9),int(cy-9)
                if 0<=x0<VW-19 and 0<=y0<VH-19:s=v[y0:y0+19,x0:x0+19];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;s[o]=INK;s[m]=z[m]
