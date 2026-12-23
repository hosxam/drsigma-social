"""all painted places of quietsmile"""
from kit import *
import cv2,pickle
HERE='/home/claude/px/vid/quietsmile/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
from kit import _b
BY=pk('baby');ROOM=pk('room');COT=pk('cot');PR=pk('props');ORG=pk('org');KIDS=pk('kid');KW=pk('kidw')
Y,X=Y_,X_;TILE=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];B2=TILE-.5
N0=noise(H,W,9,42);N1=noise(H,W,1.2,43);BY['PAL'][31]=hx('7a3028 a85444 cc7862 e2957c f2b69c fcdcc4');N3=noise(H,W,30,44)
OUTL=37
def col(d,PAL=BY['PAL']):
    pid,v=d['pid'],d['v']/255.;b=B2;im=np.zeros((H,W,3),np.uint8)
    for i,p in PAL.items():
        k=pid==i
        if k.any():im[k]=p[np.clip(np.floor(np.clip(v[k],0,.999)*len(p)+b[k]*.75),0,len(p)-1).astype(int)]
    return dict(im=im,m=pid!=255,ck=d['cheek']/255.)
BB={k:[col(d) for d in BY[k]] for k in('hm','hl','hb','hf','cm','cl','cb','fl','fb')}
# ------------------------------------------------ the raspberry play mat
def _mat():
    q=54.;u=(X+Y)/q;w=(X-Y)/q;a=np.abs((u%1)-.5)*2;b=np.abs((w%1)-.5)*2;puff=(1-a**5)*(1-b**5)
    gx,gy=np.gradient(puff)[1],np.gradient(puff)[0];v=.40+2.6*(gx*.6+gy*.75)+.10*puff+.035*N1+.05*N3+.05*N0-.0002*(X+Y)
    im=ramp(np.clip(v,0,.99),hx('2a0416 4c0a28 721440 962456 b43a6c cc5884 de7c9c eca2b6 f6c6d0'),.85)
    st=((a>.95)|(b>.95))&(((X-Y if False else X)%5)<3);im[st]=(250,214,200)
    # little cream moons and clouds in the middle of each pad
    iu,iw=np.floor(u),np.floor(w);cu,cw=(u%1)-.5,(w%1)-.5;dx=(cu+cw)*q/2;dy=(cu-cw)*q/2;kind=(iu+2*iw)%3
    m=(kind==0)&(np.hypot(dx,dy)<8)&(np.hypot(dx-4,dy+2)>7);im[m]=(252,232,176);c=(kind==1)&((np.hypot(dx+4,dy)<4.4)|(np.hypot(dx-4,dy)<4)|(np.hypot(dx,dy+3)<5));im[c]=(248,226,232)
    return im
MAT=_mat()
def shadow(im,m,dx=9,dy=11,k=.50):
    s=np.zeros_like(m);s[dy:,dx:]=m[:H-dy,:W-dx];s&=~m;s2=s&(TILE<.86);im[s2]=(im[s2]*k).astype(np.uint8)
def shift(a,dx,dy):
    M_=np.float32([[1,0,dx],[0,1,dy]]);return cv2.warpAffine(a,M_,(W,H),flags=0)
def paste(im,d,dx=0,dy=0,warm=0.,sh=True):
    a,m,ck=d['im'],d['m'],d['ck']
    if warm>0:
        a=a.astype(float);k=(ck>.10)&(TILE<ck*1.5*warm);a[k]=a[k]*.62+np.array([232,52,58])*.38;a=a.astype(np.uint8)
    if dx or dy:a=shift(a,dx,dy);m=shift(m.astype(np.uint8),dx,dy)>0
    if sh:shadow(im,m)
    im[m]=a[m];return m
def halo(im,x,y,r,c,k):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)+1),max(0,int(y-r)),min(im.shape[0],int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=(d<1)&((B8[yy%8,xx%8]+.5)<k*(1-d**1.4));s=im[y0:y1,x0:x1];s[q]=np.clip(s[q]*.45+np.array(c)*.62,0,255).astype(np.uint8)
# ------------------------------------------------ thermometer
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg','-':'g'}
def seg(im,x,y,w,h,ch,c,th):
    g=th//2+1;m=h//2;S=dict(a=(g,0,w-g,th),g=(g,m-th//2,w-g,m-th//2+th),d=(g,h-th,w-g,h),f=(0,g,th,m-1),e=(0,m+1,th,h-g),b=(w-th,g,w,m-1),c=(w-th,m+1,w,h-g))
    for k in SEG.get(ch,''):a,b,cc,d=S[k];im[y+b:y+d,x+a:x+cc]=c
def lcd(im,x,y,w,h,val,hot,dk=.20):
    """val like '38.0'"""
    yy,xx=np.mgrid[0:h,0:w];base=hx('6a1a20 a02c2c d04a3c ee7050') if hot else hx('5a7a5c 7a9c74 9cbc90 b8d4a6');s=im[y:y+h,x:x+w];s[:]=ramp2(np.clip(.72-.3*yy/h+.06*np.sin(xx*.7),0,.99),base)
    c=(28,6,12) if hot else (22,34,26);dw=int(w*dk);dh=int(h*.66);th=max(2,int(h*.10));X0=x+int(w*.07);yo=y+(h-dh)//2
    for i,ch in enumerate(val.replace('.','')):
        xx0=X0+i*int(dw*1.34)+(th+2 if i==2 else 0);seg(im,xx0,yo,dw,dh,ch,c,th)
    dx=X0+2*int(dw*1.34)-th//2-1;im[yo+dh-th:yo+dh,dx:dx+th]=c
    return X0+3*int(dw*1.34)+th+2,yo
def ramp2(v,p,d=.8):h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(v*len(p)+b*d),0,len(p)-1).astype(int)].astype(np.uint8)
def rr(im,x,y,w,h,r,c):
    I=Image.fromarray(im);ImageDraw.Draw(I).rounded_rectangle((x,y,x+w-1,y+h-1),r,fill=tuple(int(q) for q in c));im[:]=np.array(I)
CAS=hx('2e4a5a 4c6e7c 7a9aa4 a8c0c6 cedde0 e8f0f0 fbfdfc')
def unit(im,x,y,t,val,hot,cord=None,s=1.,press=0):
    """hospital thermometer: white case, probe on a coiled cord"""
    w,h=int(94*s),int(66*s)
    if cord is not None:
        cx,cy=cord;n=70;u=np.linspace(0,1,n);px=lp(x+8,cx,u)+np.sin(u*math.pi)*-10;py=lp(y+10,cy,u)+np.sin(u*math.pi)*14;tw=(u>.12)&(u<.72);px=px+np.where(tw,3.2*np.cos(u*150),0);py=py+np.where(tw,3.2*np.sin(u*150),0);p=[np.stack([px,py],1).round().astype(np.int32)]
        cv2.polylines(im,p,False,(16,22,34),5);cv2.polylines(im,p,False,(70,170,176),3);cv2.polylines(im,[p[0]-1],False,(176,236,230),1)
        a=p[0][-1];cv2.line(im,(int(a[0]),int(a[1])),(int(a[0])-12,int(a[1])-5),(18,24,36),9);cv2.line(im,(int(a[0]),int(a[1])),(int(a[0])-12,int(a[1])-5),(236,242,242),6)
    sh=im[y+5:y+h+7,x+6:x+w+7];sh[:]=(sh*.5).astype(np.uint8);rr(im,x-2,y-2,w+4,h+4,10,(18,22,34));rr(im,x,y,w,h,9,CAS[5]);im[y+4:y+7,x+9:x+w-9]=CAS[6]
    rr(im,x+1,y+h-9,w-2,8,4,CAS[3]);rr(im,x+6,y+8,w-12,int(38*s),4,(20,26,36));ex,ey=lcd(im,x+8,y+10,w-16,int(38*s)-4,val,hot);cv2.circle(im,(ex+3,ey+4),2,(28,6,12) if hot else (22,34,26),1)
    for i,c in enumerate(((52,160,160),(230,160,50))):cx=x+w//2-14+i*28;rr(im,cx-9,y+int(50*s),18,8,3,(24,40,52));rr(im,cx-8,y+int(50*s)+(1 if press and i==1 else 0),16,6,3,c)
    if hot:halo(im,x+w//2,y+26,60,(255,90,70),.25+.18*math.sin(t*12))
def bigread(t,q):
    """the number, full width"""
    im=ramp(np.clip(.36+.05*N0+.10*N3+.32*np.exp(-(((X-150)/130)**2+((Y-240)/110)**2)),0,.99),hx('12060e 24091a 3e0f28 5e1a36 822a44 a84454'),.9)
    for r in range(3):
        R=int((t*70+r*60)%180);cv2.circle(im,(150,232),110+R,(150,50,66),1)
    x,y,w,h=40,154,220,164;im[y+8:y+h+10,x+8:x+w+8]=(im[y+8:y+h+10,x+8:x+w+8]*.4).astype(np.uint8);rr(im,x-3,y-3,w+6,h+6,20,(14,14,24));rr(im,x,y,w,h,18,CAS[4]);rr(im,x+6,y+4,w-12,h-14,15,CAS[5]);im[y+7:y+10,x+20:x+w-20]=CAS[6];rr(im,x+14,y+16,w-28,104,7,(18,22,32))
    val='38.0' if q>.22 else '--.-';hot=q>.22;ex,ey=lcd(im,x+19,y+21,w-38,94,val,hot,.160);c=(28,6,12) if hot else (22,34,26);cv2.circle(im,(ex+7,ey+7),6,c,3);txt(im,(ex+16,ey-4),'C',VT(32),c)
    for i,cc in enumerate(((52,160,160),(230,160,50),(200,70,90))):cx=x+w//2-60+i*60;rr(im,cx-19,y+132,38,16,7,(24,40,52));rr(im,cx-17,y+133,34,12,6,cc)
    return im
# ------------------------------------------------ small drawing helpers
def germset():
    o=[];n=34;y,x=np.mgrid[0:n,0:n]-n/2+.5;pal=hx('0e2408 1e4a10 38781a 5caa28 8cd63e c2f46a f0ffc0')
    for i in range(24):
        a=2*math.pi*i/24;c,s=math.cos(a),math.sin(a);u=x*c+y*s;q=np.clip(u,-7,7);d=np.hypot(x-q*c,y-q*s);nx,ny=(x-q*c)/5.6,(y-q*s)/5.6;m=d<5.7;v=.48-.42*(nx*.6+ny*.75)+.06*np.sin(u*1.7);im=ramp2(np.clip(v,0,.99),pal);im[~m]=0;im[m&(d>4.6)]=(8,24,10);h=(np.hypot(x-(q*.75-1)*c+1.9,y-(q*.75-1)*s+2.2)<1.2)&m;im[h]=(255,255,236);o.append((im,m))
    return o
GER=germset()
bl_=lambda *a:_b(*a)
def _dots():
    o={}
    for r in(3,4,5):
        g=np.zeros((H,W,3),np.uint8);g[:]=(1,2,3);_b(g,20,20,r,hx('04505a 10a0a4 5ae6dc d8fffa'),(2,24,34));a=g[10:31,10:31].copy();o[r]=(a,(a!=np.uint8([1,2,3])).any(-1))
    return o
DOT=_dots()
def dot(im,x,y,r):
    x,y=int(x)-10,int(y)-10
    if x<0 or y<0 or x+21>W or y+21>H:return
    a,m=DOT[r];s=im[y:y+21,x:x+21];s[m]=a[m]
def germ(im,x,y,a,t,s=1.,tail=True):
    if not(-20<x<W+20 and -20<y<H+20):return
    ca,sa=math.cos(a),math.sin(a)
    if tail:
        for j in(-1,1):p=[np.array([(x-ca*(8+k*3)*s-sa*(2.6*math.sin(k*1.1-t*17+j*2)+j*2)*s,y-sa*(8+k*3)*s+ca*(2.6*math.sin(k*1.1-t*17+j*2)+j*2)*s) for k in range(7)]).round().astype(np.int32)];cv2.polylines(im,p,False,(10,28,10),2);cv2.polylines(im,p,False,(196,236,130),1)
    i=int(round(a/(2*math.pi)*24))%24;put(im,GER[i][0],GER[i][1],x,y,s)
def rbcset():
    o=[];n=44;y,x=np.mgrid[0:n,0:n]-n/2+.5
    for i in range(16):
        a=i*.7;sq=[1.,.86,.62,.42][i%4];c,s=math.cos(a),math.sin(a);u=(x*c+y*s)/17;w=(-x*s+y*c)/(17*sq);r=np.hypot(u,w);m=r<1;v=.46-.30*(x*.5+y*.7)/17*(1-2.*(r<.5))+.16*np.cos((r-.72)*5)-.16*(r<.45);im=ramp2(np.clip(v,0,.99),hx('3a0412 64081c 941426 c42a36 e65248 f88a6e ffc4a4'));im[~m]=0;im[m&(r>.90)]=(36,2,14);o.append((im,m))
    return o
RBC=rbcset()
def rb_(im,i,x,y,s=1.):a,m=RBC[int(i)%16];put(im,a,m,x,y,s)
def along(P,u):u=cl(u)*(len(P)-1);i=int(u);j=min(len(P)-1,i+1);return P[i]*(1-u+i)+P[j]*(u-i)
AMB=hx('5a2c06 8c5208 bc7c10 e0a424 f4c848 fee486 fffad4')
# ------------------------------------------------ the gate of the blood, with a very young guard
GX=112
def _gate():
    im=cells(H,W,30,28,hx('140a22 22123a 341e52 4a2c6c 644088 8460a6'),(8,4,18),21,jit=.42,lw=1.5)[0]           # tissue on the left
    bl=ramp(np.clip(.30+.10*N0+.12*np.sin(Y/13+2*np.sin(X/40))+.05*N1-.0004*(X-150),0,.99),hx('1e030c 38060f 560c18 761624 942432 b03a40'),.85)
    e=X-(GX+5*np.sin(Y/34)+2*np.sin(Y/11));k=e>0;im[k]=bl[k]
    # wall: plump lining cells stacked top to bottom, a gap in the middle
    w=(e>-26)&(e<=0);c=(Y/58.+.1);i=np.floor(c);u=(c-i-.5)*58;r=(np.abs(u)/29)**4+(np.abs(e+13)/13)**4;v=.62-.012*(u*.6+(e+13)*1.5)-.22*r+.06*N1+.04*np.sin(e*1.2);cel=ramp(np.clip(v,0,.99),hx('5a1030 842040 b04256 d2706e eca08c fcd0b4'),.85);im[w]=cel[w];im[w&(r>.86)]=(40,6,24);q=w&(((u+1)/9)**2+((e+13)/5.5)**2<1);im[q]=(104,24,92);q=w&(((u+3)/4)**2+((e+15)/2.4)**2<1);im[q]=(176,96,166)
    g=(np.abs(Y-262)<44)&(e>-30)&(e<=1);t_=bl if False else cells(H,W,30,28,hx('2a0a22 40122e 5a1c3a 742a46'),(20,4,16),22,jit=.42,lw=1.3)[0];im[g]=t_[g]
    for s in(-1,1):
        q=(np.abs(Y-(262+s*46))<4)&(e>-28)&(e<3);im[q]=(255,214,190)
    return im
GATE=_gate()
def book(im,x,y,t):
    """open manual, one page turning"""
    pg=hx('b8a88a dccfae f6ecd0 fffbe8');P=lambda pts,c:(cv2.fillPoly(im,[np.array(pts,np.int32)],c),cv2.polylines(im,[np.array(pts,np.int32)],True,(30,18,30),1))
    P([(x-37,y-20),(x,y-13),(x,y+25),(x-37,y+18)],(140,30,60));P([(x+37,y-20),(x,y-13),(x,y+25),(x+37,y+18)],(140,30,60));P([(x-34,y-22),(x,y-15),(x,y+21),(x-34,y+14)],(250,242,216));P([(x+34,y-22),(x,y-15),(x,y+21),(x+34,y+14)],(232,220,190))
    for i in range(5):
        a=y-14+i*6;cv2.line(im,(x-29,a),(x-6,a+4),(96,84,110),1)
        if i not in(1,2,3):cv2.line(im,(x+6,a+4),(x+29,a),(96,84,110),1)
    germ(im,x+18,y-2,.3,0,.62,False)                     # a picture of the enemy
    q=(t*.55)%1
    if q<.45:a=math.pi*q/.45;w=34*math.cos(a);h=10*math.sin(a);P([(x,y-15),(x+int(w),y-22-int(h)),(x+int(w),y+14-int(h)),(x,y+21)],(255,250,232))
def guard(t,g0,read=1.):
    """g0: time the germ starts to slip through"""
    im=GATE.copy()
    for i in range(15):
        r=np.random.default_rng(i);sp=r.uniform(46,80);y=(r.uniform(0,600)+t*sp)%600-40;x=r.uniform(GX+26,300);
        if i%5<2:x=r.uniform(250,300)
        rb_(im,i+int(t*3+i),x+4*math.sin(t*2+i),y,r.uniform(.85,1.1))
    # sentry box
    bx,by=206,196;im[by-86:by+110,bx-54:bx+58]=(im[by-86:by+110,bx-54:bx+58]*.75).astype(np.uint8);v=.40+.12*np.sin(X*.8)+.05*N1-.002*(X-bx);w=ramp(np.clip(v,0,.99),hx('0a1c34 143456 20507c 3470a0 5492be 84b8d8'),.8);k=(np.abs(X-bx)<52)&(Y>by-62)&(Y<by+106);im[k]=w[k];k2=(np.abs(X-bx)<42)&(Y>by-48)&(Y<by+106);im[k2]=ramp(np.clip(.25+.05*N0+.10*(Y-by)/100,0,.99),hx('070b1c 0e1830 182846 263c5e'),.8)[k2];e=(np.abs(np.abs(X-bx)-52)<1.5)&(Y>by-62)&(Y<by+106)|((np.abs(np.abs(X-bx)-42)<1)&(Y>by-48)&(Y<by+106))|((np.abs(Y-by-106)<1.5)&(np.abs(X-bx)<53));im[e]=(6,8,20)
    rf=(Y>by-88)&(Y<by-60)&(np.abs(X-bx)<64-(by-60-Y)*.9);im[rf]=np.where((((X+Y*.5)//10)%2==0)[...,None],np.uint8([226,70,80]),np.uint8([250,238,226]))[rf];im[(np.abs(Y-by+60)<1.6)&(np.abs(X-bx)<65)]=(40,8,20)
    # the guard: a white cell, cap far too big
    bob=1.5*math.sin(t*3.1);a,m=ORG['wbc'][int(t*3)%4];gy=by+30+bob;put(im,a,m,bx,gy+4,.70,3*math.sin(t*2.2))
    cy=int(gy-42);k=((X-bx)/39.)**2+((Y-cy)/21.)**2<1;k&=Y<cy+7;im[cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0]=(8,10,26);im[k]=ramp(np.clip(.62-.012*(X-bx)-.018*(Y-cy)+.05*N1,0,.99),hx('0c1a4a 183078 2a4ca8 4a74cc 7ea4e6'),.8)[k];k=(np.abs(Y-cy-4)<3.2)&(np.abs(X-bx)<37);im[k]=(248,206,84);k=((X-bx+4)/33.)**2+((Y-cy-10)/6.)**2<1;im[k]=(12,14,34);cv2.circle(im,(bx-1,cy-6),6,(120,70,10),-1);cv2.circle(im,(bx-1,cy-6),5,(255,214,96),-1);cv2.circle(im,(bx-2,cy-7),2,(255,250,210),-1)
    book(im,bx,int(gy+42),t)
    # striped barrier across the gap, left up
    up=.34+.03*math.sin(t*2);x0,y0=136,300;L=104
    ex,ey=x0-L*math.cos(up),y0-L*math.sin(up);cv2.line(im,(x0,y0),(int(ex),int(ey)),(20,8,20),11)
    for i in range(8):
        a_,b_=i/8,(i+1)/8;cv2.line(im,(int(lp(x0,ex,a_)),int(lp(y0,ey,a_))),(int(lp(x0,ex,b_)),int(lp(y0,ey,b_))),(236,60,72) if i%2 else (252,244,236),7)
    rr(im,x0-7,y0-8,16,46,3,(20,8,20));rr(im,x0-5,y0-6,12,42,3,(120,130,150))
    q=t-g0
    P=np.array([(-20,340),(30,330),(74,316),(112,318),(150,352),(196,392),(240,430),(300,500)],float);P=np.r_[bez([tuple(p) for p in P[:4]],24),bez([tuple(p) for p in P[3:]],24)[1:]]
    for j,(d,s) in enumerate(((0,1.),(.55,.9),(1.0,.95))):
        u=(q-d)/2.1
        if q<0:u=.12+.03*j+.01*math.sin(t*3+j) if j<1 else -1
        if 0<=u<1:p=along(P,u);p2=along(P,min(1,u+.03));germ(im,p[0],p[1]+2*math.sin(t*8+j),math.atan2(p2[1]-p[1],p2[0]-p[0]+1e-6)+.25*math.sin(t*6+j),t+j,s*1.05)
    return im
# ------------------------------------------------ body scan on the mat
def ghost(d):
    g=(d['im']@np.array([.3,.59,.11]))/255.;m=d['m'];er=cv2.erode(m.astype(np.uint8),np.ones((5,5)))>0;rim=m&~er;a=ramp(np.clip(.10+.62*g,0,.99),hx('0a1448 14246e 203c98 345cc0 5486de 86b4f4 c2e2ff'),.85);a[rim]=(150,214,255);return dict(im=a,m=m,ck=d['ck']*0)
GH=[ghost(d) for d in BB['fl']];GHB=ghost(BB['fb'][0])
SM=ORG['small'];TX,TY=150,297
def ring(im,x,y,r,c,t,x_=0.):
    cv2.circle(im,(x,y),r+int(1.5*math.sin(t*9)),(14,10,30),5);cv2.circle(im,(x,y),r+int(1.5*math.sin(t*9)),c,3)
    if x_>0:
        for a,b in(((-1,-1),(1,1)),((1,-1),(-1,1))):e=(int(x+r*.8*lp(a[0],b[0],x_)),int(y+r*.8*lp(a[1],b[1],x_)));s=(int(x+r*.8*a[0]),int(y+r*.8*a[1]));cv2.line(im,s,e,(60,6,16),8);cv2.line(im,s,e,(236,44,58),5)
def scan(t,k,organs=0.,hot=0.):
    """k: scan line position 0..1, organs fade in"""
    i=int(t*7)%6;im=MAT.copy();a=BB['fl'][i];g=GH[i];m=paste(im,a);yl=lp(20,520,k);q=m&(Y<yl);im[q]=g['im'][q]
    if k<1:
        l=np.abs(Y-yl)<2;im[l]=(160,240,255);l=(np.abs(Y-yl)<9)&(TILE<.35);im[l]=np.clip(im[l]*.6+np.array([60,130,150]),0,255).astype(np.uint8)
    if organs>0:
        for n in('org','bl'):put(im,SM[n]['im'],SM[n]['m'],TX,TY,1.,0,organs)
        if hot>0:
            bx,by=TX-55+SM['bc'][0],TY-62+SM['bc'][1];halo(im,bx,by,30+3*math.sin(t*8),(255,226,90),hot);R=int(16+(t*26)%18);cv2.circle(im,(int(bx),int(by)),R,(255,236,140),2)
    return im
BLXY=(TX-55+SM['bc'][0],TY-62+SM['bc'][1])
# ------------------------------------------------ the drains: real kidneys, pipes and bladder
BG_=ORG['big'];UR=BG_['UR'];UL=BG_['UL'];BC=BG_['bc']
def _tract():
    c=cells(H,W,26,24,hx('031214 06201f 0b302c 12443b 1c5a4b 2c745e'),(2,10,12),31,jit=.45,lw=1.4)[0];im=np.clip(c*(.62+.22*N3+.35*np.exp(-(((X-150)/120)**2+((Y-240)/190)**2)))[...,None],0,255).astype(np.uint8)
    # urethra, cut open, below the bladder
    ux=BC[0]+1+2*np.sin(Y/30);d=np.abs(X-ux);k=(Y>BC[1]+8)&(d<11);im[k&(d>=9.5)]=(24,6,18);k2=k&(d<9.5);im[k2]=ramp(np.clip(.66-.05*(X-ux)-.04*d+.05*N1,0,.99),hx('501638 7e284e a83e60 c85c72 e08088 f4b0a8'),.8)[k2];k3=k&(d<5);im[k3]=(52,14,34)
    for n in('org','bl'):
        m=BG_[n]['m'];s=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[s&~m]=(4,8,12);im[m]=BG_[n]['im'][m]
    m=BG_['bl']['m'];inn=cv2.erode(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))>0;rim=(cv2.dilate(inn.astype(np.uint8),np.ones((3,3)))>0)&~inn;im[rim]=(255,220,206);k=(np.abs(X-ux)<5)&(Y>BC[1])&m&~inn;inn2=inn|k;return im,inn,k3|k,m
TR,TIN,TUR,TBM=_tract();_yy,_xx=np.nonzero(TIN&(Y<BC[1]+8));TC=(_xx.mean(),_yy.mean());TS=(np.ptp(_xx)/2-9,np.ptp(_yy)/2-8);print(TC,TS,BC)
def tract(t,ng=0,up=0.,hotk=0.,lead=0.):
    """ng germs in the bladder, up 0..1 head of the column in the pipe"""
    im=TR.copy();v=.44+.10*np.sin(X/8+t*2+N0)+.09*np.sin(Y/5-t*1.6+X/15)+.05*N0-.004*(Y-BC[1]);a=AMB[np.clip(np.floor(np.clip(v,0,.99)*7+B2*.8),0,6).astype(int)].astype(np.uint8);k=TIN|TUR;im[k]=a[k]
    if hotk>0:halo(im,BG_['kR'][0],BG_['kR'][1],66+4*math.sin(t*7),(255,120,60),hotk)
    for j in range(7):                                     # coming up from below
        u=(t*.55+j/7)%1;y=lp(520,BC[1]+4,u)
        if lead>j/7:germ(im,BC[0]+1+2*math.sin(t*5+j),y,-1.57+.2*math.sin(t*7+j),t+j,.50)
    r=np.random.default_rng(5)
    for j in range(ng):x0,y0=r.uniform(-.75,.75),r.uniform(-.7,.7);ph=r.uniform(0,6.28);germ(im,TC[0]+x0*TS[0]*(1-.45*max(0,y0))+3*math.sin(t*1.7+ph),TC[1]+y0*TS[1]+2*math.cos(t*2+ph),ph+.6*math.sin(t*1.8+ph),t+j,.48,False)
    if up>0:
        P=UR[::-1]
        for j in range(9):
            u=up-j*.085-.01*math.sin(t*5+j)
            if 0<u<1:p=along(P,u);p2=along(P,min(1,u+.02));germ(im,p[0],p[1],math.atan2(p2[1]-p[1],p2[0]-p[0]+1e-6)+.3*math.sin(t*9+j),t+j,.50)
    return im
# ------------------------------------------------ the cut kidney
KO=(118,78);WW=460
KIM=KW['im'][KO[1]:KO[1]+H,KO[0]:KO[0]+W].copy();_jy,_jx=KW['j']//WW-KO[1],KW['j']%WW-KO[0];_q=(_jy>=0)&(_jy<H)&(_jx>=0)&(_jx<W);JY,JX,JV,JS,JD=_jy[_q],_jx[_q],KW['v'][_q],KW['S'][_q],KW['dp'][_q]
_g=KIM.astype(float);_n=(_g[...,2]>_g[...,0]*1.15);_l=_g.mean(-1);KIM[_n]=np.clip(np.stack([_l*.22,_l*1.05+6,_l*.92+8],-1),0,255).astype(np.uint8)[_n]
URE=np.array([(314,264),(334,292),(345,332),(351,390),(345,440),(349,470),(357,520),(356,580)],float)-np.array(KO)
TIPS=np.array([(286+66*math.cos(a),255-96*math.sin(a)) for a in np.radians([98,130,158,184,210,236,264])])-np.array(KO);PV_=np.array([314.,264.])-np.array(KO)
def kidney(t,n):
    im=KIM.copy();vv=np.clip(JV+.10*np.sin(JS*.21-t*9)+.05*np.sin(JX/9+t*2),0,.99);im[JY,JX]=AMB[np.clip(np.floor(vv*7+B2[JY,JX]*.8),0,6).astype(int)]
    P=URE[::-1]
    for j in range(8):
        u=(t*.75+j/8)%1;p=along(P,u);p2=along(P,min(1,u+.03));germ(im,p[0]+1.5*math.sin(t*7+j),p[1],math.atan2(p2[1]-p[1],p2[0]-p[0]+1e-6)+.3*math.sin(t*8+j),t+j,.60)
    for j in range(int(n)):
        tp=TIPS[(j*3)%7];u=.35+.62*((j*.37)%1);p=PV_*(1-u)+tp*u;germ(im,p[0]+3*math.sin(t*2+j),p[1]+3*math.cos(t*1.7+j*2),j*1.3+.5*math.sin(t*2+j),t+j,.55,False)
    return im
# ------------------------------------------------ one thin wall: urine | one layer of cells | blood
def _wall():
    im=np.zeros((H,W,3),np.uint8);e=X+5*np.sin(Y/36)+2*np.sin(Y/12);bl=ramp(np.clip(.30+.11*N0+.10*np.sin(Y/10+2*np.sin(X/30))+.05*N1,0,.99),hx('20030c 3a0612 5a0d1c 7c1828 9e2a36'),.85);k=e>186;im[k]=bl[k]
    k=(e>118)&(e<=170);c=Y/50+.2;i=np.floor(c);u=(c-i-.5)*50;r=(np.abs(u)/25)**5+(np.abs(e-144)/26)**6;v=.66-.010*(u*.8+(e-144))-.2*r+.06*N1;im[k]=ramp(np.clip(v,0,.99),hx('5a2a14 8a4820 b86c34 dc9850 f4c480 fee6b4'),.85)[k];im[k&(r>.86)]=(50,18,14);q=k&(((u+1)/9)**2+((e-146)/9)**2<1.2);im[q]=(60,14,40);q=k&(((u+1)/9)**2+((e-146)/9)**2<1);im[q]=(150,60,110);q=k&(np.hypot(u+4,e-149+6)<3);im[q]=(220,140,170)
    k=(e>106)&(e<=119)&(np.sin(Y*1.5)>-.2);im[k]=ramp(np.clip(.7+.03*(e-112)+.1*N1,0,.99),hx('8a5a30 c08c50 ecc488 fff0cc'),.8)[k]
    k=(e>170)&(e<=175);im[k]=(120,50,84);k=(e>175)&(e<=188);c=(Y/72+.4)%1;im[k]=ramp(np.clip(.66-.5*np.abs(c-.5)+.06*N1,0,.99),hx('6a1030 942040 c04256 e2766e f8b0a0'),.8)[k];im[k&((c<.03)|(c>.97))]=(50,6,24);im[(np.abs(e-187.5)<1)]=(40,4,20)
    return im,e
WL,WE=_wall();GY=[240,340]
def wallv(t,a,b):
    """a: seam opens 0..1 ; b: time since the first germ goes"""
    im=WL.copy();k=(WE<=106)|((WE<119)&(im.max(-1)<4));v=.50+.10*N0+.08*np.sin(Y/17-t*1.8+N0)+.07*np.sin(X/9+t*1.2+Y/21);A=AMB[np.clip(np.floor(np.clip(v,0,.99)*7+B2*.8),0,6).astype(int)].astype(np.uint8);im[k]=A[k]
    for i in range(20):
        r=np.random.default_rng(i+3);y=(r.uniform(0,600)-t*r.uniform(90,130))%600-40;rb_(im,i+int(t*3+i*.7),r.uniform(212,306)+3*math.sin(t*2+i),y,r.uniform(.85,1.08))
    if a>0:
        for gy in GY[:1]:
            w=1+6*a;q=(np.abs(Y-gy+1.5*np.sin(X/6))<w)&(WE>104)&(WE<189);im[q]=(30,8,20);q=(np.abs(Y-gy+1.5*np.sin(X/6))<w-1.6)&(WE>104)&(WE<189);im[q]=A[q]
    r=np.random.default_rng(9)
    for i in range(13):
        ph=r.uniform(0,6.28);x0=96-r.uniform(0,1)**1.4*86;y0=r.uniform(10,500);germ(im,x0-4*abs(math.sin(t*5+ph)),y0+5*math.sin(t*1.5+ph),.5*math.sin(t*2+ph),t+i,.95)
    if b>0:
        for i in range(5):
            q=b*1.05-i*.42
            if not 0<q<2.2:continue
            if q<.8:x=lp(84,196,ss(q,0,.8));y=GY[0];an=.12*math.sin(t*12)
            else:u=q-.8;x=196+34*min(1,u*2);y=GY[0]-190*u**1.4;an=-1.57*min(1,u*3)
            germ(im,x-5*math.sin(y/36),y,an,t+i,1.05)
    return im
# ------------------------------------------------ inside the vein, medicine arrives
def _vein():
    im=np.zeros((H,W,3),np.uint8);e=np.abs(Y-250)+4*np.sin(X/40);im[:]=cells(H,W,28,26,hx('0a1230 121e48 1c2e64 2a4482 4060a0 6484be'),(4,8,24),51,jit=.42,lw=1.4)[0]
    k=e<150;im[k]=ramp(np.clip(.34+.10*N0+.10*np.sin(X/12+2*np.sin(Y/30))+.05*N1+.12*(1-e/150),0,.99),hx('1c0514 340a22 541430 762242 983a56 b85a6c'),.85)[k];k=(e>=150)&(e<168);c=(X/62+.2)%1;im[k]=ramp(np.clip(.68-.5*np.abs(c-.5)-.01*(e-150)+.06*N1,0,.99),hx('3a1450 5c2474 864098 b068b8 d89cd4 f4d2ec'),.8)[k];im[k&((c<.03)|(c>.97))]=(30,6,40);im[(np.abs(e-150)<1.2)|(np.abs(e-168)<1.2)]=(20,4,30);return im
VEIN=_vein()
def vein(t,q):
    im=VEIN.copy()
    for i in range(14):
        r=np.random.default_rng(i+30);x=(r.uniform(0,380)+t*r.uniform(60,90))%380-40;rb_(im,i+int(t*3+i),x,r.uniform(118,382)+4*math.sin(t*2+i),r.uniform(.8,1.))
    r=np.random.default_rng(12)
    for i in range(12):
        x0,y0,ph=r.uniform(60,280),r.uniform(124,372),r.uniform(0,6.28);td=.25+(x0-40)/240*.95+r.uniform(0,.12);x,y=x0+4*math.sin(t*2+ph),y0+4*math.cos(t*1.6+ph);s=q-td
        if s<0:germ(im,x,y,ph+.5*math.sin(t*2+ph),t+i,1.05)
        elif s<.45:
            R=int(6+36*s);cv2.circle(im,(int(x),int(y)),R,(200,255,240),2)
            for j in range(8):a=j*.785+ph;cv2.circle(im,(int(x+R*1.1*math.cos(a)),int(y+R*1.1*math.sin(a))),2 if s<.25 else 1,(170,230,90),-1)
    for i in range(56):
        r=np.random.default_rng(i+200);x=-20+(q*250+20-r.uniform(0,300));y=250+(r.uniform(-1,1))*lp(20,118,cl((x+20)/160))
        if x>0:dot(im,x,y+3*math.sin(t*5+i),3+i%3)
    return im
# ------------------------------------------------ test bench
def _bench():
    im=ramp(np.clip(.30+.05*N0+.10*N3+.38*np.exp(-(((X-110)/120)**2+((Y-170)/130)**2)),0,.99),hx('100a2c 1c1444 2c2262 423684 5e52a4 8076c2'),.9)
    k=Y>330;v=.52-.10*(Y-330)/190+.06*np.sin(X/21+Y/3+N0)+.05*N1;im[k]=ramp(np.clip(v,0,.99),hx('0a2c30 12464a 1e6466 328682 56a89e 8accbc'),.85)[k];im[(Y>=328)&(Y<332)]=(196,240,226);im[(Y>=332)&(Y<334)]=(6,24,30);return im
BENCH=_bench()
def prop(im,d,x,y,s=1.,sh=True,rot=0):
    if sh:
        h,w=d['m'].shape;yb=int(y+h*s/2-6*s);q=((X-x-10*s)/(w*s*.42))**2+((Y-yb)/(9*s))**2<1;im[q]=(im[q]*.5).astype(np.uint8)
    put(im,d['im'],d['m'],x,y,s,rot)
# ------------------------------------------------ HUD
def bars(v,t,g,t0,looks=1.,y=26):
    """HE LOOKS stays green, GERMS moves"""
    k=ss(t,t0,t0+.25)
    if k<=0:return
    y=int(lp(-62,y,k));x,w,h=12,246,56;a,b=max(0,y),max(0,y+h)
    if b<=a:return
    v[a+3:b+4,x+3:x+w+3]=(8,6,16);v[max(0,y-2):b+2,x-2:x+w+2]=(14,12,26);v[a:b,x:x+w]=(28,26,52)
    if y<0:return
    for j,(n,q) in enumerate((('HE LOOKS',looks),('GERMS',g))):
        yy=y+4+j*25;txt(v,(x+7,yy-5),n,VT(32),(236,232,220));bx=x+118;n_=12
        for i in range(n_):
            xx=bx+i*10;on=i<q*n_-.01;c=((60,214,130),(150,250,190)) if j==0 else (((250,190,60),(255,236,150)) if q<.45 else ((240,64,64),(255,160,140)))
            v[yy+3:yy+19,xx:xx+8]=c[0] if on else (48,46,76)
            if on:v[yy+4:yy+6,xx+1:xx+7]=c[1]
        if j==1 and q>.6 and int(t*7)%2:cv2.rectangle(v,(bx-3,yy),(bx+120,yy+21),(255,120,110),1)
def ruler(v,t,t0,pos,y=26,zone=None,flag='7 WEEKS'):
    """age ruler; pos 0..1 marker"""
    k=ss(t,t0,t0+.25)
    if k<=0:return
    y=int(lp(-90,y,k))
    if y<0:return
    x,w,h=12,246,74;v[y+4:y+h+4,x+4:x+w+4]=(8,6,16);v[y-2:y+h+2,x-2:x+w+2]=(16,14,26);yy,xx=np.mgrid[0:h,0:w];v[y:y+h,x:x+w]=ramp2(np.clip(.72-.002*yy+.05*np.sin(yy*.9+np.sin(xx/30)*2),0,.99),hx('c8a870 dcc08a ecd6a6 f6e6c2 fdf4dc'))
    Z=((0,64,(206,54,66)),(64,176,(238,150,50)),(176,246,(70,176,120)))
    for i,(a,b,c) in enumerate(Z):
        on=zone is None or i in zone;cc=np.array(c)*(1 if on else .45)+(0 if on else 70);v[y+30:y+44,x+a:x+b]=cc.astype(np.uint8);v[y+31:y+33,x+a:x+b]=np.clip(cc+50,0,255).astype(np.uint8)
        if zone is not None and on and int(t*6)%2:cv2.rectangle(v,(x+a,y+29),(x+b-1,y+45),(255,255,255),2)
    for i in range(0,247,8):v[y+24:y+30,min(x+w-2,x+i):min(x+w-1,x+i+1)]=(60,40,40)
    for a,s,an in((64,'3 WEEKS','mm'),(176,'3 MONTHS','mm')):v[y+22:y+48,x+a-1:x+a+1]=(40,20,30);txt(v,(x+a+(0 if a>70 else 4),y+58),s,VT(32),(44,26,36),an)
    mx=int(x+pos*w);cv2.fillPoly(v,[np.array([(mx-9,y+4),(mx+9,y+4),(mx,y+29)],np.int32)],(20,16,40));cv2.fillPoly(v,[np.array([(mx-6,y+6),(mx+6,y+6),(mx,y+24)],np.int32)],(80,130,240))
    if flag:
        w_=len(flag)*13+8;lx=int(cl(mx+(12 if pos<.6 else -w_-12),x+2,x+w-w_-2));txt(v,(lx,y-3),flag,VT(32),(30,50,130))
