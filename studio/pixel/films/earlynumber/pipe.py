"""the front heart artery opened like a gutter, lying in heart muscle: plaque, crack, clot, wire, balloon, stent. px units, canvas 300 x 760"""
from relief import *
import pickle,os,time
W,HT=300,760;Y,X=np.mgrid[0:HT,0:W].astype(float);A_='/home/claude/px/vid/earlynumber/a/'
n1,n2,n3,n7=[noise(HT,W,s,i) for s,i in((1,3),(2,4),(3,5),(7,6))]
YP=222.                                                    # middle of the plaque
cx=lambda y:134+9*np.sin(np.asarray(y)/78.)-34*SS(np.asarray(y,float),380,760)
Rm=lambda y:47-11*SS(np.asarray(y,float),330,700)
bump=lambda y:np.exp(-np.abs((np.asarray(y,float)-YP)/70.)**3.0)
BR=bez([(150,352),(196,392),(246,412),(330,486)],40);BRW=17.
dB,_t=polyd(X,Y,BR);
def lumen(push=0.,wide=0.):
    """push 0..1: plaque pressed back into the wall. returns signed distance (neg inside), original lumen distance"""
    c=cx(Y);r=Rm(Y);d0=np.abs(X-c)-r;pl=(54*(1-push)+7*push)*bump(Y);xr=c+r-pl+(5*push*bump(Y));xl=c-r-3*push*bump(Y);d=np.maximum(X-xr,xl-X)
    k=9.;sm=lambda a,b:(lambda h:b*(1-h)+a*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1));e=dB-BRW
    return sm(d,e),sm(d0,e),(xl+xr)/2,np.maximum((xr-xl)/2,4)
P=dict(
 lum=hx('12030c 200614 34091c 4a0c22 62122a 7a1a32 94263c ac3848 c45258 dc7872 f4b0a4'),
 inti=hx('4a1c30 743046 98485a b8646c d08080 e29c94 eeb6a8 f6cebe fce2d4 fff2e8 ffffff'),
 med=hx('24060e 420c18 641424 862032 a43242 be4a52 d26664 e2867c eea898 f8cbba fff0e4'),
 adv=hx('3a2212 58381c 78522c 966e40 b28a58 caa674 dcc092 ead6b2 f4e8d0 fbf6ea ffffff'),
 mus=hx('1e0508 380a10 5a121a 7e1e24 a03030 bc463e d2624e e28266 eea686 f8ccae fff0dc'),
 dead=hx('0c0a14 181624 262638 36384e 484c64 5c627a 727a90 8a94a6 a6b0be c6ced6 eaf0f2'),
 fat=hx('4a2c08 6e4610 92641c b4842e d0a244 e4bc5e f0d07e f8e2a2 fcf0c8 fffae6 ffffff'),
 core=hx('3a2006 5e380c 845616 a87826 c69a3c dcb658 eccd7c f6e0a2 fcf0c8 fffae8 ffffff'),
 cap=hx('5a2234 82384a a65260 c47076 da8e8c e8aaa2 f2c4b8 f8dacc fdecdf fff8f0 ffffff'),
 clot=hx('160208 2c0610 480a18 681020 88182a a42634 bc3a40 d05650 e07c6a f0a88e ffe0c4'),
 fib=hx('5a3410 80541c a87a30 c89e4c dcba6c ead090 f4e2b2 faf0d2 fffaec ffffff ffffff'),
 plt=hx('2c1a48 443064 5e4a82 7a669c 9684b4 b0a0c8 c6b8da d8cee8 e8e0f2 f6f2fa ffffff'),
 cry=hx('8a8472 a8a290 c4bfae d8d4c6 e6e4da f0efe8 f8f7f3 fdfdfb ffffff ffffff ffffff'),
 ball=hx('062c4c 0c4470 145e94 2078b4 3492cc 52aade 78c0ea a0d4f2 c6e6f8 e6f5fd ffffff'),
 steel=hx('1a2430 344252 526274 728496 90a2b2 acbccA c4d0dc d8e2ea eaf0f5 f8fbfd ffffff'.lower()))
KS=list(P);ID={k:i for i,k in enumerate(KS)};PL=[P[k] for k in KS]
# ---- muscle, fat: fixed ground
def ground():
    a=math.radians(28);u=X*math.cos(a)+Y*math.sin(a);v=-X*math.sin(a)+Y*math.cos(a);wv=7*np.sin(v/63.)+3*np.sin(v/27.+u/50.)+1.5*n7;b=(u+wv)/19.;f=b%1;row=np.floor(b);z=8.5*np.sqrt(np.clip(1-(2*f-1)**2,0,1))+1.4*np.sin(row*2.4);st=np.sin(v*1.18+row*1.7);z+=.42*st+.25*n1
    dk=((v+row*41)%84);z-=2.2*np.exp(-((dk-3)/1.6)**2);nu=(((dk-44)/8.)**2+((f-.5)/.22)**2)<1;z+=1.2*nu;t=.03*n2-.03*(row%3==0);return z-6,t+.0*st,nu,f
GZ,GT,GN,GF=ground()
CAPL=[bez([(214,300),(236,360),(214,440),(262,520),(240,620)],70),bez([(300,452),(258,500),(196,560),(214,660),(170,760)],90),bez([(40,360),(16,430),(52,520),(30,640),(60,760)],80),bez([(250,480),(284,560),(262,640),(300,720)],60),bez([(278,90),(250,180),(284,250),(262,330),(300,420)],80),bez([(196,392),(170,470),(186,560),(140,660),(150,760)],70)]
cd=np.min([polyd(X,Y,p)[0] for p in CAPL],0)
def base(push=0.,cr=0.,clot=0.,bal=None,sten=0.,balz=0.,ret=False):
    """cr crack 0..1, clot amount 0..1, bal half width of the balloon (px) or None, sten 0/1 stent, """
    d,d0,mc,mh=lumen(push);z=GZ.copy();tint=GT.copy();m=np.full(X.shape,ID['mus']);gl=np.full(X.shape,.30)
    k=GN;tint=tint-.10*k
    k=cd<4.6;z=np.where(k,2.5+4.2*np.sqrt(np.clip(1-(cd/4.6)**2,0,1)),z);m[k]=ID['med'];tint=np.where(k,.04,tint);gl[k]=.5
    # fat hugging the artery at the top
    fi,fg,fd=vor(HT,W,25,22,7);fk=(d0>24)&(d0<64+10*n7-60*SS(Y,250,430)+ (18*(X<120)))&(Y<470);fk&=(d0>26);z=np.where(fk,3+7*np.sqrt(np.clip(fg/13.,0,1)),z);m[fk]=ID['fat'];tint=np.where(fk,.05+.03*n3,tint)
    # wall: cut edge, slightly proud
    br=SS(dB-BRW,-2,6)*1.;Tw=np.where((dB-BRW)<np.abs(X-cx(Y))-Rm(Y),14.,31.);q=d0/Tw;s=Y+.35*X;wall=(d0>0)&(q<1.)
    zz=9.+1.6*np.sin(np.pi*np.clip(q,0,1))+.3*n2;k=wall&(q<.16);z=np.where(wall,zz,z);m[wall]=ID['med'];tint=np.where(wall,-.02+.11*np.sin(q*Tw*1.15+1.5*np.sin(s*.055)+n7*.7)+.03*n2,tint);m[k]=ID['inti'];tint=np.where(k,.05,tint)
    k=wall&(np.abs(q*Tw-Tw*.21-1.1*np.sin(s*.52))<.95);m[k]=ID['fib'];tint=np.where(k,.16,tint);nn=wall&(q>.24)&(q<.74)&(np.sin(s*.17+np.floor(q*Tw*1.15/(2*np.pi))*2.3)>.88);tint=np.where(nn,-.24,tint)
    k=wall&(q>.74);m[k]=ID['adv'];tint=np.where(k,.02+.12*np.sin(q*Tw*.95+2.2*np.sin(s*.05+1)+1.3*n7),tint);k=wall&(np.abs(q-.74)<.035);tint=np.where(k,-.30,tint);k=wall&(q>.95);tint=np.where(k,-.32,tint)
    # plaque body
    pk=(d>0)&(d0<=0)&(np.abs(Y-YP)<130);z=np.where(pk,8.6+2.2*np.sin(np.clip(d/14,0,1)*np.pi/2)+.35*n2,z);m[pk]=ID['cap'];tint=np.where(pk,.02+.09*np.sin(d*1.3+1.2*np.sin(Y*.07)+n7*.6),tint)
    if push<.75:
        capw=11-5.*np.exp(-((Y-YP+30)/16.)**2)+1.1*n7;core=pk&(d>capw)&(d0<-4)&(np.abs(Y-YP)<74+3*n7);ci,cg,_=vor(HT,W,12,11,5);z=np.where(core,6.4+4.6*np.sqrt(np.clip(cg/6.5,0,1)),z);m[core]=ID['core'];tint=np.where(core,.05+.03*n3+((ci*7)%5-2)*.02,tint)
        nec=core&((((Y-YP-6)/44.)**2+((d-capw-15)/12.)**2)<1);z=np.where(nec,6.+1.6*n2+.8*n1,z);tint=np.where(nec,.10+.05*n1,tint);r=np.random.default_rng(4);ys,xs=np.nonzero(nec);cm=np.zeros(X.shape,np.uint8)
        for i in range(24 if len(ys) else 0):j=r.integers(len(ys));a=r.uniform(.6,2.4);l=r.uniform(5,11);cv2.fillPoly(cm,[np.array([(xs[j]-l*math.cos(a),ys[j]-l*math.sin(a)),(xs[j]+1.8*math.sin(a),ys[j]-1.8*math.cos(a)),(xs[j]+l*math.cos(a),ys[j]+l*math.sin(a)),(xs[j]-1.8*math.sin(a),ys[j]+1.8*math.cos(a))]).round().astype(np.int32)],1)
        k=(cm>0)&core;z=np.where(k,10.5,z);m[k]=ID['cry'];tint=np.where(k,.10,tint)
    k=pk&(d<3.6);m[k]=ID['inti'];tint=np.where(k,.10,tint)
    # lumen: a gutter
    L=d<=0;du=np.abs(X-mc)/mh;zg=-44*np.sqrt(np.clip(1-du**2,0,1))*np.minimum(1,mh/40+.12);eb=np.clip(dB/BRW,0,1);zb=-17*np.sqrt(np.clip(1-eb**2,0,1));zl=np.minimum(np.where(du<1,zg,0),np.where(eb<1,zb,0))+5;z=np.where(L,zl+.25*n2,z);m[L]=ID['lum'];tint=np.where(L,.05+.035*np.sin(Y*.16+3*np.sin(X*.05)+n7)+.02*n2,tint);gl[L]=.42
    yc=YP-30
    if cr>0:                                                # the split through the thin shoulder of the cap
        jag=2.6*np.sin(X*.85)+1.8*np.sin(X*.37+1);w=(1.4+10*cr)*np.clip(1-d/(6+36*cr),0,1)**.55;ck=pk&(np.abs(Y-yc-jag*min(1,cr*1.4)+d*.22)<w)&(d<6+36*cr);e=cv2.dilate(ck.astype(np.uint8),np.ones((5,5)))>0;e&=~ck&pk;z=np.where(e,13.5,z);tint=np.where(e,.16,tint);m[e]=ID['cap'];z=np.where(ck,-12+.9*n2+d*.25,z);m[ck]=ID['clot'];tint=np.where(ck,.12+.04*n1,tint)
    if clot>0:
        fld=np.sqrt(((X-(mc+mh))/1.25)**2+((Y-yc-6)/np.where(Y>yc,1.75,1.05))**2)+4.5*n7+1.5*n3;R=8+80*clot;ck=L&(fld<R)&(np.abs(Y-YP)<150);ed=np.clip((R-fld)/16.,0,1);bi,bg,_=vor(HT,W,13,12,21);r=np.random.default_rng(8);ty=r.random(200000)[bi];lump=4.2*np.sqrt(np.clip(bg/7,0,1))
        zz=np.maximum(zl+4,(-26+ 27*min(1,clot*1.15)*np.sqrt(ed)+lump-4+2.0*n7));z=np.where(ck,zz,z);m[ck]=ID['clot'];tint=np.where(ck,.07+.05*(ty-.5),tint);k=ck&(ty>.80)&(bg>.8);m[k]=ID['plt'];tint=np.where(k,.10,tint);gl[ck]=.55
        fm=np.zeros(X.shape,np.uint8)
        for i in range(70):
            x,y=r.uniform(60,215),r.uniform(100,350);a=r.uniform(0,3.14);l=r.uniform(12,28);Q=bez([(x,y),(x+l*math.cos(a)+r.uniform(-7,7),y+l*math.sin(a)),(x+2*l*math.cos(a+.3),y+2*l*math.sin(a+.3))],9).round().astype(np.int32);cv2.polylines(fm,[Q],False,1,1)
        k=(fm>0)&ck&(ed>.25);z=np.where(k,z+3.2,z);m[k]=ID['fib'];tint=np.where(k,.10,tint)
    if bal is not None:
        c=cx(YP);xc=mc;hb=bal;u=(Y-YP)/84.;bk=np.abs(u)<1;rr=hb*np.sqrt(np.clip(1-np.abs(u)**5,0,1));dx=np.abs(X-xc);k=bk&(dx<rr);zz=-10+np.sqrt(np.clip(rr**2-dx**2,0,None))*.9*(min(1,18/hb*1.2) if hb>18 else 1);k&=True;z=np.where(k,zz,z);m[k]=ID['ball'];tint=np.where(k,.02+.03*np.sin(X*.5)*(np.abs(u)>.8),tint);gl[k]=.9
    if sten:
        xc=mc;hb=(bal+1.5) if bal is not None else mh-1;dx=(X-xc)/hb;k0=(np.abs(Y-YP)<66)&(np.abs(dx)<1);ph=np.arcsin(np.clip(dx,-1,1))/(np.pi/2);p=22.;zz_=np.abs(((ph*3.0)%2)-1)*2-1;yy=((Y-YP+7*zz_+p*50)%p)-p/2;HB=float(np.min(hb));ln=np.abs(yy)<1.9*(1.0 if HB>14 else .7);lk=(np.abs(((ph*1.5+.25)%1)-.5)<.05/max(.35,HB/40))&(((Y-YP+p*50)%(2*p))<p);k=k0&(ln|lk)
        front=(-10+np.sqrt(np.clip((hb)**2-(dx*hb)**2,0,None))*.9*(min(1,18/hb*1.2) if hb>18 else 1)+2.5) if bal is not None else zl+4.;z=np.where(k,front,z);m[k]=ID['steel'];tint=np.where(k,.16,tint);gl[k]=.9
    v=shade(z,gl*.8,tint);im=paint(v,m,PL);im=lines(im,z,m,8.)
    k=np.isin(m,(ID['mus'],));k2=(m==ID['med'])&(cd<4.6)&~wall
    im2=im.copy();q=paint(v*.92,np.where(k|k2,ID['dead'],-1),PL);im2[k|k2]=q[k|k2];dk=(GF<.05)&k&~GN;im[dk]=(30,4,10);im2[dk]=(14,12,22)
    q=k&GN;g=paint(v+.08,np.where(q,0,-1),[hx('240c30 3e1a4c 5c2e6a 7c4888 9a68a4 b88cc0 d6b4da')]);im[q]=g[q];im2[q]=(g[q]*np.array([.62,.66,.8])).astype(np.uint8)
    return dict(a=im,b=im2,L=(d<-3)&(m==ID['lum']),dev=np.isin(m,(ID['ball'],ID['steel'])),mc=np.broadcast_to(mc,X.shape)[:,0].copy(),mh=np.broadcast_to(mh,X.shape)[:,0].copy())
CLV=[.06,.16,.28,.42,.56,.70,.85,1.]
INF=[(0.,9.,.50),(.12,15.,.42),(.30,22.,.30),(.52,29.,.18),(.78,36.,.08),(1.,42.,0.)]
def bake():
    t0=time.time();o=dict(ok=base(),cr=[base(cr=c) for c in(.35,.7,1.)],cl=[base(cr=1.,clot=c) for c in CLV],inf=[base(push=p,cr=1. if p<.2 else 0,clot=c,bal=b,sten=1) for p,b,c in INF],st=base(push=1.,sten=1),mid=base(cr=1.,clot=.5));pickle.dump(o,open(A_+'pipe.pkl','wb'));print('pipe',time.time()-t0)
    r=[o['cr'][1],o['cl'][2],o['cl'][7],*o['inf'][::2],o['inf'][5],o['st']];cv2.imwrite(A_+'../tmp/pipe.png',np.concatenate([q['a'][:520] for q in r],1)[...,::-1])
if __name__=='__main__':bake()
