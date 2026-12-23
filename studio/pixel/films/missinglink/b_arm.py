"""close-ups: the boy's hand with a cannula, a grown-up's hand with tablets, the leg resting on a pillow with ice and a bandage"""
from byk import *
import cot,time;T0=time.time()
STR,PIL_,FOI,SHT_,CUSH=95,96,97,98,99
PAL.update({STR:hx('5a6478 8e9ab0 b8c4d4 dce4ee f8fbff ffffff'),PIL_:hx('6a1420 a82836 d84c50 f4867c fcc0b4 fff0ea'),CUSH:hx('342a5e 54488c 7c70b8 a69cd8 cac4ee e8e4fa fbfaff ffffff'),SHT_:hx('0c3a48 145666 1e7a86 38a0a4 6cc4be a8e2d6 e0f8f0')})
def shot(S,R,c,scale,w=300,h=520,aon=12):
    setdim(w,h);q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=w,h=h,aon=aon,aol=1.2*scale,scale=scale);return q
def handshade(q,scale,slv):
    d=shadeK(q,scale);pid=d['pid'];P=dict(PAL);P[SLV]=slv;return d,P
def boyhand():
    S=Scene();tod.UA_=0;cot.SCA.update({b:np.eye(3)*1.0 for b in BO});ahand(S,'L',(0,0,0),'wrist.L',(-1,-.10,.02),(.05,.12,1),(-1,.10,.02),curl=[6,14,12,12,12],n=3,sleeve=1.7)
    q=shot(S,rot(0,0),(.75,0,0),62);d,P=handshade(q,62,PAL[HOOD]);im=color(d['pid'],d['v']/255.,P);return dict(im=im,m=d['pid']!=255,part=q['part'].astype(np.int8),N=q['N'].astype(np.float16))
def pillhand():
    S=Scene();ahand(S,'R',(0,0,0),'wrist.R',(-1,.28,.25),(.25,.35,-1),(-1,.45,.15),curl=[10,16,18,20,24],n=2,sleeve=.45)
    M=axr([0,0,1],-14)@axr([1,0,0],-24)
    v,f=sbox((0,0,0),(.98,.60,.045),n=9);T=np.array([-1.45,.42,.55]);S.add((v@M.T+T)*[1,-1,1],f,np.c_[v,np.zeros(len(v))],20)
    for i in range(4):
        for j in range(2):
            e=trimesh.creation.icosphere(3);w=e.vertices*np.array([.155,.155,.13])+np.array([-.69+i*.46,-.27+j*.54,.045]);S.add((w@M.T+T)*[1,-1,1],e.faces,np.c_[w,np.ones(len(w))],21)
    q=shot(S,rot(0,0),(-.4,.3,0),50,w=260,h=200);d,P=handshade(q,50,hx('10244c 1c3c74 2e5ca0 4c84c4 86b2e2 c2dcf4 f2faff'));pt=q['part'];b=light(q['N'],q['ao'],None,.5,.22,.56);pid=d['pid'];v=d['v']/255.;pid[pt==20]=STR;v[pt==20]=b[pt==20];pid[pt==21]=PIL_;v[pt==21]=b[pt==21];e=edges(q['P'],q['m'],2.)&np.isin(pt,(20,21));pid[e]=OUTL;o=(cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0)&~q['m'];pid[o]=OUTL
    return dict(im=color(pid,np.clip(v,0,.99),P),m=pid!=255)
RL=rot(-68,24);SL=50
def restleg(sw=.9):
    P=sitP();P['ulL']=nrm(np.array([.04,.10,1.]));P['llL']=nrm(np.array([.0,-.16,1.]));P['ftL']=((.15,.95,.30),(0,-.25,.97)) if 0 else (nrm(np.array([.10,.97,.22])),nrm(np.array([0,.25,-.97])));SW[0]=sw
    S,I=kid(P,parts='legs',side='L',rolled=.75,ln=2);
    k=np.concatenate([S.V[0]]);HD=I['HD'];kn=HD['lowerleg01.L'];X=lambda v:np.asarray(v)*np.array([1,-1,1])
    F0_=S.F[0];cx=S.V[0][F0_-0].mean(1)[:,0];keep=cx>.10;S.F[0]=F0_[keep];S.M[0]=S.M[0][keep]
    c=kn+np.array([0,-.35,.5]);G=Scene();G.V,G.F,G.A,G.M,G.o=S.V,S.F,S.A,S.M,S.o
    v,f=sbox(kn+np.array([0,-1.62,.55]),(2.7,1.15,3.0),n=3.4,nz=.05,seed=3);vv=v.copy();dx=vv[:,0]-kn[0];vv[:,1]-=.42*np.exp(-(dx/.75)**2)*(vv[:,1]>kn[1]-1.6);S.add(X(vv),f,np.c_[v,np.zeros(len(v))],15)
    v,f=sbox(kn+np.array([0,-3.5,0]),(9,1.2,12),n=20,nz=.012,seed=6);S.add(X(v),f,np.c_[v,np.zeros(len(v))],16)
    q=shot(S,RL,c,SL,aon=16);d=shadeK(q,SL,sw);pt=q['part'];pid=d['pid'];v_=d['v']/255.;PP=q['P']/SL+40;n1=vn(PP,.9,3);n2=vn(PP,3.,4);b=light(q['N'],q['ao'],SL*(.05*n1+.018*n2),.05,.20,.54)
    k=pt==15;pid[k]=CUSH;v_[k]=b[k]+.06;st=k&((np.abs((q['A'][...,2]*1.1)%1-.5)<.06));v_[st]-=.10
    k=pt==16;pid[k]=SHT_;xx,zz=q['A'][...,0],q['A'][...,2];v_[k]=(b+.03*n2)[k];w=k&((((xx*.8)%1)<.14)|(((zz*.8)%1)<.14));v_[w]+=.10
    e=edges(q['P'],q['m'],.2*SL)&np.isin(pt,(15,16));pid[e]=OUTL;d['v']=(np.clip(v_,0,.99)*255).astype(np.uint8);a=rgbk(d,sw);KN_=((np.array([0,.35,-.5]))@RL.T*SL*[1,-1,1]+[150,260,0])[:2]
    o=dict(base=a['im'],kn=KN_,leg=pt==9)
    # bandage: a shell round the knee, wound in turns
    V=I['V'];kk=(LEG|(tod._w('upperleg')>.5))&(V0[:,0]>0)&(UL>-.30)&(UL<.30);F=FBODY[kk[FBODY].all(1)];v,f,A=sub(V,F,np.c_[V0,np.zeros(len(V0))],3);m=trimesh.Trimesh(v,f,process=False);t=A[:,1]-KN[1];tur=(t*3.0+.10*A[:,0]*2.);m.vertices=m.vertices+np.asarray(m.vertex_normals)*(.085+.035*(tur%1))[:,None];S2=Scene();S2.add(X(m.vertices),m.faces,np.c_[A[:,:3],t],1);q=shot(S2,RL,c,SL);b=light(q['N'],q['ao'],None,.05,.2,.56);w=(q['A'][...,3]*3.0+.2*q['A'][...,0])%1;b=b-.16*(w<.12)+.05*(w>.8)+.03*np.sin(q['A'][...,1]*90)*np.sin(q['A'][...,0]*60);pid=np.where(q['m'],BND,255);pid[q['m']&~(cv2.erode(q['m'].astype(np.uint8),np.ones((3,3)))>0)]=OUTL;o['band']=dict(im=color(pid,np.clip(b,0,.99),PAL),m=q['m'],t=q['A'][...,3].astype(np.float16))
    # ice pack: a soft bag of cubes sagging over the kneecap
    n=70;U,W_=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n),indexing='ij');kc=kn+np.array([0,.45,.25]);S3=Scene()
    for sg in(1,-1):
        r=(np.abs(U)**3.2+np.abs(W_)**3.2);th=.36*np.clip(1-r,0,1)**.45;x=U*1.12;z=W_*1.22;y=-.42*x**2-.10*z**2+sg*th+.05*(vn(np.stack([x*2.6,z*2.6,0*x],-1)+20,1.,5))*(sg>0);PQ=np.stack([x+kc[0],y+kc[1]+.42,z+kc[2]],-1);S3.grid((PQ if sg>0 else PQ[::-1])*[1,-1,1],np.stack([x,z,np.full_like(x,sg),r],-1),1)
    e=trimesh.creation.cylinder(.26,.30,sections=30);v=np.asarray(e.vertices)[:,[0,2,1]]+kc+np.array([0,.92,.55]);S3.add(X(v),e.faces,np.zeros((len(v),4)),2)
    q=shot(S3,RL,c,SL);q['m']=q['m']&~((q['part']==1)&(q['A'][...,3]>.93));x,z=q['A'][...,0],q['A'][...,1];b=light(q['N'],q['ao'],None,.75,.24,.52);cx=(x*2.4+.3*np.sin(z*3))%1;cz=(z*2.4+.3*np.sin(x*4))%1;cb=(np.minimum(np.minimum(cx,1-cx),np.minimum(cz,1-cz)));b=b+.14*(cb>.16)*(q['part']==1)-.13*(cb<.06)*(q['part']==1);pid=np.where(q['m'],ICE,255);k=q['part']==2;pid[k]=SHOE;ed=(q['m']&~(cv2.erode(q['m'].astype(np.uint8),np.ones((3,3)))>0))|(edges(q['P'],q['m'],6.));pid[ed]=OUTL;o['ice']=dict(im=color(pid,np.clip(b,0,.99),PAL),m=q['m']);return o
if __name__=='__main__':
    o=dict(arm=boyhand(),pill=pillhand());print(time.time()-T0);o['leg']=restleg();print(o['leg']['kn'],time.time()-T0);pickle.dump(o,open('a/arm.pkl','wb'))
    L=o['leg'];a=L['base'].copy();b=a.copy();b[L['band']['m']]=L['band']['im'][L['band']['m']];c=b.copy();c[L['ice']['m']]=L['ice']['im'][L['ice']['m']];x=np.where(o['arm']['m'][...,None],o['arm']['im'],90);y=np.full((520,260,3),90,np.uint8);y[:200][o['pill']['m']]=o['pill']['im'][o['pill']['m']]
    cv2.imwrite('w/t9.png',cv2.resize(np.concatenate([x,y,a,b,c],1)[...,::-1].astype(np.uint8),None,fx=1.4,fy=1.4,interpolation=0))
