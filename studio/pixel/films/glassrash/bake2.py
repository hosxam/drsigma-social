"""see-through body + organs, his back, his head lying down"""
import sys,time
sys.path.insert(0,'/home/claude/px/vid/appendix')
from lib3d import *
import lib3d as LB
OUT='/home/claude/px/vid/glassrash/a/'
P_['hairb']=hx('07060a 0e0b10 16121a 201a24 2c242e 3a303a 4a3e46 5c4e54 706064 887878 a89898')
def dump(n,d):
    d={k:v for k,v in d.items() if k!='pix'};pickle.dump(d,open(OUT+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
t0=time.time();VB=dict(w=300,h=520,ext=1.06,cen=(0,.42,0),yaw=0,pitch=0)
def lie(v,n=''):return v
w=sys.argv[1:];o=[]
if 'body' in w:
    s=sprite([('skinm','.','skin','skin'),('hair','.','hairb','smooth')],aon=20,aol=.05,**VB);dump('bskin',s)
    g=sprite([('brain','Allen','brain','brain'),('lung','.','lung','lung'),('liver','.','liver','lobe'),('spleen','.','spleen','lobe'),('trachea','.','cart','cartilage'),('sbowel','jejunum|ileum','gut','tube'),('colon','^(?!.*(vermiform|rectum))','colon','haustra')],aon=16,aol=.03,**VB);dump('borg',g);o+=[s,g]
if 'back' in w:
    def XH(X,mt):
        x,y,z=X[...,0],X[...,1],X[...,2];r=lambda q:np.exp(-q**2);h=-.0040*r(x/.016)*S01(y,.02,.10)
        for i in range(14):h=h+.0011*r((y-(.03+i*.036))/.013)*r(x/.012)
        for sd in(1,-1):h=h+.0030*r((sd*x-.045)/.020)*S01(y,.05,.15)-.0035*r(np.hypot(sd*x-.052,(y-.045))/.012)
        return h
    LB.XH=XH;s=LB.__dict__['sprite']([('skinm','.','skin','skin')],w=300,h=520,ext=.62,cen=(0,.22,0),yaw=180,pitch=0,aon=22,aol=.05);LB.XH=lambda X,mt:0;dump('back',s);o.append(s)
if 'lie' in w:
    def XT(X,mt):
        q=vn(np.stack([X[...,0]*.5,X[...,1]*.5,X[...,2]*2.2],-1),300,4);return (mt==1)*(.10*q)
    LB.XT=XT;S=LB.__dict__['sprite'];L=[('skinm','.','skin','skin'),('hair','.','hairb','smooth')]
    s=S(L,w=300,h=520,ext=.56,cen=(.0,.735,-.03),yaw=62,roll=90,pitch=0,aon=24,aol=.05);dump('lie',s)
    q=S(L,w=300,h=300,ext=300/290.,cen=(.0,.56,-.03),yaw=62,roll=90,pitch=0,aon=20,aol=.05);dump('lie2',q);o+=[s,q]
show(o,'/tmp/gr/b.png',k=1.5 if 0 else 2,bg=(40,60,90))
