from cls import *
import plan as pl
def room(sc=1):
    P=[(BX(-3.2,3.2,FY-.09,FY,pl.ZW-.1,5.2),None,Q['ink'],'floor','floor')]
    zw=pl.ZW
    P.append((cat(BX(-3.2,3.2,.42,2.4,zw-.1,zw)),None,Q['sky'],'wall','wall'));P.append((BX(-3.2,3.2,FY,.42,zw-.1,zw),None,Q['slate'],'wall','dado'));P.append((cat(BX(-3.2,3.2,.40,.45,zw,zw+.03),BX(-3.2,3.2,FY,FY+.08,zw,zw+.02)),None,Q['cream'],'x','rail'))
    # pegs with bags and coats
    r=np.random.default_rng(5);P.append((BX(-2.0,2.0,.62,.68,zw,zw+.025),None,Q['birch'],'wood','pegb'))
    for i,x in enumerate(np.linspace(-1.85,1.85,14)):
        c=('red','grass','must','grape','aqua','pink','white')[int(r.integers(7))];P.append((cat(rbox(x-.085,x+.085,.24+.02*(i%3),.52,zw+.03,zw+.12,.035,3),rbox(x-.06,x+.06,.25,.38,zw+.11,zw+.15,.02,3)),None,Q[c],'cloth','bag'));P.append((cyl((x-.03,.50,zw+.06),(x,.66,zw+.03),.010,8),None,Q[c],'x','strap'))
    # paper pictures, windows
    for i,x in enumerate(np.linspace(-1.75,1.75,8)):P.append((BX(x-.13,x+.13,.80,1.10,zw,zw+.01),None,Q['cream'],'x','art%d'%i))
    for i,x in enumerate((-1.75,-.35,1.05)):P.append((cat(BX(x-.56,x+.56,1.26,1.32,zw,zw+.05),BX(x-.56,x-.51,1.26,2.3,zw,zw+.04),BX(x+.51,x+.56,1.26,2.3,zw,zw+.04),BX(x-.02,x+.02,1.26,2.3,zw,zw+.03)),None,Q['cream'],'x','wfr'));P.append((BX(x-.52,x+.52,1.30,2.3,zw,zw+.012),None,Q['sky'],'x','pane'))
    # rug under the class
    a=1.9;P.append((BX(-3.2,3.2,FY,FY+.004,3.55,3.62),None,Q['birch'],'x','line'));return P
def art(d,k):
    """child drawings on the papers (screen space, no text) and pools of window light"""
    nm=np.array(d['names']+['']);im=d['im'];A=d['A'];r=np.random.default_rng(2)
    for i,x in enumerate(np.linspace(-1.75,1.75,8)):
        m=nm[d['pid']]=='art%d'%i;u=(A[...,0]-x)/.13;v=(A[...,1]-.95)/.15;c=[(230,90,70),(60,150,120),(70,120,210),(240,180,50),(170,90,190)][i%5];c2=[(250,200,80),(90,190,230),(120,190,90)][i%3]
        im[m&(v<-.45+.12*np.sin(u*4+i))&(np.abs(u)<.86)&(v>-.86)]=(96,176,110);k_=m&(np.hypot(u-.45,v-.5)<.26);im[k_]=c2
        if i%2:im[m&(np.abs(u+.1)<.36)&(v>-.6)&(v<-.05)]=c;im[m&(np.abs(u+.1)<.5*(1-(v+.05)/.5))&(v>=-.05)&(v<.45)]=(120,60,60)
        else:im[m&(np.hypot(u+.2,v+.05)<.36)]=c;im[m&(np.abs(u+.2)<.06)&(v<-.35)&(v>-.8)]=(70,120,70)
    m=nm[d['pid']]=='pane';b=np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];sk=hx('fff0c8 ffdca0 fcc07c f09a78 c87a90 8a6aa8');w=(A[...,1]-1.3)/.75;im[m]=sk[np.clip((w*6+b*.9).astype(int),0,5)][m];hl=m&(A[...,1]<1.42+.05*np.sin(A[...,0]*7)+.03*np.sin(A[...,0]*17));im[hl]=(70,92,120)
    X=d['X'];fl=nm[d['pid']]=='floor';u=X[...,0]+.55*X[...,2]+.4;g=im.astype(float)
    k=fl&((np.mod(u,1.9)<1.05))&(np.mod(u,1.9)>.08)&(np.abs(np.mod(u,1.9)-.56)>.03);g[fl]*=.60;g[k]=g[k]*1.30+np.array([20,16,14])
    d['im']=g.clip(0,255).astype(np.uint8);return d
if __name__=='__main__':
    o={}
    for k in(1,2,4):
        d=art(render(room(),camera(pl.CY,pl.CP,64*k,pl.CEN),300*k,520*k,aon=10,aol=.35,edge=.03,line=(8,6,20)),k);a=d['im'];a[~d['m']]=(8,8,22);
        for s in pl.SEATS:      # contact shadow of desk and chair on the floor
            p=pl.pos(*s);q=np.array([p+np.array(c) for c in((-.30,FY,-.17),(.38,FY,-.17),(.38,FY,.60),(-.26,FY,.60))]);x,y=pl.px(q);z=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(z,[np.stack([x*k,y*k],1).astype(np.int32)],1);z=z>0;b=np.tile(B8+.5,(a.shape[0]//8+1,a.shape[1]//8+1))[:a.shape[0],:a.shape[1]];z&=cv2.blur(z.astype(np.float32),(6*k|1,6*k|1))>b*.9;a[z]=(a[z]*.52).astype(np.uint8)
        o[k]=a;print(k,time.time()-t0,flush=True)
    pickle.dump(o,open(A_+'room.pkl','wb'))
