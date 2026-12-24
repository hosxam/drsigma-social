"""blood cells painted by hand : ball light from the upper left, dark line, dither ; every kind as a list of turning frames"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
from rend import hx,B8,vn,cv2,np,pickle
P=dict(cyt=hx('141040 241c68 3a3098 5648c2 7a6ee0 a49cf2 ccc8fc ece8ff'),nuc=hx('12041e 260a3c 3e145e 5a2284 7834a6 9850c2 b878da d8a8ee'),ncl=hx('4a1c74 7038a0 9a5cc6 c890e4 ecc8f8'),
 pc=hx('4a2440 7a3e5c a8607c d08a9c ecb4b8 fad6d0 fff0e6 ffffff'),pn=hx('1a0a34 301258 4a2080 6634a4 8450c2 a878da ccaaf0'),red=hx('2e0208 5a0812 8a121c b8242a d84038 f06c56 fca48a ffd8c4'),pl=hx('2e1408 6a3410 a8621c d8922e f4bc50 fcdc8c fff4cc'),gr=hx('4a1a6a 7a3aa0 a868cc'),bac=hx('062010 0e3c1c 1c6230 328c44 58b45c 92d888 d4f6c4'))
def dit(v,p,n):b=np.tile(B8+.5,(n//8+1,n//8+1))[:n,:n];return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(b-.5)*.85),0,len(p)-1).astype(int)]
def grid(r,pad=3):n=int(2*r+2*pad+1);y,x=np.mgrid[0:n,0:n]-(n-1)/2.;return n,x/r,y/r
def fin(im,m,n):
    e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));im[e]=(16,4,20);return im.astype(np.uint8),m
def ball_(x,y,R):z=np.sqrt(np.clip(1-(x*x+y*y)/(R*R),0,1));l=np.clip((-.48*x-.60*y)/R+.64*z,0,1);return z,l
def blast(r,a=0.,seed=1,w=0.,sx=1.,sy=1.):
    n,x,y=grid(r);x=x/sx;y=y/sy;th=np.arctan2(y,x);rr=np.hypot(x,y);R=.98+.035*np.sin(3*th+seed+w)+.025*np.sin(5*th-seed*2-w*1.4);m=rr<R;z,l=ball_(x,y,1.);im=np.zeros((n,n,3))
    im[:]=dit(.12+.72*l+.12*z+.30*(np.hypot(x+.42,y+.52)<.12)-.0,P['cyt'],n)
    c,s=np.cos(a),np.sin(a);u=c*x+s*y;v=-s*x+c*y;q=np.stack([u*3.2+seed*7+20,v*3.2+20,0*u],-1);k=vn(q,1.,3)*.6+vn(q,2.3,5)*.4;nr=np.hypot(u+.05,v-.04)/(.80+.03*np.sin(4*np.arctan2(v,u)+seed))-.24*np.exp(-((u-.80)**2+v**2)/.05)*-1;N=m&(nr<1);sh=.16+.56*l+.10*z+.17*k;im[N]=dit(sh,P['nuc'],n)[N];e=N&(nr>1-1.7/r);im[e]=P['nuc'][0]
    for px,py,pr in((-.30,-.22,.17),(.26,.24,.14)):d=np.hypot(u-px,v-py)/pr;g=N&(d<1);im[g]=dit(.30+.6*l-.25*d*d+.1,P['ncl'],n)[g]
    h=np.hypot(x+.42,y+.50)<.13;im[h&m]=(240,226,255);return fin(im,m,n)
def neut(r,a=0.,seed=1,w=0.):
    n,x,y=grid(r);th=np.arctan2(y,x);rr=np.hypot(x,y);R=.96+.05*np.sin(4*th+w)+.03*np.sin(7*th-w*1.3+seed);m=rr<R;z,l=ball_(x,y,1.);im=np.zeros((n,n,3));q=np.stack([x*9+30,y*9+30,0*x],-1);k=vn(q,1.,seed)
    im[:]=dit(.20+.66*l+.10*z,P['pc'],n);g=m&(k>.38);im[g]=dit(.10+.62*l,P['pc'],n)[g]*.55+np.array([190,70,120])*.45
    c,s=np.cos(a),np.sin(a);u=c*x+s*y;v=-s*x+c*y;L=[(-.42,-.12,.30),(-.02,.34,.29),(.42,-.10,.31)];d=np.min([np.hypot(u-p,v-t)/o for p,t,o in L],0);br=np.minimum(np.abs((v+.12)-(u+.42)*1.15)*((u>-.42)&(u<-.02))+9*~((u>-.42)&(u<-.02)),np.abs((v-.34)+(u+.02)*1.0)*((u>-.02)&(u<.42))+9*~((u>-.02)&(u<.42)));N=m&((d<1)|(br<.10));kk=vn(np.stack([u*4+9,v*4+9,0*u],-1),1.,7);im[N]=dit(.18+.52*l+.14*(1-np.clip(d,0,1))+.12*kk,P['pn'],n)[N];e=N&~(np.roll(N,1,0)&np.roll(N,-1,0)&np.roll(N,1,1)&np.roll(N,-1,1));im[e]=P['pn'][0]
    h=np.hypot(x+.42,y+.55)<.12;im[h&m]=(255,255,255);return fin(im,m,n)
def band(r,a=0.,seed=1,w=0.):
    n,x,y=grid(r);th=np.arctan2(y,x);rr=np.hypot(x,y);R=.96+.04*np.sin(4*th+w)+.02*np.sin(7*th-w*1.3+seed);m=rr<R;z,l=ball_(x,y,1.);im=np.zeros((n,n,3));q=np.stack([x*9+30,y*9+30,0*x],-1);k=vn(q,1.,seed)
    im[:]=dit(.18+.66*l+.10*z,P['pc'],n);g=m&(k>.42);im[g]=dit(.10+.62*l,P['pc'],n)[g]*.6+np.array([190,70,120])*.40
    c,s_=np.cos(a),np.sin(a);u=c*x+s_*y;v=-s_*x+c*y;t=np.arctan2(v,u);h=np.abs(t)<2.05;d=np.where(h,np.abs(np.hypot(u,v)-.46),np.minimum(np.hypot(u-.46*np.cos(2.05),v-.46*np.sin(2.05)),np.hypot(u-.46*np.cos(2.05),v+.46*np.sin(2.05))));N=m&(d<.23);kk=vn(np.stack([u*4+9,v*4+9,0*u],-1),1.,7);im[N]=dit(.20+.54*l+.12*(1-d/.23)+.12*kk,P['pn'],n)[N];e=N&~(np.roll(N,1,0)&np.roll(N,-1,0)&np.roll(N,1,1)&np.roll(N,-1,1));im[e]=P['pn'][0]
    h=np.hypot(x+.42,y+.55)<.12;im[h&m]=(255,255,255);return fin(im,m,n)
def rbc(r,tilt=0.,a=0.):
    """tilt 0 = face on, 1 = edge on"""
    n,x,y=grid(r);c,s=np.cos(a),np.sin(a);u=c*x+s*y;v=(-s*x+c*y);f=np.sqrt(1-.88*tilt*tilt);v=v/f;rr=np.hypot(u,v);m=rr<1;hgt=lambda q:np.sqrt(np.clip(1-q*q,0,1))*(.34+.9*np.clip(q,0,1)**2);e=.02;g=(hgt(rr+e)-hgt(rr-e))/(2*e);nx=-g*u/(rr+1e-6);ny=-g*v/(rr+1e-6)*f;nx,ny=c*nx-s*ny,s*nx+c*ny;l=np.clip((-.48*nx-.60*ny+.75)/np.sqrt(1+nx*nx+ny*ny),0,1);im=dit(.10+.80*l,P['red'],n);h=np.hypot(x+.48,y+.50)<.10;im[h&m]=(255,232,220);return fin(im,m,n)
def plt_(r,seed=1,a=0.):
    n,x,y=grid(r);th=np.arctan2(y,x)+a;rr=np.hypot(x,y);R=.82+.12*np.sin(3*th+seed)+.09*np.sin(7*th+seed*2);m=rr<R;z,l=ball_(x,y,1.05);im=dit(.16+.74*l+.1*z,P['pl'],n);q=np.random.default_rng(seed)
    for i in range(7):b,o=q.uniform(0,6.28),q.uniform(0,.5);d=np.hypot(x-o*np.cos(b+a),y-o*np.sin(b+a))<max(.13,1.0/r);im[d&m]=P['gr'][i%3]
    return fin(im,m,n)
def rod(r,a=0.):
    n,x,y=grid(r,5);c,s=np.cos(a),np.sin(a);u=c*x+s*y;v=-s*x+c*y;k=np.clip(u,-.62,.62);d=np.hypot(u-k,v)/.34;m=d<1;im=dit(.15+.7*np.clip(1-d*d*.6-.5*(x+y)*.8,0,1),P['bac'],n);r_=np.random.default_rng(3)
    for i in range(16):
        q=r_.uniform(-.62,.62);sg=1 if i%2 else -1;p0=np.array([q*c-sg*.33*s*1,q*s+sg*.33*c]);e=np.array([-sg*s,sg*c]);o=(n-1)/2;t=np.arange(0,5);X=np.round(o+p0[0]*r+e[0]*t).astype(int);Y=np.round(o+p0[1]*r+e[1]*t).astype(int);ok=(X>=0)&(X<n)&(Y>=0)&(Y<n);im[Y[ok],X[ok]]=P['bac'][4];m[Y[ok],X[ok]]=True
    im,m=fin(im,m,n);return im,m
if __name__=='__main__':
    from math import pi
    o=dict(bl={r:[blast(r,i*pi/6,1+i//12,i*pi/6) for i in range(12)] for r in(11,15,20,27)},ne={r:[neut(r,i*pi/6,1,i*pi/3) for i in range(12)] for r in(20,34)},rb={r:[rbc(r,.9*abs(np.sin(i*pi/12)),i*pi/9) for i in range(12)] for r in(8,11,15,17)},pl={r:[plt_(r,1+i%3,i*pi/6) for i in range(12)] for r in(5,8,11)},ba=[rod(17,i*pi/8) for i in range(16)])
    for r in(44,86):o['bl'][r]=[blast(r,.35*np.sin(i*pi/6),1,i*pi/6) for i in range(12)]
    pickle.dump(o,open('/home/claude/px/vid/emptyguards/a/cells.pkl','wb'));c=np.full((190,1100,3),60,np.uint8);x=2
    for s in(o['bl'][86][0],o['bl'][44][3],o['bl'][20][0],o['bl'][15][0],o['ne'][34][0],o['ne'][34][3],o['ne'][20][2],o['rb'][15][0],o['rb'][15][3],o['rb'][15][6],o['rb'][11][2],o['pl'][11][0],o['pl'][8][1],o['pl'][5][0],o['ba'][0],o['ba'][3]):h,w=s[1].shape;c[:h,x:x+w][s[1]]=s[0][s[1]];x+=w+4
    cv2.imwrite('/home/claude/px/vid/emptyguards/p4.png',cv2.resize(c[...,::-1],None,fx=2,fy=2,interpolation=0))
