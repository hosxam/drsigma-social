
import sys;sys.path.insert(0,'/home/claude/px/vid/twistedlamp')
from body import *
import time
BEL=dict(shL=(24.8,0,-5.0),elL=(-102.6,-68.7,0),shR=(23.4,0,6.4),elR=(-108.7,70.6,0))
LEG=dict(hipL=(-86,0,-2),hipR=(-86,0,2),knL=(84,0,0),knR=(84,0,0))
SIT=dict(BEL,**LEG,waist=(8,0,0),neck=(8,0,0))
FOLD=dict(BEL,**LEG,waist=(38,0,0),neck=(12,0,8))

def mix(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
K=dict(cen=(0,.12,.15),ext=1.75,w=300,h=420,pitch=8,aol=.1,aon=16)
def shot(p,yaw=30,**k):d=face(sprite(CLOTH,yaw=yaw,deform=poser(p),**dict(K,**k)),p);return {a:b for a,b in d.items() if a in('im','m')}
SIT0=dict(SIT,waist=(2,0,0),neck=(4,0,0));SHY=dict(SIT,waist=(20,0,-4),neck=(20,-46,0));UP=dict(SIT,waist=(4,0,0),neck=(-8,26,0))
VO1=dict(FOLD,waist=(40,0,0),neck=(10,0,0));VO2=dict(FOLD,waist=(56,0,0),neck=(26,0,0))
B={'fold':lambda:[shot(mix(SIT0,FOLD,q*q*(3-2*q))) for q in np.linspace(0,1,14)],
'hurt':lambda:[shot(mix(FOLD,dict(FOLD,waist=(43,0,3),neck=(12,0,2)),.5-.5*np.cos(i/8*6.283))) for i in range(8)],
'shy':lambda:[shot(mix(FOLD,SHY,q)) for q in np.linspace(0,1,6)]+[shot(dict(SHY,waist=(20+2*np.sin(i/6*6.283),0,-4))) for i in range(6)],
'vom':lambda:[shot(mix(VO1,VO2,q),64) for q in np.linspace(0,1,6)],
'up':lambda:[shot(dict(UP,waist=(4+1.6*np.sin(i/6*6.283),0,0))) for i in range(6)]}
if __name__=='__main__':
    for k in(sys.argv[1:] or B):
        t=time.time();d=B[k]();pickle.dump(d,open(HERE+'a/'+k+'.pkl','wb'));print(k,time.time()-t,flush=True)
    show([pickle.load(open(HERE+'a/'+k+'.pkl','rb'))[i] for k,i in(('fold',0),('fold',13),('shy',8),('vom',0),('vom',5),('up',0))],'/tmp/bk.png',k=1)
    d=pickle.load(open('/home/claude/px/vid/pe/a/body.pkl','rb'));show([dict(im=a,m=m) for a,m in d['st']],'/tmp/mo.png',k=1)
