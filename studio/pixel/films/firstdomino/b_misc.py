import os,sys;sys.dont_write_bytecode=True
os.chdir('/home/claude/px/mesh')
sys.path[:0]=['/home/claude/px/vid/zigzags']
import geope;from geope import *
import facepe,pickle
ME='/home/claude/px/vid/firstdomino/';w=sys.argv[1:]
pk=lambda d:dict(im=d['im'],m=d['m'],face=d.get('face'),pid=d['pid'],P=d['P'].astype(np.float32),names=d['names'])
if 'face' in w:
    HJ=hx('0a2018 12342a 1c4c3c 2a6650 3c8066 549a7e 74b498 98ccb4 bee2d0 e0f2e8 ffffff');geope.TUc=hx('06180f 0c281a 143c28 1e5238 2e6a4a 448460 629e7c 88ba9c b0d4bc d8ecde f4fbf6')
    TU=hx('2e1808 4e2e14 704824 926438 b0824e c89e6a dab88a e8ceaa f4e4cc fcf4e6 ffffff')
    o=[]
    for p in(0,14):
        d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n),w=300,h=520,ext=.40,cen=(-.004,.690,0),yaw=-14,pitch=p,aon=16));o.append(pk(d))
    pickle.dump(o,open(ME+'a/face.pkl','wb'))
    z=[]
    for d,(op,gz) in zip(o+[o[0]],((.95,(0,0)),(.55,(0,-.3)),(.5,(-.05,-.3)))):q=facepe.paint(d['im'],d['P'],d['face'],op,.5,gz,1.,0.,.0,0.,.2);z.append(np.where(d['m'][...,None],q,np.uint8([60,60,90])))
    cv2.imwrite(ME+'t/face.png',np.concatenate(z,1)[...,::-1])
if 'lung' in w:
    N=names('lung');print(N)
    for f in('trachea','bronchus'):print(f,names(f)[:12])
