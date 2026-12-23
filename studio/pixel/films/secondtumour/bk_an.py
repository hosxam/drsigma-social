"""her insides on real meshes: neck with thyroid + growing lump, the long see-through body, the kidney with its adrenal and the second tumour"""
from ngeo import *
import ngeo as NG
A_='/home/claude/px/vid/secondtumour/a/';T_='/home/claude/px/vid/secondtumour/t/';TEST='test' in sys.argv;AO=5 if TEST else 16
dump=lambda n,o:(pickle.dump(o,open(A_+n+('_t' if TEST else '')+'.pkl','wb')),print(n,round(time.time()-t0,1),flush=True))
TUM=hx('1c0420 3a0a3e 62145c 8c2278 b23a90 d058a2 e67eb4 f4a6c6 fccade ffe8f0 ffffff')     # both tumours share one colour: one gene
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');ADR=hx('3a1a04 663408 94560e bc7a18 dc9e2a f0bc48 f8d274 fce4a2 fff2cc fffae8 ffffff')
caps=lambda f:[m for n,m in O._load(f) if 'capsule' in n][0]
kl,kr_=caps('k1.glb'),caps('kr.glb');TL=np.asarray(kl.vertices[kl.vertices[:,1].argmax()]);TR=np.asarray(kr_.vertices[kr_.vertices[:,1].argmax()])
def adrenals():
    def ad(T,s):
        x,y,z=T
        P=[(x-.018,y-.008,z+.004),(x+.022,y-.013,z+.006),(x+.004,y+.026,z-.002),(x-.012,y-.006,z-.012),(x+.018,y-.010,z-.012),(x+.002,y+.022,z+.004)] if s<0 else [(x-.024,y-.018,z+.008),(x+.020,y-.006,z+.004),(x-.004,y+.020,z-.002),(x-.010,y+.020,z+.004),(x+.016,y-.003,z-.012),(x-.022,y-.016,z-.012)]
        m=trimesh.convex.convex_hull(np.array(P,float))
        for _ in range(5):m=m.subdivide()
        m=trimesh.Trimesh(m.vertices,m.faces,process=True);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=14);v=np.asarray(m.vertices);return trimesh.Trimesh(v+m.vertex_normals*(.0011*VN(v,190,4)+.0006*VN(v,420,6))[:,None]+np.array([0,.002,.012]),m.faces,process=False)
    reg('adL',ad(TL,1));reg('adR',ad(TR,-1))
    reg('vc',trimesh.util.concatenate([tube(spl([(-.014,.47,-.02),(-.014,.30,-.02),(-.014,.215,-.02),(-.014,.10,-.02)],50),.0095,20),tube(spl([(-.014,.312,-.012),(.02,.313,-.008),(TL[0]-.02,TL[1]-.045,TL[2]+.012)],30),.005,16),tube(spl([(-.014,.29,-.012),(-.03,.288,-.004),(TR[0]+.02,TR[1]-.04,TR[2]+.012)],30),.005,16),tube(spl([(.030,.314,-.004),(.034,.334,.002),(TL[0]-.016,TL[1]+.010,TL[2]+.012)],30),.0036,14),tube(spl([(-.014,.335,-.010),(-.025,.338,-.004),(TR[0]+.014,TR[1]+.006,TR[2]+.012)],24),.0036,14)]))
    reg('ao_',trimesh.util.concatenate([tube(spl([(.012,.47,-.03),(.011,.30,-.03),(.010,.215,-.03),(.010,.10,-.03)],50),.0085,20)]+[tube(spl([(.012,.305,-.03),((.012+e[0]*.4),.303,-.024),e],24),.0036,12) for e in((TL[0]-.018,TL[1]-.052,TL[2]+.006),(TR[0]+.018,TR[1]-.052,TR[2]+.006))]))
TC_=np.array([TL[0]+.001,TL[1]+.016,TL[2]+.024])
def tum(g):
    r=.0165*g;return mesh(lambda Q:ell(Q,TC_,(r*1.08,r,r*.95))+(VN(Q.reshape(-1,3),190,12)*.0011*g+VN(Q.reshape(-1,3),480,3)*.0003).reshape(Q.shape[:-1]),TC_-.024,TC_+.024,.0008)
SPN=hx('0e1226 1a2140 2a345c 3c4a7a 52629a 6c7eb4 8c9eca aebcdc ccd6ea e6ecf6 ffffff')
def adr():
    adrenals();cam=dict(ext=520/2450.,cen=(TL[0]-.013,TL[1]-.026,0),w=300,h=520,yaw=6,pitch=4,aol=.02,aon=AO,edge=.004);o={}
    d=sprite([('vc','.','vein','smooth'),('ao_','.','artery','smooth'),('k1.glb','capsule',KID,'lobe'),('adL','.',ADR,'lobe')],**cam);o['base']=KEEP(d);px=lambda q:tuple(float(a) for a in d['pix'](np.array(q)));o['pt']=dict(t=px(TC_),kid=px(TL+[.01,-.05,.02]),adr=px(TL+[-.012,-.004,.02]),vein=[px(q) for q in spl([(TL[0]-.016,TL[1]+.010,TL[2]+.012),(.034,.334,.002),(.030,.314,-.004),(.0,.3125,-.010),(-.014,.33,-.012),(-.014,.46,-.02)],40)])
    d=sprite([('adL','.',ADR,'lobe')],**cam);o['adm']=d['m'];o['t']=[]
    for g in ((.5,1.) if TEST else (.25,.45,.62,.78,.9,1.)):
        reg('tm',tum(g));o['t'].append(KEEP(sprite([('tm','.',TUM,'lobe')],**cam)))
    dump('adr',o);a=np.full((520,300,3),(14,40,44),np.uint8);a[o['base']['m']]=o['base']['im'][o['base']['m']];b=a.copy();q=o['t'][-1];b[q['m']]=q['im'][q['m']];print(o['pt']['t']);cv2.imwrite(T_+'adr.png',np.concatenate([a,b],1)[...,::-1])
def neck():
    thyroid();o=dict(f=[],yaw=-12);cam=CAM(aon=AO,yaw=-12);cam['aon']=AO
    for g in ((0,1) if TEST else (0,.35,.6,.8,1.)):
        if g:reg('nod',mesh(lambda Q:nod(Q,g*.82),(NC[0]-.015,NC[1]-.016,Z3-.012),(NC[0]+.015,NC[1]+.016,Z3+.022),.0007))
        d=sprite(LAY([('nod','.',TUM,'lobe')] if g else ()),**cam);o['f'].append(KEEP(d))
    px=lambda q:tuple(float(a) for a in d['pix'](np.array(q)));o['pt']=dict(nod=px((NC[0],NC[1],Z3)),isth=px((TX,Y0-.016,Z2)));dump('neck',o);cv2.imwrite(T_+'neck.png',np.concatenate([np.where(q['m'][...,None],q['im'],(14,40,44)) for q in(o['f'][0],o['f'][-1])],1).astype(np.uint8)[...,::-1])
def body():
    """long see-through figure (clothed): neck at the top, kidneys below; 300 x 860 at 1050 px/m"""
    adrenals();thyroid();S_=1050.;h=860;cy=.50;o={};cam=dict(ext=h/S_,cen=(0,cy,0),w=300,h=h,yaw=0,pitch=0,aol=.03,aon=AO,edge=.02)
    P=mother(dict(sc=1.,sx=1.,shL=(0,0,-5),shR=(0,0,5)));d=render(P,dict(R=nview(0,0),c=np.array([0,cy,0.]),ppm=S_),w=300,h=h,aon=AO,aol=.3,edge=.02);nm=np.array(d['names']+[''])[d['pid']];o['v']=d['v'].astype(np.float32);o['m']=d['m'];o['e']=d['e'];o['hij']=nm=='hijab';o['face']=nm=='fskin';o['A']=d['A'].astype(np.float32)
    dy=-.027;tf=lambda v:(np.asarray(v,float)-[TX,Y0,0])*[.80,.80,.80]+[0,Y0+dy,0]
    lay_=lambda L:[(a,b,c,s,tf) for a,b,c,s in L]
    reg('trs',[m for _,m in [(0,trimesh.util.concatenate([m for n,m in O._load('trachea')]))]][0])
    d=sprite(lay_([('jug','.','vein','smooth'),('car','.','artery','smooth'),('trs','.','cart','cartilage'),('larynx','.','cart','cartilage'),('thy','.',THY,'lobe')]),**cam);o['neck']=KEEP(d);px=lambda q:tuple(float(a) for a in d['pix'](np.array(q)));o['pt']=dict(thy=px(tf(np.array([[NC[0],NC[1],Z3]]))[0]),tum=px(TC_),kl=px(TL+[0,-.05,0]),kr=px(TR+[0,-.05,0]),adR=px(TR+[0,.006,0]))
    reg('nod',mesh(lambda Q:nod(Q,.9),(NC[0]-.015,NC[1]-.016,Z3-.012),(NC[0]+.015,NC[1]+.016,Z3+.022),.0009));o['nod']=KEEP(sprite([('nod','.',TUM,'lobe',tf)],**cam))
    o['kid']=KEEP(sprite([('vc','.','vein','smooth'),('ao_','.','artery','smooth'),('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe'),('adL','.',ADR,'lobe'),('adR','.',ADR,'lobe')],**cam));reg('tm',tum(1.));o['tum']=KEEP(sprite([('tm','.',TUM,'lobe')],**cam));o['lung']=KEEP(sprite([('lung','.','lung','lung')],**cam));o['heart']=None
    dump('body',o);print(o['pt']);im=np.full((h,300,3),(10,24,34),np.uint8);im[o['m']]=(o['v'][o['m']][:,None]*np.array([[70,150,170]])).astype(np.uint8)
    for k in('lung','kid','tum','neck','nod'):im[o[k]['m']]=o[k]['im'][o[k]['m']]
    cv2.imwrite(T_+'body.png',im[...,::-1])
if __name__=='__main__':
    print('Y0',Y0,TX,Z1,TL,TR)
    for k in [a for a in sys.argv[1:] if a!='test'] or ('adr','neck','body'):globals()[k]()
