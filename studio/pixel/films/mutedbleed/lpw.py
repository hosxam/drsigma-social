"""living section: brain states, running fluid, needle with its tap"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mutedbleed')
import sect as SE
from comp import comp
from props import *
from kit import *
import kit
import functools
D='/home/claude/px/vid/mutedbleed/a/'
LG=pickle.load(open(D+'long.pkl','rb'))
# her dress: green in the source picture -> plum
def _dress(a):
    f=a.astype(int);k=(f[...,1]>f[...,0]+8)&(f[...,1]>=f[...,2]-6)&(f.sum(-1)>40);k&=~((f[...,1]>f[...,0]*1.0)&(f[...,2]>f[...,1]+4));v=np.clip(f.sum(-1)/3/255.*1.25,0,.99);r=ramp(v,hx('1c0618 360c2c 541442 721e58 90306c ac4a82 c46a9a d890b4 eab8d0'),.6);a=a.copy();a[k]=r[k];return a
def ramp(v,p,d):h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(v*len(p)+b*d),0,len(p)-1).astype(int)].astype(np.uint8)
wpx=lambda L,z,y:((z-L['z0'])*L['S']-.5,(L['yt']-y)*L['S']-.5)
CLR=hx('08224e 0e469a 1a72c8 38a8ee 86dcff e2fbff');SICK=hx('26340e 566a18 8c9c24 c2c43a eae67c fffcd2')
_n1=np.stack([np.roll(gaussian,0) for gaussian in [cv2.resize(noise(128,128,3,3).astype(np.float32),(256,256),interpolation=cv2.INTER_LINEAR)]])[0];_n2=cv2.resize(noise(128,128,2,8).astype(np.float32),(256,256),interpolation=cv2.INTER_LINEAR)
_n1/=_n1.std();_n2/=_n2.std()
LG['im']=_dress(LG['im']);LG['base']=LG['base']
HR=360                                           # rows of the long picture that hold the brain
@functools.lru_cache(60)
def cst(which,si,hi):
    L=LG if which=='L' else HO;im,f,q=comp(L,si/8,hi/16,HR if which=='L' else None);ys,xs=np.nonzero(f);d=cv2.distanceTransform(f.astype(np.uint8),cv2.DIST_L2,3)[ys,xs];return im,ys.astype(np.int32),xs.astype(np.int32),np.clip(1-d/2.2,0,1),q
_,_f,_=comp(LG,0,0);BASE=LG['im'].copy();BASE[LG['cord']]=LG['cim'][LG['cord']];BASE[LG['tail']]=LG['tim'][LG['tail']];_r=_f.copy();_r[:HR]=False;RY,RX=np.nonzero(_r);RD=np.clip(1-cv2.distanceTransform(_r.astype(np.uint8),cv2.DIST_L2,3)[RY,RX]/2.2,0,1)
def fluid(im,ys,xs,ed,t,sick,flow,k=1.):
    a=_n1[((ys/k-t*flow).astype(np.int32))&255,(xs/k).astype(np.int32)&255];b=_n2[((ys/k*1.0-t*flow*1.7).astype(np.int32))&255,((xs/k*1.3+t*5).astype(np.int32))&255];v=.50+.13*a+.10*b-.20*ed+.16*(b>2.3);z=(B8+.5)[ys&7,xs&7];i=np.clip((np.clip(v,0,.999)*6+(z-.5)*.8).astype(int),0,5)
    if sick<=0:im[ys,xs]=CLR[i]
    else:
        s=np.clip(sick*(1.2 if np.isscalar(sick) else 1)+.22*a-.12,0,1)*(sick if np.isscalar(sick) else 1)
        c=np.where((z<np.minimum(s,.62))[:,None],SICK[i],CLR[i]);im[ys,xs]=c
def longw(t,s=0.,h=0.,sick=0.,flow=9.,sickl=None):
    im=BASE.copy();c,ys,xs,ed,q=cst('L',int(round(cl(s)*8)),int(round(cl(h)*16)));im[:HR]=c;fluid(im,ys,xs,ed,t,sick,flow*.5);fluid(im,RY,RX,RD,t,sick if sickl is None else sickl,flow);return im
def holew(t,s,h,sick=.45,flow=9.):
    c,ys,xs,ed,q=cst('H',int(round(cl(s)*8)),int(round(cl(h)*16)));im=c.copy();fluid(im,ys,xs,ed,t,sick,flow,1.35);return im
def cam(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32)
    if z<.8:x0,y0=int(max(0,cx-a/2)),int(max(0,cy-b/2));sm=cv2.resize(im,(int(w*z),int(h*z)),interpolation=cv2.INTER_AREA);B=np.array([[1,0,(cx-a/2)*z],[0,1,(cy-b/2)*z]],np.float32);v=cv2.warpAffine(sm,B,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    else:v=cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    return v,(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
# ---- needle: between the spines of L4 and L5, far below the end of the cord
_y=SE.LV['L4']*.5+SE.LV['L5']*.5+.0015;_t=SE.tang(_y);_n=np.array([-_t[1],_t[0]]);NP=np.array(wpx(LG,SE.canz(_y)-.001,_y));ND=np.array([_n[0],-_n[1]]);ND/=np.linalg.norm(ND)     # ND: pushing direction on the picture
CORDTIP=wpx(LG,SE.canz(SE.TIP),SE.TIP)
SKD=112.                                        # px from canal to skin
def needle(im,t,inn,tap=0.,run=0.,shine=True):
    """inn 1 = tip in the fluid, 0 = tip touching the skin, <0 lifted off. tap 0..1 handle turns, run: drops fall"""
    tip=NP-ND*SKD*(1-inn);L=128.;b=tip-ND*L;P=np.array([-ND[1],ND[0]]);T=lambda u,v:tuple(np.round(b+ND*u+P*v).astype(int).tolist())
    for w,c in((5,(12,14,24)),(3,(150,168,186)),(1,(250,253,255))):cv2.line(im,T(0,0),T(L-1,0),c,w)
    tp=T(L,0);cv2.line(im,T(L-6,-1),tp,(250,253,255),1)
    q=lambda *a:np.array([T(*z) for z in a],np.int32)
    # hub and three-way tap
    cv2.fillPoly(im,[q((-20,-7),(4,-4),(4,4),(-20,7))],(70,170,230));cv2.polylines(im,[q((-20,-7),(4,-4),(4,4),(-20,7))],True,(12,18,34),2);cv2.line(im,T(-18,-4),T(2,-2),(190,236,255),2)
    c=b-ND*30;cx,cy=int(c[0]),int(c[1]);cv2.rectangle(im,(cx-6,cy),(cx+6,cy+22),(12,18,34),-1);cv2.rectangle(im,(cx-4,cy),(cx+4,cy+20),(206,226,238),-1);cv2.rectangle(im,(cx-4,cy),(cx-3,cy+20),(255,255,255),-1)
    cv2.circle(im,(cx,cy),12,(12,18,34),-1);cv2.circle(im,(cx,cy),10,(236,242,246),-1);cv2.circle(im,(cx-3,cy-3),4,(255,255,255),-1)
    a=math.radians(lp(0,90,tap));u=np.array([math.cos(a),math.sin(a)]);e=c-u*22;col=(226,48,58) if tap<.5 else (60,210,140)
    for w,k in((11,(12,18,34)),(7,col)):cv2.line(im,(cx,cy),(int(e[0]),int(e[1])),k,w)
    cv2.circle(im,(cx,cy),5,(12,18,34),-1);cv2.circle(im,(cx,cy),3,col,-1);m=(cx,cy+22)
    if run>0:
        for i in range(5):
            p=(t*1.55+i/5)%1;yy=m[1]+2+150*p*p
            if p<run*1.02:cv2.ellipse(im,(m[0],int(yy)),(3,5),0,0,360,(60,40,8),-1);cv2.ellipse(im,(m[0],int(yy)),(2,4),0,0,360,(246,220,104),-1);im[int(min(yy-2,im.shape[0]-1)),m[0]-1]=(255,255,255)
    return tuple(tp),m
# ---- germs riding in the fluid (painted on the screen so they stay crisp)
rg_=np.random.default_rng(12)
def _spots(which,n,box):
    im,ys,xs,ed,q=cst(which,0,0);k=np.flatnonzero((ys>box[1])&(ys<box[3])&(xs>box[0])&(xs<box[2])&(ed<.3));return np.stack([xs,ys],1)[rg_.choice(k,n)]

if __name__=='__main__':
    im=longw(0,0,0,0,14);needle(im,0,1,1,1);v,p=cam(im,176,NP[1]+22,1.0);w,_=cam(im,190,NP[1]-10,1.4);cv2.imwrite('/home/claude/px/vid/mutedbleed/v/lp.png',np.concatenate([v,w],1)[...,::-1]);print(im.shape,NP)
