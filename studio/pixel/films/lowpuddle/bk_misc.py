"""reused sets gathered in one place, recoloured: python3 bk_misc.py man|food|rest"""
import sys;A=sys.argv[1];V='/home/claude/px/vid/';O=V+'lowpuddle/a/'
sys.path[:0]={'man':[V+'nightbiscuit',V+'eyebrow'],'food':[V+'seedwind',V+'pearlstring'],'rest':[]}[A]+['/home/claude/px']
from kit import *
LG=np.array([.3,.59,.11]);B=lambda s:np.tile(B8,(s[0]//8+1,s[1]//8+1))[:s[0],:s[1]]
def recol(a,k,pal,g=1.,o=0.):
    v=(a.astype(float)@LG)/255.*g+o;p=hx(pal);r=a.copy();r[k]=p[np.clip(np.floor(v*len(p)+B(v.shape)*.8),0,len(p)-1).astype(int)][k];return r
GOWN='1c2c44 34506e 527a9a 78a4bc a2c8d4 c8e2e6 e6f4f2 fbfffc'
o={}
if A=='man':
    import scen as NB
    yy,xx=np.mgrid[0:600,0:380];vl=np.where(xx<118,286,np.where(xx<194,290+(xx-118)*.86,np.where(xx<266,356-(xx-194)*.86,290)));k=NB.BUST.m&(yy>vl)
    hem=np.abs(yy-vl-5)<4;dot=(np.hypot((xx+(yy//24%2)*12)%24-12,yy%24-12)<3)
    def draw(**q):
        a=NB.BUST.draw(**q);f=cv2.medianBlur(a,9);a=np.where(k[...,None],(f*.8+a*.2).astype(np.uint8),a);r=recol(a,k,GOWN,1.05,.12);r[k&dot&~hem]=(r[k&dot&~hem]*np.array([.45,.62,.86])).astype(np.uint8);r[k&hem]=(r[k&hem]*np.array([.42,.62,.80])).astype(np.uint8);return r
    S=dict(hot=dict(open=(.72,.72),worry=1.,brow=(.4,.4)),hotb=dict(open=(.06,.06),worry=1.,brow=(.4,.4)),ache=dict(open=(.35,.35),worry=1.,brow=(.6,.6),mouth=.25),look=dict(open=(1.05,1.05),worry=.9,brow=(.2,.2)))
    o=dict(im={n:draw(**q) for n,q in S.items()},m=NB.BUST.m,hosp=NB._hosp());z=[o['im']['hot'],o['im']['ache'],o['hosp']]
if A=='food':
    import scen as SW
    o=dict(plate=[SW.plate(0.,-x) for x in(.4,.5,.55,.6,.65,.7,.8)],wc=[SW.wc(i/48.,0.,1.) for i in range(48)]);z=[o['plate'][0],o['plate'][-1],o['wc'][0],o['wc'][12]]
if A=='rest':
    pk=lambda n:pickle.load(open(V+n+'.pkl','rb'));sc=[]
    for d in pk('stone/a/scan'):
        a=d['im'].copy();r,g,b=[a[...,i].astype(int) for i in range(3)];k=(d['m']>0)&(r>b+45)&(g>b+22)&(g>r*.62)&(np.arange(520)[:,None]<330);k=cv2.morphologyEx(k.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)));nl,lb,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))));k=lb==1+int(np.argmax(st[1:,4]));k=(cv2.morphologyEx(k.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(19,19)))>0)&(d['man']>0)&(b<r*.62)&(g>r*.5)&(g<r*.98)&(b<g);sc.append(recol(a,k,GOWN,1.25,.10))
    l=pk('smokealarm/a/lie');h=pk('psacalendar/a/hand')
    o=dict(scan=sc,bed=[(q['n'],q['l'],q['lens'] if 'lens' in q else None) for q in l],hand={n:(h[n]['im'],h[n]['m'],h[n]['J']) for n in('pinch','push')},head=l[0]['pt']['head']);z=[sc[0],sc[9],l[0]['l'],l[1]['n']]
pickle.dump(o,open(O+A+'.pkl','wb'));cv2.imwrite(V+f'lowpuddle/t/{A}.png',np.hstack([np.pad(q[:520,:380],((0,520-min(520,q.shape[0])),(0,4),(0,0))) for q in z])[...,::-1])
