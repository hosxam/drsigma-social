"""his lap seen from his left: white kandura over two thighs, brass tray, woven bolster, carved screen. metres"""
import sys;sys.path.insert(0,'/home/claude/px/vid/fadedstripe')
from geo import *
import time;t0=time.time();HERE='/home/claude/px/vid/fadedstripe/'
KP=hx('2a3058 454c78 646c98 848cb2 a3aac8 bec5da d3d9e8 e4e8f1 f1f4f9 fbfcfe ffffff')
BR=hx('2a1206 4a240a 6e3c10 925618 b47422 d09432 e6b24a f4cc6c fbe298 fff2c8 ffffff')
CAM=camera(0,24,1040,(0,0,0))
def ytop(z):
    a=.078**2-(z+.030)**2;b=.086**2-(z-.150)**2;ya=np.where(a>0,np.sqrt(np.maximum(a,0)),-1)-.129;yb=np.where(b>0,np.sqrt(np.maximum(b,0)),-1)-.150;sg=-.118+.9*(z-.055)**2*4
    y=np.maximum(np.maximum(ya,yb),np.where((z>-.02)&(z<.14),sg,-9));y=np.where(z<-.09,-.081-.0-np.clip(-.09-z,0,1)*6-.02,y);return np.where(z>.215,-.115-(z-.215)*5.5,y)
def lapm(shift=0.):
    zs=np.linspace(-.13,.30,220);y0=gaussian_filter(ytop(zs),6);Lk_=.36;s_=np.linspace(0,.80,260);V=[]
    for s in s_:
        q=max(0,s-Lk_);a=min(q/.070,1.42);x=.27-min(s,Lk_)-.070*np.sin(a)-0*q;dy=-.070*(1-np.cos(a))-max(0,q/.070-1.42)*.070
        f=.0045*np.sin(zs*70+s*11+1.6*np.sin(s*14))+.0030*np.sin(s*46+zs*24+2*np.sin(zs*30))+.0022*np.sin(zs*150-s*30);f=f*(.35+.65*np.clip(np.abs(np.sin(zs*17+1)),0,1))+.004*np.sin(s*70-zs*10)*np.exp(-((s-.10)/.06)**2)
        sp=1+.16*min(1,q/.2);f=f*1.7+.0062*np.sin(s*30+zs*46+1.5*np.sin(zs*19))*np.clip(np.sin(zs*9+s*6+.6),0,1)+.005*np.sin(zs*60+1.2*np.sin(s*20))*np.clip((zs-.13)/.08,0,1);V.append(np.stack([np.full_like(zs,x)-f*np.sin(a)*1.2,y0+dy+f*np.cos(a)*1.2,(zs-.06)*sp+.06],1))
    n=len(zs);V=np.concatenate(V);i,j=np.meshgrid(np.arange(len(s_)-1),np.arange(n-1),indexing='ij');a=(i*n+j).ravel();F=np.concatenate([np.stack([a,a+1,a+n],1),np.stack([a+1,a+n+1,a+n],1)]);return trimesh.Trimesh(V,F,process=False)
def torso():
    def f(u,v):
        a=(u)*2*np.pi;y=lp(-.13,.34,v);r=np.interp(y,[-.13,-.06,.04,.16,.34],[.120,.142,.140,.122,.112]);w=.009*np.sin(y*62+2*np.sin(a*2))*np.exp(-((y+.05)/.06)**2)+.003*np.sin(a*9+y*14);return (.262+(r+w)*np.cos(a),y,.03+(r+.02+w)*np.sin(a))
    return grid(f,150,120)
def tray(cx=-.093,cz=-.215,y=-.100,r=.100):
    P=[(0,-.012),(r*.86,-.012),(r,.004),(r*1.02,.010),(r,.012),(r*.93,.002),(r*.90,.0),(0,.0)];n=90;th=np.linspace(0,2*np.pi,n,endpoint=False);R_=[np.stack([cx+q*np.cos(th)*(1 if i in(0,7) else 1+.018*np.cos(th*18)*(q>r*.95)),np.full(n,y+h),cz+q*np.sin(th)*(1 if i in(0,7) else 1+.018*np.cos(th*18)*(q>r*.95))],1) for i,(q,h) in enumerate(P)];m=loft(R_);m.fix_normals();return m
def scene():
    P=[(lapm(),None,KP,'cloth','lap'),(torso(),None,KP,'cloth','tor'),(tray(),None,BR,'gloss','tray'),(cyl((-.093,-.60,-.215),(-.093,-.11,-.215),.018,20),None,Q['wood'],'gloss','leg')]
    zb=-.50;m=grid(lambda u,v:(lp(-.25,.25,u),lp(-.265,-.045,v)-0,zb+.055*np.sqrt(max(0,1-(2*v-1)**2))+.004*np.sin(u*40)*np.sin(np.pi*v)),160,60);P.append((m,None,Q['coral'],'cloth','bol'))
    m=grid(lambda u,v:(lp(-.25,.25,u),-.268-.012*(v>.93)+.006*np.sin(u*17+v*9),lp(zb-.02,-.28,v)),120,60);P.append((m,None,Q['violet'],'cloth','seat'));P.append((BX(-.25,.25,-.60,-.275,-.30,-.285),None,Q['violet'],'cloth','front'))
    P.append((BX(-.4,.4,-.7,.5,zb-.06,zb-.05),None,Q['wall'],'wall','wall'));P.append((BX(-.5,.5,-.62,-.60,-.6,.6),None,Q['floor'],'x','flo'));return P
def q8(L,h,w,n=9):bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return (np.clip(np.floor(L*n+bb*.95+.5)/n,0,None))[...,None]
if __name__=='__main__':
    T='t' in sys.argv;w,h=300,520;d=render(scene(),CAM,w,h,aon=6 if T else 26,aol=.06,edge=.006,line=(18,10,40),pls=[((-.30,.42,.10),.55,.25),((.10,.30,.55),.7,.35)]);nm=np.array(d['names']+['']);p=nm[d['pid']];A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];bb=np.tile(B8,(66,38))[:h,:w]
    L0=np.minimum(d['PL'][0]*1.9,1.35);L1=np.minimum(d['PL'][1]*1.3,1.);o={}
    idx=lambda v,pal:pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+bb*.85),0,len(pal)-1).astype(int)]
    v=.02+.80*d['v']+.13*np.minimum(L0,1)+.05*L1
    base=np.zeros((h,w,3))
    for i,pl in enumerate(d['pal']):base[d['pid']==i]=idx(v,pl)[d['pid']==i]
    # woven bolster: bands of diamonds and teeth
    sad=[hx('1c0610 3a0c18 6a1420 9c2028 c83a34 ec6a4c ffb084'),hx('0a0812 16121e 28222e 3e3440 5a4c56 7e6c70 a89890'),hx('5a4a50 8a7670 b4a08e d6c6ac efe4cc fbf6e6 ffffff'),hx('4a2408 7a420c ac680f d8941e f4bc3c ffde7c fff4c4')]
    k=p=='bol';t=(y+.265)/.22;sx=x*1000/11.;c=np.zeros((h,w),int);tri=np.abs((sx%2)-1)
    for lo,hi,a,b,kind in((.0,.08,1,1,0),(.08,.12,3,3,0),(.12,.26,0,2,1),(.26,.30,1,1,0),(.30,.70,0,1,2),(.70,.74,1,1,0),(.74,.88,0,2,1),(.88,.92,3,3,0),(.92,1.01,1,1,0)):
        q=k&(t>=lo)&(t<hi);u_=(t-lo)/(hi-lo)
        if kind==0:c[q]=a
        elif kind==1:c[q]=np.where(tri>u_,b,a)[q]
        else:r_=np.abs(((x*1000/34.)%2)-1)+np.abs(u_-.5)*2;c[q]=np.where(r_<.35,3,np.where(r_<.62,1,np.where(r_<.95,2,0)))[q]
    for i,pl in enumerate(sad):base[k&(c==i)]=idx(v*1.05,pl)[k&(c==i)]
    # carved screen with lamp light behind
    k=p=='wall';gx,gy=x*1000/36.,y*1000/36.;fx,fy=gx-np.round(gx),gy-np.round(gy);r=np.hypot(fx,fy);an=np.arctan2(fy,fx);star=r*(1+.24*np.cos(an*8));hole=(star<.36)&(star>.13);ed=(np.abs(star-.36)<.045)|(np.abs(star-.13)<.03)
    WL=hx('08181e 0c2830 123a44 1a4e58 24646c 347c80 4c9896');GLW=hx('6a2408 a4480c dc7c1a fcae3c ffd87c fff2c0');lum=np.exp(-((x+.10)**2+(y-.02)**2)/(2*.10**2))
    base[k]=idx(v*.9+.10*lum,WL)[k];base[k&hole]=idx(.18+.80*lum+.08*np.sin(x*90),GLW)[k&hole];base[k&ed&~hole]=(8,18,26)
    k=p=='tray';rr=np.hypot(x+.093,z+.215);an=np.arctan2(z+.215,x+.093);eg=k&(((np.abs(rr-.082)<.0012)|(np.abs(rr-.058)<.0012)|((rr>.058)&(rr<.082)&(np.abs(np.sin(an*14))*.024+.058>rr)&(np.abs(np.sin(an*14))*.024+.0555<rr))|((rr<.05)&(np.abs(rr-.030-.012*np.cos(an*8))<.0014))));base[eg]*=.55
    amb=np.array([.52,.54,.70]);lam=np.array([.56,.43,.24]);key=np.array([.16,.17,.20])
    k=p=='wall';im=base*(amb+q8(L0,h,w)*lam+q8(L1,h,w)*key);im[k&hole]=base[k&hole];e=d['e']&~k;im[e]=(18,10,40)
    # stitched band down the front of the kandura
    im=np.clip(im,0,255).astype(np.uint8);o=dict(im=im,front=(p=='tor'),lap=(p=='lap'),L=L0.astype(np.float16),pal_ix=np.clip(np.floor(np.clip(v,0,.999)*11+bb*.85),0,10).astype(np.int8),light=(amb+q8(L0,h,w)*lam+q8(L1,h,w)*key).astype(np.float16),e=e)
    pickle.dump(o,open(HERE+'a/lap.pkl','wb'),4);H_=pickle.load(open(HERE+'a/hand.pkl','rb'));D=[]
    for q,(wx,wy),gp in((H_['pill'][0],(206,244),1),(H_['hold'],(150,170),0)):
        i=im.copy();dx,dy=int(wx-q['wr'][0]),int(wy-q['wr'][1])
        def pst(a,m):
            hh,ww=m.shape;ys=slice(max(0,dy),min(h,dy+hh));xs=slice(max(0,dx),min(w,dx+ww));mm=m[ys.start-dy:ys.stop-dy,xs.start-dx:xs.stop-dx];i[ys,xs][mm]=a[ys.start-dy:ys.stop-dy,xs.start-dx:xs.stop-dx][mm]
        pst(q['im'],q['m'])
        if 'g' in q:pst(q['g'],q['gm']);pst(q['im'],q['front'])
        pst(q['s'],q['sm']);i[o['front']]=im[o['front']]
        if gp:g=H_['glass'];gx0,gy0=57-60,262-110;Y0=slice(gy0,gy0+140);i[Y0,0:117][g[1][:,3:]]=g[0][:,3:][g[1][:,3:]]
        D.append(i)
    cv2.imwrite(HERE+'t/lap.png',cv2.resize(np.concatenate([im]+D,1),None,fx=1.6,fy=1.6,interpolation=0)[...,::-1]);print(time.time()-t0)
