"""the senior doctor running in: posable body of an earlier film, long white coat, teal trousers, dark shoes"""
import math
import sys;sys.path.insert(0,'/home/claude/px/vid/heatstroke')
import body as B
from body import *
D='/home/claude/px/vid/latedip/'
COAT=hx('3c4660 5a6684 7e8cac a2b0cc c2cee2 dae4f0 ecf2f8 f8fcff ffffff ffffff ffffff');TEAL_=hx('04201e 08383a 0e5452 18726c 2a9086 4cae9e 7ecab8 b0e2d2 dcf6ec ffffff');SHOE=hx('08080e 12121c 1e1e2c 2c2c40 40405a 5a5a78 7c7c9c a4a4c0 d0d0e4');BLU_=hx('0a1430 142650 203c78 3258a0 4c78c0 74a0dc a4c6f0 d4e6fc')
tors=lambda c:~isarm(c)
sh=lambda c:(isarm(c)&(c[:,1]>.02))|(tors(c)&(c[:,1]>.03)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))&~((c[:,2]>.0)&(np.abs(c[:,0])<(c[:,1]-.34)*.24)))
P={'d_coat':shell(sh,lambda v:.016+.022*ss_(v[:,1],.24,.10),5),'d_in':shell(lambda c:tors(c)&(c[:,1]>.30)&(c[:,1]<.617)&(c[:,2]>-.02)&(np.abs(c[:,0])<.12),.011,3)}
# skirt of the coat, open at the front
v=SKN.vertices;R=[];th=np.linspace(.42,2*np.pi-.42,60)
for y in np.linspace(.17,-.30,26):
    k=ss_(y,.10,-.30);R.append(np.stack([(.206+.03*k)*np.sin(th)*(1+.03*k*np.sin(th*9)),np.full(60,y),-.012-.05*k+(.156+.03*k)*np.cos(th)*(1+.04*k*np.sin(th*7+1))],1))
n=60;V=np.concatenate(R);F=[]
for j in range(len(R)-1):
    for i in range(n-1):a,b=j*n+i,j*n+i+1;F+=[[a,b,a+n],[b,b+n,a+n],[a,a+n,b],[b,a+n,b+n]]
P['d_skirt']=trimesh.Trimesh(V,np.array(F),process=False)
for k,m in P.items():O._C[k]=[(k,m)]
LAY=[('h_skinc','.',P_['skin'],'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',TEAL_,'bone'),('h_boot','.',SHOE,'bone'),('d_in','.',BLU_,'bone'),('d_coat','.',COAT,'bone'),('d_skirt','.',COAT,'bone')]
def pose(ph):
    s=math.sin(ph);c=math.cos(ph);hip=lambda q:(-34*math.sin(q)-8,0,0);kn=lambda q:(18+62*max(0,math.cos(q+.35))**1.2,0,0)
    return dict(root=(0,.03*abs(math.cos(ph)),0),rroot=(0,0,0),waist=(16,-10*s,0),neck=(-8,8*s,0),hipL=hip(ph),hipR=hip(ph+math.pi),knL=kn(ph),knR=kn(ph+math.pi),anL=(12*c,0,0),anR=(-12*c,0,0),shL=(38*s,0,-8),shR=(-38*s,0,8),elL=(-78,0,0),elR=(-78,0,0))
def dfm(p,ph):
    f=poser(p)
    def go(v,n):
        if n!='d_skirt':return f(v,n)
        q=v.copy();k=ss_(v[:,1],.10,-.30);q[:,2]-=k*(.10+.03*math.sin(2*ph));q[:,0]+=k*.02*math.sin(ph);q[:,1]+=k*.03;w=ss_(v[:,1],.02,.09)[:,None];return (q*(1-w)+f(v,'d_skirt')*w)+(1-w)*np.array(p['root'])
    return go
if __name__=='__main__':
    o=[]
    for i in range(8):p=pose(2*np.pi*i/8);d=face(sprite(LAY,cen=(0,-.02,0),ext=2.0,yaw=-58,pitch=4,w=260,h=340,aol=.1,aon=20,deform=dfm(p,2*np.pi*i/8)),p);o.append((d['im'],d['m']))
    pickle.dump(o,open(D+'a/run.pkl','wb'));show([dict(im=a,m=m) for a,m in o],D+'tmp/run.png',k=1,bg=(40,90,80))
