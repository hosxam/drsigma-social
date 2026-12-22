from rend import *
CX=132.;RIM=170.;R1,R2,R3=26.,62.,98.;TH=18.
La=np.pi*(R2-R1)/2;Lr=np.pi*(R3-R2)/2
SER,MUS,SUB,MUC,LYM,ART,VEI,FAT,OUTL,FOOD=range(10)
PAL={SER:hx('2a0810 4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0 ffeade ffffff'),MUS:hx('22040a 400a12 62141c 862228 a63634 c25046 d8705e e8947e f4b8a2 fcdccc'),SUB:hx('3a1420 5e2634 8a4650 b06e70 cc9690 e0b8ac f0d6c8 fbece2'),MUC:hx('30061a 5a1030 8a2046 b63c5c d8607a ec8a98 f8b4b4 ffdcd4'),LYM:hx('3a2450 5c3c78 8460a0 aa88be ccb0d4 e8d4e6 fbf0f6'),ART:hx('3a0410 6a0c18 a01824 d02c30 f0544a ff8c78 ffd0c0'),VEI:hx('0a0c2e 161e54 263a86 3e5cb0 6488d0 9ab8e8 dce8fa'),FAT:hx('3a1c06 643a0c 8e5e18 b48430 d0a44c e4c06e f0d692 f8e6b4'),OUTL:hx('14030a 14030a')}
DUS={SER:hx('0c0612 1a0e20 2c1a32 422a48 583a5a 6e506e 886a84 a4889c c0a8b6 dcccd4 f0e8ec'),MUS:hx('0c040e 180a1a 2a1428 3e2038 542e4a 6a4260 845c78 a07e94 bea2b2 dccad2'),SUB:hx('140a18 2a182c 442c46 604662 7c627c 988098 b6a2b4 d6c8d2'),MUC:hx('100414 22091f 3a1232 522046 6c365c 885474 a67c94 c8acba'),LYM:hx('1a1228 30243f 4c3c5c 6a587a 8a7a98 aca0b6 d0c8d6'),ART:hx('16040c 2a0a14 42121e 5a1e2a 743440 90585e b48c90'),VEI:hx('06061c 0c0e30 161c4a 222e62 36467c 566898 8a98ba'),FAT:hx('1c1010 342020 503430 6c4c42 886a58 a48a74 c0aa92 dccab4'),OUTL:hx('0a0308 0a0308')}
def prof(s,D,k):
    """centre line of the wall: material s -> r,y ; s=0 is the apex"""
    y0=RIM+s*1.0;r0=46+(R3-46)*ss(y0,RIM-40,RIM+46)
    r=np.empty_like(s);y=np.empty_like(s);a=s<0;r[a]=R1+(44-R1)*ss(-(RIM+D+s[a]),-(RIM-28),-(RIM-110));y[a]=RIM+D+s[a]
    q=(s>=0)&(s<La);u=s[q]/La*np.pi;rm=(R1+R2)/2;h=(R2-R1)/2;r[q]=rm-h*np.cos(u);y[q]=RIM+D+h*np.sin(u)
    q=(s>=La)&(s<La+D);r[q]=R2;y[q]=RIM+D-(s[q]-La)
    q=(s>=La+D)&(s<La+D+Lr);u=(s[q]-La-D)/Lr*np.pi;rm=(R2+R3)/2;h=(R3-R2)/2;r[q]=rm-h*np.cos(u);y[q]=RIM-h*np.sin(u)
    q=s>=La+D+Lr;r[q]=R3;y[q]=RIM+s[q]-La-D-Lr
    return r*k+r0*(1-k),y*k+y0*(1-k)
PATCH=((-6,20,15.),(-118,17,8.),(-226,17,8.),(118,20,9.),(262,20,9.))
ax_=lambda y:289+4*np.sin(y/37.)+2*np.sin(y/13.)
def wall(D,k,n=900):
    s=np.linspace(-(RIM+D+40),La+D+Lr+400,n);r,y=prof(s,D,k);r=gf(r,3);y=gf(y,3);dr=np.gradient(r);dy=np.gradient(y);l=np.hypot(dr,dy)+1e-9;nr,ny=dy/l,-dr/l   # normal pointing to serosa (outward when running down)
    return s,r,y,nr,ny
def bump(s):return sum(a*np.exp(-((s-c)/w)**2) for c,w,a in PATCH)
def section(D,k,vk=1.):
    S=Scene();s,r,y,nr,ny=wall(D,k);b=bump(s);t=TH*(1.-.10*np.clip(D/200,0,1))
    # cut faces: left (side -1, carries the swollen patches), right
    for sd in(-1,1):
        w=np.linspace(0,1,7);tt=t+b*(sd<0)
        off=(t/2)-w[None]*tt[:,None];P=np.zeros((len(s),7,3));P[...,0]=CX+sd*(r[:,None]+nr[:,None]*off);P[...,1]=y[:,None]+ny[:,None]*off;A=np.zeros((len(s),7,4));A[...,0]=s[:,None];A[...,1]=sd;A[...,2]=w[None];A[...,3]=(b/15. if sd<0 else 0*b)[:,None];S.grid(P,A,1)
    th=np.linspace(np.pi,2*np.pi,49)
    for mid,o in((2,t/2),(3,-t/2)):
        bb=b[:,None]*np.clip(-np.cos(th[None]-0),0,1)**2*(mid==3);R_=(r+nr*o)[:,None]+(-nr[:,None]*bb);Y_=(y+ny*o)[:,None]-ny[:,None]*bb;P=np.stack([CX+R_*np.cos(th),Y_+0*th,R_*np.sin(th)-.4],-1);A=np.zeros(P.shape[:2]+(4,));A[...,0]=s[:,None];A[...,1]=th[None];A[...,2]=bb/15.;S.grid(P,A,mid)
    # mesentery on the right : arcade points are fixed, the wall ends move
    rr_=np.random.default_rng(5);n=30;j=np.arange(-26,34);ats=j*25.+rr_.uniform(-6,6,len(j));keep=(ats>s[0]+6)&(ats<s[-1]-6);ats=ats[keep];ph=(j*1.7)[keep]
    ro=np.interp(ats,s,r+nr*t/2);yo=np.interp(ats,s,y+ny*t/2);path=[];mx=CX+(R1+R2)/2
    for a,rr,yy,f in zip(ats,ro,yo,ph):
        ins=float(k*(ss(yy,RIM-30,RIM-6) if a<La+D+Lr*.35 else 0.));sp=3.6*np.sin(f*2.3);dirc=yy-14-5*np.sin(f);ay=dirc*(1-ins)+ins*(26+ (yy-RIM)*.26+5*np.sin(f));A_=np.array([ax_(ay),ay]);E=np.array([CX+rr,yy])
        u=np.linspace(0,1,n);L=np.stack([A_[0]+(E[0]-A_[0])*u,A_[1]+(E[1]-A_[1])*u+7*np.sin(u*np.pi)*np.sin(f*1.3)+3*np.sin(u*7+f)*(u*(1-u)*4)],1)
        K=np.array([A_,[250,ay+(RIM-58-ay)*.45],[mx+34+sp,RIM-62+sp],[mx+8+sp*.8,RIM-34],[mx+sp*.6,RIM-6],[mx+sp*.6,RIM+(yy-RIM)*.5],[mx+sp*.3,yy-7],E]);q=np.r_[0,np.cumsum(np.hypot(*np.diff(K,axis=0).T)+1e-6)];q/=q[-1];C=np.stack([np.interp(np.linspace(0,1,120),q,K[:,i]) for i in(0,1)],1);C=np.stack([gf(C[:,i],5,mode='nearest') for i in(0,1)],1);C[0]=A_;C[-1]=E;C=C[np.linspace(0,119,n).astype(int)]
        path.append((L*(1-ins)+C*ins,ins,a))
    for i,(c,ins,a) in enumerate(path):
        z=2.2+.6*(i%3);q=np.concatenate([c,np.full((n,1),z)],1);j=np.linspace(0,1,n);rad=lambda R0:R0*(1-.45*j)
        S.tube(q+np.array([0,-1.6,0]),rad(2.0),5,ins);S.tube(q+np.array([0,2.4,-1.]),rad(2.2),6,ins)
    S.tube([(ax_(yy)+3,yy,3) for yy in np.linspace(-40,560,60)],4.2,5,0);S.tube([(ax_(yy)-7,yy,1) for yy in np.linspace(-40,560,60)],4.8,6,0)
    if path:
        G=np.stack([np.concatenate([c,np.full((n,1),-1.)],1) for c,_,_ in path]);G=G.copy();A=np.zeros(G.shape[:2]+(4,));A[...,0]=np.arange(len(path))[:,None]*27;A[...,1]=np.linspace(0,1,n)[None];A[...,2]=np.array([p[1] for p in path])[:,None]
        G[...,2]+=.8*np.sin(np.arange(len(path))[:,None]*2.1+np.linspace(0,5,n)[None]);S.grid(G,A,7)
    return S,[p[0] for p in path],[p[1] for p in path],ats
def shade(S,D,k,aon=18):
    f=S.cast(aon=aon,aol=46);b=S.cast(aon=aon,aol=60,sel=(2,3,5,6,7));pid=np.full((H,W),255,np.uint8);v=np.zeros((H,W));fold=np.zeros((H,W));mat=np.zeros((H,W),np.float32)
    for lay,q in((0,b),(1,f)):
        m,pt,A=q['m'],q['part'],q['A'];s,a1,w,b_=A[...,0],A[...,1],A[...,2],A[...,3];ht=np.zeros((H,W));tin=np.zeros((H,W));pi=np.full((H,W),255);PX=np.stack([s,a1*40,w*20],-1)
        n1=vn(PX,.16,3);n2=vn(PX,.5,5);n3=vn(PX,.05,8)
        k3=pt==3;fo=np.sin(s*2*np.pi/25+.8*np.sin(a1*3)+n3*1.6);vil=np.sin(s*1.45+n1)*np.sin(a1*26+n1*2+s*.3);ht[k3]=(3.4*np.abs(fo)**.7*np.sign(fo)*.6+.55*vil)[k3];tin[k3]=(.05*vil+.03*n1)[k3];pi[k3]=MUC;ly=k3&(w>.42);pi[ly]=LYM;dd=np.sin(s*.75)*np.sin(a1*13);ht[ly]=(2.2*dd)[ly];tin[ly]+=(.10*dd+.10)[ly]
        k2=pt==2;ves=np.abs(np.sin(s*2*np.pi/27+.5*np.sin(a1*5+s*.02)));ht[k2]=(.8*n1+.35*np.sin(a1*34))[k2];pi[k2]=SER;tin[k2]=(.04*n1-.10*(ves<.09))[k2]
        k7=pt==7;ht[k7]=(1.7*n2+1.2*n1)[k7];tin[k7]=(.05*n1)[k7];pi[k7]=FAT
        pi[pt==5]=ART;pi[pt==6]=VEI
        vv=light(q['N'],q['ao'],ht,.30);vv[k3]=vv[k3]*.86+.02
        k1=pt==1
        if k1.any() and lay:
            # layers across the cut wall
            lig=.10-.0004*(np.arange(H)[:,None]-200);sc=1.;ly=b_>.10
            vil=np.abs(((s/4.6+.12*n1)%1)-.5)*2   # 0 at gaps
            fr=1.-.26*(1-vil**.6)*(1-.4*np.clip(b_,0,1));wm=w
            t1=.40;val=np.zeros((H,W));p1=np.full((H,W),255)
            q0=w<.10;val[q0]=.78;p1[q0]=SER
            q1=(w>=.10)&(w<.24);val=np.where(q1,.44+.20*np.sin(s*1.9+n1*2)+.05*n2,val);p1[q1]=MUS
            q2=(w>=.24)&(w<.42);val=np.where(q2,.60+.13*np.sin(w*95+n1*1.5)+.06*n2,val);p1[q2]=MUS
            q3=(w>=.42)&(w<.60);val=np.where(q3,.62+.16*n2+.08*n1,val);p1[q3]=SUB
            q4=(w>=.60);val=np.where(q4,.42+.42*vil*np.clip((w-.6)/.4,0,1)+.04*n2,val);p1[q4]=MUC
            # lymphoid follicles fill the bulge
            q5=ly&(w>.34)&(w<.90);fx=(s/8.2)%1-.5;row=np.clip((w-.34)/.56,0,1)*(1+2.2*b_);fy=(row%1)-.5;sh=(np.floor(row)%2)*.5;fx=((s/8.2+sh)%1)-.5;d=np.hypot(fx,fy)*2;val=np.where(q5,.88-.50*d**2+.06*n2,val);p1[q5]=LYM
            for e in(.10,.24,.42,.60):
                z=np.abs(w-e)<.022;val=np.where(z,val-.20,val)
            hit=k1&(w<fr);vv=np.where(hit,val+lig+.10*(q['ao']-.7),vv);pi[hit]=p1[hit];drop=k1&~hit;m=m&~drop
            ee=hit&(w>fr-.075)&(w>.7);vv[ee]=.90;pi[ee]=MUC
        o=m&(pi!=255);pid[o]=pi[o];v[o]=(vv+tin)[o];fold[o]=np.where(np.isin(pt,(1,2,3)),np.clip(k*((s<La+D+Lr*.2)&(s>-D-6)),0,1),np.where(pt==7,w,w))[o];mat[o]=s[o]
        e=edges(q['P'],q['m'],5.)&o&~k1;pid[e]=OUTL
        if lay:
            z=cv2.dilate(hit.astype(np.uint8),np.ones((3,3),np.uint8))>0;z&=~hit;z&=~np.isin(pi,(ART,VEI))|~o;pid[z]=OUTL;v[z]=0
    return dict(pid=pid,v=(np.clip(v,0,1)*255).astype(np.uint8),fold=(fold*255).astype(np.uint8),mat=mat)
STEPS=[(d,float(ss(d,0,64))) for d in np.r_[0,8,16,24,32,40,50,60,np.linspace(72,236,20)]]
if __name__=='__main__':
    w=sys.argv[1]
    if w=='t':
        o=[]
        for i in [int(a) for a in sys.argv[2:]]:
            D,k=STEPS[i];S,p,ins,ats=section(D,k);d=shade(S,D,k,10);o.append(color(d['pid'],d['v']/255.,PAL))
        o.append(color(d['pid'],d['v']/255.,DUS));cv2.imwrite('/tmp/sb/t.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:
        o=[]
        for i,(D,k) in enumerate(STEPS):S,p,ins,ats=section(D,k);d=shade(S,D,k,18);d.update(D=D,k=k,path=np.array(p,np.float32),ins=np.array(ins),ats=ats);o.append(d);print(i,flush=True)
        pickle.dump(o,open(OUT+'tele.pkl','wb'))
