"""The retina as a farm in a desert basin, and the same ground as the real fundus. Right eye, as an examiner sees it: disc right (nose side), macula left of it."""
from eng import *
from scipy.ndimage import gaussian_filter as GF
N=1536;CX=CY=768;MX,MY=700.,775.;DX,DY=885.,755.;EX,EY=400.,470.       # centre of sight, disc, the thirsty field at the edge
SAND=hx('2a1030 4a1c40 742e4a a04a50 c86c54 e6935e f6ba78 fed9a0 fff0cc')
GRN_=hx('06201c 0c3426 145030 1e703a 34923e 5cb344 92d050 caea74 f2fcb0')
DRYP=hx('1c1218 34222a 503640 6e4e50 8e6a62 ab877a c6a594 dec4b2 f2e2d2')
PIPE=hx('08182a 0e3048 165270 2482a0 46b4cc 86e0e8 d0faf8 ffffff')
FUN=hx('1c040a 3a080c 621410 8c2814 b44018 d65e20 ee8234 faaa52 ffd080 ffecb4')
PAL_=hx('2a1014 4a2220 6e3a2c 906040 aa8058 c2a078 d8c09a ecdcc0')
FL=hx('2a1a06 543408 8a5a0c c08a18 e4b832 f8dc62 fff4a8')
def tree(seed=4):
    r=np.random.default_rng(seed);V=[]
    def br(x,y,a,l,w,kind,bend,s0,dep):
        P=[(x,y)];st=8;n=int(l/st)
        for i in range(n):
            a+=bend/n+r.normal(0,.055);x+=st*math.cos(a);y+=st*math.sin(a)
            if math.hypot(x-MX,y-MY)<66 or math.hypot(x-CX,y-CY)>590:break
            P.append((x,y))
            if dep<4 and i>2 and r.random()<(.115 if dep<1 else .075):s=r.choice([-1,1]);br(x,y,a+s*r.uniform(.45,.95),l*r.uniform(.30,.55)*(1-i/n*.35),max(1.3,w*.60),kind,s*r.uniform(-.6,.3),s0+i*st,dep+1)
        if len(P)>2:V.append((np.array(P),w,kind,s0,dep))
    for kind,o in((1,0),(0,1)):
        for a,l,bd in((-1.98,860,-1.75),(2.0,860,1.05),(-.95,430,.5),(1.0,430,-.5),(-1.62,520,-.35),(1.6,480,.25)):
            a+=(.14 if o else -.08)*(1 if a>0 else -1);br(DX+14*math.cos(a),DY+16*math.sin(a),a,l,6.4 if kind else 4.8,kind,bd,0,0)
    for a in(2.72,3.5):br(DX-26,DY+(14 if a<3 else -12),a,110,1.8,0,.2,20,3)
    return V
def bake():
    Y,X=np.mgrid[0:N,0:N].astype(np.float32);b=tileb(N,N).astype(np.float32);R=np.hypot(X-CX,Y-CY);dm=np.hypot(X-MX,Y-MY);dd=np.hypot(X-DX,(Y-DY)*.94)
    ns=lambda s,q:noise(N,N,s,q).astype(np.float32)
    n2,n6,n24,n80=ns(1.4,1),ns(6,2),ns(24,3),ns(80,4)
    bowl=(.00022*R**2).astype(np.float32);dune=np.clip((R-560)/160,0,1);bowl+=dune*(26*np.sin((X*.8+Y*.35)/58+2.2*n80)+34*n80+18)
    T=tree();pm=np.zeros((N,N),np.float32);ph=np.zeros((N,N),np.float32);ps=np.zeros((N,N),np.float32);pk=np.zeros((N,N),np.uint8);pd=np.full((N,N),99,np.float32)
    for P,w,kind,s0,dep in sorted(T,key=lambda q:(q[1])):
        x0,x1=int(P[:,0].min()-30),int(P[:,0].max()+30);y0,y1=int(P[:,1].min()-30),int(P[:,1].max()+30);x0,y0=max(0,x0),max(0,y0);xs,ys=X[y0:y1,x0:x1],Y[y0:y1,x0:x1];d,t=polyd(xs,ys,P[::2] if len(P)>8 else P);rad=w*(1-.55*t);z=np.sqrt(np.clip(1-(d/rad)**2,0,1))*rad*1.35;m=z>ph[y0:y1,x0:x1]
        ph[y0:y1,x0:x1][m]=z[m];ps[y0:y1,x0:x1][m]=(s0+t*len(P)*8)[m];pk[y0:y1,x0:x1][m]=kind+1;pd[y0:y1,x0:x1]=np.minimum(pd[y0:y1,x0:x1],d-rad)
    pipe=ph>0
    # plots: jittered grid cells, each with its own crop rows
    r=np.random.default_rng(8);G=64;ng=N//G+2;px=(np.arange(ng)[None]*G+r.uniform(-17,17,(ng,ng))).astype(np.float32);py=(np.arange(ng)[:,None]*G+r.uniform(-17,17,(ng,ng))).astype(np.float32);d1=np.full((N,N),1e9,np.float32);d2=d1.copy();cid=np.zeros((N,N),np.int32);gi,gj=(X/G).astype(int),(Y/G).astype(int)
    wx,wy=X+7*n24,Y+7*ns(24,9)
    for a in(-1,0,1,2):
        for c in(-1,0,1,2):
            i,j=np.clip(gi+a,0,ng-1),np.clip(gj+c,0,ng-1);q=np.maximum(np.abs(wx-px[j,i]),np.abs(wy-py[j,i]))+.25*np.minimum(np.abs(wx-px[j,i]),np.abs(wy-py[j,i]));m=q<d1;d2=np.where(m,d1,np.minimum(d2,q));cid=np.where(m,j*ng+i,cid);d1=np.where(m,q,d1)
    ed=d2-d1;ang=r.choice([0,1.57,.5,2.2],ng*ng+9)[cid].astype(np.float32);bri=r.uniform(-.10,.12,ng*ng+9)[cid].astype(np.float32);keep=(r.uniform(0,1,ng*ng+9)[cid]<.90)
    field=(ed>6)&(R<548+16*n24)&keep&(dm>64)&(dd>52)&~pipe&(pd>2.5);row=np.sin((X*np.cos(ang)+Y*np.sin(ang))*.95)
    core=dm<54;rc=np.sin(dm*1.05)
    crop=np.where(field,3.2+1.5*row+.7*n2,0)+np.where(core,5+1.9*rc+.7*n2,0);crop=crop.astype(np.float32)
    # well head = optic disc
    well=np.where(dd<44,np.where(dd>33,13,5+0*dd),0).astype(np.float32);well=GF(well,1.2)
    rip=1.1*np.sin((X*.35+Y*.9)*.34+3.2*n24+1.3*n6)*(~field&~core)+.8*n6
    base=bowl+4*n24
    Hf=(base+crop+well+rip+ph*1.05).astype(np.float32);Hfu=(base*1.+ph*.62+np.where(dd<34,3,0)+.5*n6).astype(np.float32);Hfu-=5*np.exp(-(dm/20)**2)
    Hd=(base+crop*.22+well+rip+ph*1.05).astype(np.float32)
    ao=lambda h:np.clip((h-GF(h,5))*.045,-.30,.16)
    S=lambda h:np.clip(shade(h,k=.75),0,1)
    def paint(Hm,dry):
        s=S(Hm);a=ao(Hm);v=.10+.72*s+a+.03*n6;im=qr(v-.02+.05*n24,SAND,b)
        if not dry:
            g=qr(.04+.62*s+a+bri+.05*row*0+.05*n24,GRN_,b);im=np.where(field[...,None],g,im);g=qr(.14+.66*s+a+.04*rc,GRN_,b);im=np.where(core[...,None],g,im)
        else:
            cr=np.abs(noise(N,N,9,31))<.045;cr|=np.abs(noise(N,N,13,32))<.04;g=qr(.06+.60*s+a+bri*.6-.25*cr+.05*n6,DRYP,b);sd=qr(v*.80-.02,DRYP,b);im=np.where((field|core)[...,None],g,sd)
        g=qr(.02+.92*s+a*.6+.14*(np.sin(ps*.42)>.86),PIPE if not dry else hx('140c10 2c1c20 4a3230 6a4a40 8c6a54 ac8c70 ccb494 eadcc0'),b);im=np.where(pipe[...,None],g,im)
        w=dd<33;g=qr(.45+.16*n6+.10*np.sin(dd*.7)-.004*(X-DX),hx('0a2a4a 105a88 1e90c0 4cc4e4 a0f0f8 f0ffff'),b);im=np.where(w[...,None],g,im);w=(dd>=33)&(dd<45)&~pipe;g=qr(.20+.72*s-.2*(np.sin(np.arctan2(Y-DY,X-DX)*18)>.94),hx('2c2430 4c4250 74687a 9c90a0 c4bac6 e6e0e6 ffffff'),b);im=np.where(w[...,None],g,im);return im.astype(np.uint8)
    FG,FD=paint(Hf,0),paint(Hd,1)
    # the same ground as the real fundus
    s=S(Hfu);v=.62-.00042*np.clip(R-90,0,999)+.06*n24+.03*n6+.022*n2-.16*np.exp(-(dm/62)**2)-.06*np.exp(-(dm/20)**2)+.12*np.exp(-(dd/80)**2)+.34*(s-.64);v-=.40*np.clip((R-560)/90,0,1)
    a_=np.arctan2(Y-DY,X-DX);v+=.045*(np.sin(a_*90+n6)>.6)*np.clip(1-dd/330,0,1)*(dm>70)
    im=qr(v,FUN,b)
    chor=(np.abs(noise(N,N,20,41))<.05);im=np.where((chor&(b<.5))[...,None],(im*.86).astype(np.uint8),im)
    g=qr(.10+.95*(s-.18),hx('3a0610 640c18 981c20 cc3828 ee6a48 ffb490'),b);im=np.where((pk==1)[...,None],g,im);g=qr(.06+.88*(s-.18),hx('26040e 460a1c 6e122a 942038 b83c4c dc7c7c'),b);im=np.where((pk==2)[...,None],g,im)
    w=dd<35;g=qr(.62-.012*(X-DX)-.008*(Y-DY)+.05*n6+.25*np.exp(-(dd/15)**2),hx('b0602c d48848 ecb468 fad890 fff0c0 fffce8'),b);im=np.where((w&~(pipe&(dd>25)))[...,None],g,im);w=(dd>=35)&(dd<38);im[w]=(im[w]*.62).astype(np.uint8);k=dm<4;im[k]=(255,236,170);FU=im.astype(np.uint8)
    # sick version: pale starved patch, red dots, blots, yellow deposits (no numbers, just signs named in the lesson)
    v2=.50+.30*(s-.64)+.08*n24+.05*n6+.03*n2;g=qr(v2,PAL_,b);fd=np.where(pipe[...,None],qr(.25+.5*s,hx('4a3a3a 7a6660 a89488 d0c2b4 eee6da'),b),g).astype(np.uint8)
    rr=np.random.default_rng(17);dots=np.zeros((N,N),np.uint8);DOT=[]
    for i in range(80):
        a,q=rr.uniform(0,6.28),rr.uniform(90,470);x,y=CX+q*math.cos(a)-70*(i%2),CY+q*math.sin(a)-50*(i%2)
        if math.hypot(x-MX,y-MY)<80 or math.hypot(x-DX,y-DY)<60:continue
        z=3 if i%4 else 8;DOT.append((x,y,z));cv2.circle(dots,(int(x),int(y)),z,1 if z==3 else 2,-1)
    for i in range(46):
        a,q=rr.uniform(0,6.28),rr.normal(118,16);x,y=int(MX-20+q*math.cos(a)),int(MY-10+q*math.sin(a))
        if math.hypot(x-DX,y-DY)>60:cv2.circle(dots,(x,y),int(rr.integers(2,5)),3,-1)
    # dryness order: 0 at the heart of the far field, grows outward by whole plots
    e0=np.hypot((X-EX)*.9,(Y-EY)*1.0)/250+.10*n24+.05*n6;cx_=px.ravel()[np.clip(cid,0,ng*ng-1)];cy_=py.ravel()[np.clip(cid,0,ng*ng-1)];ec=np.hypot((cx_-EX)*.9,cy_-EY)/250;dr=np.where(field,.55*ec+.45*e0,e0).astype(np.float32);dr+=.6*np.clip(1-(dm-60)/90,0,1)
    fl=(np.hypot(X-MX-26,(Y-MY-92)*.95)/190+.035*n24+.022*n6).astype(np.float32)
    pickle.dump(dict(Hf=Hf,Hfu=Hfu,FG=FG,FD=FD,FU=FU,FDS=fd,pipe=(pk>0),ps=ps,dr=dr,fl=fl,dots=dots,DOT=DOT,dm=dm,R=R,tree=T,b=b.astype(np.float32)),open(AD+'land.pkl','wb'))
if __name__=='__main__':
    import time;t=time.time();bake();print(time.time()-t);D=pickle.load(open(AD+'land.pkl','rb'))
    a=np.concatenate([D['FG'][160:1376:2,160:1376:2],D['FD'][160:1376:2,160:1376:2],D['FU'][160:1376:2,160:1376:2]],1);cv2.imwrite(HERE+'t1.png',a[...,::-1])
