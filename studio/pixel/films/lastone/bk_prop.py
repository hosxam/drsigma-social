"""four plain tablets (no marks), each turning; a glass of water"""
import sys
src=open('/home/claude/px/vid/mondaytablet/bk_prop.py').read().split("\no=")[0];exec(src.split("if __name")[0])
import math;HE='/home/claude/px/vid/lastone/'
P['sky']=hx('0a2450 123c80 1c5cb4 2e80dc 52a2f2 82c2fa b0dafe d6eefe f2faff ffffff ffffff');P['yel']=hx('5a3202 8c5606 bc7e0c e0a418 f6c42e fcd854 fee886 fff4b6 fffbe0 ffffff ffffff')
P['pnk']=hx('3c0424 6a0a40 a0165e d02c7e f0509a fb7cb4 fea6cc ffcae0 ffe8f2 ffffff ffffff');P['wht']=hx('4c5468 767e92 a0a8b6 c2c8d2 dce0e6 eef0f2 fafafa ffffff ffffff ffffff ffffff')
rz=lambda a:(lambda c,s:np.array([[c,-s,0],[s,c,0],[0,0,1]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
def caplet(a=.62,b=.30,c=.22):
    v=np.asarray(sph.vertices);x=v[:,0]*b+np.sign(v[:,0])*(a-b)*np.clip(np.abs(v[:,0])*5,0,1);return tm.Trimesh(np.stack([x,v[:,1]*b,np.sign(v[:,2])*np.abs(v[:,2])**.7*c],1),sph.faces,process=False)
def oval():v=np.asarray(sph.vertices);return tm.Trimesh(np.stack([v[:,0]*.54,v[:,1]*.36,np.sign(v[:,2])*np.abs(v[:,2])**.7*.22],1),sph.faces,process=False)
def crop(d):
    ys,xs=np.nonzero(d['m']);h,w=d['m'].shape;cy,cx=h/2,w/2;s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));return dict(im=d['im'][s],m=d['m'][s],off=(xs.min()-cx,ys.min()-cy))
K=dict(w=150,h=150,ext=1.6,aon=16,edge=.09)
# lying flat on a table seen from 32 degrees above = tip -58 about x ; 12 tumbling steps
o={}
S=dict(b=(lambda:tablet(.42,.13),'sky',18),y=(oval,'yel',-20),w=(caplet,'wht',14),p=(lambda:tablet(.33,.17),'pnk',-30))
for n,(f,p,a) in S.items():
    m=f();o[n]=[crop(shot([(T(m,R=Rx(-58+q)@rz(a)),p,'cartilage')],**K)) for q in range(0,360,30)]
    o[n+'f']=crop(shot([(T(m,R=Rx(-24)@rz(a)),p,'cartilage')],**dict(K,w=240,h=240)))
pickle.dump(o,open(HE+'a/prop.pkl','wb'))
def pad(d,n=150):
    im=np.zeros((n,n,3),np.uint8);m=np.zeros((n,n),bool);h,w=d['m'].shape;im[:h,:w]=d['im'];m[:h,:w]=d['m'];return dict(im=im,m=m)
show([pad(o[n][i]) for n in 'bywp' for i in(0,3)]+[pad(o[n+'f'],240) for n in 'bywp'],HE+'t/p.png',bg=(60,110,100),k=1)
