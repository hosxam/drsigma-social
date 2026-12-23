"""the ear from outside in, one long section: canal, drum, three bones, cochlea, hearing nerve. canvas 760 x 520"""
import sys;sys.path[:0]=['/home/claude/px/vid/fadingvolume','/home/claude/px']
from kit import *
from scipy.ndimage import gaussian_filter as gf
EW,EH=760,520
Y2,X2=np.mgrid[0:EH,0:EW].astype(float);B2=np.tile(B8+.5,(EH//8+1,EW//8+1))[:EH,:EW]
S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
LN=(28,8,18)
def nz(s,seed,ax=1.):return noise(EH,EW,s,seed,ax)
def rp(v,p,d=.8):return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(B2[:v.shape[0],:v.shape[1]]-.5)*d),0,len(p)-1).astype(int)]
def tubeh(pts,rs,shape=(EH,EW)):
    """height field of a swept tube (max of spheres), pts Nx2, rs N"""
    H_=np.zeros(shape);pts=np.asarray(pts,float);rs=np.broadcast_to(rs,(len(pts),))
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))];n=max(2,int(L[-1]/1.0)+1);u=np.linspace(0,L[-1],n);px=np.interp(u,L,pts[:,0]);py=np.interp(u,L,pts[:,1]);pr=np.interp(u,L,rs)
    for x,y,r in zip(px,py,pr):
        x0,x1,y0,y1=max(0,int(x-r)-1),min(shape[1],int(x+r)+2),max(0,int(y-r)-1),min(shape[0],int(y+r)+2)
        if x1<=x0 or y1<=y0:continue
        yy,xx=np.mgrid[y0:y1,x0:x1];d=r*r-(xx-x)**2-(yy-y)**2;q=H_[y0:y1,x0:x1];np.maximum(q,np.sqrt(np.clip(d,0,None)),out=q)
    return H_
def litv(h,amb=.40,k=1.,tex=0.):
    g=gf(h,1.0);gy,gx=np.gradient(g);n=1/np.sqrt(gx**2+gy**2+.55);nx,ny=-gx*n,-gy*n;nz_=n*.74;v=amb+.42*k*(-.55*(-nx)*-1*-1+0);v=amb+k*(-.50*nx-.62*ny)*.62+.16*(nz_)
    sp=np.clip(-.45*nx-.58*ny+.70*nz_,0,1)**14;return v+.35*sp+tex
def solid(im,h,pal,line=LN,tex=0.,amb=.40,k=1.):
    m=h>.6;v=litv(h,amb,k,tex);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[m]=(pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+(np.tile(B8+.5,(h.shape[0]//8+1,h.shape[1]//8+1))[:h.shape[0],:h.shape[1]]-.5)*.8),0,len(pal)-1).astype(int)])[m]
    if line is not None:im[o]=line
    return m
BONE=hx('4a2c30 7a5048 a87c62 cda684 e8cca4 f8e6c6 fff8e6 ffffff');BONE2=hx('3c2028 684044 96685a bc9074 dcb894 f2dcba fff2da')
SKN=hx('5a1c22 8a3436 b85a4c d8826a eea88a fccaaa ffe6cc');MUC=hx('4a1220 7a2430 a8423e cc6a5a e8988a f8c4b2')
CAV=hx('12060f 200a18 32121e 481c28 602a34')
TEAL_=hx('04182a 082e44 0e4c62 16707e 2a9698 56bcb0 94dccc d6f6ea')
SHELL=hx('2c1a3c 4a2e5e 6e4c84 9672a6 bc9cc4 dcc6de f4e8f4')
NRV=hx('4a2806 7e4a0c b47818 dea630 f6cc5c ffe89c')
bz=lambda *p,n=40:bez(list(p),n)
# canal floor and roof
def cyl(x):return 250+9*np.sin(x/70.)+x*.035
def crad(x):return np.interp(x,[0,60,130,220,300,430],[62,46,38,33,34,38])
DT,DB=(392.,214.),(424.,322.)       # drum: upper edge further out, lower edge further in
AX=np.array([446.,176.])            # axis the first two bones rock around
def drum(d):
    """drum line, umbo pulled in; d = push (+ inward)"""
    um=np.array([424+d,272.]);return np.concatenate([bez([DT,(404+d*.6,244),um],16),bez([um,(421+d*.6,300),DB],14)[1:]])
def base():
    n1,n2,n3=nz(1.6,3),nz(5,4),nz(16,5);im=np.zeros((EH,EW,3),np.uint8)
    # bone with air cells everywhere
    a=nz(11,8);b=nz(11,9);w=np.minimum(np.abs(a),np.abs(b));v=.60+.06*n1+.07*n3-.0006*(Y2-200);im[:]=rp(v,BONE2)
    hole=(w>.20+.25*S_(X2,300,40)+.9*S_(np.abs(Y2-cyl(X2)),110,55));gy,gx=np.gradient(gf(w,1.2));im[hole]=rp(.42+.10*n2-1.2*(gx+gy)*0-.18*S_(w,.2,.9)+.05*n1,hx('2c0e18 4c1a24 6e2c32 924640 b46a56'))[hole]
    rim=hole&(w<.27+.25*S_(X2,300,40)+.9*S_(np.abs(Y2-cyl(X2)),110,55));im[rim]=(46,18,26)
    hl=hole&~rim&(np.roll(rim,(2,2),(0,1)));im[hl]=(150,84,70)
    # outer third: cartilage in soft skin
    c=X2<205+14*np.sin(Y2/40.);im[c]=rp(.52+.10*n3+.05*n1+.05*n2-.0006*(Y2-200),hx('6e2a28 96483e be6c56 dc9474 f0b898 fcdabc'))[c]
    fat=c&(np.abs(Y2-cyl(X2))>108);T,_,_=__import__('art').cells(EH,EW,17,15,hx('9a5a1c c4842e e4ae4c f8d27a ffecae'),(112,56,24),4);im[fat]=T[fat]
    for s in(1,-1):
        d=(Y2-cyl(X2))*s-(crad(X2)+12);q=c&(d>12)&(d<36+4*np.sin(X2/23.))&(X2>22);im[q]=rp(.70-.012*(d-12)-(.10 if s>0 else -.05)+.05*n1,hx('3a5678 5e80a0 88aac0 b2ced8 d8ecec f6ffff'))[q];e=c&(X2>22)&((np.abs(d-12)<1)|(np.abs(d-36-4*np.sin(X2/23.))<1));im[e]=(52,40,64)
    e=np.abs(X2-205-14*np.sin(Y2/40.))<1.2;im[e]=(70,28,30)
    # canal
    u=(Y2-cyl(X2))/crad(X2);dr=np.interp(Y2,[p[1] for p in drum(0)],[p[0] for p in drum(0)]);inn=(X2<dr);ln=inn&(np.abs(u)<1.32);im[ln]=rp(np.where(u<0,.42,.78)+.06*n2+.04*n1-.35*(np.abs(u)-1)*np.sign(u)*0,SKN)[ln];e=inn&(np.abs(np.abs(u)-1.33)<.03);im[e]=(66,20,26)
    lu=inn&(np.abs(u)<1);k=.30+.32*np.clip(u,0,1)**2+.10*np.clip(-u,0,1)**3+.05*n2+.03*n1-.0004*X2+.10*S_(X2,120,0);im[lu]=rp(k,hx('2a0a14 48141e 6e2628 984238 c0644c dc8a6a'))[lu];e=inn&(np.abs(np.abs(u)-1)<.030);im[e]=(40,10,18)
    r=np.random.default_rng(7)
    for i in range(46):      # fine hairs of the outer third, a little wax
        x=r.uniform(4,170);s=r.choice([-1,1]);y=cyl(x)+s*crad(x);p=bez([(x,y),(x+4,y-s*r.uniform(8,14)),(x-6-r.uniform(0,8),y-s*r.uniform(14,24))],8).astype(np.int32);cv2.polylines(im,[p],False,(58,26,20),1)
    for x,y,r_ in((92,284,7),(104,289,5),(118,288,4),(150,226,4)):solid(im,tubeh([(x,y),(x+6,y+1)],[r_,r_*.7]),hx('5a2c06 8c4e10 bc7c20 e2a83c f8d070'))
    # middle ear cavity
    me=cavity();mm=gf(me.astype(float),5);w=(cv2.dilate(me.astype(np.uint8),np.ones((13,13)))>0);w&=X2>dr-1;im[w]=rp(.62+.08*n2+.05*n1+.25*(gf(me.astype(float),7)-.4),MUC)[w];e=(cv2.dilate(w.astype(np.uint8),np.ones((3,3)))>0)&~w&(X2>dr);im[e]=LN
    im[me]=rp(.55+.10*n2+.04*n1-.002*(Y2-200)-.35*S_(gf(me.astype(float),9),.6,1.),hx('1c0a16 34121e 54202a 7c343a a45048 c87860'))[me];e=me&~(cv2.erode(me.astype(np.uint8),np.ones((3,3)))>0);im[e]=LN
    for i in range(3):        # small vessels on the back wall
        p=bez([(430+r.uniform(0,60),340-r.uniform(0,20)),(440+r.uniform(0,40),270),(430+r.uniform(0,60),200+r.uniform(0,40)),(430+r.uniform(0,60),140)],20).astype(np.int32);t=np.zeros((EH,EW),np.uint8);cv2.polylines(t,[p],False,1,1);k=(t>0)&me;im[k]=(112,36,44)
    return im
def cavity():
    P=np.concatenate([bz((398,212),(402,150),(420,128),(452,124)),bz((452,124),(486,126),(500,150),(500,196)),bz((500,196),(500,220),(506,232),(506,250)),bz((506,250),(508,274),(500,290),(504,316)),bz((504,316),(506,336),(530,352),(556,384)),bz((556,384),(552,396),(540,398),(536,396)),bz((536,396),(506,366),(478,350),(424,326))]);m=np.zeros((EH,EW),np.uint8);cv2.fillPoly(m,[P.astype(np.int32)],1);d=drum(0);dr=np.interp(Y2,[p[1] for p in d],[p[0] for p in d]);return (m>0)&((X2>dr)|(Y2<DT[1]))
CO=(622.,292.)
def spiral(n=260):
    th=np.linspace(0,2*np.pi*2.6,n);f=th/th[-1];r=78*(1-f)**.92+7;a=np.pi*.86+th;return np.stack([CO[0]+r*np.cos(a)*1.02,CO[1]+r*np.sin(a)*.96],1),np.interp(f,[0,1],[21,8]),f
def inner(im):
    """vestibule, loops, cochlea cut open, nerve"""
    n1,n2=nz(1.6,13),nz(5,14)
    # nerve bundle first
    N=[bez([(CO[0],CO[1]+4),(660,360+i*4),(700,392+i*5),(764,398+i*7)],40) for i in range(-3,4)]
    h=tubeh(bez([(CO[0]+10,CO[1]+10),(660,364),(700,392),(780,402)],40),[20,24]*20);m=solid(im,h,NRV,tex=.12*np.sin((Y2-X2*.45)*.95+2*n2))
    for cx,cy,rx,ry,r_ in((574,158,46,50,10),(560,176,30,44,9)):     # balance loops, quiet in the back
        a=np.linspace(.75*np.pi,2.35*np.pi,60);h=tubeh(np.stack([cx+rx*np.cos(a),cy+ry*np.sin(a)],1),r_);solid(im,h,SHELL,tex=-.04+.04*n1)
    h=tubeh([(532,222),(538,250),(546,282)],[20,27,20]);solid(im,h,SHELL,tex=.04*n1)
    P,R,f=spiral();h=tubeh(P,R+7);solid(im,h,SHELL,tex=.05*n1)
    # open the turns: fluid channel with the ribbon of hair cells
    D=np.full((EH,EW),1e9);F_=np.zeros((EH,EW));Rr=np.ones((EH,EW));SD=np.zeros((EH,EW));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
    y0,y1,x0,x1=190,400,520,725;yy,xx=np.mgrid[y0:y1,x0:x1];q=np.stack([xx,yy],-1).reshape(-1,1,2)-P[None];d=np.hypot(q[...,0],q[...,1]);j=(d/ R[None]).argmin(1);dm=d[np.arange(len(j)),j].reshape(xx.shape);D[y0:y1,x0:x1]=dm;F_[y0:y1,x0:x1]=f[j].reshape(xx.shape);Rr[y0:y1,x0:x1]=R[j].reshape(xx.shape);sd=(q[np.arange(len(j)),j]*np.stack([-T[j,1],T[j,0]],1)).sum(1);SD[y0:y1,x0:x1]=sd.reshape(xx.shape)
    ch=D<Rr;im[ch]=rp(.62-.26*SD/Rr*0-.012*(Y2-CO[1])*0+.30*(-(D/Rr)**2)+.05*n2+.18*np.where(SD>0,-1,1)*.5,TEAL_)[ch];e=ch&(D>Rr-1.6);im[e]=(14,8,26)
    rb=ch&(np.abs(SD)<np.maximum(1.6,Rr*.13));im[rb]=rp(.62+.2*np.sin(F_*420),hx('5e1c4c 943472 c85c94 ee92b4 ffc8d4'))[rb];e=ch&(np.abs(np.abs(SD)-np.maximum(1.6,Rr*.13)-.6)<.7);im[e]=(40,10,40)
    return dict(ch=ch,F=F_,rb=rb,SD=SD,R=Rr,P=P)
MAL=hx('5a3a34 8c6450 ba9070 dcb890 f4dcb4 fff4d8 ffffff');INC=hx('4e3440 80586a ac8486 d0ae9e ecd2ba fff0da ffffff');STP=hx('3e3c5a 6a6a88 989ab0 c2c6cc e4e8e4 ffffff')
def rotp(p,a,o=AX):c,s=np.cos(a),np.sin(a);p=np.asarray(p,float)-o;return np.stack([p[:,0]*c-p[:,1]*s,p[:,0]*s+p[:,1]*c],1)+o
def bones(im,d):
    """d -1..1 : drum pushed out .. in. hammer handle follows the drum, anvil passes it on, stirrup slides like a piston"""
    push=d*6;a=-d*.055;ims=im
    st=d*4.2                                     # stirrup travel
    # stirrup
    o=np.array([st,0.]);solid(im,tubeh(np.array([(480,254),(490,243),(503,241)])+o,[3.4,2.9,3.2]),STP);solid(im,tubeh(np.array([(480,256),(490,268),(503,270)])+o,[3.4,2.9,3.2]),STP);solid(im,tubeh(np.array([(505,236),(505,275)])+o,4.2),STP);solid(im,tubeh(np.array([(477,255),(481,255)])+o,6.),STP)
    # anvil
    h=np.maximum(tubeh(rotp([(462,172),(470,182)],a),[15,12]),tubeh(rotp([(474,168),(492,160)],a),[9,4]));h=np.maximum(h,tubeh(rotp([(468,184),(472,214),(471,242),(475,254)],a),[10,6.4,4.6,4.8]));solid(im,h,INC)
    # hammer: head up in the attic, handle down to the umbo
    h=np.maximum(tubeh(rotp([(436,170),(438,178)],a),[15,13]),tubeh(rotp([(436,182),(428,206),(424,226)],a),[8,6.5,6]));um=drum(push)[15];h=np.maximum(h,tubeh([tuple(rotp([(424,226)],a)[0]),(421+push*.5,250),(um[0]+1,um[1])],[6,4.6,3.6]));h=np.maximum(h,tubeh(rotp([(424,210),(414,208)],a),[5,3]));solid(im,h,MAL)
    # ligament threads from the roof
    for p,q in(((438,156),(434,128)),((480,160),(498,150))):cv2.line(im,p,q,(60,20,30),4);cv2.line(im,p,q,(226,170,150),2)
def drumd(im,d,red=0.):
    p=drum(d*6);h=tubeh(p,4.4);solid(im,h,hx('5a3440 8e6068 bc9294 dcbab4 f2dcd2 ffffff'),tex=.05*np.sin(Y2*1.1))
    for q in(DT,DB):solid(im,tubeh([q,(q[0]+1,q[1])],8),hx('6a2c30 9c4c48 c87a68 e8a88e fcd6ba'))
DS=np.linspace(-1,1,9);BX=(slice(110,410),slice(376,566))
if __name__=='__main__':
    im=base();G=inner(im);fr=[]
    for d in DS:
        a=im.copy();bones(a,d);drumd(a,d);fr.append(a[BX].copy())
    me=cavity();G.update(bg=im,fr=fr,me=me);pickle.dump(G,open('/home/claude/px/vid/fadingvolume/a/ear.pkl','wb'));a=im.copy();a[BX]=fr[4];cv2.imwrite('/home/claude/px/vid/fadingvolume/p3.png',cv2.resize(a,None,fx=2,fy=2,interpolation=0)[...,::-1])
