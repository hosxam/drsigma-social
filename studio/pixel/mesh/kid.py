from hrt import *
CTX=hx('1c0508 380a10 581018 781a20 962a2a b04038 c85c4c dc7c64 ee9f82 fac6a8 ffeada');MED=hx('18030a 300614 4c0a1c 6a1024 88182c a42634 be3c42 d45a56 e88072 f6ac98 ffdccc');SIN=hx('5a2a18 84482a aa6a40 ca8e5a e0ae7a eec89a f8deb8 fff0d8');CAP=hx('16040a 2c0a10 481018 641a20 80282a 9a3c36 b25446 c86e5a dc9074 eebc9c ffe8d4');COL=hx('4a121a 6c1e24 8e3230 ac4a42 c66858 dc8a74 eeae94 fbd0b6 ffeadc')
def kidney(f,w,h,hilum_right,ext=None,tilt=0.,seed=0,aon=20):
    L=[(n,m) for n,m in load(f)];g=lambda k:[m for n,m in L if k in n];cat=lambda ms:trimesh.util.concatenate([trimesh.Trimesh(m.vertices,m.faces,process=False) for m in ms])
    cap=cat(g('capsule'));pyr=g('pyramid');pap=g('papilla');hil=cat(g('hilum'));c=cap.vertices.mean(0);U,S,Vt=np.linalg.svd(cap.vertices-c,full_matrices=False);long=Vt[0]*np.sign(Vt[0][1]);hd=hil.vertices.mean(0)-c;hd-=long*(hd@long);hd/=np.linalg.norm(hd);nn=np.cross(hd,long)
    R=np.stack([hd,long,np.cross(hd,long)]) if hilum_right else np.stack([-hd,long,np.cross(-hd,long)])
    T=lambda m:(np.asarray(m.vertices)-c)@R.T
    a=np.radians(tilt);Z=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);tf=lambda v:v@Z.T
    Vc=tf(T(cap));ext=ext or np.ptp(Vc[:,1])*1.08;s=h/ext;X,Y=np.meshgrid((np.arange(w)+.5-w/2)/s,-(np.arange(h)+.5-h/2)/s);O=np.stack([X.ravel(),Y.ravel(),np.zeros(X.size)],1);cc=(Vc.max(0)+Vc.min(0))/2;O[:,:2]+=cc[:2]
    pt=lambda q:((q[0]-cc[0])*s+w/2,-(q[1]-cc[1])*s+h/2)
    from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
    def inside(ms):
        m=trimesh.Trimesh(tf(T(ms)),ms.faces,process=False);m.merge_vertices();n=np.zeros(len(O));
        for d in((.013,.021,1.),(.017,-.011,-1.),(1.,.02,.03)):n+=RI(m).intersects_location(O,np.tile(d,(len(O),1)))[1].size*0+np.bincount(RI(m).intersects_location(O,np.tile(np.array(d),(len(O),1)))[1],minlength=len(O))%2
        return (n>=2).reshape(h,w)
    face=inside(cap);py=np.zeros((h,w),int);ps=[]
    for i,m in enumerate(pyr):
        k=inside(m);py[k]=i+1
    pa=np.zeros((h,w),bool);tips=[]
    for m in pap:pa|=inside(m);tips.append(tf(T(m)).mean(0))
    si=inside(hil);from scipy.ndimage import distance_transform_edt as edt,binary_closing,binary_opening,label as lab
    dcap=edt(face)
    P3=np.stack([X,Y,X*0],-1)*1.;n1=vn(P3,300,3);n2=vn(P3,900,5);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3))
    put=lambda k,p,v,dz=.75:im.__setitem__(k,p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*dz),0,len(p)-1).astype(int)][k])
    # outer body behind/around cut face: shade a rounded lip from the real surface
    I,t,N,Pp=cast(trimesh.Trimesh(Vc,cap.faces,process=False),np.eye(3),np.array([cc[0],cc[1],0]),ext,w,h);sil=t>=0
    Lk=np.array([-.48,.60,.64]);Lk/=np.linalg.norm(Lk);df=np.clip(N@Lk,0,1);sp=np.clip(N@((Lk+[0,0,1])/np.linalg.norm(Lk+[0,0,1])),0,1);put(sil,CAP,.10+.62*df+.4*sp**40+.04*n1)
    lig=.5+.16*(-X/ext*2*.6+Y/ext*2*.7)
    put(face,CTX,lig+.10+.05*n1+.07*n2)                      # cortex
    gl=(vn(P3,1500,9)>.42)&face;im[gl]=im[gl]*.72+np.array([150,20,28])*.28   # glomeruli specks
    ray=(np.sin(np.arctan2(Y,X-.0*ext)*90)>.55)&face&(dcap>3);im[ray]=im[ray]*.88
    # renal columns & medulla
    G=np.zeros((h,w));tip=np.array([pt(q) for q in tips]) if tips else np.zeros((0,2));yy,xx=np.mgrid[0:h,0:w]
    for i in range(1,len(pyr)+1):
        k=py==i
        if k.sum()<12:continue
        cy,cx=yy[k].mean(),xx[k].mean();q=np.array([pt(tf(T(pyr[i-1])).mean(0))[0],pt(tf(T(pyr[i-1])).mean(0))[1]]);sc=np.array([pt((tf(T(hil))).mean(0))[0],pt(tf(T(hil)).mean(0))[1]]);tp=tip[np.argmin(((tip-[cx,cy])**2).sum(1)+.6*((tip-sc)**2).sum(1))]
        ang=np.arctan2(yy-tp[1],xx-tp[0]);rr=np.hypot(yy-tp[1],xx-tp[0]);rm=rr[k].max();st=np.sin(ang*70+n1*.6)*.5+.5*np.sin(ang*133);v=.30+.20*(1-rr/rm)+.13*st+.03*n2+.10*(lig-.5);put(k,MED,v)
        e=k&(edt(k)<=1.2);im[e]=(58,8,22);cm=k&(rr>rm*.86);im[cm]=im[cm]*.7+np.array([60,4,20])*.3
    put(pa,SIN,lig+.12)
    fatk=si&(py==0)&~pa&face;put(fatk,SIN,lig*.75+.05+.16*n1+.08*n2,.6)
    e=face&(dcap<=2.);im[e]=(238,170,140);e=face&(dcap>2)&(dcap<=3.);im[e]=(96,20,26)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):im[sil&~np.roll(sil,(dy,dx),(0,1))]=(18,4,10)
    sc=pt(tf(T(hil)).mean(0));return np.clip(im,0,255).astype(np.uint8),sil,dict(tips=tip,hil=sc,py=py,si=si,face=face)
if __name__=='__main__' and 1:
    o=[]
    for f,r_ in(('k1.glb',False),('kr.glb',True)):
        im,sil,d=kidney(f,260,360,r_);im[~sil]=(13,17,25);print(d['hil'],len(d['tips']),d['si'].sum(),(d['py']>0).sum())
        o.append(im)
    H=paint(deform(.43));a=H[0];a[~H[1]]=(13,17,25);a=np.pad(a,((0,30),(0,0),(0,0)));o.append(a)
    cv2.imwrite('p.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2.4,fy=2.4,interpolation=0))
