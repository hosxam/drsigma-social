"""drawing helpers for the bronze man film"""
import sys;sys.path[:0]=['/home/claude/px/vid/nosuntan','/home/claude/px']
from kit import *
import kit
from scipy.ndimage import gaussian_filter as gf
AD='/home/claude/px/vid/nosuntan/a/';pk=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
def noise(h,w,s,seed=0):g=gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
_BB=np.tile(B8+.5,(150,90));BB=lambda h,w:_BB[:h,:w]
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
er=lambda m,n=3:cv2.erode(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
AMB=(255,170,60);MINT=(70,226,176);CY=(90,214,230);INK=(16,10,22);RUST=(240,130,50)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def paste(im,s,x,y,sc=1.,flip=False,al=1.):
    a,m=s[0],s[1]
    if flip:a,m=a[:,::-1],m[:,::-1]
    if sc!=1:h,w=m.shape;n=(max(1,int(w*sc)),max(1,int(h*sc)));a=cv2.resize(a,n,interpolation=0);m=cv2.resize(m.astype(np.uint8),n,interpolation=0)>0
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,x0),max(0,y0);a1,b1=min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if a1<=a0 or b1<=b0:return
    k=m[b0-y0:b1-y0,a0-x0:a1-x0]
    if al<1:k=k&(_BB[b0%8:b0%8+b1-b0,a0%8:a0%8+a1-a0]<al)
    im[b0:b1,a0:a1][k]=a[b0-y0:b1-y0,a0-x0:a1-x0][k]
def bronze(im,m,k,th=-99):
    """pale skin to bronze-grey, on the skin mask only; k number or map"""
    s=m&(im[...,0].astype(int)>im[...,2].astype(int)+th);a=im[s].astype(np.float32);l=a@np.array([.3,.59,.11],np.float32);b=np.clip(np.stack([l*.86+6,l*.655+2,l*.455+6],1),0,255);q=k[s][:,None] if np.ndim(k) else k;im[s]=(a*(1-q)+b*q).astype(np.uint8);return im
def soft(a,r=6,k=1.):a=np.stack([gf(a[...,i].astype(np.float32),r) for i in range(3)],-1)*k+6;return np.clip(np.floor(a/20.+BB(*a.shape[:2])[...,None])*20.,0,255).astype(np.uint8)
def gauge(v,t,k,t0=-1.,tag=None):
    """IRON STORE: green while enough, rust when far too much"""
    y=int(lp(-50,26,ss(t,t0,t0+.2)));x,w=10,250
    if y<-34:return
    y0=max(0,y);hi=k>.46;v[y0+3:y+31,x+3:x+w+3]=(5,4,10);v[max(0,y-2):y+30,x-2:x+w+2]=INK;v[y0:y+28,x:x+w]=(24,20,36)
    if y>0:txt(v,(x+6,y+15),'IRON STORE',VT(32),(255,176,110) if hi else (190,236,214),'lm')
    n=14
    for i in range(n):
        a=x+138+i*8;on=i<k*n-.2;c=((240,120,44) if i>=6 else (90,206,140)) if on else (56,48,72);v[max(0,y+7):max(0,y+22),a:a+6]=c
        if on:v[max(0,y+7):max(0,y+9),a:a+6]=np.minimum(255,np.array(c)+50)
    a=x+138+6*8-2;v[max(0,y+3):max(0,y+26),a:a+1]=(240,236,220)
    if tag and y>10:
        w2=14+len(tag)*13;v[y+33:y+60,x-2:x+w2+2]=INK;v[y+35:y+58,x:x+w2]=(70,200,150) if tag=='NORMAL' else (226,104,40);txt(v,(x+w2//2,y+47),tag,VT(32),(14,10,20),'mm')
# ---------------------------------------------------------------- office
OF=pk('office');ME,CO_=OF['me'],OF['co'];OPT=ME[0]['pt'];_r=np.random.default_rng(5);FL_=[(_r.uniform(0,300),_r.uniform(0,520),_r.uniform(24,60),_r.uniform(0,6),_r.random()<.3) for _ in range(130)]
def _sky():
    im=ramp(np.clip(.42+np.mgrid[0:520,0:300][0]/520*.7+.05*noise(520,300,26,2),0,.99),hx('5c6c86 74869e 8c9eb2 a6b6c6 bccad6 d0dce4 e2eaf0'),.9).astype(np.uint8);r=np.random.default_rng(8);x=0
    while x<160:
        w=int(r.integers(18,34));h=int(r.integers(90,190));y=330-h;im[y:,x:x+w]=(92,106,130);im[y:y+5,x:x+w]=(236,242,248);im[y:,x+w-3:x+w]=(72,84,108)
        for yy in range(y+12,330,12):
            for xx in range(x+4,x+w-6,8):im[yy:yy+6,xx:xx+4]=(250,216,130) if r.random()<.45 else (62,74,98)
        x+=w+int(r.integers(1,5))
    return im
SKY=_sky()
def office(t,i=0,co=None,k=0.,page='JAN',cdx=0,sun=0.):
    o=ME[i];im=o['im'].copy();s=o['sky'];im[s]=SKY[s]
    if sun>0:
        yy,xx=np.mgrid[0:520,0:300];d=np.hypot(xx-62,yy-92);a=np.arctan2(yy-92,xx-62);g=s&((d<30*sun)|((d<46*sun)&(np.sin(a*10+t*2)>.35)));im[g]=(255,206,70);im[s&(d<26*sun)]=(255,232,130)
    for x,y,v_,p,big in FL_:
        yy=int((y+t*v_)%520);xx=int(x+6*math.sin(t*1.2+p))%300
        if s[yy,xx]:im[yy,xx]=255;(big and yy<519 and xx<299 and s[yy,xx+1]) and im.__setitem__((slice(yy,yy+2),slice(xx,xx+2)),255)
    x,y=OPT['calh'];txt(im,(int(x),int(y)),page,VT(32),(255,246,236),'mm');cx,cy=OPT['cal']
    for a in range(4):
        for b in range(5):im[int(cy-24+a*17):int(cy-18+a*17),int(cx-38+b*17):int(cx-31+b*17)]=(196,190,190)
    m=o['m'];im[m]=o['im'][m]
    if np.ndim(k) or k>0:bronze(im,o['skin']&~o['ov'],k)
    if co is not None:
        c=CO_[co];k_=np.roll(c['m'],cdx,1);a=np.roll(c['im'],cdx,1);k_[:,:max(0,cdx)]=False;im[k_]=a[k_]
    return im
# ---------------------------------------------------------------- faces
src=open('/home/claude/px/vid/nosuntan/sp_face.py').read().replace("3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda","4a2028 6e3438 92524e b27468 cc9484 deb0a0 ecc8b8 f6dccf fcebe2 fff6f0");exec(src[src.index('SKP='):])
FD=pk('face')
def groom(d,pal,seed=7):
    im=d['im'];h,w=d['m'].shape;K=d['view']['s']/1120.;r=np.random.default_rng(seed);n=gf(r.standard_normal((h,w)),(2.4*K,.7*K));n/=n.std();hr=d['hr'];lum=im.mean(-1)/200.;P=hx(pal);im[hr]=P[np.clip((lum*4.6+n*1.1+.2+BB(h,w)*.9).astype(int),0,7)][hr]
    e=dil(hr,5)&d['skin']&(r.random((h,w))<.45);im[e]=P[2];return d
SALTP='1c181e 2e2a32 46404a 625c66 827c86 a49ea8 c8c4ca eceaec';BLK='08060a 100c12 1a141c 241c26 30262e 40343a 54464a 6c5c5e'
FACE,BUST,BRO=Man(groom(FD['face'],SALTP)),Man(groom(FD['bust'],SALTP)),Man(groom(FD['bro'],BLK));_fc={}
def collar(im,d):
    """two pressed collar points over the knot of the tie"""
    if d is FD['bro']:return
    S=d['view']['s'];P=lambda x,y:(int(round(x*S+150)),int(round(260-(y-d['view']['c'][1])*S)))
    for sd in(-1,1):
        q=np.int32([P(sd*.070,.668),P(sd*.012,.626),P(sd*.040,.588),P(sd*.088,.640)]);cv2.fillPoly(im,[q],(236,242,250));k=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(k,[q],1);yy=np.mgrid[0:520,0:300][0];g=(k>0)&(BB(520,300)<(.5 if sd>0 else .22));im[g]=(196,212,234);cv2.polylines(im,[q],True,(40,50,84),1 if S<800 else 2)
def face(M_,t,bg,k=0.,dy=0,**f):
    rr=lambda v:tuple(round(float(q),1) for q in v) if isinstance(v,(tuple,list)) else round(float(v),1)
    f={a:rr(b) for a,b in f.items()};kk=round(float(k),2);key=(id(M_),kk,tuple(sorted(f.items())))
    if key not in _fc:
        if len(_fc)>60:_fc.clear()
        d=M_.d;a=M_.face(**f).copy()
        if kk>0:bronze(a,d['skin'],kk,14)
        a=np.clip(a.astype(np.float32)*d['L'].astype(np.float32)*.98,0,255).astype(np.uint8);collar(a,d)
        _fc[key]=a
    im=bg.copy();a=_fc[key];dy=int(round(1.6*math.sin(t*2)))+dy;m=np.roll(M_.m,dy,0);m[:max(0,dy)]=False;a=np.roll(a,dy,0);im[dil(m)]=INK;im[m]=a[m];return im
blink=lambda t:.05 if (t*.41+.13)%1>.955 else 1.
_o=office(0.);SOFT=soft(cv2.resize(_o[60:320,0:150],(300,520),interpolation=1),7,.9);WARM=np.clip(SOFT*np.array([.80,.98,1.0]),0,255).astype(np.uint8)
# ---------------------------------------------------------------- his hand
HD=pk('hand')
def hand(i,t,k,glow_):
    im=SOFT.copy();yy=np.mgrid[0:520,0:300][0];d=yy>330+4*np.sin(np.arange(300)*.02);im[d]=ramp(.50+.10*noise(520,300,(1.5,40),3)-.0006*(yy-330),hx('42202a 5e3034 7c443e 9a5a4a b4735a ca8e70 dcaa8c'),.9).astype(np.uint8)[d];f=HD['h'][i];m=f['m'];s=np.roll(np.roll(m|HD['cuf']['m'],10,0),12,1);im[s]=(im[s]*.55).astype(np.uint8);a=f['im'].copy();bronze(a,m,k);im[dil(m)]=INK;im[m]=a[m];c=HD['cuf'];im[dil(c['m'])]=INK;im[c['m']]=c['im'][c['m']]
    if glow_>0:
        yy,xx=np.mgrid[0:520,0:300]
        for x,y in f['mcp']:q=(np.exp(-((xx-x)**2+(yy-y)**2)/260.)*glow_*1.25>BB(520,300))&m;im[q]=np.clip(im[q]*.35+np.array([250,60,40])*.7,0,255).astype(np.uint8)
    return im,f['mcp']
# ---------------------------------------------------------------- the gate
GT=pk('gate');GP=GT['pt'];GH,GW=GT['gate'][0]['m'].shape;PR=pk('props');bead=lambda i,s:GT['bead'][i%4][s]
_y,_x=np.mgrid[0:GH,0:GW]
FOODB=ramp(np.clip(.30+.12*noise(GH,GW,22,3)+.05*noise(GH,GW,4,4)+(_y/GH)*.5,0,.99),hx('0a1a10 122a16 1e3e1e 30542a 486c36 668646'),.9).astype(np.uint8)
BLOODB=ramp(np.clip(.36+.13*noise(GH,GW,(9,34),5)+.05*noise(GH,GW,3,6)-.0006*(_y-340),0,.99),hx('1c0410 300818 4a0c1e 681424 86202c a23036'),.9).astype(np.uint8)
RC=[(_r.uniform(0,480),_r.uniform(375,505),_r.uniform(34,66),int(_r.integers(4,6)),_r.uniform(.5,.8)) for _ in range(24)]
def beads(t,rate,t0,t1=1e9,shut=None,seed=1):
    """iron: food, through the hairs, across the cell, gate, away in the blood. returns (x,y,i)"""
    out=[];n0=int(math.floor((t-4.2)*rate));n1=int(math.floor(t*rate));gx,gy=GP['gate'];r=lambda n,j:(math.sin(n*12.9898+j*78.233+seed)*43758.5453)%1
    for n in range(n0,n1+1):
        b=n/rate;a=t-b
        if b<t0-1.2 or b>t1:continue
        x0=gx-26+52*r(n,1);
        if a<1.2:q=a/1.2;x,y=lp(60+260*r(n,2),x0*.4+gx*.6,q**1.5),lp(-10,178,q)
        elif a<2.1:q=(a-1.2)/.9;x,y=lp(x0*.4+gx*.6,x0,q)+5*math.sin(a*7+n),lp(178,gy-14,q*q*.6+q*.4)
        else:
            q=a-2.1
            if shut is not None and b+2.1>shut:                    # stopped by the closed gate
                x,y=x0+3*math.sin(n*3.),gy-14-9*abs(math.sin(q*6))*math.exp(-q*2)-7*(n%3)
            else:x,y=x0+max(0,q-.25)**1.4*78,gy-14+min(1,q/.55)*78+10*math.sin(q*3+n)
        out.append((x,y,n))
    return out
def gate(t,a,B=(),hep=None,store=0.,capon=False,food=True):
    """a gate opening 0..1; hep=(x,y,frame) ; store: iron heap in the blood 0..1"""
    f=GT['gate'][int(round(cl(a)*7))];im=f['im'].copy();k=f['food'];im[k]=np.roll(FOODB,int(t*9),1)[k];k=f['blood'];im[k]=np.roll(BLOODB,int(t*46),1)[k]
    ov=im.copy();fm=f['m']
    for x,y,v_,i,sc in RC:paste(ov,PR['rbc'][i],(x+t*v_)%480-40,y+4*math.sin(t+x),sc)
    im[k]=ov[k]
    if food:
        for j in range(6):
            y=(j*61+t*19)%150-22;x=(j*83+17*math.sin(t*.8+j))%GW;paste(im,GT['food'][j%3],x,min(y,112),1.05,j%2)
    x,y=GP['exit'];txt(im,(int(x),int(y)-9),'WAY OUT',SK,(236,255,236),'mm')
    X0,X1,Y0,Y1=262,354,348,487;kk=f['m'][Y0:Y1,X0:X1];pre=f['im'][Y0:Y1,X0:X1]
    for x,y,n in B:
        if 0<=x<GW+20:paste(im,bead(n,1),x,y)
    im[Y0:Y1,X0:X1][kk]=pre[kk]
    if capon:paste(im,GT['cap'],GP['seat'][0],GP['seat'][1]-4,.9)
    if store>0:
        for j in range(int(70*store)):paste(im,bead(j,1),150+((j*37)%200)*(1-.0*store),505-(j%7)*5*store-((j*13)%5),1.)
    if hep:paste(im,GT['hep'][int(hep[2])%7],hep[0],hep[1],hep[3] if len(hep)>3 else 1.)
    return im
# ---------------------------------------------------------------- the glass man
GM=pk('ghost');GB=GM['body'];GHH,GWW=GB['m'].shape
from heart import heart as _ht
HEARTS=[_ht(b=b) for b in(0.,.35,.7,1.)]
def _gm():
    h,w=GHH,GWW;yy,xx=np.mgrid[0:h,0:w];im=ramp(np.clip(.25+.10*noise(h,w,40,4)+.34*np.exp(-((xx-230)**2+(yy-330)**2)/50000),0,.99),hx('081018 0c1a26 122838 1a3a4c 245062'),.9).astype(np.uint8);nz=GB['N'][...,2].astype(float);v=np.clip((1-nz)**1.2*.62+.16+.12*GB['v'].astype(float),0,.99);P=hx('0c2434 123a4e 1e5a70 327e92 58a6b2 94d0d2 d2f2ee');g=ramp(v,P,.9);m=GB['m'];im[m]=g[m];k=GB['tie'];im[k]=(im[k]*.5+np.array([90,20,40])).astype(np.uint8);e=(m&~er(m))|(GB['e']&m&(BB(h,w)<.6));im[e]=(190,240,236)
    for n in('gut','panc','liver'):
        a,k=GM[n];k=k.copy()
        if n=='gut':k[432:]=False
        im[dil(k)&~k]=(8,20,30);im[k]=a[k]
    return im
GF=_gm();HP=(236,196);OP=dict(liver=(200,252),panc=(247,272),heart=HP,gut=(230,350),skin=(132,300))
def ghost(t,fill=0.,br=0.,hot=()):
    im=GF.copy();paste(im,HEARTS[int(1.5-1.5*math.cos(t*7))],HP[0],HP[1],.30);m=GB['m']
    if br>0:bronze(im,GB['m']*0>0,0);e=GB['nm']&(BB(GHH,GWW)<br*.8);l=im[e].mean(1,keepdims=True);im[e]=np.clip(l*np.array([1.15,.74,.42]),0,255).astype(np.uint8)
    if fill>0:                                                      # iron rises inside him like sand
        yy,xx=np.mgrid[0:GHH,0:GWW];top=lp(900,150,fill)+5*np.sin(xx*.09+t*3)+3*np.sin(xx*.23);k=m&(yy>top)&er(m,9);im[k]=np.where(BB(GHH,GWW)[k][:,None]<.72,HEAP[k],im[k])
    return im
def _heap():
    im=np.zeros((GHH,GWW,3),np.uint8);im[:]=(70,22,12);r=np.random.default_rng(3)
    for y in range(0,GHH+10,9):
        for x in range(0,GWW+10,11):paste(im,bead(int(r.integers(4)),1),x+r.uniform(-3,3)+(y//9%2)*5,y+r.uniform(-2,2))
    return (im*.86).astype(np.uint8)
HEAP=_heap()
# ---------------------------------------------------------------- tissue made of cells (skin, liver)
def vor(h,w,n,seed,ay=1.):
    r=np.random.default_rng(seed);g=max(1,int(round(math.sqrt(n*w/h))));rows=max(1,int(round(n/g)));P=np.array([((i+.5+.5*(j%2)+r.uniform(-.24,.24))*w/g,(j+.5+r.uniform(-.24,.24))*h/rows) for j in range(-1,rows+1) for i in range(-1,g+1)])
    yy,xx=np.mgrid[0:h,0:w];D=np.stack([np.hypot(xx-a,(yy-b)*ay) for a,b in P]);o=np.argsort(D,0)[:2];d1=np.take_along_axis(D,o[:1],0)[0];d2=np.take_along_axis(D,o[1:2],0)[0];return o[0],(d2-d1),P,xx-P[o[0],0],yy-P[o[0],1]
def _liv():
    L,e,P,dx,dy=vor(520,300,34,4);R=20.;v=.50+.24*np.clip(-(dx+dy)/40,-1,1)+.16*np.clip(e/12,0,1)+.07*noise(520,300,1.6,2)+.05*noise(520,300,5,3);v-=.42*np.exp(-(e/3.)**2);ok=ramp(np.clip(v,0,.99),hx('2a0a12 54161e 80282a a8443a c8664e e08c6c f2b494 fcdcc4'),.9).astype(np.uint8);bad=ramp(np.clip(v*.80-.02,0,.99),hx('100a0e 221820 382c30 50423e 6a5a50 867464 a4927e c4b49c'),.9).astype(np.uint8);d=np.hypot(dx,dy*1.05)
    for im,a in((ok,hx('2a0a30 4c1a58 743488 9c58b0 c88cd4')),(bad,hx('120a14 221826 34283a 483a4c 5e5060'))):k=d<11.5;im[k]=INK;k=d<10;im[k]=ramp(np.clip(.55-(dx+dy)/26+.1*noise(520,300,1.5,8),0,.99),a,.9).astype(np.uint8)[k]
    ck=np.abs(np.sin(dx*.23+3*np.sin(dy*.11+L))+.6*noise(520,300,4,9))<.10;bad[ck&(d>11)]=(14,8,12);return ok,bad,L,e,P
LV=_liv()
def livercells(t,k):
    """iron grains crowd the cells; one after another they are damaged"""
    ok,bad,L,e,P=LV;im=ok.copy();r=np.random.default_rng(2);o=r.permutation(len(P));hurt=np.zeros(len(P))
    for j,c in enumerate(o):hurt[c]=cl(k*2.0-.15-j/len(P)*1.2)
    m=BB(520,300)<hurt[L];im[m]=bad[m]
    for i,(x,y) in enumerate(P):
        for j in range(int(9*cl(k*1.8+.25-(i*7%11)*.03))):a=j*2.4+i;d=15+(j*5%9);paste(im,bead(i+j,0),x+d*math.cos(a)+math.sin(t*3+j),y+d*math.sin(a))
    return im,[(P[c],hurt[c]) for c in o]
SKH=(116,214,392)                                              # surface, epidermis floor, dermis floor
def _skin():
    yy,xx=np.mgrid[0:520,0:300];top=SKH[0]+5*np.sin(xx*.045)+3*np.sin(xx*.12);jn=SKH[1]+13*np.sin(xx*.105)+4*np.sin(xx*.23);fb=SKH[2]+10*np.sin(xx*.035+1);L,e,P,dx,dy=vor(520,300,330,6,1.35);v=.52-(dx+dy)/52*.6+.10*np.clip(e/5,0,1)-.36*np.exp(-(e/1.5)**2)+.05*noise(520,300,1.2,2);sky=SOFT.copy()
    ep=ramp(np.clip(v+.08*(1-(yy-top)/(jn-top+1)),0,.99),hx('6e3438 92524e b27468 cc9484 deb0a0 ecc8b8 f6dccf fcebe2'),.9);u=np.clip((yy-jn)/(jn-top+1)+1,0,1);w=np.sin(xx*.10+4*noise(520,300,(6,22),7)+yy*.35);de=ramp(np.clip(.50+.13*w+.10*noise(520,300,(3,12),5)-.0004*(yy-300),0,.99),hx('4c1622 7a2a34 a44a4e c46c68 dc9086 eeb2a4 f8d4c6'),.9)
    Lf,ef,_,fx,fy=vor(520,300,70,9);fa=ramp(np.clip(.60-(fx+fy)/60+.2*np.clip(ef/8,0,1)-.5*np.exp(-(ef/2.2)**2),0,.99),hx('5a3408 8a5a14 ba8828 dcb044 f2d272 fcecaa fffadc'),.9);im=sky;im[yy>top]=ep[yy>top];im[yy>jn]=de[yy>jn];im[yy>fb]=fa[yy>fb]
    for q,w_ in((top,2.4),(jn,1.5),(fb,1.2)):im[np.abs(yy-q)<w_]=(60,18,30)
    k=(yy>top+2)&(yy<jn-1);nl=k&(np.hypot(dx,dy*1.3)<3.6)&(yy>top+22);im[nl]=(120,58,96)
    vy=300+16*np.sin(xx*.03+.6);d=np.abs(yy-vy);im[d<17]=(40,8,20);b=d<14;im[b]=ramp(np.clip(.8-np.abs(yy-vy+4)/20,0,.99),hx('4a0c14 74161c a0242a c43a38 de5a4e'),.9).astype(np.uint8)[b];return im,k,b,vy[0],de*0+0,(yy>jn)&(yy<fb)
SKN=_skin()
def skinblock(t,k):
    im=SKN[0].copy();q=np.clip(k*1.5-(np.mgrid[0:520,0:300][1]/300*.5),0,1);im=bronze(im,SKN[1],q);im=bronze(im,SKN[5]&~SKN[2],q*.45);vy=SKN[3]
    for j in range(9):x=(j*41+t*70)%340-20;paste(im,PR['rbc'][5],x,vy[int(cl(x,0,299))],.5) if j%2 else paste(im,bead(j,1),x,vy[int(cl(x,0,299))])
    for j in range(46):
        x=(j*67)%292+4;y0=vy[x];y1=SKH[1]+22+(j*29)%62 if j%4 else SKH[1]-14-(j*7)%30;a=cl(k*2.2-j*.026)
        if a>0:paste(im,bead(j,1 if j%3 else 0),x+4*math.sin(j),lp(y0,y1,a*a*(3-2*a)))
    return im
# ---------------------------------------------------------------- organs close
ORB=lambda pal,sd:bgd(pal,sd,(150,230,150)) if 0 else ramp(np.clip(.28+.12*noise(520,300,34,sd)+.35*np.exp(-((np.mgrid[0:520,0:300][1]-150)**2+(np.mgrid[0:520,0:300][0]-220)**2)/22000),0,.99),hx(pal),.9).astype(np.uint8)
BGP=ORB('0a0a24 12123a 1c1e54 2a3070 3c488c',3);BGL=ORB('060e10 0c1c1e 14302e 1e4640 2c5e52',5);BGT=ORB('16040c 280814 400e1e 5a162a 762238',9)
_pi,_pm=PR['panc'][0];_li,_lm=PR['liver'][0];_rr=np.random.default_rng(12)
def spots(m,n):
    y,x=np.nonzero(er(m,13));i=_rr.permutation(len(y));P=[]
    for j in i:
        if all((x[j]-a)**2+(y[j]-b)**2>130 for a,b in P):P.append((int(x[j]),int(y[j])))
        if len(P)>=n:break
    return P
PSP,LSP=spots(_pm,60),spots(_lm,48)
def organ(bg,im0,m,S,k,t,dark=(.62,.50,.44),dx=0,dy=0,src=(150,560)):
    im=bg.copy();a=im0.astype(np.float32)*(1-.75*k*(1-np.array(dark)));s=np.roll(np.roll(m,14+dy,0),10+dx,1);im[s]=(im[s]*.5).astype(np.uint8);q=np.roll(np.roll(m,dy,0),dx,1);im[dil(q)]=INK;im[q]=np.roll(np.roll(a,dy,0),dx,1)[q].astype(np.uint8)
    for j,(x,y) in enumerate(S):
        u=cl(k*1.7-j/len(S)*.8)
        if u>0:u=u*u*(3-2*u);paste(im,bead(j,1),lp(src[0]+(j%9-4)*16,x+dx,u),lp(src[1],y+dy,u))
    return im
def meter(v,k,t,x=22,y=80):
    """blood sugar bar, no numbers"""
    w,h=226,40;v[y+3:y+h+3,x+3:x+w+3]=(5,4,10);v[y-2:y+h+2,x-2:x+w+2]=INK;v[y:y+h,x:x+w]=(236,240,244);v[y:y+4,x:x+w]=(60,120,220);txt(v,(x+8,y+22),'SUGAR',VT(32),(30,36,70),'lm');a=x+80;v[y+12:y+32,a:a+138]=(196,204,216);n=int(138*k);c=(60,190,130) if k<.42 else (244,170,40) if k<.7 else (232,60,60);v[y+12:y+32,a:a+n]=c;v[y+12:y+15,a:a+n]=np.minimum(255,np.array(c)+50)
def bag(im,x,y,lv,t,sc=1.):
    h,w=im.shape[:2];yy,xx=np.mgrid[:h,:w].astype(np.float32);X1=(xx-x)/(56*sc);Y1=(yy-y)/(82*sc);d=np.abs(X1)**6+np.abs(Y1)**7;m=d<1;im[(np.abs((xx-x)/(59*sc))**6+np.abs((yy-y)/(85*sc))**7<1)&~m]=INK;cv2.line(im,(int(x),0),(int(x),int(y-82*sc)),INK,8);cv2.line(im,(int(x),0),(int(x),int(y-82*sc)),(200,40,46) if lv<.97 else (214,222,232),4)
    top=y+72*sc-140*sc*lv+2.2*np.sin(xx*.12+t*4);v=.62-.42*X1-.25*Y1-.5*np.clip(np.sqrt(d)-.6,0,1);im[m]=ramp(np.clip(v*.6+.42,0,.99),hx('6a7488 98a4b4 c0cad4 e2e8ee f8fbff'),.9).astype(np.uint8)[m];f=m&(yy>top);im[f]=ramp(np.clip(v,0,.99),hx('30040e 6a0c1c a01826 cc2c34 ea5a50 ffa890'),.9).astype(np.uint8)[f];im[m&(np.abs(yy-top)<1.6)]=(255,190,180);im[m&(np.abs(X1+.74)<.05)&(np.abs(Y1)<.7)]=(255,236,230)
    a,b,c,e=int(x-40*sc),int(x+40*sc),int(y-16*sc),int(y+34*sc);cv2.rectangle(im,(a-2,c-2),(b+2,e+2),INK,-1);cv2.rectangle(im,(a,c),(b,e),(246,240,226),-1);cv2.rectangle(im,(a,c),(b,c+7),(200,40,52),-1);txt(im,(int(x),(c+e)//2+4),'BLOOD',VT(32),(30,20,40),'mm')
def tick(v,x,y,q,c=MINT,s=1.):
    k=cl(q/.16)
    if k<=0:return
    a=(x-6*s,y);b=(x-1*s,y+5*s);d=(x+8*s,y-7*s);P=lambda p:(int(round(p[0])),int(round(p[1])))
    for w_,cc in((6,INK),(3,c)):
        e=(lp(a[0],b[0],cl(k*2)),lp(a[1],b[1],cl(k*2)));cv2.line(v,P(a),P(e),cc,w_)
        if k>.5:e=(lp(b[0],d[0],k*2-1),lp(b[1],d[1],k*2-1));cv2.line(v,P(b),P(e),cc,w_)
def tubeic(v,x,y,lv):
    """blood sample tube"""
    cv2.rectangle(v,(x-13,y-44),(x+13,y+44),INK,-1);cv2.circle(v,(x,y+44),13,INK,-1);cv2.rectangle(v,(x-10,y-34),(x+10,y+44),(216,230,238),-1);cv2.circle(v,(x,y+44),10,(216,230,238),-1);h=int(66*lv)
    if h>0:cv2.circle(v,(x,y+44),9,(176,26,36),-1);cv2.rectangle(v,(x-9,y+44-h),(x+9,y+44),(176,26,36),-1);cv2.rectangle(v,(x-6,y+46-h),(x-4,y+44),(240,110,100),-1)
    cv2.rectangle(v,(x-14,y-48),(x+14,y-32),INK,-1);cv2.rectangle(v,(x-12,y-46),(x+12,y-34),(236,180,50),-1);cv2.rectangle(v,(x-12,y-46),(x+12,y-43),(255,226,140),-1)
HER=pk('sis')
