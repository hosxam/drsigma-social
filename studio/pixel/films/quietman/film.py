import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/quietman')
from kit import *
import kit;from kit import _b
from q_face import Man
HERE='/home/claude/px/vid/quietman/';A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
C,DUR=cues('quietman',dict(one=('one is screaming',0,-.06),sil=('one is silent',0,-.08),who=('who do you',0,-.08),every=('everyone runs',0,-.08),noise=('the noise',0,-.04),thigh=('his thigh',0,-.08),shout=('and hes',0,-.02),think=('but think',0,-.05),need=('you need air',0,-.08),ain=('air in',0,-.04),aout=('air out',0,-.04),past=('past a clear',0,-.08),hurt=('hes hurt',0,-.08),nowb=('and right now',0,-.05),brea=('breathing',0,-.03),
    go=('now go',0,-.08),grey=('hes gray',0,-.06),call=('you call',0,-.08),noth=('and nothing',0,-.05),deep=('hes so deeply',0,-.08),mus=('his muscles',0,-.05),tong=('his tongue',0,-.06),back=('backwards',0,.0),pool=('blood pools',0,-.06),bub=('and every',0,-.05),gurg=('thats the gurgle',0,-.06),soft=('its the softest',0,-.08),drown=('and hes drowning',0,-.02),dry=('on dry',0,-.05),
    clear=('so clear',0,-.12),tube=('and get',0,-.05),into=('into his',0,-.04),neck=('somebody',0,-.08),exc=('one exception',0,-.08),pour=('if blood',0,-.05),press=('press on',0,-.08),aw=('then the airway',0,-.08),br=('then the breathing',0,-.08),rest=('then the rest',0,-.08),scream=('the scream will',0,-.08),still=('be there',0,-.05),gm=('the gurgle might',0,-.10),nott=('not',0,-.04)),tail=1.0)
c=C;TILE=np.tile(B8+.5,(66,38))[:H,:W];VTL=TILE[:VH,:VW];NZ=noise(H,W,2,7)
P=json.load(open(HERE+'a/pts.json'))
rH,rW,rC,rT,lH,qH,lW,lD,qW,qC,tT,tP,mR,mL,mQ,mC=[A(n) for n in 'rH rW rC rT lH qH lW lD qW qC tT tP mR mL mQ mC'.split()]
TANP=hx('2a1010 482018 662c20 8a4a30 ac6442 c67e56 daa074 e8ba96 f4d6b8')
BL,BQ=Man('bL',TANP,True),Man('bQ');SEC=A('sec');GH=A('ghost')
YELC=(255,206,60);CYA=(110,200,240);GRY=(120,150,176)
sm=lambda i:.5-.5*math.cos(2*math.pi*i)
# ---------- composing the bay
def comp(base,*L):
    """L: (sprite, dx, dy, dz) ; depth sorted per pixel"""
    a=base['im'].copy();z=base['z'].copy()
    for e in L:
        if e is None:continue
        d,dx,dy,dz=e if isinstance(e,tuple) else (e,0,0,0);dx,dy=int(round(dx)),int(round(dy))
        x0,x1,y0,y1=max(0,dx),min(W,W+dx),max(0,dy),min(H,H+dy)
        if x1<=x0 or y1<=y0:continue
        s=(slice(y0,y1),slice(x0,x1));q=(slice(y0-dy,y1-dy),slice(x0-dx,x1-dx));m=d['m'][q]&(d['z'][q]+dz>z[s]);a[s][m]=d['im'][q][m];z[s][m]=d['z'][q][m]+dz
    return a
def mv(cm,dx=0.,dz=0.):
    a,b=P['x'+cm],P['d'+cm];s=P['s'+cm];return dx*a[0]+dz*b[0],-(dx*a[1]+dz*b[1]),(dx*a[2]+dz*b[2])/s
def strobe(im,base,t,k=1.):
    o=base['out'];p=(t*1.15)%1;cc=np.array([255,40,50]) if p<.5 else np.array([50,90,255]);g=k*max(0,1-(p%.5)*3.2);m=o&(TILE<.42*g);im[m]=np.clip(im[m]*.7+cc*.55,0,255).astype(np.uint8)
    f=(~o)&(TILE<.10*g)&(Y_<300);im[f]=np.clip(im[f]*.8+cc*.3,0,255).astype(np.uint8)
motes=np.random.default_rng(4).random((40,4))
def air(im,t,col=(220,236,255),n=22):
    for a,b,e,f in motes[:n]:im[int((b*H-t*(5+9*f))%H),int((a*W+9*math.sin(t*.7+e*9)+t*6*e)%W)]=col
li=lambda t,L:L[int(t*9)%len(L)]
def lidx(t):return int(t*9)%8
qi=lambda t,L,r=.35:L[int(round(sm(t*r)*(len(L)-1)))]
def bay(t,quiet=True,dress=False,left=None,right=None,run=None,li_=None):
    L=[(lD if dress else lW)[lidx(t) if li_ is None else li_],qi(t,qW)]
    if left is not None:L+=[(m[int(t*2.2+i*.7)%2],)+mv('CW',(0,.13,-.09)[i]) for i,m in enumerate(mL) if left[i]]
    if right:L+=[m[int(t*1.8+i*.6)%2] for i,m in enumerate(mQ)]
    for r in(run or []):dx,dy,dz=mv('CW',r,0.);L.append((mR[int(t*13+r*7)%8],dx,dy,dz))
    im=comp(rW[0],*L);air(im,t);return im
# ---------- sound drawn as shapes, on screen
def waves(v,x,y,t,col=(255,236,130),n=4,R=190,sp=1.7,a0=-.95,a1=.95,th=3,jag=5,rev_=False):
    for i in range(n):
        q=(t*sp+i/n)%1;q=1-q if rev_ else q;r=24+R*q
        if q>.94:continue
        N=int(cl(abs(a1-a0)*r/7,5,34));p=[]
        for j in range(N+1):
            a=lp(a0,a1,j/N);rr=r+(jag*(1 if j%2 else -1) if jag else 0);p.append((x+math.cos(a)*rr,y+math.sin(a)*rr))
        p=[np.array(p,np.int32)];w=max(1,int(round(th*(1-q*.6))));cv2.polylines(v,p,False,(24,14,20),w+3);cv2.polylines(v,p,False,col,w)
def bubs(v,x,y,t,n=4,r=4,up=34,col=(150,206,236)):
    for i in range(n):
        q=(t*.9+i/n)%1;X=int(x+6*math.sin(q*7+i*2));Y=int(y-up*q)
        if not(8<X<VW-8 and 8<Y<VH-8):continue
        R=max(1,int(round(r*(.5+.5*q))))
        if q<.88:cv2.circle(v,(X,Y),R+1,(14,26,44),-1);cv2.circle(v,(X,Y),R,col,-1);(cv2.circle(v,(X+1,Y+1),R-1,tuple(int(q_*.55) for q_ in col),-1) if R>2 else 0);v[max(0,Y-R//2),X-R//2]=(255,255,255)
        else:
            for a in range(5):cv2.line(v,(int(X+math.cos(a*1.26)*R),int(Y+math.sin(a*1.26)*R)),(int(X+math.cos(a*1.26)*(R+3)),int(Y+math.sin(a*1.26)*(R+3))),col,1)
# ---------- oxygen bars
def ico(d,cx,cy,r=15):a=d['im'][int(cy)-r:int(cy)+r,int(cx)-r:int(cx)+r];return cv2.resize(a,(28,28),interpolation=cv2.INTER_AREA)
IL=ico(comp and dict(im=comp(rH[0],lH[0])),66,176,24);IQ=ico(dict(im=comp(rH[0],qH[0])),249,226,24)
OXK=[(0,.70),(c['go'],.62),(c['deep'],.52),(c['pool'],.40),(c['soft'],.24),(c['clear'],.14),(c['into']+.25,.13),(c['neck'],.36),(c['exc'],.62),(c['aw'],.80),(c['scream'],.94),(DUR,.94)]
oxq=lambda t:float(np.interp(t,[a for a,_ in OXK],[b for _,b in OXK]))
def bar(v,x,y,w,ic,val,t,name='OXYGEN'):
    h=34;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(8,20,28);v[y+3:y+31,x+3:x+31]=ic
    txt(v,(x+36,y+2),name,SK,(170,216,216));n=9;on=int(math.ceil(val*n-.02));col=(70,226,170) if val>.66 else (255,186,70) if val>.36 else (255,70,84)
    for i in range(n):
        X=x+36+i*9;k=i<on and not(val<=.36 and int(t*6)%2 and i==on-1);v[y+15:y+30,X:X+7]=col if k else (28,46,54)
        if k:v[y+15:y+17,X:X+7]=tuple(min(255,q+70) for q in col)
def hud(v,t,dim=None):
    bar(v,12,24,119,IL,.92+.03*math.sin(t*5),t);bar(v,139,24,119,IQ,oxq(t),t)
    if dim is not None:x=(12,139)[dim];v[22:60,x-2:x+121]=(v[22:60,x-2:x+121]*.42).astype(np.uint8)
def strip(v,t):
    """x A B C D E, lit in the order they are said"""
    ks=[c['press'],c['aw'],c['br'],c['rest'],c['rest']+.14,c['rest']+.28];x0=14;w=38
    for i,(ch,k) in enumerate(zip('xABCDE',ks)):
        x=x0+i*41;y=26;on=t>=k;pop=max(0,1-(t-k)/.18) if on else 0;y-=int(5*pop);v[y+3:y+37,x+3:x+w+3]=(6,6,10);v[y-2:y+36,x-2:x+w+2]=(18,16,24);cc=((214,40,54) if i==0 else (24,132,120)) if on else (22,38,50);v[y:y+34,x:x+w]=cc;v[y:y+2,x:x+w]=tuple(min(255,q+70) for q in cc);txt(v,(x+w//2,y+16),ch,VT(32),(255,250,236) if on else (90,116,130),'mm')
# ---------- faces
def mkbg(pal,seed,cx=150):
    v=.42+.05*NZ+.10*noise(H,W,14,seed)+.18*np.exp(-((X_-cx+60)**2+(Y_-150)**2)/2/110**2);return ramp(np.clip(v,0,.99),hx(pal),.9)
def pillow():
    im=mkbg('40607c 6486a2 88a8c0 acc6d6 cce0ea e6f2f6 ffffff',3);k=(np.abs(X_-150)>142);im[k]=ramp(np.clip(.5+.05*NZ,0,.99),hx('4c2210 924018 d06c2a f4ac68'),.8)[k];d=np.hypot((X_-150)/118,(Y_-190)/170);q=(d<1.12)&(TILE<.55*(1.12-d)*3);im[q]=(im[q]*.80).astype(np.uint8);return im
BGL,BGQ=mkbg('4c0e14 7c1c1c ac3222 d4562a ec8234 fcb450 ffe08a',5),pillow()
def face(man,bg,t,dy=0,sc=1.,dx=0,**k):
    im=bg.copy();f=man.face(**k);m=man.m&(f.sum(-1)>0);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;put(im,f*0+np.array([14,8,14],np.uint8),o,150+dx,300+dy,sc);put(im,f,m,150+dx,300+dy,sc);return im
def loudf(t,mo=None):
    m=round((.8+.2*abs(math.sin(t*15))) if mo is None else mo,1);r=1.6*math.sin(t*61);im=face(BL,BGL,t,int(3*math.sin(t*23)),1.,int(r),open=(1.18,1.18),pup=(1.5,1.5),mouth=m,pain=1.,brow=.9)
    return im
GREYK=dict(open=(0.,0.),pup=(1.75,1.75),pale=.85,mouth=.18,brow=.3)
def tint_(im,m,c_,k):im[m]=np.clip(im[m]*(1-k)+np.array(c_)*k,0,255).astype(np.uint8);return im
def greyf(t,mo=.18):
    key=round(mo,1)
    if key not in greyf.C:
        im=face(BQ,BGQ,0,0,1.,0,**dict(GREYK,mouth=mo));o=np.zeros((H,W,3),np.uint8);m=put(o,BQ.im,BQ.m,150,300);sk=m&(np.abs(im.astype(int)-BGQ.astype(int)).sum(-1)>0)&(Y_<470);im=im.astype(float);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([1.,1.02,1.0]);w=sk&(im[...,0]>im[...,2]+14);l0=w&(im[...,0]-im[...,1]>62);im[w]=g[w];im[sk]*=np.array([.78,.87,.95])
        x,y=(int(q) for q in BQ.px(0,728));y+=0;im=np.clip(im,0,255).astype(np.uint8);X=150-190+x;Y=300-300+y
        l=(((X_-X)/29)**2+((Y_-Y)/14)**2<1)&l0;im[l]=np.clip(im[l]*np.array([.86,.74,1.12]),0,255).astype(np.uint8)
        # a thin dark line at the corner of the mouth
        for i in range(20):im[int(Y+1+i):int(Y+3+i),int(X+24+i*.34):int(X+27+i*.34)]=(112,20,34) if i%7 else (196,60,66)
        greyf.C[key]=(im,X,Y)
    return greyf.C[key]
greyf.C={}
# ---------- side sections
S1,X1,Y1=2.12,54,262;S2,X2,Y2=1.92,146,296
pL=lambda u,v:(X1+u*S1,Y1-v*S1);pQ=lambda u,v:(X2-v*S2,Y2-u*S2)
def path(Q,pr,n=140):
    q=np.array([pr(*a) for a in Q],float);o=[]
    for i in range(len(q)-1):
        a,b,e,d=q[max(i-1,0)],q[i],q[i+1],q[min(i+2,len(q)-1)]
        for j in range(16):s=j/16;o.append(.5*((2*b)+(e-a)*s+(2*a-5*b+4*e-d)*s*s+(3*b-a-3*e+d)*s**3))
    o.append(q[-1]);o=np.array(o);l=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(o,axis=0).T))]);u=np.linspace(0,l[-1],n);return np.stack([np.interp(u,l,o[:,0]),np.interp(u,l,o[:,1])],1)
AL=path([(132,18),(100,24),(72,34),(44,38),(22,30),(9,16),(8,-10),(13,-32),(14,-45),(15,-70),(15,-118)],pL);WL=np.interp(np.arange(140),[0,20,50,75,95,139],[16,17,8,9,6,9])
AQ=path([(118,30),(96,33),(74,40),(46,42),(24,46),(8,40),(3.4,24),(2.6,8),(4,-10),(10,-30),(14.5,-42),(15,-60),(15,-86)],pQ);WQ=np.interp(np.arange(140),[0,20,50,72,96,120,139],[8,8,4,1.5,2,5,7])
AIN=hx('0b3a66 1b78bd 4fb9ee a9e4ff f2fcff');AOUT=hx('6a3a08 b7701a f0aa44 ffdc8a fffbe0')
def flow(im,PT_,WD,t,dr,n,pal,r=4.2,sp=.5,mask=None):
    """dr +1 in, -1 out"""
    R=np.random.default_rng(3)
    for i in range(n):
        a,b,s=R.random(3);q=(t*sp*(.85+.3*b)+a)%1;q=q if dr>0 else 1-q;j=int(q*139);x,y=PT_[j];k=min(j+1,139);h=min(j,138);tx,ty=PT_[h+1]-PT_[h];l=math.hypot(tx,ty)+1e-6;o=(s-.5)*2*WD[j]*.85;x+=-ty/l*o;y+=tx/l*o
        if 4<x<W-4 and 4<y<H-4 and (mask is None or mask[int(y),int(x)]):_b(im,x,y,r*(.8+.4*b),pal,(8,16,34))
BLD=hx('2a0208 4c0610 760c18 a01822 c82a30 e65048 fa9080')
_U=(Y2-Y_)/S2;_V=(X2-X_)/S2
def pool(im,d,t,lev,v0=-31,v1=60):
    if lev<=.2:return np.zeros((H,W),bool)
    s=lev+.55*np.sin(X_*.12+t*4)+.35*np.sin(X_*.31-t*6);m=d['air']&(_U<s)&(_V>v0)&(_V<v1);q=ramp(np.clip(.52-.05*(s-_U)+.07*NZ+.10*np.sin(X_*.2+Y_*.5+t*3),0,.99),BLD,.8);im[m]=q[m];e=m&(_U>s-.75);im[e]=(255,150,130);return m
def secq(t,k,lev=0.,air_=True,sp=.45,n=0,blow=0.,rim=False):
    d=SEC['Q'][int(round((k+1)*8))];im=d['im'].copy();m=pool(im,d,t,lev)
    if n:flow(im,AQ,WQ,t,1 if math.sin(t*2.6)>0 else -1,n,AIN,3.,sp,d['air'])
    if blow>0:                     # air forced through the pool
        r=np.random.default_rng(8)
        for i in range(26):
            a,b,e=r.random(3);q=(t*(1.1+.5*b)+a)%1;v=lp(-30,-3,(a*3.1+e)%1) if i%3 else lp(24,56,b);v+=2*math.sin(t*2+i);u=lp(1.,lev+1.5,q**.8);x,y=pQ(u,v);R=(2.2+5.2*q*(.5+.5*b))*blow;x+=2*math.sin(t*9+i*2)
            if not d['air'][int(cl(y,0,H-1)),int(cl(x,0,W-1))]:continue
            if q<.9:cv2.circle(im,(int(x),int(y)),int(R)+1,(60,4,14),-1);cv2.circle(im,(int(x),int(y)),max(1,int(R)),(255,176,160),-1);cv2.circle(im,(int(x)+1,int(y)+1),max(1,int(R)-1),(214,74,76),-1);im[int(y-R/2):int(y-R/2)+2,int(x-R/2):int(x-R/2)+2]=(255,246,240)
            else:
                for j in range(6):cv2.line(im,(int(x+math.cos(j)*R),int(y+math.sin(j)*R)),(int(x+math.cos(j)*(R+4)),int(y+math.sin(j)*(R+4))),(255,190,170),1)
    air(im,t,(120,150,200));return im,d
def pline(im,Q,cols):
    q=[np.round(Q).astype(np.int32)]
    if len(Q)>1:
        for w,cc,off in cols:cv2.polylines(im,[q[0]+np.array(off)],False,cc,w)
BLA=path([(116,18),(92,28),(66,35),(44,30),(30,16),(22,-2)],pQ,90)
ETT=path([(132,58),(112,44),(92,33),(66,40),(42,38),(25,28),(15,12),(11.5,-10),(13.5,-34),(14.8,-50),(15,-70),(15,-82)],pQ,160)
SUC=path([(140,62),(116,48),(92,36),(62,43),(38,42),(19,32),(7,18),(4,6)],pQ,120)
def blade(im,q):
    """metal blade that lifts the tongue; slides in from above"""
    off=np.array([10,-150])*(1-q);Q=BLA+off;h=Q[0];a=(h+[4,2]).astype(int);b=(h+[64,-66]).astype(int)
    for w,cc in((25,(14,16,26)),(21,(110,124,140)),(9,(196,208,218))):cv2.line(im,tuple(int(z) for z in a),tuple(int(z) for z in b),cc,w)
    for i in range(7):p_=a+(b-a)*(.3+i*.1);cv2.line(im,tuple(int(z) for z in p_+[-7,-7]),tuple(int(z) for z in p_+[7,7]),(60,70,86),1)
    pline(im,Q,[(10,(14,16,26),(0,0)),(7,(150,166,182),(0,0)),(3,(232,242,248),(-1,-1))])
def ett(im,q,cuff=0.,t=0.):
    n=max(2,int(q*159));Q=ETT[:n]
    if cuff>0:
        x,y=pQ(15,-64);cv2.ellipse(im,(int(x),int(y)),(int(17),int(lp(7,16,cuff))),0,0,360,(20,40,70),-1);cv2.ellipse(im,(int(x),int(y)),(int(16),int(lp(6,14.6,cuff))),0,0,360,(120,190,226),-1);cv2.ellipse(im,(int(x)-3,int(y)-6),(9,3),0,0,360,(220,246,255),-1)
    pline(im,Q,[(17,(16,24,44),(0,0)),(14,(128,178,204),(0,0)),(8,(196,226,238),(0,0)),(3,(246,253,255),(-1,-3)),(1,(40,110,200),(1,4))])
    for f in(.60,.64):
        if q>f+.02:a,b=ETT[int(f*159)],ETT[int(f*159)+1];tt=(b-a)/np.hypot(*(b-a));nn=np.array([-tt[1],tt[0]]);cv2.line(im,tuple(int(z) for z in a-nn*6),tuple(int(z) for z in a+nn*6),(20,30,60),2)
def sucker(im,q,t,red):
    off=np.array([-20,-170])*(1-q);Q=SUC+off;pline(im,Q,[(12,(14,16,26),(0,0)),(9,(176,206,220),(0,0)),(3,(248,254,255),(-1,-2))])
    if red:
        for i in range(14):a=Q[int(119-((t*2.2+i/14)%1)*118)];cv2.circle(im,(int(a[0]),int(a[1])),3,(150,16,28),-1);cv2.circle(im,(int(a[0])-1,int(a[1])-1),1,(240,90,80),-1)
# ---------- the wound that pours, and the hands
WT=P['wT']
def _lk(a,b,sx,seed,L):
    r=np.random.default_rng(seed);y=np.linspace(0,L,110);x=sx*(y/L)**1.3+5*np.sin(y*.045+seed)*np.clip(y/60,0,1)+2.2*np.sin(y*.13+seed*2)*np.clip(y/40,0,1);return np.stack([WT[0]+a+x,WT[1]+b+y],1)
LEAK=[(_lk(0,-22,-22,1,315),17),(_lk(10,-4,16,3,120),8)]
LMAP=[]
for Q_,w_ in LEAK:
    d2=np.full((H,W),99.);par=np.zeros((H,W))
    for i in range(110):
        d_=np.hypot(X_-Q_[i,0],Y_-Q_[i,1])/(w_*(.62+.38*math.exp(-i/22)+.16*math.sin(i*.21+w_))*(1.25 if i>104 else 1));m_=d_<d2;d2[m_]=d_[m_];par[m_]=i
    LMAP.append((d2*2,par))
def leg(t,flow_,hq=None):
    im=comp(rT[0],tP[0])
    n=109*cl(flow_[0]*1.2)
    if flow_[1]>.05:
        g=flow_[1];al=np.zeros((H,W),bool)
        for j,(d2,par) in enumerate(LMAP):al|=(d2<g*(1+.07*math.sin(t*11+j)))&(par<n-j*9)
        o=(cv2.dilate(al.astype(np.uint8),np.ones((3,3)))>0)&~al;im[o]=(70,6,18);best=np.min([d for d,_ in LMAP],0);pr=LMAP[0][1];v=.50-.16*best+.16*np.sin(pr*.42-t*15+X_*.12)*np.clip(1.1-best,0,1)+.05*NZ;q=ramp(np.clip(v,0,.99),hx('40040e 6a0816 960f1e bc1c28 d8343a f26a5e ffb4a0'),.8);im[al]=q[al]
        if g>.4:
            for i in range(5):
                q=(t*2.3+i/5)%1;x,y=LEAK[0][0][int(q*min(n,100))];im[int(cl(y,0,H-4)):int(cl(y,0,H-4))+4,int(x)-2:int(x)+1]=(255,200,186)
    if hq is not None:
        k=np.zeros((H,W),bool);x0,x1,y0,y1=WT[0]-46,WT[0]+48,WT[1]-34,WT[1]+40
        if hq>=1:
            y_=Y_-.10*(X_-WT[0]);k=(X_>x0)&(X_<x1)&(y_>y0)&(y_<y1);im[np.roll(np.roll(k,4,0),3,1)&~k]=(40,44,30);v=.72+.06*np.sin(X_*1.4)*np.sin(Y_*1.4)+.04*NZ-.10*(Y_-WT[1])/60;im[k]=ramp(np.clip(v,0,.99),hx('6a7a90 98a8bc c4d0dc e6eef4 ffffff'),.8)[k];e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(60,70,96);r=np.hypot((X_-WT[0])/30,(Y_-WT[1]-3)/17)+.12*NZ<min(.9,.4+(t-c['press'])*.4);im[k&r]=(im[k&r]*np.array([.86,.30,.32])).astype(np.uint8)
        gloves(im,lp(-150,0,cl(hq)),1.4*math.sin(t*12) if hq>=1 else 0)
    air(im,t);return im
def glo():
    g=(HA@np.array([.3,.59,.11]))/255.;h,w=g.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];p=hx('0a1444 122066 1c308c 2a48b4 3e66d4 5c88ea 82aaf6 aacafc e4f0ff');return p[np.clip(np.floor((g*1.08-.12)*len(p)+b*.7),0,len(p)-1).astype(int)]
GLO=glo()
def gloves(im,off,jit=0.):
    for ox,oy,sh,sc in((26,-24,.80,1.0),(0,0,1.,1.04)):
        A_=np.float32([[sc,0,WT[0]-150+ox-off*.7],[0,sc,WT[1]-168+oy-off*-.9+jit]]);A_[1,2]=WT[1]-140+oy+off+jit
        a=cv2.warpAffine(GLO,A_,(W,H),flags=0);m=cv2.warpAffine(HMk.astype(np.uint8),A_,(W,H),flags=0)>0;s_=np.roll(np.roll(m,7,0),-4,1);im[s_]=(im[s_]*.5).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,12,40);im[m]=(a[m]*sh).astype(np.uint8)
# ---------- his chest from the side, lying down
def mkghost():
    def pal_(im,p,g=1.):l=(im@np.array([.3,.59,.11]))/255.;return ramp(np.clip(l*g,0,.99),hx(p),.9)
    bg=bgd('060a18 0a1428 10203c 183052 24466c',4,(150,250,150));sk=pal_(GH['skin']['im'],'06141c 0a2430 10384a 1a5062 266c80 38889c 54a8b8 84cad4',.86);m=GH['skin']['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;o&=~m;L=[]
    for l in GH['lung']:
        im=bg.copy();im[m]=sk[m];im[o]=(110,220,230);b=GH['brain'];im[b['m']]=(b['im'][b['m']]*.55).astype(np.uint8);q=GH['tr'];im[q['m']]=q['im'][q['m']];e=cv2.dilate(l['m'].astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,6,14);im[l['m']]=l['im'][l['m']];r=np.rot90(im,1);cv=bg.copy();y=(H-300)//2-10;r=r[:,118:418];cv[y:y+300]=r;cv[:y]=r[:1]*0+bg[:y];L.append(cv)
    return L
GL=mkghost()
_v=GH['stem'];gp=lambda x,y,z:(lambda a:(a[1]-118,300-a[0]+(H-300)//2-10))(apix(_v,(x,y,z)))
GTR=np.array(bez([gp(0,.735,.10),gp(0,.735,.03),gp(0,.70,.012),gp(0,.60,.0),gp(0,.54,-.01)],60))
def chest(t):
    b=sm(t*.85);im=GL[int(round(b*7))].copy()
    pline(im,GTR[:44],[(9,(16,24,44),(0,0)),(6,(150,200,220),(0,0)),(2,(246,253,255),(0,-1))])
    dr=1 if (t*.85)%1<.5 else -1
    for i in range(16):
        q=(t*.9+i/16)%1;q=q if dr>0 else 1-q;x,y=GTR[int(q*59)];_b(im,x,y+2*math.sin(i*3),3.4,AIN if dr>0 else AOUT,(8,16,34))
    x,y=gp(0,.50,-.01);r=np.random.default_rng(3)
    for i in range(26):
        a,d=r.random(2);R=(12+58*d)*(.7+.3*b);_b(im,x+math.cos(a*6.28)*R*1.1+2*math.sin(t*3+i),y+math.sin(a*6.28)*R*.55+2*math.cos(t*3+i),2.6,AIN,(8,16,34))
    air(im,t);return im
# ---------- water that isn't there
WAT=hx('04101e 08203a 0e3658 165078 226e98 3a90b4 62b4cc a0dce4 e6fcfc')
def water(im,t,y0):
    s=y0+4*np.sin(X_*.05+t*3)+2.5*np.sin(X_*.13-t*4.2);k=Y_>s;xs=np.clip((X_+2.5*np.sin(Y_*.09+t*4)).astype(int),0,W-1);w=im[Y_.astype(int),xs];l=(w@np.array([.3,.59,.11]))/255.;dp=(Y_-s)/H;ca=.07*np.sin(X_*.10+3*np.sin(Y_*.05+t*1.4)+t)*np.sin(Y_*.11-t*1.2);q=ramp(np.clip(.10+l*.68-.30*dp+ca,0,.99),WAT,.9);im[k]=q[k]
    for j,cc in((0,(240,255,255)),(1,(160,226,236)),(4,(98,180,204))):e=np.abs(Y_-s-j*1.6)<.8;im[e]=cc
def pan(L):return lambda t:keys(t,L)
def addv(k,d):return [k[0]+d[0],k[1]+d[1],k[2]]
def hookim(t):
    q=1-(1-cl(t/.50))**2.2;dz=-.62*(1-q);dx,dy,z=mv('CH',0,dz);w=.10*math.sin(t*26)*(1-q);dq=mv('CH',0,dz*1.12);b=rH[3 if t<.75 else 2 if t<.95 else 1 if t<1.15 else 0]
    im=comp(b,(lH[lidx(t)],dx+w*30+15,dy,z),(qi(t,qH),dq[0]-w*30-13,dq[1],dq[2]));strobe(im,b,t);air(im,t);return im,dx,dy
def frame(t):
    if t<c['one']:                                   # two trolleys burst in
        im,dx,dy=hookim(t);sh=shake(t-.42,8);r=1.5*math.sin(t*57);v,p=view(im,*addv(keys(t,[(0,(158,160,1.12)),(.45,(158,232,1.11)),(c['one']-.1,(158,226,1.13)),(c['one'],(110,200,1.7))]),(sh[0]+r,sh[1]+math.cos(t*49))))
        i=lidx(t);x,y=P['lCH'][i];waves(v,*p(x+dx+26,y+dy),t,a0=-1.35,a1=.42,R=200,n=4);LB(v,t,.0,c['one']-.04,'TWO MEN','ONE CRASH')
    elif t<c['sil']:
        a=c['one'];im=loudf(t);r=(3*math.sin(t*67),3*math.cos(t*59));v,p=view(im,*addv(keys(t,[(a,(150,236,1.12)),(c['sil'],(150,226,1.34))]),r));x,y=150,232
        for s_ in(0,math.pi):waves(v,*p(150,236),t,a0=s_-.8,a1=s_+.8,R=170,n=3,sp=2.4,th=4)
        LB(v,t,a+.02,c['sil']-.04,'ONE IS','SCREAMING',None,GOLD)
    elif t<c['who']:
        a=c['sil'];im,X,Y=greyf(t);im=im.copy();air(im,t,(255,255,255),10);v,p=view(im,*keys(t,[(a,(150,226,1.14)),(c['who'],(150,222,1.19))]));bubs(v,*p(X+6,Y-3),t,3,3,16);LB(v,t,a+.02,c['who']-.04,'ONE IS','SILENT',None,GRY)
    elif t<c['every']:
        a=c['who'];im=bay(t);v,p=view(im,*keys(t,[(a,(146,240,1.34)),(c['every'],(146,244,1.24))]));x,y=P['lCW'][lidx(t)];waves(v,*p(x+8,y),t,a0=-1.2,a1=.8,R=150,n=3);bubs(v,*p(*P['qCW']),t,2,2,12);LB(v,t,a+.02,c['every']-.04,'WHO DO YOU','RUN TO?')
    elif t<c['thigh']:                               # everyone runs to the noise
        a=c['every'];q=t-a;T=[(1.25-2.6*q,-.40),(1.62-2.6*q,.03),(2.10-2.6*q,-.93)];run=[x for x,e in T if x>e and x<1.6];left=[x<=e for x,e in T];im=bay(t,left=left,run=run);v,p=view(im,*keys(t,[(a,(156,220,1.16)),(a+.5,(150,220,1.16)),(c['thigh'],(112,226,1.42))]));x,y=P['lCW'][lidx(t)];waves(v,*p(x+8,y),t,a0=-1.6,a1=-.2,R=110,n=3);LB(v,t,a+.04,c['thigh']-.04,'EVERYONE RUNS','TO THE NOISE',None,GOLD)
    elif t<c['shout']:
        a=c['thigh'];im=comp(rT[0],tT[int(t*7)%4]);air(im,t);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['shout'],(150,222,1.46))]));LB(v,t,a+.04,c['shout']-.04,'HIS THIGH','IS CUT OPEN',p(WT[0]+2,WT[1]+4))
    elif t<c['think']:
        a=c['shout'];im=bay(t,left=[1,1,1]);r=(2*math.sin(t*61),2*math.cos(t*53));v,p=view(im,*addv(keys(t,[(a,(92,240,1.5)),(c['think'],(92,214,2.1))]),r));x,y=P['lCW'][lidx(t)];waves(v,*p(x,y),t,a0=-2.2,a1=-.9,R=150,n=3,sp=2.2,th=4);waves(v,*p(x,y),t,a0=.6,a1=2.5,R=150,n=3,sp=2.2,th=4);LB(v,t,a+.04,c['think']-.04,"HE'S SHOUTING",'AT ALL OF YOU',None,GOLD)
    elif t<c['need']:                                # follow the shout back into the mouth
        a=c['think'];b=c['need'];im=loudf(a,1.);air(im,t,(255,230,160));v,p=view(im,*keys(t,[(a,(150,230,1.16)),(b-.45,(150,236,1.5)),(b,(150,246,4.2))]))
        for s_ in(0,math.pi):waves(v,*p(150,240),t,a0=s_-.8,a1=s_+.8,R=190,n=4,sp=1.0,th=4,rev_=True)
        LB(v,t,a+.04,b-.12,'THINK ABOUT','THAT SHOUT',None,GOLD);hud(v,t)
    elif t<c['hurt']:                                # his airway, open
        a=c['need'];d=SEC['L'];im=d['im'].copy();dr=1 if (t<c['aout'] or c['past']+.55<t) else -1
        if t<c['ain']:dr=1
        n=int(46*ss(t,a-.1,a+.5));flow(im,AL,WL,t,dr,n,AIN if dr>0 else AOUT,4.4,.62);air(im,t,(120,150,200))
        th_=pL(9,4);v,p=view(im,*keys(t,[(a,(196,230,1.7)),(a+.7,(156,236,1.14)),(c['aout'],(156,240,1.18)),(c['past'],(140,236,1.3)),(c['past']+.5,(110,232,1.75)),(c['hurt'],(110,238,1.85))]))
        LB(v,t,a+.04,c['ain']-.04,'A SHOUT','NEEDS AIR',None,BLU);LB(v,t,c['ain'],c['aout']-.02,'AIR IN','',None,BLU);LB(v,t,c['aout'],c['past']-.04,'AIR OUT','',None,GOLD);LB(v,t,c['past'],c['hurt']-.04,'THROUGH','A CLEAR THROAT',p(*th_),GRN);hud(v,t,1)
    elif t<c['go']:
        a=c['hurt'];im=bay(t,left=[1,1,1]);v,p=view(im,*keys(t,[(a,(100,262,1.40)),(c['nowb'],(100,240,1.46)),(c['go']-.06,(100,236,1.52)),(c['go'],(150,240,1.4))]));LB(v,t,a+.04,c['nowb']-.04,"HE'S HURT",'');LB(v,t,c['nowb'],c['go']-.06,'BUT RIGHT NOW',"HE'S BREATHING",None,GRN);hud(v,t,1)
        z=card(v,t-a-.12,'TREAT THE','BLOODY ONE FIRST',70);cross(v,t-c['brea']+.38,*z)
    elif t<c['grey']:                                # the quiet one, alone
        a=c['go'];im=bay(t,left=[1,1,1]);v,p=view(im,*keys(t,[(a-.05,(110,236,1.45)),(a+.42,(214,246,1.5)),(c['grey'],(218,238,1.9))]));x,y=P['lCW'][lidx(t)];waves(v,*p(x+8,y),t,a0=-1.2,a1=.6,R=110,n=3,th=2);bubs(v,*p(*P['qCW']),t,3,3,20);LB(v,t,a+.30,c['grey']-.04,'NOW THE','QUIET ONE',None,GRY);hud(v,t,0)
    elif t<c['call']:
        a=c['grey'];im,X,Y=greyf(t);im=im.copy();air(im,t,(255,255,255),10);v,p=view(im,*keys(t,[(a,(150,226,1.2)),(c['call'],(150,220,1.32))]));bubs(v,*p(X+6,Y-3),t,3,3,18);LB(v,t,a+.02,c['call']-.04,"HE'S GREY",'',None,GRY);hud(v,t,0)
    elif t<c['deep']:                                # you call, nothing answers
        a=c['call'];b=c['noth'];im=comp(rC[0],qi(t,qC));air(im,t);v,p=view(im,*keys(t,[(a,(150,236,1.14)),(c['deep'],(160,226,1.42))]))
        if t<b+.35:
            f=1-ss(t,b-.1,b+.35)
            for i in range(3):
                q=((t-a)*1.25-i*.28)
                if 0<q<1.05:r=30+190*q;cv2.ellipse(v,(150,20),(int(r),int(r)),0,50,130,(18,14,30),6);cv2.ellipse(v,(150,20),(int(r),int(r)),0,50,130,(120,226,246) if f>.4 else (90,120,140),3)
        x,y=p(*P['qCC']);bubs(v,x+4,y-4,t,3,3,18);LB(v,t,a+.02,b-.02,'YOU CALL HIM','',None,BLU);LB(v,t,b,c['deep']-.04,'NOTHING','COMES BACK',None,GRY);hud(v,t,0)
    elif t<c['soft']:                                # inside his throat
        a,m_,g,b,w,z=c['deep'],c['mus'],c['tong'],c['pool'],c['bub'],c['gurg'];k=.18*ss(t,m_,m_+.6)+.82*ss(t,g+.35,c['back']+.35);lev=12.*ss(t,b+.05,w+.3);im,d=secq(t,k,lev,n=int(20*(1-ss(t,g+.4,c['back']+.2))),blow=ss(t,w,w+.4))
        if t>w and math.sin(t*5.2)>0:flow(im,AQ[96:].repeat(4,0)[:140],WQ[96:].repeat(4)[:140],t,1,6,AIN,2.6,.8,d['air'])
        thx,thy=pQ(4,8);v,p=view(im,*addv(keys(t,[(a,(150,250,1.12)),(m_,(150,244,1.2)),(g,(150,236,1.34)),(b,(150,262,1.5)),(w,(158,278,1.8)),(z,(168,284,2.0)),(c['soft'],(176,286,2.5))]),(0,.8*math.sin(t*31) if t>w else 0)))
        LB(v,t,a+.02,m_-.04,'DEEPLY OUT','',None,GRY);LB(v,t,m_,g-.04,'HIS MUSCLES','LET GO',p(*pQ(44,20)));LB(v,t,g,b-.04,'HIS TONGUE','SLIDES BACK',p(*pQ(lp(22,8,k),14)));LB(v,t,b,w-.04,'BLOOD POOLS','BEHIND IT',p(*pQ(4,-13)));LB(v,t,w,z-.04,'EVERY BREATH','BUBBLES THROUGH',None,BLU);LB(v,t,z,c['soft']-.04,"THAT'S THE",'GURGLE',p(*pQ(6,-18)));hud(v,t,0)
        if t>b and int(t*5)%2:edge(v,(224,30,50))
    elif t<c['drown']:
        a=c['soft'];im=bay(t,left=[1,1,1]);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['drown'],(196,236,1.42))]));x,y=P['lCW'][lidx(t)];waves(v,*p(x+8,y),t,a0=-1.7,a1=-.1,R=150,n=4);bubs(v,*p(*P['qCW']),t,4,3,22);LB(v,t,a+.02,c['drown']-.03,'THE SOFTEST SOUND','IN THE ROOM',None,GRY);hud(v,t)
    elif t<c['clear']:
        a=c['drown'];im,X,Y=greyf(t);im=im.copy();y0=lp(500,96,ss(t,a-.15,c['dry']+.55));water(im,t,y0);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['clear'],(150,226,1.26))]))
        if y0<Y:bubs(v,*p(X+2,Y-4),t*1.3,8,9,150,(210,246,250))
        LB(v,t,a+.02,c['dry']-.03,"HE'S DROWNING",'',None,BLU);LB(v,t,c['dry'],c['clear']-.03,'ON DRY LAND','',None,BLU);hud(v,t,0)
        if int(t*5)%2:edge(v,(224,30,50))
    elif t<c['neck']:                                # suction, blade, tube
        a,b,z=c['clear'],c['tube'],c['into'];lift=ss(t,b-.15,b+.35);lev=12.*(1-ss(t,a+.18,b+.1));d_=1-2*lift;im,d=secq(t,d_,lev,blow=1-ss(t,a+.15,a+.4));sq=ss(t,a-.12,a+.14)*(1-ss(t,b+.02,b+.24));q=ss(t,b+.18,z+.42)
        if sq>0:sucker(im,sq,t,t>a+.1)
        if q>0:ett(im,q*.985,ss(t,z+.42,z+.6))
        if t>b-.2 and t<c['neck']:blade(im,ss(t,b-.2,b+.2)*(1-ss(t,z+.50,z+.75)))
        if t>z+.6:flow(im,ETT[np.linspace(0,159,140).astype(int)],WQ*0+2.4,t,1,18,AIN,3.,.9)
        v,p=view(im,*keys(t,[(a,(150,226,1.36)),(b,(150,214,1.30)),(z,(158,214,1.34)),(z+.45,(196,236,1.75)),(c['neck'],(196,238,1.62))]));LB(v,t,a+.02,b-.03,'CLEAR IT','',None,GRN);LB(v,t,b,c['neck']-.04,'TUBE INTO','HIS WINDPIPE',p(*pQ(14,-54)) if t>z+.4 else None,GRN);hud(v,t,0)
    elif t<c['exc']:                                 # hands hold the neck in line
        a=c['neck'];im=holdim(t);v,p=view(im,*keys(t,[(a,(156,190,1.14)),(c['exc'],(158,214,1.5))]));LB(v,t,a+.04,c['exc']-.04,'SOMEBODY HOLDS','HIS NECK STILL',None,GRN);hud(v,t,0)
    elif t<c['aw']:                                  # the exception
        a,b,z=c['exc'],c['pour'],c['press'];fl=(ss(t,b-.3,b+.55),(1.15*ss(t,b-.3,b+.1))*(1-ss(t,z+.05,z+.4)));fl=(fl[0],max(fl[1],.02));hq=None if t<z-.18 else ss(t,z-.18,z+.10);im=leg(t,fl,hq);s_=shake(t-z-.08,7);v,p=view(im,*addv(keys(t,[(a,(150,214,1.14)),(b,(150,226,1.2)),(z,(150,232,1.36)),(c['aw'],(150,220,1.46))]),s_));LB(v,t,a+.02,b-.03,'ONE EXCEPTION','');LB(v,t,b,z-.03,'BLOOD POURING','OUT OF A WOUND',p(*WT));LB(v,t,z,c['aw']-.03,'PRESS ON THAT','FIRST')
        if b<t<z and int(t*6)%2:edge(v,(224,30,50))
        if t>a+.25:strip(v,t)
    elif t<c['br']:
        a=c['aw'];im,d=secq(t,-1.,0);ett(im,.985,1.);flow(im,ETT[np.linspace(0,159,140).astype(int)],WQ*0+2.4,t,1 if math.sin(t*4)>-.2 else -1,20,AIN,3.,.8);v,p=view(im,*keys(t,[(a,(150,224,1.22)),(c['br'],(170,232,1.42))]));LB(v,t,a+.02,c['br']-.03,'THEN','THE AIRWAY',None,GRN);strip(v,t)
    elif t<c['rest']:
        a=c['br'];im=chest(t);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['rest'],(150,250,1.28))]));LB(v,t,a+.02,c['rest']-.03,'THEN','THE BREATHING',None,GRN);strip(v,t)
    elif t<c['scream']:
        a=c['rest'];im=bay(t,dress=True,right=True);v,p=view(im,*keys(t,[(a,(160,244,1.24)),(c['scream'],(190,244,1.36))]));LB(v,t,a+.02,c['scream']-.03,'THEN','THE REST',None,GRN);strip(v,t)
    elif t<c['gm']:                                  # he is still shouting, and he is fine
        a=c['scream'];im=bay(t,dress=True,right=True);r=(1.2*math.sin(t*57),1.2*math.cos(t*49));v,p=view(im,*addv(keys(t,[(a,(100,244,1.62)),(c['still'],(104,240,1.5)),(c['gm'],(110,240,1.38))]),r));x,y=P['lCW'][lidx(t)];waves(v,*p(x+8,y),t,a0=-2.6,a1=.5,R=170,n=4);LB(v,t,a+.02,c['still']-.03,'THE SCREAM','',None,GOLD);LB(v,t,c['still'],c['gm']-.03,'STILL THERE','IN A MINUTE',None,GOLD)
    else:                                            # the last bubble
        a=c['gm'];e=c['nott']+.12;im,X,Y=greyf(t);im=im.copy();k=ss(t,a+.1,e+.2);im=(im*(1-k*np.array([.62,.55,.38]))).astype(np.uint8);air(im,t,(150,170,200),10);z=DUR-.30;v,p=view(im,*keys(t,[(a,(150,224,1.16)),(z,(150,232,1.40)),(DUR,(150,234,1.44))]));x,y=p(X+6,Y-3)
        if t<e:
            r=int(lp(3,13,ss(t,a,e-.05)));yy=int(y-r-2);cv2.circle(v,(x,yy),r+1,(14,16,30),2);cv2.circle(v,(x,yy),r,(170,220,240),1);v[yy-r//2:yy-r//2+2,x-r//2:x-r//2+3]=(255,255,255)
        elif t<e+.22:
            for i in range(9):aa=i*.7;r=14+60*(t-e);cv2.line(v,(int(x+math.cos(aa)*r),int(y-15+math.sin(aa)*r)),(int(x+math.cos(aa)*(r+6)),int(y-15+math.sin(aa)*(r+6))),(190,230,246),2)
        LB(v,t,a+.02,DUR-.29,'THE GURGLE','MIGHT NOT',None,GRY)
        if t>DUR-.27:                                # the doors again
            q=(t-DUR+.27)/.27;b_=rH[min(2,int(q*3.4))];im=b_['im'].copy();strobe(im,b_,t);s_=shake(t-DUR+.27,5);v,p=view(im,158+s_[0],160+s_[1],1.12)
    return cuts(v,t,C,['one','sil','who','thigh','shout','need','hurt','grey','call','deep','soft','drown','clear','neck','exc','aw','br','rest','gm',DUR-.27])
def tubew(im):
    x,y=(int(q) for q in P['qCW']);Q=np.array([(x,y),(x+3,y-9),(x+14,y-13),(x+30,y-10)]);pline(im,Q,[(5,(16,24,44),(0,0)),(3,(170,214,232),(0,0)),(1,(248,254,255),(0,-1))])
def holdim(t):
    im=comp(rC[0],qi(t,qC,.8),mC[int(t*1.6)%2]);x,y=P['qCC'];Q=np.array(bez([(x,y),(x+6,y-14),(x+40,y-20),(x+92,y+16),(x+150,y+70)],30));pline(im,Q[:12],[(11,(16,24,44),(0,0)),(8,(150,196,216),(0,0)),(3,(246,253,255),(-1,-2))]);pline(im,Q[11:],[(16,(16,24,44),(0,0)),(12,(96,150,190),(0,0)),(5,(190,226,240),(0,-2))])
    for i in range(12,30,2):a=Q[i];cv2.circle(im,(int(a[0]),int(a[1])),1,(40,70,110),-1)
    x,y=Q[11];cv2.rectangle(im,(int(x)-5,int(y)-8),(int(x)+5,int(y)+8),(16,24,44),-1);cv2.rectangle(im,(int(x)-3,int(y)-6),(int(x)+3,int(y)+6),(70,150,230),-1)
    m=((X_-P['qCC'][0])/22)**2+((Y_-P['qCC'][1])/5)**2<1;m&=(np.abs(X_-P['qCC'][0])>6);im[m]=np.where((TILE<.5)[...,None],(236,242,246),(206,216,226))[m]      # tape
    air(im,t);return im
if __name__=='__main__':main('quietman',frame,DUR,sys.argv)
