import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from kit import *
import kit,artery as AR
HERE='/home/claude/px/vid/sofastairs/';_b=kit._b
C,DUR=cues('sofastairs',dict(sofa=('he sits on',0,-.10),gone=('and its gone',0,-.05),so=('so was',0,-.06),watch=('watch his',0,-.08),needs=('it needs',0,-.05),gets=('and it gets',0,-.05),even=('even through',0,-.06),years=('where years',0,-.05),gap=('a narrow gap',0,-.04),now=('now he',0,-.07),fast=('the heart beats',0,-.07),asks=('it asks',0,-.06),
  healthy=('a healthy',0,-.08),wide=('would open',0,-.05),cant=('this one cant',0,-.06),hungry=('so the muscle',0,-.07),feels=('he feels',0,-.08),chest=('in the chest',0,0.),jaw=('the jaw',0,-.04),arm=('the arm',0,-.12),sits=('he sits the',0,-.08),slows=('the heart slows',0,-.07),same=('and the same',0,-.07),enough=('is enough',0,-.05),five=('within about',0,-.08),fine=('hes fine',0,-.05),
  wife=('he tells',0,-.02),pulled=('he pulled',0,-.06),but=('but it comes',0,-.05),effort=('comes with',0,0.),fades=('and it fades',0,-.07),angina=('thats angina',0,-.08),test=('get his',0,-.07),ever=('and if',0,-.08),orr=('or rest',0,-.06),plaque=('the plaque may',0,-.08),crack=('cracked',0,-.10),clot=('with a clot',0,0.),call=('call an',0,-.07),didnt=('the sofa didnt',0,-.08),only=('it only',0,-.05),more=('for more',0,0.)),tail=1.0)
c=C;A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
BUST,HURT,DROP,SIT,GO,CLIMB,TALK,LIE=[A(n) for n in('bust','hurt','drop','sit','go','climb','talk','lie')];WIFE=A('wife');HR=A('heart')
CYN=(50,150,220);TL=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_
# ------------------------------------------------ clocks: heart beats, blood
_T=np.arange(0,DUR+2,.01)
def bps(t):K=[(0,1.1),(c['now'],1.1),(c['fast'],1.5),(c['fast']+.5,2.6),(c['sits']+.3,2.6),(c['slows'],2.4),(c['same'],1.15),(c['ever'],1.1),(c['only'],1.1),(DUR,1.8)];return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
_B=np.cumsum([bps(x) for x in _T])*.01;PHB=lambda t:float(np.interp(t,_T,_B))
SPD=85.;TRV=lambda t:t*SPD
# ------------------------------------------------ the score
def score(t):
    N=[(0,4),(c['now'],4),(c['now']+.8,6.2),(c['asks'],7.5),(c['asks']+.55,11),(c['sits']+.4,11),(c['slows']+.6,6.5),(c['same'],4.4),(c['same']+.3,4),(c['but']+.30,4),(c['but']+.36,11),(c['fades']+.05,11),(c['fades']+.6,4),(c['only']+.9,4),(DUR,9)]
    G=[(0,4),(c['now'],4),(c['fast']+.5,5),(c['sits']+.5,5),(c['same'],4),(c['but']+.30,4),(c['but']+.36,5),(c['fades'],5),(c['fades']+.4,4),(c['orr']-.6,4),(c['orr'],3),(c['crack'],2.6),(c['clot']+.8,1),(c['didnt']-.03,1),(c['didnt'],4),(c['only']+1,4),(DUR,5)]
    f=lambda K:float(np.interp(t,[a for a,_ in K],[b for _,b in K]));n,g=f(N),f(G)
    if c['healthy']<=t<c['cant']:g=lp(5,11,ss(t,c['wide'],c['wide']+.45))
    return n,g
def bars(v,t,y=26,t0=None):
    n,g=score(t);u=1. if t0 is None else ss(t,t0,t0+.2)
    if u<=0:return
    y=int(lp(-70,y,u));h=62;x0,w=14,242;ni,gi=int(round(n)),int(round(g));bad=ni-gi>=2;Y0=max(0,y)
    if y<-20:return
    v[max(0,y+3):y+h+3,x0+3:x0+w+3]=(6,6,10);v[max(0,y-2):y+h+2,x0-2:x0+w+2]=(18,16,24);v[Y0:y+h,x0:x0+w]=(8,20,28);col=(255,74,88) if bad else (70,240,170);v[Y0:max(0,y+2),x0:x0+w]=col
    for j,(s,k,cc) in enumerate((('NEEDS',ni,(255,190,70)),('GETS',gi,col))):
        yy=y+5+j*28;txt(v,(x0+7,yy-3),s,VT(32),cc)
        for i in range(12):
            x=x0+82+i*13;a,b=max(0,yy+3),yy+23
            if i<k:v[a:b,x:x+10]=cc;v[a:a+3,x:x+10]=tuple(min(255,q+80) for q in cc);v[b-3:b,x:x+10]=tuple(int(q*.6) for q in cc)
            elif j and i<ni:
                f=int(t*6)%2;v[a:b,x:x+10]=(120,20,34) if f else (52,14,24);v[a+2:b-2,x+2:x+8]=(60,10,20) if f else (14,10,18)
            else:v[a:b,x:x+10]=(22,42,52)
# ------------------------------------------------ helpers
def glow(im,x,y,r,k,col=(255,40,50)):
    if k<=0:return
    f=np.exp(-((X-x)**2+(Y-y)**2)/(2.*r*r))*k;q=TL*.9<f;im[q]=np.clip(im[q]*.52+np.array(col)*.55,0,255).astype(np.uint8)
def rings(im,x,y,q,n=3,col=(255,90,90)):
    for i in range(n):
        r=(q-i*.12)*190
        if 3<r<120:cv2.circle(im,(int(x),int(y)),int(r),(80,6,20),4);cv2.circle(im,(int(x),int(y)),int(r),col,2)
def arrow(v,x,y,dx,dy,s=1.,col=(255,226,110)):
    P=np.array([(0,-3),(11,-3),(11,-9),(23,0),(11,9),(11,3),(0,3)],float)*s;a=math.atan2(dy,dx);P=[np.round(P@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+[x,y]).astype(np.int32)];cv2.fillPoly(v,P,col);cv2.polylines(v,P,True,(30,14,10),2)
def clock(im,d,mn,hot=0.):
    x,y=[int(round(q)) for q in d['pts']['clock']];r=27
    for q,cc in((r+5,(20,6,10)),(r+4,(176,120,44)),(r+2,(246,214,130)),(r+1,(110,66,24)),(r,(250,244,226))):cv2.circle(im,(x,y),q,cc,-1)
    if hot>0:cv2.ellipse(im,(x,y),(r-2,r-2),-90,0,int(30*hot),(255,196,90),-1)
    for i in range(12):a=i*math.pi/6;l=5 if i%3 else 8;cv2.line(im,(int(x+math.sin(a)*(r-3)),int(y-math.cos(a)*(r-3))),(int(x+math.sin(a)*(r-l)),int(y-math.cos(a)*(r-l))),(40,24,30),1 if i%3 else 2)
    for a,l,w_,cc in((mn/60*.5236+4*.5236,13,3,(30,18,30)),(mn/60*6.2832,21,2,(206,40,50))):cv2.line(im,(x,y),(int(x+math.sin(a)*l),int(y-math.cos(a)*l)),cc,w_)
    cv2.circle(im,(x,y),2,(30,18,30),-1)
def bigclock(v,x,y,r,mn):
    for q,cc in((r+11,(20,6,10)),(r+9,(130,78,26)),(r+7,(246,214,130)),(r+4,(196,140,54)),(r+1,(80,44,20)),(r,(250,244,226))):cv2.circle(v,(x,y),q,cc,-1)
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);a=(np.arctan2(xx-x,-(yy-y))%(2*np.pi));k=(d<r-14)&(a<mn/60*2*np.pi);v[k]=(255,190,70);k=(d<r)&((xx-x)+(yy-y)>r*.75)&(BM[:VH,:VW]<.4);v[k]=(v[k]*.86).astype(np.uint8)
    for i in range(60):
        g=i*math.pi/30;l=11 if i%15==0 else 8 if i%5==0 else 3;cv2.line(v,(int(round(x+math.sin(g)*(r-3))),int(round(y-math.cos(g)*(r-3)))),(int(round(x+math.sin(g)*(r-3-l))),int(round(y-math.cos(g)*(r-3-l)))),(40,24,30),3 if i%5==0 else 1)
    for g,l,w_,cc in((mn/720*6.2832+4*.5236,r*.48,7,(30,18,30)),(mn/60*6.2832,r*.78,4,(206,40,50))):
        for o,c2,ww in((3,None,w_),(0,cc,w_)):
            e=(int(round(x+math.sin(g)*l))+o,int(round(y-math.cos(g)*l))+o)
            cv2.line(v,(x+o,y+o),e,(176,166,150) if c2 is None else c2,ww)
    cv2.circle(v,(x,y),6,(30,18,30),-1);cv2.circle(v,(x-1,y-1),2,(250,230,190),-1)
def motes(im,t,n=16,seed=2,col=(255,232,170)):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform(0,W)+9*math.sin(t*.7+i)+t*r.uniform(-8,8))%W;y=(r.uniform(40,440)-t*r.uniform(3,10))%440
        if math.sin(t*2+i*1.7)>-.3:im[int(y),int(x)]=col
def room(d,t,mn=2.,hot=0.):im=d['im'].copy();clock(im,d,mn,hot);motes(im,t);return im
_ct=A_t=pickle.load(open('/home/claude/px/vid/rvspray/a/torso.pkl','rb'))['cage']
def _backd():
    im=bgd('0a0a1c 121230 1a1c48 262c62 344080',5,(150,250,120)).astype(np.uint8);a,m=_ct['im'],_ct['m'];q=im.copy();g=(a@np.array([.3,.59,.11]));t=np.clip(g[...,None]/255*np.array([90,120,190])+np.array([8,10,30]),0,255).astype(np.uint8)
    put(q,t,m,150-(160-150)*2.1,262+(260-246)*2.1,2.1);k=np.tile(B8+.5,(66,38))[:H,:W]<.72;im[k]=q[k];return im
BACK=_backd()
_ds={}
def dusk_map(i,kind='beat'):
    if (i,kind) in _ds:return _ds[(i,kind)]
    im,m,mt,P=HR[kind][i];h,w=m.shape;y,x=np.mgrid[0:h,0:w];L=np.isin(mt,(7,8))&(x>w*.52)&(y>(h*.50 if kind=='beat' else h*.40));d=cv2.distanceTransform((~L).astype(np.uint8),cv2.DIST_L2,5);R=52 if kind=='beat' else 105;f=np.clip(1.25-d/R,0,1)*(m&(mt<=1)|np.isin(mt,(1,)))*np.clip((y-h*.47)/(h*.07),0,1);fa=(im[...,1]>im[...,0]*.56)&(im[...,2]<im[...,1]*.70)&(im[...,0]>90);fa=cv2.morphologyEx(fa.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;f=f*~fa;g=(im@np.array([.3,.59,.11]))[...,None]*np.array([.80,.66,1.02]);_ds[(i,kind)]=(f,np.clip(g+np.array([6,0,18]),0,255).astype(np.uint8));return _ds[(i,kind)]
def heart(t,dusk=0.,x=150,y=278,gold=False):
    im=BACK.copy();i=int((PHB(t)%1)*16)%16;a,m=HR['beat'][i][:2]
    if dusk>0:f,g=dusk_map(i);b=np.tile(B8+.5,(53,34))[:420,:270];k=b<f*dusk*1.05;a=a.copy();a[k]=g[k]
    x0,y0=x-135,y-210;q=im[y0:y0+420,x0:x0+270];fy=np.clip((np.arange(420)-350)/66,0,1)[:,None];k=m&(np.tile(B8+.5,(53,34))[:420,:270]>=fy);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;q[o]=(8,4,14);q[k]=a[k];return im
LAD=(188,208);ZT=(172,170)             # start of the front artery in the two heart pictures
def heartzoom(t,dusk=0.,i=None):
    i=int((PHB(t)%1)*8)%8 if i is None else i;a,m=HR['zoom'][i][:2];im=BACK.copy();im[m]=a[m]
    if dusk>0:f,g=dusk_map(i,'zoom');k=TL<f*dusk;im[k]=g[k]
    return im
def person(k,t):d=CLIMB[int(t*22)%20];return d
def pain(im,d,t,k,key='chest',r=30):
    x,y=d['pts'][key];b=.62+.38*math.sin(t*9);glow(im,x,y,r*(1+.15*math.sin(t*9)),k*b)
def heartlens(v,x,y,r,src,cx,cy,z,ring=(246,241,226)):
    """round window into him"""
    w,_=view(src,cx,cy,z);yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);k=d<r;sx,sy=VW//2-int(x),VH//2-int(y);s=np.roll(np.roll(w,-sy,0),-sx,1);v[d<r+5]=(18,16,24);v[d<r+3]=ring;v[d<r]=s[k]
HNDS=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'));HNDS={k:dict(im=np.clip(d['im']*np.array([.66,.54,.50]),0,255).astype(np.uint8),m=d['m'],tip=d['tip']) for k,d in HNDS.items()}
def handat(v,k,x,y,sc=1.,rot=0.,night=False):
    d=HNDS[k];a=math.radians(-rot);tx,ty=(d['tip'][0]-150)*sc,(d['tip'][1]-150)*sc;x-=tx*math.cos(a)-ty*math.sin(a);y-=tx*math.sin(a)+ty*math.cos(a);A_=cv2.getRotationMatrix2D((150,150),rot,sc);A_[0,2]+=x-150;A_[1,2]+=y-150;a=cv2.warpAffine(d['im'],A_,(VW,VH),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A_,(VW,VH),flags=0)>0
    if night:a=(a*np.array([.62,.66,1.05])).clip(0,255).astype(np.uint8)
    o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;s=np.roll(np.roll(m,8,0),6,1);v[s&~o]=(v[s&~o]*.5).astype(np.uint8);v[o]=(16,6,16);v[m]=a[m]
def rrect(v,x0,y0,x1,y1,r,col):
    I=Image.fromarray(v);ImageDraw.Draw(I).rounded_rectangle((x0,y0,x1,y1),r,fill=col);v[:]=np.array(I)
def ambul(v,x,y,s,t):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);R=lambda a,b,e,f,cc:d.rectangle((x+a*s,y+b*s,x+e*s,y+f*s),fill=cc);ol=(16,18,34)
    R(-31,-19,13,13,ol);R(-29,-17,12,11,(244,246,250));d.polygon([(x+q*s,y+p*s) for q,p in((13,-13),(24,-13),(33,0),(33,13),(13,13))],fill=ol);d.polygon([(x+q*s,y+p*s) for q,p in((14,-11),(23,-11),(31,1),(31,11),(14,11))],fill=(244,246,250));d.polygon([(x+q*s,y+p*s) for q,p in((17,-9),(22,-9),(28,0),(17,0))],fill=(110,190,230));R(-29,3,31,7,(224,50,60));R(-12,-14,-6,2,(224,50,60));R(-17,-9,-1,-3,(224,50,60));f=int(t*7)%2;R(14,-18,19,-13,(255,60,70) if f else (90,20,40));R(19,-18,24,-13,(40,60,110) if f else (90,160,255))
    for a in(-17,20):d.ellipse((x+(a-7)*s,y+6*s,x+(a+7)*s,y+20*s),fill=ol);d.ellipse((x+(a-3)*s,y+10*s,x+(a+3)*s,y+16*s),fill=(170,180,196))
    v[:]=np.array(I)
def phone(v,t,t0):
    q=ss(t,t0-.05,t0+.22);y=int(lp(520,118,q));x=62;w,h=146,262;p=t-(t0+.36)
    if y>470:return
    rrect(v,x+5,y+7,x+w+5,y+h+7,18,(4,4,14));rrect(v,x-3,y-3,x+w+3,y+h+3,19,(14,14,28));rrect(v,x-1,y-1,x+w+1,y+h+1,17,(96,106,136));rrect(v,x+2,y+2,x+w-2,y+h-2,15,(14,18,34));rrect(v,x+7,y+8,x+w-7,y+h-8,11,(26,34,74) if p<0 else (140,20,38) if int(t*5)%2 else (110,14,32));rrect(v,x+54,y+12,x+92,y+18,3,(8,8,18))
    if y+h<VH+200:
        ambul(v,x+72,y+82,1.75,t);txt(v,(x+w//2,y+146),'AMBULANCE',VT(32),(255,255,255),'mm');txt(v,(x+w//2,y+172),'CALLING...' if p>=0 else '',VT(32),(255,214,150),'mm')
        r=24+(3 if p<0 else 0);cv2.circle(v,(x+w//2,y+216),r,(8,40,30) if p<0 else (60,4,18),-1);cv2.circle(v,(x+w//2,y+216),r-2,(46,200,120) if p<0 else (250,80,90),-1);cv2.ellipse(v,(x+w//2,y+221),(12,9),0,190,350,(255,255,255),5)
    if p>=0:
        for i in range(3):
            r=92+((t*1.6+i/3)%1)*70
            for s in(0,180):cv2.ellipse(v,(x+w//2,y+110),(int(r),int(r)),s,-28,28,(255,120,130),2)
    return y
# ------------------------------------------------ tests
def ecgpaper(t,t0):
    v=np.zeros((VH,VW,3),np.uint8);v[:]=(250,222,214);o=int((t-t0)*120)
    for i in range(VW):
        g=(i+o)%8
        if g==0:v[:,i]=(240,176,170) if ((i+o)//8)%5 else (222,120,120)
    for j in range(0,VH,8):v[j]=(240,176,170) if (j//8)%5 else (222,120,120)
    for r,(yy,n) in enumerate(((150,''),(240,''),(330,''))):
        x1=int(lp(60,VW+10,ss(t,t0+.0,t0+.42)));p=[]
        for x in range(0,min(VW,x1)):
            q=((x+o*.0)/88.+r*0.)%1;z=.13*math.exp(-((q-.2)/.035)**2)-.12*math.exp(-((q-.325)/.012)**2)+(1.,.8,1.2)[r]*math.exp(-((q-.35)/.014)**2)-(.2,.5,.15)[r]*math.exp(-((q-.385)/.014)**2)+.27*math.exp(-((q-.62)/.055)**2);p.append((x,int(yy-46*z)))
        cv2.polylines(v,[np.array(p,np.int32)],False,(120,60,70),4);cv2.polylines(v,[np.array(p,np.int32)],False,(24,16,40),2)
        if x1<VW:cv2.circle(v,p[-1],5,(224,60,70),-1)
    return v
def ctscan(t,t0):
    im=np.zeros((H,W,3),np.uint8);im[:]=(4,6,12);a,m,mt,_=HR['zoom'][0];g=(a@np.array([.36,.54,.10]))/255.;g=np.where(mt==7,.25+g*.9,np.where(mt==8,g*.5,g*.86));q=ramp(np.clip(g,0,.99),hx('120604 341208 642810 9a4a1a cc7a30 ecae58 fbdc98 fffbe8'),.8);sw=lp(40,520,ss(t,t0,t0+.30));k=m&(Y<sw);im[k]=q[k];im[int(min(H-1,sw)):int(min(H,sw+3))]=(120,220,255)
    x,y=ZT;cv2.ellipse(im,(x+1,y+22),(9,7),20,0,360,(20,8,8),-1);return im
# ------------------------------------------------ the film
def fadebars(t):return t>=c['watch']+.25
def frame(t):
    t=float(t);sh=(0,0)
    if t<c['sofa']:                                  # 1 the stair, the hand, the red
        q=t/.80;d=HURT[min(15,int(q*15.99))] if q<1 else HURT[16+int((t-.8)*7)%6];im=d['im'].copy();k=ss(t,.20,.36);pain(im,d,t,k*1.0,r=30);x,y=d['pts']['chest'];rings(im,x,y,t-.22);sh=shake(t-.24,7);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,276,1.12)),(.22,(150,272,1.14)),(c['sofa'],(172,216,1.52))]),(*sh,0))])
        if .24<t and int(t*6)%2:edge(v,(224,30,50))
        LB(v,t,.03,c['sofa']-.04,'IT HURTS ON','THE STAIRS')
    elif t<c['watch']:                               # 2 the sofa, 3 the question
        a=c['sofa'];u=t-a;i=int(u/.50*14) if u<.5 else 14+int((u-.5)/.5*8);d=DROP[i] if i<22 else SIT[int(t*3)%6];im=room(d,t);pain(im,d,t,1-ss(t,a+.45,c['gone']+.25))
        if t>=c['so']:
            hx_,hy=d['pts']['heart'];b=PHB(t)%1;glow(im,hx_,hy,17+4*(b<.3),.8*ss(t,c['so'],c['so']+.3),(255,70,60))
        sh=shake(u-.42,5);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(150,272,1.12)),(c['so']-.1,(140,272,1.14)),(c['so']+.35,(112,238,1.62)),(c['watch']-.25,(112,238,1.70)),(c['watch']+.05,(112,236,4.2))]),(*sh,0))])
        LB(v,t,c['gone']-.55,c['so']-.05,"IT'S GONE","ON THE SOFA",None,GRN);LB(v,t,c['so'],c['watch']-.04,'SO WAS IT EVER','SERIOUS?',None,RED)
    elif t<c['even']+.55:                            # 4 his heart at rest, then into its front artery
        a,e=c['watch'],c['even']
        if t<e:im=heart(t);v,p=view(im,*keys(t,[(a,(150,250,1.5)),(a+.3,(150,250,1.12)),(c['needs'],(150,252,1.14)),(e,(158,250,1.26))]))
        else:im=heartzoom(t,0,0 if t>e+.15 else None);v,p=view(im,*keys(t,[(e,(160,230,1.12)),(e+.18,(162,220,1.2)),(e+.55,(ZT[0],ZT[1]+12,5.5))]))
        LB(v,t,a+.04,c['needs']-.04,'WATCH HIS HEART',"WHILE HE SITS",None,CYN);LB(v,t,c['needs'],c['gets']-.04,'IT NEEDS','A LITTLE BLOOD',None,GOLD);LB(v,t,c['gets'],e-.04,'AND IT','GETS IT',None,GRN);LB(v,t,e,c['years']-.04,'EVEN THROUGH','THIS ARTERY',p(ZT[0],ZT[1]+14) if e+.1<t<e+.4 else None)
        bars(v,t,26,a+.25)
    elif t<c['now']:                                 # 5 years of plaque
        a=c['even']+.55;y=c['years'];g=c['gap'];im=AR.growing(t,ss(t,y-.08,y+.95)*1.001,TRV(t));v,p=view(im,*keys(t,[(a,(150,240,1.7)),(a+.25,(150,250,1.12)),(y+.6,(150,250,1.18)),(g,(156,236,1.42)),(c['now'],(154,216,1.95))]))
        LB(v,t,c['even'],y-.04,'EVEN THROUGH','THIS ARTERY');LB(v,t,y,g-.04,'YEARS','OF PLAQUE',p(*AR.xy(4,34)) if t>y+.4 else None,GOLD);LB(v,t,g,c['now']-.05,'A NARROW GAP','',p(*AR.xy(2,-33)));bars(v,t)
    elif t<c['fast']:                                # 6 he climbs
        a=c['now'];d=person(0,t);im=d['im'].copy();v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['fast'],(160,206,1.18))]));LB(v,t,a+.03,c['fast']-.04,'NOW HE CLIMBS','',None,GOLD);bars(v,t)
    elif t<c['healthy']:                             # 7 the heart asks for more, him above it
        a,k=c['fast'],c['asks'];im=heart(t);b=PHB(t)%1;v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,252,1.12)),(k,(154,254,1.2)),(c['healthy'],(156,262,1.34))]),(0,0,.03*(b<.35)))])
        if t>=k:
            d=person(0,t);im1=d['im'].copy();pain(im1,d,t,.5*ss(t,k,k+.6));v1,_=view(im1,164,200,1.22);u=ss(t,k,k+.18);yy=np.arange(VH)[:,None];xx=np.arange(VW)[None];cut=lp(60,250,u)-(xx-135)*.20;top=yy<cut;w1=np.roll(v1,0,0);lo=np.roll(v,int(lp(0,92,u)),0);v=np.where(top[...,None],w1,lo).astype(np.uint8);v[np.abs(yy-cut)<4]=(18,16,24) if 0 else 0;e=np.broadcast_to(np.abs(yy-cut)<4,(VH,VW));v[e]=(18,16,24);e=np.broadcast_to(np.abs(yy-cut)<2,(VH,VW));v[e]=(246,241,226)
        LB(v,t,a+.02,k-.04,'IT BEATS','FASTER');LB(v,t,k,c['healthy']-.05,'IT NEEDS MUCH','MORE OXYGEN',None,GOLD);bars(v,t)
    elif t<c['cant']:                                # 8 a healthy artery opens
        a,w=c['healthy'],c['wide'];o=ss(t,w-.05,w+.42);im=AR.healthy(t,o,TRV(t)+150*max(0,t-w)+40*o,int(lp(70,120,o)));v,p=view(im,*keys(t,[(a,(150,250,1.2)),(c['cant'],(150,246,1.12))]))
        if w-.02<t<w+.6:
            for u_ in(-70,0,70):
                hh=lp(46,68,o)+10+7*math.sin(t*16);s,cc=math.sin(AR.TH),math.cos(AR.TH);arrow(v,*p(*AR.xy(u_,-hh)),s,-cc);arrow(v,*p(*AR.xy(u_,hh)),-s,cc)
        LB(v,t,a+.03,c['cant']-.04,'HEALTHY ARTERY','OPENS UP',None,GRN);bars(v,t)
    elif t<c['feels']:                               # 9 this one can't, the muscle starves
        a,h=c['cant'],c['hungry'];k=ss(t,h,h+.65);sh=(1.3*math.sin(t*50),0) if t<h-.1 else (0,0);im=AR.sick(t,TRV(t),k,ox=.7-.55*k);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(152,226,1.55)),(h,(154,226,1.6)),(h+.4,(170,320,1.35)),(c['feels'],(180,340,1.5))]),(*sh,0))])
        if t<h:
            for u_ in(-24,34):s,cc=math.sin(AR.TH),math.cos(AR.TH);arrow(v,*p(*AR.xy(u_,-45)),s,-cc,.9,(255,110,110))
        LB(v,t,a+.02,h-.04,"THIS ONE CAN'T",'');LB(v,t,h,c['feels']-.05,'THE MUSCLE','GOES HUNGRY',p(*AR.xy(70,150)) if t>h+.4 else None);bars(v,t)
    elif t<c['sits']:                                # 10 chest, jaw, arm
        a,ch,j,r=c['feels'],c['chest'],c['jaw'],c['arm'];d=BUST[int(t*6)%6];im=d['im'].copy();pain(im,d,t,ss(t,a,a+.3),'chest',34);pain(im,d,t,ss(t,j,j+.12),'jaw',15);armp=(d['pts']['arm'][0]+13,d['pts']['arm'][1]-14);glow(im,*armp,24,ss(t,r,r+.12)*(.62+.38*math.sin(t*9)))
        for k_,q in(('chest',ch),('jaw',j),('arm',r)):rings(im,*(armp if k_=='arm' else d['pts'][k_]),(t-q)*1.1,2) if t>q else None
        v,p=view(im,*keys(t,[(a,(150,216,1.12)),(ch,(150,214,1.13)),(j,(150,208,1.16)),(r,(154,208,1.16)),(c['sits'],(158,210,1.15))]))
        if int(t*6)%2:edge(v,(224,30,50))
        LB(v,t,a+.03,ch-.03,'A TIGHTNESS','');LB(v,t,ch,j-.03,'IN THE CHEST','',p(*d['pts']['chest']));LB(v,t,j,r-.03,'THE JAW','',p(*d['pts']['jaw']));LB(v,t,r,c['sits']-.03,'OR THE ARM','',p(*armp));bars(v,t)
    elif t<c['slows']:                               # 11 he sits
        a=c['sits'];u=t-a;d=DROP[min(21,int(u/.42*14) if u<.42 else 14+int((u-.42)/.4*8))];im=room(d,t);pain(im,d,t,1-.5*ss(t,a+.3,a+.7));v,p=view(im,*keys(t,[(a,(140,214,1.13)),(c['slows'],(132,216,1.2))]));LB(v,t,a+.02,c['slows']-.04,'HE SITS','',None,GRN);bars(v,t)
    elif t<c['same']:
        a=c['slows'];im=heart(t,1-.55*ss(t,a+.3,c['same']));v,p=view(im,*keys(t,[(a,(160,268,1.36)),(c['same'],(150,252,1.14))]));LB(v,t,a+.02,c['same']-.04,'THE HEART','SLOWS',None,GRN);bars(v,t)
    elif t<c['five']:                                # 12 the same gap is enough
        a,e=c['same'],c['enough'];im=AR.sick(t,TRV(t),.75*(1-ss(t,a+.2,e+.45)),ox=.2+.5*ss(t,a,e+.3));v,p=view(im,*keys(t,[(a,(156,238,1.75)),(e-.1,(156,244,1.5)),(e+.3,(160,300,1.18)),(c['five'],(156,290,1.13))]));LB(v,t,a+.02,e-.04,'THE SAME','NARROW GAP',p(*AR.xy(2,-33)));LB(v,t,e,c['five']-.05,'IS ENOUGH','AGAIN',None,GRN);bars(v,t)
    elif t<c['wife']:                                # 13 five minutes
        a,f=c['five'],c['fine'];d=SIT[int(t*3)%6];m=5*ss(t,a+.25,f-.05);im=room(d,t,m,m/5);v,p=view(im,*keys(t,[(a,(77,226,1.75)),(f-.15,(80,226,1.68)),(f,(140,218,1.16)),(c['wife'],(140,216,1.14))]));bigclock(v,135,int(lp(232,640,ss(t,f-.12,f+.12))),86,m) if t<f+.12 else None;LB(v,t,a+.03,f-.04,'WITHIN ABOUT','5 MINUTES',None,GOLD);LB(v,t,f,c['wife']-.03,"HE'S FINE",'',None,GRN);bars(v,t)
    elif t<c['but']+.36:                             # 14 the wrong story
        a,k,b=c['wife'],c['pulled'],c['but'];d=TALK[int(t*7)%4] if t<k+.6 else TALK[1];im=room(d,t,20);w=WIFE[2 if (t*1.1)%1<.07 else (1 if k+.2<t<k+.8 else 0)];x=int(lp(330,238,ss(t,a-.05,a+.45)));y=292+int(1.5*math.sin(t*2.2));kk=((X-x-2)/40.)**2+((Y-468)/8.)**2<1;im[kk&(TL<.6)]=(im[kk&(TL<.6)]*.5).astype(np.uint8);put(im,w['im'],w['m'],x,y,1.0)
        v,p=view(im,*keys(t,[(a,(150,272,1.12)),(b,(156,262,1.17))]));LB(v,t,a+.03,k-.03,'HE TELLS','HIS WIFE',None,GOLD)
        if t>=k:
            x_=card(v,t-k,'JUST A','PULLED MUSCLE',344)
            if t>b-.02:cross(v,t-b+.02,*x_)
    elif t<c['angina']:                              # 15 stairs against sofa
        a,f=c['but']+.36,c['fades'];d=person(0,t);im=d['im'].copy();pain(im,d,t,1.);x,y=d['pts']['chest'];rings(im,x,y,((t-a)*1.4)%1*.42,2)
        z=keys(t,[(a,(156,214,1.13)),(f,(160,208,1.16)),(c['angina'],(160,206,1.17))]);v,p=view(im,*z);u=ss(t,f-.04,f+.16)
        if u>0:
            d2=SIT[int(t*3)%6];im2=room(d2,t,5);k=1-ss(t,f+.1,f+.7);pain(im2,d2,t,k);v2,_=view(im2,118,212,1.2);xx=np.arange(VW)[None];yy=np.arange(VH)[:,None];cut=lp(VW+60,132,u)-(yy-240)*.16;s2=np.roll(v2,64,1);s1=np.roll(v,int(-54*u),1);R=np.broadcast_to(xx>cut,(VH,VW));v=np.where(R[...,None],s2,s1).astype(np.uint8);e=np.broadcast_to(np.abs(xx-cut)<4,(VH,VW));v[e]=(18,16,24);e=np.broadcast_to(np.abs(xx-cut)<2,(VH,VW));v[e]=(246,241,226)
        LB(v,t,a,f-.03,'SAME EFFORT','SAME PAIN');LB(v,t,f,c['angina']-.05,'AND IT FADES','WITH REST',None,GRN);bars(v,t)
    elif t<c['test']:                                # 16 that's angina
        a=c['angina'];im=heartzoom(t,.55);x,y=ZT;q=(t-a)*2.2%1;v,p=view(im,*keys(t,[(a,(160,250,1.12)),(c['test'],(166,220,1.32))]));X0,Y0=p(x+2,y+18);r=int(lp(60,24,ss(t,a,a+.2)));cv2.circle(v,(X0,Y0),r+2,(20,6,12),5);cv2.circle(v,(X0,Y0),r+2,(255,226,110),3);LB(v,t,a+.02,c['test']-.04,"THAT'S ANGINA",'',(X0,Y0+r+2) if t>a+.3 else None,GOLD)
    elif t<c['ever']:                                # 17 tests
        a=c['test'];m=a+.50
        if t<m:v=ecgpaper(t,a);txt(v,(14,52),'HEART TRACING',VT(32),(120,30,50))
        else:im=ctscan(t,m);v,p=view(im,*keys(t,[(m,(160,250,1.12)),(c['ever'],(164,230,1.3))]));txt(v,(14,30),'HEART SCAN',VT(32),(255,240,200),'la',(20,8,8));X0,Y0=p(ZT[0]+1,ZT[1]+22);k=ss(t,m+.12,m+.25);cv2.circle(v,(X0,Y0),int(lp(50,20,k)),(110,230,255),2) if k>0 else None
        LB(v,t,a+.02,c['ever']-.04,'GET HIS','HEART TESTED',None,CYN)
    elif t<c['plaque']:                              # 18 night: it comes while he rests
        a,o=c['ever'],c['orr'];w=a+.42;i=int((t-a)*4)%4 if t<w else 4+int((t-w)/.38*6) if t<w+.38 else 10+int(t*6)%4;d=LIE[min(13,i)];im=d['im'].copy();k=ss(t,w,w+.25);pain(im,d,t,k,'chest',26);x,y=d['pts']['chest'];rings(im,x,y,(t-w)*.8,2) if t>w else None;im=im if False else im
        motes(im,t,12,5,(120,150,220));sh=shake(t-w,5);v,p=view(im,*[q+z for q,z in zip(keys(t,[(a,(150,240,1.12)),(w,(146,240,1.14)),(c['plaque'],(136,236,1.34))]),(*sh,0))])
        if t>w and int(t*7)%2:edge(v,(224,30,50))
        LB(v,t,a+.02,o-.03,'IF IT EVER','COMES AT REST');LB(v,t,o,c['plaque']-.05,"OR REST","DOESN'T STOP IT");bars(v,t,26,a+.1)
    elif t<c['call']:                                # 19 the crack and the clot
        a,k,o=c['plaque'],c['crack'],c['clot'];q=ss(t,k,k+.22);l=ss(t,o,c['call']-.2);sp=lp(1,.25,l);im=AR.sick(t,TRV(a)+(t-a)*SPD*(1-.42*l),.95*ss(t,o+.2,c['call']),int(62),q,l,.7-.6*l);sh=shake(t-k,8);ux,uy=AR.xy(-34,-22);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,236,1.3)),(k,(ux+12,uy+22,2.3)),(o,(ux+14,uy+20,2.35)),(c['call'],(156,250,1.35))]),(*sh,0))])
        if 0<=t-k<.3:x,y=p(ux,uy);[cv2.line(v,(int(x+math.cos(g)*(14+90*(t-k))),int(y+math.sin(g)*(14+90*(t-k)))),(int(x+math.cos(g)*(26+130*(t-k))),int(y+math.sin(g)*(26+130*(t-k)))),(255,236,170),2) for g in np.arange(8)*.785+.3]
        if t>k and int(t*7)%2:edge(v,(224,30,50))
        LB(v,t,a+.02,o-.04,'THE PLAQUE MAY','HAVE CRACKED',p(*AR.xy(-33,-20)) if t>k+.1 else None);LB(v,t,o,c['call']-.05,'A CLOT GROWS','ON IT',p(*AR.xy(-22,-28)) if t>o+.4 else None);bars(v,t)
    elif t<c['didnt']:                               # 20 the call
        a=c['call'];d=LIE[10+int(t*6)%4];im=(d['im']*.62).astype(np.uint8);f=.5+.5*math.sin(t*14);glow(im,40 if f>.5 else 260,120,95,.62,(255,40,60) if f>.5 else (50,110,255));v,p=view(im,130,262,1.3);y=phone(v,t,a);tx=ss(t,a+.10,a+.34);g=8*(1-ss(t,a+.36,a+.5)) if t>a+.36 else 0;ex=ss(t,a+.50,a+.75);handat(v,'point',lp(290,139,tx)+ex*210,lp(400,335,tx)+3*(t>a+.33)*(t<a+.45)+ex*60,.80,-24,True);LB(v,t,a+.02,c['didnt']-.05,'CALL AN','AMBULANCE',None,RED,40)
    elif t<c['only']:                                # 21 still narrow
        a=c['didnt'];d=SIT[int(t*3)%6];im=room(d,t,30);v,p=view(im,*keys(t,[(a,(140,214,1.13)),(c['only'],(150,214,1.15))]));k=ss(t,a+.10,a+.36);x,y=p(*d['pts']['heart'])
        if k>0:
            src=AR.sick(t,TRV(t));r=lp(8,74,k);lx,ly=lp(x,182,k),lp(y,222,k)
            cv2.line(v,(x,y),(int(lx),int(ly)),(18,16,24),5);cv2.line(v,(x,y),(int(lx),int(ly)),(246,241,226),2);cv2.circle(v,(x,y),6,(18,16,24),-1);cv2.circle(v,(x,y),4,(255,80,80),-1);heartlens(v,lx,ly,r,src,154,212,1.35)
        LB(v,t,a+.02,c['only']-.04,"THE SOFA DIDN'T",'FIX HIS HEART');bars(v,t)
    else:                                            # 22 up again, to the first stair
        a=c['only'];q=(t-a-.12)/(DUR-a-.30);d=GO[int(cl(q,0,.999)*26)];im=room(d,t,34);k=ss(t,DUR-.5,DUR);hx_,hy=d['pts']['heart'];glow(im,hx_,hy,20,.75*ss(q,.72,1.),(255,60,60));v,p=view(im,*keys(t,[(a,(150,214,1.15)),(a+1.0,(150,214,1.13)),(DUR,(180,214,1.13))]));LB(v,t,a+.02,DUR-.10,'IT ONLY STOPPED','ASKING FOR MORE',None,GOLD);bars(v,t)
    return cuts(v,t,C,['sofa','watch',c['even']+.55,'now','fast','healthy','cant','feels','sits','slows','same','five','wife',c['but']+.36,'angina','test',c['test']+.5,'ever','plaque','call','didnt'])
if __name__=='__main__':main('sofastairs',frame,DUR,sys.argv)
