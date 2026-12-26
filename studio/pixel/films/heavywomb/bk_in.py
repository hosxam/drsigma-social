"""insides: lying side cut (heart, big vein, womb with baby, spine), front view with the womb that can be moved off the vein, round vessel, spinal needle picture"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lowtide')
from kit import *
import film3 as F3
O_='/home/claude/px/vid/heavywomb/';A2=O_+'a/';X,Y=X_,Y_;nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);BB=np.tile(B8+.5,(66,38))[:H,:W];u8=lambda a:np.clip(a,0,255).astype(np.uint8);q='q' in sys.argv
def cropped(a,m):
    y,x=np.nonzero(m);s=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1));return a[s].copy(),m[s].copy()
def womb_():
    """whole womb, neck down, placenta high, baby head down; one flat sprite"""
    import womb as WB;from fet import fetus
    WB.WATR=hx('0a1c24 0e3038 144a50 1e6a6c 32908a 58b4a6 8cd4c0 c4eed8 f0fcf0');g=WB.womb(low=False);o=[]
    for k,b in((0,0),(0,1),(.6,.5)):
        im=np.zeros((H,W,3),np.uint8);WB.lay(im,g['back']);f=fetus(k,b,68,150,262,rz=0.);kk=f['m']&g['ins'];sh=np.roll(np.roll(f['m'],5,0),4,1)&g['ins'];im[sh]=u8(im[sh]*.6);im[kk]=f['im'][kk]
        if 'pl' in g:WB.lay(im,g['pl']);z=kk&(X>112);im[z]=f['im'][z]
        WB.lay(im,g['wall']);m=(g['back'][...,3]>0)|(g['wall'][...,3]>0);o.append((im,m))
    return o
def spine_lying():
    """real lower spine cut down the middle, turned so she lies on her back, head to the left"""
    from bk_spine import shot
    d=shot(.215,-.045,.36,300,760);im,m=d['im'],d['m'];r=lambda a:np.rot90(a,-1)[:,::-1].copy()          # front up, head left
    return r(im),r(m)
def spinal():
    from bk_spine import shot
    d=shot(.205,-.027,.150,300,520);return dict(im=d['im'][:,::-1].copy(),m=d['m'][:,::-1].copy(),mid=np.stack([W-1-d['mid'][:,0],d['mid'][:,1]],1),V=[(W-1-a,b) for a,b in d['V']])
MUSC=hx('3a0a1c 641430 902842 b84452 d86a62 ee9478 fabc98 fee0c4');FAT=hx('6a3c10 9c6820 cc9a3c ecc468 fae29c fff4d0')
def ringv(k):
    """artery cut across, looking into it. k 0 squeezed .. 1 let go .. 1.25 wide open"""
    x,y=X-150,Y-250;a=np.arctan2(y,x);d=np.hypot(x,y)*(1+.02*np.sin(3*a+1)+.012*np.sin(5*a));ri=lp(30,82,k);T=lp(56,30,k);ro=ri+T
    im=ramp(np.clip(.42+.14*nz(20,3),0,.99),FAT,.9).astype(np.uint8);c=F3.cells(H,W,30,26,FAT,(110,62,20),7)[0];im=u8(c*.62)
    k_=d<ro+13;im[k_]=ramp(np.clip(.52+.20*np.sin(a*46+d*.35)+.10*nz(3,4)-.12*(x+y)/150,0,.99),hx('6a5a86 9480ac bca8cc dccee4 f6eef8'),.85)[k_]
    r=(d-ri)/T;w=(d<ro)&(d>ri);nb=4;f=r*nb;cell=a*lp(15,24,k)+np.floor(f)*1.7+1.1*np.sin(f*3.1);v=.60-.34*np.abs((f%1)-.5)**1.4*2-.16*(np.abs(np.sin(cell/1.0))<.16)+.05*nz(1.5,6)-.20*(x*.5+y*.7)/150;im[w]=ramp(np.clip(v,0,.99),MUSC,.85)[w];im[w&((f%1)<.07)]=(60,10,30)
    wav=ri+lp(4.5,.8,min(k,1))*np.sin(a*22);e=(d<wav+1)&(d>wav-7);im[e]=ramp(np.clip(.72+.2*np.cos(a*22)-.18*(x+y)/110,0,.99),hx('7a2a3c b45a5c e09484 f8c8ac fff0dc'),.8)[e]
    l=d<wav-7;im[l]=ramp(np.clip(.10+.62*(d/np.maximum(ri-7,1))**1.5+.07*nz(9,8),0,.99),hx('1a0208 34060f 58101c 82182a a82836'),.95)[l]
    for t in(wav+1,wav-7,ro,ro+13):im[np.abs(d-t)<1.]=(34,8,28)
    return im,float(ri-9),float(ro+13)
def front():
    """real pelvis, sacrum and lower spine from the front"""
    sys.path.insert(0,'/home/claude/px/mesh');import organ as OG,os,trimesh
    n=6 if q else 20;BON=hx('3a2418 6a4a30 9a7850 c4a274 e2c89c f4e4c4 fff8e6 ffffff')
    d=OG.sprite([('pelvis','compact|sacrum|coccyx',BON,'x')],300,520,ext=.62,cen=(0,.06,0),yaw=0,pitch=0,aon=n);os.chdir('/home/claude/px');return d['im'],d['m']
if __name__=='__main__':
    import time;t0=time.time();o={}
    o['womb']=womb_();print('w',time.time()-t0,flush=True);o['sp']=spine_lying();o['spinal']=spinal();print('s',time.time()-t0,flush=True);K=np.linspace(0,1.25,3 if q else 11);o['ring']=[ringv(k) for k in K];o['pel']=front();print('p',time.time()-t0,flush=True)
    pickle.dump(o,open(A2+('inq' if q else 'in')+'.pkl','wb'));T=[]
    def s(a,m):b=np.zeros((520,300,3),np.uint8)+np.array([20,60,50],np.uint8);k=min(1,300/a.shape[1]);put(b,a,m,150,260,k);T.append(b)
    s(*o['womb'][0]);s(*o['sp']);s(o['spinal']['im'],o['spinal']['m']);s(*o['pel']);[T.append(r[0]) for r in(o['ring'][0],o['ring'][-1])];cv2.imwrite(O_+'t_in.png',np.concatenate(T,1)[...,::-1])
