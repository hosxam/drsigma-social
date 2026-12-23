"""three babies in three wombs, mirrored (face to the left, placenta upper right), each at two sizes, wall at 7 steps of squeeze"""
import womb as Wm
from womb import *
import fet as Fm,time
from scipy.ndimage import map_coordinates
WT=[hx('03140e 07281c 0c402e 145c44 1e7c5c 389c78 6cc09c a8e0c4 e0f8ec'),hx('060a24 0c1640 142660 1e3c88 3058b0 5080d0 84aee6 bcd8f6 e8f4ff'),hx('14061e 260e38 3c1854 562672 743a92 9458b0 b884cc dab8e4 f6e8fa')]
SK=[Fm.SKN.copy(),hx('2c1014 502420 74382a 98503a b86c50 d28c6c e4ac8c f2ccb0 fce6d2 fff4e8 ffffff'),hx('3a141c 682a2c 944438 ba6450 d6846a e8a488 f4c2a8 fcdac8 ffece0 fff8f2 ffffff')]
OS=np.array([174.7,374.]);C1=np.array([152.,226.])
def squeezed(o,e,Z):
    """wall thickens inwards by e pixels: everything keeps its outer edge"""
    d=o['d']*Z;th=22*Z;g=gaussian_filter(d,2.);gy,gx=np.gradient(g);n=np.hypot(gx,gy)+1e-6;gx,gy=gx/n,gy/n
    ds=np.where(d<e,-th+(d+th)*(th/(th+e)),d-e*np.exp(-(d-e)/16.));ds=np.where(d<-th,d,ds);sh=(d-ds)*(o['v']<4)      # the neck stays as it is
    mx=(X-gx*sh).astype(np.float32);my=(Y-gy*sh).astype(np.float32);r=lambda a:cv2.remap(a,mx,my,0,borderMode=cv2.BORDER_REPLICATE);return r
def pk(a):return(a[:,::-1,:3].copy(),(a[:,::-1,3]>0).copy())
def setw(i,Z,at,E):
    Wm.WATR=WT[i];o=womb(Z,at,low=False,op=8.,LC=21.);L=[];f=None
    for q in np.linspace(0,1,7):
        r=squeezed(o,E*q+1e-3,Z);fr=np.zeros((H,W,4),np.uint8)
        for n in('pl','wall'):a=r(o[n]);k=a[...,3]>0;fr[k]=a[k]
        k=fr[...,3]>0;w=(fr[...,:3].astype(float)*np.array([1+.18*q,1+.03*q,1-.02*q])+np.array([26,6,2])*q).clip(0,255);fr[...,:3][k]=w[k].astype(np.uint8);L.append(pk(fr))
    return dict(back=pk(o['back']),wall=L,os=(299-o['os'][0],o['os'][1]),plm=o['plm'][:,::-1].copy())
def fets(i,SC,c,rz,n=4):
    Fm.SKN[:]=SK[i];out=[]
    for k,b,r in((0,0,0),(.2,.6,.8),(.35,1,1.4),(.15,.4,.6))[:n]:f=fetus(k,b,SC,c[0],c[1],rz=rz+r);out.append((f['im'][:,::-1].copy(),f['m'][:,::-1].copy()))
    # chest (heart), base of the skull, back of the neck, navel in canvas pixels
    R=rotm(0,0,rz)@rotm(6,-24,0);pr=lambda q:(lambda u:(299-(u[0]*SC+c[0]),c[1]-u[1]*SC))(R@np.array(q,float))
    return dict(im=out,chest=pr((-.02,-.16,.5)),skull=pr((-.36,-1.12,.45)),neck=pr((-.36,-.66,.42)),navel=pr((.42,.36,.15)),crown=pr((-.1,-2.1,0)),knee=pr((.98,.56,.46)))
if __name__=='__main__':
    t=time.time();O={}
    def at(Z,a):return np.array(a)+(C1-OS)*Z
    ZF,AF=.66,(172,270);ZN,AN=1.2,(170,320);ZC,AC=1.2,(170,446)
    for i in range(3):O['far%d'%i]=dict(w=setw(i,ZF,AF,11),f=fets(i,58*ZF,at(ZF,AF)+[-2,17*ZF],8));print(i,time.time()-t,flush=True)
    O['head']=dict(w=setw(0,ZN,AN,15),f=fets(0,60*ZN,at(ZN,AN)+[-2,20*ZN],8));O['belly']=dict(w=setw(1,ZC,AC,15),f=fets(1,58*ZC,at(ZC,AC)+[2,17*ZC],8));print(time.time()-t)
    v=.24+.09*nz(34,2,2)+.05*nz(9,3,3)+.36*np.exp(-(((X-60)/130)**2+((Y-70)/170)**2));O['bg']=[ramp(np.clip(v,0,.99),hx(p),.95).astype(np.uint8) for p in('0c0a14 181622 262436 38364e 52506a 787690 a4a2b6','160a10 28141e 40202c 5e3240 80485a a8687a cc94a0')]
    pickle.dump(O,open(AD+'womb.pkl','wb'));T=[]
    for n in('far0','far1','far2','head','belly'):
        for q in(0,6):
            d=O[n];a=O['bg'][0].copy();b,m=d['w']['back'];a[m]=b[m];b,m=d['f']['im'][0];a[m]=b[m];b,m=d['w']['wall'][q];a[m]=b[m]
            if q==0:
                for z in('chest','skull','neck','navel','crown','knee'):cv2.circle(a,tuple(int(x) for x in d['f'][z]),3,(255,255,0),-1)
            T.append(a)
    show(T,D+'tmp/w.png',k=1,cols=5)
