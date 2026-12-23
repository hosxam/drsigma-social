"""crumb: man (front) + right-profile glass layers + the right carotid tree as real 3D tubes in the body frame"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/eyebrow']
import organ as O
from organ import *
import trimesh,time
from scipy.interpolate import splprep,splev
OUT='/home/claude/px/vid/crumb/a/'
def spl(p,n=60):
    p=np.array(p,float);t,_=splprep(p.T,s=0,k=min(3,len(p)-1));return np.stack(splev(np.linspace(0,1,n),t),-1)
def tube(P,r,k=14):
    n=len(P);r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);u=np.cross(T[0],[1,.1,.2]);V=[]
    for i in range(n):
        u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u);w=np.cross(T[i],u);a=np.linspace(0,2*np.pi,k,endpoint=False);V.append(P[i]+r[i]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w))
    V=np.concatenate(V);F=[]
    for i in range(n-1):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;F+=[(a,b,a+k),(b,b+k,a+k)]
    return trimesh.Trimesh(V,np.array(F),process=False)
# ---- right side: x negative. front = +z. fork at the upper edge of the thyroid cartilage
R={}
R['cca']=(spl([(-.020,.555,.004),(-.024,.60,.012),(-.028,.65,.018),(-.031,.690,.020),(-.031,.700,.0195)]),[.0042,.0042,.0044,.0050])
R['ica']=(spl([(-.031,.694,.020),(-.034,.708,.012),(-.034,.730,.006),(-.032,.755,.004),(-.029,.776,.002),(-.024,.788,.004),(-.018,.793,.013),(-.014,.797,.024),(-.013,.803,.031),(-.014,.810,.031),(-.015,.815,.025)],90),[.0050,.0056,.0044,.0038,.0036,.0034,.0034])
R['eca']=(spl([(-.031,.694,.020),(-.037,.706,.029),(-.045,.725,.029),(-.056,.745,.024),(-.062,.762,.021),(-.066,.776,.019)]),[.0046,.0038,.0030,.0018,.0005])
R['fac']=(spl([(-.041,.716,.029),(-.046,.722,.045),(-.050,.727,.060),(-.046,.742,.078),(-.032,.765,.094)]),[.0022,.0016,.0005])
R['max']=(spl([(-.056,.748,.024),(-.054,.760,.036),(-.046,.768,.050),(-.036,.772,.064)]),[.0018,.0005])
R['thy']=(spl([(-.034,.699,.025),(-.032,.700,.036),(-.027,.690,.044),(-.022,.672,.046)]),[.0019,.0005])
R['oph']=(spl([(-.0135,.806,.032),(-.0165,.811,.040),(-.023,.8135,.050),(-.030,.8125,.060),(-.0345,.8100,.0715)],50),[.0020,.0018,.0016])
R['mca']=(spl([(-.015,.815,.025),(-.024,.818,.024),(-.036,.8205,.022),(-.050,.827,.012),(-.0585,.836,-.004),(-.062,.844,-.022)],60),[.0032,.0028,.0024,.0018])
R['m1']=(spl([(-.047,.825,.015),(-.057,.838,.018),(-.0585,.856,.016),(-.052,.874,.010)]),[.0020,.0013,.0008])
R['m2']=(spl([(-.054,.831,.004),(-.063,.846,-.004),(-.061,.866,-.014),(-.050,.884,-.022)]),[.0019,.0013,.0008])
R['m3']=(spl([(-.062,.843,-.020),(-.061,.856,-.036),(-.053,.872,-.050)]),[.0017,.0012,.0008])
R['m4']=(spl([(-.060,.839,-.010),(-.0625,.830,-.028),(-.058,.826,-.048),(-.048,.830,-.066)]),[.0017,.0012,.0008])
R['m5']=(spl([(-.044,.823,.018),(-.0515,.832,.032),(-.048,.848,.048),(-.036,.862,.060)]),[.0018,.0012,.0008])
if __name__=='__main__':
    T=time.time()
    pickle.dump({k:v for k,v in R.items()},open(OUT+'road.pkl','wb'))
    names_=O.names('eye')
    O._C['ves']=[(k,tube(*v)) for k,v in R.items()]
    E=[]
    for n,m in O._load('eye'):
        if re.search('(?i)sclera_|cornea_|iris_|pupil_',n):
            q=m.copy();q.vertices=np.asarray(m.vertices)*[-1,1,1];q.faces=np.asarray(m.faces)[:,::-1];E.append((n,q))
    O._C['eyeR']=E
    O._C['lar']=[(n,m) for n,m in O._load('larynx')]+[(n,m) for n,m in O._load('trachea')]
    CFG=dict(wide=dict(w=300,h=520,ext=520/1180.,cen=(0,.725,.002)),near=dict(w=640,h=1040,ext=1040/4000.,cen=(0,.735,.032)))
    want=sys.argv[1:]
    for c,kw in CFG.items():
        if 0:continue
        D=pickle.load(open(OUT+c+'.pkl','rb')) if 'some' in sys.argv else {};kw=dict(kw,yaw=90,pitch=0)
        J=dict(skin=[('skinm','.','skin','skin')],brain=[('brain','_L$|chiasm','brain','brain')],lar=[('lar','.','cart','cartilage')],eye=[('eyeR','.','sclera','smooth')],ves=[('ves','.','artery','smooth')])
        for k,L in J.items():
            if 'some' in sys.argv and k not in('brain','ves'):continue
            d=sprite(L,aon=14 if k!='skin' else 4,aol=.012,edge=.0016,**kw);D[k]=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8 if k!='brain' else np.int16),z=np.where(d['m'],-d['P'][...,0],-9).astype(np.float32),names=d['names']);print(c,k,round(time.time()-T,1),d['m'].mean().round(3),flush=True)
        q=d['pix'];D['px']={k:q(v[0]) for k,v in R.items()};D['px']={k:np.stack(v,-1) for k,v in D['px'].items()};D['s']=kw['h']/kw['ext'];D['rad']={k:np.interp(np.linspace(0,1,len(v[0])),np.linspace(0,1,len(v[1])),v[1])*D['s'] for k,v in R.items()};D['eye']['c']=np.array([float(x) for x in q(np.array([[-.0365,.810,.083]]))]) if 0 else np.ravel(np.stack(q(np.array([[-.0365,.810,.083]])),-1))
        pickle.dump(D,open(OUT+c+'.pkl','wb'),4)
