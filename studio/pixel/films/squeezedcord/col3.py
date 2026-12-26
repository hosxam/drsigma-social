"""the whole road in 3D: real pelvis, real bladder, real cord, prostate under the bladder, column standing on the real sacrum, veins from pelvis up the spine"""
from sec import *
import organ as O,time
P_['bonec']=hx('2a2226 4a3e40 6c5e58 90806e b0a086 cabc9c ded2b4 ece4cc f8f4e4 ffffff ffffff');P_['disk']=hx('0c2c30 144448 225e62 387c7e 56999a 7cb6b4 a4d0cc cae6e2 e8f6f4 ffffff ffffff');P_['cordg']=hx('4a300c 7a5418 a87c28 d0a440 eac66a f8e29c fff4cc ffffff ffffff')
P_['pros']=hx('2c0c1c 501a30 782c44 9c4454 bc6068 d48482 e8aaa0 f6ccc0 ffe8de ffffff ffffff')
def reg(n,m):O._C[n]=[(n,m)]
def tb(P,r,m=60,k=10):
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];C=CubicSpline(d,P)(np.linspace(0,d[-1],m));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.linspace(0,2*np.pi,k,endpoint=False);u=np.cross(T,[.13,.02,.99]);u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;w=np.cross(T,u);r=np.interp(np.linspace(0,1,m),np.linspace(0,1,np.size(r)),np.ravel(r)) if np.size(r)>1 else np.full(m,r)
    V=(C[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None])).reshape(-1,3);F=[]
    for i in range(m-1):
        for j in range(k):p,q=i*k+j,i*k+(j+1)%k;F+=[[p,q,p+k],[q,q+k,p+k]]
    x=trimesh.Trimesh(V,np.array(F),process=False);x.fix_normals();return x
def wp(s,o,x):y,z=yz(np.asarray(s,float),np.asarray(o,float));return np.stack([np.broadcast_to(x,np.shape(y)),y,z],-1)
H_=pickle.load(open(D+'a/vert.pkl','rb'));_v=np.asarray(H_.vertices);_f=np.asarray(H_.faces);VM=np.concatenate([_v,_v*[-1,1,1]]);FM=np.concatenate([_f,_f[:,::-1]+len(_v)])
VS=[];DS=[];RB=[]
for i in range(17):
    kx=AP[i]/.0172*(1.0 if i<5 else .88);v=VM.copy();th=ss_(i,4,6);zz=v[:,2]*AP[i]/.0172;o=zz+FR+AP[i];sp=np.clip((-.036-v[:,2])/.03,0,1)*(np.abs(v[:,0])<.008);y=v[:,1]*HH[i]/.0272-sp*.020*th
    VS.append(trimesh.Trimesh(wp(SC[i]+y,o,v[:,0]*kx),FM,process=False))
    t=np.linspace(0,2*np.pi,48,endpoint=False);R=[]
    for e in np.linspace(-1,1,9):
        q=1+.0012/AP[i]*(1-e*e);c_,s_=np.cos(t),np.sin(t);r=q/((np.abs(c_)**2.3+np.abs(s_)**2.3)**(1/2.3));R.append(wp(np.full(48,S0[i]-DD[i]/2+e*(DD[i]/2+.001)),AP[i]*s_*r+FR+AP[i],.0245*kx*c_*r))
    F=[[a*48+b,a*48+(b+1)%48,(a+1)*48+b] for a in range(8) for b in range(48)]+[[a*48+(b+1)%48,(a+1)*48+(b+1)%48,(a+1)*48+b] for a in range(8) for b in range(48)];m=trimesh.Trimesh(np.concatenate(R),np.array(F),process=False);m.fix_normals();DS.append(m)
    if i>4:
        for q in(-1,1):b=wp(SC[i]+.006,0,0);L=.13-.012*max(0,abs(i-9));RB.append(tb([b+[q*.022,0,-.004],b+[q*.050,-.002,-.026],b+[q*.085,-.014,-.024],b+[q*.115,-.034,.012],b+[q*.128,-.052,.055],b+[q*.122,-.074,.088]],np.r_[.0045,.0050,.0052,np.full(36,.0048),.0036,.0006],70))
reg('c_v',trimesh.util.concatenate(VS));reg('c_d',trimesh.util.concatenate(DS));reg('c_r',trimesh.util.concatenate(RB))
# veins : prostate plexus -> front of the sacrum -> both sides of the bodies, joined level by level; no valves
VP=[];r_=np.random.default_rng(3);ROAD={}
def fro(i,x):a=AP[i]*2+FR;return a-.75*AP[i]*np.abs(np.asarray(x)/(.0245*AP[i]/.0172))**2.6
for q in(-1,1):
    P=[(q*.020,.008,.012),(q*.030,.022,-.004),(q*.036,.050,-.040),(q*.030,.085,-.062),(q*.026,.118,-.040),(q*.022,.140,-.006)]
    for i in range(17):
        x=q*(.0165+.0016*np.sin(i*1.9))*AP[i]/.0160;P.append(tuple(wp(SC[i],fro(i,x)+.0022,x)))
        if i>0:x2=q*(.0180)*AP[i]/.0160;P.insert(-1,tuple(wp(S0[i]-DD[i]/2,fro(i,x2)+.0024,x2)))
    ROAD[q]=np.array(P);VP.append(tb(P,np.r_[.0024,.0030,.0034,.0034,.0032,np.linspace(.0032,.0020,34)],420))
for i in range(17):                                                       # rungs across the front, and feeder to the side
    xs=np.linspace(-1,1,7)*.0155*AP[i]/.0160;VP.append(tb([wp(SC[i]+.0025*np.sin(j*1.3+i),fro(i,x)+.0015,x) for j,x in enumerate(xs)],.0013,24))
    for q in(-1,1):VP.append(tb([wp(SC[i],fro(i,q*.0165*AP[i]/.016)+.002,q*.0165*AP[i]/.016),wp(SC[i]-.001,FR+AP[i]*.7,q*.0262*AP[i]/.0172),wp(SC[i]-.002,.006,q*.030*AP[i]/.0172)],.0014,24))
for k in range(9):                                                        # net round the prostate
    a=k/9*2*np.pi;VP.append(tb([(.0235*np.cos(a+u*.9),-.012+.030*u,.004+.020*np.sin(a+u*.9)) for u in np.linspace(0,1,6)],.0012,24))
VP.append(tb([(.0245*np.cos(a),.006+.002*np.sin(3*a),.004+.021*np.sin(a)) for a in np.linspace(0,2*np.pi,30)],.0014,70))
for y in(.060,.085,.110):x=np.interp(y,[.06,.11],[.034,.027]);VP.append(tb([(-x,y,np.interp(y,[.05,.085,.118],[-.040,-.062,-.040])),(0,y+.004,np.interp(y,[.05,.085,.118],[-.052,-.050,-.018])),(x,y,np.interp(y,[.05,.085,.118],[-.040,-.062,-.040]))],.0014,24))
reg('c_ve',trimesh.util.concatenate(VP))
m=trimesh.creation.icosphere(subdivisions=5);v=np.asarray(m.vertices);reg('c_p',trimesh.Trimesh(np.stack([v[:,0]*.0215*(1-.18*np.clip(-v[:,1],0,1)),v[:,1]*.0160-.0045,v[:,2]*.0165+.003-.004*np.exp(-(v[:,0]/.25)**2)*(v[:,2]<0)*v[:,2]],1),m.faces,process=False))
BASE=[('pelvis','compact|sacrum|coccyx','bonec','bone'),('c_v','.','bonec','bone'),('c_d','.','disk','tube'),('c_r','.','bonec','bone')]
VE=[('c_ve','.','vein','wet')];ORG_=[('c_p','.','pros','lobe'),('bladder','.','gut','wet')]
def go(layers,**k):
    d=sprite(layers,aol=.04,**k);d['nm']=np.array(d['names']+[''])[d['pid']];return d
if __name__=='__main__':
    t=time.time();A=sys.argv[1:]
    cam=dict(w=340,h=900,ext=.72,cen=(0,.300,-.03),yaw=-22,pitch=3)
    d=go(BASE+VE+ORG_,aon=6 if 'test' in A else 20,**cam);q={k:d['pix'](v) for k,v in ROAD.items()};o=dict(im=d['im'],m=d['m'],vein=d['nm']=='c_ve',pros=d['nm']=='c_p',road={k:np.stack(v,-1) if isinstance(v,tuple) else v for k,v in q.items()},view=d['view']);o['t8']=[float(np.ravel(a)[0]) for a in d['pix'](wp(SM,FR+2*AP[LV],0.))]
    if 'test' not in A:pickle.dump(o,open(D+'a/tall.pkl','wb'))
    print(time.time()-t,o['t8'])
    def half(m):r=trimesh.intersections.slice_faces_plane(np.asarray(m.vertices),np.asarray(m.faces),np.array([-1.,0,0]),np.array([.004,0,0]));return trimesh.Trimesh(r[0],r[1],process=False)
    reg('p_h',trimesh.util.concatenate([m for n,m in load('hra/pelvis.glb') if re.search('compact.*_R|sacrum|coccyx',n)]));reg('p_v',O._C['c_v'][0][1]);reg('p_d',O._C['c_d'][0][1])
    xs=ROAD[1].copy();vv=[tb(np.r_[[(.014,-.002,.012)],xs],np.r_[.0022,.0030,.0034,.0036,.0034,np.linspace(.0034,.0020,34)],420)]+VP[2+17*3:2+17*3+10]
    reg('p_ve',trimesh.util.concatenate(vv))
    cam=dict(w=340,h=520,ext=.33,cen=(0,.085,-.018),yaw=-74,pitch=5)
    P=go([('p_h','.','bonec','bone'),('p_v','.','bonec','bone'),('p_d','.','disk','tube'),('p_ve','.','vein','wet')]+ORG_,aon=6 if 'test' in A else 20,**cam);px_=lambda q:[float(np.ravel(a)[0]) for a in P['pix'](np.array(q))]
    pw=np.r_[[(.014,-.002,.012)],xs][:12];o=dict(im=P['im'],m=P['m'],vein=P['nm']=='p_ve',pros=P['nm']=='c_p',pr=px_([.015,-.004,.0]),road=np.array([px_(q) for q in pw]))
    if 'test' not in A:pickle.dump(o,open(D+'a/pel.pkl','wb'))
    a=np.where(d['m'][...,None],d['im'],np.uint8([16,30,40]));b=np.where(P['m'][...,None],P['im'],np.uint8([16,30,40]));b=np.pad(b,((0,380),(0,0),(0,0)));cv2.imwrite(D+'t/col.png',np.concatenate([a,b],1)[...,::-1]);print(time.time()-t)
