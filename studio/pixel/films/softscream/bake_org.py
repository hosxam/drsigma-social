"""clothed glass body for the ride, the real bowel with its artery, CT angiogram"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/softscream')
from geochest import *
import organ
from geope import hijab as HJB,tuck,drape
A_='/home/claude/px/vid/softscream/a/';BV='/home/claude/px/mesh/bv.glb';t0=time.time();w=sys.argv[1:]
def pz(d):return dict(im=d['im'],m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16),view=d['view'])
AO='aort|celiac|renal_artery|subclavian_art|carotid_artery|brachiocephalic_artery'
LOWB='jejunum|ileum'
if 'long' in w:
    L=dict(w=560,h=900,ext=.95,cen=(0,.42,0),yaw=0,pitch=0);o={}
    HM=lambda v,n:HJB(v,n) if n=='hijab' else v
    o['skin']=pz(sprite([(A_+'skinp.glb','.','skin','skin',tuck),('hijab','.','skin','x'),(A_+'tunic.glb','.','skin','skin',drape),(A_+'trous.glb','.','skin','skin')],aon=1,deform=HM,**L));print('skin',time.time()-t0,flush=True)
    o['bone']=pz(sprite([('pelvis','(?i)compact|sacrum|coccyx','bone','bone'),('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')],aon=8,aol=.04,**L))
    o['aorta']=pz(sprite([(BV,AO,'artery','wet'),(BV,'superior_mesenteric_art|colic_artery','artery','wet')],aon=10,**L))
    o['gut']=pz(sprite([('sbowel',LOWB,'gut','tube'),('colon','caecum|ascending|descending|sigmoid|hepatic|splenic','colon','haustra')],aon=10,**L));print('gut',time.time()-t0,flush=True);o['heart']=[]
    for i in range(6):
        a,m,z=heartim(i/6,0,L,s=0,pin=0,aon=6);ys,xs=np.nonzero(m);s_=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o['heart'].append((ys.min(),xs.min(),a[s_],m[s_]))
    pickle.dump(o,open(A_+'long.pkl','wb'));print('long',time.time()-t0,flush=True)
if 'gut' in w:
    L=dict(w=300,h=520,ext=.345,cen=(.012,.222,.06),yaw=-4,pitch=4,aon=26,aol=.03)
    d=sprite([('sbowel',LOWB,'gut','tube'),('colon','caecum|ascending|append|descending|sigmoid|hepatic|ileocecal','colon','haustra')],**L)
    s=pz(d);s.update(pid=d['pid'],names=d['names'],P=d['P'].astype(np.float32));q=pz(sprite([(BV,'aort|superior_mesenteric_art|colic_artery','artery','wet')],**L));pickle.dump(dict(gut=s,art=q),open(A_+'gut.pkl','wb'));print('gut',time.time()-t0,flush=True)
if 'cta' in w:
    BN=hx('1e1a1c 3e3630 625646 88785e ac9a78 c8b894 dccfae ece2c8 f6f0de fdfaf0 ffffff');VR=hx('300a04 641608 982a0c c84612 ea6a1c fc9032 ffb458 ffd48a ffeabc fff8e4 ffffff');KD=hx('2a100a 4c2012 74341c 9a4c2a b8663a cc8250 dca070 eac098 f4dcc4 fcf0e4 ffffff')
    sm_=[(n,m) for n,m in organ._load(BV) if 'superior_mesenteric_art' in n][0][1];v=np.asarray(sm_.vertices);c=[]
    for y in np.linspace(.322,.283,9):k=np.abs(v[:,1]-y)<.004;c.append(v[k].mean(0));
    c=np.array(c);print(c.round(3).tolist())
    # origin on the front of the aorta, runs down and forward, ends flat at the clot
    P=np.array([(.010,.330,.006),(.009,.326,.022),(.008,.314,.036),(.007,.298,.044),(.006,.280,.049)]);u=np.linspace(0,4,40);P=np.stack([np.interp(u,range(5),P[:,i]) for i in range(3)],1);P=gaussian_filter(P,(2.,0),mode='nearest');organ._C['smas']=[('smas',tube(P,np.linspace(.0050,.0040,40),np.linspace(.0050,.0040,40),14))]
    kd=[]
    for s in(1,-1):
        m=trimesh.creation.icosphere(subdivisions=5);x=np.asarray(m.vertices).copy();x[:,0]-=.55*np.exp(-(x[:,1]/.5)**2)*(x[:,0]>0)*x[:,0];x=x*[.027,.054,.022];x[:,0]*=-s if s>0 else 1;a=np.radians(-12*s);x=np.stack([x[:,0]*np.cos(a)-x[:,1]*np.sin(a),x[:,0]*np.sin(a)+x[:,1]*np.cos(a),x[:,2]],1)+[s*.062+.006,.300+.006*s,-.022];kd.append(('kid%d'%s,trimesh.Trimesh(x,m.faces,process=False)))
    for _,m in kd:m.fix_normals()
    organ._C['kid']=kd;o=[];il=[]
    for s in(1,-1):
        Q=np.array([(.013,.196,.022),(.013+s*.010,.170,.022),(.010+s*.034,.128,.010),(.010+s*.052,.095,.002),(.010+s*.062,.060,.016)]);u=np.linspace(0,4,40);Q=np.stack([np.interp(u,range(5),Q[:,i]) for i in range(3)],1);Q=gaussian_filter(Q,(2.5,0),mode='nearest');il.append(('ili',tube(Q,np.linspace(.0062,.0046,40),np.linspace(.0062,.0046,40),14)))
    organ._C['ili']=il;lb=[(int(n[4:]),m) for n,m in organ._C['cage'] if re.fullmatch(r'vert-?\d+',n)];i0,m0=max(lb,key=lambda q:q[0]);y0=np.asarray(m0.vertices)[:,1].mean();lo=.150;print('lowest vertebra',i0,y0);L_=[]
    for k in(1,2,3):
        if y0-.028*k<.172:break
        for n,m in organ._C['cage']:
            if n in('vert%d'%i0,'verttp%d'%i0,'disc%d'%i0):L_.append((n,trimesh.Trimesh(np.asarray(m.vertices)+[0,-.028*k,.004*k],m.faces,process=False)))
    organ._C['lum']=L_
    for yw in np.linspace(-34,34,17):
        d=sprite([('pelvis','(?i)compact|sacrum|coccyx',BN,'bone'),('cage','ribback|vert',BN,'bone'),('cage','disc',BN,'cartilage'),('kid','.',KD,'wet'),(BV,'descending_aorta|renal_artery',VR,'wet'),('ili','.',VR,'wet'),('lum','.',BN,'bone'),('smas','.',VR,'wet')],w=300,h=520,ext=.46,cen=(.006,.255,0),yaw=yw,pitch=3,aon=12,aol=.04);pt=d['pix'](P[-1]);o.append((d['im'],d['m'],(float(pt[0]),float(pt[1])),[tuple(map(float,d['pix'](q))) for q in((.0,.262,.050),(-.004,.240,.050),(-.010,.215,.048),(-.018,.190,.046))]));print('c',time.time()-t0,flush=True)
    pickle.dump(o,open(A_+'cta.pkl','wb'));show([dict(im=o[i][0],m=o[i][1]) for i in(0,6,10,16)],A_+'../t/cta.png',bg=(4,6,10),k=1)
