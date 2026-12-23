"""the field of tall grass: drawn live, every blade, in perspective"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/slowwires']
from kit import *
import kit
HERE='/home/claude/px/vid/slowwires/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
X,Y=X_,Y_;DZ=np.tile(B8+.5,(66,38))[:H,:W];u8=lambda a:np.clip(a,0,255).astype(np.uint8)
RN=np.random.default_rng(2).random((H,W));FO,HC,HOR=330.,1.95,176
def paste(im,a,m,x,y,al=1.,tint=None,ctr=True):
    h,w=m.shape
    if ctr:x-=w/2;y-=h/2
    x,y=int(round(x)),int(round(y));H_,W2=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W2,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def spr(im,d,x,y,s=1.,al=1.,tint=None):
    a,m=d['im'],d['m']
    if s!=1:sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));a=cv2.resize(a,sz,interpolation=0);m=cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
    paste(im,a,m,x,y,al,tint)
# ------------------------------------------------ skies
def _sky(pal,sun,sc,seed=3,cl_=1.):
    n=noise(H,W,(9,46),seed) if False else cv2.resize(noise(H,60,9,seed).astype(np.float32),(W,H),interpolation=1);n=(n-n.mean())/n.std();v=.80*np.clip(Y/HOR,0,1.2)**1.1*.8+.09*n*cl_*np.clip(1.2-Y/HOR,0,1)
    if sun:v=v+.42*np.exp(-np.hypot((X-sun[0])/1.3,Y-sun[1])/46.)
    c=ramp(np.clip(v,0,.99),hx(pal),.9)
    if sun:d=np.hypot(X-sun[0],Y-sun[1]);c[d<sc]=(255,250,222);c[(d>=sc)&(d<sc+2)]=(255,226,160)
    # far hills
    for j,(b,a,pc) in enumerate(((HOR-16,9,.62),(HOR-6,6,.40))):
        y=b+a*np.sin(np.arange(W)*.021+j*2+seed)+a*.5*np.sin(np.arange(W)*.057+j*4);k=(Y>y)&(Y<HOR+4);q=ramp(np.clip(pc+.05*noise(H,W,3,9+j)+.10*(Y-y)/30,0,.99),hx(pal),.8);c[k]=u8(q[k]*(.62 if j else .80))
    return c
SKY=dict(dawn=_sky('3a3a6c 5a4c84 805e96 aa749c d08e98 ecaa92 fac894 fee2ae fff4d0',(214,140),13),dusk=_sky('0a0e22 121a34 1c2844 2a3854 3c4a62 525e70 6c747e 8a8c8c',None,0,7,2.2),noon=_sky('3a78b0 5290c2 6ca8d0 88bedc a6d2e6 c4e2ec dcf0f0 f2faf4',(70,60),12,5,1.6))
GP=dict(dawn=(hx('241c1e 3a2e20 584420 7c6026 a4822e c8a23c e6c258 f8de86 fff4bc'),(250,214,160)),dusk=(hx('080c14 0e1620 16222a 203036 2c4042 3a5250 4c6660 627c72 80968a'),(64,76,92)),noon=(hx('1a2616 2a3c18 40581c 5c7824 7c9830 9eb642 c0d05e dee68a f6f8c0'),(190,214,190)))
SOIL=dict(dawn=hx('3a2420 5a3a28 7e5634 a07444 c09258 dab076 eecc98 fae4bc'),dusk=hx('0e1218 181e26 242c34 323c42 424e52 566262 6e7a76 8a948e'),noon=hx('3a2c20 5a4630 7c6444 9c825a bca074 d6bc92 ecd8b4 faeed4'))
# ------------------------------------------------ blades: world rows
_r=np.random.default_rng(21);PER=24.                       # the field repeats every 24 m
def _rows(z0,z1,dz,den,wd):
    out=[]
    for z in np.arange(z0,z1,dz):
        n=int(2*wd*den);x=_r.uniform(-wd,wd,n);out.append((z+_r.uniform(-.4,.4)*dz,x,_r.uniform(.80,1.25,n),_r.uniform(-.22,.22,n),_r.integers(0,4,n),_r.uniform(0,6.3,n)))
    return out
NEAR=_rows(0,PER,.17,17,4.6);FAR=_rows(0,PER,.62,9,13.)
xp=lambda z:.34*np.sin(z*2*np.pi/PER*2)+.12*np.sin(z*2*np.pi/PER*5)
_gy=np.maximum(Y-HOR,.6);_Z0=FO*HC/_gy;_gn=noise(512,512,2.2,31);_gn2=noise(512,512,14,32)
def field(t,sc,k=1.,mood='dawn',figs=(),cx=0.,wind=1.,mix=0.,mood2='dusk',fork=0.,hw=.36,tall=1.,hc=HC,dark=0.):
    """sc metres walked, k how clear the path is, figs [(sprite,x offset from path,distance,scale of sprite px per metre,anchor)], fork 0..1 second path"""
    im=SKY[mood].copy();pal,air=GP[mood];so=SOIL[mood]
    if mix>0:m2=RN<mix;im[m2]=SKY[mood2][m2];pal=pal*(1-mix)+GP[mood2][0]*mix;air=np.array(air)*(1-mix)+np.array(GP[mood2][1])*mix;so=so*(1-mix)+SOIL[mood2]*mix
    air=np.array(air,float);g=Y>HOR;_Z=_Z0*hc/HC;fs=.46*(1 if hc==HC else 1.)
    # ground
    Xw=(X-150)*_Z/FO+cx;zw=_Z+sc;a=_gn[(zw*46).astype(int)%512,(Xw*60).astype(int)%512];b=_gn2[(zw*46).astype(int)%512,(Xw*60).astype(int)%512];nl=len(pal)
    v=.20+.05*a+.05*b+.10*np.clip((_Z-3)/20,0,1);q=np.clip(np.floor(v*nl+DZ*.8),0,nl-1).astype(int);im[g]=pal[q][g]
    dp=np.abs(Xw-xp(zw));pm=dp<hw*(1+.18*a)
    if fork>0:f2=np.abs(Xw-xp(zw)-np.clip(zw-FORKZ(sc),0,9)*.62)<hw*(1+.18*a);
    v=.52+.10*a+.13*b-.35*np.clip(dp/hw-.72,0,1);q=np.clip(np.floor(v*8+DZ*.8),0,7).astype(int);e=g&pm&(DZ<k*1.25);im[e]=so[q][e]
    if fork>0:v=.56+.10*a+.13*b;q=np.clip(np.floor(v*8+DZ*.8),0,7).astype(int);e=g&f2&(_Z<26)&(DZ<fork*1.25);im[e]=so[q][e]
    # rows back to front
    L=[]
    for z,x,h,l,c_,p in FAR:
        d=(z-sc)%PER
        if 6.8<d<23.6:L.append((d,x,h,l,c_,p,z,1))
    for z,x,h,l,c_,p in NEAR:
        d=(z-sc)%PER
        if 1.30<d<=7.4:L.append((d,x,h,l,c_,p,z,0))
    for f in figs:L.append((f[2],f))
    L.sort(key=lambda q:-q[0]);W0=air
    for q in L:
        d=q[0]
        if len(q)==2:
            _,ox,_,ppm,s_,sh=q[1][:6];x0=150+(xp(d+sc)+ox-cx)*FO/d;y0=HOR+FO*hc/d;r=FO/d/ppm
            yy=int(y0);rx=max(2,int(.30*FO/d));e=(((X-x0)/rx)**2+((Y-y0)/(rx*.30))**2<1)&(DZ<.62);im[e]=u8(im[e]*.45)
            h_=s_['m'].shape[0]*r;spr(im,s_,x0,y0-h_/2+sh*r,r,*(q[1][6:]));continue
        _,x,h,l,c_,p,z,far=q;s=FO/d;px=150+(x-cx)*s;v_=(px>-20)&(px<W+20);x,h,l,c_,p,px=x[v_],h[v_],l[v_],c_[v_],p[v_],px[v_]
        if not len(x):continue
        y0=HOR+hc*s;u=(x-xp(z if d<PER else z))/hw;ins=np.clip(1.25-np.abs(u),0,1);ins=np.minimum(1,ins*2.2)*k
        lean=l+np.sign(u)*k*.34*np.exp(-((np.abs(u)-1.1)/.35)**2)
        if fork>0:
            u2=(x-xp(z)-max(0,min(9,d-FORKD))*.62)/hw
            if d>FORKD-.3:ins=np.maximum(ins,np.minimum(1,np.clip(1.25-np.abs(u2),0,1)*2.2)*fork)
        for f in figs:
            if abs(f[2]-d)<.55:dx=x-(xp(d+sc)+f[1]);lean=lean+np.sign(dx)*.9*np.exp(-(dx/.30)**2)*(1-abs(f[2]-d)/.55);h=h*(1-.45*np.exp(-(dx/.24)**2)*(1-abs(f[2]-d)/.55))
        h=h*(1-.94*ins)*tall;kp=(ins<.80)|((p*7%1)<.10);x,h,c_,p,px,lean=x[kp],h[kp],c_[kp],p[kp],px[kp],lean[kp]
        if not len(x):continue
        sw=wind*(.10*np.sin(t*1.9+x*.9+z*1.1)+.05*np.sin(t*4.3+p))
        top=h*s;bx=(lean+sw)*h*s;P=np.stack([np.stack([px,np.full_like(px,y0)],1),np.stack([px+bx*.30,y0-top*.58],1),np.stack([px+bx*1.0,y0-top*(1-.25*np.minimum(1,np.abs(lean+sw)))],1)],1);P=np.round(P).astype(np.int32)
        ae=min(.72,max(0,(d-3.5)/22));dk=np.clip((d-1.3)/3.6,0,1)
        for c in range(4):
            j=c_==c
            if not j.any():continue
            lo=pal[min(8,1+c)]*(.55+.45*dk);hi=pal[min(8,3+c)]*(.62+.38*dk);lo=lo*(1-ae)+W0*ae*.8;hi=hi*(1-ae)+W0*ae;th=4 if d<1.7 else 3 if d<2.6 else 2 if d<3.9 else 1
            if th>1:cv2.polylines(im,P[j]+np.array([1,0],np.int32),False,tuple(float(q_*.45) for q_ in lo),th)
            cv2.polylines(im,P[j],False,tuple(map(float,lo)),max(1,th-1));cv2.polylines(im,P[j][:,1:],False,tuple(map(float,hi)),max(1,th-1))
            if d<5 and c>1:
                for a_ in P[j][:,2]:cv2.line(im,(int(a_[0]),int(a_[1])),(int(a_[0]+(1 if a_[0]%2 else -1)),int(a_[1]+max(2,s*.07))),tuple(map(float,np.minimum(255,hi*1.18+8))),max(1,th-1))
    return im
FORKD=5.0
FORKZ=lambda sc:sc+FORKD
def motes(im,t,n=40,col=(255,240,190)):
    r=np.random.default_rng(5).random((n,5))
    for a,b,c_,d,e in r:
        x=int((a*W+t*(7+9*c_)+9*math.sin(t+d*6))%W);y=int((b*(H-150)+120-t*4*c_)%H)
        if math.sin(t*2.2+d*20)>-.2:im[y,x]=u8(im[y,x]*.3+np.array(col)*.7)
if __name__=='__main__':
    import time;WK=pk('walk');o=[]
    a=lambda i,n='back':WK[n][i%12]
    for kw in(dict(sc=2.,k=.3,figs=[(a(2),0,3.6,112,None,0)]),dict(sc=2.,k=1.,figs=[(a(5),0,3.6,112,None,0)]),dict(sc=5.,k=.5,mood='dusk',figs=[(a(5,'tiny'),0,8.,46,None,0)]),dict(sc=5.,k=1,mood='noon',fork=1,hc=3.0)):
        kw=dict(kw);kw['figs']=[(None,f[1],f[2],f[3],f[0],f[5]) for f in kw.get('figs',())]
        t0=time.time();o.append(field(1.,**kw));print(round(time.time()-t0,3))
    cv2.imwrite(HERE+'t/field.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
