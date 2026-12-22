"""the wiring: true coronal brain section lifted out of his head, two cortex areas, one nucleus, one nerve, three lit zones on the RIGHT half (viewer left)"""
from facea import *
import functools
noise=functools.lru_cache(64)(noise)
BT=np.tile(B8+.5,(66,38))[:H,:W]
GO=((58,34,4),(150,92,14),(250,186,40),(255,244,180));AQ=((4,40,52),(14,104,128),(52,212,232),(214,255,255));OFF=((14,16,26),(44,48,64),(74,80,98),(112,118,136))
def pasta(im,a,m,ax,ay,x,y,sc=1.,rot=0.,ol=None,al=None):
    A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;S=(im.shape[1],im.shape[0]);q=cv2.warpAffine(a,A,S,flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,S,flags=0)>0
    if al is not None:k&=al
    if ol:o=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8))>0;im[o]=ol
    im[k]=q[k];return k
SEC=ld('sections')['cor'];BS=.86;BX,BY=150,196      # brain: section point (0,.785) lands on (BX,BY)
def bp(X,Y,dy=0.):return (BX+X*1.35*BS,BY+dy-(Y-785)*1.35*BS)
_m=SEC['m']&~SEC['pb'];_A=np.float32([[BS,0,BX-150*BS],[0,BS,BY-(260-(785-800)*1.35)*BS]])
BIM=cv2.warpAffine(SEC['brain'],_A,(W,H),flags=0);BMK=cv2.warpAffine(_m.astype(np.uint8),_A,(W,H),flags=0)
_n,_l,_s,_=cv2.connectedComponentsWithStats(BMK);BMK=np.isin(_l,[i for i in range(1,_n) if _s[i,4]>60])
BUST=dict(A=Man('bust','A'),B=Man('bust','B'));FS=.93;FY=357.  # face: mouth (0,728) lands on (150,FY)
def fp(X,Y):return (150+X*1.1*FS,FY-(Y-728)*1.1*FS)
_fx,_fy=(X_-150)/(1.1*FS),728-(Y_-FY)/(1.1*FS)
ZN=dict(brow=np.exp(-(np.abs((_fx+30)/27)**4+np.abs((_fy-846)/20)**4)),eye=np.exp(-(np.abs((_fx+36)/19)**4+np.abs((_fy-808)/11)**4)),mouth=np.exp(-(np.abs((_fx+20)/21)**4+np.abs((_fy-726)/15)**4)))
HALF=(_fx<-.5)
def B_(p):return np.array([bp(*q) for q in p])
def curve(p,n=70):
    from scipy.interpolate import splprep,splev
    tc,_=splprep(np.array(p,float).T,s=0,k=min(3,len(p)-1));return np.stack(splev(np.linspace(0,1,n),tc),1)
NU=(-8.,781.)
CM=curve(B_([(56,858),(44,846),(26,832),(17,812),(12,798),(2,789),(NU[0]+1,NU[1]-2)]))            # gold: his LEFT cortex -> crosses -> right nucleus, lower part
CFL=curve(B_([(48,872),(38,853),(21,836),(12.5,814),(7.5,801),(-2,793),(NU[0]+1,NU[1]+4)]))        # aqua: left cortex -> crosses
CFR=curve(B_([(-52,866),(-40,850),(-23,834),(-15.5,812),(-12,798),(NU[0]-1,NU[1]+4)]))              # aqua: right cortex, same side
_nu=bp(*NU);_e=fp(-72,789)
TR=curve([_nu,(118,204),(80,214),(60,236),(57,262),(62,288),_e]);TRo=TR+np.array([0,0])
BRo=curve([_e,fp(-66,806),fp(-55,828),fp(-42,840),fp(-26,846)],40);BEy=curve([_e,fp(-66,797),fp(-60,803),fp(-52,806)],30);BMo=curve([_e,fp(-66,768),fp(-52,746),fp(-38,732),fp(-27,722)],40)
CUT=.55
def norm(P):d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return np.stack([-d[:,1],d[:,0]],1)
def wire(im,P,c,on=1.,rv=1.,t=0.,ph=0.,w=5,sp=1.25,pulse=True,part=(0,1)):
    n=len(P);a,b=int(part[0]*(n-1)),int(min(part[1],rv)*(n-1))
    if b-a<1:return
    k=c if on>.5 else OFF;Q=np.round(P[a:b+1]).astype(np.int32)
    cv2.polylines(im,[Q+[1,2]],False,(8,8,16),w+2);cv2.polylines(im,[Q],False,k[0],w+2);cv2.polylines(im,[Q],False,k[1],w);cv2.polylines(im,[Q-[0,1]],False,k[2],max(1,w-3));
    if w>4:cv2.polylines(im,[Q-[1,1]],False,k[3],1)
    if on>.5 and pulse:
        for j in range(3):
            u=(t*sp+ph+j/3)%1;i=int(u*(n-1))
            if a<=i<=b:
                x,y=P[i];cv2.circle(im,(int(x),int(y)),w//2+3,k[2],1);cv2.circle(im,(int(x),int(y)),w//2+1,k[3],-1);cv2.circle(im,(int(x),int(y)),max(1,w//2-1),(255,255,255),-1)
def glow(im,x,y,c,r,a=.6):
    x,y=int(x),int(y);s=(slice(max(0,y-r),y+r),slice(max(0,x-r),x+r));g=np.hypot(X_[s]-x,Y_[s]-y);k=BT[s]<a*(1-g/r);im[s][k]=np.clip(im[s][k]*.45+np.array(c)*.6,0,255).astype(np.uint8)
def spark(im,x,y,t,c=(255,236,140),n=9,r=20):
    R=np.random.default_rng(int(t*30))
    for i in range(n):
        a=R.uniform(0,6.28);d=R.uniform(4,r);p=np.array([[x,y],[x+d*.5*math.cos(a+.3),y+d*.5*math.sin(a+.3)],[x+d*math.cos(a),y+d*math.sin(a)]],np.int32);cv2.polylines(im,[p],False,c if i%2 else (255,255,240),1)
BGW=bgd('050814 0a1126 101c3a 182a50 233c68 32527e',7,(150,150,120));_r=np.random.default_rng(3)
for _i in range(46):
    _x,_y=int(_r.integers(0,W)),int(_r.integers(0,H));_q=[(_x,_y),(_x+int(_r.integers(8,40)),_y)];_q.append((_q[1][0]+12,_y+int(_r.choice([-12,12]))));cv2.polylines(BGW,[np.array(_q)],False,(24,42,76),1);cv2.circle(BGW,_q[2],2,(34,60,100),-1)
LN=noise(H,W,5,21);LD=np.hypot(X_-bp(47,0)[0],(Y_-bp(0,853)[1])*1.0)+4*LN
def scene(t,who,f,rise=1.,rv=None,on=None,cut=0.,les=0.,zone=None,dead=0.):
    """rv: reveal 0..1 of m,fl,fr,tr,br ; on: power of m,fl,fr,tr ; zone power brow,eye,mouth"""
    rv={**dict(m=1,fl=1,fr=1,tr=1,br=1,aq=1),**(rv or {})};on={**dict(m=1,fl=1,fr=1,tr=1),**(on or {})};z={**dict(brow=1,eye=1,mouth=1),**(zone or {})}
    im=BGW.copy()
    for i in range(16):
        x=(i*53+t*(5+i%4))%W;y=(i*97-t*(7+i%5)*2)%H;im[int(y),int(x)]=(120,170,220)
    M_=BUST[who];can=np.zeros((H,W,3),np.uint8);u=cl(rise*2);k=pasta(can,f,M_.m,190,M_.px(0,728)[1],150,FY,FS)
    tl=863+.9*np.sin(_fx*.16)+3.2*(1-(_fx/70)**2)     # the lid of the head comes off along this line
    if rise>0:k&=(_fy<tl)|(BT>rise*2.2)
    o=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8))>0;im[o]=(8,8,18)
    a=can.astype(float);L_=np.ones((H,W,3))*(1-u)+u*np.array([.62,.63,.80]);r_=HALF&(_fy>692+36*np.clip(np.abs(_fx)/62,0,1.3)**3);ad=np.zeros((H,W,3))
    if dead>0:
        g=(a@np.array([.3,.59,.11]))[...,None]*np.array([.95,1.0,1.18]);a[r_]=(a*(1-.8*dead)+g*.8*dead)[r_];L_[r_]*=1-.28*dead
    for n,c in(('brow',AQ[2]),('eye',AQ[2]),('mouth',GO[2])):
        g=ZN[n]*z[n]*rv["br"]*np.clip(-_fx/11,0,1);g=np.where(HALF,np.floor(g*4+BT*.99)/4,0);g=np.minimum(g,1)[...,None]*(1+.14*math.sin(t*9));L_+=g*.42;ad+=g*np.array(c)*.17
    im[k]=np.clip(a*L_+ad,0,255).astype(np.uint8)[k]
    if rise>0:
        e=k&(np.abs(_fy-tl+1.4)<1.5);im[e&(BT<rise*3)]=(214,164,132);e=k&(np.abs(_fy-tl+3.4)<.6);im[e&(BT<rise*3)]=(92,40,36)
    if rise>0:
        dy=lp(96,0,ss(rise,0,1));ry=int(dy);bm=np.zeros((H,W),bool);bm[ry:]=BMK[:H-ry];bi=np.zeros((H,W,3),np.uint8);bi[ry:]=BIM[:H-ry]
        if ry>0:bm&=(_fy>862+.0*X_)|(Y_<FY-(862-728)*1.1*FS)
        o=cv2.dilate(bm.astype(np.uint8),np.ones((5,5),np.uint8))>0
        if rise<.3:o&=BT<rise/.3;bm&=BT<rise/.3
        im[o]=(20,8,22);im[bm]=(bi[bm]*np.array([.80,.76,.86])).astype(np.uint8)
        if les>0:
            R=les*27;q=bm&(LD<R);v=.12+.55*(bi@np.array([.3,.59,.11]))/255.+.06*LN-.12*np.clip(1-(R-LD)/8,0,1);im[q]=ramp(np.clip(v,0,.99),hx('12081c 24102e 3a1a3c 54284a 6e3a56 8a5064'),.9)[q];e=bm&(np.abs(LD-R)<1.8);im[e]=(255,84,70) if int(t*7)%2 else (190,30,50)
            e=bm&(LD>R)&(LD<R+9)&(BT<.45*(1-(LD-R)/9));im[e]=(230,70,70)
    if rise>.98:
        # nerve: a jacket holding both strands
        r=rv['tr'];nn=len(TR);N_=norm(TR)
        def trunk(part,o):
            a0,b0=int(part[0]*(nn-1)),int(min(part[1],r)*(nn-1))
            if b0-a0<1:return
            Q=np.round(TR[a0:b0+1]).astype(np.int32);j=((40,22,8),(150,116,70),(232,206,150)) if o>.5 else ((14,14,22),(52,54,68),(88,92,108))
            cv2.polylines(im,[Q+[2,3]],False,(6,6,14),12);cv2.polylines(im,[Q],False,j[0],13);cv2.polylines(im,[Q],False,j[1],11);cv2.polylines(im,[Q-[1,1]],False,j[2],7)
            for sd,c,ph in((-2.1,AQ,0),(2.3,GO,.17)):
                oo=o*((rv['aq']>.5) if sd<0 else on['m']);wire(im,TR+N_*sd,c,oo,r,t,ph,2,1.1,True,part)
        if cut>0:
            g=.055*cut;trunk((0,CUT-g),1 if on['tr']>=0 else 0);trunk((CUT+g,1),0)
            for q,s in((CUT-g,1),(CUT+g,-1)):
                i=int(q*(nn-1));x,y=TR[i];d=TR[min(nn-1,i+2)]-TR[max(0,i-2)];d=d/np.linalg.norm(d)*s
                for j in range(-2,3):p=np.array([x,y])+N_[i]*j*2.2;q2=p+d*(5+2*math.sin(t*9+j*2))+N_[i]*j*.8;cv2.line(im,tuple(np.int32(p)),tuple(np.int32(q2)),(232,206,150) if s>0 else (96,98,112),1)
            i=int((CUT-g)*(nn-1));x,y=TR[i]
            if math.sin(t*23)+math.sin(t*9.7)>-.3:spark(im,x,y+5,t,r=17)
            glow(im,x,y,(255,200,90),22,.5)
        else:trunk((0,1),on['tr'])
        lv=on['tr']*(cut<=0)
        wire(im,BRo,AQ,lv,rv['br']*rv['aq'],t,.1,4);wire(im,BEy,AQ,lv,rv['br']*rv['aq'],t,.3,3);wire(im,BMo,GO,lv*on['m'],rv['br'],t,.2,4)
        wire(im,CFR,AQ,on['fr'],rv['fr'],t,.0,5);wire(im,CFL,AQ,on['fl'],rv['fl'],t,.4,5);wire(im,CM,GO,on['m'],rv['m'],t,.15,5)
        for P,c,o,r in((CM,GO,on['m'],rv['m']),(CFL,AQ,on['fl'],rv['fl']),(CFR,AQ,on['fr'],rv['fr'])):
            if r>0:
                x,y=P[0]
                if o>.5:glow(im,x,y,c[2],int(20+4*math.sin(t*8)),.7)
                q=c if o>.5 else OFF;cv2.circle(im,(int(x),int(y)),7,(12,8,16),-1);cv2.circle(im,(int(x),int(y)),5,q[1],-1);cv2.circle(im,(int(x)-1,int(y)-1),3,q[2],-1);cv2.circle(im,(int(x)-1,int(y)-2),1,q[3],-1)
        if max(rv['m'],rv['fl'],rv['fr'])>.97:
            x,y=_nu;cv2.circle(im,(int(x),int(y)),9,(12,8,16),-1);cv2.ellipse(im,(int(x),int(y)),(7,7),0,180,360,(AQ if rv['aq']>.5 and (on['fr']>.5 or on['fl']>.5) else OFF)[2],-1);cv2.ellipse(im,(int(x),int(y)),(7,7),0,0,180,(GO if on['m']>.5 else OFF)[2],-1);cv2.line(im,(int(x)-7,int(y)),(int(x)+7,int(y)),(12,8,16),1);cv2.circle(im,(int(x)-2,int(y)-3),1,(255,255,255),-1)
        if r>.97 or cut:x,y=_e;q=(232,206,150) if lv>.5 else (88,92,108);cv2.circle(im,(int(x),int(y)),6,(12,8,16),-1);cv2.circle(im,(int(x),int(y)),4,q,-1)
    return im
if __name__=='__main__':
    A,B=BUST['A'],BUST['B'];o=[scene(1.,'A',A.face(),.5),scene(1.,'A',A.face()),scene(1.3,'A',A.face(droop=1,brow=(-.35,.8),lag=1),cut=1.,on=dict(tr=0),zone=dict(brow=0,eye=0,mouth=0),dead=1.),scene(1.,'B',B.face(droop=1,brow=(1,1)),les=1,on=dict(m=0,fl=0),zone=dict(mouth=0))]
    cv2.imwrite('/home/claude/px/vid/eyebrow/w.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
    import time;t0=time.time();[scene(i/9,'B',B.face(droop=1,brow=(1,1)),les=1) for i in range(10)];print((time.time()-t0)/10)
