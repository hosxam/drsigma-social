"""brain cells between a vessel (left) and the skull (right), at 26 sizes; plump body cells; one big cell. Distance fields, lit from the upper left"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
O_='/home/claude/px/vid/thirstycells/a/';X,Y=X_,Y_
n2,n5,n12,n30=[noise(H,W,a,b) for a,b in((2,3),(5,4),(12,5),(30,6))]
BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];ker=lambda n:np.ones((n,n),np.uint8)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),ker(n))>0;er=lambda m,n=3:cv2.erode(m.astype(np.uint8),ker(n))>0
gb=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
LX,LY,LZ=-.48,-.60,.64
def lit(h,s=1.):
    gy,gx=np.gradient(h.astype(float));n=np.sqrt((gx*s)**2+(gy*s)**2+1);d=(-gx*s*LX-gy*s*LY+LZ)/n;return np.clip(d,0,1),1/n
def seg(d,a,b,r0,r1):
    v=np.array(b,float)-a;q=np.clip(((X-a[0])*v[0]+(Y-a[1])*v[1])/(v@v),0,1);return np.minimum(d,np.hypot(X-a[0]-q*v[0],Y-a[1]-q*v[1])-(r0+(r1-r0)*q))
def dendrites(c,R,seed,n,L,w,apical=None):
    r=np.random.default_rng(seed);d=np.full((H,W),1e3);A=np.linspace(0,2*np.pi,n,endpoint=False)+r.uniform(-.25,.25,n)+r.uniform(0,6)
    for i,a in enumerate(A):
        p=np.array(c,float)+R*.72*np.array([math.cos(a),math.sin(a)]);l=L*r.uniform(.75,1.25);wi=w*r.uniform(.8,1.2);m=9
        for j in range(m):
            a+=r.uniform(-.28,.28);q=p+l/m*np.array([math.cos(a),math.sin(a)]);k0,k1=(1-j/m),(1-(j+1)/m);d=seg(d,p,q,wi*(.25+.75*k0**1.5),wi*(.25+.75*k1**1.5))
            if j in(3,5):                                       # a branch
                b=a+r.choice([-1,1])*r.uniform(.6,1.);z=q.copy()
                for u in range(4):y=z+l/m*.9*np.array([math.cos(b),math.sin(b)]);b+=r.uniform(-.3,.3);d=seg(d,z,y,wi*.42*(1-u/5),wi*.42*(1-(u+1)/5));z=y
            p=q
    return d
TEAL=hx('04181e 08303a 0e4e58 14707a 2094986 3cb8b4 72d8cc b0f0e0 e8fffa'.replace('2094986','209498'));VIO=hx('140628 2a0e4c 48207a 6a38a8 9058cc b884e8 dcb8fa f6e8ff')
PINK=hx('2c0a18 541626 84283c b04454 d46a6c ec9488 f8bca6 ffe0cc');BONE=hx('3a2a18 6a5232 9a7e52 c4a878 dfcaa0 f2e4c4 fffaec')
CO_=dict(x=0)
def soma(c,R,s,seed,wr,rough=.05):
    """signed distance of a cell body, wrinkled when shrunk"""
    a=np.arctan2(Y-c[1],X-c[0]);r=np.random.default_rng(seed);p=r.uniform(0,6,6)
    k=1+rough*(np.sin(2*a+p[0])+.7*np.sin(3*a+p[1]))+wr*(.045*np.sin(9*a+p[2])+.035*np.sin(14*a+p[3])+.02*np.sin(23*a+p[4]));return np.hypot(X-c[0],Y-c[1])-R*s*k
def paintcell(im,d,c,R,s,pal,seed,nuc,fine=1.,wr=0.,big=False):
    m=d<0;D=np.clip(-d,0,None);Rm=R*s;h=np.sqrt(np.clip(np.minimum(D,Rm)*(2*Rm-np.minimum(D,Rm)),0,None))*(.62 if not big else .42);h=gb(h,1.1);tx=noise(H,W,3 if not big else 6,seed+40);tw=noise(H,W,7 if not big else 15,seed+41)
    h=h+(.9+1.6*wr)*tw*(D>3)+.35*tx;l,nz=lit(h,1.);v=.10+.60*l+.07*tx+.06*tw+.10*np.clip(1-D/ (4*fine),0,1)*(l>.45)
    sh_=np.roll(np.roll(m,int(5*fine),0),int(4*fine),1)&~m;im[sh_]=(im[sh_]*.5).astype(np.uint8);im[m]=ramp(np.clip(v,0,.99),pal,.85)[m]
    im[m&~er(m)]=tuple(int(q*.35) for q in pal[1]);o=er(m)&~er(m,5);q=o&(l>.55);im[q]=np.clip(im[q].astype(int)+34,0,255).astype(np.uint8)
    # small rough spots of the cell body
    if not big:
        g=np.random.default_rng(seed)
        for i in range(26):
            a,rr=g.uniform(0,6.28),R*s*g.uniform(.5,.86);x,y=int(c[0]+rr*math.cos(a)),int(c[1]+rr*math.sin(a))
            if 1<x<W-3 and 1<y<H-3 and m[y,x]:im[y:y+2,x:x+3]=(im[y:y+2,x:x+3]*.72).astype(np.uint8)
    nr=nuc*R*(.86+.14*s);nx,ny=c[0]+.10*R,c[1]-.04*R;dn=np.hypot(X-nx,Y-ny);k=dn<nr;hh=np.sqrt(np.clip(nr*nr-dn*dn,0,None))*.75+.8*tx;l,_=lit(gb(hh,.8));im[dil(k)&~k&m]=(20,6,34);im[k]=ramp(np.clip(.12+.66*l+.10*tw,0,.99),VIO,.85)[k]
    r=nr*.30;dn=np.hypot(X-nx-nr*.12,Y-ny+nr*.08);k=dn<r;im[k]=ramp(np.clip(.75-.5*((X-nx)+(Y-ny))/nr*.6,0,.99),hx('5a1440 a02868 e05894 ffa8c8'),.6)[k]
    return m
def tissue(p,seed):
    f=.36+.10*n30+.08*n12;a=noise(H,W,9,seed)+.5*noise(H,W,18,seed+1);f+=.16*(np.abs(a)<.06)+.08*(np.abs(noise(H,W,6,seed+2))<.08)+.04*n2;return ramp(np.clip(f,0,.99),hx(p),.9)
def lumen(im,x1,wall,seed=3):
    """vessel on the left: plasma up to x1, flat lining cells, basement line"""
    yy=x1+2.5*np.sin(Y/37.)+1.2*np.sin(Y/13.);k=X<yy;u=(X)/(x1);v=.40-.18*np.abs(u-.35)+.07*n12+.05*n30+.04*n2;im[k]=ramp(np.clip(v,0,.99),hx('1c0308 3a0812 5e0e1c 841a28 a62c36 c44648'),.9)[k]
    w=(X>=yy)&(X<yy+wall);s=(Y+4*np.sin(X/5.))%58;q=(X-yy)/wall;b=np.abs(q-.5)*2;v=.72-.32*b-.25*(q-.3)+.06*n2+.05*n5;v=np.where(s<1.6,.05,v);im[w]=ramp(np.clip(v,0,.99),hx('3a0c18 6e1c2c a63a44 d2645e f0947e fcc4a4'),.8)[w]
    e=np.hypot((X-yy-wall*.5)/(wall*.30),(s-30)/11.)<1;im[w&e]=ramp(np.clip(.7-.3*(s-30)/11-.2*q,0,.99),VIO,.7)[w&e];o=w&dil(e,3)&~e;im[o]=(60,10,40);im[(np.abs(X-yy)<.8)|(np.abs(X-yy-wall)<.9)]=(24,4,12)
    g=(X>=yy+wall)&(X<yy+wall+3);im[g]=(196,150,120);im[(np.abs(X-yy-wall-3.4)<.7)]=(24,6,18);return k
CEL=[((132,112),33,1),((184,206),34,2),((126,300),35,3),((182,396),34,4),((196,58),27,5),((126,484),30,6),((190,500),26,9)]
def field(s):
    q=(s-1);im=tissue('0c0618 1c0e30 30194a 46286a 603c8a 8058a8',21);wr=max(0,1-s)*3.2
    surf=233+np.minimum(q,.36)*np.where(q>0,46,26)+4*np.sin(Y/30.)+2*np.sin(Y/11.)
    for c,R,sd in CEL:
        cc=(c[0]+(c[0]-120)*q*.14,c[1]);R_=R
        d=smin(soma(cc,R_,s,sd,wr),dendrites(cc,R_*s,sd,7,58,5.4*(.6+.4*s)),7.);d=np.maximum(d,X-surf+3);d=np.maximum(d,86-X);paintcell(im,d,cc,R_,s,TEAL,sd,.42,1.,wr)
    lumen(im,66,13)
    # surface of the brain, water, dura, bone
    k=X>surf;im[k]=ramp(np.clip(.45+.10*np.sin(Y/9.+X/7.)+.06*n5+.04*n2,0,.99),hx('062a4a 0e4c7c 1c78b0 4ca8d8 96dcf4'),.9)[k];e=(X>surf-4)&(X<=surf);im[e]=ramp(np.clip(.7-.12*(X-surf+4)+.05*n2,0,.99),hx('50202c 8a3c44 c4686a f0a094 fccab8'),.7)[e];im[np.abs(X-surf)<.8]=(24,6,20)
    dx=252+1.5*np.sin(Y/41.);e=(X>=dx)&(X<dx+7);im[e]=ramp(np.clip(.75-.09*(X-dx)+.05*n2,0,.99),hx('3a2440 6a4a6c a07c9c d4b4c8 f6e4ec'),.7)[e];im[np.abs(X-dx)<.8]=(20,8,26)
    e=X>=dx+7;hol=(noise(H,W,7,31)+.4*n5>.42)&(X>dx+17);l,_=lit(gb(np.where(hol,-4,0),1.2));v=.62-.10*np.clip((X-dx-7)/40,0,1)+.05*n2+.06*n12+.35*(l-.64);v=np.where(hol&~dil(~hol),.18+.08*n2,v);im[e]=ramp(np.clip(v,0,.99),BONE,.85)[e];im[np.abs(X-dx-7)<.9]=(40,22,10)
    return im
BCL=[((112,70),1),((166,48),2),((220,82),3),((272,56),4),((138,132),5),((194,140),6),((250,146),7),((110,196),8),((166,206),9),((222,212),10),((276,216),11),((136,270),12),((192,276),13),((248,282),14),((110,334),15),((166,344),16),((220,350),17),((276,346),18),((138,408),19),((194,414),20),((250,418),21),((110,472),22),((166,480),23),((222,484),24),((276,478),25),((300,130),26),((300,290),27),((300,420),28)]
def body(s):
    im=ramp(np.clip(.30+.12*n12+.05*n2+.08*n30,0,.99),hx('180818 2e1230 482048 643462 80507c'),.9);wr=max(0,1-s)*2.4
    for c,sd in BCL:
        d=np.maximum(soma(c,35,s,sd,wr,.06),86-X);paintcell(im,d,c,35,s,PINK,sd,.40,1.,wr)
    lumen(im,66,13);return im
BIG=(150,252);BR=112.
def bigc(s):
    """one brain cell filling the frame; ends in its roots; returns image and the inside mask distance"""
    im=tissue('0c0618 1c0e30 30194a 46286a 603c8a 8058a8',33);wr=max(0,1-s)*2.2;d=smin(soma(BIG,BR,s,7,wr,.035),dendrites(BIG,BR*s,12,7,150,24*(.75+.25*s)),26.);paintcell(im,d,BIG,BR,s,TEAL,7,.34,2.4,wr*.6,True)
    m=d<0;D=-d
    # membrane: two rows of heads
    b=(D>0)&(D<11);a=np.arctan2(Y-BIG[1],X-BIG[0]);u=(a*BR*s/5.2+.0*D)%1
    if True:
        gx,gy=np.gradient(gb(d,1.));t_=(np.floor((X+Y*1.7)/1)%5);im[b]=ramp(np.clip(.34+.05*n2,0,.99),hx('062028 0c3a44 14606a 2c8c90'),.8)[b]
        for lo in(1.2,7.2):
            r=np.hypot((D-lo-1.8)/1.9,((X*.8+Y)%5.2-2.6)/2.1);k=b&(r<1);im[k]=ramp(np.clip(.95-.5*r+.1*n2,0,.99),hx('1c6a70 38a8a4 84e0d0 d8fff4'),.6)[k]
        im[(np.abs(D-11)<.8)]=(4,24,30)
    ins=D>13;g=np.random.default_rng(5);nx,ny=BIG[0]+.1*BR,BIG[1]-.04*BR;nr=.34*BR*(.86+.14*s)
    # folded membranes beside the nucleus
    for i in range(4):
        rr=nr+9+i*8;aa=np.arctan2(Y-ny,X-nx);w=np.abs(np.hypot(X-nx,Y-ny)-rr-2.2*np.sin(aa*7+i*1.3));k=ins&(w<2.3)&(np.sin(aa*2.0+i*.8+.6)>-.25);im[dil(k)&~k&ins]=(6,40,48);im[k]=ramp(np.clip(.85-.22*w-.2*np.sin(aa),0,.99),hx('5a2a08 9c5a14 dc9c30 fcd878'),.7)[k]
    # power houses
    for i in range(9):
        aa=i*.70+.3;rr=BR*s*(.70+.08*math.sin(i*2.7));x,y=BIG[0]+rr*math.cos(aa),BIG[1]+rr*math.sin(aa);th=aa+1.2+.5*math.sin(i);c_,s_=math.cos(th),math.sin(th);p=(X-x)*c_+(Y-y)*s_;q=-(X-x)*s_+(Y-y)*c_;e=(p/14.)**2+(q/6.8)**2;k=ins&(e<1);im[ins&(e<1.35)&~k]=(40,8,20);v=.85-.5*e-.02*(p+q)*1.4;v=np.where(np.abs(q-2.6*np.sin(p*.75))<1.0,.25,v);im[k]=ramp(np.clip(v,0,.99),hx('4a0e1c 8a2432 cc4c44 f48a60 ffc898'),.7)[k]
    return im,np.clip(D,-127,127).astype(np.int8)
if __name__=='__main__':
    if sys.argv[1]=='t':
        a=[field(.76),field(1.),field(1.32),bigc(.8)[0],bigc(1.)[0],body(.95)];cv2.imwrite(O_+'../t/c.png',np.concatenate([np.concatenate(a[:3],1),np.concatenate(a[3:],1)],0)[...,::-1])
    else:
        S_=np.linspace(.74,1.50,30);o=dict(S=S_,field=[field(s) for s in S_]);print('f',flush=True);o['body']=[body(s) for s in S_[:12]];print('b',flush=True);q=[bigc(s) for s in S_[:14]];o['big']=[a for a,_ in q];o['bigD']=[b for _,b in q];pickle.dump(o,open(O_+'cells.pkl','wb'));print('ok')
