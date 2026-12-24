"""places and pieces for the yellow water"""
import sys;sys.path[:0]=['/home/claude/px/vid/yellowwater','/home/claude/px']
from kit import *
from kit import _b
from facepe import paint
import lpw as LP
from comp import comp
import os;os.chdir('/home/claude/px')
A_='/home/claude/px/vid/yellowwater/a/';_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
X,Y=X_,Y_;BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];BV=BB[:VH,:VW];L=(20,3,10)
n1,n2,n4,n9,n26=noise(H,W,1,8),noise(H,W,2,3),noise(H,W,4,5),noise(H,W,9,4),noise(H,W,26,2)
RN=np.random.default_rng(8).random((400,8));YE=(246,206,60);SKYB=(70,150,235);MINT=(60,214,180)
rp=lambda v,p,d=.8:ramp(np.clip(v,0,.99),hx(p) if isinstance(p,str) else p,d).astype(np.uint8)
def shadow(im,m,x,y,sc=1.,rot=0.,dx=7,dy=7,k=.5,al=.8):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x+dx-w/2;A[1,2]+=y+dy-h/2;q=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;q&=BB<al;im[q]=(im[q]*k).astype(np.uint8)
def cell(im,x,y,r,a,fl,pal=((70,8,18),(190,34,40),(232,74,64),(255,160,140))):
    if not(-14<x<im.shape[1]+14 and -14<y<im.shape[0]+14):return
    c=(int(x),int(y));R_=(max(2,int(r)),max(2,int(r*fl)));g=math.degrees(a);cv2.ellipse(im,c,(R_[0]+1,R_[1]+1),g,0,360,L,-1);cv2.ellipse(im,c,R_,g,0,360,pal[1],-1);cv2.ellipse(im,(c[0]-1,c[1]-1),(max(1,R_[0]-2),max(1,R_[1]-2)),g,0,360,pal[2],-1);cv2.ellipse(im,c,(max(1,int(R_[0]*.45)),max(1,int(R_[1]*.42))),g,0,360,pal[0] if fl<.6 else pal[1],-1);im[max(0,min(im.shape[0]-1,c[1]-R_[1]//2-1)),max(0,min(im.shape[1]-1,c[0]-2))]=(255,214,200)
# ------------------------------------------------------------ clock faces and the ruler of hours
def face(im,x,y,r,hr,glow=0.,num=True):
    """wall clock; hr = hours on the dial"""
    x,y=int(x),int(y);d=np.hypot(X-x,Y-y) if im.shape[0]==H else None
    cv2.circle(im,(x,y),int(r),(20,14,28),-1);cv2.circle(im,(x,y),int(r)-1,(250,246,234),-1);cv2.circle(im,(x,y),int(r*.90),(226,220,208),1)
    f=VT(48) if r>90 else VT(32)
    for i in range(12):
        a=i*math.pi/6;s,c=math.sin(a),math.cos(a);q=i%3==0;l=.80 if q else .86;cv2.line(im,(int(x+r*.95*s),int(y-r*.95*c)),(int(x+r*l*s),int(y-r*l*c)),(30,24,44),(4 if r>90 else 2) if q else (2 if r>90 else 1))
        if num and r>90:txt(im,(int(x+r*.66*s),int(y-r*.66*c)),str(12 if i==0 else i),f,(30,24,44),'mm')
    for a,l,w in((hr/12*2*math.pi,.50,r*.09),((hr%1)*2*math.pi,.76,r*.055)):
        p=(int(x+r*l*math.sin(a)),int(y-r*l*math.cos(a)));b=(int(x-r*.12*math.sin(a)),int(y+r*.12*math.cos(a)));cv2.line(im,b,p,(20,14,28),max(2,int(w)+1))
        if r>90:cv2.line(im,b,p,(70,60,96),max(1,int(w)-3))
    cv2.circle(im,(x,y),max(2,int(r*.07)),(206,60,52),-1);cv2.circle(im,(x,y),max(2,int(r*.07)),(20,14,28),1)
def ruler(v,t,h,t0=-9,six=0.,twelve=0.,y=20):
    """hours since the headache, 0 to 18; gold stretch 0-6, mark at 12"""
    y=int(lp(-60,y,ss(t,t0,t0+.18)));x,w,hh=9,252,46
    if y<0:return
    v[y+3:y+hh+3,x+3:x+w+3]=(6,6,12);v[y-1:y+hh+1,x-1:x+w+1]=(126,134,160);v[y:y+hh,x:x+w]=(16,20,36);txt(v,(x+7,y+4),'HOURS SINCE THE HEADACHE',SK,(178,190,214));X0,X1=x+10,x+188;px=lambda q:int(lp(X0,X1,q/18));yb=y+24
    v[yb-3:yb+4,X0:X1+1]=(44,50,78);g=(px(0),px(6));v[yb-3:yb+4,g[0]:g[1]]=(228,170,44) if six>0 else (112,92,52)
    if six>0:v[yb-6:yb+7,g[0]-1:g[1]+1][[0,-1]]=(255,232,150)
    e=px(cl(h,0,18));v[yb-1:yb+2,X0:e+1]=(255,255,255)
    for q in range(0,19,3):v[yb+4:yb+(9 if q%6==0 else 7),px(q)]=(190,200,222)
    for q in(0,6,12):c=(255,220,110) if (q==6 and six>0) or (q==12 and twelve>0) else (190,200,222);txt(v,(px(q)+1,yb+9),str(q),SK,c,'ma')
    if twelve>0:
        a=px(12);v[yb-9:yb+4,a-1:a+1]=(255,220,110);cv2.fillPoly(v,[np.array([(a,yb-9),(a+12,yb-6),(a,yb-2)],np.int32)],(255,220,110))
    cv2.circle(v,(e,yb),6,(10,10,20),-1);cv2.circle(v,(e,yb),4,(255,84,72),-1);v[yb-2,e-2]=(255,230,220);txt(v,(x+w-6,y+hh//2+1),f'{int(h+.02)}H',VT(32),(255,246,226),'rm')
# ------------------------------------------------------------ dining room
DN=_l('din');CKX,CKY=[float(q) for q in DN['ck']];CKR=DN['ckr'];PX_,PY_=[float(q) for q in DN['c']];TBY=int(DN['ty'])+8
_mc={}
def mixl(o,key,**w):
    k=(key,)+tuple(round(x*16) for x in w.values())
    if k not in _mc:
        if len(_mc)>70:_mc.pop(next(iter(_mc)))
        _mc[k]=np.clip(sum(o[a].astype(np.float32)*(round(b*16)/16) for a,b in w.items() if b>0),0,255).astype(np.uint8)
    return _mc[k]
def _shards():
    a,m=DN['plate'][3];ys,xs=np.nonzero(m);r=np.random.default_rng(6);s=np.stack([r.choice(xs,17),r.choice(ys,17)],1);D=np.argmin(((np.stack([xs,ys],1)[:,None]-s[None])**2).sum(-1),1);o=[]
    for i in range(17):
        k=D==i
        if k.sum()<10:continue
        x0,x1,y0,y1=xs[k].min(),xs[k].max()+1,ys[k].min(),ys[k].max()+1;n=int(max(x1-x0,y1-y0)*1.5)+4;q=np.zeros((n,n,3),np.uint8);z=np.zeros((n,n),bool);ox,oy=(n-(x1-x0))//2,(n-(y1-y0))//2;q[ys[k]-y0+oy,xs[k]-x0+ox]=a[ys[k],xs[k]];z[ys[k]-y0+oy,xs[k]-x0+ox]=True;e=z&~(cv2.erode(z.astype(np.uint8),np.ones((3,3)))>0);q[e]=(q[e]*.35+np.array([30,40,80])*.4).astype(np.uint8);o.append((q,z,(x0+x1)/2-65,(y0+y1)/2-65))
    return o
SHD=_shards();HIT=.32
def shards(im,q):
    for i,(a,m,ox,oy) in enumerate(SHD):
        r=RN[i+20];vx=ox*4+(r[0]-.5)*230;vy=-110-210*r[1];g=1150;fl=TBY+4+20*r[2];y0=TBY-4+oy*.4;x0=PX_+ox;tl=(-vy+math.sqrt(vy*vy+2*g*max(2,fl-y0)))/g
        if q<tl:x,y=x0+vx*q,y0+vy*q+.5*g*q*q;rt=q*(r[3]-.5)*1000
        else:p=q-tl;v2=70+50*r[4];t2=2*v2/g;x=x0+vx*tl+vx*.25*min(p,t2);y=fl-(max(0,v2*p-.5*g*p*p) if p<t2 else 0);rt=tl*(r[3]-.5)*1000+min(p,t2)*260
        x=26+abs(x-26) if x<26 else x;x=276-abs(x-276) if x>276 else x
        if q>tl:shadow(im,m,x,y,.9,rt,3,4,.6)
        put(im,a,m,x,y,.95,rt)
    if 0<q<.5:
        for i in range(30):
            r=RN[i+60];vx=(r[0]-.5)*400;vy=-120-300*r[1];x,y=PX_+vx*q,TBY+vy*q+560*q*q
            if y<TBY+12 and q<.18+.35*r[2]:cv2.circle(im,(int(x),int(y)),1+(r[3]>.6),(250,250,255) if i%3 else (110,160,220),-1)
def dining(t,q,hr=4.,dark=0.,pain=0.,her=True):
    """q = seconds since the plate slipped (negative: still held)"""
    if not her:o,key=DN['empty'],'e'
    elif q<.02:i=int(t*1.6)%2;o,key=DN['hold'][i],'h%d'%i
    elif q<.10:o,key=DN['go'][0],'g0'
    elif q<.20:o,key=DN['go'][1],'g1'
    else:i=(0,1,2,1)[int(q*3.2)%4];o,key=DN['grab'][i],'r%d'%i
    im=mixl(o,key,d=1-dark*.9,n=dark,l=dark*.9).copy();face(im,CKX,CKY,CKR,hr)
    if pain>0:                                            # the ache: slow rings at the back of the head
        for j in range(3):p=(t*.9+j/3)%1;r=int(16+46*p);z=(np.abs(np.hypot((X-126),(Y-128)*1.05)-r)<2.2)&(Y<215)&(BB<pain*(1-p)*1.2);im[z]=(255,74,66)
    if q<=0:put(im,*DN['plate'][0],PX_,PY_-2+(.8*math.sin(t*3)))
    elif q<HIT:k=q/HIT;put(im,*DN['plate'][min(7,int(k*5))],PX_+6*k,lp(PY_,TBY-6,k*k))
    else:shards(im,q-HIT)
    for i in range(12):x,y=int((RN[i,0]*W+t*5*(RN[i,2]-.3))%W),int((RN[i,1]*400+t*6)%400);im[y,x]=np.minimum(255,im[y,x].astype(int)+60)
    return im
# ------------------------------------------------------------ ward
WR=_l('ward')
def ward(t,st,hr,night=1.,o=None):
    if st=='up':i=(0,0,1,1)[int(t*1.3)%4];d=WR['up'][i]
    elif st=='call':i=0;d=WR['call'][0]
    else:i=int(o);d=WR['dz'][i]
    im=mixl(d,st+str(i),d=max(1-night,.10 if st=='up' else .16),w=(1-night)*.8,n=night,l=night*1.05).copy();s=d['sky']
    if s.any():
        v=lp(.62,.16,night)+.30*(Y/200.)*(1-night*.4)+.04*n26;c=rp(v,'0a1030 141e4c 24306c 3c5292 5e84c0 8cb8e0 c0e0f2 eaf6fc');im[s]=c[s]
        if night>.4:
            for k in range(40):
                x,y=int(RN[k,0]*150),int(RN[k,1]*120)
                if s[y,x] and RN[k,2]<night:im[y,x]=(240,240,255) if (t*2+k)%5>1 else (150,160,210)
            z=s&(Y>120-26*np.floor(np.abs(np.sin(np.floor(X/17)*2.3))*4)/4);im[z]=(14,16,40);wl=z&((X%5)<2)&((Y%7)<3)&(np.sin(np.floor(X/5)*3.7+np.floor(Y/7)*5.1)>.35);im[wl]=(250,206,110)
    x,y=d['ck'];face(im,x,y,d['ckr'],hr,num=False);return im
# ------------------------------------------------------------ her face, close
FA=_l('face');_fc={}
def bgf(seed,pal,gx,gy,gr=80):return bgd(pal,seed,(gx,gy,gr)).astype(np.uint8)
MNT=bgf(7,'061418 0c262a 143e42 205c5e 327e7a 529e94 84c0b2 bcdece',60,110,90);NGT=bgf(6,'060a18 0c1430 142250 1e3872 305896 5482b8 88aed6',230,100,90)
def bigface(t,bg,o=.95,worry=.2,smile=0.,gaze=(0,0),i=0,blink=True,dy=0.,rot_=0.,dark=0.):
    if blink and (t%2.6)>2.46 and o>.4:o=.05
    k=(i,round(o,1),round(worry,1),round(smile,1),round(gaze[0]/.08),round(gaze[1]/.08))
    if k not in _fc:
        f=FA[i]
        if len(_fc)>80:_fc.pop(next(iter(_fc)))
        _fc[k]=paint(f['im'],f['P'],f['face'],max(.05,k[1]),k[2],(k[4]*.08,k[5]*.08),1.,0.,k[3],0.,.15,0.)
    a,m=_fc[k],FA[i]['m'];im=bg.copy();y=8+dy+1.6*math.sin(t*2);R_=cv2.getRotationMatrix2D((150,430),rot_,1.);R_[1,2]+=y;q=cv2.warpAffine(a,R_,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);mm=cv2.warpAffine(m.astype(np.uint8),R_,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;e=(cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0);im[e]=(8,16,16);im[mm]=q[mm]
    if dark>0:im=(im*(1-dark)).astype(np.uint8)
    return im
# ------------------------------------------------------------ her head turned to glass, brain tipping up to show its base
TI=_l('tilt');BASE=_l('base');MID=_l('mid');CLO=_l('close');FLD=np.load(A_+'field.npy').astype(np.float32)
XB=bgd('0a0616 160c2a 26143e 3c1e54 58306c',4,(150,250,110)).astype(np.uint8)
def _ghost(d):
    g=(d['im']@np.array([.3,.59,.11]))/255.;m=d['m'];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);v=ramp(np.clip(g*.85,0,.99),hx('06221a 0c3a2a 145440 1e7258 32946e 5cb890 9cdcbc'),.8).astype(np.uint8);v[e]=(150,250,206);return v,m
GH=[_ghost(x['g']) for x in TI if x['g'] is not None]
def tilt(t,k,gl=1.):
    i=int(round(cl(k)*11));d=TI[i];im=XB.copy();g=gl*(1-ss(k,.12,.42))
    if g>0 and i<len(GH):a,m=GH[i];z=m&(BB<.62*g);im[z]=a[z]
    e=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;im[e]=(10,8,26);im[d['m']]=d['im'][d['m']]
    if g>0 and i<len(GH):a,m=GH[i];z=m&(BB<.08*g);im[z]=a[z]
    return im
def fd(P):i=np.clip(((.1-P[...,2])/.2*200),0,199).astype(np.float32);j=np.clip((P[...,0]+.1)/.2*200,0,199).astype(np.float32);return cv2.remap(FLD,j,i,cv2.INTER_LINEAR)
for d in CLO:
    yy_,xx_=np.nonzero(d['kind']==2);cx_,cy_=xx_.mean(),yy_.mean();j_=np.argmax((xx_-cx_)*.62+(yy_-cy_)*.78);d['cen']=(cx_,cy_);d['tip']=(cx_+(xx_[j_]-cx_)*.74,cy_+(yy_[j_]-cy_)*.74)
for d in [BASE,MID]+CLO:
    sc_=300/d['view']['s']/.135;d['D']=fd(d['P'])+(.0022*n9+.0010*n4)*sc_*.8;d['g']=(d['im']@np.array([.3,.59,.11]))/255.;e=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;q=XB.copy();q[e]=(10,8,26);q[d['m']]=d['im'][d['m']];d['bg']=q
BLD=hx('22030a 4a0812 780e1a a61a20 cc3230 ea5a48 ff947a ffd0ba')
def film_(d,f,t,k=.74):
    im=d['bg'].copy()
    if f<=0:return im
    D=d['D'];z=d['m']&(D<f);ed=z&~(cv2.erode(z.astype(np.uint8),np.ones((3,3)))>0)&(BB<.7)&d['m'];v=.10+.72*d['g']+.045*n4+.05*np.sin(n9*2.2+t*2.2+D*160);r=ramp(np.clip(v,0,.99),BLD,.8);a=np.where(d['kind']>0,.34,np.clip(k+.14-3.6*D,.40,.88))[...,None];im[z]=(im*(1-a)+r*a)[z].astype(np.uint8);im[ed]=(255,120,96);return im
def puff(im,t,x,y,dirs,pw=1.,n=34,R_=90,s=1.):
    for i in range(n):
        r=RN[i+100];p=(t*1.9+r[0])%1;a=dirs[0]+(r[1]-.5)*dirs[1];l=R_*p**.7*(.5+.7*r[2])*pw*(.75+.25*math.sin(t*8));cell(im,x+l*math.cos(a),y+l*math.sin(a)+10*p*p,(7.5-3*p)*s,t*4*(r[3]-.5)+i,.45+.5*abs(math.sin(i+t*3)))
def sac(t,b_=None,f=0.):
    """close on the bulge; it swells with every beat, then splits at its tip"""
    b=.5+.5*math.sin(t*7.4)
    if b_ is None or b_<0:u=b if b_ is None else 1.;d=CLO[int(round(u*3))];im=d['bg'].copy()
    else:d=CLO[max(0,3-int(b_/.10))];im=film_(d,f,t)
    x,y=d['tip']
    if b_ is not None and b_>-.45:
        q=cl((b_+.45)/.45);w=int(3+9*ss(q,.5,1)) if b_<0 else 13;P=np.array([(x-w,y-w*.9),(x-w*.2,y-w*.35),(x+w*.1,y-w*.9),(x+w*.55,y),(x+w*.9,y+w*.7),(x+w*.1,y+w*.45),(x-w*.35,y+w*.9),(x-w*.5,y+w*.1)],np.int32);cv2.polylines(im,[P],True,(255,206,180),3);cv2.fillPoly(im,[P],(60,4,14))
    if b_ is not None and b_>=0:puff(im,t,x,y,(.75,2.2),min(1,b_*5),40,130,1.15)
    return im,(x,y),d
# ------------------------------------------------------------ the section: water round the brain and down the back
CP=np.load(A_+'creep.npz');SRC=tuple(CP['src']);LG=LP.LG;HR=LP.HR;TOP=52
_im,_ys,_xs,_ed,_q=LP.cst('L',0,0);SB=LP.BASE[:].copy();SB[:HR]=_im
AY,AX,AE=np.concatenate([_ys,LP.RY]),np.concatenate([_xs,LP.RX]),np.concatenate([_ed,LP.RD])
_cd=np.full(LG['im'].shape[:2],1e9,np.float32);_cd[:HR]=np.where(CP['f'],CP['D'],1e9);_low=np.zeros(_cd.shape,bool);_low[HR:]=True;_base=np.median(_cd[HR-3:HR][_cd[HR-3:HR]<1e8]);_yy=np.mgrid[0:_cd.shape[0],0:_cd.shape[1]][0];_cd[_low]=(_base+(_yy-HR))[_low];AD=_cd[AY,AX]
_nz=cv2.resize(noise(128,128,5,4).astype(np.float32),(256,256));_nz/=_nz.std()
WAT=hx('08224e 0e469a 1a72c8 38a8ee 86dcff e2fbff');RDW=hx('3a0410 72101c a81c28 d63a38 f47060 ffc0ac');YLW=hx('5a3c04 96700c c89c18 eec634 fce474 fffac8')
PADT=np.zeros((TOP,LG['im'].shape[1],3),np.uint8);PADT[:]=(9,20,30)
def section(t,red=None,dens=1.,yel=0.,flow=9.,y0=0,y1=1200):
    """red: how far (px along the water) the blood has crept; dens 0..1 how thick it still is; yel 0..1 yellow. returns rows y0..y1 with TOP rows of dark above"""
    im=SB[y0:y1].copy();k=(AY>=y0)&(AY<y1);ys,xs,ed,D=AY[k],AX[k],AE[k],AD[k];fl=t*flow
    a=LP._n1[((ys-fl).astype(np.int32))&255,xs&255];b=LP._n2[((ys-fl*1.7).astype(np.int32))&255,((xs*1.3+t*5).astype(np.int32))&255];v=.50+.13*a+.10*b-.20*ed+.16*(b>2.3);z=(B8+.5)[ys&7,xs&7];i=np.clip((np.clip(v,0,.999)*6+(z-.5)*.8).astype(int),0,5);c=WAT[i]
    if yel>0:q=z<cl(yel*1.05);c=np.where(q[:,None],YLW[i],c)
    if red is not None and red>0:
        w=_nz[((ys-fl*1.3).astype(np.int32))&255,((xs+t*4).astype(np.int32))&255];e=np.clip((red-D+14*w)/26,0,1)*np.where(D<1e8,1,0);p=np.clip(dens*(1.05-.0006*D)+(.34*w)*(1-abs(2*dens-1)),0,1)*e;q=z<p;c=np.where(q[:,None],RDW[np.clip(i,0,5)],c)
    im[ys-y0,xs]=c
    if y0==0:im=np.concatenate([PADT,im])
    return im
def camS(im,cx,cy,z):
    """camera on the padded section: y in section pixels"""
    v,p=LP.cam(im,cx,cy+TOP,z);return v,(lambda x,y:p(x,y+TOP))
def berry(im,t,burst_=None):
    """the artery with its bulge, drawn in the water under the brain"""
    x,y=int(SRC[0]),int(SRC[1])+TOP;b=.5+.5*math.sin(t*7.4)
    P=np.round(bez([(x+7,y+4),(x+6,y-3),(x+3,y-6),(x+19,y-5)],16)).astype(np.int32);cv2.polylines(im,[P],False,L,5);cv2.polylines(im,[P],False,(196,42,48),3);cv2.polylines(im,[P-[0,1]],False,(250,130,110),1);_b(im,x-1,y+1,3.6+.5*b,hx('5a0a14 a81e26 e04840 fc8c74 ffe0d0'),L)
# ------------------------------------------------------------ the scan on its screen
CT=_l('ct')
def _mon():
    im=rp(.30+.10*n26+.03*n1+.20*np.exp(-((X-60)**2+(Y-60)**2)/16000),'070a14 0e1426 18203a 242e52 34426e 4a5c8c');a=(10,66,290,452);cv2.rectangle(im,(a[0]+6,a[1]+8),(a[2]+6,a[3]+8),(4,5,10),-1)
    v=.52-.0012*(Y-60)-.0006*X+.03*n1;z=(X>=a[0])&(X<=a[2])&(Y>=a[1])&(Y<=a[3]);im[z]=rp(v,'141826 262c40 3c4460 565f80 767f9e 9aa3be c8cedf')[z];cv2.rectangle(im,a[:2],a[2:],(8,8,16),2);cv2.rectangle(im,(a[0]+10,a[1]+10),(a[2]-10,a[3]-16),(4,5,9),-1);cv2.rectangle(im,(a[0]+10,a[1]+10),(a[2]-10,a[3]-16),(150,160,190),1);cv2.circle(im,(272,444),3,(80,240,170),-1);im[453:]=rp(.34+.04*n2-.0012*(Y-453),'0a0c16 141a2c 222a44 343e60 4a5680')[453:];cv2.rectangle(im,(120,453),(180,470),(40,46,68),-1);return im
MON=_mon();SCX,SCY,SCS=128,252,.80
def _ctc(a):
    im=MON.copy();b=cv2.resize(a[92:432],None,fx=SCS,fy=SCS,interpolation=cv2.INTER_NEAREST);h,w=b.shape[:2];y,x=SCY-h//2,SCX-w//2;x0,x1=max(0,22-x),min(w,250-x);s=im[y:y+h,x+x0:x+x1];q=b[:,x0:x1];k=q.sum(-1)>70;s[k]=q[k]
    return im
CTI=[_ctc(a) for a in CT['lv']];STX,STY=SCX,int(SCY+(CT['c'][1]-262)*SCS)
_wv=np.clip(1-(np.arange(210)/209.),0,.99)[:,None]*np.ones((1,14));_WD=ramp(_wv,hx('0a0e16 1c2430 303c4a 4a5866 6a7a88 90a0ac b8c6ce dce6ea ffffff'),.6).astype(np.uint8)
def wedge(v,t,lv,t0=-9):
    """how white the blood is on the scan, on the glass at the right"""
    x=int(lp(290,238,ss(t,t0,t0+.18)));y=96
    if x>270:return
    x1=min(VW,x+26);v[y-14:y+226,x-1:x1]=(126,134,160);v[y-13:y+225,x:x1]=(16,20,36);n=min(14,VW-x-6)
    if n>0:v[y:y+210,x+6:x+6+n]=_WD[:,:n]
    q=int(y+209-209*lp(.05,.95,cl(lv)));P=np.array([(x+5,q),(x-9,q-8),(x-9,q+8)],np.int32);cv2.fillPoly(v,[P],(255,220,110));cv2.polylines(v,[P],True,(20,12,20),1);v[q-1:q+2,x+5:x+21]=(255,84,72)
def scan(t,lv,draw=1.):
    """lv 0..1 how white the blood is; draw: the picture builds from the top"""
    i=int(round(cl(lv)*15));im=CTI[i].copy();yy=int(lp(84,434,cl(draw)))
    if draw<1:im[yy:434,22:250]=(5,7,12);im[yy:yy+2,22:250]=(120,230,255)
    else:y=int(84+(t*120)%350);im[y:y+1,22:250]=np.minimum(255,im[y:y+1,22:250].astype(int)+22)
    return im
# ------------------------------------------------------------ in the water: red cells break, the water turns yellow
CE=_l('cell')
def _wat(p,s):
    v=.44+.10*n26+.05*n9+.16*np.exp(-((X-70)**2+(Y-40)**2)/22000)-.10*(Y/H);return rp(v,p,.9)
WB,WY=_wat('06183a 0c2f66 165596 2c84c4 62b8e6 b0e4fa',0),_wat('4a2c02 7a5406 ac820e d8ae1e f4d44c fff0a4',0)
_sr=np.random.default_rng(5);STR=[(bez([(x,-10),(x+_sr.uniform(-60,60),170),(x+_sr.uniform(-80,80),350),(x+_sr.uniform(-90,90),535)],40),_sr.uniform(.4,1)) for x in range(-20,330,38)]
RC=[]
while len(RC)<30:
    q=(_sr.uniform(8,292),_sr.uniform(20,505))
    if all(math.hypot(q[0]-a[0],q[1]-a[1])>46 for a in RC):RC.append(q)
    elif _sr.random()<.004:break
RC=np.array(RC);RO=np.argsort(np.argsort(np.hypot(RC[:,0]-150,RC[:,1]-230)+_sr.uniform(-60,60,len(RC))))/len(RC)
_rd=[np.hypot(X-x,(Y-y)*1.05)+9*n9+4*n4 for x,y in RC]
def water(t,q,t0=0.):
    """q seconds on the breaking clock: cell i goes at RO[i]*2.2; the yellow spreads from each one"""
    im=WB.copy();yl=np.zeros((H,W),bool)
    for i,d in enumerate(_rd):
        r=(q-RO[i]*2.5-.22)*105
        if r>0:yl|=(d+26*BB<r)
    im[yl]=WY[yl]
    for i in range(6):x=(i*62+t*6)%360-30;z=(np.abs(X-x-(Y*.25)+18*np.sin(Y/90+i))<7)&(BB<.20);im[z]=np.minimum(255,im[z].astype(int)+34)
    for P,a in STR:
        z=np.round(P+np.stack([2.5*np.sin(t*1.1+P[:,1]/70),0*P[:,1]],1)).astype(np.int32);cv2.polylines(im,[z],False,(30,60,100),3);cv2.polylines(im,[z],False,(196,214,226),1)
    for i,(x0,y0) in enumerate(RC):
        x,y=x0+5*math.sin(t*.9+i),y0+4*math.sin(t*1.2+i*2)-q*3;u=q-RO[i]*2.5;s=1.0+.25*RN[i,5]
        if u<-.5:a,m=CE['whole'][int(t*3*(1 if i%2 else -1)+i*5)%12];rt=i*40+t*20
        else:
            k=int(cl((u+.5)/.5,0,.99)*4) if u<0 else 4+min(3,int(u/.10));a,m=CE['pop'][k];rt=i*50.;x+=1.5*math.sin(t*50)*(-.25<u<0)
        if u>2.9:continue
        shadow(im,m,x,y,s,rt,5,6,.7,.5);put(im,a,m,x,y,s,rt,al=1-ss(u,1.7,2.8))
        if 0<u<.8:                                         # what was inside spills out
            for j in range(14):r=RN[(i*14+j)%400];a_=r[0]*6.28;l=(10+46*r[1])*u**.6;z=(int(x+l*math.cos(a_)),int(y+l*math.sin(a_)));cv2.circle(im,z,2 if r[2]>.5 else 1,(214,40,44) if u<.28 else (255,214,70),-1)
    return im
# ------------------------------------------------------------ two tubes in front of white paper
def _tub():
    im=rp(.74+.03*n26+.02*n2-.0004*(Y-100)-.0004*X,'5a6480 7c88a4 a0acc2 c2ccda dce4ec f0f4f6 fcfcfa');im[404:]=rp(.42+.04*np.sin(Y*1.1+n4)+.04*n2,'10202c 1c3646 2c5064 427084 6494a4 94bcc6')[404:];im[404:406]=(12,20,30);z=(Y>=406)&(Y<412);im[z]=(im[z]*.7).astype(np.uint8);return im
TB=_tub()
def tubes(t,y2,drops=0.):
    im=TB.copy();cv2.rectangle(im,(30,330),(270,350),(12,20,30),-1);cv2.rectangle(im,(32,332),(268,348),(74,124,140),-1);cv2.rectangle(im,(32,332),(268,335),(150,206,214),-1);cv2.rectangle(im,(30,388),(270,404),(12,20,30),-1);cv2.rectangle(im,(32,390),(268,404),(58,100,116),-1)
    for x in(34,256):cv2.rectangle(im,(x,346),(x+10,392),(12,20,30),-1);cv2.rectangle(im,(x+2,346),(x+8,392),(74,124,140),-1)
    for cx,yel,dy in((92,0,0),(208,1,int(-340*(1-y2)))):
        x0,x1,ya,yb=cx-30,cx+30,110+dy,392+dy;R=30.;u=(X-cx)/R;bot=yb-R*(1-np.sqrt(np.clip(1-u*u,0,1)));ins=(np.abs(u)<1)&(Y>ya)&(Y<bot);w=np.sqrt(np.clip(1-u*u,0,1));sh=np.roll(np.roll(ins,9,1),6,0)&~ins&(Y<404);im[sh]=(im[sh]*.72).astype(np.uint8);im[ins]=rp(.52+.26*w-.10*u,'56607c 8a96b0 b8c4d6 dce6ee f6fafc')[ins]
        lev=ya+88+1.6*np.sin(X*.12+t*4);l=ins&(Y>lev)&(np.abs(u)<.88);v=.44+.36*w-.20*u+.03*n2;im[l]=rp(v,'6a4604 a67c0c d8ac1c f4d03c fce87c fff8c4' if yel else '6a9cb8 98c2d6 bedeea dcf0f6 f2fafc ffffff')[l];s=ins&(np.abs(u)<.88)&((u/.88)**2+((Y-lev)/5)**2<1);im[s]=(255,242,160) if yel else (244,252,255)
        for i in range(6):p=(t*.35+RN[i+cx%7,0])%1;x,y=int(cx-18+36*RN[i,1]),int(lp(yb-24,ya+96,p));cv2.circle(im,(x,y),2,(255,250,206) if yel else (255,255,255),1) if y>4 else 0
        g=ins&(np.abs(u+.60)<.07)&(Y<yb-30)&(Y>ya+22);im[g]=(255,255,255);e=(cv2.dilate(ins.astype(np.uint8),np.ones((5,5)))>0)&~ins;im[e]=(20,24,42)
        if yb>20:c=((150,104,20),(222,172,48),(255,226,130)) if yel else ((30,84,130),(70,150,210),(180,226,250));cv2.rectangle(im,(x0-5,ya-14),(x1+5,ya+16),(20,24,42),-1);cv2.rectangle(im,(x0-3,ya-12),(x1+3,ya+14),c[1],-1);cv2.rectangle(im,(x0-3,ya-12),(x0+4,ya+14),c[2],-1);cv2.rectangle(im,(x1-5,ya-12),(x1+3,ya+14),c[0],-1)
    txt(im,(92,78),'CLEAR',VT(32),(40,60,90),'mm')
    if y2>.9:txt(im,(208,78),'YELLOW',VT(32),(130,86,6),'mm')
    return im
# ------------------------------------------------------------ dye in the arteries
def _ang():
    d=BASE;im=np.zeros((H,W,3),np.uint8);im[:]=(4,6,12);g=d['g'];b=d['m'];im[b]=rp(.02+.26*g,'04060c 0a0f1c 131b30 1e2a46 2c3c60 40547e')[b];k=d['kind']>0;w=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[w&~k]=(60,84,120);im[k]=rp(.30+.80*g,'3a5a80 6e94b8 a4c8e0 d2ecf8 ffffff')[k];s=d['kind']==2;im[s]=rp(.35+.7*g,'8a5a10 d89a20 ffd450 fff2b0 ffffff')[s];return im,(float(np.nonzero(s)[1].mean()),float(np.nonzero(s)[0].mean()))
ANG,ASC=_ang()
def angio(t,k):
    """dye runs in from below"""
    im=ANG.copy();d=BASE;z=(d['kind']>0)&(np.hypot(X-ASC[0],Y-ASC[1]-40)>k*330+10*BB);im[z]=rp(.02+.3*d['g'],'04060c 101a30 24365a')[z];return im
