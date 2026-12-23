from b_glass import *
FL=10;PX=.156;SC=1560;W2,H2=300,520;C0=np.array([-.013,-.405]);ROLL=10
def bendall(deg):
    o=bend(deg);ex=[n for n in K if n not in o]
    V=[np.asarray(K[n].vertices,float) for n in ex];o['femx']=(np.concatenate(V),np.concatenate([np.asarray(K[n].faces)+s for n,s in zip(ex,np.r_[0,np.cumsum([len(v) for v in V])[:-1]])]));return o
_c,_s=np.cos(np.radians(ROLL)),np.sin(np.radians(ROLL))
def px_(z,y):
    a=-(np.asarray(z)-C0[0]);b=np.asarray(y)-C0[1];return np.stack([W2/2+(_c*a-_s*b)*SC,H2/2-(_s*a+_c*b)*SC],-1)
MG=600
def cut_(ms,seed):
    k=np.zeros((H2+2*MG,W2+2*MG),np.uint8)
    for v,f in ms:
        for a,b in trimesh.intersections.mesh_plane(trimesh.Trimesh(v,f,process=False),[1,0,0],[PX,0,0]):p,q=px_(a[2],a[1])+MG,px_(b[2],b[1])+MG;cv2.line(k,tuple(int(round(x)) for x in p),tuple(int(round(x)) for x in q),1,1)
    C=lambda a:a[MG:MG+H2,MG:MG+W2]
    if seed is None:return C(k)>0
    k=cv2.dilate(k,np.ones((3,3)));s=px_(*seed)+MG;print('seed',s-MG);ff=k.copy();cv2.floodFill(ff,None,(int(s[0]),int(s[1])),2);r=ff==2;return C(cv2.dilate(r.astype(np.uint8),np.ones((3,3)))>0)
if __name__=='__main__':
    b=bendall(FL);o={};o['femur']=cut_([b['femur'],b['femx'],b['articular_cartilage_of_knee']],(-.018,-.40));o['cart']=cut_([b['articular_cartilage_of_knee']],None)
    tc=b['tibia'][0];top=tc[np.abs(tc[:,0]-PX)<.004];pl=top[top[:,1].argmax()];Rf=axr(AXD,FL);dn=Rf@np.array([0,-1.,0]);sd=Rf@(np.array([PX,-.452,-.012])-AXC)+AXC;print('plateau',pl);o['tibia']=cut_([b['tibia']],(sd[2],sd[1]))
    mc=b['meniscus'][0];o['meniscus']=None
    k=np.zeros((H2,W2),np.uint8)
    for v,f in(b['meniscus'],):
        for a,c in trimesh.intersections.mesh_plane(trimesh.Trimesh(v,f,process=False),[1,0,0],[PX,0,0]):cv2.line(k,tuple(int(round(x)) for x in px_(a[2],a[1])),tuple(int(round(x)) for x in px_(c[2],c[1])),1,1)
    cs,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k[:]=0;cv2.drawContours(k,cs,-1,1,-1);o['meniscus']=k>0
    pc_=b['patella'][0].mean(0);o['patella']=cut_([b['patella']],(pc_[2],pc_[1]))
    for n,q in o.items():ys,xs=np.nonzero(q);print(n,q.sum(),(xs.min(),xs.max(),ys.min(),ys.max()) if len(xs) else None)
    # the uncut far half, ray traced
    S=Scene();nm=['femur','tibia','fibula','meniscus','patella','articular_cartilage_of_knee','femx']
    for i,n in enumerate(nm):
        v,f=b[n];v=v.copy();v[:,0]=np.minimum(v[:,0],PX);m=trimesh.Trimesh(v,f,process=False)
        if len(m.faces):S.add(np.asarray(m.vertices)*[1,-1,1],m.faces,np.c_[m.vertices,np.zeros(len(m.vertices))],i)
    q=S.cast(R=rot(-90,0,ROLL),c=(PX,-C0[1],C0[0]),w=W2,h=H2,aon=16,aol=24,scale=SC);X=q['A'][...,:3]+3;o['far']=dict(v=light(q['N'],q['ao'],.5*vn(X,420,3)+.4*vn(X,150,5),.10,.14,.56).astype(np.float32),part=q['part'].astype(np.int8),e=edges(q['P'],q['m'],6.))
    # growth plates, ligaments' anchor points in pixels
    fem=lambda z,y:px_(z,y)
    def tib(z,y):p=Rf@(np.array([PX,y,z])-AXC)+AXC;return px_(p[2],p[1])
    Rp=axr(AXD,FL*.62)
    def pat(z,y):p=Rp@(np.array([PX,y,z])-AXC)+AXC;return px_(p[2],p[1])
    o['pf']=[fem(z,-.362+.0025*np.sin(z*400)) for z in np.linspace(-.07,.03,30)];o['pt']=[tib(z,-.4335-.0015*np.sin(z*300)) for z in np.linspace(-.07,.03,30)]
    o['ptop']=pat(.040,-.3615);o['pbot']=pat(.0345,-.4065);o['tub']=tib(-.0015,-.468);o['shaft']=[fem(.012,y) for y in(-.36,-.30,-.24)];o['back']=[fem(-.055,-.39),tib(-.05,-.43)];o['tdir']=[tib(0,-.44),tib(0,-.56)]
    print({k:np.round(o[k],1).tolist() for k in('ptop','pbot','tub','shaft','back','tdir')})
    pickle.dump(o,open('a/secm.pkl','wb'));im=np.stack([o['far']['v']*255]*3,-1).clip(0,255).astype(np.uint8);im[o['far']['part']<0]=0
    for n,c in(('femur',(200,190,150)),('tibia',(200,170,120)),('patella',(230,200,150)),('meniscus',(60,160,200)),('cart',(60,220,220))):im[o[n]]=c
    for n in('pf','pt'):cv2.polylines(im,[np.array(o[n]).astype(np.int32)],False,(255,60,60),1)
    im[::50]=im[::50]//2+40;im[:,::50]=im[:,::50]//2+40;cv2.imwrite('w/t3.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
