"""Heavy legs after weeks of back pain: prostate cells rode the valveless veins to the spine and now press on the cord. Stairwell in morning light, real pelvis and column, the spine cut down the middle."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/squeezedcord']
from kit import *
import kit
from functools import lru_cache
from scipy.ndimage import label as cc
D_='/home/claude/px/vid/squeezedcord/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
C,DUR=cues('squeezedcord',dict(morn=('this morning',0,-.08),wont=('its his',0,-.06),stairs=('climb the',0,-.04),what=('what just',0,-.10),he=('hes 74',0,-.08),ago=('years ago',0,-.08),prost=('prostate cancer',0,-.04),veins=('and there',0,-.04),pelv=('from the pelvis',0,-.06),up=('straight up',0,-.10),open=('an open',0,-.06),few=('a few',0,-.08),took=('took it',0,-.04),settle=('and settled',0,-.02),bone=('the bone',0,-.02),pain=('that was',0,-.08),but=('but behind',0,-.08),tun=('runs a',0,-.06),cord=('and in',0,-.04),spi=('spinal cord',0,-.05),wire=('every wire',0,-.08),now=('now the',0,-.08),push=('pushing in',0,-.04),swell=('the cord',0,-.06),slow=('slow',0,-.40),heavy=('heavy legs',0,-.06),numb=('numb feet',0,-.05),blad=('then the',0,-.06),old=('it sounds',0,-.08),bad=('with a',0,-.04),book=('book him',0,-.06),by=('by next',0,-.08),may=('he may',0,-.06),today=('so today',0,-.08),ster=('a steroid',0,-.05),soon=('as soon',0,-.04),bring=('to bring',0,-.08),down=('swelling down',0,-.04),mri=('and an',0,-.06),spine=('of the',0,-.02),within=('always within',0,-.06),surg=('then surgery',0,-.06),radi=('or radiotherapy',0,-.02),free=('to free',0,-.05),past=('cancer in',0,-.08),weak=('and weak',0,-.05),emer=('thats an',0,-.06),nota=('not an',0,-.05),still=('hes still',0,-.08),keep=('keep him',0,-.08)),1.05)
c=C;LBL=LB
RT=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];RIM=RT(H,W);RV=RT(VH,VW);N20=noise(H,W,22,8)
VIO=(150,104,190);AQU=(52,190,164)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx/w,a/2/w,1-a/2/w)*w;cy=cl(cy/h,b/2/h,1-b/2/h)*h;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
DU=np.random.default_rng(5).uniform(0,1,(40,4))
def dust(im,t,n=24,col=(255,236,190)):
    h,w=im.shape[:2]
    for a,b,q,d in DU[:n]:
        x=int((a*w+t*(6+10*q)+8*math.sin(t*1.3+d*6))%w);y=int((b*h-t*7*(.4+q))%h)
        if math.sin(t*2+d*20)>-.3:im[y:y+1+(q>.7),x]=np.clip(im[y:y+1+(q>.7),x]*.3+np.array(col)*.7,0,255)
# ------------------------------------------------------------------ him
GRN_=hx('021812 04281c 083c2a 0e543a 166e4c 228a60 3aa67a')
def seam(d):
    """white slit under the arm is a seam of the shell: colour it as cardigan"""
    a=d['im'].astype(int);k=d['him']&(a.min(-1)>95)&(a.max(-1)-a.min(-1)<52);l,n=cc(k,np.ones((3,3)));yy,xx=np.nonzero(k);S=[]
    for i in range(1,n+1):
        y,x=np.nonzero(l==i)
        if 140<y.mean()<240 and len(y)>3:S.append((len(y),i))
    S.sort()
    for _,i in S[:-1]:q=l==i;d['im'][q]=GRN_[np.clip((a[q].mean(-1)/255*5).astype(int),0,5)]
    return d
LIFT=[seam(d) for d in pk('lift')];IDLE=[seam(d) for d in pk('idle')];FOOT=pk('foot');BUST=pk('bust');CHAIR=pk('chair');MRI=pk('mri')
def aged(im):
    im=im.copy()
    for P in([(150,121),(163,119),(182,119),(194,121)],[(153,127),(166,125),(180,125),(192,127)],[(159,166),(154,174),(152,181)],[(184,166),(190,174),(192,181)],[(141,155),(148,158),(155,157)],[(189,157),(195,158),(201,155)]):
        p=np.round(bez(P,14)).astype(int)
        for x,y in p:im[y,x]=(im[y,x]*.66).astype(np.uint8);im[y+1,x]=np.clip(im[y+1,x]*1.12+6,0,255).astype(np.uint8)
    return im
for d in BUST:d['im']=aged(d['im'])
def crown(d):
    """his white hair, seen from the feet: the far rim of the head"""
    a=d['im'].astype(int);k=d['him']&(a[...,0]>a[...,2]*1.22)&(a[...,0]>40);k=cv2.morphologyEx(k.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7)))>0;l,n=cc(k);best=max(range(1,n+1),key=lambda i:(l==i).sum()) if n else 0;h=l==best
    if h.sum()<250:return d
    r=h&~(np.roll(h,(2,-6),(0,1))&np.roll(h,(5,-3),(0,1)));g=np.random.default_rng(3).random(h.shape);d['im'][r]=np.where(g[r][:,None]>.72,(120,120,132),np.where(g[r][:,None]>.3,(226,228,236),(186,188,200)));return d
for d in MRI:crown(d)
def pulse(im,x,y,t,r=26,col=(255,70,60)):
    d=np.hypot(X_-x,Y_-y);p=.5+.5*math.sin(t*5.2);k=(np.exp(-(d/(r*(.55+.25*p)))**2)*(.62+.3*p))>RIM+.03;im[k]=np.clip(im[k]*.45+np.array(col)*.6,0,255).astype(np.uint8)
    z=(t*.9)%1;k=(np.abs(d-(6+z*r*1.5))<1.3)&(RIM>z*.9);im[k]=(255,196,150)
GHO=hx('06102c 0c2450 16427e 2a6cac 54a0d2 98d2ee e0f8ff')
@lru_cache(8)
def ghost(i):
    d=IDLE[i];a=d['im'];g=(a.astype(float)@np.array([.3,.59,.11]))/255;im=(a*np.array([.24,.24,.36])).astype(np.uint8);h=d['him'];im[h]=ramp(np.clip(g*.72,0,.99),GHO,.8)[h];o=cv2.dilate(h.astype(np.uint8),np.ones((3,3)))>0;im[o&~h]=(120,200,240);return im
def wires(im,p,t,g=1.,k=1.,al=1.):
    """cord and the leg nerves inside him; g = how much signal gets past the squeeze, k = how far drawn"""
    m=np.array(p['cord'][::-1]);co=np.array(p['con']);s=np.array(p['sac'])
    for q in 'LR':
        P=np.r_[m,[co],[s],[p['h'+q]],[(np.array(p['h'+q])+p['k'+q])/2],[p['k'+q]],[(np.array(p['k'+q])+p['f'+q])/2+[2,0]],[p['f'+q]],[p['t'+q]]];L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.arange(0,L[-1]*k,1.);X=np.stack([np.interp(u,L,P[:,i]) for i in(0,1)],1);pt=[np.round(X).astype(np.int32)]
        n=len(m);cu=int(min(len(u),L[n]))
        cv2.polylines(im,pt,False,(50,26,6),5);cv2.polylines(im,pt,False,(206,140,40),3);cv2.polylines(im,[pt[0][:cu]],False,(50,26,6),7);cv2.polylines(im,[pt[0][:cu]],False,(236,184,74),4)
        for i in range(9):
            v=((t*.62+i/9)%1)*L[-1]
            if v<L[-1]*k and (v<L[5] or (i*.37)%1<g):x,y=np.interp(v,L,P[:,0]),np.interp(v,L,P[:,1]);cv2.circle(im,(int(x),int(y)),4,(120,70,10),-1);cv2.circle(im,(int(x),int(y)),3,(255,250,206),-1)
IQ=lambda t:int(max(0,t)*2.6)%5
def foot(q):
    n=int(cl(q)*11+.5);return FOOT[n]
# ------------------------------------------------------------------ the road
PEL=pk('pel');TALL=pk('tall')
def deep(h,w,seed=9):
    y,x=np.mgrid[0:h,0:w];v=.20+.10*noise(h,w,24,seed)+.40*np.exp(-(((x-w*.45)/(w*.42))**2+((y-h*.5)/(h*.5))**2));im=ramp(np.clip(v,0,.99),hx('0c0a1a 141028 201a3e 302858 443a76 5e5294'),.9).astype(np.uint8);r=np.random.default_rng(2)
    for _ in range(h*w//2200):im[r.integers(2,h-2),r.integers(2,w-2)]=(170,150,210)
    return im
def comp(s,seed):
    h,w=s['m'].shape;im=deep(h,w,seed);sh=np.roll(np.roll(s['m'],8,0),6,1);im[sh]=(im[sh]*.5).astype(np.uint8);im[s['m']]=s['im'][s['m']];return im
PB,TB=comp(PEL,9),comp(TALL,4)
_a=PEL['im'].astype(int);_l,_n=cc(PEL['m']&(_a[...,0]>1.45*_a[...,1])&(_a[...,0]>70)&~PEL['pros']&~PEL['vein']);_k=max(range(1,_n+1),key=lambda i:(_l==i).sum());from scipy.ndimage import binary_fill_holes;BLA=binary_fill_holes(cv2.morphologyEx((_l==_k).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0)
PROS=cv2.morphologyEx(PEL['pros'].astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0
def arc(P):P=np.asarray(P,float);return P,np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
def at(A,u):P,L=A;return np.interp(u*L[-1],L,P[:,0]),np.interp(u*L[-1],L,P[:,1])
def _road(q):
    P=np.asarray(q,float);P=P if P.shape[-1]==2 else P[...,:2];return arc(P)
RP=_road(PEL['road']);RL={k:_road(v) for k,v in TALL['road'].items()}
@lru_cache(64)
def _cell(r,k):
    im=np.zeros((H,W,3),np.uint8);im[:]=(255,0,255);x,y=40,40;M.blob(im,x,y,r*1.08,r*.95,hx('2c1838 4a2c5c 6c4684 9068a8 b490c6 d8bce2'),(18,8,24),3+r,None,k*.7);cv2.circle(im,(x+1,y+1),max(1,int(r*.42)),(44,20,66),-1);im[y-1:y+1,x-1:x+1]=(120,80,150);im=im[20:61,20:61].copy();return im,~((im[...,0]==255)&(im[...,1]==0)&(im[...,2]==255))
def cellp(im,x,y,r=5,rot=0.):
    """one dull purple cell with a nucleus"""
    a,m=_cell(r,int(rot*1.4)%9);x,y=int(round(x))-20,int(round(y))-20;h,w=im.shape[:2]
    if x<0 or y<0 or x+41>w or y+41>h:return
    im[y:y+41,x:x+41][m]=a[m]
def flowb(im,A,t,vis,n=16,sp=.10):
    h,w=vis.shape
    for i in range(n):
        x,y=at(A,(t*sp+i/n)%1);x,y=int(x),int(y)
        if 2<y<h-2 and 2<x<w-2 and vis[y,x]:im[y-1:y+2,x]=(214,232,255);im[y,x-1:x+2]=(240,248,255)
def vglow(im,m,t,k=1.):
    p=.5+.5*math.sin(t*5);im[m]=np.clip(im[m]*(1.05+.25*k)+np.array([8,20,40])*k*(1+p),0,255).astype(np.uint8);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m
    if k>.5:im[o]=(150,206,255)
def pelvis(t,mode):
    im=PB.copy()
    if mode!='blad':
        k=PROS;p=.5+.5*math.sin(t*5)
        if mode=='pros':
            im[PEL['pros']]=np.clip(im[PEL['pros']]*(1.15+.15*p)+np.array([24,6,20]),0,255).astype(np.uint8);o=(cv2.dilate(k.astype(np.uint8),np.ones((7,7)))>0)&~(cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0);im[o]=(255,196,232)
        else:vglow(im,PEL['vein'],t);flowb(im,RP,t,PEL['vein'],9,.42)
        x,y=PEL['pr'];n=ss(t,c['prost'],c['prost']+.4)
        for i in range(5):
            if n>i/5:cellp(im,x-9+(i%3)*8+math.sin(t*2+i),y-1+(i//3)*8-(i%2)*4+math.cos(t*2.3+i),3,i)
    else:
        g=(PB@np.array([.3,.59,.11]))[...,None]*np.array([.42,.46,.66]);k=BLA;p=.5+.5*math.sin(t*5);im=g.astype(np.uint8);im[k]=np.clip(PB[k]*(1.1+.14*p)+10,0,255).astype(np.uint8);o=(cv2.dilate(k.astype(np.uint8),np.ones((7,7)))>0)&~(cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0);im[o]=(255,226,120)
    dust(im,t,14,(170,150,220));return im
def tall(t):
    im=TB.copy();vglow(im,TALL['vein'],t);[flowb(im,A,t+k,TALL['vein'],26,.13) for k,A in RL.items()];return im
# ------------------------------------------------------------------ the spine cut down the middle
SC,SB,SE,SU,SR=[pk('sec_'+n) for n in('scl','b','e','sur','rad')];FAR=pk('sec_far')[0]
CSF,DURA,ROOT,CORD,TRA,VEIN,MET,WHI=5,6,7,8,9,14,16,17   # labels of sec.py
gk=[(0,1.),(c['push'],1.),(c['swell'],.75),(c['slow'],.55),(c['slow']+.7,.28),(c['numb'],.20),(c['blad'],.12),(c['bring'],.12),(c['down']+.5,.36),(c['surg'],.36),(c['radi']+.4,.36),(c['free'],.6),(c['free']+.9,1.),(99,1.)]
sig=lambda t:float(np.interp(t,[a for a,_ in gk],[b for _,b in gk]))
_T=np.arange(0,DUR+2,.01);PH=np.cumsum(np.interp([sig(x) for x in _T],[0,1],[.10,.62]))*.01;phase=lambda t:float(np.interp(t,_T,PH))
def signals(im,s,t,g):
    P=s['mid'];A=arc(P);n=15;ph=phase(t)
    for i in range(n):
        q=ph+i/n;u=q%1;j=(i*7+int(q)*3)%n/n
        if u>.47 and j>=g:                       # it stalls against the squeeze and fades
            if u>.60:continue
            u=.47+.2*(u-.47)
        x,y=at(A,u);o=((i*5)%4-1.5)*float(np.interp(u*len(P),np.arange(len(P)),s['w']))*.20;x+=o;x,y=int(x),int(y)
        if 3<y<H-6:
            for r,co in((5,(110,54,6)),(4,(255,206,70)),(2,(255,255,240))):cv2.ellipse(im,(x,y),(max(1,r-1),r+2),0,0,360,co,-1)
def section(t,s,g=1.,sg=True,dim=None,al=0.):
    im=s['im'].copy();L=s['L']
    k=L==CSF;f=np.sin(Y_*.16-t*5+X_*.05)+.5*N20;q=k&(f>1.05)&(RIM<.45);im[q]=(70,130,190)
    k=L==VEIN;f=np.sin(Y_*.30+X_*.12+t*7);q=k&(f>.72)&(RIM<.6);im[q]=(190,218,255)
    k=L==MET
    if k.any():f=np.sin(X_*.10+t*2.1)+np.sin(Y_*.11-t*1.6)+.8*N20;q=k&(f>1.1)&(RIM<.5);im[q]=(176,146,196)
    if dim is not None and al>0:im[~dim]=(im[~dim]*(1-al*np.array([.66,.64,.52]))).astype(np.uint8)
    if sg:k=np.isin(L,(CORD,TRA));im[k]=(im[k]*np.array([.74,.66,.60])).astype(np.uint8);signals(im,s,t,g)
    return im
_S=SC[-1];CANAL=cv2.morphologyEx(np.isin(_S['L'],(CORD,TRA,CSF,DURA,ROOT)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0;CORDM=cv2.morphologyEx(np.isin(_S['L'],(CORD,TRA)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0
_c=cv2.connectedComponents(CANAL.astype(np.uint8))[1];CANAL=_c==max(range(1,_c.max()+1),key=lambda i:(_c==i).sum())
FA=[(L==WHI)|(L==MET) for L in(_S['L'],)][0];_y,_x=np.nonzero(FA);T8=(float(_x.mean()),float(_y.mean()));TX,TY=SB[-1]['tip'];MX,MY=SC[0]['mid'][30]
pick=lambda F,k:F[int(cl(k)*(len(F)-1)+.5)]
def gauge(v,t,g,a0=None):
    y0=26 if a0 is None else int(lp(-60,26,ss(t,a0,a0+.18)));w,h=226,52;x=22
    if y0<-52:return
    co=(250,206,84) if g>.6 else (250,140,50) if g>.33 else (228,64,72);a,b=max(0,y0),y0+h;v[max(0,y0+3):y0+h+3,x+3:x+w+3]=(5,4,12);v[a:b,x:x+w]=(20,14,34);v[a:max(0,y0+2),x:x+w]=(250,240,214)
    if y0>-10:
        txt(v,(x+w//2,y0+15),'SIGNAL TO LEGS',VT(32),(246,240,226),'mm')
        for j in range(15):on=g*15>j+.2;xx=x+9+j*14;v[max(0,y0+30):y0+44,xx:xx+11]=co if on else (52,44,72);(on and v[max(0,y0+30):y0+33,xx:xx+11].__setitem__(slice(None),np.minimum(255,np.array(co)+50)))
def ring(v,x,y,r,t,col=(255,226,120)):
    for a in range(0,360,45):cv2.ellipse(v,(int(x),int(y)),(r,r),t*60,a,a+26,(20,10,20),5);cv2.ellipse(v,(int(x),int(y)),(r,r),t*60,a,a+26,col,2)
# ------------------------------------------------------------------ props
WALL=np.clip(cv2.GaussianBlur(BUST[0]['im'],(0,0),14)*0+ramp(np.clip(.34+.05*N20+.34*np.exp(-(((X_-110)/130)**2+((Y_-170)/170)**2)),0,.99),hx('12142c 1c2244 28325e 38467a 4c5e96 647ab0 8096c6 9cb0d8'),.9),0,255).astype(np.uint8)
def _cal():
    w,h=212,250;im=np.zeros((h,w,3),np.uint8);y,x=np.mgrid[0:h,0:w];im[:]=np.where((RT(h,w)>.5)[...,None],(248,243,228),(240,233,214));im[:44]=(150,58,64);im[:3]=(200,100,96);im[41:44]=(90,28,40)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1'
    for i,a in enumerate('MTWTFSS'):d.text((20+i*29,22),a,font=VT(32),fill=(252,240,220),anchor='mm')
    for r in range(5):
        for i in range(7):
            X,Y=7+i*29,52+r*39;d.rectangle((X,Y,X+24,Y+33),fill=(255,252,242) if i<5 else (226,222,226),outline=(150,142,160))
            if r<2 or(r==2 and i<2):d.line((X+5,Y+7,X+19,Y+26),fill=(170,160,176),width=2)
    im=np.array(I);cv2.rectangle(im,(0,0),(w-1,h-1),(30,20,40),2);return im
CALP=_cal();CX0,CY0=44,150
def calendar(t,mode):
    im=WALL.copy();h,w=CALP.shape[:2];a=CALP.copy();q=t-c['book'] if mode=='next' else t-c['today'];sw=int(round(1.5*math.sin(t*3)));X0,Y0=CX0+sw,CY0-28
    def loop_(x0,y0,x1,y1,k,col):
        cx,cy=(x0+x1)/2,(y0+y1)/2;n=np.linspace(-2.2,-2.2+6.7*k,60);p=[np.round(np.stack([cx+(x1-x0)/2*1.05*np.cos(n),cy+(y1-y0)/2*1.18*np.sin(n)+n*.5],1)).astype(np.int32)];cv2.polylines(a,p,False,(90,14,30),6);cv2.polylines(a,p,False,col,4)
    m=np.ones((h,w),bool)
    if mode=='next':
        loop_(8,130+39,204,163+39,ss(q,.08,.42),(226,40,58));b=ss(q,.62,1.24)*1.15
        if b>0:
            yy,xx=np.mgrid[0:h,0:w];f=(h-yy)/h+.05*N20[:h,:w]+.03*np.sin(xx*.13+t*9);m=f>b;e=m&(f<b+.10);a[e]=(a[e]*.35).astype(np.uint8);e=m&(f<b+.035);a[e]=(255,150,40);e=m&(f<b+.014);a[e]=(255,236,150)
    else:loop_(65,130,89,163,ss(q,.06,.34),(20,150,110));a[132:162,67:88]=np.clip(a[132:162,67:88]*np.array([.62,1.,.84]),0,255)
    k=np.zeros((H,W),bool);k[Y0:Y0+h,X0:X0+w]=m;s=np.roll(np.roll(k,8,0),6,1);im[s]=(im[s]*.5).astype(np.uint8);im[Y0:Y0+h,X0:X0+w][m]=a[m]
    for x in(60,150):cv2.circle(im,(X0+x,Y0+3),7,(40,36,56),-1);cv2.circle(im,(X0+x,Y0+3),5,(180,190,206),-1);cv2.circle(im,(X0+x-1,Y0+1),2,(250,250,255),-1)
    if mode=='next' and q>.62:
        r=np.random.default_rng(7)
        for i in range(26):
            z=(t*r.uniform(.5,1.1)+r.uniform())%1;x=X0+r.uniform(0,w)+8*math.sin(t*3+i);y=Y0+h*(1-ss(q,.62,1.24))-z*90
            if 0<y<H and 0<x<W:im[int(y):int(y)+2,int(x):int(x)+2]=(255,int(210-120*z),60)
    dust(im,t,14);return im
def _tabl(tilt,rot):
    """round white tablet, shaded per pixel: flat disc with a bevel and a score line, tilted"""
    n=150;y,x=np.mgrid[0:n,0:n]-n/2+.5;R=52;ct,st_=math.cos(tilt),math.sin(tilt);th=17;o=np.zeros((n,n,3),np.uint8);m=np.zeros((n,n),bool);z0=th*st_
    yt=(y+z0/2)/max(ct,.12);r=np.hypot(x,yt);top=r<R;side=(~top)&(np.abs(x)<R)&(y>-z0/2)&(y<z0/2+np.sqrt(np.clip(R*R-x*x,0,None))*ct);v=.80-.10*(x+y)/R*.5-.34*np.clip((r-R+9)/9,0,1)*((x+yt)>0)+.16*np.clip((r-R+9)/9,0,1)*((x+yt)<0);u=x*math.cos(rot)+yt*math.sin(rot);v=np.where(np.abs(u)<2.5,.42,np.where(np.abs(u-4)<1.6,.98,v));w=.52-.36*x/R
    pal=hx('4a4a66 6c6e8c 9092ae b2b6cc d0d4e2 e6e9f1 f6f8fb ffffff');o=ramp(np.clip(np.where(top,v,w)+.02*N20[:n,:n],0,.99),pal,.8).astype(np.uint8);m=top|side;e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);o[e]=(30,24,48);return o,m
TABS=[_tabl(a,r) for a,r in zip(np.linspace(.25,.95,14),np.linspace(-1.1,.5,14))]
def _tray():
    v=np.where(Y_<250,.30+.05*N20+.25*np.exp(-(((X_-110)/120)**2+((Y_-120)/120)**2)),.55-.0011*(Y_-250)+.04*np.sin(Y_*.9)+.03*N20);im=np.where((Y_<250)[...,None],ramp(np.clip(v,0,.99),hx('0e2a2c 164042 22585a 327476 4a9290 6cb0aa'),.9),ramp(np.clip(v,0,.99),hx('2e3a4c 445468 5e7086 7a8ea4 98aabe b6c6d4 d2dee6 ecf2f6'),.9)).astype(np.uint8);im[248:251]=(24,24,40);im[251:254]=(240,246,250);return im
TRAY=_tray()
def tablet(t):
    q=t-c['ster'];im=TRAY.copy();f=cl(q/.30);y=lp(-90,330,f*f) if q<.30 else 330-34*max(0,math.sin((q-.30)/.24*math.pi))*(q<.54)-9*max(0,math.sin((q-.54)/.14*math.pi))*(.54<=q<.68);k=int(cl(q/.68)*13);a,m=TABS[k];h=(330-y)/420;cv2.ellipse(im,(158,372),(int(56-30*h),int(26-14*h)),0,0,360,(74,88,110),-1);K=(((X_-158)/62)**2+((Y_-376)/30)**2<1)&(RIM<.4*(1-h));im[K]=(50,60,84)
    n=m.shape[0];x0,y0=int(150-n/2),int(y-n/2);M_=np.zeros((H,W),bool);ya,yb=max(0,y0),min(H,y0+n)
    if yb>ya:im[ya:yb,x0:x0+n][m[ya-y0:yb-y0]]=a[ya-y0:yb-y0][m[ya-y0:yb-y0]]
    if q>.30:
        z=(q-.30)/.35
        if z<1:cv2.ellipse(im,(155,376),(int(58+50*z),int(28+22*z)),0,0,360,(236,244,250),2)
    s=(q*.8)%1.6;K=(np.abs(X_+Y_*.5-s*420)<9)&(Y_>254)&(RIM<.35);im[K]=(255,255,255);dust(im,t,16,(220,246,240));return im
def _mroom():
    v=np.where(Y_<400,.36+.05*N20+.32*np.exp(-(((X_-60)/130)**2+((Y_-90)/150)**2)),.42-.0016*(Y_-400)+.03*N20);im=ramp(np.clip(v,0,.99),hx('0a1a26 102836 183a4a 245262 367080 5292a0 7cb4be'),.9).astype(np.uint8);im[398:402]=(12,18,30)
    for x in range(0,W,60):im[:398,x:x+2]=(im[:398,x:x+2]*.7).astype(np.uint8)
    return im
MROOM=_mroom()
def mriroom(t):
    d=pick(MRI,ss(t,c['mri'],c['spine']+.25));im=MROOM.copy();sh=np.roll(np.roll(d['m'],10,0),-8,1);im[sh]=(im[sh]*.5).astype(np.uint8);im[d['m']]=(d['im'][d['m']]*np.array([.90,.94,.98])).astype(np.uint8);k=(d['im'][...,1]>d['im'][...,0]*1.35)&d['m']&(Y_<330)&(X_>65);p=.5+.5*np.sin(np.arctan2(Y_-228,X_-145)*2-t*6);im[k]=np.clip(im[k]*(1+.6*p[k][:,None]),0,255).astype(np.uint8);dust(im,t,14,(190,230,240));return im
def scan(t):
    q=cl((t-c['spine']-.20)/(c['within']+.10-c['spine']));im=(FAR['mri']*.0).astype(np.uint8);im[:]=(6,10,18);im[::26,:]=(12,22,34);im[:,::26]=(12,22,34);y=int(lp(30,H+8,q));k=np.zeros((H,W),bool);k[:max(0,y)]=True;a=np.clip(FAR['mri']*1.18,0,255).astype(np.uint8);sh=a.max(-1)>14;k&=sh;im[k]=a[k]
    if y<H:
        im[max(0,y-3):max(0,y)]=(120,220,230);z=np.zeros((H,W),bool);z[max(0,y-46):max(0,y)]=True;z&=RIM<np.clip((Y_-y+46)/46*.4,0,1);im[z]=(70,150,170)
    return im
def dial(v,x,y,r,k,t):
    cv2.circle(v,(x+3,y+4),r+4,(4,6,12),-1);cv2.circle(v,(x,y),r+4,(20,16,30),-1);cv2.circle(v,(x,y),r+2,(196,150,70),-1);cv2.circle(v,(x,y),r-1,(246,241,226),-1);cv2.ellipse(v,(x,y),(r-4,r-4),-90,0,360*k,(90,200,170),-1)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+(r-3)*math.cos(a)),int(y+(r-3)*math.sin(a))),(int(x+(r-8)*math.cos(a)),int(y+(r-8)*math.sin(a))),(40,30,50),2)
    for a,l,w in((k*2*math.pi-math.pi/2,.80,3),(k*2*math.pi*2-math.pi/2,.5,4)):cv2.line(v,(x,y),(int(x+r*l*math.cos(a)),int(y+r*l*math.sin(a))),(40,26,50),w)
    cv2.circle(v,(x,y),3,(200,50,60),-1)
def beams(im,t,k):
    for i,a in enumerate((math.radians(200),math.radians(160),math.radians(20),math.radians(-20))):
        dx,dy=math.cos(a),math.sin(a);u=(X_-(TX-14))*dx+(Y_-TY)*dy;w=np.abs(-(X_-(TX-14))*dy+(Y_-TY)*dx);K=(u>-4)&(u<260)&(w<15)&(u>260*(1-k))&(RIM<(.22+.10*np.sin(u*.18+t*9)));im[K]=(170,255,206);K=(u>16)&(u>260*(1-k))&(np.abs(w-15)<.9);im[K]=(110,226,170)
# ------------------------------------------------------------------ film
WIDE0=(150,262,1.14)
bk=lambda d:(d['pts']['t8'][0]-27,d['pts']['t8'][1]+22)
def wide(t,d,cam,back=0.,s=(0,0)):
    im=d['im'].copy()
    if back:x,y=bk(d);pulse(im,x,y,t,22)
    dust(im,t);return viewL(im,cam[0]+s[0],cam[1]+s[1],cam[2])
def frame(t):
    t=float(t);sx=sy=0
    if t<c['morn']:                                   # foot goes up, hangs, drops
        q=ss(t,.0,.42)*(1-ss(t,.80,.96));q+=.03*math.sin(t*40)*(.42<t<.8);d=LIFT[int(cl(q)*11+.5)];s=shake(t-.95,5);z=keys(t,[(0,WIDE0),(.5,(150,266,1.18)),(c['morn'],(142,230,1.36))]);v,q_=wide(t,d,z,1,s)
        LBL(v,t,.04,c['morn']-.04,'HIS BACK HAS HURT','FOR WEEKS',None,RED)
    elif t<c['what']:
        T=t-c['morn'];q=ss(T,.02,.62);D0=c['stairs']+.18;q=q*(1-ss(t,D0,D0+.15))+(.035*math.sin(T*34) if .62<T and t<D0 else 0);d=foot(q);im=d['im'].copy();dust(im,t);s=shake(t-D0-.14,7);z=keys(t,[(c['morn'],(120,320,1.14)),(D0,(112,340,1.34)),(c['what'],(112,340,1.30))]);v,_=viewL(im,z[0]+s[0],z[1]+s[1],z[2])
        LBL(v,t,c['morn'],c['wont']-.04,'THIS MORNING','',None,GOLD);LBL(v,t,c['wont'],c['what']-.04,"HIS LEGS WON'T",'CLIMB THE STAIRS',None,RED)
    elif t<c['he']:
        z=keys(t,[(c['what'],(150,190,1.6)),(c['he'],(154,160,2.05))]);v,_=wide(t,IDLE[IQ(t)],z,1);LBL(v,t,c['what'],c['he']-.04,'WHAT JUST','HAPPENED?',None,RED)
    elif t<c['ago']:
        im=BUST[IQ(t)]['im'].copy();dust(im,t);v,_=viewL(im,160,lp(236,226,ss(t,c['he'],c['ago'])),lp(1.12,1.28,ss(t,c['he'],c['ago'])));
        LBL(v,t,c['he'],c['ago']-.04,"HE'S 74",'',None,GOLD)
    elif t<c['up']:
        m='pros' if t<c['veins'] else 'vein';im=pelvis(t,m);x,y=PEL['pr'];z=keys(t,[(c['ago'],(170,300,1.12)),(c['prost'],(158,330,1.30)),(c['prost']+.5,(x+6,y-24,2.05)),(c['veins'],(x+8,y-26,2.15)),(c['veins']+.7,(200,330,1.55)),(c['up'],(190,190,1.5))]);v,q=viewL(im,*z)
        LBL(v,t,c['ago'],c['prost']-.04,'YEARS AGO','',None,GOLD);LBL(v,t,c['prost'],c['veins']-.04,'PROSTATE CANCER','',q(x+4,y+4) if t>c['prost']+.45 else None,VIO);LBL(v,t,c['veins'],c['pelv']-.04,'THERE ARE VEINS','',None,BLU);LBL(v,t,c['pelv'],c['up']-.04,'FROM THE PELVIS','',None,BLU)
    elif t<c['settle']:
        im=tall(t);A=RL[max(RL)] if t>0 else None;uu=lambda T:float(np.interp(T,[c['few'],c['settle']+.10],[TU-.085,TU]))
        if t>=c['few']-.0:
            for i in range(5):
                u=uu(t)-i*.016-(i%2)*.006;x,y=at(A,u);cellp(im,x+(1 if i%2 else -1.5)+math.sin(t*5+i)*.8,y,3+(i%2),t*2+i)
        if t<c['few']:z=keys(t,[(c['up'],(172,770,1.35)),(c['open']+.2,(172,430,1.30)),(c['few'],(172,300,1.18))])
        else:x,y=at(A,uu(t)-.02);z=(x-10,y-6,lp(1.9,2.1,ss(t,c['few'],c['settle'])))
        v,q=viewL(im,*z);LBL(v,t,c['up'],c['open']-.04,'STRAIGHT UP','THE SPINE',None,BLU);LBL(v,t,c['open'],c['few']-.04,'AN OPEN ROAD','',None,BLU);LBL(v,t,c['few'],c['settle']-.04,'A FEW CELLS','TOOK IT',None,VIO)
    elif t<c['pain']:
        k=ss(t,c['bone']-.05,c['pain']-.10);s=pick(SC,k);im=section(t,s,sg=False);q0=(t-c['settle'])/.62
        for i in range(6):
            u=cl(q0*1.25-i*.10);
            if 0<u and k<.85:x=lp(SB[0]['tip'][0]+1,T8[0]+14-9*i+4*(i%2),u);y=lp(T8[1]-70+i*4,T8[1]+(-14 if i%2 else 10)*(i>1)*u,ss(u,0,.7));cellp(im,x,y,5,t+i)
        z=keys(t,[(c['settle'],(T8[0]+22,T8[1]-10,1.9)),(c['pain'],(T8[0]+6,T8[1],2.05))]);v,q=viewL(im,*z);LBL(v,t,c['settle'],c['pain']-.04,'AND SETTLED','IN THE BONE',q(T8[0]-10,T8[1]+12) if t>c['bone'] else None,VIO)
    elif t<c['but']:
        d=IDLE[IQ(t)];z=keys(t,[(c['pain'],(140,176,1.75)),(c['but'],(130,166,2.0))]);v,q=wide(t,d,z,1);LBL(v,t,c['pain'],c['but']-.04,'THAT WAS','THE PAIN',q(*bk(d)),RED)
    elif t<c['wire']:
        al=ss(t,c['tun'],c['tun']+.35);dm=CANAL if t<c['spi']-.1 else CORDM;im=section(t,SC[-1],1.,t>c['cord'],dm,al);z=keys(t,[(c['but'],(T8[0]+4,T8[1],1.9)),(c['tun']-.1,(T8[0]+16,T8[1],1.8)),(c['tun']+.5,(MX+6,MY,1.55)),(c['cord'],(MX+4,MY,1.5)),(c['spi']+.3,(MX,MY+10,1.24)),(c['wire'],(MX,MY+16,1.16))]);v,q=viewL(im,*z)
        LBL(v,t,c['but'],c['tun']-.04,'BUT BEHIND','THAT BONE',None,GOLD);LBL(v,t,c['tun'],c['cord']-.04,'RUNS A TUNNEL','',q(MX-14,MY+66) if t>c['tun']+.4 else None,BLU);LBL(v,t,c['cord'],c['wire']-.04,'INSIDE IT:','THE SPINAL CORD',q(MX+2,MY+60) if t>c['spi'] else None,GOLD)
    elif t<c['now']:
        i=IQ(t);im=ghost(i).copy();wires(im,IDLE[i]['pts'],t,1.,ss(t,c['wire']-.1,c['wire']+.75));dust(im,t,18,(140,200,250));z=keys(t,[(c['wire'],(140,190,1.7)),(c['wire']+.8,(136,290,1.26)),(c['now'],(136,300,1.22))]);v,_=viewL(im,*z);gauge(v,t,1.,c['wire']);LBL(v,t,c['wire'],c['now']-.04,'EVERY WIRE','TO HIS LEGS',None,GOLD)
    elif t<c['heavy']:
        if t<c['swell']:s=pick(SB,ss(t,c['now']+.15,c['swell']-.05))
        else:s=pick(SE,ss(t,c['swell']+.05,c['swell']+.75))
        im=section(t,s,sig(t));z=keys(t,[(c['now'],(MX-30,MY,1.45)),(c['push'],(MX-24,MY,1.6)),(c['swell'],(TX-6,TY,1.95)),(c['slow'],(TX,TY,1.75)),(c['slow']+.5,(MX,MY+20,1.2)),(c['heavy'],(MX,MY+26,1.16))]);v,q=viewL(im,*z);gauge(v,t,sig(t))
        LBL(v,t,c['now'],c['swell']-.04,'NOW THE CANCER','IS PUSHING IN',q(TX-14,TY+6) if t>c['push'] else None,VIO);LBL(v,t,c['swell'],c['slow']-.04,'THE CORD SWELLS','',q(*s['mid'][25]) if t>c['swell']+.3 else None,RED);LBL(v,t,c['slow'],c['heavy']-.04,'THE SIGNALS SLOW','',None,RED)
    elif t<c['blad']:
        if t<c['numb']:
            q=ss(t,c['heavy'],c['heavy']+.35)*(1-ss(t,c['heavy']+.55,c['heavy']+.70))*.45;im=foot(q)['im'].copy();dust(im,t);s=shake(t-c['heavy']-.70,5);v,_=viewL(im,110+s[0],220+s[1],1.18);LBL(v,t,c['heavy'],c['numb']-.04,'HEAVY LEGS','',None,RED)
        else:
            d=FOOT[0];im=d['im'].copy();a=im.astype(int);k=d['trou']&(a[...,0]>a[...,2]+2)&(Y_>322);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([.80,.92,1.25])+12;w=ss(t,c['numb'],c['numb']+.4);m=k&(RIM<w);im[m]=np.clip(g,0,255).astype(np.uint8)[m];m=k&(np.sin(X_*1.1+Y_*.7)*np.sin(Y_*1.2-t*2+N20)>.62)&(RIM<w);im[m]=(196,226,255);dust(im,t);v,_=viewL(im,80,380,lp(1.7,1.95,ss(t,c['numb'],c['blad'])));LBL(v,t,c['numb'],c['blad']-.04,'NUMB FEET','',None,BLU)
        gauge(v,t,sig(t))
    elif t<c['old']:
        im=pelvis(t,'blad');v,q=viewL(im,150,330,lp(1.5,1.75,ss(t,c['blad'],c['old'])));gauge(v,t,sig(t));LBL(v,t,c['blad'],c['old']-.04,'THEN','THE BLADDER',None,GOLD)
    elif t<c['book']:
        im=BUST[IQ(t)]['im'].copy();dust(im,t);v,_=viewL(im,164,lp(240,230,ss(t,c['old'],c['book'])),lp(1.12,1.30,ss(t,c['old'],c['book'])));LBL(v,t,c['old'],c['book']-.04,'JUST AN OLD MAN','WITH A BAD BACK?',None,GOLD)
    elif t<c['by']:
        im=calendar(t,'next');v,_=viewL(im,150,250,1.11);b=card(v,t-c['book'],'BOOK HIM','NEXT WEEK',344);k=t-c['book']-.60
        if k>0:cross(v,k,*b)
    elif t<c['today']:
        im=CHAIR[IQ(t)%4]['im'].copy();dust(im,t,16,(150,160,210));z=keys(t,[(c['by'],(118,250,1.14)),(c['today'],(110,236,1.24))]);v,_=viewL(im,*z);LBL(v,t,c['by'],c['may']-.04,'BY NEXT WEEK','',None,GOLD);LBL(v,t,c['may'],c['today']-.04,'HE MAY NOT','WALK AGAIN',None,RED)
    elif t<c['ster']:
        v,_=viewL(calendar(t,'today'),150,250,lp(1.12,1.3,ss(t,c['today'],c['ster'])));LBL(v,t,c['today'],c['ster']-.04,'SO TODAY','',None,AQU)
    elif t<c['bring']:
        im=tablet(t);s=shake(t-c['ster']-.30,3);v,_=viewL(im,150+s[0],280+s[1],lp(1.12,1.24,ss(t,c['ster'],c['bring'])));LBL(v,t,c['ster'],c['soon']-.04,'A STEROID','',None,AQU);LBL(v,t,c['soon'],c['bring']-.04,'AS SOON','AS YOU CAN',None,AQU)
    elif t<c['mri']:
        s=pick(SE,1-.62*ss(t,c['bring']+.1,c['down']+.45));im=section(t,s,sig(t));z=keys(t,[(c['bring'],(TX,TY,1.75)),(c['mri'],(TX,TY+6,1.45))]);v,q=viewL(im,*z);gauge(v,t,sig(t),c['bring']-.1);LBL(v,t,c['bring'],c['mri']-.04,'TO BRING THE','SWELLING DOWN',None,AQU)
    elif t<c['surg']:
        if t<c['spine']+.28:v,_=viewL(mriroom(t),lp(140,150,ss(t,c['mri'],c['spine']+.2)),250,lp(1.12,1.24,ss(t,c['mri'],c['spine']+.2)))
        else:
            im=scan(t);v,q=viewL(im,lp(160,FAR['t8'][0]-6,ss(t,c['within']+.35,c['surg'])),lp(262,FAR['t8'][1]+40,ss(t,c['within']+.35,c['surg'])),lp(1.12,1.9,ss(t,c['within']+.35,c['surg'])))
            if t>c['within']+.10:x,y=q(*FAR['t8']);ring(v,x,y,int(lp(60,30,ss(t,c['within']+.10,c['within']+.4))),t)
            if t>c['within']-.05:dial(v,218,int(lp(-50,62,ss(t,c['within']-.05,c['within']+.13))),34,ss(t,c['within']+.05,c['surg']-.15),t)
        LBL(v,t,c['mri'],c['within']-.04,'AND AN MRI','OF THE SPINE',None,AQU);LBL(v,t,c['within'],c['surg']-.04,'ALWAYS WITHIN','A DAY',None,RED)
    elif t<c['past']:
        if t<c['radi']+.36:
            s=pick(SU,ss(t,c['surg']+.02,c['radi']+.30));im=section(t,s,sig(t));v,q=viewL(im,TX+18,TY,lp(1.22,1.42,ss(t,c['surg'],c['radi']+.3)))
            LBL(v,t,c['surg'],c['radi']+.32,'THEN SURGERY','',None,AQU)
        else:
            s=pick(SR,ss(t,c['radi']+.62,c['free']+.40));im=section(t,s,sig(t));k=ss(t,c['radi']+.36,c['radi']+.58)*(1-ss(t,c['free']+.20,c['free']+.4))
            if k>.02:beams(im,t,k)
            z=keys(t,[(c['radi']+.36,(TX+2,TY,1.55)),(c['free'],(TX,TY,1.55)),(c['past'],(MX,MY+20,1.18))]);v,q=viewL(im,*z);LBL(v,t,c['radi']+.36,c['free']-.04,'OR RADIOTHERAPY','',None,AQU);LBL(v,t,c['free'],c['past']-.04,'TO FREE','THE CORD',None,GOLD)
        gauge(v,t,sig(t))
    elif t<c['emer']:
        a,_=viewL(pelvis(t,'pros'),PEL['pr'][0]+10,PEL['pr'][1]-24,1.9);q=ss(t,c['weak'],c['weak']+.35)*.5*(1-ss(t,c['weak']+.55,c['weak']+.7));im=foot(q)['im'].copy();dust(im,t);b,_=viewL(im,96,362,1.4);v=a.copy();v[:236]=a[120:356];k=ss(t,c['weak']-.12,c['weak']+.10);v[240:]=np.where((RV[240:]<k)[...,None],b[190:430],(b[190:430]*.22).astype(np.uint8));v[234:242]=(20,12,30);v[236:240]=(246,241,226)
        LBL(v,t,c['past'],c['weak']-.04,'CANCER','IN THE PAST',None,VIO,250);LBL(v,t,c['weak'],c['emer']-.04,'AND WEAK LEGS','NOW?',None,RED)
    elif t<c['still']:
        im=BUST[IQ(t)]['im'].copy();dust(im,t);v,_=viewL(im,164,236,lp(1.13,1.24,ss(t,c['emer'],c['still'])))
        if t<c['nota']:edge(v,(228,50,60));LBL(v,t,c['emer'],c['nota']-.04,"THAT'S AN",'EMERGENCY',None,RED)
        else:
            b=card(v,t-c['nota'],'BOOK AN','APPOINTMENT',338);k=t-c['nota']-.28
            if k>0:cross(v,k,*b)
    else:
        i=IQ(t) if t<DUR-.18 else 0;k=ss(t,c['keep']-.05,c['keep']+.2)*(1-ss(t,DUR-.30,DUR-.05));d=IDLE[i];im=d['im'].copy()
        if k>0:g=ghost(i).copy();wires(g,d['pts'],t,1.);m=RIM<k;im[m]=g[m]
        dust(im,t);z=keys(t,[(c['still'],(150,220,1.42)),(c['keep'],(146,250,1.24)),(DUR-.05,WIDE0)]);v,_=viewL(im,*z);LBL(v,t,c['still'],c['keep']-.04,"HE'S STILL",'STANDING',None,AQU);LBL(v,t,c['keep'],DUR-.12,'KEEP HIM','STANDING',None,GOLD)
    return cuts(v,t,CUTS_)
CK=['morn','what','he','ago','up','settle','pain','but','wire','now','heavy','numb','blad','old','book','by','today','ster','bring','mri','surg','past','emer','still'];cuts_=cuts
CUTS_=[c[k] for k in CK]+[c['spine']+.28,c['radi']+.36]
def cuts(v,t,ks):
    for k in ks:
        d=t-k
        if -.10<d<.13:                               # block means on a fixed grid: point sampling flickered over the bright spine
            q=1-abs(d)/(.10 if d<0 else .13);b=10 if q>.5 else 5
            if q>.1:v=cv2.resize(cv2.resize(v,(VW//b,VH//b),interpolation=cv2.INTER_AREA),(VW,VH),interpolation=0)
    return v
_A=RL[max(RL)];TU=float(np.linspace(0,1,800)[np.argmin([abs(at(_A,u)[1]-TALL['t8'][1]) for u in np.linspace(0,1,800)])])
if __name__=='__main__':main('squeezedcord',frame,DUR,sys.argv)
