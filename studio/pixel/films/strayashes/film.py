"""Another month on the bathroom floor, another perfect scan: ash and embers."""
import sys;sys.path[:0]=['/home/claude/px/vid/strayashes','/home/claude/px']
from kit import *
import kit
from facepe_s import paint
AD='/home/claude/px/vid/strayashes/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
RM=_l('room');HR=_l('her');WB=_l('womb');PR=_l('props')
C,DUR=cues('strayashes',dict(scan=('another perfect',0,-.10),ok=('scan',0,.02),what=('what is everyone',0,-.08),month=('every month',0,-.10),shed=('and sheds',0,-.05),per=('thats a',0,-.05),but=('but some of',0,-.10),back=('travel backwards',0,-.05),up=('up the tubes',0,-.12),out=('and out into',0,-.05),land=('and there it',0,-.08),ov=('on the ovary',0,-.08),bow=('on the bowel',0,-.08),beh=('behind the womb',0,-.10),root=('and it takes',0,-.08),listen=('it still listens',0,-.10),when=('so when the',0,-.10),bleed=('bleeds',0,0),too=('these little',0,-.06),noway=('only they have',0,-.10),sits=('the blood sits',0,-.06),burns=('it burns',0,-.06),scars=('it scars',0,-.05),things=('and things',0,-.10),glued=('get glued',0,-.04),why=('so why is',0,-.10),lumps=('because a scan',0,-.10),good=('at lumps',0,.0),flat=('these can be',0,-.08),ash=('like specks',0,-.06),past=('it looks straight',0,-.05),clean=('a clean scan',0,-.10),dont=('mean that',0,-.12),called=('its called',0,-.10),story=('and her story',0,-.10),enough=('is enough',0,0),pk=('a painkiller',0,-.10),horm=('then hormones',0,-.10),quiet=('that quiet',0,-.05),unless=('unless shes',0,-.10),baby=('trying for',0,.0),empty=('the scan is empty',0,-.10),cal=('her calendar',0,-.08),read=('read that',0,-.06)),tail=1.25)
c=C;BMx=np.tile(B8+.5,(66,38))[:H,:W];RN=np.random.default_rng(12).random((200,4));EM=(255,140,40)
BACK=DUR-.55;ORG=(236,96,30)
def LBt(v,t,a,b,s1,s2='',ptr=None,acc=ORG,y=366):LB(v,t,a,b,s1,s2,ptr,acc,y)
def sp(im,s,x,y,sc=1.,rot=0,al=None,sh=0):
    """cropped paste: small sprites stay cheap"""
    h,w=s.shape[:2];R=int(math.hypot(h,w)*sc/2+4+sh);x0,x1,y0,y1=max(0,int(x)-R),min(im.shape[1],int(x)+R+1),max(0,int(y)-R),min(im.shape[0],int(y)+R+1)
    if x1<=x0 or y1<=y0:return
    A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-x0-w/2;A[1,2]+=y-y0-h/2;q=(x1-x0,y1-y0);a=cv2.warpAffine(s[...,:3],A,q,flags=0);m=cv2.warpAffine((s[...,3]>200).astype(np.uint8),A,q,flags=0)>0
    if al is not None and al<1:m&=BMx[y0:y1,x0:x1]<al
    v=im[y0:y1,x0:x1]
    if sh:z=np.roll(np.roll(m,sh,0),int(sh*.8),1)&~m;v[z]=(v[z]*.5).astype(np.uint8)
    v[m]=a[m]
def glow(im,x,y,r,col=EM,a=.8):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-x,Y_[s]-y)/r;k=BMx[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=np.clip(R[k]*.55+np.array(col)*.50,0,255).astype(np.uint8)
def add(k,dx,dy):return [k[0]+dx,k[1]+dy,k[2]]
def on(p,u):n=len(p)-1;a=cl(u)*n;i=min(int(a),n-1);return p[i]+(p[i+1]-p[i])*(a-i)
def back(q,s=1.9):q=cl(q);return 1+(s+1)*(q-1)**3+s*(q-1)**2
def flake(im,x,y,sz,i,t,rot=0,al=None):
    glow(im,x,y,[9,13,18][sz],EM,.55+.2*math.sin(t*9+i));sp(im,PR['flake'][sz*3+i%3][int(1.5+1.5*math.sin(t*7+i*2))],x,y,1,rot,al)
def ashes(im,t,n=26,warm=1.,seed=0,y0=0,y1=H):
    """slow ash going down, a few embers going up"""
    for i in range(n):
        a,b,e,f=RN[(i*7+seed)%200]
        if i%3:x=int((a*W+10*math.sin(t*.8+f*6))%W);y=int(y0+(b*(y1-y0)+t*(12+14*e))%(y1-y0));q=(118,122,138) if i%2 else (82,86,104);im[y,x:x+2]=q
        elif f<warm:x=int((a*W+8*math.sin(t*1.7+f*9))%W);y=int(y1-1-(b*(y1-y0)+t*(26+30*e))%(y1-y0));q=(255,170,60) if math.sin(t*8+i)>0 else (214,72,20);im[y,x:x+2]=q;im[max(0,y-1),x]=q
# ================================================================ her bathroom
CAL=(90,98);PGS=.86;RIPS=(.03,.62)
def bath(t,R0,pg='APR',ash=True):
    im0,hm=R0['im'],R0['her'];im=im0.copy();x,y=RM['lamp'];glow(im,x,y,74+3*math.sin(t*13),(255,206,130),.30+.04*math.sin(t*17))
    if pg:sp(im,PR['pg'][pg],*CAL,PGS,0,None,5);im[hm]=im0[hm]
    if ash:ashes(im,t,18,.6,3,0,430)
    return im
def rip(im,t,off,nm,d):
    q=t-off
    if 0<=q<.75:b=ss(q,0,.06);sp(im,PR['pg'][nm],CAL[0]+d*(12*b+150*q*q),CAL[1]+16*b-120*q+560*q*q,PGS*(1+.35*q),d*(-9*b-110*q))
def hookim(t):
    u=ss(t,.10,1.12)**1.15;i=int(round(9*u))
    a=RM['slide'][i] if t<1.22 else RM['curl'][[0,1,2,3,2,1][int((t-1.22)*4)%6]]
    im=bath(t,a,'APR' if t<RIPS[0] else 'MAY' if t<RIPS[1] else 'JUN');rip(im,t,RIPS[0],'APR',-1);rip(im,t,RIPS[1],'MAY',1)
    q=t-1.10
    if 0<q<.6:
        for i in range(14):a_=RN[i];x=150+(a_[0]-.5)*150*(1+q*2);y=424-38*a_[1]*math.sin(min(1,q*2.2)*math.pi);im[int(y):int(y)+2,int(cl(x/W)*(W-3)):int(cl(x/W)*(W-3))+2]=(140,140,158)
    return im
def filmcard(im,t,a,st,x,y,sc=1.,rot=0,stampit=True):
    sp(im,PR['film'],x,y,sc,rot,None,7)
    if stampit and t>st:q=min(1,(t-st)/.10);sp(im,PR['ok'],x-4,y+46*sc,lp(1.9,1.,q)*sc,rot-7)
# ---- face
FBG=cv2.resize(RM['calm'][0]['im'][60:330,0:112],(W,H),interpolation=0);FBG=(FBG*np.array([.62,.60,.66])).astype(np.uint8);_FC={}
def face(t,o=.5,worry=1.2,tired=.6,gaze=(0,0),smile=0.,pain=0.):
    if (t*.41)%1>.955:o=.12
    key=(round(o,1),round(worry,1),round(tired,1),round(gaze[0]*12),round(gaze[1]*12),round(smile,1))
    if key not in _FC:_FC[key]=paint(HR['im'],HR['P'],HR['face'],o=key[0],worry=key[1],tired=key[2],gaze=(key[3]/12,key[4]/12),smile=key[5])
    im=FBG.copy();put(im,_FC[key],HR['m'],150+pain*1.2*math.sin(t*41),264+1.8*math.sin(t*2.6));ashes(im,t,30,1.,9);return im
# ================================================================ isolated womb, tubes, ovaries, bowel
def mk(o,bg):
    m=o['im'][0][...,3]>0;s=np.roll(np.roll(m,8,0),6,1)&~m;L=[]
    for a in o['im']:q=bg.copy();q[s]=(q[s]*.45).astype(np.uint8);q[m]=a[m][:,:3];L.append(q)
    return L,m
WW,Wm=mk(WB['wide'],PR['ash']);NN,Nm=mk(WB['near'],PR['ash2'])
def P2(cam,x,y):return ((x-cam[0])*cam[2]+W/2,H/2-(y-cam[1])*cam[2])
CWd,CNr,CSd=WB['wide']['cam'],WB['near']['cam'],WB['side']['cam']
pw=lambda x,y:P2(CWd,x,y);pn=lambda x,y:P2(CNr,x,y);ps=lambda x,y:P2(CSd,x,y)
TUBE=[(.10,1.15),(.45,1.72),(.86,1.96),(1.42,2.27),(1.95,2.36),(2.42,2.12),(2.62,1.72),(2.66,1.22)]
from scipy.interpolate import CubicSpline
def spl(p,n=60):p=np.array(p,float);return CubicSpline(range(len(p)),p)(np.linspace(0,len(p)-1,n))
OVP=(2.02,1.16);BWP=(2.30,-.62)            # where flakes land: ovary, bowel
PATH=spl(TUBE);TOov=spl([(2.66,1.22),(2.74,1.46),(2.44,1.52),(2.16,1.34),OVP]) if False else spl([(2.66,1.22),(2.62,1.02),(2.45,1.12),OVP]);TObw=spl([(2.66,1.22),(2.86,.70),(2.66,.10),(2.42,-.30),BWP])
# patches on the wide picture: (x,y,size,variant)
PT=[(2.02,1.16,6,0),(1.80,.92,4,1),(-1.98,.80,6,2),(-2.16,1.04,4,3),(2.30,-.66,6,1),(2.62,-.82,4,2),(-1.72,-.62,6,3),(-1.98,-1.06,4,0),(1.56,-.62,4,3)]
def patches(im,t,heat,q=1.,cam=CWd,big=0,only=None):
    for i,(x,y,R,sd) in enumerate(PT):
        if only is not None and i not in only:continue
        X,Y=P2(cam,x,y);h=cl(heat+.10*math.sin(t*6+i*1.7)*(heat>.05))
        if not(-30<X<W+30 and -30<Y<H+30):continue
        if h>.15:glow(im,X,Y,(R*3+4)*(2.1 if big else 1),EM,.75*h)
        RR={4:9,6:14}[R] if big else R;sp(im,PR['spot'][RR][sd][int(cl(h)*7+.5)],X,Y,1.*q,sd*40)
def wide(t,lev=0.,n=24):im=WW[int(cl(lev)*9+.5)].copy();ashes(im,t,n,1.,5) if False else None;_ash(im,t,n,Wm);return im
def _ash(im,t,n,m):
    for i in range(n):
        a,b,e,f=RN[(i*7+5)%200]
        if i%3:x=int((a*W+10*math.sin(t*.8+f*6))%(W-2));y=int((b*H+t*(12+14*e))%H);q=(112,116,134)
        else:x=int((a*W+8*math.sin(t*1.7+f*9))%(W-2));y=int(H-1-(b*H+t*(26+30*e))%H);q=(255,160,56) if math.sin(t*8+i)>0 else (206,70,20)
        if not m[y,x]:im[y,x:x+2]=q
_r=np.random.default_rng(7);BD=WB['wide']['body'];_ys,_xs=np.nonzero(BD);_j=_r.permutation(len(_ys))[:46];FL=[]
FUL=WB['wide']['im'][-1]
for a,b in zip(_ys[_j],_xs[_j]):
    w,h=int(_r.integers(5,8)),int(_r.integers(4,7));yy,xx=np.mgrid[-h:h+1,-w:w+1];z=np.zeros((2*h+1,2*w+1,4),np.uint8);src=FUL[a-h:a+h+1,b-w:b+w+1];e=np.hypot(xx/w,yy/h)+.12*np.sin(np.arctan2(yy,xx)*5+a);z[...,:3]=src[...,:3];z[e<1,3]=255;z[(e<1)&(e>.76),:3]=(104,14,38);z[...,:3][(e<.76)&(src[...,:3].sum(-1)<190)]=(206,72,86);FL.append((b,a,z,_r.random(),_r.uniform(-1,1)))
def shed(im,t,a,b):
    nx,ny=pw(0,.25);bx,by=pw(0,-2.0)
    for x,y,z,d,w in FL:
        u=(t-a-d*(b-a)*.62)/((b-a)*.42)
        if u<=0 or u>=1:continue
        if u<.42:q=(u/.42)**1.5;px,py=lp(x,nx+w*4,q),lp(y,ny,q);s=lp(1,.8,q)
        else:q=(u-.42)/.58;px,py=nx+w*3+2*math.sin(q*9+d*6),lp(ny,by+26,q);s=lp(.8,.62,q)
        sp(im,z,px,py,s,w*70*u,1-ss(u,.88,1.))
def goldflow(im,t,g):
    """hormone beads leave both ovaries for the womb and for the stray patches"""
    k=0
    for gx in(-1,1):
        tg=[(gx*.55,1.7),(gx*.6,1.2),(gx*.35,.8)]+[(x,y) for x,y,_,_ in PT if x*gx>0]
        for j,(x,y) in enumerate(tg):
            p=GP[(gx,j)]
            for i in range(3):
                u=(t*.8+i/3+j*.17)%1
                if u<g*1.02:X,Y=pw(*on(p,u));sp(im,PR['gold'][(i+j)%3],X,Y)
GP={}
for gx in(-1,1):
    tg=[(gx*.55,1.7),(gx*.6,1.2),(gx*.35,.8)]+[(x,y) for x,y,_,_ in PT if x*gx>0]
    for j,(x,y) in enumerate(tg):o=(gx*1.98,.92);mx,my=(o[0]+x)/2,(o[1]+y)/2+(.35 if j<3 else -.05);GP[(gx,j)]=bez([o,(mx,my),(x,y)],20)
# ================================================================ seen from the side: womb and bowel, with the gap between them
SB,SW=WB['side']['bowel'],WB['side']['womb'];_wm=SW[...,3]>0;BO=(SB.shape[0]-H)//2
A_W=[(.38,1.00),(.44,.46),(.50,-.08),(.60,-.52),(.70,-.92)];A_B=[(.86,1.20),(.80,.62),(.82,.10),(.90,-.42),(.98,-.86)]
def edge_pts():
    """real tissue edges row by row, so strands start exactly on the two walls"""
    r=[]
    for y in(150,186,216,246,276,306,336):
        xw=np.nonzero(_wm[y])[0].max();xb=np.nonzero(SB[y+BO,:,3])[0].min();r.append((y,xw,xb))
    return r
EDG=edge_pts()
def side(t,dy=0.,heat=0.,glue=0.,red=0.,landq=1.,spots=1):
    im=PR['ash'].copy();o=int(round(dy));B=SB[BO-o:BO-o+H];m=B[...,3]>0;al=np.roll(np.roll(m|_wm,8,0),6,1)&~(m|_wm);im[al]=(im[al]*.45).astype(np.uint8);im[m]=B[m][:,:3];im[_wm]=SW[_wm][:,:3];_ash(im,t,20,m|_wm)
    if red>0:
        for y,xw,xb in EDG[1:6]:glow(im,(xw+xb)/2,y,46,(226,50,34),.55*red)
    if spots:
        for i,(y,xw,xb) in enumerate(EDG[1:6]):
            if i in(1,4):continue
            for s,(xx,yy,R) in enumerate(((xw-8,y-6,(14,9)[i%2]),(xb+9,y+10+dy,(9,14)[i%2]))):
                k=cl(landq*6-(i*2+s)*.0) if (i,s)==(2,0) else cl((landq-1)*3)
                if k<=0:continue
                h=cl(heat+.12*math.sin(t*6+i*2+s));glow(im,xx,yy,R*2.6,EM,.7*h) if h>.12 else None;sp(im,PR['spot'][R][(i+s)%4][int(h*7+.5)],xx,yy,k,i*50)
    if glue>0:
        for i in range(17):
            a_,b_,e_,f_=RN[i+130];q=cl(glue*2.2-a_*1.1)
            if q<=0:continue
            y0=int(172+10.4*i+8*(b_-.5));y1=y0+34*(e_-.5);x0=np.nonzero(_wm[y0])[0].max()-3;xb=np.nonzero(SB[int(cl((y1+BO)/SB.shape[0])*(SB.shape[0]-1)),:,3])[0].min();xe=lp(x0,xb+8,q);th=(4,2,3,2)[i%4];sag=9*(f_-.5)
            p=bez([(x0,y0),(lp(x0,xe,.3),lp(y0,y1,.2)+sag),(lp(x0,xe,.7),lp(y0,y1,.8)+sag+2*math.sin(t*2+i)),(xe,lp(y0,y1,q))],14);p=np.round(p).astype(np.int32);cv2.polylines(im,[p],False,(70,26,34),th+2);cv2.polylines(im,[p],False,(214,188,172) if i%3 else (232,214,198),th);cv2.polylines(im,[p-[0,1]],False,(255,246,232),1)
            if th>2:
                for z,k in((p[0],-1),(p[-1],1)):
                    for d in(-5,5):cv2.line(im,(int(z[0]),int(z[1])),(int(z[0]+k*7),int(z[1]+d)),(226,206,190),1)
    return im
# ================================================================ close to one patch, cut through
NS=PR['nest'];SEC=PR['sec'];SQ=PR['secq'];NX,NY=150,250
_nl=(NS[...,:3]@np.array([.3,.59,.11]))/255.;_nn=noise(*NS.shape[:2],3,8);_nr=(NS[...,3]>0)&(NS[...,2].astype(int)+12>NS[...,0])&(_nl<.5)
_hv=np.where(cv2.dilate(_nr.astype(np.uint8),np.ones((3,3)))>0,.66+.16*_nn,.10+.62*_nl+.10*_nn);NSH=[]
for _p in range(4):_z=NS.copy();_z[...,:3]=ramp(np.clip(_hv+.07*np.sin(np.arange(NS.shape[1])/9.+_p*1.57),0,.99),hx('2a0608 5a0c0c 9c200c d84a10 f6841e fcbc40 ffe684 fffadc'),.8);NSH.append(_z)
_nb=np.tile(B8+.5,(14,23))[:NS.shape[0],:NS.shape[1]]
ROOTS=[bez([(NX+dx,NY+36),(NX+dx*1.3+6,NY+72),(NX+dx*1.5-8,NY+104),(NX+dx*1.7,NY+142),(NX+dx*1.7+5,NY+172)],40) for dx in(-52,-26,0,27,54)]
def macro(t,root=1.,heat=.3,pool=0.,drops=0.,scar=0.,red=0.,nscale=1.):
    im=SEC.copy();D=SQ
    if red>0:k=(D>-1)&(BMx<red*.75*np.clip(1.25-np.hypot((X_-NX)/170,(Y_-NY)/170),0,1));im[k]=np.clip(im[k]*np.array([.92,.55,.50])+np.array([74,14,4]),0,255).astype(np.uint8)
    for i,p in enumerate(ROOTS):
        u=cl(root*1.35-.08*(i*2%5))
        if u<=0:continue
        q=np.round(p[:max(2,int(u*40))]).astype(np.int32)
        for w,col in((8,(50,6,20)),(6,(170,30,40)),(3,(232,84,70)),(1,(255,176,140))):cv2.polylines(im,[q-(1 if w==1 else 0)],False,col,w)
        if u>=1:
            for j in range(3):x,y=on(p,1-((t*.55+j/3+i*.21)%1));cv2.circle(im,(int(x),int(y)),2,(120,8,24),-1)
    # the bulge: blood trapped under the lining
    if pool>0:
        rx,ry=lp(40,92,pool),lp(8,50,pool);cy=NY-30-ry*.42;k=((X_-NX)/rx)**2+((Y_-cy)/ry)**2;up=k<1.0;mem=(((X_-NX)/(rx+11))**2+((Y_-cy)/(ry+11))**2<1)&(Y_<NY-6)
        im[mem]=(40,8,20);m2=(((X_-NX)/(rx+9))**2+((Y_-cy)/(ry+9))**2<1)&(Y_<NY-6);v=.80-.30*np.clip((Y_-(cy-ry))/(ry*2),0,1)+.10*np.sin(X_/4.5);im[m2]=ramp(np.clip(v,0,.99),hx('8a3440 b85a58 dc8674 f4b496 ffdcc0 fff4e4'),.7)[m2];z=.50-.18*(X_-NX)/rx-.22*(Y_-cy)/ry+.07*np.sin(X_/7+t*2.2)+.06*np.sin(Y_/5-t*1.8);im[up]=ramp(np.clip(z,0,.99),hx('1c0410 34061a 540a20 7c1226 a42030 cc3c40'),.9)[up];g=np.hypot((X_-NX+rx*.42)/(rx*.24),(Y_-cy+ry*.52)/(ry*.13))<1;im[g&(BMx<.8)]=(255,176,160)
    ns=NS
    if heat>.4:ns=NS.copy();k=_nb<(heat-.4)*1.5;ns[k]=NSH[int(t*9)%4][k]
    sp(im,ns,NX,NY,nscale*(1+.012*math.sin(t*5)))
    if heat>.05:
        glow(im,NX,NY,96*nscale,EM,.55*heat)
        for i in range(int(30*heat)):a,b,e,f=RN[(i*3+1)%200];an=2*math.pi*a;x=NX+76*nscale*b**.5*math.cos(an);y=NY+38*nscale*b**.5*math.sin(an);im[int(y):int(y)+2,int(x):int(x)+2]=(255,226,120) if math.sin(t*9+i*2)>0 else (232,86,20)
    if drops>0:
        top=NY-30-lp(8,50,pool)*.7
        for i in range(7):
            u=(t*1.25+i/7)%1;x=NX+(-52,40,-16,60,8,-36,24)[i]*(1+.12*math.sin(i));y=lp(NY-6,top,u)
            if i/7<drops:sp(im,PR['drop'][1+i%2],x,y,1,180,1-ss(u,.75,1))
    if scar>0:
        for i in range(30):
            q=cl(scar*1.6-i*.025)
            if q<=0:continue
            a=-math.pi+2*math.pi*((i*11%30)/30);r0,r1=58,lp(70,132,RN[i][1]);p=bez([(NX+r0*math.cos(a)*1.2,NY+r0*.62*math.sin(a)),(NX+r1*math.cos(a+.25),NY+r1*.6*math.sin(a+.2)),(NX+(r1+34)*math.cos(a+.05)*1.1,NY+(r1+34)*.62*math.sin(a))],14)
            p=np.round(p[:max(2,int(14*q))]).astype(np.int32);p=p[(p[:,1]>NY-24)] if pool<=0 else p
            if len(p)<2:continue
            cv2.polylines(im,[p],False,(84,40,46),4);cv2.polylines(im,[p],False,(222,204,190),2);cv2.polylines(im,[p-[0,1]],False,(255,248,236),1)
    k=0
    for i in range(16):a,b,e,f=RN[(i*5+60)%200];x=int((a*W+9*math.sin(t+f*6))%(W-2));y=int((b*150+t*(10+12*e))%150);im[y,x:x+2]=(120,124,142) if i%3 else (240,130,40)
    return im
# ================================================================ what the scan can and cannot draw
LX,LY,LR=PR['lump'];SPK=PR['specks'];RS=(4,6,9)
def field(t,xs,heat=.0,lit=0.):
    """left of the moving line the scan has drawn its version"""
    im=PR['ts'].copy()
    for i,(x,y,z,sd) in enumerate(SPK):h=cl(heat+.10*math.sin(t*5+i*2)*(heat>.05));(glow(im,x,y,26,EM,.6*h) if h>.12 else None);sp(im,PR['spot'][(6,9,14)[z]][sd][int(h*7+.5)],x,y,1,i*37)
    k=X_<xs;g=PR['tsg'];r=np.random.default_rng(int(t*12));n=r.integers(-14,15,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None];im[k]=np.clip(g.astype(int)+n,0,255).astype(np.uint8)[k]
    if lit>0:
        R=int(LR+5+4*math.sin(t*9))
        for w,col in((7,(8,30,34)),(3,(110,250,226))):cv2.circle(im,(LX,LY),R,col,w)
    if -4<xs<W+4:
        for w,col in((13,(20,90,96)),(7,(70,206,204)),(3,(226,255,250))):
            z=(np.abs(X_-xs)<w/2);im[z&(BMx<(.5 if w==13 else .85 if w==7 else 2))]=col
    return im
USB=PR['us']
def monitor(t,empty=False):
    im=USB.copy();a=np.degrees(np.arctan2(X_-150,Y_-20));s=-44+((t*62)%88);k=(np.abs(a-s)<1.8)&(im.sum(-1)>30);im[k]=np.clip(im[k].astype(int)+(30,60,60),0,255);r=np.random.default_rng(int(t*12));k=(r.random((H,W))<.05)&(im.sum(-1)>60);im[k]=np.clip(im[k].astype(int)+26,0,255);return im
def bigq(v,x,y,t,col=(255,196,70)):
    f=VT(96);o=int(3*math.sin(t*8));[txt(v,(x+dx,y+o+dy),'?',f,(16,10,20),'mm') for dx in(-4,0,4) for dy in(-4,4)];txt(v,(x,y+o),'?',f,col,'mm')
# ================================================================ score: the PAIN wave, one peak for every month
KM=[(c['listen'],1.05),(c['when'],1.18),(c['bleed']+.45,1.5),(c['noway'],1.72),(c['burns']+.35,2.5),(c['things'],2.72),(c['glued']+.5,3.5),(c['why'],3.7),(c['story'],4.0),(c['horm'],4.62),(c['horm']+.45,5.0),(c['unless'],6.45),(c['empty'],7.2)]
MT=lambda t:float(np.interp(t,[a for a,_ in KM],[b for _,b in KM]));CUT=5.1
AMP=lambda T:1. if T<CUT else max(.10,1-1.0*(T-CUT)/1.0)
def pv(T):f=T%1;return AMP(T)*math.exp(-((f-.5)/.085)**2)+.035*math.sin(T*31)
def hud(v,t,q=1.):
    x,w,h=12,246,46;y=int(lp(-60,24,q))
    if y<-46:return
    a=lambda s,e:slice(max(0,s),max(0,e));T=MT(t);lv=pv(T);col=(255,84,60) if lv>.45 else (250,170,60) if AMP(T)>.4 else (104,214,176);v[a(y+3,y+h+3),x+3:x+w+3]=(5,5,9);v[a(y-1,y+h+1),x-1:x+w+1]=(8,8,14);v[a(y,y+h),x:x+w]=(20,22,32);v[a(y,y+2),x:x+w]=col
    if y<4:return
    txt(v,(x+8,y+24),'PAIN',VT(32),(250,240,224),'lm');x0,x1=x+66,x+w-8;S=2.7;n=x1-x0;v[y+36,x0:x1]=(58,60,76);P=[]
    for i in range(n):TT=T-S*(1-i/(n-1));P.append((x0+i,int(y+35-25*cl(pv(TT)) if TT>0 else y+35)))
    P=np.array(P,np.int32);cv2.polylines(v,[P],False,(110,30,16) if col[1]<200 else (20,80,66),4);cv2.polylines(v,[P],False,col,2)
    for m in range(0,9):
        X=x0+(m+.5-T+S)/S*(n-1)
        if x0+3<X<x1-2:cv2.circle(v,(int(X),y+40),3,(236,46,48),-1)
    e=P[-1];v[e[1]-2:e[1]+3,e[0]-3:e[0]+2]=(255,246,226)
# ================================================================ her story: three months, three peaks
def storyim(t,a):
    im=PR['cloth'].copy();q=(t-a)
    for i,n in enumerate(('APR','MAY','JUN')):u=back((q+.10-.07*i)/.26,1.2);sp(im,PR['pg'][n],66+84*i,lp(20,122,u),.63,(-3,2,-2)[i]+.8*math.sin(t*3+i),None,5)
    x0,x1,y0,y1=34,266,214,338;im[y0+5:y1+6,x0+5:x1+6]=(im[y0+5:y1+6,x0+5:x1+6]*.45).astype(np.uint8);im[y0-2:y1+2,x0-2:x1+2]=(10,10,18);im[y0:y1,x0:x1]=(20,22,32);im[y0:y1:20,x0:x1]=(34,38,52);im[y0:y0+2,x0:x1]=(255,110,50);u=ss(q,.22,1.25);n=int((x1-x0-1)*u);rx=PR['ring'][0]*.63;px=[66+84*i+rx for i in range(3)];P=[]
    for i in range(max(2,n)):x=x0+i;P.append((x,int(y1-14-76*max(math.exp(-((x-p)/9.)**2) for p in px)+1.5*math.sin(x*.7))))
    P=np.array(P,np.int32);cv2.polylines(im,[P],False,(120,30,16),6);cv2.polylines(im,[P],False,(255,96,56),3);cv2.polylines(im,[P-[0,1]],False,(255,206,130),1)
    for p in px:
        if P[-1][0]>p:
            for y in range(162,y1-92,7):im[y:y+4,int(p)-1:int(p)+1]=(255,90,70)
            glow(im,p,y1-88,24,EM,.7+.2*math.sin(t*8))
    txt(im,(x0+8,y0+14),'PAIN',VT(32),(250,240,224),'lm') if q>.2 else None
    if n<x1-x0-2:e=P[-1];glow(im,e[0],e[1],16,EM,.9);cv2.circle(im,(int(e[0]),int(e[1])),3,(255,250,226),-1)
    return im
# ================================================================ medicines
def painkiller(t,a):
    im=PR['cloth'].copy();q=t-a;s=PR['tabs'].copy();u=back((q+.12)/.3,1.2)
    if q>.45:cx,cy=PR['tabp'][1];yy,xx=np.mgrid[0:s.shape[0],0:s.shape[1]];d=np.hypot(xx-cx,yy-cy);k=d<19;s[k,:3]=(44,46,62);k=(d<19)&(d>14)&(xx+yy>cx+cy);s[k,:3]=(150,156,174)
    sp(im,s,lp(-90,146,u),190,1.10,-8,None,8)
    if q>.45:
        z=q-.45;x=lp(150,196,cl(z/.5));y=150-150*z+420*z*z if z<.70 else 310+0*z;y=min(y,316);b=max(0,.12-(z-.70))*60 if z>.70 else 0;glow(im,x,y,64,(255,236,200),.35);sp(im,PR['tab'],x,y-b*abs(math.sin(z*18)),1.15,0 if z>.62 else 360*z*1.6,None,6)
    ashes(im,t,16,.4,2);return im
def horm(t,a,ub=99,bb=99):
    im=PR['cloth'].copy();q=t-a;s=PR['horm'].copy();yy,xx=np.mgrid[0:s.shape[0],0:s.shape[1]]
    for i,(cx,cy) in enumerate(PR['hormp']):
        if q-.18-.035*i>0 and i<11 and t<ub:d=np.hypot(xx-cx,yy-cy);k=d<9.5;s[k,:3]=(20,52,64);k=(d<9.5)&(d>6)&(xx+yy>cx+cy);s[k,:3]=(130,190,192)
    u=back((q+.12)/.3,1.2);w=ss(t,bb-.05,bb+.4);x=lp(420,150,u) if t<ub else lp(150,-150,w);sp(im,s,x,206,.98,6-16*w,None,8)
    if t>ub:
        k=back((t-bb-.02)/.34,1.4)
        if t>bb+.02:
            glow(im,150,236,128,(255,214,140),.40);sp(im,PR['boot'],104,lp(-80,232,k),1.18,-5,None,6);sp(im,PR['boot'],186,lp(-140,258,back((t-bb-.12)/.34,1.4)),1.18,4,None,6)
    ashes(im,t,16,.4,2);return im
def calim(t,a):
    """months flip on her wall, the same day is ringed on every one"""
    N=['JUN','JUL','AUG','SEP','APR'];st=[a+.10+.22*i for i in range(4)];n=sum(t>=x for x in st);im=bath(t,RM['calm'][2 if (t*.6)%1<.93 else 3],N[n])
    for i in reversed(range(4)):
        q=t-st[i]
        if 0<=q<.6:d=(-1,1)[i%2];b=ss(q,0,.05);sp(im,PR['pg'][N[i]],CAL[0]+d*(12*b+200*q*q),CAL[1]+14*b-120*q+600*q*q,PGS*(1+.35*q),d*(-9*b-120*q))
    return im
# ================================================================ the film
K_=keys
def frame(t):
    t=float(t)
    if t<c['what']:
        a=c['scan'];im=hookim(t)
        if t>a:
            q=t-a;u=ss(q,-.05,.62);x=lp(250,86,u)+7*math.sin(q*3.2);y=lp(-80,196,u)+3*math.sin(q*4);filmcard(im,t,a,c['ok'],x,y,1.12,lp(-38,-6,u)+4*math.sin(q*3))
        n=min([t-r for r in RIPS if t>=r]+([t-1.10] if t>1.10 else [])+([t-c['ok']-.10] if t>c['ok']+.1 else []) or [9]);v,p=view(im,*add(K_(t,[(0,(150,238,1.12)),(1.15,(150,246,1.14)),(a,(150,246,1.15)),(c['what'],(134,240,1.22))]),*shake(n,3)))
        LBt(v,t,.04,a-.02,'ANOTHER MONTH','ON THE FLOOR',None,RED);LBt(v,t,a,c['what']-.03,'ANOTHER','PERFECT SCAN',None,GRN)
    elif t<c['month']:
        a=c['what'];im=face(t,o=lp(.12,.6,ss(t,a+.15,a+.5)),pain=1.);v,p=view(im,*K_(t,[(a,(140,226,1.12)),(c['month'],(140,214,1.34))]));LBt(v,t,a+.02,c['month']-.03,'WHAT IS EVERYONE','MISSING?',None,RED)
    elif t<c['but']:
        a,s,e=c['month'],c['shed'],c['per'];lev=ss(t,a+.25,s-.15) if t<s else 1-ss(t,s+.02,e+.45);im=wide(t,lev);shed(im,t,s,c['but']+.15) if t>s-.1 else None
        v,p=view(im,*K_(t,[(a,(150,214,1.10)),(a+.55,(150,206,1.34)),(s,(150,208,1.72)),(e,(150,240,1.55)),(c['but'],(150,240,1.46))]));LBt(v,t,a+.04,s-.03,'THE WOMB GROWS','A LINING',None,RED);LBt(v,t,s,e-.03,'AND SHEDS IT','',None,RED);LBt(v,t,e,c['but']-.03,"THAT'S A PERIOD",'',None,RED)
    elif t<c['up']:
        a,b=c['but'],c['back'];im=wide(t,.0)
        for i in range(9):
            d=RN[i+20][0]*.35;u=(t-a-d*.6)/(c['up']-a);g=1 if i%3 else -1;p=on(PATH,cl(u)*.40) if u>0 else np.array(TUBE[0]);j=.24*(1-cl(u));X,Y=pw(g*(p[0]+j*(RN[i][1]-.5)*2.4),p[1]+j*(RN[i][2]-.6)*3);flake(im,X,Y,0 if i%2 else 1,i,t,t*60+i*40)
        shed(im,t,c['shed'],a+.9);v,p=view(im,*K_(t,[(a,(150,226,1.50)),(b,(154,190,1.72)),(c['up'],(196,178,2.05))]));LBt(v,t,a+.04,b-.03,'BUT SOME OF','THAT TISSUE',None,ORG);LBt(v,t,b,c['up']-.03,'TRAVELS','BACKWARDS',None,ORG)
    elif t<c['beh']:
        a,o,l,ov,bw=c['up'],c['out'],c['land'],c['ov'],c['bow'];im=NN[0].copy();_ash(im,t,26,Nm);lead=.36+.64*ss(t,a-.1,o+.18) if t<o+.18 else 1
        for i in range(8):
            u=lead-.052*i
            if 0<u<1 or(t<o+.2 and u<=1):
                X,Y=pn(*on(PATH,max(0,u)));flake(im,X+4*math.sin(t*5+i*2),Y+4*math.cos(t*4+i),(2,1,1,0,1,0,0,1)[i],i,t,t*70+i*50)
        # out into the belly, then down on the ovary and the bowel
        for i in range(9):
            q=(t-o-.10-.05*i)
            if q<0:continue
            if i in(0,3,6):
                e=ov+.05+.10*i/3;u=ss(t,o+.10+.05*i,e);tx,ty=[(2.02,1.16),(1.80,.90),(2.22,.80)][i//3];p=on(TOov,u);X,Y=pn(p[0]+(tx-OVP[0])*u,p[1]+(ty-OVP[1])*u)
                if u<1:flake(im,X+3*math.sin(t*4+i),Y,2 if i==0 else 1,i,t,t*60)
            elif i in(1,4,7):
                e=bw+.06+.10*(i-1)/3;u=ss(t,o+.10+.05*i,e);tx,ty=[(2.30,-.62),(2.72,-.80),(1.66,-.66)][i//3];p=on(TObw,u);X,Y=pn(p[0]+(tx-BWP[0])*u,p[1]+(ty-BWP[1])*u)
                if u<1:flake(im,X+4*math.sin(t*3+i),Y,2 if i==1 else 1,i,t,t*50)
            else:
                X,Y=pn(2.66,1.2);X+=(12+36*q)*(RN[i][0]-.3)*1.6;Y+=26*q+18*q*q*(.4+RN[i][1]);flake(im,X,Y,0,i,t,t*80) if Y<520 else None
        for j,(tx,ty,R,sd,tt) in enumerate(((2.02,1.16,14,0,ov+.05),(1.80,.90,9,1,ov+.15),(2.22,.80,9,2,ov+.25),(2.30,-.62,14,1,bw+.06),(2.72,-.80,9,3,bw+.16),(1.66,-.66,9,2,bw+.26))):
            z=t-tt
            if z>=0:
                X,Y=pn(tx,ty);h=.35+.65*math.exp(-z*2.2);glow(im,X,Y,R*3,EM,.7*h);sp(im,PR['spot'][R][sd][int(h*7)],X,Y,1,sd*40)
                if z<.35:cv2.circle(im,(int(X),int(Y)),int(8+90*z),(255,200,110),1 if z>.2 else 2)
        ox,oy=pn(*OVP);bx,by=pn(*BWP);v,p=view(im,*K_(t,[(a,(86,150,1.75)),(o-.1,(200,140,1.70)),(o+.35,(222,196,1.62)),(l,(200,232,1.34)),(ov+.05,(ox-2,oy+20,1.80)),(bw-.12,(ox-2,oy+24,1.84)),(bw+.14,(bx-10,by-6,1.62)),(c['beh'],(bx-10,by-8,1.72))]))
        LBt(v,t,a+.03,o-.03,'UP THE TUBES','',None,ORG);LBt(v,t,o,l-.03,'OUT INTO','THE BELLY',None,ORG);LBt(v,t,l,ov-.03,'AND IT LANDS','',None,ORG);LBt(v,t,ov,bw-.03,'ON THE OVARY','',None,ORG);LBt(v,t,bw,c['beh']-.03,'ON THE BOWEL','',None,ORG)
    elif t<c['root']:
        a=c['beh'];hit=a+.42;im=side(t,2*math.sin(t*2.4),lp(.9,.45,ss(t,hit,hit+.6)),landq=.0 if t<hit else 1);y,xw,xb=EDG[3];u=ss(t,a-.1,hit)
        if t<hit:flake(im,lp(xw+14,xw-4,u),lp(60,y-6,u),2,0,t,t*90)
        else:
            z=t-hit
            if z<.35:cv2.circle(im,(int(xw-8),int(y-6)),int(8+90*z),(255,200,110),2)
        v,p=view(im,*K_(t,[(a,(168,214,1.14)),(c['root'],(178,226,1.42))]));LBt(v,t,a+.03,c['root']-.03,'BEHIND THE WOMB','',None,ORG)
    elif t<c['listen']:
        a=c['root'];im=macro(t,root=ss(t,a+.05,c['listen']-.05),heat=lp(.8,.35,ss(t,a,a+.7)),nscale=back((t-a+.10)/.3,1.));v,p=view(im,*K_(t,[(a,(150,250,1.75)),(c['listen'],(150,300,1.22))]));LBt(v,t,a+.03,c['listen']-.03,'AND TAKES ROOT','',None,ORG,34)
    elif t<c['when']:
        a=c['listen'];g=ss(t,a+.05,a+.75);im=wide(t,.95*g);patches(im,t,.10+.55*ss(t,a+.6,a+1.2));goldflow(im,t,g)
        for s in(-1,1):X,Y=pw(s*1.98,.92);glow(im,X,Y,32+4*math.sin(t*6),(255,226,110),.6)
        v,p=view(im,*K_(t,[(a,(150,232,1.10)),(c['when'],(150,224,1.24))]));LBt(v,t,a+.03,c['when']-.03,'IT STILL LISTENS','TO HER HORMONES',None,GOLD)
    elif t<c['noway']:
        a,b,o=c['when'],c['bleed'],c['too'];im=wide(t,1-ss(t,b-.05,b+1.1));shed(im,t,b-.12,c['noway']+.1);h=.3+.6*ss(t,b,b+.35)*(.75+.25*math.sin(t*9));patches(im,t,h)
        if t>o-.1:
            for i,(x,y,R,sd) in enumerate(PT):
                u=((t-o)*1.1+i*.23)
                if u>0:u%=1;X,Y=pw(x,y);sp(im,PR['drop'][0 if R==4 else 1],X,Y+3+13*u,1,0,1-ss(u,.7,1))
        v,p=view(im,*K_(t,[(a,(150,228,1.24)),(o-.1,(150,232,1.20)),(o+.35,(196,222,1.62)),(c['noway'],(200,226,1.74))]));hud(v,t,ss(t,a,a+.2));LBt(v,t,a+.03,o-.03,'WHEN THE WOMB','BLEEDS',None,RED);LBt(v,t,o,c['noway']-.03,'THESE PATCHES','BLEED TOO',None,RED)
    elif t<c['things']:
        a,s,b,r=c['noway'],c['sits'],c['burns'],c['scars'];im=macro(t,1.,lp(.35,1.,ss(t,b,b+.3))*(1-.5*ss(t,r+.1,r+.6)),pool=lp(.12,1,ss(t,a-.1,s+.35)),drops=1-ss(t,b,b+.4),scar=ss(t,r,c['things']-.1),red=ss(t,s+.4,b+.4)*(.8+.2*math.sin(t*8)))
        if a<t<s:                                   # knocks against the lid, no exit
            for i in range(3):
                q=((t-a)*1.6+i/3)%1;x=NX+(-46,2,48)[i];y=NY-108+6*math.sin(q*math.pi)
                k=ss(q,0,.3)*(1-ss(q,.7,1))
                if k>.5:
                    for w,col in((5,(40,6,14)),(2,(255,120,90))):cv2.line(im,(int(x-7),int(y-7)),(int(x+7),int(y+7)),col,w);cv2.line(im,(int(x+7),int(y-7)),(int(x-7),int(y+7)),col,w)
        z=t-b;v,p=view(im,*add(K_(t,[(a,(150,240,1.30)),(s,(150,216,1.46)),(b,(150,224,1.62)),(r,(150,236,1.40)),(c['things'],(150,240,1.16))]),*shake(z,4)));hud(v,t);v=edge(v,(230,60,20)) if b<t<r and int(t*6)%2 else v
        LBt(v,t,a+.03,s-.03,'BUT THERE IS','NO WAY OUT',None,RED);LBt(v,t,s,b-.03,'THE BLOOD','SITS THERE',None,RED);LBt(v,t,b,r-.03,'IT BURNS','',None,ORG);LBt(v,t,r,c['things']-.03,'IT SCARS','',None,(150,140,150))
    elif t<c['why']:
        a,g=c['things'],c['glued'];G=ss(t,g-.05,g+.75);dy=22*math.sin((t-a)*3.6)*(1-ss(t,g,g+.35))+(3*math.sin(t*21)*G*math.exp(-max(0,t-g-.4)*2.2));im=side(t,dy,.25+.6*G,G,red=.35*ss(t,a,a+.5)+.65*G,landq=2)
        if t<g:
            X=262;s=1 if math.cos((t-a)*3.6)>0 else -1;y=236+s*6
            for w,col in((13,(16,10,18)),(7,(250,220,170))):cv2.line(im,(X,y-22),(X,y+22),col,w);cv2.fillPoly(im,[np.array([(X-(16 if w>9 else 12),y+s*14),(X+(16 if w>9 else 12),y+s*14),(X,y+s*(38 if w>9 else 33))],np.int32)],col)
        v,p=view(im,*add(K_(t,[(a,(170,232,1.12)),(g,(176,232,1.26)),(g+.5,(178,232,1.66)),(c['why'],(178,232,1.74))]),*shake(t-g-.35,4)));hud(v,t);LBt(v,t,a+.03,g-.03,'THINGS THAT','SHOULD SLIDE',None,GRN);LBt(v,t,g,c['why']-.03,'GET GLUED','TOGETHER',None,RED)
    elif t<c['lumps']:
        a=c['why'];v,p=view(monitor(t),*K_(t,[(a,(150,226,1.12)),(c['lumps'],(150,232,1.28))]));bigq(v,214,82,t) if t>a+.25 else None;LBt(v,t,a+.03,c['lumps']-.03,'SO WHY IS','THE SCAN CLEAR?',None,BLU)
    elif t<c['clean']:
        a,g,f,s,b=c['lumps'],c['good'],c['flat'],c['ash'],c['past']
        if t<f:im=field(t,lp(-6,W+6,ss(t,a+.10,f-.20)) if t<f-.2 else W+9,.0,1. if t>g-.28 else 0.)
        elif t<b:im=field(t,-9,.10+.30*ss(t,s,s+.4))
        else:im=field(t,lp(-6,W+6,ss(t,b-.02,b+.95)),.4)
        if s-.1<t<b:                               # ash drifting down onto the same surface
            for i in range(16):
                q=(t-s-.03*i)*1.3
                if 0<q<1:x=20+260*RN[i+70][0]+12*math.sin(q*5+i);y=lp(270,350+80*RN[i+70][1],q);sp(im,PR['spot'][(4,6)[i%2]][i%4][1],x,y,1,q*200,None,2 if q<.8 else 0)
        v,p=view(im,*K_(t,[(a,(150,212,1.12)),(g,(150,212,1.30)),(f-.02,(150,214,1.34)),(f+.32,(150,370,1.62)),(s,(150,372,1.70)),(b,(150,370,1.66)),(c['clean'],(150,370,1.62))]))
        if t<f:LBt(v,t,a+.03,f-.03,'A SCAN IS GOOD','AT LUMPS',None,GRN)
        LBt(v,t,f,s-.03,'THESE CAN BE','FLAT SPOTS',None,ORG,40);LBt(v,t,s,b-.03,'LIKE SPECKS','OF ASH',None,ORG,40);LBt(v,t,b,c['clean']-.03,'IT LOOKS STRAIGHT','PAST THEM',None,BLU,40)
    elif t<c['called']:
        a,b=c['clean'],c['dont'];q=t-a;im=bath(t,RM['curl'][[1,2,3,2][int(q*3.2)%4]],'JUN');filmcard(im,t,a,a-9,64,218,.72,-8) if False else None;v,p=view(im,*add(K_(t,[(a,(150,262,1.30)),(c['called'],(156,268,1.52))]),*shake(t-b-.1,4)));k=card(v,q-.02,'SCAN NORMAL,',"SO SHE'S FINE",52);cross(v,t-b,*k);LBt(v,t,b+.05,c['called']-.03,"A CLEAN SCAN","ISN'T ALL CLEAR",None,RED)
    elif t<c['story']:
        a=c['called'];im=wide(t,.35);q=ss(t,a,a+.5);patches(im,t,.25+.7*q*(.8+.2*math.sin(t*7)),1.12);v,p=view(im,*K_(t,[(a,(196,214,1.90)),(a+.55,(150,226,1.13)),(c['story'],(150,228,1.18))]))
        LBt(v,t,a+.03,c['story']-.03,"IT'S CALLED",'ENDOMETRIOSIS',None,RED)
    elif t<c['pk']:
        a=c['story'];v,p=view(storyim(t,a),*K_(t,[(a,(150,222,1.11)),(c['pk'],(150,222,1.15))]));LBt(v,t,a+.03,c['pk']-.03,'HER STORY IS','ENOUGH TO START',None,GRN)
    elif t<c['horm']:
        a=c['pk'];v,p=view(painkiller(t,a),*K_(t,[(a,(150,226,1.12)),(c['horm'],(160,240,1.24))]));LBt(v,t,a+.03,c['horm']-.03,'FIRST,','A PAINKILLER',None,GRN)
    elif t<c['unless']:
        a,b=c['horm'],c['quiet']
        if t<b:v,p=view(horm(t,a),*K_(t,[(a,(150,214,1.12)),(b,(150,214,1.20))]))
        else:
            u=ss(t,b+.05,c['unless']-.25);im=wide(t,.15);patches(im,t,.85*(1-u),lp(1.05,.62,u))
            for i in range(26):
                q=((t-b)*1.1+RN[i+90][0])%1;g=1 if i%2 else -1;j=i%len(PT);x,y,_,_=PT[j];X,Y=pw(x,y);X0,Y0=(20 if i%2 else 280),40+380*RN[i+90][1]
                if u<.95:sp(im,PR['gold'][1],lp(X0,X,q),lp(Y0,Y,q)) if False else cv2.circle(im,(int(lp(X0,X,q)),int(lp(Y0,Y,q))),3,(18,60,70),-1);cv2.circle(im,(int(lp(X0,X,q)),int(lp(Y0,Y,q))),2,(140,232,222),-1)
            v,p=view(im,*K_(t,[(b,(150,228,1.30)),(c['unless'],(150,228,1.13))]))
        hud(v,t,ss(t,a,a+.2));LBt(v,t,a+.03,b-.03,'THEN HORMONES','',None,GRN);LBt(v,t,b,c['unless']-.03,'THEY QUIET','THOSE PATCHES',None,GRN)
    elif t<c['empty']:
        a=c['unless'];v,p=view(horm(t,a-9,a,c['baby']-.05),*K_(t,[(a,(150,222,1.20)),(c['empty'],(150,234,1.14))]));LBt(v,t,a+.03,c['empty']-.03,"UNLESS SHE'S","TRYING FOR A BABY",None,GOLD)
    elif t<c['cal']:
        a=c['empty'];im=PR['cloth'].copy();s=PR['film'];glow(im,150,214,170,(150,190,210),.35);sp(im,s,150,lp(150,206,back((t-a+.12)/.3,1.2)),1.42,-3+1.5*math.sin(t*3),None,9);ashes(im,t,18,.4,2);x=150+92*math.sin((t-a)*2.6-1.2);k=(np.abs(X_-x)<2)&(np.abs(Y_-206)<124);im[k]=(150,240,236)
        v,p=view(im,*K_(t,[(a,(150,218,1.12)),(c['cal'],(150,212,1.24))]));LBt(v,t,a+.03,c['cal']-.03,'THE SCAN','IS EMPTY',None,BLU)
    elif t<BACK:
        a,b=c['cal'],c['read'];im=calim(t,a);X,Y=CAL[0]+PR['ring'][0]*PGS,CAL[1]+PR['ring'][1]*PGS
        if t>a+.9:
            R=int(15+5*abs(math.sin((t-a)*6)))
            glow(im,X,Y,34,(255,80,50),.5)
            for w,col in((5,(60,6,12)),(2,(255,190,90))):cv2.circle(im,(int(X),int(Y)),R,col,w)
        n=min([t-(a+.10+.22*i) for i in range(4) if t>=a+.10+.22*i] or [9]);v,p=view(im,*add(K_(t,[(a,(118,130,1.55)),(b,(98,112,1.95)),(BACK,(102,116,2.12))]),*shake(n,2)));LBt(v,t,a+.03,b-.03,'HER CALENDAR',"ISN'T",None,RED);LBt(v,t,b,BACK-.03,'READ THAT','',None,ORG)
    else:
        a=BACK;im=bath(t-DUR,RM['slide'][0],'APR');v,p=view(im,*K_(t,[(a,(120,150,1.50)),(DUR,(150,238,1.12))]))
    return cuts(v,t,C,['what','month','up','beh','root','listen','noway','things','why','lumps','clean','called','story','pk','horm','quiet','unless','empty','cal',BACK])
if __name__=='__main__':main('strayashes',frame,DUR,sys.argv)
