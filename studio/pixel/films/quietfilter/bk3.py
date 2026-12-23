from legskin import *
import time;t0=time.time();Q='/home/claude/px/vid/quietfilter/'
BP=hx('1c2848 34486e 54709a 7c98bc a2bcd6 c2d8e8 dcecf4 f0f8fc ffffff ffffff ffffff')
f=foot();print('foot',time.time()-t0,flush=True)
import organ as OO
cat=trimesh.util.concatenate
OO._C['ft']=[('ft_'+k,m) for k,m in f.items()];OO._C['tb']=[('tib',TIB),('fib',FIB)];sk=mhleg();OO._C['sk']=[('sk',sk)]
c=dict(cen=(.235,-.795,.035),ext=.30,w=300,h=520,yaw=-52,pitch=8,aol=.02)
b=sprite([('ft','.',BP,'bone'),('tb','.',BP,'bone')],aon=18,**c);s=sprite([('sk','.','skin','skin')],aon=10,**c);J=np.stack(b['pix'](np.array([[.24,-.823,.012]])),1)[0]
V=s['view'];nz=None
pickle.dump(dict(b=dict(im=b['im'],m=b['m']),s=dict(im=s['im'],m=s['m']),J=J),open(Q+'a/ankle.pkl','wb'));print('ankle',J,time.time()-t0,flush=True)
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
# bowel, six squeezes travelling along
CB=dict(cen=(.005,.165,.03),ext=.42,w=260,h=300,yaw=0,pitch=2,aol=.03,aon=16);o=[]
for i in range(8):
    ph=i/8*2*np.pi
    def df(v,n):
        c_=np.array([.005,.15,.04]);a=np.sin(ph-(v[:,1]*30+v[:,0]*14));k=.055*a+.03*np.sin(ph);return c_+(v-c_)*(1-k[:,None]*np.array([1,.8,.5]))
    o.append({k:x for k,x in sprite([('colon','(?<!appendix)$','colon','haustra'),('sbowel','jejunum|ileum','gut','tube')],deform=df,**CB).items() if k in('im','m')})
print('gut',time.time()-t0,flush=True)
BV='bv.glb'
KK=[('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe'),(BV,'renal_artery','artery','smooth'),(BV,'renal_vein|inferior_vena','vein','smooth')]
CK=dict(cen=(.005,.29,.0),ext=.30,w=300,h=300,yaw=0,pitch=0,aol=.03,aon=16);k2=sprite(KK,**CK)
c=dict(cen=(.055,.303,-.01),ext=.215,w=300,h=520,yaw=0,pitch=2,aol=.03,aon=22);k1=sprite([KK[0]]+KK[2:],**c);cut=sprite([('k1.glb','pyramid|papilla',hx('1c0a2c 3a1650 5e2878 8640a0 aa62c0 c888d8 e0aeea f0d0f6 faeafc ffffff ffffff'),'tube')],**c)
g=lambda d:dict(im=d['im'],m=d['m']);pickle.dump(dict(gut=o,kk=g(k2),k1=g(k1),cut=g(cut)),open(Q+'a/org.pkl','wb'));print(time.time()-t0)
L=[(b['im'],b['m']),(s['im'],s['m']),(o[0]['im'],o[0]['m']),(o[4]['im'],o[4]['m']),(k2['im'],k2['m']),(k1['im'],k1['m']),(cut['im'],cut['m'])]
r=[np.pad(np.where(m[...,None],i,90),((0,520-i.shape[0]),(0,0),(0,0))) for i,m in L];cv2.imwrite(Q+'t/o.png',np.concatenate(r,1)[...,::-1].astype(np.uint8))
