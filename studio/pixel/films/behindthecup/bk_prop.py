"""cup alone, plain steel ashtray, a small cigarette lying down, lungs with windpipe, the open car"""
import sys
if 'car' in sys.argv:
    sys.path.insert(0,'/home/claude/px/vid/behindthecup')
    from man import *
    lat=lambda c,r,w,n=40:cyl((c[0],c[1],c[2]-w/2),(c[0],c[1],c[2]+w/2),r,n)
    MNT=hx('04201c 083830 0e5446 167460 24967a 40b494 6accac 98dfc4 c4eedc e6faf0 ffffff');CH=C_['slate'];CR=C_['cream'];RED_=hx('24040a 460812 700e1a 9c1622 c4242c de4238 f06a54 f89a80 fcc4b0 fee4d8 ffffff');BL=hx('040408 08080e 0e0e16 16161e 20202a 2c2c36 3a3a46 4a4a56 5e5e6a 767682 9a9aa4')
    def body(z0,z1,far=False):
        # side outline of an open car, nose to the right
        P=[(-1.62,.16),(-1.68,.34),(-1.66,.60),(-1.50,.70),(-1.18,.72),(-1.10,.64),(.42,.62),(.52,.74),(.80,.75),(1.30,.68),(1.60,.56),(1.70,.38),(1.66,.18)]
        xs=np.unique(np.r_[np.linspace(-1.70,1.70,260),-1.02+.36*np.cos(np.linspace(0,np.pi,50)),1.04+.36*np.cos(np.linspace(0,np.pi,50))])
        top=np.interp(xs,[-1.70,-1.66,-1.50,-1.18,-1.08,.40,.52,.80,1.30,1.60,1.68,1.70],[.42,.60,.71,.73,.65,.63,.74,.76,.69,.58,.44,.36]);bot=np.interp(xs,[-1.70,-1.60,1.60,1.70],[.24,.15,.15,.24])
        for c in(-1.02,1.04):k=np.abs(xs-c)<.36;bot=np.where(k,np.maximum(bot,.14+np.sqrt(np.clip(.36**2-(xs-c)**2,0,1))),bot)
        n=len(xs);V=np.concatenate([np.stack([xs,y,np.full(n,z)],1) for z in(z1,z0) for y in(top,bot)]);F=[]
        for i in range(n-1):
            t1,b1,t0,b0=i,n+i,2*n+i,3*n+i;F+=[(b1,b1+1,t1+1),(b1,t1+1,t1),(b0,t0+1,b0+1),(b0,t0,t0+1),(t1,t1+1,t0+1),(t1,t0+1,t0),(b1,b0+1,b1+1),(b1,b0,b0+1)]
        for i in(0,n-1):F+=[(i,n+i,3*n+i),(i,3*n+i,2*n+i)]
        return flat(trimesh.Trimesh(V,np.array(F),process=False))
    def wheel(x,z):return [(lat((x,.14,z),.29,.20),None,BL,'gloss','tyre'),(lat((x,.14,z+.03),.17,.18),None,CR,'gloss','hub'),(cat(*[cyl((x+.05*np.cos(a),.14+.05*np.sin(a),z+.125),(x+.15*np.cos(a),.14+.15*np.sin(a),z+.125),.018,8) for a in np.arange(5)*2*np.pi/5]),None,CH,'gloss','spk')]
    NEAR=[(body(.52,.60),None,MNT,'gloss','side'),(cat(rbox(-1.45,-.42,.40,.43,.60,.615,.004,2),rbox(-.36,.36,.40,.43,.60,.615,.004,2)),None,CR,'x','trim'),(rbox(-.02,.12,.53,.555,.60,.63,.008,2),None,CR,'gloss','hdl'),(cat(rbox(1.60,1.78,.12,.24,-.5,.62,.03,3),rbox(-1.76,-1.60,.12,.24,-.5,.62,.03,3)),None,CR,'gloss','bump'),(ball((1.62,.46,.50),(.09,.09,.10)),None,hx('a06018 e09830 ffcc60 ffe89c fff8dc ffffff'),'gloss','lamp'),(cat(BX(-.40,-.385,.22,.62,.60,.606),BX(.40,.415,.22,.62,.60,.606)),None,MNT[:3],'x','gap')]+wheel(-1.02,.50)+wheel(1.04,.50)
    FAR=[(body(-.52,-.44),None,MNT,'gloss','side'),(rbox(-1.5,.5,.18,.30,-.44,.52,.02,2),None,CH,'x','floor'),(cat(rbox(-1.16,-1.02,.30,1.02,-.42,.50,.05,4),rbox(-1.05,-.55,.30,.46,-.42,.50,.05,4)),None,RED_,'cloth','seatb'),(cat(rbox(-.42,-.30,.30,1.00,-.42,.50,.05,4),rbox(-.32,.14,.30,.46,-.42,.50,.05,4)),None,RED_,'cloth','seatf'),(cat(rbox(.42,1.62,.60,.74,-.44,.52,.05,4),rbox(-1.62,-1.18,.58,.70,-.44,.52,.05,4)),None,MNT,'gloss','hood')]+[(rbox(1.46,1.62,.16,.62,-.46,.52,.03,3),None,MNT,'gloss','nose'),(cat(*[rbox(1.615,1.635,.26,.50,z,z+.05,.005,2) for z in np.arange(-.30,.36,.10)]),None,CR,'x','gril'),(cat(rbox(-1.46,-.56,.10,.56,-.40,.42,.02,2),rbox(.62,1.46,.10,.58,-.40,.42,.02,2)),None,BL[:6],'x','well')]+wheel(-1.02,-.46)+wheel(1.04,-.46)
    tor=trimesh.creation.torus(.15,.018,40,10);a=np.radians(68);R_=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);T=trimesh.Trimesh(np.asarray(tor.vertices)@R_.T+[.27,.80,.10],tor.faces,process=False)
    WHL=[(cat(T,cyl((.27,.80,.10),(.44,.68,.10),.018)),None,BL,'gloss','wheel')]
    WIN=[(cat(cyl((.44,.70,.56),(.30,1.16,.52),.020),cyl((.30,1.16,.52),(.30,1.16,-.46),.018),cyl((.44,.70,-.48),(.30,1.16,-.46),.018)),None,CR,'gloss','frame')]
    cam=camera(-14,9,112,(.02,.55,0));W_,H_=460,260;o={}
    def rr(P):d=render(P,cam,w=W_,h=H_,aon=14,aol=.35,edge=.03,pls=[((-1.6,2.2,2.4),2.8,.3),((2.,1.6,1.),2.2,.25)]);return dict(im=fin(d),m=d['m'])
    o['far']=rr(FAR);o['near']=rr(NEAR);o['whl']=rr(WHL);o['win']=rr(WIN);pj=lambda *q:tuple(float(v) for v in proj(cam,np.array([q],float),W_,H_)[0,:2]);o['p']=dict(b1=pj(-.92,.46,.16),b2=pj(-.66,.46,-.1),d=pj(-.12,.46,.10),wh=pj(.24,.86,.12),hub=[pj(-1.02,.14,.6),pj(1.04,.14,.6)])
    pickle.dump(o,open(HERE_+'a/car.pkl','wb'),4);i=np.full((H_,W_,3),(200,170,190),np.uint8)
    for k in('far','whl','win','near'):i[o[k]['m']]=o[k]['im'][o[k]['m']]
    cv2.imwrite(HERE_+'t/car.png',np.repeat(np.repeat(i,2,0),2,1)[...,::-1]);sys.exit()
from bk_hand import *
o={}
cup(0,-.5,0,R=.44);K=dict(ext=1.75,cen=(0,.0,0),yaw=0,pitch=24,aol=.3,edge=.004)
d=sprite(CL_[2:],w=200,h=220,aon=20,**K);nm=np.array(d['names']+['']);k=nm[d['pid']]=='co';ys,xs=np.nonzero(k);o['cup']=dict(im=d['im'],m=d['m'],cof=k,ce=(float(xs.mean()),float(ys.mean()),float(np.ptp(xs))/2,float(np.ptp(ys))/2))
STL=hx('1a1c34 2e3250 484e70 666e90 868eac a4acc4 c0c6d8 d8dce8 ececf4 ffffff ffffff')
pr=[(0,.06),(.66,.06),(.76,.10),(.84,.25),(.90,.28),(.98,.28),(1.0,.24),(.92,.06),(.84,.0),(0,0)];t=lathe(pr,96,'y');t=trimesh.Trimesh(*trimesh.remesh.subdivide(t.vertices,t.faces),process=False);v=t.vertices.copy();an=np.arctan2(v[:,2],v[:,0]);r=np.hypot(v[:,0],v[:,2]);v[:,1]-=.10*sum(np.exp(-(((an-a+np.pi)%(2*np.pi)-np.pi)/.11)**2) for a in(.5,2.65,-1.57))*(v[:,1]>.20)*(r>.8);t=trimesh.Trimesh(v,t.faces,process=False);O._C['tr']=[('tr',t)]
def rod(k,a,b,p,r=.062):
    a,b=np.array(a,float),np.array(b,float);d=(b-a);L=np.linalg.norm(d);d/=L;x=np.cross(d,[0,1,.1]);x/=np.linalg.norm(x);B=np.stack([x,np.cross(d,x),d]);q=lathe([(0,0),(r,0),(r,L),(0,L)],22);q=trimesh.Trimesh(np.asarray(q.vertices)@B+a,q.faces,process=False);q.fix_normals();O._C[k]=[(k,q)]
A=np.array([1.06,.40,.55]);B_=np.array([.02,.17,.02]);m=lambda k:A*(1-k)+B_*k
rod('r1',m(-.05),m(.32),0);rod('r2',m(.32),m(.90),0);rod('r3',m(.90),m(1.0),0,.058)
d=sprite([('tr','.',STL,'cartilage'),('r1','.',FILT,'x'),('r2','.',PAP,'x'),('r3','.',EMB,'x')],w=260,h=180,ext=1.70,cen=(0,.12,0),yaw=0,pitch=30,aon=20,aol=.4,edge=.02);tp=d['pix'](m(1.)[None]);o['tray']=dict(im=d['im'],m=d['m'],tip=[float(np.ravel(q)[0]) for q in tp])
rod('r1',(0,-.95,0),(0,-.42,0),0,.20);rod('r2',(0,-.42,0),(0,.80,0),0,.20);rod('r3',(0,.80,0),(0,.95,0),0,.19)
d=sprite([('r1','.',FILT,'x'),('r2','.',PAP,'smooth'),('r3','.',EMB,'x')],w=60,h=190,ext=2.0,cen=(0,0,0),yaw=0,pitch=8,roll=4,aon=10,aol=.3,edge=.02);o['fag']=dict(im=d['im'],m=d['m'])
os.chdir('/home/claude/px/mesh');d=sprite([('lung','segment|hilum','lung','lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')],w=270,h=300,ext=.31,cen=(-.0,.505,0),yaw=0,pitch=2,aon=20);o['lung']=dict(im=d['im'],m=d['m'],top=[float(np.ravel(q)[0]) for q in d['pix'](np.array([[-.002,.655,.03]]))])
pickle.dump(o,open(HERE+'a/prop.pkl','wb'),4);show(list(o.values()),HERE+'t/prop.png',bg=(150,110,140),k=2)
