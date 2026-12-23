"""woman in a teal hijab at three distances; small cupping hands; the hand that holds the ice"""
import sys;sys.path.insert(0,'/home/claude/px/vid/dinnerlid')
from geope import *
import geope,time
HERE='/home/claude/px/vid/dinnerlid/a/';t=time.time()
HT=hx('04161a 08262c 0e3a42 16545c 207078 2e8e92 48aaa8 70c4be 9edcd2 ccf0e6 f2fffa')
geope.TUc=hx('0a0c18 12182a 1c263e 283656 364a70 48608a 6078a2 7e94b8 a0b2cc c4d0e0 e6ecf4')
CR=hx('2a0c10 4c181a 742c28 9c4436 c26048 da7e60 ea9c7c f4b89a fad2ba fee8d8 fffaf2')
def lad(w,h,ext,cen,yaw,pitch=0,nm=None,**k):
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HT,'x'),(D+'tunic.glb','.',CR,'skin',drape)],w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=18,deform=hijab,**k));o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),view=d['view']);print(nm,time.time()-t,flush=True);return o
if 'face' in sys.argv:
    o=dict(bust=lad(300,520,.60,(-.004,.655,0),8,nm='bust'),face=lad(300,520,.33,(-.004,.715,0),6,nm='face'),eyes=lad(300,520,.215,(-.006,.752,0),4,nm='eyes'),one=lad(300,520,.115,(-.0425,.768,0),2,nm='one'))
    pickle.dump(o,open(HERE+'face.pkl','wb'));show(list(o.values()),HERE+'../ref/f.png',k=1)
if "cup0" in sys.argv:
    G=hx('10242a 1c4244 2c645e 40887a 5caa92 80c8a8 a6e0be ccf2d6 eafce8 ffffff');o=[]
    A=({2:(4,30,22),3:(2,30,24),4:(4,32,24),5:(8,34,24),1:(-14,8,14)},{2:9,3:2,4:-6,5:-15,1:-18});B=({2:(44,54,34),3:(46,56,34),4:(48,58,34),5:(52,58,34),1:(26,34,30)},{2:5,3:1,4:-3,5:-8,1:-6})
    for i in range(5):
        m,I=hand(*mixp(A,B,i/4));f=frame3(I['u'],-I['n']);v=((m.vertices-I['wr'])@f.T);v=np.stack([v[:,2],v[:,0],v[:,1]],1)   # x lateral, y up along the fingers, z palm/dorsal
        k=v[:,1]>-1.2;q=trimesh.Trimesh(v,m.faces[k[m.faces].all(1)],process=False);O._C['c']=[('c',q)]
        for s in((1,) if i else (1,)):
            d=O.sprite([('c','.',G,'skin')],w=60,h=78,ext=3.1,cen=(0,.25,0),yaw=205,pitch=24,aon=20,aol=.35,edge=.004);o.append(dict(im=d['im'],m=d['m']))
        print(i,q.bounds.round(2).tolist(),time.time()-t,flush=True)
    pickle.dump(o,open(HERE+'cup.pkl','wb'));show(o,HERE+'../ref/c.png',k=5)
if 'ice' in sys.argv:
    m,I=hand({2:(10,22,12),3:(12,24,14),4:(14,26,14),5:(18,26,14),1:(4,12,12)},{2:5,3:1,4:-3,5:-7,1:-10});s=sleeve(m,I,0,a0=-.55);f=frame3(I['u'],-I['n']);T=lambda q:trimesh.Trimesh(((q.vertices-I['wr'])@f.T)[:,[2,0,1]],q.faces,process=False);O._C['h']=[('h',T(m))];O._C['s']=[('s',T(s))]
    R=[];
    for yaw in(0,180):R.append(O.sprite([('h','.','skin','skin'),('s','.',CR,'skin')],w=200,h=340,ext=5.2,cen=(0,-.6,0),yaw=yaw,pitch=0,aon=20,aol=.3,edge=.004))
    pickle.dump([dict(im=d['im'],m=d['m']) for d in R],open(HERE+'ice.pkl','wb'));show(R,HERE+'../ref/i.png',k=2)
if 'cup' in sys.argv:
    G=hx('3a1230 662648 924464 bc6a78 dc9488 f2bc9e fcdab8 fff0d8 fffaf0 ffffff');o=[]
    A=({2:(16,24,16),3:(16,26,16),4:(18,26,16),5:(20,28,16),1:(6,14,14)},{2:7,3:2,4:-5,5:-11,1:-12});B=({2:(44,52,34),3:(46,54,34),4:(48,56,34),5:(50,56,34),1:(34,38,34)},{2:4,3:1,4:-3,5:-7,1:-2})
    for i in range(6):
        m,I=hand(*mixp(A,B,i/5));m=trimesh.Trimesh(m.vertices+m.vertex_normals*.05,m.faces,process=False);f=frame3(I['u'],-I['n']);v=((m.vertices-I['wr'])@f.T);v=np.stack([v[:,2],v[:,0],v[:,1]],1)
        w=np.clip((v[:,1]+.1)/.35,0,1);a=-np.radians(66)*w;u=v.copy();y,z=v[:,1],v[:,2];u[:,0]*=-1;u[:,1]=np.where(y>-.1,y*np.cos(a)+z*np.sin(a),y);u[:,2]=np.where(y>-.1,y*np.sin(a)+z*np.cos(a),z);k=u[:,1]>-1.1;q=trimesh.Trimesh(u,m.faces[k[m.faces].all(1)][:,::-1],process=False);O._C['c']=[('c',q)]
        d=O.sprite([('c','.',G,'skin')],w=76,h=76,ext=3.0,cen=(0,-.15,-.55),yaw=112,pitch=-20,aon=20,aol=.35,edge=.004,gain=1.12);wr=d['pix'](np.array([0,-.1,0]));pl=d['pix'](np.array([0,.62,-.85]));o.append(dict(im=d['im'],m=d['m'],wr=tuple(map(float,wr)),pl=tuple(map(float,pl))));print(i,wr,pl,u.min(0).round(2),u.max(0).round(2))
    pickle.dump(o,open(HERE+'cup.pkl','wb'));show(o,HERE+'../ref/c.png',bg=(70,14,30),k=4)

if 'xr' in sys.argv:
    K=dict(w=300,h=520,ext=.70,cen=(0,.60,0),yaw=0,pitch=0);B=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HT,'x'),(D+'tunic.glb','.',CR,'skin',drape)],aon=14,deform=hijab,**K))
    up=lambda v,n:v*np.array([.93,.93,.93])+np.array([0,.012,0])
    L=sprite([('lung','.','lung','lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('larynx','.','cart','cartilage')],aon=18,deform=up,**K);p=B['pix']
    from organ import names
    print(names('larynx')[:9],L['P'][L['m']].min(0),L['P'][L['m']].max(0));g=dict(mouth=p((-.0075,.6985,.03)),back=p((-.004,.665,0)),th=p((0,.62,0)),low=p((0,.56,0)));g={k:tuple(map(float,v)) for k,v in g.items()};print(g)
    pickle.dump(dict(bust=(B['im'],B['m']),lung=(L['im'],L['m']),g=g),open(HERE+'xr.pkl','wb'))
