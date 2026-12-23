"""bay at dusk with its lights, bag in the fist, heat camera, loop, pair of bags, brain and cord, gauges"""
from ves import *
from ves import _big
A='/home/claude/px/vid/pinkwater/a/';pk=lambda n:pickle.load(open(A+n+'.pkl','rb'))
WIDE,THIGH,FACE,SURG,BRN,HND=[pk(n) for n in('wide','thigh','face','surg','brain','hand')]
g3=np.array([.3,.59,.11])
def _sky(w=260,h=300):
    r=np.random.default_rng(8);yy,xx=np.mgrid[0:h,0:w];b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];P=hx('1a1648 34206a 5c2a80 8e3486 c24480 e86468 fc9258 ffc468 ffe8a0');v=.05+.86*(yy/215.)**1.15+.05*noise(h,w,24,4)*(yy<200);im=P[np.clip(np.floor(np.clip(v,0,.99)*9+(b-.5)*.9),0,8).astype(int)].astype(np.uint8)
    for a,c0,l in((70,40,60),(96,150,90),(126,70,130),(150,190,80),(168,60,70)):k=(np.abs(yy-a-3*np.sin(xx*.07+a))<3.2-np.abs(xx-c0)/l*3);im[k]=P[np.clip((yy/215.*9).astype(int)+1,0,8)][k]
    d=np.hypot(xx-176,yy-196);im[d<17]=(255,246,206);k=(d>=17)&(d<34)&(b<.6);im[k]=(255,214,130)
    for lay,(c,y0,wd) in enumerate((((120,48,110),176,(12,26)),((62,28,86),200,(16,34)),((26,16,54),232,(20,44)))):
        x=-6
        while x<w:
            q=int(r.integers(*wd));t=int(y0+r.integers(-34,24));im[t:,max(0,x):x+q]=c
            if r.random()<.4:cv2.line(im,(x+q//2,t),(x+q//2,t-16),c,2)
            if lay:
                for a in range(t+5,h-4,8):
                    for e in range(x+3,x+q-3,6):
                        if r.random()<.42 and 0<=e<w-3:im[a:a+3,e:e+2]=((255,206,110),(255,236,170),(130,220,230))[r.integers(3)]
            x+=q+int(r.integers(0,4))
    return im
SKY=_sky();_sc={}
def winim(o,n):
    if (id(o),n) in _sc:return _sc[id(o),n]
    s=SKY.copy();h,w=s.shape[:2]
    Q=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),o['win'].astype(np.float32));a=cv2.warpPerspective(s,Q,(W,H),flags=0)
    if n:q=o['win'];x0,y0=(q[3] if n==1 else q[2]);c=((255,60,70),(80,140,255))[n-1];k=RIM<.62*np.exp(-np.hypot((X-x0)/60.,(Y-y0)/50.)**2);a[k]=c
    _sc[id(o),n]=a;return a
def trace(im,o,t,bp,ok):
    s=np.zeros((60,96,3),np.uint8);s[:]=(5,16,22);s[::10]=(9,32,40);s[:,::12]=(9,32,40);c=(90,240,170) if ok else (255,84,92);p=[]
    for i in range(92):q=((t-(92-i)/92*2.6)*1.9)%1;h=math.exp(-((q-.25)/.10)**2)+.45*math.exp(-((q-.5)/.12)**2);p.append((2+i,int(52-h*(8+36*bp))))
    cv2.polylines(s,[np.array(p,np.int32)],False,tuple(int(a*.4) for a in c),4);cv2.polylines(s,[np.array(p,np.int32)],False,c,2)
    Q=cv2.getPerspectiveTransform(np.float32([(0,0),(96,0),(96,60),(0,60)]),o['lcd'].astype(np.float32));a=cv2.warpPerspective(s,Q,(W,H),flags=0);im[o['mlcd']]=a[o['mlcd']]
_bc={}
def pale_(im,m,k):
    """colour leaves the skin"""
    if k<=0:return
    a=im[m].astype(float);g=(a@g3)[:,None];im[m]=np.clip(a*(1-k)+(g*np.array([.98,1.0,1.04])+np.array([22,24,30]))*k,0,255).astype(np.uint8)
def bay(o,t,bp=.4,ok=False,pale=0.,warm=.55,wtr=True):
    n=(0,1,0,2,0,0)[int(t*4.4)%6];key=(id(o),n,round(pale*8),round(warm*4),wtr)
    if key not in _bc:
        im=np.clip(o['f']*1.+o['s']*warm*np.array([1.05,.80,.72])+o['r']*(.55 if n==1 else .22)*np.array([1.,.7,1.]),0,255)
        if n==2:im=np.clip(im+o['r'][...,:1]*np.array([.05,.14,.42]),0,255)
        im=im.astype(np.uint8);w=winim(o,n);k=o['msky'];im[k]=w[k]
        if wtr:                                          # clear bags with the sunset behind them
            k=o['mbag'];b=im[k].astype(float);im[k]=np.clip(b*.55+np.roll(w,5,1)[k]*.30+np.array([10,44,60]),0,255).astype(np.uint8)
        pale_(im,o['mskin'],round(pale*8)/8)
        if len(_bc)>40:_bc.clear()
        _bc[key]=im
    im=_bc[key].copy()
    if o['mlcd'].sum()>200:trace(im,o,t,bp,ok)
    k=o['mtube']&(((Y-t*150)%26)<6);im[k]=(214,244,255);return im
def heat(o,t,q):
    """heat camera: he cools from the feet and hands inwards. q 0 warm .. 1 cold"""
    im=np.zeros((H,W,3),np.uint8);v=o['v'];bg=hx('06041c 0c0a30 141248 1c1c60 28307c');im[:]=ramp(np.clip(v*.8,0,.99),bg,.8);m=o['mpat'];Ax=o['A'];d=np.hypot(Ax[...,0]*.75,(Ax[...,1]-.38)*(np.where(Ax[...,1]>.38,.55,.85)));T_=np.clip(1.02-.62*d-q*(.42+.72*np.clip(d,0,1))+.22*(v-.5)+.02*np.sin(t*3+d*20),0,.99);P=hx('0a0c44 1c1c86 3a2cb8 6a34c0 a63aac dc4a80 f86c4c ffa034 ffd450 fff6b8');c=ramp(T_,P,.8);im[m]=c[m];e=dil(m)&~m;im[e]=(150,190,255);im[o['e']&m]=(im[o['e']&m]*.5).astype(np.uint8)
    y=int(24+(t*90)%470);im[y:y+2]=np.clip(im[y:y+2].astype(int)+40,0,255);im[::4]=(im[::4]*.86).astype(np.uint8);return im
# ---------------- the bag in two gloved fists
_bb=np.clip(cv2.GaussianBlur(cv2.resize(SKY,(W+80,H+60),interpolation=cv2.INTER_LINEAR),(0,0),7),0,255)
def _q(a,n=22):b=RIM[...,None];return np.clip(np.floor(a/n+b*.95)*n,0,255).astype(np.uint8)
BLUR=_q((_bb[:H,30:30+W]*.62).astype(float))
def fist(im,side,x,y,q):
    d=HND[int(round(cl(q)*3))];a,m=d['im'],d['m']
    if side<0:a,m=a[:,::-1],m[:,::-1]
    r=-8*side;put(im,a*0+np.array([6,8,24],np.uint8),dil(m,5),x,y,.68,r);put(im,a,m,x,y,.68,r)
def bag(t,q,lv=.75,name=True,run=1.,dy=0.,hands_=True):
    """q 0 full .. 1 squeezed flat in the middle"""
    im=BLUR.copy();cy=196+dy;yn=(Y-cy)/136.;w=74*(1-np.clip(np.abs(yn),0,1)**7)**.5*(1-.46*q*np.exp(-((yn-.02)/.42)**2)+.10*q*np.exp(-((np.abs(yn)-.72)/.2)**2));sw=1.5*math.sin(t*3);m=(np.abs(X-150-sw)<w)&(np.abs(yn)<1);u=(X-150-sw)/np.maximum(w,1)
    cv2.line(im,(150,-5),(150,int(cy-136)),(8,14,34),9);cv2.line(im,(150,-5),(150,int(cy-136)),(190,206,226),5);s=np.roll(np.roll(m,12,0),9,1)&~m;im[s]=(im[s]*.45).astype(np.uint8);im[dil(m,7)]=(6,14,34);k=dil(m,3)&~m;im[k]=(170,220,244)
    yl=cy-136+272*(1-lv)-20*q+2.4*np.sin(X*.10+t*7);ref=np.roll(BLUR,9,1);v=np.clip(.60+.24*np.sin(u*1.7+1.1)+.05*_big[:,:W]*2-.12*(np.abs(u)>.86)+.10*np.sin((X*.6+Y)*.07+t*2)*(.3+q),0,.99);c=ramp(v,hx('0e4a7a 1c78ae 3aa4d6 74caee b2e6fa ecfcff'),.8);wt=m&(Y>yl);im[wt]=np.clip(c[wt]*.80+ref[wt]*.34,0,255).astype(np.uint8);e=m&(Y<=yl);im[e]=np.clip(ref[e]*.72+np.array([58,74,92]),0,255).astype(np.uint8);im[m&(np.abs(Y-yl)<1.5)]=(240,252,255)
    k=m&(np.abs(u+.76)<.05)&(np.abs(yn)<.82);im[k]=(250,255,255);k=m&(np.abs(u-.80)<.03)&(np.abs(yn)<.7);im[k]=(214,244,255)
    for i in range(int(6+16*q)):x=150+((i*37)%100-50)*.8;y=(cy+120-((t*(60+90*q)+i*41)%230));
    for i in range(int(6+16*q)):
        x=150+((i*37)%90-45)*(1-.35*q);y=cy+124-((t*(50+120*q)+i*41)%236)
        if y>cy-136+272*(1-lv)+4:cv2.circle(im,(int(x),int(y)),2+i%3,(230,250,255),1)
    if name:
        a=int(cy-62);im[a-3:a+59,150-40:150+40]=(10,30,60);im[a-1:a+57,150-38:150+38]=(246,244,232);im[a-1:a+5,150-38:150+38]=(40,130,200);txt(im,(150,a+20),'SALT',VT(32),(22,30,60),'mm');txt(im,(150,a+42),'WATER',VT(32),(22,30,60),'mm')
    yb=int(cy+136);cv2.rectangle(im,(141,yb-2),(159,yb+16),(6,14,34),-1);cv2.rectangle(im,(143,yb),(157,yb+15),(214,226,238),-1);cv2.rectangle(im,(128,yb+16),(172,yb+92),(6,14,34),-1);cv2.rectangle(im,(131,yb+19),(169,yb+89),(130,170,200),-1);cv2.rectangle(im,(131,yb+19),(135,yb+89),(226,246,255),-1);ly=int(yb+62-14*q);im[ly:yb+89,136:169]=(66,160,214);im[ly:ly+2,136:169]=(230,250,255)
    if q>.25:k=(np.abs(X-151-1.5*np.sin(Y*.3-t*30))<5)&(Y>yb+16)&(Y<ly+2);im[k]=(206,240,255)
    else:p=(t*3)%1;cv2.circle(im,(151,int(yb+24+34*p*p)),4,(214,244,255),-1)
    cv2.rectangle(im,(143,yb+92),(157,H),(6,14,34),-1);cv2.rectangle(im,(146,yb+92),(154,H),(176,214,236),-1)
    for i in range(9):y=int(yb+94+((t*(120+260*q*run)+i*24)%200));im[y:y+9,148:152]=(60,150,210) if y<H else 0
    if hands_:fist(im,1,lp(312,280,q),cy+22+5*q,q);fist(im,-1,lp(-12,20,q),cy+32+5*q,q)
    return im
# ---------------- red cells and plasma hang as a pair
PBG=bgd('0a1a24 10303c 184a56 246a72 348a8c',9,(150,180,120)).astype(np.uint8)
def _pb(im,cx,y0,pal,n1,n2,t,q,cells_=False):
    if q<=0:return
    y0=lp(-300,y0,1-(1-cl(q))**3)+3*math.exp(-q*4)*math.sin(q*20);w,h=110,206;yn=(Y-y0-h/2)/(h/2);u=(X-cx-1.4*math.sin(t*2.6+cx))/(w/2);m=(np.abs(u)**5+np.abs(yn)**7)<1;s=np.roll(np.roll(m,10,0),8,1)&~m;im[s]=(im[s]*.45).astype(np.uint8);cv2.line(im,(int(cx),-5),(int(cx),int(y0)),(8,16,24),7);cv2.line(im,(int(cx),-5),(int(cx),int(y0)),(200,214,226),3);im[dil(m,5)]=(8,10,20);p=hx(pal);v=np.clip(.58+.24*np.sin(u*1.7+1.1)+.16*np.roll(_big[:,:W],int(t*9),0)-.10*(np.abs(u)>.86),0,.99);yl=y0+18+1.6*np.sin(X*.12+t*4);v=v-.34*(Y<yl);im[m]=ramp(np.clip(v,0,.99),p,.8)[m];im[m&(np.abs(Y-yl)<1.2)]=p[-1];im[m&(np.abs(u+.78)<.045)&(np.abs(yn)<.8)]=(255,250,246)
    a=int(y0+62)
    if a>-80:
        y1=a+(66 if n2 else 42);cv2.rectangle(im,(int(cx-49),a-2),(int(cx+49),y1+2),(16,10,20),-1);cv2.rectangle(im,(int(cx-47),a),(int(cx+47),y1),(248,244,232),-1);cv2.rectangle(im,(int(cx-47),a),(int(cx+47),a+5),tuple(int(z) for z in p[3]),-1);txt(im,(int(cx),a+24),n1,VT(32),(30,20,34),'mm')
        if n2:txt(im,(int(cx),a+48),n2,VT(32),(30,20,34),'mm')
    yb=int(y0+h);cv2.rectangle(im,(int(cx-6),yb-2),(int(cx+6),yb+14),(210,220,230),-1)
    for w_,c in((9,(8,10,20)),(6,(206,224,232)),(3,tuple(int(z) for z in p[3]))):cv2.polylines(im,[np.round(bez([(cx,yb+12),(cx,yb+110),(150,yb+70),(150,H+20)],26)).astype(np.int32)],False,c,w_)
    if cells_:
        for i in range(12):z=((t*.35+i/12.)%1);M.spr(im,RB[0][int(i+t*2)%8],cx-38+(i*31)%76,y0+36+z*(h-50)) if not (60<36+z*(h-50)<132) else None
def pair(t,q1,q2):
    im=PBG.copy();_pb(im,90,40,'2c040c 5c0c18 921a24 c43034 ea5c50 ffa48c','RED','CELLS',t,q1,True);_pb(im,210,40,'5a3006 965a10 cc8c22 f0bc4a fcde8c fff8d8','PLASMA','',t,q2);return im
# ---------------- brain and cord
def brain(t,g):
    im=bgd('08061c 100c34 1a1450 281e6e 3a2c8c',5,(140,170,110)).astype(np.uint8);s=BRN['skin'];m=s['m'];v=(s['im']@g3)/255.;q=ramp(np.clip(v*.75,0,.99),hx('0c1c48 143068 1e4a8a 2c68aa 4a8cc8 80b8e4'),.8);im[m]=np.where(s['sh'][m][:,None],(q[m]*np.array([.62,1.02,.86])).astype(np.uint8),q[m]);e=dil(m)&~m;im[e]=(150,220,255);e=dil(s['sh'])&~s['sh']&m;im[e]=(120,230,200)
    for k in('co','br'):d=BRN[k];mm=dil(d['m'],3 if k=='br' else 5);im[mm]=(16,8,30);p=d['m'] if k=='br' else dil(d['m']);a=d['im'] if k=='br' else cv2.dilate(d['im'],np.ones((3,3),np.uint8));im[p]=a[p]
    if g>0:
        u=dil(BRN['br']['m']|dil(BRN['co']['m']),3+2*int(1+1.5*math.sin(t*8)));h=u&~dil(BRN['br']['m']|dil(BRN['co']['m']),3);im[h&(RIM<g)]=(255,214,96)
    return im
# ---------------- the loop
def loop(t,t0,sp):
    """bleed > bag > cold > bleed, spinning faster"""
    im=bgd('14081e 28103a 401a56 5e2a72 7e3e8e',6,(150,230,120)).astype(np.uint8);C=(150,226);R=84;N=[(-90,'BLEED'),(30,'BAG'),(150,'COLD')];a0=(t-t0)*sp
    for i in range(3):
        s=N[i][0]+27;e=N[i][0]+93;on=int(a0)%3==i;fr=a0%1 if on else (1 if a0>i+1 else 0)
        P=lambda a:(C[0]+R*math.cos(math.radians(a)),C[1]+R*math.sin(math.radians(a)));pts=np.array([P(a) for a in np.linspace(s,e,18)]).round().astype(np.int32)
        for w,c in((17,(16,6,22)),(12,(120,60,130)),(12,(255,196,80)) if fr else (8,(120,60,130))):
            n=18 if w!=12 or c[0]==120 else max(2,int(18*fr));cv2.polylines(im,[pts[:n]],False,c,w)
        x,y=P(e+4);d=math.radians(e+90);h=np.array([(x+17*math.cos(d),y+17*math.sin(d)),(x+15*math.cos(d+2.2),y+15*math.sin(d+2.2)),(x+15*math.cos(d-2.2),y+15*math.sin(d-2.2))],np.int32);cv2.fillPoly(im,[h],(255,196,80) if fr>.9 else (120,60,130));cv2.polylines(im,[h],True,(16,6,22),2)
    for i,(a,n) in enumerate(N):
        x,y=C[0]+R*math.cos(math.radians(a)),C[1]+R*math.sin(math.radians(a));on=(a0%3-i)%3;r=37+5*math.exp(-on*5)*(a0>i or i==0);cv2.circle(im,(int(x)+3,int(y)+5),int(r)+3,(14,6,20),-1);cv2.circle(im,(int(x),int(y)),int(r)+3,(255,226,160) if on<.5 else (200,170,220),-1);c=(('5c0c18 921a24 c43034 ea5c50'),('0e4a7a 1c78ae 3aa4d6 74caee'),('14205a 243a8a 3c60b8 6c96dc'))[i];k=(X-x)**2+(Y-y)**2<r*r;im[k]=ramp(np.clip(.55-.3*((X-x)+(Y-y))/r/1.6,0,.99),hx(c),.8)[k]
        if i==0:bigdrop(im,x,y+4,14,'5c0c18 a01c28 dc3c40 ff8070 ffd0c0')
        elif i==1:cv2.rectangle(im,(int(x-14),int(y-21)),(int(x+14),int(y+15)),(8,20,44),-1);cv2.rectangle(im,(int(x-12),int(y-19)),(int(x+12),int(y+13)),(200,240,255),-1);cv2.rectangle(im,(int(x-12),int(y-8)),(int(x+12),int(y+13)),(100,196,236),-1);cv2.rectangle(im,(int(x-8),int(y-6)),(int(x+8),int(y+4)),(250,250,240),-1);cv2.line(im,(int(x),int(y+15)),(int(x),int(y+26)),(8,20,44),5);cv2.line(im,(int(x),int(y+15)),(int(x),int(y+26)),(200,240,255),2)
        else:
            for j in range(6):
                b=j*math.pi/3+t*.6;q=(int(x+21*math.cos(b)),int(y+21*math.sin(b)));cv2.line(im,(int(x),int(y)),q,(8,20,60),5);cv2.line(im,(int(x),int(y)),q,(236,250,255),2)
                for s in(-.5,.5):z=(x+13*math.cos(b),y+13*math.sin(b));cv2.line(im,(int(z[0]),int(z[1])),(int(z[0]+8*math.cos(b+s)),int(z[1]+8*math.sin(b+s))),(236,250,255),2)
        txt(im,(int(x)+1,int(y+r+17)),n,VT(32),(14,6,20),'mm');txt(im,(int(x),int(y+r+15)),n,VT(32),(255,244,220),'mm')
    return im
# ---------------- gauges
CG={'CLOTTING':(244,196,84),'WARMTH':(255,120,70),'PRESSURE':(80,240,170)}
def gauge(v,t,L,y=24):
    """L: list of (name, value 0..1, arrow -1/0/1)"""
    n=len(L);w=246 if n==1 else 120 if n==2 else 82;x=12 if n>1 else 72
    if n==1:w=126
    for nm,q,ar in L:
        c=CG[nm];h=40;bad=q<.34 and nm!='PRESSURE';v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(255,80,90) if bad and int(t*6)%2 else (236,230,214);v[y:y+h,x:x+w]=(14,14,34);txt(v,(x+5,y+4),nm,SK,(236,232,250));z=w-12-(12 if ar else 0);s=max(4,z//10);k=int(round(cl(q)*(z//s)))
        for i in range(z//s):
            a=x+6+i*s;v[y+19:y+34,a:a+s-2]=((255,84,92) if q<.34 else c) if i<k else (40,40,66)
            if i<k:v[y+19:y+22,a:a+s-2]=np.minimum(255,np.array(c)+50)
        if ar:
            X0=x+w-11;j=int(2*math.sin(t*12));P=np.array([(X0-6,y+31+j),(X0+6,y+31+j),(X0,y+20+j)] if ar>0 else [(X0-6,y+22-j),(X0+6,y+22-j),(X0,y+33-j)],np.int32);cv2.fillPoly(v,[P],(90,250,180) if ar>0 else (255,90,100))
        x+=w+(6 if n==2 else 0) if n!=3 else w
    return v
if __name__=='__main__':
    o=[bay(WIDE[1],1.,.8,True),bay(WIDE[4],1.3,.3,False,1.),heat(WIDE[4],1,0),heat(WIDE[4],1,1),bag(.0,0),bag(.4,1.),pair(1,1,1),brain(1.,1.),loop(2.,0,1.2),bay(THIGH[1],1),bay(THIGH[4],1),bay(FACE[0],1),bay(FACE[2],1,pale=1.),ves(1.,0,leak=0,net=(1.,0,0,0,1.),fib=1),BRN['skin']['im']];gauge(o[0],1,[('CLOTTING',.3,-1),('WARMTH',.6,-1),('PRESSURE',.9,1)]);gauge(o[1],1,[('PRESSURE',.9,1)])
    cv2.imwrite(HERE+'t/p.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:10],1),np.concatenate(o[10:15],1)],0)[...,::-1])
