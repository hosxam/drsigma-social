"""the doctor close: magenta scarf, white coat; with and without a phone at her ear; jaw 0..1"""
import sys;sys.path.insert(0,'/home/claude/px/vid/halfsentence')
from geope import *
import geope,time
T='test' in sys.argv;t0=time.time();BR='/home/claude/px/vid/halfsentence/'
ex=open('/home/claude/px/vid/turnedpage/bake_face.py').read();exec(ex[ex.index('def jaw('):ex.index("if __name__")])
SKD=hx('30120c 542218 7e3e28 a45e40 c07c58 d69a74 e8b892 f4cfae fce4cc fff4e6 ffffff')
HJM=hx('24041c 40082e 600e42 821858 a4286e c23e84 d85e9a e884b2 f4aecc fbd6e4 fff2f8')
geope.TUc=hx('14021a 240630 3a0e4a 541a66 6e2a82 8a409c a65eb4 c084ca dcb0e0 f0d8f2')
COAT=hx('3a3a58 565876 767994 989bb2 b6b9ca cfd2de e4e6ee f1f2f7 fafbfd ffffff ffffff');PH=hx('06060c 0e0e18 181826 242436 343448 484860 60607a 7e7e98 a0a0b6 c8c8d6 f0f0f6')
def rbx(x0,x1,y0,y1,z0,z1,r):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(4):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
def phone():
    b=rbx(-.0045,.0045,-.075,.075,-.036,.036,.004);U=np.array([-.12,.90,.10]);U/=np.linalg.norm(U);X=np.array([.93,.10,.30]);X-=U*(X@U);X/=np.linalg.norm(X);R=np.stack([X,U,np.cross(X,U)]);c=np.array([.104,.728,.012]);return trimesh.Trimesh(np.asarray(b.vertices)@R+c,b.faces,process=False),c,R
def handp():
    m,I=hand({2:(30,34,20),3:(34,36,20),4:(38,38,22),5:(40,40,22),1:(10,18,20)},{2:4,3:1,4:-3,5:-7,1:0});b,c,R=phone();u=np.array([-.05,.62,.62]);d=np.array([1.,.12,.05]);wr=c+np.array([.040,-.085,-.050]);h,f=place(m,I,wr,u,d,sc=.092);s=sleeve(m,I,f);return h,trimesh.Trimesh(f(s.vertices),s.faces,process=False),b
def bust(q,ph,yaw):
    L=[('skinf','.',SKD,'skin'),('hijab','.',HJM,'x'),(D+'tunic.glb','.',COAT,'skin',drape)]
    if ph:
        h,s,b=handp();O._C['dh']=[('dh',h)];O._C['ds']=[('ds',s)];O._C['dp']=[('dp',b)];L+=[('dh','.',SKD,'skin'),('ds','.',COAT,'x'),('dp','.',PH,'cartilage')]
    d=fix(sprite(L,300,520,ext=.44,cen=(.026 if ph else 0.,.690,0),yaw=yaw,pitch=0,aon=4 if T else 18,deform=lambda v,n:hijab(jaw(v,q,n),n)))
    # under-dress in teal between the lapels
    P=d['P'];nm=d['names'];k=np.isin(d['pid'],[i for i,n in enumerate(nm) if n not in('VH_F_skin','hijab','HJ','dh','ds','dp')])
    x,y=P[...,0],P[...,1];op=.012+.26*np.clip(y-.46,0,1);g=(d['im']@np.array([.3,.59,.11]))/255;TE=hx('031418 06242a 0a363c 105054 18686a 24827e 389c92 5cb6a6');h_,w_=g.shape;bb=np.tile(B8,(h_//8+1,w_//8+1))[:h_,:w_];i=k&(np.abs(x)<op);d['im'][i]=TE[np.clip(np.floor(g*.8*8+bb*.8),0,7).astype(int)][i];e=k&(np.abs(np.abs(x)-op)<.0014);d['im'][e]=(60,60,90);return d
import facepe as FP
if __name__=='__main__':
    o={}
    for nme,ph,yw in(('ph',1,-14),('li',0,16)):
        o[nme]=[]
        for q in((0,.6) if T else (0,.35,.7,1.) if ph else (0,.35)):d=bust(q,ph,yw);o[nme].append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P']));print(nme,q,round(time.time()-t0,1),flush=True)
    if not T:pickle.dump(o,open(D+'doc.pkl','wb'),4)
    L=[]
    for f,wr in((o['ph'][0],.3),(o['ph'][1],.6),(o['li'][0],.5)):a=FP.paint(f['im'],f['P'],f['face'],o=1.,worry=wr);a[~f['m']]=(200,132,56);L.append(a)
    cv2.imwrite(BR+'t/doc.png',cv2.resize(np.concatenate(L,1),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
