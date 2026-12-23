"""pictures for the second coffee film"""
import sys;sys.path[:0]=['/home/claude/px/vid/secondcoffee','/home/claude/px']
from kit import *
import kit
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
AD='/home/claude/px/vid/secondcoffee/a/';pk=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
def noise(h,w,s,seed=0):g=gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
_BB=np.tile(B8+.5,(150,90));BB=lambda h,w:_BB[:h,:w]
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
er=lambda m,n=3:cv2.erode(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
AMB=(255,190,70);MINT=(70,226,176);VIO=(178,120,255);INK=(16,12,24)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def glow(im,x,y,r,col,k=1.,m=None):
    x0,x1,y0,y1=[int(q) for q in(max(0,x-2.4*r),min(im.shape[1],x+2.4*r),max(0,y-2.4*r),min(im.shape[0],y+2.4*r))]
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.ogrid[y0:y1,x0:x1];f=np.exp(-((xx-x)**2+(yy-y)**2)/(2.*(r*.8)**2))*k;q=BB(y1,x1)[y0:y1,x0:x1]<f
    if m is not None:q&=m[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[q]=np.clip(s[q]*.45+np.array(col)*.62,0,255).astype(np.uint8)
def ring(v,x,y,t,col=AMB,r0=10,r1=34):
    for j in range(2):
        p=(t*1.3+j*.5)%1;cv2.circle(v,(int(x),int(y)),int(lp(r0,r1,p))+1,(20,8,20),3);cv2.circle(v,(int(x),int(y)),int(lp(r0,r1,p)),col,2 if p<.5 else 1)
def box(v,x,y,w,h,col):
    y0=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-2):y+h+2,x-2:x+w+2]=(10,8,18);v[y0:y+h,x:x+w]=(26,18,40);v[max(0,y):max(0,y+2),x:x+w]=col
def armchip(v,t,k,t0=0.,flash_=False):
    """HIS ARM: five bars of power"""
    y=int(lp(-46,26,ss(t,t0,t0+.16)));x,w,h=134,124,34
    if y<-30:return
    col=MINT if k>.7 else AMB if k>.3 else (255,74,96);box(v,x,y,w,h,col)
    if y>0:txt(v,(x+7,y+3),'ARM',VT(32),(236,226,250))
    for i in range(5):
        a=x+56+i*13;b=y+26-6-3*i;on=i<k*5-.05;c_=col if on else ((104,20,40) if k<.3 and int(t*6)%2 else (58,44,78));v[max(0,b):max(0,y+28),a:a+10]=c_
        if on:v[max(0,b):max(0,b+2),a:a+10]=np.minimum(255,np.array(col)+60)
def tick(v,x,y,q,c=MINT,s=1.):
    k=cl(q/.16);a=(x-6*s,y);b=(x-1*s,y+5*s);d=(x+8*s,y-7*s);P=lambda p:(int(round(p[0])),int(round(p[1])))
    for w_,cc in((6,INK),(3,c)):
        e=(lp(a[0],b[0],cl(k*2)),lp(a[1],b[1],cl(k*2)));cv2.line(v,P(a),P(e),cc,w_)
        if k>.5:e=(lp(b[0],d[0],k*2-1),lp(b[1],d[1],k*2-1));cv2.line(v,P(b),P(e),cc,w_)
# ================================================================= office
DROP,HANGF,WAKE,FLEX,LIFT,SHAKE=[pk(n) for n in('drop','hang','wake','flex','lift','shake')];CUPS=pk('cup');OBG=pk('bg');OH,OW=OBG.shape[:2]
for l_ in(DROP,HANGF,WAKE,FLEX,LIFT,SHAKE):
    for o_ in l_:o_['pt']={k:((v[0],v[1]+50) if k!='gripw' else v) for k,v in o_['pt'].items()}      # sprites are 620 high
PPM=214.;OC=np.array([-.06,-.10,0]);FLO=-.915
def _nv(yaw,pitch):y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
RO=_nv(-15,9)
def opx(X):q=(np.asarray(X,float)-OC)@RO.T;return np.stack([q[...,0]*PPM+OW/2,OH/2-q[...,1]*PPM],-1)
# floor coordinates under every pixel
_yy,_xx=np.mgrid[0:OH,0:OW].astype(float);_qx,_qy=(_xx+.5-OW/2)/PPM,(OH/2-_yy-.5)/PPM
_tz=(FLO-OC[1]-_qx*RO[0,1]-_qy*RO[1,1])/RO[2,1];FX=OC[0]+_qx*RO[0,0]+_qy*RO[1,0]+_tz*RO[2,0];FZ=OC[2]+_qx*RO[0,2]+_qy*RO[1,2]+_tz*RO[2,2]
GW=np.array(DROP[0]['pt']['gripw']);LAND=np.array([GW[0]+.13,FLO,GW[2]+.10]);T0D=.06;GRV=12.8;THIT=T0D+math.sqrt(2*(GW[1]-FLO-.04)/GRV)
FLOORM=(FZ>-1.5)&(_yy>OH*.62)
COF=hx('1e0a06 3a160a 5c2812 84421e aa6430 d09458 f4d09a')
_ang=np.arctan2(FZ-LAND[2],FX-LAND[0]);_dst=np.hypot(FX-LAND[0],FZ-LAND[2]);_lob=.215*(1+.20*np.sin(_ang*3+.7)+.13*np.sin(_ang*5+2)+.09*np.sin(_ang*9+1)+.05*np.sin(_ang*14))
_dr=np.random.default_rng(6);DRP=[(_dr.uniform(0,2*np.pi),_dr.uniform(.35,1.5),_dr.uniform(1.0,3.6),_dr.uniform(1.2,3.8)) for _ in range(54)]
SPOT=[(LAND[0]+math.cos(a)*r*v,LAND[2]+math.sin(a)*r*v,s*.0045) for a,v,u,s in DRP for r in((2*u/9.8*1.2),)]
_SP=np.zeros((OH,OW),bool)
for x,z,s in SPOT:_SP|=np.hypot(FX-x,FZ-z)<s*1.5
def puddle(im,man,q,t):
    k=ss(q,0,.42)
    if k<=0:return
    r=_lob*(.25+.75*k);m=(_dst<r)&FLOORM&~man
    if q>.55:m|=_SP&FLOORM&~man
    e=dil(m)&~m&FLOORM&~man;v=.34+.16*np.clip((r-_dst)/.05,0,1)+.05*np.sin(FX*60+FZ*30+t*3)-.10*np.clip((r-_dst)/.03<.35,0,1);im[m]=ramp(np.clip(v,0,.99),COF,.8)[m];im[e]=(44,22,34)
    g=m&(np.abs((FX-LAND[0])*.8+(FZ-LAND[2])-.05-.01*math.sin(t*2))<.012)&(_dst<r*.75);im[g]=(255,236,206);g=m&(np.hypot(FX-LAND[0]+.09,(FZ-LAND[2]+.06)*1.2)<.022);im[g]=(255,244,222)
def pcup(im,xy,i,sc=1.,man=None):
    a,m=CUPS[int(i)%24];h,w=m.shape;f=214/330*1.12*sc;A=np.float32([[f,0,xy[0]-w/2*f],[0,f,xy[1]-h/2*f]]);b=cv2.warpAffine(a,A,(im.shape[1],im.shape[0]),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0
    im[dil(k)&~k]=(18,10,24);im[k]=b[k]
def spill(im,t,man):
    """the cup: falls, bursts, rolls"""
    if t<T0D:return
    q=t-T0D
    if t<THIT:
        y=GW[1]-.5*GRV*q*q;u=q/(THIT-T0D);X=np.array([lp(GW[0],LAND[0],u),y,lp(GW[2],LAND[2],u)]);p=opx(X);i=int(-q*34)%24
        for j in range(9):                                       # coffee leaves the top of it
            w=max(0,q-.10-j*.018);
            if w>0:a=opx(X+np.array([.03+.05*math.sin(j*2.1),.10+.030*j*w*8,.02*math.cos(j)]));r=int(3-j*.2);cv2.circle(im,(int(a[0]),int(a[1])),r+1,(40,16,14),-1);cv2.circle(im,(int(a[0]),int(a[1])),r,(132,70,34),-1)
        # soft shadow on the floor
        d=np.hypot(FX-X[0],FZ-X[2]);s=(d<.10+.10*(1-u))&FLOORM&~man&(BB(OH,OW)<.35+.4*u);im[s]=(im[s]*.55).astype(np.uint8);pcup(im,p,i);return
    s=t-THIT;puddle(im,man,s,t);b=.12*abs(math.sin(min(s,.42)/.42*2*math.pi))*math.exp(-s*4) if s<.42 else 0;ro=ss(s,0,.6)
    X=LAND+np.array([.20*ro,.040+b,.05*ro]);p=opx(X)
    d=np.hypot(FX-X[0],(FZ-X[2])*1.6);m=(d<.085)&FLOORM&~man;im[m]=(im[m]*.62).astype(np.uint8);pcup(im,p,round(18-4*(1-ro)+1.2*math.sin(s*9)*math.exp(-s*3)))
    if s<.75:                                                   # crown of drops
        for a,v_,u_,sz in DRP:
            y=u_*1.25*s-4.9*s*s*1.25
            if y<-.01:continue
            q_=opx(LAND+np.array([math.cos(a)*v_*s*1.15,max(0,y),math.sin(a)*v_*s*1.15]));r=max(1,int(sz*(1-.4*s)+.6));c=(int(q_[0]),int(q_[1]));cv2.circle(im,c,r+1,(36,14,16),-1);cv2.circle(im,c,r,(146,80,40),-1)
            if r>2:cv2.circle(im,(c[0]-1,c[1]-1),1,(246,206,150),-1)
        k=cl(1-s/.20)
        if k>0:                                                 # sheet of coffee
            hh=.03+.36*k*min(1,s*13)
            for side_ in(0,1):                                  # back half, then front half of the crown
                n=40;A_=np.linspace(0,math.pi,n)+(math.pi if side_==0 else 0);tp=[];bt=[]
                for a in A_:
                    lob=.45+.30*abs(math.sin(a*3.5+.6))+.28*math.sin(a*8.3+1.1)*math.sin(a*2.1+.4)+.12*math.sin(a*15.7);R1=.13+1.5*s;bt.append(opx(LAND+np.array([math.cos(a)*.11,0,math.sin(a)*.11])));tp.append(opx(LAND+np.array([math.cos(a)*(R1*(.8+.35*lob)),hh*lob,math.sin(a)*R1*(.8+.35*lob)])))
                T_=np.array(tp).astype(np.int32);Pg=np.concatenate([T_,np.array(bt).astype(np.int32)[::-1]]);cv2.fillPoly(im,[Pg],(74,34,20) if side_==0 else (128,68,34));cv2.polylines(im,[T_],False,(40,16,16),3);cv2.polylines(im,[T_],False,(206,140,84),1)
                if side_:
                    for a,b_ in zip(tp[3::6],bt[3::6]):cv2.line(im,tuple(np.int32(a*.8+b_*.2)),tuple(np.int32(a*.35+b_*.65)),(192,120,66),1)
    for j in range(7):
        q_=(t*.55+j/7)%1;x,y=opx(LAND+np.array([.06*math.sin(j*2.4+t),.02+.30*q_,0]));k=(np.hypot(_xx-x-3*math.sin(t*2+j),_yy-y)<2+4*q_)&(BB(OH,OW)<.32*(1-q_));im[k]=(250,244,240)
def hands(im,o,mn):
    x,y=o['pt']['clk'];r=29.
    for i in range(12):a=i*math.pi/6;p=lambda q:(int(round(x+math.sin(a)*q)),int(round(y-math.cos(a)*q)));cv2.line(im,p(r-1),p(r-(6 if i%3==0 else 3)),(50,34,54),2 if i%3==0 else 1)
    for a,l,w_,c in((mn/720*2*math.pi+10*math.pi/6,14,3,(30,20,40)),(mn/60*2*math.pi,22,2,(206,40,56))):cv2.line(im,(int(round(x)),int(round(y))),(int(round(x+math.sin(a)*l)),int(round(y-math.cos(a)*l))),c,w_)
    k=o['man']&(np.hypot(_xx-x,_yy-y)<r+3);im[k]=o['im'][k]
_mr=np.random.default_rng(3);MOT=[(_mr.uniform(0,OW),_mr.uniform(0,OH),_mr.uniform(0,6),_mr.uniform(4,11)) for _ in range(26)]
def office(o,t,mn=10.,sp=None):
    im=o['im'].copy();hands(im,o,mn)
    if sp is not None:spill(im,sp,o['man'])
    for x,y,p,s in MOT:
        if math.sin(t*2+p)>-.2:im[int(y+4*math.sin(t+p))%OH,int(x+t*s)%OW]=(255,250,226)
    return im
def bigclock(v,x,y,r,mn,m0):
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);b=BB(VH,VW);sh=(np.hypot(xx-x-9,yy-y-11)<r+13);v[sh]=(v[sh]*.45).astype(np.uint8)
    for q,c in((r+14,INK),(r+12,(122,18,28)),(r+10,(200,48,50)),(r+5,(240,108,88)),(r+3,(122,18,28)),(r+1,INK),(r,(250,248,238))):v[d<q]=c
    rim=(d<r+12)&(d>r+2);k=rim&((xx-x)+(yy-y)<-r*.9)&(b<.5);v[k]=(255,190,170)
    k=(d<r)&((xx-x)+(yy-y)>r*.6)&(b<.35);v[k]=(214,210,214);a=np.arctan2(xx-x,-(yy-y))%(2*np.pi);a0,a1=m0/60*2*np.pi,mn/60*2*np.pi;k=(d<r-13)&(d>5)&(a>=a0)&(a<=a1);v[k]=np.where((b[...,None]<.55),np.array([255,190,70]),np.array([255,214,120]))[k]
    for i in range(60):
        g=i*math.pi/30;l=12 if i%15==0 else 9 if i%5==0 else 4;P=lambda q:(int(round(x+math.sin(g)*q)),int(round(y-math.cos(g)*q)));cv2.line(v,P(r-3),P(r-3-l),(50,34,54),3 if i%5==0 else 1)
    for g,l,w_,c in((mn/720*2*math.pi+10*math.pi/6,r*.5,7,(30,20,40)),(mn/60*2*math.pi,r*.80,4,(206,40,56))):
        for o_,c2 in((3,(190,186,190)),(0,c)):cv2.line(v,(x+o_,y+o_),(int(round(x+math.sin(g)*l))+o_,int(round(y-math.cos(g)*l))+o_),c2,w_)
    cv2.circle(v,(x,y),6,(30,20,40),-1);cv2.circle(v,(x-1,y-1),2,(250,230,190),-1)
# soft copy of the office for close shots
def soft(x0,y0,w,k=1.,r=6):
    h=int(w*520/300);a=cv2.resize(OBG[y0:y0+h,x0:x0+w],(300,520),interpolation=cv2.INTER_LINEAR).astype(np.float32);a=np.stack([gf(a[...,i],r) for i in range(3)],-1)*k+10;b=BB(520,300)[...,None];s=22.;return np.clip(np.floor(a/s+b)*s,0,255).astype(np.uint8)
SOFT=soft(96,60,200,.92);SOFTD=soft(10,150,190,.80)
# ================================================================= his hand
HD=pk('hand');SKT=np.array([.93,.86,.86])
for l in('wake','grip'):
    for q in HD[l]:q['im']=np.clip(q['im']*SKT,0,255).astype(np.uint8)
def hand(f,t,bg=None,off=0):
    im=(SOFTD if bg is None else bg).copy();dy=off+int(round(2*math.sin(t*2.3)));ly=[f,HD['cuf'],HD['slv']];m=ly[0]['m']|ly[1]['m']|ly[2]['m'];s=np.roll(np.roll(m,12+dy,0),10,1)&~m;im[s&(BB(520,300)<.8)]=(im[s&(BB(520,300)<.8)]*.5).astype(np.uint8)
    for q in ly:
        k=np.roll(q['m'],dy,0) if dy else q['m'].copy();k[:max(0,dy)]=False;k[H+min(0,dy):]=q['m'][H+min(0,dy):] if dy<0 else k[H:];a=np.roll(q['im'],dy,0) if dy else q['im'];im[dil(k)&~k]=INK;im[k]=a[k]
    return im
# ================================================================= his face
src=open('/home/claude/px/vid/secondcoffee/sp_face.py').read();exec(src[src.index('SKP='):])
FD=pk('face');SALTP=hx('1c181e 2e2a32 46404a 625c66 827c86 a49ea8 c8c4ca eceaec')
def groom(d):
    im=d['im'];s_=d['view']['s'];h,w=d['m'].shape;y,x=np.mgrid[0:h,0:w];X=((x+.5-w/2)/s_)*1000;Yy=(d['view']['c'][1]-(y+.5-h/2)/s_)*1000;r=np.random.default_rng(7);sk=d['skin'];hr=d['hr'];bb=BB(h,w);K=s_/1120.
    n=gf(r.standard_normal((h,w)),(1.8*K,.7*K));n/=n.std();lum=im.mean(-1)/200.;im[hr]=SALTP[np.clip((lum*4.6+n*1.1+.2+bb*.9).astype(int),0,7)][hr]
    top=np.array([np.nonzero(hr[:,i]&(Yy[:,i]>800))[0].max() if (hr[:,i]&(Yy[:,i]>800)).any() else -1 for i in range(w)])
    for _ in range(int(1000*K)):
        i=int(r.integers(w))
        if top[i]<0 or abs((i+.5-w/2)/s_*1000)>78:continue
        a=r.uniform(-.6,.6);L=r.uniform(4,12)*K;y0=top[i]-r.uniform(1,10)*K;cv2.line(im,(i,int(y0)),(int(i+L*np.sin(a)),int(y0+L)),tuple(int(q) for q in SALTP[int(r.integers(1,6))]),1)
    for sd in(-1,1):
        e=((X-sd*8.6)/4.8)**2+((Yy-757.5+.12*(X*sd-8.6))/2.5)**2;im[sk&(e<1)]=(58,20,20);k=sk&(np.abs(((X-sd*12.5)/6.8)**2+((Yy-761)/7.2)**2-1)<.16)&(X*sd>13)&(Yy>755);im[k]=(im[k]*.66).astype(np.uint8)
    aX=np.abs(X);yc=np.interp(aX,[0,20,27,38,52,62,70,78],[720,721,742,745,752,766,794,824])+2.2*np.sin(X*.55)+1.6*r.standard_normal((h,w));lo=np.interp(aX,[0,30,58,76],[664,672,692,722])
    b=(Yy<yc)&(Yy>lo+4*r.standard_normal((h,w)));ms=(aX<31)&(Yy<754.5+1.2*r.standard_normal((h,w))-.004*aX**2)&(Yy>734-.12*aX);b|=ms;b&=~(((X/29.)**2+((Yy-728)/12.5)**2)<1)|ms;k=sk&b
    fl=np.sin(X*1.9+np.sin(Yy*.22)*2.4+Yy*.35*np.sign(X))*.5+.5*gf(r.standard_normal((h,w)),.8)/.35;L=im.mean(-1)/235.;v=.10+.55*L+.12*fl+.10*np.clip((700-Yy)/25,0,1);im[k]=SALTP[np.clip((v*8+bb*.9).astype(int),0,7)][k];ed=sk&~b&(Yy<yc+7)&(Yy>yc)&(r.random((h,w))<.35)&~(((X/29.)**2+((Yy-728)/12.5)**2)<1);im[ed]=(im[ed]*.6).astype(np.uint8);d['beard']=k;return d
for k_ in FD:FD[k_]['hr']&=True
FACE,BUST=Man(groom(FD['face'])),Man(groom(FD['bust']));_fc={}
def face(M_,t,bg,dy=0,**k):
    rr=lambda v:tuple(round(float(q),1) for q in v) if isinstance(v,(tuple,list)) else round(float(v),1)
    k={a:rr(b) for a,b in k.items()};key=(id(M_),tuple(sorted(k.items())))
    if key not in _fc:
        if len(_fc)>60:_fc.clear()
        a=M_.face(**k).astype(np.float32);d=M_.d;bd=d['beard'];o0=d['im'];_fc[key]=np.clip(a*d['L'].astype(np.float32)*.96,0,255).astype(np.uint8)
    im=bg.copy();a=_fc[key];m=M_.m;dy=int(round(1.6*math.sin(t*2)))+dy;m=np.roll(m,dy,0);m[:max(0,dy)]=False;a=np.roll(a,dy,0);s=np.roll(np.roll(m,14,0),12,1)&~m;im[s]=(im[s]*.6).astype(np.uint8);im[dil(m)]=INK;im[m]=a[m];return im
# ================================================================= the X-ray of him, from the front (clothed)
GH=pk('ghost');GHP=hx('140a2c 26124a 3e2070 5e3a98 8a62c0 bc98e2 ead6fa')
def _gf():
    b=GH['body'];h,w=b['m'].shape;yy,xx=np.mgrid[0:h,0:w];im=ramp(np.clip(.22+.10*noise(h,w,40,4)+.30*np.exp(-((xx-240)**2+(yy-110)**2)/26000),0,.99),hx('060614 0c0c24 141238 201a50 30286a'),.9).astype(np.uint8);nz=b['N'][...,2].astype(float);v=np.clip((1-nz)**1.2*.66+.14+.10*b['v'].astype(float),0,.99);g=ramp(v,GHP,.9);m=b['m'];im[m]=g[m];e=(m&~er(m))|(b['e']&m&(BB(h,w)<.6));im[e]=(206,170,250);c=GH['cord'];k=c['m'];im[dil(k)]=(20,10,40);im[k]=(c['im'][k]*.8+np.array([40,20,50])).clip(0,255).astype(np.uint8);k=GH['brain']['m'];im[dil(k)&~k]=(18,8,34);im[k]=GH['brain']['im'][k];return im
GF=_gf();RD_=GH['road'];RL=np.r_[0,np.cumsum(np.hypot(*np.diff(RD_,axis=0).T))]
def roadp(u):return float(np.interp(u*RL[-1],RL,RD_[:,0])),float(np.interp(u*RL[-1],RL,RD_[:,1]))
def ghost(t,u,k=1.):
    im=GF.copy();P=RD_.astype(np.int32);cv2.polylines(im,[P],False,(30,12,40),7);cv2.polylines(im,[P],False,(120,70,60),3);n=int(np.searchsorted(RL,u*RL[-1]));q=P[:max(2,n)];cv2.polylines(im,[q],False,(226,130,40),5);cv2.polylines(im,[q],False,(255,226,130),2);x,y=roadp(u);glow(im,x,y,22,(255,220,120),1.);cv2.circle(im,(int(x),int(y)),6,INK,-1);cv2.circle(im,(int(x),int(y)),5,(255,214,100),-1);cv2.circle(im,(int(x)-1,int(y)-1),2,(255,255,240),-1)
    if u>.97:glow(im,*roadp(1.),30,(255,210,90),.9*k,GH['brain']['m'])
    return im
# ================================================================= the left side: brain, arteries, neck
NR=pk('near');NHh,NWw=NR['brain']['m'].shape;ACZ=np.array([-.0025,.869])                                       # arm area (front-back, height)
def _side():
    D=NR;S=D['skin'];h,w=NHh,NWw;m=S['m'];z=np.where(m,S['z'],S['z'][m].min());zf=gf(z,3.);gy,gx=np.gradient(zf);s=D['s'];nz=1/np.sqrt(1+(gx**2+gy**2)*s**2);yy,xx=np.mgrid[0:h,0:w]
    im=ramp(np.clip(.20+.10*noise(h,w,40,4)+.34*np.exp(-(((xx/w-.52)/.42)**2+((yy/h-.26)/.26)**2)),0,.99),hx('060614 0c0c24 141238 201a50 30286a'),.9).astype(np.uint8);v=np.clip((1-nz)**1.3*.62+.17+.035*noise(h,w,3,8),0,.99);g=ramp(v,GHP,.9);im[m]=g[m]
    q=D['lar'];k=q['m'];c=q['im'][k]*.40+np.array([56,34,92])*.8;im[dil(k)&~k]=(24,12,48);im[k]=c.clip(0,255).astype(np.uint8);b=D['brain'];k=b['m'];im[dil(k,5)&~k]=(18,8,34);im[k]=b['im'][k];V=D['ves'];k=V['m'];sh=np.roll(np.roll(k,6,0),5,1)&~k&b['m'];im[sh]=(im[sh]*.62).astype(np.uint8);im[dil(k)&~k]=(24,6,18);im[k]=V['im'][k];return im
SIDE=_side();BM_=NR['brain']['m'];VM=NR['ves']['m'];PXN=NR['px'];XB=NR['X']
_da=np.hypot(XB[...,2]-ACZ[0],(XB[...,1]-ACZ[1])*.92)+.0016*noise(NHh,NWw,7,5);_da[~BM_]=9
ARMM=np.clip((.0185-_da)/.0055,0,1);_dt=np.hypot((XB[...,2]+.004)/1.45,XB[...,1]-.858)+.0022*noise(NHh,NWw,11,6);_dt[~BM_]=9;TERR=np.clip((.046-_dt)/.009,0,1)
ACX=((lambda ys,xs:(float(xs.mean()),float(ys.mean())))(*np.nonzero(ARMM>.5)))
DUSK=lambda a:np.clip((a@np.array([.3,.59,.11]))[...,None]*np.array([.36,.37,.66])+np.array([4,2,22]),0,255)
SIDEQ=DUSK(SIDE).astype(np.uint8);SIDEL=np.clip(SIDE*np.array([1.12,.98,.66])+np.array([46,30,0]),0,255).astype(np.uint8)
j_=lambda k:PXN[k]
_mc=j_('mca');_a0=int(np.argmin(np.hypot(*(_mc-j_('arm')[0]).T)));_ic=j_('ica')
UPR=np.concatenate([j_('cca')[::-1][::-1][:-2],_ic[4:],_mc[2:_a0],j_('arm')[3:]]).astype(float);UPR=np.stack([gf(UPR[:,i],1.4,mode='nearest') for i in(0,1)],1)
ULEN=np.r_[0,np.cumsum(np.hypot(*np.diff(UPR,axis=0).T))]
def upr(u):return float(np.interp(u*ULEN[-1],ULEN,UPR[:,0])),float(np.interp(u*ULEN[-1],ULEN,UPR[:,1]))
def uof(pt):i=int(np.argmin(np.hypot(*(UPR-np.array(pt)).T)));return ULEN[i]/ULEN[-1]
UCL=uof(j_('arm')[24]);UFK=uof(_ic[4]);UMC=uof(_mc[22]);UTOP=uof(_ic[-3])
_r=np.random.default_rng(3);CELS=[]
for k_,n_ in(('road',64),('eca',16),('fac',5),('max',4),('mca',14),('b1',5),('b2',5),('b3',5),('b4',5),('b5',5),('b6',5),('b7',5)):
    P_=UPR if k_=='road' else np.array(j_(k_),float);L_=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))];rd=np.interp(np.linspace(0,1,len(P_)),np.linspace(0,1,len(NR['r'].get(k_,[4]))),NR['r'].get(k_,[4]))
    for i in range(n_):CELS.append((k_,P_,L_,_r.uniform(),_r.uniform(-.6,.6),rd))
_dd=edt(VM)
def cellsn(im,t,stop=None,back=False,sp=150.):
    """stop: fraction of the road beyond which nothing moves"""
    for k,P,L,u,o,rd in CELS:
        q=(u*L[-1]+t*sp*(-1 if back else 1))%L[-1]
        if stop is not None and k=='road' and q>stop*L[-1]-8:continue
        x,y=np.interp(q,L,P[:,0]),np.interp(q,L,P[:,1]);ix,iy=int(x),int(y)
        if not(3<=iy<NHh-3 and 3<=ix<NWw-3):continue
        r=_dd[iy,ix];x+=o*r*.7;rr=4 if r>13 else 3 if r>8 else 2;c=(int(x),int(y));cv2.circle(im,c,rr+1,(110,14,26),-1);cv2.circle(im,c,rr,(255,96,84),-1);im[max(0,c[1]-1),max(0,c[0]-1)]=(255,214,196)
CLT=pk('clot')
def clot(im,x,y,s,i=0,rot=0.,al=None,tint=None):
    if al is not None:
        a,m=CLT[int(i)%16];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,s/150.);A[0,2]+=x-w/2;A[1,2]+=y-h/2;S_=(im.shape[1],im.shape[0]);b=cv2.warpAffine(a,A,S_,flags=0);k=(cv2.warpAffine(m.astype(np.uint8),A,S_,flags=0)>0)&(BB(*im.shape[:2])<al);im[k]=b[k];return k
    a,m=CLT[int(i)%16];o=dil(m,5);b=np.zeros_like(a);put(im,b+np.uint8([22,4,10]),o,x,y,s/150.,rot,al);return put(im,a,m,x,y,s/150.,rot,al,tint)
def side(t,quiet=0.,lit=0.,terr=0.,cloth=None,stop=None,back=False,hot=0.):
    im=SIDE.copy();b=BB(NHh,NWw)
    if terr>0:k=b<TERR*terr;k&=BM_&~VM;im[k]=SIDEQ[k]
    if quiet>0:k=(b<ARMM*quiet)&BM_&~VM;im[k]=SIDEQ[k]
    if lit>0:k=(b<ARMM*lit)&BM_&~VM;im[k]=SIDEL[k]
    cellsn(im,t,stop,back)
    return im
def outline(im,k,col,t):
    """dashed border round the arm area"""
    e=dil(ARMM>.45,5)&~(ARMM>.45)&BM_;yy,xx=np.mgrid[0:NHh,0:NWw] if not hasattr(outline,'g') else outline.g;outline.g=(yy,xx);d=((np.arctan2(yy-ACX[1],xx-ACX[0])*9/np.pi+t*1.5)%1)<.62;im[e&d]=col
def chevrons(v,P,p,t,back,col=(255,236,170),n=16,sz=7,sp=.22):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(n):
        q=(i/n+t*sp)%1;q=1-q if back else q;q*=L[-1];g=lambda s:np.array([np.interp(s,L,P[:,0]),np.interp(s,L,P[:,1])]);d=g(q+6)-g(q-6);d=d/(np.hypot(*d)+1e-6)*(-1 if back else 1);o=np.array(p(*g(q)),float);nn=np.array([-d[1],d[0]]);pts=np.array([o-d*sz+nn*sz,o,o-d*sz-nn*sz]).round().astype(np.int32);cv2.polylines(v,[pts],False,(40,8,26),6);cv2.polylines(v,[pts],False,col,3)
# ================================================================= the cells
CD=pk('cell')
def _tissue(pal,seed):
    n=noise(H,W,3,seed);nb=noise(H,W,16,seed+1);fb=np.sin((X_*.5+Y_*.8)*.33+nb*2.2);return ramp(np.clip(.38+.11*nb+.05*n+.06*fb,0,.99),hx(pal),.9).astype(np.uint8)
TL_=_tissue('16061c 2a0c2c 42163c 5e2446 7a3850',2);TD=_tissue('06081a 0c1028 141a3c 1e2850 2a3866',2)
NPOS=[(0,72,96,1.02,0),(1,214,120,.98,14),(2,150,236,1.22,-6),(3,52,330,1.0,20),(1,254,318,.92,-30),(0,170,424,1.0,40),(2,286,452,.8,10),(3,22,196,.62,-60)]
VY0=372
def _nerves(kind,tis):
    im=tis.copy();r=np.random.default_rng(5)
    for i in range(80):x,y=r.uniform(0,W),r.uniform(0,H);a=r.uniform(0,6.28);q=bez([(x,y),(x+20*math.cos(a),y+20*math.sin(a)),(x+44*math.cos(a+.5),y+44*math.sin(a+.5))],8);cv2.polylines(im,[q.astype(np.int32)],False,(96,44,74) if kind=='lit' else (34,44,82),1)
    for j,x,y,s,ro in NPOS:
        d=CD['cells'][j];o=dil(d['m']);put(im,np.zeros_like(d['lit'])+np.uint8([14,6,20]),dil(d['m'],7),x+5,y+7,s,ro,.7);put(im,np.zeros_like(d['lit'])+np.uint8([20,6,18]),o,x,y,s,ro);put(im,d[kind],d['m'],x,y,s,ro)
    return im
NL,ND=_nerves('lit',TL_),_nerves('dim',TD)
def _tip(j,x,y,s,ro,p):a=math.radians(-ro);dx,dy=(p[:,0]-115)*s,(p[:,1]-120)*s;return np.stack([x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a)],1)
AXN=[_tip(j,x,y,s,ro,p) for j,x,y,s,ro in NPOS for p in CD['cells'][j]['tips'][::3]]
_nd=noise(H,W,14,9)
def cellscene(t,k):
    """k 0 awake .. 1 quiet"""
    b=np.tile(B8+.5,(66,38))[:H,:W];f=np.clip(k*2.2-.6+.18*_nd,0,1);im=np.where((b<f)[...,None],ND,NL).astype(np.uint8);r=np.random.default_rng(1)
    for i,P in enumerate(AXN):                                      # signals run while there is power
        p=(t*(1.3+.5*r.random())+r.random())%1.6;on=r.random()<(1-k)*1.05
        if p<1 and on:
            x,y=P[int((1-p)*(len(P)-1))];cv2.circle(im,(int(x),int(y)),4,(255,150,50),-1);cv2.circle(im,(int(x),int(y)),2,(255,252,220),-1);glow(im,x,y,8,(255,200,100),.8)
    for i,(j,x,y,s,ro) in enumerate(NPOS):
        if k<.5:
            q=(t*1.6+i*.37)%1
            if q<.25:glow(im,x,y,26*s,(255,236,160),(1-k)*(1-q*3))
        else:q=.5+.5*math.sin(t*3.4+i*.9);glow(im,x,y,9*s,(150,190,255),.25+.5*q);cv2.circle(im,(int(x),int(y)),3,(200,226,255) if q>.5 else (120,160,220),-1)
    return im
# ================================================================= cut-open arteries
VS=pk('ves');VH_,VW_=VS['branch']['m'].shape
def _fatbg(pal,seed):
    a=cells(VH_+0,VW_,21,19,hx(pal),(10,8,24),seed=seed,jit=.42) if 0 else None;n=noise(VH_,VW_,12,seed);from scipy.spatial import cKDTree;r=np.random.default_rng(seed);gx,gy=np.meshgrid(np.arange(-10,VW_+20,20),np.arange(-10,VH_+20,18));gx=gx+10.*(np.arange(gy.shape[0])%2)[:,None];P=np.stack([gx.ravel(),gy.ravel()],1)+r.uniform(-5,5,(gx.size,2));yy,xx=np.mgrid[0:VH_,0:VW_];U=np.stack([xx.ravel(),yy.ravel()],1);d,i=cKDTree(P).query(U,k=2);br=(d[:,1]-d[:,0]).reshape(VH_,VW_);of=(U-P[i[:,0]]);v=.50-.022*(of[:,0]+of[:,1]).reshape(VH_,VW_)+.05*n+.04*np.sin(i[:,0]*5.1).reshape(VH_,VW_);p=hx(pal);im=ramp(np.clip(v,0,.99),p,.8).astype(np.uint8);im[br<2.2]=(p[0]*.6).astype(np.uint8);k=(br>9)&((of[:,0]+4)**2+(of[:,1]+4)**2<5).reshape(VH_,VW_);im[k]=p[-1];return im
FB=_fatbg('0a1c26 10303a 18464e 246064 3a807c 66a89c',4);BBG=_fatbg('2a0e24 481a38 6a2c4a 8c4460 ae667a d29a9e',7)
def _comp(o,bg):
    im=bg.copy();m=o['m'];s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[dil(m)]=(24,6,16);im[m]=o['im'][m];return im
FK=[_comp(o,FB) for o in VS['fork']];FCL=_comp(VS['clean'],FB);BRS=_comp(VS['branch'],BBG)
FFREE=[o['m']&~o['clot']&~o['pl']&o['lum'] for o in VS['fork']];BFREE=VS['branch']['lum']&VS['branch']['m']
from kit import RB as _RB
RCS=[[cv2.resize(q,(z,z),interpolation=0) for q in _RB[0]] for z in(15,19,24)];_r=np.random.default_rng(8);CEL=[(_r.uniform(),_r.uniform(-1,1),_r.integers(3),_r.integers(8),_r.uniform(.8,1.2),_r.random()) for i in range(120)]
def stream(im,t,roads,free,rate=1.,n=64,upto=None,share=.62,push=None):
    for p,l,z,j,sp,w in CEL[:n]:
        P=roads['i' if w<share else 'e'];q=(p+(t*.30*rate if not callable(rate) else rate(t))*sp)%1;y=(len(P)-1)*q;i=int(y);x0,y0,r0=P[i];r=max(2,r0-[8,10,12][z]);x=x0+l*r*.85
        if upto is not None and y0<upto+10+6*math.sin(j):continue
        if push is not None:x=push(x,y0)
        a=RCS[z][int(j+t*5)%8];h=a.shape[0];ix,iy=int(x),int(y0)
        if 0<=iy<VH_ and 0<=ix<VW_ and free[iy,ix]:M.spr(im,a,x,y0+3*math.sin(t*3+j))
def fork(t,g,wob=0.):
    i=int(round(cl(g)*8));im=FK[i].copy();fr=FFREE[i];push=lambda x,y:x-(26*math.exp(-((y-248)/62)**2) if x>196 else 0);stream(im,t,VS['roads'],fr,1.,70,push=push);o=VS['fork'][i];k=o['clot']|o['pl'];im[k]=FK[i][k]
    if wob and i>0:
        k=o['clot'];dx=int(round(1.6*math.sin(t*23)*wob));s=np.roll(k,dx,1);im[s]=np.roll(FK[i],dx,1)[s]
    if 0<g<1:
        for j in range(8):                                          # platelets fly in and stick
            p=(t*1.5+j/8)%1;ys,xs=np.nonzero(o['clot']) if o['clot'].any() else ([250],[222]);a=j*len(xs)//8;x=lp(xs[a]-50-6*j,xs[a],p);y=lp(ys[a]+120,ys[a],p)
            if fr[int(cl(y,0,VH_-1)),int(cl(x,0,VW_-1))] or p>.9:cv2.circle(im,(int(x),int(y)),4,(40,16,10),-1);cv2.circle(im,(int(x),int(y)),3,(250,222,150),-1);cv2.circle(im,(int(x)-1,int(y)-1),1,(255,255,236),-1)
    return im
_fr=np.random.default_rng(12);FRG=[(_fr.uniform(-1,1),_fr.uniform(-1,1),_fr.uniform(.22,.44),_fr.integers(16),_fr.uniform(.5,1.4),_fr.uniform(-200,200)) for _ in range(15)]
BCX,BCY=184.,232.
def branch(t,q):
    """q<0: stuck. q>=0 seconds since it broke"""
    im=BRS.copy();rate=(lambda s:0.) if q<0 else (lambda s:.62*max(0,q-.02)**1.15)
    stream(im,t,VS['broads'],BFREE,(lambda s:.012*math.sin(s*7)) if q<0 else rate,86,BCY+52 if q<0 else lp(BCY+52,-60,ss(q,0,.30)),.56)
    if q<0:
        j=ss(-q,.55,0);x,y=BCX+2.4*math.sin(t*41)*j,BCY+3*math.sin(t*7)*(1-j)+2*math.cos(t*37)*j;km=clot(im,x,y,158,3,4)
        if j>.1:
            keep=im.copy();r=np.random.default_rng(9)
            for i in range(6):
                a=r.uniform(-.7,.7)+(i%2)*3.14;p=[(x+r.uniform(-8,8),y+r.uniform(-34,34))]
                for s in range(int(1+5*j)):p.append((p[-1][0]+9*math.cos(a)+r.normal(0,3),p[-1][1]+6*math.sin(a)+r.normal(0,4)))
                P=[np.int32(p)];cv2.polylines(im,P,False,(20,2,8),4);cv2.polylines(im,P,False,(255,196,140),1)
            im[~km]=keep[~km]
    else:
        for i,(a,b,s,f,v,ro) in enumerate(FRG):
            u=q*v;R=VS['broads']['i' if i%2 else 'e'];y=BCY+b*48-(190*u+240*u*u);
            if y<-40:continue
            k=int(np.argmin(np.abs(R[:,1]-y)));x=lp(BCX+a*(20+26*min(1,q*6)),R[k,0]+a*R[k,2]*.45,ss(BCY-y,0,90));clot(im,x,y,158*s*max(.25,1-.55*q),f,ro*q)
        for i in range(24):a=i*2.4;d=q*(120+30*(i%5));x,y=BCX+math.cos(a)*d*.35,BCY+math.sin(a)*d-160*q*q-60*q;(0<=int(y)<VH_ and 0<=int(x)<VW_ and BFREE[int(y),int(x)] and q<.6) and cv2.circle(im,(int(x),int(y)),2,(206,60,54),-1)
    return im
# ================================================================= the risk hill
RSK=lambda d:np.minimum(1,np.maximum(0,d)/.35)**1.2*(np.exp(-np.maximum(0,d-1.55)/1.9)*.84+.16*np.exp(-np.maximum(0,d-1.5)/9.))*(1-.035*np.clip(np.abs(d-.9)/.9,0,1)**2)
def risk(v,t,t0,q2):
    """STROKE RISK against days: a hill that is steepest at the start. q2 seconds since 'first day or two'"""
    b=BB(VH,VW);yy,xx=np.mgrid[0:VH,0:VW];n=noise(VH,VW,20,3) if not hasattr(risk,'n') else risk.n;risk.n=n;v[:]=ramp(np.clip(.26+.08*n+.20*(1-yy/VH),0,.99),hx('0a0818 140f2c 1f1842 2c235a 3c3074'),.9)
    x0,y0,x1,y1=34,308,258,92;dx=(x1-x0)/8.
    for i in range(9):v[y1:y0,int(x0+i*dx) if i<8 else x1]=(54,44,92)
    for j in range(6):v[int(lp(y0,y1,j/5)),x0:x1]=(54,44,92)
    kx=ss(t,t0-.08,t0+.85)*(x1-x0);d=(xx-x0)/dx;h=RSK(d)*(y0-y1-14)*1.;top=y0-h;m=(xx>=x0)&(xx<x0+kx)&(yy<y0)&(yy>=top);g=np.clip((yy-top)/np.maximum(1,(y0-top)),0,1);hot=np.clip(1.15-(d-1.)*.33,0,1)
    A=ramp(np.clip(.92-.62*g+.04*n,0,.99),hx('3a0618 6a0c26 a01a34 d63446 ff5e58 ff9a6a ffd89a'),.9);C_=ramp(np.clip(.80-.60*g+.04*n,0,.99),hx('10123a 1c225a 2c3a80 4458a6 6684c8 9cb8e4'),.9);w=b<hot;v[m]=np.where(w[...,None],A,C_)[m];c=np.stack([np.arange(x0,int(x0+kx)+1),y0-RSK((np.arange(x0,int(x0+kx)+1)-x0)/dx)*(y0-y1-14)],1).astype(np.int32)
    if len(c)>1:cv2.polylines(v,[c],False,INK,7);cv2.polylines(v,[c],False,(255,246,226),3)
    if len(c)>1 and kx<x1-x0-1:cv2.circle(v,tuple(int(q) for q in c[-1]),7,INK,-1);cv2.circle(v,tuple(int(q) for q in c[-1]),5,(255,226,120),-1)
    for a,e in(((x0,y1-10),(x0,y0)),((x0,y0),(x1+4,y0))):cv2.line(v,a,e,INK,6);cv2.line(v,a,e,(226,216,246),2)
    txt(v,(x0+8,y1-44),'STROKE RISK',VT(32),(255,120,110),'la',(20,8,20));
    for i in range(8):txt(v,(int(x0+(i+.5)*dx),y0+16),str(i+1),VT(32),(255,226,130) if i<2 and q2>0 else (190,180,220),'mm')
    txt(v,(x1,y0+30),'DAYS',VT(32),(190,180,220),'ra')
    if q2>0:
        k=ss(q2,0,.2);e=(b<.16+.10*math.sin(t*8))&(xx>x0+2)&(xx<x0+2*dx*k)&(yy>y1-6)&(yy<y0);v[e]=(255,206,110);X1=int(x0+2*dx*k);cv2.rectangle(v,(x0+1,y1-8),(X1,y0-1),INK,4);cv2.rectangle(v,(x0+1,y1-8),(X1,y0-1),(255,214,110),2)
# ================================================================= scans
SCN=pk('scan');GRY=hx('04060a 0e141c 1e2832 36424e 525f6c 74828e 98a6b0 bccad0 e0eaec ffffff')
def mri(v,t,q,sweep):
    """level cuts, bottom to top. q seconds"""
    v[:]=(5,7,12);k=cl(sweep)*(len(SCN['mri'])-3);i=int(k)+2;a,_=SCN['mri'][min(i,len(SCN['mri'])-1)];h,w=a.shape;z=1.12;W2,H2=int(w*z),int(h*z);b=cv2.resize(a,(W2,H2),interpolation=cv2.INTER_LINEAR);r=np.random.default_rng(int(t*15));b=b*1.12+.014*r.standard_normal(b.shape)*(b>.02);im=ramp(np.clip(b,0,.99),GRY,.55);x0,y0=(VW-W2)//2,66;xa=max(0,-x0);v[y0:y0+H2,max(0,x0):max(0,x0)+min(W2,VW)-0*xa]=im[:,xa:xa+VW]
    yy=int(y0+(t*170)%H2);v[yy:yy+2]=np.clip(v[yy:yy+2].astype(int)+np.array([30,120,120]),0,255);v[max(0,yy-14):yy]=np.clip(v[max(0,yy-14):yy].astype(int)+np.array([4,20,20]),0,255)
    # little side view with the level line
    x,y,s=212,308,.0;m=THB;hh,ww=m.shape;v[y-2:y+hh+2,x-2:x+ww+2]=(24,34,46);v[y:y+hh,x:x+ww]=THI;ly=int(lp(y+hh*.60,y+hh*.12,cl(sweep)));v[ly:ly+2,x-6:x+ww]=(110,250,226)
def _th():
    a=NR['skin']['m'][:760];b=NR['brain']['m'][:760];w,h=46,54;A=cv2.resize(a.astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)>120;Bm=cv2.resize(b.astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)>120;i=np.zeros((h,w,3),np.uint8)+np.uint8([10,14,22]);i[A]=(52,66,84);i[Bm]=(150,164,176);return A,i
THB,THI=_th()
def cta(v,t,q):
    v[:]=(5,7,12);n=len(SCN['cta']);i=int(round((n-1)*(.5+.5*math.sin(q*2.2-1.2))));o=SCN['cta'][i];h,w=o['m'].shape;sk=NR['skin']['m'];g=np.zeros((h,w));a=o['g'];gl=gf(o['m'].astype(np.float32),6)*.30;yy,xx=np.mgrid[0:h,0:w];tis=.13+.05*noise(h,w,14,4) if not hasattr(cta,'n') else cta.n;cta.n=tis;b=np.maximum(np.where(o['m'],a*1.02,0),tis+gl);im=ramp(np.clip(b+.012*np.random.default_rng(int(t*15)).standard_normal(b.shape),0,.99),GRY,.55);z=1.22;A=np.float32([[z,0,VW/2-z*150],[0,z,10]]);v[:]=cv2.warpAffine(im,A,(VW,VH),flags=0,borderValue=(5,7,12));x,y=o['at'];return int(x*z+VW/2-z*150),int(y*z+10)
# ================================================================= heart
HRT=CD['heart']
def irr(t):return .5+.5*math.sin(t*9.1)*math.sin(t*5.3+1)
BTS=[0.];_br=np.random.default_rng(21)
while BTS[-1]<70:BTS.append(BTS[-1]+float(_br.choice([.31,.38,.46,.58,.72])))
def heart(t,go=-1.):
    """upper rooms quiver, lower rooms beat out of time; go = seconds since the clot set off"""
    b=[x for x in BTS if x<=t][-1];q=t-b;v=0 if q<.12 else 1 if q<.24 else 2;im=HRT[v*4+int(t*19)%4].copy()
    LAP=np.array([(244,222),(232,224),(220,240),(214,262),(212,300),(206,338),(196,318),(186,284),(172,262),(158,238),(150,190),(150,130),(172,96),(206,92),(236,112)],float)
    for j in range(20):                                             # slow swirl in the upper room, faster below
        a=t*2.1+j*.9;r=6+16*((j*.37)%1);x,y=218+r*math.cos(a+j),214+r*.8*math.sin(a*1.2+j);M.spr(im,RCS[0][int(j+t*5)%8],x,y)
    for j in range(12):
        u=((t*.55+j/12)%1)*(len(LAP)-4)+3;i=int(u);p=LAP[i]*(1-u%1)+LAP[min(len(LAP)-1,i+1)]*(u%1);M.spr(im,RCS[0][int(j+t*5)%8],p[0]+4*math.sin(j*3),p[1]+3*math.cos(j*2))
    gr=1.
    if go<0:clot(im,246+1.3*math.sin(t*21),216+1.2*math.cos(t*17),46,5,24)
    else:
        u=min(len(LAP)-1.01,(go*7.4)**1.05);i=int(u);p=LAP[i]*(1-u%1)+LAP[i+1]*(u%1);clot(im,p[0],p[1],42,5+int(go*14),24+go*200)
        if go>.05:clot(im,248,217,26,9,10)
    return im
def ecgstrip(v,t,y=66,h=52):
    """uneven beats, no little wave in front, a shivering line"""
    x0,w=12,VW-24;v[y-3:y+h+3,x0-3:x0+w+3]=INK;v[y-2:y+h+2,x0-2:x0+w+2]=(120,96,160);v[y:y+h,x0:x0+w]=(255,238,232);v[y:y+h:8,x0:x0+w]=(250,200,196);v[y:y+h,x0:x0+w:8]=(250,200,196);P=[]
    for i in range(w):
        T=t-(w-i)/w*2.6;b=[a for a in BTS if a<=T];q=T-b[-1] if b else 9;e=.05*math.sin(T*47)+.045*math.sin(T*61+1)+.03*math.sin(T*33);e+=1.*math.exp(-((q-.10)/.013)**2)-.26*math.exp(-((q-.135)/.013)**2)-.10*math.exp(-((q-.07)/.010)**2)+.16*math.exp(-((q-.30)/.045)**2);P.append((x0+i,int(y+h*.68-e*h*.52)))
    P=[np.int32(P)];cv2.polylines(v,P,False,(60,20,60),2)
# ================================================================= medicine that fits
def icon(kind):
    s=np.zeros((74,74,3),np.uint8)
    if kind=='neck':a=FK[8][176:324,116:264];s[:]=cv2.resize(a,(74,74),interpolation=cv2.INTER_AREA)
    else:
        im=HRT[8].copy();clot(im,246,216,46,5,24);a=im[150:290,150:290];s[:]=cv2.resize(a,(74,74),interpolation=cv2.INTER_AREA)
    return s
IC={k:icon(k) for k in('neck','heart')}
def tab(v,x,y,kind,t,q):
    y+=int(round(-26*max(0,1-q/.16)**2));sh=(x+4,y+6)
    if kind=='neck':
        cv2.circle(v,sh,17,(8,6,14),-1)
        for r,c in((17,INK),(15,(210,206,220)),(13,(250,248,244))):cv2.circle(v,(x,y),r,c,-1)
        cv2.line(v,(x-9,y+6),(x+9,y-6),(180,176,196),2);cv2.ellipse(v,(x,y),(11,11),0,190,260,(255,255,255),2)
    else:
        for o_,c1,c2 in((4,(8,6,14),(8,6,14)),(0,(214,54,70),(250,196,90))):
            cv2.line(v,(x-11+o_,y+7+o_),(x+o_,y+o_),INK if not o_ else c1,20);cv2.line(v,(x+o_,y+o_),(x+11+o_,y-7+o_),INK if not o_ else c2,20)
            if not o_:cv2.line(v,(x-11,y+7),(x,y),c1,16);cv2.line(v,(x,y),(x+11,y-7),c2,16);cv2.line(v,(x-13,y+2),(x+7,y-10),(255,236,226),2)
def meds(v,t,t0):
    n=noise(VH,VW,20,7) if not hasattr(meds,'n') else meds.n;meds.n=n;yy=np.arange(VH)[:,None];v[:]=ramp(np.clip(.30+.07*n+.16*(1-yy/VH),0,.99),hx('0c1a22 123038 1a4850 26626a 3a8086'),.9)
    for j,(k,a,b) in enumerate((('neck','ANTIPLATELET','NECK ARTERY'),('heart','ANTICOAGULANT','HEART'))):
        q=t-t0-.04-.42*j;u=ss(q,0,.16)
        if u<=0:continue
        x=int(lp(-280,14,u));y=78+j*142;w,h=242,130;a_,b_=max(0,x),x+w
        if b_<=0:continue
        c=np.zeros((h+6,w+6,3),np.uint8)+np.uint8([10,14,20]);c[2:h+2,2:w+2]=CREAM[60:60+h,10:10+w];c[2:32,2:w+2]=(196,44,60) if j==0 else (112,60,170);txt(c,(12,3),b,VT(32),(255,250,240));c[37:99,20:82]=INK;c[39:97,22:80]=cv2.resize(IC[k],(58,58),interpolation=cv2.INTER_AREA)
        cv2.arrowedLine(c,(98,68),(138,68),(30,22,40),8,tipLength=.42);cv2.arrowedLine(c,(98,68),(137,68),(255,190,70),4,tipLength=.42)
        if q>.12:tab(c,184,67,k,t,q-.12)
        txt(c,(w//2,115),a,VT(32),(30,22,40),'mm');s=c[:,max(0,-x):];e=min(VW,x+w+6);v[y:y+h+6,a_:e]=s[:,:e-a_]
def fri(v,t,t0,x=182,y=66):
    q=ss(t,t0,t0+.16);y=int(lp(-90,y,q))
    if y<-80:return
    w,h=70,72;Y0=max(0,y);v[max(0,y+4):y+h+4,x+4:x+w+4]=(8,6,12);v[max(0,y-2):y+h+2,x-2:x+w+2]=INK;v[Y0:y+h,x:x+w]=(248,244,232);v[Y0:max(0,y+22),x:x+w]=(206,42,56)
    for i in(14,34,54):v[max(0,y-6):max(0,y+7),x+i-2:x+i+3]=INK;v[max(0,y-5):max(0,y+6),x+i-1:x+i+2]=(190,196,210)
    if y>0:txt(v,(x+w//2,y+48),'FRI',VT(48),(30,22,40),'mm')
def today(v,t,t0,n):
    """TODAY and three boxes. n = how many are done (list of times)"""
    y=int(lp(-50,24,ss(t,t0,t0+.14)));x,w,h=12,246,34
    if y<-34:return
    v[max(0,y+3):y+h+3,x+3:x+w+3]=(4,4,8);v[max(0,y-2):y+h+2,x-2:x+w+2]=INK;v[max(0,y):max(0,y+h),x:x+w]=(206,42,56)
    if y<0:return
    txt(v,(x+8,y+2),'TODAY',VT(32),(255,248,236))
    for i in range(3):
        a=x+92+i*52;v[y+5:y+29,a:a+44]=(60,10,24);v[y+7:y+27,a+2:a+42]=(255,246,230) if t>=n[i] else (150,34,48);on=t>=n[i];c_=(40,28,52) if on else (96,20,34);cx,cy=a+13,y+17
        if i==0:cv2.ellipse(v,(cx,cy),(8,7),0,0,360,c_,-1);cv2.line(v,(cx+3,cy+5),(cx+6,cy+9),c_,3);cv2.ellipse(v,(cx-1,cy),(4,3),0,0,250,(255,246,230) if on else (150,34,48),1)
        elif i==1:cv2.line(v,(cx,cy+9),(cx,cy+1),c_,5);cv2.line(v,(cx,cy+1),(cx-6,cy-8),c_,4);cv2.line(v,(cx,cy+1),(cx+6,cy-8),c_,4)
        else:cv2.circle(v,(cx-4,cy-3),5,c_,-1);cv2.circle(v,(cx+4,cy-3),5,c_,-1);cv2.fillPoly(v,[np.int32([(cx-9,cy-1),(cx+9,cy-1),(cx,cy+9)])],c_)
        if on:tick(v,a+31,y+17,t-n[i],(20,150,110),.8)
