"""The mown lawn. The antibiotic fixed her throat, and cut down something that was guarding her."""
import sys;sys.path.insert(0,'/home/claude/px/vid/mownlawn')
from kit import *
import kit
from facepe_m import paint
AD='/home/claude/px/vid/mownlawn/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
KT=_l('kit');FC=_l('face');WL=_l('wall');WB=_l('womb');PR=_l('props');TW=_l('two')
C,DUR=cues('mownlawn',dict(tab=('the tablets',0,-.08),but=('but now she',0,-.06),some=('somewhere else',0,-.10),anti=('an antibiotic',0,-.10),every=('it goes',0,-.05),so=('so come',0,-.10),vag=('to the vagina',0,-.03),lawn=('think of',0,-.10),friend=('friendly',0,-.05),btw=('and in between',0,-.08),seeds=('a few seeds',0,-.04),plenty=('plenty of',0,-.10),then=('then the antibiotic',0,-.10),mow=('and mows',0,.18),ynot=('but yeast',0,-.12),drug=('the drug',0,-.04),now=('now it',0,-.06),buds=('it buds',0,-.03),thr=('and it grows',0,-.02),down=('down into',0,-.05),red=('the wall turns',0,-.06),thick=('and theres',0,-.08),smell=('with no',0,-.03),she=('shes afraid',0,-.12),no=('no thrush',0,-.04),usual=('thrush isnt',0,-.05),own=('this was',0,-.10),gone=('with the lawn',0,-.08),check=('check the',0,-.10),stays=('it stays',0,-.05),azol=('then an',0,-.10),cream=('as a cream',0,-.05),one=('or one',0,-.05),preg=('if shes',0,-.10),notab=('no tablet',0,-.05),only=('only the',0,-.08),seven=('for 7' if False else 'for seven',0,-.03),thro=('her throat',0,-.10),let=('now let',0,-.10),grow=('grow back',0,-.05)),tail=1.05)
c=C;LOOP=DUR-.40;BMx=np.tile(B8+.5,(66,38))[:H,:W];RN=np.random.default_rng(12).random((160,4));TOPY,BASEY=WL['top'],WL['base'];TEAL=(70,226,214);LIME=(110,214,70);CRM=(250,226,176)
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),(22,8,26),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def glow(im,x,y,r,col=(255,240,190),a=.7):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-x,Y_[s]-y)/r;k=BMx[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.45+np.array(col)*.55).astype(np.uint8)
def paste(im,s,x,y,al=1.):
    """fast unscaled paste, centre at x,y"""
    h,w=s.shape[:2];x0,y0=int(round(x-w/2)),int(round(y-h/2));a,b,e,f=max(0,y0),min(H,y0+h),max(0,x0),min(W,x0+w)
    if a>=b or e>=f:return
    q=s[a-y0:b-y0,e-x0:f-x0];k=q[...,3]>0
    if al<1:k=k&(BMx[a:b,e:f]<al)
    im[a:b,e:f][k]=q[...,:3][k]
def sp(im,s,x,y,sc=1.,rot=0,al=None):
    if abs(sc-1)<.01 and rot==0:paste(im,s,x,y,1. if al is None else al)
    elif -120<x<W+120 and -120<y<H+120:
        h,w=s.shape[:2];r=int(math.hypot(h,w)*sc/2)+2;q=np.zeros((2*r,2*r,3),np.uint8);A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=r-w/2;A[1,2]+=r-h/2;a=cv2.warpAffine(s,A,(2*r,2*r),flags=0);paste(im,a,x,y,1. if al is None else al)
def ball(r,pal,ol):
    n=2*int(r+2)+1;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);nz=np.sqrt(np.clip(1-(d/r)**2,0,1));v=.12+.80*np.clip((-.48*x-.60*y)/r+.64*nz,0,1);m=d<r+1;q=ramp(np.clip(v,0,.99),pal,.7);q[d>=r-.1]=ol;h_=np.hypot(x+r*.35,y+r*.4)<max(.8,r*.2);q[h_]=(255,255,255);return np.dstack([q,m*255]).astype(np.uint8)
BP=hx('04303c 0a5a66 149094 34c4bc 7ceade d0fff4');BD={r:ball(r,BP,(4,24,34)) for r in(2,3,4,5,7)}
BIGY=cv2.resize(TW['big'],(178,178),interpolation=0)
# ---------------------------------------------------------------- the wall and its lawn
SEED=WL['seed'];HY=WL['hyp'];_dt=cv2.distanceTransform((HY['t']>2).astype(np.uint8),cv2.DIST_L2,5);RMAP=_dt/_dt[262:].max()+.10*noise(H,W,6,9)*.5
_r=np.random.default_rng(21);BL=[]
for row,(n,dy,k) in enumerate(((34,-7,'b'),(30,-1,'f'),(24,6,'f'))):
    for i in range(n):
        x=(i+.5)*W/n+_r.uniform(-3,3)
        if row==2 and min(abs(x-q[0]) for q in SEED)<17:continue
        if row==1 and min(abs(x-q[0]) for q in SEED)<8:continue
        BL.append(dict(x=x,y=float(np.interp(x,np.arange(W),TOPY))+dy,k=k,n=int(_r.integers(2,5)) if row<2 else int(_r.integers(1,4)),a=_r.uniform(-.22,.22),p=_r.uniform(0,6),s=_r.uniform(.8,1.2),live=(i*7+row*3)%17==5,o=_r.random()))
def rodat(im,x,y,a,k,al=1.):paste(im,TW['rod'][k][int(round(math.degrees(a)/5))%72 if False else int(round((math.degrees(a)+180)/5))%72],x,y,al)
def lawn(im,t,row,g=1.,tc=None,keep=False):
    """g growth 0..1 (or function of blade); tc(x) = time the blade is cut"""
    ks=('b',) if row==0 else ('f',);hw=9.4
    for b in BL:
        if b['k'] not in ks:continue
        gg=g(b) if callable(g) else g;cut=None if tc is None or b['live'] else tc(b['x'])
        if cut is not None and t>=cut:
            q=t-cut
            if q>.95:continue
            for i in range(b['n']):
                h1=RN[int(b['p']*20+i*3)%150];x=b['x']+(h1[0]*150+30)*q;y=b['y']-12-19*i-(90+170*h1[1])*q+330*q*q;y=min(y,b['y']-3);rodat(im,x,y,-1.57+b['a']+q*(6+10*h1[2])*(1 if i%2 else -1),'f' if q<.16 else 'd',1 if q<.5 else 1-(q-.5)/.45)
            continue
        if gg<=0:continue
        x,y=b['x'],b['y']+8;a=-math.pi/2+b['a'];sw=.055*math.sin(t*2.1+b['x']*.035+b['p']*.2);dn=(1-gg)*b['n']*19
        for i in range(b['n']):
            a2=a+sw*(i+1)+b['a']*.25*i;x1=x+math.cos(a2)*19;y1=y+math.sin(a2)*19;yy=(y+y1)/2+dn
            if yy<b['y']+6:rodat(im,(x+x1)/2,yy,a2,b['k'])
            x,y=x1,y1
def seeds(im,t,bud=0.,sc=.8,al=None,z=1.):
    S_=TW['yst'];n=int(cl(bud)*8+max(0,min(1,bud-1))*6)
    for j,(x,y) in enumerate(SEED):sp(im,S_[min(n,14)],x+.6*math.sin(t*1.7+j),y+1.+.8*math.sin(t*2.3+j*2),sc*z,-14+9*(j%4),al)
def motes(im,t,n=22):
    for i in range(n):a,b,e,f=RN[(i*3)%150];x=int((a*W+t*7*(1+e))%W);y=int(90+b*160+4*math.sin(t+f*6));im[y,x:x+1+i%2]=(240,170,214)
def cells_(im,t,r=0.):
    for cx_,cy_,rx,ry in WL['ves']:
        for i in range(4):u=((t*(.35+.2*r)+i/4)%1)*2-1;x=int(cx_+u*rx*.84);y=int(cy_+2*math.sin(i*2+t));cv2.ellipse(im,(x,y),(4,3),0,0,360,(60,4,16),-1);cv2.ellipse(im,(x,y),(3,2),0,0,360,(226,56,56),-1)
def ground(t,red=0.):
    if red<=0:im=WL['im'].copy()
    elif red>=1.25:im=WL['red'].copy()
    else:im=WL['im'].copy();k=(RMAP<red*1.2-.10+.12*BMx)&(Y_>TOPY[None]-3);im[k]=WL['red'][k]
    motes(im,t);cells_(im,t,red);return im
def threads(im,t,g,tipglow=True):
    if g<=0:return
    T=HY['t'];k=T<=g;im[k]=HY['im'][k]
    if tipglow and g<1.1:z=k&(T>g-.035);im[z]=(255,255,255)
    for x,y,t0,s in HY['bud'][::2]:
        q=cl((g-t0)/.14)
        if q>0:sp(im,TW['yst'][0],x,y,s*.78*(.35+.65*q),(x*7)%90-45)
def _lump(r,s):
    n=2*int(r*1.35)+3;y,x=np.mgrid[0:n,0:n]-n//2;q=np.random.default_rng(s);a=np.arctan2(y,x);R=r*(1+.10*np.sin(a*3+s)+.07*np.sin(a*5+2*s)+.05*np.sin(a*8));d=np.hypot(x,y*1.12)/R;nz_=noise(n,n,1.6,s);v=.74-.34*(x*.5+y*.75)/r-.35*np.clip(d-.6,0,1)+.07*nz_;im=ramp(np.clip(v,0,.99),hx('80708e aa9aae ccc0c8 e6dedc f6f2ea fffdf6 ffffff'),.8);im[d>.93]=(92,74,104);m=d<1.03;return np.dstack([im,m*255]).astype(np.uint8)
LU=[_lump(r,s) for s,r in enumerate((6,8,10,12,14,9,11,7,13))]
_q=np.random.default_rng(5);CURD=[]
for i in range(150):
    u=i/150;x=_q.uniform(-6,W+6);hmax=16+34*(.5+.5*math.sin(x/33+1.2))+10*math.sin(x/14);CURD.append((x,float(np.interp(x,np.arange(W),TOPY))+7-hmax*u**1.1*_q.uniform(.75,1.05),int(_q.integers(9)),u))
def curd(im,t,g,off=0.):
    if g<=0:return
    for x,y,j,u in CURD:
        q=cl((g*1.12-u)/.10)
        if q>0:sp(im,LU[j],x+.7*math.sin(t*1.8+x),y+off-10*(1-q)+.6*math.sin(t*2+y),1. if q>=1 else .3+.7*q)
def mower(im,t,x):
    S_=PR['mow'];gx,gy=PR['mowg'][0];y=float(np.interp(cl(x,0,W-1),np.arange(W),TOPY))+7+1.3*math.sin(t*34);paste(im,S_[int(x/6)%12],x-gx+95,y-gy+90)
def hud(v,t,a,b,q=1.):
    """two bars: LAWN down, YEAST up"""
    x,w,h=12,246,60;y=int(lp(-74,22,q))
    if y<-60:return
    A=lambda s,e:slice(max(0,s),max(0,e));v[A(y+3,y+h+3),x+3:x+w+3]=(8,4,12);v[A(y-1,y+h+1),x-1:x+w+1]=(10,8,16);v[A(y,y+h),x:x+w]=(24,16,40);v[A(y,y+2),x:x+w]=(220,150,220)
    if y<2:return
    for j,(n,g,col,hi) in enumerate((('LAWN',a,(64,186,66),(190,250,140)),('YEAST',b,(238,206,150),(255,250,226)))):
        yy=y+5+j*27;txt(v,(x+8,yy+12),n,VT(32),hi,'lm')
        for i in range(13):
            x0=x+82+i*12;on=i<round(g*13);v[yy+3:yy+21,x0:x0+10]=col if on else (52,40,70);v[yy+3:yy+5,x0:x0+10]=hi if on else (74,60,94)
def redge(v,t):return edge(v,(236,40,60)) if int(t*5)%2==0 else v
# ---------------------------------------------------------------- people
_FC={}
FBG=np.zeros((H,W,3),np.uint8);_k0=KT['sit'][0];FBG[:]=cv2.resize(_k0['im'][20:200,8:112],(W,H),interpolation=0)
def face(t,eye=.95,smile=1.,worry=-.1,gaze=(0,0),dx=0,dy=0,bg=None):
    if (t*.43+.2)%1>.955:eye=.1
    key=(round(eye,1),round(smile,1),round(worry,1),round(gaze[0]*12),round(gaze[1]*12));f=FC['face']
    if key not in _FC:
        if len(_FC)>40:_FC.clear()
        _FC[key]=paint(f['im'],f['P'],f['face'],key[0],key[2],(key[3]/12,key[4]/12),1.,0.,key[1],0.,.15)
    im=(FBG if bg is None else bg).copy();put(im,_FC[key],f['m'],150+dx,262+dy+1.6*math.sin(t*2.1),1.);return im
def tick(im,x,y,k,s=1.):
    a,b,d=(x-16*s,y),(x-4*s,y+13*s),(x+20*s,y-17*s);P=lambda u,v,q:(int(lp(u[0],v[0],q)),int(lp(u[1],v[1],q)))
    for w,cc in((11,(6,44,40)),(7,(50,214,120)),(2,(210,255,220))):
        if k>0:cv2.line(im,P(a,b,0),P(a,b,cl(k*2.5)),cc,int(w))
        if k>.4:cv2.line(im,P(b,d,0),P(b,d,cl((k-.4)/.6)),cc,int(w))
def _four():
    """four healthy women, four scarves"""
    f=FC['face'];o=[]
    for i,(p,sm,dk) in enumerate((((0,1,2),1.,1.),((2,0,1),.7,.80),((0,2,1),.9,1.12),((2,1,0),1.,.62))):
        a=[]
        for e in(.95,.1):
            q=paint(f['im'],f['P'],f['face'],e,-.1,(.1*(i%2)-.05,0),1.,0.,sm,0.,.12).astype(float);sk=f['face'];r_=q[...,list(p)] if i else q
            if i==3:r_=np.stack([q[...,2]*.98,q[...,2]*.80,q[...,0]*.55],-1)
            r_[sk]=np.clip(q[sk]*np.array([1,.5+.5*dk,.45+.55*dk])*(.35+.65*dk),0,255);z=np.zeros((H,W,3),np.uint8);bgc=[(250,190,80),(70,190,180),(238,120,150),(120,110,200)][i];z[:]=bgc;kk=BMx<.35+.3*(Y_/H);z[kk]=tuple(int(u*.82) for u in bgc);z[f['m']]=np.clip(r_,0,255).astype(np.uint8)[f['m']];a.append(cv2.resize(z[75:332,25:275],(150,154),interpolation=cv2.INTER_AREA))
        o.append(a)
    return o
FOUR=_four()
def women(t,a):
    im=np.zeros((H,W,3),np.uint8);im[:]=WBG
    for i in range(4):
        q=ss(t,a-.05+.10*i,a+.12+.10*i)
        if q<=0:continue
        x0,y0=(i%2)*150,60+(i//2)*158;h=int(154*q);yy=y0+(154-h)//2;s=FOUR[i][1 if (t*.5+i*.27)%1>.95 else 0];im[yy:yy+h,x0+2:x0+148]=s[(154-h)//2:(154-h)//2+h,2:148]
        z=ss(t,a+.35+.12*i,a+.55+.12*i)
        if z>0:ring(im,(x0+122 if i%2==0 else x0+28),y0+24,17*z,(255,240,200),2);cv2.circle(im,((x0+122 if i%2==0 else x0+28),y0+24),int(16*z),(96,40,100),-1);sp(im,TW['yst'][0],(x0+122 if i%2==0 else x0+28),y0+26+math.sin(t*3+i),.72*z,12*i-20)
    return im
# ---------------------------------------------------------------- the bin
def binsc(t,q,held=False):
    """q seconds since the pack was let go"""
    B=PR['bin'];mx,my=B['mouth'];shut=q>.46;im=(B['shut'] if shut else B['im']).copy()
    if not shut:
        u=max(0,q)+.10 if not held else 0;y=118+lp(0,30,cl(q/.1)) *0+760*max(0,q)**2+90*max(0,q);i=int(cl(max(0,q)/.40)*9);x=lp(118,mx,cl(max(0,q)/.25));tmp=im.copy();s=PR['pack'][i];sp(tmp,s,x+(2*math.sin(t*9) if held else 0),y+(3*math.sin(t*7) if held else 0))
        if y>my-30:lim=B['front'];tmp[lim]=im[lim]
        k=(Y_>my+4)&(np.abs(X_-mx)>70);tmp[k]=im[k]
        if y<460:im=tmp
        glow(im,mx,my+6,60*(q>.28),(255,250,220),.35)
    hx_,hy=172+(60*ss(q,.12,.5) if not held else 2*math.sin(t*9)),110-(150*ss(q,.12,.5) if not held else -3*math.sin(t*7));paste(im,PR['hand'][0 if held else 1],hx_+35,hy);
    return im
def sitting(t,a,seqs):
    """seqs: [(t0,frame)]"""
    i=[f for u,f in seqs if t>=u][-1];im=KT['sit'][i]['im'].copy()
    for j in range(8):
        q,b,e,f=RN[j];x=int((q*W+t*9*(1+b))%W);y=int(20+e*330+6*math.sin(t+f*6));im[y,x:x+2]=(255,244,200)     # sunlit dust
    return im
# ---------------------------------------------------------------- the whole body, clothed, seen through
_b0,_bm,_=FC['body'];_g=(_b0@np.array([.3,.59,.11]))/255.;NBG=bgd('0a0620 160c34 241650 34226c',5,(150,250,130));GH=NBG.copy();_h=ramp(np.clip(_g*.75+.05,0,.99),hx('0c1038 141e5c 20368a 3458b4 5484d2 86b6ea c4e4fc'),.8);_fd=_bm&(BMx<np.clip((500-Y_)/60,0,1)*.90);GH[_fd]=_h[_fd];_e=_bm&~(cv2.erode(_bm.astype(np.uint8),np.ones((3,3)))>0)&(Y_<486);GH[_e]=(150,222,255)
OR=GH.copy()
for _n in('lungs','belly','air'):_i,_m=FC[_n];_m=_m&(Y_<424);OR[_m]=_i[_m]
_ys,_xs=np.nonzero(_bm&(Y_>60)&(Y_<470));_pp=np.random.default_rng(3).integers(0,len(_ys),170);BTG=[(_xs[i],_ys[i]) for i in _pp]
def bodysc(t):
    a,b=c['anti'],c['every'];im=OR.copy();dk=1-ss(t,b,b+.5);k=(BMx<.42*dk);im[k]=(GH[k]*.75).astype(np.uint8)
    for i in range(20):q,w,e,f=RN[i+40];im[int((w*H-t*16*(1+e))%H),int(q*W)]=(150,170,240)
    q=t-a
    if q<.62:
        y=lp(-40,118,cl(q/.42)**1.6);s=PR['tab'][min(9,int(q*18))];sp(im,s,150,y,lp(.62,.34,cl(q/.42)))if q<.42 else None
        if q>=.42:ring(im,150,120,8+120*(q-.42),TEAL,2)
    for i,(tx,ty) in enumerate(BTG):
        h=RN[i%160];s0=a+.40+.012*i*.6+.3*h[0];p1=(148+6*(h[1]-.5),120);p2=(146+10*(h[2]-.5),205);p3=(150+40*(h[3]-.5),290+30*(h[0]-.5));u=t-s0
        if u<=0:continue
        if u<.35:x,y=lp(p1[0],p2[0],u/.35),lp(p1[1],p2[1],u/.35)
        elif u<.8:x,y=lp(p2[0],p3[0],(u-.35)/.45),lp(p2[1],p3[1],(u-.35)/.45)
        else:w_=ss(t,max(s0+.8,b-.25+.35*h[1]),max(s0+.8,b-.25+.35*h[1])+.75);x=lp(p3[0],tx,w_)+2.5*math.sin(t*3+i);y=lp(p3[1],ty,w_)+2.5*math.cos(t*2.6+i)
        paste(im,BD[(2,3,3,4)[i%4]],x,y)
    return im
# ---------------------------------------------------------------- the opened canal
WBG=bgd('100624 1e0c3c 301858 462a78 5c3c92',7,(150,330,150));WI=WBG.copy();_w=WB['im'][...,3]>0;_s=np.roll(np.roll(_w,8,0),7,1)&~_w;WI[_s]=(WI[_s]*.45).astype(np.uint8);WI[_w]=WB['im'][_w][:,:3]
def canal(t,a):
    im=WI.copy();q=t-a
    for i in range(46):         # the drug arrives through the wall itself, from the blood
        h=RN[i+90];sd=1 if i%2 else -1;y=285+h[1]*225;u=cl((q-.15-.9*h[0])/1.0);x=150+sd*lp(64,22*h[2]+8,ss(u,0,1))+2.5*math.sin(t*3+i);y+=6*u+2*math.sin(t*2.6+i)
        if u>0:paste(im,BD[(3,4,5)[i%3]],x,y,min(1,u*4))
    return im
# ---------------------------------------------------------------- one rod, one yeast, the same drug
CBG=bgd('2a0c3c 48185c 6a2a7e 8e429a b466b2',11,(210,250,130))
def duel(t):
    a=c['ynot'];q=t-a;im=CBG.copy();hit=.42;bx,by=190+1.5*math.sin(t*2),232+2*math.sin(t*2.4);RO=TW['rodL'][0]
    if q<hit:sp(im,RO,68,214+2*math.sin(t*3),1.05)
    else:
        u=q-hit
        if u<1.0:
            for i in range(26):
                h=RN[i+20];an=math.radians(-62);w_=(h[0]-.5)*64;x=68+math.cos(an)*w_+(h[1]-.5)*30+(h[2]-.5)*230*u;y=214+math.sin(an)*w_-(h[3]*120)*u+260*u*u;rodat(im,x,y,h[2]*6+u*9*(h[1]-.5),'f' if i%2 and u<.4 else 'd',1 if u<.5 else 1-(u-.5)/.5)
        if u<.3:ring(im,68,214,30+200*u,TEAL,3)
    pul=0
    for i in range(46):
        h=RN[i+60];per=.95;u=((q+h[0]*per)%per)/per;n=int((q+h[0]*per)/per);tx,ty=(68,214) if (i%3==0 and q<hit+.1) else (bx,by);y0=60+h[1]*380;x0=-20
        an=math.atan2(ty-y0,tx-x0);R=1/math.sqrt((math.cos(an)/71)**2+(math.sin(an)/83)**2) if tx>100 else 26;ex,ey=tx-R*math.cos(an),ty-R*math.sin(an)
        if u<.55:w_=u/.55;x,y=lp(x0,ex,w_),lp(y0,ey,w_)
        else:w_=(u-.55)/.45;x,y=ex-150*w_*(.6+h[2]),ey+(150*(h[3]-.5)+(90 if y0>ty else -90))*w_;pul=max(pul,1-w_*5)
        paste(im,BD[(5,7,4)[i%3]],x,y)
        if .55<=u<.68 and tx>100:ring(im,ex,ey,4+70*(u-.55),(236,255,250),1)
    paste(im,BIGY,bx,by);return im
# ---------------------------------------------------------------- microscope
def scope(t,a):
    M_=TW['mic'];im=M_['im'].copy();g=.55+.5*ss(t,a-.1,a+.9);k=M_['tt']<g;im[k]=M_['ti'][k]
    for j,(x,y,t0,s) in enumerate(M_['bud']):
        q=cl((g-t0)/.15)
        if q>0:sp(im,TW['ystv'][min(3,int(q*3+.5*math.sin(j)))],x+math.sin(t*1.5+j),y+math.cos(t*1.3+j),s*(.4+.6*q)*1.05,(j*67)%360)
    d=np.hypot(X_-150,Y_-244);z=d>134;im[z]=(10,8,18);e=np.abs(d-137)<4;im[e]=np.where(((X_+Y_)[e]<380)[:,None],np.array([150,160,184]),np.array([54,58,84])).astype(np.uint8);return im
# ---------------------------------------------------------------- acid strip on the picnic cloth
def plate(im,x0,y0,x1,y1,col=(250,247,238),lo=(214,206,196)):im[y0+7:y1+7,x0+6:x1+6]=(im[y0+7:y1+7,x0+6:x1+6]*.45).astype(np.uint8);im[y0-2:y1+2,x0-2:x1+2]=(20,16,28);im[y0:y1,x0:x1]=np.where((BMx[y0:y1,x0:x1]>(Y_[y0:y1,x0:x1]-y0)/(y1-y0)*.6)[...,None],np.array(col),np.array(lo)).astype(np.uint8)
CHP=[('f2ca3c','fbe486'),('b2b83c','d6d878'),('5c9a4c','90c27c'),('2c6e84','5ca2b2')]
def acid(t):
    a,b=c['check'],c['stays'];im=TW['ging'].copy();plate(im,150,96,262,336);dn=ss(t,a-.05,a+.35);y1=int(lp(60,330,dn));plate(im,64,y1-300 if y1>300 else 0,104,y1)
    h_=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
    for i,(p,q) in enumerate(CHP):y=108+i*56;im[y-2:y+48,164:248]=(20,16,28);k=(BMx[y:y+46,166:246]<.55-(np.arange(46)/46*.5)[:,None])[...,None];im[y:y+46,166:246]=np.where(k,np.array(h_(q)),np.array(h_(p)))
    pad_y=y1-58;im[pad_y-2:pad_y+46,66:102]=(20,16,28);wet=ss(t,a+.45,a+1.1);k=(BMx[pad_y:pad_y+44,68:100]<wet)[...,None];im[pad_y:pad_y+44,68:100]=np.where(k,np.array(h_('f2ca3c')),np.array((236,226,190)));im[pad_y+4:pad_y+8,70:86]=(255,246,190)
    if t<a+1.0:                 # one drop wets the pad
        u=cl((t-a-.25)/.22);yy=lp(120,pad_y+18,u*u)
        if .0<u<1:cv2.ellipse(im,(84,int(yy)),(7,10),0,0,360,(40,70,90),-1);cv2.ellipse(im,(84,int(yy)),(5,8),0,0,360,(206,236,244),-1)
        if t>a+.47:ring(im,84,pad_y+20,10+70*(t-a-.47),(255,250,210),2)
    if t>b-.35:
        q=ss(t,b-.35,b-.05);x=int(lp(104,160,q));cv2.line(im,(104,pad_y+20),(x,int(lp(pad_y+20,131,q))),(20,16,28),7);cv2.line(im,(104,pad_y+20),(x,int(lp(pad_y+20,131,q))),(255,250,230),3)
    if t>b:ring(im,206,131,36+4*math.sin(t*9),(40,190,110),3);tick(im,206,132,ss(t,b,b+.25),1.)
    return im
# ---------------------------------------------------------------- treatment on the same cloth
SW=bez([(70,300),(120,250),(150,330),(190,300)],40)
def swirl(im,x0,y0,g):
    """a curl of cream coming out of the nozzle"""
    n=int(46*g);s=[]
    for i in range(n):u=i/46;a=u*11;R=25*(1-u)+4;s.append((x0-24+R*math.cos(a)*1.15,y0+34+R*math.sin(a)*.55-24*u))
    for x,y in s:paste(im,CRB,x,y)
CRB=ball(9,hx('9a94b4 c0bccc dedce2 f2f0ee fffefa ffffff'),(110,100,140))
def tubeon(im,x,y,sq,g):nx,ny=PR['noz'];swirl(im,x+nx-115,y+ny-85,g);sh=np.zeros((H,W),np.uint8);s=PR['tube'][min(2,int(sq*2.99))];m=s[...,3]>0;h,w=m.shape;x0,y0=int(x-w//2),int(y-h//2);a=np.zeros((H+400,W+400),bool);a[y0+208:y0+208+h,x0+206:x0+206+w]=m;a=a[200:200+H,200:200+W];im[a]=(im[a]*.5).astype(np.uint8);paste(im,s,x0+w//2,y0+h//2)
def tabdrop(im,q,x,y,sc=1.):
    if q<0:return
    h=0 if q>.2 else 150*(1-(q/.2)**2);b=0 if q<.2 else 12*abs(math.sin((q-.2)*13))*math.exp(-(q-.2)*8);k=((X_-x-7)/(56*sc))**2+((Y_-y-10)/(42*sc))**2<1;im[k]=(im[k]*.5).astype(np.uint8);sp(im,PR['tab'][5],x,y-h-b,sc)
def treat(t):
    im=TW['ging'].copy();a=c['azol'];q=ss(t,a-.05,a+.25);tubeon(im,lp(340,196,q),176,ss(t,c['cream']-.1,c['cream']+.2),ss(t,c['cream']-.15,c['one']+.1));tabdrop(im,t-c['one']+.12,206,318);return im
def days(t):
    im=TW['ging'].copy();a=c['only'];tubeon(im,196,146,ss(t,a,a+.3),.35+.65*ss(t,a,a+.8));s0=c['seven']-.25
    for i in range(7):
        x0=16+i*39 if False else 36+(i%4)*60+(30 if i>3 else 0);y0=236+(i//4)*62;on=t>s0+i*.10;plate(im,x0,y0,x0+48,y0+50,(74,196,110) if on else (246,241,226),(40,150,84) if on else (222,214,200));im[y0:y0+8,x0:x0+48]=(214,50,70);txt(im,(x0+25,y0+29),str(i+1),VT(48),(255,255,240) if on else (90,80,96),'mm')
    return im
def pregsc(t):
    im=KT['preg'][1 if (t*.6)%1>.94 else 0]['im'].copy();return im
# ================================================================ the film
def mowx(t):return lp(-70,390,(t-c['then']-.05)/(c['ynot']+.12-c['then']-.05))
def mowt(x):return c['then']+.05+(x+70-36)/460*(c['ynot']+.12-c['then']-.05)
def frame(t):
    t=float(t);v=None
    if t>=LOOP:
        im=binsc(t,0,True);return cuts(view(im,142,240,1.12)[0],t,C,[LOOP])
    if t<c['tab']:
        im=binsc(t,t+.03);dx,dy=shake(t-.30,5);e,f=shake(t-.44,8);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(142,240,1.12)),(.4,(140,262,1.18)),(c['tab'],(138,270,1.34))]),(dx+e,dy+f,0))]);LB(v,t,.04,c['tab']-.03,'SORE THROAT','GONE',None,GRN)
    elif t<c['but']:
        a=c['tab'];im=face(t,.9,.8,0.,(.05*math.sin(t*2),0));glow(im,154,326,46+4*math.sin(t*8),(150,255,170),.55);tick(im,154,326,ss(t,a+.25,a+.55),1.1);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['but'],(150,268,1.36))]));LB(v,t,a+.03,c['but']-.03,'THE TABLETS','WORKED',None,GRN)
    elif t<c['anti']:
        a=c['but'];b=c['some'];im=sitting(t,a,[(0,0),(a+.20,2),(a+.30,3),(a+.42,4),(a+.95,8),(b-.05,6),(b+.05,7),(b+.45,8),(b+.55,4),(b+.95,6),(b+1.05,7)]);v,p=view(im,*keys(t,[(a,(146,250,1.12)),(b,(150,240,1.24)),(b+.3,(150,200,1.52)),(c['anti'],(150,190,1.66))]));LB(v,t,a+.05,b-.03,'BUT NOW','SHE ITCHES',None,RED);LB(v,t,b,c['anti']-.03,'WHY DOES SHE ITCH','SOMEWHERE ELSE?',None,GOLD)
    elif t<c['so']:
        a,b=c['anti'],c['every'];im=bodysc(t);q=t-a
        if t<b:
            ring(im,145,158,20+2*math.sin(t*8),(255,214,90),2)
        v,p=view(im,*keys(t,[(a,(150,180,1.46)),(a+1.2,(150,216,1.36)),(b,(150,240,1.24)),(c['so'],(150,262,1.12))]));LB(v,t,a+.05,b-.03,"IT CAN'T AIM",'AT HER THROAT',p(145,180),GOLD);LB(v,t,b,c['so']-.03,'IT GOES','EVERYWHERE',None,GOLD)
    elif t<c['lawn']:
        a,b=c['so'],c['vag'];im=canal(t,a);
        if t>b:ring(im,150,392,30+26*(((t-b)*1.6)%1),(255,230,140),2)
        v,p=view(im,*keys(t,[(a,(150,130,1.5)),(b,(150,330,1.34)),(b+.6,(150,350,1.40)),(c['lawn'],(188,392,4.0))]));LB(v,t,a+.05,b-.04,'COME DOWN HERE','',None,GRN,24);LB(v,t,b,c['lawn']-.03,'THE VAGINA','',p(150,372) if t<c['lawn']-.35 else None,RED,40)
    elif c['plenty']<=t<c['then']:
        a=c['plenty'];im=women(t,a);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['then'],(150,240,1.15))]));LB(v,t,a+.05,c['then']-.03,'PLENTY OF HEALTHY','WOMEN CARRY THEM',None,GRN)
    elif t<c['ynot']:
        im=ground(t);mw=t>=c['then'];tc=mowt if mw else None;lawn(im,t,0,1.,tc);
        if mw:
            mx=mowx(t)
            for i in range(60):
                h=RN[i+50];u=(t*.8+h[0])%1;x=mx-40-h[1]*230-20*u;y=250-120*h[2]*(1-u)-10+4*math.sin(t*5+i)
                if x>-5:paste(im,BD[(2,3,4,5)[i%4]],x,y)
        seeds(im,t);lawn(im,t,1,1.,tc)
        if mw:mower(im,t,mx)
        if t<c['then']:
            a=c['lawn'];sx,sy=SEED[2]
            if t>c['seeds']:
                for j in(1,2,3):ring(im,SEED[j][0],SEED[j][1],17+2*math.sin(t*7+j),(255,240,190),2)
            v,p=view(im,*keys(t,[(a,(120,226,2.6)),(a+.55,(130,226,1.9)),(c['friend'],(140,236,1.5)),(c['friend']+.9,(150,262,1.12)),(c['btw'],(150,262,1.14)),(c['btw']+.55,(sx,sy-12,2.3)),(c['plenty'],(sx,sy-10,2.6))]));hud(v,t,1.,.10,ss(t,c['friend'],c['friend']+.2)*(1-ss(t,c['btw'],c['btw']+.2)));LB(v,t,a+.05,c['friend']-.04,'THINK OF','A LAWN',None,GRN);LB(v,t,c['friend'],c['btw']-.03,'FRIENDLY BACTERIA','COVER THE WALL',None,GRN);LB(v,t,c['btw']+.05,c['plenty']-.03,'IN BETWEEN,','SEEDS OF YEAST',p(sx,sy+8) if t>c['btw']+.6 else None,GOLD)
        else:
            a=c['then'];e=1.4*math.sin(t*50) if .3<t-a<2.6 else 0;v,p=view(im,*keys(t,[(a,(110,232,1.50)),(a+.5,(112,226,1.42)),(c['mow'],(160,232,1.34)),(c['ynot'],(178,240,1.24))]));u=cl((mowx(t)+30)/330);hud(v,t,lp(1.,.08,u),.10);LB(v,t,a+.05,c['mow']-.06,'THE ANTIBIOTIC','COMES THROUGH',None,GOLD);LB(v,t,c['mow']-.02,c['ynot']-.03,'AND MOWS','THE LAWN',None,RED)
    elif t<c['now']:
        a=c['ynot'];b=c['drug'];im=duel(t);dx,dy=shake(t-a-.42,6);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(140,244,1.12)),(b,(146,244,1.12)),(b+.4,(176,238,1.40)),(c['now'],(178,236,1.50))]),(dx,dy,0))]);LB(v,t,a+.05,b-.03,"YEAST ISN'T",'A BACTERIUM',None,GOLD);LB(v,t,b,c['now']-.03,"THE DRUG DOESN'T",'TOUCH IT',None,RED)
    elif t<c['she']:
        a,b,th,d,r,k,s=[c[q] for q in('now','buds','thr','down','red','thick','smell')];g=.50*ss(t,th-.05,d)+.55*ss(t,d,r+.2);g=g if t>th-.05 else 0;rd=1.3*ss(t,d+.5,r+1.0);cu=ss(t,k-.25,s+.3)
        im=ground(t,rd);lawn(im,t,0,1.,lambda x:0);bud=ss(t,b-.25,th)+ss(t,th-.1,d)
        threads(im,t,g);seeds(im,t,bud,z=1+.22*ss(t,b-.2,th));lawn(im,t,1,1.,lambda x:0);curd(im,t,cu)
        if r<t<k:                       # sore: heat rises off the wall
            for i in range(4):x=40+i*72;u=((t-r)*1.1+i*.27)%1;yy=int(300-60*u);pts=np.array([(x+5*math.sin(w_*.5+t*6),yy-w_*3) for w_ in range(9)],np.int32);cv2.polylines(im,[pts],False,(90,10,30),4);cv2.polylines(im,[pts],False,(255,150,96),2)
        sx,sy=SEED[2];v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.5,(150,262,1.14)),(b,(sx,sy-6,2.1)),(th,(sx,sy-10,2.3)),(th+.5,(140,240,1.4)),(d,(150,262,1.28)),(d+.5,(128,322,1.72)),(r,(132,326,1.66)),(k,(150,300,1.22)),(k+.6,(150,264,1.24)),(c['she'],(150,250,1.34))]));y_=lp(.10,.45,ss(t,b,d))+.55*ss(t,d,k+.4);hud(v,t,.08,y_)
        LB(v,t,a+.03,b-.03,'NOW IT HAS','SPACE',None,GOLD);LB(v,t,b,th-.03,'IT BUDS','',None,GOLD);LB(v,t,th,d-.03,'IT GROWS','THREADS',None,GOLD);LB(v,t,d,r-.03,'DOWN INTO','THE WALL',None,RED);LB(v,t,r,k-.03,'RED AND SORE','',None,RED);LB(v,t,k,s-.03,'THICK WHITE','DISCHARGE',None,GOLD);LB(v,t,s,c['she']-.03,'WITH NO SMELL','',None,GRN)
        if r<t<k:v=redge(v,t)
    elif t<c['own']:
        a,b=c['she'],c['no'];z=ss(t,b+.5,b+1.1);im=face(t,.95,lp(-.2,.6,z),lp(1.2,.1,z),(lp(-.25,.0,z)+.06*math.sin(t*3),-.02));q=1-.24*ss(t,a,b)*(1-ss(t,b,b+.3));im=(im*q).astype(np.uint8);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(b,(150,236,1.26)),(c['own'],(150,238,1.20))]));k=card(v,t-a-.12,'SOMEONE','GAVE IT TO HER',262) if t>a+.12 else None
        if k:cross(v,t-b-.04,*k)
        LB(v,t,c['usual'],c['own']-.03,'NOT USUALLY','FROM A PARTNER',None,GRN)
    elif t<c['gone']:
        a=c['own'];im=scope(t,a);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['gone'],(150,246,1.30))]));LB(v,t,a+.04,c['gone']-.03,'HER OWN YEAST','',None,GOLD)
    elif t<c['check']:
        a=c['gone'];im=ground(t,.55);g=1.05
        for b in BL:                    # dotted ghosts where the lawn stood
            if b['k']=='f':
                for i in range(b['n']):cv2.circle(im,(int(b['x']+b['a']*19*i),int(b['y']-6-19*i)),1,(150,240,130),-1) if (i+int(t*6+b['p']))%2 else None
        lawn(im,t,0,1.,lambda x:0);threads(im,t,g,False);seeds(im,t,2.);lawn(im,t,1,1.,lambda x:0);v,p=view(im,*keys(t,[(a,(150,250,1.36)),(c['check'],(150,262,1.14))]));hud(v,t,.08,1.);LB(v,t,a+.04,c['check']-.02,'WITH THE LAWN','GONE',None,RED)
    elif t<c['azol']:
        a,b=c['check'],c['stays'];im=acid(t);v,p=view(im,*keys(t,[(a,(150,250,1.30)),(a+.4,(150,258,1.12)),(b-.35,(152,246,1.14)),(b,(156,236,1.18)),(c['azol'],(158,232,1.22))]));LB(v,t,a+.04,b-.04,'CHECK THE','ACID LEVEL',None,GOLD);LB(v,t,b,c['azol']-.03,'IT STAYS','NORMAL',None,GRN)
    elif t<c['preg']:
        a,b,o=c['azol'],c['cream'],c['one'];im=treat(t);dx,dy=shake(t-o-.09,4);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(170,230,1.14)),(b,(146,216,1.20)),(o,(146,240,1.14)),(o+.3,(150,262,1.12)),(c['preg'],(152,264,1.17))]),(dx,dy,0))]);LB(v,t,a+.04,b-.03,'AN ANTIFUNGAL','',None,GRN);LB(v,t,b,o-.02,'AS A CREAM','',None,GRN);LB(v,t,o,c['preg']-.03,'OR ONE TABLET','',None,GRN)
    elif t<c['only']:
        a,b=c['preg'],c['notab'];im=pregsc(t);v,p=view(im,*keys(t,[(a,(160,260,1.12)),(b,(150,240,1.22)),(c['only'],(146,236,1.26))]))
        if t>b-.10:
            s=PR['tab'][5];q=ss(t,b-.10,b+.08);z=np.zeros((H,W,3),np.uint8);x0,y0,w_,h_=20,36,108,96;k=int(h_*q)//2;m=y0+h_//2;v[m-k+4:m+k+4,x0+4:x0+w_+4]=(12,8,16);v[m-k-2:m+k+2,x0-2:x0+w_+2]=(18,16,24);v[m-k:m+k,x0:x0+w_]=(150,226,214)
            if q>.9:
                h,w=s.shape[:2];ss_=cv2.resize(s,(104,104),interpolation=0);kk=ss_[4:100,:,3]>0;v[y0:y0+96,x0+2:x0+106][kk]=ss_[4:100][kk][:,:3];cross(v,t-b-.14,x0+8,y0+8,w_-16,h_-16)
        LB(v,t,a+.04,b-.03,"IF SHE'S PREGNANT",'',None,GOLD);LB(v,t,b,c['only']-.03,'NO TABLET','',None,RED)
    elif t<c['thro']:
        a=c['only'];im=days(t);v,p=view(im,*keys(t,[(a,(150,236,1.16)),(c['seven'],(150,250,1.12)),(c['thro'],(150,256,1.14))]));LB(v,t,a+.04,c['seven']-.02,'ONLY THE CREAM','',None,GRN);LB(v,t,c['seven'],c['thro']-.03,'FOR 7 DAYS','',None,GRN)
    elif t<c['let']:
        a=c['thro'];im=face(t,.95,.8,0.,(.08,-.02));glow(im,154,326,42,(150,255,170),.5);tick(im,154,326,ss(t,a+.05,a+.3),1.2);v,p=view(im,*keys(t,[(a,(150,256,1.30)),(c['let'],(150,246,1.16))]));LB(v,t,a+.04,c['let']-.03,'HER THROAT','GOT BETTER',None,GRN)
    else:
        a,b=c['let'],c['grow'];q=ss(t,a+.05,a+.85);im=ground(t,.9*(1-ss(t,a,a+.9)));G=lambda s:ss(t,a+.15+.45*s['o'],a+.75+.55*s['o']);lawn(im,t,0,G)
        if q<1:threads(im,t,1.05*(1-q),False);curd(im,t,.5*(1-ss(t,a,a+.5)))
        seeds(im,t,2*(1-q));lawn(im,t,1,G)
        for i in range(14):
            h=RN[i+30];u=((t-a)*.9+h[0])%1;x,y=int(h[1]*W),int(280-120*u);im[y-1:y+2,x]=(230,255,190);im[y,x-1:x+2]=(230,255,190)
        v,p=view(im,*keys(t,[(a,(150,262,1.34)),(b+.3,(150,250,1.14)),(LOOP,(150,246,1.24))]));hud(v,t,lp(.08,1.,ss(t,a+.1,b+.4)),lp(1.,.10,q));LB(v,t,a+.04,LOOP-.05,'NOW LET THE LAWN','GROW BACK',None,GRN)
    return cuts(v,t,C,CUTS)
CUTS=['tab','but','anti','so','lawn','plenty','then','ynot','now','she','own','gone','check','azol','preg','only','thro','let',LOOP]
if __name__=='__main__':main('mownlawn',frame,DUR,sys.argv)
