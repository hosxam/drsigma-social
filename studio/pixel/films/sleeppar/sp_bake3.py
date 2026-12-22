from sp_poses import *
import sp_room as RM
FLO=FL
# day room: desk under the window
g={}
DX=-.10
g['d_floor']=BX(-2,2,FL-.05,FL,-1.5,2);g['d_wall']=BX(-2,2,FL,3,-1.05,-1.0);g['d_skirt']=BX(-2,2,FL,FL+.09,-1.0,-.98)
g['d_top']=rbox(-.95,.62,.045,.085,-.98,-.36,.012,3);g['d_leg']=cat(*[BX(x-.03,x+.03,FL,.05,z-.03,z+.03) for x in(-.90,.57) for z in(-.93,-.42)],rbox(.16,.60,-.18,.045,-.93,-.40,.008,2));g['d_knob']=trimesh.creation.icosphere(radius=.02).apply_translation((.38,-.06,-.385))
g['d_lap']=cat(rbox(-.86,-.44,.085,.103,-.82,-.53,.008,2),trimesh.Trimesh(np.asarray(rbox(-.21,.21,0,.28,-.008,.008,.006,2).vertices)@rot(-16,0,0).T+np.array([-.65,.10,-.83]),rbox(-.21,.21,0,.28,-.008,.008,.006,2).faces,process=False))
_s=BX(-.195,.195,.015,.265,.008,.011);g['d_scr']=trimesh.Trimesh(np.asarray(_s.vertices)@rot(-16,0,0).T+np.array([-.65,.10,-.83]),_s.faces,process=False)
g['d_mug']=lathe([(.001,0),(.04,0),(.043,.10),(.036,.10),(.034,.03),(.001,.03)],(.47,.087,-.70));g['d_book']=cat(*[rbox(.30-.13+a,.30+.13+a,.087+i*.035,.118+i*.035,-.93,-.76,.006,2) for i,a in enumerate((0,.02,-.015))])
g['d_shelf']=cat(rbox(-1.05,-.35,.98,1.01,-1.0,-.80,.006,2));xs=np.random.default_rng(3);x=-1.0;bk=[]
while x<-.45:w=xs.uniform(.03,.055);bk.append((x,w,xs.uniform(.17,.26)));x+=w+.004
for j in range(3):g['d_b%d'%j]=cat(*[BX(a,a+w,1.01,1.01+h,-.99,-.84) for i,(a,w,h) in enumerate(bk) if i%3==j])
g['d_seat']=cat(rbox(-.23,.23,-.30,-.25,-.24,.22,.02,3),*[cyl((sx*.19,-.28,sz),(sx*.21,FL,sz+.02*np.sign(sz)),.016) for sx in(-1,1) for sz in(-.20,.18)],rbox(-.22,.22,.05,.32,.20,.235,.015,3),*[cyl((sx*.19,-.27,.20),(sx*.19,.1,.215),.014) for sx in(-1,1)])
g['d_lampb']=cat(cyl((-.02,.09,-.90),(-.02,.10,-.90),.07));
wx0,wx1,wy0,wy1=.12,.98,.42,1.40
g['d_wall']=cat(BX(-2,wx0,FL,3,-1.05,-1.0),BX(wx1,2,FL,3,-1.05,-1.0),BX(wx0,wx1,FL,wy0,-1.05,-1.0),BX(wx0,wx1,wy1,3,-1.05,-1.0))
g['d_win']=cat(BX(wx0-.05,wx0,wy0-.05,wy1+.05,-1.05,-.97),BX(wx1,wx1+.05,wy0-.05,wy1+.05,-1.05,-.97),BX(wx0-.05,wx1+.05,wy1,wy1+.05,-1.05,-.97),BX(wx0-.09,wx1+.09,wy0-.06,wy0,-1.05,-.91),BX(.537,.563,wy0,wy1,-1.05,-1.0),BX(wx0,wx1,.90,.926,-1.05,-1.0));g['d_sky']=BX(0,1.1,.3,1.5,-1.12,-1.10)
for k,m in g.items():O._C[k]=[(k,m)]
WA=Pm('1a2a24 2a4238 3e5e4e 547a64 6c967c 86b094 a2c6ac bedac4 d8ead8 ecf6ea ffffff')
RO=[('d_floor','.',PL['floor'],'x'),('d_wall','.',WA,'x'),('d_skirt','.',PL['white'],'x'),('d_win','.',PL['white'],'x'),('d_sky','.',PL['dark'],'x'),('d_top','.',PL['wood'],'cartilage'),('d_leg','.',PL['wood'],'cartilage'),('d_knob','.',PL['brass'],'cartilage'),('d_lap','.',PL['sock'],'cartilage'),('d_scr','.',PL['dark'],'x'),('d_mug','.',PL['pjb'],'cartilage'),('d_book','.',PL['duv'],'cartilage'),('d_shelf','.',PL['wood'],'x'),('d_b0','.',PL['pjb'],'x'),('d_b1','.',PL['rug'],'x'),('d_b2','.',PL['brass'],'x')]
CH=[('d_seat','.',PL['wood'],'cartilage')]
# day clothes: plain shirt and trousers
O._C['k_shirt']=[('k_shirt',RM._sh)];O._C['k_trou']=[('k_trou',RM._tr)];O._C['h_boot']=[('h_boot',shell(lambda c:(c[:,1]<-.755),.013,10))]
import sp_help as SH_
SHI=Pm('2c1406 4e260c 783c12 a0561c c4722a de9040 f0ac5c fac680 fee0aa fff2d6 ffffff')
O._C['h_shirt']=[('h_shirt',RM._sh)];O._C['h_trou']=[('h_trou',RM._tr)]
DAY=[('h_skinc','.','skin','skin'),('h_hair','.',HR,'skin'),('h_brow','.',HR,'x'),('h_trou','.',Pm('070a16 0c1226 141d38 1e2a4c 2a3a62 384b7a 4a6092 6078aa 7c94c0 a0b4d6 c8d6ea'),'bone'),('h_shirt','.',SHI,'bone'),('h_boot','.',PL['wood'],'bone')]
CD=dict(yaw=-32,pitch=15,ext=520/205.,cen=(.02,.20,-.35),w=300,h=520);CB=dict(yaw=-32,pitch=12,ext=520/205.,cen=(.0,.16,-.10),w=300,h=520)
def lit(d,sun=1.):
    X=d['P'].astype(float);p=np.array(d['names']+[''])[d['pid']];g=np.array([.80,.82,.88])+D_(X,(.45,.3,-.7),.55)*np.array([.52,.42,.14])+D_(X,(.3,FL,.3),.5)*np.array([.4,.3,.05]);o=d['im']*g;h,w=p.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    k=p=='d_sky';v=(X[...,1]-wy0)/(wy1-wy0);s=hx('fff0c0 e2f2f4 b0dcf4 84c4ee');q=s[np.clip((v*4+bb*.9).astype(int),0,3)].copy();u=(X[...,0]-wx0)/(wx1-wx0);n=np.clip(.33+.10*np.sin(u*19)+.05*np.sin(u*47+1),0,1);q[v<n]=(96,150,96);q[v<n-.10]=(64,116,84);o[k]=q[k]
    k=p=='d_scr';o[k]=(28,54,84);r=(np.floor(X[...,1]*90)%3<1)&(np.sin(X[...,0]*60+np.floor(X[...,1]*30)*3)>-.4);o[k&r]=(126,200,230);return np.clip(o,0,255).astype(np.uint8)
def shot(L,P,cm,k=0.,aon=12,**f):
    d=sprite(L,deform=chest(P,k),aol=.10,aon=aon,**cm);paint(d,P,beard=False,**f);v=d['view'];z=((d['P']-v['c'])@v['R'].T)[...,2].astype(np.float32);z[~d['m']]=-99
    return dict(day=lit(d),m=d['m'],z=z,pid=d['pid'].astype(np.int8),names=d['names'],view=v)
SLP=dict(root=(-.02,-.20,-.05),rroot=(0,180,0),hipL=(-88,0,-6),hipR=(-88,0,6),knL=(88,0,0),knR=(88,0,0),waist=(50,0,0),neck=(8,-58,16),shL=(-62,0,34),shR=(-62,0,-34),elL=(-46,0,0),elR=(-46,0,0))
NOD=dict(SLP,waist=(16,0,0),neck=(34,0,6),shL=(-38,0,14),shR=(-38,0,-14),elL=(-46,0,0),elR=(-46,0,0))
UP=dict(rroot=(0,-6,0),root=(.0,.20,.30),shL=(4,0,-13),shR=(4,0,13),elL=(-24,0,0),elR=(-24,0,0))
LA=dict(UP,waist=(-10,0,3),neck=(-16,0,4),shL=(-14,0,-10),shR=(-26,0,8),elL=(-50,0,0),elR=(-70,0,0),knL=(6,0,0),knR=(6,0,0),hipL=(-3,0,0),hipR=(-3,0,0))
LB_=dict(LA,waist=(2,0,-3),neck=(-6,0,-6))
B1_=dict(UP,waist=(20,0,-5),neck=(30,0,-10),hipL=(-46,0,-4),hipR=(-40,0,6),knL=(88,0,0),knR=(80,0,0),anL=(-24,0,0),anR=(-24,0,0),shL=(-6,0,-12),shR=(-4,0,14),elL=(-10,0,0),elR=(-10,0,0))
B2_=dict(UP,waist=(14,0,-6),neck=(26,0,-12),hipL=(-4,0,-4),hipR=(4,0,6),knL=(94,0,0),knR=(90,0,0),anL=(50,0,0),anR=(50,0,0),shL=(-10,0,-10),shR=(-8,0,12),elL=(-14,0,0),elR=(-14,0,0))
def ground(P):
    P=dict(P);r=np.array(P['root'],float);r[1]=0;P['root']=r;f=poser(P);lo=min(f(np.asarray(O._C[n][0][1].vertices,float),n)[:,1].min() for n in('h_boot','h_trou'));P['root']=(r[0],FL-lo,r[2]);return P
B={}
def cutt():
    m=RM._tr;k=(m.triangles_center[:,1]<.05);O._C['h_trou']=[('h_trou',trimesh.Trimesh(m.vertices,m.faces[k],process=False))];return []
B['desk']=lambda:cutt()+[shot(RO+CH+DAY,p,CD,k=k,open=o) for p,k,o in[(NOD,0,.4),(mix(NOD,SLP,.5),0,0)]+[(SLP,x,0) for x in(0,.5,1)]]
B['buck']=lambda:[shot(RO+DAY,ground(p),CB,open=1.,mouth=m) for p,m in[(LA,.9),(mix(LA,LB_,.5),.6),(LB_,.9)]+[(p,.5) for p in seq([(0,LB_),(.6,B1_),(1,B2_)],np.linspace(.12,1,8))]]
if __name__=='__main__':
    for k in(sys.argv[1:] or B):
        r=B[k]();sv(k,r);q=[a['day'] for a in r];pv(q[::max(1,len(q)//5)],f'/tmp/sp/k_{k}.png',1)
