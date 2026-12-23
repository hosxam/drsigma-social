"""Retinal detachment as wet wallpaper: the inside of his eye is the room."""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/wetwallpaper')
from kit import *
import kit
import room as RO,inside as IN,eyem
from inside import F0,FR
from mface import Man
from wface import paint
A=IN.HERE+'a/';_l=lambda n:pickle.load(open(A+n+'.pkl','rb'))
BK=_l('bk');SKE,SC0,SC1=_l('eye');WI=_l('wife');MA=Man('man');EF=eyem.EF
C,DUR=cues('wetwallpaper',dict(hurt=('it doesnt',0,-.08),wait=('waiting',0,-.06),why=('why is',0,-.08),began=('it began',0,-.08),spark=('sparks',0,-.10),then=('then a',0,-.05),shower=('shower',0,-.10),eye=('the eye',0,-.08),jelly=('clear jelly',0,-.05),age=('with age',0,-.05),shr=('it shrinks',0,-.04),pulled=('and as',0,-.08),rip=('ripped',0,-.02),film=('the thin',0,-.08),see=('seeing',0,-.45),fluid=('fluid slips',0,-.08),behind=('and gets',0,-.05),peel=('and the',0,-.08),like=('like wet',0,-.10),where=('wherever',0,-.08),stops=('it stops',0,-.05),his=('thats his',0,-.06),glas=('new glasses',0,-.08),still=('and its',0,-.08),now=('for now',0,.18),read=('thats the',0,-.08),face=('the part',1,-.08),iff=('if the',0,-.08),clear=('clear sight',0,-.10),so=('so new',0,-.08),fl2=('new floaters',0,-.05),cur=('or a',0,-.03),spec=('eye specialist',0,-.06),today=('today',0,-.10),seal=('they seal',0,-.08),settle=('and the film',1,-.08),pain=('painless',0,-.08),mon=('monday is',0,-.08)),tail=1.0)
c=C;TB=np.tile(B8+.5,(66,38))[:H,:W];RN=np.random.default_rng(11).random((140,5));AMB=(230,160,30);TL=(20,150,138);OL=(20,3,10)
# ---------------------------------------------------------------- the room as he sees it
PAPER=RO.paper();PLAS=RO.plaster()
def wface(gaze=(0,0),smile=.15,worry=0.,o=1.):return paint(WI['im'],WI['P'],WI['face'],o,worry,gaze,1.,smile=smile)
_p=np.zeros((H,W,3),np.uint8);_p[:]=(70,120,140);_w=wface();_p[WI['m']]=_w[WI['m']];PHOTO=RO.frame_img(_p[20:390,18:290])
def wallcal(im,x,y):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.rectangle((x-23,y-22,x+27,y+34),fill=(80,24,22));d.rectangle((x-25,y-26,x+25,y+30),fill=(246,240,224),outline=OL);d.rectangle((x-25,y-26,x+25,y-13),fill=(206,44,52),outline=OL);d.line((x-14,y-30,x-14,y-22),fill=(40,30,40),width=2);d.line((x+14,y-30,x+14,y-22),fill=(40,30,40),width=2);d.fontmode='1';d.text((x+1,y+8),'MON',font=VT(32),fill=(34,24,34),anchor='mm');im[:]=np.array(I);cv2.ellipse(im,(x,y+9),(23,13),-6,20,372,(226,34,52),2)
CAL=(236,158)
_ro=PAPER.copy();RO.furniture(_ro);wallcal(_ro,*CAL)
def photo(im,x,y,rot=0.):
    s=np.ones(PHOTO.shape[:2],bool);k=put(np.zeros_like(im),PHOTO,s,x+3,y+4,1,rot);im[k]=(im[k]*.5).astype(np.uint8);put(im,PHOTO,s,x,y,1.,rot)
ROOM=_ro.copy();photo(ROOM,*RO.PHO)
DUSK=np.clip(ROOM*np.array([.34,.36,.56])+np.array([2,3,12]),0,255).astype(np.uint8);_g=np.clip(1.-np.hypot(X_-258,(Y_-336)*.9)/150,0,1)[...,None];DUSK=np.clip(DUSK*(1-_g*.6)+ROOM*_g*.62,0,255).astype(np.uint8)
def lamp(im,t):
    r=88+3*math.sin(t*7);d=np.hypot(X_-258,Y_-332);k=(d<r)&(TB<.30*(1-d/r));im[k]=np.clip(im[k].astype(int)+np.array([60,44,18]),0,255)
def rooms(t):im=ROOM.copy();RO.deco(im,t);lamp(im,t);return im
FLIP=np.clip(504-np.arange(H),0,H-1)
_cn=noise(H,W,3,77);_ct=IN.height(1.,.6)[0];_gy,_gx=np.gradient(gaussian_filter(_ct,1.5));CUR=ramp(np.clip(.36+.16*(_gx*.6+_gy*.7)+.03*_cn,0,.99),hx('060509 0e0b14 181420 24202e 322d3e 443e52'),.9)[FLIP]
_v2=X_*.91-(504-Y_)*.42;_u2=((X_+30)*.42+((504-Y_)-20)*.91);FC=(_u2-10)/(((IN.MX+30)*.42+(IN.MY-20)*.91)-10)+.030*np.sin(_v2/30+.9)-.05*np.exp(-((_v2-10)/70)**2)
_fo=1-2*np.abs(np.sin(_v2/19+.55*np.sin(_u2/60)))**.8;_gx=np.gradient(gaussian_filter(_fo,1.6),axis=1)
CUR=ramp(np.clip(.36+.30*_fo+1.3*_gx+.02*_cn,0,.99),hx('07060a 100d16 1a1722 26222f 342f3e 464050 5a5466'),.9)
def curtain(im,q,t):
    """lower, nose-side shadow: the detached film turned upside down, exactly as the eye does it"""
    if q<=0:return im
    f=FC-FR(q)-.016*np.sin(_v2/19+t*2.1)-.010*np.sin(_v2/8-t*2.7);k=f<-.10;im[k]=CUR[k];e=(f>=-.10)&(f<.10)&(TB<(.10-f)/.2);im[e]=np.where((f<0)[e][:,None],CUR[e]*.8,im[e]*.22+np.array([10,8,16])).astype(np.uint8);return im
def specks(im,t,k,n=95,col=(8,6,12)):
    """floaters: dots, rings and cobwebs that lag behind the look"""
    sx=9*math.sin(t*1.9);sy=6*math.sin(t*1.3+1)
    for i in range(int(n*k)):
        a,b,e,f,g=RN[i];x=20+a*262+sx*(1+e)+4*math.sin(t*1.1+f*6);y=30+b*400+sy*(1+e)+7*math.sin(t*.8+g*6);r=1+2.8*e*e;cv2.circle(im,(int(x),int(y)),int(round(r)),col,-1)
        if i%9==0:cv2.circle(im,(int(x+8),int(y)),4,(40,36,46),1)
        if i%16==0:
            P=[(x+j*7,y+8*math.sin(j*1.1+f*6+t*.7)) for j in range(7)];cv2.polylines(im,[np.round(P).astype(np.int32)],False,col,2 if i%32==0 else 1)
def flashes(im,t,k,seed=0):
    """brief arcs of light at the edge of the view"""
    r=np.random.default_rng(int(t*11)+seed)
    if k<=0:return
    for j in range(2):
        R=r.uniform(150,215);a0=r.uniform(1.95,2.5);P=[(170+R*math.cos(a)+r.normal(0,3),225+R*math.sin(a)*1.02+r.normal(0,3)) for a in np.linspace(a0,a0+r.uniform(.35,.7),11)];P=[np.round(P).astype(np.int32)]
        for th,cc in((11,(60,90,190)),(6,(130,180,255)),(2,(255,255,255))):cv2.polylines(im,P,False,cc,th)
    d=np.hypot(X_-60,Y_-400);m=(TB<.55*k*(1-d/230));im[m]=np.clip(im[m].astype(int)+np.array([50,60,90]),0,255)
# ---------------------------------------------------------------- him
_wb=np.clip(PAPER*.62,0,255).astype(np.uint8);WB=cv2.resize(cv2.resize(_wb,(150,260),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)
def him(t,gaze=(0,0),smile=0.,brow=0.,pain=0.,mouth=0.,dx=0,dy=0,sc=1.,dead=0.):
    q=(t%2.7)-1.9;bl=max(0.,1-abs(q)/.09);im=WB.copy();lamp(im,t);f=MA.face(open=(1-bl,1-bl),gaze=(round(gaze[0]*2)/2,round(gaze[1]*2)/2),smile=smile,brow=brow,pain=pain,mouth=mouth);y=300+dy+1.6*math.sin(t*2.1);s=np.roll(np.roll(MA.m,8,0),9,1);k=put(np.zeros_like(im),MA.im,s,150+dx,y,sc);im[k]=(im[k]*.55).astype(np.uint8);put(im,f,MA.m,150+dx,y,sc);return im
def eyef(t,rp=20.,blink=0.,dx=0.,dy=0.):return EF.front(SKE,[SC0]*9,rp+.7*math.sin(t*3),0,0,blink,0,dx+(.8 if int(t*2.3)%3==0 else 0),dy,1.)
def page(v,x,y,s,w=74,h=74,ring=0.,cross_=-1.,k=1.,sub=None):
    """tear-off calendar page on screen"""
    if k<=0:return
    hh=int(h*k);y0=y-h//2;x0=x-w//2;v[y0+4:y0+hh+4,x0+4:x0+w+4]=(12,8,14);v[y0-2:y0+hh+2,x0-2:x0+w+2]=(18,14,22);v[y0:y0+hh,x0:x0+w]=CREAM[y0:y0+hh,x0:x0+w];b=min(hh,18);v[y0:y0+b,x0:x0+w]=(206,44,52);v[y0:y0+2,x0:x0+w]=(250,120,120)
    for a in(x0+14,x0+w-16):v[y0-5:y0+6,a:a+3]=(40,30,40);v[y0-5:y0+6,a]=(210,210,220)
    if k>.95:txt(v,(x+1,y+10),s,VT(32 if w<100 else 48),(34,24,34),'mm')
    if ring>0:cv2.ellipse(v,(x,y+10),(w//2+5,h//2-6),0,-80,-80+int(360*cl(ring)),(60,14,20),6);cv2.ellipse(v,(x,y+10),(w//2+5,h//2-6),0,-80,-80+int(360*cl(ring)),(232,40,56),3)
    if cross_>=0:
        u=cl(cross_/.12);p0=(x0-6,y0+h-4);p1=(int(lp(x0-6,x0+w+6,u)),int(lp(y0+h-4,y0+14,u)))
        for th,cc in((9,(60,6,16)),(6,(226,34,52)),(2,(255,120,120))):cv2.line(v,p0,p1,cc,th)
def gauge(v,t,t0,d,on=True,y=28):
    """how far the peeling edge still is from the centre of sight"""
    if t<t0:return
    y=int(lp(-56,y,ss(t,t0,t0+.16)));x,w,h=12,246,42
    if y<2:return
    al=d<.2;col=(70,240,170) if d>.5 else (255,186,70) if on else (255,70,84);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(8,20,28);v[y:y+2,x:x+w]=col
    txt(v,(x+7,y+5),'PEEL TO CENTRE',SK,(170,214,214));n=14;f=int(round(n*cl(d)))
    for i in range(n):a=x+7+i*9;v[y+19:y+35,a:a+7]=col if i<f else (30,46,54);v[y+19:y+21,a:a+7]=(255,255,255) if i<f else (44,62,70)
    s='CENTRE ON' if on else 'CENTRE OFF'
    if on or int(t*7)%2:txt(v,(x+w-6,y+23),'ON' if on else 'OFF',VT(48),(120,255,200) if on else (255,90,100),'rm')
    txt(v,(x+w-52-(0 if on else 16),y+5),'CENTRE',SK,(170,214,214),'ra')
dist=lambda k:cl((1.-FR(k))/.62)
def tag(v,x,y,s,col=(246,241,226),an='la'):txt(v,(x,y),s,VT(32),col,an,(10,6,12))
# ---------------------------------------------------------------- eye pictures
def rnd(x,n):return int(round(cl(x)*n))
def inn(k,t,rate=3.2):
    """inside view at peel k; the loose film keeps swaying"""
    if k<=0:return BK['tear',3].copy()
    a=BK['in',rnd(k,16),int(t*rate)%3].copy();return a
def seen(im,t,k,n=70):
    """light landing on film that still works; loose film stays dark"""
    r=np.random.default_rng(int(t*9))
    for i in range(n):
        x,y=int(r.uniform(16,284)),int(r.uniform(16,470))
        if F0[y,x]>FR(k)+.05:im[y-1:y+2,x]=(255,240,180);im[y,x-1:x+2]=(255,240,180);im[y,x]=(255,255,255)
def macglow(im,x,y,t,r=16,col=(120,255,200)):
    q=(t*1.3)%1
    for R,a in((r+10*q,1-q),(r*.62,1)):
        d=np.abs(np.hypot(X_-x,Y_-y)-R);k=(d<1.2)&(TB<a);im[k]=col
WATP=hx('062a4a 0f6aa8 2ea8e6 7fdcff e6fbff')
def ball(r,pal=WATP,line=(4,16,34)):
    n=int(r)+2;y,x=np.mgrid[-n:n+1,-n:n+1].astype(float);d=np.hypot(x,y)/r;nz=np.sqrt(np.clip(1-d*d,0,1));v=.30+.45*(-x*.5-y*.7)/r+.35*nz;b=np.tile(B8,(6,6))[:2*n+1,:2*n+1];a=pal[np.clip((v*len(pal)+b*.5),0,len(pal)-1).astype(int)];a[d>1-.5/r]=line;h=((x+r*.38)**2+(y+r*.42)**2)<max(.8,r*.2)**2;a[h]=(255,255,255);return a,d<=1+.45/r
BL={r:ball(r) for r in(2.6,3.6,5.5,7.5)}
def stamp(im,b,x,y):
    a,m=b;n=a.shape[0]//2;x,y=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,x-n),max(0,y-n),min(W,x+n+1),min(H,y+n+1)
    if x0>=x1 or y0>=y1:return
    k=m[y0-y+n:y1-y+n,x0-x+n:x1-x+n];im[y0:y1,x0:x1][k]=a[y0-y+n:y1-y+n,x0-x+n:x1-x+n][k]
VW_=IN.VIEWS
def sp_(v,r,th):s,x,y=VW_[v];a=math.radians(th);return x+s*r*math.cos(a),y+s*r*math.sin(a)
def rays(im,t,v='full',n=26):
    """light coming through the pupil to the centre of sight"""
    s,cx,cy=VW_[v];mx,my=sp_(v,.83,IN.MAC)
    for i in range(n):
        q=(t*.9+i/n)%1;o=((i*7)%9-4)/4.;x0,y0=cx-1.9*s,cy+o*.26*s;x1,y1=cx-.60*s,cy+o*.15*s
        if q<.35:u=q/.35;x,y=lp(x0,x1,u),lp(y0,y1,u)
        else:u=(q-.35)/.65;x,y=lp(x1,mx,u),lp(y1,my,u)
        x,y=int(x),int(y)
        if 2<x<W-4 and 2<y<H-3:im[y,x-2:x+3]=(255,236,150);im[y,x:x+2]=(255,255,240)
def motes(im,t,v,n=30,k=1.,col=(8,10,18)):
    s,cx,cy=VW_[v]
    for i in range(int(n*k)):
        a,b,e,f,g=RN[i+30];r=.80*math.sqrt(a);th=b*6.28;x=cx+s*(.12+r*math.cos(th)*.8)+4*math.sin(t+f*6);y=cy+s*r*math.sin(th)*.9+5*math.sin(t*.8+g*6);cv2.circle(im,(int(x),int(y)),1+int(e*2),col,-1)
def tug(im,t,x,y,k):
    r=np.random.default_rng(int(t*14))
    for i in range(int(11*k)):
        a=r.uniform(0,6.28);l=r.uniform(8,30);P=[(x,y),(x+l*.5*math.cos(a)+r.normal(0,3),y+l*.5*math.sin(a)+r.normal(0,3)),(x+l*math.cos(a),y+l*math.sin(a))];P=[np.round(P).astype(np.int32)];cv2.polylines(im,P,False,(110,150,255),3);cv2.polylines(im,P,False,(255,255,235),1)
    if k>.1:cv2.circle(im,(int(x),int(y)),int(4+2*math.sin(t*40)),(255,255,255),-1)
# ---------------------------------------------------------------- the literal wallpaper
BKW=ramp(np.clip(.50+.05*noise(H,W,1.,51)+.06*noise(H,W,9,52)+.05*np.sin(X_*.5),0,.99),hx('8a7464 a8927c c6b296 dccbb0 ece0c8 f6eedc fdf8ea'),.85);_vk=(PAPER[:,::-1,0]>200)&(PAPER[:,::-1,1]>120);BKW[_vk]=(BKW[_vk]*.84).astype(np.uint8)
def wallroom(u,t):
    """the same wall: damp strips let go from the top left, fold over and hang"""
    im=PLAS.copy();sw=52;L0=[318,250,176,96,40,8]
    for i in range(6):
        x0,x1=i*sw,min(W,(i+1)*sw);L=L0[i]*cl(u*1.25-i*.05);xs=np.arange(x0,x1);cut=(L+5*np.sin(xs/9.+i*2)+3*np.sin(t*2.4+i)).astype(int);col=PAPER[:,x0:x1];yy=np.arange(H)[:,None];m=yy>=cut[None];im[:,x0:x1][m]=col[m]
        if i:                                        # seam
            a=max(0,int(L));im[a:,x0]=(im[a:,x0]*.6).astype(np.uint8)
    RO.furniture(im);RO.deco(im,t);wallcal(im,*CAL)
    L2=L0[2]*cl(u*1.25-.10);photo(im,*RO.PHO,0 if u<.75 else 5*math.sin(t*9)*cl((u-.75)*3))
    for i in(5,4,3,2,1,0):                                         # hanging flaps: back of the paper
        L=L0[i]*cl(u*1.25-i*.05)
        if L<14:continue
        x0=i*sw;sg=1 if i%2 else -1;sway=4*math.sin(t*2.4+i*1.3);n=int(L*.52)+12;ys=np.arange(n)
        for y in ys:
            q=y/max(1,n);Yq=int(L-9+y+5*math.sin(t*2.4+i)*.6)
            if not 0<=Yq<H:continue
            wd=sw*(1-.10*math.sin(q*3.1));a=int(x0+sway*q*1.8+(sw-wd)/2+3*math.sin(q*9+i));b=int(a+wd);a_,b_=max(0,a),min(W,b)
            if b_<=a_:continue
            z=1.18-.9*abs(q*0) if False else (.55+2.4*q/.14*.25 if q<.14 else .97-.20*q+.14*math.sin(q*11+i+t*1.5))
            row=np.clip(BKW[Yq,a_:b_]*z,0,255).astype(np.uint8);im[Yq,a_:b_]=row;im[Yq,a_:min(W,a_+1)]=OL;im[Yq,max(0,b_-1):b_]=OL
            sh=im[Yq,b_:min(W,b_+7)];im[Yq,b_:min(W,b_+7)]=(sh*.55).astype(np.uint8)
        Yq=int(L-9+n);a=int(x0+sway*1.8);im[max(0,min(H-1,Yq)),max(0,a):min(W,a+sw)]=OL
    for i in range(16):                                # drips
        a,b,e,f,g=RN[i];x=int(4+a*170);q=(t*(.35+.4*e)+b)%1;y=int(q*q*330)
        if y<300-x*1.1:im[max(0,y-6):y+1,x]=(120,170,190);im[y:y+2,x:x+2]=(220,244,250)
    return im
# ---------------------------------------------------------------- things
def specs(v,t,y,al=1.):
    """a new pair of glasses held up to the view"""
    I=Image.fromarray(v);d=ImageDraw.Draw(I)
    for s in(-1,1):
        cx=135+s*64
        for w,col in((9,(20,10,16)),(6,(150,84,30)),(2,(236,170,84))):d.rounded_rectangle((cx-54,y-42,cx+54,y+42),26,outline=col,width=w) if w>2 else d.arc((cx-52,y-40,cx+40,y+40),180,275,fill=col,width=2)
        d.line((cx+s*54,y-20,cx+s*90,y-30),fill=(20,10,16),width=9);d.line((cx+s*54,y-20,cx+s*90,y-30),fill=(150,84,30),width=5)
    d.arc((123,y-22,147,y+10),190,350,fill=(20,10,16),width=8);d.arc((124,y-20,146,y+10),190,350,fill=(196,120,50),width=4);v[:]=np.array(I)
    X,Y=np.meshgrid(np.arange(VW),np.arange(VH))
    for s in(-1,1):
        cx=135+s*64;m=(np.abs(X-cx)<49)&(np.abs(Y-y)<37);b=(((X-cx)+(Y-y)*.8+t*60)%130<15)|(((X-cx)+(Y-y)*.8+t*60+24)%130<4);k=m&b&(BM[:VH,:VW]<.40);v[k]=np.clip(v[k].astype(int)+90,0,255)
def book(t):
    """an open page: big words, the middle ones are the ones he reads"""
    im=ROOM.copy();im=(im*.42).astype(np.uint8);I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((14,52,290,470),fill=(120,40,34),outline=OL);d.rectangle((20,46,284,462),fill=(226,214,186),outline=OL);d.rectangle((24,46,280,458),fill=(248,240,220),outline=(170,150,120))
    for i,s in enumerate(['DEAR GRANDPA,','','I LOST A TOOTH','AT SCHOOL. IT DID','NOT HURT AT ALL.','','MAMA SAYS YOU','WILL TEACH ME','CHESS. I AM VERY','GOOD ALREADY.','','LOVE, SAMI']):
        d.text((44,76+i*31),s,font=VT(32),fill=(44,30,60));d.line((40,102+i*31,264,102+i*31),fill=(206,196,210))
    im=np.array(I);k=(TB<.05);im[k]=np.clip(im[k].astype(int)-14,0,255);return im
def wife(t,gaze=(0,0),smile=.12,worry=0.):
    im=WB.copy();lamp(im,t);q=(t%2.3)-1.7;o=1-max(0,1-abs(q)/.09);a=wface(gaze,smile,worry,max(.05,o));put(im,a,WI['m'],150,280+1.5*math.sin(t*2.2),.98,1.2*math.sin(t*1.7));return im
def smear(im,x,y,r,k,t):
    """the centre of sight gone: grey, warped hole in the middle"""
    x+=3*math.sin(t*2);d=np.hypot((X_-x),(Y_-y)*.86)+3*np.sin(np.arctan2(Y_-y,X_-x)*3+t*2);u=np.clip((r*1.35-d)/r,0,1)*k;s=9;q=im[::s,::s].repeat(s,0).repeat(s,1)[:H,:W];b=(q*.40+np.array([44,40,54])).astype(np.uint8);m=TB<u*1.5;im[m]=b[m];m=(d<r*.62)&(TB<k);im[m]=(b[m]*.55).astype(np.uint8);return im
DOC=hx('0a1e2e 12344c 1e5070 326e94 5092b6 7cb4d2 aed4e8 dceef6')
def exam(t,a):
    """slit of light sweeping over his eye"""
    im=(eyef(t,16)*.62).astype(np.uint8);src=eyef(t,14);x=148+52*math.sin((t-a)*2.4-1.2);w=7+0*t;cur=16*np.sqrt(np.clip(1-((Y_-240)/70)**2,0,1));k=(np.abs(X_-x-cur*.5)<w)&(np.abs(Y_-240)<120)&(TB<1.25-np.abs(Y_-240)/120);im[k]=np.clip(src[k]*1.15+np.array([44,54,66]),0,255).astype(np.uint8);k=(np.abs(X_-x-cur*.5)<w+9)&(np.abs(Y_-240)<120)&(TB<.25);im[k]=np.clip(im[k].astype(int)+50,0,255)
    I=Image.fromarray(im);d=ImageDraw.Draw(I)                     # instrument: viewing tubes above, chin/forehead bar
    for s in(-1,1):d.rounded_rectangle((150+s*44-26,-20,150+s*44+26,96),8,fill=(34,46,62),outline=OL);d.rectangle((150+s*44-20,-20,150+s*44-13,90),fill=(74,94,118));d.ellipse((150+s*44-20,78,150+s*44+20,106),fill=(16,24,36),outline=(120,146,170));d.ellipse((150+s*44-13,83,150+s*44+13,101),fill=(48,120,170));d.ellipse((150+s*44-9,85,150+s*44-1,91),fill=(200,236,250))
    im=np.array(I);return im
SHV=lambda t,t0,a:shake(t-t0,a)
def bands(t):
    """three warning signs, any one is enough"""
    v=(view(eyef(t,20),148,250,1.12+.05*ss(t,c['so'],c['spec']))[0]*.34).astype(np.uint8);a=c['so'];hh=106
    for j,(t0,s,cc) in enumerate(((a,'NEW FLASHES',(255,236,140)),(c['fl2'],'NEW FLOATERS',(255,236,140)),(c['cur'],'A CURTAIN',(255,236,140)))):
        q=ss(t,t0,t0+.16)
        if q<=0:continue
        im=(DUSK if j==0 else ROOM).copy()
        if j==0:flashes(im,t,1 if (t*2.2)%1<.7 else .2)
        elif j==1:specks(im,t,1,130)
        else:curtain(im,.62+.14*ss(t,t0,t0+.7),t)
        y0=26+j*(hh+5);sy=(280,196,236)[j];x=int((1-q)*VW)*(1 if j%2 else -1);b=np.roll(im[sy:sy+hh,15:15+VW],0,1)
        if x>0:v[y0:y0+hh,x:]=b[:,:VW-x]
        elif x<0:v[y0:y0+hh,:x]=b[:,-x:]
        else:v[y0:y0+hh]=b
        if q>=1:v[y0-2:y0]=v[y0+hh:y0+hh+2]=(150,164,172);tag(v,VW-10,y0+6,s,cc,'ra')
    return v
def boxtag(v,x,y,w,s):v[y-2:y+30,x-2:x+w+2]=(18,14,24);v[y:y+28,x:x+w]=(36,28,46);txt(v,(x+w//2,y+13),s,VT(32),(255,236,170),'mm')
def split(t,a,k):
    """what he sees on top, the film below: same event, upside down"""
    v=np.zeros((VH,VW,3),np.uint8);q=k if t>c['his']+.12 else k*ss(t,c['his']-.30,c['his']+.12);P=curtain(rooms(t),q,t);R=inn(k,t);seen(R,t,k,60)
    v[:222]=P[141:363,15:285];v[226:]=R[126:380,15:285];v[220:226]=(150,164,172);v[222:224]=(20,14,24);boxtag(v,VW-108,188,100,'HE SEES');boxtag(v,VW-146,232,138,'HIS RETINA');return v
# ---------------------------------------------------------------- film
CUT=['hurt','why','began','eye','pulled','film','fluid','peel','like','where','glas','still','now','read','face','iff','clear','so','spec','today','seal','settle','pain','mon']
def pov(t,q,cam,zoom=None):
    im=curtain(rooms(t),q,t);return view(im,*cam)
def frame(t):
    sh=(0,0)
    if t<c['hurt']:                                   # 1 the curtain slides in
        q=.50*ss(t,.04,.34)+.26*ss(t,.34,2.1);v,p=pov(t,q,keys(t,[(0,(150,262,1.10)),(c['hurt'],(140,266,1.22))]));LB(v,t,.12,c['hurt']-.04,'A DARK CURTAIN','OVER HIS EYE',None,RED,40)
    elif t<c['why']:                                  # 2 painless, so he waits
        a=c['hurt'];w=c['wait'];im=him(t,(1.5*math.sin(t*1.4) if t<w else 4,0 if t<w else 3),.35,.25 if t<w else .5,0,dy=6 if t<w else 42);v,p=view(im,*keys(t,[(a,(150,250,1.10)),(w,(150,246,1.24)),(w+.2,(150,232,1.10)),(c['why'],(150,232,1.13))]))
        if t<w:LB(v,t,a+.03,w-.04,"IT DOESN'T","HURT",None,TL)
        else:page(v,52,62,'TODAY',86,74,k=ss(t,w,w+.12));[v.__setitem__((slice(60,65),slice(108+i*14,113+i*14)),(255,236,190)) for i in range(5) if t>w+.10+i*.05];page(v,218,62,'MON',80,74,ring=(t-w-.35)/.3,k=ss(t,w+.12,w+.24));LB(v,t,w+.05,c['why']-.03,"HE'S WAITING",'FOR MONDAY',None,AMB)
    elif t<c['began']:                                # 3 into the eye
        a=c['why'];e=c['began'];im=eyef(t,lp(17,26,ss(t,a,e)));v,p=view(im,*keys(t,[(a,(148,246,1.10)),(a+.55,(148,242,1.35)),(e,(148,240,2.5))]));LB(v,t,a+.02,e-.04,'WHY IS THAT','A MISTAKE?',None,RED)
    elif t<c['eye']:                                  # 4 flashes, then the shower
        a=c['began'];s=c['spark'];im=(DUSK if t<c['then'] else ROOM).copy();lamp(im,t);b=t-s
        if b>0 and t<c['then'] and (b*3)%1<.75:flashes(im,t,1)
        z=c['shower'];kk=ss(t,z-.25,z+.55);specks(im,t,kk,140);
        if t>z-.25:
            for i in range(26):
                a_,b_,e_,f,g=RN[i+90];q=(t-z+.25)*(.8+e_)
                if 0<q<1:cv2.circle(im,(int(20+a_*260),int(-20+q*(120+b_*380))),2+int(e_*3),(8,6,12),-1)
        v,p=view(im,*keys(t,[(a,(140,280,1.10)),(c['then'],(128,290,1.22)),(c['eye'],(150,250,1.10))]))
        LB(v,t,a+.05,c['then']-.05,'IT BEGAN','WITH SPARKS',None,BLU,40);LB(v,t,c['then'],c['eye']-.04,'THEN A SHOWER','OF BLACK SPECKS',None,RED,40)
    elif t<c['pulled']:                               # 5 the jelly, then it shrinks
        a=c['eye'];g=ss(t,c['age']+.12,c['pulled']-.05);im=BK['full',rnd(g,8)].copy();rays(im,t);motes(im,t,'full',26,.3+.7*g,(8,26,40));v,p=view(im,*keys(t,[(a,(140,250,1.10)),(c['age'],(144,246,1.18)),(c['pulled'],(178,226,1.62))]))
        LB(v,t,a+.10,c['age']-.05,'THE EYE IS FULL','OF CLEAR JELLY',p(150,250),TL);LB(v,t,c['age'],c['pulled']-.04,'WITH AGE','IT SHRINKS',p(182,250) if g>.5 else None,AMB)
    elif t<c['film']:                                 # 6 tug and rip
        a=c['pulled'];r=c['rip'];b=t-r
        if t<r:i=min(2,int(3*ss(t,a,r)))
        else:i=3+min(3,int(b/.07)) if b<.5 else 6
        if b>.5:i=6 if math.sin(t*5)>0 else 7
        im=BK['rip',i].copy();x,y=sp_('near',.835,IN.TT);tug(im,t,x,y+ (10 if b>0 else 0),1 if (t*3)%1<.6 or 0<b<.3 else .3);dx,dy=shake(b,7)
        if b>0:
            for j in range(16):a_,b_,e_,f,g=RN[j];q=b*(.5+e_);cv2.circle(im,(int(x+(a_-.4)*150*q),int(y+20+b_*170*q)),1+int(e_*3),(14,8,18),-1)
        v,p=view(im,*keys(t,[(a,(150+dx,262+dy,1.12)),(r,(136+dx,236+dy,1.35)),(c['film'],(140+dx,240+dy,1.5))]));LB(v,t,a+.05,r-.04,'IT PULLED AWAY','',None,AMB);LB(v,t,r+.02,c['film']-.04,'AND RIPPED','A SMALL HOLE',p(x+10,y-4),RED)
        flash(v,b) if 0<=b<.1 else 0
    elif t<c['fluid']:                                # 7 standing inside the eye
        a=c['film'];im=inn(0,t);q=(t-a)/1.1;d=np.hypot(X_-150,Y_-250);k=(np.abs(d-q*330)<16)&(TB<.5);im[k]=np.clip(im[k].astype(int)+54,0,255);seen(im,t,0,int(30+90*ss(t,c['see']-.4,c['see'])));v,p=view(im,*keys(t,[(a,(104,176,1.9)),(a+.8,(140,240,1.12)),(c['fluid'],(150,250,1.10))]))
        LB(v,t,a+.04,c['see']-.10,'THE RETINA','A THIN FILM',None,AMB);LB(v,t,c['see']-.06,c['fluid']-.04,'IT DOES','THE SEEING',p(128,252),AMB)
    elif t<c['peel']:                                 # 8 fluid slips behind
        a=c['fluid'];g=ss(t,a+.3,c['peel']);im=BK['flu',rnd(g,9)].copy();lf=float(IN.lift(np.array([IN.TT]),.13*g+.001)[0]) if g>0 else 0;hx_,hy_=sp_('near',.868-lf,IN.TT);n=26
        for i in range(n):
            q=(t*.55+i/n)%1;e=RN[i,2];s=1 if i%3 else -1
            P=[(250-60*e,470),(190-30*e,350),(hx_+14,hy_+44),(hx_+6,hy_+2)]
            if q<.62:u=q/.62*3;j=min(2,int(u));u-=j;x,y=lp(P[j][0],P[j+1][0],u),lp(P[j][1],P[j+1][1],u)
            else:
                u=(q-.62)/.38;th=IN.TT+s*(3+u*(14 if s>0 else 9));z=float(IN.lift(np.array([th]),.13*g+.001)[0]);x,y=sp_('near',.868-z*.45,th)
                if z*560<8:continue
            stamp(im,BL[(3.6,5.5,7.5)[i%3]] if q<.62 or z*560>18 else BL[2.6],x+1.5*math.sin(t*4+i),y)
        v,p=view(im,*keys(t,[(a,(152,280,1.12)),(c['behind'],(140,256,1.35)),(c['peel'],(156,236,1.45))]));LB(v,t,a+.05,c['behind']-.04,'FLUID SLIPS','THROUGH THE HOLE',p(hx_+4,hy_+10),BLU);LB(v,t,c['behind'],c['peel']-.04,'IT GETS BEHIND','THE FILM',p(*sp_('near',.86,IN.TT+12)),BLU)
    elif t<c['like']:                                 # 9 the film starts to peel
        a=c['peel'];k=lp(.14,.54,ss(t,a+.05,c['like']+.1));im=inn(k,t,5);seen(im,t,k,40);v,p=view(im,*keys(t,[(a,(118,196,1.45)),(c['like'],(140,226,1.12))]));gauge(v,t,a+.1,dist(k));LB(v,t,a+.05,c['like']-.03,'THE FILM','STARTS TO PEEL',None,RED)
    elif t<c['where']:                                # 10 the same thing, on a wall
        a=c['like'];im=wallroom(lp(.42,.95,ss(t,a-.1,c['where']-.1)),t);v,p=view(im,*keys(t,[(a,(150,250,1.10)),(c['where'],(140,236,1.18))]));LB(v,t,a+.04,c['where']-.04,'LIKE WET','WALLPAPER',None,AMB)
    elif t<c['glas']:                                 # 11 film below, his view on top
        a=c['where'];k=lp(.54,.72,ss(t,a+.1,c['glas']-.2));v=split(t,a,k);LB(v,t,a+.08,c['stops']-.05,'WHEREVER IT','PEELS',None,RED);LB(v,t,c['stops'],c['his']-.05,'IT STOPS','WORKING',None,RED);LB(v,t,c['his'],c['glas']-.04,"THAT'S HIS",'CURTAIN',None,RED)
    elif t<c['still']:                                # 12 new glasses do nothing
        a=c['glas'];im=curtain(rooms(t),.72,t);v,p=view(im,*keys(t,[(a,(140,256,1.12)),(c['still'],(140,260,1.18))]));specs(v,t,int(lp(-70,232,ss(t,a,a+.28))+2*math.sin(t*3)));x=card(v,t-a-.12,'HE JUST NEEDS','NEW GLASSES',300);cross(v,t-a-.62,*x);LB(v,t,a+.66,c['still']-.04,"THAT WON'T",'HANG WALLPAPER',None,RED,36)
    elif t<c['now']:                                  # 13 still peeling
        a=c['still'];k=lp(.72,.84,ss(t,a,c['now']));im=inn(k,t,5);seen(im,t,k,30);macglow(im,IN.MX,IN.MY,t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['now'],(134,250,1.42))]));gauge(v,t,a-.2,dist(k));LB(v,t,a+.05,c['now']-.04,"IT'S STILL",'PEELING',None,RED)
    elif t<c['read']:                                 # 14 centre holding, side view
        a=c['now'];im=BK['mid',11,int(t*4)%3].copy();rays(im,t,'mid',16);mx,my=sp_('mid',.84,IN.MAC);macglow(im,mx,my,t,13);motes(im,t,'mid',14,1,(8,26,40));v,p=view(im,*keys(t,[(a,(150,270,1.12)),(c['read'],(176,284,1.4))]));gauge(v,t,a-.2,dist(.84));LB(v,t,a+.02,c['read']-.04,'THE CENTRE','IS HOLDING',p(mx,my),TL)
    elif t<c['face']:                                 # 15 reading
        a=c['read'];im=curtain(book(t),.70,t);v,p=view(im,*keys(t,[(a,(152,240,1.10)),(c['face'],(152,236,1.22))]));gauge(v,t,a-.2,dist(.84));LB(v,t,a+.04,c['face']-.04,'THE PART HE','READS WITH',None,TL)
    elif t<c['iff']:                                  # 16 a face
        a=c['face'];im=curtain(wife(t),.70,t);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['iff'],(146,206,1.30))]));gauge(v,t,a-.2,dist(.84));LB(v,t,a+.04,c['iff']-.04,'THE PART THAT','KNOWS A FACE',None,TL)
    elif t<c['clear']:                                # 17 what if the centre comes off
        a=c['iff'];u=ss(t,a+.25,c['clear']-.1);im=BK['off',rnd(u,4)].copy();mx,my=sp_('mid',.80-.10*u,IN.MAC);macglow(im,mx,my,t,13,(255,90,100) if u>.4 else (120,255,200));dx,dy=shake(t-a-.75,5);v,p=view(im,*keys(t,[(a,(170+dx,280+dy,1.32)),(c['clear'],(178+dx,284+dy,1.62))]));gauge(v,t,a-.2,dist(.84)*(1-u),u<.6);LB(v,t,a+.04,c['clear']-.04,'IF THE CENTRE','COMES OFF',p(mx,my),RED)
        if u>.6 and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['so']:
        a=c['clear'];im=smear(curtain(wife(t,(0,-.1),.05,.4),.74,t),138,198,66,ss(t,a-.05,a+.5),t);v,p=view(im,*keys(t,[(a,(150,214,1.14)),(c['so'],(146,208,1.26))]));gauge(v,t,a-.2,0,False);LB(v,t,a+.04,c['so']-.04,'CLEAR SIGHT MAY','NOT FULLY RETURN',None,RED)
    elif t<c['spec']:                                 # 18 the three signs
        v=bands(t);a=c['so'];LB(v,t,c['cur']+.05 if False else a+.05,c['spec']-.04,'ANY ONE','OF THESE',None,RED,384)
    elif t<c['today']:
        a=c['spec'];im=exam(t,a);v,p=view(im,*keys(t,[(a,(150,236,1.10)),(c['today'],(148,238,1.26))]));LB(v,t,a+.04,c['today']-.04,'EYE SPECIALIST','',None,TL)
    elif t<c['seal']:                                 # 19 today
        a=c['today'];im=rooms(t);v,p=view(im,*keys(t,[(a,(150,250,1.10)),(c['seal'],(150,250,1.24))]));v[:]=(v*.42).astype(np.uint8);page(v,135,104,'MON',130,112,cross_=t-a-.06);page(v,135,262,'TODAY',160,140,ring=(t-a-.10)/.22,k=ss(t,a-.05,a+.06));LB(v,t,a+.04,c['seal']-.03,'TODAY','',None,RED)
    elif t<c['settle']:                               # 20 seal the hole
        a=c['seal'];q=cl((t-a-.02)/(c['settle']-a-.15));n=rnd(q,17);im=BK['seal',n].copy();j=min(16,n);an=2*np.pi*j/17;cc,s_=.62,.785;uu,vv=31*math.cos(an)+1,25*math.sin(an);x,y=IN.HX_+uu*cc-vv*s_,IN.HY_+uu*s_+vv*cc
        if q<1:d=np.hypot(X_-x,Y_-y);k=(d<20)&(TB<.8*(1-d/20));im[k]=(190,255,240);cv2.circle(im,(int(x),int(y)),4,(255,255,255),-1)
        v,p=view(im,*keys(t,[(a,(90,176,1.7)),(c['settle'],(82,150,2.0))]));LB(v,t,a,c['settle']-.03,'THEY SEAL','THE HOLE',p(IN.HX_,IN.HY_),TL)
    elif t<c['pain']:                                 # 21 the film settles back
        a=c['settle'];b=a+.82
        if t<b:
            u=ss(t,a,b);im=BK['set',rnd(u,8)].copy();mx,my=sp_('mid',.84,IN.MAC);macglow(im,mx,my,t,13);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(156,256,1.22))]))
            for i in range(3):
                q=((t-a)*2+i/3)%1;th=-62+i*16;x0,y0=p(*sp_('mid',.55+.18*q,th))
                if u<.85:x1,y1=p(*sp_('mid',.63+.18*q,th));cv2.arrowedLine(v,(x0,y0),(x1,y1),(20,10,20),6,tipLength=.6);cv2.arrowedLine(v,(x0,y0),(x1,y1),(120,255,200),3,tipLength=.6)
        else:im=BK['flat',rnd((t-b)/.3*.6+.4,8)].copy();seen(im,t,0,90);v,p=view(im,*keys(t,[(b,(140,240,1.2)),(c['pain'],(150,250,1.10))]))
        LB(v,t,a+.02,c['pain']-.04,'THE FILM CAN','SETTLE BACK',None,TL)
    elif t<c['mon']:                                  # 22 calm face, dark edge
        a=c['pain'];im=him(t,(0,0),.1,.3,.1,dy=6);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['mon'],(128,206,1.62))]));LB(v,t,a+.04,c['mon']-.04,"PAINLESS ISN'T",'HARMLESS',None,RED)
    else:                                             # 23 Monday is far away, back to the first frame
        a=c['mon'];e=DUR-.42;q=.25+.62*ss(t,a,e-.1);im=curtain(rooms(t),q,t);z=ss(t,a+.05,e-.1);v,p=view(im,*keys(t,[(a,(212,170,2.0)),(a+.45,(210,172,1.9)),(e,(150,250,1.10)),(DUR,(150,250,1.10))]));LB(v,t,a+.04,e-.02,'MONDAY IS','TOO FAR AWAY',None,RED,40)
        if t>e:
            w=(t-e)/.42
            if w>.4:v,_=view(rooms(0),150,262,1.10)
            v=mosaic(v,max(0,1-abs(w-.4)/.4))
    return cuts(v,t,C,CUT)
if __name__=='__main__':main('wetwallpaper',frame,DUR,sys.argv)
