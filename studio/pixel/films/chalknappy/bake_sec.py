"""painted things: the bile pipe cut open (healthy to scarred), the bowel, a blood vessel by the liver, red cells, the nappy, the changing table"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/sockbowel')
from kit import *
import rend as RD
from rend import Scene,light,edges,rot
D='/home/claude/px/vid/chalknappy/a/';X,Y=X_,Y_;o={}
sst=lambda a,x0,x1:(lambda k:k*k*(3-2*k))(np.clip((a-x0)/(x1-x0),0,1))
n1=noise(H,W,1.2,2);n2=noise(H,W,4,5);n3=noise(H,W,16,6);n8=noise(H,W,8,9)
BT=np.tile(B8+.5,(66,38))[:H,:W]
LH=hx('2a0a12 4e1820 742a2c 984238 b8604a d08464 e6ac88 f6d4b8');GH=hx('0e1a0c 20321a 38502a 54703a 74904c 98b06a bccc94 e0e8c8')
def hep(p,seed=3,line=(40,8,16)):
    a,i,g=cells(H,W,24,20,p,line,seed,nuc=(5,4.4,hx('2c1240 5a3078 a47cc0'),.9),lw=1.1);return a.astype(np.uint8)
HE=hep(LH);HG=hep(GH,3,(8,20,12))
cxd=150+9*np.sin(Y/74+.4)
def duct(s):
    """s 0 open .. 1 scarred shut"""
    U=X-cxd;au=np.abs(U);jag=(n8*2.2+1.6*n2)
    w0=45+2.*np.sin(Y/19+np.sign(U));dam=30*(1-sst(Y,96,196))+1.5*np.sin(Y/13)
    q=np.clip(s*1.35-.35*np.abs(Y-300)/260,0,1);w1=dam-4*sst(Y,120,190)*2;w=w0*(1-q)+w1*q+jag*q*1.1*(1-q*.4);w=np.where((q>.93)&(Y>196),-3,w)
    out=78-9*q+2*np.sin(Y/27+np.sign(U));ep=14*(1-.72*q)
    im=HE.copy()
    # loose tissue between liver and pipe
    k=au<out+13;v=.34+.13*np.sin((au*1.2+5*n3+4*np.sin(Y/21))/2.6)+.05*n1;im[k]=ramp(np.clip(v,0,.99),hx('3c1016 682228 924040 b8685a d89a80 f0c8a8'),.8)[k]
    # wall
    k=au<out;d=(au-w)/np.maximum(out-w,1);wav=np.sin((au+3.2*np.sin(Y/15+np.sign(U)*.8)+2*n3)/2.35);v=.46+.15*wav+.05*n1-.10*d-.0012*U+.06*n2
    pk=ramp(np.clip(v,0,.99),hx('541022 86283a b04a50 d07468 eaa088 f8ccb0 fff0dc'),.8)
    wv2=np.sin((au*.9+U*.25+6*np.sin(Y/12+U/17)+5*n8)/2.2);vs=.52+.19*wv2+.06*n1-.0010*U+.05*n2;sc=ramp(np.clip(vs,0,.99),hx('4a4048 72666c 9a8e90 beb4b2 d8d0cc ece8e2 fbf9f5'),.8)
    f=(BT<np.clip(q*1.5-.32*d+.10*n8,0,1))[...,None];im[k]=np.where(f,sc,pk)[k]
    e=k&(np.abs(au-out)<1.);im[e]=(60,12,26)
    # small vessels in the wall, angry cells in the scar
    r=np.random.default_rng(12)
    for i in range(16):
        y=r.uniform(10,510);sd=-1 if i%2 else 1;x=float(cxd[int(y),0])+sd*r.uniform(62,70);M.blob(im,x,y,3.4,3,hx('6a0c1a b02430 e85a50 ffb8a0') if i%3 else hx('1c2050 3a4890 7088cc c0d0f4'),(50,8,22),i)
    for i in range(int(46*q.max()*(s>.15))):
        y=r.uniform(120,505);sd=-1 if i%2 else 1;x=float(cxd[int(y),0])+sd*r.uniform(8,56);
        if abs(x-cxd[int(y),0])>w[int(y),0]+6:M.blob(im,x,y,3,2.8,hx('2c1240 5a3078 8c5cb0 c4a0e0'),(26,8,40),i)
    # lining : tall cells
    k=(au<w+ep)&(au>w)&(w>1);u=(au-w)/np.maximum(ep,1);cy=(Y+3*np.sign(U)+2*np.sin(au/5))/9.;fy=cy%1;v=.50+.22*(1-u)-.14*(fy-.4)+.03*n1;c=ramp(np.clip(v,0,.99),hx('6a2440 9c4058 c4646c e2928a f6c0a8 ffe6d0'),.7);c[(fy<.13)]=(110,34,62);nu=(np.hypot((fy-.56)*9/3.0,(u-.66)*14/3.6)<1)&(ep>8);c[nu]=(98,44,116);c[nu&(fy<.5)]=(158,98,176);thin=(ep<=8)|(BT<np.clip((q-.35)*2.2,0,.9));kk=k&~thin;im[kk]=c[kk]
    e=k&(u*ep<1.6);im[e]=(255,232,196)
    lum=(au<w)&(w>1);im[lum]=(20,30,8);e=lum&(au>w-1.4);im[e]=(40,24,10)
    # the closed seam
    e=(q>.93)&(au<1.6+.5*np.sin(Y/5))&(Y>192);im[e&(au<1)]=(66,52,58)
    return im,lum,np.where(lum,w-au,0).astype('f4')
o['duct']=[]
for i in range(15):
    a,l,d=duct(i/14);o['duct'].append(dict(im=a,lum=l,d=d))
# ------------------------------------------------ bowel, cut lengthways ; bile gate on the left wall
def bowel():
    c=150+8*np.sin(Y/90);U=X-c;au=np.abs(U);sd=np.sign(U);im=HE.copy()
    fat,_,_g=cells(H,W,17,14,hx('6a3a0c a0641c cc9434 ecc05c fade90 fff4c8'),(84,40,14),5);im=fat.astype(np.uint8);im=(im*.72+np.array([70,20,34])*.28).astype(np.uint8)
    out=116+4*np.sin(Y/33+sd);pl=np.maximum(0,np.sin(Y/21.+sd*.9+.5*np.sin(Y/50)))**1.4;w=76-15*pl
    k=au<out;v=.44+.16*np.sin((Y+3*n3)/2.4)*(au>out-15)+.13*np.sin((au+2.5*np.sin(Y/13))/2.2)*(au<=out-15)+.05*n1-.0010*U+.05*n2;im[k]=ramp(np.clip(v,0,.99),hx('4a0e20 7c2436 a84450 cc6a66 e89a86 f8c8ae fff0dc'),.8)[k];im[k&(np.abs(au-out)<1.2)]=(56,10,26);im[k&(np.abs(au-out+15)<.8)]=(100,26,46)
    # villi : fingers
    lum=np.zeros((H,W),bool);vy=(Y+4*np.sin(au/9)+sd*2)/7.;fy=vy%1;idx=np.floor(vy).astype(int);L=14+3*np.sin(idx*2.4)+2*np.sin(idx*5.1);tip=w-L*np.sqrt(np.clip(1-((fy-.5)/.47)**2,0,1))
    k=(au<w+7)&(au>=tip);v=.60-.30*np.abs(fy-.42)*1.6+.10*np.clip((w-au)/16,0,1)+.03*n1;q=ramp(np.clip(v,0,.99),hx('6a1c38 a03c54 cc6470 ec948c fcc4ac ffe8d4'),.7);co=(np.abs(fy-.5)<.10)&(au>tip+4);q[co]=(176,44,64);im[k]=q[k]
    lum=au<tip;im[lum]=(44,14,24);e=lum&(cv2.dilate((~lum).astype(np.uint8),np.ones((3,3)))>0);im[e]=(70,14,40)
    # bile gate : a nipple on the left wall with the pipe behind it
    p=bez([(-10,120),(24,132),(52,152),(88,176)],40);dd,t_=polyd(X,Y,p);k=dd<19;v=.5+.16*np.sin(dd*1.5)-.05*(Y-150)/20+.04*n1;im[k]=ramp(np.clip(v,0,.99),hx('541022 86283a b04a50 d07468 eaa088 f8ccb0 fff0dc'),.8)[k];im[(dd>=19)&(dd<20.4)&(X<92)]=(56,10,26);pipe=dd<8.5;im[pipe]=(20,30,8);im[(dd>=8.5)&(dd<10)]=(255,226,190)
    return im,lum,pipe,np.array(p)
a,l,pp,P=bowel();o['bowel']=dict(im=a,lum=l,pipe=pp,P=P)
# ------------------------------------------------ vessel running past the liver cells
def vessel(tis,ln):
    c=172+7*np.sin(Y/80+1);U=X-c;im=tis.copy();k=(np.abs(U)<88);v=.40+.14*np.sin((np.abs(U)+2.4*np.sin(Y/17))/2.4)+.05*n1-.001*U;im[k]=ramp(np.clip(v,0,.99),hx('4a0a1c 7a1e30 a83c44 d0665c ee9a80 fccaa8'),.8)[k];im[k&(np.abs(U)>86.4)]=ln
    k=np.abs(U)<74;y=(Y+14*np.sign(U))/34.;fy=y%1;th=1.2+5*np.exp(-((fy-.5)/.22)**2);im[k]=(255,206,176);im[k&(np.abs(U)<72.6)]=(150,44,66);q=k&(np.abs(U)<73-0)&(np.abs(U)>68-th);im[q]=ramp(np.clip(.62-.25*(fy-.4)+.04*n1,0,.99),hx('7c2440 b04a5c dc7c78 f8b49c ffe2c8'),.7)[q];nu=k&(np.hypot((fy-.5)*34/7.5,(np.abs(U)-66.5)/3.)<1);im[nu]=(90,40,108);im[nu&(fy<.48)]=(150,92,168)
    lum=np.abs(U)<67-th;im[lum]=(48,8,20);e=lum&(np.abs(U)>65.6-th);im[e]=(66,10,30);return im,lum
o['ves']=[dict(zip(('im','lum'),vessel(HE,(60,10,26)))),dict(zip(('im','lum'),vessel(HG,(20,30,20))))]
# ------------------------------------------------ red cells, ray traced, and one that is worn out
def disc(old=0.,f=0):
    r_=np.random.default_rng(3);u=np.linspace(0,1,34);th=np.linspace(0,2*np.pi,61);U_,T_=np.meshgrid(u,th,indexing='ij');h=np.sqrt(np.clip(1-U_**2,0,1))*(.13+.55*U_**2-.30*U_**4)*1.15;R=U_*(1+old*(.10*np.sin(T_*5+1)+.07*np.sin(T_*9)));h=h*(1-.25*old)+old*.05*np.sin(U_*9+T_*3)*U_
    S=Scene()
    for s in(1,-1):
        P=np.stack([R*np.cos(T_),R*np.sin(T_),s*h],-1);S.grid(P if s>0 else P[::-1],np.zeros(P.shape[:2]+(4,)),1)
    return S
RP=hx('30040e 5a0a18 8c1622 b82a2e dc4c40 f47c60 ffb496 ffe4d0');OP=hx('2a1210 4c2418 74402a 9a603c bc8450 d6aa70 ecd09a fff0cc')
def rc(r,old=0.,n=10):
    L=[];S=disc(old);z=int(r*2.3)|1
    for i in range(n):
        Rm=rot(i*360/n*.5+14,28+34*np.sin(i/n*6.283),i*360/n);q=S.cast(R=Rm,c=(0,0,0),w=z,h=z,aon=20,aol=r*.7,scale=r);k=q['m'];v=light(q['N'],q['ao'],None,.30,.20,.62);a=np.zeros((z,z,4),np.uint8);dl=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;a[dl]=(38,4,14,255);a[k,:3]=ramp(np.clip(v,0,.99),RP if not old else OP,.7)[k];L.append(a)
    return L
o['rbc']={r:rc(r) for r in(13,18,25)};o['old']={25:rc(25,1.),18:rc(18,1.)}
# ------------------------------------------------ the nappy, an object on its own
cu,cv_=150,268
def shadeh(h,bump=0.,amb=.10,k=1.):
    gy,gx=np.gradient(gaussian_filter(h,.5));N=np.stack([-gx*k,gy*k,np.ones_like(h)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);ao=np.clip(1-(gaussian_filter(h,7)-h)*.045,.45,1.12);return amb+.72*np.clip(N@RD.LK,0,1)*ao+.10*np.clip(N@RD.HH,0,1)**18
def outline(m):return (cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m
def hw(v,front):av=np.abs(v);return 40+(52-(5 if front else 0))*sst(av,22,98)-3*np.sin(np.clip((av-98)/42,0,1)*np.pi)
def panel(front,inside):
    """front : below the crotch line when open. returned drawn UPWARDS (v grows up) for all, so flips are easy"""
    v=cv_-Y;U=X-cu;top=(146 if not front else 134)+2.5*np.cos(U/16);w=hw(v,front);ruf=np.exp(-((np.abs(v)-34)/40)**2);w=w+2.2*np.sin(v*.62)*ruf;m=(np.abs(U)<w)&(v>=-1)&(v<top)
    if not front:
        ear=(v>92)&(v<128)&(np.abs(U)<112-1.2*np.abs(v-110)*.4);m|=ear
    ed=np.minimum(w-np.abs(U),top-v);h=6*np.sqrt(np.clip(ed/12,0,1))
    if inside:
        core=30+12*sst(v,20,90);h+=7*np.sqrt(np.clip((core-np.abs(U))/14,0,1))*np.sqrt(np.clip((top-16-v)/12,0,1));rg=np.abs(U)-(core+5);h+=5.5*np.exp(-(rg/2.6)**2)*(1+.35*np.sin(v*.8+np.sign(U)))*(v<top-14)
        q=np.hypot(((U+v)/11)%1-.5,((U-v)/11)%1-.5);h-=1.5*np.exp(-(q/.16)**2)*(np.abs(U)<core-2)
    else:
        h+=5*np.exp(-((np.abs(U)-w+7)/5)**2)*np.sin(v*.62)*ruf*.8;h+=2.2*np.sin(U/11+.6*np.sin(v/16))*np.exp(-((v-top+30)/40)**2)+2.6*np.exp(-(U/34)**2)
    h+=1.4*np.sin(U*.52)*(v>top-13)+.35*n1
    vv=shadeh(h);im=ramp(np.clip(vv,0,.99),hx('3e4668 646e92 8e9aba b2bed6 d0daea e6eef6 f6fafd ffffff') if inside else hx('343a5e 5a628a 868eb4 aeb6d2 ced6e6 e6ecf4 f8fafc ffffff'),.75)
    if not inside:   # print : little boats of colour, a landing strip for the tabs
        for gx in range(-4,5):
            for gy in range(0,6):
                x,y=gx*26+(13 if gy%2 else 0),12+gy*21
                if front and y>86:continue
                rr=np.hypot(U-x,v-y);th=np.arctan2(v-y,U-x);st=rr<4.6*(.66+.34*np.cos(5*(th-np.pi/2)));k=m&st;col=[(74,168,190),(236,140,120),(240,190,90)][(gx+gy)%3];im[k]=(im[k]*.25+np.array(col)*.75*np.clip(vv[k]*1.25,.4,1.1)[:,None]).clip(0,255).astype(np.uint8)
        if front:
            k=m&(v>94)&(v<122);z=.42+.52*(vv-.35);im[k]=ramp(np.clip(z+.06*np.sin(U*.9),0,.99),hx('0e4a54 1c7078 3a989c 6cbebc a6ded8 dcf6f0'),.7)[k];im[m&((np.abs(v-94)<.8)|(np.abs(v-122)<.8))]=(250,252,252);kk=m&(np.abs(((U+3)%16)-8)<1)&(v>102)&(v<114);im[kk]=(240,250,250)
    ol=outline(m)&(v>=-1);im[ol]=(30,24,50);return dict(im=im.astype(np.uint8),m=m|ol)
from scipy.ndimage import gaussian_filter
o['nap']=dict(back=panel(False,True),fin=panel(True,True),fout=panel(True,False))
# stool : value + mask, colour chosen in the film
def stool(seed,seedy):
    U=X-cu;V=Y-(cv_-12);th=np.arctan2(V/1.28,U);r=np.random.default_rng(seed);R=1+sum(r.uniform(.03,.075)*np.sin(k*th+r.uniform(0,6.3)) for k in(2,3,5,7));q=np.hypot(U/32,V/45)/R;m=q<1;h=13*np.sqrt(np.clip(1-q**2,0,1))+(3.2 if seedy else 1.7)*noise(H,W,5 if seedy else 8,seed+4)*(q<1)+(1.2 if seedy else .45)*n2
    if seedy:
        for i in range(120):
            a,b=r.uniform(0,6.28),math.sqrt(r.uniform(0,.92));x,y=cu+32*b*math.cos(a),cv_-12+45*b*math.sin(a);d=np.hypot(X-x,Y-y);h=np.maximum(h,h+2.6*np.sqrt(np.clip(1-(d/r.uniform(2.,3.4))**2,0,1)))
    v=shadeh(h*m,k=.8);return dict(v=v.astype('f4'),m=m,ol=outline(m))
o['stool']=dict(ok=stool(5,True),pale=stool(8,False))
# ------------------------------------------------ changing table from above
def table():
    a=(np.sin((X+Y)/26*np.pi)*np.sin((X-Y)/26*np.pi));h=7*np.abs(a)**.45+.25*n1+1.0*n3;v=shadeh(h,k=.9);im=ramp(np.clip(v*.92-.10*np.hypot((X-120)/260,(Y-190)/380),0,.99),hx('0c3234 185254 2a7472 469690 70b6a8 a2d4c2 d2ecdc f2fbf2'),.85)
    st=np.abs(a)<.05;im[st]=(im[st]*.80).astype(np.uint8)
    # raised rim and wood
    for sd in(0,1):
        x=X if sd==0 else W-1-X;k=x<15;v=.35+.55*np.sin(np.clip(x/15,0,1)*np.pi)*(1. if sd==0 else .8);im[k]=ramp(np.clip(v,0,.99),hx('0c3234 1c5c5c 3a8480 68aca0 a4d4c4 dcf2e4'),.7)[k];im[np.abs(x-15)<.8]=(8,36,40)
    k=Y<34;g=.46+.12*np.sin((Y+3*np.sin(X/60)+2*n3)/2.6)+.05*n1;im[k]=ramp(np.clip(g,0,.99),hx('3a1c10 6a3a1e 96602e bc8846 dcb06c f2d49c'),.8)[k];im[(Y>=34)&(Y<37)]=(20,20,30)
    return im
T=table().astype(np.uint8)
def cream_(im,x,y):       # a pot of nappy cream
    M.blob(im,x+4,y+5,25,25,hx('0a2024 0a2024'),(8,30,34));M.blob(im,x,y,24,24,hx('28466a 3e6c9c 5c94c4 8cbce0 c4e0f2 f4fbff'),(16,24,44));M.blob(im,x,y,18,18,hx('8a7a90 b8aabc dcd2dc f2ecf0 ffffff'),(40,60,90),fn=lambda U,V,v:v+.16*np.sin(np.hypot(U,V)*9+np.arctan2(V,U)))
def rect(im,x0,y0,x1,y1,pal,ang=0.):
    c,s=math.cos(ang),math.sin(ang);xc,yc=(x0+x1)/2,(y0+y1)/2;u=(X-xc)*c+(Y-yc)*s;w=-(X-xc)*s+(Y-yc)*c;a,b=(x1-x0)/2,(y1-y0)/2;d=np.minimum(a-np.abs(u),b-np.abs(w));m=d>0;sh=np.roll(np.roll(m,5,0),4,1)&~m;im[sh]=(im[sh]*.55).astype(np.uint8);h=6*np.sqrt(np.clip(d/9,0,1))+.3*n1;v=shadeh(h);im[m]=ramp(np.clip(v,0,.99),hx(pal),.7)[m];im[outline(m)]=(26,22,44);return u,w,m,v
u,w,m,v=rect(T,-30,428,92,560,'5a1a2a 8e3040 c05058 e07c78 f2a89c fcd0c2 ffece2',.22)      # folded towel
for y in(-40,-34,30,36):
    k=m&(np.abs(w-y)<1.6);T[k]=(255,240,230)
u,w,m,v=rect(T,214,420,330,540,'3a4466 6876a0 98a6c8 c0cce2 dfe7f2 f4f8fc ffffff',-.16)   # wipes
k=m&(np.abs(u)<30)&(np.abs(w+14)<18);T[k]=ramp(np.clip(v*.8,0,.99),hx('143a52 1e5c7a 3084a4 54acc6 88ccdc b8e4ea'),.7)[k]
cream_(T,40,66);u,w,m,v=rect(T,206,44,322,92,'3a4466 6876a0 98a6c8 c0cce2 dfe7f2 f4f8fc ffffff',-.05)
for y in(-12,0,12):T[m&(np.abs(w-y)<.9)]=(120,130,168)
o['table']=T;o['nz']=dict(n1=n1.astype('f4'),n2=n2.astype('f4'),n3=n3.astype('f4'),n8=n8.astype('f4'))
pickle.dump(o,open(D+'sec.pkl','wb'))
def nap(im,parts):
    for d in parts:im[d['m']]=d['im'][d['m']]
a=T.copy();nap(a,[o['nap']['back'],o['nap']['fout']]);b=T.copy();f=o['nap']['fin'];fl=lambda z:np.roll(z[::-1],2*cv_-H+1,0);nap(b,[o['nap']['back'],dict(im=fl(f['im']),m=fl(f['m'])&(Y>=cv_))]);c=b.copy()
for z,k,p in((b,'ok','3a3608 645e10 94881c bca830 d8c450 ecdc7c f8ecb0'),(c,'pale','5e564c 8c8274 b2a898 ccc4b4 e0dacc f0ece2 faf8f2')):
    s=o['stool'][k];z[s['ol']]=(70,60,70);z[s['m']]=ramp(np.clip(s['v'],0,.99),hx(p),.7)[s['m']]
z=np.full((H,W,3),(60,20,36),np.uint8);x=20
for L in(o['rbc'][25],o['old'][25],o['rbc'][18],o['rbc'][13]):
    for i,s in enumerate(L):M.spr(z,s,30+(i%5)*60,x+(i//5)*56+20)
    x+=120
R=[np.concatenate([o['duct'][i]['im'] for i in(0,5,9,14)]+[o['bowel']['im']],1),np.concatenate([o['ves'][0]['im'],a,b,c,z],1)]
cv2.imwrite('/tmp/cn/s.png',np.concatenate(R,0)[...,::-1])
