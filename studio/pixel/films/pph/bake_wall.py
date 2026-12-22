import sys;sys.path.insert(0,'/home/claude/px/vid/pph')
from pr3 import *
from film3 import ramp,polyd,M,cells
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W]
MYO=hx('260812 481022 6e1c30 963442 b84c50 d06c60 e6947c f4b898 fcdcbc ffeedd');LIN=hx('4a0e26 8a2440 b84a58 dc7a6c f6a888 ffd0ac ffeed4')
LUMP=hx('16020a 34050f 5a0a16 86121c b22026 d63a34 f0645a');CAVB=hx('070a1e 0c1230 131d48 1c2c62 2a4080 3e5ca2 6086c4');NU=hx('1a0a3c 341660 562c8c 7c4cb4 a878d4 d4b0ee')
VX=(42,114,186,258);SURF=lambda x:206+5*np.sin(x/43+.6)+2*np.sin(x/17)
def cav(seed=3,lift=0.):
    v=.26+lift+.10*noise(H,W,24,seed,2.4)+.05*noise(H,W,5,seed+1,3)+.24*np.exp(-(((X-90)/120)**2+((Y-330)/130)**2));return ramp(np.clip(v,0,.99),CAVB,1.)
def vx(i,y):return VX[i]+6*np.sin(y/27+i*1.7)
def wall(k):
    """uterine wall in section, cavity below. k 0 open taps .. 1 pinched"""
    im=cav();sf=SURF(X);i=np.clip((X/72).astype(int),0,3);cx=np.choose(i,[vx(j,Y) for j in range(4)]);d=X-cx;sg=np.sign(d);ad=np.abs(d)
    pin=np.exp(-((Y-88)/30)**2)+np.exp(-((Y-158)/30)**2);w0=12+1.4*np.sin(Y/9+i);mouth=5*np.clip((Y-sf+16)/16,0,1)**2
    w=w0*(1-k*np.clip(.70+.42*pin,0,1))+mouth*(1-.75*k);w=np.maximum(w,.9)
    # fibre field : pulled in with the vessel, two families that cross over it
    src=ad-(w-13)*np.exp(-np.maximum(ad-w,0)/16);U=src*sg;n1=noise(H,W,1.1,5,1);n2=noise(H,W,9,6)
    p=16-3*k;a=U*.80+Y*(1+.10*k)+n2*2.;b=-U*.80+Y*(1+.10*k)+n2*2.+5
    ia=np.floor(a/p);ib=np.floor(b/p);fa=a/p-ia-.5;fb=b/p-ib-.5;top=(ia+ib)%2==0
    f=np.where(top,fa,fb);o=np.where(top,b,a);ov=np.where(top,fb,fa);v=.60-1.5*f*f-.42*f-.55*np.clip(np.abs(ov)-.34,0,1)+.045*np.sin(f*28)+.04*n1+.06*k-.10*(X-150)/150-.12*np.clip((70-Y)/70,0,1)
    m=Y<sf;z=ramp(np.clip(v,0,.99),MYO,.7);im[m]=z[m];e=m&(np.abs(f)>.455);im[e]=(52,8,26)
    q=(np.sin(o/p*2.1+np.where(top,ia,ib)*2.7)>.93)&(np.abs(f)<.12)&m;im[q]=(108,44,120)
    # raw surface where the placenta sat
    u=sf-Y;s=(u>=0)&(u<11+2.5*np.sin(X/6)+n2);z=ramp(np.clip(.62-.045*u+.07*n1,0,.99),hx('5a0c1c 8c1a28 b83436 da5c4c f08c6c ffbe98 ffe6cc'),.8);im[s]=z[s];s=(u>-1.6)&(u<0);im[s]=(40,4,20)
    # vessel
    L=2.6+1.8*k;t=m|(Y<sf+1);r=t&(ad<w+L+1.6);im[r]=(44,6,24);r=t&(ad<w+L);z=ramp(np.clip(.70-.22*sg*.6+.13*np.sin(Y*.85+i)+.05*n1,0,.99),LIN,.7);im[r]=z[r];r=t&(ad<w+.9);im[r]=(44,2,16)
    r=t&(ad<w);z=ramp(np.clip(.40-.30*d/np.maximum(w,3)+.05*n2,0,.99),LUMP,.8);im[r]=z[r];lum=r.copy()
    # crossed bundles in front of the vessel : an X that tightens
    for yy in(88,158):
        for sgn in((1,-1) if yy<100 else (-1,1)):
            for j in(-1,0,1):
                th=6.6-.4*k;off=j*(th*1.9-1.2*k);sl=(.62-.24*k)*sgn;dd=(Y-yy-off-d*sl)/math.hypot(1,sl);R=28;b_=(np.abs(dd)<th)&(ad<R)&m;fd=np.clip((R-ad)/5,0,1);vv=.68-.75*(dd/th)**2-.24*dd/th+.05*np.sin(dd*3)+.03*n1+.08*k
                if j==0 or k>-1:
                    cov=b_&(BB<fd);z=ramp(np.clip(vv,0,.99),MYO,.7);im[cov]=z[cov];lum[cov]=False;ed=(np.abs(dd)>=th-.2)&(np.abs(dd)<th+1.1)&(ad<R)&m&(BB<fd);im[ed]=(48,6,26);lum[ed]=False
    return im,lum
def placenta():
    """hangs under the wall. rgba 300x210, top edge = y 0 is SURF"""
    h=210;y,x=np.mgrid[0:h,0:W].astype(float);n1=noise(h,W,1.3,8);n2=noise(h,W,7,9);th=np.clip(150*np.sqrt(np.clip(1-((x-150)/166)**4,0,1))+5*np.sin(x/31),0,h);im=np.zeros((h,W,4),np.uint8);bb=np.tile(B8+.5,(27,38))[:h,:W]
    lob=54;c=(x+10)%lob;s=np.minimum(c,lob-c);m=(y<th)&(y>=0);d=y/th
    PL=hx('1c0410 3a0a1c 5c1226 801c30 a22c3a c04848 d86c5e ec9a80 fac8a8');v=.44+.11*np.sin(s/lob*2*3.14)-.24*np.clip(1-s/5,0,1)*(d<.72)-.16*d+.05*n1-.06*(x-150)/150
    im[m,:3]=ramp(np.clip(v,0,.99),PL,.8)[m];im[m,3]=255
    r=np.random.default_rng(5)           # villous trees : trunk from the fetal plate, branching up
    P=im[...,:3].copy()
    for k in range(6):
        cx=17+k*54;base=float(np.interp(cx,x[0],th[0]))-13
        def br(x0,y0,a,L,wd,dep):
            x1,y1=x0+math.cos(a)*L,y0-math.sin(a)*L;y1=max(9,y1);cv2.line(P,(int(x0),int(y0)),(int(x1),int(y1)),(40,6,26),wd+2);cv2.line(P,(int(x0),int(y0)),(int(x1),int(y1)),(204,96,104) if dep%2 else (232,132,120),wd);cv2.line(P,(int(x0)-1,int(y0)),(int(x1)-1,int(y1)),(255,196,172),1)
            if dep<4 and y1>14:
                for q in((-1,1) if dep<3 else (-1,0,1)):br(x1,y1,a+q*r.uniform(.35,.62),L*r.uniform(.62,.78),max(1,wd-2),dep+1)
            else:cv2.circle(P,(int(x1),int(y1)),3,(40,6,26),-1);cv2.circle(P,(int(x1),int(y1)),2,(246,150,132),-1)
        br(cx,base,1.57+r.uniform(-.08,.08),34,7,0)
    k=m&(y<th-6);im[k,:3]=P[k]
    k=m&(s<1.3)&(d<.66);im[k,:3]=(30,4,20);k=m&(y<4+n2);im[k,:3]=ramp(np.clip(.7-.09*y+.08*n1,0,.99),hx('5a0c1c 8c1a28 b83436 da5c4c f08c6c'),.8)[k]
    f=th-y;k=m&(f<13);im[k,:3]=ramp(np.clip(.30+.05*f-.12*(x-150)/150+.05*n2,0,.99),hx('241c3c 443a64 6c6290 9890b8 c4bcd8 eae4f0 ffffff'),.8)[k];k=m&(f>=13)&(f<14.6);im[k,:3]=(28,6,28);k=(f<=0)&(f>-1.8);im[k]=(14,8,24,255)
    I=im[...,:3].copy()
    for a in(30,84,128,172,214,262):
        p=bez([(150,np.interp(150,x[0],th[0])-4),((150+a)/2,np.interp((150+a)/2,x[0],th[0])-10),(a,np.interp(a,x[0],th[0])-5)],14).astype(np.int32);col=(196,52,70) if a%4 else (76,96,200);cv2.polylines(I,[p],False,(24,14,40),4);cv2.polylines(I,[p],False,col,2);cv2.polylines(I,[p-[0,1]],False,tuple(min(255,q+70) for q in col),1)
    k=m&(f<13);im[k,:3]=I[k]
    q=(y<3)&m&(bb<.4);im[q,3]=0;return im
CEN=((92,138),(214,214),(92,322),(220,392));
def fib(ks,t=0.,sl=0.):
    """looking straight at the wall: bundles weave between four open vessels. ks = squeeze per vessel"""
    n1=noise(H,W,1.1,15);n2=noise(H,W,14,16);u,v=X+n2*2,Y+n2*2.;R=[];mk=[]
    for (cx,cy),k in zip(CEN,ks):
        r0=37*(1-k)+2.2*k;dx,dy=X-cx,Y-cy;wb=1+.05*np.sin(3*np.arctan2(dy,dx)+cx)*(1-k*.5)+.035*np.sin(5*np.arctan2(dy,dx)+t*2+cy)*(1-k);r=np.hypot(dx,dy*lpf(1,.86,k))/wb;s=np.sqrt(np.maximum(r*r-r0*r0,0));fade=np.exp(-(np.maximum(r-r0,0)/58)**2);u=u+dx*(s/np.maximum(r,1e-3)-1)*fade;v=v+dy*(s/np.maximum(r,1e-3)-1)*fade;R.append((r,r0,dx,dy,k))
    p=19.;a=(u+v)*.7071;b=(u-v)*.7071+400;ia,ib=np.floor(a/p),np.floor(b/p);fa,fb=a/p-ia-.5,b/p-ib-.5;top=(ia+ib)%2==0;f=np.where(top,fa,fb);g=np.where(top,fb,fa);o=np.where(top,b,a);idx=np.where(top,ia,ib)
    K=sum(ks)/4;val=.62-1.55*f*f-.44*np.where(top,f,f)-.75*np.clip(np.abs(g)-.32,0,1)+.05*np.sin(f*30+n2)+.035*n1+.04*np.sin(o*.55+idx*2)+.06*K-.09*(X-150)/150-.06*(Y-260)/260;im=ramp(np.clip(val,0,.99),MYO,.75);im[np.abs(f)>.44]=(50,8,28)
    q=((o/23+idx*.37)%1<.42)&(np.abs(f+.02)<.085);im[q]=(98,40,116);q&=(f<-.02);im[q]=(160,98,176)
    lum=np.zeros((H,W),bool)
    for (r,r0,dx,dy,k),(cx,cy) in zip(R,CEN):
        an=np.arctan2(dy,dx);L=7.5+1.5*k;e=r-r0;q=(e<L+2)&(e>L);im[q]=(40,4,24);q=(e<=L);z=ramp(np.clip(.60-.045*e-.24*(dx*.5+dy*.8)/(r0+8)+.09*np.sin(an*9+cx)+.03*n1,0,.99),LIN,.7);im[q]=z[q];q=(e<=L)&(np.abs(np.sin(an*4.5+cx))<.06*24/np.maximum(r,8))&(e>1);im[q]=(120,24,50);q=(e<1.4);im[q]=(36,2,18);q=e<0;z=ramp(np.clip(.46-.30*(dx*.5+dy*.8)/max(r0,3)*-1-.16+.05*n2,0,.99),LUMP,.8);im[q]=z[q];lum|=q
        if k>.8:                      # closed: a folded star
            for j in range(5):aa=j*1.257+cx;cv2.line(im,(int(cx),int(cy)),(int(cx+6*math.cos(aa)),int(cy+6*math.sin(aa))),(36,2,18),2)
    return im,lum
lpf=lambda a,b,k:a+(b-a)*k
if __name__=='__main__':
    sm=lambda x:float(np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)))
    O={'cav':cav()};w=[wall(k) for k in np.linspace(0,1,9)];O['wall']=[a[0] for a in w];O['wlum']=[a[1] for a in w];O['pl']=placenta()
    seq=[fib([sm(i/15*2.2-.4*j) for j in range(4)]) for i in range(16)];O['fib']=[a[0] for a in seq];O['flum']=[a[1] for a in seq]
    sl=[fib([.05*math.sin(i*1.047+j)+.0 for j in range(4)],i*1.047) for i in range(6)];O['slk']=[a[0] for a in sl];O['slkl']=[a[1] for a in sl]
    O['fk']=[[0,0]];pickle.dump(O,open(AD+'wall.pkl','wb'));p=O['cav'].copy();q=O['pl'];k=q[...,3]>0;p[206:416][k]=q[...,:3][k];show([O['wall'][0],O['wall'][8],p,O['fib'][0],O['fib'][9],O['fib'][15]],'/tmp/pp3.png',k=1.2)
