"""the two women: ivory scarf + glasses, 70; deep green scarf, 38"""
import geope
from geope import *
from facepe import paint
import time;t0=time.time();A_='/home/claude/px/vid/typingerror/a/'
IV=hx('2e2228 54444a 7c6a6c a29088 c2b2a4 d8ccbc e8dfd0 f3ecdf faf6ec fefcf6 ffffff');WN=hx('1e0a10 3c121a 5e1e26 822e32 a24440 be5f50 d68068 e8a488 f4c8ac fce6d2 fff6ea')
EM=hx('04181a 082c2c 0e4440 165e54 227a6a 389684 5cb0a0 88c8b8 b4dfd2 dcf2ea ffffff');NV=hx('0c1028 161e44 243262 364a82 4e66a0 6c86bc 90a8d2 b4c8e6 d6e4f4 f4faff ffffff')
S1=hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff');S2=hx('240e0c 451c16 6a2e20 8e462e ac6242 c48058 da9e76 ecbc98 f8d8bc feeedc ffffff')
U1=hx('2a1c14 4a3426 6c4e38 8c6a4c a88460 c09e78 d4b892 e6d0ae f2e4ca faf4e2 ffffff');U2=hx('0c0e20 181c38 262c50 383f68 4c5480 646c98 8088b0 9ea6c6 bec4da dee2ec ffffff')
def shp(old):
    def f(v,n):
        v=np.array(v,float)
        if n!='tunic':
            y=v[:,1];w=np.clip((y-.60)/.05,0,1)
            if old:
                j=np.exp(-((y-.690)/.018)**2)*np.exp(-((np.abs(v[:,0]+.006)-.044)/.016)**2)*(v[:,2]>-.05);v[:,1]-=.004*j;v[:,2]+=.003*j;ck=np.exp(-((y-.722)/.016)**2)*np.exp(-((np.abs(v[:,0]+.006)-.040)/.014)**2)*(v[:,2]>-.05);v[:,2]-=.005*ck;v[:,0]=(v[:,0]+.006)*(1-.01*w)-.006
            else:v[:,0]=(v[:,0]+.006)*(1-.045*w)-.006
        return v
    return f
def face(old,yaw,pitch=0,ext=.42,cen=(-.004,.672,0)):
    geope.TUc=U1 if old else U2;g=shp(old);d=fix(sprite([('skinf','.',S1 if old else S2,'skin'),('hijab','.',IV if old else EM,'x'),(D+'tunic.glb','.',WN if old else NV,'skin',drape)],300,520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=16,deform=lambda v,n:g(hijab(v,n),n)))
    P=d['P'].astype(float).copy();
    if not old:P[...,0]=(P[...,0]+.006)/.955-.006
    return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32),view=d['view'])
def seg(x,y,pts,w):
    d=np.full(x.shape,9.)
    for (a,b),(c,e) in zip(pts,pts[1:]):vx,vy=c-a,e-b;q=np.clip(((x-a)*vx+(y-b)*vy)/(vx*vx+vy*vy),0,1);d=np.minimum(d,np.hypot(x-a-vx*q,y-b-vy*q))
    return np.exp(-(d/w)**2)
def age(im,P,sk):
    """lines of seventy years, light grey brows"""
    im=im.astype(float);x,y,z=P[...,0].astype(float),P[...,1].astype(float),P[...,2];k=sk&(z>-.045);L=np.zeros(x.shape);cx=-.006
    for i,yy in enumerate((.802,.812,.822)):L=np.maximum(L,(.8-.12*i)*seg(x,y,[(cx-.036,yy-.003),(cx-.018,yy+.0015),(cx,yy-.001),(cx+.018,yy+.0015),(cx+.036,yy-.003)],.0010))
    for s in(-1,1):
        ex=cx+s*.0365;o=ex+s*.0195
        for a,b in((.010,.006),(.011,.000),(.009,-.006)):L=np.maximum(L,.85*seg(x,y,[(o,.763+b*.5),(o+s*a,.763+b*1.5)],.0009))
        L=np.maximum(L,.75*seg(x,y,[(ex-s*.013,.7535),(ex,.7488),(ex+s*.014,.7520)],.0010));L=np.maximum(L,.45*seg(x,y,[(ex-s*.008,.7465),(ex+s*.004,.7430),(ex+s*.016,.7455)],.0010))
        L=np.maximum(L,1.*seg(x,y,[(cx+s*.0185,.7265),(cx+s*.0285,.7135),(cx+s*.0330,.7020)],.0013));L=np.maximum(L,.6*seg(x,y,[(cx+s*.0275,.6930),(cx+s*.0300,.6840)],.0012));L=np.maximum(L,.5*seg(x,y,[(cx+s*.0045,.780),(cx+s*.0040,.787)],.0009))
        L=np.maximum(L,.35*seg(x,y,[(cx+s*.042,.735),(cx+s*.046,.718)],.0012))
    for q in(-.012,-.006,0,.006,.012):L=np.maximum(L,.35*seg(x,y,[(cx+q,.7095),(cx+q*.95,.7125)],.0007))
    im[k]=(im*(1-.46*L[...,None])+np.array([70,26,26])*.10*L[...,None])[k]
    bh=np.zeros(x.shape,bool)
    for c0 in((44,24,26),(82,48,42)):bh|=(np.abs(im-np.array(c0)).sum(-1)<14)
    bh&=k&(y>.771);im[bh]=np.where((((x*2600).astype(int)+(y*1700).astype(int))%3==0)[...,None],np.array([206,198,190]),np.array([142,130,126]))[bh];return np.clip(im,0,255).astype(np.uint8)
def glasses(im,d,pal=((60,40,20),(214,166,70),(255,232,160))):
    import cv2
    P=d['P'];ok=d['face']
    def px(x,y):e=np.where(ok,np.hypot(P[...,0]-x,P[...,1]-y),9);j=e.argmin();return np.array([j%im.shape[1],j//im.shape[1]])
    a=px(-.0425,.759);b=px(.0305,.759);w=int(np.linalg.norm(b-a)*.40);h=int(w*.86);L=im.copy()
    for c in(a,b):
        cv2.ellipse(L,tuple(int(q) for q in c),(w-1,h-1),0,0,360,(210,232,236),-1)
    B=np.zeros(im.shape[:2],bool);bb=np.tile(B8,(66,38))[:im.shape[0],:im.shape[1]]
    for c in(a,b):
        yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];u,v=(xx-c[0])/w,(yy-c[1])/h;r=np.hypot(u,v);im[(r<.93)&(np.abs(u+v+.75)<.12)]=np.clip(im[(r<.93)&(np.abs(u+v+.75)<.12)]*.7+80,0,255)
        for th,cc in((5,pal[0]),(3,pal[1])):cv2.ellipse(im,tuple(int(q) for q in c),(w,h),0,0,360,cc,th)
        cv2.ellipse(im,tuple(int(q) for q in c),(w,h),0,190,280,pal[2],1)
    m=(a+b)/2
    for th,cc in((5,pal[0]),(3,pal[1])):cv2.ellipse(im,(int(m[0]),int(m[1]-1)),(max(3,int(np.linalg.norm(b-a)/2-w)),6),0,180,360,cc,th)
    for c,s in((a,-1),(b,1)):
        p=(int(c[0]+s*w),int(c[1]-3));q=(int(c[0]+s*(w+15)),int(c[1]-6))
        for th,cc in((5,pal[0]),(3,pal[1])):cv2.line(im,p,q,cc,th)
    return im
PW=hx('14102c 241e4a 383070 504896 6a64b4 8a86cc aaa8de c6c6ec dcdef6 eef0fc ffffff');TL=hx('081c1a 0e302c 164a42 20665a 308474 4aa28e 70bca6 9ad2be c2e6d6 e4f6ee ffffff');U5=hx('3a2444 5c3c62 805a82 a27ca0 c2a0bc dcc2d4 ecdce6 f6eef4 fcf8fc ffffff ffffff')
S5=hx('2e120e 52261c 7a3c2c a05440 c07054 d68c6c e8aa88 f4c6a6 fbdec4 fff0e0 ffffff')
def her(yaw,pitch,ext,cen):
    geope.TUc=U5;g=shp(False);d=fix(sprite([('skinf','.',S5,'skin'),('hijab','.',PW,'x'),(D+'tunic.glb','.',TL,'skin',drape)],300,520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=16,deform=lambda v,n:g(hijab(v,n),n)))
    P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.955-.006
    return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32),view=d['view'])
def fpaint(d,eye=.9,worry=0.,gaze=(0,0),smile=.8):
    a=paint(d['im'],d['P'].astype(float),d['face'],eye,worry,gaze,1.,0.,smile,0.,.22);b=age(a,d['P'],d['face']);return (a*.70+b*.30).astype(np.uint8)
if __name__=='__main__':
    o=dict(F=her(-8,1,.47,(-.004,.690,0)),B=her(22,2,.62,(-.01,.60,0)));pickle.dump(o,open(A_+'face.pkl','wb'));I=[]
    c=sprite([('colon','.','colon','haustra')],300,520,ext=.62,cen=(.012,.19,.03),yaw=-6,pitch=4,aon=20);pickle.dump({k:v for k,v in c.items() if k!='pix'},open(A_+'colon.pkl','wb'))
    for q in o.values():
        a=fpaint(q);a[~q['m']]=(230,190,120);I+=[a]
    a=c['im'].copy();a[~c['m']]=(20,30,60);I+=[a];cv2.imwrite('/home/claude/px/vid/typingerror/t/face.png',np.concatenate(I,1)[...,::-1]);print(time.time()-t0)
