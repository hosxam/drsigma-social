from geope import *
import geope,time
t=time.time()
HJ=hx('2a2c40 42465e 5e647e 7c849c 9aa2b6 b6bdcc ced3de e0e4ea eff1f4 fafbfc ffffff')
geope.TUc=hx('181a2c 262a40 383e58 4c5470 626c88 7a849e 949db2 aeb6c6 c8ced8 e0e4ea f4f6f8')
GN=hx('2a0412 4c0a20 741432 9c2246 c2385c de5876 f07e92 faa4ac fcc6c4 fee2dc fff6f2')
TR=GN
def bend(v,psi,phi):
    x,y,z=v.T;w=np.clip((y+.05)/.16,0,1);w=w*w*(3-2*w);a=np.radians(psi)*w;l=np.clip((.02-y)/.16,0,1);l=l*l*(3-2*l);b=np.radians(phi)*l;dy,dz=y,z+.09
    y1=dy*np.cos(a)-dz*np.sin(a);z1=dy*np.sin(a)+dz*np.cos(a);y2=y1*np.cos(b)+z1*np.sin(b);z2=-y1*np.sin(b)+z1*np.cos(b);return np.stack([x,y2,z2-.09],1)
def arms(v):
    v=v.copy();x,y,z=v.T;w=np.clip((np.abs(x)-.17)/.05,0,1)*(y<.6)*(y>-.3);s=np.sign(x);dx=np.abs(x)-.19;dy=y-.52;a=np.radians(20);X=.19+dx*np.cos(a)+dy*np.sin(a);Y=.52-dx*np.sin(a)+dy*np.cos(a);X=np.maximum(X,.19);v[:,0]=np.where(w>0,s*(np.abs(x)*(1-w)+X*w),x);v[:,1]=y*(1-w)+Y*w;return v
def nod(v,deg):
    y=v[:,1];w=np.clip((y-.60)/.10,0,1);a=np.radians(deg)*w;dy,dz=v[:,1]-.64,v[:,2]+.05;o=v.copy();o[:,1]=.64+dy*np.cos(a)-dz*np.sin(a);o[:,2]=-.05+dy*np.sin(a)+dz*np.cos(a);return o
def body(psi,phi,nd=0,**k):
    B=lambda f:(lambda v:bend(nod(arms(f(v)),nd),psi,phi));H_=lambda v,n:bend(nod(arms(hijab(v,n)),nd),psi,phi) if n=='hijab' else v
    return sprite([(D+'skinp.glb','.','skin','skin',B(tuck)),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',B(drape)),(D+'trous.glb','.',TR,'skin',B(lambda v:v))],deform=H_,**k)
def jaw(v,o,n):
    """drop the jaw: chin and lower lip go down"""
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.640)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0125*o*w;v[:,2]-=.003*o*w;return v
if __name__=='__main__':
    k=dict(w=300,h=300,ext=1.72,cen=(0,.10,.0),yaw=66,roll=90,aol=.08)
    if 'body' in sys.argv:
        o=[]
        for i in range(12):
            q=i/11;d=body(68*q,0,14*q,aon=14,**k);o.append((d['im'],d['m']));print(i,time.time()-t,flush=True)
        st=[]
        for i in range(6):
            q=i/5;d=body(38*(1-q),0,10*(1-q),w=200,h=400,ext=1.80,cen=(0,.05,0),yaw=52,roll=0,aol=.08,aon=14);st.append((d['im'],d['m']))
        pickle.dump(dict(bed=o,st=st),open(D+'body.pkl','wb'));show([dict(im=a,m=m) for a,m in(o[0],o[6],o[11],st[0],st[5])],'/home/claude/px/vid/dammedkidney/t/b1.png',k=1)
    if 'face' in sys.argv:
        o=[];R=[]
        for i in range(6):
            q=i/5;d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.36,cen=(-.004,.690,0),yaw=8,pitch=0,aon=16,deform=lambda v,n:hijab(jaw(v,q,n),n)))
            o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));R.append(d);print('f',i,time.time()-t,flush=True)
        pickle.dump(o,open(D+'face.pkl','wb'));show([R[0],R[5]],'/home/claude/px/vid/dammedkidney/t/f1.png',k=2)
