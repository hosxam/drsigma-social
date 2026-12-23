"""two painted close-ups: the dam (side view of the cut pipe) and the kidney wall with the vessel under it; plus germs, red cells"""
from world import *
Y,X=Y_,X_
B2=np.tile(B8,(H//8+1,W//8+1))[:H,:W];TILE=B2+.5
def P2(v,p,m,im,d=.8):
    p=hx(p) if isinstance(p,str) else p;h,w=m.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im[m]=p[np.clip(np.floor(np.clip(v[m],0,.99)*len(p)+bb[m]*d),0,len(p)-1).astype(int)]
def layers(seed):
    h,w=230,W;y,x=np.mgrid[0:h,0:w].astype(float);im=np.zeros((h,w,3),np.uint8);n1,n2=noise(h,w,1.2,seed),noise(h,w,8,seed+1);s=y+1.8*np.sin(x/13.+seed)+1.0*np.sin(x/5.)
    im[:]=cells(h,w,22,20,hx('1a1440 262058 363072 4a4490 6660b0 8e8ad0'),(8,6,22),seed,jit=.42,lw=1.3)[0]
    m=(s>28)&(s<96);mu=cells(h,w,30,13,hx('3a0820 5e1030 8a1e42 b43654 d65a68 f08a86 fcbcaa'),(34,6,26),seed+2,jit=.36,lw=1.5,nuc=(4,1.8,((60,10,60),(96,26,92),(150,70,140)),.6))[0];im[m]=mu[m]
    m=(s>90)&(s<102);P2(.5+.25*np.sin(s*1.6+np.sin(x/14))+.1*n1,'5a2a4c 8a4a68 b8788a dcaaac f4d6cc',m,im)
    m=(s>16)&(s<=28);P2(.55+.10*n1+.08*n2+.12*np.sin(s*1.3+np.sin(x/21.)*2),'7a3258 a45272 c87c8e e6aaaa f8d2c8',m,im);v=m&(np.abs(s-22-2*np.sin(x/17))<2)&(np.sin(x/30+seed)>-.1);im[v]=(206,44,66);v=m&(np.abs(s-21.2-2*np.sin(x/17))<.8)&(np.sin(x/30+seed)>.0);im[v]=(255,150,140)
    for a,b,c in((9,17,12.),(1.6,9.5,15.)):
        m=(y>=a)&(s<b) if a<5 else (s>=a-1)&(s<b);i=np.floor(x/c+a);u=(x/c+a-i-.5)*c;P2(.62-.035*np.abs(u)*1.4-.02*(y-a)+.05*n1,'6a2460 96407e c06a9c e09ab4 f4c4cc fee8e2',m,im);im[m&(np.abs(u)>c/2-.7)]=(70,18,62);q=m&(np.hypot(u*.9,y-(a+b)/2)<2.3);im[q]=(84,20,96);q=m&(np.hypot(u*.9+.7,y-(a+b)/2+.7)<1.);im[q]=(170,90,180)
    im[y<1.6]=(255,226,218);return im
SXC,SYC=214.,248.
def chan(p):
    """ceiling and floor of the channel per column; p 0..1 stretch"""
    x=np.arange(W,dtype=float);k=1/(1+np.exp((x-SXC+18)/12));k=np.asarray(k);c=lp(214,128-34*p,k)+5*np.sin(x/33)+2*np.sin(x/11);f=lp(292,368+34*p,k)+5*np.sin(x/41+1)+2*np.sin(x/13+2);b=np.exp(-((x-SXC)/46)**2);return c-17*b*(1-k*.9),f+17*b*(1-k*.9)
def dam(p):
    im=np.zeros((H,W,3),np.uint8);c,f=chan(p);d1=c[None]-Y;d2=Y-f[None];xi=X.astype(int)
    for d,t in((d1,LAY[0]),(d2,LAY[1])):m=d>=0;im[m]=t[np.clip(d,0,229).astype(int),xi][m]
    ch=(d1<0)&(d2<0);u=(Y-c[None])/(f-c)[None];v=.20+.20*np.sin(np.clip(u,0,1)*3.14)+.12*np.sin(u*26+1.5*np.sin(X/24)+.6*NN)+.05*N1-.0006*X;P2(v,'14041c 260a2c 3e143e 5a2452 7a3a68 9c5a80',ch,im);im[ch&((d1>-3)|(d2>-2))]=(24,4,24);return im,ch
N1=noise(H,W,1.2,31);NN=noise(H,W,10,32)
def _b():
    global LAY
    LAY=(layers(3),layers(9));return [dam(i/4) for i in range(5)]
def wall():
    im=np.zeros((H,W,3),np.uint8);wy=6*np.sin(X/38)+2*np.sin(X/13);y=Y+wy
    lin=cells(H,W,26,26,hx('28104a 3e1a66 583088 7a4aa8 a070c8 caa2e4'),(20,6,36),4,jit=.40,lw=1.4)[0]
    v=.24+.10*NN+.10*np.sin(X/9+2*np.sin(Y/30))+.05*N1;P2(v,'20041a 3a0822 58102c 781a36 962a42',y>306,im)      # vessel lumen
    m=(y>262)&(y<=292);P2(.45+.24*np.sin(y*.9+1.6*np.sin(X/26))+.10*N1,'341036 54204c 7a3866 a45a82 cc8aa0 eec0c4',m,im)
    w=38.;i=np.floor(X/w+.3);u=(X/w+.3-i-.5)*w;m=(y>186)&(y<=262);rd=(np.abs(u)/(w/2))**5+(np.abs(y-224)/38)**7;P2(.66-.010*(u+ (y-224)*.8)-.18*rd+.06*N1+.05*np.sin(y*.8)*(y>236),'4a1230 742044 a03a5c c8607c e494a0 f8c8c4 fff0e8',m,im);im[m&(rd>.86)]=(26,6,44)
    q=((u+1)/8.5)**2+((y-232)/10.)**2;k=m&(q<1.25);im[k]=(30,8,56);k=m&(q<1);P2(.6-.03*(u+y-232)+.05*N1,'3a1a7a 5630a0 7a50c4 a880e0',k,im)
    k=(y>174)&(y<=187)&(np.sin(X*1.55)>-.25);P2(.7-.05*(187-y)+.1*N1,'7a4a9a a878ba d8aed8 f6dcec',k,im)              # brush border
    m=(y>292)&(y<=306);uu=(X/54.+.1)%1;P2(.64-.5*np.abs(uu-.5)+.05*N1-.02*(y-292),'6a1030 942040 c04256 e2766e f8b0a0',m,im);im[m&((uu<.03)|(uu>.97))]=(50,6,24);im[(np.abs(y-292)<.9)|(np.abs(y-306)<.9)]=(44,6,26);k=((uu-.5)*54/9)**2+((y-300)/3.6)**2<1;im[k&m]=(110,24,90);im[np.abs(y-262)<1]=(255,214,214)
    return im,y
def germset():
    o=[]
    n=34;y,x=np.mgrid[0:n,0:n]-n/2+.5
    for i in range(24):
        a=2*math.pi*i/24;c,s=math.cos(a),math.sin(a);u=x*c+y*s;q=np.clip(u,-7,7);d=np.hypot(x-q*c,y-q*s);nx,ny=(x-q*c)/5.6,(y-q*s)/5.6;m=d<5.7;v=.44-.42*(nx*.6+ny*.75)+.06*np.sin(u*1.7);im=np.zeros((n,n,3),np.uint8);P2(v,'2a0a5a 4a1a8c 7032c0 9a58e4 c48cf8 ecd2ff',m,im);im[m&(d>4.6)]=(18,4,40);h=(np.hypot(x-(q*.75-1)*c+1.9,y-(q*.75-1)*s+2.2)<1.2)&m;im[h]=(255,246,255);o.append((im,m))
    return o
def rbcset():
    o=[];n=44;y,x=np.mgrid[0:n,0:n]-n/2+.5
    for i in range(16):
        a=i*.7;sq=[1.,.86,.62,.42][i%4];c,s=math.cos(a),math.sin(a);u=(x*c+y*s)/17;w=(-x*s+y*c)/(17*sq);r=np.hypot(u,w);m=r<1;v=.46-.30*(x*.5+y*.7)/17*(1-2.*(r<.5))+.16*np.cos((r-.72)*5)-.16*(r<.45)+0*x;im=np.zeros((n,n,3),np.uint8);P2(v,'3a0412 64081c 941426 c42a36 e65248 f88a6e ffc4a4',m,im);im[m&(r>.90)]=(36,2,14);o.append((im,m))
    return o
def allb():return dict(dam=_b(),wall=wall(),germ=germset(),rbc=rbcset())
if __name__=='__main__':
    p=HERE+'a/sect.pkl';os.path.exists(p) and os.remove(p);o=cache('sect.pkl',allb);g=np.zeros((H,W,3),np.uint8)+40
    for i in range(12):a,m=o['germ'][i*2];put(g,a,m,30+80*(i%3),30+40*(i//3));a,m=o['rbc'][i];put(g,a,m,30+80*(i%3),230+50*(i//3))
    cv2.imwrite(HERE+'t/k.png',np.concatenate([o['dam'][0][0],o['dam'][4][0],o['wall'][0],g],1)[...,::-1])
