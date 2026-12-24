"""her head from the side (scarf on) and the real brain inside it"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brakefoot')
from bk_wire import *
import bk_wire as BW
from b_bed import herb4,E_
P=dict(sc=1.,sx=.84,neck=(2,0,0),shL=(0,0,-10),shR=(0,0,10));cam=camera(-62,4,560,(.0,.72,.01));pls=[((-1.2,1.8,1.4),1.8,.3),((.0,.8,1.2),1.,.3),((1.2,1.2,.2),1.4,.2)]
a=render(herb4(P),cam,aon=12,aol=.2,edge=.02,pls=pls);paint(a,o=1.,brow=.2,bd=False,who='fskin');im=pal_(a,.12+.72*a['v'])*np.array([.86,.88,1.]);im[a['e']]=(8,6,16)
m=cat(*[g for n,g in organ._load('brain') if 'atrium' not in n and re.search('gyrus|lobule|cerebell|pole|pons|medulla|cuneus|operculum',n)]);v=np.asarray(m.vertices,float);w=poser(P)(BW.hd(v)+np.array([0,.0,-.040]),'f_skin');b=render([(trimesh.Trimesh(w,m.faces,process=False),v,P_['brain'],'x','brain')],cam,aon=16,aol=.03,edge=.006)
bi=b['im'].astype(np.uint8);yy,xx=np.nonzero(b['m']);o=dict(im=np.clip(im,0,255).astype(np.uint8),m=a['m'],bi=bi,bm=b['m'],v=a['v'].astype(np.float32),e=a['e'],c=(float(xx.mean()),float(yy.mean())));pickle.dump(o,open('/home/claude/px/vid/brakefoot/a/head.pkl','wb'));q=im.copy();q[~a['m']]=(60,50,90);z=q.copy();z[b['m']]=bi[b['m']];cv2.imwrite('/home/claude/px/vid/brakefoot/t/head.png',np.concatenate([q,z],1)[...,::-1]);print(o['c'])
