"""inside the tube: long section with folded lining (SDF), and a ride straight down the middle"""
from pr3 import *
import film3 as F3
ramp=F3.ramp
W_,H_=300,520;SC=40.;HW=66
FO=hx('2c0618 5a1030 8c2044 b83c56 da6068 f08a80 fcb4a0 ffd8c4 fff2e6 ffffff');SCAR=hx('2e2430 5a4a56 86727a ac9898 ccbab4 e4d6cc f4ece2 fffaf4 ffffff');BK=hx('16020e 2c0618 4a0c26 6e1834 942c46 b84a58 d87272')
yy,xx=np.mgrid[0:H_,0:W_].astype(float)
wob=lambda y:7*np.sin(y/83.)+3*np.sin(y/37.+1)
def fold(s,r,sd,y,L,z,scar=0):
    """one lining fold with side lobes, from the wall toward the middle, tip leaning down with the traffic"""
    cx=wob(H_/2-y*SC)/SC;x0=cx+sd*1.82;p=[np.array([x0,y,z])]
    n=5
    for i in range(1,n+1):u=i/n;p.append(np.array([x0-sd*L*u,y-.34*u*u*L+.05*math.sin(i*2+y),z+.10*math.sin(i*1.7+y*3)]))
    w=.23 if not scar else .30;s.chain(p,[w*1.25]+[w*(1-.38*i/n) for i in range(1,n+1)],2 if scar else 1,0,.12)
    if scar:return
    for i in range(1,n+1):
        for ud in(-1,1):
            if r.random()<.12:continue
            l=r.uniform(.20,.34)*(1.1-.09*i);a=p[i];b=a+np.array([-sd*l*r.uniform(.2,.7),ud*l,r.uniform(-.1,.22)]);s.cone(a,b,.12,.095,1,0,.09);s.ell(b,(.125,.125,.125),1,0,.05)
def lining(scar=0.):
    r=np.random.default_rng(12);s=S();Y=np.arange(-7.2,7.3,.80)
    for k,sd in((0,-1),(.4,1)):
        for y in Y:
            y=y+k;near=abs(y+.55)<1.25;L=r.uniform(.98,1.24)
            if scar and near:fold(s,r,sd,y,.55+.2*r.random(),0,1)
            else:fold(s,r,sd,y,L,0)
            fold(s,r,sd,y+.42,L*.72,-.75)
    if scar:                                            # bands that glue the folds together
        c=wob(H_/2+.55*SC)/SC
        for y0,y1,w,z in((-.05,-.75,.15,.15),(-.95,-.60,.19,.05),(-1.25,-1.55,.14,.2),(.45,-.95,.09,.3),(-1.7,-1.2,.10,-.1)):
            P=[(c+1.9*u,lp(y0,y1,(u+1)/2)-.16*(1-u*u),z) for u in np.linspace(-1,1,9)];s.chain(P,[w*(1.9 if i in(0,8) else 1.25 if i in(1,7) else 1) for i in range(9)],2,0,.10)
    A=np.array(s.p,float);O=None;hs=20;ws=50
    ylo=np.where(A[:,0]==1,A[:,2]-A[:,5],np.minimum(A[:,2],A[:,5])-A[:,7]);yhi=np.where(A[:,0]==1,A[:,2]+A[:,5],np.maximum(A[:,2],A[:,5])+A[:,7]);xlo=np.where(A[:,0]==1,A[:,1]-A[:,4],np.minimum(A[:,1],A[:,4])-A[:,7]);xhi=np.where(A[:,0]==1,A[:,1]+A[:,4],np.maximum(A[:,1],A[:,4])+A[:,7])
    for j in range(0,H_,hs):
        for i in range(0,W_,ws):
            cy=(H_/2-(j+hs/2))/SC;cx=(i+ws/2-W_/2)/SC;k=(yhi>cy-hs/2/SC-.45)&(ylo<cy+hs/2/SC+.45)&(xhi>cx-ws/2/SC-.45)&(xlo<cx+ws/2/SC+.45);
            if not k.any():continue
            q=S();q.p=[s.p[n] for n in np.nonzero(k)[0]];o=q.render(ws,hs,cx,cy,SC,4,.5)
            if O is None:O={a:np.zeros((H_,W_)+b.shape[2:],b.dtype) for a,b in o.items() if a!='sc'};O['P'][...,2]=-99
            for a in O:O[a][j:j+hs,i:i+ws]=o[a]
    O['sc']=SC;return O
lp=lambda a,b,k:a+(b-a)*k
def wallpaint(d,s,seed=3):
    """d px outside the lumen edge, s along. thin lining, muscle, outer skin with vessels"""
    n=noise(H_,W_,2,seed);n3=noise(H_,W_,7,seed+1);im=np.zeros((H_,W_,3),np.uint8)
    p=(s/6.5)%1;im[:]=ramp(np.clip(.52+.24*np.cos((p-.5)*2*np.pi)-.03*d,0,.99),hx('5a1030 a03050 d8606c f49a8c ffd0b8'),.6);k=(np.abs(p-.5)<.24)&(np.abs(d-6.5)<2.2);im[k]=(92,30,96);im[(p<.12)&(d>1)]=(110,24,50);im[d<1.6]=(255,220,204)
    k=(d>10)&(d<=13);im[k]=(255,196,170);k=(d>13)&(d<=48);v=.46+.22*np.sin(d*1.0+1.7*np.sin(s*.06)+n3)+.07*n-.004*(d-13);q=ramp(np.clip(v,0,.99),hx('3a0818 6a1628 9c2e3a c44c4a e07660 f6a888 ffd4b8'),.7);im[k]=q[k]
    k&=(np.sin(s*.21+d*.8)>.92)&(np.sin(d*1.0+1.7*np.sin(s*.06)+n3)>.2);im[k]=(98,30,80)
    k=(d>48);v=.62+.10*n-.05*(d-48)+.08*n3;q=ramp(np.clip(v,0,.99),hx('46202c 80404a b87068 e0a088 f8ceb0 fff0dc'),.7);im[k]=q[k];im[np.abs(d-48)<.8]=(60,12,30);im[np.abs(d-13)<.7]=(120,30,50)
    # small vessels inside the wall
    for i in range(-1,9):
        c=30+66*i;e=np.hypot((d-34)/5.2,(s-c)/9.5);im[e<1.28]=(70,8,26);im[e<1.08]=(250,170,140);k=e<.84;im[k]=ramp(np.clip(.62-.3*e,0,.99),hx('4a0410 860c1a bc1e26 e84434 ff8860'),.8)[k]
    return im
TH=60
def section(scar):
    o=lining(scar);m=o['m'];n1=noise(H_,W_,1.3,3,3.);n3=noise(H_,W_,2.4,7);P=o['P'];spk=.07*np.sin(P[...,0]*46+2*n3)*np.sin(P[...,1]*46+2*n1);dk=np.where(P[...,2]<-.35,-.20,0)
    im,M=shade(o,{1:(FO,.34,.90),2:(SCAR,.35,1.02)},dz=.8,edge=.14,tint=spk+dk+.03*n1,ol=(44,4,24));im[~M]=0
    c=150+wob(yy);dx=np.abs(xx-c);b=ramp(np.clip(.60-.45*(dx/HW)**2*0-.30*np.abs(noise(H_,W_,16,4))+.13*np.sin(yy/8+3*np.sin(xx/22)+n3)-.10+.05*n1,0,.99),BK,.9)
    L=np.where(M[...,None],im,b);w=wallpaint(np.clip(dx-HW,0,99),yy+4*np.sin(yy/11)+40*(xx>150));out=dx>HW;far=dx-HW>62;bg=ramp(np.clip(.26+.16*noise(H_,W_,20,8)+.05*np.sin(yy/50),0,.99),hx('040c16 08182a 0e2840 163a56 20506c'),.9);w[far]=bg[far];L=np.where(out[...,None],w,L).astype(np.uint8)
    # cilia roots
    nm=M&(P[...,2]>-.35)&(m==1)&~out;e=nm&~(cv2.erode(nm.astype(np.uint8),np.ones((3,3)))>0);g=cv2.GaussianBlur(nm.astype(np.float32),(0,0),2.2);gy,gx=np.gradient(g);ys,xs=np.nonzero(e&(np.hypot(gx,gy)>.03));r=np.random.default_rng(2);i=r.permutation(len(ys))[:780];q=np.hypot(gx,gy)[ys[i],xs[i]];C=np.stack([xs[i],ys[i],-gx[ys[i],xs[i]]/q,-gy[ys[i],xs[i]]/q],1)
    return L,C
def tunnel(ph,per=3.2):
    f=1.05;X=(xx-W_/2)/150.;Y=-(yy-H_/2)/150.;d=np.stack([X,Y,np.full_like(X,f)],-1);d/=np.linalg.norm(d,axis=-1,keepdims=True)
    ax=lambda z:(.045*z*z*.9,-.020*z*z)
    def surf(x,y,z):
        a,b=ax(z);u,v=x-a,y-b;r=np.hypot(u,v)+1e-6;t=np.arctan2(v,u);Z=(z+ph*per)*2*np.pi/per
        tw=t+.16*np.sin(Z)+.10*np.sin(2*Z+1)
        F=.42*np.exp(-(((tw*7/(2*np.pi))%1-.5)/.17)**2)*(.80+.20*np.sin(Z*2+np.floor(tw*7/(2*np.pi))*2.1))+.17*np.exp(-(((tw*7/(2*np.pi)+.5)%1-.5)/.10)**2)*(.7+.3*np.sin(Z*3+1))
        F=F*(1+.16*np.sin(Z*5+tw*9))+.035*np.sin(Z*11+tw*5)*np.sin(tw*31+Z*2);return 1.12-F-r,F,Z,tw
    t=np.full(X.shape,.15)
    for _ in range(64):g=surf(d[...,0]*t,d[...,1]*t,d[...,2]*t)[0];t=t+np.clip(g*.33,-.05,.25);t=np.minimum(t,14)
    p=d*t[...,None];e=.012;G=np.stack([surf(p[...,0]+e,p[...,1],p[...,2])[0]-surf(p[...,0]-e,p[...,1],p[...,2])[0],surf(p[...,0],p[...,1]+e,p[...,2])[0]-surf(p[...,0],p[...,1]-e,p[...,2])[0],surf(p[...,0],p[...,1],p[...,2]+e)[0]-surf(p[...,0],p[...,1],p[...,2]-e)[0]],-1);G/=np.linalg.norm(G,axis=-1,keepdims=True)+1e-9
    _,F,Z,tw=surf(p[...,0],p[...,1],p[...,2]);L=np.array([-.45,.62,-.55]);L/=np.linalg.norm(L);df=np.clip(G@L,0,1);hd=np.clip(-(G*d).sum(-1),0,1);fg=np.exp(-p[...,2]*.23)
    near=np.clip(1-p[...,2]/5,0,1);cil=.13*np.sin(tw*74)*np.sin(Z*8-ph*2*np.pi*3)*near;v=(.08+.44*df+.27*hd+.55*(F-.15)+cil)*(.12+.98*fg)+.28*np.clip(hd,0,1)**22*fg
    im=ramp(np.clip(v,0,.99),FO,.9);
    # far opening glows warm
    return im
if __name__=='__main__':
    A=sys.argv[1:]
    if 'sec' in A:
        h,ch=section(0);s,cs=section(1);pickle.dump(dict(ok=h,cok=ch,scar=s,csc=cs),open(AD+'sec.pkl','wb'));show([h,s],'/tmp/st/sec.png',k=2)
    if 'tun' in A:
        T=[tunnel(i/20) for i in range(1 if 'one' in A else 20)];show(T[:1],'/tmp/st/tun.png',k=2)
        if 'one' not in A:pickle.dump(T,open(AD+'tun.pkl','wb'))
