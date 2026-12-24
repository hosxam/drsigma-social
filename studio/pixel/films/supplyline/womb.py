"""isolated cut-away of the womb. one shape, any scale: the wall is a line round the inside, everything hangs on (distance from it, place along it)"""
from fet import *
import film3 as F3
from film3 import ramp
Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);PAD=90
MYO=hx('300612 5c0e20 8c1c2c b8343a d8504a ee7258 fa9a76 fec09c fee0c4 fff4e4');CX_=hx('3a1420 662a3a 924656 b8666e d48a88 e8aca4 f4ccc0 fce4d8 fff6ee')
WATR=hx('140a2c 22143f 362258 503474 6e4c94 8e6ab2 ae8ecc ceb6e4 ecdff6')
PLC=hx('1c0208 3a0610 5e0e1c 821a28 a42c34 c24642 da6a58 ee967c fcc4a6 ffe6d4');PLT=hx('2a1226 4c2440 76405c 9c5e74 bc8290 d6a8aa eacac4 f8e6de ffffff')
C0=np.array([150.,218.]);TILT=math.radians(-9)
def loc(u,v):c,s=math.cos(TILT),math.sin(TILT);return np.stack([C0[0]+u*c-v*s,C0[1]+u*s+v*c],-1)
def outline(st=0.,n=1600):
    """inside line from the inner opening, round. s<0 = left"""
    a=np.linspace(-np.pi,np.pi,n);lo=np.clip((np.abs(a)-1.5)/1.4,0,1);w=np.sin(np.abs(a))**.96*(103+12*np.cos(a)*0-15*lo*(1-st*1.0)+13*st*np.sin(np.pi*np.clip((np.abs(a)-1.7)/1.35,0,1)));v=-158*np.cos(a)+(6*st)*lo
    return w*np.sign(a),v,a
def geom(Z=1.,at=(150,300),st=0.):
    """distance (inside +) and place along the wall in units of the far view; os at 'at' for close-ups (Z>1)"""
    u,v,a=outline(st);P=loc(u,v);os=loc(np.array(0.),np.array(158.+6*st));
    # place along the wall: s=0 at the opening. a runs -pi..pi with the TOP at 0 -> shift
    seg=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=seg[-1];s=np.where(a<0,-(seg),(L-seg));s=np.where(a<0,-seg,L-seg)
    Q=P if Z==1 else (P-os)*Z+np.array(at);osp=os if Z==1 else np.array(at,float);hh,ww=H+2*PAD,W+2*PAD
    ins=np.zeros((hh,ww),np.uint8);cv2.fillPoly(ins,[((Q+PAD)*16).round().astype(np.int32)],1,shift=4)
    d1=cv2.distanceTransform(ins,cv2.DIST_L2,5);d0=cv2.distanceTransform(1-ins,cv2.DIST_L2,5)
    # nearest wall point
    g=np.ones((hh,ww),np.uint8);q=(Q+PAD).round().astype(int);ok=(q[:,0]>=0)&(q[:,0]<ww)&(q[:,1]>=0)&(q[:,1]<hh);dd=np.repeat(q,1,0)
    den=np.stack([np.interp(np.linspace(0,1599,9000),np.arange(1600),Q[:,i]) for i in(0,1)],1);sden=np.interp(np.linspace(0,1599,9000),np.arange(1600),s*1.0);sden=np.where(np.linspace(0,1599,9000)<799.5,sden,sden);q=(den+PAD).round().astype(int);ok=(q[:,0]>=0)&(q[:,0]<ww)&(q[:,1]>=0)&(q[:,1]<hh);g[q[ok,1],q[ok,0]]=0
    _,lab=cv2.distanceTransformWithLabels(g,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);lut=np.zeros(lab.max()+1);lut[lab[q[ok,1],q[ok,0]]]=sden[ok];S_=lut[lab];S_=np.where(np.abs(S_)<L/2-90,gaussian_filter(S_,3.2*Z),S_)
    d=np.where(ins>0,d1,-d0);c=slice(PAD,-PAD);d=gaussian_filter(d,.8);cs=gaussian_filter(np.cos(S_/60),1.5);return dict(d=(d/Z)[c,c],s=S_[c,c],ins=(ins>0)[c,c],os=osp,L=L,Z=Z,st=st,P=Q)
def thick(s,st):
    a=np.abs(s);k=np.clip((a-60)/130,0,1);k=k*k*(3-2*k);return (13.5-6.*st)*(1-k)+23*k
LOW=(-46.,128.);HIGH=None
def pthick(s,s0,s1,T):q=np.clip((s-(s0+s1)/2)/((s1-s0)/2),-1.2,1.2);return T*np.sqrt(np.clip(1-np.abs(q)**3.2,0,1))
def womb(Z=1.,at=(150,300),st=0.,low=True,lift=0.,op=0.,plc=True,push=0.):
    """returns layers: back (water), wall+cervix, placenta. op = half width of the canal, lift = edge off the wall, push = dent by a finger"""
    G=geom(Z,at,st);d,s,Lh=G['d'],G['s'],G['L']/2;os=G['os'];n1,n2,n3,n5=nz(1.3,5),nz(5,6),nz(14,7),nz(2.6,9);xl,yl=(X-os[0])/Z,(Y-os[1])/Z;c_,s_=math.cos(TILT),math.sin(TILT);u=xl*c_+yl*s_;v=-xl*s_+yl*c_
    th=thick(s,st);W1=(d<0)&(d>-th);LC=50.
    # neck of the womb: a firm block with a narrow passage
    hw=27-4*np.clip(v/LC,0,1)+3.5*np.sin(np.clip(v/LC,0,1)*np.pi)+op*.55;neck=np.minimum(hw-np.abs(u),LC-v-np.clip(np.abs(u)-hw+13,0,99)**2/26);nk=(neck>0)&(v>-4)&(d<0);
    sw=np.abs(-d-th/2)-th/2;sn=-np.where(v>-6,neck,-99);kk=9.;hh=np.clip(.5+.5*(sw-sn)/kk,0,1);sm=sw*(1-hh)+sn*hh-kk*hh*(1-hh);solid=(d<0)&(sm<0);nk=solid&(hh>.5);blend=solid&(hh<=.5)&(hh>.03)
    cw=1.1+op+.9*np.exp(-((v)/3.)**2)*(1+op*.1)+.6*np.exp(-((v-LC)/5.)**2);can=(np.abs(u+.5*np.sin(v/6.))<cw)&(v>-2)&(v<LC+2)&(d<.8)&(solid|(d>-3))
    col=np.zeros((H,W,3));hgt=np.where(W1,np.sqrt(np.clip(1-(2*(-d)/th-1)**2,0,1))*th*.5,0);hgt=np.where(solid&(v>-14),np.maximum(hgt*np.clip(1-(v+14)/20,0,1),np.sqrt(np.clip(-sm,0,13)*2/13)*7*np.clip((v+14)/20,0,1)+hgt*0),hgt)*Z;gy,gx=np.gradient(gaussian_filter(hgt,1.1));N=1/np.sqrt(1+gx*gx+gy*gy);sh=(-gx*.52-gy*.60)*N
    f=-d/th;ss_=s/(1+.35*st*np.exp(-(s/90)**2));fib=.11*np.sin(f*15+2.*np.sin(ss_/13)+n3*1.2)+.07*np.sin(f*37+ss_/6)+.045*n1;m=ramp(np.clip(.47+.34*np.clip(sh,-1,1)+fib-.10*np.abs(2*f-1)**4,0,.99),MYO,.8)
    for i in range(-24,25):                                    # vessel holes in the muscle
        s0=i*14.5+3*math.sin(i*2.1);e=((ss_-s0)/2.6)**2+((-d-th*(.52+.14*math.sin(i*1.7)))/1.9)**2;k=W1&(np.abs(s0)>34);m[k&(e<1.7)]=(58,8,22);q=k&(e<1);m[q]=ramp(np.clip(.8-.5*e,0,.99),hx('5a0818 a01c2c d8443c ff9070') if i%2 else hx('141a4c 2c3e8c 5474c4 a0bcec'),.8)[q]
    cz=nk|blend;cr=.10*np.sin((v+u*.5)/1.5+n2)*np.sin((v-u*.5)/1.9)+.05*n5+.10*np.exp(-((np.abs(u)-cw-2)/2.)**2);cc=ramp(np.clip(.58+.34*np.clip(sh,-1,1)+cr-.004*v,0,.99),CX_,.8);zz=np.clip((v+2)/16,0,1)*np.clip((hw+8-np.abs(u))/12,0,1);k=solid&(np.abs(u)<hw+14)&(BB<zz);m[k]=cc[k]
    dec=W1&(-d<2.6)&(~((np.abs(u)<cw+1)&(v>-3)));m[dec]=ramp(np.clip(.66+.14*np.sin(ss_*1.1)+.08*n1,0,.99),CX_,.8)[dec]
    solid&=~can;col[solid]=m[solid];col[can]=ramp(np.clip(.20+.10*np.sin(v/2.)-.3*(np.abs(u)/(cw+.1))**2+.1,0,.99),hx('1c0410 3c0a1c 64182c 902c3c'),.8)[can];al=solid|can
    e=al&~(cv2.erode(al.astype(np.uint8),np.ones((3,3)))>0);col[e]=(24,4,12);e=solid&(cv2.dilate((G['ins']|can).astype(np.uint8),np.ones((3,3)))>0);col[e]=(70,14,28)
    wall=np.dstack([col,al*255]).astype(np.uint8)
    ins=G['ins'];gl=np.exp(-(((X-105)/95)**2+((Y-150)/150)**2)) if Z==1 else np.exp(-(((X-90)/130)**2+((Y-90)/170)**2));w=ramp(np.clip(.20+.36*gl+.05*np.sin(Y/9+X/19+n3)+.04*np.sin(X/13-Y/23+n3*1.4)-.14*np.exp(-np.clip(d,0,99)/9),0,.99),WATR,.95);back=np.dstack([w,ins*255]).astype(np.uint8)
    out=dict(back=back,wall=wall,os=os,Z=Z);PLm=np.zeros((H,W),bool)
    if plc:
        if low:s0,s1,T=LOW[0],LOW[1],33.;sp=s*(1-.10*st*0)
        else:s0,s1,T=-Lh+8,-Lh+168,33.;sp=np.where(s>0,s-2*Lh,s);s0,s1=-Lh-42,-Lh+118
        lf=np.clip(((s0+66)-sp)/66,0,1.3)**1.45*21*lift+push*10*np.exp(-(sp/13)**2);t=pthick(sp,s0,s1,T);dd=d-lf;pl=ins&(dd>.0)&(dd<t)&(sp>s0)&(sp<s1);r=dd/np.maximum(t,.1)
        q=(sp-s0)/21.+.25*np.sin(dd/5.);lob=np.abs(((q+.5)%1)-.5);im=np.zeros((H,W,3));fine=F3.cells(H,W,int(6+3*Z),int(5+2.4*Z),PLC,(40,4,12),4)[0]
        vv=.44+.10*n5*.5+.20*np.clip(1-lob*3,0,1)*0+.26*np.cos(lob*np.pi*.98)-.10-.22*(1-np.clip(r/.18,0,1))*.6+.10*np.clip(-(gx+gy),-1,1);im=ramp(np.clip(vv,0,.99),PLC,.8).astype(float)*.62+fine*.38
        # little trees of vessels hanging from the baby's side of it
        br=np.abs(np.sin(q*np.pi*1.0+np.pi/2))<.10*(1.2-r)+.02;im[pl&br&(r>.16)&(r<.9)&(np.sin(dd*1.4)>-.8)]=(236,118,96);b2=(np.abs(((r*4+lob*2.6)%1)-.5)<.07)&(lob<.46)&(r>.2)&(r<.86);im[pl&b2]=(206,82,74)
        im[pl&(lob>.47)&(r<.66)]=(44,4,14)
        k=pl&(t-dd<4.2);im[k]=ramp(np.clip(.56+.10*np.sin(sp/4.)+.12*n5*.5-.03*(t-dd),0,.99),PLT,.8)[k]
        for i,cq in((0,(200,50,60)),(1,(66,92,196))):
            k=pl&(np.abs(t-dd-3.0-1.3*np.sin(sp/7.+i*3))<.7)&(np.sin(sp/11.+i*2.2)>-.35);im[k]=cq
        e=pl&(cv2.erode(pl.astype(np.uint8),np.ones((3,3)))==0);im[e]=(22,2,10);PLm=pl;out['pl']=np.dstack([im.clip(0,255),pl*255]).astype(np.uint8)
        gap=ins&(d<lf*np.sqrt(np.clip((sp-s0+2)/15,0,1)))&(sp>s0-2)&(sp<s1)&(lf>1.2);out['gap']=gap;g=ramp(np.clip(.36+.14*np.sin(sp/3.2+d)+.10*n5,0,.99),hx('4a0410 780a18 a81420 d02c2c ee5a48'),.85);out['gapim']=g.astype(np.uint8)
    out.update(d=d,s=s,u=u,v=v,plm=PLm,can=can,solid=solid,neck=nk,ins=ins);return out
def bgr():
    v=.24+.09*nz(34,2,2)+.05*nz(9,3,3)+.34*np.exp(-(((X-60)/130)**2+((Y-70)/190)**2))+.10*np.exp(-(((X-240)/90)**2+((Y-440)/90)**2));return ramp(np.clip(v,0,.99),hx('020c0a 061a16 0c2c24 164434 266048 40825e 68a67c'),.95).astype(np.uint8)
def lay(im,a):k=a[...,3]>0;im[k]=a[...,:3][k]
KEEP_=('back','wall','pl','os','gapim')
def slim(o):
    r={k:o[k] for k in KEEP_ if k in o};
    if 'gap' in o:r['pack']=o['gap'];r['gapim']=o['gapim']*o['gap'][...,None]
    return r
if __name__=='__main__':
    import time;t=time.time();b=bgr();w=womb();n=womb(low=False);print(w['os'],time.time()-t)
    c=womb(2.3,(150,318),st=1.,lift=1.);e=womb(2.3,(150,318),op=5.);F=fetus(0,0,50,146,196,rz=12);F2=fetus(0,0,50,152,226,rz=8);FN=fetus(0,0,115,150,20,rz=12);T=[]
    for q,f in((n,F2),(w,F),(c,FN),(e,FN)):
        a=b.copy();lay(a,q['back'])
        a[f['m']&(q['ins'])]=f['im'][f['m']&q['ins']]
        if 'gap' in q:a[q['gap']]=q['gapim'][q['gap']]
        lay(a,q['pl']);lay(a,q['wall']);T.append(a)
    show(T,D+'tmp/w.png',k=1.5);print(time.time()-t)
