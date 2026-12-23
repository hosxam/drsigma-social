"""our girl (4): dark bunches with coral ties, cobalt T-shirt with a star, plum trousers; honey crusts painted in rest coords"""
import sys;sys.path[:0]=['/home/claude/px/vid/honeycrust']
from cls import *
import khead as KH,cls as CL_
_cut_=CL_._cut_
CL_.S2=S2=.143
# clothes: a loose A-line dress built as a plain loft (never a shell of the body), sleeves and yoke from the shell above the chest only
def dress():
    th=np.linspace(0,2*np.pi,96,endpoint=False);R_=[]
    for y in np.linspace(.555,-.34,90):
        rx=np.interp(y,[-.34,-.10,.12,.30,.44,.52,.555],[.300,.262,.215,.196,.192,.180,.150]);rz=np.interp(y,[-.34,-.10,.12,.30,.44,.52,.555],[.235,.205,.172,.155,.145,.122,.095]);lo=float(ss_(np.array(y),.10,-.30));f=(.013*np.sin(th*8+.6)+.006*np.sin(th*13+y*4))*lo
        R_.append(np.stack([(rx+f)*np.sin(th),np.full(96,y),(rz+f)*np.cos(th)-.012],1))
    return loft(R_)
RAW['c_dress']=dress()
RAW['h_trou']=_cut_(RAW['h_trou'],lambda c:c[:,1]<-.24)
RAW['c_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.425))|(tors(c)&(c[:,1]>.43)&(c[:,1]<.640-.035*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.018,6)
RAW['k_vest']=_cut_(RAW['k_vest'],lambda c:c[:,1]>.50)
HF=np.array([-.135,-.115,.022]);HF/=np.linalg.norm(HF);HW=np.array([-.372,.088,.012]);HN=np.array([0,0,1.]);HN-=HF*(HN@HF);HN/=np.linalg.norm(HN);HL_=np.cross(HF,HN)
def curl(v,s,u0,R,amax,sq):
    """roll the fingers toward the palm; s side (-1 right)"""
    q=v*np.array([-s,1,1]);w=q-HW;u,n,l=w@HF,w@HN,w@HL_;k=(q[:,0]<-.33)&(q[:,1]<.14)&(u>u0);a=np.minimum((u-u0)/R,amax);l2=l*(1-sq*np.clip((u-u0)/.05,0,1));e=np.maximum(u-u0-amax*R,0)
    U=u0+(R-n*.9)*np.sin(a)+e*np.cos(amax);Nn=n*.1+R-(R-n*.9)*np.cos(a)+e*np.sin(amax);o=HW+U[:,None]*HF+Nn[:,None]*HN+l2[:,None]*HL_;q=np.where(k[:,None],o,q);return q*np.array([-s,1,1])
def _hands():
    m=RAW['k_arm'];v=np.asarray(m.vertices).copy();v=np.where((v[:,0]<0)[:,None],curl(v,-1,.075,.024,3.6,.45),curl(v,1,.085,.075,.9,.25));RAW['k_arm']=trimesh.Trimesh(v,m.faces,process=False)
_hands();CC=HW+HF*.075+HN*.024;CA=HL_*.80+HF*.55
def bod(P,top,tr,skin):
    P=dict(P);return [pose('k_arm',P,skin,'skin','skin'),pose('k_vest',P,Q[top],'cloth','h_shirt'),pose('h_boot',P,Q['white'],'x'),pose('c_shirt',P,Q[top],'cloth','h_shirt'),pose('c_dress',P,Q[top],'cloth','h_shirt'),pose('h_trou',P,Q[tr],'cloth')]
CL_.bod=bod
KH.LIPC[:]=hx('6a2a26 9a4a40 bc6a58 d88872 eaa68c fad0b8')
HERE='/home/claude/px/vid/honeycrust/'
Q.update(cobalt=hx('060c30 0a1650 102474 183698 224cb8 3468d0 5088e2 78aaee a6caf6 d2e4fb f4f9ff'),plum=hx('1a0620 300c3a 481656 622274 7e3292 9a48ac b468c4 cc8ed8 e0b4e8 f0d8f4 fcf4fe'),coralp=hx('5a0c14 8c1a22 c03034 e85444 fa8468 ffb89c ffe6d8'),mint=hx('123a34 1c5448 2a705e 3c8c76 56a68e 74bea4 94d2b8 b2e2ca ccefdc e4f8ec f6fdf8'))
SKS[0]=hx('461a14 72301e 9e4c32 c26c48 dc8e64 eeae84 f8caa2 ffe0be fff2de')
LK_.clear();LK_.append(('girl',0,1,'cobalt','plum',True,'coralp'))
HRS[1]=hx('0a0608 180c0e 2a1616 422422 5e3630 7e4c40 a26a56')
SMK=1.;FRK=0.;_h=K.head
def _head(cry,lid,*a):
    V=_h(cry,lid,*a);x,y,z=K.V0.T;f=(z>.75)
    if SMK:q=np.exp(-((np.abs(x)-.25)/.10)**2-((y-6.61)/.11)**2)*(z>1.);V[:,1]+=.050*SMK*q;V[:,0]+=np.sign(x)*.03*SMK*q;c=np.exp(-((np.abs(x)-.45)/.2)**2-((y-6.95)/.16)**2)*f;V[:,2]+=.045*SMK*c;V[:,1]+=.02*SMK*c
    if FRK:V[:,1]-=.075*FRK*np.exp(-((np.abs(x)-.27)/.10)**2-((y-6.62)/.10)**2)*(z>.9)
    return V
K.head=_head;K.KA=.54
def star(d,cx=0.,cy=.40,r=.055):
    nm=np.array(d['names']+['']);A=d['A'];s=(nm[d['pid']]=='h_shirt')&(A[...,2]>.0)&~d['e'];X,Y=A[...,0]-cx,A[...,1]-cy;th=np.arctan2(X,Y);R=np.hypot(X,Y);a=np.abs(np.mod(th*5/(2*np.pi)+.5,1)-.5)*2;lim=r*(1-.55*a);im=d['im'];b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];v=.12+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.30*d['ac'];k=s&(R<lim*1.18);im[k]=(10,18,64);k=s&(R<lim);im[k]=Q['white'][np.clip(np.floor(np.clip(v,0,.999)*11+b*.8),0,10).astype(int)][k]
HON=hx('3a1204 6a2a06 9c4a0a cc7410 eca020 fac850 ffe898 fffbe0')
CR=[(-.105,6.800,.078,.060,1),(.060,6.788,.062,.050,2),(.235,6.850,.066,.072,3)]
def crusts(d,spots=CR,seed=0,halo=True):
    """returns overlay image + mask"""
    im=d['im'].astype(float).copy();h,w=im.shape[:2];cm=np.zeros((h,w),np.uint8);nm=np.array(d['names']+['']);A=d['A'];ppm=d['ppm']*S2*.6
    for (cx,cy,rx,ry,sd) in spots:
        k0=(nm[d['pid']]=='k_face')&(A[...,2]>.35);x,y=A[...,0]-cx,A[...,1]-cy;P=np.stack([A[...,0],A[...,1],0*x],-1);n=vn(P,22.,sd+seed);n2=vn(P,60.,sd+9+seed);n3=vn(P,150.,sd+3);r=np.hypot(x/rx,y/ry)+.22*n+.10*n2*(ppm>60)
        rr=max(1.0,1.) ;hal=k0&(r<1.75);a=np.clip((1.75-r)/.75,0,1)*.45*halo;im[hal]=(im*(1-a[...,None])+np.array([214,74,66])*a[...,None])[hal]
        ht=np.sqrt(np.clip(1.05-r,0,1))*(1+.26*n2+.12*n3)*rx*ppm*.42;gy,gx=np.gradient(gaussian_filter(ht,.5));N=np.stack([-gx,gy,np.ones_like(gx)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);v=.20+.46*np.clip(N@LK,0,1)+.12*n+.05*n3+.42*np.clip(N@HH,0,1)**34
        b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];k=k0&(r<1);o=k0&(r<1+1.3/(rx*ppm))&~k;im[o]=(96,34,10);im[k]=HON[np.clip(np.floor(np.clip(v,0,.999)*8+b*.8),0,7).astype(int)][k];cm[hal|k|o]=1;cm[k|o]=2
    return im.clip(0,255).astype(np.uint8),cm
def kid(P,lid=0.,sm=1.,frown=0.,extra=()):
    global SMK,FRK;SMK,FRK=sm,frown;P=dict(dict(sc=.60,sx=.86),**P);o=child(0,P,lid=lid);SMK=FRK=0.;return o+list(extra)
PENC=hx('4a0410 86101e c4202c ee4440 fc8068 ffc4ac')
def crayon(P,s=-1,c=CC,L=.085,pal=PENC,ax=CA):
    """wax crayon held in the hand, rigid (rest coordinates); returns part list and the tip in world space"""
    c=np.array(c);a=np.array(ax);a=a/np.linalg.norm(a);f=poser(dict(dict(sc=.60,sx=.86),**P));q=f(np.array([c,c+a*.006]),'h_skinc');C0=q[0];A=q[1]-q[0];A/=np.linalg.norm(A);o=[];l=L*.60;r=.0105
    B=np.cross(A,[0,1,.2]);B/=np.linalg.norm(B)
    seg=[(cyl(C0-A*l,C0+A*l*.72,r,14),pal,'cray'),(cyl(C0-A*l*.80,C0-A*l*.68,r*1.08,14),Q['white'],'crayb'),(cyl(C0+A*l*.46,C0+A*l*.56,r*1.08,14),Q['white'],'crayb')]
    cone=trimesh.creation.cone(radius=r,height=l*.42,sections=14);R=trimesh.geometry.align_vectors([0,0,1.],A)[:3,:3];seg.append((trimesh.Trimesh(cone.vertices@R.T+C0+A*l*.72,cone.faces,process=False),pal,'cray'))
    for m,p,n in seg:o.append((m,np.asarray(m.vertices),p,'gloss',n))
    return o,C0+A*l*1.14
def aim(P,target,x0=(-80,20,-30,0,0)):
    """right arm so that the crayon tip meets the target"""
    from scipy.optimize import minimize
    def g(a):return dict(P,shR=(a[0],0,a[1]),elR=(a[2],a[3],0),twR=a[4])
    f=lambda a:900*((crayon_tip(g(a))-target)**2).sum()+.00025*((a-np.array(x0))**2*np.array([1,1,1,1,.1])).sum()
    r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500));print('aim',r.x.round(0),round(f(r.x),4));return g(r.x),r.x
def crayon_tip(P,c=CC,ax=CA,L=.085):
    c=np.array(c);a=np.array(ax);a=a/np.linalg.norm(a);f=poser(dict(dict(sc=.60,sx=.86),**P));q=f(np.array([c,c+a*.006]),'h_skinc');A=q[1]-q[0];A/=np.linalg.norm(A);return q[0]+A*L*.60*1.14
def gshot(P,cam,lid=0.,sm=1.,frown=0.,gaze=(0,0),red=.35,extra=(),spots=CR,aon=14,keep=('ey',),seed=0,**k):
    d=shot(kid(P,lid,sm,frown,extra),cam,i=0,f=dict(lid=lid,red=red,gaze=gaze),aon=aon,edge=.012,**k);star(d);nm=np.array(d['names']+['']);d['ey']=nm[d['pid']]=='k_eye'
    ci,cm=crusts(d,spots,seed);d['ci']=ci;d['cm']=cm;q=grab(d,('ci','cm')+tuple(keep));return q
def grab(d,keep=()):
    ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;o=dict(im=d['im'][a:b,c:e].astype(np.uint8),m=d['m'][a:b,c:e],o=(c,a))
    for q in keep:o[q]=d[q][a:b,c:e]
    return o
def fcam(P,ppm,yaw=0,pitch=2,off=(0,0,0)):return camera(yaw,pitch,ppm,tuple(tow(P,np.array([[0,7.2,.5]]))[0]+np.array(off)))
def show_(L,f,bg=(150,210,190),k=1.5,cr=True):
    o=[]
    for q in L:
        a=np.full((520,400,3),bg,np.uint8);y,x=q['o'][1],q['o'][0];h,w=q['m'].shape;s=a[y:y+h,x:x+w];s[q['m']]=q['ci' if cr and 'ci' in q else 'im'][q['m']];o.append(a)
    cv2.imwrite(HERE+'t/'+f+'.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
OP=-.20
STP=dict(sc=.60,sx=.86,root=(0,0,0),waist=(2,0,0),neck=(2,0,0),shL=(4,0,-10),shR=(4,0,10),elL=(-20,0,0),elR=(-20,0,0))
def lashes(q,op):
    """closed lids: a lash line where the open eye sat (q shut, op open; same pose)"""
    e0=op['ey'];oo=op['o'];IM=[q['im'],q['ci']]
    for sd in np.array_split(np.arange(e0.shape[1]),1):
        for xx in np.flatnonzero(e0.any(0)):
            yy=np.flatnonzero(e0[:,xx]);X2=xx+oo[0]-q['o'][0];Y2=int(round(yy.min()*.30+yy.max()*.70))+oo[1]-q['o'][1];n=2 if e0.sum()>400 else 1
            
            for im in IM:
                if 0<=X2<im.shape[1] and Y2+n<im.shape[0]:im[Y2:Y2+n,X2]=(52,18,20);im[Y2+n,X2]=(150,82,64)
    return q
