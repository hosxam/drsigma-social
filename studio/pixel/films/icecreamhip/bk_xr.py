"""both hips on film, two views: thickness summed along the ray through the real pelvis and thigh bones, his left one slipped"""
from hipgeo import *
from trimesh.ray.ray_pyembree import RayMeshIntersector
import time;t=time.time();W_,H_=300,520
def thick(ms,cx,cy,ppm,w=W_,h=H_):
    X,Y=np.meshgrid((np.arange(w)+.5-w/2)/ppm+cx,-(np.arange(h)+.5-h/2)/ppm+cy);T=np.zeros(w*h);S=np.zeros(w*h)
    for m in ms:
        O_=np.stack([X.ravel(),Y.ravel(),np.full(X.size,.6)],1);D=np.tile([0,0,-1.],(X.size,1));p,ir,it=RayMeshIntersector(m).intersects_location(O_,D,multiple_hits=True);od=np.lexsort((-p[:,2],ir));ir,z,n=ir[od],p[od,2],np.abs(m.face_normals[it[od],2]);st=np.r_[True,ir[1:]!=ir[:-1]];k=np.arange(len(ir))-np.maximum.accumulate(np.where(st,np.arange(len(ir)),0));a=np.flatnonzero((k[:-1]%2==0)&(ir[1:]==ir[:-1]));np.add.at(T,ir[a],np.minimum(z[a]-z[a+1],.06));np.add.at(S,ir,np.minimum(1/np.maximum(n,.14),6))
    return T.reshape(h,w),S.reshape(h,w)
mir=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*[-1,1,1],np.asarray(m.faces)[:,::-1],process=False)
pel=[m for n,m in organ._load('pelvis') if re.search('(?i)compact|sacrum|coccyx',n)]
def femur(k,R=None):
    """closed ball piece and closed neck piece with a thin gap (the plate does not show on film)"""
    top=ring(TH*.42);bot=slip(ring(-TH*.42),k);A=trimesh.util.concatenate([BALL,fan(top,PC+AX*TH*.42)]);B=trimesh.util.concatenate([trimesh.Trimesh(slip(THIGH.vertices,k),THIGH.faces,process=False),fan(bot,slip((PC-AX*TH*.42)[None],k)[0])])
    if R is not None:
        for m in(A,B):m.vertices=(np.asarray(m.vertices)-HC)@R.T+HC
    return [A,B]
def Rm(ax,d):
    a=np.radians(d);c,s=np.cos(a),np.sin(a);return dict(x=np.array([[1,0,0],[0,c,-s],[0,s,c]]),y=np.array([[c,0,s],[0,1,0],[-s,0,c]]),z=np.array([[c,-s,0],[s,c,0],[0,0,1]]))[ax]
FROG=Rm('z',52)@Rm('x',-28)@Rm('y',62)
nn=lambda a,b,s:(lambda q:q/q.std())(gaussian_filter(np.random.default_rng(s).standard_normal((H_,W_)),(a,b)))
GR=hx('05080c 0a1016 121c26 1c2a38 2a3c4e 3e5468 566e82 72899a 92a6b2 b4c4ca d4dfe0 eef4f2')
def film(R,cy,ppm):
    fr=[mir(m) for m in femur(0,R)];fl=femur(KS,R);a,b=thick(pel,0,cy,ppm);c,d=thick(fl+fr,0,cy,ppm);print(time.time()-t,flush=True)
    b1=c/.045*(.62+.20*np.maximum(0,nn(1.2,1.2,1)))+d*.060;b2=a/.03*.34+b*.034;Y,X=np.mgrid[0:H_,0:W_].astype(float)
    soft=.20*np.exp(-((X-150)/150)**6)+.03*nn(22,22,3);v=soft+.74*(1-np.exp(-1.15*(gaussian_filter(b1,.45)+gaussian_filter(b2,.5))))+.028*nn(.6,.6,4);v=np.clip(v,0,1)
    bb=np.tile(B8,(66,38))[:H_,:W_];return GR[np.clip(np.floor(np.clip(v,0,.999)*12+bb*.8),0,11).astype(int)].astype(np.uint8)
AP=Rm('y',-20);KS=.8;PPM=900;CY=.015
if __name__=='__main__':
    o={};o['ap']=film(AP,CY,PPM);o['frog']=film(FROG,CY,PPM);P=lambda q:np.array([q[0]*PPM+150,260-(q[1]-CY)*PPM])
    # line along the top of the neck, both sides (front view): fitted on the outline of the neck
    def klein(k):
        n=np.linspace(-.032,-.010,12);e=[]
        for a in n:
            c,_t2,_r2=None,None,None;s=THIGH.section(plane_normal=AX,plane_origin=PC+AX*a);q=np.concatenate(s.discrete);q=q[np.linalg.norm(q-(PC+AX*a),axis=1)<.03];e.append(slip(q,k)[(slip(q,k)[:,:2]@np.array([.609,.793])).argmax()])
        e=np.array(e);u=e[-1]-e[0];return e
    for nm,k,s in(('L',KS,1),('R',0,-1)):
        e=(klein(k)-HC)@AP.T+HC;pp=np.array([P(q*[s,1,1]) for q in e]);o['kl'+nm]=pp;o['hc'+nm]=P(HC*[s,1,1]);o['hr']=HR*PPM
    # his knee: a normal film, growth plates still open
    K_=organ._load('knee');B={n:m for n,m in K_ if re.search('(tibia|fibula|patella)_L$',n)};_c=trimesh.util.concatenate([trimesh.Trimesh(m.vertices,m.faces,process=False) for n,m in K_ if not re.search('(tibia|fibula|patella)_L$|menisc|cartilage',n)]);_c.merge_vertices();B['femur']=_c;print('closed',_c.is_watertight);pp=1750;cy=-.428;cx=.128
    Y,X=np.mgrid[0:H_,0:W_].astype(float);yw=cy-(Y+.5-H_/2)/pp;xw=(X+.5-W_/2)/pp+cx;v=.21*np.exp(-((X-150)/118)**8)+.03*nn(22,22,3)
    for n,m in B.items():
        a,b=thick([m],cx,cy,pp)
        if 'femur' in n:
            e_=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19));lo=Y>165;f2=lambda z:np.where(lo,gaussian_filter(cv2.morphologyEx(cv2.medianBlur(z.astype(np.float32),5),cv2.MORPH_CLOSE,e_),1.),z);a,b=f2(a),f2(b)
        q=a/.045*.62*(1+.18*np.maximum(0,nn(3,1.1,7)))+b*.055
        if 'femur' in n:g_=np.exp(-((yw-(-.392+.0035*np.cos((xw-.128)*170)))/.0011)**2);q=q*(1-.62*g_)
        if 'tibia' in n:g_=np.exp(-((yw-(-.4535-.002*np.cos((xw-.135)*150)))/.0011)**2);q=q*(1-.62*g_)
        if 'fibula' in n:q=q*(1-.6*np.exp(-((yw+.462)/.0011)**2))
        if 'patella' in n:q=q*.45
        v=v+q*.62
    v=v*.0+(.20*np.exp(-((X-150)/118)**8)+.03*nn(22,22,3))+.76*(1-np.exp(-1.15*np.maximum(0,(v-(.21*np.exp(-((X-150)/118)**8)))))) +.026*nn(.6,.6,4);bb=np.tile(B8,(66,38))[:H_,:W_];o['knee']=GR[np.clip(np.floor(np.clip(v,0,.999)*12+bb*.8),0,11).astype(int)].astype(np.uint8);cv2.imwrite(D_+'t/knee.png',cv2.resize(o['knee'][...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
    pickle.dump(o,open(D_+'a/xr.pkl','wb'));c=o['ap'].copy()
    for nm in 'LR':
        for q in o['kl'+nm]:cv2.circle(c,(int(q[0]),int(q[1])),1,(255,0,0),-1)
    cv2.imwrite(D_+'t/xr.png',cv2.resize(np.concatenate([o['ap'],c,o['frog']],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));z=lambda a:cv2.resize(a[190:310],None,fx=4.5,fy=4.5,interpolation=0);cv2.imwrite(D_+'t/xrz.png',np.concatenate([z(o['ap']),z(o['frog'])],0)[...,::-1])
