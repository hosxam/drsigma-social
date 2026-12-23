"""axial CT through the real pelvis mesh (seen from the feet: his left is on the right)"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
from lib import load
import numpy as np,cv2,trimesh,pickle
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
HERE='/home/claude/px/vid/paperpouch/'
Y0=.108;S=2400;CW,CH=960,760;cx0,cz0=.004,-.004
hx_=lambda x,z:((x-cx0)*S+CW/2,CH/2-(z-cz0)*S)
def polys(f,rx='.'):
    import re;o=[]
    for n,m in load('/home/claude/px/mesh/hra/%s.glb'%f):
        if not re.search(rx,n):continue
        m=trimesh.Trimesh(m.vertices,m.faces,process=True);s=m.section(plane_origin=[0,Y0,0],plane_normal=[0,1,0])
        if s is None:continue
        for d in s.discrete:o.append((n,np.stack(hx_(d[:,0],d[:,2]),1)))
    return o
def fill(P,close=0):
    m=np.zeros((CH,CW),np.uint8)
    for _,p in P:cv2.fillPoly(m,[np.round(p).astype(np.int32)],1)
    if close:m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((close,close),np.uint8))
    return m>0
nz=lambda s,k:(lambda g:g/g.std())(gf(np.random.default_rng(k).standard_normal((CH,CW)),s))
yy,xx=np.mgrid[0:CH,0:CW].astype(float)
def build(sick=True):
    sk=[p for p in polys('skinm') if (p[1][:,0].max()-p[1][:,0].min())>500];body=fill(sk);print('skin',len(sk))
    d=edt(body);g=np.full((CH,CW),.03);n8,n3,n20=nz(8,1),nz(3,2),nz(20,3)
    g[body]=(.20+.012*n8+.010*n3)[body];g[body&(d<5)]=.52
    a=np.arctan2(yy-CH/2,(xx-CW/2)*.62)
    t0=34+16*np.abs(np.sin(a))+4*n20*.5;t1=t0+22+10*np.abs(np.cos(a));mus=body&(d>t0)&(d<t1);g[mus]=(.53+.02*n3+.015*n8)[mus]
    fas=body&(np.abs(d-(t0+t1)/2)<1.6)&(np.abs(np.cos(a))>.55);g[fas]=.27
    lin=body&(d>t0)&(d<t1)&(np.abs(xx-CW/2)<5)&(yy<CH/2);g[lin]=.40
    cav=body&(d>=t1);g[cav]=(.21+.014*n8+.012*n3)[cav]
    bone=fill(polys('pelvis','compact|sacrum|coccyx'),5);
    # muscles that lie on the wings: psoas + iliacus, buttock
    for s in(-1,1):
        px,py=hx_(s*.062+cx0,.022);e=(((xx-px)*np.cos(.5*s)+(yy-py)*np.sin(.5*s))/58)**2+((-(xx-px)*np.sin(.5*s)+(yy-py)*np.cos(.5*s))/40)**2<1+.05*n20;g[e&cav]=(.55+.02*n3)[e&cav]
        px,py=hx_(s*.098+cx0,-.018);e=(((xx-px)*np.cos(.9*s)+(yy-py)*np.sin(.9*s))/74)**2+((-(xx-px)*np.sin(.9*s)+(yy-py)*np.cos(.9*s))/19)**2<1+.05*n20;g[e&body]=(.54+.02*n3)[e&body]
        px,py=hx_(s*.085+cx0,-.098);e=(((xx-px)*np.cos(-.55*s)+(yy-py)*np.sin(-.55*s))/112)**2+((-(xx-px)*np.sin(-.55*s)+(yy-py)*np.cos(-.55*s))/40)**2<1+.06*n20;str_=np.sin((xx*s+yy*.6)*.22+n8)>1.35-0*n3;g[e&body&(d>14)]=(.53+.02*n3)[e&body&(d>14)]
        for ox,oz,r in((.040,.036,9),(.050,.018,10)):px,py=hx_(s*ox+cx0,oz);g[np.hypot(xx-px,yy-py)<r]=.74      # iliac vessels
    bd=edt(bone);g[bone]=np.where(bd<7,.97,.70+.06*n3+.04*n8)[bone]
    can=np.hypot((xx-CW/2)/26,(yy-hx_(0,-.082)[1])/12)<1;g[can]=.42
    # bowel
    sb=polys('sbowel','ileum|jejunum');
    for i,(n,p) in enumerate(sb):
        m=fill([(n,p)]);q=edt(m)
        if m.sum()<200:continue
        g[m]=np.where(q<7,.60,.44+.03*n3+.02*n8)[m]
    co=polys('colon','caecum|ascending|sigmoid|descending');print('colon',[(n,p.mean(0).round(),np.ptp(p,axis=0).round()) for n,p in co],'sb',len(sb))
    for lx,ly,ra,rb,ro_,sd in((372,330,50,34,.4,1),(440,250,54,36,-.3,2),(410,160,48,30,.2,3),(330,392,40,30,.8,4),(468,362,52,34,.1,5),(500,160,40,30,.5,6),(400,430,46,26,0,7))+(((545,240,44,32,1.,8),(575,370,42,30,.6,9)) if not sick else ()):
        X=(xx-lx)*np.cos(ro_)+(yy-ly)*np.sin(ro_);Y=-(xx-lx)*np.sin(ro_)+(yy-ly)*np.cos(ro_);an=np.arctan2(Y,X);q=np.hypot(X/ra,Y/rb)/(1+.10*np.sin(an*3+sd)+.05*np.sin(an*5+sd*2));m=(q<1)&cav&~bone;g[m]=np.where(q>.80,.62,.45+.03*n3+.02*n8)[m];fo=m&(q<.8)&(np.abs(np.sin(X*.16+sd))<.16)&(q>.5);g[fo]=.58
        if sd in(3,6):k=(q<.72)&(Y*np.cos(ro_)+X*np.sin(ro_)<-8);g[k]=.04
    for n,p in co:
        if sick and p[:,0].mean()>520:continue
        m=fill([(n,p)]);q=edt(m);g[m]=np.where(q<7,.60,.38+.05*n3+.06*n8)[m];c=p.mean(0);top=m&(q>9)&(yy<c[1]-6+3*n8);g[top]=.03
    info={}
    HX,HY=640,222                                         # the sick bit of sigmoid, front left
    if sick:
        an=np.arctan2(yy-HY,xx-HX);r=np.hypot((xx-HX)/1.12,yy-HY);halo=np.exp(-np.clip(r-62,0,None)/50.)*(r>0)*cav
        global STR;sv=np.sin(an*17+3*n20+.03*r)+.8*n8+.5*n3;st=np.clip(halo*(.13+.24*np.clip(sv,0,1.6)),0,.36);STR=np.where(cav&(g<.36),st,0);g=np.where(cav&(g<.36),g+st,g)
        ro=56*(1+.05*np.sin(an*3+1)+.03*np.sin(an*5));ri=14*(1+.25*np.sin(an*4+.5));w=(r<ro);STR[w]=0;g[w]=(.60+.035*n8+.025*n3+.05*np.sin((r-ri)*.20))[w];g[(r<ri+4)&w]=.74;g[r<ri]=.05
        for ax,ay,pr in((-46,-44,14),(66,22,14),(30,58,12)):                                 # pouches with a dot of air
            q=np.hypot(xx-HX-ax,yy-HY-ay);g[q<pr]=.62;g[q<pr-6]=.04
        PX,PY=HX-92,HY+66;an=np.arctan2(yy-PY,xx-PX);q=np.hypot((xx-PX)/1.2,yy-PY)*1.12/(1+.07*np.sin(an*3+2));g[q<50]=.72;STR[q<50]=0;g[q<40]=(.35+.015*n8+.01*n3)[q<40];b=(q<37)&(yy<PY-17);g[b]=.04
        info=dict(wall=(HX+36,HY+6),lum=(HX,HY),fat=(HX+84,HY-34),pus=(PX,PY+8))
    return np.clip(gf(g,1.0),0,1).astype(np.float32),info
if __name__=='__main__':
    a,i=build(True);b,_=build(False);pickle.dump(dict(sick=a,well=b,info=i,strand=gf(STR,1.).astype(np.float32)),open(HERE+'a/ctslice.pkl','wb'));print(i);cv2.imwrite(HERE+'t/cts.png',(np.concatenate([a,b],1)*255).astype(np.uint8))
