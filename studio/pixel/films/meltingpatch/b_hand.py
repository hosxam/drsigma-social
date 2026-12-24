"""gloved right hand with a white coat sleeve, reaching in from the right"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
OUT='/home/claude/px/vid/meltingpatch/';T='test' in sys.argv
GL=hx('1c0a34 30124e 4a1e72 662e96 8244b4 9c60ca b480dc caa2ea dec4f4 f0e2fc ffffff');CT=hx('2a3450 445070 646f8e 8890aa a8b0c4 c4cad8 dadee8 ebeef4 f7f9fc ffffff ffffff');SCR=hx('04181a 08282a 0c3c3c 125450 1a6e66 268a7c 40a694 66c0ac 94d8c6 c4ece0 f0fbf6')
src=open('/home/claude/px/mesh/hand.py').read().split("if __na"+"me__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T
    return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()}
def loft(R):
    n=len(R[0]);V=np.concatenate(R);F=[]
    for j in range(len(R)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
def sleeve(r0,r1,y0,y1,sc=0):
    th=np.linspace(0,2*np.pi,60,endpoint=False);R=[]
    for u in np.linspace(0,1,50):
        y=y0+(y1-y0)*u;r=r0+(r1-r0)*u;w=.022*np.sin(u*26+2*np.sin(th))+.014*np.sin(u*51-3*np.cos(th));w=w*min(1,u*6);R.append(np.stack([(r+w)*np.cos(th)*1.08,np.full(60,y),(r+w)*.86*np.sin(th)],1))
    q=R[0].copy();q[:,0]*=.80;q[:,2]*=.80;q[:,1]-=.25;return loft([q,R[0]*np.array([.95,1,.95])]+R)
P_ose=dict(reach=({2:(8,12,8),3:(40,52,30),4:(50,58,32),5:(54,60,34),1:(14,34,34)},{2:4,3:0,4:-3,5:-6,1:-12}),
 open=({2:(12,18,12),3:(16,22,14),4:(20,26,16),5:(24,28,18),1:(-2,10,12)},{2:9,3:2,4:-5,5:-12,1:4}),
 grab=({2:(40,34,18),3:(44,36,20),4:(48,38,22),5:(52,42,24),1:(6,20,22)},{2:5,3:1,4:-3,5:-7,1:-12}))
if __name__=='__main__':
    o={};Z=[]
    for n,(c,s) in P_ose.items():
        m,J=hand(c,s);tip=J[2][3]
        if n=='reach':print({k:np.round(v[3],2).tolist() for k,v in J.items()},m.bounds.round(2).tolist())
        v=np.asarray(m.vertices);c0=v[np.abs(v[:,1]+.40)<.05].mean(0);c1=v[np.abs(v[:,1]+1.9)<.08].mean(0);sh=lambda q:trimesh.Trimesh(np.asarray(q.vertices)+np.where(np.ones((len(q.vertices),1))>0,(c0+(c1-c0)*((-.40-np.asarray(q.vertices)[:,1:2])/1.5))*np.array([1,0,1]),0),q.faces,process=False)
        k=m.triangles_center[:,1]>-.75;m=trimesh.Trimesh(m.vertices,m.faces[k],process=False);O._C['g']=[('g',m)];O._C['s']=[('s',sh(sleeve(.33,.46,-.42,-4.2)))];O._C['s2']=[('s2',sh(sleeve(.255,.27,-.24,-1.)))]
        d=sprite([('g','.',GL,'skin'),('s2','.',SCR,'bone'),('s','.',CT,'bone')],w=360,h=260,ext=2.6,cen=(-.05,-.05,.2),yaw=180+Y_ if (Y_:=-22) else 0,pitch=0,roll=78,aon=6 if T else 22,aol=.3,edge=.004)
        o[n]=dict(im=d['im'],m=d['m'],tip=tuple(float(q) for q in d['pix'](tip)),tips={k:tuple(float(q) for q in d['pix'](v[3])) for k,v in J.items()});a=d['im'].copy();a[~d['m']]=(40,80,60);x,y=map(int,o[n]['tip']);cv2.circle(a,(x,y),3,(255,255,0),-1);Z.append(a)
    if not T:pickle.dump(o,open(OUT+'a/hand.pkl','wb'))
    cv2.imwrite(OUT+'t/hand.png',np.concatenate(Z,1)[...,::-1])
