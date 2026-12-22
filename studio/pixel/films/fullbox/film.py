"""Her skull is a sealed box. Something grows, the spare room goes, and the night does the rest."""
import sys;sys.path[:0]=['/home/claude/px/vid/fullbox','/home/claude/px']
from scen import *
from facepe import paint
import kit;_b=kit._b
C,DUR=cues('fullbox',dict(head=('and her head',0,-.07),what=('what happened',0,-.07),skull=('her skull',0,-.08),inn=('in it',0,-.05),brain=('brain',0,-.05),blood=('blood',0,-.05),water=('a little',0,-.05),bone=('and bone',0,-.08),grow=('now something',0,-.08),first=('at first',0,-.08),push=('it pushes',0,-.08),feels=('she feels',0,-.08),spare=('then the',0,-.08),out=('runs out',0,-.04),night=('at night',0,-.08),drains=('so the blood',0,-.05),breath=('she breathes',0,-.08),co=('so carbon',0,-.08),opens=('and that',0,-.05),vess=('vessels',0,0),more=('more blood',0,-.08),full=('already full',0,-.05),morn=('by morning',0,-.08),peak=('the pressure',0,-.05),vom=('she vomits',0,.32),up=('then shes',0,-.08),ease=('and it eases',0,-.05),stress=('so everyone',0,-.08),but=('but stress',0,-.05),swell=('swell',0,-.55),nerve=('the nerve',0,-.05),look=('so look',0,-.08),if_=('and if',0,-.08),clear=('that doesnt',0,-.05),new=('a new',0,-.08),worst=('worst on',0,-.05),with_=('with vomiting',0,-.05),urg=('urgent',0,-.24),no=('and no',0,-.08),bef=('before that',0,-.08),five=('five in',0,-.08),dont=('dont blame',0,-.08),ask=('ask about',0,-.08)),1.2)
c=C;LOOP=DUR-.52;RD_=(224,30,50);AMB=(230,160,30)
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BED,DAY,MRI,FACE,GLS,SPN=pk('bed'),pk('day'),pk('mri'),pk('face'),pk('glass'),pk('spine')
BIG=Box('big');NEAR=Box('near');FB=Box('face',scarf=False)
# ------------------------------------------------ how full, how much pressure
def keyf(t,k):return float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
Rm=lambda t:keyf(t,[(c['grow']+.02,0),(c['grow']+.35,4.),(c['first'],8.),(c['push'],10.5),(c['feels'],13.5),(c['spare'],14.),(c['out']+.2,17.5)])
Wt=lambda t:keyf(t,[(c['first']+.1,1),(c['push'],.82),(c['feels'],.38),(c['spare'],.34),(c['out']+.15,0)])
Dl=lambda t:keyf(t,[(c['night'],0),(c['co'],.12),(c['opens'],.2),(c['more'],.62),(c['morn'],.92),(c['peak']+.5,1.),(c['up'],1.),(c['ease']+.5,.55)])
PRK=[(c['skull'],.17),(c['grow'],.18),(c['feels'],.26),(c['spare'],.27),(c['out']+.2,.42),(c['night'],.44),(c['drains']+1.,.54),(c['co'],.62),(c['opens'],.70),(c['more'],.80),(c['morn'],.93),(c['peak']+.4,1.),(c['up'],1.),(c['ease']+.55,.70)]
Pr=lambda t:keyf(t,PRK)
CLK=[(c['night'],23.),(c['drains'],24.),(c['breath'],25.),(c['co'],26.),(c['opens'],27.),(c['more'],28.),(c['morn'],29.)]
def hour(t):
    if t<c['night']-.02 or t>c['ease']:return ''
    h=int(keyf(t,CLK)+.02);return f'{h-12} PM' if h<24 else ('12 AM' if h==24 else f'{h-24} AM')
def hud(v,t,t0):
    y=int(lp(-54,24,ss(t,t0,t0+.18)));x0,x1,h=12,258,42
    if y<2:return
    p=Pr(t);jt=(.016*math.sin(t*37)+.01*math.sin(t*61))*(p>.75)+.02*max(0,1-((t*1.25)%1)*4);q=cl(p+jt);col=(70,240,170) if p<.36 else (255,190,70) if p<.68 else (255,74,88)
    v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-1:y+h+1,x0-1:x1+1]=(150,164,172) if p<.9 or int(t*8)%2 else (255,90,90);v[y:y+h,x0:x1]=(12,18,30)
    cx,cy=x0+27,y+33                                              # dial
    for i in range(22):
        a=math.pi*(1-i/21);cc=(60,200,140) if i<8 else (240,180,60) if i<15 else (236,60,72);cv2.line(v,(int(cx+17*math.cos(a)),int(cy-17*math.sin(a))),(int(cx+22*math.cos(a)),int(cy-22*math.sin(a))),cc,2)
    a=math.pi*(1-q);cv2.line(v,(cx,cy),(int(cx+18*math.cos(a)),int(cy-18*math.sin(a))),(250,246,232),2);cv2.circle(v,(cx,cy),3,(250,246,232),-1)
    s=hour(t);X=x0+58;w=100;txt(v,(X,y+5),'PRESSURE IN HER HEAD',SK,(176,206,214));n=9
    for i in range(n):
        on=q*n>i+.35;k=(60,200,140) if i<n*.36 else (240,180,60) if i<n*.68 else (236,60,72);v[y+19:y+35,X+i*11:X+i*11+9]=k if on else (34,44,58)
        if on:v[y+19:y+21,X+i*11:X+i*11+9]=tuple(min(255,z+70) for z in k)
    z=s or ('CALM' if p<.36 else 'FULL' if t<c['night'] else 'HIGH');txt(v,(x1-7,y+h//2+1),z,VT(32),(255,226,150) if s else col,'rm')
def stack(v,t,t0,y=74,lab=True):
    """what is in the box: four things in a frame that never gets wider"""
    u=ss(t,t0,t0+.2)
    if u<=0:return
    x0,w,h=15,240,22;R,W_,D=Rm(t),Wt(t),Dl(t);wa=int(58*W_);lu=int(58*min(1,R/17.5));bl=int(26+22*D);br=w-58-26;ov=max(0,br+bl+wa+lu-w);sh=int(round(1.6*math.sin(t*50)*(ov>4)));x0+=sh;w2=int(w*u)
    v[y+3:y+h+3,x0+2:x0+w2+4]=(6,6,10);v[y-3:y+h+3,x0-3:x0+w2+3]=(20,12,14);bo=(236,220,180) if ov<4 or int(t*8)%2 else (255,90,90);v[y-2:y+h+2,x0-2:x0+w2+2]=bo;v[y:y+h,x0:x0+w2]=(10,10,20);xx=x0
    for n_,ww,pal in(('BRAIN',br-ov,((150,62,74),(222,130,126),(248,178,164))),('BLOOD',bl,((110,10,22),(206,30,44),(255,112,96))),('',lu,((58,54,72),(136,132,152),(206,204,216))),('WATER',wa,((14,70,150),(40,140,226),(146,220,255)))):
        a,b=xx,min(x0+w2,xx+ww)
        if b>a+1:
            v[y:y+h,a:b]=pal[1];v[y:y+3,a:b]=pal[2];v[y+h-3:y+h,a:b]=pal[0];v[y:y+h,b-1]=(16,8,14);d=len(n_)*6
            if n_ and lab and b-a>34:txt(v,((a+b)//2,y+h//2),n_,SK,(255,255,250),'mm',(30,10,20))
        xx+=ww
# ------------------------------------------------ rooms
_tw=np.random.default_rng(3);STARS=[(int(_tw.integers(W)),int(_tw.integers(230)),_tw.uniform(0,6)) for _ in range(120)]
def _sky(hz,mode):
    g=np.clip(Yg/hz,0,1);n=noise(H,W,9,4);n=np.roll(n,3,1)
    if mode==0:v,p=.10+.62*g+.05*n,'060818 0a0e26 101838 182450 243468'
    elif mode==1:v,p=.06+.88*g**1.4+.05*n,'0c1030 1c1a4a 3a2866 6e3a74 b0526e e67c62 fcb070 ffdc98'
    else:v,p=.12+.70*g+.05*n,'5c96cc 7cb4dc a4d0e6 cfe6e6 f6ecd0 ffe4b0'
    im=ramp(np.clip(v,0,.99),hx(p),.9);r=np.random.default_rng(9);x=-6
    while x<W:
        w=int(r.integers(9,22));h=int(r.integers(12,54)*(1.6 if r.random()<.16 else 1));b=[(14,14,36),(40,24,58),(112,136,166)][mode];x_=max(0,x);im[int(hz)-h:,x_:x+w]=b;im[int(hz)-h:,x_:x_+1]=tuple(min(255,q+16) for q in b)
        if h>70:im[int(hz)-h-12:int(hz)-h,x+w//2:x+w//2+1]=b
        for yy in range(int(hz)-h+4,int(hz)+20,5):
            for xx in range(x_+2,min(W,x+w)-2,4):
                if r.random()<(.34,.26,.12)[mode]:im[yy:yy+2,xx:xx+2]=[(255,206,110),(255,214,130),(200,220,236)][mode]
        x+=w+int(r.integers(-1,3))
    return im
SKY={(k,m):_sky(h,m) for k,h in(('b',128),('c',214),('s',122),('k',36)) for m in(0,1,2)}
NM=noise(H,W,3,2)
def shot(q,mix,sky='b',mode=0,t=0.,k2=0.,her=None):
    """mix = night, dawn, morning light"""
    im=q['n']*float(mix[0])+q['d']*float(mix[1])+q['m']*float(mix[2])
    if her is not None:im[q['her']]=im[q['her']]*her
    im=np.clip(im,0,255).astype(np.uint8);S=SKY[(sky,mode)]
    if k2>0:S=np.where((BB<k2)[...,None],SKY[(sky,min(2,mode+1))],S)
    k=q['sky'];im[k]=S[k]
    if mode==0:
        for x,y,p in STARS:
            if k[y,x] and math.sin(t*4+p)>-.3 and S[y,x].sum()<190:im[y,x]=(220,228,255)
    return im
NIGHT=(.95,.0,0);DAWN=(.92,.55,0);MORN=(.15,.35,1.05)
def dust(im,t,col=(255,214,170),n=26):
    r=np.random.default_rng(6)
    for i in range(n):
        x=(r.uniform(0,W)+t*r.uniform(2,8))%W;y=(r.uniform(0,H)-t*r.uniform(3,9))%H
        if math.sin(t*2+i)>0:im[int(y),int(x)]=np.minimum(255,im[int(y),int(x)].astype(int)*.5+np.array(col)*.5)
    return im
def nightstand(v,_,old,new,q,y=338):
    """the clock right in front of us"""
    y0=y+86;b=ramp(np.clip(.62-.012*(Yg-y0)+.05*np.sin(Xg*.05+NM)+.03*NM,0,.99),hx('1a0c10 2e161a 4a2420 6c382a 925238'),.8)[:VH,:VW];v[y0:]=b[y0:];v[y0-1:y0+1]=(220,150,110);v[y0+1:y0+2]=(20,8,12);flip(v,49,y,old,new,q,2)
def bigclock(t,k,q,old,new,dawn):
    im=np.where((BB<dawn)[...,None],SKY[('c',1)],SKY[('c',0)]).copy()
    for x,y,p in STARS:
        if math.sin(t*4+p)>-.3 and BB[y,x]>dawn:im[y,x]=(230,236,255)
    a=lp(.5,2.7,1-k);mx,my=int(150-150*math.cos(a)),int(210-150*math.sin(a));_b(im,mx,my,17,hx('8a86a8 b8b4cc dedae2 f8f4ea fffef6'),(20,20,44));cv2.circle(im,(mx-5,my+3),4,(186,182,204),-1);cv2.circle(im,(mx+6,my-5),3,(196,192,212),-1)
    y0=356;k_=Yg>=y0;b=ramp(np.clip(.70-.004*(Yg-y0)+.06*np.sin(Xg*.04+NM*.6)+.03*NM,0,.99),hx('1a0c10 2e161a 4a2420 6c382a 925238 b87850'),.8);im[k_]=b[k_];im[y0:y0+2]=(236,170,124);flip(im,36,240,old,new,q,3);return im
def tm(m):m=int(m)%1440;h=(m//60)%12;return f'{12 if h==0 else h:02d}:{m%60:02d}'
def rewind(t,a,b):
    """five in the morning runs back to eleven at night"""
    k=cl((t-a-.12)/(b-a-.22));k=k*k*(3-2*k);m=300-360*k;s=30;i=math.ceil(m/s)*s;q=(i-m)/s;return bigclock(t,k,q,tm(i+1440),tm(i-s+1440),1-k)
# ------------------------------------------------ her face
def _fbg(p,seed):
    im=ramp(np.clip(.34+.10*noise(H,W,26,seed)+.25*np.exp(-((Xg-60)**2+(Yg-120)**2)/16000),0,.99),hx(p),.9);r=np.random.default_rng(seed)
    for i in range(26):cv2.circle(im,(int(r.integers(0,300)),int(r.integers(0,230))),int(r.integers(3,8)),tuple(int(q) for q in im[int(r.integers(0,200)),int(r.integers(0,299))]*1.22),-1)
    return np.clip(im,0,255).astype(np.uint8)
FBN=_fbg('0e0820 1a1034 2a1a4c 3e2864 583a7e',3);FBD=_fbg('8c5a4a b87c5a dca474 f4cc98 fdeac4',5)
def blink(t,o):return .05 if (t*.47)%1>.95 else o
def face(t,i=0,o=.8,worry=.6,gaze=(0,0),pale=0.,smile=0.,bg=None,dy=0,night=0.):
    d=FACE[i];a=paint(d['im'],d['P'],d['face'],o,worry,gaze,1.,0.,smile,0.,0.,pale);P=d['P']
    if i>0:
        q=(0,.4,1.)[i];x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262;bot=my-.0004-.0150*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y>my-.0032)&(np.abs(u)<.72)]=(238,230,218);a[sk&(np.abs(u)<1)&(y<=bot)&(y>bot-.006*np.clip(1-np.abs(u)**2.4,0,1)**.7)]=(190,92,88)
    a=a.astype(float);
    if night>0:a=a*(1-night)+a*np.array([.62,.60,1.02])*night
    a=np.clip(a,0,255).astype(np.uint8);im=(FBN if bg is None else bg).copy();m=d['m']
    if dy:m=np.roll(m,dy,0);a=np.roll(a,dy,0)
    e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e]=(16,8,20);im[m]=a[m];return im
def pulse(t):p=(t*1.55)%1;return math.exp(-p*4.5)
def throb(v,x,y,t,R0=24):
    for j in range(3):
        q=(t*1.55+j/3)%1;r=int(R0+120*q);cv2.ellipse(v,(int(x),int(y)),(r,int(r*.66)),0,190,350,(255,90,76) if j%2 else (255,206,120),3 if q<.5 else 2)
def squeeze(v,k,col=(150,16,30)):
    """the picture itself gets tighter: dark red walls close in from all sides"""
    if k<=0:return v
    x=np.arange(VW)[None];y=np.arange(VH)[:,None];d=np.minimum(np.minimum(x,VW-1-x),np.minimum(y,VH-1-y)*.8);m=BB[:VH,:VW]<np.clip(1-d/(34.*k),0,1)*.9;v[m]=(v[m]*.30+np.array(col)*.62).astype(np.uint8);return v
def openup(t,k,**kw):
    """her forehead dissolves and we see the box inside, in the right place"""
    a=face(t,0,.55,.8,(0,0),0,night=.55);if_=FB.draw(t,0,0,1);r=FB.d['r'];ins=(r<FB.d['ro']+1)&(FB.Y>772);m=np.roll(FACE[0]['m'],0,0);g=ins&((r/72.+(BB-.5)*.25)<k*1.4);a[g]=if_[g];e=ins&~g&((r/72.+(BB-.5)*.1)<k*1.4+.06);a[e]=(255,206,130);return a
# ------------------------------------------------ see-through side view
_gm=cv2.medianBlur(GLS['skin']['m'].astype(np.uint8),11)>0;_i=cv2.medianBlur(GLS['skin']['im'],5);GLS['skin']['im'][_gm&~GLS['skin']['m']]=np.maximum(_i,40)[_gm&~GLS['skin']['m']];GLS['skin']['m']=_gm
GL_=hx('060a1c 0c1634 14284e 204272 34669a 5a94c0 9accE4');_g=GLS['skin'];_l=(_g['im']@np.array([.3,.59,.11]))/255.;_e=_g['m']&~(cv2.erode(_g['m'].astype(np.uint8),np.ones((3,3)))>0)
GLIM=ramp(np.clip(.10+.55*_l,0,.99),GL_,.9).astype(np.uint8);GLIM=(GLIM*.55+_g['im']*.50).clip(0,255).astype(np.uint8);GLIM[_e]=(150,214,240);NB=bgd('070818 0d1028 161a3e 222858',7,(150,180,120))
def aff(sc,rot,px,py,x,y):A=cv2.getRotationMatrix2D((px,py),rot,sc);A[0,2]+=x-px;A[1,2]+=y-py;return A
def side(t,lie,speed,fat,br=0.,phase=None,ncell=16):
    """lie 0 upright .. 1 flat on her back; fat = how swollen the neck vein is"""
    im=NB.copy()
    for x,y,p in STARS[:70]:
        if math.sin(t*3+p)>0:im[y,x]=(120,140,200)
    rot=90*lie;sc=lp(.92,.74,lie);cx,cy=lp(160,162,lie),lp(306,256,lie)
    if lie>.02:                                                   # pillow and mattress rise to meet her
        y0=int(lp(560,300,ss(lie,.2,1)));k=(Yg>y0+7*np.sin(Xg/38.)*.3);v=.70-.010*(Yg-y0)+.05*np.sin(Xg/9.+Yg/6.)+.03*NM;q=ramp(np.clip(v,0,.99),hx('241c34 3c3050 584a6e 766890 9688ac b4a8c4'),.8);im[k]=q[k];im[max(0,min(H-1,y0)):y0+2]=(214,206,226)
        k=((Xg-62)/66.)**4+((Yg-y0-2)/24.)**4<1;q=ramp(np.clip(.78-.014*(Yg-y0+18)+.05*np.sin(Xg/8.),0,.99),hx('3c3050 584a6e 766890 9688ac b4a8c4 cec6d8 e8e2ee'),.8);im[k]=q[k]
    A=aff(sc,rot,150,250,cx,cy);W2=lambda a,m:(cv2.warpAffine(a,A,(W,H),flags=0),cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0)
    a,m=W2(GLIM,_g['m']);im[m]=a[m]
    l=GLS['lung'];s=1+.035*br;L=l['im'];ys,xs=np.nonzero(l['m']);my,mx=ys.mean(),xs.mean();B=np.float32([[s,0,mx-mx*s],[0,s,my-my*s]]);a=cv2.warpAffine(L,B,(W,H),flags=0);mm=cv2.warpAffine(l['m'].astype(np.uint8),B,(W,H),flags=0);a,m=W2(a,mm);kk=m&(BB<.72);im[kk]=(im[kk]*.35+a[kk]*.62).astype(np.uint8)
    for n in('brain',):a,m=W2(GLS[n]['im'],GLS[n]['m']);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,8,24);im[m]=a[m]
    T=lambda P:(P@A[:,:2].T+A[:,2]);J=T(GLS['JV']);CA=T(GLS['CA']);w=(9+9*fat)*sc*1.25
    P=[np.round(CA).astype(np.int32)];cv2.polylines(im,P,False,(50,4,14),7);cv2.polylines(im,P,False,(214,40,48),5);cv2.polylines(im,[P[0]-1],False,(255,130,110),1)
    P=np.round(J).astype(np.int32)
    for ww,cc in((w+4,(10,10,36)),(w+1,(60,84,190)),(w-3,(40,40,120))):cv2.polylines(im,[P],False,cc,max(1,int(ww)))
    for i in range(int(ncell)):
        u=(speed+i/ncell+.02*math.sin(i*5))%1;j=int(u*(len(J)-1));x,y=J[j];t_=J[min(len(J)-1,j+1)]-J[max(0,j-1)];t_/=np.hypot(*t_)+1e-6;o=math.sin(i*2.4)*w*.24;cv2.circle(im,(int(x-t_[1]*o),int(y+t_[0]*o)),3,(40,6,30),-1);cv2.circle(im,(int(x-t_[1]*o),int(y+t_[0]*o)),2,(190,44,84),-1)
    return im,J,A
def breathbox(v,t,ph,x=30,y=300,w=210,h=50):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(6,18,26);v[y:y+h:10,x:x+w]=(12,38,48);v[y:y+h,x:x+w:10]=(12,38,48);txt(v,(x+5,y+3),'BREATHING',SK,(150,200,200));xs=np.arange(x+3,x+w-3);T=t-(x+w-3-xs)*.022;yy=y+30-14*np.array([math.sin(ph(q)) for q in T]);cv2.polylines(v,[np.stack([xs,yy],1).round().astype(np.int32)],False,(120,220,255),2)
def bph(t):
    a=c['breath'];f0,f1=5.2,2.0;d=1.0
    if t<a:return f0*(t-a)
    if t<a+d:u=t-a;return f0*u+(f1-f0)*u*u/(2*d)
    return f0*d+(f1-f0)*d/2+f1*(t-a-d)
def arrow(v,x,y,a,s=1.,col=(255,206,90)):
    ca,sa=math.cos(a),math.sin(a);R=lambda u,w:(int(x+(u*ca-w*sa)*s),int(y+(u*sa+w*ca)*s));P=np.array([R(-13,-5),R(1,-5),R(1,-11),R(14,0),R(1,11),R(1,5),R(-13,5)],np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(40,16,14),2)
def drop(im,x,y,s=1.):
    x,y=int(x),int(y);r=max(2,int(5*s));cv2.fillPoly(im,[np.array([(x-r,y),(x,y-int(2.3*r)),(x+r,y)],np.int32)],(8,34,80));cv2.circle(im,(x,y),r+1,(8,34,80),-1);cv2.circle(im,(x,y),r,(60,170,244),-1);cv2.fillPoly(im,[np.array([(x-r+1,y-1),(x,y-int(1.9*r)),(x+r-1,y-1)],np.int32)],(60,170,244));cv2.circle(im,(x-r//3,y),max(1,r//3),(220,246,255),-1)
# ------------------------------------------------ the scan
def _mr():
    d=SD['big'];R=17.;X,Y=BIG.X,BIG.Y;dx,dy=X-LC[0],Y-LC[1];dd=np.hypot(dx,dy)+1e-3;f=S01((d['ri']-d['r'])/26.);de=(dd-np.sqrt(np.maximum(dd*dd-R*R,0)))*f;sx,sy=X-dx/dd*de,Y-dy/dd*de;mx=((sx/1000-BIG.c[0])*BIG.s+150-.5).astype(np.float32);my=(260-(sy/1000-BIG.c[1])*BIG.s-.5).astype(np.float32);lab=cv2.remap(d['lab'],mx,my,0,borderMode=cv2.BORDER_REPLICATE)
    _v=lab==7;_k=_v&~(cv2.erode(_v.astype(np.uint8),np.ones((3,3),np.uint8),iterations=2)>0);lab=np.where(_k&(Y>818),5,lab);n=noise(H,W,.8,3);n2=noise(H,W,3,4);g=np.where(lab==4,.44,np.where(lab==5,.62,np.where(lab==6,.52,np.where(lab==7,.12,.14))));r=d['r'];ex=~d['ins'];tis=(r<d['ro']+7.5)|(d['lab']==1);g=np.where(ex,np.where(tis,.26+.05*n2,0),g);g=np.where((r>=d['ri'])&(r<d['ro']),.09+.05*(np.abs((r-d['ri'])/(d['ro']-d['ri'])-.5)<.2),g);g=np.where((r>=d['ro']+1.5)&(r<d['ro']+7)&(Y>790),.80,g)
    th=np.arctan2(dy,dx);e=R*(1+.055*np.sin(th*3+.6)+.045*np.sin(th*5+2)+.03*np.sin(th*8));u=dd/e;k=u<1;g=np.where(k,.86+.10*(u>.75)-.10*(u<.4)+.04*n2,g);g=np.where((u>=1)&(u<1.32+.08*n2)&(lab==5)&~ex,.36,g)
    g=np.where(g>0,g+.028*n,0);im=hx('04060a 10141a 1e242c 2e363f 424c56 5a6670 76828c 95a0a8 b6bfc4 d6dcde f0f3f3 ffffff')[np.clip(np.floor(np.clip(g,0,.99)*12+(BB-.5)*.8),0,11).astype(int)];im=im.astype(np.uint8);im[(~tis)]=(4,6,10);return im,k
MR,MRK=_mr()
def scan(t,q,mark=0.):
    im=np.full((H,W,3),(4,6,10),np.uint8);y=int(lp(80,430,q));im[:y]=MR[:y]
    if q<1:im[max(0,y-3):y]=(150,250,255);im[max(0,y-14):max(0,y-3)]=np.minimum(255,im[max(0,y-14):max(0,y-3)].astype(int)+40)
    else:
        yy=int((t*230)%560)-20;b=(np.abs(Yg-yy)<16)&(BB<.4)&(im.sum(-1)>40);im[b]=np.minimum(255,im[b].astype(int)+[14,30,34]).astype(np.uint8)
    if mark>0:
        x,y=BIG.px(*LC);r=int(36+3*math.sin(t*10));cv2.circle(im,(int(x),int(y)),r,(20,10,6),4);cv2.circle(im,(int(x),int(y)),r,(255,206,80),2)
    return im
def spine(t,inn):
    im=np.zeros((H,W,3),np.uint8);s=SPN['im'][int(t*8)%6];im[:]=(10,12,22);h=s.shape[0];sh=44;im[:h,:W-sh]=s[:,sh:];im[h:]=im[h-1:h];im[:,W-sh:]=im[:,W-sh-1:W-sh];NP=np.array(SPN['NP'])-[sh,0];ND=np.array(SPN['ND']);tip=NP-ND*SPN['SKD']*(1-inn);L=74.;b=tip-ND*L;P=np.array([-ND[1],ND[0]]);T=lambda u,v:tuple(np.round(b+ND*u+P*v).astype(int).tolist())
    for w,cc in((6,(12,14,24)),(4,(150,168,186)),(1,(250,253,255))):cv2.line(im,T(0,0),T(L-1,0),cc,w)
    q=np.array([T(-26,-9),T(4,-5),T(4,5),T(-26,9)],np.int32);cv2.fillPoly(im,[q],(244,176,60));cv2.polylines(im,[q],True,(24,12,8),2);cv2.line(im,T(-22,-5),T(2,-3),(255,232,160),2);return im,T(34,0)
def checklist(v,t,rows,x=18,y=196):
    w=234;h=14+42*len(rows);u=ss(t,rows[0][1]-.1,rows[0][1]+.06);hh=max(4,int(h*u));v[y+4:y+hh+4,x+4:x+w+4]=(6,6,10);v[y-2:y+hh+2,x-2:x+w+2]=(236,190,92);v[y:y+hh,x:x+w]=(24,14,34)
    if u<.98:return
    for i,(s,t0) in enumerate(rows):
        q=t-t0;yy=y+10+i*42;cv2.rectangle(v,(x+11,yy+3),(x+31,yy+23),(120,100,140),2)
        if q>0:
            txt(v,(x+39,yy-1),s[:int(q*60)],VT(32),(250,240,220))
            for w_,cc in((6,(40,8,16)),(3,(255,96,84))):
                cv2.line(v,(x+14,yy+13),(x+20,yy+20),cc,w_);(cv2.line(v,(x+20,yy+20),(x+33,yy),cc,w_) if q>.06 else None)
# ------------------------------------------------ the film
UPF=[0,None];FR=[BED['lie'][0]]+BED['up']+[BED['hold'][0]]
def boxcam(v,p,t):pass
def frame(t):
    t=float(t)
    if t<c['head'] or t>=LOOP:                                # 4:59 turns to 5:00 and she shoots up
        T=t if t<LOOP else 0.;s=ss(T,.10,.46);i=int(round(s*6));br=.5-.5*math.cos((t if t>=LOOP else 0)*2.2);q=BED['lie'][int(round(br*2))] if i==0 else FR[i]
        if T>.55:q=BED['hold'][int(round(1+math.sin((T-.55)*10)))]
        p=pulse(T-.5) if T>.5 else 0;im=shot(q,(.95+.10*p,.55+.35*p,0),'b',1,t,0,1.18);dx,dy=shake(T-.40,6);v,g=view(im,*[a+b for a,b in zip(keys(T,[(0,(142,250,1.12)),(.5,(142,214,1.30)),(c['head'],(150,204,1.42))]),(dx,dy,0))])
        if T>.5:x,y=g(127,172);throb(v,x,y,T-.5,18)
        nightstand(v,g,'04:59','05:00',cl((T-.02)/.20))
        if t<LOOP:
            LB(v,t,.04,c['head']-.03,'SHE WAKES AT 5',"",None,RED,34)
            if .20<T<.30:v[:]=np.clip(v.astype(int)+46,0,255)
    elif t<c['what']:                                         # close: the head pounds
        a=c['head'];p=pulse(t);j=int(round(1+math.sin(t*9.7)));q=BED['close'][min(2,max(0,j))];im=shot(q,(.95,.55+.5*p,0),'c',1,t);v,g=view(im,*keys(t,[(a,(150,270,1.12)),(c['what'],(146,262,1.32+.03*p))]));x,y=g(142,238);throb(v,x,y,t,30);squeeze(v,.45*p,(190,30,40));LB(v,t,a+.02,c['what']-.05,'HER HEAD IS','ALREADY POUNDING')
    elif t<c['skull']:                                        # the night runs backwards
        a=c['what'];v,g=view(rewind(t,a,c['skull']),*keys(t,[(a,(150,250,1.10)),(c['skull'],(150,268,1.105))]));LB(v,t,a+.02,c['skull']-.04,'WHAT HAPPENED','IN THE NIGHT?',None,AMB)
    elif t<c['inn']:                                          # through the bone: a sealed box
        a=c['skull'];k=ss(t,a+.10,a+.62)
        if t<a+.86:v,g=view(openup(t,k),*keys(t,[(a,(150,262,1.12)),(a+.5,(150,190,1.30)),(a+.86,(150,160,1.75))]))
        else:
            q=cl((t-a-.90)/.28);im=BIG.draw(t,glow=.0);r=BIG.d['r'];th=((np.arctan2(BIG.Y-CYb,BIG.X)+math.pi/2)/(2*math.pi))%1;bo=(r>=BIG.d['ri'])&(r<BIG.d['ro'])&(np.minimum(th,1-th)*2<q);im[bo]=np.clip(im[bo].astype(int)*.7+np.array([110,84,20]),0,255).astype(np.uint8);dx,dy=shake(t-a-1.18,5);v,g=view(im,150+dx,238+dy,lp(1.30,1.12,ss(t,a+.86,a+1.2)))
        hud(v,t,a+.95);LB(v,t,a+.04,c['inn']-.04,'HER SKULL IS','A SEALED BOX',None,AMB)
    elif t<c['bone']:                                         # brain, blood, water
        a=c['inn'];b1,b2,b3=c['brain'],c['blood'],c['water'];lit=1 if b1<=t<b2 else 2 if b2<=t<b3 else 3 if t>=b3 else 0;im=BIG.draw(t,lit=lit);v,g=view(im,*keys(t,[(a,(150,238,1.12)),(b1,(150,238,1.14)),(b2,(166,232,1.24)),(b3,(150,226,1.24)),(b3+.35,(150,212,1.62)),(c['bone'],(150,214,1.66))]));hud(v,t,-9);stack(v,t,a+.05)
        LB(v,t,b1-.02,b2-.04,'BRAIN','',g(*BIG.px(-40,868)),(214,110,110));LB(v,t,b2,b3-.04,'BLOOD','',g(*BIG.px(*BIG.fwd([(68,846)],0,0)[0])));LB(v,t,b3,c['bone']-.04,'A LITTLE WATER','',g(*BIG.px(8,846)),BLU)
    elif t<c['grow']:                                         # bone does not stretch
        a=c['bone'];h=(t*3.1)%1;pu=math.exp(-h*5);im=BIG.draw(t);k=(BIG.d['r']>=BIG.d['ri'])&(BIG.d['r']<BIG.d['ro'])&(BB<.35+.5*pu);im[k]=np.clip(im[k].astype(int)+[36,28,10],0,255).astype(np.uint8);dx,dy=shake(h/3.1,3);v,g=view(im,*[x+y for x,y in zip(keys(t,[(a,(196,196,1.9)),(c['grow'],(150,232,1.14))]),(dx,dy,0))]);hud(v,t,-9)
        for an in(-2.7,-1.95,-1.2,-.45,.15,3.0):x,y=g(150+math.cos(an)*(88+9*pu),218+math.sin(an)*(82+9*pu));arrow(v,x,y,an,.85)
        LB(v,t,a+.02,c['grow']-.04,'BONE','DOES NOT STRETCH',None,AMB)
    elif t<c['push']:                                         # something grows; the box makes room
        a=c['grow'];f=c['first'];R=Rm(t);R+=.5*math.sin(t*5.6)*(R>1)
        if t<f:v,g=view(NEAR.draw(t,R,.2*R/10,1),*keys(t,[(a,(160,250,1.12)),(a+.4,(162,252,1.5)),(f,(162,252,1.16))]));hud(v,t,-9);LB(v,t,a+.04,f-.04,'SOMETHING','IS GROWING',g(161+8,252+8) if R>3 else None,(130,126,150))
        else:v,g=view(BIG.draw(t,R,.02*R,Wt(t)),*keys(t,[(f,(166,226,1.36)),(c['push'],(150,234,1.14))]));hud(v,t,-9);stack(v,t,f);LB(v,t,f+.03,c['push']-.04,'AT FIRST','IT MAKES ROOM',None,GRN)
    elif t<c['feels']:                                        # water is pushed out of the bottom
        a=c['push'];im=BIG.draw(t,Rm(t),.02*Rm(t),Wt(t),lit=3);x0,y0=BIG.px(0,772)
        for i in range(12):
            u=(t*.95+i/12)%1;sd=(-1,1)[i%2]
            if u<.42:w=u/.42;x,y=150+sd*lp(3,16,max(0,w-.55)/.45),lp(BIG.px(0,846)[1]+6,y0-16,w)
            else:w=(u-.42)/.58;x,y=150+sd*lp(16,13,w),lp(y0-16,H-60,w)
            drop(im,x,y,.85)
        v,g=view(im,*keys(t,[(a,(150,236,1.14)),(a+.7,(150,300,1.30)),(c['feels'],(150,316,1.36))]));hud(v,t,-9);x,y=g(192,352);arrow(v,x,y+4*math.sin(t*9),math.pi/2,1.,(120,210,255));LB(v,t,a+.02,c['feels']-.04,'IT PUSHES','SOME WATER OUT',None,BLU,366)
    elif t<c['spare']:                                        # a normal day
        a=c['feels'];v,g=view(dust(face(t,0,blink(t,.95),-.1,(.10*math.sin(t*1.6),0),0,.85,FBD,int(round(1.5*math.sin(t*2.4)))),t,(255,250,220)),*keys(t,[(a,(150,246,1.12)),(c['spare'],(150,236,1.24))]));hud(v,t,-9);LB(v,t,a+.02,c['spare']-.04,'SHE FEELS','NOTHING',None,GRN)
    elif t<c['night']:                                        # the spare room is gone
        a=c['spare'];o=c['out'];im=BIG.draw(t,Rm(t)+.4*math.sin(t*5.6),.02*Rm(t)+.25*ss(t,o,o+.3),Wt(t),glow=.35*ss(t,o+.1,o+.4),gcol=(255,170,60));dx,dy=shake(t-o-.18,7);v,g=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,226,1.14)),(o,(152,212,1.62)),(c['night']-.12,(150,226,1.18))]),(dx,dy,0))]);hud(v,t,-9);stack(v,t,-9)
        LB(v,t,a+.02,o-.02,'THEN THE','SPARE ROOM',None,AMB);LB(v,t,o,c['night']-.03,'RUNS OUT','')
    elif t<c['co']:                                           # flat on her back; slow breath
        a=c['night'];d=c['drains'];b=c['breath'];k=ss(t,a+.42,a+1.02);sp=1.5*min(t,d)-1.5*a if t<d else 1.5*(d-a)+(t-d)*.20+.55*(1-math.exp(-(t-d)*2.2));fat=ss(t,d,d+1.3)
        if t<b:
            im,J,A=side(t,k,sp,fat,math.sin(bph(t)));m=J[24];v,g=view(im,*keys(t,[(a,(150,250,1.12)),(a+1.0,(150,250,1.12)),(d+.35,(140,244,1.52)),(b,(140,246,1.72))]));LB(v,t,a+.03,d-.04,'AT NIGHT','SHE LIES FLAT',None,BLU);LB(v,t,d,b-.04,'BLOOD DRAINS','LESS EASILY',g(*m))
        else:
            im=shot(BED['lie'][int(round(1+math.sin(bph(t))))],NIGHT,'b',0,t);v,g=view(im,*keys(t,[(b,(146,262,1.14)),(c['co'],(152,256,1.44))]));breathbox(v,t,bph,30,306);LB(v,t,b+.03,c['co']-.04,'SHE BREATHES','MORE SLOWLY',None,CY)
            for i in range(3):
                q=(bph(t)/6.283+i*.11)%1
                if .5<q<.95:x,y=g(151+4*math.sin(q*9+i),228-44*(q-.5));cv2.circle(v,(x,y),3+i,(170,196,230),1)
        hud(v,t,-9)
    elif t<c['more']:                                         # carbon dioxide opens the artery
        a=c['co'];o=c['opens'];q=t-o;w=34+2*math.sin(t*7.8) if t<o else lp(34,88,ss(t,o+.12,c['more']-.35))+2.*math.sin(t*7.8);v,g=view(artery(t,w,lp(56,150,cl((w-34)/54)),lp(5,60,ss(t,a+.05,o+.2)),(t-a)*(70+0*w)+max(0,q)*70),*keys(t,[(a,(150,250,1.5)),(a+.4,(150,250,1.24)),(o,(150,250,1.26)),(c['more'],(150,250,1.11))]))
        if t>o+.1:
            for sg in(-1,1):
                for y in(170,300):x_,y_=g(150+sg*(w-22+4*math.sin(t*9)),y);arrow(v,x_,y_,0 if sg>0 else math.pi,.95)
        hud(v,t,-9);LB(v,t,a+.03,o-.04,'CARBON DIOXIDE','BUILDS UP',None,(120,120,134));LB(v,t,o+.02,c['more']-.04,'IT OPENS HER','BRAIN VESSELS')
    elif t<c['vom']:                                          # more blood in a full box, until five
        a=c['more'];m=c['morn'];p=max(0,1-((t*1.25)%1)*3.2);D=Dl(t);pk_=ss(t,c['peak'],c['peak']+.45);gl=lp(.35,.80,ss(t,a,m))+.20*pk_*p;im=BIG.draw(t,17.5+.5*p,.6+.5*D+.12*p,0,D+.10*p,glow=min(1,gl),rate=1.5);z=t-a;am=lp(.5,2.2,ss(t,a,m))*(.4+p)+1.8*pk_
        dx,dy=am*math.sin(t*47),am*math.cos(t*39)
        if t<m:v,g=view(im,*[x+y for x,y in zip(keys(t,[(a,(196,190,2.1)),(a+.7,(170,214,1.45)),(c['full'],(150,226,1.20)),(m,(150,230,1.13))]),(dx,dy,0))])
        else:v,g=view(im,*[x+y for x,y in zip(keys(t,[(m,(150,230,1.13)),(c['vom']-.06,(150,214,1.42))]),(dx,dy,0))])
        if t>c['full']-.4:
            for an in(-2.7,-1.95,-1.2,-.45,.15,3.0):x,y=g(150+math.cos(an)*(92+7*p),218+math.sin(an)*(86+7*p));arrow(v,x,y,an,.8,(255,90,80))
        squeeze(v,.35*ss(t,a+.6,m)+.65*pk_*(.6+.4*p));hud(v,t,-9);stack(v,t,-9)
        LB(v,t,a+.02,c['full']-.3,'MORE BLOOD','');LB(v,t,c['full']-.26,m-.04,'IN A BOX','ALREADY FULL');LB(v,t,m+.02,c['peak']-.02,'BY MORNING','',None,AMB);LB(v,t,c['peak'],c['vom']-.03,'THE PRESSURE','PEAKS')
        if pk_>0 and int(t*8)%2:edge(v,RD_)
    elif t<c['up']:                                           # before breakfast
        a=c['vom'];q=t-a;i=[0,1,2,1,3,1,2,3][int(q*8)%8] if q>.1 else 0;im=shot(DAY['sick'][i],(.55,.55,.38),'k',1,t);dx,dy=shake((q%.5),2.5);v,g=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,246,1.12)),(c['up'],(142,214,1.34))]),(dx,dy,0))]);hud(v,t,-9);LB(v,t,a+.02,c['up']-.04,'SHE VOMITS','BEFORE BREAKFAST')
        if int(t*7)%2:edge(v,RD_)
    elif t<c['stress']:                                       # up: it drops, but not to normal
        a=c['up'];e=c['ease'];im=shot(DAY['stand'][int(round(1+math.sin(t*2.6)))],(lp(.5,.2,ss(t,a,e+.4)),.45,lp(.5,1.,ss(t,a,e+.4))),'s',1,t,.55*ss(t,a,e+.4));dust(im,t);v,g=view(im,*keys(t,[(a,(190,226,1.32)),(a+.5,(184,228,1.14)),(c['stress'],(186,214,1.26))]))
        k=ss(t,e-.12,e+.10)
        if k>.05:                                               # the box in the corner, still too full
            D=Dl(t);b=BIG.draw(t,17.5,.6+.4*D,0,D,glow=.55*D+.1);r=int(56*k);s=cv2.resize(b[96:332,32:268],(2*r,2*r),interpolation=0);cx,cy=72,136;y,x=np.mgrid[-r:r,-r:r];m=np.hypot(x,y)<r;P=v[cy-r:cy+r,cx-r:cx+r];P[m]=s[m];cv2.circle(v,(cx,cy),r,(18,12,22),5);cv2.circle(v,(cx,cy),r,(255,190,70),2)
        hud(v,t,-9);LB(v,t,a+.02,e-.04,"THEN SHE'S UP",'',None,AMB);LB(v,t,e,c['stress']-.04,'IT EASES','BUT NOT TO NORMAL' if 0 else '',None,GRN)
    elif t<c['but']+.55:                                      # it's stress
        a=c['stress'];im=shot(DAY['stand'][int(round(1+math.sin(t*2.2)))],MORN,'s',2,t);dust(im,t);v,g=view(im,*keys(t,[(a,(196,190,1.62)),(c['but']+.55,(194,180,1.86))]));hud(v,t,-9);z=card(v,t-a-.30,"IT'S JUST" if 0 else "IT'S",'STRESS',276);cross(v,t-c['but']-.02,*z)
        LB(v,t,a+.02,a+.28,'','') if 0 else None
    elif t<c['look']:                                         # the nerve at the back of the eye
        a=c['but']+.55;sw=ss(t,a+.15,a+.95);im,n=eyecut(t,sw);v,g=view(im,*keys(t,[(a,(100,236,1.12)),(a+.7,(170,236,1.40)),(c['look'],(204,238,2.15))]));hud(v,t,-9);x,y=g(*n);r=int(40+3*math.sin(t*10))
        if t>a+.55:cv2.circle(v,(x-2,y),r,(30,8,14),4);cv2.circle(v,(x-2,y),r,(255,214,90),2)
        LB(v,t,a+.04,c['look']-.04,'SWOLLEN NERVE','BACK OF THE EYE')
    elif t<c['new']:                                          # look; and a flat one does not clear her
        a=c['look'];f=c['if_']
        if t<f:im,dc=fundus(t,1);v,g=view(im,*keys(t,[(a,(130,232,2.4)),(a+.22,(142,234,1.30)),(f,(138,234,1.40))]));hud(v,t,-9);LB(v,t,a+.02,f-.03,'SO LOOK','',None,AMB)
        else:
            q=ss(t,f,f+.22);A,_=fundus(t,1);Bf,_=fundus(t,0);v=np.zeros((VH,VW,3),np.uint8);v[:]=(8,6,14);z=lambda im:cv2.resize(im[104:360,22:278],(150,150),interpolation=0)
            for im,x0,y0 in((z(A),int(lp(60,2,q)),int(lp(150,72,q)+2.4*math.sin(t*5))),(z(Bf),int(lp(300,106,q)),int(194-2.4*math.sin(t*5)))):
                w=min(150,VW-x0)
                if w>4:k=im[:,:w].sum(-1)>30;P=v[y0:y0+150,x0:x0+w];P[k]=im[:,:w][k]
            hud(v,t,-9)
            if q>.95:txt(v,(158,120),'SWOLLEN',VT(32),(255,130,110));txt(v,(100,254),'FLAT',VT(32),(255,226,150),'rm')
            if t>c['clear']:
                u=cl((t-c['clear'])/.1);r=int(lp(110,79,u));cv2.circle(v,(181,269),r,(30,8,14),6);cv2.circle(v,(181,269),r,(255,80,84) if int(t*7)%2 else (255,190,70),3)
            LB(v,t,f+.04,c['clear']-.03,'NOT SWOLLEN?','',None,AMB);LB(v,t,c['clear'],c['new']-.04,'THAT DOES','NOT CLEAR HER')
    elif t<c['urg']:                                          # who needs the scan
        a=c['new'];p=pulse(t);im=face(t,0,blink(t,.62),1.,(0,.02),.35,0,None,int(round(2*p)),.35);v,g=view(im,*keys(t,[(a,(150,236,1.14)),(c['urg'],(150,222,1.26))]));x,y=g(150,110);throb(v,x,y,t,26);hud(v,t,-9);checklist(v,t,[('NEW HEADACHE',a+.08),('WORST ON WAKING',c['worst']),('VOMITING',c['with_'])],18,238)
    elif t<c['no'] or c['bef']<=t<c['five']:                  # urgent MRI
        if t<c['no']:
            a=c['urg'];s=a+.78
            if t<s:q=ss(t,a+.05,s-.05);im=shot(MRI[int(round(6*q))],(.85,.45,.55),'k',0,t);k=(np.sin(t*40)>0);v,g=view(im,*keys(t,[(a,(160,250,1.12)),(s,(190,218,1.42))]))
            else:v,g=view(scan(t,cl((t-s)/.20)),*keys(t,[(s,(150,232,1.12)),(c['no'],(156,226,1.2))]))
            LB(v,t,a+.16,c['no']-.04,'URGENT MRI','',None,CY)
        else:a=c['bef'];v,g=view(scan(t,1,1),*keys(t,[(a,(160,222,1.24)),(c['five'],(172,206,1.55))]));LB(v,t,a+.02,c['five']-.04,'BEFORE','THAT SCAN' if 0 else 'THE SCAN',None,CY)
        if t<c['no']:hud(v,t,-9) if t>a+.78 else None
    elif t<c['bef']:                                          # no needle in her back
        a=c['no'];im,h=spine(t,lp(.04,-.24,ss(t,a+.34,a+.66)));x0=SPN['NP'][0];v,g=view(im,*keys(t,[(a,(172,250,1.12)),(c['bef'],(182,250,1.2))]));q=t-a-.42
        if q>0:x,y=g(*h);x=min(max(x,44),VW-40);cross(v,q,x-26,y-26,52,52)
        LB(v,t,a+.02,c['bef']-.04,'NO NEEDLE','IN HER BACK')
    elif t<c['dont']:                                         # five in the morning again
        a=c['five'];p=pulse(t);im=shot(BED['hold'][int(round(1+math.sin(t*8)))],(.95,.55+.3*p,0),'b',1,t,0,1.18);v,g=view(im,*keys(t,[(a,(146,210,1.36)),(c['dont'],(148,206,1.46))]));x,y=g(127,172);throb(v,x,y,t,18);nightstand(v,g,'04:59','05:00',cl((t-a)/.18));LB(v,t,a+.02,c['dont']-.04,'5 IN THE MORNING','',None,AMB,34)
    elif t<c['ask']:                                          # not the day ahead
        a=c['dont'];im=shot(DAY['stand'][int(round(1+math.sin(t*2.2)))],MORN,'s',2,t);dust(im,t);v,g=view(im,*keys(t,[(a,(170,250,1.12)),(c['ask'],(150,190,1.34))]));LB(v,t,a+.02,c['ask']-.04,"DON'T BLAME",'THE DAY AHEAD',None,AMB)
    else:                                                     # the night
        a=c['ask'];v,g=view(rewind(t,a,LOOP-.05),*keys(t,[(a,(150,250,1.10)),(LOOP,(150,268,1.105))]));LB(v,t,a+.02,LOOP-.05,'ASK ABOUT','THE NIGHT',None,BLU)
    return cuts(v,t,C,['head','what','skull',c['skull']+.86,'bone','grow','first','feels','spare','night','breath','co','more','vom','up','stress',c['but']+.55,'look','new','urg',c['urg']+.78,'no','bef','five','dont','ask',LOOP])
if __name__=='__main__':main('fullbox',frame,DUR,sys.argv)
