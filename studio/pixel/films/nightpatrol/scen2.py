"""the hair carpet, the air sacs and their guard, the chest"""
from scen import *
# ================================================== the hair carpet. lining runs along x, air on top. +x = towards the throat
CELL=hx('2c1446 4a2266 6e3a84 9656a0 bc7cb8 dca6cc f4d4e2');SCEL=hx('241a26 3c2c38 5a4650 7a646a 9a8486 b8a6a2 d4c6be')
NUCP=hx('140a3a 281a62 42308e 6250b4 8e80d2 bcb4ec');MIT=hx('5a200c 96421a cc7430 f0ac5c ffe2ac')
CIW={}
def wallbg(L,D,ys,cw,h,sick,seed=3):
    """static strip D high, L long. ys = top of the cells, cw = cell width, h = cell height"""
    key=(L,D,ys,cw,h,sick)
    if key in CIW:return CIW[key]
    y,x=np.mgrid[0:D,0:L].astype(float);r=np.random.default_rng(seed);im=np.zeros((D,L,3),np.uint8);n1=noise(D,L,1.2,seed);n2=noise(D,L,5,seed+1)
    # air side: the far wall, dark
    im[:]=rp(np.clip(.30+.07*noise(D,L,18,seed+2)+.16*(1-y/ys)*0+.05*np.sin(x/23+2*n2*.2),0,.99),'060a1c 0a1230 122048 1c3264 2c4a82' if not sick else '0a0a10 14131c 221e28 322c36 463e46')
    e=np.cumsum(cw*r.uniform(.84,1.16,int(L/cw)+4))-cw;bt_=ys+h+3*np.sin(x/19)
    j=np.searchsorted(e,x[0])-1;j=np.clip(j,0,len(e)-2);a=e[j][None]+1.3*np.sin(y/9);b=e[j+1][None]+1.3*np.sin(y/9);d=np.minimum(np.minimum(x-a,b-x),np.minimum(y-ys,bt_-y));u=(x-a)/(b-a);k=(y>=ys)&(y<bt_);ton=r.uniform(-.06,.06,len(e))[j][None]
    v=.42+.24*np.clip(d/(cw*.24),0,1)-.0010*(y-ys)*80/h-.13*(u-.4)+.05*n2+.03*n1+ton;c=rp(v,CELL if not sick else SCEL);lw=max(1.,cw/34);c[d<lw]=(34,10,44) if not sick else (22,16,22);q=(d>=lw)&(d<2*lw);c[q]=(255,214,236) if not sick else (206,190,178);im[k]=c[k]
    gob=[];bald=set()
    for i in range(len(e)-1):
        cx=(e[i]+e[i+1])/2
        if cx<-cw or cx>L+cw:continue
        s=cw/44.
        if i%5==3:
            gob.append(i)
            for q_ in range(26):gx,gy=r.uniform(-.34,.34)*cw,r.uniform(.05,.62)*h;M.blob(im,cx+gx*(1-gy/h*.6),ys+gy,4.8*s,4.8*s,hx('1c4a5c 34828a 62b8ac a4e0c8 e8fff0') if not sick else hx('4a4014 7a6a20 a89838 d2c468 f4ecb0'),(12,40,52) if not sick else (44,36,10))
            M.blob(im,cx,ys+.80*h,9*s,9*s,NUCP,(14,6,34))
        else:
            M.blob(im,cx,ys+(.55+.07*(i%3))*h,11*s,.16*h,NUCP,(14,6,34));M.blob(im,cx-4*s,ys+(.52+.07*(i%3))*h,3*s,3.4*s,NUCP[3:],(98,80,180))
            for z,(ox,oy) in enumerate(((-.22,.18),(.20,.24),(-.24,.86),(.22,.90),(.02,.12))):M.blob(im,cx+ox*cw,ys+oy*h,3.2*s,6.6*s,MIT if not sick else hx('2c1c14 4e3626 74543c 9a7858 c4a688'),(54,14,14) if not sick else (22,14,12),rot=.35*(-1)**z)
            if sick and i%3==1:bald.add(i)
    k=(y>=bt_)&(y<bt_+max(3,h*.05));im[k]=rp(np.clip(.7-.1*(y-bt_)/5+.05*n1,0,.99),'4a3a70 7a68a4 b4a6d2 ece4f8')[k]
    k=y>=bt_+max(3,h*.05);w=np.sin((y+7*np.sin(x/24))/3.4);im[k]=rp(np.clip(.34+.12*w+.07*n2,0,.99),'180c2e 2a1848 44286a 644488 8a6aa8 b496c6' if not sick else '1a1016 2e1e24 48323a 684c52 8c6c6c')[k]
    for m,pal in((.34,'4a0a2a 8c1840 c83a58 f07a80 ffc0b0'),(.74,'101a48 223478 3e5cac 6c90d6 b0ccf4')):
        y0=ys+h+(D-ys-h)*m;P=[(xx,y0+7*math.sin(xx/60+m*9)) for xx in range(-10,L+20,12)];rr=max(3.,(D-ys-h)*.09);d,_=polyd(x,y,P);k=d<rr;im[k]=rp(np.clip(.15+.75*np.sqrt(np.clip(1-(d/rr)**2,0,1)),0,.99),pal)[k];im[(d>=rr)&(d<rr+1.4)]=(20,6,26)
    if sick:
        for i in range(int(L*.22)):  # tar
            xx,yy=r.uniform(0,L),ys+abs(r.normal(0,.35))*h;q=r.uniform(1.,3.4)*cw/44;cv2.circle(im,(int(xx),int(yy)),max(1,int(q)),(14,10,12),-1)
    CIW[key]=(im,e,gob,bald);return CIW[key]
def beat(ph,lp_=0.):
    """one hair: base angle and bend for phase 0..1. fast stiff stroke to +x, slow curled way back"""
    ph=ph%1
    if ph<.34:q=ph/.34;q=q*q*(3-2*q);return lp(-.95,.80,q),.35*math.sin(math.pi*q)*-1
    q=(ph-.34)/.66;q=q*q*(3-2*q);return lp(.80,-.95,q),1.75*math.sin(math.pi*q)
_cr=np.random.default_rng(17);_CJ=_cr.uniform(-1,1,(900,3))
MUN=.46+.11*noise(200,1200,5,41,2.8)+.05*noise(200,1200,2,43);MUN2=.44+.13*noise(200,1200,8,45)+.05*noise(200,1200,2,46)
MUP=hx('123c5c 1e6a88 40a0b0 7cd0ca bcf0e0 f0fffa');MUS=hx('1c1608 3c3010 62501c 8c7630 b49c50 d8c484 f4eabc');FLU=hx('081c4a 103672 1e5aa0 3a86c8')
_sm=np.random.default_rng(23).uniform(0,1,(60,4))
def carpet(L,D,ys,cw,h,t,health=1.,flow=0.,stuck=(),lampless=False,hl=None,mt=None,seed=3,sick=None):
    """health 1 beating .. 0 broken. flow = px the slime has moved. stuck = [(x at flow 0, depth 0..1, r, rot)] germs riding in it. returns (strip, slime top array)"""
    sk=(health<.5) if sick is None else sick;im,e,gob,bald=wallbg(L,D,ys,cw,h,sk,seed);im=im.copy();s=cw/44.;hl=hl or 46*s;mt=mt or 30*s;xs=np.arange(L)
    y0=ys-hl*lp(.62,1.02,health);wob=1.8*s*np.sin(xs/(24*s)-t*7.2)*health+1.6*s*np.sin(xs/(37*s)+2)*(1-health);yb=y0+wob;yt=yb-mt*lp(1.45,1.,health)+(2.2*s*np.sin((xs-flow)/(17*s))+1.4*s*np.sin((xs-flow)/(41*s)))
    z=slice(max(0,int(yt.min())-3),ys+1);yy=np.mgrid[z.start:z.stop,0:L][0].astype(float);p=im[z];b=bt(*yy.shape)
    lq=yy>yb;f=rp(np.clip(.35+.35*(yy-yb)/max(1,ys-y0)+.06*np.sin(xs/9.+t*3),0,.99),FLU if not sk else hx('14140c 242214 38341e 4e482a'),.8,b);p[lq]=f[lq]
    # hairs
    dx=3.6*s;n=int(L/dx)+4;w=2 if s>.7 else 1;Q=[]
    for i in range(n):
        x=(i-1)*dx+_CJ[i%900,0]*.7*s;j=int(np.searchsorted(e,x)-1)
        if j in gob or j<0 or min(x-e[j],e[min(j+1,len(e)-1)]-x)<2.6*s:continue
        dead=health<1 and (_CJ[i%900,1]*.5+.5)>lp(.36,1.,health)or(j in bald and health<.7)
        a,c=beat(t*2.1-x/(58*s));ln=hl*(1+.07*_CJ[i%900,2])
        if health<1:
            a=lp(.95*_CJ[i%900,2]+.10*math.sin(t*2.+i),a,health);c=lp(1.1*_CJ[i%900,0],c,health);ln*=lp(.40+.16*_CJ[i%900,2],1.,health)
        if dead:ln=hl*.10
        N=6;P=[(x,ys)];an=a*.55
        for q in range(N):an+=c/N+a*.45/N;P.append((P[-1][0]+math.sin(an)*ln/N,P[-1][1]-math.cos(an)*ln/N))
        Q.append((np.round(P).astype(np.int32),i,dead))
    for q,i,dead in Q:cv2.polylines(im,[q],False,(30,10,48) if not sk else (22,16,18),w+2)
    for q,i,dead in Q:cv2.polylines(im,[q],False,((226,150,216) if i%2 else (250,198,236)) if not sk else ((150,132,120) if i%2 else (184,164,146)),w)
    if s>.7:
        for q,i,dead in Q:
            if not dead:im[max(0,min(D-1,q[-1][1])),max(0,min(L-1,q[-1][0]))]=(255,244,255)
    # slime
    m=(yy<=yb)&(yy>yt);u=np.clip((yy-yt)/np.maximum(yb-yt,1),0,1);o=int(round(flow/s))%1200;ti=(np.clip((yy-ys)/s+120,0,199)).astype(int);xi=((xs/s).astype(int)-o)%1200;tx=(MUN if not sk else MUN2)[ti,xi[None]];v=tx+.20*(1-u)-.13*(u>.82);a=rp(np.clip(v,0,.99),MUP if not sk else MUS,.8,b);k=m&((b>.22) if not sk else (b>.03));p[k]=a[k]
    p[m&(yy-yt<1.8*max(1,s))]=(240,255,252) if not sk else (250,240,196);p[np.abs(yy-yt+.7)<.8]=(10,30,56) if not sk else (26,20,8);p[m&(yb-yy<1.3)]=(18,72,100) if not sk else (44,34,12)
    for i in range(int(L/(26*s))):   # bubbles / dust in the slime give the speed away
        a_,b_,c_,d_=_sm[i%60];x=(a_*L*1.0+i*26*s+flow)%(L+20)-10;xi=int(cl(x,0,L-1));yq=lp(yt[xi],yb[xi],.25+.5*b_);cv2.circle(im,(int(x),int(yq)),max(1,int((1.5+2*c_)*s)),((210,250,244) if d_>.4 else (40,90,110)) if not sk else ((24,18,12) if d_>.3 else (220,204,140)),1 if d_>.4 else -1)
    for x,dp,r,ro in stuck:
        x=x+flow;xi=int(cl(x,0,L-1))
        if -20<x<L+20:germ(im,x,lp(yt[xi],yb[xi],dp),r,ro+.12*math.sin(t*3+x*.1))
    return im,yt
def corridor(t,health=1.,flow=0.,stuckL=(),stuckR=(),squeeze=0.,light=1.,deep=0.):
    """the windpipe cut lengthwise: both walls, slime climbing. up = throat"""
    im=rp(np.clip(.22+.34*light*np.clip(1-(Y+40)/420,0,1)+.05*_NB+.06*np.exp(-((X-150)/60)**2),0,.99),'04081a 081230 10204c 1e386e 345a96 5c8ac0 9cc4e4' if health>=.5 else '08080c 121016 1e1a22 302a32 463e46 645a5e').astype(np.uint8)
    for i in range(9):     # far wall: hoops
        y0=(i*62+deep)%558-20;k=np.abs(Y-y0-16*np.cos((X-150)/62.))<14;im[k]=np.minimum(255,im[k].astype(int)+[14,16,24]).astype(np.uint8);k=np.abs(Y-y0-14-16*np.cos((X-150)/62.))<1.2;im[k]=(im[k]*.5).astype(np.uint8)
    D=112;w=int(D+squeeze);kw=dict(ys=52,cw=25,h=38,health=health,flow=flow)
    for sd,st in((0,stuckL),(1,stuckR)):
        a,yt=carpet(H,D,t=t+.37*sd,stuck=st,seed=3+4*sd,**kw);k=np.mgrid[0:D,0:H][0]>=yt[None]-1.5;a=np.rot90(a);k=np.rot90(k)      # air at the left
        if sd==0:a,k=a[:,::-1],k[:,::-1];x0=-6+int(squeeze);s=slice(max(0,x0),x0+D);im[:,s][k[:,max(0,-x0):]]=a[:,max(0,-x0):][k[:,max(0,-x0):]];
        else:x0=W-D+6-int(squeeze);n=min(D,W-x0);im[:,x0:x0+n][k[:,:n]]=a[:,:n][k[:,:n]]
        if squeeze>0:im[:,:int(squeeze)]=(24,12,40);im[:,W-int(squeeze):]=(24,12,40)
    return im
_NB=noise(H,W,26,9)
# ================================================== the air sacs
SACS=[(150,246,106),(-12,104,86),(312,104,86),(-22,374,86),(322,374,86),(150,462,90),(150,20,66)]
def _sac():
    F=np.full((H,W),1e9);J=np.zeros((H,W),int);n=noise(H,W,14,3)
    for i,(x,y,r) in enumerate(SACS):
        d=np.hypot(X-x,(Y-y))-r+2.2*n
        if i==6:d=np.minimum(d,np.maximum(np.abs(X-150)-30,np.maximum(Y-160,30-Y)))     # the way in
        k=d<F;F[k]=d[k];J[k]=i
    return F,J
SF,SJ=_sac()
def _sacbg(day):
    im=np.zeros((H,W,3),np.uint8);n2=noise(H,W,5,31);n1=noise(H,W,1.2,32)
    q=cells(H,W,24,19,hx('180a2c 2c1446 482260 6a3a80 9460a2 c094c4') if not day else hx('4a1c34 7a3448 a8545e cc7c78 e8a898 fcd4bc'),(12,4,24) if not day else (52,14,30),seed=9,nuc=(6,4.6,((20,10,54),(74,56,150),(140,124,214)),.7))[0];im[:]=q
    ins=SF<0;depth=np.clip(-SF/90,0,1)
    v=.18+.50*depth+.05*n2+.05*noise(H,W,20,33)-.10*(Y/H);air=rp(np.clip(v,0,.99),'060c2a 0a1642 12265e 1c3a7e 2e5aa0 4c82c0' if not day else '8a4a3c c07848 e8a85c fcd07c ffeaa8 fff8dc',.9);im[ins]=air[ins]
    # wall: thin flat cells, a capillary behind them
    w=(SF>=0)&(SF<4.5);im[w]=rp(np.clip(.74-.07*SF+.06*n1,0,.99),'3a1848 6e3672 a8609c d898c0 fcdcea' if not day else '7a3040 b85a5c e08c80 f8c0a8 fff0dc')[w];im[(SF>=-1.2)&(SF<0)]=(255,226,244) if not day else (255,252,236);im[(SF>=4.5)&(SF<6)]=(14,6,30) if not day else (70,22,34)
    c=(SF>=6)&(SF<17);im[c]=rp(np.clip(.35+.35*np.sqrt(np.clip(1-((SF-11.5)/5.5)**2,0,1))+.04*n2,0,.99),'2a0620 4e0e30 7c1c42 a83454 d0586c')[c];im[(SF>=17)&(SF<18.4)]=(14,6,30) if not day else (70,22,34)
    return im
SACN,SACD=_sacbg(0),_sacbg(1)
for _b0 in(SACN,SACD):          # rounder cells that sit in the wall and a few flat nuclei
    for i,(cx,cy,r,a) in enumerate([(150,246,106,.55),(150,246,106,2.7),(-12,104,86,.45),(312,104,86,2.7),(-22,374,86,-.4),(322,374,86,3.5)]):
        x,y=cx+(r-3)*math.cos(a),cy+(r-3)*math.sin(a);M.blob(_b0,x,y,12,9,hx('3a1848 6e3672 a8609c d898c0 fcdcea') if _b0 is SACN else hx('7a3040 b85a5c e08c80 f8c0a8 fff0dc'),(18,8,34),rot=a+1.57);M.blob(_b0,x,y,5,4,NUCP,(14,6,34),rot=a+1.57)
SRC=[cv2.resize(q,(15,15),interpolation=0) for q in S.BK['rb']] if 0 else None
def _caps():
    o=[]
    for (cx,cy,r) in SACS[:6]:
        for a in np.arange(0,2*math.pi,.17):o.append((cx,cy,r+11.5,a))
    return o
_CAP=_caps()
RBP=hx('4a0812 86141e c02c2c ea5e4c ffa48a')
def _rbc(rot):
    a=np.zeros((13,13,3),np.uint8);a[:]=(1,2,3);M.blob(a,6,6,4.6,3.2,RBP,(36,4,12),rot=rot);M.blob(a,6,6,1.8,1.1,RBP[:3],(150,30,34),rot=rot);k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
RBS=[_rbc(q*math.pi/8) for q in range(8)]
def sacbase(t,day=0.,fill=0.,sweep=None):
    """day 0..1 morning light walks in from the top right"""
    if day<=0:im=SACN.copy()
    elif day>=1:im=SACD.copy()
    else:im=SACN.copy();k=((X*-.35+Y)/520+.12*(BT-.5)+.2)<day*1.45;im[k]=SACD[k]
    for cx,cy,r,a in _CAP:
        a2=a+t*.22;x,y=cx+r*math.cos(a2),cy+r*math.sin(a2)
        if 3<x<W-3 and 3<y<H-3 and 7<SF[int(y),int(x)]<16.5:M.spr(im,RBS[int(round((a2+math.pi/2)/(math.pi/8)))%8],x,y)
    return im
PUSP=hx('3a2c0c 6a5418 9a7e2c c4a84a e4d07c faf0bc');_PN=.46+.10*noise(H,W,9,71)+.05*noise(H,W,2,72)
def pus(im,t,k):
    """yellow fluid climbs in every sac"""
    lv=np.zeros((H,W))
    for i,(x,y,r) in enumerate(SACS):lv[SJ==i]=(y+r)-k*2.15*r*(1-.05*(i%3))
    s=2.6*np.sin(X/13+t*2.4)+1.6*np.sin(X/6-t*3.1);m=(SF<-1.2)&(Y>lv+s);v=_PN+.16*np.clip(1-(Y-lv)/40,0,1);a=rp(np.clip(v,0,.99),PUSP,.8);q=m&(BT>.16);im[q]=a[q];e=m&(Y-lv-s<2.2);im[e]=(255,250,206);return m
NEP=hx('2c3c6a 5068a0 8098ca b4c8ea e2f0ff ffffff')
def _neu(r):
    n=int(r*2.6)|1;c=n//2;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,c,c,r,r*.96,NEP,(20,22,54))
    for x,y in((-.40,-.18),(-.02,.34),(.42,-.06)):M.blob(a,c+x*r,c+y*r,r*.36,r*.32,hx('301058 542488 7e48b8 b084e0'),(24,8,50))
    cv2.line(a,(int(c-.2*r),int(c+.05*r)),(int(c+.2*r),int(c+.12*r)),(84,36,136),2);k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
NEU=[_neu(r) for r in(9.5,11.5,13.5)]
MAP=hx('10323e 1e5a66 3c8a8c 6cbcae a8e4cc e0fce8 ffffff');MAD=hx('1c2430 343f4e 545f6e 76828e 9ca8b0 c4ccd0 e8ecec')
def macro(im,x,y,R,t,tgt=None,bite=0.,wallang=math.pi/2,ate=(),pal=None,walk=1.,arm=None):
    """the patrol cell. tgt angle of the germ, bite 0..1 arms close; wallang = where its feet are; arm = angle that holds the lamp"""
    n=int(R*2.75);x0,x1,y0,y1=max(0,int(x-n)),min(W,int(x+n)),max(0,int(y-n)),min(H,int(y+n))
    if x1<=x0 or y1<=y0:return
    dx,dy=X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y;th=np.arctan2(dy,dx);r=np.hypot(dx,dy)
    dif=lambda a,b:np.abs((a-b+math.pi)%(2*math.pi)-math.pi);g=lambda a,w:np.exp(-(dif(th,a)/w)**2)
    out=1+.05*np.sin(3*th+t*2.3)+.045*np.sin(5*th-t*1.7)+.03*np.sin(9*th+t*3)
    st=t*4.6*walk
    for i,o in enumerate((-.75,-.25,.25,.75)):out=out+(.30+.14*math.sin(st+i*1.9))*g(wallang+o+.10*math.sin(st+i*1.9+1),.15)
    if arm is not None:out=out+.52*g(arm,.15)
    if tgt is not None and bite>0:
        o=lp(.80,.42,ss(bite,.4,.9));out=out+(.70*ss(bite,0,.45))*(g(tgt-o,.24)+g(tgt+o,.24))-.18*ss(bite,0,.4)*(1-ss(bite,.7,1))*g(tgt,.24)
    d=r/(R*out);sf=SF[y0:y1,x0:x1]<.8;k=(d<1)&sf;U,V=dx/(R*out),dy/(R*out);nz=np.sqrt(np.clip(1-d*d,0,1));b=BT[y0:y1,x0:x1];p=im[y0:y1,x0:x1];tx=_PN[y0:y1,x0:x1]-.46
    e=(d>=1)&(r-R*out<2.2)&sf;p[e]=(8,14,34);v=.50+.34*(-U*.5-V*.75)+.24*(nz-.6)+.8*tx+.12*np.clip((d-.86)/.1,0,1);c=rp(np.clip(v,0,.99),pal if pal is not None else MAP,.8,b);p[k]=c[k];q=k&(d>.93);p[q]=(214,255,240) if pal is None else (196,206,214)
    c_,s_=math.cos(wallang-.3),math.sin(wallang-.3);fn=lambda U,V,v:.24+.34*v+.9*tx0;nx,ny=x-.28*R*c_,y-.28*R*s_;tx0=_PN-.46
    for oa,q1,q2 in((1.45,.27,.23),(-1.45,.27,.23),(0,.24,.20)):M.blob(im,nx+(.24*R*math.cos(wallang+oa) if oa else -.10*R*math.cos(wallang)),ny+(.24*R*math.sin(wallang+oa) if oa else -.10*R*math.sin(wallang)),q1*R,q2*R,NUCP[:5],(60,40,120),fn=fn,rot=wallang+oa)
    for i in range(9):a=i*2.4+.3*math.sin(t*1.2+i);q=.62*R*(.55+.45*((i*37)%10)/10);cv2.circle(im,(int(x+q*math.cos(a)),int(y+q*math.sin(a))),1+i%3,(206,250,226) if i%2 else (24,84,96),-1)
    for i,(age,a) in enumerate(ate):     # swallowed: a bubble that shrinks and fades
        if age>1:continue
        q=.40*R;xx,yy=x+q*math.cos(a),y+q*math.sin(a);rr=lp(.32,.12,age)*R;cv2.circle(im,(int(xx),int(yy)),int(rr),(250,240,170),-1);cv2.circle(im,(int(xx),int(yy)),int(rr),(30,60,60),1)
        if age<.7:germ(im,xx,yy,max(2.4,6.2*(1-age)),a+age*6,False)
def insac(a,off=0.):cx,cy,r=SACS[0];return cx+(r-off)*math.cos(a),cy+(r-off)*math.sin(a)
# ================================================== the chest
CH_=pk('chest');TR_=CH_['tree'];LUN_=CH_['lung'];RL_=CH_['rllonly'];RD_=CH_['rllred']
def _chbg(old):
    im=rp(np.clip(.30+.08*_NB+.10*np.exp(-((X-150)**2+(Y-240)**2)/2/130**2),0,.99),'060a1c 0a1230 101c44 182a5c 243c78' if not old else '0c0a10 161218 221c24 302832 403642');m=CH_['skin']['m'];l=(CH_['skin']['im']@np.array([.3,.59,.11]))/255.
    g=rp(np.clip(l*.62+.02,0,.99),'0c1838 14264e 1e3868 2c4e86 4470a6' if not old else '1a141c 2a2028 3c2e36 544048 6e565a');im[m]=g[m];q=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[q&~m]=(120,190,240) if not old else (206,164,140);return im
CHBG=[_chbg(0),_chbg(1)]
def pxc(q):v=TR_['view'];q=(np.asarray(q,float)-v['c'])@v['R'].T;return q[...,0]*v['s']+v['w']/2,v['h']/2-q[...,1]*v['s']
def _path():
    """centre line from the voice box to the lower right lobe, read off the airway sprite"""
    m=TR_['m'];o=[]
    for y in range(66,236,6):
        xs=np.flatnonzero(m[y,120:190]);o.append((120+xs.mean(),y)) if len(xs) else None
    return o
RIDE=_path()+[(140,252),(126,272),(112,292),(100,312),(92,330),(86,346)]
RIDE=np.array(RIDE,float);RIDE=np.stack([gf(RIDE[:,i],1.2,mode='nearest') for i in(0,1)],1);_rl=np.r_[0,np.cumsum(np.hypot(*np.diff(RIDE,axis=0).T))];_rl/=_rl[-1]
def rideat(u):return float(np.interp(u,_rl,RIDE[:,0])),float(np.interp(u,_rl,RIDE[:,1]))
POSTS=[(158,112),(155,212),(92,330)]        # the three guards: voice box, windpipe wall, deepest sacs
def chest(t,old=0,br=None,lamps=(0,0,0),consol=0.,red=0.,day=0.):
    im=CHBG[old].copy();b=(.5+.5*math.sin(t*1.7)) if br is None else br;L=LUN_[int(round(cl(b)*3))];m=L['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(6,6,20);a=L['im']
    if old:a=(a*np.array([.92,.80,.72])).astype(np.uint8);k=(_PN>.55)&m;a[k]=(a[k]*.62).astype(np.uint8)
    im[m]=a[m]
    if consol>0:
        k=RL_['m']&(((RL_['m'].argmax(0)*0+405-Y)/185+.22*(BT-.5))<consol)&(BT<.86);im[k]=RL_['im'][k]
    if red>0:k=RD_['m']&(BT<red);im[k]=RD_['im'][k]
    k=TR_['m'];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o&~k]=(10,10,30);im[k]=TR_['im'][k] if not old else (TR_['im'][k]*np.array([1.0,.90,.74])).astype(np.uint8);return im
