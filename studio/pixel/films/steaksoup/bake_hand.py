"""his right hand with a fork / a spoon, burgundy sleeve"""
import sys;sys.path[:0]=['/home/claude/px/vid/zigzags','/home/claude/px/mesh']
from bake_ph import *
A='/home/claude/px/vid/steaksoup/a/';T_='/home/claude/px/vid/steaksoup/t/'
SKN_=hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc fffaee')
BURG=hx('14060e 260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98 f0c6c0 fff0ea')
SIL=hx('12141e 262c3c 424e62 64748a 8898ac acbaca ccd8e2 e6eef4 ffffff ffffff ffffff')
def tube(P,R,k=12,fl=1.):
    P=np.array(P,float);V=[];n=len(P)
    for i in range(n):
        t=P[min(n-1,i+1)]-P[max(0,i-1)];t/=np.linalg.norm(t);a=np.cross(t,[0,1,0.]);a/=np.linalg.norm(a)+1e-9;b=np.cross(a,t);r=R[i] if hasattr(R,'__len__') else R;rx,ry=(r if hasattr(r,'__len__') else (r,r*fl))
        for q in np.linspace(0,2*np.pi,k,endpoint=False):V.append(P[i]+a*rx*np.cos(q)+b*ry*np.sin(q))
    F=[]
    for i in range(n-1):
        for j in range(k):p,q=i*k+j,i*k+(j+1)%k;F+=[(p,q,p+k),(q,q+k,p+k)]
    V+=[P[0],P[-1]];c=len(V)-2
    for j in range(k):F+=[(c,(j+1)%k,j),(c+1,(n-1)*k+j,(n-1)*k+(j+1)%k)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
def cutlery(kind):
    """along +z = toward the hand; working end at z=-T ; flat side normal = y"""
    z=np.linspace(-.42,1.05,30);M=[tube([(0,.03*np.sin(max(0,-(q))*3),q) for q in z],[(.030+.040*np.clip((q-.2)/.8,0,1),.020) for q in z],12)]
    if kind=='fork':
        M.append(tube([(0,.03,-.40),(0,.02,-.50),(0,-.005,-.62),(0,-.02,-.72)],[(.03,.02),(.09,.018),(.145,.018),(.15,.016)],14))
        for x in(-.12,-.04,.04,.12):M.append(tube([(x,-.02,-.70),(x,-.02,-.86),(x,.0,-1.0),(x*.98,.035,-1.12)],[(.024,.017),(.022,.016),(.019,.014),(.005,.005)],8))
    else:
        s=trimesh.creation.icosphere(4);v=np.asarray(s.vertices).copy();u=v[:,1]>-.05;v[:,1]=np.where(u,-.05-(1-np.hypot(v[:,0],v[:,2])**2)*.35,v[:,1]*.5);v=v*np.array([.24,.24,.34]);M.append(trimesh.Trimesh(v+np.array([0,.03,-.74]),s.faces,process=False))
    return trimesh.util.concatenate(M)
def grip(kind,yaw,pitch,roll,spin,dirn=(-.10,0,.12),off=(-.03,.03,0),**k):
    m,J=norm(*hand(PC,PS));sl=sleeve(m,-.55);mir=-1;MM=np.array([mir,1,1.])
    O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*MM,m.faces[:,::-1],process=False))];O._C['sl']=[('sl',trimesh.Trimesh(sl.vertices*MM,sl.faces[:,::-1],process=False))]
    c=(J[1][3]+J[2][3]+J[3][3])/3+np.array(off);d=(J[2][0]+np.array(dirn))-c;d/=np.linalg.norm(d);w=np.cross(d,[0,1,.3]);w/=np.linalg.norm(w);u=np.cross(w,d);a=np.radians(spin);w,u=w*np.cos(a)+u*np.sin(a),u*np.cos(a)-w*np.sin(a);B=np.stack([w,u,d])
    q=cutlery(kind);q=trimesh.Trimesh((np.asarray(q.vertices)@B+c)*MM,q.faces,process=False);q.fix_normals();O._C['ct']=[('ct',q)]
    dd=sprite([('hw','.',SKN_,'skin'),('sl','.',BURG,'bone'),('ct','.',SIL,'cartilage')],w=k.get('w',520),h=k.get('h',440),ext=k.get('ext',3.6),cen=k.get('cen',(.25,.12,0)),yaw=yaw,pitch=pitch,roll=roll,aon=16,aol=.3,edge=.004)
    L=-1.10 if kind=='fork' else -.74;tip=dd['pix']((c+d*L)*MM);dd['tip']=(float(tip[0]),float(tip[1]));dd['ct']=dd['pid']==2;return dd
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[]
        for y,p,r,s in((240,30,60,0),(240,30,60,45),(240,30,60,90),(240,30,60,135),(220,45,50,90),(255,20,60,90)):
            d=grip('fork' if len(o)!=1 else 'spoon',y,p,r,s);print(d['tip']);o.append(d)
        show(o[:3]+[],T_+'hand1.png',bg=(60,90,90),k=1);show(o[3:],T_+'hand2.png',bg=(60,90,90),k=1)
    else:
        o={}
        for k,a in(('fork',eval(sys.argv[1])),('spoon',eval(sys.argv[2]))):d=grip(k,*a);o[k]=dict(im=d['im'],m=d['m'],tip=d['tip'],ct=d['ct'])
        pickle.dump(o,open(A+'hand.pkl','wb'));show([dict(im=v['im'],m=v['m']) for v in o.values()],T_+'hand.png',bg=(60,90,90),k=1)
