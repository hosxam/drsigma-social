"""her clothed glass body with the real small bowel: jejunum fills, ileum empties; gullet + stomach; hernia sites; CT slices"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/oldscar')
from geochest import *
import organ
from geope import hijab as HJB,tuck,drape
A_='/home/claude/px/vid/oldscar/a/';t0=time.time();w=sys.argv[1:]
def pz(d):return dict(im=d['im'],m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16),pid=d['pid'].astype(np.int8),names=d['names'],view=d['view'])
L=dict(w=480,h=840,ext=.92,cen=(0,.40,0),yaw=0,pitch=0)
_S={}
def smn(n):
    if n not in _S:
        m=dict(organ._load('sbowel'))[n];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces,process=True);N=q.vertex_normals.copy();G=q.vertex_neighbors
        for _ in range(3):N=np.array([N[g].mean(0) if len(g) else N[i] for i,g in enumerate(G)]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        from scipy.spatial import cKDTree;_S[n]=N[cKDTree(q.vertices).query(np.asarray(m.vertices))[1]]
    return _S[n]
def swell(k):
    def f(v,n):
        if 'jejunum' in n:return v+smn(n)*(.0048*k)*(1+.25*np.sin(v[:,1:2]*150))
        if 'ileum' in n:return v-smn(n)*(.0042*k)
        return v
    return f
STO=np.array([(.004,.600,-.030),(.004,.520,-.034),(.006,.440,-.012),(.016,.408,.010)])
def stomach():
    from scipy.interpolate import CubicSpline
    P=np.array([(.050,.448,.012),(.062,.425,.018),(.066,.395,.028),(.056,.362,.042),(.030,.340,.054),(.002,.340,.056),(-.018,.350,.052),(-.030,.357,.046)]);R=np.array([.012,.033,.040,.037,.029,.021,.014,.010]);u=np.linspace(0,7,70);C=CubicSpline(range(8),P)(u);r=np.maximum(.006,CubicSpline(range(8),R)(u));r[0]=.002
    E=CubicSpline(range(4),STO)(np.linspace(0,3,50));E=np.concatenate([E,CubicSpline(range(2),np.array([STO[-1],(.040,.402,.018)]))(np.linspace(.1,1,8))]);return tube(C,r,r,30),tube(E,np.full(len(E),.0075),np.full(len(E),.0062),16)
if 'body' in w:
    o={};s,e=stomach();organ._C['sto']=[('stomach',s)];organ._C['eso']=[('eso',e)]
    HM=lambda v,n:HJB(v,n) if n=='hijab' else v
    o['skin']=pz(sprite([(A_+'skinp.glb','.','skin','skin',tuck),('hijab','.','skin','x'),(A_+'tunic.glb','.','skin','skin',drape),(A_+'trous.glb','.','skin','skin')],aon=1,deform=HM,**L));print('skin',time.time()-t0,flush=True)
    o['bone']=pz(sprite([('pelvis','(?i)compact|sacrum|coccyx','bone','bone'),('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')],aon=8,aol=.04,**L));print('bone',time.time()-t0,flush=True)
    o['sto']=pz(sprite([('sto','.','gut','wet'),('eso','.','gut','wet')],aon=12,**L));o['colon']=pz(sprite([('colon','(?i)^(?!.*(rect|anal|anus)).*$','colon','haustra')],aon=10,**L))
    o['gut']=[pz(sprite([('sbowel','jejunum|ileum','gut','tube')],aon=12,aol=.03,deform=swell(k),**L)) for k in np.linspace(0,1,9)];print('gut',time.time()-t0,flush=True);pickle.dump(o,open(A_+'body.pkl','wb'))
    show([o[k] for k in('skin','bone','sto','colon')]+[o['gut'][0],o['gut'][-1]],A_+'../t/body.png',k=1)
if 'ct' in w:
    from scipy.ndimage import distance_transform_edt as edt
    CW,CH=560,420;S=1500.;cx0,cz0=.0,-.0;yy,xx=np.mgrid[0:CH,0:CW].astype(float);r_=np.random.default_rng
    nz=lambda s,k:(lambda g:g/g.std())(gaussian_filter(r_(k).standard_normal((CH,CW)),s));n8,n3,n1,n20=nz(8,1),nz(2.4,2),nz(1.1,4),nz(20,3)
    px=lambda v:np.stack([(v[:,0]-cx0)*S+CW/2,CH/2+6-(v[:,2]-cz0)*S],1)
    def sec(v,F,y):
        s=trimesh.Trimesh(v,F,process=True).section(plane_origin=[0,y,0],plane_normal=[0,1,0]);return [] if s is None else [px(d) for d in s.discrete]
    def fill(P):
        m=np.zeros((CH,CW),np.uint8)
        for p in P:cv2.fillPoly(m,[np.round(p).astype(np.int32)],1)
        return m>0
    sk=organ._load('skinm')[0][1];O_=[]
    for y in np.linspace(.262,.180,9):
        P=[p for p in sec(np.asarray(sk.vertices),sk.faces,y) if np.ptp(p[:,0])>250 and abs(p[:,0].mean()-CW/2)<60];print('raw',[(p.min(0).round(),p.max(0).round()) for p in P]);P=[np.stack([p[:,0],22+(p[:,1]-p[:,1].min())*(376/np.ptp(p[:,1]))],1) for p in P];body=fill(P);d=edt(body);g=np.full((CH,CW),.02);g[body]=(.21+.012*n8+.012*n3)[body];g[body&(d<3)]=.55
        a=np.arctan2(yy-CH/2,(xx-CW/2)*.7);t0_=15+7*np.abs(np.sin(a))+1.5*n20;t1=t0_+11+6*np.abs(np.cos(a));mus=body&(d>t0_)&(d<t1);g[mus]=(.54+.02*n3)[mus];cav=body&(d>=t1);g[cav]=(.20+.014*n8+.012*n3)[cav]
        vx,vy=CW/2+2,296.                       # vertebra, canal, back muscles, kidneys poles, big vessels
        for s in(-1,1):
            e=((xx-vx-s*62)/52)**2+((yy-vy-34)/30)**2<1+.05*n20;g[e&body]=(.55+.022*n3+.02*n8)[e&body];e=((xx-vx-s*56)/26)**2+((yy-vy+6)/30)**2<1+.05*n20;g[e&body]=(.56+.02*n3)[e&body]
        e=((xx-vx)/37)**2+((yy-vy)/27)**2<1;q=((xx-vx)/37)**2+((yy-vy)/27)**2;g[e]=np.where(q>.80,.97,.74+.05*n3+.03*n1)[e]
        e=(np.abs(xx-vx)<7+.0*yy)&(yy>vy+38)&(yy<vy+74);g[e]=.93
        e=(np.abs((yy-vy-32)+(np.abs(xx-vx)-14)*.10)<5.5-.04*np.abs(xx-vx))&(np.abs(xx-vx)>12)&(np.abs(xx-vx)<62);g[e]=.90
        e=((xx-vx)/15)**2+((yy-vy-36)/11)**2<1;g[e]=.42;e=np.abs(((xx-vx)/15)**2+((yy-vy-36)/11)**2-1.15)<.28;g[e]=.95
        for ox,rr,vv in((10,13,.86),(-22,15,.72)):e=np.hypot(xx-vx-ox,yy-vy+42)<rr;g[e]=vv
        zone=np.zeros((CH,CW),np.uint8)
        for n,m in organ._load('colon'):
            if not any(q in n for q in('ascending','descending','caecum','transverse','sigmoid')) :continue
            for p in sec(np.asarray(m.vertices),m.faces,y):
                p=(p-[CW/2,0])*[.95,.9]+[CW/2,60];m_=fill([p])&cav
                if m_.sum()<150 or (zone[m_]>0).mean()>.3:continue
                zone[m_]=3
                q=edt(m_);g[m_]=np.where(q<4,.62,.36+.06*n3+.07*n8)[m_]
        keep=body&(((xx-vx)/84)**2+((yy-vy-6)/78)**2<1);C_=[]            # nothing over the spine and the great vessels
        for n,m in organ._load('sbowel'):                        # the real loops, filled above the band and flat below it
            if 'jejunum' in n or 'ileum' in n:
                v=swell(1.)(np.asarray(m.vertices,float),n);je='jejunum' in n
                for dy,sh in(((0,(0,0)),(.055,(-150,30)),(.075,(-40,-20)),(.09,(-215,60)),(.03,(-70,70)),(.10,(-120,0))) if je else ((0,(0,0)),(-.02,(20,30)),(-.045,(-20,20)))):
                    for p in sec(v,m.faces,y+dy):C_.append((0 if not je and dy==0 else 1 if dy==0 else 2,-np.ptp(p[:,0])*np.ptp(p[:,1]),je,(p-[CW/2,0])*[1.,.92]+[CW/2+sh[0],58+sh[1]]))
        for _,_,je,p in sorted(C_,key=lambda q:q[:2]):
            m_=fill([p])
            if m_.sum()<140 or (m_&~cav).sum()>.03*m_.sum() or (m_&keep).sum()>.02*m_.sum() or p[:,0].mean()<165 or (zone[m_]>0).mean()>.08:continue
            m_&=zone==0;q=edt(m_)
            if je:
                zone[m_]=1;c=p.mean(0);h=np.ptp(p[:,1]);lv=c[1]-h*.10;g[m_]=np.where(q<3.,.82,.47+.018*n3+.015*n8)[m_];k=m_&(q>=3.)&(yy<lv);g[k]=.03;f=m_&(q>=3.)&(q<8)&(np.sin(xx*.75+yy*.1)>.75);g[f]=.70
            else:zone[m_]=2;g[m_]=np.where(q<4.5,.74,.46)[m_]
        free=cav&(zone==0)&~keep;ves=free&(np.abs(np.sin(xx*.045+n20*.9)*np.sin(yy*.06+n20))>.965);g[ves]=.66
        O_.append(dict(g=np.clip(g+.012*n1,0,1).astype(np.float32),zone=zone));print('ct',round(y,3),(zone==1).sum(),(zone==2).sum(),time.time()-t0,flush=True)
    pickle.dump(O_,open(A_+'ct.pkl','wb'));cv2.imwrite(A_+'../t/ct.png',np.concatenate([np.concatenate([q['g'] for q in O_[i:i+3]],1) for i in(0,3,6)])*255)
