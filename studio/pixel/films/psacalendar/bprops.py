"""doctor's desk, flip calendar, needle tray, hand; the man's portrait; anatomy sprites"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from room import rbox,cyl,cat,BX,grid,P_l,lp_
from body import *
import organ as O,time,math
HERE='/home/claude/px/vid/psacalendar/';t0=time.time()
def ST(n,m):O._C[n]=[(n,m)]
WAL=hx('140806 26100a 3a1a10 502818 683822 804a2e 98603e b07a54 c69872 dab898 eedac2');GRL=hx('04140e 08241a 0e3628 164a38 205f4a 2e765e 448e76 64a690 8cc0ae b8dace e2f2ec');BRS=hx('2a1406 4c280c 704216 946024 b48036 cea04c e2be68 f0d68a f8e8b0 fdf6d8 ffffff')
STL=P_l['steel'];CRM=hx('4a3a34 6a564a 8a7462 a8927c c4ae96 d8c6ae e8dac4 f2e8d8 faf4ea ffffff ffffff');CR=hx('2c060c 4a0c14 6c141e 901f28 b43034 d24a42 e86a54 f48e70 fab494 fcd6be fff0e4')
CAM=dict(yaw=-10,pitch=50,ext=520/470.,cen=(.0,.02,.03),w=300,h=520)
CLO=dict(yaw=-9,pitch=17,ext=520/690.,cen=(.0,.115,-.10),w=300,h=520)
# calendar: hinge line at top, page tilts back
HY,HZ_,PW,PH=.265,-.215,.150,.225;TI=math.radians(24)
def pg3(a):
    """page corners; a = 0 hanging on the front .. pi*~.9 flipped over the back. order tl,tr,br,bl"""
    th=-math.pi/2+TI+0*a;ang=TI+a*(2*math.pi-2*TI-math.pi+.0)  # from front slope up over to the back slope
    d=np.array([0,-math.cos(ang),math.sin(ang)]);h=np.array([0,HY,HZ_]);o=np.array([0,0,.004+0*a])
    return np.array([h+[-PW,0,0]+o,h+[PW,0,0]+o,h+[PW,0,0]+d*PH+o,h+[-PW,0,0]+d*PH+o])
def stand():
    f=pg3(0);n=np.array([0,math.sin(TI),math.cos(TI)]);d=np.array([0,-math.cos(TI),math.sin(TI)]);h=np.array([0,HY,HZ_])
    def board(s):
        v=rbox(-PW-.018,PW+.018,-(PH+.045),.012,-.005,.005,.004,3).vertices.copy();F_=rbox(-PW-.018,PW+.018,-(PH+.045),.012,-.005,.005,.004,3).faces;a=TI*s;y,z=v[:,1].copy(),v[:,2].copy();v[:,1]=y*math.cos(a)+z*math.sin(a)*s*s+HY;v[:,2]=-y*math.sin(a)+z*math.cos(a)+HZ_-.006*s*0;v[:,2]-=.006*(s>0);return trimesh.Trimesh(v,F_,process=False)
    ST('c_board',cat(board(1),board(-1)))
    R=[]
    for x in np.linspace(-PW+.02,PW-.02,9):
        m=trimesh.creation.torus(.013,.0026,major_sections=20,minor_sections=6);v=m.vertices[:,[2,1,0]]+[x,HY+.002,HZ_];R.append(trimesh.Trimesh(v,m.faces,process=False))
    ST('c_ring',cat(*R))
stand()
ST('d_top',BX(-1.2,1.2,-.05,0,-.55,1.2));ST('d_wall',BX(-2,2,-.05,2,-.62,-.60));ST('d_edge',BX(-1.2,1.2,-.01,.012,-.56,-.53));ST('d_blot',rbox(-.265,.265,.0,.008,-.075,.42,.006,3))
ST('d_line',cat(BX(-.25,.25,.008,.0088,-.058,-.054),BX(-.25,-.246,.008,.0088,-.058,.42),BX(.246,.25,.008,.0088,-.058,.42)))
def lath(prof,c,n=30):
    a=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([c[0]+r*np.cos(a),np.full(n,c[1]+y),c[2]+r*np.sin(a)],1) for r,y in prof])
ST('d_pot',lath([(.030,0),(.034,.02),(.036,.10),(.033,.10),(.030,.02),(.001,.02)],(.238,0,-.20)))
PN=[cyl((.238+a*.3,.03,-.20+b*.3),(.238+a,.155+c,-.20+b),.0045) for a,b,c in((-.03,.01,0),(.028,-.012,.02),(.004,.024,.012))]
ST('d_pen1',PN[0]);ST('d_pen2',PN[1]);ST('d_pen3',PN[2])
DESK=[('d_top','.',WAL,'bone'),('d_wall','.',hx('0e1a20 16282e 20383e 2c4a50 3a5e62 4c7476 648c8c 84a8a4 a8c4be d0e0da f0f6f2'),'x'),('d_edge','.',WAL,'x'),('d_blot','.',GRL,'bone'),('d_line','.',BRS,'x'),('c_board','.',WAL,'cartilage'),('c_ring','.',BRS,'cartilage'),('d_pot','.',CR,'cartilage'),('d_pen1','.',P_l['scrub'],'x'),('d_pen2','.',BRS,'x'),('d_pen3','.',CR,'x')]
# tray with the biopsy needle
TX,TZ=.150,.075
def tray():
    x0,x1,z0,z1=TX-.085,TX+.085,TZ-.075,TZ+.150;ST('t_pan',cat(rbox(x0,x1,.010,.016,z0,z1,.004,3),rbox(x0-.006,x0+.004,.010,.032,z0-.006,z1+.006,.004,3),rbox(x1-.004,x1+.006,.010,.032,z0-.006,z1+.006,.004,3),rbox(x0-.006,x1+.006,.010,.032,z0-.006,z0+.004,.004,3),rbox(x0-.006,x1+.006,.010,.032,z1-.004,z1+.006,.004,3)))
    ST('t_tow',grid(lambda u,v:(lp_(x0+.010,x1-.010,u),.0215+.003*math.sin(u*17+v*7)+.002*math.sin(v*31),lp_(z0+.010,z1-.010,v)),40,60))
    a=np.array([TX+.040,.036,TZ+.115]);b=np.array([TX-.012,.036,TZ+.012]);c=np.array([TX-.050,.032,TZ-.062]);u=(b-a)/np.linalg.norm(b-a);ST('t_gun',cat(cyl(a,b,.0155),cyl(b,b+u*.012,.009),cyl(a-u*.010,a,.0125)));ST('t_grip',cat(cyl(a+u*.030,a+u*.038,.0175),cyl(a+u*.050,a+u*.058,.0175),cyl(a+u*.070,a+u*.078,.0175)));ST('t_ndl',cyl(b,c,.0026))
tray();TRAY=[('t_pan','.',STL,'cartilage'),('t_tow','.',P_l['scrub'],'bone'),('t_gun','.',CRM,'cartilage'),('t_grip','.',CR,'cartilage'),('t_ndl','.',STL,'cartilage')]
SH_=np.array([(-.240,.0095,-.045),(.035,.0095,-.045),(.035,.0095,.300),(-.240,.0095,.300)])          # lab sheet on the blotter
def q2(cm,P):
    R=nview(cm['yaw'],cm['pitch']);s=cm['h']/cm['ext'];q=(np.asarray(P,float)-np.array(cm['cen']))@R.T;return np.stack([q[...,0]*s+cm['w']/2,cm['h']/2-q[...,1]*s],-1)
def sv(n,o):pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def lite(d,cm,warm=(1.10,.98,.80)):
    X=d['P'].astype(float);g=np.exp(-(((X[...,0]+.06)/.36)**2+((X[...,2]-.05)/.42)**2))[...,None];im=d['im']*(np.array([.62,.66,.80])+g*np.array([.56,.42,.12]));return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'desk' in A:
        o={}
        d=sprite(DESK,aol=.05,aon=30,edge=.004,**CAM);o['bg']=lite(d,CAM);d=sprite(TRAY,aol=.03,aon=24,edge=.004,**CAM);o['tray']=(np.clip(d['im']*np.array([1.05,1.0,.94]),0,255).astype(np.uint8),d['m']);d=sprite(DESK,aol=.05,aon=30,edge=.006,**CLO);o['cbg']=lite(d,CLO)
        N=24;o['pq']=np.array([q2(CAM,pg3(i/N)) for i in range(N+1)]);o['cq']=np.array([q2(CLO,pg3(i/N)) for i in range(N+1)]);o['sheet']=q2(CAM,SH_);sv('desk',o)
        a=o['bg'].copy();a[o['tray'][1]]=o['tray'][0][o['tray'][1]];b=o['cbg'].copy()
        for im,Q in((a,o['pq']),(b,o['cq'])):
            for i in(0,8,16):cv2.polylines(im,[Q[i].round().astype(np.int32)],True,(255,255,0),1)
        cv2.polylines(a,[o['sheet'].round().astype(np.int32)],True,(0,255,255),1);cv2.imwrite(HERE+'w/desk.png',np.concatenate([a,b],1)[...,::-1])
    if 'hand' in A:
        sys.path.insert(0,'/home/claude/px/vid/turnedpage');import hands as HD
        HD.SLV=hx('30384a 4a5468 68748a 8894a8 a6b0c2 c0c8d6 d6dce6 e8ecf2 f6f8fa ffffff ffffff')
        q=dict(pinch=pickle.load(open('/home/claude/px/vid/turnedpage/a/props.pkl','rb'))['hand'])
        q['open']=HD.shot(*HD.OPEN,w=260,h=460,ext=3.9,cen=(0,.18,0),aon=20);q['push']=HD.shot({2:(18,16,8),3:(20,18,10),4:(22,20,10),5:(24,22,12),1:(8,10,12)},{2:5,3:1,4:-3,5:-8,1:4},yaw=180,pitch=-28,roll=0,w=260,h=460,ext=3.9,cen=(0,.18,0),aon=20);sv('hand',q)
        cv2.imwrite(HERE+'w/h2.png',np.concatenate([np.where(v['m'][...,None],v['im'],70)[:300] for v in q.values()],1).astype(np.uint8)[...,::-1])
    if 'anat' in A:
        import anat as AN
        o={};K=dict(w=300,h=520,aol=.025,aon=24);SD=dict(yaw=-68,pitch=7);AN.setg()
        BR=[('pelvis','compact_bone_R|sacrum|coccyx',AN.BO,'bone')];C1=dict(K,**SD,ext=520/1500.,cen=(.0,.045,-.020));pk=lambda d:dict(im=d['im'],m=d['m'],view=d['view'],pid=d['pid'].astype(np.int8),names=d['names'])
        d=sprite(BR,**C1);o['bone']=pk(d);d=sprite(AN.LAY,**C1);o['org']=pk(d);o['pc']=[float(x) for x in d['pix'](AN.PC)];o['bl']=[float(x) for x in d['pix'](np.array([-.005,.032,.02]))]
        C2=dict(K,yaw=-38,pitch=4,ext=520/3900.,cen=(.0,.004,-.014))
        for n,b,l in(('norm',0,0),('big',1,0),('lump',0,1)):AN.setg(b,l);d=sprite(AN.LAY,**C2);o[n]=pk(d);o[n]['pc']=[float(x) for x in d['pix'](AN.PC)]
        o['grow']=[]
        for i in range(9):AN.setg(i/8,0);d=sprite(AN.LAY,**dict(C2,w=300,h=330,ext=330/3000.,cen=(.0,.010,-.014)));o['grow'].append((d['im'],d['m']))
        sv('anat',o);cv2.imwrite(HERE+'w/an.png',np.concatenate([np.where(d['m'][...,None],d['im'],24) for d in(o['bone'],o['org'],o['norm'],o['big'],o['lump'])],1).astype(np.uint8)[...,::-1])
