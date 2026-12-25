import sys;sys.path[:0]=['/home/claude/px/vid/icecreamhip','/home/claude/px']
from kit import *
C,DUR=cues('icecreamhip',dict(limps=('he limps',0,-.10),points=('and he points',0,-.10),film=('the knee x',0,-.10),perf=('perfect',0,-.02),why=('so why',0,-.10),share=('the hip and',0,-.10),nerv=('share',0,-.04),hurts=('so the hip',0,-.06),blame=('and the knee',1,-.04),bl2=('blame',0,-.10),go=('go up',0,-.10),ball=('theres a ball',0,-.12),neck=('on the neck',0,-.04),plate=('between them',0,-.08),soft=('softer',0,-.06),heavy=('and hes',0,-.08),give=('so it starts',0,-.06),pic=('picture',0,-.10),slide=('sliding',0,-.06),exc=('except',0,-.10),scoop=('the scoop stays',0,-.04),cone=('its the',0,-.04),slips=('slips',0,-.10),every=('every step',0,-.10),loses=('and if',0,-.08),bl=('blood supply',0,-.05),die=('the bone can',0,-.05),norm=('a normal',0,-.12),rest=('so rest',0,-.05),no=('no',0,-.03),bend=('bend his',0,-.12),swing=('if the leg',0,-.05),out=('swings outwards',0,-.02),clue=('thats the clue',0,-.05),xray=('x -ray both',0,-.12) if 0 else ('both hips',0,-.40),two=('two views',0,-.06),until=('and until',0,-.12),foot=('he doesnt',0,-.04),has=('if it has',0,-.12),screw=('a screw',0,-.06),holds=('holds',0,-.04),did=('the knee did',0,-.12),passed=('it passed',0,-.06),loop=('message',0,.12)),tail=1.05)
c=C;D_='/home/claude/px/vid/icecreamhip/';pk=lambda n:pickle.load(open(D_+f'a/{n}.pkl','rb'))
HIP,SCR,XR,CL,WK,EX,WH,GL=[pk(n) for n in('hip','screw','xr','close','walk','exam','wheel','glass')]
def cuff(q):
    """tidy the torn-looking sleeve end on the pointing arm"""
    h,w=q['m'].shape;P=np.array([(136,84),(152,80),(151,93),(147,110),(130,101),(133,92)],np.int32);k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[P],1);yy,xx=np.mgrid[0:h,0:w];y0=q['im'].copy()
    v=.80-.030*np.abs(xx-141+.25*(yy-90))-.012*(yy-84);col=hx('163c9c 1e50be 2c66d6 4682e6 6ea4f2')[np.clip(np.floor(np.clip(v,0,.999)*5+(np.tile(B8+.5,(50,25))[:h,:w]-.5)*.9),0,4).astype(int)];k=k>0
    z=np.zeros((h,w),bool);z[92:114,128:155]=True;b=q['im'].astype(int);rag=z&(b[...,2]>b[...,0]+30)&~k&(yy>100)&(xx>138);q['m']=q['m']&~rag|k;q['im'][k]=col[k];cv2.polylines(q['im'],[P[3:5]],False,(26,10,30),1);cv2.polylines(q['im'],[P[[4,5,0]]],False,(18,44,112),1)
for _k in('p0','p1'):cuff(WK[_k])
CK=['limps','points','film','why','share','ball','pic','exc','every','loses','norm','bend','xray','until','has','did','loop']
TL=(20,150,138);PINK=(224,84,124);INK=(26,10,30);TLB=np.tile(B8+.5,(80,80));dcl=lambda a:np.clip(a,0,255).astype(np.uint8)
def rp(v,p,d=.85):h,w=v.shape;n=len(p);return p[np.clip(np.floor(np.clip(v,0,.999)*n+(TLB[:h,:w]-.5)*d),0,n-1).astype(int)].astype(np.uint8)
def paste(im,q,dx=0,dy=0,al=1.,tint=None):
    x,y=q['o'][0]+int(round(dx)),q['o'][1]+int(round(dy));h,w=q['m'].shape;y0,y1,x0,x1=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w)
    if y1>y0 and x1>x0:
        m=q['m'][y0-y:y1-y,x0-x:x1-x]
        if al<1:m=m&(TLB[y0:y1,x0:x1]<al)
        a=q['im'][y0-y:y1-y,x0-x:x1-x][m];im[y0:y1,x0:x1][m]=a if tint is None else dcl(a*np.array(tint))
    return im
def turn(q,piv,ang,sc=1.,to=None,line=True):
    """rotate a sprite about a canvas point (degrees, clockwise +), put the pivot at `to`"""
    to=piv if to is None else to;h,w=q['m'].shape;ox,oy=q['o'];a=np.radians(ang);A=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])*sc;b=np.array(to)-A@(np.array(piv)-np.array([ox,oy]));M=np.float32(np.c_[A,b]);im=cv2.warpAffine(q['im'],M,(W,H),flags=0);m=cv2.warpAffine(q['m'].astype(np.uint8),M,(W,H),flags=0)>0
    if line:e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(60,18,34);m=m|e
    return dict(im=im,m=m,o=(0,0))
def halo(im,x,y,r,col,a=.5,mask=None):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)),max(0,int(y-r)),min(im.shape[0],int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)*a;w=im[y0:y1,x0:x1];k=TLB[y0:y1,x0:x1]<d
    if mask is not None:k&=mask[y0:y1,x0:x1]
    w[k]=dcl(w[k]*.35+np.array(col)*.65)
def pain(im,x,y,t,s=1.,col=(255,70,54)):
    halo(im,x,y,30*s+3*math.sin(t*8),col,.95)
    for j in range(2):z=(t*1.1+j/2)%1;cv2.circle(im,(int(x),int(y)),int((8+34*z)*s),tuple(int(v*(1-.5*z)) for v in col),1)
def arrow(v,x,y,a,s=1.,col=(255,226,96)):
    e,n=np.array([math.cos(a),math.sin(a)]),np.array([-math.sin(a),math.cos(a)]);P=[e*13*s,e*2*s+n*9*s,e*2*s+n*4*s,-e*12*s+n*4*s,-e*12*s-n*4*s,e*2*s-n*4*s,e*2*s-n*9*s];P=np.round(np.array(P)+[x,y]).astype(np.int32);cv2.polylines(v,[P],True,INK,4);cv2.fillPoly(v,[P],col)
def arcarrow(v,P,k,col=(255,226,96)):
    n=max(2,int(len(P)*k));Q=np.round(P[:n]).astype(np.int32);cv2.polylines(v,[Q],False,INK,9);cv2.polylines(v,[Q],False,col,5);a=math.atan2(*(P[n-1]-P[max(0,n-4)])[::-1]);arrow(v,P[n-1][0],P[n-1][1],a,1.15,col)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    k=ss(q,0,.16)*(1+.25*math.exp(-q*9));P=[(x+int(a*s*k),y+int(b*s*k)) for a,b in((-13,0),(-4,10),(15,-13))]
    for w,cc in((10,(10,30,24)),(6,(40,200,120)),(2,(190,255,214))):cv2.polylines(v,[np.array(P,np.int32)],False,cc,w)
def gauge(v,t,t0,val,stop=False,y=28):
    """SLIP score: eight notches"""
    if t<t0:return
    y=int(lp(-46,y,ss(t,t0,t0+.16)));x,w,h=20,230,34
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,4,12);v[y:y+h,x:x+w]=(30,14,44);v[y:y+2,x:x+w]=(70,220,170) if stop else (240,96,132);txt(v,(x+9,y+18),'SLIP',VT(32),(250,232,226),'lm');n=8;w_=10 if stop else 17
    for i in range(n):
        a=x+(66 if stop else 72)+i*(w_+2);on=i<round(val*n);z=hx('ffd27a ffc068 ffab5c ff9456 ff7c54 fb6456 ee4c58 dc3458')[i].astype(int);v[y+9:y+26,a:a+w_]=tuple(z) if on else (62,40,78)
        if on:v[y+9:y+11,a:a+w_]=tuple(np.minimum(255,z+60))
    if stop:txt(v,(x+w-8,y+18),'HELD',VT(32),(110,240,180),'rm')
# ---------------------------------------------------------------- places
def promenade(w=900):
    Y,X=np.mgrid[0:H,0:w].astype(float);nz=noise(H,w,30,3);n2=noise(H,w,5,5);T_=np.tile(B8+.5,(66,114))[:H,:w];f=lambda v,p,d=.85:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(T_-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
    im=f(.92-.80*(1-Y/250)+.0*nz,hx('2a8ec8 48a6d6 6cbee2 94d4ea bce6ee e0f2ea fbf4dc'));cl_=np.clip((nz*.6+.55-np.abs(Y-120)/120)*1.6,0,1);k=(Y<240)&(cl_>.52+.25*T_);im[k]=f(.45+.5*cl_-.3*(Y-90)/120,hx('d8e4f0 ecf0f4 fbf8f2 ffffff'))[k]
    k=(Y>=250)&(Y<345);im[k]=f(.80-(Y-250)/125+.14*np.sin(Y*1.25+3*n2)*(.4+.6*(nz>0))+.05*n2,hx('0a5a7c 0e7290 1a8ea4 34aab2 62c6c4 9ce0d6'))[k];im[249:251]=(236,248,240)
    for sx in(140,520,770):                      # sails
        cv2.fillPoly(im,[np.array([(sx,208),(sx,250),(sx-22,250)])],(255,250,238));cv2.fillPoly(im,[np.array([(sx+3,214),(sx+3,250),(sx+20,250)])],(248,170,150));cv2.fillPoly(im,[np.array([(sx-24,251),(sx+22,251),(sx+15,258),(sx-17,258)])],(150,60,70))
    k=Y>=372;pers=(Y-372)/148;u=(X-150)/(30+36*pers);r_=np.floor(np.sqrt(np.clip(Y-372,0,999))*1.05);ch=(np.floor(u+.5*r_)+0)%2;im[k]=f(.60+.10*n2-.14*ch+.1*pers,hx('b88a72 d0a486 e2bc9a f0d2b2 f9e6ca fff4e0'))[k];e=k&((np.abs((u+.5*r_)%1)<.03)|(np.abs(np.diff(r_,axis=0,prepend=r_[:1]))>0));im[e]=(172,122,104)
    # white balustrade
    def bar(y0,y1):s=slice(y0,y1);im[s]=f(1.05-.55*(Y[s]-y0)/(y1-y0),hx('9aa6c0 c2cbdc e2e7ef f8f8f6 ffffff'))[:, :] if False else rp(np.repeat((1.0-.55*(np.arange(y1-y0)/(y1-y0)))[:,None],w,1)[:, :600],hx('9aa6c0 c2cbdc e2e7ef f8f8f6 ffffff'))[:, np.arange(w)%600]
    for x0 in range(0,w,26):
        yy=np.arange(306,366);pr=5+3.2*np.sin((yy-306)/60*math.pi*1.0)**2+1.6*np.cos((yy-306)/60*math.pi*4)
        for y,h_ in zip(yy,pr):a,b=int(x0+13-h_),int(x0+13+h_);a_=np.arange(max(0,a),min(w,b));im[y,a_]=hx('8e9ab8 b4bed4 dbe1ec f6f7f6 ffffff')[np.clip((4.6-3.6*(a_-a)/(b-a)).astype(int),0,4)]
    bar(294,308);bar(362,376);im[293]=im[376]=(96,104,136);im[308]=(120,130,160)
    # ice cream kiosk
    for kx in(560,):
        k=(X>kx)&(X<kx+190)&(Y>150)&(Y<392);im[k]=f(.62+.05*nz-.10*(X-kx)/190,hx('a86a7c cc8a98 e8aab2 f6c6c8 fde0de'))[k];k=(X>kx+22)&(X<kx+168)&(Y>200)&(Y<288);im[k]=f(.30+.25*nz+.2*(Y-200)/88,hx('24303e 36505c 4e7478 72989a'))[k];k=(X>kx+14)&(X<kx+176)&(Y>286)&(Y<300);im[k]=(250,240,220);im[300:302,kx+14:kx+176]=(130,80,90)
        for i in range(6):
            q=dict(CL['cone']);x=kx+44+i*21;cv2.fillPoly(im,[np.array([(x-6,262),(x+6,262),(x,285)])],(222,164,84));cv2.circle(im,(x,256),8,[(244,150,170),(250,232,190),(160,214,170)][i%3],-1);cv2.circle(im,(x-2,253),2,(255,255,255),-1)
        for i in range(11):
            x=kx-10+i*19;cc=(252,244,230) if i%2 else (90,190,160);cv2.fillPoly(im,[np.array([(x+6,150),(x+25-6*0,150),(x+22,196),(x+3,196)])],cc);cv2.circle(im,(x+12,196),9,cc,-1);cv2.ellipse(im,(x+12,196),(9,9),0,0,180,(120,80,90),1)
        im[148:151,kx-6:kx+200]=(96,60,76)
    return im
PROM=promenade()
def seabk():
    """soft close background: out of focus sea, awning, light"""
    v=.55+.25*noise(H,W,46,8)+.10*noise(H,W,14,9);im=rp(v*.7+.30*(1-Y_/H),hx('1c86a6 38a4b8 66c2c8 98dad2 c8ece0 f2f8ea'))
    k=Y_>372+6*noise(H,W,40,2);im[k]=rp(.55+.2*noise(H,W,30,4)-.2*(Y_-372)/150,hx('b88a72 d6ac8e ecccaa fbe8cc'))[k];r=np.random.default_rng(6)
    for i in range(26):x,y,R=r.uniform(0,W),r.uniform(20,360),r.uniform(6,19);kk=(np.hypot(X_-x,Y_-y)<R)&(TLB[:H,:W]<.42);im[kk]=dcl(im[kk]*.4+np.array([255,252,236])*.6)
    return im
SEA=seabk()
def berry(pal,s,glow,str_=.13):
    f=np.sin((X_*.45+Y_*.16+10*noise(H,W,60,s))*.55)*.5+.5;v=.20+.20*noise(H,W,34,s+1)+str_*f*(.5+.5*noise(H,W,12,s+2));v+=.42*np.exp(-(((X_-glow[0])**2+(Y_-glow[1])**2)/(2*glow[2]**2)));return rp(np.clip(v,0,.98),hx(pal))
BKH=berry('10081e 1c0e30 2c1644 42215c 5c3072 7a4488',11,(120,190,110));BKN=berry('050618 0a0c28 101440 181e58 222c70',21,(150,220,120),.05)
VAN=rp(.62+.22*noise(H,W,60,31)-.25*np.hypot(X_-140,Y_-230)/330,hx('3a9a88 58b49e 80ccb4 aae0c8 d0f0dc ecfaec'))
for i in range(-20,40):
    k=(np.abs(((X_+Y_*.55)%64)-32)<16);break
VAN[k]=dcl(VAN[k]*.90)
# ---------------------------------------------------------------- hip
F=HIP['f'];K=HIP['K']
def hip(t,k,ball=0.,plate=0.,neck=0.,fr=None,dead=0.,flow=None,bg=None):
    q=F[int(round(cl(k)*10))] if fr is None else fr;im=(BKH if bg is None else bg).copy();m,p=q['m'],q['pid'];sh=np.roll(np.roll(m,9,1),12,0)&~m;im[sh]=(im[sh]*.5).astype(np.uint8);a=q['im'].copy()
    if dead>0:
        kk=(p==0)&(TLB[:H,:W]<dead);g=(a@np.array([.3,.59,.11]))[...,None];a[kk]=dcl(g*np.array([.50,.46,.60])+[6,2,14])[kk]
    for on,i,col in((ball,0,(255,170,190)),(plate,1,(150,255,246)),(neck,2,(255,214,120))):
        if on>0:
            kk=p==i
            if i==2:kk=kk&(np.hypot(X_-q['nb'][0],Y_-q['nb'][1])<78)
            u=.30*on*(.8+.2*math.sin(t*6));a[kk]=dcl(a[kk]*(1-u)+np.array(col)*u)
            e=(cv2.dilate(kk.astype(np.uint8),np.ones((3,3)))>0)&~kk
            if i<2 and on>.5:a[e&m]=col
    if flow is not None and (p==4).any():
        kk=p==4;s=(q['P'].astype(float)-PCN)@AXN;w=np.exp(-((((s*60-t*2.2)%1)-.5)/.16)**2);w=w*flow;a[kk]=dcl(a[kk]*(.36+.64*flow)+np.array([255,190,150])*(.55*w[...,None]))[kk] if 0 else dcl(a*(.34+.66*flow)+np.array([255,190,150])*(.55*w[...,None]))[kk]
        if flow<.5:b=kk;a[b]=dcl(a[b]*.8+np.array([20,14,40])*.4)
    im[m]=a[m];r=np.random.default_rng(3)
    for i in range(18):
        x=(r.uniform(0,W)+t*r.uniform(-7,7))%W;y=(r.uniform(0,H)-t*r.uniform(5,16))%H
        if not m[int(y),int(x)]:im[int(y):int(y)+2,int(x):int(x)+2]=(176,120,190)
    return im,q
PCN=np.array([.0951,.0291,-.0061])-np.array([-.7775,.5970,.1976])*.0255*.42;AXN=np.array([-.7775,.5970,.1976])
def cam(t,L):return keys(t,L)
LBX=None
def lightbox(films,pal='101624 18202f 222d3f'):
    im=rp(.4+.3*noise(H,W,30,41),hx(pal))
    for (x,y,a) in films:
        h,w=a.shape[:2];im[y-9:y+h+9,x-9:x+w+9]=(20,26,38);im[y-7:y+h+7,x-7:x+w+7]=(176,190,204);im[y-6:y+h+6,x-6:x+w+6]=(226,236,240);im[y:y+h,x:x+w]=a
        for cx in(x+w//4,x+3*w//4):im[y-13:y-1,cx-9:cx+9]=(60,70,90);im[y-12:y-9,cx-8:cx+8]=(150,162,180)
    return im
KF=XR['knee'][70:450,52:248];KBOX=lightbox([(52,72,KF)])
APF=XR['ap'][110:380];FRF=XR['frog'][110:380]
# ---------------------------------------------------------------- scenes
RIM=np.array(CL['rim']);PV=RIM+[0,8]
def s_close(t,q,mode='tip',dy=0):
    """q seconds since the scoop started to tip; hand holds the cone"""
    im=SEA.copy();wb=1.2*math.sin(t*3.1);paste(im,CL['hand'],wb,dy)
    if q is None:paste(im,CL['scoop'],wb,dy);return im
    if q<0:paste(im,CL['scoop'],wb,dy);return im
    a=min(1,q/.42);ang=34*a*a+(q>.42)*(q-.42)*230;x=62*a*a+(q>.42)*(q-.42)*95;y=16*a*a+(q>.42)*(150*(q-.42)+980*(q-.42)**2)
    if y<460:s=turn(CL['scoop'],PV-[0,40],ang,1.,PV-[0,40]+[x,y]);paste(im,s,wb,dy)
    r=np.random.default_rng(2)
    for i in range(16):
        z=q-r.uniform(.15,.55)
        if z>0:px=RIM[0]+r.uniform(20,72)+r.uniform(10,90)*z;py=RIM[1]-8+r.uniform(-60,40)*z+520*z*z;cv2.circle(im,(int(px),int(py)),int(r.uniform(2,5)),[(232,108,140),(250,170,188),(255,206,214)][i%3],-1)
    return im
def scroll(off,shake_=0):o=int(off)%600;return PROM[:,o:o+W].copy()
def s_walk(t,t0,adv=0.):
    q=t-t0;im=scroll(285+q*70);f=WK['f'][int((q*1.45+.05)*8)%8];s=np.zeros((H,W),bool);ft=f['foot'];cy=474
    kk=((X_-150)/62)**2+((Y_-cy)/9)**2<1;im[kk]=dcl(im[kk]*.62);paste(im,f);pain(im,*f['kn'],t,.72);return im
def s_point(t):
    im=scroll(285+70*(c['points']-c['limps']));kk=((X_-155)/62)**2+((Y_-474)/9)**2<1;im[kk]=dcl(im[kk]*.62);q=WK['p1'] if .72<(t-c['points'])<.84 else WK['p0'];paste(im,q,0,math.sin(t*4)*.8);pain(im,*q['kn'],t,1.15);return im
def nerve(im,G,t,on=1.,pulse=None,rev=False):
    for P in(G['fem'],G['obt']):
        P=np.asarray(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(d[-1]);s=np.arange(n);Q=np.stack([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])],1);Q=np.stack([np.convolve(np.pad(Q[:,i],9,'edge'),np.ones(19)/19,'valid') for i in(0,1)],1);m=max(2,int(n*on));p_=[np.round(Q[:m]).astype(np.int32)]
        cv2.polylines(im,p_,False,(50,24,20),6);cv2.polylines(im,p_,False,(206,146,40),4);cv2.polylines(im,p_,False,(255,226,120),1)
        if pulse is not None:
            i0=n*.22
            for j in range(3):
                z=((t*1.15+j/3)%1) if pulse=='loop' else pulse-j*.06
                if 0<z<1:i=int(np.clip(i0+(n-1-i0)*z,0,n-1));x,y=Q[i];halo(im,x,y,15,(255,240,150),.95);cv2.circle(im,(int(x),int(y)),4,(255,255,230),-1)
def s_glass(t,which,on=1.,pulse=None,hp=0.,kn=0.):
    G=GL[which];im=BKN.copy();r=np.random.default_rng(9)
    for i in range(30):x=(r.uniform(0,W)+t*r.uniform(-5,5))%W;y=(r.uniform(0,H)-t*r.uniform(4,12))%H;im[int(y),int(x)]=(110,140,220)
    paste(im,G['g']);paste(im,G['b'])
    if on>0:nerve(im,G,t,on,pulse)
    s=1.15 if which=='n' else .7
    if hp>0:pain(im,*G['hip'],t,s*hp)
    if kn>0:pain(im,*G['knee'],t,s*kn)
    return im
AX2=np.array(F[0]['ax']);HC2=np.array(F[0]['hc']);PC2=np.array(F[0]['pc']);ANG=math.degrees(math.atan2(AX2[1],AX2[0]))-90
def tilted(k,sc=1.0,at=None):
    """scoop, cone and bowl turned to lie exactly as the ball and neck do"""
    at=PC2 if at is None else np.array(at);u=AX2/np.linalg.norm(AX2);pl=np.array([-u[1],u[0]]);pl=pl if pl[1]<0 else -pl;off=pl*60*k*sc+u*5*k
    return turn(CL['cone'],PV,ANG,sc,at+off),turn(CL['scoop'],PV,ANG,sc,at),turn(CL['bowl'],np.array(CL['rim0'])+[0,8],ANG+41,sc,at)
def s_bowl(t,k):
    im=VAN.copy();cn,sc,bw=tilted(k,1.0,(128,232));
    for s in(bw,cn,sc):
        m=np.roll(np.roll(s['m'],10,1),13,0);im[m]=dcl(im[m]*.80)
    paste(im,bw);paste(im,cn);paste(im,sc);r=np.random.default_rng(5)
    if k>.05:
        for i in range(12):
            z=(t*1.1+i*.31)%1;x,y=168+r.uniform(-20,42),238+r.uniform(-6,40);cv2.circle(im,(int(x+6*z),int(y+150*z*z)),int(3*(1-z)+1),[(226,170,90),(244,150,172)][i%2],-1)
    return im
def s_exam(t):
    a=ss(t,c['bend']+.12,c['bend']+.80);s=ss(t,c['out']-.02,c['out']+.52);fr=EX['f'];best=min(fr,key=lambda f:abs(f['k'][0]-a)*1.+abs(f['k'][1]-s));im=EX['bg'].copy();kk=((X_-best['b']['kn'][0]*0-150)/70)**2+((Y_-300)/150)**2<1
    b,w=best['b'],best['w'];paste(im,b,0,math.sin(t*3)*.0);o=dict(im=w['im'],m=w['m'],o=w['o'])
    # put the arms behind the leg where the leg is nearer
    m=w['m'].copy();zz=np.full((H,W),-99.);y,x=b['o'];zb=np.where(b['m'],b['z'],-99.);zz[b['o'][1]:b['o'][1]+zb.shape[0],b['o'][0]:b['o'][0]+zb.shape[1]]=zb;m&=w['z']>zz[w['o'][1]:w['o'][1]+m.shape[0],w['o'][0]:w['o'][0]+m.shape[1]];sh=np.zeros((H,W),bool);dx=int(16*s);paste(im,dict(im=w['im'],m=m,o=w['o']),dx,0);return im,best,s
def s_wheel(t):
    im=WH['bg'].copy();kk=((X_-155)/118)**2+((Y_-428)/14)**2<1;im[kk]=dcl(im[kk]*.66);q=t-c['until'];d=lp(26,0,ss(q,0,1.0));i=int(d/2.2)%3 if q<1.0 else 0;s=WH['b0'] if 1.32<q<1.44 else WH['w%d'%i];paste(im,s,d,0);return im,s,d
def s_screw(t,k):
    b=SCR['b'];im=BKH.copy();a=b['im'].astype(float);m=b['m'];kk=m&((b['pid']==0)|(b['pid']==2)|(b['pid']==1));a[kk]=a[kk]*.80+np.array([4,14,26]);im[m]=dcl(a)[m];u=np.array(SCR['T'])-np.array(SCR['E']);u/=np.linalg.norm(u);d=(1-k)*150;q=SCR['s'];dx,dy=-u*d;s=dict(im=q['im'],m=q['m'],o=(0,0));sh=np.roll(np.roll(q['m'],4,0),3,1);paste(im,s,dx,dy)
    e=(cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0)&~q['m'];paste(im,dict(im=np.full((H,W,3),(16,10,30),np.uint8),m=e,o=(0,0)),dx,dy);return im
def filmline(v,P,Q,k,col):
    P,Q=np.array(P,float),np.array(Q,float);e=P+(Q-P)*cl(k)
    if k>0:cv2.line(v,tuple(P.astype(int)),tuple(e.astype(int)),(10,14,24),5);cv2.line(v,tuple(P.astype(int)),tuple(e.astype(int)),col,2)
def twofilms(t):
    q=t-c['xray'];im=rp(.4+.3*noise_l,hx('101624 18202f 222d3f'));y1=int(lp(lp(-300,182,ss(q,0,.22)),94,ss(t,c['two']-.05,c['two']+.18)));y2=int(lp(540,266,ss(t,c['two'],c['two']+.22)))
    for y,a in((y1,APF[55:210]),(y2,FRF[55:210])):
        h=a.shape[0];Y0,Y1=max(0,y),min(H,y+h)
        for g,cc in((8,(20,26,38)),(5,(222,232,238))):im[max(0,y-g):max(0,min(H,y+h+g)),22-g:278+g]=cc
        if Y1>Y0:im[Y0:Y1,22:278]=a[Y0-y:Y1-y,22:278]
    return im,y1,y2
noise_l=noise(H,W,30,41)
# ---------------------------------------------------------------- the film
def frame(t):
    U=lambda a,b:ss(t,a,b)
    if t<c['limps']:
        im=s_close(t,t-.16);v,p=view(im,*cam(t,[(0,(150,262,1.14)),(c['limps'],(160,270,1.20))]));LB(v,t,.03,c['limps'],"HE'S 13",'',None,TL,30)
    elif t<c['points']:
        im=s_walk(t,c['limps']);v,p=view(im,*cam(t,[(c['limps'],(150,236,1.12)),(c['points'],(152,240,1.18))]));LB(v,t,c['limps']+.02,c['points'],'HE LIMPS','',None,PINK,24)
    elif t<c['film']:
        im=s_point(t);k=WK['p0']['kn'];v,p=view(im,*cam(t,[(c['points'],(158,258,1.14)),(c['points']+.5,(164,272,1.20)),(c['film'],(168,276,1.25))]));LB(v,t,c['points']+.02,c['film'],'HE POINTS AT','HIS KNEE',None,RED,366)
    elif t<c['why']:
        im=KBOX.copy();q=t-c['film'];y=72+int((q*330)%380)
        if q<1.1:im[y:y+2,52:248]=(140,240,236);kk=(np.abs(Y_-y)<14)&(X_>52)&(X_<248)&(TLB[:H,:W]<.22);im[kk]=(90,190,200)
        v,p=view(im,*cam(t,[(c['film'],(150,250,1.12)),(c['why'],(148,232,1.34))]));LB(v,t,c['film']+.03,c['why'],'THE KNEE X-RAY','IS PERFECT',None,TL,366);tick(v,218,70,t-c['perf'],1.5)
    elif t<c['share']:
        k=U(c['why']+.10,c['why']+.5);im=s_glass(t,'w',0,None,k,0);v,p=view(im,*cam(t,[(c['why'],(150,262,1.12)),(c['why']+.5,(152,262,1.16)),(c['share'],(160,262,1.62))]));LB(v,t,c['why']+.02,c['share'],'SO WHY IS HIS HIP','THE EMERGENCY?',None,RED,30)
    elif t<c['ball']:
        G=GL['n'];pl=None
        if t>c['hurts']:pl='loop'
        im=s_glass(t,'n',U(c['share'],c['nerv']+.5),pl,U(c['hurts'],c['hurts']+.25)*(1 if t<c['go'] else 1),U(c['blame']+.1,c['bl2']+.1)*(t<c['go']+.3))
        hx_,kn=G['hip'],G['knee'];v,p=view(im,*cam(t,[(c['share'],(150,240,1.12)),(c['hurts'],(176,226,1.24)),(c['blame'],(176,226,1.24)),(c['blame']+.45,(kn[0]-4,kn[1]-30,1.62)),(c['go'],(kn[0]-4,kn[1]-26,1.70)),(c['go']+.62,(hx_[0]-6,hx_[1]+20,2.1)),(c['ball'],(hx_[0]-4,hx_[1]+6,2.9))]))
        LB(v,t,c['share']+.03,c['hurts']-.03,'HIP AND KNEE','SHARE NERVES',None,GOLD,366);LB(v,t,c['hurts'],c['blame']-.03,'THE HIP HURTS','',None,RED,366);LB(v,t,c['blame'],c['go']-.03,'THE KNEE','GETS THE BLAME',None,GOLD,366);LB(v,t,c['go'],c['ball'],'GO UP','TO THE HIP',None,TL,366)
    elif t<c['pic']:
        g=c['give'];k=0 if t<g+.35 else .10+.10*(t>g+.75);w=t>c['heavy'];q0=F[0]
        im,q=hip(t,k,ball=U(c['ball']+.05,c['ball']+.3)*(t<c['neck']+.05),neck=U(c['neck'],c['neck']+.25)*(t<c['plate']),plate=U(c['plate']+.1,c['plate']+.5))
        dy=2.2*max(0,math.sin((t-c['heavy'])*5.2)) if w else 0;sh=shake(t-g-.35,5) if t>g+.35 else (0,0);v,p=view(im,*[a+b for a,b in zip(cam(t,[(c['ball'],(138,214,1.12)),(c['neck'],(146,214,1.16)),(c['plate'],(146,214,1.2)),(c['soft'],(140,214,1.95)),(c['heavy'],(140,214,1.95)),(c['heavy']+.5,(134,196,1.16)),(g,(134,196,1.18)),(c['pic'],(142,210,1.55))]),(sh[0],sh[1]+dy,0))])
        if w and t<g+.2:
            for x in(78,122,166):arrow(v,p(x,0)[0],112+int(16*((t*1.6+x*.01)%1)),math.pi/2,1.5,(255,186,90))
        gauge(v,t,g+.12,(1/8 if t>g+.35 else 0)+(1/8 if t>g+.75 else 0))
        LB(v,t,c['ball']+.04,c['neck']-.02,'A BALL','',p(q0['hc'][0]-10,q0['hc'][1]-16),PINK,366);LB(v,t,c['neck'],c['plate']-.03,'ON THE NECK OF','THE THIGH BONE',p(*q0['nb']),GOLD,366);LB(v,t,c['plate'],c['soft']-.03,'BETWEEN THEM:','A GROWTH PLATE',p(*q0['pc']),TL,366);LB(v,t,c['soft'],c['heavy']-.03,'SOFTER','THAN BONE',p(*q0['pc']),TL,366);LB(v,t,c['heavy'],g-.03,'CARRYING','A LOT OF WEIGHT',None,GOLD,366);LB(v,t,g,c['pic'],'IT STARTS','TO GIVE',None,RED,366)
    elif t<c['exc']:
        s=c['slide'];im=SEA.copy();q=ss(t,s,c['exc']+.1);j=1.4*math.sin(t*2.7);paste(im,CL['hand'],j,0);sc=turn(CL['scoop'],PV-[0,30],46*q**1.4,1.,PV-[0,30]+[80*q**1.3,46*q**2.2]) if q>0 else CL['scoop'];paste(im,sc,j,0);r=np.random.default_rng(4)
        for i in range(8):
            z=(t*.9+i*.37)%1
            if q>.1:cv2.circle(im,(int(RIM[0]+30+r.uniform(0,40)+j),int(RIM[1]+4+260*z*z)),3,(240,130,156),-1)
        v,p=view(im,*cam(t,[(c['pic'],(150,262,1.12)),(s,(150,232,1.28)),(c['exc'],(166,232,1.36))]));LB(v,t,c['pic']+.03,s-.02,'PICTURE A SCOOP','OF ICE CREAM',None,PINK,366);LB(v,t,s,c['exc'],'SLIDING OFF','ITS CONE',None,PINK,366)
    elif t<c['every']:
        k=ss(t,c['slips']-.04,c['slips']+.34);im=s_bowl(t,k);sh=shake(t-c['slips'],4) if t>c['slips'] else (0,0);v,p=view(im,*[a+b for a,b in zip(cam(t,[(c['exc'],(146,240,1.12)),(c['scoop'],(138,226,1.22)),(c['cone'],(150,236,1.26)),(c['every'],(158,236,1.34))]),(*sh,0))])
        if c['scoop']+.1<t<c['cone']:x,y=p(128-AX2[0]*0-26,232-34);cv2.circle(v,(x,y),int(66+4*math.sin(t*9)),(255,255,255),2)
        if t>c['slips']:arrow(v,p(222,0)[0],p(0,200)[1],-math.pi*.30,1.5)
        LB(v,t,c['exc']+.02,c['scoop']-.02,'EXCEPT HERE','',None,TL,366);LB(v,t,c['scoop'],c['cone']-.02,'THE SCOOP','STAYS PUT',None,PINK,366);LB(v,t,c['cone'],c['every'],"IT'S THE CONE",'THAT SLIPS',None,GOLD,366)
    elif t<c['loses']:
        T0=c['every'];st=[T0+.24,T0+.62,T0+1.0];n=sum(t>s for s in st);ks=[.2,.35,.5,.6];lk=ks[n]
        im,q=hip(t,lk,plate=.6);last=max([0]+[s for s in st if t>s]);sh=shake(t-last,7) if last else (0,0);g=ss(t,T0+.10,T0+.5)
        if g<1:
            cn,sc,bw=tilted(.45,.80);al=.95*(1-g);paste(im,cn,0,0,al);paste(im,sc,0,0,al)
        v,p=view(im,*[a+b for a,b in zip(cam(t,[(T0,(150,196,1.18)),(c['loses'],(156,206,1.4))]),(*sh,0))])
        # his steps, in a round window
        w=scroll(285+(t-T0)*60);i=int(((t-T0-.24)/.38*4+1))%8;paste(w,WK['f'][i]);wx,wy,R=212,122,48;yy,xx=np.mgrid[0:VH,0:VW];m=np.hypot(xx-wx,yy-wy)<R;sx=np.clip((158+(xx-wx)*1.5).astype(int),0,W-1);sy=np.clip((420+(yy-wy)*1.5).astype(int),0,H-1);v[np.hypot(xx-wx,yy-wy)<R+4]=INK;v[np.hypot(xx-wx,yy-wy)<R+3]=(255,226,150);v[m]=w[sy,sx][m]
        gauge(v,t,0,(2+n)/8);LB(v,t,T0+.02,c['loses'],'EVERY STEP','PUSHES IT FURTHER',None,RED,366)
    elif t<c['norm']:
        fl=1-.92*U(c['bl'],c['bl']+.55);d=U(c['die']-.05,c['die']+.55);im,q=hip(t,.6,fr=HIP['v'][0],flow=fl,dead=d);v,p=view(im,*cam(t,[(c['loses'],(150,206,1.26)),(c['bl'],(140,204,1.62)),(c['norm'],(128,204,1.80))]));gauge(v,t,0,5/8);LB(v,t,c['loses']+.02,c['die']-.03,'IF IT LOSES','ITS BLOOD SUPPLY',None,RED,366);LB(v,t,c['die'],c['norm'],'THE BONE','CAN DIE',p(*q['hc']),(120,110,150),366)
    elif t<c['bend']:
        im=KBOX.copy();v,p=view(im,*cam(t,[(c['norm'],(150,262,1.12)),(c['bend'],(150,256,1.22))]));LB(v,t,c['norm']+.02,c['rest']-.02,'NORMAL KNEE FILM','',None,TL,366)
        if t>=c['rest']:
            b=card(v,t-c['rest'],'SO REST','AND PHYSIO?',190)
            if t>c['no']:cross(v,t-c['no'],*b)
        LB(v,t,c['no']+.02,c['bend'],'NO','',None,RED,366)
    elif t<c['xray']:
        im,f,s=s_exam(t);kn=f['b']['kn'];v,p=view(im,*cam(t,[(c['bend'],(136,262,1.14)),(c['swing'],(150,262,1.22)),(c['out'],(158,256,1.36)),(c['xray'],(164,252,1.48))]))
        if t>c['out']+.05:
            k0=EX['f'][4]['b']['kn'];a=np.linspace(0,1,20)[:,None];P0_=np.array(p(k0[0]+16,k0[1]-14),float);P1_=np.array(p(EX['f'][-1]['b']['kn'][0]+34,EX['f'][-1]['b']['kn'][1]+14),float);md=(P0_+P1_)/2+[16,-20];arcarrow(v,(1-a)**2*P0_+2*a*(1-a)*md+a*a*P1_,ss(t,c['out']+.05,c['out']+.5))
        LB(v,t,c['bend']+.02,c['swing']-.03,'BEND HIS HIP','',None,TL,366);LB(v,t,c['swing'],c['clue']-.03,'LEG SWINGS OUT','BY ITSELF?',None,GOLD,366);LB(v,t,c['clue'],c['xray'],"THAT'S",'THE CLUE',None,RED,366)
    elif t<c['until']:
        im,y1,y2=twofilms(t);o=y1-165                 # canvas y of film pixel row 0
        f=lambda x,y:(x,y+o);filmline(im,f(28,251.3),f(86,224.6),ss(t,c['xray']+.42,c['xray']+.70),(90,240,170));filmline(im,f(277,239.6),f(226,217.2),ss(t,c['xray']+.62,c['xray']+.92),(255,96,96))
        v,p=view(im,*cam(t,[(c['xray'],(150,250,1.0)),(c['until'],(150,246,1.0))]));LB(v,t,c['xray']+.02,c['two']-.02,'X-RAY','BOTH HIPS',None,TL,24);LB(v,t,c['two'],c['until'],'TWO VIEWS','',None,TL,24)
    elif t<c['has']:
        im,s,d=s_wheel(t);an=s['an'];v,p=view(im,*cam(t,[(c['until'],(152,240,1.13)),(c['foot'],(146,254,1.18)),(c['has'],(142,284,1.24))]))
        if t>c['foot']+.2:x,y=p(an[0]+d-2,an[1]+6);cv2.circle(v,(x,y),int(26+2*math.sin(t*8)),INK,5);cv2.circle(v,(x,y),int(26+2*math.sin(t*8)),(110,240,180),3)
        LB(v,t,c['until']+.02,c['foot']-.03,'UNTIL YOU KNOW','',None,TL,24);LB(v,t,c['foot'],c['has'],'NO WEIGHT','ON THAT FOOT',None,RED,366)
    elif t<c['did']:
        if t<c['screw']:im,q=hip(t,.8,plate=.8)
        else:im=s_screw(t,ss(t,c['screw'],c['holds']+.12))
        h_=t>c['holds']+.12;sh=shake(t-c['holds']-.12,5) if h_ else (0,0);v,p=view(im,*[a+b for a,b in zip(cam(t,[(c['has'],(150,206,1.2)),(c['screw'],(156,214,1.26)),(c['did'],(140,214,1.5))]),(*sh,0))]);gauge(v,t,0,6/8,h_);LB(v,t,c['has']+.02,c['screw']-.03,'IF IT HAS SLIPPED','',None,GOLD,366);LB(v,t,c['screw'],c['did'],'A SCREW HOLDS IT','WHERE IT IS',None,TL,366)
    elif t<c['loop']:
        G=GL['n'];im=s_glass(t,'n',1,'loop',1 if t>c['passed']-.1 else 0,1 if t<c['passed'] else .5);v,p=view(im,*cam(t,[(c['did'],(G['knee'][0]-6,G['knee'][1]-24,1.6)),(c['passed'],(G['knee'][0]-6,G['knee'][1]-30,1.5)),(c['loop'],(170,236,1.16))]));LB(v,t,c['did']+.02,c['passed']-.03,'THE KNEE','DID ITS JOB',None,GOLD,366);LB(v,t,c['passed'],c['loop'],'IT PASSED ON','THE MESSAGE',None,GOLD,366)
    else:
        q=t-c['loop'];d=-330*(1-cl(q/.26)**2) if q<.26 else -5*math.exp(-(q-.26)*12)*abs(math.sin((q-.26)*26));im=SEA.copy();j=1.2*math.sin((t-DUR)*3.1);dy=3*math.exp(-(q-.26)*9)*math.sin((q-.26)*40) if q>.26 else 0;paste(im,CL['hand'],j,dy);paste(im,CL['scoop'],j,d+dy);v,p=view(im,*cam(t,[(c['loop'],(150,250,1.2)),(DUR-.03,(150,262,1.14))]));LB(v,t,c['loop']+.0,DUR-.06,'KNEE PAIN?','CHECK THE HIP',None,PINK,366)
    return cuts(v,t,C,CK)
if __name__=='__main__':main('icecreamhip',frame,DUR,sys.argv)
