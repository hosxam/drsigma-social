"""her at home: a stab in the thigh, then down on the floor (clothed, hijab). The real femur is posed with her, for the see-through"""
import sys;sys.path.insert(0,'/home/claude/px/vid/oldscar')
from her0 import *
Q_='/home/claude/px/vid/redhooks/';q='q' in sys.argv;AO=3 if q else 10
C_.update(hij=hx('4a3410 6e5018 94702a b8923c d6b254 eccc70 f8de90 fdebb0 fff4cc fffae4 ffffff'),dress=hx('0c0a34 16124e 221e6e 322e90 4644b0 5e60cc 7c80e0 9ca2ee bcc4f6 dce2fc ffffff'),
 wall=hx('2a0e14 421a1c 5e2a26 7c3e32 9a5440 b46c50 ca8664 dca07e ebbc9c f6d8c0 fdf0e4'),low=hx('1c1008 301e10 4a321c 684a2c 86663e a28252 bc9e6c d2b88c e4d0ae f2e6d0 fcf8ee'),
 tile=hx('041a18 08282422 0e3a34 164e46 20645a 2e7c70 449486 62ac9e 8ac4b8 b6dcd2 e4f4f0'.replace('08282422','082824')),bed=hx('1c0c1c 321830 4c2846 683a5e 864e76 a2668c ba82a2 d0a0ba e2c0d2 f2deea ffffff'))
RAW['fem']=[m for n,m in O._load('hra/knee.glb' if 0 else 'knee') if n=='VH_M_femur_L'][0]
f=np.asarray(RAW['fem'].vertices);RAW['fem']=trimesh.Trimesh(f*[-1,1,1],np.asarray(RAW['fem'].faces)[:,::-1],process=False)      # her right thigh, nearer to us
B0=dict(sc=.95,sx=.80,twL=0.,twR=0.)
def body(P):
    P=dict(B0,**P);R=[pose('f_skin',P,SKW,'skin','fskin'),pose('f_hijab',P,C_['hij'],'cloth','hijab'),armcut('h_skinc',P,SKW,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,C_['dress'],'cloth',lambda c:c[:,1]>-9),bibm(P,C_['hij'],'bib'),pose('b_tee',P,C_['dress'],'cloth','top')]
    m=RAW['h_trou'];v=np.asarray(m.vertices,float);n=np.asarray(m.vertex_normals);v2=v+n*(.010+.005*np.sin(v[:,1:2]*40+v[:,0:1]*30));R.append((trimesh.Trimesh(poser(P)(v2,'h_trou'),m.faces,process=False),v,C_['low2'],'cloth','trou'));R.append((trimesh.Trimesh(poser(P)(SK_V,'h_trou'),SK_M.faces,process=False),SK_V,C_['dress'],'cloth','skirt'));R.append(pose('h_boot',P,C_['lin'],'x','shoe'));return R
C_['low2']=hx('140c34 1e1450 2c206c 3e3088 5444a0 6c5cb6 887aca a69adc c4bcec e2defa ffffff')
def _sk():
    t=np.linspace(0,2*np.pi,90,endpoint=False);R=[]
    for y in np.linspace(.13,-.27,40):
        g=np.clip((.13-y)/.40,0,1);rx=.198+.05*g;rz=.150+.05*g;f=.010*g*np.sin(t*9+y*8)+.005*g*np.sin(t*17-y*12);R.append(np.stack([(rx+f)*np.sin(t),np.full(90,y),(rz+f)*np.cos(t)-.008],1))
    return loft(R)
SK_M=_sk();SK_V=np.asarray(SK_M.vertices,float)
def th(P,y,z=.085,x=-.10):return poser(dict(B0,**P))(np.array([[x,y,z]]),'h_trou')[0]
def grip(P,ys=(-.10,-.24)):
    a,b=th(P,ys[0]),th(P,ys[1]);n=th(P,-.18,.06)-th(P,-.18,.16);n/=np.linalg.norm(n);ax=th(P,-.30)-th(P,-.05);ax/=np.linalg.norm(ax);R0=dict(B0,**P)
    p=hold2(R0,a+n*-.062,'R',tuple(ax*.8+np.array([.3,0,0])),tuple(n));q_=hold2(R0,b+n*-.062,'L',tuple(np.array([-.8,-.1,.0])+ax*.3),tuple(n));return dict(p,shL=q_['shL'],elL=q_['elL'],twL=q_['twL'])
Y0=FLR+.86;YAW=-38
K=dict(
 st=dict(root=(.02,Y0,.30),rroot=(0,YAW,0),waist=(3,0,0),neck=(6,0,0),shL=(2,0,-14),shR=(-4,0,14),elL=(-16,0,0),elR=(-20,0,0)),
 be=dict(root=(.02,Y0-.045,.28),rroot=(0,YAW,0),waist=(40,0,3),neck=(14,6,6),hipR=(-34,0,3),knR=(46,0,0),hipL=(-14,0,-3),knL=(26,0,0),anL=(-10,0,0),anR=(-10,0,0)),
 dr=dict(root=(.0,FLR+.42,.27),rroot=(4,YAW,0),waist=(38,0,3),neck=(12,6,8),hipR=(-86,0,4),knR=(104,0,0),hipL=(-40,0,-4),knL=(100,0,0),anR=(-14,0,0),anL=(30,0,0)),
 fl=dict(root=(-.02,FLR+.115,.24),rroot=(-6,YAW,0),waist=(40,0,2),neck=(8,8,10),hipL=(-112,0,-6),knL=(94,0,0),anL=(14,0,0),hipR=(-97,0,8),knR=(17,0,0),anR=(-4,0,0)))
CAM=camera(0,11,226,(-.02,.16,0));CLO=camera(0,9,380,(-.12,-.05,0))
PLH=[((-1.7,2.4,1.9),2.4,.32),((.9,1.4,.9),1.6,.25),((.2,1.6,1.6),1.8,.4),((9,9,9),.01,0.)]
def go_(L,cam,o,br,mo):
    r=render(L,cam,aon=AO,aol=.3,edge=.02,pls=PLH);
    if 'fskin' in r['names']:paint(r,o=o,brow=br,mouth=mo,who='fskin',bd=False,gaze=.002,gy=-.002)
    e=r['e'];v=pal_(r,.12+.72*r['v']+.18*np.minimum(r['PL'][0]*1.4,1)+.10*np.minimum(r['PL'][1],1));v=v*(np.array([.62,.60,.74])+q8(np.minimum(r['PL'][0]*1.3,1.2))*np.array([.52,.44,.28]));v[e]=(20,8,20);return dict(im=np.clip(v,0,255).astype(np.uint8),m=r['m'])
def bone(P,cam):
    P=dict(B0,**P);v=np.asarray(RAW['fem'].vertices,float);k=(v[:,1]<-.12)&(v[:,1]>-.30);w=poser(P)(v,'h_trou');a,b=v[k],w[k];ca,cb=a.mean(0),b.mean(0);U,S,Vt=np.linalg.svd((a-ca).T@(b-cb));R=(U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt)
    a=(trimesh.Trimesh((v-ca)@R*P['sc']+cb,RAW['fem'].faces,process=False),v,O.P_['bone'],'x','fem')
    r=render([a],cam,aon=AO,aol=.05,edge=.02,pls=PLH);v=pal_(r,.18+.80*r['v']);v[r['e']]=(20,8,20);return dict(im=np.clip(v,0,255).astype(np.uint8),m=r['m'],a=tuple(proj(cam,th(P,-.20,.0)[None])[0,:2]))
if __name__=='__main__':
    P={k:(grip(v) if k!='st' else v) for k,v in K.items()};mx=lambda a,b,k:(lambda a,b:{i:(tuple(lp(np.array(a.get(i,(0,0,0)),float),np.array(b.get(i,(0,0,0)),float),k)) if not np.isscalar(a.get(i,b.get(i))) else float(lp(a.get(i,0.),b.get(i,0.),k))) for i in set(a)|set(b)})(dict(B0,**a),dict(B0,**b))
    pickle.dump(P,open(Q_+'a/pose.pkl','wb'));base=room_() if not q else tiles();o={}
    F=[('st',P['st'],1.,-.1,.05),('b0',mx(P['st'],P['be'],.55),1.1,-.8,.5),('be',P['be'],.35,-1.,.7),('b2',dict(P['be'],waist=(44,0,3),neck=(17,8,8)),.05,-1.,.4),('d0',P['dr'],.2,-1.,.8),('d1',mx(P['dr'],P['fl'],.6),.1,-1.,.8),('fl',P['fl'],.45,-1.,.55),('f1',dict(P['fl'],waist=(44,0,2),neck=(12,10,12)),.05,-1.,.75),('f2',dict(P['fl'],waist=(37,0,2),neck=(-6,14,4)),.95,-.9,.2)]
    if q:F=[F[i] for i in(0,2,4,6)]
    for n,p,e,b,m in F:o[n]=go_(base+body(p),CAM,e,b,m);print(n,round(time.time()-t0,1),flush=True)
    for n,p,e,b,m in(F[-1:] if q else F[6:]):o['c'+n]=go_(base+body(p),CLO,e,b,m);o['c'+n]['bone']=bone(p,CLO)
    o['bone']=bone(P['fl'],CAM)
    pickle.dump(o,open(Q_+'a/home.pkl','wb')) if not q else 0;L=[x['im'] for x in o.values()];cv2.imwrite(Q_+'t/home.png',np.concatenate(L,1)[...,::-1]);print(time.time()-t0)
