"""painted cut-aways: wall of the aorta lengthways and as a ring, the belly slice, the ultrasound picture"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
A_='/home/claude/px/vid/jumpremote/a/'
X0,Y0=X_,Y_;BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
MED=hx('2a0610 4c0e1a 721a24 982c30 ba443c d4644e e88a6a f6b48e ffdab8');ELA=hx('5a2c0a 9a5a14 d0902a f0c050 ffe896');INT=hx('6a1e2c a4444a d07a70 f0b09c ffdcc8');ADV=hx('3a1a1c 64343a 8e5454 b47c74 d2a698 ecccba fdeadc')
LUMP=hx('12020a 1e0410 2c0818 3c0c1e 500f24 66142a');FATP=hx('3a2006 6a420e 9c6c1c c89634 e6bc56 f8dc8a fff2c4')
N1=noise(H,W,3,3);N2=noise(H,W,9,5);N3=noise(H,W,1.4,8)
def fatbg():
    r=np.random.default_rng(6);P=[(x*24+(y%2)*12+r.uniform(-5,5),y*21+r.uniform(-5,5)) for y in range(-1,27) for x in range(-1,14)];P=np.array(P);D=np.full((H,W),1e9);D2=D.copy();I=np.zeros((H,W),int)
    for i,(x,y) in enumerate(P):d=np.hypot(X0-x,(Y0-y)*1.05);n=d<D;D2=np.where(n,D,np.minimum(D2,d));I=np.where(n,i,I);D=np.where(n,d,D)
    e=D2-D;px,py=P[I,0],P[I,1];v=.62-.022*(X0-px)-.026*(Y0-py)+.03*N1;v=np.where(np.hypot(X0-px+4,Y0-py+4)<2.4,.95,v);im=ramp(np.clip(v,.12,.97),FATP,.9);im[e<2.6]=(52,20,24);im[(e>=2.6)&(e<4.0)&(BB<.6)]=(120,70,24);return (im*np.array([.80,.64,.50])).astype(np.uint8)
FAT=fatbg()
def layers(im,d,u,side,weak,T,crack=None):
    """d: 0 inner surface .. 1 outer; u: length along the wall in px; paints the wall"""
    k=(d>=0)&(d<1);wv=.030*np.sin(u*.10+side*2)+.018*np.sin(u*.23+1)
    m=k&(d>=.10)&(d<.70);q=(d-.10+wv*.6)/.60*6;f=q-np.floor(q);L=np.floor(q);mus=.50+.24*np.cos((f-.42)*6.28)*.8+.07*N3+.10*np.sin(u*.42+L*2.1)+.05*N2-.16*weak*(N2>.2);im[m]=ramp(np.clip(mus,.02,.98),MED,.9)[m]
    nu=m&(np.abs(f-.45)<.20)&(((u+L*17)%31)<9);im[nu]=(70,34,104);im[nu&(f<.42)]=(118,74,150)
    brk=np.sin(u*.075+L*2.7+side)+.8*np.sin(u*.19+L*1.3)+.5*N2;el=m&((f<.20)|(f>.90))&(brk<2.1-3.1*weak);im[el]=ramp(np.clip(.55+.3*np.sin(u*.3+L)+.1*N3,0,.99),ELA,.8)[el]
    a=k&(d>=.70);v=.48+.20*np.sin(d*T*1.5+u*.14+1.6*np.sin(u*.05))+.10*np.sin(u*.33-d*22)+.05*N3;im[a]=ramp(np.clip(v,.03,.98),ADV,.9)[a]
    i=k&(d<.10);v=.60+.25*np.sin(u*.36)+.05*N3;im[i]=ramp(np.clip(v,.05,.98),INT,.8)[i];im[i&((u%17.5)<4)&(d>.02)&(d<.08)]=(92,40,110)
    e=((d>-.030)&(d<0))|((d>1)&(d<1.055));im[e]=(22,4,12);hl=k&(d>.93);im[hl&(BB<.5)]=(255,232,214)
    return k
def geom(bw,b,weak):
    G=np.exp(-((Y0-255)/105)**2);w=41+(bw*62+b*(2.5+7*weak))*G+1.6*np.sin(Y0*.045);T=36*(1-.42*bw*G)-b*1.5*G;return w,T
def halfw(y,bw,b,weak):G=math.exp(-((y-255)/105)**2);return 41+(bw*62+b*(2.5+7*weak))*G,36*(1-.42*bw*G)
_r=np.random.default_rng(12);RC=[(_r.uniform(-1,1),_r.uniform(0,1),_r.uniform(.8,1.2),int(_r.integers(8)),int(_r.uniform()<.4)) for _ in range(84)]
def flow(t,rate=1.33):
    """distance the blood has moved: a push with every beat"""
    p=t*rate;n=math.floor(p);f=p-n;return (n+1-(1-f)**2.6)*150/1.33*1.33+t*26
def redcells(im,t,wf,n=84,front=None):
    F=flow(t)
    for i,(a,s,v,j,l) in enumerate(RC[:n]):
        y=(s*620+F*v*(1.15-.55*a*a))%620-50;w=wf(y);x=150+a*(w-9)+2*math.sin(t*2+i);sp=RB[l][(j+int(t*5*v))%8] if isinstance(RB[l],(list,tuple)) else RB[l]
        M.spr(im,sp,x,y)
def longsec(t,bw=0.,b=0.,weak=0.,tear=0.):
    im=FAT.copy();w,T=geom(bw,b,weak);s=np.where(X0>150,1,-1);d=(np.abs(X0-150)-w)/T;k=d<0;v=.55-.35*(np.abs(X0-150)/w)+.09*N2+.05*np.sin(Y0*.05-t*9);im[k]=ramp(np.clip(v,.02,.97),LUMP,.9)[k]
    redcells(im,t,lambda y:halfw(y,bw,b,weak)[0]);layers(im,d,Y0+s*40,s,weak,T)
    if tear>0:
        yc=250;j=5.5*np.sin(np.floor((X0-150)/5)*2.3)+3*np.sin(np.floor((X0-150)/9)*1.7);g=(X0>150)&(d>-.04)&(d<1.35);wd=(2+10*tear)*(1.15-.35*d);c=np.abs(Y0-yc-j);k=g&(d<1.35*tear+.05)&(c<wd);im[k]=(96,10,26);im[k&(BB<.45)]=(150,22,34);e=g&(d<1.35*tear+.05)&(c>=wd)&(c<wd+2);im[e]=(24,2,10)
        for i in range(15):
            a,q,v_,jj,l=RC[i];u=(t*1.5*v_+q)%1;ww,TT=halfw(yc,bw,b,weak);x=150+ww-14+u*(TT+46)*tear;M.spr(im,RB[l][(jj+int(t*6))%8] if isinstance(RB[l],(list,tuple)) else RB[l],x,yc+a*(6+16*u*u)+5.5*math.sin(math.floor((x-150)/5)*2.3)*.5)
    return im
def ring(t,r,b=0.,weak=.8,cx=150,cy=236,T=None,base=None):
    im=(FAT if base is None else base).copy();r=r+b*(2+.06*r);T=(30-.13*(r-40)) if T is None else T;dx,dy=X0-cx,Y0-cy;an=np.arctan2(dy,dx);R=np.hypot(dx,dy)-1.2*np.sin(an*3+1);d=(R-r)/T;k=d<0;im[k]=ramp(np.clip(.62-.40*(R/r)**2+.08*N2,.02,.97),LUMP,.9)[k]
    n=int(26*(r/60)**1.5)
    for i,(a,s,v,j,l) in enumerate(RC[:n]):
        q=s*6.283+t*.5*v;rr=abs(a)**.6*(r-9);M.spr(im,RB[l][(j+int(t*4*v))%8] if isinstance(RB[l],(list,tuple)) else RB[l],cx+rr*math.cos(q),cy+rr*math.sin(q))
    layers(im,d,an*r*1.0+400,1,weak,T);return im,r,T
def arrow(im,x,y,a,L,col=(255,232,120),w=5,ol=(40,14,16)):
    """arrow starting at x,y, direction a, length L"""
    if L<5:return
    u=np.array([math.cos(a),math.sin(a)]);n=np.array([-u[1],u[0]]);h=min(L*.55,w*1.9);p=np.array([x,y],float);q=np.array([p+n*w*.42,p+u*(L-h)+n*w*.42,p+u*(L-h)+n*w*1.25,p+u*L,p+u*(L-h)-n*w*1.25,p+u*(L-h)-n*w*.42,p-n*w*.42]).round().astype(np.int32);cv2.fillPoly(im,[q],col);cv2.polylines(im,[q],True,ol,1)
# ---------------------------------------------------------------- ultrasound
USP=hx('020308 080b14 121824 1e2838 2e3c50 44566c 60748a 8294a8 a8b6c4 ccd6de eef3f6')
AP=(150,34);_dx,_dy=X0-AP[0],Y0-AP[1];_R=np.hypot(_dx,_dy);_A=np.degrees(np.arctan2(_dx,_dy));FAN=(np.abs(_A)<37)&(_R>52)&(_R<388)
def _spk(s):
    r=np.random.default_rng(s);g=r.standard_normal((400,220));from scipy.ndimage import gaussian_filter as gf;a=gf(g,(.8,1.6));a/=a.std();b=gf(r.standard_normal((400,220)),(3,9));b/=b.std();i=np.clip(_R.astype(int),0,399);j=np.clip(((_A+40)*2.7).astype(int),0,219);return a[i,j],b[i,j]
SPK=[_spk(s) for s in range(4)]
def us(t,r,b=0.,full=False,cx=152,cy=214):
    """black round aorta in front of the bright bow of the spine"""
    a,_=SPK[int(t*9)%4];_,lo=SPK[0];rr=r+b*(1.5+.05*r);v=.34+.10*lo-.00035*_R
    for q,w_,g in((60,3,.42),(72,5,.16),(84,2.5,.30),(104,3,.22)):v+=g*np.exp(-((_R-q-2*np.sin(_A*.2))/w_)**2)
    sy=cy+r+30;D=np.hypot((X0-150)/1.25,Y0-(sy+24));bone=np.exp(-((D-26)/3.4)**2)*(Y0<sy+20);v+=.75*bone;sh=(np.abs(X0-150-(X0-150)*0)<32+.10*(Y0-sy))&((D<23)|(Y0>sy+24));v=np.where(sh,v*.20,v)
    e=np.hypot((X0-(cx-r-26))/1.35,(Y0-(cy+14)))-11-1.5*math.sin(t*2);v=np.where(e<0,.05,v)+.22*np.exp(-(e/2.2)**2)
    an=np.arctan2(Y0-cy,X0-cx);d=np.hypot(X0-cx,Y0-cy)-rr-1.2*np.sin(an*3+.6);v=np.where(d<0,.045+.05*np.exp(-((d+4)/5)**2),v)+.52*np.exp(-((d-1.5)/2.6)**2)*(.75+.25*np.abs(np.sin(an)))
    v=v*(1+.34*a*(v>.03))+.012*a;im=np.zeros((H,W,3),np.uint8);im[:]=(6,8,14);p=ramp(np.clip(v,0,.985),USP,.8);im[FAN]=p[FAN];return im,rr
def caliper(im,cx,cy,r,q,col=(255,226,80)):
    """two crosses that close on the outer walls, dotted line between"""
    s=lp(46,0,q);y0,y1=int(cy-r-3-s),int(cy+r+3+s)
    for y in(y0,y1):cv2.line(im,(cx-6,y),(cx+6,y),(20,14,6),3);cv2.line(im,(cx,y-6),(cx,y+6),(20,14,6),3);cv2.line(im,(cx-6,y),(cx+6,y),col,1);cv2.line(im,(cx,y-6),(cx,y+6),col,1)
    if q>.9:
        for y in range(y0+9,y1-7,5):im[y:y+2,cx]=col
if __name__=='__main__':
    import time;t0=time.time();S_=[]
    S_.append(longsec(1.,0,0,0));S_.append(longsec(1.2,.35,1,1.));S_.append(longsec(1.4,1.,.5,1.,1.));print(time.time()-t0)
    a,r,T=ring(1.,46);S_.append(a);a,r,T=ring(1.,98)
    for i in range(6):q=i/6*6.283+.3;arrow(a,150+(r+T*.5)*math.cos(q),236+(r+T*.5)*math.sin(q),q+1.57,46)
    S_.append(a);a,r=us(1.,34);caliper(a,152,214,r,1.);S_.append(a);a,r=us(1.,66);S_.append(a);print(time.time()-t0)
    cv2.imwrite('/home/claude/px/vid/jumpremote/w/sec.png',cv2.resize(np.concatenate(S_,1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
