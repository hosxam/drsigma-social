"""everything painted by hand for the quiet chest: ward, corridor, blood, props, gauges"""
from kit import *
from herface import paint
_X,_Y=X_,Y_;AD='/home/claude/px/vid/silentchest/a/';ldp=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
HER,BED,CHS,TUB,RUN=[ldp(n) for n in('her','bed','chest','tubes','run')]
TUB['pipe'][-1][230]=TUB['pipe'][-1][229]
BT=np.tile(B8+.5,(66,38))[:H,:W];VT_=BT[:VH,:VW];AMB=(255,186,70);GR=(70,240,170);RD=(255,74,88);OL=(16,10,26)
fly=M.spr
def ball(r,pal,line=(20,3,10),ry=None):
    n=int(max(r,ry or r)*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n//2,n//2,r,ry or r,hx(pal) if isinstance(pal,str) else pal,line);a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
AIRB=[ball(r,OX,(8,20,40)) for r in(2.2,3.0,4.0,5.0)];DRUG=[ball(r,'06343a 0b6a68 14a890 46e8b8 b4ffe0 ffffff',(4,24,30)) for r in(2.0,2.8,3.8)];STE=[ball(r,'3c0a3a 74186a ae2e98 e05cc4 f8a4e2 ffe8fa',(30,4,30)) for r in(2.4,3.4)]
def _co2(a,s=1.):
    n=27;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);c,q=math.cos(a),math.sin(a);p=hx('4a2c02 8a5a08 c8920e f4c430 ffe98a fffbe0');z=hx('1c1c24 3a3a48 5e5e70 8c8ca0 c4c4d2 f4f4fa')
    for sg in(-1,1):M.blob(im,13+sg*6*c*s,13+sg*6*q*s,4.6*s,4.6*s,p,(44,24,2))
    M.blob(im,13,13,3.8*s,3.8*s,z,(14,14,20));k=(im!=(1,2,3)).any(-1);return np.dstack([im,k*255]).astype(np.uint8)
CO2=[_co2(i*math.pi/8) for i in range(8)]
def mat(im,k,v,pal,ol=OL,di=.8):
    """paint mask k with shading v, dark outline"""
    if ol is not None:o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=ol
    ys,xs=np.nonzero(k)
    if len(ys)==0:return
    p=hx(pal) if isinstance(pal,str) else pal;vv=np.broadcast_to(v,k.shape)[ys,xs];im[ys,xs]=p[np.clip(np.floor(np.clip(vv,0,.999)*len(p)+(BT[ys%8,xs%8]-.5)*di),0,len(p)-1).astype(int)]
def rbx(x0,y0,x1,y1,r):
    q=np.hypot(np.clip(np.abs(_X-(x0+x1)/2)-(x1-x0)/2+r,0,None),np.clip(np.abs(_Y-(y0+y1)/2)-(y1-y0)/2+r,0,None));return (q<=r)&(np.abs(_X-(x0+x1)/2)<=(x1-x0)/2)&(np.abs(_Y-(y0+y1)/2)<=(y1-y0)/2)
STEEL='1c2230 465064 7c8aa0 b4c0d0 e4ecf4 ffffff';WHT='5a6484 8c98b4 bcc6da e0e6f0 f6f8fc ffffff';BLUE='0a1e5a 143c98 2464cc 4c94f0 98c8ff e8f6ff';NVY='0a0e22 141a36 222a50 343e6e 5060a0 8ca0d8'
# ---------------------------------------------------------------- her
from functools import lru_cache
@lru_cache(90)
def _face(src,i,o,worry,gap,blue,pale,flush,smile,gx,gy):
    d=HER[src][i];ys,xs=np.nonzero(d['face']);z=(slice(ys.min()//8*8,ys.max()+1),slice(xs.min()//8*8,xs.max()+1));r=d['im'].copy();r[z]=paint(d['im'][z],d['P'][z],d['face'][z],o=o,worry=worry,gaze=(gx,gy),gap=gap,blue=blue,pale=pale,flush=flush,smile=smile,nz=d['nz'][z]);return r
def her(im,src,i,o=1.,worry=0.,gap=0.,blue=0.,pale=0.,flush=0.,smile=0.,g=(0,0),dy=0,dim=0.):
    q=lambda x,n:round(x*n)/n;i=int(cl(round(i),0,len(HER[src])-1)) if False else int(max(0,min(len(HER[src])-1,round(i))));a=_face(src,i,q(o,8),q(worry,4),q(gap,6),q(blue,6),q(pale,6),q(flush,4),q(smile,4),q(g[0],10),q(g[1],10));m=HER[src][i]['m']
    if dy:a=np.roll(a,dy,0);m=np.roll(m,dy,0)
    if dy>0:
        xs=np.nonzero(m[dy+2])[0];m[:dy+2]=False
        if len(xs):
            mx,hf=(xs[0]+xs[-1])/2,(xs[-1]-xs[0])/2;kk=(np.arange(dy+2)-dy-2)/14.;ww=hf*np.sqrt(np.clip(1-kk*kk,0,1));k_=np.abs(np.arange(W)[None]-mx)<ww[:,None];k_[:max(0,dy-6-int(hf*.5))]&=False;m[:dy+2]=k_;a[:dy+2]=a[dy+4]
    sh=np.roll(np.roll(m,9,1),7,0)&~m;im[sh]=(im[sh]*.55).astype(np.uint8);im[m]=a[m] if dim<=0 else (a[m]*np.array([1-.42*dim,1-.36*dim,1-.14*dim])).astype(np.uint8);return im
def pof(src,i,x,y):
    d=HER[src][i];P=d['P'];k=d['face'];e=np.where(k,(P[...,0]-x)**2+(P[...,1]-y)**2,9);j=np.unravel_index(e.argmin(),e.shape);return int(j[1]),int(j[0])
def blink(t,o=1.):p=(t+.7)%2.7;return o*(1-math.sin(math.pi*p/.16)) if p<.16 else o
def heave(t,f=1.05):
    """0..1 breath: quick pull in, long push out"""
    p=(t*f)%1;return ss(p,0,.34) if p<.34 else 1-ss(p,.34,1.)
# ---------------------------------------------------------------- the ward at night, behind her
def ward():
    v=.34+.03*noise(H,W,2,3)+.10*np.sin(_X*.21+1.1*np.sin(_X*.047))*(_X>188)+.05*np.sin(_X*.63)*(_X>188)-.10*(_Y/H)-.10*(_X<188)+.42*np.exp(-(((_X-40)/70)**2+((_Y-60)/100)**2))
    im=ramp(np.clip(v,0,.99),hx('07081c 0e1030 181c48 262c62 384080 505a9e 7480bc a4b0d8'),.9)
    for x,y,r,c in((28,54,22,(255,200,110)),(58,30,12,(255,160,90)),(14,120,14,(110,220,220)),(60,100,9,(255,214,140)),(120,26,10,(130,190,255))):
        d=np.hypot(_X-x,_Y-y);k=(d<r)&(BT<.42);im[k]=np.clip(im[k]*.6+np.array(c)*.45,0,255);k=(np.abs(d-r)<1)&(BT<.6);im[k]=np.clip(im[k]*.6+np.array(c)*.45,0,255)
    # pillow
    u=(_X-150)/168;w=(_Y-190)/150;q=(np.abs(u)**3+np.abs(w)**3)**(1/3.);k=q<1;v=.66-.30*u-.26*w-.55*np.clip(q-.72,0,1)+.05*np.sin(_X*.09+_Y*.05+2*np.sin(_Y*.03))+.03*noise(H,W,6,8);mat(im,k,v,'1c2250 303a74 4e5c9a 7484bc a2b2da ccd8ee eef4fc');return im.astype(np.uint8)
WARD=ward();WARDD=(WARD*np.array([.5,.55,.8])).astype(np.uint8)
def motes(im,t,col=(180,196,255),n=22):
    r=np.random.default_rng(4).random((40,4))
    for a,b,e,f in r[:n]:x=(a*W+9*math.sin(t*.7+e*9)+t*6*e)%W;y=(b*H-t*(5+9*f))%H;im[int(y),int(x)]=col
# ---------------------------------------------------------------- score 1: the sound wave
def bars(t,n,env,span=1.5):
    """n bar heights 0..1; env(tt)->loudness"""
    u=np.arange(n)/n;tt=t-(1-u)*span;tt=np.floor(tt*60)/60;L_=np.array([env(x) for x in tt]);p=(tt*1.05)%1;br=.35+.65*np.sin(np.pi*np.clip((p-.10)/.85,0,1))**.7;nz=.55+.45*np.sin(tt*97.)*np.sin(tt*41.+1)+.18*np.sin(tt*211.);return np.clip(L_*br*np.clip(nz,.15,1.1),0,1)
def quietfor(t,env):
    for i in range(12):
        if env(t-i*.02)>.04:return i*.02
    return 9.
def wavebox(v,t,env,y=26,h=42,x0=14,x1=256,col=None,step=4,name='WHEEZE'):
    now=env(t);sil=now<.04;col=col or (RD if sil else AMB)
    v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-2:y+h+2,x0-2:x1+2]=(18,16,24);v[y-1:y+h+1,x0-1:x1+1]=(150,164,172);v[y:y+h,x0:x1]=(10,12,34);v[y:y+h:8,x0:x1]=(20,24,58);v[y:y+h,x0:x1:8]=(20,24,58);v[y:y+2,x0:x1]=col
    # little ear piece: a speaker whose rings go away
    cx,cy=x0+17,y+h//2+3;cv2.fillPoly(v,[np.array([(cx-10,cy-4),(cx-5,cy-4),(cx+1,cy-10),(cx+1,cy+10),(cx-5,cy+4),(cx-10,cy+4)],np.int32)],col)
    if sil:
        for s in(-1,1):cv2.line(v,(cx+5,cy-4*s),(cx+12,cy+4*s),RD if int(t*6)%2 else (255,190,196),2)
    else:
        for i in range(3):
            if now>i*.28+.05:cv2.ellipse(v,(cx+2,cy),(4+i*4,5+i*5),0,-52,52,col,2)
    a=x0+36;b=x1-5;n=(b-a)//step;B=bars(t,n,env);B=B*cl(1-quietfor(t,env)/.13) if sil else B;m=y+h//2+1;R=(h-10)/2
    cv2.line(v,(a,m),(b,m),tuple(int(c*.55) for c in col),1)
    for i,q in enumerate(B):
        k=int(round(R*q));x=a+i*step;c=col
        if k<1:v[m-1:m+1,x:x+step]=col if sil else tuple(int(c_*.8) for c_ in col);continue
        v[m-k:m+k+1,x:x+step-1]=tuple(int(c_*.62) for c_ in c);v[m-k:m+k+1,x:x+max(1,step-2)]=c;v[m-k,x:x+step-1]=(255,244,214)
    cv2.circle(v,(b,m),3,(255,255,255),-1)
    if sil and h<60 and B.max()<.05:
        w=78;v[y+7:y+h-6,120:120+w]=(10,12,34);txt(v,(120+w//2,y+h//2+1),'SILENT',VT(32),RD,'mm')
    elif h<60:txt(v,(a+1,y+3),name,SK,(190,196,236))
# ---------------------------------------------------------------- score 2: carbon dioxide in three zones
ZC=((40,200,140),(255,186,70),(255,74,88));ZN=('LOW','NORMAL','HIGH')
def co2bar(v,t,p,y=76,ghost=False,u=1.):
    """p 0..3 needle"""
    h=50;x0,x1=14,256;y=int(lp(-60,y,u))
    if y<2:return
    v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-2:y+h+2,x0-2:x1+2]=(18,16,24);v[y-1:y+h+1,x0-1:x1+1]=(150,164,172);v[y:y+h,x0:x1]=(10,12,34);txt(v,(x0+6,y+3),'CARBON DIOXIDE IN HER BLOOD',SK,(200,206,240));z=min(2,int(p));w=78;X=[x0+3,x0+3+w+1,x0+3+2*(w+1)]
    for i in range(3):
        on=i==z;c=np.array(ZC[i]);a=X[i];v[y+20:y+h-3,a:a+w]=(c if on else c*.26).astype(np.uint8)
        if on:v[y+20:y+22,a:a+w]=np.clip(c+70,0,255);v[y+h-5:y+h-3,a:a+w]=(c*.6).astype(np.uint8)
        if ghost and i==0 and int(t*5)%2:v[y+20:y+h-3,a:a+w]=(c*.75).astype(np.uint8)
        txt(v,(a+w//2,y+34),ZN[i],VT(32),(20,14,30) if on else tuple(int(q) for q in np.clip(c*.8+30,0,255)),'mm')
    nx=int(x0+3+p/3*(3*w+2)+1.2*math.sin(t*9));q=np.array([(nx-7,y+11),(nx+7,y+11),(nx,y+23)],np.int32);cv2.fillPoly(v,[q],(255,255,255));cv2.polylines(v,[q],True,(18,16,24),1)
    if ghost:gx=x0+3+w//2;k=int(3*math.sin(t*9));q=np.array([(gx+10,y+h+8+k),(gx-10,y+h+8+k),(gx,y+h-2+k)],np.int32);cv2.fillPoly(v,[q],ZC[0]);cv2.polylines(v,[q],True,(18,16,24),2)
# ---------------------------------------------------------------- airway
def ringscene(t,s,op=None,flow=1.,jit=0.):
    """s 0..3 closing path ; op 0..1 opening path"""
    if op is None:im=TUB['close'][int(round(cl(s/3)*30))].copy();R0=float(np.interp(s,[0,1,2,3],[88,50,26,4]))
    else:im=TUB['open'][int(round(cl(op)*12))].copy();R0=lp(6,72,cl(op))
    n=int(34*flow);r=np.random.default_rng(40).random((34,3))
    for i in range(n):
        p=(t*(.45+.4*r[i,0])*(1.2)+r[i,2])%1;ex=((t*1.05)%1)>.34;q=(1-p) if not ex else p;R=(R0-4)*q**.8;a=r[i,1]*6.283+.6*p
        if R>1.5:fly(im,AIRB[3 if q>.75 and R0>40 else 2 if q>.5 else 1 if q>.25 else 0],150+R*math.cos(a),214+R*math.sin(a))
    return im
def squeeze(im,t,R=120,col=(255,214,90)):
    for i in range(8):
        a=i*math.pi/4+.2;d=R+10-8*abs(math.sin(t*8));x,y=150+d*math.cos(a),214+d*math.sin(a);u=(math.cos(a),math.sin(a));p=(-u[1],u[0]);q=np.array([(x-u[0]*13,y-u[1]*13),(x+p[0]*9,y+p[1]*9),(x-p[0]*9,y-p[1]*9)],np.int32);cv2.fillPoly(im,[q],col);cv2.polylines(im,[q],True,OL,2)
PYC=230
_hx=np.arange(W);_bl=np.exp(-((_hx-158)/72.)**4*.9)
def hwid(n):return 66+(lp(64,13,n)-66)*_bl
def pipescene(t,n,mu=0.,flow=1.,loud=0.,col=AMB):
    """n 0..1 narrow; air runs right to left (out)"""
    i=int(round(cl(n/.8)*8)) if mu<=0 else 8+int(round(cl(mu)*6));im=TUB['pipe'][min(14,i)].copy();h=hwid(min(n,1));r=np.random.default_rng(7).random((70,4))
    if flow>0:
        # equal volume: beads run faster where it is narrow
        sp=(66/np.maximum(h,8))**1.0;cum=np.cumsum(1/sp);cum/=cum[-1]
        for a,b,e,f in r[:int(64*flow)]:
            u=(1-(t*(.42+.1*e)*(.7+.5*flow)+a)%1);x=float(np.interp(u,cum,_hx));k=int(x);y=PYC+(b*2-1)*(h[k]-7)+1.5*math.sin(t*7+f*9);fast=h[k]<40
            if fast:cv2.line(im,(int(x)+3,int(y)),(int(x)+int(9+260/h[k]),int(y)),(90,170,236),1)
            fly(im,AIRB[1 if h[k]<26 else 2 if e<.6 else 3],x,y)
    elif mu>.5:           # air stuck on the far side, jostling
        for j,(a,b,e,f) in enumerate(r[:26]):
            x=236+54*a+2.2*math.sin(t*(6+5*e)+f*9);k=int(min(W-1,x));y=PYC+(b*2-1)*(h[k]-9)+2*math.sin(t*(5+4*f)+e*9);fly(im,AIRB[2 if e<.6 else 3],x,y)
        for j in range(4):x=228+3*math.sin(t*9+j);fly(im,AIRB[2],x-abs(6*math.sin(t*5+j*1.6)),PYC-24+j*16)
    if loud>0:            # the whistle: rings of sound leave the narrow part
        for j in range(5):
            p=(t*1.5+j/5)%1;R=18+118*p;a=min(1.,loud*1.4)*(1-p)
            if a>.12:
                w=2 if p<.6 else 1;am=5*loud*(1-p)
                pts=[(int(112-R*math.cos(q)+0),int(PYC+min(h[60]-4,R*.7)*math.sin(q)+am*math.sin(q*22+t*50))) for q in np.linspace(-1.0,1.0,44)];cv2.polylines(im,[np.array(pts,np.int32)],False,(60,30,6),w+2);cv2.polylines(im,[np.array(pts,np.int32)],False,col,w)
    return im
# ---------------------------------------------------------------- glass chest
def _pal(im,p,g=1.):return ramp(np.clip((im@np.array([.3,.59,.11]))/255.*g,0,.99),hx(p),.9)
_sk=CHS['skin'];_hn=_sk['pid']==list(_sk['names']).index('hijab') if 'hijab' in list(_sk['names']) else np.isin(_sk['pid'],[i for i,n in enumerate(_sk['names']) if 'ij' in n]);CB=bgd('05061a 0a0c2a 141842 20265c 2e3678',4,(150,300,150))
_b=_pal(_sk['im'],'0a0e30 121a4a 1e2a68 2c3c88 4054a8 5c74c4 88a0de b8ccf2',.80);_c=_pal(_sk['im'],'2a1408 4e2a0e 78461a a4682a cc9040 ecc070 fce8b4',.80);_b[_hn]=_c[_hn];CB[_sk['m']]=_b[_sk['m']];_o=(cv2.dilate(_sk['m'].astype(np.uint8),np.ones((3,3)))>0)&~_sk['m'];CB[_o]=(120,170,250)
_tb=CHS['tube'];_v=_tb['view']
def cpx(x,y,z=0.):q=(np.array([x,y,z])-_v['c'])@_v['R'].T;return q[0]*_v['s']+_v['w']/2,_v['h']/2-q[1]*_v['s']
fity=lambda y:.60+(y-.60)*.94-.045
_ly,_lx=np.nonzero(CHS['lung'][0]['m']);LC=(float(_lx.mean()),float(_ly.mean()));_ty,_tx=np.nonzero(_tb['m']);TOP=(float(np.median(_tx)),float(_ty.min()+16));CAR=(float(np.median(_tx[_ty>np.percentile(_ty,72)])),float(np.percentile(_ty,78)))
BRP=[]
for s,tips in((-1,((-62,20),(-70,70),(-44,104),(-34,-34))),(1,((60,12),(72,66),(48,108),(36,-38)))):
    for dx,dy in tips:BRP.append(np.array(bez([TOP,(TOP[0],TOP[1]+40),CAR,(CAR[0]+s*24,CAR[1]+14),(CAR[0]+dx*.7,CAR[1]+dy*.6+10),(CAR[0]+dx,CAR[1]+dy+14)],40)))
def chest(t,flow=1.,infl=None,sick=0.,hot=0.):
    im=CB.copy();k=heave(t) if infl is None else infl;L_=CHS['lung'][int(round(cl(k)*7))];m=L_['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(10,4,22);l=L_['im'].astype(float)
    if sick>0:l=l*(1-.5*sick)+grey(L_['im'],1.)*np.array([.60,.62,.98])*.5*sick
    im[m]=np.clip(l,0,255).astype(np.uint8)[m]
    # pipes shine through the lung
    for p in BRP:
        q=[np.round(p[12:]).astype(np.int32)];cv2.polylines(im,q,False,(60,14,34),6)
    for p in BRP:q=[np.round(p[12:]).astype(np.int32)];cv2.polylines(im,q,False,(150,190,214) if hot<.5 else (255,150,96),4);cv2.polylines(im,[q[0]-[1,1]],False,(226,246,252) if hot<.5 else (255,220,170),1)
    q=_tb;o=cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,8,24);im[q['m']]=q['im'][q['m']]
    r=np.random.default_rng(6).random((64,3));inn=(t*1.05)%1<.34
    for i in range(int(60*flow)):
        a,b,e=r[i];p=BRP[i%8];u=(t*(.7+.3*e)+a)%1;u=u if inn else 1-u;x,y=p[int(u*(len(p)-1))];fly(im,AIRB[1 if u>.6 else 2],x+3*(b-.5),y+3*(e-.5))
    return im
def stetho(im,x,y,t,press=0.):
    """chest piece and its tube"""
    P=bez([(x,y-20),(x+6,y-84),(x+84,y-70),(x+96,y-170),(x+150,y-250)],30);q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,OL,15);cv2.polylines(im,q,False,(30,96,110),11);cv2.polylines(im,[q[0]-[2,1]],False,(70,170,176),4);cv2.polylines(im,[q[0]-[3,2]],False,(180,240,236),1)
    d=np.hypot(_X-x,_Y-y);R=34-2*press;sh=(np.hypot(_X-x-7,_Y-y-9)<R+3);im[sh]=(im[sh]*.45).astype(np.uint8);l=((_X-x)*-.55+(_Y-y)*-.83)/R;mat(im,rbx(x-9,y-R-14,x+9,y-R+8,4),.5+.35*(x-_X)/9,STEEL);mat(im,d<R,.52+.42*l,STEEL);mat(im,d<R-7,.50-.30*l+.05*np.sin(d*1.2),'22283c 4a546c 8490a8 c0cad8 eef4fa',(30,36,52));g=(d<R-10)&(np.abs((_X-x)+(_Y-y)*.6+8)<4);im[g]=(250,253,255)
# ---------------------------------------------------------------- corridor, running
def corr():
    WW=600;Yc,Xc=np.mgrid[0:H,0:WW].astype(float);im=np.zeros((H,WW,3),np.uint8);b=np.tile(B8+.5,(66,76))[:H,:WW];nz=np.tile(noise(H,300,2,5),(1,2))
    def rp(v,p):p=hx(p);return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(b-.5)*.9),0,len(p)-1).astype(int)]
    lamp=sum(np.exp(-(((Xc-c)/60)**2+((Yc-60)/150)**2)) for c in(0,150,300,450,600));im[:]=rp(.30+.30*lamp+.03*nz-.10*(Yc/400),'0c0e2c 171b46 262d64 3a4384 545fa2 7c88c0 b0bade')
    k=(Yc>232)&(Yc<248);im[k]=rp(.75-.05*(Yc-232)+.02*nz,'2a3a4c 4a6478 7a98a8 aecad0 e0f0f0')[k];im[230:232]=(14,12,34);im[248:250]=(14,12,34);k=(Yc>=250)&(Yc<372);im[k]=rp(.42+.16*lamp+.03*nz-.002*(Yc-250),'0a2434 123c4e 1c586a 2c7886 4c9ca4 84c4c4')[k]
    for x in(60,360):                 # doors
        k=(np.abs(Xc-x-46)<52)&(Yc<372);im[k]=(14,12,34);k=(np.abs(Xc-x-46)<46)&(Yc<372);im[k]=rp(.55-.12*(Xc-x-46)/46-.0006*Yc,'2e1a2c 543048 82506a b07a8a d8aaa8')[k];k=(np.abs(Xc-x-46)<22)&(Yc>40)&(Yc<150);im[k]=(14,12,34);k=(np.abs(Xc-x-46)<19)&(Yc>43)&(Yc<147);im[k]=rp(.75-.004*(Yc-43),'8a4a1c c8842c f4c060 ffe8a8')[k];k=(np.abs(Xc-x-82)<3)&(Yc>220)&(Yc<262);im[k]=(230,238,244)
    im[372:384]=rp(.45+.0*Xc,'0a1220 182436 2a3a50')[372:384];im[371]=(8,8,22);k=Yc>=384;fl=sum(np.exp(-((Xc-c-(Yc-384)*.0)/26)**2)*np.exp(-((Yc-400)/70)**2) for c in(0,150,300,450,600));im[k]=rp(.34+.50*fl+.03*nz-.0012*(Yc-384)+.05*((((Xc+(Yc-384)*.5)//50)%2)),'10142e 1c2348 2e3868 465490 6a7ab4 a2b0da e0e8fa')[k];return im
COR=corr()
def runlegs(t,i0=0):
    o=int(t*560)%300;im=np.concatenate([COR,COR],1)[:,300-o:600-o].copy();p=(t*2.5)%1;d=RUN['legs'][int(p*12)%12];x,y=150,250+int(4*abs(math.sin(2*math.pi*p)))
    s=np.abs(math.cos(2*math.pi*p));k=(((_X-130)/(90+20*s))**2+((_Y-404)/9)**2<1)&(BT<.7);im[k]=(im[k]*.4).astype(np.uint8);put(im,d['im'],d['m'],x,y,1.);r=np.random.default_rng(int(t*30)//2)
    for j in range(16):y0=int(r.uniform(40,500));x0=int(r.uniform(0,300));L_=int(r.uniform(20,80));im[y0,x0:x0+L_]=np.clip(im[y0,x0:x0+L_].astype(int)+70,0,255)
    return im
# ---------------------------------------------------------------- the bay, wide
def bay():
    im=ramp(np.clip(.34+.02*noise(H,W,2,3)+.34*np.exp(-(((_X-60)/80)**2+((_Y-70)/120)**2))-.12*_Y/H,0,.99),hx('090a22 121438 1e2252 2e346e 454d8c 6670ac 98a4d0'),.9);k=(_Y>258)&(_Y<268);im[k]=(120,150,170);im[256:258]=(14,12,34);im[268:270]=(14,12,34)
    k=(_X>214)&(_Y>40)&(_Y<404);im[k]=(14,12,34);k=(_X>220)&(_Y>46)&(_Y<404);im[k]=ramp(np.clip(.80-.0014*(_Y-46)+.10*np.sin(_X*.2),0,.99),hx('6a3418 a8642c e09c44 fccc78 ffeebc'),.9)[k]
    k=_Y>=404;im[k]=ramp(np.clip(.40+.03*noise(H,W,2,9)-.002*(_Y-404)+.40*np.exp(-(((_X-262)/50)**2+((_Y-410)/40)**2)),0,.99),hx('0e1230 1a2048 2a3264 404a86 6a74ac b0a08c f0d090'),.9)[k];im[402:404]=(10,10,26)
    # monitor
    mat(im,rbx(18,84,104,150,5),.55-.004*(_X-18),STEEL);k=rbx(23,89,99,145,2);im[k]=(8,14,34);mat(im,rbx(56,150,66,180,1),.4,STEEL)
    # drip stand
    im[60:404,196:199]=(150,164,186);im[60:404,195]=OL;im[60:404,199]=OL;mat(im,rbx(180,70,204,112,5),.75-.012*(_X-180),'3a5a8a 6c94c0 a8cce8 e4f4ff');return im
BAY=bay()
def bedscene(t,k=0.,doc=None,env=None,di=0.,dy=0):
    im=BAY.copy()
    B=bars(t,18,env,1.2);sil=env(t)<.04
    for i,q in enumerate(B):h=int(18*q);im[116-h:118+h,26+i*4:29+i*4]=RD if sil else AMB
    if doc is not None:
        d=RUN['full'][int(t*2.5*12)%12];put(im,d['im'],d['m'],doc,262,.80)
    # bed: legs, frame, mattress, raised back
    for x in(40,262):mat(im,rbx(x,392,x+7,452,1),.55,STEEL);d_=np.hypot(_X-x-3,_Y-456);mat(im,d_<9,.4-.03*(_Y-456),'14161e 343844 6a7080 b0b6c4')
    mat(im,rbx(22,372,296,386,3),.7-.03*(_Y-372),STEEL);mat(im,rbx(96,346,300,374,8),.80-.02*(_Y-346)+.03*np.sin(_X*.2),'22305c 42548a 7084b4 a4b6d8 d6e0f0 f8fbff')
    P=np.array([(104,372),(30,232),(54,222),(134,352)],np.int32);q=np.zeros((H,W),np.uint8);cv2.fillPoly(q,[P],1);mat(im,q>0,.72+.006*(60-_X)+.0*_Y,'22305c 42548a 7084b4 a4b6d8 d6e0f0 f8fbff')
    u=(_X-62)*.45+(_Y-232)*.9;w=(_X-62)*.9-(_Y-232)*.45;mat(im,(np.abs(u/40)**2.6+np.abs(w/20)**2.6)<1,.75-.012*w-.006*u,'303a74 5a6aa4 8c9cca bccae6 e6eef8 ffffff')
    a,m,_=BED[int(round(cl(k)*5))];sh=np.zeros((H,W),bool);put(im,a,m,132,302+dy,1.)
    if di>0:im=(im*np.array([1-.45*di,1-.40*di,1-.15*di])).astype(np.uint8)
    return im
# ---------------------------------------------------------------- blood and the air sac
def wallstrip(seed=3):
    h=26;w=W+60;Yy,Xx=np.mgrid[0:h,0:w].astype(float);u=(Xx+.5)%50;d=np.minimum(u,50-u)-.8;im=np.zeros((h,w,4),np.uint8);bul=3.2*np.exp(-((u-25)/8)**2);k=(Yy>4-bul)&(Yy<11)&(d>0);v=.92-.07*(Yy-3+bul)+.03*noise(h,w,1,seed);c=ramp(np.clip(v,0,.99),hx('5a1230 8a2246 b83c5c dc6476 f29a98 fcc8b8 ffeadc'),.7);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(34,6,20,255);im[k,:3]=c[k];nu=(((u-25)/7)**2+((Yy-5.4)/2.7)**2);im[nu<1,:3]=(84,26,84);im[nu<.5,:3]=(144,64,140)
    u=(Xx+25.5)%50;d=np.minimum(u,50-u)-.8;bul=2.4*np.exp(-((u-25)/8)**2);k=(Yy>13)&(Yy<19+bul)&(d>0);v=.70-.05*(Yy-13)+.03*noise(h,w,1,seed+1);c=ramp(np.clip(v,0,.99),hx('10284a 1c4672 306c9c 5094c0 84c0dc c4e8f4'),.7);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&(im[...,3]==0);im[o]=(10,12,34,255);im[k,:3]=c[k];im[k,3]=255;nu=(((u-25)/7)**2+((Yy-17.6)/2.4)**2);im[(nu<1)&k,:3]=(40,30,110);return im
WS_=wallstrip()
def sacbg():
    sys.path.insert(0,AD+'..');import tubes as TB
    im=(TB.LU2[:, :]*.8).astype(np.uint8);k=np.zeros((H,W),bool)
    # the sac itself: big open pocket
    d=np.hypot((_X-150)/190,(_Y-96)/140)+.03*np.sin(np.arctan2(_Y-96,_X-150)*9);k=(_Y<236)&(d<1);im[(_Y<236)&(d<1.05)&~k]=(190,108,132);im[(_Y<236)&(d<1.02)&~k]=(250,190,190);v=.30+.30*np.exp(-(((_X-150)/110)**2+((_Y-90)/90)**2))+.04*noise(H,W,9,3);im[k]=ramp(np.clip(v,0,.99),hx('060a26 0c1440 162460 223a84 3456a8 4c78c8'),.9)[k]
    k=(_Y>=236)&(_Y<404);im[k]=ramp(np.clip(.30+.10*noise(H,W,3,8,7)+.30*np.sin(np.clip((_Y-248)/140,0,1)*np.pi),0,.99),hx('1a030a 2a0610 3c0a18 54101e 701a28'),.9)[k];return im
SAC=sacbg()
CP=[tuple(x) for x in np.random.default_rng(11).random((90,4))]
def blood(t,load,flow,fast=1.):
    """load 0..1 CO2 left in the blood; flow 0..1 air that carries it off"""
    im=SAC.copy();T_=t*1.0
    im[258:266][BT[258:266]<.5]=(30,4,12)
    for i,r in enumerate(rb):
        x=(r['x']+T_*r['v']*1.3)%(W+28)-14;y=262+(r['y']-96)/100*124+1.4*math.sin(t*2+r['p']);s=RB[r['l']][int(r['k']+t*1.2)%8 if r['l']==0 else r['k']];fly(im,s,x,y)
    if load>.35:k=np.zeros((H,W),bool);k[262:396]=BT[262:396]<(load-.35)*.7;im[k]=(im[k]*np.array([.62,.60,.95])).astype(np.uint8)
    # air moving in the sac
    for i,(a,b,e,f) in enumerate(CP[:int(26*flow)]):
        p=heave(t,1.05*fast);x=20+260*a+8*math.sin(t*3+f*9);y=lp(-20,210*b+10,.35+.65*p)+4*math.sin(t*5+e*9);fly(im,AIRB[1+i%3],x,y)
    n=int(86*load)
    for i,(a,b,e,f) in enumerate(CP[:n]):x=(a*(W+30)+T_*44*(.8+.4*e))%(W+30)-15;y=268+b*116+3*math.sin(t*3+f*9);fly(im,CO2[int(f*8+t*(1+e))%8],x,y)
    for i,(a,b,e,f) in enumerate(CP[40:40+int(34*flow)]):      # out through the wall and away
        p=(t*(.55+.35*e)*fast+b)%1;y=lp(300,-20,p**.9);x=16+268*a+(10*math.sin(t*3+f*9))*p;fly(im,CO2[int(f*8+t*2)%8],x,y)
    if flow<.3:                                                # stuck under the wall
        for i in range(int(14*(1-flow))):x=12+i*21.;fly(im,CO2[(i*3+int(t*3))%8],x,270+4*math.sin(t*6+i*1.7))
    o=int(t*0)%50
    for y0,z in((238,WS_[::-1]),(390,WS_)):q=im[y0:y0+26];w=z[:,o:o+W];m=w[...,3]>0;q[m]=w[...,:3][m]
    return im
# ---------------------------------------------------------------- lab slip
def slip():
    im=ramp(np.clip(.34+.10*np.sin(_X*.06+2*np.sin(_Y*.012))+.06*noise(H,W,(3),4)-.0004*_Y,0,.99),hx('0c0c24 16173a 222452 32366e 484e8c 6a72ac'),.9);k=np.zeros((H,W),bool);k[92:392,44:256]=True;s=np.roll(np.roll(k,9,0),8,1)&~k;im[s]=(im[s]*.4).astype(np.uint8);mat(im,k,.86-.0012*(_X-44)-.0004*(_Y-92)+.02*noise(H,W,2,3),'a89c84 ccc2a6 e6dcc2 f4eed8 fffcf0',OL,.6)
    im[92:122,44:256]=(34,60,140);im[92:94,44:256]=(110,150,236);txt(im,(150,107),'BLOOD TEST',VT(32),(240,246,255),'mm');r=np.random.default_rng(3)
    for i in range(3):y=138+i*13;im[y:y+3,58:58+int(r.uniform(50,96))]=(150,144,140);im[y:y+3,196:196+int(r.uniform(18,44))]=(150,144,140)
    txt(im,(150,204),'CARBON DIOXIDE',VT(32),(40,34,50),'mm');im[222:224,60:240]=(120,114,116)
    for i in range(6):y=330+i*9;im[y:y+2,58:58+int(r.uniform(90,180))]=(176,168,158)
    for x in range(48,256,10):im[388:392,x:x+5]=(34,36,80)
    return im
SLIP=slip()
def tick(v,x,y,s,q,col=(30,170,96)):
    p=[(x-s,y),(x-s*.3,y+s*.7),(x+s,y-s*.8)];n=cl(q/.18)
    for th,c in((int(s*.62)+4,OL),(int(s*.62),col),(max(1,int(s*.16)),(210,255,226))):
        a,b,c_=[tuple(int(i) for i in j) for j in p];k=cl(n*2.5);cv2.line(v,a,(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k))),c,th)
        if n>.4:k=cl((n-.4)/.6);cv2.line(v,b,(int(lp(b[0],c_[0],k)),int(lp(b[1],c_[1],k))),c,th)
def xx(v,x,y,s,q):
    n=cl(q/.12)
    for th,c in((int(s*.62)+4,OL),(int(s*.62),(226,34,52)),(max(1,int(s*.16)),(255,190,190))):
        for a in(-1,1):cv2.line(v,(int(x-s*.8),int(y-a*s*.8)),(int(lp(x-s*.8,x+s*.8,n)),int(lp(y-a*s*.8,y+a*s*.8,n))),c,th)
def slipscene(t,q):
    im=SLIP.copy()
    if q>0:txt(im,(126,262),'NORMAL',VT(48),(20,140,84),'mm');tick(im,224,262,16,q)
    return im
# ---------------------------------------------------------------- treatment props
def pmap(src,i):
    d=HER[src][i];P=d['P'];k=d['face'];ys,xs=np.nonzero(k);A=np.stack([P[...,0][k],P[...,1][k],np.ones(k.sum())],1);cx=np.linalg.lstsq(A,xs,rcond=None)[0];cy=np.linalg.lstsq(A,ys,rcond=None)[0];return lambda x,y:(float(cx@[x,y,1]),float(cy@[x,y,1]))
def mask(im,src,i,t,on=1.,dy=0):
    """high flow oxygen mask with its bag"""
    f=pmap(src,i);g=lambda x,y:(lambda p:(p[0],p[1]+dy))(f(x-.0075,y));bx,by=g(0,.648);br=.5+.5*math.sin(t*6.2)
    for s in(-1,1):
        a=g(s*.036,.712);b=g(s*.075,.735);cv2.line(im,tuple(map(int,a)),tuple(map(int,b)),OL,5);cv2.line(im,tuple(map(int,a)),tuple(map(int,b)),(150,236,200),3)
    # bag
    x0,x1,y0,y1=bx-27-2*br,bx+27+2*br,by+18,by+118;k=rbx(x0,y0,x1,y1,16)&~((np.abs(_X-bx)>12+(_Y-y0)*1.1)&(_Y<y0+20));v=.52-.34*(_X-bx)/30-.10*np.abs(np.sin((_X-bx)*.16+(_Y-by)*.03))+.25*np.exp(-((_X-bx+14)/4)**2);J=im.copy();mat(J,k,v,'14463e 2a7a68 58b498 9ae4c6 d8fff0 ffffff');im[:]=np.where(k[...,None],(im*.30+J*.70).astype(np.uint8),J)
    P=bez([(bx,by+14),(bx+30,by+40),(bx+70,by+30),(bx+110,by+110),(bx+190,by+130)],30);q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,OL,10);cv2.polylines(im,q,False,(76,190,150),7);cv2.polylines(im,[q[0]-[1,2]],False,(206,255,232),2)
    for j in range(7):
        u=1-((t*1.3+j/7)%1);x,y=P[int(u*(len(P)-1))];fly(im,AIRB[2],x,y)
    mat(im,rbx(bx-9,by-6,bx+9,by+22,3),.7-.05*(_X-bx),'14463e 2a7a68 58b498 9ae4c6 d8fff0')
    pts=np.array([g(*p) for p in((0,.762),(.013,.752),(.022,.732),(.037,.716),(.043,.696),(.036,.672),(.018,.654),(0,.650),(-.018,.654),(-.036,.672),(-.043,.696),(-.037,.716),(-.022,.732),(-.013,.752))]);z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.round(pts).astype(np.int32)],1);k=z>0;cx,cy=g(0,.70);v=.60-.010*(_X-cx)-.006*(_Y-cy);p=hx('2a7a68 58b498 8ed8bc c8f8e4 f4fffa');c=p[np.clip(np.floor(np.clip(v,0,.99)*5+BT-.5),0,4).astype(int)];im[k]=(im[k]*.56+c[k]*.44).astype(np.uint8)
    e=k&~(cv2.erode(z,np.ones((5,5)))>0);im[e]=(176,244,218);cv2.polylines(im,[np.round(pts).astype(np.int32)],True,OL,1)
    cv2.line(im,(int(cx-13),int(cy-34)),(int(cx-22),int(cy+4)),(255,255,255),3);cv2.line(im,(int(cx),int(cy-52)),(int(cx),int(cy-20)),(214,255,238),1)
    for s in(-1,1):x,y=g(s*.024,.690);d=np.hypot((_X-x)/7.,(_Y-y)/8.5);mat(im,d<1,.75-.35*((_X-x)+(_Y-y))/12,'2a7a68 58b498 9ae4c6 e4fff4');im[(np.abs(_X-x)<4)&(np.abs((_Y-y)%4-2)<.8)&(d<.7)]=(30,90,76)
    fog=k&(BT<.34*br*np.exp(-(((_X-cx)/20)**2+((_Y-cy)/18)**2))*2);im[fog]=(238,255,250)
PROPB=ramp(np.clip(.36+.03*noise(H,W,3,5)+.34*np.exp(-(((_X-120)/110)**2+((_Y-180)/130)**2))-.0004*_Y,0,.99),hx('08091f 0f1134 1a1e50 293070 3d4690 5a66ae'),.9)
def _spacer():
    im=PROPB.copy();y=224
    mat(im,rbx(-10,y-15,62,y+15,5),.66-.030*(_Y-y),'2c3a66 5468a0 8ea4d0 c8d8f0 f8fcff')          # mouthpiece
    k=rbx(40,y-44,206,y+44,20);J=im.copy();v=.56-.010*(_Y-y)+.34*np.exp(-((_Y-y+27)/4)**2)+.12*np.exp(-((_Y-y-32)/5)**2);mat(J,k,v,'1a2c62 34549a 6a94cc a8d0ee e6f8ff ffffff');im[:]=np.where(k[...,None],(im*.42+J*.58).astype(np.uint8),J)
    for x in(48,198):mat(im,rbx(x-5,y-47,x+5,y+47,4),.70-.010*(_Y-y),'14285e 2850a0 5088d4 98c4f6 e4f4ff')
    for i in range(4):x=84+i*28;im[y-44:y-30,x:x+2]=(220,240,255)
    return im
SPC=_spacer()
def inhal(im,pr,al,t):
    """press 0..1, second canister colour"""
    y=224;p=BLUE if not al else '0c3414 1c6a34 34a058 70d088 b8f4c0 f0fff0'
    mat(im,rbx(226,90+int(16*pr),262,180,7),.60-.030*(_X-240)+.25*np.exp(-((_X-234)/2.5)**2),STEEL);mat(im,rbx(222,86+int(16*pr),266,100+int(16*pr),4),.75-.02*(_X-240),STEEL)
    k=rbx(218,146,270,258,9)|rbx(200,y-24,262,y+24,8);mat(im,k,.58-.012*(_X-240)-.003*(_Y-200)+.20*np.exp(-((_X-226)/3)**2),p);mat(im,rbx(228,176,260,204,3),.86-.004*(_X-228),WHT,None);im[184:187,233:254]=(90,100,130);im[192:195,233:248]=(90,100,130)
def spacerscene(t,puffs,al):
    """puffs: list of puff times"""
    im=SPC.copy();y=224;pr=0;r=np.random.default_rng(5).random((70,4))
    for n,tp in enumerate(puffs):
        q=t-tp
        if -.06<q<.16:pr=math.sin(math.pi*cl((q+.06)/.22))
        if 0<=q<1.1:
            for i,(a,b,e,f) in enumerate(r):
                x=198-(290*q**.75)*(.45+.75*a);sp=min(1,q/.22);yy=y+(b*2-1)*36*sp*(1 if x>58 else max(.3,(x-20)/60))+2*math.sin(t*9+f*9)
                if x>-8:fly(im,(DRUG if (n%2==0) else [AIRB[1],AIRB[2],AIRB[2]])[2 if e>.6 else 1 if e>.3 else 0],x,yy)
            if q<.12:
                for j in range(9):a=-.7+j*1.4/8;cv2.line(im,(196,y),(int(196-(24+240*q)*math.cos(a)),int(y+(24+240*q)*math.sin(a)*.7)),(240,255,250),2)
    inhal(im,pr,al,t);return im
def _pack():
    im=PROPB.copy();k=rbx(50,84,250,372,12);s=np.roll(np.roll(k,10,0),9,1)&~k;im[s]=(im[s]*.4).astype(np.uint8);mat(im,k,.60-.0022*(_X-150)-.0010*(_Y-220)+.10*np.sin((_X+_Y)*.05)+.04*noise(H,W,2,7),STEEL);return im
PACK=_pack()
def tab(im,x,y,R,sq=1.):
    d=np.hypot((_X-x)/R,(_Y-y)/(R*sq));l=((_X-x)*-.55+(_Y-y)*-.83)/R;mat(im,np.hypot((_X-x)/R,(_Y-y-R*.26)/(R*sq))<1,.35-.2*(_X-x)/R,'8a7a90 b8a8be e0d6e4 ffffff');mat(im,d<1,.74+.20*l-.18*(d>.84)*(1-l),'9a86a4 c4b4cc e4dcea f8f4fa ffffff',None);k=(np.abs(_X-x)<max(1,R*.045))&(d<.8);im[k]=(150,134,160)
def packscene(t,q):
    """q time since the push"""
    im=PACK.copy()
    for j in range(3):
        for i in range(2):
            x,y=102+i*96,136+j*88;hit=(i,j)==(0,1);d=np.hypot(_X-x,_Y-y);l=((_X-x)*-.55+(_Y-y)*-.83)/34
            if hit and q>0:mat(im,d<33,.16-.2*l,'0a0c20 1a1e3a 343a5c 646c90');continue
            tab(im,x,y,24);J=im.copy();mat(J,d<34,.55+.40*l,'2a4a78 6090c0 a8d4f0 f0fcff');k=d<34;im[k]=(im[k]*.70+J[k]*.30).astype(np.uint8);e=(np.abs(d-34)<1.2);im[e]=(40,50,80);e=(np.abs(d-31)<1.2)&(l>.35);im[e]=(255,255,255)
    if q>0:
        k=ss(q,0,.34);tab(im,lp(102,150,k),lp(224,206,k)+4*math.sin(t*5),lp(24,72,k),lp(1,.86,k)+.05*math.sin(t*6))
        for j in range(10):
            a=j*.628+.2;R=78+130*q
            if q<.3:cv2.line(im,(int(150+R*math.cos(a)),int(206+R*math.sin(a))),(int(150+(R+16)*math.cos(a)),int(206+(R+16)*math.sin(a))),(255,220,250),2)
    return im
def _drip():
    im=PROPB.copy();im[0:40,148:152]=(170,180,200);im[0:40,147]=OL;im[0:40,152]=OL
    k=rbx(84,32,216,214,20)&~((np.abs(_X-150)>28+(214-_Y)*1.7)&(_Y>180));s=np.roll(np.roll(k,9,0),8,1)&~k;im[s]=(im[s]*.45).astype(np.uint8);v=.50-.0042*(_X-150)+.30*np.exp(-((_X-98)/4)**2)-.22*((_Y<66)*1.)*(-1)+.06*np.sin(_X*.12+_Y*.04);mat(im,k,v,'183a7a 2c62ac 5492d4 90c4f0 d0ecff ffffff');im[66:68,86:214]=(236,250,255);mat(im,rbx(94,94,206,150,4),.88,WHT);txt(im,(150,122),'MAGNESIUM',VT(32),(30,40,110),'mm');im[142:145,106:194]=(150,120,220)
    mat(im,rbx(143,208,157,232,2),.6-.03*(_X-150),STEEL);k=rbx(132,230,168,312,8);J=im.copy();mat(J,k,.55-.014*(_X-150)+.3*np.exp(-((_X-138)/2)**2),'2a4a88 6494cc b0d8f4 f4fdff');im[:]=np.where(k[...,None],(im*.55+J*.45).astype(np.uint8),J);return im
DRP=_drip()
def dripscene(t,vein=0.):
    im=DRP.copy();k=rbx(134,284+int(2*math.sin(t*9)),166,310,6);im[k]=(im[k]*.35+np.array([120,190,250])*.65).astype(np.uint8);im[284+int(2*math.sin(t*9)),135:166]=(236,250,255);p=(t*2.2)%1;y=int(236+46*p**2);M.blob(im,150,y,3.4,4.6,hx(BLUE),(8,20,60))
    P=bez([(150,312),(150,370),(120,420),(60,440),(-20,470)],30);q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,OL,12);cv2.polylines(im,q,False,(120,170,220),8);cv2.polylines(im,[q[0]-[2,1]],False,(230,246,255),2)
    for j in range(8):u=(t*.9+j/8)%1;x,y=P[int(u*(len(P)-1))];fly(im,_MGB,x,y)
    return im
_MGB=ball(3.4,'2a1070 5026b4 8450e8 b894ff ece0ff',(16,6,50))
def phonescene(t,ring):
    im=PROPB.copy();a=2.2*math.sin(t*58)*ring;J=np.zeros_like(im);J[:]=(1,2,3)
    mat(J,rbx(84,56,216,384,18),.62-.0040*(_X-150)-.0008*(_Y-200),'12162e 262c4e 444c78 7078a8 a8b0d8');mat(J,rbx(94,86,206,214,5),.35,'08200e 0c3a24 125a3c 1c8458',(8,10,24));J[88:213:4,95:206]=(J[88:213:4,95:206]*.82).astype(np.uint8);txt(J,(150,112),'CALLING',VT(32),(140,255,200) if int(t*5)%2 else (60,170,120),'mm');txt(J,(150,150),'INTENSIVE',VT(32),(236,255,244),'mm');txt(J,(150,180),'CARE',VT(48),(236,255,244),'mm');im0=J
    for i in range(12):x,y=112+(i%3)*38,238+(i//3)*30;mat(J,rbx(x-14,y-10,x+14,y+10,5),.72-.03*(_Y-y),'2a3052 5a6494 98a2ca d4dcf2 ffffff')
    mat(J,rbx(132,66,168,72,2),.2,'08091a 1a1c34')
    m=(J!=(1,2,3)).any(-1);sh=np.roll(np.roll(m,10,0),9,1);im[sh]=(im[sh]*.45).astype(np.uint8);put(im,J,m,150,260,1.,a)
    for s in(-1,1):
        for j in range(3):
            p=(t*2+j/3)%1;R=int(20+46*p);c=(255,214,90) if p<.6 else (150,120,80);cv2.ellipse(im,(150+s*66,150),(R,int(R*1.25)),0 if s>0 else 180,-38,38,OL,5);cv2.ellipse(im,(150+s*66,150),(R,int(R*1.25)),0 if s>0 else 180,-38,38,c,3)
    return im
