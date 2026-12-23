"""her lower leg (trouser leg rolled up, violet), and the shirt button from many angles"""
import sys,time,pickle;t0=time.time()
exec(open('/home/claude/px/vid/heatstroke/body.py').read().split("if __name__=='__main__'")[0])
OUT='/home/claude/px/vid/shirtbutton/'
def cuffs():
    v=SKN.vertices;th=np.linspace(0,2*np.pi,90,endpoint=False);R=[]
    for y in np.r_[np.linspace(-.40,-.520,40),np.linspace(-.520,-.560,26)]:
        k=(np.abs(v[:,1]-y)<.012)&(v[:,0]>0);x0,x1,z0,z1=v[k,0].min(),v[k,0].max(),v[k,2].min(),v[k,2].max()
        u=(-.520-y)/.040
        o=.010+.0035*np.sin(y*170+2.2*np.sin(th))+.002*np.sin(th*9+y*120)
        if u>0:o=.0135+.0055*np.sqrt(np.clip(1-(2*u-1)**2,0,1))+.0015*np.sin(th*7+2)-(.012 if u>.985 else 0)
        R.append(np.stack([(x0+x1)/2+((x1-x0)/2+o)*np.sin(th),np.full(90,y)+.004*np.sin(th+.6),(z0+z1)/2+((z1-z0)/2+o)*np.cos(th)],1))
    return loft(R)
VIO=hx('0e0824 1c1040 2e1a62 422784 5838a4 7050c0 8c70d6 aa94e6 c8baf2 e4dcfa ffffff')
SKF=hx('3c1a16 5e2c22 844632 a86248 c67f5c dc9a72 ecb48c f6caa6 fcdec2 fff0de ffffff')
O._C['s_leg']=[('leg',SKN)];O._C['s_cuff']=[('cuff',cuffs())]
if 'leg' in sys.argv:
    q='q' in sys.argv;k=4 if q else 1;W_,H_=640,1100
    d=sprite([('s_leg','.',SKF,'skin'),('s_cuff','.',VIO,'bone')],W_//k,H_//k,ext=H_/3600.,cen=(.172,-.655,-.045),yaw=-28,pitch=0,aon=10 if q else 18,aol=.05,edge=.02)
    d={a:b for a,b in d.items() if a!='pix'}
    if not q:pickle.dump(dict(im=d['im'],m=d['m'],pid=d['pid']),open(OUT+'a/leg.pkl','wb'))
    b=d['im'].copy();b[~d['m']]=(40,110,110);cv2.imwrite(OUT+'t/leg.png',b[...,::-1]);print(time.time()-t0)
# ------------------------------------------------ button: unit radius, 4 holes, rounded rim, real holes
def button():
    n,mm=360,90;V=[];F=[];hol=[(a*.23,b*.23) for a in(-1,1) for b in(-1,1)];rh=.105
    def top(r):return .13+.075*np.exp(-((r-.80)/.115)**2)-.05*np.clip((r-.93)/.07,0,1)**2*1.6-.03*(r<.62)*(1-(r/.62)**2)*0
    rr=np.linspace(0,1,mm);th=np.linspace(0,2*np.pi,n,endpoint=False)
    G=np.linspace(-1.02,1.02,230);X,Y=np.meshgrid(G,G);r=np.hypot(X,Y);N=230
    dmin=np.min([np.hypot(X-a,Y-b) for a,b in hol],0);dip=.05*np.clip(1-(dmin-rh)/.05,0,1)**2
    # snap outside points to the rim
    k=r>1;X2=np.where(k,X/r,X);Y2=np.where(k,Y/r,Y);r2=np.minimum(r,1)
    for a,b in hol:
        d=np.hypot(X2-a,Y2-b);w=(d<rh)&(d>rh*.80);X2=np.where(w,a+(X2-a)/d*rh,X2);Y2=np.where(w,b+(Y2-b)/d*rh,Y2)
    hole=dmin<rh*.80;ok=(~hole)&(r<1.012)
    zt=top(r2)-dip;zb=-.10+.05*np.clip((r2-.86)/.14,0,1)**2;ms=[]
    for z,s in((zt,1),(zb,-1)):
        Vv=np.stack([X2.ravel(),Y2.ravel(),z.ravel()],1);i=np.arange(N*N).reshape(N,N);a,b,c,d=i[:-1,:-1],i[:-1,1:],i[1:,:-1],i[1:,1:];o=ok[:-1,:-1]&ok[:-1,1:]&ok[1:,:-1]&ok[1:,1:]
        f=np.concatenate([np.stack([a[o],b[o],d[o]],1),np.stack([a[o],d[o],c[o]],1)]);f=f if s>0 else f[:,::-1];ms.append(trimesh.Trimesh(Vv,f,process=False))
    # wall and hole tubes
    tt=float(top(np.array(1.)));ph=np.linspace(-np.pi/2,np.pi/2,14);R_=[np.stack([(1-.0+.035*np.cos(p))*np.sin(th),(1+.035*np.cos(p))*np.cos(th),np.full(n,(tt-.05)/2+(tt+.05)/2*np.sin(p))],1) for p in ph];ms.append(loft(R_))
    for a,b in hol:
        t2=np.linspace(0,2*np.pi,40,endpoint=False);ms.append(loft([np.stack([a+rh*np.sin(t2),b+rh*np.cos(t2),np.full(40,z)],1) for z in(-.10,0,.09)][::-1]))
    m=trimesh.util.concatenate(ms);m.remove_unreferenced_vertices();return m
PEARL=hx('1c2c50 34507c 5678a4 7c9ec2 a2c0da c2d8e8 daeaf2 ecf6f8 f8fdfc ffffff ffffff')
if 'btn' in sys.argv:
    O._C['s_btn']=[('btn',button())];o={}
    def b(px,yaw,pitch,roll=0,aon=16):
        s=int(px*1.3)|1;d=sprite([('s_btn','.',PEARL,'cartilage')],s,s,ext=2*1.3,cen=(0,0,.03),yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.35,edge=.012,gain=1.02);
        im,m=d['im'],d['m'];ol=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[ol&~m]=(12,14,34);return dict(im=im,m=ol)
    o['tum']=[b(120,a,18*np.sin(np.radians(a*2)),a*.4) for a in np.arange(0,360,22.5)]
    o['mid']=[b(56,a,18*np.sin(np.radians(a*2)),a*.4) for a in np.arange(0,360,22.5)]
    o['rest']=b(56,0,0,12);o['big']=b(200,0,0,0);o['side']=b(150,0,-86,0);o['obl']=b(150,0,-58,0);o['bigobl']=b(200,18,-34,20)
    pickle.dump(o,open(OUT+'a/btn.pkl','wb'));L=[o['big'],o['side'],o['obl'],o['bigobl'],o['tum'][3],o['tum'][5],o['rest'],o['mid'][2]];h=max(a['m'].shape[0] for a in L);z=[]
    for a in L:c=a['im'].copy();c[~a['m']]=(200,140,110);z.append(np.pad(c,((0,h-c.shape[0]),(0,0),(0,0))))
    cv2.imwrite(OUT+'t/btn.png',np.concatenate(z,1)[...,::-1]);print(time.time()-t0)
