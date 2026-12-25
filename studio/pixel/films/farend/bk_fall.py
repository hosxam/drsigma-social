import sys;sys.path.insert(0,'/home/claude/px/vid/farend')
from geo import *
QB=hx('060c2c 0c1648 142268 1c3288 2646aa 345ec8 4c7cde 6e9cec 98bcf6 c4dafc ecf4ff');YL=hx('3a2204 6a3e06 9a5e08 c8820e eaa61c fac436 ffd95e ffe88c fff3b8 fffbe0 ffffff');GRY=hx('14141c 22222c 32323e 444452 5a5a68 727280 8e8e9a acacb6 c8c8d0 e2e2e8 f8f8fa')
WL=hx('062a2e 0c3c40 145054 1e666a 2c7e80 3e9896 58b0aa 78c6be 9edad0 c4ece2 e8f9f2');OC=hx('3a1c08 5a300e 7e4816 a26422 c28234 d89e4e e8b870 f3d096 fae4be fdf2de ffffff');PV=hx('241c2c 382c40 504056 6a586e 867488 a290a2 bcaebc d2c8d0 e6dfe4 f4f0f2 ffffff');RDD=hx('28060c 460c14 6a141c 922026 b63232 d24a42 e66c5a f29280 f8b8a8 fcdcd2 fff4f0')
CAM=camera(-14,10,150,(-.05,-.10,0))
def wrist(v,s,a):
    ax=np.array([.11*s,-.24,0]);ax/=np.linalg.norm(ax);ej=np.array([.295*s,.31,-.03]);x=v-ej;u_=x@ax;k=(v[:,0]*s>armb(v[:,1])-.015)&(v[:,1]<.4);w=ss_(u_,.235,.285)*k;j=ej+ax*.262
    r=rot(a,0,0);return v*(1-w[:,None])+((v-j)@r.T+j)*w[:,None]
def body(P):
    o=[]
    for n,pal,st in(('h_skinc',SKM,'skin'),('h_trou2',Q['jean'],'cloth'),('h_boot',Q['white'],'x'),('g_tun',QB,'cloth'),('h_helm',YL,'gloss')):
        m=RAW[n];v=np.asarray(m.vertices,float);v2=v
        for s,sd in((1,'L'),(-1,'R')):v2=wrist(v2,s,P.get('wr'+sd,0.))
        o.append((trimesh.Trimesh(poser(P)(v2,{'g_tun':'h_shirt','h_trou2':'h_trou'}.get(n,n)),m.faces,process=False),v,pal,st,'skin' if n=='h_skinc' else n))
    b=cat(rbox(-.19,.19,.22,.60,-.42,-.12,.02),);lid=rbox(-.195,.195,.585,.615,-.425,-.115,.012);st=cat(*[rbox(s*.11-.02,s*.11+.02,.20,.63,-.118,-.10,.005) for s in(-1,1)],rbox(-.192,.192,.34,.37,-.424,-.118,.004))
    bp=P.get('bag');out=[]
    for m,pal,nm in((b,RDD,'bag'),(lid,GRY,'lid'),(st,Q['white'],'strip')):
        v=m.vertices;j=np.array(J['waist']);v=(v-j)@rot(*P.get('waist',(0,0,0))).T+j;v=v@rot(*P['rroot']).T+np.array(P['root'],float)
        if bp is not None:c=np.array([.3,.3,0]);v=v+np.array(bp)
        o.append((trimesh.Trimesh(v,m.faces,process=False),np.asarray(m.vertices),pal,'x',nm))
    return o
RAW['h_helm']=O._C['h_helm'][0][1];RAW['h_shirt2']=shell(lambda c:(isarm(c)&(c[:,1]>.12))|(tors(c)&(c[:,1]>-.01)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.018,6)
_t=RAW['h_trou'];RAW['h_trou2']=trimesh.Trimesh(_t.vertices,_t.faces[_t.triangles_center[:,1]<-.055],process=False)
K0=dict(rroot=(16,-90,0),root=(.50,.04,0),waist=(8,0,0),neck=(-18,0,0),shL=(-60,0,10),shR=(-40,0,-10),elL=(-30,0,0),elR=(-50,0,0),hipL=(-30,0,0),hipR=(18,0,0),knL=(30,0,0),knR=(40,0,0),wrL=-20.,wrR=-10.)
K1=dict(rroot=(52,-90,0),root=(.42,-.22,0),waist=(6,0,0),neck=(-34,0,0),shL=(-84,0,8),shR=(-70,0,-14),elL=(-12,0,0),elR=(-40,0,0),hipL=(-8,0,0),hipR=(22,0,0),knL=(22,0,0),knR=(46,0,0),wrL=-55.,wrR=-30.)
K2=dict(rroot=(66,-90,0),root=(.40,-.735,0),waist=(-4,0,0),neck=(-44,0,0),shL=(-70,0,6),shR=(-74,0,-18),elL=(-4,0,0),elR=(-50,0,0),hipL=(2,0,0),hipR=(-8,0,0),knL=(30,0,0),knR=(28,0,0),wrL=-78.,wrR=-50.)
K3=dict(K2,rroot=(74,-90,0),root=(.37,-.735,0),shL=(-66,0,16),elL=(-44,0,0),neck=(-30,0,0),elR=(-70,0,0),wrL=-70.)
SEQ=[(0,K0),(.45,K1),(1.,K2),(1.6,K3)]
def pose_(t):P=seq(SEQ,t);P['wrL']=float(np.mean(P['wrL']));P['wrR']=float(np.mean(P['wrR']));return P
def street():
    P=[(BX(-3,3,FL-.03,FL,-1.1,5.5),None,PV,'floor','floor'),(BX(-3,3,FL,2.2,-1.16,-1.1),None,WL,'wall','wall'),(BX(-3,3,FL,FL+.16,-1.12,-1.06),None,Q['dado'],'x','skirt')]
    P.append((cat(*[rbox(-1.55,-.35,y,y+.062,-1.10,-1.06,.012,2) for y in np.arange(FL+.18,1.0,.066)]),None,OC,'x','shut'));P.append((cat(BX(-1.62,-1.55,FL,1.06,-1.12,-1.02),BX(-.35,-.28,FL,1.06,-1.12,-1.02),BX(-1.62,-.28,1.0,1.12,-1.12,-1.0)),None,Q['steel'],'x','fr'))
    aw=[];
    for i in range(9):x=-1.75+i*.18;aw.append(trimesh.Trimesh(np.array([[x,1.20,-1.1],[x+.18,1.20,-1.1],[x,1.02,-.70],[x+.18,1.02,-.70],[x,.94,-.70],[x+.18,.94,-.70]]),[[0,2,1],[1,2,3],[2,4,3],[3,4,5]],process=False))
    P.append((flat(cat(*aw[::2])),None,RDD,'x','aw1'));P.append((flat(cat(*aw[1::2])),None,Q['white'],'x','aw2'))
    return P

if __name__=='__main__':
    r=lambda d:{k:d[k] for k in('im','m')}
    d=render(street(),CAM,w=340,h=560,aon=16,shadow=(.5,-.9,-.5));im=d['im'].copy();k=d['sh']<.5;im[k]=(im[k]*np.array([.62,.66,.82])).astype(np.uint8);o=dict(bg=im);F_=[]
    for t in np.linspace(0,1.6,21):
        P=pose_(t);b=body(P);d=faceit(render(b,CAM,w=340,h=560,aon=14));low=min(float(np.asarray(p[0].vertices)[:,1].min()) for p in b);v=np.concatenate([np.asarray(p[0].vertices) for p in b[:4]]);c=crop(r(d));x=proj(CAM,np.stack([v[:,0],np.full(len(v),FL),v[:,2]],1),340,560)[::23,:2];y=v[::23,1]-FL
        sh=np.zeros((560,340),np.uint8)
        for (a,b_),hh in zip(x,y):
            if hh<.75:cv2.circle(sh,(int(a-hh*30),int(b_+hh*8)),3,1,-1)
        hd=[w for w in proj(CAM,np.asarray(b[0][0].vertices)[np.asarray(b[0][1])[:,1]<-.02],340,560)]
        c['sh']=cv2.morphologyEx(sh,cv2.MORPH_CLOSE,np.ones((5,5)))>0;hm=np.asarray(b[0][1]);kk=(hm[:,1]<.0)&(hm[:,0]>0);c['hand']=proj(CAM,np.asarray(b[0][0].vertices)[kk],340,560).mean(0)[:2];F_.append(c);print(round(t,2),round(low,2),flush=True)
    o['f']=F_;pickle.dump(o,open(A_+'fall.pkl','wb'));q=[]
    for i in(0,4,7,10,13,20):
        im=o['bg'].copy();c=F_[i];im[c['sh']]=(im[c['sh']]*.6).astype(np.uint8);x,y=c['o'];h,w=c['m'].shape;im[y:y+h,x:x+w][c['m']]=c['im'][c['m']];q.append(im)
    cv2.imwrite('/home/claude/px/vid/farend/t/fa.png',np.concatenate(q,1)[...,::-1])
