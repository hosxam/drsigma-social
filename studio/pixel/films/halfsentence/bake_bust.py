"""man sprites (front bust, head, eyes; side head) with real hair texture + shirt; brows/eyes/mouth are painted live by people.py"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
def noise(h,w,s,seed=0):
    g=gaussian_filter(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
L='/home/claude/px/vid/halfsentence/a/'
HAIR=hx('26242c 34323c 44424e 585662 6e6c78 868490 9e9ca8 b6b4be ceccd4 e4e2e8 f6f6fa');SH=hx('343a52 4e5670 6c7690 8c96ae aab2c6 c4cad8 d8dce6 e6e9ef f1f3f6 fafbfc ffffff');CD=hx('0a1444 122060 1a2e80 243e9e 3252b8 466aca 5e84d8 7c9ee4 a0bcee c8daf6 eef4fd')
N1=noise(256,256,(6,.75),3);N2=noise(256,256,(9,1.3),4);N3=noise(300,300,5,8)
def bb(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def strands(P):
    x,y,z=P[...,0],P[...,1]-.86,P[...,2]+.02;ph=np.arctan2(x,z+1e-9);r=np.arctan2(np.hypot(x,z),y+.05)
    i=(r*130).astype(int)%256;j=((ph*190)+14*np.sin(r*3)).astype(int)%256;return N1[i,j]*.6+N2[(i*2)%256,(j*2)%256]*.5
def finish(d,shirt=True):
    im,m,pid,P,nm=d['im'],d['m'],d['pid'],d['P'],d['names'];h,w=m.shape;lum=(im@np.array([.3,.59,.11]))/255.
    hr=pid==nm.index('hair');sk=m&~hr;s=d['view']['s'];R=np.random.default_rng(2)
    sm=cv2.GaussianBlur(np.where(hr,lum,0).astype(np.float32),(0,0),2)/np.maximum(cv2.GaussianBlur(hr.astype(np.float32),(0,0),2),1e-3)
    st=strands(P);v=np.clip((sm-.08)*.62+.05+.085*st,0,.99)
    ph=np.degrees(np.arctan2(np.abs(P[...,0]),P[...,2]+1e-9));hl=np.interp(ph,[0,18,34,48,60,72,84,100,125,150,180],[.889,.891,.889,.868,.838,.818,.816,.838,.816,.790,.780])+.0016*N1[(ph*9).astype(int)%256,(P[...,2]*0).astype(int)]
    wd=np.interp(ph,[0,35,55,75,180],[.012,.012,.016,.026,.032]);al=np.clip((P[...,1]-hl)/wd,0,1);k=hr&((bb(h,w)+.5+.17*st)<al*1.45+.06)&(al>0)
    skc=0;bal=d['bald'];im2=bal['im'].copy();P=np.where(bal['m'][...,None],bal['P'],P);sk=bal['m']&~k;lum=(im2@np.array([.3,.59,.11]))/255.
    near=sk&hr&(al>0);im2[near]=(im2[near]*.60).astype(np.uint8);im2[k]=HAIR[np.clip(np.floor(v*11+bb(h,w)*.7),0,10).astype(int)][k];mm=bal['m']|k
    ed=k&~cv2.erode(mm.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im2[ed]=(70,60,78);d['m']=mm;m=mm
    e=hr&(lum<.06);
    if shirt:
        x,y=P[...,0],P[...,1];col=.655+1.15*np.abs(x)**1.35-.03*np.exp(-(x/.03)**2);c=sk&(y<col)
        f=.12*np.sin(x*60+18*y*np.sign(x)+N3[(np.abs(y)*160).astype(int)%300,(np.abs(x)*300).astype(int)%300]*.8)*np.clip(np.abs(x)/.08,0,1)
        vv=np.clip(lum*.80-.02+.012*N3[(np.abs(y)*900).astype(int)%300,(np.abs(x)*900).astype(int)%300]+f*.45,0,.99);im2[c]=SH[np.clip(np.floor(vv*11+bb(h,w)*.75),0,10).astype(int)][c]
        ii=np.clip(np.floor(np.clip(vv,0,.99)*11+bb(h,w)*.75),0,10).astype(int);sg=np.sign(x);uu=(np.abs(x)+.004*np.sin(y*38+sg))/.0165;st=c&((uu%1)<.40);im2[st]=CD[ii][st]
        # open collar: two lapels
        L_=np.abs(x);lap=c&(y>.585-.02)&(L_<.085)&(y>.56+.0*x)&(L_>.004+.55*np.clip(y-.585,0,1));edge_=.075-.55*(.640-y);kk=lap&(L_<edge_+.01)&(y>.59);im2[kk]=SH[np.clip(ii+1,0,10)][kk];e_=c&(y>.59)&(np.abs(L_-edge_-.01)<.8/s);im2[e_]=(40,44,80)
        im2[c&(np.abs(x-.003)<.55/s)&(y<.60)]=(60,66,110)
        for y0 in(.575,.52):kb=c&(np.hypot(x-.003,y-y0)<.0055);im2[kb]=(230,226,214);im2[kb&(np.hypot(x-.003,y-y0)>.0043)]=(70,70,100)
        im2[c&(y>col-1.1/s)]=(44,40,70)
        sdw=sk&~c&(y<col+.010);im2[sdw]=(im2[sdw]*.66).astype(np.uint8)
    d['im']=im2;return d
def sv(n,d):d={k:v for k,v in d.items() if k!='pix'};pickle.dump(d,open(L+n+'.pkl','wb'));print(n,flush=True)
SKO=hx('30120c 50241a 743a28 98553a b67250 ce8e68 e0a884 eec2a2 f8dac2 fff0e2 ffffff')
LY=[('skinm','.',SKO,'skin'),('hair','.','bone','smooth')]
D_=sprite(LY,w=300,h=520,ext=520/1300,cen=(0,.765,0.),yaw=0,pitch=0);D_['bald']=sprite(LY[:1],w=300,h=520,ext=520/1300,cen=(0,.765,0.),yaw=0,pitch=0);P0=D_['bald']['P'].astype(np.float32);D_=finish(D_,1);D_.pop('bald');D_['P']=P0;sv('bust',D_)
a=D_['im'].copy();a[~D_['m']]=(20,40,34);cv2.imwrite('/home/claude/px/vid/halfsentence/t/bust.png',cv2.resize(a,None,fx=2,fy=2,interpolation=0)[...,::-1])
