"""woman (hijab, clothes, posable hand) for the anaphylaxis film"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
from organ import *
import organ as O
D='/home/claude/px/vid/twoexits/a/'
HJ=hx('0a1a22 0f2a34 163e48 1f5660 2c717a 3f8f94 5cacae 82c6c4 aadedb d2f0ec f2fcfa')
TU=hx('1c0d24 2e1638 43224e 5a3166 73447e 8c5c96 a678ae c096c6 d8b6dc ecd6ee faf0fa')
TR=hx('12121e 1c1e2e 282c42 373d58 495170 5e688a 7782a4 949fbe b4bdd6 d4daea f0f3fa')
LID=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda ffffff')
src=open('hand.py').read().split("if __name__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};os.chdir('/home/claude/px/mesh');exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
REST=({2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)},{2:5,3:1,4:-3,5:-7,1:0})
def mixp(a,b,k):return ({f:tuple(x*(1-k)+y*k for x,y in zip(a[0][f],b[0][f])) for f in a[0]},{f:a[1][f]*(1-k)+b[1][f]*k for f in a[1]})
def frame3(u,d):
    u=np.array(u,float);u/=np.linalg.norm(u);d=np.array(d,float);d-=u*(d@u);d/=np.linalg.norm(d);return np.stack([u,d,np.cross(u,d)])
def place(m,I,wr,u,d,sc=.092,mir=1):
    """rigid: hand coords -> body. u finger direction, d dorsal direction"""
    A=frame3(I['u'],-I['n']);B=frame3(u,d)
    if mir<0:A[2]*=-1
    f=lambda p:((np.asarray(p)-I['wr'])@A.T)*sc@B+np.array(wr);return trimesh.Trimesh(f(m.vertices),m.faces,process=False),f
def write(name,m):m.export(D+name+'.glb');O._C.pop(D+name+'.glb',None);return D+name+'.glb'
def skf():return [x for _,x in load('hra/skinf.glb')][0]
def cloth():
    m=skf();m=trimesh.Trimesh(m.vertices,m.faces,process=True);c=m.triangles_center;N=m.vertex_normals
    def sh(k,off,out,it):
        q=trimesh.Trimesh(m.vertices+N*off,m.faces[k],process=False);q.remove_unreferenced_vertices();trimesh.smoothing.filter_laplacian(q,lamb=.6,iterations=it);write(out,q);print(out,q.bounds.round(3).tolist())
    y,x=c[:,1],np.abs(c[:,0])
    hand=(x>.335)&(y<.12)&(y>-.2)
    sh((y<.66)&(y>-.16)&~((x>.36+.0*(y))&(y<.085)),.014,'tunic',50)
    sh((y<-.125)&(y>-.70)&(x<.24),.010,'trous',40)
    q=trimesh.Trimesh(m.vertices,m.faces[(y>.635)|hand|(y<-.66)],process=False);q.remove_unreferenced_vertices();write('skinp',q)
def hijab(v,n):
    """drape: cover the ears, pull the edge to the face, add folds"""
    if n=='VH_F_skin':return tuck(v)
    if n not in('hijab','HJ'):return v
    v=v.copy();x,y,z=v.T
    a=x/.056;b=(y-.757)/.080;f=np.sqrt(a*a+b*b);front=np.clip((z+.055)/.05,0,1)
    w=np.clip(1-(f-1)/.32,0,1)*front;cx,cz=0,-.055;dx,dz=x-cx,z-cz;r=np.hypot(dx,dz)+1e-9
    # volume over the ears / jaw
    th=np.arctan2(dx,dz);Rx=np.interp(y,[.60,.64,.68,.72,.78,.83,.90],[.150,.098,.094,.099,.101,.096,.0]);Rz=np.interp(y,[.60,.64,.68,.72,.90],[.13,.112,.112,.0,.0])
    R0=1/np.sqrt((np.sin(th)/np.maximum(Rx,1e-4))**2+(np.cos(th)/np.maximum(np.maximum(Rz,.08),1e-4))**2);side=np.clip(np.abs(np.sin(th))*1.6-.3,0,1);low=np.clip((.70-y)/.03,0,1);R1=np.maximum(r,R0*np.maximum(side,low)+r*(1-np.maximum(side,low)));R1=np.where(y<.87,R1,r)
    # folds: arcs that wrap from one side of the face under the chin to the other shoulder
    q=f*10.5+1.6*np.sin(th*1.3+.6)+x*16;am=.0034*np.clip((f-1.12)/.25,0,1)*np.clip(1.9-f*.35,0,1);fo=np.sin(q*2.1)+.45*np.sin(q*4.3+1.1);am*=1+1.3*np.clip((.70-y)/.05,0,1)
    R2=R1+am*fo-.0125*w
    v[:,0]=cx+dx/r*R2;v[:,2]=cz+dz/r*R2;return v
from scipy.interpolate import PchipInterpolator as _PI
def SI(y,a,b):return gaussian_filter1d_(np.clip(y,a[0],a[-1]),a,b)
def gaussian_filter1d_(y,a,b):
    g=np.linspace(a[0]-.2,a[-1]+.1,700);from scipy.ndimage import gaussian_filter1d as G;return np.interp(y,g,G(np.interp(g,a,b),26))
def drape(v,n=''):
    v=v.copy();x,y,z=v.T;a=SI(y,[-.2,.0,.2,.45,.58,.66],[.235,.215,.18,.172,.150,.11]);b=SI(y,[-.2,.0,.2,.40,.50,.60,.66],[.150,.148,.140,.150,.144,.108,.07]);cz=-.06
    t=(np.abs(x)<a*.985)&(z>cz)&(y<.64);zp=cz+b*np.sqrt(np.clip(1-(x/a)**2,0,1));w=np.clip((a*.985-np.abs(x))/.025,0,1)*np.clip((.64-y)/.05,0,1);v[:,2]=np.where(t,z*(1-w)+zp*w,z)
    fo=(.0036*np.sin(x*72+np.sin(y*9)*1.6)+.002*np.sin(x*140+y*20))*np.clip((.60-y)*3,0.1,1);v[:,2]+=fo*(z>cz-.03);v[:,0]=x*(1+.10*np.clip((.12-y)/.2,0,1)*(np.abs(x)<.26));return v
def tuck(v):
    """shrink the skin that is under cloth so nothing pokes through"""
    v=v.copy();x,y,z=v.T;f=np.sqrt(((x+.004)/.064)**2+((y-.752)/.088)**2);f=np.where(z<-.06,2.,f);w=np.clip((f-1.06)/.25,0,1)*(y>.60);s=1-.16*w;v[:,0]=x*s;v[:,2]=-.055+(z+.055)*s;b=np.clip((.62-y)/.04,0,1)*(np.abs(x)<.22)*(y>-.3);v[:,2]-=.10*b;return v
def lips(v,sw=0.,sm=0.):
    x,y,z=v.T;mx=-.0075;my=.6985;fr=z>.0;u=(x-mx)/.030;a=np.clip(1-u*u,0,1)**.8*fr;up=np.exp(-((y-my-.0065)/.0065)**2)*(y>my-.0004);lo=np.exp(-((y-my+.0085)/.0075)**2)*(y<=my);d=np.zeros_like(v);d[:,2]+=a*(up*.0075+lo*.0085)*sw;d[:,1]+=a*(up*.0030-lo*.0036)*sw
    ck=np.exp(-(((np.abs(x-mx)-.036)/.020)**2+((y-.722)/.022)**2))*fr;d[:,2]+=ck*(.004*sw+.0035*sm);d[:,1]+=ck*.002*sm
    c=np.exp(-(((np.abs(x-mx)-.028)/.013)**2+((y-my)/.012)**2))*fr;d[:,1]+=c*.0055*sm;d[:,0]+=c*.0030*sm*np.sign(x-mx);d[:,2]-=c*.001*sm;return v+d
def sleeve(m,I,f0,off=.10,a0=-.18,wd=.05):
    """loose sleeve over the forearm: faces behind the wrist, pushed out"""
    c=(m.triangles_center-I['wr'])@I['u'];q=trimesh.Trimesh(m.vertices+m.vertex_normals*off,m.faces[c<a0],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-I['wr'])@I['u'];v+=q.vertex_normals*(.03*np.sin(al*16)+.02*np.sin(al*31+1))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=4);return q
def fix(d,iname='VH_F_skin'):
    """under-scarf: skin outside the face opening becomes cloth"""
    im,P=d['im'],d['P'];k=d['pid']==d['names'].index(iname);x,y,z=P[...,0],P[...,1],P[...,2];f=np.sqrt(((x+.004)/.064)**2+((y-.752)/.088)**2);top=y>.822-3.2*(x+.004)**2
    j=k&((f>1)|top)&(y>.62);d['face']=k&~j;g=im@np.array([.3,.59,.11])/255.;h,w=g.shape;pal=TUc;q=pal[np.clip(np.floor(np.clip(g*.62+.04,0,.99)*len(pal)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.75),0,len(pal)-1).astype(int)];im[j]=q[j]
    e=k&~j&(np.roll(j,1,0)|np.roll(j,1,1)|np.roll(j,-1,1));im[e]=(40,10,18);return d
TUc=hx('061014 0a1c24 102c36 183e4a 22525e 2e6872 3e8088 549a9e 74b4b4 9accca c4e4e0')
if __name__=='__main__':cloth()
