"""big faces of the two friends: laughing, stopped, asking"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slackhammock')
import pset
from pset import PC,SKA,SKB
import bk_ppl
from geope import *
import geope,pickle,time;from facepe import paint,hx as hf
from kit import ramp
import os;os.chdir('/home/claude/px/mesh');t0=time.time();OUT='/home/claude/px/vid/slackhammock/'
def jaw(v,o,n):
    if n!='VH_F_skin':return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.636)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0170*o*w;v[:,2]-=.003*o*w
    c=np.exp(-(((np.abs(x+.006)-.040)/.017)**2+((y-.726)/.018)**2))*(z>0);v[:,2]+=.0055*o*c;v[:,1]+=.003*o*c;return v
def shape(v,who):
    kx,ky=dict(H=(.98,1.02),F=(1.04,.975))[who];v=np.array(v,float);w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(kx-1)*w)-.006;v[:,1]=.70+(v[:,1]-.70)*(1+(ky-1)*w);return v
UN=dict(H=hf('2a0810 460e1a 661826 862634 a43a42 be5450 d47466 e6988a f2bcae fae0d6 fff6f2').astype(int),F=hf('2c1604 4a2808 6a3c0c 8c5212 ac6c1c c8882c dea64a eec274 f8dca4 feF0d2 fffaee').astype(int))
def head(who,o,roll=0,yaw=None):
    w=pset.WHO[who];geope.TUc=UN[who].astype(np.uint8);d=sprite([('skinf','.',w['sk'],'skin'),('hijab','.',w['hj'],'x'),(D+'tunic.glb','.',w['dr'],'skin',drape)],aon=16,deform=lambda v,n:shape(hijab(jaw(v,o,n),n),who) if n!='tunic' else hijab(v,n),w=300,h=520,ext=.36,cen=(-.004,.690,0),yaw=dict(H=14,F=-14)[who] if yaw is None else yaw,pitch=0,roll=roll);return fix(d)
def expr(d,who,o,eye,gaze=(0,0),worry=0.,smile=0.,flush=0.):
    kx,ky=dict(H=(.98,1.02),F=(1.04,.975))[who];P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/kx-.006;P[...,1]=.70+(P[...,1]-.70)/ky;sk=d['face']&(P[...,2]>-.045);x,y=P[...,0],P[...,1];a=paint(d['im'],P,d['face'],max(eye,.02) if eye>=0 else .02,worry,gaze,1.,0.,smile,0.,flush);g=(d['im']@np.array([.3,.59,.11]))/255.;mx,my=-.0075,.6985
    if eye<0:                               # laughing eyes: shut, bowed upwards
        a2=paint(d['im'],P,np.zeros_like(d['face']),1.)
        for s,ex in((-1,-.0425),(1,.0305)):
            e=(x-ex)/.0165;k=sk&(np.abs(e)<1.12)&(y<.7735)&(y>.7545);a[k]=a2[k];yc=.7615+.0052*(1-e*e);k=sk&(np.abs(e)<1.06)&(np.abs(y-yc)<.0013);a[k]=(34,12,18);k=sk&(np.abs(e)<.95)&(np.abs(y-yc+.0046)<.0008);a[k]=(a[k]*.72).astype(np.uint8);k=sk&(np.abs(e)<.95)&(np.abs(y-yc-.0050)<.0007);a[k]=(a[k]*.72).astype(np.uint8)
            q=(x-ex)*s-.0185
            for j in(-1,0,1):k=sk&(q>0)&(q<.0085)&(np.abs(y-.7615-j*(.0028+q*.35))<.0006);a[k]=(a[k]*.70).astype(np.uint8)
    if o>0:
        W_=.0265+.0085*smile;u=(x-mx)/W_;top=my+.0010+.0105*smile*u*u;bot=my-.0004-.0215*o*np.clip(1-np.abs(u)**2.2,0,1)**.62+.0105*smile*u*u
        rim=sk&(np.abs(u)<1.07)&(y<top+.0052*np.clip(1-np.abs(u)**3,0,1)+.0008)&(y>bot-.0062*np.clip(1-np.abs(u)**2.6,0,1)**.7-.0008);w=ramp(np.clip(g*.9+.12,0,.99),hf('561420 7c2430 a03a42 bc5456 d27470 e8998e'),.7);a[rim]=w[rim];z=sk&(np.abs(u)<.98)&(y<top)&(y>bot);a[z]=(40,6,18)
        tg=z&(y<bot+.0085*o)&(np.abs(u)<.62);a[tg]=(206,84,90);a[tg&(np.abs(u)<.03)]=(150,48,62);tt=z&(y>top-.0068*min(1,o*1.6))&(np.abs(u)<.86);a[tt]=(250,244,234);k=tt&(np.abs((u*7.5+.5)%1-.5)<.055);a[k]=(196,180,176);k=z&(y>top-.0010);a[k]=(120,34,44)
        for s in(-1,1):
            xx=(x-mx)*s;q=np.clip((.7300-y)/.034,0,1);k=sk&(np.abs(xx-(.0205+.0205*q**.8))<.0011)&(y<.7300)&(y>.6960);a[k]=(a[k]*.66).astype(np.uint8)
    return dict(im=a,m=d['m'],face=d['face'])
if __name__=='__main__':
    H={q:head('H',q,r) for q,r in((0,0),(1,-9),(.6,-3))};F={q:head('F',q,r) for q,r in((0,0),(1,8))}
    o=dict(H=dict(laugh=expr(H[1],'H',1,-1,smile=1,flush=.8),laugh2=expr(H[.6],'H',.6,-1,smile=1,flush=.8),stop=expr(H[0],'H',0,1.12,(.30,-.02),.9,0,.9),ask=expr(H[0],'H',0,1.,(.0,.10),.75,0,.4),blink=expr(H[0],'H',0,.05,(0,0),.7,0,.4),smile=expr(H[0],'H',0,1.,(0,0),0,.9,.5)),
      F=dict(laugh=expr(F[1],'F',1,-1,smile=1,flush=.8),calm=expr(F[0],'F',0,1.,(0,0),0,.5,.2),urge=expr(F[0],'F',0,1.18,(-.28,-.02),1.,0,.5),blink=expr(F[0],'F',0,.05,(0,0),0,.5,.2)))
    pickle.dump(o,open(OUT+'a/faces.pkl','wb'));R=[]
    for d in list(o['H'].values())+list(o['F'].values()):a=d['im'].copy();a[~d['m']]=(40,40,80);R.append(a)
    cv2.imwrite(OUT+'t/face.png',np.concatenate([np.concatenate(R[:5],1),np.concatenate(R[5:],1)])[...,::-1]);print(time.time()-t0)
