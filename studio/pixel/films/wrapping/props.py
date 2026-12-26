"""new pictures for this film: envelope and letter, DNA scraps, chromosome 21, tray, vein, recoloured people. Baked once to a/props.pkl"""
import sys;sys.path[:0]=['/home/claude/px/vid/wrapping','/home/claude/px/vid/pe','/home/claude/px']
from kit import *
from facepe import paint
V_='/home/claude/px/vid/';A_=V_+'wrapping/a/'
ld=lambda p:pickle.load(open(V_+p+'.pkl','rb'))
u8=lambda a:np.clip(a,0,255).astype(np.uint8);X,Y=X_,Y_
def bb(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
OL=(24,12,26)
PAPER=hx('8a6a4a b8946a dcbc8c f0dab0 faeccc fff8e6');ROSE=hx('3a0818 6c1430 a42a4c d04c68 ec7e8c fbb2b0 ffe0d6');PLUM=hx('180a2c 341a58 54308a 7a50b4 a47cd4 ceb0ee')
BLUE=hx('081c4c 123c8c 2468c8 4c9cf0 98d0ff e8f8ff');GOLD=hx('4a2404 8a4c08 cc8414 f4b42c ffe07a fffbe0');BLD=hx('1c0208 38040e 5c0818 80101e a01c2a c0343a d8564e')
def grid(h,w):return np.mgrid[0:h,0:w].astype(float)
def rgba(a,m):return np.dstack([u8(a),m.astype(np.uint8)*255])
def outl(q,n=1):
    q=np.pad(q,((n+1,n+1),(n+1,n+1),(0,0)));m=q[...,3]>0;o=(cv2.dilate(m.astype(np.uint8),np.ones((2*n+1,)*2))>0)&~m;q[o]=OL+(255,);return q
# ---------------------------------------------------------------- envelope, 222 x 146
EW,EH=222,146
def envbase(seed):
    y,x=grid(EH,EW);v=.74+.05*noise(EH,EW,2,seed)+.05*noise(EH,EW,20,seed+1)-.10*(y/EH)+.06*(1-x/EW);return y,x,v
def edge_(v,x,y):
    v=v+.18*(np.minimum(x,y)<2.5)-.26*((EW-1-x<3)|(EH-1-y<3));return v
def airmail(a,x,y):
    d=np.minimum(np.minimum(x,EW-1-x),np.minimum(y,EH-1-y));k=(d>=3)&(d<10);s=((x+y)//9).astype(int)%4;v=.60+.06*noise(EH,EW,3,8)-.14*(y/EH)
    a[k&(s==0)]=ramp(np.clip(v,0,.99),ROSE,.7)[k&(s==0)];a[k&(s==2)]=ramp(np.clip(v-.08,0,.99),PLUM,.7)[k&(s==2)];return a
def front():
    y,x,v=envbase(3);a=u8(ramp(np.clip(edge_(v,x,y),0,.99),PAPER,.8));a=airmail(a,x,y)
    # postage stamp: a small gold leaf, no country, no brand
    a[20:58,174:204]=(120,86,60);a[18:56,172:202]=(250,240,220);yy,xx=grid(32,24);s=ramp(np.clip(.35+.4*np.exp(-(((xx-8)/10)**2+((yy-8)/12)**2)),0,.99),hx('0c4a4c 14706c 2a9c90 6cccb4'),.8);a[21:53,175:199]=u8(s);cv2.ellipse(a,(187,37),(5,11),20,0,360,(250,206,96),-1);cv2.line(a,(183,48),(191,27),(140,84,20),1)
    for i in range(18,58,4):a[i:i+2,172]=(150,116,84);a[i:i+2,201]=(150,116,84)
    q=a.copy();txt(q,(24,40),'MARYAM',VT(48),(40,36,110),'lm');k=(q!=a).any(-1);a[np.roll(k,1,0)]=(206,176,150);a[k]=(40,36,110)
    cv2.line(a,(24,58),(118,55),(40,36,110),1)
    for i,w in enumerate((92,70)):cv2.line(a,(24,74+i*12),(24+w,74+i*12),(150,120,120),1)
    return rgba(a,np.ones((EH,EW),bool))
def back(op=0.,glow=False):
    """flap side. op 0 sealed .. 1 a little lifted. glow = seen against the light, a letter shows through"""
    y,x,v=envbase(5);cx=EW/2;v=v-.05
    side=np.abs(x-cx)/cx;v-=.10*np.exp(-np.abs(y-(EH-6-(EH*.50)*(1-side)))/2.)*(y>40);v+=.05*(y>(EH-6-(EH*.50)*(1-side)))
    tip=lp(86,50,op);f=y<tip*(1-side**1.15)+2;sh=(y<tip*(1-side**1.15)+9+8*op)&~f;v[f]=v[f]+.10-.0011*y[f];a=u8(ramp(np.clip(edge_(v,x,y),0,.99),PAPER,.8));a[sh&(bb(EH,EW)<.7)]=u8(a[sh&(bb(EH,EW)<.7)]*.62)
    e=np.abs(y-(tip*(1-side**1.15)+2))<.9;a[e]=(112,76,52)
    if op<.05:                                             # round paper seal: small heart shape pressed in, rose
        d=np.hypot(x-cx,(y-82));k=d<17+1.2*np.sin(np.arctan2(y-82,x-cx)*9);w=np.clip(.52-.018*((x-cx)+(y-82))+.12*(np.abs(d-12)<1.2),0,.99);a[k]=ramp(w,ROSE,.7)[k];o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;a[o]=(60,10,30)
    return rgba(a,np.ones((EH,EW),bool))
def letter(babe):
    h,w=128,190;y,x=grid(h,w);v=.90+.03*noise(h,w,2,4)-.05*(y/h)-.10*(np.abs(y-64)<1.2);a=u8(ramp(np.clip(v,0,.99),hx('b0a8b8 d0ccd6 e8e6ec f8f8fa ffffff'),.6));b=cv2.resize(babe,(int(babe.shape[1]*.62),int(babe.shape[0]*.62)),interpolation=0);k=b[...,3]>0;by,bx=b.shape[:2];y0,x0=(h-by)//2,(w-bx)//2;l=(b[...,:3]@np.array([.3,.59,.11]))/255.;c=ramp(np.clip(.15+l*.9,0,.99),hx('4a3aa0 6a5cc0 9088d8 b8b4ec dcdcf8'),.8);a[y0:y0+by,x0:x0+bx][k]=c[k];return outl(rgba(a,np.ones((h,w),bool)))
def stamp(s1,s2,col):
    w,h=158,80;a=np.zeros((h,w,3),np.uint8);a[:]=col;cv2.rectangle(a,(4,4),(w-5,h-5),(255,248,232),2);txt(a,(w//2,23),s1,VT(48) if len(s1)<6 else VT(32),(255,248,232),'mm');txt(a,(w//2,55),s2,VT(48) if len(s2)<7 else VT(32),(255,248,232),'mm');n=noise(h,w,1.1,5)>2.0;a[n]=u8(np.array(col)*.72);return outl(rgba(a,np.ones((h,w),bool)))
# ---------------------------------------------------------------- DNA: a cut piece of double helix with frayed ends
def helix(L,r,turns,pal,ph=0.,rot=0.,th=2.6):
    n=int(L+2*r+12);y,x=grid(n,n);c=n/2;co,si=math.cos(rot),math.sin(rot);u=(x-c)*co+(y-c)*si;w=-(x-c)*si+(y-c)*co;q=(u/L+.5);ins=(q>=0)&(q<=1);v=np.zeros((n,n));Z=np.full((n,n),-9.);m=np.zeros((n,n),bool);k_=2*math.pi*turns
    per=L/turns/5.;ru=np.round((u+L/2)/per)*per-L/2;rq=ru/L+.5;a1=k_*rq+ph;w1,w2=r*np.sin(a1),r*np.sin(a1+2.3);k=ins&(np.abs(u-ru)<.95)&(w>np.minimum(w1,w2))&(w<np.maximum(w1,w2));m|=k;v[k]=.56-.12*np.sign(w-(w1+w2)/2)[k];Z[k]=0
    for o in(0,2.3):
        a=k_*q+ph+o;cw=r*np.sin(a);sl=r*k_/L*np.cos(a);d=np.abs(w-cw)/np.sqrt(1+sl*sl);z=np.cos(a);k=ins&(d<th)&(z>Z);v[k]=(.62+.26*z-.10*(w-cw)/th-.18*(d/th)**2)[k];Z[k]=z[k];m|=k
    return outl(rgba(ramp(np.clip(v,0.05,.99),hx('000000') if pal is None else pal,.5),m))
def brick(pal,seed):
    """one counted scrap lying flat: 38 x 9"""
    q=helix(34,3.2,1.6,pal,seed*.9,0.,1.5);ys=np.nonzero(q[...,3].any(1))[0];xs=np.nonzero(q[...,3].any(0))[0];return q[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
# ---------------------------------------------------------------- chromosome 21: small, short arms with satellites, two sister chromatids
def chrom(pal,s=1.):
    h,w=int(62*s),int(40*s);y,x=grid(h,w);y/=s;x/=s;v=np.zeros((h,w));best=np.full((h,w),9.)
    for sg in(-1,1):
        cx=20;P=np.array([(cx+sg*4.4,19),(cx+sg*6.4,30),(cx+sg*8.4,42),(cx+sg*9.6,52)],float);d,_=polyd(x,y,P);d=d/5.0;k=d<best;best=np.minimum(best,d);v[k]=(.70-.30*d*d-.06*(x-(cx+sg*7))/5+.0)[k]
        P=np.array([(cx+sg*4.4,17),(cx+sg*6.2,12)],float);d,_=polyd(x,y,P);d=d/3.8;k=d<best;best=np.minimum(best,d);v[k]=(.74-.28*d*d)[k]
        d=np.hypot(x-(cx+sg*7.4),y-5.2)/2.9;k=d<best;best=np.minimum(best,d);v[k]=(.86-.26*d*d)[k]
    d=np.hypot((x-20)/6.5,(y-18)/3.4);k=d<best;best=np.minimum(best,d);v[k]=.46
    for yb,wd in((27,1.4),(34,3.2),(44,1.3)):v-=.24*(np.abs(y-yb)<wd)
    return outl(rgba(ramp(np.clip(v,.04,.99),pal,.7),best<1.))
def cellbg(r,pal,seed):
    n=2*r+7;y,x=grid(n,n);c=n/2-.5;d=np.hypot(x-c,y-c);v=.44+.07*noise(n,n,5,seed)+.05*noise(n,n,1.6,seed+1)-.0035*((x-c)+(y-c))-.10*(d/r)**4;a=ramp(np.clip(v,0,.99),pal,.9);k=np.abs(d-r)<2.2;a[k]=ramp(np.clip(.78-.004*((x-c)+(y-c)),0,.99),pal,.6)[k];return outl(rgba(a,d<r+2.2))
# ---------------------------------------------------------------- places
def table():
    """walnut desk with a woven teal runner"""
    y,x=Y,X;pl=(x//75).astype(int);g=noise(H,W,3,2,9) if 0 else noise(H,W,3,2);w=np.stack([np.roll(noise(H,W,34,7+i),i*50,0) for i in range(5)]);ww=np.take_along_axis(w,np.clip(pl,0,4)[None],0)[0]
    v=.42+.11*np.sin(x*.55+ww*5.5+.6*np.sin(y/60))*.6+.05*noise(H,W,1.3,4)+.05*g+.06*((pl*7)%3-1)+.16*(1-y/H)-.10*(x/W);a=u8(ramp(np.clip(v,0,.99),hx('1a0c14 34181c 542a22 7a4228 9c5c34 bc7c48'),.9));a[np.abs(x%75-0)<1.2]=(22,10,16)
    k=(y>330+.0*x)&(y<450);s=((x//3+y//3)%2)*.10;t=np.abs(((x/22)%2)-1)+np.abs(((y-330)/20%2)-1);v=.42+s+.05*noise(H,W,2,9)+.16*(1-y/H);c=ramp(np.clip(v,0,.99),hx('062a30 0c464a 146664 2a8c80 5cb8a0'),.8);c[(t<.55)&k]=ramp(np.clip(v+.16,0,.99),GOLD,.8)[(t<.55)&k];c[(np.abs(t-.75)<.10)&k]=ramp(np.clip(v+.1,0,.99),ROSE,.8)[(np.abs(t-.75)<.10)&k]
    z=k;a[z]=u8(c[z]*.86);e=(np.abs(y-334)<2)|(np.abs(y-446)<2);a[e]=(222,176,84);sh=(y>=450)&(y<458)&(BM[:H,:W]<.6) if BM.shape[0]>=H else (y>=450)&(y<456);a[sh]=u8(a[sh]*.5);return a
BMX=np.tile(B8+.5,(66,38))[:H,:W];BM=BMX
def vein():
    im=ld('rhesus/assets_local/bg')['ves'].copy();l=im@np.array([.3,.59,.11]);i=im.astype(int);k=(i[...,2]>i[...,0]+6)&(i[...,1]>i[...,0]+4)&(Y>50)&(Y<425);z=(cv2.morphologyEx((k&(Y>78)&(Y<398)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0)|k
    v=.24+l/255.*.95;a=ramp(np.clip(v,0,.99),BLD,.8);im[z]=u8(a[z]);return im,z
def lab():
    """dark counting bench: brushed steel tray"""
    v=.34+.08*noise(H,W,30,3)+.05*noise(H,W,2,5)+.22*np.exp(-(((X-110)/130)**2+((Y-150)/170)**2));a=u8(ramp(np.clip(v,0,.99),hx('08121e 0e2030 163248 204a62 34687e 5890a0'),.9));g=((X-6)%20<1)|((Y-8)%20<1);a[g&(BM<.5)]=u8(a[g&(BM<.5)]*1.25);return a
def recol(im,k,pal,g=1.,o=0.):l=(im[k]@np.array([.3,.59,.11]))/255.;z=np.zeros(im.shape[:2]);z[k]=l*g+o;im[k]=u8(ramp(np.clip(z,0,.99),pal,.7)[k]);return im
def people():
    he=ld('twodates/a/her')['face'];im=he['im'].copy();m,f=he['m'],he['face'];i=im.astype(int);R,G,B=i[...,0],i[...,1],i[...,2];dress=m&(B>R+18)&(Y>380);hij=m&~cv2.dilate(f.astype(np.uint8),np.ones((3,3))).astype(bool)&~dress&~((B>R-4)&(R<150)&(Y<200))
    im=recol(im,hij&(i.sum(-1)>90),ROSE,.92,-.02);im=recol(im,dress,PLUM,1.05,0);fr=[]
    for nm,(eye,wor,gz,sm) in dict(ask=(.95,.45,(0,.0),.0),down=(.62,.35,(0,-.5),.0),calm=(.95,.12,(0,0),.22),soft=(.9,.05,(0,0),.4),blink=(.06,.2,(0,0),.12)).items():fr.append((nm,u8(paint(im,he['P'],f,eye,wor,gz,1.,0.,sm,0.,.25))))
    cl_=[]
    for c in ld('slowwires/a/clin'):
        c=c.copy();i=c.astype(int);k=(X<100)&(Y>160)&(Y<246)&(i.min(-1)>86)&(np.abs(i[...,0]-i[...,2])<40)&(i[...,2]>=i[...,0]-6);k&=np.where(Y<190,np.hypot(X-63,Y-184)<21,(np.abs(X-66)<30)&(Y<246));c=recol(c,k,ROSE,.95,-.05);cl_.append(c)
    return dict(face=dict(fr),m=m,clin=cl_)
def arm():
    """her forearm from the left with a plum sleeve; g0 reaching, g1 hesitating"""
    h=ld('coveredexit/a/hands');o=[]
    for n in('g0','g1'):
        s=h[n];a,m=(s['im'],s['m']) if isinstance(s,dict) else (s[...,:3],s[...,3]>0) if isinstance(s,np.ndarray) else s[:2];a=a.copy();m=m.astype(bool).copy();y,x=grid(*m.shape);q=a.copy();l=(a@np.array([.3,.59,.11]))/255.
        # warmer, darker skin like her face
        a=u8(a*np.array([.86,.74,.68]));cuff=96+3*np.sin(y/5.);k=cv2.dilate(m.astype(np.uint8),np.ones((13,3)))>0;k&=x<cuff;v=np.zeros(m.shape)
        ys=np.nonzero(k[:,20])[0];
        for c in range(int(cuff.max())+1):
            r=np.nonzero(k[:,c])[0]
            if len(r):t=(np.arange(r[0],r[-1]+1)-r[0])/max(1,len(r)-1);v[r[0]:r[-1]+1,c]=.80-.62*t**1.3
        v+=.10*np.sin(x/5.+y/9.+1.5*noise(*m.shape,14,3))+.03*noise(*m.shape,1.5,2);v-=.18*(np.abs(x-cuff+9)<1.2);v+=.12*(x>cuff-8);a[k]=ramp(np.clip(v,0.02,.99),PLUM,.8)[k];o.append(outl(rgba(a,m|k)))
    return o
def syr():
    I=np.zeros((60,340,3),np.uint8);I[:]=(1,2,3);o=[]
    for p,c in((.98,None),(.55,None),(.30,None),(.8,'t'),(.62,'t')):
        b=I.copy();syringe(b,130,30,p)
        if c:k=(b==(255,206,120)).all(-1);b[k]=(226,120,120);k=(b==(255,240,200)).all(-1);b[k]=(250,190,180)
        k=(b!=(1,2,3)).any(-1);b[29:32,4:122]=(206,218,230);b[29,4:122]=(250,252,255);b[31,4:122]=(110,124,146);k[29:32,4:122]=True;b,k=b[:,32:],k[:,32:];o.append(outl(rgba(b,k)))
    return o
def bake():
    fe=ld('twodates/a/fet')['big'];b=fe[0][0];ys,xs=np.nonzero(b[...,3]);bb_=b[ys.min():ys.max()+1,xs.min():xs.max()+1]
    P=dict(front=front(),back=back(),lift=back(1.),letter=letter(bb_),hi=stamp('HIGH','CHANCE',(222,108,24)),table=table(),vein=vein(),lab=lab(),ppl=people(),arm=arm(),syr=syr(),babe=[outl(rgba(f[0][...,:3],f[0][...,3]>0))[2:-2,2:-2] for f in fe],
     dna={k:[helix(30,5.2,1.25,p,j*.8,j*math.pi/8+.2,1.9) for j in range(8)] for k,p in(('b',BLUE),('g',GOLD))},big={k:[helix(92,14,1.5,p,j*2*math.pi/12,-.35,4.4) for j in range(12)] for k,p in(('b',BLUE),('g',GOLD))},
     br={k:[brick(p,j) for j in range(4)] for k,p in(('b',BLUE),('g',GOLD))},chr={k:chrom(p,1.) for k,p in(('g',GOLD),('t',hx('062a30 0c5a5c 169088 3cc4ac 94ecd0 eafff4')))},cellp=cellbg(60,hx('2c0c24 541a3c 86304e b04c62 d47c80 f0b0a4'),3),cellb=cellbg(60,hx('10103a 1e2260 343c8c 5060b0 7c90cc b0c4e4'),6))
    pickle.dump(P,open(A_+'props.pkl','wb'));return P
if __name__=='__main__':
    P=bake();sys.argv=['','/home/claude/px/vid/wrapping/d4.png',A_+'props.pkl'];exec(open(V_+'wrapping/dump.py').read())
