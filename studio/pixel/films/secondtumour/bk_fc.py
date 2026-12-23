"""faces: the surgeon (mask, theatre hijab), her, her family (all in hijab), all on the same head with different proportions"""
import geope
from geope import *
from facepe import paint
import time;t0=time.time();A_='/home/claude/px/vid/secondtumour/a/';T='test' in sys.argv
SK1=hx('2e0f12 501e1c 78321f 9c4c38 bc6a4c d48862 e6a87e f2c49c fadcba fff0da ffffff');SK2=hx('240c0c 401a16 62301f 844630 a46244 be805c d49c78 e6b896 f2d2b6 fce8d4 ffffff');SK3=hx('32141a 5a2a2c 844438 aa6450 c88468 dea284 eebc9e f8d2b8 fee4d0 fff4e8 ffffff')
VIO=hx('1a0c2e 2a1648 402466 583688 704ca6 8a66c0 a484d4 bea6e4 d8caf2 ece4fa fbf8ff');TEA=hx('04181e 08282e 0e3c42 165458 207070 308c88 4aa89e 74c0b4 a4d8cc d0ece4 f2fbf8');GWN=hx('0a2434 113648 1a4e62 26687c 348496 4a9eac 6cb6be 94ccd0 bce0e0 dcf0ee f6fcfa');RED=hx('2c060c 4a0c14 6c141e 901f28 b43034 d24a42 e86a54 f48e70 fab494 fcd6be fff0e4');SAN=hx('123018 1c4424 2a5c32 3c7844 54945a 72ae74 94c692 b6dab0 d4eacc ecf6e6 ffffff');SKY=hx('0c1c40 14305e 1e4880 2e64a2 4480be 639cd4 88b8e4 aed0f0 d0e4f8 eaf4fc ffffff');WHI=hx('30344a 4a5068 686e84 888ea0 a6acba c0c6d0 d6dae2 e8ebf0 f4f6f8 ffffff ffffff');ROS=hx('32061e 540e34 7a1a4c a02c62 c0447a d86492 e888aa f4aac2 fac8d8 fde2ea fff4f8')
def face(hj,tu,un,sk,yaw=-5,wid=1.,pitch=0,ext=.42,cen=(-.004,.672,0),w=300,h=520,jaw=.05,hs=1.):
    def df(v,n):
        v=np.array(hijab(v,n),float)
        if n!='tunic':q=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-jaw*q)-.006
        return v
    geope.TUc=un;geope.WID=wid;d=fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),(D+'tunic.glb','.',tu,'skin',drape)],w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=6 if T else 16,deform=df,edge=.0045 if w>200 else .011))
    P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/(1-jaw)-.006;return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32),view=d['view'])
def mask(q):
    """pleated theatre mask over nose and mouth"""
    im,P,sk=q['im'].copy(),q['P'],q['face'];x,y,z=P[...,0]+.006,P[...,1],P[...,2];top=.742-.011*(np.abs(x)/.05)**2+.004*np.exp(-(x/.014)**2);k=sk&(y<top)&(y>.655)&(z>-.045);g=(q['im']@np.array([.3,.59,.11]))/255.;MP=hx('10384a 1c5266 2e7084 468e9e 66acb6 8cc6ca b2dcdc d4ecea effaf6')
    v=g*.62+.24+.10*np.sin((y-.70)*520)*(np.abs(y-.70)<.030)-.10*(np.abs(x)>.045);b=np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];w=MP[np.clip(np.floor(np.clip(v,0,.99)*9+(b-.5)*.8),0,8).astype(int)];im[k]=w[k];e=k&(y>top-.0022);im[e]=(16,50,66);e=k&(y>top-.0052)&(y<=top-.0022);im[e]=(226,248,244);return im,k
if __name__=='__main__':
    o={};s=face(TEA,GWN,TEA*.8,SK1,yaw=-14);s['im'],s['mk']=mask(s);o['sur']=s;s=face(TEA,GWN,TEA*.8,SK1,yaw=16);s['im'],s['mk']=mask(s);o['sur2']=s;print(time.time()-t0,flush=True)
    kw=dict(ext=.36,cen=(-.004,.705,0),w=130,h=150)
    for n,a in dict(her=(VIO,WHI,VIO*.7,SK1,-4),mum=(SAN,GWN,SAN*.7,SK2,8),sis=(RED,WHI,RED*.7,SK3,-10),aunt=(SKY,VIO,SKY*.7,SK2,-6),girl=(ROS,WHI,ROS*.7,SK1,6)).items():
        o[n]=face(*a[:4],yaw=a[4],jaw=dict(her=.05,mum=.0,sis=.08,aunt=-.03,girl=.0)[n],**kw)
    pickle.dump(o,open(A_+('fc_t' if T else 'fc')+'.pkl','wb'));print(time.time()-t0)
    I=[]
    for k in('sur','sur2'):q=o[k];a=paint(q['im'],q['P'],q['face']&~q['mk'],1.,.35,(.1,-.1),0,0,0,0,0);a[~q['m']]=(20,60,66);a[q['mk']]=q['im'][q['mk']];I.append(a)
    J=[]
    for k in('her','mum','sis','aunt','girl'):q=o[k];a=paint(q['im'],q['P'],q['face'],.95,.2);a[~q['m']]=(50,24,50);J.append(cv2.resize(a,None,fx=2,fy=2,interpolation=0))
    J=np.concatenate(J,1);I=np.concatenate(I,1);I=np.pad(I,((0,0),(0,J.shape[1]-I.shape[1]),(0,0)));cv2.imwrite('/home/claude/px/vid/secondtumour/t/fc.png',np.concatenate([I,J],0)[...,::-1])
