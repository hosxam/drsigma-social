"""the man (red watery right eye), the patch hand, the gloved hand, his bedroom at sunrise"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
A_='/home/claude/px/vid/warmpatch/a/';BT=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
s=open('/home/claude/px/vid/vertigo/people.py').read()
def rp(a,b,n=1):
    global s;assert a in s,a;s=s.replace(a,b)
rp("pale=0.,light=(0,0)):","pale=0.,light=(0,0),red=0.,spot=0.,wet=0.):");rp("pale,*light],2))","pale,*light,red,spot,wet],2))")
rp("car=inn&(u<-.80)","""
                if red>0 and i==0:
                    rk=red*np.clip(.55+.45*np.abs(u)+.25*np.sin(X*1.3+np.sin(Y*1.1)*2)*np.sin(Y*1.7),0,1);k=inn&(b+.5<rk);r[k]=np.clip(r[k]*np.array([1.,.62,.60])+np.array([6,-2,-2]),0,255).astype(np.uint8);ve=inn&(np.abs(np.sin(v*1.15+1.1*np.sin(X*.8))-.2)<.13*max(1,e1*1.2))&(np.abs(u)>.42);r[ve]=(200,44,50)
                car=inn&(u<-.80)""")
rp("ls=(np.abs(u)<1.06)","""if o>.03 and spot>0 and i==0:
                q=(((X-gx+2.6)/1.15)**2+((v+cy-gy+2.2)/.95)**2)<spot;r[q]=(238,232,214)
            if o>.03 and wet>0 and i==0:
                q=inn&(v<lo+1.5+.35*np.sin(X*1.4+wet*9));r[q]=np.clip(r[q].astype(int)+np.array([26,52,62]),0,255);q=inn&(np.abs(v-lo-1.5-.35*np.sin(X*1.4+wet*9))<max(.22,e1*.5));r[q]=(255,255,255)
            if red>0 and i==0:
                q=(np.abs(u)<1.18)&((v>=up)&(v<up+4.6)|(v<=lo)&(v>lo-4.2))&(b+.5<red*.62);r[q]=np.clip(r[q]*np.array([1.,.72,.72]),0,255).astype(np.uint8)
            ls=(np.abs(u)<1.06)""")
rp("r[lid]=f[lid]","r[lid]=f[lid]")
g_=dict(__name__='x');exec(compile(s,'people','exec'),g_);Man=g_['Man']
_o=pickle.load(open(A_+'man.pkl','rb'));MQ,MB,MP,MF=Man(_o['q']),Man(_o['bed']),Man(_o['prof']),Man(_o['front'])
if 'close' in _o:MC=Man(_o['close'])
def tears(im,M,t,k,x0=-39.,n=2):
    """a wet line runs down the cheek with drops sliding in it"""
    X,Y=M.X,M.Y;cx=x0-2.2*np.sin((803-Y)/13)-(803-Y)*.05;d=X-cx;L=803-k*62;q=(np.abs(d)<1.5)&(Y<804)&(Y>L)&M.f
    im[q]=np.clip(im[q]*.80+np.array([46,62,70]),0,255).astype(np.uint8);q&=(d<-.6);im[q]=np.clip(im[q]*.6+np.array([110,120,124]),0,255).astype(np.uint8)
    for i in range(n):
        p=(t*.62+i/n)%1.;yy=803-p*62
        if yy<L:continue
        r=2.0 if M is not MC else 1.5;e=np.hypot(X-(x0-2.2*np.sin((803-yy)/13)-(803-yy)*.05),(Y-yy)*(.62 if 0 else .72)*np.where(Y>yy,.62,1.25));q=(e<r+(.7 if M is not MC else .3))&M.f;im[q]=(140,84,76);q=(e<r)&M.f;im[q]=(178,214,232);q=(np.hypot(X-(x0-2.2*np.sin((803-yy)/13)-(803-yy)*.05)+.8,Y-yy-.9)<.9)&M.f;im[q]=(255,255,255)
# ---------------------------------------------- hands
def _pad():
    h=pickle.load(open(A_+'hbis.pkl','rb'));im,bm=h['im'].copy(),h['bm'];y,x=np.mgrid[0:480,0:520].astype(float);cx,cy=h['cc'];u,v=h['uv'];r=np.random.default_rng(3)
    ys,xs=np.nonzero(bm);cx,cy=xs.mean(),ys.mean();rx,ry=np.ptp(xs)/2,np.ptp(ys)/2;d=np.hypot((x-cx)/rx,(y-cy)/ry);n=cv2.GaussianBlur(r.standard_normal((480,520)),(0,0),1.0);n/=n.std();n2=cv2.GaussianBlur(r.standard_normal((480,520)),(0,0),7);n2/=n2.std()
    G=hx('5a5670 86839c aeabc0 cfcdda e6e5ea f4f3f0 fdfcf8 ffffff');w=np.sin(x*np.pi/2.6)*np.sin(y*np.pi/2.6)
    q=.70+.06*w+.03*n+.04*n2-.16*((x-cx)/rx+(y-cy)/ry)*.5-.22*np.clip((d-.72)/.28,0,1)**2+.10*np.exp(-((d-.80)/.05)**2);bb=np.tile(B8,(61,66))[:480,:520];c=G[np.clip(np.floor(q*8+bb*.8),0,7).astype(int)];im[bm]=c[bm];st=bm&(np.abs(d-.86)<.018)&(np.sin(np.arctan2(y-cy,x-cx)*34)>-.2);im[st]=G[1]
    return im,h['m'],(cx,cy)
PIM,PMM,PCC=_pad();GRB=pickle.load(open(A_+'hgrab.pkl','rb'))['grab']
def paste(im,a,m,A,al=None):
    s=(im.shape[1],im.shape[0]);q=cv2.warpAffine(a,A,s,flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0;o=np.zeros_like(k);o[5:,4:]=k[:-5,:-4];o&=~k;im[o]=(im[o]*.62).astype(np.uint8);im[k]=q[k];return k
def about(cx,cy,x,y,sc,rot,flip=False):
    """matrix that puts sprite point (cx,cy) on (x,y)"""
    a=math.radians(rot);c,s_=math.cos(a)*sc,math.sin(a)*sc;f=-1 if flip else 1;return np.float32([[c*f,s_,x-c*f*cx-s_*cy],[-s_*f,c,y+s_*f*cx-c*cy]])
def pathand(im,x,y,sc=.62,rot=62):return paste(im,PIM,PMM,about(*PCC,x,y,sc,rot))
def glove(im,x,y,i=3,sc=.62,rot=0):d=GRB[i];return paste(im,d['im'],d['m'],about(84,122,x,y,sc,rot))
# ---------------------------------------------- bedroom, first sun through a tall window
def room(seed=2):
    Y,X=np.mgrid[0:H,0:W].astype(float);n1=noise(H,W,1.1,3);n3=noise(H,W,18,5);WL=hx('140a26 23123c 351d52 4b2c68 64407c 80578e a07599 c29aa6')
    v=.40+.05*n3+.02*n1-.0011*(X-60)+.05*(np.sin(X/9)>.86);im=ramp(np.clip(v,0,.99),WL,.8)
    x0,x1,y0,y1=-20,92,40,330;g=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);sk=ramp(np.clip(.95-.0024*(Y-y0)+.05*n3-0*X,0,.99),hx('e8643c f2844a f8a65c fcc676 fee09a fff2c8 fffbe6'),.9);im[g]=sk[g]
    b=noise(1,W,7,4)[0];top=236+np.round(np.cumsum(np.random.default_rng(3).normal(0,1,W))*.0+np.repeat(np.random.default_rng(6).uniform(-26,16,W//12+1),12)[:W]);k=g&(Y>top[None]);im[k]=ramp(np.clip(.4+.1*n1-.002*(Y-230),0,.99),hx('5a2a58 7a3c66 9c5474 bc7080 d8928c'),.7)[k]
    fr=((np.abs(X-x1)<5)|(np.abs(X-36)<3))&(Y>y0-6)&(Y<y1+6)|((np.abs(Y-y0)<5)|(np.abs(Y-186)<3)|(np.abs(Y-y1)<6))&(X<x1+5);im[fr]=ramp(np.clip(.6-.002*Y+.05*n1+.2*(X<90),0,.99),hx('3a2038 5a3650 825470 a87c8e d0aaae f0d8cc'),.7)[fr];o=fr&~(np.roll(fr,1,1)&np.roll(fr,-1,1)&np.roll(fr,1,0)&np.roll(fr,-1,0));im[o]=(28,12,32)
    # curtain on the right of the window, sun patch on the wall
    q=(X>92)&(X<128+4*np.sin(Y/40))&(Y>22);f=.5+.28*np.sin(X/3.2+.6*np.sin(Y/50))+.04*n1-.012*(X-92);im[q]=ramp(np.clip(f,0,.99),hx('0c2a3a 124458 1c6478 2e8898 54aeb4 8ed0cc c8ece0'),.7)[q]
    s=(X-Y*.35>60)&(X-Y*.35<150)&(Y>70)&(Y<300)&(X>140)&(np.abs(X-Y*.35-104)>3);k=s&(BT<.42);im[k]=np.clip(im[k]*.6+np.array([150,84,52]),0,255).astype(np.uint8);return im
ROOM=room()
def dust(im,t,n=26,x0=100,x1=300):
    r=np.random.default_rng(9)
    for i in range(n):
        x=x0+(r.uniform()*(x1-x0)+t*r.uniform(2,7))%(x1-x0);y=(r.uniform()*H-t*r.uniform(3,10))%H
        if math.sin(t*2+i)>-.3:im[int(y),int(x)%W]=(255,224,170)
def him(t,patch=False,M=None,bgim=None,dy=0,dx=0,sun=0.,tear=1.,**f):
    """portrait with the room behind"""
    M=M or MQ;im=(ROOM if bgim is None else bgim).copy();dust(im,t);a=M.face(**f).copy()
    if tear>0 and not patch:tears(a,M,t,tear)
    m=M.m.copy();yb=int(round(1.2*math.sin(t*2.1)));put(im,a,m,W/2+dx,H/2+dy+yb);return im
def eyexy(M,x,y,dx=0,dy=0,t=0):
    k=np.hypot(M.X-x,M.Y-y);j=np.unravel_index(np.argmin(k),k.shape);return j[1]+dx,j[0]+dy+int(round(1.2*math.sin(t*2.1)))
