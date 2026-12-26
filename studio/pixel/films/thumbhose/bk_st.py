import sys,os;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
import room,body
from world import *
import world
from scipy.optimize import minimize
OUT='/home/claude/px/vid/thumbhose/a/';T_='/home/claude/px/vid/thumbhose/t/'
def pal(n,s):P2[n][:]=hx(s)
pal('wall','2e1404 4e2608 70390e 925016 b06a20 c8842e da9e46 e8b864 f2ce8a f9e2b4 fef4de');pal('shirt','0a1230 142250 22366e 344e8c 4a68a6 6484bc 82a0ce a2bcde c4d6ec e0eaf6 f8fbfe');pal('trou','14161c 22252e 323742 454b58 5a616f 727a88 8c94a2 a8afba c4cad2 dee2e6 f6f8fa');pal('walnut','0a1410 14261e 1e3a2e 2a5040 386852 4a8066 60987c 7cb096 9cc6b0 c0dccc e4f2ea')
HAIRS[:]=hx('2c2c36 4a4a56 6a6a78 888896 a4a4b0 bcbcc8 d0d0da e0e0e8 eeeef2 f8f8fa ffffff');SKM[:]=hx('2e120e 54241a 7e3e2a a45c3e c07a54 d6966e e6b088 f2c8a2 fadcc0 feecd8 fffaf2')
# stripes woven into the shirt
m=O._C['h_shirt'][0][1];c=m.triangles_center;k=np.abs((c[:,0]/.034)%1-.5)<.16;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.0012,m.faces[k],process=False);q.remove_unreferenced_vertices();O._C['h_strp']=[('h_strp',q)]
HIM.append(('h_strp','.',hx('060a20 0c1436 14204c 1e3064 2a427c 3a5694 4e6caa 6884bc 88a0ce acbee0 d0dcf0'),'bone'))
import inspect
src=inspect.getsource(room.paint).replace("np.clip(im[k]*np.array([.26,.22,.24])+np.array([8,5,6]),0,255)","np.clip(im[k]@np.array([.3,.59,.11])[:,None]*np.array([.80,.80,.86])+np.array([84,84,94])+70*(r.random(int(k.sum()))[:,None]-.5),0,255)").replace("def paint(","def paint_w(");exec(src,room.__dict__);world.paint=room.paint_w
O._C['h_boot2']=O._C['h_boot'];HIM[:]=[('h_boot2',)+tuple(q[1:]) if q[0]=='h_boot' else q for q in HIM];HIM[:]=[(q[0],q[1],hx('0a0a16 16162a 24243e 343454 48486c 5e5e84 78789c 9494b4 b2b2cc d0d0e0 f0f0f8'),q[3]) if q[0]=='h_boot2' else q for q in HIM]
t0=time.time()
v=np.asarray(O._C['h_skinc'][0][1].vertices)
def rail(x):return FL+(x-SX)/TR*RI+.95
def hold(P,x):
    """left palm on the rail at world x"""
    k_=isarm(v)&(v[:,0]>0)&(v[:,1]<.09);c=v[k_].mean(0);n0=np.array([0,0,1.]);Q=np.array([c+n0*.03,c+n0*.06]);tg=np.array([x,rail(x)+.045,ZW+.09])
    def e(a):
        R=dict(P);R['shL']=a[:3];R['elL']=a[3:6];R['twL']=a[6];o=poser(R)(Q,'h_skinc');u=(o[1]-o[0])/.03;return 90*((o[0]-tg)**2).sum()+.2*((u-np.array([0,-1,0]))**2).sum()+3e-5*(max(0,abs(a[1])-35)**2+max(0,a[3]+5)**2+max(0,abs(a[5])-30)**2)
    b=None
    for d in range(4):
        r=np.random.default_rng(d);z=minimize(e,np.array([-40,0,-10,-40,0,0,60.])+r.normal(0,14,7)*(d>0),method='Powell',options=dict(maxiter=4000));b=z if b is None or z.fun<b.fun else b
    print('rail',b.fun,b.x.round(1));R=dict(P);R['shL']=tuple(b.x[:3]);R['elL']=tuple(b.x[3:6]);R['twL']=float(b.x[6]);return R
def cam(p,ext=2.05):return dict(CSW,ext=ext,yaw=-34,pitch=7,cen=(SX+(p+.55)*TR,FL+(p+1)*RI+.93,-.42))
P1=1.42;B0=climb(P1);B0['waist']=np.array([24,0,0]);B0['neck']=np.array([6,0,0]);B1=hold(B0,B0['root'][0]+.30)
def chestshot(k,aon):
    ST=dict(shL=(0,0,-12),shR=(0,0,12));L=[q for q in HIM if q[0] not in('h_strp','h_coll')]
    d=sprite(L,deform=world.chest(ST,k),w=300,h=520,ext=.60,cen=(-.004,.47,0.),yaw=0,pitch=2,aol=.10,aon=aon);im=d['im'];nm=np.array(d['names']+['']);x,y=d['P'][...,0],d['P'][...,1];sh=nm[d['pid']]=='h_shirt';n=vn(d['P'].astype(float),26,4)
    xx=x+.0022*n;q=sh&(np.abs((xx/.031)%1-.5)<.13)&(np.abs(x)>.02);im[q]=np.clip(im[q]*np.array([.52,.50,.66])+np.array([4,6,22]),0,255).astype(np.uint8);q=sh&(np.abs((xx/.031)%1-.5)<.02)&(np.abs(x)>.02);im[q]=np.clip(im[q]*.9+34,0,255).astype(np.uint8)
    q=sh&(np.abs(np.abs(x)-.0185)<.0011);im[q]=(im[q]*.45).astype(np.uint8);q=sh&(np.abs(np.abs(x)-.0160)<.0006);im[q]=np.clip(im[q]*1.18+14,0,255).astype(np.uint8)
    return dict(im=im,m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=d['view'])
def tired(a,chest=0.,faint=0.):
    P=dict(B1);w=3*np.cos(a);P['waist']=np.array([26+w+10*faint,0,6*faint]);P['neck']=np.array([10+w+20*faint,0,8*faint]);P['shR']=(-8,0,14);P['elR']=(-20,0,0);P['twR']=85.
    if chest:
        for k in('shR','elR','twR'):P[k]=np.array(world.KLA[k],float)
    return P
stairs(-11,12,True);o={}
def sv(k,l):o[k]=l;print(k,len(l),round(time.time()-t0),flush=True)
bd=dict(beard=True)
if 'q' in sys.argv:l=[shot(climb(.3),cam(.3),STL,open=.9,aon=6,**bd),shot(tired(0),cam(P1),STL,open=.4,mouth=.8,brow=1.,aon=6,**bd),shot(tired(0,1.),cam(P1),STL,open=.3,mouth=.3,brow=1.,aon=6,**bd),shot(tired(0,0,1.),cam(P1),STL,open=.05,mouth=.3,brow=1.,aon=6,**bd)];print(time.time()-t0)
else:
    sv('climb',[shot(climb(2*i/16),cam(2*i/16),STL,open=.9,**bd) for i in range(16)])
    f=climb(P1)
    sv('slow',[shot(mix(f,tired(0),ss_(i/5,0,1)),cam(P1),STL,open=.8-.4*i/5,mouth=.14*i,brow=i/5,**bd) for i in range(6)])
    sv('tired',[shot(tired(2*np.pi*i/6),cam(P1),STL,k=.5+.5*np.cos(2*np.pi*i/6),open=.4,mouth=.6+.3*np.cos(2*np.pi*i/6),brow=1.,**bd) for i in range(6)])
    sv('pain',[shot(mix(tired(0),tired(0,1.),ss_(i/4,0,1)),cam(P1),STL,open=.3,mouth=.35,brow=1.,**bd) for i in range(5)]+[shot(tired(np.pi*i/2,1.),cam(P1),STL,open=.25,mouth=.35,brow=1.,**bd) for i in(1,2)])
    sv('faint',[shot(tired(0,0.,i/6),cam(P1),STL,open=max(0,.4-.4*i/4),mouth=.3,brow=.6,**bd) for i in range(7)])
    pickle.dump({k:[dict(im=d['im'],m=d['m'],pts=d['pts']) for d in v_] for k,v_ in o.items()},open(OUT+'climb.pkl','wb'));l=[o['climb'][5],o['slow'][3],o['tired'][0],o['pain'][4],o['faint'][6]]
    # chest close-up, front, standing still, breathing
    C=[chestshot(.5-.5*np.cos(2*np.pi*i/6),20) for i in range(6)]
    pickle.dump(C,open(OUT+'chest.pkl','wb'));a=C[0]['im'].copy();a[~C[0]['m']]=(40,60,50);l.append(dict(im=a))
if 'q' in sys.argv:
    d=chestshot(0,8);a=d['im'].copy();a[~d['m']]=(40,60,50);l.append(dict(im=a))
cv2.imwrite(T_+'climb.png',np.concatenate([d['im'] for d in l],1)[...,::-1])
