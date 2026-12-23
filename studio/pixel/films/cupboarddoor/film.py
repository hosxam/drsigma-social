"""An older man, a cupboard door, and a slow dark crescent. SPACE LEFT drains, week by week."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/cupboarddoor']
from kit import *
from sec import *
from old import Old
C,DUR=cues('cupboarddoor',dict(forgot=('everyone',0,-.06),so=('so why are',0,-.06),keys=('keys in',0,.0),age=('with age',0,-.08),shr=('shrinks',0,-.05),gap=('and leaves',0,.0),thin=('thin veins',0,-.08),rub=('like old rubber',0,-.05),one=('one small knock',0,-.08),leak=('and one can',0,-.06),slow=('its slow',0,-.05),room=('and theres',0,-.05),feel=('so he feels',0,-.08),old=('but the old blood',0,-.08),wrap=('the body wraps',0,-.08),grow=('and that skin',0,-.06),leaky=('leaky vessels',0,-.05),more=('a little more',0,-.08),week=('week after',0,-.08),full=('then the gap',0,-.06),lean=('now it leans',0,-.05),head=('a headache',0,-.08),clr=('clear in',0,-.08),slp=('sleepy by',0,-.05),lost=('lost by',0,-.05),fam=('his family',0,-.08),just=('hes just',0,-.05),arr=('but old age',0,-.02),ask=('so ask',0,-.08),silly=('even a silly',0,-.05),thn=('ask about blood',0,-.08),scan=('and scan',0,-.08),today=('today if',0,-.05),press=('if its',0,-.02),wash=('a surgeon',0,-.08),like=('it looked just',0,-.08),cup=('it was a',0,-.05)),.95)
c=C;LOOP=DUR-.40;GR=(20,150,138);GAP=7.
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'));HO,FRG,FAM,SCN,TAB=pk('hook'),pk('fridge'),pk('fam'),pk('scan'),pk('tabs')
SF,SM,SN,SAX=Sec('full'),Sec('mid'),Sec('near'),None;OL=Old();RT=np.tile(B8+.5,(66,81))[:520,:640]
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def tq(x):return np.clip(x,0,255).astype(np.uint8)
DU=np.random.default_rng(5).uniform(0,1,(34,4))
def dust(im,t,col=(255,250,214),n=26):
    h,w=im.shape[:2]
    for a,b,k,d in DU[:n]:
        x=int((a*w+t*(5+9*k)+7*math.sin(t*1.2+d*6))%w);y=int((b*h-t*6*(.4+k))%h)
        if math.sin(t*2+d*20)>-.3:im[y,x]=tq(im[y,x]*.35+np.array(col)*.65)
# ------------------------------------------------ dials
def gauge(v,t,g,wk,t0=-9):
    """SPACE LEFT, ten blocks, and the week"""
    y=int(lp(-60,24,ss(t,t0,t0+.18)));h=46;x0,x1=12,VW-12
    if y<0:return
    v[y+3:y+h+3,x0+3:x1+3]//=3;v[y:y+h,x0:x1]=(18,26,24);v[y:y+h,x0:x0+2]=(120,160,144);v[y:y+h,x1-2:x1]=(60,84,76);v[y:y+2,x0:x1]=(120,160,144);v[y+h-2:y+h,x0:x1]=(60,84,76)
    n=g*10;col=(74,214,150) if g>.55 else (240,184,60) if g>.2 else (236,64,60);low=n<=.12 and int(t*6)%2==0;txt(v,(x0+8,y+15),'SPACE LEFT',VT(32),(236,72,66) if low else (214,238,226),'lm')
    for i in range(10):
        x=x0+8+i*23;f=n>i+.12;v[y+28:y+39,x:x+20]=col if f else (74,22,26) if low else (40,52,50)
        if f:v[y+28:y+30,x:x+20]=tq(np.array(col)*.5+120)
    txt(v,(x1-8,y+15),wk,VT(32),(250,214,140),'rm')
def page(im,x,y,n,rot=0.,sc=1.,al=1.):
    """a tear-off calendar page: one week"""
    w,h=150,166;b=np.zeros((h,w,3),np.uint8);b[:]=(246,238,218);b[:46]=(188,44,58);b[44:46]=(110,16,34);b[-3:]=(200,184,156);b[:,-2:]=(214,200,172);b[:3]=(236,110,104);txt(b,(w//2,25),f'WEEK {n}',VT(48),(255,244,224),'mm')
    for i in range(7):
        q=(i%4,i//4);X0,Y0=12+q[0]*33,58+q[1]*50;b[Y0:Y0+40,X0:X0+27]=(226,214,188);b[Y0+2:Y0+38,X0+2:X0+25]=(252,248,236);cv2.line(b,(X0+6,Y0+10),(X0+20,Y0+30),(60,66,96),3);cv2.line(b,(X0+20,Y0+10),(X0+6,Y0+30),(60,66,96),3)
    m=np.ones((h,w),bool);h_,w_=im.shape[:2];A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;mm=cv2.warpAffine(m.astype(np.uint8),A,(w_,h_),flags=0)>0;aa=cv2.warpAffine(b,A,(w_,h_),flags=0)
    s=np.roll(mm,(5,5),(0,1))&~mm;im[s]=im[s]//2;o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(30,14,20);im[mm]=aa[mm]
_kb=cv2.GaussianBlur(cv2.resize(HO[0]['im'][60:460,170:400],(W,H),interpolation=0),(0,0),5).astype(float)/255;KBG=ramp(np.clip(_kb.mean(-1)*.95,0,.99),hx('0a2822 164a3e 287060 46967e 74bca0 a8dcc4 dcf4e4'),.9)
def fbg(p):return ramp(np.clip(.34+.10*noise(H,W,24,4)+.34*np.exp(-(((X_-90)**2+(Y_-170)**2)/(2*120.**2))),0,.99),hx(p),.9)
BGM,BGN,BGD_,BGP=fbg('0e3a34 1c5a4c 34806a 5aa68a 94ccac d4eecc'),fbg('4a2c14 7a4c1c a87428 d09c3c ecc468 fae8a8'),fbg('0a0c26 141a3e 222a5a 343e78 4c5898 7480b8'),fbg('1a0610 380c1c 5c1626 842432 a83a40 cc5a50')
def bust(t,bg,dx=0,dy=0,tint=None,**k):
    im=bg.copy();b=int(round(.9*math.sin(t*2.1)))+dy;a=OL.look(**k)
    if tint is not None:a=tq(a*np.array(tint))
    m=np.roll(OL.m,(b,dx),(0,1));a=np.roll(a,(b,dx),(0,1));m[:max(0,b)]=False;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(20,8,16);im[m]=a[m];return im
def arrow(v,x,y,dx,dy,col=(255,214,90)):
    p=math.hypot(dx,dy);ux,uy=dx/p,dy/p;e=(int(x+dx),int(y+dy))
    for w,k in((7,(40,16,10)),(3,col)):
        cv2.line(v,(int(x),int(y)),e,k,w)
        for s in(-1,1):cv2.line(v,e,(int(e[0]-ux*9+s*uy*8),int(e[1]-uy*9-s*ux*8)),k,w)
def stars(v,x,y,q):
    """the knock: a short burst"""
    if not 0<=q<.42:return
    u=q/.42;r=np.random.default_rng(2)
    for i in range(9):
        a=i*.698+.2;r0,r1=10+34*u,18+52*u**.7;P=((int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))));cv2.line(v,*P,(90,20,20),5);cv2.line(v,*P,(255,240,150) if i%2 else (255,140,90),2)
    if u<.35:cv2.circle(v,(x,y),int(8+30*u),(255,255,240),-1)
def hookim(i,t):im=HO[i]['im'].copy();dust(im,t);return im
HT=((.0,0),(.07,1),(.17,2),(.27,3),(.52,4),(.70,5),(1.35,6),(1.62,5),(1.95,6),(2.12,7))
def seqi(T,q):
    r=T[0][1]
    for a,i in T:
        if q>=a:r=i
    return r
HIT=.22
def band(v,t,x,y,u):
    """inset: an old rubber band, stretched and cracked"""
    R_=int(48*u)
    if R_<4:return
    cv2.circle(v,(x,y),R_+3,(20,10,14),-1);cv2.circle(v,(x,y),R_+1,(250,232,190),-1);cv2.circle(v,(x,y),R_-1,(34,72,62),-1)
    if u<.95:return
    s=2.5*math.sin(t*30)*(.4+.6*abs(math.sin(t*3)));L_=36
    for sg in(-1,1):
        P=np.array([(x-L_+i*L_*2/14,y+sg*(7-3*math.sin(math.pi*i/14))+s*math.sin(math.pi*i/14)) for i in range(15)],np.int32);cv2.polylines(v,[P],False,(70,34,14),8);cv2.polylines(v,[P],False,(206,146,82),5);cv2.polylines(v,[P-[0,1]],False,(244,204,142),1)
        for i in(3,5,7,8,10,12):px_,py_=P[i];cv2.line(v,(px_,py_-3),(px_+1,py_+2),(84,40,20),1)
    for sg in(-1,1):cv2.circle(v,(x+sg*(L_+1),y),11,(30,16,18),-1);cv2.circle(v,(x+sg*(L_+1),y),9,(150,164,170),-1);cv2.circle(v,(x+sg*(L_+1)-3,y-3),3,(240,246,246),-1)
# ------------------------------------------------ the CT
def _ax():
    d=D_['ax'];s=Sec.__new__(Sec);s.d=d;s.s=d['s'];y,x=np.mgrid[0:H,0:W];s.X=((x+.5-W/2)/s.s+d['c'][0])*1000;s.Y=(d['c'][1]-(y+.5-H/2)/s.s)*1000;s.cy=d['cy'];th=np.degrees(np.arctan2(s.Y-s.cy,s.X))%360;s.r=np.hypot(s.X,s.Y-s.cy);tt=np.arange(721)/2;ri=np.interp(th,tt,np.r_[d['rin'],d['rin'][0]]);ro=np.interp(th,tt,np.r_[d['rout'],d['rout'][0]]);rho=ri-s.r
    D=16.;p=prof(th,72.,168.);dd=D*p;a=3.*np.clip(np.cos(np.radians(th))+.3,0,1);S_=np.maximum(1.2+a*.4,dd+.4*(dd>.3));src=np.where(rho<62,62*(rho-S_)/np.maximum(62-S_,1),rho);push=src-rho;mid=8.*sm(rho/34.)*np.exp(-((s.Y-0)/62.)**2);sx=s.X-s.X/np.maximum(s.r,1)*push-mid;sy=s.Y-(s.Y-s.cy)/np.maximum(s.r,1)*push
    l=cv2.remap(d['lab'],((sx/1000-d['c'][0])*s.s+149.5).astype(np.float32),(259.5-(sy/1000-d['c'][1])*s.s).astype(np.float32),0);f=noise(H,W,.6,9);f2=noise(H,W,2.2,3);g=np.where(l==4,.50,np.where(l==5,.40,np.where(l==6,.48,np.where(l==7,.10,.13))));g=g+.028*f+.012*f2;ins=rho>0;v=np.where(ins,g,0.)
    cl_=ins&(rho<dd)&(rho>.8);v=np.where(cl_,.245+.018*f+.022*f2,v);out=s.r-ro;v=np.where(~ins&(out<0),.97-.06*(np.abs(-rho/(ro-ri)-.5)<.2),v);v=np.where((out>=0)&(out<7),np.where(out<2,.30,np.where(out<5.4,.16,.36))+.02*f,v)
    im=ramp(np.clip(v,0,.999),hx('05070b 10151c 1c242d 2b3540 3e4a57 56646f 6f7e88 8b9aa3 a8b5bc c6d0d5 e2e9ec ffffff'),.8);im[(np.arange(H)%3==0)]=tq(im[(np.arange(H)%3==0)]*.88);e=cl_&~(cv2.erode(cl_.astype(np.uint8),np.ones((3,3)))>0);return im,cl_,e,d
CTI,CTM,CTE,_=_ax();_cy,_cx=np.nonzero(CTM);_cn=max(cv2.findContours(CTM.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0]
def ct(t,k,out,mid):
    im=CTI.copy();sc=int(lp(60,440,k))
    if k<1:im[sc:]=(5,8,12);im[max(0,sc-3):sc]=(110,240,230)
    if out>0:n=max(2,int(len(_cn)*out));cv2.polylines(im,[_cn[:n]],out>=1,(60,34,4),4);cv2.polylines(im,[_cn[:n]],out>=1,(255,206,70) if int(t*5)%2 or out<1 else (255,240,170),2)
    if mid>0:
        for y in range(112,int(lp(112,408,mid)),9):im[y:y+5,149:151]=(90,230,210)
    return im
# ------------------------------------------------ surgery
TH_H=133.
def surgery(t,a,b):
    u=ss(t,a-.02,a+.22);dr=ss(t,a+.26,b-.10);D=lp(13,1.0,dr);im=SM.render(GAP,D,t,1. if D>2 else 0,min(1,dr*2.2));x0,y0=SM.at(TH_H,-1,'rout');x1,y1=SM.at(TH_H,1.5);x9,y9=SM.at(TH_H,-13,'rout')
    P=(int(x9),int(y9)),(int(x1),int(y1));cv2.line(im,*P,(22,48,38),17);cv2.line(im,*P,tuple(map(int,BGS[60,60])),13)
    xe,ye=SM.at(TH_H,2+D*.4);xs,ys=SM.at(TH_H,-46,'rout');k=u;xt,yt=lp(xs,xe,k),lp(ys,ye,k);dxn,dyn=(xe-xs),(ye-ys);l=math.hypot(dxn,dyn);nx,ny=-dyn/l,dxn/l
    for sg,col in((-1,(96,214,214)),(1,(120,58,30))):
        o=3.2*sg;Q=np.round(np.array([(xt+nx*o,yt+ny*o),(xt-dxn/l*60+nx*o,yt-dyn/l*60+ny*o),(xt-dxn/l*110+nx*o*5,yt-dyn/l*90+ny*o*5),(xt-dxn/l*190+nx*o*14,yt-dyn/l*150+ny*o*12)])).astype(np.int32);Q=np.array(bez(Q,24),np.int32)
        for w,cc in((8,(14,20,24)),(6,(196,214,214)),(3,col if k>.9 else (226,236,236))):cv2.polylines(im,[Q],False,cc,w)
        if k>.9:
            for i in range(6):
                q=((t*2.4+i/6)%1);j=int((1-q if sg<0 else q)*23);cv2.circle(im,tuple(map(int,Q[j])),1,(240,255,250) if sg<0 else (60,16,12),-1)
    return im,dr
def panels(t):
    """his day: three strips of the same face, morning, noon, evening"""
    c=C;v=np.zeros((VH,VW,3),np.uint8);K=[c['clr'],c['slp'],c['lost']]
    P=[dict(open=1.,smile=.6,brow=.3,gaze=(1.2*math.sin(t*1.5),0)),dict(open=.34+.16*math.sin(t*2.4),brow=-.4,pale=.15),dict(open=.92,brow=.9,mouth=.18,pale=.30,gaze=(4.2*math.sin(t*1.9),1.))]
    for i in range(3):
        on=t>=K[i];ac=on and (i==2 or t<K[i+1]);h0=(0,122,244)[i];h1=(122,244,480)[i] if i<2 else 480
        if i==2:h1=480
        im=bust(t+i,(BGM,BGN,BGD_)[i],dy=(0,int(6+3*math.sin(t*2.4)),0)[i],tint=((1.,1.,1.),(1.04,.94,.78),(.62,.68,1.0))[i],**P[i]);cy=(196,200,238)[i];f,q=view(im,150,cy,1.12);y0=int((cy-VH/2/1.12)*0);hh=h1-h0;mid=VH//2;a=mid-hh//2;s=f[a:a+hh]
        if not on:s=tq(s*.16+np.array([8,10,16]))
        elif not ac:s=tq(s*.55)
        v[h0:h1]=s;v[max(0,h0-2):h0+2]=(250,236,206) if i else v[max(0,h0-2):h0+2]
        x,y=30,h0+26
        if on:
            col=((255,220,90),(255,170,40),(236,236,250))[i];cv2.circle(v,(x,y),14,(30,14,20),-1);cv2.circle(v,(x,y),12,col,-1)
            if i==2:cv2.circle(v,(x+6,y-4),10,(20,24,54),-1)
            elif i==1 or i==0:
                for j in range(8):an=j*.785+t*.6;cv2.line(v,(int(x+16*math.cos(an)),int(y+16*math.sin(an))),(int(x+20*math.cos(an)),int(y+20*math.sin(an))),col,2)
        if ac and t-K[i]<.14:v[h0:h1]=tq(v[h0:h1].astype(int)+60)
    return v
def secgrow(t):
    """how deep the pool is, everywhere in the film"""
    c=C
    if t<c['slow']:return 0.
    if t<c['old']:return 3.2*((t-c['slow'])/(c['old']-c['slow']))**.6
    if t<c['week']:return lp(4.2,5.4,(t-c['old'])/(c['week']-c['old']))
    if t<c['full']+.25:return lp(5.4,GAP,(t-c['week'])/(c['full']+.25-c['week']))
    if t<c['lean']:return GAP
    return lp(GAP,13,ss(t,c['lean'],c['lean']+1.2))
def left(t):return max(0,1-secgrow(t)/GAP)
def wk(t):return 'WEEK 1' if t<C['old'] else 'WEEK 2' if t<C['week'] else 'WEEK 3' if t<(C['week']+C['full'])/2 else 'WEEK 4'
# ------------------------------------------------ the film
def frame(t):
    t=float(t)
    if t>=LOOP:t=0.
    if t<c['forgot']:
        i=seqi(HT,t);im=hookim(i,t);dx,dy=shake(t-HIT,5);z=keys(t,[(0,(160,216,1.62)),(HIT,(150,222,1.88)),(.7,(150,230,1.74)),(1.9,(146,250,1.50)),(c['forgot'],(150,262,1.40))]);v,q=viewL(im,z[0]+dx,z[1]+dy,z[2]);x,y=q(150,204);stars(v,x+4,y,t-HIT);LB(v,t,.05,c['forgot']-.04,'A MONTH AGO','HE HIT HIS HEAD',None,RED)
        if 0<=t-HIT<.05:v[:]=tq(v.astype(int)+90)
    elif t<c['so']:
        a=c['forgot'];u=(t-a)/(c['so']-a);im=KBG.copy();dust(im,t);n=u*4.3;k=int(min(3,n));im[96:104,60:240]=(110,66,34);im[96:98,60:240]=(206,150,90)
        page(im,150,190,min(4,k+2) if k<3 else 4,0,1.04);f=n-k
        if k<3 and f>.05:page(im,150-60*f-150*f*f,190-70*f+330*f*f,k+1,38*f+40*f*f,1.04+.25*f)
        elif k<3:page(im,150,190,k+1,0,1.04)
        for x in(110,190):cv2.circle(im,(x,106),7,(40,20,24),-1);cv2.circle(im,(x,106),5,(214,220,220),-1)
        v,q=view(im,150,232,1.14+.05*u);LB(v,t,a+.02,c['so']-.04,'EVERYONE FORGOT','',None,GOLD)
    elif t<c['age']:
        a=c['so'];k=c['keys'];i=seqi(((a,0),(a+.22,1),(a+.42,2),(a+.62,3),(k+.12,4),(k+.36,5),(k+.58,6)),t);im=FRG[i]['im'].copy();j=int(round(1.2*math.exp(-(t-k-.12)*9)*math.sin((t-k)*60))) if t>k+.12 else 0;kx,ky=FRG[6]['key'];z=keys(t,[(a,(150,292,1.12)),(k,(156,316,1.28)),(k+.5,(kx-26,ky-44,1.66)),(c['age'],(kx-26,ky-42,1.82))]);v,q=viewL(im,z[0],z[1]+j,z[2])
        for n in range(5):                                # cold air rolls out
            y=(n*97+t*46)%560-40;x=(n*61+20*math.sin(t+n))%270;m=((X_[:VH,:VW]-x)/70)**2+((Y_[:VH,:VW]-y)/16)**2;s=(m<1)&(RT[:VH,:VW]<.22*(1-m));v[s]=(236,250,252)
        LB(v,t,a+.03,c['age']-.04,'WHY ARE HIS KEYS','IN THE FRIDGE?',None,BLU,36)
    elif t<c['thin']:
        a=c['age'];s=c['shr'];g=c['gap'];k=ss(t,a+.18,a+.62)
        if t<a+.66:
            im=bust(t,KBG,open=.95,smile=.2);sc=1300/1500.;D0=cv2.warpAffine(SF.render(0,0),np.array([[sc,0,150-150*sc],[0,sc,260-260*sc-(.808-.765)*1300]],np.float32),(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);r=np.hypot(X_-150,(Y_-150)*.9);q_k=(RT[:H,:W]<k*2.4-r/170);im[q_k]=D0[q_k];v,q=view(im,*keys(t,[(a,(150,236,1.12)),(a+.66,(150,196,1.50))]))
        else:
            A=lp(1.,GAP,ss(t,s,g+.45));im=SF.render(A,0,t);z=keys(t,[(a+.66,(150,216,1.50)),(s,(150,216,1.62)),(g+.3,(112,186,2.1)),(c['thin'],(106,180,2.35))]);v,q=view(im,*z);ph=ss(t,s,s+.3)*(1-ss(t,g+.6,g+.9))
            if ph>.4:
                for th in(150,122,64,32):x0,y0=q(*SF.at(th,-9,'rout'));x1,y1=q(*SF.at(th,9));l=.55+.12*math.sin(t*9);arrow(v,lp(x0,x1,.55),lp(y0,y1,.55),(x1-x0)*l,(y1-y0)*l)
        gauge(v,t,ss(t,s,g+.45),'',g-.05);LB(v,t,a+.02,g-.04,'WITH AGE THE','BRAIN SHRINKS',None,GOLD);xy=q(*SF.at(136,3.2)) if t>g else None;LB(v,t,g,c['thin']-.04,'IT LEAVES A GAP','UNDER THE SKULL',xy,BLU)
    elif t<c['one']:
        a=c['thin'];r=c['rub'];S=SM if t<r else SN;im=S.render(GAP,0,t);P=S.veins(im,t,GAP,0,tw=.10+.5*max(0,math.sin((t-a)*5))*(t>r))
        if t<r:v,q=view(im,*keys(t,[(a,(150,204,1.14)),(r,(128,176,1.7))]));gauge(v,t,1.,'');x,y=q(*P[2][7]);LB(v,t,a+.03,r-.04,'THIN VEINS','STRETCH ACROSS',(x,y),BLU)
        else:v,q=view(im,*keys(t,[(r,(120,238,1.30)),(c['one'],(118,234,1.52))]));gauge(v,t,1.,'');band(v,t,208,300,ss(t,r+.15,r+.32));LB(v,t,r,c['one']-.04,'LIKE OLD','RUBBER BANDS',None,GOLD)
    elif t<c['leak']:
        a=c['one'];q0=t-a;i=seqi(((0,0),(.12,1),(.26,2),(.40,3),(.80,4)),q0);im=hookim(i,t);dx,dy=shake(q0-.34,6);v,q=viewL(im,150+dx,208+dy,lp(2.0,2.3,q0));x,y=q(150,204);stars(v,x+4,y,q0-.34);LB(v,t,a+.02,c['leak']-.04,'ONE SMALL KNOCK','',None,RED)
        if 0<=q0-.34<.05:v[:]=tq(v.astype(int)+90)
    elif t<c['feel']:
        a=c['leak'];s=c['slow'];r=c['room'];D=secgrow(t);S=SN if t<r else SM;im=S.render(GAP,D,t);b=ss(t,a+.22,a+.3)
        P=S.veins(im,t,GAP,D,tw=.6*math.exp(-(t-a)*3),torn=1 if t>a+.26 else None)
        if t>a+.26:drip(S,im,P[1],t-a-.26,D,GAP)
        x,y=P[1][6]
        if t<r:v,q=view(im,*keys(t,[(a,(150,225,1.3)),(a+.4,(x-10,y+16,2.2)),(s,(x-14,y+18,2.0)),(r,(x-24,y+22,1.75))]))
        else:v,q=view(im,*keys(t,[(r,(126,184,1.55)),(c['feel'],(132,196,1.36))]))
        if 0<=t-a-.26<.3:
            X1,Y1=q(x,y);R_=int(10+90*(t-a-.26));cv2.circle(v,(X1,Y1),R_,(60,10,16),4);cv2.circle(v,(X1,Y1),R_,(255,120,96),2)
        gauge(v,t,left(t),'WEEK 1');LB(v,t,a+.02,s-.04,'ONE CAN LEAK','',None,RED);LB(v,t,s,r-.04,"IT'S SLOW",'',None,GOLD);LB(v,t,r,c['feel']-.04,"AND THERE'S ROOM",'',None,GR)
    elif t<c['old']:
        a=c['feel'];i=8 if t<a+.42 else 9 if t<a+.86 else 8;im=hookim(i,t);v,q=viewL(im,*keys(t,[(a,(142,262,1.42)),(c['old'],(142,248,1.62))]));gauge(v,t,left(t),'WEEK 1');LB(v,t,a+.02,c['old']-.03,'SO HE FEELS','NOTHING',None,GR)
    elif t<c['week']:
        a=c['old'];w=c['wrap'];g=c['grow'];l=c['leaky'];m=c['more'];D=secgrow(t);im=SN.render(GAP,D,t,ss(t,w+.1,g-.25) if t>w else 0)
        if t>g+.1:SN.twigs(im,t,D,ss(t,g+.15,l+.1),ooze=1 if t>l-.1 else 0)
        x,y=SN.at(124,D*.5);x2,y2=SN.at(134,D*.4);v,q=view(im,*keys(t,[(a,(x+16,y+16,1.5)),(w,(x+4,y+10,1.7)),(g,(x+6,y+8,2.0)),(l,(x2+4,y2+4,2.9)),(m,(x2+10,y2+4,3.05)),(c['week'],(x+4,y+10,2.0))]))
        gauge(v,t,left(t),'WEEK 2');LB(v,t,a+.03,w-.04,'OLD BLOOD',"DOESN'T CLEAR",None,RED);LB(v,t,w,g-.04,'THE BODY WRAPS IT','IN A SKIN',None,GOLD);LB(v,t,g,l-.04,'THE SKIN GROWS','TINY VESSELS',None,RED);LB(v,t,l,m-.04,'AND THEY LEAK','',None,RED);LB(v,t,m,c['week']-.04,'A LITTLE MORE','COMES IN',None,RED)
    elif t<c['head']:
        a=c['week'];f=c['full'];l=c['lean'];D=secgrow(t);S=SM if t<l else SF;im=S.render(GAP,D,t,1.)
        if t<l:
            S.twigs(im,t,D,1.);j=int(round(math.sin(t*50)*2*math.exp(-(t-f-.25)*7))) if t>f+.25 else 0;v,q=view(im,*keys(t,[(a,(118,190,1.75)),(f,(128,200,1.45)),(l,(132,204,1.36))]));v=np.roll(v,j,1)
            for n in range(2):                             # the weeks fall past
                u=(t-a-.05-n*.46)/.62
                if 0<u<1:p=np.zeros((VH,VW,3),np.uint8);p[:]=1;page(p,212+20*u,130+400*u*u,3+n,-20-60*u,.52);k=(p!=1).any(-1);v[k]=p[k]
        else:
            v,q=view(im,*keys(t,[(l,(124,196,1.75)),(l+.7,(138,206,1.95)),(c['head'],(146,206,1.88))]));u=ss(t,l+.15,l+.5)
            if u>.5:
                for th in(122,146,170):x0,y0=q(*S.at(th,D*.75));x1,y1=q(*S.at(th,D+17+2*math.sin(t*9)));arrow(v,x0,y0,x1-x0,y1-y0)
                xa,ya=q(150,118);_,yb=q(150,300)
                for y in range(ya,yb,10):v[max(0,y):y+5,xa-1:xa+1]=(120,240,220)
        gauge(v,t,left(t),wk(t));LB(v,t,a+.03,f-.04,'WEEK AFTER WEEK','',None,GOLD);LB(v,t,f,l-.04,'THE GAP IS FULL','',None,RED);LB(v,t,l,c['head']-.04,'NOW IT LEANS','ON THE BRAIN',None,RED)
        if t>f+.2 and int(t*5)%2==0:edge(v,(214,44,50))
    elif t<c['clr']:
        a=c['head'];u=(t-a)/(c['clr']-a);b=abs(math.sin(t*4.6));im=bust(t,BGP,dy=4,open=.16+.10*b,pain=.5+.5*u,brow=-.4,pale=.1);v,q=view(im,*keys(t,[(a,(150,214,1.14)),(c['clr'],(150,190,1.42))]));x,y=q(118,112)
        for i in range(4):
            k=((t-a)*1.15+i/4)%1;R_=int(14+(70+70*u)*k);col=tuple(int(lp(p,s_,k)) for p,s_ in((255,120),(120,24),(84,34)))
            if RT[i,i]>-1 and k<.35+.65*u:cv2.ellipse(v,(x,y),(R_,R_),0,0,360,(50,6,14),5);cv2.ellipse(v,(x,y),(R_,R_),0,0,360,col,2)
        LB(v,t,a+.02,c['clr']-.04,'A HEADACHE THAT','KEEPS BUILDING',None,RED)
    elif t<c['fam']:
        v=panels(t);LB(v,t,c['clr']+.02,c['slp']-.04,'CLEAR','IN THE MORNING',None,GR,132);LB(v,t,c['slp'],c['lost']-.04,'SLEEPY','BY LUNCH',None,GOLD,254);LB(v,t,c['lost'],c['fam']-.04,'LOST','BY DINNER',None,RED,376)
    elif t<c['ask']:
        a=c['fam'];j=c['just'];r=c['arr'];i=(0,1,2,1)[int((t-a)*7)%4] if t<r-.05 else 0;im=FAM[i]['im'].copy();dust(im,t,(255,206,140));v,q=viewL(im,*keys(t,[(a,(176,206,1.22)),(r,(172,216,1.28)),(c['ask'],(174,222,1.34))]));LB(v,t,a+.02,j-.04,'HIS FAMILY SAYS','',None,GOLD)
        if t>j:
            B=card(v,t-j,"HE'S JUST",'GETTING OLD',40);cross(v,t-r,*B)
        if t>r:
            for n in range(7):
                u=ss(t,r+.25+n*.07,r+.33+n*.07);x=20+n*33;y=int(lp(330,318,u))
                if u>0:v[y+3:y+31,x+3:x+31]//=2;v[y:y+28,x:x+28]=(188,44,58);v[y+8:y+28,x+1:x+27]=(248,240,222);txt(v,(x+14,y+18),str(n+1),VT(32),(50,40,60),'mm')
        LB(v,t,r,c['ask']-.04,"OLD AGE DOESN'T",'COME IN A WEEK',None,RED,366)
    elif t<c['thn']:
        a=c['ask'];s=c['silly'];q0=t-a-.30;i=seqi(((-9,0),(.1,1),(.28,2),(.42,3),(.75,4),(1.0,5),(1.5,7)),q0);v,q=viewL(hookim(i,t),*keys(t,[(a,(148,240,1.45)),(c['thn'],(146,240,1.58))]));x,y=q(150,204);stars(v,x+4,y,q0-.36);v=perf(film(v),t);LB(v,t,a+.02,s-.04,'ASK ABOUT','A FALL',None,GOLD);LB(v,t,s,c['thn']-.04,'EVEN A SILLY ONE','',None,GOLD)
    elif t<c['scan']:
        a=c['thn'];im=TAB['im'].copy();dust(im,t);v,q=viewL(im,*keys(t,[(a,(150,250,1.14)),(c['scan'],(160,268,1.42))]));u=(t-a)*1.4%1;x=int(lp(-60,330,u));k=(np.abs(X_[:VH,:VW]-x+Y_[:VH,:VW]*.35-80)<9)&(RT[:VH,:VW]<.35);v[k]=tq(v[k]*.6+110);LB(v,t,a+.02,c['scan']-.04,'ASK ABOUT','BLOOD THINNERS',None,RED)
    elif t<c['wash']:
        a=c['scan'];s=c['today']-.34;p_=c['press']
        if t<s:
            i=min(3,int((t-a)/(s-a)*4));im=SCN[i]['im'].copy();v,q=viewL(im,*keys(t,[(a,(180,262,1.14)),(s,(180,240,1.40))]));LB(v,t,a+.02,s-.03,'SCAN HIS HEAD','',None,BLU)
        else:
            im=ct(t,ss(t,s,s+.30),ss(t,s+.36,s+.72),ss(t,p_,p_+.3));v,q=view(im,*keys(t,[(s,(150,262,1.16)),(s+.35,(150,262,1.16)),(p_,(132,254,1.42)),(c['wash'],(138,254,1.46))]));txt(v,(16,26),'CT HEAD',VT(32),(150,190,196),'lm');LB(v,t,s+.02,c['today']+.02,'SCAN HIS HEAD','TODAY',None,BLU);x,y=q(int(_cx.min()+13),int(_cy.mean()));LB(v,t,c['today']+.06,p_+.10,'DARK CRESCENT:','OLD BLOOD',(x,y),GOLD);LB(v,t,p_+.14,c['wash']-.03,"IF IT'S PRESSING",'ON THE BRAIN',None,RED)
    elif t<c['like']:
        a=c['wash'];b=c['like'];im,dr=surgery(t,a,b-.12);v,q=view(im,*keys(t,[(a,(118,196,1.36)),(b,(126,204,1.24))]));gauge(v,t,dr,'');LB(v,t,a+.02,b-.03,'A SURGEON CAN','WASH IT OUT',None,GR)
    else:
        a=c['like'];b=c['cup'];q0=t-b;i=seqi(((-9,10),(-.75,11),(.16,12)),q0);
        if q0>.62:i=seqi(((0,0),),q0)
        im=hookim(i,t);z=keys(t,[(a,(148,266,1.42)),(b,(150,256,1.58)),(b+.5,(168,220,1.72)),(LOOP,(160,216,1.62))]);v,q=viewL(im,*z);LB(v,t,a+.02,b-.04,'IT LOOKED JUST','LIKE DEMENTIA',None,GOLD,36);LB(v,t,b,LOOP-.03,'IT WAS A','CUPBOARD DOOR',None,RED)
        if t<b:
            g=1.
    return cuts(v,t,c,CK)
CK=['forgot','so','age','thin','rub','one','leak','room','feel','old','week','lean','head','clr','fam','ask','thn','scan',c['today']-.34,'wash','like']
if __name__=='__main__':main('cupboarddoor',frame,DUR,sys.argv)
