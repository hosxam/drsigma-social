"""the wire: left motor strip -> crosses at the brainstem -> spine -> right thigh. brain close, long strip, whole body, MRI slices"""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepybreath','/home/claude/px']
from hbase import *
sys.path.insert(0,'/home/claude/px/vid/pe')
import organ,col as K
_o=os.getcwd()
g0=dict(globals())
exec("from geochest import *")
from hbase import *
from scipy.interpolate import CubicSpline
import geo as G
OUT='/home/claude/px/vid/sleepybreath/a/';TT='/home/claude/px/vid/sleepybreath/t/'
def spl(p,n=300):
    p=np.array(p,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.5)];q=CubicSpline(d,p)(np.linspace(0,d[-1],n*4));d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];x=np.linspace(0,d[-1],n);return np.stack([np.interp(x,d,q[:,i]) for i in range(3)],1)
CORD=[(.010,.897,-.026),(.014,.880,-.020),(.019,.857,-.008),(.018,.835,.001),(.012,.815,.004),(.007,.795,.006),(.003,.774,.001),(-.004,.752,-.006),(-.007,.73,-.008),(-.006,.70,-.010),(-.007,.66,-.013),(-.009,.60,-.038),(-.012,.53,-.068),(-.008,.45,-.077),(-.003,.38,-.070),(-.003,.30,-.064)]
FEM=[(-.006,.225,-.055),(-.030,.19,-.030),(-.052,.140,-.004),(-.070,.085,.020),(-.088,.03,.044),(-.110,-.04,.052),(-.124,-.11,.060),(-.130,-.17,.068)]
SCI=[(-.004,.215,-.058),(-.016,.165,-.052),(-.034,.125,-.046),(-.052,.085,-.060),(-.072,.040,-.078),(-.092,-.02,-.074),(-.108,-.12,-.062),(-.120,-.20,-.060)]
W1=spl(CORD+FEM,600);W2=spl(CORD+SCI,600)
MI=np.array([-1.,1,1])
BR='^(?!.*(atrium|ventricle)).*'
def tub(P,a,b,n=14):r=np.linspace(a,b,len(P));return tube(P,r,r,n)
def belly(p,r):
    P=spl(p,60);u=np.linspace(0,1,60);R=np.interp(u,np.linspace(0,1,len(r)),r);R=gaussian_filter(R,2.5);return tube(P,R,R*.8,22)
Q3=[belly([(-.088,.05,.030),(-.105,-.03,.052),(-.125,-.15,.060),(-.14,-.27,.052),(-.150,-.350,.042)],[.007,.022,.031,.022,.007]),belly([(-.132,.0,.004),(-.158,-.08,.020),(-.176,-.19,.028),(-.177,-.29,.028),(-.163,-.365,.032)],[.007,.028,.034,.026,.007]),belly([(-.100,-.08,.015),(-.103,-.18,.036),(-.108,-.28,.040),(-.118,-.345,.038),(-.138,-.388,.036)],[.007,.021,.029,.026,.007])]
_lv=sorted([(np.asarray(m.vertices)[:,1].mean(),n,m) for n,m in organ._C['cage'] if 'vert' in n or 'disc' in n],key=lambda q:q[0])[:2]
print([(round(float(a),3),n) for a,n,_ in _lv]);_dy=_lv[0][0]-sorted([np.asarray(m.vertices)[:,1].mean() for n,m in organ._C['cage'] if _lv[0][1][:4]==n[:4]])[1]
for a,n,m in _lv:organ._C['cage'].append((n+'x',trimesh.Trimesh(np.asarray(m.vertices)+[0,_dy*.98,.004],m.faces,process=False)))
mirm=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*MI,np.asarray(m.faces)[:,::-1],process=False)
HAM=[belly([(-.070,-.01,-.055),(-.10,-.10,-.072),(-.12,-.22,-.076),(-.135,-.33,-.064),(-.140,-.40,-.05)],[.012,.030,.034,.024,.008]),belly([(-.055,.11,-.080),(-.085,.04,-.088),(-.115,-.03,-.070),(-.135,-.09,-.030)],[.014,.042,.040,.011])]
KN=[(n,m) for n,m in organ._load('knee') if len(m.faces)>800 or 'patella_L' in n]
organ._C['knb']=KN+[(n+'m',mirm(m)) for n,m in KN];organ._C['mus']=[('mus%d'%i,m) for i,m in enumerate(Q3)]
organ._C['w1']=[('w1',tub(W1,.0062,.0052))];organ._C['w2']=[('w2',tub(W2,.0060,.0050))]
def pk(d):zz=np.where(d['m'],((d['P']-d['view']['c'])@d['view']['R'].T)[...,2],-9);return dict(im=d['im'],m=d['m'],z=zz.astype(np.float32),P=d['P'],pid=d['pid'],names=d['names'])
STD=dict(sc=1.,sx=1.,root=(0,0,0),rroot=(0,0,0),shL=(0,0,-6),shR=(0,0,6),elL=(-8,0,0),elR=(-8,0,0),twL=0.,twR=0.)
def lady1(P,wh=1.):
    """her, dressed: tunic, trousers, socks, scarf"""
    R=[pose('f_skin',P,K.SKW,'skin','fskin'),pose('f_hijab',P,K.HIJ,'cloth','hijab'),armcut('h_skinc',P,K.SKW,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,K.TUN,'cloth',lambda c:c[:,1]>-9),bibm(P,K.HIJ,'bib')]
    m=RAW['tunl'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,K.TUN,'cloth','top'));R.append(pose('h_trou',P,K.NAV,'cloth','trou'));R.append(pose('h_boot',P,K.SOCK,'x','sock'));return R
def _tunl():
    """loose tunic to mid thigh as a loft, no body contour"""
    ys=np.linspace(.615,-.15,80);th=np.linspace(0,2*np.pi,96,endpoint=False);R_=[]
    for y in ys:
        rx=np.interp(y,[-.15,-.1,0,.12,.25,.40,.50,.56,.615],[.276,.272,.256,.234,.202,.188,.180,.150,.075]);rz=np.interp(y,[-.15,-.1,0,.12,.25,.40,.5,.56,.615],[.198,.198,.196,.184,.158,.148,.134,.100,.062]);lo=ss_(np.array(y),.35,-.2);f=(.008*np.sin(th*9+y*5)+.005*np.sin(th*16-y*7))*lo
        R_.append(np.stack([(rx+f)*np.sin(th),np.full(96,y),(rz+f)*np.cos(th)-.012],1))
    return loft(R_)
def _yoke():
    m=RAW['b_tee'];k=m.triangles_center[:,1]>.47;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.006,m.faces[k],process=False);q.remove_unreferenced_vertices();return q
RAW['tunl']=cat(_tunl(),_yoke())
def hd(v,n=''):
    """seat the brain (and the wire inside it) well under the scarf"""
    v=np.asarray(v,float).copy();k=np.clip((v[:,1]-.735)/.03,0,1);c=np.array([0,.74,-.008]);return v*(1-k[:,None])+((v-c)*np.array([.96,.86,.93])+c)*k[:,None]
def glass(cam,w,h):
    """clothed outline as glass: rim + mask"""
    d=G.render(lady1(STD),cam,w=w,h=h,aon=1,edge=.03);z=np.where(d['m'],d['z'],0);z[~d['m']]=z[d['m']].min();gy,gx=np.gradient(gaussian_filter(z,1.2)*cam['ppm']);return np.clip(np.hypot(gx,gy)/2.4,0,1).astype(np.float32)*d['m'],d['m'],d['v'].astype(np.float32)
def bake(w,h,ppm,cen,ao_):
    L=dict(w=w,h=h,ext=h/ppm,cen=cen,yaw=0,pitch=0,deform=lambda v,n:hd(v) if n.startswith('Allen') or n in('w1','w2') or 'optic' in n else np.asarray(v,float));o={};cam=camera(0,0,ppm,cen);o['rim'],o['sm'],o['sv']=glass(cam,w,h)
    o['bone']=pk(sprite([('pelvis','(?i)compact|sacrum|coccyx',K.BONEP,'bone'),('cage','vert',K.BONEP,'bone'),('cage','disc','cart','cartilage'),('knb','.',K.BONEP,'bone')],aon=ao_,aol=.04,**L))
    o['brain']=pk(sprite([('brain',BR,'brain','brain')],aon=ao_,aol=.02,edge=.0035,**L));o['mus']=pk(sprite([('mus','.',K.MUSP,'x')],aon=ao_,aol=.03,edge=.012,**L))
    q=o['mus'];x,y=q['P'][...,0],q['P'][...,1];s=np.sin((x+.16*y+.012*np.sin(y*22))*1500*min(1,ppm/500))*.5+.5;k=q['m']&(s<.34);q['im'][k]=(q['im'][k]*.70).astype(np.uint8);k=q['m']&(s>.86);q['im'][k]=np.clip(q['im'][k]*1.16+8,0,255).astype(np.uint8)
    for k in('w1','w2'):o[k]=pk(sprite([(k,'.',K.GOLDP if k=='w1' else K.AQUA,'tube')],aon=ao_,edge=.02,**L))
    px=lambda P:np.stack([(P[:,0]-cen[0])*ppm+w/2,h/2-(P[:,1]-cen[1])*ppm],1);o['p1']=px(hd(W1));o['p2']=px(hd(W2))
    for k in('bone','brain','mus','w1','w2'):
        for j in('P','pid','names'):o[k].pop(j)
    return o
def comp(o):
    h,w=o['sm'].shape;im=np.zeros((h,w,3))+np.array([34,8,30]);im[o['sm']]=im[o['sm']]*.6+np.array([20,60,70])*.6;k=o['bone']['m'];im[k]=o['bone']['im'][k]*.75
    for q in('brain','mus','w1'):k=o[q]['m'];im[k]=o[q]['im'][k]
    r=o['rim'][...,None];im=im*(1-.75*r)+np.array([150,240,220])*.75*r;return im.clip(0,255).astype(np.uint8)
def brainbig(ao_):
    """brain from in front and above, the leg part of the strip near the midline"""
    o={}
    for n,(yaw,pit,cen,ppm) in dict(top=(-24,26,(-.002,.838,0),1500),side=(-68,8,(.0,.832,-.002),1420)).items():
        d=sprite([('brain',BR,'brain','brain')],300,520,ext=520/ppm,cen=cen,yaw=yaw,pitch=pit,aon=ao_,aol=.022,edge=.0028);f=lambda P:np.stack(d['pix'](P),1);o[n]=dict(im=d['im'],m=d['m'],w=f(W1),w2=f(W2),z=((W1-np.array(cen))@d['view']['R'].T)[:,2]);print(n,o[n]['w'][0],flush=True)
    return o
# ---------------------------------------------------------------- MRI: the real meshes cut in the midline and across
def mri():
    S=1500.;H0,W0=300,270;yy,xx=np.mgrid[0:H0,0:W0]
    from scipy.ndimage import distance_transform_edt as edt
    def cut(meshes,o,n,fx,fy,S,cx,cy,hh=H0,ww=W0):
        m=np.zeros((hh,ww),np.uint8)
        for g in meshes:
            s=g.section(plane_origin=o,plane_normal=n)
            if s is None:continue
            k=np.zeros((hh,ww),np.uint8)
            for p in s.discrete:q=np.stack([(p[:,fx]*(1 if fx==0 else 1)-cx)*S+ww/2,hh/2-(p[:,fy]-cy)*S],1);kk=np.zeros_like(k);cv2.fillPoly(kk,[np.round(q*16).astype(np.int32)],1,shift=4);k^=kk
            m|=k
        return m>0
    B=organ._load('brain');sel=lambda rx:[g for n,g in B if re.search(rx,n)];allb=sel(BR);wh=sel('white|callosum|peduncle|pons|medulla|midbrain|tegment|fornix|commissure');ve=sel('ventricle|aqueduct');ve=[g for n,g in B if re.search('ventricle|aqueduct',n) and 'atrium' not in n]
    skm=[SKN];cd=[g for _,g in organ._load('cord')];vt=[g for n,g in organ._C['cage'] if 'vert' in n];r=np.random.default_rng(4)
    pal=hx('05070b 10141a 1c222a 2a323c 3a4450 4c5866 62707e 7c8a98 9aa8b4 bac6d0 dae4ea fbffff')
    def rend(a,w,v,skin,cord,vert,hh,ww,sc):
        n1=gaussian_filter(r.standard_normal((hh,ww)),.8);n1/=n1.std();e=edt(skin);nb=cv2.dilate(a.astype(np.uint8),np.ones((3,3)))>0;V=np.zeros((hh,ww));V[skin]=.30+.05*n1[skin];V[skin&(e<sc*.0048)]=.80+.05*n1[skin&(e<sc*.0048)]
        hb=cv2.morphologyEx(np.pad(a.astype(np.uint8),40),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(41,41)))[40:-40,40:-40]>0;di=edt(~hb);sk=(di<sc*.0085)&skin&(e>=sc*.0048);V[sk&~hb]=.12;V[(di>=sc*.0085)&(di<sc*.011)&skin&(e>=sc*.0048)]=.55;V[hb]=.10+.02*n1[hb];V[a]=.46+.035*n1[a];V[w&a]=.74+.03*n1[w&a];V[v]=.07
        if vert is not None:V[vert]=.52+.05*n1[vert];V[cord]=.70+.03*n1[cord]
        b=np.tile(B8,(hh//8+1,ww//8+1))[:hh,:ww];return pal[np.clip(np.floor(np.clip(V,0,.999)*12+b*.8),0,11).astype(int)].astype(np.uint8)
    def ax(y,S2,hh,ww,cz=-.002):
        q=lambda ms:cut(ms,[0,y,0],[0,1,0],0,2,S2,0,cz,hh,ww);a=q(allb);hl=cv2.morphologyEx(np.pad(a.astype(np.uint8),80),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(121,121)))[80:-80,80:-80]>0
        skin=edt(~hl)<S2*.0165;z=np.zeros((hh,ww),bool);return rend(a,q(wh),q(ve),skin,z,None,hh,ww,S2)
    return dict(big=ax(.848,1080.,214,180),tiles=[ax(y,340.,68,58) for y in(.876,.862,.834)])
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;t0=time.time()
    if 'mri' in A:o=mri();pickle.dump(o,open(OUT+'mri.pkl','wb'));t=np.concatenate(o['tiles'],1);cv2.imwrite(TT+'mri.png',np.concatenate([o['big'],np.pad(t,((0,0),(0,6),(0,0)))],0)[...,::-1]);print('mri',time.time()-t0,flush=True)
    if 'brain' in A:
        o=brainbig(4 if q else 14);pickle.dump(o,open(OUT+'brain.pkl','wb'));z=[]
        for d in o.values():a=d['im'].copy();a[~d['m']]=(40,10,34);cv2.polylines(a,[d['w'].astype(np.int32)],False,(255,210,60),2);cv2.circle(a,tuple(d['w'][0].astype(int)),6,(255,255,255),1);z.append(a)
        cv2.imwrite(TT+'brain.png',np.concatenate(z,1)[...,::-1]);print('brain',time.time()-t0,flush=True)
    if 'whole' in A:o=bake(300,520,268,(.0,-.005,0),4 if q else 10);pickle.dump(o,open(OUT+'whole.pkl','wb'));cv2.imwrite(TT+'whole.png',cv2.resize(comp(o),None,fx=2,fy=2,interpolation=0)[...,::-1]);print('whole',time.time()-t0,flush=True)
    if 'strip' in A:
        o=bake(320,1200,800,(-.055,.200,0),4 if q else 10);pickle.dump(o,open(OUT+'strip.pkl','wb'));a=comp(o);cv2.imwrite(TT+'strip.png',np.concatenate([a[:600],a[600:]],1)[...,::-1]);print('strip',time.time()-t0,flush=True)
