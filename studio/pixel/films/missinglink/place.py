"""school steps, ray traced with the same camera as the boy; world: x his left, y up, z front"""
from byk import *
STN,PLA,DOR_,MTL,POT,LEAF,GRD,BAG,GLS,BAGT,BWH,BBL,FRM=range(80,93)
PAL.update({STN:hx('2c2440 4c3e5e 74627e 9c889c c2aeb6 e0d0cc f4e8dc fffaf0'),PLA:hx('0c3444 14505e 20707a 34928f 58b2a4 88cebc bce6d4 e6f8ec'),DOR_:hx('40101e 701e2a a03634 cc5640 e87e56 f8a87e fcd0ae'),
 MTL:hx('141a2c 2a344c 4a5874 76869e a6b4c4 d2dce4 f8fcff'),POT:hx('3c1420 6a2a2a 9a4a36 c67048 e49a68 f6c69a'),LEAF:hx('08281e 104230 1c6440 34884a 64ac54 a2ce6c daeca0'),GRD:hx('3a2c44 5e4a5e 8a6e78 b4949a d6b8b0 eed8c8 fcf0e2'),
 BAG:hx('10183c 1e2c64 32489a 4c6cc4 7696e0 aac2f2 deeafc'),BAGT:hx('4a1a10 8a3a18 c8661e f0962c fcc45c fff0b0'),GLS:hx('0c2840 1a4c6a 38809a 74b8c4 b8e4e0 f0fffa'),BWH:hx('5a586e 8e8ea4 bebed0 e2e2ea f8f8fb ffffff'),BBL:hx('08080e 141420 26263a 40405a 6a6a88'),FRM:hx('24384a 466478 7a9cac b2ccd4 e2f0f2 ffffff')})
def box(S,x0,x1,y0,y1,z0,z1,mid,n=26,nz=0.,r=None):
    v,f=sbox(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),n=n,nz=nz);addw(S,v,f,mid)
def setscene(seat,foot,zback):
    """seat: y of the landing he sits on; foot: y under his shoes; zback: z of his back"""
    S=Scene();h=(seat-foot)/2;ze=zback+2.6
    box(S,-16,16,seat-6,seat,ze-14,ze,STN,40);box(S,-16,16,foot-5,seat-h,ze-6,ze+1.7,STN,40);box(S,-16,16,foot-5,foot,ze-6,ze+5.0,STN,40);box(S,-16,16,foot-h-6,foot-h,ze-6,ze+7.2,STN,40);box(S,-40,40,foot-2*h-6,foot-2*h,-6,40,GRD,40)
    zw=zback-3.6
    box(S,-30,30,seat,seat+22,zw-1,zw,PLA,60);box(S,-30,30,seat,seat+.8,zw-1,zw+.25,FRM,40)
    # double door
    dx=-3.6;box(S,dx-3.5,dx+3.5,seat,seat+12.6,zw-.6,zw+.28,FRM,40)
    for a in(-3.05,.10):box(S,dx+a,dx+a+2.95,seat+.12,seat+12.0,zw-.4,zw+.42,DOR_,40);box(S,dx+a+.55,dx+a+2.40,seat+6.6,seat+11.0,zw,zw+.52,GLS,40);box(S,dx+a+.55,dx+a+2.40,seat+1.3,seat+5.2,zw,zw+.50,DOR_,40)
    for a in(-.42,.42):tubew(S,(dx+a,seat+5.0,zw+.75),(dx+a,seat+7.0,zw+.75),.11,MTL)
    # railing on his left, down the steps
    rx=5.6
    for z,y in((ze-1.6,seat),(ze+1.1,seat-h),(ze+4.2,foot)):tubew(S,(rx,y-.2,z),(rx,y+5.0,z),.16,MTL)
    tubew(S,(rx,seat+5.0,ze-3.4),(rx,seat+5.0,ze-1.6),.2,MTL);tubew(S,(rx,seat+5.0,ze-1.6),(rx,foot+5.0,ze+4.2),.2,MTL)
    # pot with a leafy bush by the door
    c=np.array([3.6,seat,zw+1.7]);e=trimesh.creation.cylinder(1.,1.9,sections=60);v=np.asarray(subd(e).vertices);f=subd(e).faces;v=v[:,[0,2,1]]*np.array([1,1,1.]);v=v*np.c_[.95+.22*(v[:,1]/.95),np.ones(len(v)),.95+.22*(v[:,1]/.95)]+c+[0,.95,0];addw(S,v,f[:,::-1],POT)
    r=np.random.default_rng(3)
    for i in range(150):
        a=r.uniform(0,2*np.pi);el=r.uniform(-.1,1.45);R_=r.uniform(.8,2.1);d=np.array([np.cos(a)*np.cos(el),np.sin(el)*1.25,np.sin(a)*np.cos(el)]);p=c+[0,2.5,0]+d*R_;u=nrm(d+r.normal(0,.4,3));w=nrm(np.cross(u,r.normal(0,1,3)));n_=np.cross(u,w);t=np.linspace(0,1,7);W_l=.30*np.sin(np.pi*np.clip(t*.93+.05,0,1));P=np.stack([p+u*(q*1.15)+n_*(-.35*q*q)+w*s*g_-n_*.08*abs(s) for q,g_ in zip(t,W_l) for s in(-1,0,1)]).reshape(7,3,3);A=np.concatenate([P*0+i,np.zeros((7,3,1))],-1);S.grid(P*np.array([1,-1,1]),A,LEAF);S.grid(P[:,::-1]*np.array([1,-1,1]),A,LEAF)
    # school bag standing on the landing on his right
    b=np.array([-4.3,seat,zback+.3]);v,f=sbox(b+[0,1.55,0],(1.25,1.55,.72),n=4,nz=.03);addw(S,v,f,BAG);v,f=sbox(b+[0,1.0,.72],(.95,.78,.35),n=4);addw(S,v,f,BAG);v,f=sbox(b+[0,1.62,.78],(.98,.10,.36),n=5);addw(S,v,f,BAGT)
    C=np.array([b+[-.35,3.0,0],b+[-.3,3.55,0],b+[.3,3.55,0],b+[.35,3.0,0]]);u=np.linspace(0,3,24);C=np.stack([np.interp(u,range(4),C[:,i]) for i in range(3)],1);C=np.stack([gf(C[:,i],1.6,mode='nearest') for i in range(3)],1);S.tube(C*[1,-1,1],.12,BAGT)
    return S
def subd(m):
    v,f=trimesh.remesh.subdivide(m.vertices,m.faces);return trimesh.Trimesh(v,f,process=False)
def shadeS(q,scale):
    pt,A,N,ao=q['part'],q['A'],q['N'],q['ao'];h,w=pt.shape;x,y,z=A[...,0],A[...,1],A[...,2];P=np.stack([x,y,z],-1)+60;n1=vn(P,.35,3);n2=vn(P,1.4,5);n3=vn(P,5.,6);n4=vn(P,14.,7);pid=np.where(pt<0,255,pt);v=light(N,ao,.03*scale*(n3+.6*n4)*.35,.05,.20,.54);v=v+.05*n1+.05*n2+.025*n4
    k=pt==STN;top=N[...,1]>.7;v[k&top]+=.10;v[k&~top]-=.05;j=k&(((np.abs((x*.28+.2)%1)<.018)));v[j]-=.22;e=k&~top&(n3>.55);v[e]-=.08;sp=k&(n4>.86);v[sp]+=.08
    k=pt==PLA;rw=np.floor(y*.95);br=(np.abs((y*.95)%1)<.07)|(np.abs((x*.42+.5*(rw%2))%1)<.035);v[k&br]-=.12;v[k]+=(.05*np.sin(rw*7.7+np.floor(x*.42+.5*(rw%2))*3.1))[k]
    k=pt==DOR_;g_=vn(np.stack([x*5,y*.5,z*5],-1)+40,1.,8);v[k]+=(.06*g_)[k];k=pt==GLS;v[k]=(.35+.35*(((x*.6+y*.35)%1.7)<.5)+.12*n1)[k]
    k=pt==LEAF;v[k]+=(.10*np.sin(x*12.9))[k];k=pt==GRD;v[k]+=.06;j=k&((np.abs((x*.35)%1)<.02)|(np.abs((z*.35)%1)<.02));v[j]-=.16
    k=pt==BAG;v[k]+=.06;ed=edges(q['P'],q['m'],.16*scale)&~np.isin(pt,(STN,GRD));pid[ed]=OUTL;e2=edges(q['P'],q['m'],.35*scale)&np.isin(pt,(STN,GRD));v[e2]-=.3
    return color(pid,np.clip(v,0,.99),PAL),pid
def ball(i,n=16,r=1.18,scale=27,R=None):
    """football rolling along x; frame i"""
    S=Scene();e=trimesh.creation.icosphere(5,r);a=2*np.pi*i/n;Rz=axr([0,0,1],-np.degrees(a));v=np.asarray(e.vertices);S.add((v@Rz.T)*[1,-1,1],e.faces,np.c_[v/r,np.zeros(len(v))],BWH);s=int(r*scale*2+8);q=S.cast(R=R,c=(0,0,0),w=s,h=s,aon=4,aol=30,scale=scale);D=q['A'][...,:3];D=D/(np.linalg.norm(D,axis=-1,keepdims=True)+1e-9)
    ico=trimesh.creation.icosahedron();c=np.asarray(ico.vertices);c/=np.linalg.norm(c,axis=1,keepdims=True);d=(D@c.T);o=np.sort(d,-1);m=q['m'];pid=np.where(m,BWH,255);v=light(q['N'],q['ao'],None,.30,.18,.58);k=m&(o[...,-1]>.927);pid[k]=BBL;sm=m&~k&(np.abs(o[...,-1]-o[...,-2])<.028);v[sm]*=.55;e_=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);pid[e_]=OUTL;return dict(im=color(pid,np.clip(v,0,.99),PAL),m=m)
