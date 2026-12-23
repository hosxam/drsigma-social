import sys;sys.path[:0]=['/home/claude/px/vid/brokentoys','/home/claude/px']
from kit import *
import kit;_b=kit._b
A_='/home/claude/px/vid/brokentoys/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
C,DUR=cues('brokentoys',dict(why=('so why',0,-.08),teeth=('her teeth',0,-.05),five=('shes five',0,-.08),pale=('shes been',0,-.08),month=('a month',0,0),bru=('she has',0,-.08),nob=('nobody',0,-.05),fev=('and now',0,-.08),go=('go inside',0,-.08),bones=('her bones',0,-.05),fac=('thats the',0,-.08),three=('three lines',0,-.05),red=('red cells',0,-.08),plat=('platelets plug',0,-.10),white=('white cells',1,-.08),then=('then one',0,-.08),wrong=('goes wrong',0,-.05),grow=('it wont',0,-.08),die=('it wont',1,-.08),only=('it only',0,-.08),copies=('the copies',0,-.10),one=('and one',0,-.05),quiet=('go quiet',0,-.05),few=('few red',0,-.08),sop=('so shes',0,-.08),fewp=('few platelets',0,-.08),bleeds=('so she',0,-.08),all=('and all',0,-.08),never=('they never',0,-.05),that=('thats why',0,-.08),called=('its called',0,-.08),leuk=('leukemia',0,-.02),easy=('and its',0,-.08),up=('white cells',3,-.08),inf=('just an',0,-.05),bruq=('then why',0,-.08),p1=('pale',2,-.06),p2=('bruised',0,-.06),p3=('feverish',0,-.06),count=('blood count',0,-.08),look=('and look',0,-.08),under=('under a',0,-.05),even=('even if',0,-.08),norm=('normal',0,-.05),sold=('she didnt',0,-.08),had=('she had',0,-.08),full=('full of',1,-.06),toys=('toys',0,0)),tail=1.25)
c=C;PUR=(136,84,200);TEAL=(20,150,138);AMB=(222,146,36);BLU=(70,120,200)
FA,BD,BS,WL,FC_,PR,CE=[ld(n) for n in('face','body','basin','wall','fac','props','cells')]
BY8=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];pp=lambda t,sp,n:int(t*sp)%n
def nview(yaw,pitch):
    y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
FCAM=dict(R=nview(-7,36),c=np.array([.0,.14,.02]),ppm=88)
def proj(X,cam=FCAM):q=(np.asarray(X,float)-cam['c'])@cam['R'].T;return np.stack([q[...,0]*cam['ppm']+W/2,H/2-q[...,1]*cam['ppm'],q[...,2]],-1)
def spr(v,q,x,y,al=None,dark=0,flash_=0):
    a,m=q[0],q[1];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(v.shape[0],y0+h),max(0,x0),min(v.shape[1],x0+w)
    if ya>=yb or xa>=xb:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=m[s]
    if al is not None:k=k&(BY8[D]<al)
    p=a[s][k]
    if dark:p=(p*(1-dark)).astype(np.uint8)
    if flash_:p=(255-(255-p.astype(float))*(1-flash_)).astype(np.uint8)
    v[D][k]=p
def shad(v,x,y,rx,ry):
    x0,x1,y0,y1=max(0,int(x-rx)),min(W,int(x+rx)+1),max(0,int(y-ry)),min(H,int(y+ry)+1)
    if x0>=x1 or y0>=y1:return
    k=((X_[y0:y1,x0:x1]-x)/rx)**2+((Y_[y0:y1,x0:x1]-y)/ry)**2<1;s=v[y0:y1,x0:x1];s[k]=(s[k]*.55).astype(np.uint8)
def glow(im,x,y,r,col,g=.5):
    k=np.floor(np.clip(1-np.hypot(X_-x,Y_-y)/r,0,1)*g*7+BY8*.95)/7;return np.clip(im+(np.array(col)-im*.25)*k[...,None]*.6,0,255).astype(np.uint8)
# ------------------------------------------------------------------ gauges
def lev(t):
    f=c['copies'];q=(ss(t,c['one'],c['one']+1.1),ss(t,c['one']+.75,c['quiet']+.35));w=ss(t,c['only'],c['one']);return lp(.86,.16,q[0]),lp(.80,.10,q[1]),lp(.62,1.,w)
def gauges(v,t,t0=0,on=(1,1,1)):
    L=lev(t);q=ss(t,t0,t0+.18);y=int(lp(-46,26,q));w=78;h=40;N=('RED CELLS','PLATELETS','COPIES' if t>c['copies'] else 'WHITE CELLS');K=((224,60,64),(236,166,46),(150,96,220) if t>c['copies'] else (96,150,236))
    if y<2:return
    for i in range(3):
        x=12+i*84;v[y+3:y+h+3,x+3:x+w+3]=(8,4,10);v[y-1:y+h+1,x-1:x+w+1]=(12,8,16);v[y:y+h,x:x+w]=(30,18,30);bad=L[i]<.4 or(i==2 and t>c['copies']);v[y:y+2,x:x+w]=K[i];txt(v,(x+w//2+1,y+11),N[i],SK,(250,232,214),'mm');n=10;f=L[i]*n+.25*math.sin(t*5+i)
        for j in range(n):
            a=x+5+j*7;on_=j<f;v[y+20:y+34,a:a+5]=K[i] if on_ else (58,40,54);v[y+20:y+22,a:a+5]=tuple(min(255,int(u*1.3+30)) for u in K[i]) if on_ else (74,54,66)
        if bad and int(t*5)%2:v[y-1:y,x-1:x+w+1]=v[y+h:y+h+1,x-1:x+w+1]=(255,90,90);v[y-1:y+h+1,x-1]=v[y-1:y+h+1,x+w]=(255,90,90)
# ------------------------------------------------------------------ the factory
F0=FC_['bg'] if 'bg' in FC_ else FC_;NM=F0['names'];PID=F0['pid'];FX,FZ=F0['X'][...,0],F0['X'][...,2];LX=(-.98,0.,.98);ZT,ZE=-1.95,1.55;LEN=ZE-ZT
BM_=[np.nonzero(PID==NM.index('belt%d'%i)) for i in range(3)];BZ=[FZ[b] for b in BM_];RV=np.nonzero(PID==NM.index('river'));RX,RZ=FX[RV],FZ[RV]
DIAL=[proj((x,.62,ZT+.034))[:2] for x in LX];LANE=[(np.abs(FX-x)<.46)&(PID>=0)&np.isin(PID,[NM.index(n+str(i)) for n in('belt','rail','mach','fun','bolt','lip','dialr','dial','mouth','roll')]) for i,x in enumerate(LX)]
RVP=hx('2c0410 4a0818 6e1020 96182a bc2834 d84848 f07460')
_t=np.linspace(0,70,1401)
def _sp(i):
    a=(c['one'],c['one']+.75,c['only'])[i];return .62*(1-(.86,.90,.80)[i]*np.clip((_t-a)/.7,0,1))
OFF=[np.concatenate([[0],np.cumsum(_sp(i))[:-1]])*(_t[1]-_t[0])+6 for i in range(3)]
off=lambda i,t:float(np.interp(t,_t,OFF[i]));GAP=(.45,.30,.66)
_r=np.random.default_rng(5)
def _pile():
    P=[];r=np.random.default_rng(12)
    for i in range(900):
        x,z=r.uniform(-1.62,1.66),r.uniform(-1.55,1.50);on=min(abs(x-l) for l in LX)<.40;lay=0
        if len([0 for q in P if (q[0]-x)**2+(q[2]-z)**2<.235**2]):continue
        P.append((x,(.0 if on else -.42)+.19,z,int(r.integers(0,12)),r.choice([15,20,20])))
    for i in range(260):
        x,z=r.uniform(-1.4,1.45),r.uniform(-1.3,1.25)
        if len([0 for q in P if q[1]>.35 and (q[0]-x)**2+(q[2]-z)**2<.42**2]):continue
        P.append((x,.42,z,int(r.integers(0,12)),20))
    return sorted(P,key=lambda q:q[2]-.6*q[1])
PILE=_pile();SPAWN=np.array([math.hypot(p[0]-.98,(p[2]-.2)*.8)+(.75 if p[1]>.4 else 0) for p in PILE]);SPAWN=SPAWN/SPAWN.max();PJ=proj(np.array([p[:3] for p in PILE]));KEY=_r.integers(0,8,len(PILE))
def _toy():
    P=[];r=np.random.default_rng(21)
    for lay,n,y0,g in((0,900,.22,.60),(1,300,.62,.80)):
        for i in range(n):
            x,z=r.uniform(-1.5,1.5),r.uniform(-1.5,1.35)
            if any((q[0]-x)**2+(q[2]-z)**2*.8<g*g for q in P if q[3]==lay):continue
            P.append((x,y0-(.25 if lay==0 else 0),z,lay))
    return sorted(P,key=lambda q:q[2]-.6*q[1])
TOY=_toy();TS=np.array([math.hypot(p[0]-.98,(p[2]-.2)*.8)+.2*p[3] for p in TOY]);TS=TS/TS.max();TP=proj(np.array([p[:3] for p in TOY]))
def _o2():
    o=[]
    for i in range(12):z=np.zeros((15,15,3),np.uint8);z[:]=(1,2,3);mol(z,7,7,OX,3,i*math.pi/6);o.append((z,(z!=(1,2,3)).any(-1)))
    return o
O2S=_o2()
def lanes(t,i):
    """cells riding on line i : list of (z,x,n)"""
    o=off(i,t);g=GAP[i];n1=int(o/g);S=off(i,(c['one'],c['one']+.75,c['then']-1.15)[i])/g;out=[]
    for n in range(n1,max(0,n1-int((LEN+.9)/g)-1),-1):
        if (n>S and (i==2 or n%4)) or (i<2 and n%4 and t>(c['one'],c['one']+.75)[i]+.25+((n*7)%11)*.07):continue
        z=ZT+.12+o-n*g
        if z<ZE+.85:out.append((z,LX[i]+(((n*37)%17)/17-.5)*(.24,.40,.12)[i],n))
    return out
def fac(t,flood=0.,o2=False,dimq=True,toys=0.,cells_=True,night=0.,rogue=None):
    im=F0['im'].copy()
    for i in range(3):
        o=off(i,t);u=((BZ[i]-o)/.20)%1;b=BM_[i];a=im[b].astype(np.int16);a[u<.10]=a[u<.10]*5//10;k=(u>=.10)&(u<.22);a[k]=a[k]*13//10+14;im[b]=np.clip(a,0,255)
    # stream of blood under the quay
    v=.42+.20*np.sin(RX*7+t*3.1+2*np.sin(RZ*5+t))+.14*np.sin(RX*17-t*4+RZ*9)-.10*(RZ-2.4);im[RV]=RVP[np.clip((v*7+BY8[RV]*.9).astype(int),0,6)]
    for j in range(16):
        x=(j*.37+t*.42)%4.4-2.2;z=2.0+((j*53)%17)/17*1.6;q=proj((x,-.88,z));spr(im,CE['rb'][11][(int(t*5)+j)%12],q[0],q[1])
    L=lev(t)
    for i in range(3):
        x,y=DIAL[i];a=-2.2+4.4*L[i]*(1 if i<2 else 1)+.06*math.sin(t*17+i);cv2.line(im,(int(x),int(y)),(int(x+7*math.sin(a)),int(y-6*math.cos(a))),(190,30,40),2);im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(30,16,24)
    if dimq:
        for i,a in((0,c['one']+.1),(1,c['one']+.85)):
            k=ss(t,a,a+.35)
            if k>0:im[LANE[i]]=(im[LANE[i]]*(1-.52*k)).astype(np.uint8)
    A=[]
    if cells_:
        for i in range(3):
            for z,x,n in lanes(t,i):
                d=max(0,z-ZE);y=(.12,.07,.21)[i]-3.4*d*d;zz=z
                if y<-.92:continue
                p=proj((x,y,zz));q=proj((x,0,zz));A.append((zz,p,q if d==0 else None,(CE['rb'][15],CE['pl'][8 if n%2 else 11],CE['ne'][20])[i][(int(z*7)+n*5)%12],i,n))
    if rogue is not None:
        p=proj((.98,.26,rogue));A.append((rogue,p,proj((.98,0,rogue)),CE['bl'][27][int(t*6)%12],3,0))
    nf=flood*1.35
    if flood>0:
        for j,p in enumerate(PILE):
            q=nf-SPAWN[j]
            if q<=0:continue
            if toys*1.25>SPAWN[j]+.12:continue
            x,y=PJ[j,0],PJ[j,1];r=p[4] if q>.10 else 11;w=1.2*math.sin(t*2.6+j*1.7);A.append((p[2]-.6*p[1],(x,y+w),None,CE['bl'][r][(p[3]+int(t*3+j*.37))%12],5,q))
    if toys>0:
        for j,p in enumerate(TOY):
            tk=toys*1.25-TS[j]
            if tk<=0:continue
            s=PR['win'][(j*5+p[3])%3][(int(t*(4+j%3))+j)%4 if j%3 else j%4];A.append((p[2]-.6*p[1]+.3,(TP[j,0]+(1.2*math.sin(t*19+j) if j%3 else 0),TP[j,1]-26*math.exp(-tk*9)*abs(math.cos(tk*16))),None,(s['im'],s['m']),4,tk))
    A.sort(key=lambda a:a[0])
    for z,p,s,q,i,n in A:
        if s is not None:shad(im,s[0]+5,s[1]+3,(15,9,20,26)[i],(7,4,9,12)[i])
        elif i==5:shad(im,p[0]+4,p[1]+13,17,8)
        spr(im,q,p[0],p[1],flash_=.55*math.exp(-n*26) if i==5 else 0)
        if o2 and i==0:
            for k in range(3):a=t*1.4+k*2.1+n;spr(im,O2S[int(a*12/6.2832)%12],p[0]+15*math.cos(a),p[1]-5+9*math.sin(a))
    if night:im=np.clip(im*(1-night*(1-np.array([.52,.42,.66]))),0,255).astype(np.uint8)
    return np.ascontiguousarray(im)
# ------------------------------------------------------------------ bathroom
BG=BS['bg'];BC=dict(R=nview(-14,52),c=np.array([0,0,.02]),ppm=150)
def basin(t,q=9.,blood=1.,foam=1.):
    """q : seconds since the brush was let go"""
    im=BG['im'].copy();bw=BG['pid']==BG['names'].index('bowl');X=BG['X'];x,z=X[...,0],X[...,2]-.12;a=np.arctan2(z,x*.8);r=np.hypot(x*.8,z)
    if foam:
        n=noise(H,W,5,3);n2=noise(H,W,11,6);f=bw&(r<.52*foam+.07*n2)&(X[...,1]<-.10)&(n2+.35*np.sin(3*a+r*14-t*2.2)>-.22);im[f]=np.clip(im[f]*.4+np.array([226,240,246])*.62,0,255)
        if blood>0:
            sw=np.sin(2*a+7.5*np.log(r+.05)-t*3.0+.35*n);g_=bw&(r<.05+.40*blood)&(X[...,1]<-.12);w_=np.clip(1.15-r/(.08+.42*blood),0,1);k=g_&(sw>.30)&(BY8<.35+w_);im[k]=(im[k]*np.array([1.,.70,.75])+np.array([8,24,26])).clip(0,255);k=g_&(sw>.74)&(BY8<.25+w_*1.2);im[k]=(236,112,132);k=g_&(sw>.95)&(BY8<w_*1.3);im[k]=(206,58,84)
        g=np.random.default_rng(8)
        for i in range(34):
            u=g.uniform(0,6.28)+t*.5;rr=g.uniform(.10,.46);p=proj((rr*math.cos(u)/.8,-.27+.24*rr,.12+rr*math.sin(u)*.9),BC);R=int(g.integers(2,5));cv2.circle(im,(int(p[0]),int(p[1])),R,(150,186,200),1);im[int(p[1])-1,int(p[0])-1]=(255,255,255)
    b=BS['br'];T=[0,.07,.13,.19,.23,.29,.35,.42,.46];i=max(j for j in range(9) if q>=T[j]) if q>=0 else None
    if i is not None:
        d=b[i];ox,oy=d['o'];h,w=d['m'].shape;ds=(16,14,12,8,4,9,6,4,4)[i];S=np.zeros((H,W),bool);S[oy:oy+h,ox:ox+w]=d['m'];s=np.roll(np.roll(S,ds,0),ds//2,1)&(BG['pid']>=0);im[s]=(im[s]*.62).astype(np.uint8);im[oy:oy+h,ox:ox+w][d['m']]=d['im'][d['m']]
        if .19<q<.75:
            g=np.random.default_rng(2);u=q-.19
            for j in range(26):
                an=g.uniform(0,6.28);vv=g.uniform(60,190);px=150+math.cos(an)*vv*u;py=285+math.sin(an)*vv*u*.6-90*u+260*u*u;R=2 if j%3 else 3
                if 3<px<W-4 and 3<py<H-4:cv2.circle(im,(int(px),int(py)),R,(246,252,255) if j%4 else (250,140,156),-1)
    dy=int(((t*1.3)%1)**2*70);p=proj((0,.36,-.42),BC);cv2.ellipse(im,(int(p[0]),int(p[1])+dy),(2,4),0,0,360,(196,226,240),-1)
    return np.ascontiguousarray(im)
WG=WL['bg']['im']
def lampd(im,t,which='b',y=40,sc=.62,al=None,sw=3.2,amp=5,lit=1.):
    d=WL['lamp'+which];a=amp*math.sin(t*sw);x=150+(y+150)*math.sin(math.radians(a))*.4
    if lit:im[:]=glow(im,x,y+38*sc/.62,190,(255,226,150),.75*lit)
    put(im,d['im'],d['m'],x,y,sc,a,al);return im
def face(t,k,mode='im',mix=None,lamp=True,dy=0,wipe=None):
    im=WG.copy()
    if lamp:lampd(im,t,y=16)
    d=FA[k];b=int(round(1.5*math.sin(t*2.7)))+dy
    if (t*.31)%1>.955 and k in('a','sm'):d=FA['c']
    f=d[mode]
    if wipe is not None:n=noise(H,W,14,5);s=(Y_-90)/300+.12*n<wipe*1.25;f=np.where(s[...,None],d['pale'],f)
    m=np.roll(d['m'],b,0);f=np.roll(f,b,0);sh=np.roll(np.roll(m,9,0),12,1)&~m;im[sh]=(im[sh]*.62).astype(np.uint8);im[m]=f[m];return np.ascontiguousarray(im)
# standing, legs, x-ray
def room(t):
    im=WG.copy();lampd(im,t,y=2,sc=.5);fl=Y_>452;im[fl]=ramp(np.clip(.55+.05*noise(H,W,9,2)-.004*(Y_-452)-.12*(((X_-150)/(1+np.maximum(0,Y_-452)*.02)//26+(Y_-452)//14)%2),0,.99),hx('0c2230 1a4a5c 327c84 62aeaa aed8d0 e4f4ec'),.8)[fl];im[450:453]=(12,30,36);return im
def _tiles():
    n=noise(H,W,2.5,3);n2=noise(H,W,20,6);u,v=X_%44,Y_%36;e=(u<2)|(v<2);im=ramp(np.clip(.60+.06*n2+.03*n-.0032*(u-22)-.004*(v-18)-.0004*(X_-150),0,.99),hx('1c5a5a 2a7874 42968e 62b0a4 86c8b8 acdccc cdece0'),.9).copy();im[e]=ramp(np.clip(.4+.05*n,0,.99),hx('0c3a3e 1a5054 2a686a 3c8080'),.8)[e];fl=Y_>418
    im[fl]=ramp(np.clip(.56+.05*n2+.03*n-.003*(Y_-418)-.10*(((X_+Y_)//30+(X_-Y_)//30)%2),0,.99),hx('4c2216 824228 b87046 e0a980 f4d2ae fdeedc'),.8)[fl];im[412:418]=(236,226,206);im[410:412]=im[418:420]=(20,30,34);return im.astype(np.uint8)
LEGB=_tiles()
def _lg():
    d=BD['legs'];o={}
    for k in('im','m','part'):a=d[k];z=np.zeros_like(a);z[:,18:168]=a[:,0:150];b=z.copy();b[:,132:282]=a[:,150:300];o[k]=(z,b)
    m=np.zeros((H,W),bool);im=np.zeros((H,W,3),np.uint8);pt=np.zeros((H,W),np.int8)
    for s_ in(0,1):
        a=np.zeros((H,W),bool);q=d['m'];sx=(18,-18)[s_];L=np.zeros((H,W),bool);L[:,:150]=s_==0;L[:,150:]=s_==1;a=np.roll(q&L,sx,1);im[a]=np.roll(d['im'],sx,1)[a];pt[a]=np.roll(d['part'],sx,1)[a];m|=a
    return dict(im=im,m=m,part=pt)
LG=_lg()
BRU=[(92,206,13,16,1,0),(110,262,9,11,2,1),(208,196,11,13,3,2),(224,240,15,17,4,0),(214,296,8,9,5,1),(108,186,7,8,6,2)]
BP=[hx('3a1238 5a1c50 7c3068 a05078'),hx('2a1a4c 443070 665090 8c74a8'),hx('5a4a2c 7c6a3a 9c8850 bca470')]
def legs(t,k):
    im=LEGB.copy();d=LG;f=d['im'].copy();sk=d['m']&(d['part']==9)
    for x,y,rx,ry,s,p in BRU:
        q=cl(k*2.2-.18*s*1.0)
        if q<=0:continue
        n=noise(H,W,5,s);e=np.hypot((X_-x)/rx,(Y_-y)/ry)+.42*n;K=sk&(e<1.05*q);g=(f[K]@np.array([.3,.59,.11]))/235;pal=BP[p];c0=pal[np.clip((3.6*(.35*g+.65*np.clip(e[K],0,1))+BY8[K]*.7-.2).astype(int),0,3)];a=np.clip(1.25-e[K],.25,.78)[:,None];f[K]=f[K]*(1-a)+c0*g[:,None]**.5*a
    m=d['m'];sh=np.roll(np.roll(m,8,0),12,1)&~m;im[sh]=(im[sh]*.6).astype(np.uint8);im[m]=f[m];return np.ascontiguousarray(im)
def stand(t):
    im=room(t);d=BD['st1' if (t*.6)%1>.94 else 'st0'];m=d['m'];s=(((X_-160)/74)**2+((Y_-497)/11)**2<1);im[s]=(im[s]*.55).astype(np.uint8);im[m]=d['im'][m];return np.ascontiguousarray(im)
GP=hx('04081c 08143a 0e2660 184490 2c70bc 58a4dc a0d8f4 e8faff')
def ghost(t,k):
    im=stand(t);d=BD['st0'];m=d['m'];g=(d['im']@np.array([.3,.59,.11]))/255;o=np.clip(im*(1-.90*k)+np.array([6,12,34])*.8*k,0,255).astype(np.uint8);e=cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0;v=.10+.42*g+.35*(m&~e);G=GP[np.clip((v*8+BY8*.8).astype(int),0,7)];s=m&(BY8<k*1.1);o[s]=G[s]
    f=BD['fem'];q=f['m'];p=.5+.5*math.sin(t*9);h=cv2.dilate(q.astype(np.uint8),np.ones((7,7)))>0;h=h&~q&(BY8<.55*k*(.6+.4*p));o[h]=(255,176,90);pal=hx('5a2a1a 9c5a3a d89a68 f4cc98 fff0cc ffffff');z=q&(BY8<k*1.2);o[z]=pal[np.clip((f['v']*6+BY8*.7).astype(int),0,5)][z];y=int(60+((t*170)%420));o[y:y+2]=np.clip(o[y:y+2]*1.5+30*k,0,255);return np.ascontiguousarray(o)
def _bone():
    """long section of the shaft : hard wall, spongy struts, red marrow"""
    u=(X_-150)+.10*(Y_-260)+9*np.sin(Y_/120);n=noise(H,W,3,2);n2=noise(H,W,13,4);w=96+5*n2+.00055*(Y_-260)**2;au=np.abs(u);im=ramp(np.clip(.34+.16*n2+.05*n-.0012*(au-w),0,.99),hx('10040e 2a0c1a 4a1828 702a38 984650 c0706c'),.9)
    mu=au>w+15;fb=np.sin(u*.55+2.5*n2+Y_*.05);im[mu]=ramp(np.clip(.42+.16*fb+.12*n2-.001*u,0,.99),hx('2c0610 5a101c 8c202c b83c40 d86456 f09a7c'),.8)[mu]
    a=noise(H,W,17,8);b=noise(H,W,17,9);s=np.minimum(np.abs(a),np.abs(b));ins=au<w;mar=ramp(np.clip(.46+.16*n2+.10*n-.0008*u,0,.99),hx('2c0208 5e0812 960f1c c42830 e44c44 f88468'),.9);im[ins]=mar[ins];st=ins&(s<.10+.10*(au/w)**3);edge_=ins&(s<.15+.10*(au/w)**3)&~st;im[edge_]=(60,8,18)
    gy,gx=np.gradient(gaussian_(s));im[st]=ramp(np.clip(.66-6*gx-6*gy+.05*n,0,.99),hx('7a4438 b07a5c dcb088 f6dcb4 fff4dc ffffff'),.8)[st];co=(au>=w)&(au<w+15);im[co]=ramp(np.clip(.80-.0045*u-.03*(au-w)+.05*np.sin(Y_*.5+3*n2)+.05*n,0,.99),hx('6a3c34 a4745c d8ac88 f2d8b2 fdf0d6 ffffff'),.8)[co]
    for e in(w,w+15):im[np.abs(au-e)<1.1]=(38,8,20)
    return im.astype(np.uint8)
def gaussian_(a):return cv2.GaussianBlur(a.astype(np.float32),(0,0),2)
BONE=_bone()
def bone(t):
    im=BONE.copy()
    for j in range(46):
        y=(j*71+t*46)%560-20;x=150-.10*(y-260)-9*math.sin(y/120)+((j*43)%29/29-.5)*150+3*math.sin(t*3+j);q=CE['rb'][8] if j%3 else (CE['ne'][20] if j%2 else CE['pl'][8]);spr(im,q[(int(t*6)+j)%12],x,y)
    return np.ascontiguousarray(im)
# ------------------------------------------------------------------ the leak and the plug ; white cell and germ
def _wall():
    n=noise(H,W,2.5,2);n2=noise(H,W,16,4);y0=248+5*np.sin(X_/38)+3*n2;im=ramp(np.clip(.36+.16*n2+.06*n+.0007*Y_,0,.99),hx('28040e 4a0a18 721424 9c2230 c03a40 dc5e52'),.9).copy();lo=Y_>y0
    im[lo]=ramp(np.clip(.52+.15*n2+.06*n+.06*np.sin(Y_*.34+X_*.05+3*n2)-.0011*(Y_-250),0,.99),hx('2a1226 4c2440 764060 a4687e d09a9c f2cfbe'),.9)[lo];b=lo&(Y_<y0+26);v=(X_+.6*(Y_-y0))%52;d=np.hypot((v-26)/24,(Y_-y0-13)/12);im[b]=ramp(np.clip(.80-.30*d-.010*(v-26)-.012*(Y_-y0-13)+.04*n,0,.99),hx('5a1424 8c2a34 c05650 e48a70 f8bc98 fee6cc'),.8)[b];nu=b&(np.hypot((v-26)/8,(Y_-y0-13)/5)<1);im[nu]=ramp(np.clip(.6-.03*(v-26),0,.99),hx('3a1040 6a2864 9a4a86 c47aa8'),.8)[nu];e=b&((v<1.6)|(Y_<y0+2)|(Y_>y0+24));im[e]=(44,6,20)
    hole=lo&(Y_<y0+27)&(np.abs(X_-150+2*n)<21);im[hole]=(116,20,34);he=lo&(Y_<y0+27)&(np.abs(np.abs(X_-150+2*n)-22)<1.6);im[he]=(40,4,16);return im.astype(np.uint8)
VW_=_wall();PLG=[(136,254,0),(152,252,3),(165,256,6),(143,266,2),(159,267,5),(136,277,8),(152,279,1),(166,276,4),(146,243,7),(160,242,9)]
def leak(t,t0,plug):
    im=VW_.copy();q=t-t0;k=ss(q,.35,.95) if plug else 0
    for j in range(40):
        x=(j*47+t*95)%360-30;y=60+((j*61)%180)+6*math.sin(t*2+j)
        if j%5 or not plug:spr(im,CE['rb'][15][(int(t*6)+j)%12],x,y)
        else:spr(im,CE['pl'][8][(int(t*6)+j)%12],x,y)
    nL=22
    for j in range(nL):                                   # red cells that slip out
        u=((t*.75+j/nL)%1);out=u*(1-0*k)
        if plug and q>.55 and u<.30+.9*(q-.55):continue
        a=((j*29)%11/11-.5);x=150+a*(20+150*max(0,u-.25));y=232+u*190+30*u*u;spr(im,CE['rb'][11][(int(t*7)+j)%12],x,y)
    if plug:
        for i,(x,y,s) in enumerate(PLG):
            z=ss(q,.18+i*.07,.42+i*.07)
            if z>0:spr(im,CE['pl'][11][(s+int((1-z)*8))%12],lp(x-150-10*i,x,z),lp(90+13*i,y,z))
        if q>1.0:
            for i in range(7):a=i*2.3;cv2.line(im,(int(132+i*6),int(248+5*math.sin(a))),(int(138+i*5),int(276+4*math.cos(a))),(255,240,196),1)
    return np.ascontiguousarray(im)
GB=bgd('1a0818 2e1024 481a30 68283c',8,(150,220,150))
def fight(t,t0):
    im=GB.copy();q=t-t0
    for j in range(14):spr(im,CE['rb'][11][(int(t*5)+j)%12],(j*67+t*24)%340-20,(j*97)%470+5*math.sin(t+j),dark=.45)
    k=ss(q,.0,.42);x=lp(40,140,k);y=lp(300,236,k);gx,gy=lp(222,168,ss(q,.42,.80)),lp(190,222,ss(q,.42,.80));B=CE['ba'][int(t*5)%16 if q<.4 else 5]
    for j in range(3):spr(im,CE['ba'][(int(t*4)+5*j)%16],(215,90,238)[j]+6*math.sin(t*3+j),(330,130,96)[j])
    d=CE['ne'][34][int(t*7)%12];put(im,d[0],d[1],x,y,1.9+.10*math.sin(t*8));
    if q<1.05:spr(im,B,gx,gy,al=1-ss(q,.80,1.05))
    if .78<q<1.1:cv2.circle(im,(int(gx),int(gy)),int(8+90*(q-.78)),(255,230,190),2)
    return np.ascontiguousarray(im)
def idle(t,t0):
    im=GB.copy();q=t-t0;r=np.random.default_rng(4);A=[]
    for j,(x,y,s) in enumerate(((70,150,44),(188,118,44),(240,232,44),(128,250,44),(40,276,44),(200,340,44),(96,372,44))):b=CE['bl'][s][(j*2+int(t*4))%12];spr(im,b,x+2*math.sin(t*1.6+j),y+3*math.sin(t*1.9+j*2))
    n=int(lp(4,15,ss(q,.2,2.4)))
    for j in range(n):
        u=(t*.34+j*.137)%1;x=lp(-30,340,u);y=60+((j*83)%350)+22*math.sin(u*9+j);spr(im,CE['ba'][(int(t*5)+j*3)%16],x,y)
    return np.ascontiguousarray(im)
# ------------------------------------------------------------------ the one that goes wrong, close
def _mac():
    n=noise(H,W,3,3);n2=noise(H,W,20,5);v=.40+.06*n2+.04*n-.0006*(Y_-200);im=ramp(np.clip(v,0,.99),hx('0e0a18 1e182c 342c48 4e4466 6e6286 9486a8'),.9).copy();r=(X_<34)|(X_>266);im[r]=ramp(np.clip(.60+.03*n-.012*np.abs(np.where(X_<150,X_,X_-W+0)-16)*(X_<150)-.012*np.abs(X_-284)*(X_>150),0,.99),hx('0c1640 14265e 203c80 3056a2 4674c0 6694d8 8eb4ea'),.8)[r];im[(np.abs(X_-34)<1.5)|(np.abs(X_-266)<1.5)]=(10,6,18);return im.astype(np.uint8)
MAC=_mac()
def mac(t,sp=0.):
    im=MAC.copy();u=((Y_-t*sp)/58)%1;b=(X_>36)&(X_<264);k=b&(u<.05);im[k]=(im[k]*.45).astype(np.uint8);k=b&(u>=.05)&(u<.11);im[k]=np.clip(im[k]*1.35+12,0,255)
    for x in(17,283):
        for j in range(6):y=int((j*100+t*0)%560)-10+30;cv2.circle(im,(x,y),7,(60,30,8),-1);cv2.circle(im,(x-1,y-1),5,(230,170,60),-1);cv2.circle(im,(x-2,y-2),1,(255,246,200),-1)
    return im
def rogue_(t):
    a=c['grow'];d=c['die'];o=c['only'];im=mac(t,0)
    if t<o:
        w=2.2*math.sin(t*23)*math.exp(-3*((t-a)%.96));spr_=CE['bl'][86][int(t*7)%12]
        if t>d:
            for i,(x,y) in enumerate(((66,118),(236,130),(60,350),(240,346))):q=ss(t,d+.12+i*.06,d+.60+i*.06);dd=CE['ne'][34][(i*3+int(t*4))%12];al=1-q;put(im,dd[0],dd[1],x,y+8*q,1.05-.25*q,0,al)
        shad(im,162,322,78,24);put(im,spr_[0],spr_[1],150+w,236+3*math.sin(t*5),1.+.02*math.sin(t*6))
        if t<d+.1:                                     # what it should turn into
            q=ss(t,a+.10,a+.24)*(1-ss(t,d-.02,d+.1));x,y=226,112
            if q>.05:
                im=np.ascontiguousarray(im);R_=int(36*q);cv2.circle(im,(x+3,y+4),R_+2,(6,4,10),-1);cv2.circle(im,(x,y),R_+2,(20,14,26),-1);cv2.circle(im,(x,y),R_,(240,232,214),-1);dd=CE['ne'][34][int(t*5)%12];q>.9 and put(im,dd[0],dd[1],x,y,.84)
                for k in range(3):cv2.circle(im,(200-9*k,144+10*k),3 if (int(t*9)-k)%3 else 4,(240,232,214),-1)
                cross(im,t-a-.42,x-22,y-20,44,40)
    else:
        q=t-o;T=(.30,.58,.86);n=sum(q>x for x in T);s0=(86,44,44,27)[n];G=[[(0,0)],[(-46,0),(46,0)],[(-46,-46),(46,-46),(-46,46),(46,46)],[(-78,-60),(-26,-64),(28,-58),(80,-62),(-80,4),(-26,2),(27,4),(80,2)]][n];k=q-(0,)[0] if n==0 else q-T[n-1];e=ss(k,0,.16)
        if n==0:
            z=ss(q,.05,.30);b=CE['bl'][86][int(t*7)%12];shad(im,162,322,78+14*z,24);put(im,b[0],b[1],150-20*z,236,1-.10*z);put(im,b[0],b[1],150+20*z,236,1-.10*z)
        else:
            for x,y in G:
                if n==3:y+=20
                b=CE['bl'][s0][int(t*7+x)%12];X,Y=150+x*lp(.5,1,e),236+y*lp(.5,1,e);shad(im,X+5,Y+s0*.9,s0*.9,s0*.3)
            for x,y in G:
                if n==3:y+=20
                b=CE['bl'][s0][int(t*7+x)%12];X,Y=150+x*lp(.5,1,e),236+y*lp(.5,1,e);put(im,b[0],b[1],X,Y,1.05 if n<3 else 1.12);
        if n and k<.12:cv2.circle(im,(150,236),int(60+500*k),(236,216,255),2)
    return np.ascontiguousarray(im)
# ------------------------------------------------------------------ lab
LBG=bgd('0a2430 123a48 1c5662 307c84',12,(150,210,130))
def tube(t):
    a=c['count'];im=LBG.copy();im[372:]=ramp(np.clip(.55+.05*noise(H,W,4,3)-.0016*(Y_-372),0,.99),hx('2a1410 5a3222 8c5638 bc8256 e0ae7c f6d6a8'),.8)[372:];im[370:373]=(16,14,24);q=t-a;d=PR['tube'];h,w=d['m'].shape;f=ss(q,.10,.75);y=int(lp(-200,210,ss(q,-.05,.12)));e=d['im'].copy();bl=d['pid']==d['names'].index('blood');lb=d['pid']==d['names'].index('lab');Yy=np.arange(h)[:,None]*np.ones((1,w));emp=bl&(Yy<lp(h,0,f));g=hx('1a4a5c 327c84 62aeaa aed8d0 e4f4ec');e[emp]=g[np.clip((e[emp].mean(-1)/255*5+.5).astype(int),0,4)];x0=150-w//2;s=((X_-178)/62)**2+((Y_-372)/12)**2<1;im[s]=(im[s]*.55).astype(np.uint8);put(im,e,d['m'],150,y,1.,2.5*math.sin(t*4)*math.exp(-q*2))
    if q<.8:
        for j in range(4):
            u=(t*3+j/4)%1;yy=int(lp(y-h//2+60,y+h//2-10,u))
            if yy<y+h/2-h*f:cv2.ellipse(im,(150,yy),(3,5),0,0,360,(214,44,54),-1)
    if q>.25:
        im=np.ascontiguousarray(im)
        for j in range(3):x,yy=(64,234,236)[j],(130,110,300)[j];k=ss(q,.25+.1*j,.4+.1*j);b=(CE['rb'][17],CE['pl'][11],CE['ne'][34])[j][int(t*5)%12];cv2.circle(im,(x,yy),int(27*k)+2,(12,24,34),-1);cv2.circle(im,(x,yy),int(27*k),(236,240,226),-1);k>.9 and put(im,b[0],b[1],x,yy,(1.15,1.4,.62)[j])
    return np.ascontiguousarray(im)
def _field():
    n=noise(H,W,3,2);n2=noise(H,W,30,4);im=ramp(np.clip(.62+.10*n2+.03*n,0,.99),hx('d8b8c4 e6cccc f0dcd4 f8eae0 fdf4ea'),.9).astype(np.uint8);r=np.random.default_rng(6);P=[]
    for i in range(1500):
        x,y=r.uniform(0,W),r.uniform(0,H);k=len(P)<17;R=25 if k else 14
        if any(math.hypot(x-a,y-b)<R+q+(0 if k else -1) for a,b,q,_ in P):continue
        P.append((x,y,R if k else 13,k))
    for x,y,R,k in P:
        s=CE['bl'][27][int(r.integers(0,12))] if k else CE['rb'][15][0];a=s[0].astype(float);a=a*.80+np.array([250,226,226])*.20 if not k else a;spr(im,(a.astype(np.uint8),s[1]),x+0,y)
    for x,y in((70,120),(214,398)):spr(im,CE['pl'][5][2],x,y)
    return im
FLD=_field()
def field(t,zoomin=1.,rad=150):
    sx,sy=6*math.sin(t*.9),5*math.sin(t*1.2);A=np.float32([[1,0,sx],[0,1,sy]]);im=cv2.warpAffine(FLD,A,(W,H),flags=0,borderMode=cv2.BORDER_REFLECT);d=np.hypot(X_-150,Y_-240);k=d>rad;im[k]=(8,6,12);e=(d>rad-10)&~k;im[e]=(im[e]*.6).astype(np.uint8);im[np.abs(d-rad)<2]=(60,56,80);return np.ascontiguousarray(im)
def scope(t):
    im=LBG.copy();im[402:]=ramp(np.clip(.55+.05*noise(H,W,4,3)-.0016*(Y_-402),0,.99),hx('2a1410 5a3222 8c5638 bc8256 e0ae7c f6d6a8'),.8)[402:];im[400:403]=(16,14,24);d=PR['scope'];put(im,d['im'],d['m'],150,232);b=d['pid']==d['names'].index('bulb');im=glow(im,155,330,70,(255,240,190),.7+.2*math.sin(t*9));return np.ascontiguousarray(im)
RPB=ramp(np.clip(.80+.03*noise(H,W,2,3)+.05*noise(H,W,30,4),0,.99),hx('b0a890 d2c8b0 e8e0ca f6f0de fffcf0'),.8).astype(np.uint8)
def report(v,t,y0,rows,h=None,hd='BLOOD COUNT'):
    """paper slip drawn in screen space"""
    w=236;x0=17;h=h or 30+34*len(rows);v[y0+4:y0+h+4,x0+4:x0+w+4]=(6,6,12);v[y0-2:y0+h+2,x0-2:x0+w+2]=(16,14,22);v[y0:y0+h,x0:x0+w]=RPB[:h,:w];v[y0:y0+18,x0:x0+w]=(28,96,110);txt(v,(x0+8,y0+5),hd,SK,(240,250,240))
    for i,(a,b,col,hot) in enumerate(rows):
        y=y0+24+i*34
        if hot:v[y-1:y+29,x0+4:x0+w-4]=(255,226,150) if int(t*6)%2 else (250,206,120)
        txt(v,(x0+10,y+14),a,VT(32),(40,30,44),'lm');txt(v,(x0+w-10,y+14),b,VT(32),col,'rm')
def arrow(v,x,y,up,col):
    s=-1 if up else 1;cv2.fillPoly(v,[np.array([(x,y+s*11),(x-9,y),(x-4,y),(x-4,y-s*10),(x+4,y-s*10),(x+4,y),(x+9,y)],np.int32)],col);cv2.polylines(v,[np.array([(x,y+s*11),(x-9,y),(x-4,y),(x-4,y-s*10),(x+4,y-s*10),(x+4,y),(x+9,y)],np.int32)],True,(24,12,20),1)
# ------------------------------------------------------------------ toys
TBG=bgd('10182e 1a2a48 284268 3c6090',31,(150,200,140))
def soldiers(t):
    a=c['sold'];im=TBG.copy();q=t-a
    for r,(y,n,s,sc) in enumerate(((186,5,0,.86),(286,4,1,1.05),(410,3,0,1.36))):
        im[y+int(56*sc):y+int(56*sc)+9]=ramp(np.clip(.6+.05*noise(H,W,3,3),0,.99),hx('341610 66301e 9e5834 ce8c60 f0c8a4'),.8)[y:y+9];im[y+int(56*sc)+9:y+int(56*sc)+11]=(14,8,18)
        for i in range(n):
            d=PR['sol'][i%2];b=(int(t*5)+i+r)%2;x=150+(i-(n-1)/2)*(62,72,92)[r];k=ss(q,i*.04+r*.05-.1,i*.04+r*.05+.08);put(im,d['im'],d['m'],x,y-(4 if b else 0)-60*(1-k),sc*max(.2,k),3 if b else -3)
    return np.ascontiguousarray(im)
def wearth(v,t):return v
def panels(t):
    a=[c['p1'],c['p2'],c['p3']];v=np.zeros((VH,VW,3),np.uint8);v[:]=np.clip(LBG[20:20+VH,15:15+VW]*.6,0,255);D=[lambda:view(face(t,'a','pale',lamp=False),150,270,1.12)[0][166:272],lambda:view(legs(t,1.),158,230,1.13)[0][180:286],lambda:view(face(t,'fe','hot',lamp=False),150,270,1.12)[0][172:278]]
    for i in range(3):
        if t<a[i]:continue
        q=ss(t,a[i],a[i]+.14);y=30+i*112;p=D[i]()[:106];dx=int((1-q)*VW*(1 if i%2 else -1))
        p=np.roll(p,dx,1);k=np.ones((106,VW),bool)
        if dx>0:k[:,:dx]=False
        elif dx<0:k[:,dx:]=False
        v[y:y+106][k]=p[k];v[y+105:y+107]=v[y-2:y]=(16,10,20)
    return v
MTH=(163,321)
def thermo(v,t,t0,tip=MTH,sc=.43,rot=166):
    q=ss(t,t0,t0+.25);d=PR['therm'];w=d['m'].shape[1];a=math.radians(rot);L=(w/2-3)*sc;dx,dy=L*math.cos(a),-L*math.sin(a);u=1-q;dyb=1.5*math.sin(t*2.7);put(v,d['im'],d['m'],tip[0]-dx-dx*1.3*u,tip[1]+dyb-dy-dy*1.3*u,sc,rot)
def heat(v,t):
    r=np.random.default_rng(3)
    for i in range(12):
        u=(t*.6+r.uniform())%1;x=r.uniform(20,250);y=330-u*260
        for j in range(12):yy=int(y+j*2);xx=int(x+4*math.sin(j*.7+t*6+i))
        for j in range(12):
            yy=int(y+j*2);xx=int(x+4*math.sin(j*.7+t*6+i))
            if 0<=yy<VH-2 and 1<xx<VW-2 and BY8[yy,xx]<.8*math.sin(math.pi*u):v[yy:yy+2,xx:xx+2]=(255,170,90)
def cal(v,t,t0,x=182,y=34):
    """a month of days"""
    w,h=74,72;v[y+4:y+h+4,x+4:x+w+4]=(8,8,18);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=(246,238,218);v[y:y+14,x:x+w]=(206,56,58)
    for a in(16,56):v[y-6:y+5,x+a-2:x+a+2]=(196,204,214)
    n=int(30*ss(t,t0,t0+.95))
    for i in range(30):
        a,b=x+6+(i%6)*11,y+20+(i//6)*10;v[b:b+7,a:a+8]=(206,56,58) if i<n else (206,196,176)
CUT=('why','five','pale','bru','fev','go','bones','fac','red','plat','white','then','grow','copies','few','sop','fewp','bleeds','all','that','called','easy','bruq','p1','count','look','under','sold','had')
def frame(t):
    t=float(t);sh=lambda K,*s:[a+b for a,b in zip(K,(s[0],s[1],0))]
    if t<c['why']:
        im=basin(t,t,blood=ss(t,.25,1.1));v,p=view(im,*sh(keys(t,[(0,(150,262,1.16)),(.23,(150,270,1.34)),(c['why'],(150,280,1.62))]),*shake(t-.20,7)));LB(v,t,.05,c['why']-.04,'HER BLOOD IS FULL','OF WHITE CELLS',None,PUR)
    elif t<c['five']:
        a=c['why']
        if t<c['teeth']-.55:im=face(t,'up');v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['teeth'],(150,272,1.30))]))
        else:im=basin(t,9.,1.);v,p=view(im,*keys(t,[(c['teeth']-.6,(150,300,1.95)),(c['five'],(156,298,1.55))]))
        LB(v,t,a+.03,c['five']-.04,'SO WHY DO HER','GUMS BLEED?',None,RED);v=cuts(v,t,C,[c['teeth']-.55])
    elif t<c['pale']:im=stand(t);v,p=view(im,*keys(t,[(c['five'],(150,240,1.12)),(c['pale'],(150,225,1.30))]));LB(v,t,c['five']+.03,c['pale']-.04,"SHE'S FIVE",'',None,TEAL)
    elif t<c['bru']:a=c['pale'];im=face(t,'a',wipe=ss(t,a+.15,a+1.25));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['bru'],(150,272,1.27))]));cal(v,t,a+.15);LB(v,t,a+.03,c['bru']-.04,'PALE','FOR A MONTH',None,TEAL)
    elif t<c['fev']:a=c['bru'];im=legs(t,ss(t,a+.08,a+1.1));v,p=view(im,*keys(t,[(a,(150,276,1.13)),(a+.7,(136,262,1.36)),(c['fev'],(172,262,1.50))]));LB(v,t,a+.03,c['fev']-.04,'BRUISES NOBODY','CAN EXPLAIN',None,PUR)
    elif t<c['go']:
        a=c['fev'];im=face(t,'fe','hot');thermo(im,t,a+.15);v,p=view(im,*keys(t,[(a,(150,264,1.12)),(c['go'],(150,274,1.27))]));edge(v,(255,120,84)) if math.sin(t*7)>.1 else 0;LB(v,t,a+.03,c['go']-.04,'AND NOW','A FEVER',None,RED)
    elif t<c['bones']+.02:
        a=c['go'];im=ghost(t,ss(t,a+.02,a+.28));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(a+.28,(160,280,1.3)),(c['bones']+.02,(188,352,4.6))]));LB(v,t,a+.03,c['fac']-.04,'GO INSIDE','HER BONES',None,AMB)
    elif t<c['fac']:im=bone(t);v,p=view(im,*keys(t,[(c['bones'],(150,250,1.12)),(c['fac'],(146,262,3.4))]));LB(v,t,c['go']+.03,c['fac']-.04,'GO INSIDE','HER BONES',None,AMB)
    elif t<c['red']:
        a=c['fac'];im=fac(t);v,p=view(im,*keys(t,[(a,(150,150,1.9)),(a+.7,(150,240,1.12)),(c['red'],(150,262,1.18))]));gauges(v,t,c['three']);LB(v,t,a+.05,c['three']-.04,"THAT'S THE",'BLOOD FACTORY',None,AMB);LB(v,t,c['three'],c['red']-.04,'THREE LINES','DAY AND NIGHT',None,AMB)
    elif t<c['plat']:a=c['red'];im=fac(t,o2=True);v,p=view(im,*keys(t,[(a,(76,230,1.9)),(c['plat'],(84,300,2.3))]));gauges(v,t,-1);LB(v,t,a+.03,c['plat']-.04,'RED CELLS','CARRY OXYGEN',None,RED)
    elif t<c['white']:
        a=c['plat'];im=leak(t,a,True);v,p=view(im,*keys(t,[(a,(150,235,1.15)),(c['white'],(150,254,1.75))]));LB(v,t,a+.03,c['white']-.04,'PLATELETS','PLUG LEAKS',None,AMB)
    elif t<c['then']:a=c['white'];im=fight(t,a);v,p=view(im,*sh(keys(t,[(a,(150,240,1.14)),(c['then'],(150,232,1.5))]),*shake(t-a-.78,4)));LB(v,t,a+.03,c['then']-.04,'WHITE CELLS','FIGHT',None,BLU)
    elif t<c['grow']:
        a=c['then'];im=fac(t,rogue=min(-1.7+.62*(t-a),-.95));w=c['wrong']
        if t>w:p0=proj((.98,.26,-.95));im=glow(im,p0[0],p0[1],70,(255,60,70),.5+.35*math.sin((t-w)*22))
        v,p=view(im,*sh(keys(t,[(a,(196,150,1.5)),(w,(214,190,2.0)),(c['grow'],(222,196,2.5))]),*shake(t-w,5)));gauges(v,t,-1);LB(v,t,a+.03,w-.03,'ONE YOUNG','WHITE CELL',None,PUR);LB(v,t,w,c['grow']-.03,'GOES WRONG','',None,RED)
    elif t<c['copies']:
        a=c['grow'];d=c['die'];o=c['only'];im=rogue_(t);v,p=view(im,*sh(keys(t,[(a,(150,240,1.12)),(d,(150,240,1.20)),(o,(150,240,1.12)),(o+.9,(150,250,1.14)),(c['copies'],(150,250,1.18))]),*(shake(t-o-.86,4) if t>o+.86 else shake(t-o-.30,4))));LB(v,t,a+.03,d-.03,"IT WON'T GROW UP",'',None,PUR);LB(v,t,d,o-.03,"IT WON'T DIE",'',None,PUR);LB(v,t,o,c['copies']-.03,'IT ONLY','COPIES ITSELF',None,RED)
    elif t<c['few']:
        a=c['copies'];b=c['one'];q=c['quiet'];im=fac(t,flood=ss(t,a-.15,b+1.5)*.98,night=.35*ss(t,b,q+.3));v,p=view(im,*keys(t,[(a,(196,230,1.55)),(b,(150,240,1.12)),(q,(150,246,1.14)),(c['few'],(150,236,1.24))]));gauges(v,t,-1);LB(v,t,a+.05,b-.03,'THE COPIES','FILL THE FLOOR',None,PUR);LB(v,t,b,c['few']-.04,'THE OTHER LINES','GO QUIET',None,RED)
    elif t<c['sop']:a=c['few'];im=fac(t,flood=.45,night=.25);v,p=view(im,*keys(t,[(a,(78,240,1.7)),(c['sop'],(86,290,2.1))]));gauges(v,t,-1);LB(v,t,a+.03,c['fewp']-.04,'FEW RED CELLS',"SO SHE'S PALE",None,RED)
    elif t<c['fewp']:a=c['sop'];im=face(t,'a','pale');v,p=view(im,*keys(t,[(a,(150,266,1.14)),(c['fewp'],(150,272,1.25))]));gauges(v,t,-1);LB(v,t,c['few']+.03,c['fewp']-.04,'FEW RED CELLS',"SO SHE'S PALE",None,RED)
    elif t<c['bleeds']:a=c['fewp'];im=leak(t,a,False);v,p=view(im,*keys(t,[(a,(150,240,1.2)),(c['bleeds'],(150,268,1.62))]));gauges(v,t,-1);LB(v,t,a+.03,c['bleeds']-.04,'FEW PLATELETS','NO PLUG',None,AMB)
    elif t<c['all']:a=c['bleeds'];im=basin(t,9.,1.);v,p=view(im,*keys(t,[(a,(150,290,1.4)),(c['all'],(152,296,1.8))]));gauges(v,t,-1);LB(v,t,a+.03,c['all']-.04,'SO SHE BLEEDS','',None,RED)
    elif t<c['that']:
        a=c['all'];n=c['never'];im=idle(t,a);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(n,(150,226,1.24)),(c['that'],(150,232,1.42))]));LB(v,t,a+.03,n-.03,'ALL THOSE','WHITE CELLS?',None,PUR);LB(v,t,n,c['that']-.04,'THEY NEVER','LEARNED TO FIGHT',None,GRN)
    elif t<c['called']:a=c['that'];im=face(t,'fe','hot');thermo(im,t,a-.4);v,p=view(im,*keys(t,[(a,(150,268,1.18)),(c['called'],(150,276,1.30))]));edge(v,(255,120,84)) if math.sin(t*7)>.1 else 0;LB(v,t,a+.03,c['called']-.04,"THAT'S WHY",'SHE HAS A FEVER',None,RED)
    elif t<c['easy']:
        a=c['called'];im=fac(t,flood=1.,night=.30);v,p=view(im,*sh(keys(t,[(a,(150,250,1.5)),(a+.4,(150,240,1.14)),(c['easy'],(150,240,1.2))]),*shake(t-c['leuk'],5)));gauges(v,t,-1);LB(v,t,a+.03,c['easy']-.04,"IT'S CALLED",'LEUKAEMIA',None,PUR)
    elif t<c['bruq']:
        a=c['easy'];im=np.clip(LBG*.9,0,255).astype(np.uint8);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['bruq'],(150,240,1.3))]))
        for j in range(12):spr(v,CE['bl'][44 if j%2 else 27][(int(t*4)+j)%12],(j*59+t*16)%350-40,(j*83)%340+60+4*math.sin(t*2+j),dark=.25)
        y=int(lp(-150,44,ss(t,a,a+.16)));u=t>c['up'];y>0 and report(v,t,y,[('WHITE CELLS','HIGH',(200,30,44),u)],66);
        if t<c['up']:LB(v,t,a+.05,c['up']-.04,"IT'S EASY TO SAY",'',None,AMB)
        else:card(v,t-c['up'],'WHITE CELLS UP,','JUST AN INFECTION',190)
    elif t<c['p1']:a=c['bruq'];im=legs(t,1.);v,p=view(im,*keys(t,[(a,(140,236,1.25)),(c['p1'],(168,240,1.55))]));B=card(v,9,'WHITE CELLS UP,','JUST AN INFECTION',34);cross(v,t-a-.06,*B);LB(v,t,a+.05,c['p1']-.04,'THEN WHY','THE BRUISES?',None,PUR)
    elif t<c['count']:
        v=panels(t);LB(v,t,c['p1'],c['p2']-.03,'PALE?','',None,TEAL,380);LB(v,t,c['p2'],c['p3']-.03,'BRUISED?','',None,PUR,380);LB(v,t,c['p3'],c['count']-.03,'FEVERISH?','',None,RED,380)
    elif t<c['look']:a=c['count'];im=tube(t);v,p=view(im,*keys(t,[(a,(150,236,1.13)),(c['look'],(150,232,1.26))]));LB(v,t,a+.03,c['look']-.04,'BLOOD COUNT','TODAY',None,RED)
    elif t<c['sold']:
        a=c['look'];u=c['under'];e=c['even']
        if t<u:im=scope(t);v,p=view(im,*keys(t,[(a,(150,240,1.13)),(u,(152,190,2.4))]))
        else:im=field(t,rad=lp(40,190,ss(t,u,u+.45)));v,p=view(im,*keys(t,[(u,(150,240,1.13)),(e,(150,240,1.35)),(c['sold'],(150,232,1.5))]))
        LB(v,t,a+.03,e-.04,'LOOK AT THE CELLS','ON A BLOOD FILM',None,PUR)
        if t>e:y=int(lp(-80,34,ss(t,e,e+.14)));y>2 and report(v,t,y,[('RESULT','NORMAL' if t>e+.45 else '...',(20,120,90),t>c['norm'])],66,'WHITE CELL COUNT');LB(v,t,e+.03,c['sold']-.04,'EVEN IF THE WHITE','COUNT IS NORMAL',None,TEAL)
    elif t<c['had']:a=c['sold'];im=soldiers(t);v,p=view(im,*keys(t,[(a,(150,250,1.13)),(c['had'],(150,262,1.26))]));LB(v,t,a+.03,c['had']-.04,'NOT TOO MANY','SOLDIERS',None,TEAL,40)
    else:
        a=c['had'];f=c['full'];y=c['toys']+.50;e=DUR
        if t<y+.18:
            k=ss(t,y-.35,y+.1);im=fac(t,flood=1.,toys=ss(t,a+.35,f+.25)*1.05,night=.18+.55*k);lampd(im,t,'f',y=lp(-150,6,ss(t,c['toys']-.2,y)),sc=.62,lit=.9*ss(t,c['toys']-.2,y));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(f,(150,262,1.34)),(c['toys'],(150,262,1.42)),(y,(150,220,1.12))]))
        else:
            q=ss(t,y+.18,y+.30);im=face(t,'sm')
            z=ss(t,y+.28,e-.02);b=basin(t-e,-1 if t<e-.02 else 0,0.,1.);s=int(H*z);
            if s>0:o=np.empty_like(im);o[:H-s]=im[s:];o[H-s:]=b[:s];im=o
            v,p=view(im,*keys(t,[(y,(150,220,1.12)),(e,(150,262,1.16))]))
        LB(v,t,a+.03,f-.03,'SHE HAD A FACTORY','',None,AMB);LB(v,t,f,y+.1,'FULL OF','BROKEN TOYS',None,PUR)
        v=cuts(v,t,C,[y+.18])
    return cuts(v,t,C,CUT)
if __name__=='__main__':main('brokentoys',frame,DUR,sys.argv)
