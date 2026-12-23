"""his own hand with a plain razor (no brand)"""
import sys;sys.path[:0]=['/home/claude/px/vid/zigzags','/home/claude/px/mesh','/home/claude/px']
from organ import *
import organ as O
from grip import hand,norm,lathe
from hands import sleeve
H_='/home/claude/px/vid/filter/'
SK=hx('2a0f0e 4e2018 763828 9a5438 b87048 d08c60 e2a87e f0c29c f9dabc feeccf fffaf0')
SHR=hx('1a0a1e 2c1230 421c44 5a2a58 733a6c 8c4e80 a56694 bc82aa d2a2c2 e6c6da f6e6f0')
MET=hx('161a28 2c3444 4a5668 6c7a8c 90a0b0 b2c0cc ced8e0 e4ecf0 f4f8fa ffffff ffffff');BRS=hx('2c1406 54280c 804414 aa6420 cc8830 e4aa48 f4c86c fce098 fff2c8 ffffff ffffff')
PC={2:(40,44,24),3:(46,52,28),4:(56,62,34),5:(60,64,34),1:(11,-5,8)};PS={2:1,3:-2,4:-3,5:-6,1:-40}
def box(a,b):m=trimesh.creation.box(extents=np.array(b)-np.array(a));m.apply_translation((np.array(a)+np.array(b))/2);return m
def rz(mir,yaw,pitch,roll,w=420,h=440,ext=3.4,cen=(0,.3,0),off=(-.03,.03,0),dirn=(-.10,0,.12),aon=16,tw=0):
    m,J=norm(*hand(PC,PS));sl=sleeve(m,-.55);M=np.array([mir,1,1.]);fl=(lambda F:F if mir>0 else F[:,::-1])
    O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*M,fl(m.faces),process=False))];O._C['sl']=[('sl',trimesh.Trimesh(sl.vertices*M,fl(sl.faces),process=False))]
    c=(J[1][3]+J[2][3]+J[3][3])/3+np.array(off);d=(J[2][0]+np.array(dirn))-c;d/=np.linalg.norm(d);ww=np.cross(d,[0,1,.3]);ww/=np.linalg.norm(ww);a=math.radians(tw);w2=np.cross(d,ww);ww=ww*math.cos(a)+w2*math.sin(a);B=np.stack([ww,np.cross(d,ww),d])
    def fx(q):q=trimesh.Trimesh((np.asarray(q.vertices)@B+c)*M,q.faces,process=False);q.fix_normals();return q
    hd=lathe([(0,-.72),(.040,-.72),(.046,-.60),(.040,-.50),(.056,-.30),(.060,-.10),(.056,.10),(.060,.5),(.050,.62),(0,.62)],24)
    O._C['rh']=[('rh',fx(hd))];O._C['rm']=[('rm',fx(trimesh.util.concatenate([box((-.30,-.075,-.80),(.30,.075,-.71)),box((-.27,-.085,-.835),(.27,.030,-.80))])))]
    dd=sprite([('hw','.',SK,'skin'),('sl','.',SHR,'bone'),('rh','.',BRS,'cartilage'),('rm','.',MET,'cartilage')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.3,edge=.004)
    dd['tip']=[float(np.ravel(q)[0]) for q in dd['pix'](((c-d*.82)*M)[None])];return dd
import math
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[]
        for y,p,r in((240,30,60),(240,30,20),(240,30,-20),(210,10,20),(150,20,20),(200,-10,-10)):
            for mir in(-1,1):o.append(rz(mir,y,p,r,w=230,h=230,ext=3.8,aon=8))
        for i,d in enumerate(o):d['im'][~d['m']]=(60,90,90);cv2.circle(d['im'],tuple(int(q) for q in d['tip']),3,(255,0,0),-1)
        cv2.imwrite(H_+'t/r.png',np.concatenate([np.concatenate([d['im'] for d in o[k::2]],1) for k in(0,1)],0)[...,::-1])
