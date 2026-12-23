"""the heart cut open from the front: four rooms, valves, aorta. Volume 0..1 drives every shape. And the close view of the AV node."""
from kit import *
import kit
from scipy.ndimage import gaussian_filter as G_
A_='/home/claude/px/vid/secondcoffee/a/'
def cr(P,n=14,closed=True):
    P=np.asarray(P,float);N=len(P);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if closed else (P[max(0,i-1)],P[i],P[i+1],P[min(N-1,i+2)])
        u=np.linspace(0,1,n,endpoint=False)[:,None];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    return np.concatenate(o+([] if closed else [P[-1:]]))
def mk(P,s=8):
    k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.round(P*s).astype(np.int32)],1,shift=3);return k>0
MUS=hx('24060c 460c12 6c161a 922622 b43a2c d0543c e47654 f29c78 fcc4a0');ATR=hx('280812 4c1220 721e2c 98303a b84a4a d06a62 e4907e f2b69e fcd8c2');CL_=hx('1a0408 34080e 540e16 741a1e 902a28');CR_=hx('0e0a24 1a1240 2a1e5e 3c2e7c 52449a');AOP=hx('30060a 601014 92201e c03a2e de5c46 f28a68 fcbc98');VNP=hx('0a1030 142050 223a7e 3658a8 567cc8 84a6e0 b8d0f2');PAP=hx('120a2a 241644 3c2868 58408e 7a60b0 a088cc c8b6e4');VAL=(250,232,200)
_f1=noise(H,W,7,3);_f2=noise(H,W,2,4);_f3=noise(H,W,16,5)
BGS=ramp(np.clip(.30+.12*noise(H,W,24,9)+.26*np.exp(-((X_-150)**2+(Y_-280)**2)/19000),0,.99),hx('050a14 0a1626 10263a 183a50 245468'),.9).astype(np.uint8)
def paint_(im,m,pal,fib,base=.50,k=5.5,lit=.34):
    """wall of tissue: bevel from the upper left, fibres, dark line round it"""
    d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);h=np.minimum(d/k,1.);h=G_(np.sqrt(np.clip(1-(1-h)**2,0,1)),.8);gy,gx=np.gradient(h);v=base-lit*2.6*(gx*.62+gy*.78)*-1.+.10*fib+.05*_f2+.03*_f3-.10*(1-h)
    q=ramp(np.clip(v,0,.99),pal,.9);im[m]=q[m];o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(16,3,10)
def lerpP(a,b,k):return np.asarray(a,float)*(1-k)+np.asarray(b,float)*k
# control points: end systole (small) and full
LV0=[(182,272),(196,262),(214,264),(228,282),(228,314),(222,348),(216,378),(210,392),(203,378),(196,350),(188,318),(182,292)]
LV1=[(172,272),(194,260),(222,262),(244,286),(248,322),(242,360),(230,394),(214,412),(198,396),(186,358),(176,320),(170,292)]
RV0=[(66,280),(92,274),(122,282),(138,304),(152,336),(168,372),(176,396),(158,388),(128,362),(100,330),(78,302)]
RV1=[(46,282),(86,270),(122,280),(142,304),(158,336),(176,374),(184,408),(156,404),(112,378),(74,342),(50,308)]
EP0=[(44,262),(90,262),(140,250),(190,250),(236,252),(258,280),(264,324),(256,372),(240,412),(214,440),(186,428),(146,410),(104,380),(66,340),(46,300)]
EP1=[(30,262),(88,262),(140,250),(190,250),(244,250),(270,280),(279,326),(270,378),(250,422),(220,454),(188,442),(142,424),(92,394),(50,350),(32,306)]
RA0=[(46,196),(70,180),(104,186),(122,210),(126,240),(116,256),(84,262),(52,258),(38,228)]
RA1=[(38,190),(68,172),(106,180),(126,208),(128,242),(118,258),(84,264),(46,260),(30,226)]
LA0=[(184,196),(212,184),(240,190),(252,212),(250,236),(236,248),(206,250),(184,242),(178,218)]
LA1=[(182,190),(212,176),(246,184),(260,210),(256,238),(240,250),(206,252),(182,244),(176,216)]
def grow(P,g):
    P=np.asarray(P,float);c=P.mean(0);d=P-c;return c+d*(1+g/np.hypot(*d.T)[:,None])
AOL=[(170,266),(156,248),(150,214),(150,170),(150,128),(164,100),(190,88),(214,96),(228,118)];AOW=[13,16,15,15,15,15,14,13,13]
def tube(C,Wd,n=14):
    c=cr(C,n,False);w=np.interp(np.linspace(0,1,len(c)),np.linspace(0,1,len(Wd)),Wd);d=np.gradient(c,axis=0);d/=np.hypot(*d.T)[:,None]+1e-9;nn=np.stack([-d[:,1],d[:,0]],1);return c,w,nn
def tmask(C,Wd,g=0):c,w,n=tube(C,Wd);return mk(np.concatenate([c+n*(w+g)[:,None],(c-n*(w+g)[:,None])[::-1]]))
def bake(v,a,open_av,open_ao):
    """v ventricle volume 0..1, a atrial volume, valve positions 0..1"""
    im=BGS.copy();fib=np.sin((X_*.55-Y_*.75)*.42+_f1*2.2);fib2=np.sin((X_*.8+Y_*.5)*.5+_f1*2.4)
    svc=[(64,20),(66,90),(70,150),(76,196)];ivc=[(70,250),(60,330),(50,420),(48,540)]
    pa=[(176,250),(196,200),(196,150),(176,120),(140,112),(104,120)]
    for C,Wd,p,cv in((ivc,[17,18,18,18],VNP,CR_),(svc,[17,17,17,18],VNP,CR_),(pa,[17,17,16,15,14,13],PAP,CR_)):
        paint_(im,tmask(C,Wd,4),p,fib2,.52);m=tmask(C,Wd,-2);q=ramp(np.clip(.42+.14*_f3+.07*_f2,0,.99),cv,.9)
        if C is not pa:im[m]=q[m]
    for C in([(300,176),(272,186),(246,200)],[(300,232),(276,232),(250,226)]):
        paint_(im,tmask(C,[11,11,11],3),AOP,fib2,.55);m=tmask(C,[11,11,12],-1);q=ramp(np.clip(.42+.14*_f3+.07*_f2,0,.99),CL_,.9);im[m]=q[m]
    ep=mk(cr(lerpP(EP0,EP1,v)));paint_(im,ep,MUS,fib,.52,9.)
    for P0,P1,ax in((RA0,RA1,a),(LA0,LA1,a)):paint_(im,mk(cr(grow(lerpP(P0,P1,ax),7))),ATR,fib2,.54)
    # fat in the groove
    for x,y,r in((34,262,8),(44,270,6),(270,256,8),(262,264,6),(28,272,5)):M.blob(im,x,y,r+2,r,hx('6a3c08 a86a14 dca030 f6cc62 fdeaa6'),(40,18,6),int(x))
    paint_(im,tmask(AOL,AOW,5),AOP,fib2,.56);C=dict(L=mk(cr(lerpP(LV0,LV1,v))),R=mk(cr(lerpP(RV0,RV1,v))),RA=mk(cr(lerpP(RA0,RA1,a))),LA=mk(cr(lerpP(LA0,LA1,a))),AO=tmask(AOL,AOW,-1))
    # the way out joins the left room to the aorta; svc/ivc join the right atrium
    C['L']|=mk(np.array([(168,262),(190,262),(192,282),(170,284)]));C['RA']|=tmask([(68,170),(72,196)],[15,15])|tmask([(66,246),(62,280)],[14,14])&(X_<66)
    C['LA']|=tmask([(262,192),(240,204)],[10,10])|tmask([(262,230),(240,226)],[10,10])
    C['TV']=mk(np.array([(58,254),(112,252),(116,284),(56,286)]));C['MV']=mk(np.array([(196,244),(236,242),(238,268),(198,270)]))
    for k in C:C[k]=cv2.medianBlur(C[k].astype(np.uint8),9)>0
    d=lambda m:cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
    for ks,p in((('RA','TV','R'),CR_),(('AO',),CL_),(('LA','MV'),CL_),(('L',),CL_)):
        m=np.zeros((H,W),bool)
        for k in ks:m|=C[k]
        sh=np.clip(d(m)/16,0,1);q=ramp(np.clip(.16+.42*sh+.12*_f3+.08*_f2,0,.99),p,.9);im[m]=q[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=np.array(p[4])+(40,40,30);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=np.clip(im[o].astype(int)+34,0,255).astype(np.uint8)
    # papillary muscles and strings
    def leaf(a,b,w=4):
        c=cr([a,((a[0]+b[0])/2+(b[1]-a[1])*.10,(a[1]+b[1])/2+2),b],10,False).astype(np.int32);cv2.polylines(im,[c],False,(30,8,12),w+2);cv2.polylines(im,[c],False,VAL,w-1);cv2.polylines(im,[c-1],False,(255,248,230),1)
    vv=lerpP([(200,352),(226,346),(120,338),(98,322)],[(196,368),(238,362),(126,352),(88,334)],v)
    o=open_av;tips=[lerpP((212,276),(200,300),o),lerpP((218,276),(234,298),o),lerpP((88,284),(110,304),o),lerpP((84,284),(62,302),o)]
    for t_,p_ in zip(tips,(vv[0],vv[1],vv[2],vv[3])):
        for j in(-2,1):cv2.line(im,tuple(np.int32(t_)),(int(p_[0]+j),int(p_[1])),(236,206,176),1)
        paint_(im,mk(cr(np.array([(-7,14),(-4,-3),(0,-8),(4,-3),(7,14),(0,20)])+p_)),MUS,fib,.6,4)
    leaf((197,262),tips[0]);leaf((240,260),tips[1]);leaf((116,268),tips[2]);leaf((54,270),tips[3])
    k=open_ao;leaf((157,250),lerpP((165,238),(153,232),k),3);leaf((178,244),lerpP((167,238),(178,226),k),3)
    return im,{k:C[k] for k in('L','R','AO','LA','RA')}
NV=9
def allv():
    f=A_+'sec.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    o={}
    for i in range(NV):
        for ph in('fill','squeeze'):v=i/(NV-1);o[i,ph]=bake(v,.95-.55*v if ph=='fill' else .35+.6*(1-v),1. if ph=='fill' else 0.,0. if ph=='fill' else 1.)
    pickle.dump(o,open(f,'wb'));return o

# ---------------------------------------------------------------- close view of the node
NC=(150,238);RX,RY=58,46
_a=np.linspace(0,2*np.pi,240,endpoint=False)
def ring(u):a=2*np.pi*u-np.pi/2;return NC[0]+RX*math.cos(a)*(1+.06*math.sin(3*a+1)),NC[1]+RY*math.sin(a)*(1+.05*math.cos(2*a))
RING=np.array([ring(q) for q in np.linspace(0,1,240,endpoint=False)])
UPW=cr([(150,192),(146,160),(128,120),(104,84),(84,40),(74,-10)],20,False)          # to the upper rooms
UPW2=cr([(150,192),(156,150),(182,112),(222,80),(262,56),(310,40)],20,False)
DNW=cr([(150,284),(152,318),(158,352),(162,384)],20,False)                          # the bundle down
LBB=cr([(162,384),(180,420),(210,470),(240,530)],20,False);RBB=cr([(162,384),(150,424),(136,474),(128,530)],20,False)
def nodebg():
    fib=np.sin((X_*.35-Y_*.9)*.30+_f1*2.6);im=np.zeros((H,W,3),np.uint8);m=np.ones((H,W),bool)
    v=.42+.12*fib+.05*_f2+.06*_f3+.10*np.exp(-((X_-150)**2+(Y_-238)**2)/9000);im[:]=ramp(np.clip(v,0,.99),MUS,.9)
    ra=mk(cr([(-60,-40),(96,-40),(92,40),(84,120),(70,190),(52,250),(20,292),(-60,310)]));rv=mk(cr([(-60,366),(8,352),(58,366),(92,420),(110,480),(116,560),(-60,560)]));lv=mk(cr([(360,330),(286,336),(236,364),(222,420),(228,480),(232,560),(360,560)]));la=mk(cr([(360,-60),(236,-60),(226,20),(232,100),(250,170),(280,230),(360,262)]))
    d=lambda k:cv2.distanceTransform(k.astype(np.uint8),cv2.DIST_L2,5)
    for k,p in((ra,CR_),(rv,CR_),(la,CL_),(lv,CL_)):
        out=(d(~k)<9)&~k;im[out]=ramp(np.clip(.62+.06*_f2-.03*d(~k),0,.99),ATR,.9)[out];q=ramp(np.clip(.14+.36*np.clip(d(k)/40,0,1)+.14*_f3+.07*_f2,0,.99),p,.9);im[k]=q[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=(20,4,12)
    for a,b in(((52,292),(8,360)),((262,250),(250,340))):                             # valve roots
        c=cr([a,((a[0]+b[0])/2-(14 if a[0]<150 else -14),(a[1]+b[1])/2),b],14,False).astype(np.int32);cv2.polylines(im,[c],False,(30,8,12),13);cv2.polylines(im,[c],False,(214,180,150),9);cv2.polylines(im,[c-2],False,(255,244,222),3)
    # the node itself: a pale knot of cells
    k=((X_-NC[0])/86.)**2+((Y_-NC[1])/70.)**2<1+.05*_f1;paint_(im,k,hx('3a1c10 6a3a1c 9a6430 c2904e deb474 f0d49e fcecca'),np.sin((X_+Y_)*.5+_f1*3)*.6,.44,10.)
    for c,w in((UPW,13),(UPW2,13),(DNW,19),(LBB,14),(RBB,13)):
        c=c.astype(np.int32);cv2.polylines(im,[c],False,(28,10,10),w+4);cv2.polylines(im,[c],False,(150,96,48),w);cv2.polylines(im,[c-1],False,(214,168,104),max(2,w-6));cv2.polylines(im,[c-2],False,(246,220,166),2)
    h=k&(((X_-NC[0])/34.)**2+((Y_-NC[1])/22.)**2<1);q=ramp(np.clip(.30+.10*fib+.05*_f2,0,.99),MUS,.9);im[h]=q[h];e=(cv2.dilate(h.astype(np.uint8),np.ones((3,3)))>0)&~h;im[e]=(40,14,12)
    R=RING.astype(np.int32);cv2.polylines(im,[R],True,(40,18,12),19);cv2.polylines(im,[R],True,(128,78,40),15);cv2.polylines(im,[R-1],True,(176,122,66),9);return im
def comet(im,P,u0,L,col=((90,40,10),(255,150,40),(255,226,110),(255,255,236)),r=5,closed=True):
    """glowing head with a tail along a path"""
    n=len(P);k=int(L*n)
    for i in range(k,-1,-2):
        j=u0*n-i
        if not closed and (j<0 or j>=n):continue
        x,y=P[int(j)%n];f=1-i/max(1,k);
        if f>.02:cv2.circle(im,(int(x),int(y)),max(1,int(r*(.45+.75*f))),tuple(int(a+(b-a)*f) for a,b in zip(col[0],col[1])),-1)
    if closed or 0<=u0<1:
        x,y=P[int(u0*n)%n];x,y=int(x),int(y);cv2.circle(im,(x,y),r+4,col[1],1);cv2.circle(im,(x,y),r+1,col[2],-1);cv2.circle(im,(x,y),max(1,r-2),col[3],-1)
if __name__=='__main__':
    if os.path.exists(A_+'sec.pkl'):os.remove(A_+'sec.pkl')
    o=allv();n=nodebg();comet(n,RING,.3,.5,r=6);cv2.imwrite('/tmp/ts/s.png',cv2.resize(np.concatenate([o[8,'fill'][0],o[3,'squeeze'][0],n],1),None,fx=1.6,fy=1.6,interpolation=0)[...,::-1])
