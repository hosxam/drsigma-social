"""the skin cut open. cells are born at the wavy bottom, ride up, flatten, let go. kind H healthy, P his"""
import sys;sys.path[:0]=['/home/claude/px']
from kit import *
import os
from scipy.ndimage import gaussian_filter
D_='/home/claude/px/vid/fourdayskin/'
BMW=np.tile(B8+.5,(66,38))[:H,:W]
def stamp(v,s,x,y):
    a,m=s;h,w=m.shape;x=int(round(x))-w//2;y=int(round(y))-h//2;a0,b0,c0,d0=max(0,y),min(v.shape[0],y+h),max(0,x),min(v.shape[1],x+w)
    if a0<b0 and c0<d0:q=v[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x];q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
# ------------------------------------------------ one cell
def cellspr(w,h,pal,line,var,nuc=0.,npal=None,gran=0.,p=2.6,hl=.0):
    n=int(max(w,h)/2)+4;hh,ww=int(h*.56)+4,int(w*.56)+4;Y,X=np.mgrid[-hh:hh+1,-ww:ww+1].astype(float);r=np.random.default_rng(var*7+1);a=np.arctan2(Y/h,X/w);wob=1+.05*np.sin(3*a+r.uniform(0,6))+.04*np.sin(5*a+r.uniform(0,6))
    U,V=X/(w/2*wob),Y/(h/2*wob);d=(np.abs(U)**p+np.abs(V)**p)**(1/p);m=d<1;nz=np.sqrt(np.clip(1-d*d,0,1));v=.50+.30*(-U*.45-V*.75)+.26*(nz-.55)+hl+.03*r.standard_normal(d.shape)
    v-=.20*np.clip((d-.80)/.2,0,1);im=ramp(np.clip(v,0,.99),pal,.7)
    if gran>0:g=(gaussian_filter(r.standard_normal(d.shape),.7)>.40-.1*gran)&(d<.85);im[g]=pal[0]
    if nuc>0:
        nx,ny=r.uniform(-.06,.06)*w,r.uniform(-.06,.06)*h;e=((X-nx)/(w*.5*nuc))**2+((Y-ny)/(h*.5*nuc))**2;k=e<1;nv=.45+.35*(-(X-nx)/(w*nuc)-(Y-ny)/(h*nuc)*1.3)+.10*r.standard_normal(d.shape);im[k&m]=ramp(np.clip(nv,0,.99),npal,.6)[k&m];k=(e>=1)&(e<1.35+3/max(3,h*nuc));im[k&m]=npal[0]
    o=(d>=1)&(d<1+2.6/min(w,h)+.02);im[o]=line;return im,m|o
NP=hx('1c1040 34206c 52389a 7a5cc4 a88ae4 d6c2fa')
NPp=hx('24083c 460f5c 6c1f86 9840ae c26cd0 ecaef0')
PAL=[hx('4a2264 713a8c 9a58ae be7cc6 dca4da f2cdec'),hx('6a2a60 984884 c26aa0 e090b8 f4b8cc fddde2'),hx('74304c a44c64 cc7078 e89a92 f8c2b0 fee4d4'),hx('8a4c4c b4766a d6a288 ecc8a6 f8e2c4 fff6e2')]
PAP=[hx('5a1450 8c2468 b83c80 dc6098 f48eb2 fdc4d2'),hx('74183e a42c50 cf4a62 ec7278 fb9e94 ffd0c0'),hx('843246 b0505e d47a7e eaa4a0 f6c8c0 fee8e0'),hx('5c5874 83829c a9abbe cacdd8 e4e6ea fafaf8')]
GOLDc=[hx('8a5408 bc7c10 e8ac24 ffd048 ffe88c fffbd8')]*4
mixp=lambda A,B,k:(A*(1-k)+B*k)
def pick(P,f):i=min(2,int(f*3));return mixp(P[i].astype(float),P[i+1].astype(float),f*3-i)
HN=[25]+[23]*7+[19,15,12,9]+[5]*12;NH=len(HN)
PN=[25]+[23]*6+[21,18,15,12,10,9,8];NP_=len(PN)
def prof(n,HN,flat):
    """row height, width, stage 0..1, nucleus"""
    n=float(np.clip(n,0,len(HN)-1));h=float(np.interp(n,range(len(HN)),HN))
    if flat:f=float(np.interp(n,[0,2,7,11,13,24],[0,.22,.40,.70,1,1]));return h,float(np.interp(n,[0,2,7,11,13],[21,25,27,38,46])),f,float(np.interp(n,[0,7,11,12.2,12.6],[.64,.50,.40,.28,0]))
    f=float(np.interp(n,[0,2,6,9,13],[0,.25,.52,.75,1]));return h,float(np.interp(n,[0,2,7,13],[21,25,27,42])),f,float(np.interp(n,[0,7,13],[.66,.58,.46]))
ST=3                                      # sprite steps per row
def _mk():
    S={}
    for kd,HNx,fl,P,np_ in(('H',HN,True,PAL,NP),('P',PN,False,PAP,NPp),('C',PN,False,PAL,NP),('GH',HN,True,GOLDc,NP),('GP',PN,False,GOLDc,NPp)):
        L=[]
        for i in range((len(HNx)-1)*ST+1):
            h,w,f,nu=prof(i/ST,HNx,fl);pal=pick(P,f).astype(np.uint8);g=1. if fl and .55<f<.95 else 0;L.append([cellspr(w+1.5,h+1.8,pal,tuple(int(c*.45) for c in pal[0]),v,nu,hx('5a1c04 8c3408 b85010 dc7820 f4a850 ffd898') if kd[0]=='G' else np_,g,2.6 if f<.6 else 2.2) for v in range(4)])
        S[kd]=L
    S['flk']=[[cellspr(w,h,pal,tuple(int(c*.55) for c in pal[0]),v,0,None,0,2.) for v in range(4)] for w,h,pal in((34,5,PAL[3]),(24,8,PAL[3]),(12,9,PAL[3]),(26,6,PAL[3]))]
    S['plt']=[cellspr(w,9,PAP[3],(60,56,86),v,.30 if v%2 else 0,hx('4a4468 6c6690 9490b4 b8b6d0'),0,2.4,.10) for v,w in enumerate((52,46,58,50,44,56))]
    S['pfl']=[[cellspr(w,h,PAP[3],(60,56,86),v,0,None,0,2.,.1) for v in range(4)] for w,h in((38,7),(28,11),(14,12),(30,9))]
    # immune cells
    I=[]
    for v in range(4):
        for R in(13,14.5,16):
            n=int(R)+4;Y,X=np.mgrid[-n:n+1,-n:n+1].astype(float);r=np.random.default_rng(v);a=np.arctan2(Y,X);rr=R*(1+.055*np.sin(9*a+v)+.035*np.sin(14*a+v*2));d=np.hypot(X,Y)/rr;m=d<1;q=gaussian_filter(r.standard_normal(d.shape),1.3);q/=q.std();vv=.5+.36*(-X/R*.5-Y/R*.75)+.25*(np.sqrt(np.clip(1-d*d,0,1))-.6)+.07*q;im=ramp(np.clip(vv,0,.99),hx('04283c 0a4c62 127c8c 2aaeb4 6adcd4 c4fff2'),.7);e=np.hypot(X-1,Y-1)/(R*.66);k=e<1;im[k]=ramp(np.clip(vv*.85+.05*q,0,.99),hx('0c1448 1c2c78 3450a8 5a7cd0 8eaeee c8dcff'),.7)[k];im[(e>=1)&(e<1.1)]=(8,16,60);o=(d>=1)&(d<1+1.7/R);im[o]=(4,18,34);I.append((im,m|o))
    S['imm']=I;return S
# ------------------------------------------------ static backdrops
def yb(x,k):x=np.asarray(x,float);return (398 if k=='H' else 404)+(13 if k=='H' else 33)*np.cos(2*np.pi*x/100)+3*np.sin(x/13.)
def ys(x,k):x=np.asarray(x,float);return (100 if k=='H' else 146)+3*np.sin(x/21.)+2*np.sin(x/8.+1)
CUM={'H':np.r_[0,np.cumsum(HN)],'P':np.r_[0,np.cumsum(PN)]}
def ypos(n,x,k,cm=0.):c=CUM[k];f=np.interp(n,range(len(c)),c)/c[-1];b=yb(x,k);b=b*(1-cm)+yb(x,'H')*cm if cm else b;return b*(1-f)+ys(x,k)*f
def loop(xc,k):
    w=8 if k=='H' else 14;t=float(yb(xc,k))+(20 if k=='H' else 25);q=0 if k=='H' else 7;return bez([(xc-w,540),(xc-w-q,470),(xc-w+q*1.5,t+20),(xc,t-16),(xc+w-q,t+20),(xc+w+q*1.5,470),(xc+w,540)],36)
LX=(50,150,250);LPS={k:[loop(x,k) for x in LX] for k in'HP'}
def _bk(k):
    v=.62+.30*np.clip(1-Y_/260,0,1)+.05*noise(H,W,24,5);im=ramp(np.clip(v,0,.99),hx('5ea6a4 7cbcb4 9acfc2 b8e0d0 d2eee0 eafaf0') if k=='H' else hx('8a86b4 a29ec6 bab6d6 d0cde4 e4e2f0 f6f5fa'),.9)
    n1=noise(H,W,1.2,3);n2=noise(H,W,7,4);b=yb(X_,k);der=Y_>b+4;P=hx('7a2c44 a04a5c c26a74 dc9090 f0b6ae fcdccf') if k=='H' else hx('6e1430 98243c c03c4c de6060 f28c80 fdbcaa');im[der]=ramp(np.clip(.52+.10*n2+.05*n1-.0010*(Y_-400),0,.99),P,.9)[der]
    r=np.random.default_rng(8)
    for i in range(150):
        x0,y0=r.uniform(-50,W),r.uniform(410,H+10);L=r.uniform(30,80);a=r.uniform(-.3,.3);q=np.round(bez([(x0,y0),(x0+L*.3,y0+L*a+r.uniform(-7,7)),(x0+L*.7,y0+L*a+r.uniform(-7,7)),(x0+L,y0+L*a)],8)).astype(np.int32);L_=np.zeros((H,W),np.uint8);cv2.polylines(L_,[q],False,1,1 if i%3 else 2);z=(L_>0)&(Y_>b+15);im[z]=tuple(P[4 if i%2 else 1])
    d=np.min([polyd(X_,Y_,q)[0] for q in LPS[k]],0)-(4.6 if k=='H' else 9.)
    if k=='P':z=(BMW<np.exp(-np.maximum(d,0)/16)*.75)&(Y_>b+6)&(d>3);im[z]=np.clip(im[z]*.6+np.array([240,50,50])*.4,0,255).astype(np.uint8)
    gy,gx=np.gradient(d);Lg=-(gx*-.6+gy*-.75);wl=(d<3.4)&(d>=0);im[wl]=ramp(np.clip(.55+.32*Lg,0,.99),hx('5a0c1c 8c2030 c04848 e87c70 fcb4a0'),.7)[wl];im[(d<4.6)&(d>=3.4)]=(56,8,22);z=d<0;im[z]=ramp(np.clip(.45+.12*n2,0,.99),hx('2c040e 4a0a16 741222 9a1e2c'),.8)[z];im[(d<0)&(d>-1.2)]=(44,6,18)
    ep=(Y_<=b+12)&(Y_>ys(X_,k)+13);im[ep]=ramp(np.clip(.4+.12*n1+.10*n2,0,.99),hx('3a1a52 5a2c70 7c448c a064a4') if k=='H' else hx('4a1048 741c5c a03468 c8507c'),.8)[ep]
    e=np.abs(Y_-b-14);im[e<3.2]=(250,214,150);im[(e<4.4)&(e>=3.2)]=(110,40,50);im[(e<3.2)&(Y_<b+12.8)]=(255,240,196);return im
def load():
    f=D_+'a/tow.pkl'
    if os.path.exists(f) and '-b' not in sys.argv:return pickle.load(open(f,'rb'))
    d=dict(S=_mk(),B={k:_bk(k) for k in'HP'});pickle.dump(d,open(f,'wb'));return d
_T=load();S,BK_=_T['S'],_T['B']
RBs=[cv2.resize(a,None,fx=.62,fy=.62,interpolation=0) for a in RB[0]];RBb=[cv2.resize(a,None,fx=.9,fy=.9,interpolation=0) for a in RB[0]]
_g=np.random.default_rng(3)
COLS=[(x,_g.uniform(0,1),int(_g.integers(4)),_g.uniform(-2,2)) for x in range(-10,322,21)]
IMM=[(100,470,0),(200,474,1),(6,476,2),(296,468,3),(76,506,1),(222,506,0),(126,498,2),(176,508,3),(24,508,0),(272,506,2)]
XTR=[(100,446,3),(200,448,2),(128,476,1),(172,482,0),(72,478,2),(228,480,1),(54,500,3),(246,500,2),(4,450,1),(298,444,0),(150,500,1)]
def blood(im,t,k,sp=1.):
    for j,q in enumerate(LPS[k]):
        n=7 if k=='H' else 12
        for i in range(n):
            u=((t*(.16 if k=='H' else .34)*sp+i/n+j*.13)%1)*(len(q)-1);a=q[int(u)]*(1-u%1)+q[min(len(q)-1,int(u)+1)]*(u%1);M.spr(im,(RBs if k=='H' else RBb)[int(i+t*2)%8],a[0]+(0 if k=='H' else 2.5*math.sin(i*2.1)),a[1])
def flake(im,key,x,y,t,i):
    L=S[key];a=int((t*3+i*1.7)%4);stamp(im,L[a][i%4],x,y)
def tower(k,ph,t,gold=None,pile=0.,shout=0.,crowd=0.,calm=0.,shed=1.,imm=1.,far=0.,squash=0.):
    """ph: rows climbed so far. gold=(column, row index born at phase ph0): the one we follow. pile 0..1 scale on the roof"""
    im=BK_[k].copy()
    if calm>0:z=(BMW<calm)&(Y_>300);im[z]=BK_['H'][z]
    blood(im,t,k if calm<.5 else 'H',1.);SP=S[k];G=S['G'+k];N=len(SP)//ST;gp=None
    # shed flakes over the healthy roof
    if k=='H' and shed>0:
        for i in range(12):
            u=(t*.22+i*.083*5)%1;x=(i*67+13)%300+18*math.sin(t*.9+i)+u*24;y=float(ys(x,k))-6-u*96
            if u<.92*shed:flake(im,'flk',x,y,t,i)
    if k=='P' and calm>.05:
        for i in range(int(16*calm)):
            u=(t*.45+i*.137)%1;x=(i*67+13)%300+18*math.sin(t*.9+i)+u*24;y=float(ys(x,k))-10-u*130;flake(im,'pfl',x,y,t,i)
    D=[]
    for ci,(x0,o,v,jx) in enumerate(COLS):
        fr=(ph+o+(ci%2)*.5)%1;base=int(math.floor(ph+o+(ci%2)*.5))
        for r in range(N+1):
            n=r+fr-.35
            if n>N:continue
            D.append((n,ci,r-base,x0+jx*min(1,n),v))
    D.sort(key=lambda q:-q[0]);wob=1.6*shout
    for n,ci,idn,x,v in D:
        n_=max(0,n);y=float(ypos(n_,x,k,calm));h=prof(n_,HN if k=='H' else PN,k=='H')[0];y-=h*.0
        if k=='H' and n>11:x+=((idn*37+ci*11)%23-11)*min(1,(n-11)/2)*1.1
        if n<0:y+=10*(-n)*1.5
        if wob and n<6:y+=wob*math.sin(t*46+x)*(1-n/6);
        s=SP[int(np.clip(round(n_*ST),0,len(SP)-1))][(v+idn)%4]
        if gold is not None and ci==gold[0] and idn==gold[1]:gp=(x,y,n);gs=G[int(np.clip(round(n_*ST),0,len(G)-1))][(v+idn)%4];continue
        if calm>0 and ((ci*7+idn*13)%17)/17<calm*1.02:s=S['C'][int(np.clip(round(n_*ST),0,len(SP)-1))][(v+idn)%4]
        stamp(im,s,x,y)
    if gp:
        R=int(20+3*math.sin(t*9));cv2.circle(im,(int(gp[0]),int(gp[1])),R,(70,30,10),3);cv2.circle(im,(int(gp[0]),int(gp[1])),R,(255,232,120),1);stamp(im,gs,gp[0],gp[1])
    if k=='P' and pile>0:
        nl=pile*14
        for l in range(int(nl)+1):
            a=cl(nl-l)
            if a<=0:continue
            r=np.random.default_rng(l+40);off=r.uniform(0,44)
            for j in range(-1,8):
                x=j*44+off+r.uniform(-7,7);q=r.uniform()
                if a<q:continue
                y=float(ys(x,k))-2-l*6.6-5*max(0,1-(a-q)*4)+(.8*math.sin(t*6+l+j) if shout else 0);stamp(im,S['plt'][int(r.integers(6))],x,y)
    if k=='P' and imm>0:
        for i,(x,y,v) in enumerate(IMM+[q for j,q in enumerate(XTR) if j<crowd*len(XTR)]):
            if i<10 and (i+.5)/10>imm+(1-calm)*.0 and calm==0:continue
            if calm>0 and i>=10-7*calm:continue
            p=(t*2.6+i*.37)%1;y0=y+(1-ss(imm,i/10*.7,i/10*.7+.3))*70 if i<10 else y;xx=x+1.5*math.sin(t*2+i);yy=y0+1.5*math.cos(t*1.7+i*2)
            if shout>0:
                for q in(p,(p+.5)%1):
                    R=14+44*q;kq=shout*(1-q)
                    if kq>.12:cv2.ellipse(im,(int(xx),int(yy)),(int(R),int(R)),0,215,325,(70,20,40),3);cv2.ellipse(im,(int(xx),int(yy)),(int(R),int(R)),0,215,325,(255,226,96) if q<.6 else (255,176,80),2 if q<.6 else 1)
            stamp(im,S['imm'][v*3+(int(2.9*abs(math.sin(p*math.pi))) if shout>.2 else 0)],xx,yy)
    return im,gp
if __name__=='__main__':
    import time;o=[]
    for a in(('H',3.2,1.,(7,-3)),('H',14.,2.,(7,-2)),('P',4.3,1.,None,0.,1.),('P',9.1,1.,None,1.,1.,1.),('P',9.1,1.,None,.2,0,0,1.)):
        q=time.time();im,g=tower(*a);print(time.time()-q,g);o.append(im)
    cv2.imwrite(D_+'t/s.png',np.concatenate(o,1)[...,::-1])
