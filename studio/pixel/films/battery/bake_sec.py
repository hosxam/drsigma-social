"""lengthwise cut: windpipe (front, left) | food pipe with the battery edge-on | aorta (behind, right). World 470x520"""
import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from rend import *
os.chdir('/home/claude/px')
from art import cells,ramp,noise,polyd,bez
WW,HH=470,520;XC,YC,RB=232,250,106
Y,X=np.mgrid[0:HH,0:WW].astype(float);bw=np.tile(B8+.5,(66,60))[:HH,:WW]
n1=noise(HH,WW,1.1,2);n2=noise(HH,WW,4,5);n3=noise(HH,WW,11,6)
S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
MUC=hx('4a1024 7a2238 a63e50 c8606a e0868a f0aca8 fccfc6 ffeae2');SUB=hx('4a1c2c 74384a 9c5a68 be8088 daa6a6 eecac2 fbe6da');CIR=hx('26060e 460c16 6c1620 92262c b43e3a d05e4e e88a70 f8b89a');LON=hx('2a0810 4c101a 741c24 9c3032 bc4c42 d8705a eea084');CON=hx('5a2e10 86501e b07a34 d2a254 eac67e f8e4b0')
CAR=hx('1a2a3a 2e4a5e 4a7086 6e98aa 98bcc8 c0d8de e0eef0 f8fcfc');AIR=hx('060a14 0c1626 14263c 1e3a54 2c526e 40708c');AOR=hx('30060c 5c0c14 8a1a1e b2302c d25040 ea7c5c faaa84 ffd6b4');BLD=hx('24020a 3c0610 580a16 78101e 961a26')
TR=hx('3a1424 64283c 924458 b8686e d89490 eebcb0 fce0d2')
def tx(sx,sy,p,l,seed,**k):  # texture in (y, depth) space: elongated along y
    a,_,_=cells(HH,260,sy,sx,p,l,seed,**k);return a
mu_t,_,_=cells(HH,260,5.2,13,MUC,(120,34,54),3,warp=3*noise(HH,260,6,3),nuc=(1.7,2.7,[(96,24,66),(130,46,96),(170,84,130)],.7))
ci_t,_,_=cells(HH,260,9,10,CIR,(28,4,12),5,jit=.35);lo_t,_,_=cells(HH,260,6,46,LON,(36,6,14),7,warp=4*noise(HH,260,9,4))
fa_t,_,_=cells(HH,260,13,12,CON,(90,44,14),11)
def gap(extra):return 4+(14.5+extra)*S_(-np.abs(Y-YC),-(RB+34),-(RB-10))
SO=88+3*np.sin(Y*.018+1)
def base(extra):
    im=np.zeros((HH,WW,3),np.uint8);g=gap(extra);s=np.abs(X-XC);w=(s-g)/(SO-g);sg=np.sign(X-XC);wv=w+.010*np.sin(Y*.09+sg)+.008*np.sin(Y*.21+2*sg);yi=Y.astype(int);T=lambda t,u,o=0:t[(yi+o+(sg>0)*133)%HH,np.clip(u,0,259).astype(int)]
    D=wv*78
    # lumen
    k=w<0;v=.30+.10*n2-.10*S_(s/np.maximum(g,1),.2,1.);im[k]=ramp(np.clip(v,0,.99),hx('12060e 220a18 381224 541c32 742c42'),.9)[k]
    k=(w>=0);im[k]=T(mu_t,D*1.15+4)[k]
    # basal line, submucosa
    k=(D>21+1.8*np.sin(Y*.19+sg)+1.2*np.sin(Y*.43));im[k]=ramp(np.clip(.60+.13*n2+.07*n1-.10*np.sin(D*.9+n2),0,.99),SUB,.8)[k]
    k=np.abs(D-(21+1.8*np.sin(Y*.19+sg)+1.2*np.sin(Y*.43)))<.9;im[k]=(108,24,48)
    k=(D>25)&(D<28.5);im[k]=ramp(np.clip(.45+.2*np.sin(Y*.8+n1),0,.99),CIR,.7)[k]
    k=(D>40+1.5*np.sin(Y*.07));im[k]=T(ci_t,D*1.0)[k];k=np.abs(D-(40+1.5*np.sin(Y*.07)))<.8;im[k]=(40,6,16)
    k=(D>59+1.5*np.sin(Y*.05+2));im[k]=T(lo_t,D)[k];k=np.abs(D-(59+1.5*np.sin(Y*.05+2)))<1.1;im[k]=(226,170,150)
    k=(D>77);im[k]=T(fa_t,D)[k];k=np.abs(D-77)<1;im[k]=(40,8,16)
    # submucosal vessels
    for i in range(9):
        for sd in(-1,1):
            y0=30+i*57+(20 if sd>0 else 0);r=4.2+(i%3)*.8;gg=gap(extra)[min(519,y0),0];x0=XC+sd*(gg+(SO[min(519,y0),0]-gg)*.42);d=np.hypot((X-x0)*1.15,(Y-y0)*.8);c=((40,6,16),(178,34,40),(236,96,84)) if i%2 else ((14,14,44),(64,76,150),(134,150,214));im[d<r+1.3]=c[0];im[d<r]=c[1];im[(d<r*.75)&(X<x0+.5)&(Y<y0)]=c[2]
    # squeeze shading where the coin stretches the wall
    k=(w>=0)&(w<.05);im[k]=np.clip(im[k]*.55+np.array([255,226,220])*.45,0,255).astype(np.uint8);k=(w>=-.03)&(w<0.004);im[k]=(64,10,30)
    # ---- windpipe on the left
    xt=XC-SO-10+2*np.sin(Y*.03)            # outer edge of its back wall
    k=X<xt;t=xt-X
    a=ramp(np.clip(.55+.14*np.sin(t*1.7+3*np.sin(Y*.05)+n2)+.08*n1,0,.99),CIR,.7);im[k]=a[k]
    k=(X<xt)&(t<1.4);im[k]=(36,6,14)
    k=k_=(X<xt-15);a=ramp(np.clip(.62+.12*n2+.06*n1,0,.99),SUB,.8);im[k]=a[k];k=np.abs(t-15)<.8;im[k]=(120,40,56)
    for i in range(12):
        y0=18+i*44;d=np.hypot((X-(xt[min(519,y0),0]-20))*1.1,(Y-y0)*.7);im[d<5]=(70,30,80);im[d<4]=(150,100,160);im[(d<2.4)&(Y<y0)]=(206,164,206)
    k=X<xt-25;c=(Y/6.2)%1;a=ramp(np.clip(.74-.28*((t-25)/13)+.10*n1,0,.99),TR,.6);im[k]=a[k];im[k&(c<.15)&(t<38)]=(110,34,54);q=k&(np.abs(c-.57)<.25)&(np.abs(t-30)<2.8);im[q]=(98,40,106);im[q&(t>30.4)]=(150,82,156);k=np.abs(t-25)<.8;im[k]=(96,20,44)
    k=X<xt-38;ri=np.sin(Y*2*np.pi/46+.6+.5*np.sin(X*.03));v=.36+.13*ri+.10*n3*.5+.16*S_(-(X-20),-60,20)*0-.18*S_(t,38,60)*(1-S_(t,60,130))+.10*S_(t,70,140);a=ramp(np.clip(v,0,.99),AIR,.9);b=ramp(np.clip(v*.9+.2,0,.99),hx('10202e 1c3648 2e5468 4a788a 6e9eac 9cc4cc'),.8);im[k]=a[k];q=k&(ri>.35);b=ramp(np.clip(v*.8+.10*S_(ri,.35,.9)-.12*(ri>.35)*(ri<.45),0,.99),hx('0e1a2c 18304a 26486a 38668a 5288a8 7cacc4'),.9);im[q]=b[q];k=(X>=xt-39.2)&(X<xt-38);im[k]=(255,232,222)
    # ---- aorta on the right
    xa=XC+SO+9+2*np.sin(Y*.025+1);t=X-xa;k=t>0;v=.52+.26*np.sin(t*1.55+1.6*np.sin(Y*.16+np.floor(t/4)*1.3))+.06*n1;a=ramp(np.clip(v,0,.99),AOR,.7);im[k]=a[k];k=np.abs(t)<1.2;im[k]=(34,4,12)
    k=(t>0)&(t<6);a=ramp(np.clip(.6+.15*n2+.1*np.sin(Y*.4+n2*2),0,.99),SUB,.8);im[k&(t>1.2)]=a[k&(t>1.2)]
    k=t>36;a=ramp(np.clip(.35+.10*n3+.08*n2+.20*np.exp(-((t-90)/40)**2),0,.99),BLD,.9);im[k]=a[k];k=(t>33)&(t<=36);c=(Y/11)%1;im[k]=(252,190,160);im[k&(c<.1)]=(150,40,40);im[np.abs(t-36.4)<.7]=(60,6,14);im[np.abs(t-32.6)<.6]=(110,16,24)
    return im,w
BURNP=hx('0c0608 1a0c0a 2c160e 442414 60361e 80502e a27248 c49c70 e0c49c f4e6cc fffaf0')
def dep(a):
    """depth of the burn front in wall units along y ; a 0..1"""
    y=Y[:,0];e=lambda c,s:np.exp(-(np.abs(y-c)/s)**2.4);q=lambda x,p,r:np.clip((x-p)/(r-p),0,1)
    d=.42*q(a,0,.22)*e(YC-86,17)+.30*q(a,.16,.4)*e(YC-60,38)+.40*q(a,.25,.5)*e(YC+80,20)
    d=np.maximum(d,(.22+.62*q(a,.35,1.))*q(a,.28,.55)*e(YC-6,92));return np.minimum(d,.88)
def burn(im,w,a,extra=0.):
    if a<=0:return im
    im=im.copy();d=dep(a)[:,None]+.030*n2*min(1,a*4)+.012*n1;L=(X<XC);q=np.where(L&(w>=-.02),(d-w)/np.maximum(d,.02),-9)       # 1 at surface .. 0 front
    dp=np.where(L&(w>=0),d-w,-9)
    hal=(dp<0)&(dp>-.16)&(dep(a)[:,None]>.06)&(bw<1+dp/.16);im[hal]=np.clip(im[hal]*.55+np.array([232,30,34])*.5,0,255).astype(np.uint8)
    k=(dp>=0)&(dep(a)[:,None]>.03);sev=np.clip(dp/.34,0,1)*(.35+.65*min(1,a*1.6));lu=(im@np.array([.3,.59,.11]))/255
    v=.93-.88*sev**.8+.20*(lu-.55)+.05*n1;z=ramp(np.clip(v,0,.99),BURNP,.8);im[k]=z[k]
    e=k&(dp<.018);im[e]=(150,24,30)
    cr=k&(sev>.45)&(np.abs(np.sin(Y*.23+n2*1.4)+.5*np.sin(X*.5+n2*2))<.10);im[cr]=(14,6,8)
    # eaten-away surface
    er=np.clip(dep(a)[:,None]*.30-.03,0,.2)+.02*n2;k=L&(w>=0)&(w<er);im[k]=ramp(np.clip(.22+.10*n2+.10*n1,0,.99),hx('0a0508 180b0c 2a1410 402016 5e3420'),.9)[k];k=L&(np.abs(w-er)<.012)&(er>.02);im[k]=(92,58,36)
    return im
if __name__=='__main__':
    o={};o['sq']=[base(e)[0] for e in np.linspace(12,0,7)];b,w=base(0.);o['w']=w.astype('f2')
    o['burn']=[burn(b,w,a) for a in np.linspace(0,1,19)];o['bat']=battery(ry(90),RB*2);o['bat2']=[battery(ry(90-z),RB*2) for z in(0,3,6)]
    pickle.dump(o,open(D+'sec.pkl','wb'))
    a=[o['sq'][0],o['burn'][0],o['burn'][8],o['burn'][18]];bi,bm=o['bat'];h=bi.shape[0];q=[]
    for z in a:
        z=z.copy();y0,x0=YC-h//2,XC-h//2;s=z[y0:y0+h,x0:x0+h];s[bm]=bi[bm];q.append(z)
    cv2.imwrite('/tmp/bt/sec.png',np.concatenate(q,1)[...,::-1]);cv2.imwrite('/tmp/bt/sec1.png',cv2.resize(np.concatenate([q[1][90:420],q[3][90:420]],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
