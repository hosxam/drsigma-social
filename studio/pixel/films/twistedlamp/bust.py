
import sys;sys.path.insert(0,'/home/claude/px/vid/twistedlamp')
from body import *
import people as PP
def wp(v,n):
    v=np.array(v,float);x,y,z=v.T;yo=young(v,n)
    if n not in('h_hair','h_brow'):
        nk=np.exp(-((y-.67)/.045)**2);yo[:,0]*=1-.17*nk
    w=np.ones_like(y) if n in('h_hair','h_brow') else ss_(y,.645,.70)
    hx_,hy_=PP.warp(x,y);hz=-.02+(z+.02)*HSC
    if n=='h_hair':
        f=ss_(y,.815,.90);hx_=hx_*(1+.05*f);hy_=hy_+.016*f+.004*np.sin(x*160)*f;hz=hz+.010*f
    return np.stack([yo[:,0]*(1-w)+hx_*w,yo[:,1]*(1-w)+hy_*w,yo[:,2]*(1-w)+hz*w],1)
def bust(w=380,h=600,s=950,cy=.70,aon=24):
    d=sprite([(a,b,c,e) for a,b,c,e in CLOTH if a in('h_skinc','h_hair','h_shirt','h_trim')],w=w,h=h,ext=h/s,cen=(0,cy,0.),yaw=0,pitch=0,aon=aon,aol=.03,deform=wp);nm=np.array(d['names']+['']);im=d['im'];r=np.random.default_rng(4)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.6,.55));n/=n.std();k=hr&(n>.6);im[k]=np.clip(im[k]*1.4+10,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.55).astype(np.uint8)
    X,Y=np.meshgrid(np.arange(w),np.arange(h));bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];yc=h/2-(.603-cy)*s-40*np.abs((X-w/2+1)/94.)**3.0;q=np.isin(nm[d['pid']],['h_skinc']);in_=np.abs(X-w/2+1)<98
    sh=q&in_&(Y>yc)&(Y>h*.55);im[sh]=PJ[np.clip(np.floor((.62-.0016*(X-w/2)+.0*Y)*len(PJ)+bb*.75),0,10).astype(int)][sh]
    b=d['m']&in_&(np.abs(Y-yc-5)<6.5)&(Y>h*.55);im[b]=PJN[np.clip(np.floor((.50-.0022*(X-w/2)+.10*np.sin(X*1.3))*len(PJN)+bb*.75),0,10).astype(int)][b];b=d['m']&in_&((np.abs(Y-yc+1.6)<.8)|(np.abs(Y-yc-11.6)<.8))&(Y>h*.55);im[b]=(10,10,24)
    return {k:v for k,v in d.items() if k in('im','m','view')}
if __name__=='__main__':
    pickle.dump(bust(),open(HERE+'a/bust.pkl','wb'));M_=PP.Man('bust');o=[]
    for k in(dict(),dict(gaze=(3.4,-1.5),pain=.6,brow=.4),dict(gaze=(-3,-2),pain=1,open=(.55,.55)),dict(mouth=.6,brow=.8)):
        o.append(dict(im=M_.face(**k),m=M_.m))
    show(o,'/tmp/tb.png',k=1)
