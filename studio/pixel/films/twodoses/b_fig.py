"""her in new colours, the see-through baby (chest and head free for the real organs), womb with violet water, newborns, small cells"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twodoses')
from fet import *
from art import ramp
A_='/home/claude/px/vid/twodoses/a/';l=lambda p:pickle.load(open(p,'rb'));O={};u8=lambda a:np.clip(a,0,255).astype(np.uint8)
def hue(a,rules,ks=1.):
    h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(int);o=h.copy()
    for lo,hi,to,s,v in rules:k=(h[...,0]>=lo)&(h[...,0]<=hi)&(h[...,1]>30);o[k,0]=to+(h[k,0]-(lo+hi)//2)//4;o[k,1]=np.clip(h[k,1]*s,0,255);o[k,2]=np.clip(h[k,2]*v,0,255)
    return cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_HSV2RGB)
S_=l(A_+'stand.pkl');O['her']=[(hue(d['im'],[(45,100,112,1.15,1.12),(114,179,20,.14,1.16)]),d['m']) for d in S_]
def glass(im,m,edge=(170,226,255)):
    g=(im@np.array([.3,.59,.11]))/255.;a=ramp(np.clip(.06+g*.66,0,.99),hx('0c0a30 17164a 262a6c 3a4690 5268b4 7494d2 a4c4ec'),.8);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);a[e]=edge;return a.astype(np.uint8),m
O['ghost']=glass(*[O['her'][0][0],O['her'][0][1]])
B=[];SC=96;ox,oy,rz=158,236,8
for k,b in((0,0),(.2,.8),(.35,1.5),(.15,.6)):
    f=fetus(k,b,SC,ox,oy,rz=rz);B.append(glass(f['im'],f['m']))
RV=rotm(0,0,rz)@rotm(6,-24,0);pr=lambda q:tuple((RV@np.array(q,float))[:2]*[SC,-SC]+[ox,oy]);O['gb']=B;O['chest']=pr((-.36,-.16,0));O['head']=pr((-.10,-1.44,0));O['nav']=pr((.42,.36,.15));print(O['chest'],O['head'],O['nav'])
w=l(A_+'womb.pkl');R=[(80,105,122,.85,1.0)];hi=w['high'];O['wbg']=w['bg'];O['wback']=(hue(hi['back'][0],R),hi['back'][1]);O['wfront']=hi['front'];O['FH']=w['FH']
c=l('/home/claude/px/vid/coveredexit/a/props.pkl');
def wrapc(a):
    a=hue(a,[(78,105,125,.7,1.1)]);y,x=np.mgrid[0:520,0:300];k=~((np.hypot((x-172)/38,(y-188)/42)<1))&(y>185);g=(a@np.array([.3,.59,.11]))[...,None]/255.;b=np.clip(np.array([228,214,255])*(g*1.12),0,255);st=(a[...,2].astype(int)-a[...,0]>4);a=np.where((k&~st)[...,None],b,a);return a.astype(np.uint8)
O['nb']=[(wrapc(a),m) for a,m in c['baby']]
b=l('/home/claude/px/vid/rhesus/assets_local/baby.pkl');O['face']=[(hue(a[...,:3].copy(),[(70,105,125,.7,1.1)]),a[...,3]>0) for a in b]
# red cells: thin dish seen at 12 turns, three sizes; gold, soap and blue beads
def ball(r,pal,ol):
    n=int(2*r+5)|1;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);bb=np.tile(B8+.5,(9,9))[:n,:n];v=.52-.34*(x+y)/(1.41*r)-.18*(d/r)**2+.45*np.exp(-((x+r*.38)**2+(y+r*.42)**2)/(r*.32)**2);p=pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+bb*.6),0,len(pal)-1).astype(int)];a=np.zeros((n,n,4),np.uint8);a[d<r+1.1]=(*ol,255);k=d<r;a[k,:3]=p[k];return a
def rbc(r,i,pal):
    n=int(2*r+7)|1;y,x=np.mgrid[0:n,0:n]-n//2;a=i/12*math.pi;t=.45+.55*abs(math.cos(a*1.0+.4));c_,s_=math.cos(a),math.sin(a);u=x*c_+y*s_;v_=(-x*s_+y*c_)/t;d=np.hypot(u,v_);bb=np.tile(B8+.5,(9,9))[:n,:n];v=.55-.22*(x+y)/r-.42*np.exp(-(d/(r*.42))**2)*(t>.6)+.18*np.exp(-((d-r*.72)/(r*.2))**2);p=pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+bb*.6),0,len(pal)-1).astype(int)];o=np.zeros((n,n,4),np.uint8);o[np.hypot(u,np.sign(v_)*np.maximum(np.abs(v_)*t-1.3,0)/t)<r+.9]=(38,2,14,255);k=d<r;o[k,:3]=p[k];return o
RP=hx('4a0612 84101e b8242c e04a40 f88464 ffc4a0');RD=hx('3a0820 641434 8c284c b44868 d87c90 f4b8bc')
O['rbc']={s:[rbc(s,i,RP) for i in range(12)] for s in(4,6,8,11)};O['rbd']={s:[rbc(s,i,RD) for i in range(12)] for s in(4,6,8,11)}
O['gold']={r:ball(r,hx('8a4406 c87812 f0a81c ffd048 fff09c ffffff'),(50,18,6)) for r in(2.2,3,4,5.5,8)};O['soap']={r:ball(r,hx('4a9a98 7cc8bc aae6d4 d4faea ffffff ffffff'),(16,50,66)) for r in(2.2,3,4,5.5)};O['blue']={r:ball(r,hx('4a1488 7a34c8 a864f0 d09cff f4e0ff'),(26,6,52)) for r in(3,4,5.5)};O['h2o']={r:ball(r,hx('1060a8 2c90d4 68c0ee b4ecff ffffff'),(6,30,70)) for r in(2.2,3,4)}
# helper cell: soft star
def star(i,R=17):
    n=2*R+9|1;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);a=np.arctan2(y,x);r=R*(.42+.50*np.clip(np.cos(a*5+i*1.3+.5*np.sin(a*2+i)),0,1)**2.2);bb=np.tile(B8+.5,(9,9))[:n,:n];v=.62-.26*(x+y)/R-.25*(d/r)**2;p=hx('0c3a44 146468 2c9890 5ccab0 a4eece f0fff0');q=p[np.clip(np.floor(np.clip(v,0,.99)*6+bb*.6),0,5).astype(int)];o=np.zeros((n,n,4),np.uint8);o[d<r+1.4]=(6,24,36,255);k=d<r;o[k,:3]=q[k];e=np.hypot(x,y)<4.6;o[e]=(20,60,90,255);e=np.hypot(x,y)<3.4;o[e]=(110,120,220,255);return o
O['star']=[star(i) for i in range(6)]
pickle.dump(O,open(A_+'fig.pkl','wb'))
T=[]
z=np.full((H,W,3),(60,40,90),np.uint8)
for a,m in(O['her'][0],O['ghost'],O['gb'][0],O['nb'][0],O['face'][0]):q=z.copy();q[m]=a[m];T.append(q)
q=O['wbg'].copy();a,m=O['wback'];q[m]=a[m];a,m2=O['FH'][0];q[m&m2]=a[m&m2];a,m=O['wfront'];q[m]=a[m];T.append(q)
q=z.copy();x=6
for s in(O['rbc'][11][0],O['rbc'][11][3],O['rbc'][8][6],O['rbd'][8][2],O['gold'][8],O['gold'][4],O['soap'][5.5],O['blue'][5.5],O['star'][0],O['star'][1]):h=s.shape[0];kk=s[...,3]>0;q[20:20+h,x:x+h][kk]=s[...,:3][kk];x+=h+2
T.append(q);cv2.imwrite('/home/claude/px/vid/twodoses/t/fig.png',np.concatenate(T,1)[...,::-1])
