"""the boy with the swelling left knee: yellow top, navy shorts above the knee, trainers"""
from jump import *
import legs,boy
from legs import SPL
SHOE,SOLE,SOCK,ICE,BND=70,71,72,73,74
PAL.update({HOOD:hx('4a2206 7c420a b06a10 dc941a f6ba34 ffd868 ffec9e fff9d4'),HTR:hx('0c4a50 14706e 229a8c 52c0aa 9ae2cc e2fcf0'),SHO:hx('0a0e26 141c42 202e60 304680 48649e 6c8abe 9cb4da ccdaf0'),
 SHOE:hx('3a0a14 6c121e a01e28 cc3634 ea5e4a fa937a ffc8b4 fff0e6'),SOLE:hx('5a5668 8e8a9c bab8c6 dedde6 f6f5fa ffffff'),SOCK:hx('6a6678 9a97a8 c6c4d0 e6e5ec fafaff ffffff'),
 ICE:hx('0a3a5c 145c86 2a86b2 54b0d2 8cd2e8 c0ecf6 ecfcff ffffff'),BND:hx('6a5236 94764e bc9c6c d8bc8c eedab0 faeed2 fffcf0')})
PAL[HAIR]=hx('060408 100a10 1c1218 2e1e20 46302a 644838 8c6c50')
KN=BN['lowerleg01.L'][0]
print('knee rest',KN,'ankle',BN['foot.L'][0],'hip',BN['upperleg01.L'][0])
def sfield(A):
    """0..1 how much the joint bag bulges here (rest coordinates, left knee only)"""
    x,y,z=A[...,0]-KN[0],A[...,1]-KN[1],A[...,2]-KN[2]
    f=np.exp(-((y-.42)/.62)**2-(x/.75)**2)*ss(z,-.45,.35)       # pouch above and around the kneecap
    f=f+.55*np.exp(-((y+.12)/.40)**2)*ss(np.abs(x),.10,.42)*ss(z,-.45,.2)
    return np.clip(f,0,1)*(A[...,0]>0)
SW=[0.]
_FN=np.unique(F_LEG)
_p0=boy.pose
def pose_(*a,**k):
    V,I=_p0(*a,**k)
    if SW[0]>0:n=np.asarray(trimesh.Trimesh(V,FBODY,process=False).vertex_normals);V=V+n*(sfield(V0)*SW[0]*.34)[:,None]
    return V,I
boy.pose=pose_
def shoes(S,I,X,sd='LR'):
    V=I['V']
    for s in sd:
        k=(LEG&(UL>.80)&((V0[:,0]>0)==(s=='L')));F=FBODY[k[FBODY].all(1)];v,f,a=sub(V,F,np.c_[V0,np.zeros(len(V0))],2)
        m=trimesh.Trimesh(v,f,process=False);y=a[:,1];ya=BN['foot.L'][0][1];o=np.where(y>ya+.10,.035,.115);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=60);m.vertices=m.vertices+np.asarray(m.vertex_normals)*o[:,None];S.add(X(np.asarray(m.vertices)),m.faces,a,13)
        e=trimesh.creation.icosphere(4);q=np.sign(e.vertices)*np.abs(e.vertices)**.85;Rf=I['RW']['foot.'+s];tc=(I['HD']['toe2-1.'+s]+I['HD']['toe4-1.'+s])/2;rc=(BN['toe2-1.'+s][0]+BN['toe4-1.'+s][0])/2;yb=V0[_FN][:,1].min();P=q*np.array([.50,.25,.66]);off=np.array([0,-(rc[1]-yb)+.19,.16]);r=rc+off+P;fw=I['HD']['foot.'+s];S.add(X(tc+(P+off)@Rf.T),e.faces,np.c_[r,np.zeros(len(r))],13)
def boyscene(P,sw=0.,lid=0.,smile=0.,shoe=True,rolled=.62,T=(0,0,0),M=np.eye(3)):
    SW[0]=sw;S,I=kid(P,lid=lid,smile=smile,rolled=rolled,T=T,M=M);X=lambda v:(np.asarray(I['X'](v))*np.array([1,-1,1]))
    if shoe:shoes(S,I,X)
    return S,I
def shadeK(q,scale,sw=0.,lid=0.,smile=0.,gaze=(0,0)):
    d=shadeB(q,scale,lid=lid,smile=smile,gaze=gaze);pt,A=q['part'],q['A'];pid=d['pid'];v=d['v'].astype(float)/255;k=pt==13;y,z,x=A[...,1],A[...,2],np.abs(A[...,0]);ya=BN['foot.L'][0][1];yb=V0[_FN][:,1].min();b=light(q['N'],q['ao'],None,.10,.20,.56)
    sol=k&(y<yb+.20);soc=k&(y>ya+.10);sh=k&~sol&~soc;pid[sh]=SHOE;pid[sol]=SOLE;pid[soc]=SOCK;v[k]=b[k];lac=sh&(q['N'][...,2]>-1)&(np.abs(x-2.2)<.24)&(z>.42)&(z<1.0)&(((z*7.5)%1)<.42);pid[lac]=SOLE;v[lac]=np.clip(b[lac]*1.05,0,.99);st=sh&(np.abs((y-yb-.55)-(z-.15)*.9)<.09)&(z<.5);pid[st]=SOLE;v[st]=b[st];rb=soc&(((y*9)%1)<.3);v[rb]*=.82
    h=(pt==1)&(pid==SHO);h2=cv2.morphologyEx(h.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7)))>0;sp=h&~(cv2.dilate(h2.astype(np.uint8),np.ones((5,5)))>0);pid[sp]=HOOD;v[sp]=light(q['N'],q['ao'],None,.04,.17,.57)[sp]
    e=edges(q['P'],q['m'],.09*scale)&k;pid[e]=OUTL;e=k&(np.abs(y-yb-.20)<.018);v[e]*=.6
    d['v']=(np.clip(v,0,1)*255).astype(np.uint8);d['sf']=np.where(pt==9,sfield(A),0).astype(np.float16);return d
def rgbk(d,sw=0.):
    a=rgb(d);im=a['im'].astype(float);w=(d['sf'].astype(float)*sw*.42)[...,None];w=np.round(w*7+(np.tile(B8+.5,(100,100))[:im.shape[0],:im.shape[1],None]-.5)*.8)/7;w=np.clip(w,0,.5);k=~np.isin(d['pid'],(OUTL,255));lum=im.mean(-1,keepdims=True)/255;im=np.where(k[...,None],im*(1-w)+np.array([238,84,74])*(lum*.75+.35)*w,im);a['im']=np.clip(im,0,255).astype(np.uint8);a['sf']=d['sf'];return a
def cam(S,I,scale,c,R,w,h,sw=0.,aon=12,**k):
    setdim(w,h);q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=w,h=h,aon=aon,aol=1.0*scale,scale=scale);a=rgbk(shadeK(q,scale,sw,**k),sw);a['pj']=lambda p:((np.asarray(p,float)-np.array(c))@R.T*scale*[1,-1,1]+[w/2,h/2,0]);return a,q
# ---- sitting on the step, hands resting on the step beside him
def sitP(hd=(0,10,0),lean=6):
    L=A((.20,-.16,1),(.03,-1,.10),(.10,0,1),(0,1,0));R=A((.24,-.16,1),(.10,-1,-.02),(.16,0,1),(0,1,0));P=mk(L,R,(.42,-.88,-.12),(.16,-.98,.06),lean,hd,curl=14)
    P['haL']=((.10,-.42,.90),(.10,.92,.40));P['haR']=((-.10,-.42,.90),(-.10,.92,.40));return P
