"""real womb mesh with tubes and ovaries (whole view), and the tube's fringe hanging over the opened ovary; sprites line up with cutp.C1"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller')
from anat import *
import anat,time;t0=time.time()
A_='/home/claude/px/vid/pearlstring/a/';T_='/home/claude/px/vid/pearlstring/t/'
U=1.3e-4
OVY=hx('30121e 5e2c34 8c5048 b47a62 d4a482 ecc8a4 fae4c8 fff6e6 ffffff ffffff')
px=lambda x,y,z=0:np.array([(x-150)*U,(260-y)*U,z*U])
def fringe(c,t,L0=.0056,seed=6,n=12,w0=12.):
    t=np.array(t,float);t/=np.linalg.norm(t);a=np.cross([0,0,1.],t);a/=np.linalg.norm(a);b=np.cross(t,a);r=np.random.default_rng(seed);o=[]
    for i in range(n):
        q=2*np.pi*i/n+r.uniform(-.1,.1);d=a*np.cos(q)+b*np.sin(q);L=L0*r.uniform(.8,1.25);w=r.uniform(-1,1);e=np.cross(t,d);k=w0*U
        K=[c+d*k*.8-t*3*U,c+d*k*1.05+t*2*U,c+d*(k*1.1+L*.42)+t*L*.30+e*w*L*.15,c+d*(k*1.1+L*.60)+t*L*.72-e*w*L*.2,c+d*(k*1.1+L*.50)+t*L*1.05+e*w*L*.25]
        o.append(tube(curve(K,26,1.2),np.linspace(6.4,3.4,26)*U*(1+.14*np.sin(np.arange(26)*1.3)),9))
    return trimesh.util.concatenate(o)
if __name__=='__main__':
    P=curve([px(-40,150,-10),px(20,122),px(90,104),px(170,100,4),px(240,108,8),px(280,134,10),px(276,160,10)],140,2.5);u=np.linspace(0,1,140);ra=np.interp(u,[0,.4,.75,.93,1],[7.5,9,12,12,15])*U*(1+.05*np.sin(u*60))
    c=P[-1];t=px(226,206,6)-c
    lg=curve([px(-30,346,-20),px(10,338,-14),px(48,326,-10)],30,1)
    O._C['kc']=[('tube',tube(P,ra,30)),('fim',fringe(c,t)),('lg',tube(lg,8*U,14))]
    d=sprite([('kc','tube',TB,'wet'),('kc','fim',FM,'wet'),('kc','lg',LG,'smooth')],300,520,ext=520*U,cen=(0,0,0),yaw=0,pitch=0,aon=20,aol=.006,edge=.0045);o=dict(fr=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8)))
    print(time.time()-t0,flush=True)
    for n,v in dict(wide=dict(cen=[.005,.066,-.03],ext=.190*520/300),near=dict(cen=[.052,.078,-.026],ext=.078*520/300)).items():
        L=[(z[0],z[1],OVY if z[1]=='ov' else z[2])+tuple(z[3:]) for z in layers(0.)];q=sprite(L,300,520,aon=18,**v,yaw=0,pitch=0);cc=[[float(z) for z in q['pix'](np.array([.005+s*.0555,.0705,-.026]))] for s in(1,-1)];o[n]=dict(im=q['im'],m=q['m'],ov=cc,s=520/v['ext']);print(n,cc,520/v['ext'],time.time()-t0,flush=True)
    pickle.dump(o,open(A_+'org.pkl','wb'));show([o['fr'],o['wide'],o['near']],T_+'org.png',k=2,bg=(10,60,44))
