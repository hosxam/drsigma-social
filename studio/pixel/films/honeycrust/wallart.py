"""mint nursery wall and wax crayon drawings, in wall metres"""
import numpy as np,cv2,math
def bez_(p,n=20):
    p=np.array(p,float);u=np.linspace(0,1,n)[:,None];m=len(p)-1;return sum(math.comb(m,i)*(1-u)**(m-i)*u**i*p[i] for i in range(m+1))
def circ(x,y,rx,ry=None,a0=0,a1=360,n=30,j=.0):a=np.radians(np.linspace(a0,a1,n));ry=rx if ry is None else ry;return np.stack([x+rx*np.cos(a)*(1+j*np.sin(3*a)),y+ry*np.sin(a)*(1+j*np.cos(2*a))],1)
RED,BLU,PUR,GRN,ORG,PNK=(222,44,56),(40,96,214),(136,60,190),(24,136,84),(240,120,36),(236,84,150)
D=[]
OX,OY=0,0
def add(c,*S):
    for s in S:D.append((c,np.array(s,float)+[OX,OY]))
OX,OY=.17,.02
add(RED,[(-.66,.10),(-.66,.36),(-.40,.355),(-.405,.10),(-.665,.105)],[(-.70,.35),(-.53,.53),(-.36,.345)]);add(BLU,[(-.56,.10),(-.56,.23),(-.49,.235),(-.49,.10)],circ(-.61,.29,.028),circ(-.45,.29,.028))
OX,OY=0,-.11
for i,c in enumerate((RED,ORG,GRN,BLU,PUR)):add(c,circ(-.12,.70,.24-.028*i,None,8,172,j=.01))
OX,OY=-.19,.0
add(PUR,circ(.62,.04,.095,.08,j=.03),[(.54,.08),(.545,.17),(.59,.115)],[(.65,.115),(.695,.17),(.70,.075)],[(.585,.055),(.587,.06)],[(.652,.055),(.654,.06)],bez_([(.60,.02),(.62,-.01),(.64,.02)]),[(.50,.03),(.57,.02)],[(.50,-.005),(.57,.005)],[(.67,.02),(.74,.035)],[(.67,.005),(.74,-.005)])
OX,OY=.36,0
add(GRN,bez_([(-.80,-.35),(-.76,-.15),(-.79,.0)]),bez_([(-.79,-.2),(-.72,-.2),(-.70,-.10)]));add(PNK,*[circ(-.79+.045*math.cos(a),.05+.045*math.sin(a),.03) for a in np.linspace(0,6.28,6)[:-1]]);add(ORG,circ(-.79,.05,.015))
OX,OY=-.22,.02;add(BLU,bez_([(.42,-.24),(.52,-.12),(.66,-.26)]),bez_([(.42,-.24),(.54,-.36),(.66,-.22)]),[(.66,-.24),(.73,-.17),(.725,-.31),(.66,-.23)],[(.48,-.225),(.483,-.22)]);OX,OY=-.36,-.02;add(RED,bez_([(.80,.42),(.70,.56),(.70,.68),(.80,.60)]),bez_([(.80,.60),(.90,.68),(.90,.55),(.80,.42)]))
OX,OY=0,0;add(ORG,*[bez_([(-.32+.0*i,-.30-.03*i),(-.25,-.24-.03*i),(-.2,-.36-.03*i),(-.12,-.28-.03*i)]) for i in range(3)])
_g=np.random.default_rng(3).random((1024,1024))
_g=cv2.GaussianBlur(_g,(0,0),.7);_g=(_g-_g.mean())/_g.std()
def wax(im,P,c,w,ox=0,oy=0,al=1.):
    """P pixel polyline; broken waxy line, grain fixed to the wall"""
    if len(P)<2:return
    h,W=im.shape[:2];m=np.zeros((h,W),np.uint8);cv2.polylines(m,[np.round(P).astype(np.int32)],False,1,max(1,int(w)));yy,xx=np.nonzero(m)
    if not len(yy):return
    g=_g[(yy+int(oy))%1024,(xx+int(ox))%1024];k=g>-.85;yy,xx,g=yy[k],xx[k],g[k];q=im[yy,xx].astype(float);a=np.where(g>.2,.95,.72)[:,None]*al;im[yy,xx]=(q*(1-a)+np.array(c)*a).astype(np.uint8)
def doodles(im,pj,ppm):
    for c,s in D:
        # resample
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(s,axis=0).T))];n=max(8,int(d[-1]*60));u=np.linspace(0,d[-1],n);q=np.stack([np.interp(u,d,s[:,0]),np.interp(u,d,s[:,1])],1);q+=.0025*np.stack([np.sin(u*70+s[0,0]*9),np.cos(u*55+s[0,1]*7)],1);wax(im,pj(q),c,max(2,ppm*.011))
# what she is drawing now: a big sun, round and round, then rays
def sunpath(n=260,cx=.275,cy=.365):
    u=np.linspace(0,1,n);a=2.4+u*2*np.pi*3.2;r=.052*(1+.10*np.sin(a*1.7)+.12*u);return np.stack([cx+r*np.cos(a),cy+r*np.sin(a)*1.02],1)
SUN=sunpath()
