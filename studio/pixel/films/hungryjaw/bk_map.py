"""see-through head from her right: scarf shell, brain, eye, jaw bone, chewing muscles, the arteries. HRA male body frame, metres; the woman's shell is moved onto it"""
import sys;sys.path.insert(0,'/home/claude/px/vid/hungryjaw')
from bk_her import *
from hf import *
sys.path.insert(0,'/home/claude/px/vid/crumb')
import importlib.util
sp=importlib.util.spec_from_file_location('crb','/home/claude/px/vid/crumb/bake.py');crb=importlib.util.module_from_spec(sp);sp.loader.exec_module(crb);tube,spl,R=crb.tube,crb.spl,dict(crb.R)
OFF=np.array([.003,.046,.0655])
MUS=hx('2a060c 4e0e18 761a24 9e2a30 c03e3c d85a4e ea7e6a f6a48c fcc8b0 ffe6d6 ffffff');BN=P_['bone']
XS=lambda z,y:-np.interp(y,[.70,.725,.75,.78,.81,.84,.87],[.056,.066,.0725,.0775,.0785,.077,.068])*np.interp(z,[-.05,0,.03,.05,.08,.11,.13],[.93,1.,1.,.98,.84,.55,.25])
COND=np.array([.019,.787])
def rot(v,a,w=1.):
    a=np.radians(a)*w;z,y=v[:,2]-COND[0],v[:,1]-COND[1];o=v.copy();o[:,2]=COND[0]+z*np.cos(a)+y*np.sin(a);o[:,1]=COND[1]-z*np.sin(a)+y*np.cos(a);return o
# --- bone
MP=[(.014,.791),(.022,.792),(.027,.784),(.033,.777),(.039,.780),(.046,.789),(.052,.780),(.054,.765),(.058,.752),(.070,.746),(.090,.744),(.108,.742),(.114,.734),(.115,.720),(.112,.711),(.098,.710),(.075,.713),(.052,.716),(.034,.720),(.024,.727),(.019,.740),(.017,.760),(.013,.780)]
mxb=lambda z,y:-np.interp(z,[.01,.055,.08,.10,.116],[.055,.050,.040,.026,.006])
mand=hf(MP,mxb,.0045,.006,n=360)
def teeth(y0,y1,zz,x):
    o=[]
    for i,(z,w) in enumerate(zz):
        P=[(z-w*.46,y0),(z-w*.52,(y0+y1)/2),(z-w*.44,y1),(z,y1+(.0008 if y1>y0 else -.0008)),(z+w*.44,y1),(z+w*.52,(y0+y1)/2),(z+w*.46,y0)];o.append(hf(P,x,.0035,.0028,n=40))
    return trimesh.util.concatenate(o)
ZT=[(.0605,.0095),(.070,.009),(.0785,.0072),(.0855,.0066),(.092,.0066),(.0985,.006),(.1045,.0055),(.110,.0052)]
low=teeth(.742,.7525,ZT,lambda z,y:mxb(z,y)-.002);upp=teeth(.765,.7535,[(z+.001,w) for z,w in ZT],lambda z,y:mxb(z,y)-.0035)
maxl=hf([(.056,.768),(.062,.764),(.085,.763),(.113,.763),(.119,.772),(.117,.784),(.108,.790),(.104,.800),(.098,.797),(.090,.791),(.080,.790),(.072,.788),(.066,.778)],lambda z,y:mxb(z,y)-.004-.010*np.clip((.09-z)/.03,0,1),.004,.006,n=260)
arch=hf([(.004,.790),(.014,.795),(.030,.794),(.048,.794),(.060,.798),(.066,.810),(.0705,.824),(.0755,.824),(.0745,.808),(.080,.797),(.090,.792),(.085,.782),(.072,.780),(.060,.785),(.045,.787),(.028,.788),(.012,.786)],lambda z,y:XS(z,y)+.0045,.0042,.0035,n=300)
# --- muscles
def fib_m(z,y):u=(z-.045)*.94+(y-.755)*-.34;return .00055*np.sin(u*1500+1.2*np.sin(y*90))+.00035*np.sin(u*3300+2)
def mass(bulge=0.):return hf([(.034,.789),(.050,.790),(.066,.787),(.072,.780),(.066,.766),(.060,.752),(.054,.736),(.047,.724),(.034,.719),(.024,.725),(.021,.738),(.024,.756),(.029,.772)],lambda z,y:XS(z,y)+.0105,.0075+bulge,.012,n=320,bump=fib_m)
def fib_t(z,y):a=np.arctan2(y-.768,z-.044);r=np.hypot(y-.768,z-.044);return .0005*np.sin(a*46+.8*np.sin(r*150))+.0003*np.sin(a*101)
temp=hf([(.036,.783),(.047,.779),(.057,.788),(.0655,.804),(.070,.826),(.072,.846),(.063,.864),(.045,.876),(.022,.880),(-.002,.877),(-.024,.866),(-.038,.848),(-.041,.828),(-.030,.812),(-.010,.804),(.012,.797),(.028,.791)],lambda z,y:XS(z,y)+.0060,.0050,.012,n=360,bump=fib_t)
# --- arteries
R['eca']=(spl([(-.031,.694,.020),(-.040,.706,.024),(-.054,.725,.019),(-.065,.745,.0135),(-.073,.766,.0105),(-.0785,.786,.0085),(-.0805,.806,.010),(-.0800,.822,.014)],90),[.0046,.0040,.0034,.0029,.0026,.0025])
R['stf']=(spl([(-.0800,.822,.014),(-.0800,.836,.026),(-.0770,.846,.040),(-.0700,.860,.050),(-.0600,.872,.066)],60),[.0024,.0021,.0017,.0011])
R['stp']=(spl([(-.0800,.821,.014),(-.0800,.842,.007),(-.0750,.864,-.003),(-.0640,.884,-.010),(-.0500,.898,-.022)],60),[.0022,.0019,.0015,.0009])
R['mas']=(spl([(-.0655,.7455,.0135),(-.0735,.762,.021),(-.0790,.775,.034),(-.0800,.766,.042),(-.0785,.750,.043),(-.0740,.734,.039)],60),[.0022,.0021,.0019,.0016,.0010])
R['ms2']=(spl([(-.0800,.768,.0405),(-.0785,.768,.052),(-.0760,.760,.058)],30),[.0015,.0008]);R['ms3']=(spl([(-.0795,.758,.0432),(-.0775,.750,.034),(-.0750,.740,.030)],30),[.0014,.0007])
R['fac']=(spl([(-.037,.7045,.0235),(-.050,.706,.040),(-.0600,.713,.0565),(-.0560,.731,.070),(-.0440,.752,.088),(-.030,.772,.104)],60),[.0024,.0021,.0018,.0008])
for k in('max','m1','m2','m3','m4','m5','mca','thy'):R.pop(k,None)
ORD=['cca','ica','fac','oph','eca','stf','stp','mas','ms2','ms3'];DEEP=('cca','ica','oph')
nerve=tube(spl([(-.0345,.8100,.0735),(-.0300,.8095,.062),(-.0230,.8085,.047),(-.0150,.8060,.030),(-.0060,.8030,.016)],40),[.0022,.0021,.0021,.0021])
def reg(k,m):
    if not isinstance(m,list):m=[(k,m)]
    for _,q in m:q.fix_normals() if len(m)==1 else None
    O._C[k]=m
if __name__=='__main__':
    for k,m in(('mand',mand),('low',low),('upp',upp),('maxl',maxl),('arch',arch),('temp',temp)):O._C[k]=[(k,m)]
    E=[]
    for n,m in O._load('eye'):
        if re.search('(?i)sclera_|cornea_|iris_|pupil_',n):q=m.copy();q.vertices=np.asarray(m.vertices)*[-1,1,1];q.faces=np.asarray(m.faces)[:,::-1];E.append((n,q))
    O._C['eyeR']=E;O._C['nv']=[('nv',nerve)];O._C['art']=[(k,tube(*R[k])) for k in ORD if k not in DEEP];O._C['deep']=[(k,tube(*R[k])) for k in ORD if k in DEEP]
    g=shp('old');shell=lambda v,n:g(hijab(v,n),n)+OFF
    out={}
    for c,s in(('wide',1),('near',2)):
        kw=dict(w=300*s,h=520*s,ext=.46,cen=(0,.775,.012),yaw=90,pitch=0);D={}
        def go(nm,L,**k):
            d=sprite(L,**{**kw,'aon':12,'aol':.012,'edge':.0016*(1 if s==2 else 1.4),**k});D[nm]=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int16),z=np.where(d['m'],-d['P'][...,0],-9).astype(np.float32),names=d['names']);print(c,nm,round(time.time()-t0,1),flush=True);D['pix']=d['pix'];D['s']=d['view']['s']
        geope.TUc=UN;go('shell',[('skinf','.',S1,'skin'),('hijab','.',CB,'x'),(geope.D+"tunic.glb",'.',PLM,'skin',drape)],deform=shell,aon=5);go('brain',[('brain','_L$|chiasm','brain','brain')]);go('eye',[('eyeR','.','sclera','smooth'),('nv','.','nerve','smooth')])
        go('face',[('maxl','.',BN,'bone'),('upp','.','sclera','smooth')])
        go('arch',[('arch','.',BN,'bone')]);go('temp',[('temp','.',MUS,'x')])
        for i,a in enumerate((0,4.5,9)):
            f=lambda v,n:rot(v,a);O._C['mass']=[('mass',mass(.0016*(1-i/2)))]
            go('mand%d'%i,[('mand','.',BN,'bone'),('low','.','sclera','smooth')],deform=f);go('mass%d'%i,[('mass','.',MUS,'x')],deform=lambda v,n:rot(v,a,np.clip((.787-v[:,1])/.05,0,1)))
        go('art',[('art','.','artery','smooth')]);go('deep',[('deep','.','artery','smooth')])
        P=D.pop('pix');D['px']={k:np.stack(P(R[k][0]),-1) for k in ORD};D['rad']={k:np.interp(np.linspace(0,1,len(R[k][0])),np.linspace(0,1,len(R[k][1])),R[k][1])*D['s'] for k in ORD};D['pt']={k:tuple(map(float,P(np.array(q)))) for k,q in dict(eye=(-.0365,.810,.083),mass=(-.07,.752,.045),temple=(-.078,.840,.030),ear=(-.08,.79,.008),nerve=(-.03,.8095,.062),fork=(-.031,.70,.0195)).items()};out[c]=D
    pickle.dump(out,open(A_+'map.pkl','wb'),4)
