import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/stackedcoins')
from micr import *
C,DUR=cues('stackedcoins',dict(year=('a year',0,-.06),leg=('one leg',0,-.06),what=('what did',0,-.06),he=('hes 11',0,-.12),jump=('he jumped',0,-.02),landed=('and landed',0,0),hard=('hard',0,-.02),hurt=('it hurt',0,-.10),above=('above the',0,0),sprain=('just a',0,-.04),said=('they said',0,.10),but=('but look',0,-.10),end=('near the',0,0),disc=('theres a',0,-.10),cells=('its cells',0,-.10),cols=('in columns',0,-.1),coins=('like stacks',0,-.04),div=('they divide',0,-.08),tall=('the stacks',0,-.05),bone=('and the',0,-.08),grows=('thats how',0,-.08),weak=('in a',0,-.10),dsk=('that disk',0,-.02),when=('and when',0,-.10),lnd=('landed the',0,0),stk=('the stacks',1,-.10),crush=('crushed',0,-.02),find=('find that',0,-.12),cant=('you cant',0,-.04),cart=('cartilage doesnt',0,-.04),line=('its just',0,-.10),so=('so trust',0,-.12),thumb=('thumb',0,-.05),sore=('if its',0,-.06),right=('right over',0,0),treat=('treat it',0,-.05),splint=('splint it',0,-.16),check=('and check',0,-.06),again=('again in',0,.12),spec=('a crush',0,-.08),chil=('childrens bone',0,-.22),may=('you may',0,-.08),wont=('but you',0,-.08),pic=('the picture',0,-.10),boy=('the boy',0,-.06)),tail=1.0)
c=C;CK=['he','hurt','but','disc','cells','bone','grows','weak','when','stk','find','line','so','splint','again','spec','chil','may','wont','pic']
TL=(20,150,138);HOT=(236,84,58);CYA=(60,170,200)
# ---------------------------------------------------------------- assets
HE=LD('heels');AN=LD('ankle');JP=LD('jump');SI=LD('sit');GR=LD('grow')
for d in HE+JP+[AN['leg'],AN['spl'],AN['th2']]+AN['th']+SI['sit']+SI['front']:d['im']=d['im'].astype(np.uint8)
RMH=room_heels();GAR=garden();DOOR=doorway();CLI=clinic();LG=glassbg('04060f 0a1022 121c3a 1c2c58 2a4078',(150,330,150));LEGG=glasslay(LG.copy(),dict(G['leg']))
def _ank():
    g=G['ank'];b=dict(g['b']);b['m']=b['m']&g['skm'];return glasslay(LG.copy(),dict(skm=g['skm'],fr=g['fr'],b=b))
ANKG=_ank()
def _mini():
    f=film_im(.40,76,108,tag='');im=np.zeros((126,92,3),np.uint8);im[:]=(14,18,26);im[1:-1,1:-1]=(150,160,176);im[2:4,2:-2]=(220,226,236);im[5:-5,5:-5]=(222,238,244);im[9:117,8:84]=f;return im
MINI=_mini();RMH[158:284,104:196]=MINI
FILM1=lightbox([(50,52,film_im(1.02,200,322))]);FILM2=lightbox([(20,96,film_im(.62,126,214,tag='L')),(154,96,film_im(.62,126,214,True,tag='R'))])
SKB=drape('4a2c46 7a4658 a86864 d0906e efbc8c fbe0b4',2);SKC=drape('16304e 24507a 3a76a0 5e9cbc 94c4d4 cce6ea',7)
DOCT=LD0=pickle.load(open('/home/claude/px/vid/whitesand/a/ppE.pkl','rb'))['doc'][0]
def _doc():
    im=DOCT['im'][:,::-1].copy();m=DOCT['m'][:,::-1].copy();h,w=m.shape;a=im.astype(int);sw=m&(a[...,0]>150)&(a[...,1]>110)&(a[...,2]<120)&(np.arange(w)[None]>w-22)&(np.arange(h)[:,None]>70);m&=~(cv2.dilate(sw.astype(np.uint8),np.ones((5,5)))>0);m[:,w-10:]=False if sw.any() else m[:,w-10:]
    hj=m&(np.arange(h)[:,None]<46)&(a[...,0]>a[...,1]*1.45)&(a[...,2]>a[...,1]*1.02);im[hj]=np.stack([a[...,1]*.7,a[...,0]*.72,a[...,0]*.80],-1).clip(0,255)[hj];return dict(im=im,m=m)
DOC=_doc()
# ---------------------------------------------------------------- small props
def gauge(v,t,t0,val,stop=False,x=14,y=34):
    if t<t0:return
    y=int(lp(-50,y,ss(t,t0,t0+.16)));w,h=242,34
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(10,22,32);v[y:y+2,x:x+w]=(230,60,60) if stop else (60,210,170);txt(v,(x+9,y+18),'GROWTH',VT(32),(220,236,236),'lm');n=15
    for i in range(n):
        a=x+92+i*(9 if not stop else 6)
        if stop and i>=8:break
        on=i<val*(8 if stop else n)
        v[y+9:y+25,a:a+(7 if not stop else 4)]=((236,70,64) if stop else (70,226,170)) if on else (32,52,62)
        if on:v[y+9:y+11,a:a+(7 if not stop else 4)]=(255,170,150) if stop else (190,255,226)
    if stop:
        if int(t*4)%4!=3:txt(v,(x+w-8,y+18),'STOPPED',VT(32),(255,96,86),'rm')
def ruler(im,q,x=150,y0=322,y1=463):
    """wooden ruler, snaps down"""
    if q<=0:return
    k=ss(q,0,.09);dy=int((1-k)*-230+(6*math.exp(-(q-.09)*26)*math.sin((q-.09)*70) if q>.09 else 0));a,b=y0+dy,y1+dy
    im[max(0,a+3):max(0,b+2),x-11:x+17]=(im[max(0,a+3):max(0,b+2),x-11:x+17]*.55).astype(np.uint8)
    s=slice(max(0,a),max(0,b));im[max(0,a-1):max(0,b+1),x-15:x+15]=(52,26,16);im[s,x-14:x+14]=ramp(np.clip(.62+.10*NV[s,x-14:x+14]+.08*(x-X_[s,x-14:x+14])/14,0,.99),hx('8a5420 c08434 e8b454 fbdc88 fff4c0'),.8)
    for i,y in enumerate(range(b-4,max(0,a),-6)):
        L=10 if i%5==0 else 5;im[y,x-14:x-14+L]=(52,26,16);im[y,x+14-L:x+14]=(52,26,16)
def dash(im,x0,x1,y,col,t):
    for x in range(int(x0),int(x1)):
        if (x+int(t*24))%8<5:im[y:y+3,x]=col
def arr(v,x,y,dx,dy,k,col):
    n=np.array([dx,dy],float);p=np.array([-dy,dx],float);L=20*k;q=np.array([(x,y),(x-n[0]*9*k+p[0]*9*k,y-n[1]*9*k+p[1]*9*k),(x-n[0]*9*k+p[0]*4*k,y-n[1]*9*k+p[1]*4*k),(x-n[0]*L+p[0]*4*k,y-n[1]*L+p[1]*4*k),(x-n[0]*L-p[0]*4*k,y-n[1]*L-p[1]*4*k),(x-n[0]*9*k-p[0]*4*k,y-n[1]*9*k-p[1]*4*k),(x-n[0]*9*k-p[0]*9*k,y-n[1]*9*k-p[1]*9*k)]).astype(np.int32);cv2.fillPoly(v,[q],col);cv2.polylines(v,[q],True,(24,10,20),1)
def calendar(v,t,t0,days,step,x=178,y=28):
    q=t-t0
    if q<0:return
    y=int(lp(-80,y,ss(q,0,.14)));w,h=78,74
    if y<-70:return
    i=min(len(days)-1,int(max(0,q-.16)/step));f=((max(0,q-.16)/step)%1) if i<len(days)-1 else 1
    def page(s,hh):
        a=np.zeros((h,w,3),np.uint8);a[:]=(244,238,220);a[:20]=(214,54,52);a[18:20]=(140,24,32);a[0]=a[-1]=(30,18,28);a[:,0]=a[:,-1]=(30,18,28)
        for z in(20,56):a[3:9,z:z+4]=(250,246,236)
        txt(a,(w//2,47),s,VT(48),(30,24,40),'mm');return a
    y0=max(0,y);v[y0+4:max(0,y+h+4),x+4:x+w+4]=(8,8,16);v[y0:max(0,y+h),x:x+w]=page(days[i],h)[y0-y:]
    if f<.45 and i>0:                  # old page folding up and away
        k=1-f/.45;hh=max(2,int((h-20)*k));p=cv2.resize(page(days[i-1],h)[20:],(w,hh),interpolation=0);p=(p*(.6+.4*k)).astype(np.uint8);a=y+20;v[max(0,a):max(0,a+hh),x:x+w]=p[max(0,-a):]
# ---------------------------------------------------------------- scenes
def s_heels(t,q,k,fin=False):
    im=RMH.copy();d=HE[int(round(5*cl(k)))];oy=0
    for x,w_ in((92,30),(207,30)):shadow(im,x-(13*k if x<150 else 0),463,38,7,.5)
    paste(im,d,0,oy)
    if q>0:
        ruler(im,q)
    if q>.12 and k>.9:
        hl,hr=d['hl'],d['hr'];gy0,gy1=int(hl[1])+1,FY
        dash(im,hl[0]+18,135,gy0,(255,86,70),t);dash(im,165,hr[0]-14,gy1,(80,240,190),t)
        on=.5+.5*math.sin(t*9);x=int(hl[0])+4
        kk=(np.abs(X_-hl[0])<20)&(Y_>gy0+1)&(Y_<gy1-1)&(DM<.6+.3*on);im[kk]=(255,80,60)
    return im
def s_garden(t):
    a=c['jump']+.16;b=c['hard']-.02;q=t-b;p=cl((t-a)/(b-a))
    if t<a:i=0 if t<a-.16 else 1
    elif q<0:i=1+int(round(np.interp(p,[0,.12,.30,.48,.70,.88,1],[1,1,2,3,4.4,6,7])))
    else:i=8 if q<.10 else 9 if q<.22 else 10
    x0,x1=236,96;y0=WY-13;x=lp(x0,x1,p**.9);y=lp(y0,GY,p*p)-44*math.sin(math.pi*p)*(1-.35*p)
    if q>=0:x,y=x1,GY
    im=GAR.copy();sy=GY if x<WX-6 else y0;shadow(im,x+2,sy+1,34-14*math.sin(math.pi*p),6,.55)
    d=JP[i];fx,fy=d['foot'];bob=math.sin(t*5)*.8 if t<a else 0;paste(im,d,x-fx,y-fy+bob)
    r=np.random.default_rng(3)
    for j in range(12):                       # petals in the wind
        px=(r.uniform(0,W)-t*r.uniform(14,34))%W;py=(r.uniform(0,H)+t*r.uniform(8,22))%H;im[int(py):int(py)+2,int(px):int(px)+2]=(255,150,190)
    if q>=0:
        for j in range(26):
            an=r.uniform(-math.pi,0);sp=r.uniform(30,120);z=q*1.0;px=x+math.cos(an)*sp*(1-math.exp(-3*z))*.9;py=GY+math.sin(an)*sp*.42*(1-math.exp(-3*z))+18*z;R=int(r.uniform(3,8)*(1+z)*max(0,1-z/.75))
            if R>0:cv2.circle(im,(int(px),int(py)),R,[(240,206,164),(206,160,132),(170,122,112)][j%3],-1)
        if q<.4:
            for R,cc in((20+190*q,(255,240,200)),(8+150*q,(255,120,80))):cv2.ellipse(im,(int(x),GY),(int(R),int(R*.28)),0,0,360,cc,2)
        an=(x+6,GY-24)
        if q>.12:glow(im,*an,20+5*math.sin(t*16),(255,50,40),1.)
    return im,(x,y)
PT=tuple(AN['leg']['pt']);LEV=float(AN['leg']['y'][int(PT[1])+3,int(PT[0])])
def pain(im,x,y,t,s=1.,mask=None):
    glow(im,x,y,(34+5*math.sin(t*11))*s,(255,56,40),.95,mask)
    for j in range(3):
        z=(t*1.3+j/3)%1;d=np.hypot(X_-x,Y_-y);k=(np.abs(d-(8+46*z)*s)<2.2-1.2*z)&(DM<(1-z)*1.1);im[k]=(255,90,60)
def s_ankle(t,d,bg,line=0.,hurt=0.):
    im=bg.copy();sh=np.roll(np.roll(d['m'],12,1),8,0)&~d['m'];im[sh]=(im[sh]*.62).astype(np.uint8);paste(im,d,0,0);L=d['part']==9
    if hurt>0:pain(im,*PT,t,hurt,None)
    if line>0:
        y=d['y'].astype(float);q=np.abs(y-LEV);on=.5+.5*math.sin(t*6);k=L&(q<.050)&(DM<.95*line);im[k]=(190,250,250);k=L&(q>=.05)&(q<.085)&(DM<.9*line);im[k]=(30,130,160);k=L&(q<.17)&(DM<.34*line*on);im[k]=(120,226,236)
    return im
def s_leg(t,ts):
    """see-through leg meets the ground; the blow climbs the bones"""
    q=t-ts;dy=int(-150*(1-cl(1+q/.22))**1.0) if q<0 else int(4*math.exp(-q*9)*math.sin(q*50));im=LG.copy();im[494:]=ramp(np.clip(.7-.02*(Y_[494:]-494)+.08*N1[494:],0,.99),hx('3a2c4c 6a4c62 a07468 d0a070 f0cc90'),.8);im[492:494]=(255,226,160)
    M_=np.roll(LEGG,dy,0) if dy else LEGG;m=(cv2.dilate(G['leg']['skm'].astype(np.uint8),np.ones((3,3)))>0)|G['leg']['b']['m'];m=np.roll(m,dy,0)
    if dy<0:m[dy:]=False
    im[m]=M_[m]
    if q>=0:
        k=G['leg']['b']['m'];s=np.hypot((X_-176)*1.0,(Y_-486));R=cl(q/.26)*96;w=k&(np.abs(s-R)<13)&(DM<.95) if q<.34 else k&False;im[w]=(255,226,120);w=k&(np.abs(s-R)<22)&(DM<.5) if q<.34 else k&False;im[w]=(255,120,60)
        if q>.2:pain(im,176,400,t,.75)
        r=np.random.default_rng(5)
        for j in range(18):
            a=r.uniform(-math.pi,0);z=q;px=150+r.uniform(-90,70)+math.cos(a)*90*z;py=492+math.sin(a)*50*(1-math.exp(-4*z));R=int(6*max(0,1-z/.5))
            if R>0:cv2.circle(im,(int(px),int(py)),R,(220,176,130),-1)
    return im
def ph(t):return 3+.55*(t-c['cells'])+2.3*max(0,min(t,c['bone'])-c['div'])
def s_film(t):
    im=FILM1.copy();return im
def lens(v,x,y,r,z=1.7):
    x,y=int(x),int(y);S=v.copy();yy,xx=np.mgrid[0:VH,0:VW];m=np.hypot(xx-x,yy-y)<r;sx=np.clip((x+(xx-x)/z).astype(int),0,VW-1);sy=np.clip((y+(yy-y)/z).astype(int),0,VH-1);cv2.line(v,(x+int(r*.72),y+int(r*.72)),(x+int(r*1.7),y+int(r*1.7)),(24,14,24),13);cv2.line(v,(x+int(r*.72),y+int(r*.72)),(x+int(r*1.7),y+int(r*1.7)),(196,96,52),8);cv2.line(v,(x+int(r*.72)-1,y+int(r*.72)-3),(x+int(r*1.7)-2,y+int(r*1.7)-4),(246,168,96),2)
    v[m]=S[sy,sx][m];cv2.circle(v,(x,y),r+1,(24,14,24),7);cv2.circle(v,(x,y),r+1,(224,178,88),4);cv2.circle(v,(x,y),r+2,(255,236,170),1);cv2.ellipse(v,(x,y),(r-7,r-7),0,200,250,(255,255,255),2)
def s_clinic(t,smile=False):
    im=CLI.copy();bl=(t%2.6)<.12;d=SI['sit'][1 if bl else (2 if smile else 0)];sx,sy=d['seat'];ox,oy=212-sx,306-sy;b=int(round(.6*math.sin(t*2.2)));shadow(im,150,458,46,7,.4);paste(im,d,ox,oy);shadow(im,58,474,50,9,.5);h,w=DOC['m'].shape;e=dict(im=cv2.resize(DOC['im'],None,fx=1.15,fy=1.15,interpolation=0),m=cv2.resize(DOC['m'].astype(np.uint8),None,fx=1.15,fy=1.15,interpolation=0)>0);paste(im,e,-2,474-e['m'].shape[0]+b)
    r=np.random.default_rng(8)
    for i in range(22):
        x=(r.uniform(0,W)+t*r.uniform(-4,4))%W;y=(r.uniform(0,340)+t*r.uniform(2,7))%340;im[int(y),int(x)]=(230,222,255)
    return im
def s_door(t,q):
    im=DOOR.copy();g=GR[int(round(6*ss(q,.06,.62)))];k=lp(.60,.70,round(6*ss(q,.06,.62))/6);e=g;ys=np.flatnonzero(e['m'].any(1));xs=np.flatnonzero(e['m'].any(0));top=470-(ys[-1]-ys[0]);shadow(im,118,470,48,8,.5)
    for i,z in enumerate((.60,.633,.667,.70)):
        if k>=z-.002:y=int(470-(ys[-1]-ys[0])*z/k);im[y:y+2,188:236]=(40,36,60);im[y-1,196:228]=(230,80,70)
    paste(im,e,118-(xs[0]+xs[-1])/2,top-ys[0]);im[top-3:top-1,60:216]=(226,64,58);return im
# ---------------------------------------------------------------- the film
def frame(t):
    U=lambda a,b:ss(t,a,b)
    if t<c['he']:
        k=0 if t<.12 else ss(t,.12,.34)+.0;im=s_heels(t,t-.30,k);sx,sy=shake(t-.40,5) if t>.40 else (0,0);cx,cy,z=keys(t,[(0,(150,322,1.18)),(c['year'],(150,318,1.20)),(c['leg'],(130,372,1.40)),(c['what'],(127,392,1.46)),(c['he'],(150,330,1.20))]);v,p=view(im,cx+sx,cy+sy,z)
        LB(v,t,.42,c['year'],'THE X-RAY','WAS NORMAL',None,TL,34);LB(v,t,c['year']+.02,c['leg'],'A YEAR LATER','',None,GOLD,34);LB(v,t,c['leg'],c['what'],'ONE LEG','IS SHORTER',None,RED,34);LB(v,t,c['what'],c['he'],'WHAT DID','EVERYBODY MISS?',None,RED,34)
    elif t<c['hurt']:
        im,(x,y)=s_garden(t);q=t-c['hard']+.02;sx,sy=shake(q,11) if q>0 else (0,0);cx,cy,z=keys(t,[(c['he'],(190,240,1.34)),(c['jump'],(190,236,1.34)),(c['jump']+.34,(170,220,1.12)),(c['landed'],(150,226,1.12)),(c['hard']-.05,(130,300,1.14)),(c['hard']+.25,(112,340,1.42))]);v,p=view(im,cx+sx,cy+sy,z)
        LB(v,t,c['he']+.05,c['jump']-.02,"HE'S 11",'',None,TL,366);LB(v,t,c['jump'],c['landed']-.02,'HE JUMPED','OFF A WALL',None,TL,366);LB(v,t,c['landed'],c['hurt'],'AND LANDED','HARD',None,RED,30)
        if 0<q<.07:v=flash(v,q)
    elif t<c['but']:
        d=AN['leg'];h=1.;im=s_ankle(t,d,SKB,0,h);cx,cy,z=keys(t,[(c['hurt'],(150,330,1.18)),(c['above'],(132,352,1.52)),(c['sprain'],(134,340,1.52)),(c['but'],(140,320,1.34))]);v,p=view(im,cx,cy,z)
        LB(v,t,c['hurt']+.02,c['sprain']-.02,'IT HURT JUST','ABOVE THE ANKLE',p(PT[0],PT[1]-8),RED,34)
        if t>=c['sprain']:
            b=card(v,t-c['sprain'],'JUST A','SPRAIN',70)
            if t>c['said']+.12:cross(v,t-c['said']-.12,*b)
    elif t<c['disc']:
        m=c['but']+.95
        if t<m:v,p=view(LEGG,*keys(t,[(c['but'],(150,262,1.12)),(c['but']+.25,(150,262,1.12)),(m,(172,388,2.4))]))
        else:v,p=view(ANKG,*keys(t,[(m,(150,270,1.12)),(c['disc'],(138,240,1.9))]))
        LB(v,t,c['but']+.06,c['disc'],'LOOK NEAR THE END','OF THAT BONE',p(166,372) if t<m else p(138,220),TL,34)
        v=cuts(v,t,C,[m])
    elif t<c['cells']:
        im=section(t,0,0,.5+.5*U(c['disc'],c['disc']+.4));v,p=view(im,*keys(t,[(c['disc'],(140,240,1.16)),(c['cells'],(126,262,2.3))]));LB(v,t,c['disc']+.04,c['cells']-.03,'A THIN DISC OF','LIVING CARTILAGE',p(120,int(DY)+4),CYA,366)
    elif t<c['bone']:
        top=lp(196,104,U(c['div']+.1,c['bone']));g=U(c['coins']+.05,c['coins']+.62)*(1-(t>c['div']+.12));im=stacks(t,ph(t),top,gold=g*1.25);v,p=view(im,*keys(t,[(c['cells'],(150,300,2.4)),(c['cells']+.7,(150,300,1.34)),(c['coins'],(150,300,1.34)),(c['coins']+.5,(140,310,1.9)),(c['div'],(140,330,1.9)),(c['div']+.35,(150,360,2.0)),(c['tall']+.2,(150,262,1.16)),(c['bone'],(150,250,1.14))]))
        if c['coins']+.55<t<c['div']+.1:
            for i in range(7):
                q=(t*1.7+i*.37)%1;x,y=p(CX[1+i%6]+5,210+i*27);r=int(5*math.sin(math.pi*q));(v.__setitem__((slice(max(0,y-r),y+r+1),slice(x,x+1)),255),v.__setitem__((slice(y,y+1),slice(max(0,x-r),x+r+1)),255)) if 8<x<VW-8 and 8<y<VH-8 else 0
        gauge(v,t,c['div']-.02,.18+.62*U(c['div'],c['bone']))
        LB(v,t,c['cells']+.05,c['coins']-.02,'ITS CELLS SIT','IN COLUMNS',None,(196,72,124),366);LB(v,t,c['coins'],c['div']-.02,'LIKE STACKS','OF COINS',None,GOLD,366);LB(v,t,c['div'],c['tall']-.02,'THEY DIVIDE','',None,TL,366);LB(v,t,c['tall'],c['bone']-.02,'THE STACKS','GET TALLER',None,TL,366)
    elif t<c['grows']:
        u=U(c['bone']+.05,c['grows']-.1);im=section(t,22*u,0,.9);v,p=view(im,*keys(t,[(c['bone'],(136,262,1.5)),(c['grows'],(136,236,1.34))]));gauge(v,t,0,.80+.12*u)
        for x in(76,170):y0=p(x,200-22*u)[1];arr(v,p(x,0)[0],y0+int(3*math.sin(t*12)),0,-1,1.25,(90,236,180))
        LB(v,t,c['bone']+.03,c['grows']-.02,'THE BONE','GETS LONGER',None,TL,366)
    elif t<c['weak']:
        q=t-c['grows'];im=s_door(t,q);v,p=view(im,*keys(t,[(c['grows'],(134,290,1.12)),(c['weak'],(132,280,1.17))]));gauge(v,t,0,.92+.08*U(c['grows'],c['weak']));LB(v,t,c['grows']+.02,c['weak']-.02,"THAT'S HOW",'HE GROWS',None,TL,366)
    elif t<c['when']:
        a=max(0,math.sin((t-c['dsk'])*7.2))*.55 if t>c['dsk'] else 0;im=section(t,0,a,.6+.4*(t>c['dsk']));v,p=view(im,*keys(t,[(c['weak'],(138,250,1.2)),(c['when'],(128,256,1.62))]));e=(178,92,212)
        for x in(74,124,170):X0=p(x,0)[0];arr(v,X0,p(0,226)[1]+int(8*a),0,1,1.1,(255,176,70));arr(v,X0,p(0,292)[1]-int(8*a),0,-1,1.1,(255,176,70))
        LB(v,t,c['weak']+.03,c['when']-.02,'THE WEAKEST PART','OF HIS BONE',p(150,int(DY)),RED,366)
    elif t<c['stk']:
        ts=c['lnd']+.02;im=s_leg(t,ts);sx,sy=shake(t-ts,12) if t>ts else (0,0);v,p=view(im,*[a+b for a,b in zip(keys(t,[(c['when'],(150,300,1.12)),(ts,(150,300,1.12)),(c['stk'],(166,392,1.9))]),(sx,sy,0))]);LB(v,t,c['when']+.03,c['stk'],'WHEN HE LANDED','',None,RED,34)
    elif t<c['find']:
        ts=c['crush']+.02;q=t-ts;cr=cl(q/.09)*(1-.10*math.exp(-max(0,q-.09)*9)*math.cos(max(0,q-.09)*40)) if q>0 else 0;pre=.10*U(c['stk'],ts);im=stacks(t,ph(c['bone']),104+84*cr+30*pre,cr=max(cr,pre),dead=.95*U(ts+.30,ts+.62));sx,sy=shake(q,13) if q>0 else (0,0);v,p=view(im,*[a+b for a,b in zip(keys(t,[(c['stk'],(150,262,1.14)),(ts,(150,280,1.3)),(c['find'],(150,300,1.24))]),(sx,sy,0))])
        for x in(70,150,230):
            if q<.25:arr(v,p(x,0)[0],p(0,96+84*cr)[1],0,1,1.7,(255,120,60))
        gauge(v,t,0,1. if q<0 else 1.,q>0);LB(v,t,c['stk']+.02,c['find']-.02,'THE STACKS','WERE CRUSHED',None,RED,366)
        if 0<q<.07:v=flash(v,q)
    elif t<c['line']:
        v,p=view(FILM1,*keys(t,[(c['find'],(150,222,1.14)),(c['cant'],(150,222,1.2)),(c['cart']+.5,(132,238,2.0)),(c['line'],(132,238,2.06))]))
        if t<c['cart']:
            q=t-c['find'];x=lp(236,118,ss(q,0,.45)) if q<.6 else 118+66*math.sin((q-.6)*4.2);y=lp(110,250,ss(q,0,.45)) if q<.6 else 250-34*math.sin((q-.6)*6.1);lens(v,x,y,40)
        else:
            yy=p(0,Pl[1])[1];on=int(t*5)%2
            for x in(p(Pl[0]-14,0)[0],p(Pl[2]+14,0)[0]):arr(v,x,yy,1 if x<135 else -1,0,1.3,(110,236,250) if on else (60,170,200))
        LB(v,t,c['find']+.03,c['cant']-.02,'FIND THAT','ON THE X-RAY?',None,TL,366);LB(v,t,c['cant'],c['cart']-.02,"YOU CAN'T",'',None,RED,366);LB(v,t,c['cart'],c['line']-.02,'CARTILAGE',"DOESN'T SHOW",None,CYA,366)
    elif t<c['so']:
        v,p=view(FILM2,*keys(t,[(c['line'],(150,214,1.11)),(c['so'],(150,214,1.13))]));
        for x in(83,217):a=p(x,82);txt(v,(a[0],p(0,330)[1]),'HURT LEG' if x<150 else 'GOOD LEG',VT(32),(240,244,250),'mm',(20,16,40))
        k=.5+.5*math.sin(t*9)
        for L_,s in((P2a,1),(P2b,-1)):x,y=p(*L_);cv2.ellipse(v,(x,y),(40,15),0,0,360,(20,16,40),4);cv2.ellipse(v,(x,y),(40,15),0,0,360,(255,214,80) if k>.4 else (255,246,190),2)
        LB(v,t,c['line']+.02,c['so']-.02,'JUST A','DARK LINE',None,GOLD,34)
    elif t<c['splint']:
        a=c['so'];pr=c['thumb'];pr2=c['right'];i=np.interp(t,[a,pr,pr+.12,pr+.5,pr+.62,pr2-.14,pr2,pr2+.5,pr2+.62],[0,3.6,5,5,3.6,3.2,5,5,4.]);d=(AN['th']+[AN['th2']])[int(round(i))];hu=ss(t,pr2,pr2+.1);im=s_ankle(t,d,SKC,U(a+.25,a+.7),0)
        if t>pr2:
            m=d['part']==9;pain(im,PT[0]+10,PT[1]+2,t,.8,m)
        v,p=view(im,*keys(t,[(a,(128,340,1.2)),(pr+.1,(118,356,1.75)),(c['treat'],(124,352,1.75)),(c['splint'],(134,330,1.34))]));LB(v,t,a+.03,c['sore']-.02,'TRUST','YOUR THUMB',None,TL,34);LB(v,t,c['sore'],c['treat']-.02,'SORE RIGHT OVER','THE GROWTH PLATE',p(PT[0]+22,PT[1]-10),RED,34);LB(v,t,c['treat'],c['splint'],'TREAT IT','AS A FRACTURE',None,RED,34)
    elif t<c['again']:
        d=dict(AN['spl']);q=U(c['splint']+.04,c['splint']+.50);L=AN['leg'];b=(d['part']!=9)&d['m'];keep=b&(d['y'].astype(float)*-1>lp(8.6,4.0,q));im=SKC.copy();sh=np.roll(np.roll(L['m']|keep,12,1),8,0)&~(L['m']|keep);im[sh]=(im[sh]*.62).astype(np.uint8);paste(im,L,0,0);im[keep]=d['im'][keep]
        if q<1:
            y=d['y'].astype(float)*-1;k=b&(np.abs(y-lp(8.6,4.0,q))<.10);im[k]=(255,255,255)
        v,p=view(im,*keys(t,[(c['splint'],(150,300,1.14)),(c['again'],(156,290,1.2))]));LB(v,t,c['splint']+.04,c['check']-.02,'SPLINT IT','',None,TL,34);LB(v,t,c['check'],c['again'],'CHECK AGAIN','IN A FEW DAYS',None,GOLD,34);calendar(v,t,c['check'],['MON','TUE','WED','THU'],.13,178,360)
    elif t<c['spec']:
        q=t-c['again'];i=np.interp(q,[0,.18,.28],[2,3.6,5]);d=(AN['th']+[AN['th2']])[int(round(i))];im=s_ankle(t,d,SKC,1,0)
        if q>.25:pain(im,PT[0]+10,PT[1]+2,t,.8,d['part']==9)
        v,p=view(im,*keys(t,[(c['again'],(128,346,1.3)),(c['spec'],(122,352,1.5))]));LB(v,t,c['check'],c['spec']-.02,'CHECK AGAIN','IN A FEW DAYS',None,GOLD,34);calendar(v,t,-9,['THU'],1,178,360)
    elif t<c['chil']:
        im=stacks(t,ph(c['bone']),188,cr=1.,dead=.7+.1*math.sin(t*9));v,p=view(im,*keys(t,[(c['spec'],(150,290,1.5)),(c['chil'],(150,290,1.25))]));gauge(v,t,0,1,True);LB(v,t,c['spec']+.02,c['chil'],'A CRUSH NEEDS','',None,RED,366)
    elif t<c['may']:
        im=s_clinic(t);v,p=view(im,*keys(t,[(c['chil'],(121,300,1.12)),(c['may'],(120,284,1.2))]));LB(v,t,c['chil']+.03,c['may']-.02,"A CHILDREN'S BONE",'SPECIALIST',None,TL,28)
    elif t<c['wont']:
        im=section(t,0,.75+.05*math.sin(t*5),0,1.);v,p=view(im,*keys(t,[(c['may'],(132,252,1.3)),(c['wont'],(126,258,1.7))]));gauge(v,t,0,1,True);LB(v,t,c['may']+.03,c['wont']-.02,'YOU MAY NOT','SAVE THE GROWTH',None,RED,366)
    elif t<c['pic']:
        im=s_clinic(t,True);v,p=view(im,*keys(t,[(c['wont'],(116,262,1.22)),(c['pic'],(118,246,1.34))]));LB(v,t,c['wont']+.03,c['pic']-.02,"BUT YOU WON'T BE",'THE LAST TO KNOW',None,TL,28)
    else:
        k=1. if t<DUR-.16 else 1-ss(t,DUR-.16,DUR-.04);im=s_heels(t,9,k);v,p=view(im,*keys(t,[(c['pic'],(150,226,2.3)),(c['boy']-.05,(150,226,2.3)),(c['boy']+.40,(127,396,1.5)),(DUR-.45,(125,396,1.62)),(DUR-.02,(150,322,1.18))]));LB(v,t,c['pic']+.03,c['boy']-.02,'THE PICTURE','WAS NORMAL',None,TL,34 if 0 else 366);LB(v,t,c['boy']+.02,DUR-.10,'THE BOY',"WASN'T",None,RED,34)
    return cuts(v,t,C,CK)
# where the dark line sits on the films (film pixel of the plate 120,190 in the simulated picture)
def fp(x,y,sc,ox,oy,w,h,flip=False):a=(x-120)*sc+w/2;b=(y-186)*sc+h/2;return (ox+(w-a if flip else a),oy+b)
Pl=(*fp(58,190,1.02,50,52,200,322),fp(142,190,1.02,50,52,200,322)[0]);P2a=fp(100,188,.62,20,96,126,214);P2b=fp(100,188,.62,154,96,126,214,True)
if __name__=='__main__':main('stackedcoins',frame,DUR,sys.argv)
