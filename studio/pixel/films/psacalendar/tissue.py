"""inside the prostate: glands that make the gold protein, muscle-and-fibre bed, one blood vessel underneath. four versions"""
from kit import *
HERE='/home/claude/px/vid/psacalendar/'
VY=lambda x:324+5*np.sin(np.asarray(x)/34.)
NORM=[(62,112,45,40),(166,86,48,40),(256,132,40,44),(112,208,46,38),(214,226,46,36),(16,214,30,36),(24,24,40,34),(110,20,36,26),(268,30,40,36),(296,214,24,34),(58,424,46,34),(172,436,52,36),(272,420,38,34)]
_n=[noise(H,W,s,7+i) for i,s in enumerate((2,7,22,40))]
def bed(kind):
    P={'norm':'240a12 40141c 662628 8c3c32 b05a42 cc7e58 e4a87c','cancer':'180a1e 2c1230 4a2044 6a3254 8a4a64 a86a78 c89498','infect':'34060c 5c0c14 8c1a1c b83028 dc4e38 f07a54 fcb088','big':'2a0c10 48181a 70301e 984e2a bc7038 d8944e f0c07c'}[kind]
    a=X_+22*_n[2]+10*_n[1];b=Y_+26*_n[3]+8*_n[1];f=.5*np.sin((a*.35+b)/5.2)+.35*np.sin((a*.2-b*.9)/8.+2)
    v=.40+.15*f+.05*_n[0]+.10*np.exp(-(((X_-90)/130)**2+((Y_-130)/170)**2))
    im=ramp(np.clip(v,0,.99),hx(P),.8).astype(np.uint8);r=np.random.default_rng(3)
    for i in range(170):                                   # spindle nuclei
        x,y=r.uniform(0,W),r.uniform(0,H);an=.35*math.sin(x/40+y/60)+r.normal(0,.2);dx,dy=5*math.cos(an),5*math.sin(an);cv2.line(im,(int(x-dx),int(y-dy)),(int(x+dx),int(y+dy)),(26,6,30),3);cv2.line(im,(int(x-dx),int(y-dy)),(int(x+dx),int(y+dy)),(106,52,104),1)
    return im
def acin(im,cx,cy,rx,ry,seed=0,pal='4a1c0c 7e3a12 b0601e d88a34 f2b65c fcdc98 fff4d4',nuc=(70,26,86),band=15,fold=.10,nn=None,dark=0.,lum='1a0818 2a0e22 3c162c 522238'):
    r=np.random.default_rng(seed);p1,p2,p3=r.uniform(0,6.28,3);R0=max(rx,ry)+band+10;x0,x1,y0,y1=[int(q) for q in(max(0,cx-R0),min(W,cx+R0),max(0,cy-R0),min(H,cy+R0))]
    if x1<=x0 or y1<=y0:return None
    X,Y=X_[y0:y1,x0:x1]-cx,Y_[y0:y1,x0:x1]-cy;q=im[y0:y1,x0:x1];th=np.arctan2(Y/ry,X/rx);rr=np.hypot(X/rx,Y/ry)*(rx+ry)/2;R=(rx+ry)/2;out=R*(1+fold*np.sin(3*th+p1)*.6+fold*.5*np.sin(5*th+p2));n=nn or int(2*math.pi*R/8.5);inn=out-band*(1+.30*np.sin(n/3.*th+p3)*(fold>0)+.10*np.sin(n*th));nz=_n[0][y0:y1,x0:x1];lit=-(X+Y)/(2.6*R)
    q[(rr<out+3)]=(24,5,18);k=rr<out+1.6;q[k]=ramp(np.clip(.60+.25*lit+.06*nz,0,.99),hx('6a2238 a04a54 d08478 f4c0a4 fff0dc'),.8)[k];k=rr<out;w=np.clip((out-rr)/np.maximum(out-inn,1),0,1)
    fr=(th/(2*math.pi)*n)%1;v=.42+.30*w+.18*lit+.05*nz-.22*dark-.38*(np.minimum(fr,1-fr)<.09);q[k]=ramp(np.clip(v,0,.99),hx(pal),.8)[k]
    nd=np.hypot((fr-.5)*8.5,(w-.27)*(out-inn));nk=k&(nd<2.9+1.4*dark);q[nk]=(20,6,34);nk=k&(nd<2.1+1.3*dark);q[nk]=nuc;nk=k&(np.hypot((fr-.5)*8.5+.8,(w-.33)*(out-inn))<1.1);q[nk]=np.minimum(255,np.array(nuc)+76)
    k=rr<inn;q[rr<inn+1.2]=(30,8,20);q[k]=ramp(np.clip(.52+.35*np.hypot(X,Y)/R*.6-.25*lit+.05*nz,0,.99),hx(lum),.9)[k];return (cx,cy,rx-band-4,ry-band-4)
def vessel(im):
    d=Y_-VY(X_);ad=np.abs(d);k=ad<38;v=.55+.22*np.sin((X_+d*1.5)/3.6)*(ad>30)-.10*d/38+.05*_n[0];q=ramp(np.clip(v,0,.99),hx('3a0a1e 6a1a30 a03648 cc5e60 ec9484 fcc8b0 fff0e0'),.8);im[ad<40]=(20,4,16);im[k]=q[k]
    k=ad<28;im[ad<29.4]=(30,4,14);im[k]=ramp(np.clip(.34+.22*np.cos(d/28*1.5)-.10*d/28+.05*_n[1],0,.99),hx('20040c 3a0814 5a0e1c 7c1826 9c2832'),.9)[k]
    for i in range(12):
        x=12+i*26;y=float(VY(x));
        for s in(-1,1):cv2.ellipse(im,(int(x+6*s),int(y+s*30)),(8,3),0,0,360,(30,6,34),-1);cv2.ellipse(im,(int(x+6*s),int(y+s*30)),(6,2),0,0,360,(150,84,160),-1)
def make(kind):
    im=bed(kind);L=[]
    if kind=='norm':
        for i,a in enumerate(NORM):L.append(acin(im,*a,seed=i))
    if kind=='infect':
        for i,a in enumerate(NORM):L.append(acin(im,*a,seed=i,pal='4a0c0c 82200e b84420 e07038 f6a05c fcd09a fff0d8',nuc=(110,20,60),band=12,lum='1c0a10 341812 4a2a16 603c1c'))
    if kind=='big':
        for i,a in enumerate([(70,70,64,56),(214,64,66,58),(-6,196,50,56),(116,200,68,58),(252,198,62,58),(70,428,60,40),(214,432,66,42)]):L.append(acin(im,*a,seed=i+20,band=17,fold=.14))
    if kind=='cancer':
        r=np.random.default_rng(12);pts=[]
        for _ in range(6000):
            x,y=r.uniform(-4,W+4),r.uniform(-4,H);R=r.uniform(11,25)
            if abs(y-VY(x))<44+R*.6 or any(math.hypot(x-a,y-b)<(R+c)*.95 for a,b,c in pts):continue
            pts.append((x,y,R))
            if len(pts)>110:break
        for i,(x,y,R) in enumerate(pts):q=acin(im,x,y,R*r.uniform(.85,1.2),R*r.uniform(.85,1.2),seed=i,pal='3a1238 6a2650 9a4060 c46470 e4908a f8c2ac ffeade',nuc=(50,14,76),band=9,fold=.20,dark=.35,lum='12061a 200c28 301638');L.append(q)
    vessel(im);return dict(im=im,L=[q for q in L if q and q[2]>4])
def load():
    f=HERE+'a/tissue.pkl'
    if not os.path.exists(f):pickle.dump({k:make(k) for k in('norm','cancer','infect','big')},open(f,'wb'))
    return pickle.load(open(f,'rb'))
if __name__=='__main__':
    f=HERE+'a/tissue.pkl';os.path.exists(f) and os.remove(f);T_=load();cv2.imwrite(HERE+'w/tis.png',np.concatenate([T_[k]['im'] for k in T_],1)[...,::-1])
