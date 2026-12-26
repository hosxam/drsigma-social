"""man (violet shirt), tea glass in the hand; reused sprites gathered in one pickle"""
import sys;sys.path[:0]=['/home/claude/px/vid/nightbiscuit','/home/claude/px/vid/eyebrow','/home/claude/px']
import warnings;warnings.filterwarnings('ignore')
from kit import *
import scen as NB
V='/home/claude/px/vid/';O=V+'rooftank/a/';pk=lambda n:pickle.load(open(V+n+'.pkl','rb'))
VIO=hx('1c0c38 341a5e 4e2a86 6a3eac 8a5cca ac84e2 ceb0f2 ece0fc');LG=np.array([.3,.59,.11])
def recol(a,k,pal,gain=1.,off=0.):
    g=(a@LG)/255.*gain+off;b=np.tile(B8,(a.shape[0]//8+1,a.shape[1]//8+1))[:a.shape[0],:a.shape[1]];o=a.copy();o[k]=pal[np.clip(np.floor(g*len(pal)+b*.8),0,len(pal)-1).astype(int)][k];return o
R={}
a=NB.BUST.im.astype(int);k=NB.BUST.m&((a[...,0]-a[...,1])<.27*a[...,0]+4)&(a[...,0]-a[...,2]>30);yy=np.arange(600)[:,None];k&=yy>250
xx=np.arange(380)[None];vl=np.where(xx<118,286,np.where(xx<194,290+(xx-118)*.86,np.where(xx<266,356-(xx-194)*.86,290)));k=NB.BUST.m&(yy>vl)
ST=dict(worry=dict(open=(1.05,1.05),worry=.9,brow=(.3,.3)),worryb=dict(open=(.06,.06),worry=.9,brow=(.3,.3)),down=dict(open=(.62,.62),worry=.9,brow=(.25,.25),gaze=(0,-3.2)),calm=dict(open=(.95,.95),worry=0.,smile=.35),calmb=dict(open=(.06,.06),worry=0.,smile=.35),say=dict(open=(1.,1.),worry=.4,mouth=.4),say2=dict(open=(1.,1.),worry=.4,mouth=.1))
R['man']={n:recol(NB.BUST.draw(**q),k,VIO,.86,-.08) for n,q in ST.items()};R['mm']=NB.BUST.m
c=pk('mondaytablet/a/cup');im,m=c['im'].copy(),c['m'];y,x=np.mgrid[0:440,0:440].astype(float)
g=m&(im[...,1].astype(int)>=im[...,0].astype(int)-14)&(x>330);g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;im=recol(im,g&m,VIO,1.05,-.12)
cx,cy,rx,ry=152,156,72,28;hw=lambda y:72-15*(y-156)/192.
d=np.abs(x-cx)/hw(y);rim=((x-cx)/rx)**2+((y-cy)/ry)**2;bot=348-0+0*x;yb=330+16*np.sqrt(np.clip(1-((x-cx)/58)**2,0,1))
body=((d<1)&(y>=cy)&(y<yb))|(rim<1);body0=c['m']&(d<1.03)&(y>120)&(x<228);im2=im.copy();m2=m.copy();m2[(y>=yb)&(x<228)&(x>85)]=False;m2|=body
u=(x-cx)/hw(y);b=np.tile(B8,(55,55));P=lambda v,p:hx(p)[np.clip(np.floor(np.clip(v,0,.999)*len(hx(p))+b*.8),0,len(hx(p))-1).astype(int)]
tl=cy+22;ts=((x-cx)/(hw(tl)-3))**2+((y-tl)/25)**2
gl=P(.50+.30*np.exp(-((u+.72)/.10)**2)+.20*np.exp(-((u-.80)/.07)**2)-.10*u,'2a2c54 4a5486 7488b4 a4bcd8 d4e6f2 f6fcff');tea=P(.40+.34*np.exp(-((u+.55)/.16)**2)+.20*np.exp(-((u-.62)/.12)**2)-.20*np.abs(u)**3+.10*(y-200)/150,'2c0608 560c0a 861c0c b63a10 dc6418 f49a34 ffd070')
im2[body]=gl[body];k=(d<.95)&(y>tl)&(y<yb-13);im2[k]=tea[k];top=P(.55-.25*(y-tl)/25+.2*np.exp(-((x-118)/14)**2-((y-tl+6)/5)**2),'6a140c 9c2c10 cc5418 ee8a34 ffc468');k=ts<1;im2[k]=top[k];k=(ts<1.12)&(ts>=1);im2[k]=(255,214,140)
k=(rim<1)&(rim>.86);im2[k]=(246,214,120);im2[k&(x>cx+20)]=(196,148,60);k=(np.abs(y-(tl+42)-26*np.sqrt(np.clip(1-u*u,0,1))+26)<2)&(d<.97);
for q in(52,58):k=(np.abs(y-(tl+q-4)-20*np.sqrt(np.clip(1-u*u,0,1)))<1.4)&(d<.98);im2[k]=(255,220,120)
k=(np.abs(u+.62)<.045)&(y>tl+30)&(y<yb-22);im2[k]=(255,240,214);e=body&~(cv2.erode(body.astype(np.uint8),np.ones((3,3)))>0);im2[e]=(24,10,30)
R['cup']=(im2,m2);R['tea']=(ts<1)
n=pk('curledhand/a/neck');R['neck']=n['b'][0][:3];R['thy']=n['t'][0][:3]
R['heart']=[h[:2] for h in pk('sofastairs/a/heart')['beat']];R['air']=pk('silentchest/a/tubes')['close'];tb=pk('tabletfortwo/a/tab');R['tab']=(tb['t'][5]['im'],tb['t'][5]['m']);t=pk('tabletfortwo/a/tube');R['tube']=(t['im'],t['m'],t['pid']);R['fol']=pk('quietmanager/a/fol')['im'];h=pk('latebill/a/thr');R['thr']=(h['r2'],h['c2']);f=pk('steaksoup/a/food');print(f.keys());R['soup']=f['soup'] if 'soup' in f else None
pickle.dump(R,open(O+'m.pkl','wb'))
from PIL import Image
i=np.full((600,1700,3),70,np.uint8)
for j,q in enumerate(('worry','down','calm')):z=i[:,j*380:j*380+380];z[R['mm']]=R['man'][q][R['mm']]
z=i[80:520,1200:1640];z[m2]=im2[m2];Image.fromarray(i).save(V+'rooftank/t/bk.png')
