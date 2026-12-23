from sp3 import *
import time
A_=D+'a/';t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0),flush=True)
POSTM=st(age=(.08,.10,.18,.55,.15),bul=(0,0,0,5.0,0));TEACH=st(age=(.05,.08,.10,.18,.55),bul=(0,0,0,0,5.0));RUNN=st(age=(.10,.10,.12,1.,.2),bul=(0,0,0,1.0,0));PATI=st(age=(.12,.15,.25,.62,.25),bul=(0,0,0,4.3,0))
def flat(S,cy,cz,ext,w,h,wide):
    y,z,px=grid(cy,cz,ext,w,h);L,v,I=section(S,y,z,px,wide=wide);q=[((h/2-(f['c'][0]-cy)/px),(w/2-(f['c'][1]-cz)/px)) for f in I['Q']];return y,z,L,v,I,[(b,a) for a,b in q],px
B_={}
def film():
    y,z,L,v,I,q,px=flat(dict(PATI,bul=(0,0,0,5.6,0),age=(.1,.12,.2,.8,.2)),.195,-.032,.232,222,330,True);n=st();o=dict(im=mri(L,v,I,PATI,y,z),q=q,px=px);dump('film',o)
def bodies():
    o={}
    for k,S in dict(post=POSTM,her=TEACH,run=RUNN,pat=PATI).items():
        y,z,L,v,I,q,px=flat(S,.20,.008,.52,300,520,False);o[k]=dict(im=paint(L,v,I,S,y,z),L=L,q=q,px=px)
        y,z,L,v,I,q,px=flat(S,I['Q'][0 if k=='her' else 1]['c'][0],I['Q'][0 if k=='her' else 1]['c'][1]-.006,.056,120,120,False);o[k+'_l']=dict(im=paint(L,v,I,S,y,z))
    dump('sect',o)
HV_=dict(cen=(-.004,.176,-.0135),ext=.112,yaw=-66)
def strip(d):return dict(im=d['im'],m=d['m'],Q=d['Q'],lab=d['lab'])
def age():
    o=[]
    for i in range(17):
        a=min(1,i/6);f=np.clip((i-6)/5,0,1);b=np.clip((i-11)/5,0,1);S=st(age=(0,0,.10*a,a,.10*a),bul=(0,0,0,.2*a+.5*f+3.3*b,0));S['fl']=(0,0,.05*f,f,.05*f);o.append(strip(shot(S,**HV_)))
    dump('age',o)
def squash():dump('squash',[strip(shot(st(sq=q),**HV_)) for q in(-.06,.0,.08,.16,.24)])
def blad(k):
    ms=[m for n,m in load('hra/bladder.glb') if 'base' in n or 'dome' in n or 'trigone' in n or 'neck' in n or 'orifice' in n];m=trimesh.util.concatenate(ms);c=np.array([-.004,.012,-.004]);v=(np.asarray(m.vertices)-c)*np.array([1+(k-1)*.6,1+(k-1)*1.75,1+(k-1)*.28])+c;reg('b_l',trimesh.Trimesh(v,m.faces,process=False));return ('b_l','.','uterus','wet')
def tubes():
    o=[];r=np.random.default_rng(2)
    def tb(P,r_):
        from scipy.interpolate import CubicSpline as CS;P=np.array(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];c=CS(d,P)(np.linspace(0,d[-1],26));return trimesh.util.concatenate([trimesh.creation.cylinder(radius=r_,segment=[a,b],sections=8) for a,b in zip(c[:-1],c[1:])])
    PS=[[(-.006,.100,-.066),(-.010,.078,-.060),(-.012,.055,-.038),(-.010,.040,-.014)],[(-.006,.084,-.079),(-.012,.062,-.066),(-.014,.042,-.042),(-.012,.030,-.013)],[(-.006,.070,-.087),(-.012,.045,-.074),(-.014,.026,-.046),(-.010,.018,-.010)]]
    reg('n_v',trimesh.util.concatenate([tb(p,.0022) for p in PS]));return ('n_v','.','nerve','smooth')
def cauda():
    H=dict(cen=(-.004,.168,-.026),ext=.125,yaw=-74);dump('cauda',[strip(shot(st(age=(0,.05,.1,.35,.15),her=(0,0,0,h,0)),**H)) for h in np.linspace(.0,12.6,9)])
def pelv():
    H=dict(cen=(-.02,.125,-.022),ext=.345,yaw=-74,pel=True,aon=14);nv=tubes();S=st(age=(0,.05,.1,.35,.15),her=(0,0,0,12.6,0));o=[]
    for k in np.linspace(1.05,2.0,6):
        d=shot(S,extra=[nv,blad(k)],**H);v=d['view'];pr=lambda q:tuple(float(a) for a in ((np.array(q)-v['c'])@v['R'].T)[:2]*v['s']*np.array([1,-1])+np.array([150,260]));e=strip(d);e['nv']=[[pr(p) for p in P] for P in ([(-.006,.100,-.066),(-.010,.078,-.060),(-.012,.055,-.038),(-.010,.040,-.014)],[(-.006,.084,-.079),(-.012,.062,-.066),(-.014,.042,-.042),(-.012,.030,-.013)],[(-.006,.070,-.087),(-.012,.045,-.074),(-.014,.026,-.046),(-.010,.018,-.010)])];V,Q=build(S);C=canal(V);e['can']=[pr((X0,*c)) for c in C[::6]];e['bl']=pr((-.004,.012+.016*(1+(k-1)*1.75),.022));o.append(e)
    dump('pelv',o)
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
