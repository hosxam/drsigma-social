"""tablet, box, blister, glucose meter, push button, fire alarm pull, drip bag, lancet pen, coat"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mondaytablet')
from bake_ph import *
import bake_ph
tm=trimesh
P=dict(foil=hx('2a2c40 464a62 666c86 888fa6 a8b0c2 c4cad8 dadfe8 ecf0f5 f8fafc ffffff ffffff'),mag=hx('3a0628 66103e 961c58 c43274 e25690 f27eac faa6c4 fdcada ffe6ee ffffff ffffff'),white=hx('50485a 7c7486 a49caa c4bec8 dcd8de ecebee f8f8f8 ffffff ffffff ffffff ffffff'),
 clear=hx('28405c 446484 688cac 8eb2cc b2d0e0 cfe4ee e4f1f7 f4fafc ffffff ffffff ffffff'),navy=hx('080c1c 101830 1a2646 28385e 384c78 4c6292 667eac 88a0c4 b0c2da dae4ee ffffff'),dark=hx('04060a 0a0e14 121820 1a222c 26303c 34404e 465464 5e6e80 8292a2 b2bec8 e6ecf0'),
 red=hx('30040c 580a16 841222 ae1c2e d03040 e84c54 f4706c fc9a8c ffc4b4 ffe6dc ffffff'),brass=hx('2a1406 4c280c 704216 946024 b48036 cea04c e2be68 f0d68a f8e8b0 fdf6d8 ffffff'),green=hx('04201a 083a2e 0e5642 187458 289270 44b08a 6ccca6 9ce4c4 c8f4de ecfcf4 ffffff'),
 steel=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff'),blue=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff'),bag=hx('1a4a5c 2c6c80 4892a4 70b6c2 98d0d8 bce2e6 d8f0f0 ecf8f6 fafefc ffffff ffffff'),coat=hx('0a0c18 141a2c 202a42 2e3c58 3e506e 526684 6a7e9a 8a9cb2 b0bcca d8dee4 ffffff'))
def T(m,x=0,y=0,z=0,s=(1,1,1),R=None):
    v=np.asarray(m.vertices)*np.array(s)
    if R is not None:v=v@R.T
    return tm.Trimesh(v+np.array([x,y,z]),m.faces,process=False)
def Rx(a):a=np.radians(a);return np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
def shot(parts,**k):
    L=[]
    for i,(m,p,st) in enumerate(parts):n=f'q{i}';O._C[n]=[(n,m)];L.append((n,'.',P[p],st))
    d=sprite(L,**dict(dict(yaw=0,pitch=0,aon=22,aol=.25,edge=.005,cen=(0,0,0)),**k));return dict(im=d['im'],m=d['m'],pid=d['pid'],view=d['view'],pix=d['pix'])
def tube(pts,r,n=12):
    pts=np.array(pts,float);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];a=np.cross(t,[0.13,.21,1]);a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(t,a);R=np.broadcast_to(np.asarray(r,float),(len(pts),));V=[];F=[]
    for i in range(len(pts)):
        for q in np.linspace(0,2*np.pi,n,endpoint=False):V.append(pts[i]+R[i]*(a[i]*np.cos(q)+b[i]*np.sin(q)))
    N=len(pts)
    for i in range(N-1):
        for j in range(n):c,d=i*n+j,i*n+(j+1)%n;F+=[(c,d,c+n),(d,d+n,c+n)]
    V+=[pts[0],pts[-1]];
    for j in range(n):F+=[(N*n,(j+1)%n,j),(N*n+1,(N-1)*n+j,(N-1)*n+(j+1)%n)]
    m=tm.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
join=lambda q:tm.util.concatenate(q);sph=tm.creation.icosphere(subdivisions=4)
def tablet(R=.5,h=.17):
    n=26;pr=[(.001,h+.045)]+[(R*np.sin(a)*.90,h+.045*np.cos(a)) for a in np.linspace(.1,1.5,12)]+[(R*.96,h-.015),(R,h-.05),(R,-h+.05),(R*.96,-h+.015),(R*.88,-h),(.001,-h-.03)]
    m=lathe(pr,120,'z');m=tm.Trimesh(*tm.remesh.subdivide(m.vertices,m.faces),process=False);v=m.vertices.copy();k=v[:,2]>h*.6;v[k,2]-=.075*np.exp(-(v[k,1]/.035)**2)*(np.abs(v[k,0])<R*.93);return tm.Trimesh(v,m.faces,process=False)
def strip(hole):
    q=[(box(1.5,1.06,.05,r=.10),'foil','cartilage')];A=[];r_=[];dn=[]
    for i in range(3):
        for j in range(2):
            x,y=-.48+i*.48,.24-j*.48;r_.append(T(sph,x,y,.03,(.20,.20,.05)))
            if (i,j)==hole:dn.append(T(lathe([(.001,.075),(.15,.075)],40),x,y,0));continue
            A.append(T(tablet(.15,.05),x,y,.12))
    return q+[(join(r_),'clear','cartilage'),(join(A),'mag','cartilage'),(join(dn),'dark','x')]
def meter():
    b=box(1.0,1.62,.24,r=.24);s=box(.78,.70,.03,r=.07);return [(b,'navy','cartilage'),(T(box(.88,.80,.03,r=.11),0,.28,.125),'steel','cartilage'),(T(s,0,.28,.145),'dark','x'),(T(lathe([(.001,.05),(.13,.05),(.17,.03),(.18,0)],50),0,-.40,.12),'green','cartilage'),(join([T(lathe([(.001,.04),(.06,.04),(.08,0)],30),x,-.40,.12) for x in(-.32,.32)]),'steel','cartilage'),(T(box(.20,.10,.10,r=.03),0,.82,0),'steel','cartilage'),(T(box(.15,.42,.025,r=.03),0,1.03,0),'white','x'),(T(box(.15,.08,.03,r=.02),0,1.22,0),'mag','x')]
def button(p):
    y=-.20*p;cap=lathe([(.001,.44+y),(.22,.43+y),(.40,.38+y),(.50,.29+y),(.52,.21+y),(.48,.15+y),(.30,.12+y),(.001,.12+y)],80,'y');st=lathe([(.24,-.1),(.24,.2+y)],40,'y');ring=lathe([(.56,-.06),(.70,-.06),(.74,-.01),(.72,.05),(.62,.07),(.55,.04),(.54,-.06)],80,'y');base=lathe([(.001,-.05),(.90,-.05),(.95,-.09),(.95,-.17),(.90,-.20),(.001,-.20)],80,'y');return [(base,'steel','cartilage'),(ring,'brass','cartilage'),(st,'steel','cartilage'),(cap,'green','cartilage')]
def alarm(p):
    b=box(1.34,1.70,.34,r=.10);f=box(1.10,.36,.05,r=.05);w=box(1.02,.92,.05,r=.06);R_=Rx(78*p);H2=[T(tm.Trimesh((m.vertices)@R_.T,m.faces,process=False),0,-.58,.24) for m in(T(box(.90,.26,.14,r=.07),0,.52,.03),T(box(.24,.56,.09,r=.03),0,.22,.0))]
    pv=T(lathe([(.001,.44),(.06,.44),(.06,-.44),(.001,-.44)],24),0,-.58,.22,R=np.array([[0,0,1],[0,1,0],[-1,0,0.]]));return [(b,'red','cartilage'),(T(w,0,-.24,.16),'dark','x'),(T(f,0,.52,.17),'white','x'),(pv,'steel','cartilage'),(join(H2),'white','cartilage')]
def bag():
    n=60;th=np.linspace(0,2*np.pi,n,endpoint=False);V=[]
    for y in np.linspace(-1,1,50):
        e=max(.02,(1-abs(y)**5))**.5;w=.62*(.80+.20*e)*(1 if abs(y)<.99 else .97);d=.24*e*(1-.25*y);c,s=np.cos(th),np.sin(th);V.append(np.stack([w*np.sign(c)*np.abs(c)**.62,np.full(n,y*.92),d*np.sign(s)*np.abs(s)**.8],1))
    V=np.concatenate(V);F=[(j*n+i,(j+1)*n+i,j*n+(i+1)%n) for j in range(49) for i in range(n)]+[(j*n+(i+1)%n,(j+1)*n+i,(j+1)*n+(i+1)%n) for j in range(49) for i in range(n)]
    m=tm.Trimesh(V,np.array(F),process=False);m.fix_normals();t=T(box(1.20,.20,.04,r=.05),0,.98,0);p=[T(lathe([(.001,0),(.09,0),(.09,-.22),(.06,-.26),(.001,-.26)],30,'y'),x,-.90,0) for x in(0,.30)];return [(m,'bag','cartilage'),(t,'bag','cartilage'),(p[0],'blue','cartilage'),(p[1],'mag','cartilage'),(T(box(.80,.86,.02,r=.05),0,-.02,.31),'white','x')]
def lancet():return [(lathe([(.001,.62),(.10,.62),(.15,.56),(.16,-.36),(.001,-.36)],40,'y'),'blue','cartilage'),(lathe([(.165,.30),(.175,.28),(.175,-.02),(.165,-.04)],40,'y'),'steel','cartilage'),(lathe([(.15,-.36),(.14,-.52),(.09,-.60),(.001,-.60)],40,'y'),'white','cartilage')]
def coat():
    n=90;th=np.linspace(0,2*np.pi,n,endpoint=False);R=[]
    def loft_(R):
        V=np.concatenate(R);k=len(R[0]);F=[(j*k+i,(j+1)*k+i,j*k+(i+1)%k) for j in range(len(R)-1) for i in range(k)]+[(j*k+(i+1)%k,(j+1)*k+i,(j+1)*k+(i+1)%k) for j in range(len(R)-1) for i in range(k)];m=tm.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
    for y in np.linspace(.86,-1.20,90):
        a=np.interp(y,[-1.2,-.6,.1,.45,.66,.78,.86],[.60,.56,.52,.54,.50,.34,.17]);b=np.interp(y,[-1.2,-.6,.1,.45,.7,.86],[.24,.22,.20,.20,.17,.13]);lo=np.clip((.6-y)/1.4,0,1);f=(.030*np.sin(th*8+y*2)+.018*np.sin(th*15-y*3))*lo;R.append(np.stack([(a+f)*np.cos(th),np.full(n,y),(b+f)*np.sin(th)],1))
    body=loft_(R);S_=[]
    for s in(-1,1):
        u=np.linspace(0,1,70);P_=np.stack([s*(.40+.30*u**.8),.60-1.56*u,.03+.05*np.sin(u*3)],1);r=(.175-.03*u)*np.clip(.45+u*7,0,1)*(1+.05*np.sin(u*34+np.sin(u*9)*2));S_.append(tube(P_,r,30));S_.append(tube(P_[-9:],np.full(9,.168),30))
    co=[tube([(s*.05,.92,.06),(s*.13,.90,.13),(s*.20,.74,.20),(s*.17,.58,.235),(s*.05,.44,.255)],[.05,.07,.075,.06,.02],16) for s in(-1,1)]
    zp=tube([(0,.50,.225),(0,.1,.245),(0,-.5,.27),(0,-1.18,.29)],[.014]*4,8);bt=[T(sph,.07,y,.245-.03*y,(.032,.032,.018)) for y in(.25,-.10,-.45,-.80)];pk=[T(box(.26,.05,.03,r=.02),s*.32,-.55,.24,R=rotz(s*14)) for s in(-1,1)];lp_=tube([(-.06,.86,-.04),(-.03,1.0,-.03),(.03,1.0,-.03),(.06,.86,-.04)],[.018]*4,8)
    return [(body,'coat','bone'),(join(S_),'coat','bone'),(join(co),'coat','bone'),(join([zp]+pk),'navy','x'),(join(bt),'brass','cartilage'),(lp_,'navy','x')]
if __name__=='__main__':
    o={};w=sys.argv[1:]
    o['tab']=shot([(tablet(),'mag','cartilage')],w=200,h=160,ext=1.0,yaw=0,pitch=-0,roll=0);o['tab3']=shot([(T(tablet(),R=Rx(-90)),'mag','cartilage')],edge=.03,w=220,h=130,ext=.75,yaw=-28,pitch=30)
    o['tabs']=shot([(T(tablet(),R=Rx(-90)),'mag','cartilage')],edge=.03,w=200,h=100,ext=.75*100/130,yaw=-20,pitch=14)
    bx=box(1.5,.86,.46,r=.03);st=T(box(1.505,.26,.465,r=.02),0,-.20,0);o['box']=shot([(bx,'white','bone'),(st,'mag','bone')],w=260,h=170,ext=1.35,yaw=-26,pitch=18)
    o['strip']=shot(strip((1,0)),w=240,h=180,ext=1.35,yaw=-12,pitch=30)
    d=shot(meter(),w=220,h=360,ext=2.45,cen=(0,.18,0),yaw=-10,pitch=14);d['scr']=[tuple(float(v) for v in d['pix'](np.array(q))) for q in((-.39,.63,.16),(.39,.63,.16),(.39,-.07,.16),(-.39,-.07,.16))];d['tip']=tuple(float(v) for v in d['pix'](np.array((0,1.24,.0))));o['meter']=d
    o['btn']=[shot(button(p),edge=.03,w=180,h=130,ext=1.55,cen=(0,.08,0),yaw=0,pitch=24) for p in(0,.35,.7,1.)]
    o['alarm']=[shot(alarm(p),w=240,h=280,ext=2.05,cen=(0,-.06,0),yaw=-16,pitch=10) for p in np.linspace(0,1,6)]
    d=shot(bag(),w=220,h=360,ext=2.7,cen=(0,-.10,0),yaw=-10,pitch=4);d['lab']=tuple(float(v) for v in d['pix'](np.array((0,-.02,.27))));d['port']=tuple(float(v) for v in d['pix'](np.array((0,-1.16,0))));o['bag']=d
    o['lan']=shot(lancet(),edge=.03,w=90,h=220,ext=1.4,cen=(0,.02,0),yaw=0,pitch=10)
    o['coat']=shot(coat(),w=240,h=330,ext=2.6,cen=(0,-.10,0),yaw=8,pitch=6,edge=.012)
    def L(d):return [L(q) for q in d] if isinstance(d,list) else {k:v for k,v in d.items() if k!='pix'}
    pickle.dump({k:L(v) for k,v in o.items()},open(HERE+'a/prop.pkl','wb'))
    show([o['tab'],o['tab3'],o['tabs'],o['box'],o['strip'],o['meter'],o['btn'][0],o['btn'][3]],HERE+'t/p1.png',bg=(60,90,90),k=1);show([o['alarm'][0],o['alarm'][3],o['alarm'][5],o['bag'],o['lan'],o['coat']],HERE+'t/p2.png',bg=(60,90,90),k=1)
