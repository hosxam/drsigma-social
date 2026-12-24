import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,math
D='/home/claude/px/vid/horsetail/';A=lambda n:pickle.load(open(D+f'a/{n}.pkl','rb'))
ROOM=A('room');SIT=A('sit');IDLE=A('idle');WEAK=A('weak');GH=A('ghost');SCAN=A('scan');BUST=A('bust');HO=A('horse');LOO=A('loo');PAPER=A('paper');BK=A('back');SD=A('side');AX=A('ax');ORG=A('org')
TL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];X,Y=X_,Y_
CO=dict(b=(70,176,255),g=(255,206,70),o=(255,138,100),v=(190,110,255),r=(255,70,66))
RP=dict(b=hx('062040 0c3e74 1562b4 2a8cec 5cb8ff 98daff d8f4ff ffffff'),g=hx('3a2200 6e4400 a87010 dc9c1c ffc83c ffe27a fff6c4 ffffff'),o=hx('3c0c08 6e2018 a43c28 d8603c ff8a60 ffb494 ffe0d0 ffffff'),v=hx('220844 461484 7228c0 9c48ec c07cff dcb0ff f4e2ff ffffff'),x=hx('121018 24222c 383642 4e4c5a 666474 82808e a4a2ae cac8d0'))
def lum(a):return (a.astype(float)@np.array([.3,.59,.11]))/255
def recol(im,k,p,al=1.):
    if al<=0:return
    q=k if al>=1 else k&(TLx(im)<al);L=lum(im[q]);im[q]=RP[p][np.clip((L*8).astype(int),0,7)] if p in RP else p
def TLx(im):h,w=im.shape[:2];return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def glow(im,x,y,rx,ry,col,k,pw=.6):
    if k<=0:return
    d=np.hypot((X-x)/rx,(Y-y)/ry);q=(d<1)&(TL<np.clip((1-d),0,1)**pw*k);im[q]=np.clip(im[q]*.45+np.array(col)*.60,0,255).astype(np.uint8)
def floorsh(im,x,y,rx,ry,k=.55):d=np.hypot((X-x)/rx,(Y-y)/ry);q=(d<1)&(TL<(1.35-d)*1.1);im[q]=(im[q]*k).astype(np.uint8)
def painspots(im,x,y,t,k=1.):
    for j in range(3):p=((t*1.4+j/3)%1);Dd=np.hypot(X-x,(Y-y)*1.05);q=(np.abs(Dd-5-p*34)<2.0)&(TL<(1-p)*k);im[q]=(255,60,54)
    Dd=np.hypot(X-x,Y-y);q=(Dd<13)&(TL<(.8+.15*math.sin(t*9))*k*(1.1-Dd/13));im[q]=(255,84,64)
# ---- the room
GL=ROOM['g'];X0G,Y0G=GL[0];X1G,Y1G=GL[1]
def _icon():
    """toilet pictogram on the glass (side view)"""
    s=np.zeros((520,420),np.uint8);cx=(X0G+X1G)/2;cy=(Y0G+Y1G)/2;u=(X1G-X0G)/100.;P=lambda *q:np.round(np.array(q,float)*u+[cx-50*u,cy-50*u]).astype(np.int32)
    cv2.fillPoly(s,[P((12,4),(33,4),(33,46),(12,46))],1);cv2.fillPoly(s,[P((8,-3),(37,-3),(37,4),(8,4))],1)
    cv2.fillPoly(s,[P((30,50),(92,50),(90,62),(80,76),(64,84),(64,96),(72,104),(26,104),(32,94),(30,76),(24,60),(24,50))],1);cv2.fillPoly(s,[P((30,43),(94,43),(95,48),(30,48))],1);cv2.fillPoly(s,[P((36,40),(43,40),(52,0),(45,-2))],1);return s>0
ICO=_icon()&ROOM['glass']
def roomim(t,k,man=None,dx=0,x0=94):
    """k = how brightly the toilet door is lit"""
    im=ROOM['im'].astype(float)+ROOM['amb']*np.array([1.,.86,.62])*k*(.94+.06*math.sin(t*5));g=ROOM['glass'];y=np.arange(520)[:,None]*np.ones((1,420));f=((y-Y0G)/(Y1G-Y0G))
    L=np.stack([lp(96,255,k)-0*f,lp(120,206-50*f,k),lp(120,84-40*f,k)],-1);L=L+((TLx(ROOM['im'])-.5)*18)[...,None];im[g]=L[g];im[ICO]=(np.array([44,66,64])*(1-k)+np.array([96,20,10])*k)
    im=np.clip(im,0,255).astype(np.uint8)[:,x0:x0+300].copy()
    if man is not None:
        floorsh(im,man['fx']+dx if 'fx' in man else 128+dx,470,96,18);m=put(im,man['im'],man['m'],150+dx,260)
        if k>0:
            w=np.clip((X-60)/170,0,1)*k*.55;z=m&(TL<w);im[z]=np.clip(im[z]*np.array([1.18,.98,.72])+np.array([26,10,0]),0,255).astype(np.uint8)
    return im
# ---- lamps
def lamps(v,t,on,x=12,y=24,k=1.):
    """on: list of (name, colour key, 0..1 brightness)"""
    n=len(on);w=152;h=8+n*24;x=int(lp(-w-10,x,k));a,b=max(0,x),x+w
    if b<=2:return
    v[y+3:y+h+3,a+3:b+3]=(6,4,10);v[y-1:y+h+1,max(0,x-1):b+1]=(120,110,140);v[y:y+h,a:b]=(20,14,30)
    for i,(s,c,q) in enumerate(on):
        yy=y+16+i*24;X_c=x+15;col=np.array(CO[c]);cc=tuple(int(e) for e in (col*q+np.array([46,42,56])*(1-q)))
        if q>.4:cv2.circle(v,(X_c,yy),10,tuple(int(e*.42) for e in col),-1)
        cv2.circle(v,(X_c,yy),7,(8,6,14),-1);cv2.circle(v,(X_c,yy),6,cc,-1)
        if q>.3:cv2.circle(v,(X_c-2,yy-2),2,(255,255,255),-1)
        else:cv2.line(v,(X_c-3,yy-3),(X_c+3,yy+3),(120,116,134),1);cv2.line(v,(X_c+3,yy-3),(X_c-3,yy+3),(120,116,134),1)
        txt(v,(x+29,yy+1),s,VT(32),(246,240,232) if q>.3 else (104,98,118),'lm')
# ---- spine from behind
def _bb():
    h=1000;y,x=np.mgrid[0:h,0:300].astype(float);n=cv2.resize(noise(H,W,26,3),(300,h));n2=cv2.resize(noise(H,W,4,5),(300,h));a=np.abs(x-150);v=.20+.24*n+.07*np.sin((a*.9+y*.20)*.55+n*5)+.10*(n2-.5)+.16*np.clip((a-60)/90,0,1);b=np.tile(B8,(h//8+1,38))[:h,:300]
    p=hx('0c0612 180a1e 280f2a 3c1634 541f3e 702c48 903e54');return p[np.clip(np.floor(np.clip(v,0,.99)*7+b*.8),0,6).astype(int)].astype(np.uint8)
BB=_bb()
def spine(t,off,col=0.,dead=0.,pulse=True):
    """crop of the tall picture. col: threads take the colour of their job"""
    d=BK[int(t*4.5)%6];y0=int(np.clip(off,0,480));sl=slice(y0,y0+520);im=BB[sl].copy();m=d['m'][sl];im[m]=d['im'][sl][m];k=d['k'][sl]
    # soft shadow round the bones
    if col>0 or dead>0:
        for i,p in((1,'b'),(2,'g'),(3,'o'),(4,'v')):
            z=k==i
            if col>0:recol(im,z,p,col)
            if dead>0:recol(im,z,'x',dead)
    if pulse and dead<.5:
        yy=d['Y'][sl];xx=np.floor(d['X'][sl]*620)*.618;z=(k>0)&(((yy*15+t*1.5+xx)%1)<.055);im[z]=np.minimum(255,im[z].astype(int)+85).astype(np.uint8)
    return im,d['pt'],y0
# ---- ghost body, far away, clothed
_E=np.zeros((H,W),bool)
_m=np.zeros((H,W),bool);_g=np.zeros((H,W,3),np.uint8);put(_g,GH['im'],GH['m'],150,260);_m=np.zeros((H,W),bool);_m[:]=GH['m']
EDG=cv2.morphologyEx(_m.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3)))>0
SEAM=_m&(np.abs(Y-219)<1.2)
def _gi():
    L=cv2.GaussianBlur(lum(GH['im']).astype(np.float32),(0,0),5);dt=cv2.distanceTransform(_m.astype(np.uint8),cv2.DIST_L2,5);v=.20+.34*L+.30*np.exp(-dt/7);im=bgd('070616 0c0a22 131030 1c1742 272056',5,(150,220,120));p=hx('0a1030 111c4a 1a2c66 264084 3658a2 4e76be 74a0d8');q=ramp(np.clip(v,0,.99),p,.8);im[_m]=q[_m];im[EDG]=(130,190,240);im[SEAM]=(100,150,210);return im
GHI=_gi();P=GH['P']
def pth(*q,n=40):return np.array(bez([P[a] if isinstance(a,str) else a for a in q],n))
RT={'top':pth('top','end','sac')}
for s in 'LR':
    sg=1 if s=='R' else -1
    RT[s]=[np.concatenate([np.linspace(np.array(P['end'])+[sg*2,6],np.array(P['sac'])+[sg*6,4],6),pth((P['sac'][0]+sg*6,P['sac'][1]+4),(P['h'+s][0],P['h'+s][1]-6),(P['h'+s][0]+sg*3+i*5-5,P['h'+s][1]+50),(P['k'+s][0]+i*4-4,P['k'+s][1]),n=26),pth((P['k'+s][0]+i*4-4,P['k'+s][1]),(P['k'+s][0]+i*6-6,P['k'+s][1]+50),(P['f'+s][0]+i*4-4,P['f'+s][1]),n=22)]) for i in(0,1,2)]
def pl(im,Q,c,w,k0=0.,k1=1.):
    n=len(Q);q=np.round(Q[int(n*k0):max(int(n*k0)+2,int(n*k1))]).astype(np.int32);cv2.polylines(im,[q],False,c,w)
def ghost(t,legs=(1.,1.),lc=('b','b'),grow=1.,blad=0.,bow=0.,sad=0.,brk=0.):
    im=GHI.copy();sh=lambda c,k:tuple(int(e*k) for e in c)
    c=RT['top'];pl(im,c,(20,10,30),9);pl(im,c,(196,150,70),6);pl(im,c,(255,232,160),2)
    if sad>0:glow(im,P['seat'][0],P['seat'][1]-2,40,30,CO['v'],sad*(.92+.08*math.sin(t*5)),.55)
    for j,s in enumerate('LR'):
        col=CO[lc[j]];k=legs[j]
        for i,Q in enumerate(RT[s]):
            pl(im,Q,(8,10,30),5,0,grow);pl(im,Q,sh(col,.25+.75*k) if k>.05 else (86,88,108),3,0,grow)
            if k>.3:pl(im,Q,tuple(int(min(255,e*.5+128)) for e in col),1,0,grow)
            if k>.3 and grow>=1:
                for a in range(3):u=((t*.9+a/3+i*.13)%1);q=Q[int(u*(len(Q)-1))];cv2.circle(im,(int(q[0]),int(q[1])),2,(255,255,255),-1)
            if brk>0 and k<.3:
                for a in range(3):
                    q=Q[int((.30+.23*a+.05*i)*(len(Q)-1))];r=int(1+4*brk);im[int(q[1])-r:int(q[1])+r,int(q[0])-4:int(q[0])+5]=(26,44,102)
    for kk,cc,dx in((blad,'g',0),(bow,'o',0)):
        if kk>0:
            y=P['bl'][1]+(0 if cc=='g' else 0);x=P['bl'][0]+(-9 if cc=='g' else 10);Q=np.linspace(P['sac'],(x,y),6);pl(im,Q,CO[cc],2);glow(im,x,y,13,13,CO[cc],kk*1.2,.4)
    return im
def lens(v,o,x,y,r,col,t,dead=0.):
    if r<4:return
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);k=d<r;v[d<r+4]=(14,8,24);v[d<r+3]=col;b=np.tile(B8+.5,(61,34))[:VH,:VW];v[k]=np.where((b<.35+.5*(yy-y+r)/(2*r))[...,None],np.uint8([44,20,54]),np.uint8([66,30,72]))[k]
    s=2*r/260*1.0;M_=np.float32([[s,0,x-130*s],[0,s,y-130*s]]);a=cv2.warpAffine(o['im'],M_,(VW,VH),flags=0);m=cv2.warpAffine(o['m'].astype(np.uint8),M_,(VW,VH),flags=0)>0;m&=k
    if dead>0:
        g=RP['x'][np.clip((lum(a)*8),0,7).astype(int)];z=m&(b<dead);a[z]=g[z]
    v[m]=a[m]
# ---- side view, half cut
BGS=bgd('0a0818 120e28 1c163c 2a2052 3a2c68',9,(210,250,120))
def side(i,dead=0.,t=0.):
    d=SD[int(np.clip(i,0,9))];im=BGS.copy();m=d['m'];im[m]=d['im'][m];L=d['lab'];s=d['s'];z0=d['sq'][1]
    r=np.isin(L,(18,19,20))
    f=r&(((s*42-t*1.5)%1)<.13)&((s<z0-.004)|(dead<=0));im[f]=np.minimum(255,im[f].astype(int)+80).astype(np.uint8)
    if dead>0:recol(im,r&(s>z0-.002),'x',dead)
    return im,d
# ---- from above
def axial(fr,t,red=None,dead=0.,hot=0.):
    im=fr['im'].copy();lab=fr['lab']
    if dead>0:recol(im,(lab>0)&(lab<21),'x',dead)
    if red is not None:
        px,py=fr['P'][red];k=lab==red+1;L=lum(im[k]);im[k]=hx('5a0608 981418 d82c28 ff5a48 ffa088 ffe4dc')[np.clip((L*6).astype(int),0,5)]
        for j in range(2):p=((t*1.3+j/2)%1);cv2.circle(im,(int(px),int(py)),int(13+p*22),(255,80,64) if p<.7 else (150,40,50),1)
    if hot>0:                                                     # squeezed threads heat up at the edge of the disc
        glow(im,150,300,66,40,(255,60,60),hot*.5,.9)
    return im
# ---- meadow for the horse
def _mead():
    n=noise(H,W,30,2);n1=noise(H,W,7,4);n2=noise(H,W,2.2,8);im=ramp(np.clip(.95-.0016*Y+.14*(n-.5),0,.99),hx('3c8c9c 5cacb4 88c8c4 b4ddd0 dceee0 f6f8ec'),.9);tr=300+34*(n1[200][None]-.5)*2+18*np.sin(X/26);k=Y>tr-46;im[k]=ramp(np.clip(.35+.5*(n1-.4)+.2*n2,0,.99),hx('184a48 24625a 347c6c 4c9880 70b494'),.9)[k]
    k=Y>330+4*n1;im[k]=ramp(np.clip(.25+.0016*(Y-330)+.55*(n2-.3),0,.99),hx('1c4a24 2c6a2c 44883a 66a648 90c25c c0da84'),.9)[k]
    for yy in(262,296):
        q=(np.abs(Y-yy-.02*X)<5);im[q]=(236,232,222);q=(np.abs(Y-yy-5-.02*X)<1.5);im[q]=(150,150,160)
    for xx in(40,170,296):q=(np.abs(X-xx)<6)&(Y>246)&(Y<344);im[q]=(222,218,210);q=(np.abs(X-xx-5)<1.5)&(Y>246)&(Y<344);im[q]=(140,140,152)
    return im
MEAD=_mead();MEAD2=cv2.resize(cv2.resize(MEAD,(38,65),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)
def pill(im,x,y,a,s=1.,c=((240,70,80),(250,246,240))):
    ca,sa=math.cos(a),math.sin(a);p=lambda u:(int(x+ca*u*s),int(y+sa*u*s));r=int(8*s);cv2.line(im,p(-9),p(9),(20,8,20),2*r+4);cv2.line(im,p(-9),p(0),c[0],2*r);cv2.line(im,p(2),p(9),c[1],2*r);cv2.line(im,(p(-8)[0]-1,p(-8)[1]-int(3*s)),(p(7)[0]-1,p(7)[1]-int(3*s)),(255,255,255),1)
def tick(v,x,y,r,col=(28,170,110)):
    r=int(r);cv2.circle(v,(x,y),r+2,(14,10,20),-1);cv2.circle(v,(x,y),r,col,-1);q=np.array([(x-r*.5,y),(x-r*.12,y+r*.42),(x+r*.52,y-r*.42)]).astype(np.int32);cv2.polylines(v,[q],False,(255,255,255),max(2,int(r*.26)))
def _us():
    """bladder scan: fan shaped, a small dark bladder"""
    v=np.zeros((H,W));cx,cy=150,96;r=np.hypot(X-cx,Y-cy);a=np.arctan2(X-cx,Y-cy);k=(r>26)&(r<318)&(np.abs(a)<.66);n=noise(H,W,2,3);sp=np.random.default_rng(2).random((H,W));v=.30+.30*(cv2.GaussianBlur(sp.astype(np.float32),(0,0),1.1)-.5)*4+.18*np.sin(r*.12+noise(H,W,20,4)*5)+.10*(n-.5)-.0004*r
    b=np.hypot((X-150)/58,(Y-262)/36)+.07*np.sin(3*np.arctan2(Y-262,X-150));v[b<1]=.03+.05*sp[b<1];q=(b>1)&(b<1.13);v[q]=.80+.2*sp[q];q=(b>1.13)&(np.abs(X-150)<44)&(Y>262)&(Y<390);v[q]+=.20;v[~k]=0
    im=ramp(np.clip(v,0,.99),hx('04070c 0e161e 1c2a36 324450 50666e 78908f a6bcb4 d8e8dc'),.8);im[~k]=(5,9,14);return im,k
US,USK=_us()
