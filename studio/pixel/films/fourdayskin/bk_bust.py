"""man sprites (front bust, head, eyes; side head) with real hair texture + shirt; brows/eyes/mouth are painted live by people.py"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
def noise(h,w,s,seed=0):
    g=gaussian_filter(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
L='/home/claude/px/vid/fourdayskin/a/'
HAIR=hx('08060a 0e0b10 17121a 221a22 30252c 40323a 54444a 6c5a5e 88767a a8989a c8bcbc');SH=hx('08161e 0d2430 143643 1c4a58 26606e 347a86 4a949c 6aaeb2 92c8c8 bfe0dc e6f4f0')
N1=noise(256,256,(6,.75),3);N2=noise(256,256,(9,1.3),4);N3=noise(300,300,5,8)
def bb(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def strands(P):
    x,y,z=P[...,0],P[...,1]-.86,P[...,2]+.02;ph=np.arctan2(x,z+1e-9);r=np.arctan2(np.hypot(x,z),y+.05)
    i=(r*130).astype(int)%256;j=((ph*190)+14*np.sin(r*3)).astype(int)%256;return N1[i,j]*.6+N2[(i*2)%256,(j*2)%256]*.5
def finish(d,shirt,HAIR,SH):
    im,m,pid,P,nm=d['im'],d['m'],d['pid'],d['P'],d['names'];h,w=m.shape;lum=(im@np.array([.3,.59,.11]))/255.
    hr=pid==nm.index('hair');sk=m&~hr;s=d['view']['s'];R=np.random.default_rng(2)
    sm=cv2.GaussianBlur(np.where(hr,lum,0).astype(np.float32),(0,0),2)/np.maximum(cv2.GaussianBlur(hr.astype(np.float32),(0,0),2),1e-3)
    st=strands(P);v=np.clip((sm-.08)*.62+.05+.085*st,0,.99)
    ph=np.degrees(np.arctan2(np.abs(P[...,0]),P[...,2]+1e-9));hl=np.interp(ph,[0,18,34,48,60,72,84,100,125,150,180],[.8755,.877,.881,.869,.846,.818,.816,.838,.816,.790,.780])+.0016*N1[(ph*9).astype(int)%256,(P[...,2]*0).astype(int)]
    wd=np.interp(ph,[0,35,55,75,180],[.003,.004,.012,.026,.032]);al=np.clip((P[...,1]-hl)/wd,0,1);k=hr&((bb(h,w)+.5+.17*st)<al*1.45+.06)&(al>0)
    skc=0;bal=d['bald'];im2=bal['im'].copy();P=np.where(bal['m'][...,None],bal['P'],P);sk=bal['m']&~k;lum=(im2@np.array([.3,.59,.11]))/255.
    near=sk&hr&(al>0);im2[near]=(im2[near]*.60).astype(np.uint8);im2[k]=HAIR[np.clip(np.floor(v*11+bb(h,w)*.7),0,10).astype(int)][k];mm=bal['m']|k
    ed=k&~cv2.erode(mm.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im2[ed]=(14,6,10);d['m']=mm;m=mm
    e=hr&(lum<.06);
    if shirt:
        x,y=P[...,0],P[...,1];col=.655+1.15*np.abs(x)**1.35-.03*np.exp(-(x/.03)**2);c=sk&(y<col)
        f=.12*np.sin(x*60+18*y*np.sign(x)+N3[(np.abs(y)*160).astype(int)%300,(np.abs(x)*300).astype(int)%300]*.8)*np.clip(np.abs(x)/.08,0,1)
        vv=np.clip(lum*.80-.02+.012*N3[(np.abs(y)*900).astype(int)%300,(np.abs(x)*900).astype(int)%300]+f*.45,0,.99);im2[c]=SH[np.clip(np.floor(vv*11+bb(h,w)*.75),0,10).astype(int)][c]
        rib=c&(y>col-.012);im2[rib]=SH[np.clip(np.floor((vv*.8+.10+.05*np.sign(np.sin(x*1500)))*11+bb(h,w)*.5),0,10).astype(int)][rib];im2[c&(np.abs(y-col+.012)<.7/s*1.2)]=(8,20,28);im2[c&(y>col-1.1/s)]=(8,20,28)
        sdw=sk&~c&(y<col+.010);im2[sdw]=(im2[sdw]*.66).astype(np.uint8)
    d['im']=im2;return d
def sv(n,d):d={k:v for k,v in d.items() if k!='pix'};pickle.dump(d,open(L+n+'.pkl','wb'));print(n,flush=True)

MEN=dict(A=('skin',HAIR,hx('2a1204 4a2208 70380c 985014 bc6c1e d88a30 eaa64c f4c070 fad698 fdeac4 fffaea')),
 B=(hx('240e0c 42201a 643426 864a34 a46244 bc7a56 d0946c e0ae86 eec6a2 f8dec2 fff6e8'),hx('1c1c24 30303a 474752 5e5e6a 767682 8e8e9a a6a6b0 bebec6 d2d2d8 e4e4e8 f8f8fa'),hx('0e0a24 18143a 242050 343068 484484 605e9e 7c7cb6 9c9eca bcc0de dadcee f4f6fc')))
MEN['C']=(hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc fffaee'),hx('17161c 26252c 38373e 4c4a52 626068 7a7880 92909a aaa8b0 c2c0c8 dad8de f4f2f6'),hx('0a1614 12282a 1a3e3c 24564e 317061 448a74 62a48a 86bca2 aed2bc d4e6d6 f2f8f0'))
MEN['D']=(hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc fffaee'),hx('1e1d24 32313a 4a4852 64626e 7e7c88 9896a2 b2b0ba cac8d0 dedce2 eeecf0 fcfcfe'),hx('14060e 260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98 f0c6c0 fff0ea'))
MEN['N']=(hx('2a100e 4c1e18 743826 985036 b66a48 cc845a dea074 eebc96 f8d6b6 feeacc fffaee'),hx('050408 0a080d 110e14 1a161d 251f27 322a33 443a43 5a4e57 766a72 988c92 bcb2b6'),hx('1c1208 38220c 583610 7a4e14 9c6a1c bc882a d4a444 e6c06a f2d896 fcecc4 fffaea'))
MEN['F']=(hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc fffaee'),hx('0c0608 160c0c 221412 301e1a 402a24 523830 684a40 806054 9c7c70 bca096 dcccc4'),hx('3a4260 565f7c 747d98 949cb2 b2b9c8 cbd0da dee1e6 ecedee f7f6f3 ffffff ffffff'))
MEN['T']=(hx('240e0c 42201a 6a3828 8c5036 ac6c48 c8885e dca47c ecc09a f6d8b8 fcecd4 fffaf0'),hx('0a0a0e 141418 202026 2e2e36 403f48 55545e 6e6c76 8a8892 a8a6ae c8c6cc e8e6ea'),hx('1a1c0c 30341a 4a4e28 666a38 82854a 9ea060 b8b87a cecc98 e2deb8 f4f0d8 ffffff'))
MEN['Z']=(hx('3a1618 5e261f 86402e aa5c40 c67a56 da976e e8b088 f2c8a4 f9dcc0 ffeeda ffffff'),hx('08060a 100c12 1a141c 261e28 342a34 443842 584a52 706068 90808a b4a6ac d8ced2'),hx('120a34 1e1450 2c206c 3e3090 5244b0 6a5cc8 887cda aaa0e8 c8c2f2 e4e0fa ffffff'))
for M_ in 'Z':
    sk,ha,sh=MEN[M_];LY=[('skinm','.',sk,'skin'),('hair','.','bone','smooth')]
    for n,kw in(('bust',dict(w=380,h=600,ext=600/1100,cen=(0,.68,0.),yaw=0,pitch=0)),('head',dict(w=420,h=520,ext=520/1350,cen=(0,.80,0.),yaw=0,pitch=0)),('body',dict(w=300,h=520,ext=.80,cen=(0,.50,0.),yaw=0,pitch=0))):
        D_=sprite(LY,**kw);D_['bald']=sprite(LY[:1],**kw);D_=finish(D_,True,ha,sh);D_.pop('bald');D_.pop('P');D_.pop('pid');sv(n+M_,D_)
