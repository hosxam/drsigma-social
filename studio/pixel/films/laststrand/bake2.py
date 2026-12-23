from scen import *
def rec(im,m,pal,lum=1.1,off=0.,only=None):
    g=(im.astype(float)@np.array([.3,.59,.11]))/255.;h,w=g.shape;k=m&(g>.13) if only is None else m&(g>.13)&only;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];p=hx(pal);o=im.copy();o[k]=p[np.clip(((g-.10)*lum+off)*len(p)+b*.75,0,len(p)-1).astype(int)][k];return o.astype(np.uint8)
VIO='1a0c34 301a58 482c80 6444a4 8264c2 a288da c2aeec dcd0f8 f2ecfe ffffff'
TEA='04242c 083e46 0e5c60 188080 2ca49c 56c4b4 90dece c4f2e4 effffa ffffff'
SCR='041a30 0a2c4a 124466 1e6086 3480a4 5aa2be 8cc4d6 bce0ea e6f6fa'
P='/home/claude/px/vid/';pi=lambda f:pickle.load(open(P+f,'rb'));O={}
d=pi('psacalendar/a/hand.pkl')
for n in('pinch','open','push'):
    q=d[n];im,m=q['im'],q['m'];r_,g_,b_=[im[...,i].astype(int) for i in range(3)];sl=m&(b_>=r_-8);sl=cv2.morphologyEx(sl.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0;sl=cv2.morphologyEx(sl.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0
    x=X_[:1,:1];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w]
    if n=='pinch':sl&=(xx+yy)>315
    else:sl&=yy>270
    a=rec(im,m,VIO,1.25,0,~sl);a=rec(a,m&sl,SCR,.95);O['j_'+n]=dict(im=a,m=m)
d=pi('paperpouch/a/hands.pkl')
O['grab']=[]
for q in d['grab']:
    im,m=q['im'],q['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];sl=(im[...,0].astype(int)>im[...,2].astype(int)-60)&m&(xx>250);sl=cv2.morphologyEx(sl.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0
    a=rec(im,m,TEA,1.35,0,~sl);O['grab'].append(dict(im=a,m=m))
# macro frames: tearing, then the snap
G=[];C0=[(0,0,0,0)]
for i in range(8):u=i/7;G.append(macro(0,u,0,26*u))
T=[]
for i in range(10):u=(i+1)/10;T.append(macro(64*u**.8,1,0,26))
S_=[]
for i in range(7):u=(i+1)/7;S_.append(macro(64+46*u,1-.6*u,13*u,26))
O['pull']=G;O['tear']=T;O['snap']=S_
# lower belly: a square window in the blue sheet; nothing else is uncovered
v=.60+.05*N3+.035*N1-.20*(X_-110)/300-.10*(Y_-200)/300+.10*np.exp(-(((X_-110)/80)**2+((Y_-170)/70)**2))
sk=ramp(np.clip(v,0,.99),hx('5e2a1c 7e3e28 a05a3a c07a50 da9a6c eebb8c fad6ae'),.95);r=np.random.default_rng(4)
for _ in range(260):x,y=r.integers(4,W-4),r.integers(4,H-4);sk[y,x]=(sk[y,x]*.86).astype(np.uint8)
im=cloth('04242c 083a44 0e545c 187078 2a9094 50b0ae 84d0c8 bce8de',21,.7);e=3*np.sin(Y_/24.)+1.2*N2;f=3*np.sin(X_/27.)+1.2*N2
win=(X_>52+e)&(X_<250+e)&(Y_>96+f)&(Y_<318+f);hem=cv2.dilate(win.astype(np.uint8),np.ones((19,19)))>0;im[hem]=np.clip(im[hem]*1.18+12,0,255).astype(np.uint8);ln=(cv2.dilate(win.astype(np.uint8),np.ones((13,13)))>0)&~(cv2.dilate(win.astype(np.uint8),np.ones((11,11)))>0)&((X_+Y_).astype(int)%7<4);im[ln]=(20,70,76);im[(cv2.dilate(hem.astype(np.uint8),np.ones((3,3)))>0)&~hem]=(8,40,48)
im[cv2.dilate(win.astype(np.uint8),np.ones((3,3)))>0]=OL;im[win]=sk[win];s=win&~(np.roll(np.roll(win,9,0),9,1));im[s]=(im[s]*.62).astype(np.uint8)
O['belly']=im
pickle.dump(O,open(HERE+'a/misc.pkl','wb'))
g=DRAPE.copy();paste(g,O['j_pinch'],170,260);k=DRAPE.copy();paste(k,O['j_pinch'],180,250);paste(k,O['grab'][3],60,300,1,20,flip=True);z=DRAPE.copy();paste(z,O['j_push'],150,260);paste(z,O['grab'][0],150,120)
cv2.imwrite(HERE+'w/b2.png',np.concatenate([G[7],T[4],T[9],S_[3],S_[6],im,g,k,z],1)[...,::-1])
