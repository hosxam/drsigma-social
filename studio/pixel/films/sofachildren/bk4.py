"""small paper cup with tablets; coffee table with two medicine boxes"""
from bk1 import *
from kit import VT,txt
import os
def one(d):ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=d['im'][a:b,c:e],m=d['m'][a:b,c:e],o=(c,a))
o={}
th=np.linspace(0,2*np.pi,48,endpoint=False);R=lambda q,y:np.stack([(q+.004*np.sign(np.sin(th*24)))*np.sin(th),np.full(48,y),(q+.004*np.sign(np.sin(th*24)))*np.cos(th)],1)
cup=loft([R(.001,0),R(.100,0),R(.145,.17),R(.150,.17),R(.150,.163),R(.138,.16),R(.095,.02),R(.001,.02)])
def tb(c,rx,rz):
    m=trimesh.creation.cylinder(radius=.052,height=.026,sections=32);v=np.asarray(m.vertices)@rot(90+rx,0,rz).T+np.array(c);return flat(trimesh.Trimesh(v,m.faces,process=False))
C=camera(-10,24,390,(0,.09,0));d=render([(cup,None,Q['white'],'x','cup'),(cat(tb((-.05,.15,.0),12,8),tb((.055,.155,-.02),-10,-14),tb((.0,.165,.055),16,4)),None,Q['cream'],'gloss','tab')],C,150,130,aon=16,aol=.2,edge=.01,line=(24,14,34));o['cup']=one(d)
TC=camera(-14,17,400,(.0,.14,0));SKN_=[]
def box(y,z,yaw,pal,nm):
    b=BX(-.235,.235,0,.17,-.075,.075);R0=rot(0,yaw,0);T=np.array([0,y,z]);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R0.T+T,m.faces,process=False);return [(f(b),None,Q['white'],'x','box'),(f(BX(-.236,.236,-.0005,.030,-.076,.076)),None,Q[pal],'x','band'),(f(BX(-.236,-.200,.03,.1705,-.076,.076)),None,Q[pal],'x','band2')],[f(BX(-.195,.232,.045,.155,.0755,.076)).vertices,R0,T]
def boxs(y,z,yaw,pal,nm):
    P,(q,R0,T)=box(y,z,yaw,pal,nm);d=render(P,TC,aon=14,aol=.2,edge=.01,line=(24,14,34));w=TC;cn=np.array([(-.196,.142,.0755),(.230,.142,.0755),(-.196,.046,.0755)])@R0.T+T;s=proj(TC,cn)[:,:2].astype(np.float32);A=np.zeros((36,168,3),np.uint8);txt(A,(84,18),nm,VT(32),(255,255,255),'mm');M=cv2.getAffineTransform(np.float32([[0,0],[168,0],[0,36]]),s);k=cv2.warpAffine(A[...,0],M,(300,520),flags=0)>128;d['im'][k]=(30,26,60);return one(d)
T=[(BX(-2,2,-.06,0,-.42,.62),None,Q['wood'],'wood','top'),(BX(-2,2,-.10,-.06,-.40,.60),None,Q['wood'],'wood','rim')]
d=render(T+plate(np.array([.10,0,-.24]),.13)[:2],TC,aon=16,aol=.25,edge=.012,line=(24,10,26));r=pickle.load(open(ME+'a/dau.pkl','rb'))['bg'].astype(np.float32);bg=cv2.GaussianBlur(r,(0,0),6);b=bb_(520,300);bg=(np.floor(bg*.80/16+b[...,None]+.5)*16).clip(0,255).astype(np.uint8);k=d['m'];z=d['im'].astype(float)*np.array([1.06,.94,.92]);bg[k]=z.clip(0,255).astype(np.uint8)[k]
o['table']=bg;o['b1']=boxs(0,.16,6,'aqua','DONEPEZIL');o['b2']=boxs(.1705,.155,-5,'coral','RIVASTIGMINE')
save('prop',o);q=o['table'].copy();q=paste(paste(q,o['b1']),o['b2']);z=np.zeros((520,300,3),np.uint8)+90;z[:o['cup']['m'].shape[0],:o['cup']['m'].shape[1]]=o['cup']['im'];look('prop',[q,z],1)
