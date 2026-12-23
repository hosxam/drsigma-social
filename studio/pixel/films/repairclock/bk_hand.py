"""hand holding the cigarette end, ashtray, open hand for his shoulder. nothing branded"""
import sys;sys.path[:0]=['/home/claude/px/vid/zigzags','/home/claude/px/mesh']
from organ import *
import organ as O
import grip
from grip import hand,norm,lathe
from hands import sleeve
H_='/home/claude/px/vid/repairclock/'
SK=hx('260e0c 44201a 663626 885036 a86c48 c2865e d8a27a e8bc96 f4d4b4 fcead4 fffaf0')
SHR=hx('081222 0e1d36 16304e 204468 2e5a82 40729a 588cb0 78a6c4 a0c2d6 cadde8 f2f8fa')
SUP=hx('1c0a20 321238 4c1e50 6a2e68 88407c a45890 be76a4 d49abc e6bed4 f4dfe8 fffafc')
CER=hx('04181e 08282e 0e3c42 16545a 207076 2f8e90 4cacaa 78c8c2 aee0d8 dcf4ee ffffff')
def cig(C,S,mir,yaw,pitch,roll,off,dirn,w=420,h=440,ext=3.4,cen=(0,.3,0)):
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);M=np.array([mir,1,1.]);fl=(lambda F:F if mir>0 else F[:,::-1])
    O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*M,fl(m.faces),process=False))];O._C['sl']=[('sl',trimesh.Trimesh(sl.vertices*M,fl(sl.faces),process=False))]
    c=(J[1][3]+J[2][3]+J[3][3])/3+np.array(off);d=(J[2][0]+np.array(dirn))-c;d/=np.linalg.norm(d);ww=np.cross(d,[0,1,.3]);ww/=np.linalg.norm(ww);B=np.stack([ww,np.cross(d,ww),d])
    def fx(q):q=trimesh.Trimesh((np.asarray(q.vertices)@B+c)*M,q.faces,process=False);q.fix_normals();return q
    O._C['cf']=[('cf',fx(lathe([(0,-.16),(.048,-.16),(.050,.0),(.050,.22),(0,.22)],20)))]
    dd=sprite([('hw','.',SK,'skin'),('sl','.',SHR,'bone'),('cf','.',hx('4a2008 7a3c10 a85c1e cc8034 e09c50 eeb878 f6d09c fce4c0 fff2dc ffffff ffffff'),'x')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=16,aol=.3,edge=.004)
    P=lambda k:[float(np.ravel(q)[0]) for q in dd['pix'](((c+d*k)*M)[None])];dd['tip']=P(-.16);dd['back']=P(.22);return dd
PC=grip and {2:(40,44,24),3:(46,52,28),4:(56,62,34),5:(60,64,34),1:(11,-5,8)};PS={2:1,3:-2,4:-3,5:-6,1:-40}
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[]
        for y,p,r in((240,30,60),(240,30,20),(240,30,-20),(240,30,100),(210,10,20),(150,20,20),(200,-10,-10),(270,20,0)):o.append(cig(PC,PS,-1,y,p,r,(-.03,.03,0),(-.10,0,.12),w=300,h=300,ext=3.6));print((y,p,r),o[-1]['tip'],o[-1]['back'],flush=True)
        show(o,H_+'t/hand.png',bg=(60,90,90),k=1)
    if 'tray' in sys.argv:
        pr=[(0,.10),(.74,.10),(.84,.14),(.93,.34),(1.0,.40),(1.10,.40),(1.15,.35),(1.12,.12),(1.02,.0),(0,0)];t=lathe(pr,96,'y');v=t.vertices;an=np.arctan2(v[:,2],v[:,0]);r=np.hypot(v[:,0],v[:,2])
        t=trimesh.remesh.subdivide(v,t.faces);t=trimesh.Trimesh(*t,process=False);v=t.vertices.copy();an=np.arctan2(v[:,2],v[:,0]);r=np.hypot(v[:,0],v[:,2]);n=sum(np.exp(-(((an-a+np.pi)%(2*np.pi)-np.pi)/.095)**2) for a in(.55,2.6,-1.57));v[:,1]-=.13*n*(v[:,1]>.30)*(r>.9);t=trimesh.Trimesh(v,t.faces,process=False)
        O._C['tr']=[('tr',t)];d=sprite([('tr','.',CER,'cartilage')],w=300,h=220,ext=2.05,cen=(0,.18,0),yaw=0,pitch=34,aon=24,aol=.5,edge=.03);P=d['P'];rr=np.hypot(P[...,0],P[...,2]);d['floor']=d['m']&(rr<.80)&(P[...,1]<.20)
        c=d['pix'](np.array([[0,.10,0]]));pickle.dump(dict(im=d['im'],m=d['m'],floor=d['floor'],P=P.astype(np.float16),c=[float(np.ravel(q)[0]) for q in c],s=d['view']['s']),open(H_+'a/tray.pkl','wb'));show([d],H_+'t/tray.png',bg=(120,70,60),k=2)
    if 'final' in sys.argv:
        d=cig(PC,PS,-1,240,30,122,(-.03,.03,0),(-.10,0,.12),w=420,h=440,ext=2.75,cen=(.55,.12,0));print(d['tip'],d['back']);pickle.dump(dict(im=d['im'],m=d['m'],tip=d['tip'],back=d['back']),open(H_+'a/cig.pkl','wb'));show([d],H_+'t/hand.png',bg=(60,90,90),k=1)
