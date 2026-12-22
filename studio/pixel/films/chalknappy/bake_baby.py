"""our newborn: infant head from the sock film, knitted cap, wrapped in a hospital blanket up to the chin"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sockbowel')
src=open('/home/claude/px/vid/sockbowel/bake_baby.py').read().split("if __name__=='__main__'")[0]
src=src.replace("sm=h&(np.abs(y-my)<.011)","sm=h&(np.abs(y-my-SMI*x*x)<.011)").replace("up=.125*","up=SMI*x*x+.125*").replace("lo=-.105*","lo=SMI*x*x-.105*")
SMI=.45;exec(src)
OUT='/home/claude/px/vid/chalknappy/a/'
BLK,S1,S2,CAP,CAPB=40,41,42,43,44
PAL[BLK]=hx('38344a 5e5a76 8a88a4 b2b2c8 d2d2de e8e8ec f8f6f4 ffffff');PAL[S1]=hx('143a52 1e5c7a 3084a4 54acc6 88ccdc b8e4ea e0f6f6');PAL[S2]=hx('5a1a2a 8e3040 c05058 e07c78 f2a89c fcd0c2 ffece2');PAL[CAP]=hx('10343c 1a5458 2a7c7a 48a49a 7cc8b8 b0e2d2 dcf6ea');PAL[CAPB]=PAL[BLK]
def bundle(ph,amp):
    lo=np.array([-2.0,1.2,-1.5]);hi=np.array([2.0,6.9,2.0]);n=(150,240,130);G=[np.linspace(lo[i],hi[i],n[i],dtype=np.float32) for i in range(3)];x,y,z=np.meshgrid(*G,indexing='ij')
    wx=np.interp(y,[1.6,1.85,2.3,3.4,4.8,5.5,6.0,6.5],[.50,.80,1.02,1.22,1.42,1.38,1.16,.9]);wz=np.interp(y,[1.6,1.85,2.3,3.4,4.8,5.5,6.0,6.5],[.45,.68,.84,.94,.99,.96,.92,.80])
    r=np.sqrt((x/wx)**2+((z-.05)/wz)**2)+1e-6;d=(r-1)*np.minimum(wx,wz)*.9;d=np.maximum(d,np.maximum(1.62-y,y-6.25)*.8)
    for i,s in enumerate((1,-1)):   # feet and hands moving under the cloth
        a=amp*np.sin(2*np.pi*ph+i*2.6);c=(s*.40,2.65+.42*a,.74+.16*a);d=smin(d,np.sqrt((x-c[0])**2+(y-c[1])**2+(z-c[2])**2)-.43,.34);c=(s*.52,4.25+.10*a,.78);d=smin(d,np.sqrt((x-c[0])**2+((y-c[1])*.8)**2+(z-c[2])**2)-.40,.40)
    # overlapping front edge, running from his left shoulder down across
    e=x*.80+(y-4.4)*.55-.10*np.sin(y*2.1);lay=ss(e,-.05,.03)*(z>-.2);d-=.085*lay
    # soft folds that fan out from the tuck
    f=np.sin((x*1.6-y*2.4)*2.6+.9*np.sin(x*2.3+y))*.022+np.sin((x*3.+y*1.7)*2.3+1.2*np.sin(y*1.9))*.016;d+=f*(1+.6*np.exp(-((y-5.2)/.8)**2))
    # rolled collar round the chin
    yc=6.26-.26*np.exp(-(x/.55)**2)*(z>0)+.16*np.abs(x)-.10*z;q=np.sqrt((np.sqrt((x/1.10)**2+(z/.92)**2)*1.0-.92)**2+((y-yc)*.9)**2)-(.27+.03*np.sin(np.arctan2(z,x)*9));d=smin(d,q,.10)
    V,F,_,_=marching_cubes(d,0.,spacing=tuple((hi-lo)/(np.array(n)-1)));return V+lo,F
def scene2(lid,ph=0.,amp=0.,turn=0.,nod=0.,roll=0.):
    S=Scene();fl=np.array([1,-1,1]);V=head(0.,lid,turn,nod,roll);k=(V0[:,1]>5.9);f=FB[k[FB].all(1)];tg=TG[f].all(1);S.add(V*fl,f[~tg],np.c_[V0,np.zeros(len(V0))],3)
    for v,ff,d in eyes(turn,nod,roll):S.add(v*fl,ff,np.c_[d,np.zeros(len(d))],5)
    # cap : a shell over the skull, computed in the still head
    Vs=head(0.,0,0,0,0);kk=(V0[:,1]>6.2);m=trimesh.Trimesh(Vs,FB[kk[FB].all(1)],process=False);c=np.array([0,7.42,.10]);u=np.linspace(0,1,60);T_,U_=np.meshgrid(np.linspace(0,2*np.pi,161),u)
    lb=np.interp(np.abs((T_+np.pi)%(2*np.pi)-np.pi),[0,.5,1.0,1.45,1.8,3.2],[.36,.33,.20,-.02,-.10,-.35]);P_=lb+(np.pi/2-.001-lb)*u[:,None];D=np.stack([np.cos(P_)*np.sin(T_),np.sin(P_),np.cos(P_)*np.cos(T_)],-1)
    h,ri,_t=RayMeshIntersector(m).intersects_location(np.tile(c,(T_.size,1)),D.reshape(-1,3),multiple_hits=False);r=np.full(T_.size,1.4);r[ri]=np.linalg.norm(h-c,axis=1);r=r.reshape(T_.shape);r=gf(np.pad(r[:,:-1],((8,8),(0,0)),'edge'),(2.5,2.5),mode=('nearest','wrap'))[8:-8];r=np.c_[r,r[:,:1]];r=np.maximum(r,gf(r,(3,3)))
    rad=r+.085+.016*np.sin(T_*46)*(U_>.17)+.07*np.sin(np.pi*np.clip(U_/.16,0,1))**.6;rad[0]=r[0]-.02
    Q=c+D*rad[...,None];Pv=np.array([0,6.6,.1]);R=rot(turn,nod,roll);Q=(Q-Pv)@R.T+Pv;P_=U_*1.55;S.grid((Q*fl)[::-1],np.stack([T_,P_,0*T_,0*T_],-1)[::-1],6)
    a,b=bundle(ph,amp);S.add(a*fl,b,np.c_[a,np.zeros(len(a))],7)
    return S
def shade2(S,scale,c,gaze=(0,0),aon=16,lid=0.):
    """run the old shader for the face, then dress it"""
    d=shade(S,scale,c,gaze,aon,0.,lid);q=S.cast(c=(c[0],-c[1],0),aon=aon,aol=.55*scale,scale=scale);pt,A=q['part'],q['A'];pid,v=d['pid'],d['v']/255.;n1=vn(A[...,:3],3.,3);n2=vn(A[...,:3],22.,5)
    k=pt==7;x,y,z=A[...,0],A[...,1],A[...,2];ht=.5*n2*scale/110;vv=light(q['N'],q['ao'],ht,0,.22,.58);pid[k]=BLK;v[k]=(vv+.02*n1)[k]
    e=x*.80+(y-4.4)*.55-.10*np.sin(y*2.1);top=e>0;u=np.where(top,x*.55-y*.83,x*.62+y*.78)+.04*n1;g_=(u%1.05);roll=(y>5.62+.16*np.abs(x))
    k1=k&(g_<.13)&~roll;k2=k&(np.abs(g_-.27)<.045)&~roll;pid[k1]=S1;pid[k2]=S2
    th=np.arctan2(x,z);k3=k&roll&(np.abs(((th*3.2)%1)-.5)<.09);pid[k3]=S1
    k=pt==6;th,ph=A[...,0],A[...,1];kn=np.abs(np.sin(th*23))*.5+np.abs(np.sin(ph*46+np.floor(th*23/np.pi)%2*1.57))*.5;vv=light(q['N'],q['ao'],kn*scale/60,0,.20,.56);v[k]=vv[k];pid[k]=CAP;pid[k&(ph<.25)]=CAPB;pid[k&(np.abs(ph-.62)<.06)]=CAPB;pid[k&(np.abs(ph-.80)<.03)]=S2
    ed=edges(q['P'],q['m'],.10*scale);pid[ed&np.isin(pt,(6,7))]=OUTL
    return dict(pid=pid,v=(np.clip(v,0,1)*255).astype(np.uint8))
K=dict(wide=dict(scale=56,c=(0,5.35)),face=dict(scale=104,c=(0,6.95)))
if __name__=='__main__':
    if sys.argv[1]=='t':
        o=[]
        for a,k in(((0,0,0),'wide'),((0,.25,1.),'wide'),((0,0,0),'face')):
            d=shade2(scene2(*a),**K[k],aon=8,lid=a[0]);im=color(d['pid'],d['v']/255.,PAL);im[d['pid']==255]=(30,70,80);o.append(im)
        cv2.imwrite('/tmp/cn/b.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:
        o=dict(wide=[],face=[])
        for i in range(6):
            for l in(0,1):o['wide'].append(shade2(scene2(l,i/6,1.,4*np.sin(i/6*6.283),2*np.cos(i/6*6.283),2*np.sin(i/6*6.283+1)),**K['wide'],aon=14,lid=l))
            print(i,flush=True)
        for l in(0,.55,1):o['face'].append(shade2(scene2(l),**K['face'],aon=16,lid=l))
        SMI=1.5
        for i in range(6):o.setdefault('happy',[]).append(shade2(scene2(int(i==5),i/6,1.,5*np.sin(i/6*6.283),0,3*np.sin(i/6*6.283+1)),**K['wide'],aon=14,lid=int(i==5)))
        o['PAL']=PAL;pickle.dump(o,open(OUT+'baby.pkl','wb'));print('ok')
