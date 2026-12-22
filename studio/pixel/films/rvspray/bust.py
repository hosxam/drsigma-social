from man import *
def jaw(v,o,n):
    if n!='h_skinc' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.02)/.05,0,1);w=np.clip((.7275-y)/.003,0,1)*np.clip((y-.660)/.03,0,1)*f*np.exp(-(np.abs(x)/.058)**4);v[:,1]-=.020*o*w;v[:,2]-=.004*o*w;return v
def bust(o,w=300,h=520,s=2150,cy=.757,cx=0.,aon=24):
    d=sprite([MAN[0],MAN[1],MAN[5]],w=w,h=h,ext=h/s,cen=(cx,cy,0.),yaw=0,pitch=0,aon=aon,aol=.03,deform=lambda v,n:jaw(v,o,n));nm=np.array(d['names']+['']);im=d['im'];r=np.random.default_rng(4)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(2.2,.6));n/=n.std();k=hr&(n>.6);im[k]=np.clip(im[k]*1.4+12,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.6).astype(np.uint8)
    return {k:v for k,v in d.items() if k!='pix'}
if __name__=='__main__':
    o=[bust(q) for q in(0,.35,.7,1.)];pickle.dump(o,open(HERE+'a/bust.pkl','wb'));cv2.imwrite('/tmp/rv/b.png',np.concatenate([a['im'] for a in o],1)[...,::-1])
