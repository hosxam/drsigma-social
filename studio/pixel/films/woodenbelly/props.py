"""the places around the section: bay with a wooden belly, cab, street, dashboard, glass body, films, drip, shutter"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/woodenbelly']
from sec import *
X,Y=X_,Y_;RM=BMt(H,W);dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
MID,CLO,SOLO,FACE=pk('mid'),pk('close'),pk('solo'),pk('face')
def _fld(o):A=o['A'];d=np.hypot(A[...,0]/1.05,(A[...,1]-.205)*.80);d=np.where(o['k'],d,9.);d[np.abs(A[...,0])>np.interp(A[...,1],[-.1,.1,.3,.45,.5],[.3,.26,.195,.17,.165])]=9;return d
for L_ in(MID,CLO,SOLO,FACE):
    for o in L_:o['d']=_fld(o)
def trace(im,o,t):
    s=np.zeros((60,96,3),np.uint8);s[:]=(5,18,16);s[::10]=(9,36,32);s[:,::12]=(9,36,32)
    for y0,a,c,f in((20,14,(90,240,170),1.9),(46,5,(250,190,80),.5)):
        p=[]
        for i in range(92):q=((t-(92-i)/92*2.4)*f)%1;h=(math.exp(-((q-.3)/.025)**2)-.25*math.exp(-((q-.36)/.03)**2)+.22*math.exp(-((q-.6)/.07)**2)) if f>1 else .5+.5*math.sin(q*6.28);p.append((2+i,int(y0-a*h+a*.4)))
        cv2.polylines(s,[np.array(p,np.int32)],False,c,1)
    A=cv2.getPerspectiveTransform(np.float32([(0,0),(96,0),(96,60),(0,60)]),o['lcd'].astype(np.float32));a=cv2.warpPerspective(s,A,(W,H),flags=0);im[o['mlcd']]=a[o['mlcd']]
def bay(o,t,wood=0.,red=0.,ring=None):
    """wood: radius (metres) of belly that has turned to planks"""
    im=o['im'].copy()
    if wood>0:
        k=o['d']<wood*(1+.10*(RM-.5)*2);im[k]=o['wd'][k];e=(np.abs(o['d']-wood)<.006)&(wood<.26);im[e]=(255,226,150)
    if red>0:im=np.clip(im.astype(np.int16)+(o['r']*(red*.9)).astype(np.int16),0,255).astype(np.uint8)
    if red>.05:
        k=(o['d']<.12*red+.02)&(RM<.55*red);im[k]=np.clip(im[k]*.4+np.array([255,60,36])*.7,0,255).astype(np.uint8)
    if o['mlcd'].sum()>200:trace(im,o,t)
    return im
def knock(v,x,y,q):
    """wooden knock lines"""
    if not 0<=q<.24:return
    for i in range(9):
        a=-3.0+i*.36;r0=22+130*q;r1=r0+16*(1-q/.24)+5
        for th,c in((6,(30,12,6)),(3,(255,226,140) if i%2 else (255,250,230))):cv2.line(v,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a)*.8)),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a)*.8)),c,th)
# ---------------- night street
def bokeh(t,vp=(150,190),seed=3,back=True,n=46):
    v=.20+.08*noise(H,W,26,5)+.34*np.exp(-((Y-vp[1])/46.)**2);im=ramp(np.clip(v,0,.99),hx('05070e 0a101c 111b2c 1b2a3e 2c3c50'),.9).astype(np.uint8);r=np.random.default_rng(seed)
    for i in range(n):
        q=(r.random()+(-t if back else t)*(.32+.2*r.random()))%1;z=q**2.2;a=r.uniform(-math.pi,0) if i%4 else r.uniform(0,math.pi);R=18+z*330;x,y=vp[0]+R*math.cos(a)*1.1,vp[1]+R*math.sin(a)*.62;s=int(2+z*13);c=((255,176,70),(255,214,130),(90,220,190),(255,96,70),(250,240,214))[i%5]
        cv2.circle(im,(int(x),int(y)),s,tuple(int(k*.45) for k in c),-1);cv2.circle(im,(int(x),int(y)),max(1,s-2),tuple(int(k*(.95 if s<6 else .72)) for k in c),-1)
        if s>6:cv2.circle(im,(int(x),int(y)),s-2,c,1)
    return im
TAXI,DASH=pk('taxi'),pk('dash')
def lamps(t,per=.95):return max(0,math.sin(2*math.pi*(t/per)))**2
def cab(i,t,red=0.):
    o=TAXI[i];im=(o['f'].astype(np.int16)+(o['s']*(.25+.75*lamps(t))).astype(np.int16)+(o['r']*(.42+.05*math.sin(t*9))).astype(np.int16)).clip(0,255).astype(np.uint8);b=bokeh(t);im[~o['m']]=b[~o['m']]
    if red>0:x,y=o['pt'];d=np.hypot(X-x,(Y-y)*1.2)/(38*red);k=(d<1)&(RM<.9*(1-d));im[k]=np.clip(im[k]*.45+np.array([255,90,40])*.62,0,255).astype(np.uint8)
    # dashboard rim in front of us with the meter
    yy=414+.0012*(X-150)**2;k=Y>yy;v=.40-.004*(Y-yy)+.05*noise(H,W,2,3)+.25*lamps(t)*np.exp(-((X-250)/90)**2);im[k]=ramp(np.clip(v,0,.99),hx('050508 0d0d14 171722 242431 353544 4c4a58'),.8)[k];im[np.abs(Y-yy)<1.3]=(110,104,120)
    return im
def dash(n,t):
    o=DASH[n];im=((o['f']*np.array([.92,.74,.58])).astype(np.int16)+(o['s']*(.45+.85*lamps(t,.8))).astype(np.int16)).clip(0,255).astype(np.uint8);b=bokeh(t,(150,150),7,False);im[~o['m']]=b[~o['m']];return im
def _sky():
    r=np.random.default_rng(8);w=700;im=np.zeros((H,w,3),np.uint8);yy,xx=np.mgrid[0:H,0:w];b=np.tile(B8+.5,(H//8+1,w//8+1))[:H,:w];p=hx('060a16 0a1424 122236 1c344a 2c4a5c 4a6664 7c7a5c');v=.08+.78*(yy/330.)**1.6;im[:]=p[np.clip((v*7+b*.9-.4),0,6).astype(int)]
    for lay,(c,y0,wd) in enumerate((((12,24,40),150,(20,44)),((8,15,28),210,(26,58)))):
        x=-10
        while x<w:
            q=int(r.integers(*wd));top=int(y0+r.integers(-60,56));im[top:340,max(0,x):max(0,x+q)]=c
            if r.random()<.35:cv2.line(im,(x+q//2,top),(x+q//2,top-26),c,2)
            for a in range(top+6,330,9):
                for d in range(x+4,x+q-4,7):
                    if r.random()<.40 and 0<=d<w-4:im[a:a+4,d:d+3]=((250,190,90),(255,226,150),(110,200,190))[r.integers(3)] if lay else (120,100,70)
            x+=q+int(r.integers(0,5))
    return im
SKY=_sky()
def street(t):
    """the taxi driving through the night city, side on"""
    s=int(t*34)%400;im=SKY[:,s:s+W].copy();n=noise(H,W,2,3)
    k=Y>336;v=.36-.0011*(Y-336)+.05*n+.10*np.sin(Y*.9)*(Y<352);im[k]=ramp(np.clip(v,0,.99),hx('08090e 12141c 1e212b 2c303c 40444f'),.85)[k];im[334:338]=(120,112,100)
    for i in range(-1,5):x=int(i*90-(t*330)%90);cv2.rectangle(im,(x,452),(x+46,457),(206,196,160),-1)
    for i in range(3):
        x=int(330-((t*260+i*170)%510));cv2.rectangle(im,(x-2,70),(x+2,338),(20,20,30),-1);cv2.line(im,(x,72),(x-34,62),(20,20,30),4);cv2.ellipse(im,(x-38,64),(11,4),0,0,360,(255,226,150),-1)
        d=np.abs(X-(x-38))/(6+.30*(Y-66).clip(0));k=(Y>66)&(Y<430)&(d<1)&(RM<.30*(1-d));im[k]=np.clip(im[k]*.55+np.array([255,190,96])*.5,0,255).astype(np.uint8)
    bx,by=150,392+int(round(.8*math.sin(t*21)));sh=np.hypot((X-bx)/124,(Y-430)/11)<1;im[sh]=(im[sh]*.35).astype(np.uint8)
    P=lambda q:np.array([(bx+a,by+b) for a,b in q],np.int32);body=[(-116,24),(-118,2),(-112,-12),(-74,-20),(-46,-56),(-34,-62),(34,-62),(48,-57),(78,-20),(104,-15),(116,-4),(118,24),(96,32),(-96,32)];m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P(body)],1);m=m>0;u=Y-by
    v=np.where(u<-20,.80-.004*(u+62),np.where(u<4,.88-.012*(u+20),.50-.010*(u-4)))+.04*n+.10*(np.abs(u+16)<1.6)+.05*np.sin(X*.02);im[dil(m,5)]=(10,8,14);im[m]=ramp(np.clip(v,0,.99),hx('3a1a06 6a340a 9c5410 cc7c1c f0a834 fccc64 ffe8a4 fffbe4'),.75)[m];k=m&(np.abs(u-6)<5);im[k]=np.where(((X+Y*0-bx)//6%2==0)[k][:,None]^((u>6)[k][:,None]),(24,20,28),(250,240,220))
    for q in([(-66,-22),(-42,-52),(-32,-56),(-4,-56),(-4,-22)],[(4,-56),(32,-56),(42,-52),(68,-22),(4,-22)]):
        w=np.zeros((H,W),np.uint8);cv2.fillPoly(w,[P(q)],1);w=w>0;im[dil(w)]=(12,10,16);vv=.34+.35*(((X+Y*.8+t*200)%130)<26)+.03*n;im[w]=ramp(np.clip(vv,0,.99),hx('0a1420 142434 20384a 345466 5c8290 9cc0c4'),.7)[w]
        if q[0][0]>0:                                    # the driver behind the glass
            for c,(cx,cy,rx,ry) in(((150,78,38),(27,-22,15,17)),((206,140,96),(29,-42,7,9)),((16,12,18),(28,-47,8,6)),((16,12,18),(31,-36,5,4))):
                z=w&(np.hypot((X-bx-cx)/rx,(Y-by-cy)/ry)<1);im[z]=c
    for x in(-72,74):
        for r_,c in((21,(8,6,12)),(18,(26,26,36)),(11,(150,150,164)),(9,(84,84,100)),(3,(210,210,220))):cv2.circle(im,(bx+x,by+28),r_,c,-1)
        for j in range(5):a=t*20+j*1.2566;cv2.line(im,(bx+x,by+28),(int(bx+x+9*math.cos(a)),int(by+28+9*math.sin(a))),(190,190,204),2)
    cv2.line(im,(bx,by-22),(bx,by+22),(120,66,14),1);cv2.line(im,(bx+10,by-8),(bx+22,by-8),(60,34,14),2);cv2.line(im,(bx-62,by-8),(bx-50,by-8),(60,34,14),2);cv2.ellipse(im,(bx+111,by-4),(6,6),0,0,360,(255,252,226),-1);cv2.rectangle(im,(bx-118,by-6),(bx-112,by+6),(255,60,50),-1)
    d=(X-bx-116);k=(d>0)&(np.abs(Y-by-6-d*.10)<6+d*.42)&(RM<.55*np.exp(-d/70));im[k]=np.clip(im[k]*.6+np.array([255,236,170])*.5,0,255).astype(np.uint8)
    im[by-86:by-63,bx-36:bx+36]=(12,10,16);im[by-84:by-65,bx-34:bx+34]=(255,214,96);txt(im,(bx,by-74),'TAXI',VT(32),(60,20,10),'mm');return im
# ---------------- glass body with the real organs
_g=pickle.load(open('/home/claude/px/vid/nightbiscuit/a/glass.pkl','rb'))
def _gw(D,skin):
    h,w=D['gut']['m'].shape;yy,xx=np.mgrid[0:h,0:w];b=BMt(h,w);v=.22+.09*noise(h,w,40,3)+.18*np.exp(-((xx-w*.5)**2+(yy-h*.7)**2)/(2*(h*.25)**2));p=hx('0a0d08 12180e 1c2616 28361f 38492b');im=p[np.clip(v*5+b*.9-.3,0,4).astype(int)].astype(np.uint8)
    if skin:
        d=D['skin'];m=d['m'];q=(d['im']@np.array([.3,.59,.11]))/255;p=hx('0e1a16 16281f 20392c 2c4b3a 3b604a 527c60');im[m]=p[np.clip(q*4.2+b*.8-.3,0,5).astype(int)][m];e=dil(m)&~cv2.erode(m.astype(np.uint8),np.ones((3,3))).astype(bool);im[e]=(150,230,190)
    for k,f in((('lung',(.50,.60,.55)),) if skin else ())+(('colon',(.46,.58,.44)),('jej',(.46,.58,.44)),('panc',(.70,.72,.42)),('liver',(.60,.54,.42)),('gut',(1.,1.,1.))):
        d=D[k];im[d['m']]=np.clip(d['im'][d['m']]*np.array(f),0,255).astype(np.uint8)
    return im
GW_,GN_=_gw(_g['wide'],True),_gw(_g['near'],False);CAPW,CAPN=(212,642),(96,250);RDN=_g['near']['road']
def sore(im,x,y,t,s=1.,leak=False):
    r=int(9*s+1.2*math.sin(t*8));yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];d=np.hypot(xx-x,(yy-y)*1.15);k=(d<r*2.4)&(BMt(*d.shape)<.8*(1-d/(r*2.4)));im[k]=np.clip(im[k]*.4+np.array([255,60,30])*.65,0,255).astype(np.uint8);im[d<r+1]=(90,8,14);im[d<r]=(246,222,140);im[d<r*.62]=(60,6,12)
    if leak:
        for i in range(10):q=(t*1.3+i*.1)%1;drop_near(im,x+math.sin(i*2.4)*26*q,y-10*q+60*q*q,3-1.5*q)
def drop_near(im,x,y,r):cv2.circle(im,(int(x),int(y)),int(r)+1,(40,60,8),-1);cv2.circle(im,(int(x),int(y)),max(1,int(r)),(206,240,90),-1)
def scope(im,q,t):
    """a camera tube down the gullet, through the stomach, to the outlet"""
    P=[(float(a),float(b)) for a,b in RDN[:82] if b>-60];n=max(2,int(len(P)*q));p=np.array(P[:n]).round().astype(np.int32)
    for w,c in((17,(8,8,12)),(13,(40,42,54)),(5,(92,98,116)),(1,(180,188,204))):cv2.polylines(im,[p-(0 if w>5 else 2)],False,c,w)
    for i in range(6,n,6):cv2.circle(im,tuple(int(a) for a in P[i]),6,(18,18,26),1)
    x,y=P[n-1];a=math.atan2(y-P[n-2][1],x-P[n-2][0]);cv2.circle(im,(int(x),int(y)),9,(8,8,12),-1);cv2.circle(im,(int(x),int(y)),6,(120,210,240),-1);cv2.circle(im,(int(x)-2,int(y)-2),2,(255,255,255),-1)
    yy,xx=np.mgrid[0:H,0:W];dx,dy=xx-x,yy-y;d=np.hypot(dx,dy);g=np.abs((np.arctan2(dy,dx)-a+math.pi)%(2*math.pi)-math.pi);k=(d<74)&(g<.45)&(RM<.6*(1-d/74));im[k]=np.clip(im[k]*.6+np.array([200,240,255])*.45,0,255).astype(np.uint8)
# ---------------- films on the light box
XR=pk('xray')
def film_(k='air',ang=0.,rev=1.,t=0.,dx=0):
    im=np.zeros((H,W,3),np.uint8);im[:]=(9,16,15);a=XR['clear'].copy()
    if k=='air':
        x0=int(50+90*rev);a[:,:x0]=XR['air'][:,:x0]
    cv2.rectangle(a,(14,60),(36,92),(4,8,8),-1);txt(a,(25,76),'R',VT(32),(236,250,240),'mm');a[:3]=a[-3:]=(150,176,164);a[:,:3]=a[:,-3:]=(150,176,164)
    s=1.-.30*abs(math.sin(math.radians(ang)));A=cv2.getRotationMatrix2D((150,260),ang,s);A[0,2]+=dx;w=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(np.ones((H,W),np.uint8),A,(W,H),flags=0)>0;im[m]=w[m];return im
def bubbles(im,q):
    """free air rises to the highest point as he sits up"""
    r=np.random.default_rng(2)
    for i in range(22):
        s=cl(q*1.7-r.random()*.7);x0,y0=r.uniform(70,190),r.uniform(380,480);x1=r.uniform(66,122);y1=float(XR['dome'][int(x1)])+6
        if 0<s<1:x,y=lp(x0,x1,s),lp(y0,y1,s);rr=r.uniform(2,5);cv2.circle(im,(int(x),int(y)),int(rr)+1,(210,226,216),-1);cv2.circle(im,(int(x),int(y)),int(rr),(20,38,34),-1)
# ---------------- drip stand
def _bag(im,cx,y0,w,h,lv,pal,t,name,col):
    d=np.maximum(np.abs(X-cx)/(w/2),np.abs(Y-(y0+h/2))/(h/2));e=(np.abs((X-cx)/(w/2))**5+np.abs((Y-y0-h/2)/(h/2))**7);m=e<1;s=np.roll(np.roll(m,10,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[dil(m,5)]=(8,14,18);yl=y0+h*(1-lv)+1.8*np.sin(X*.12+t*4);v=.58+.22*np.sin((X-cx)/(w/2)*1.6+1.3)+.05*noise(H,W,3,4)-.10*(np.abs(X-cx)>w*.42);p=hx(pal);im[m]=ramp(np.clip(v-.30*(Y<yl),0,.99),p,.75)[m];k=m&(np.abs(Y-yl)<1.3);im[k]=p[-1];k=m&(np.abs(X-cx+w*.36)<2.5)&(np.abs(Y-y0-h*.5)<h*.36);im[k]=(255,255,250)
    ly=int(y0+h*.40);im[ly:ly+40,int(cx-w*.36):int(cx+w*.42)]=(244,240,226);im[ly:ly+5,int(cx-w*.36):int(cx+w*.42)]=col;
    if name:txt(im,(int(cx+w*.03),ly+23),name,VT(32),(30,26,40),'mm')
    else:[cv2.line(im,(int(cx-w*.28),ly+13+j*8),(int(cx+w*(.32-.12*j)),ly+13+j*8),(110,96,90),2) for j in range(3)]
    cv2.circle(im,(int(cx),int(y0+6)),4,(8,14,18),-1)
    yb=int(y0+h);im[yb:yb+12,int(cx)-6:int(cx)+6]=(196,214,214);im[yb+12:yb+58,int(cx)-13:int(cx)+13]=(16,26,30);im[yb+14:yb+56,int(cx)-11:int(cx)+11]=(166,196,196);im[yb+38:yb+56,int(cx)-11:int(cx)+11]=p[-2];q=(t*2.4)%1;cv2.ellipse(im,(int(cx),int(yb+16+22*q*q)),(3,5),0,0,360,tuple(int(a) for a in p[-1]),-1);cv2.line(im,(int(cx),yb+58),(int(cx),H),(16,26,30),6);cv2.line(im,(int(cx),yb+58),(int(cx),H),(190,214,210),3)
def _dbg():
    v=.34+.09*noise(H,W,24,6)+.25*np.exp(-((X-120)**2+(Y-150)**2)/24000);im=ramp(np.clip(v,0,.99),hx('06120e 0b1f18 123024 1b4433 285a45 3a7259'),.9).astype(np.uint8);k=X>236;v=.45+.22*np.sin(X*.22+.6*np.sin(Y*.02))+.04*noise(H,W,2,3);im[k]=ramp(np.clip(v,0,.99),hx('2a1204 6c380c b67020 e4ae54 fae0a6'),.8)[k];im[40:46,10:236]=(170,180,186);im[46:48,10:236]=(60,68,76);return im
DBG=_dbg()
def drip(t,q2):
    im=DBG.copy();sw=1.5*math.sin(t*3);_bag(im,82+sw,74,104,176,.86-.02*(t%5),'0e3a4c 1c6478 3c98a8 78c8cc b8ecea f0fffc',t,'FLUID',(40,150,170))
    if q2>0:_bag(im,196+sw,lp(-240,74,q2),92,140,.90,'4a2404 86500c c08420 ecb84c fce094 fffbe0',t+.3,'',(206,110,30))
    return im
SURG=pk('surg')
def shutter(v,p,t):
    """steel roller shutter; p 0 open .. 1 shut"""
    y=int(p*(VH-0))
    if y<2:return
    yy,xx=np.mgrid[0:y,0:VW];s=(yy-y)%22;b=BMt(y,VW);vv=.30+.55*np.sin(np.clip(s/22.,0,1)*math.pi)**1.5-.35*(s<2)+.10*np.exp(-((xx-70)/50.)**2)+.03*noise(VH,VW,2,3)[:y];v[:y]=ramp(np.clip(vv,0,.99),hx('0c0f14 1c232b 323c47 4e5b67 71808c 9cabb4 ced9dd f6fafa'),.75)
    for x in(3,VW-9):v[:y,x:x+6]=(18,22,28)
    if y>24:v[y-20:y]=ramp(np.clip(.70-.03*np.arange(20)[:,None]+0*np.arange(VW)[None],0,.99),hx('2a1204 6c380c b67020 e4ae54 fae0a6'),.7);v[y-22:y-20]=(8,8,10);v[y-3:y]=(8,8,10);v[y-15:y-6,110:160]=(20,16,16)
# ---------------- the score
LN=(((170,44,50),(240,110,96)),((204,70,62),(255,150,124)),((230,190,140),(255,236,200)),((236,124,130),(255,200,186)))
def score(v,t,left=None,clock=None,done=0.):
    x,y,w,h=12,24,246,34;v[y+3:y+h+3,x+3:x+w+3]=(6,8,8);v[y-1:y+h+1,x-1:x+w+1]=(236,226,196) if left is not None and left>0 or done or int(t*4)%2 else (255,90,60);v[y:y+h,x:x+w]=(12,22,20)
    if left is not None:
        txt(v,(x+7,y+2),'WALL LEFT',VT(32),(255,236,200))
        for i in range(4):
            a=x+129+i*28;q=cl(left-i);v[y+7:y+27,a:a+25]=(38,46,44)
            if q>0:n=max(2,int(25*q));v[y+7:y+27,a:a+n]=LN[i][0];v[y+7:y+11,a:a+n]=LN[i][1]
            if 0<q<1 and int(t*8)%2:v[y+5:y+29,a+n:a+n+2]=(255,250,220)
    elif done>0:txt(v,(x+7,y+2),'HOLE',VT(32),(190,240,210));txt(v,(x+w-8,y+2),'CLOSED',VT(32),(90,240,170),'ra')
    else:
        s=int(clock);txt(v,(x+7,y+2),'LEAKING FOR',VT(32),(255,170,140));txt(v,(x+w-8,y+2),f'{s//60:02d}:{s%60:02d}',VT(32),(255,240,150),'ra')
