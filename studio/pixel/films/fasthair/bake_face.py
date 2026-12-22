from geo import *
import geo,time
t0=time.time()
HA_=hx('04140e 0a2418 123826 1c5038 2c6c4c 428a62 5ea67c 82c09a a8d8b8 cfecd6 f0fbf2')   # emerald scarf, woman one
HB_=hx('100820 1c1036 2c1a52 3f2872 563c92 7056b0 8c74c8 aa96dc c8baec e2daf6 f8f4ff')   # violet scarf, woman two
UA=hx('0c0a08 1c1810 2e281a 443c28 5e543a 7a6e50 988a68 b4a684 cec2a2 e4dac2 f6f0e0');UB=hx('061014 0a1c24 102c36 183e4a 22525e 2e6872 3e8088 549a9e 74b4b4 9accca c4e4e0')
SA_=hx('2e140e 52261a 7a4028 a05c3a c07a4e d69868 e6b486 f2cca2 fae0c0 fef0de ffffff')
SB_=hx('2a100e 4a1e18 6c3222 8e4a30 ac6642 c68458 daa276 eabf98 f6d8bc fdecdc ffffff')
TA=hx('3a1a0e 5a2c16 7e4422 a26032 c07e48 d69c64 e6b884 f2d0a6 f9e4c8 fef4e6 ffffff');TB=hx('0a2028 12323c 1c4854 2a6070 3e7a8a 5894a2 78aeb8 9cc6cc bedcdf deeff0 ffffff')
def shape(v,who):
    """two different women from one head: jaw, cheeks, nose, chin"""
    v=v.copy();x,y,z=v.T;fr=np.clip((z+.05)/.05,0,1);mx=-.0065;dx=x-mx;g=lambda c,w:np.exp(-((y-c)/w)**2)
    if who=='A':
        k=(.070*g(.705,.022)+.035*g(.735,.016))*fr*np.clip(np.abs(dx)/.02,0,1);v[:,0]=x+dx*k;v[:,2]=z+.0022*g(.728,.016)*np.exp(-((np.abs(dx)-.036)/.016)**2)*fr
        n=np.exp(-(dx/.012)**2)*g(.722,.012)*fr;v[:,2]-=.0025*n
    else:
        k=(-.060*g(.690,.022)-.030*g(.722,.016))*fr*np.clip(np.abs(dx)/.012,0,1);v[:,0]=x+dx*k
        n=np.exp(-(dx/.010)**2)*g(.735,.016)*fr;v[:,2]+=.0016*n;c=np.exp(-(dx/.014)**2)*g(.668,.010)*fr;v[:,2]+=.0022*c;v[:,1]-=.0018*c
    return v
def head(who,o=0.,w=300,h=520,ext=.36,cen=(-.004,.690,0),yaw=8,pitch=0,aon=16,edge=.0045):
    geo.TUc=UA if who=='A' else UB
    d=fix(sprite([('skinf','.',SA_ if who=='A' else SB_,'skin'),('hijab','.',HA_ if who=='A' else HB_,'x'),(D+'tunic.glb','.',TA if who=='A' else TB,'skin',drape)],w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,edge=edge,deform=lambda v,n:hijab(shape(jaw(v,o,n),who) if n=='VH_F_skin' else v,n)))
    return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),view=d['view'])
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.640)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0125*o*w;v[:,2]-=.003*o*w;return v
def dump(n,o):pickle.dump(o,open(D+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k=='small':
            o={};
            for w_,yw in(('A',14),('B',-6)):o[w_]=head(w_,0,170,470,.5875,(-.004,.63125,0),yw)
            dump('small',o);show([o['A'],o['B']],'/tmp/fh/small.png',k=2)
        if k=='bigA':o=[head('A',0)];dump('faceA',o)
        if k=='bigB':o=[head('B',i/4) for i in range(5)];dump('faceB',o);show([o[0],o[4]],'/tmp/fh/bigB.png',k=2)
        if k=='chin':
            o={}
            for w_,yw in(('A',14),('B',-6)):o[w_]=head(w_,0,130,130,.062,(-.0065,.6845,0),yw*.4,-2,20,.03)
            for w_ in 'AB':o[w_+'big']=head(w_,0,300,520,.112,(-.0065,.668,0),10 if w_=='A' else -4,-4,16,.02)
            dump('chin',o);show([o['A'],o['B']],'/tmp/fh/chin.png',k=3);show([o['Abig'],o['Bbig']],'/tmp/fh/chinbig.png',k=1)
