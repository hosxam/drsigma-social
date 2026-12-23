from slv import *
import time;t0=time.time()
KAN=hx('3c4468 5a628a 7c84a8 9aa2c0 b6bdd4 ced4e4 e0e5ef eef1f7 f8fafc ffffff')
GRN_=hx('04181a 082c2c 0e4440 165e54 227a6a 389684 5cb0a0 88c8b8 b4dfd2 dcf2ea')
PURP=hx('14061e 280e3a 3e1a58 562878 703a98 8a50b4 a26aca ba88dc d0a8ea ecd6f8')
SLV.update(man=KAN,her=GRN_,oth=PURP)
P_HER=hx('240e0c 451c16 6a2e20 8e462e ac6242 c48058 da9e76 ecbc98 f8d8bc feeedc')
PPM=104.;SW,SH=470,400;CE=wr+u*-.55
AX=nrm(el-wr)
def lathe(pr,n=48):
    V=[];F=[];th=np.linspace(0,2*np.pi,n,endpoint=False)
    for r,y in pr:V.append(np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1))
    for j in range(len(pr)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    return np.concatenate(V),np.array(F)
def sleeve2(pal,R,c,ext,w,h,lx=-1,cut=.42,aon=14,L_=5.,wide=1.):
    n_=72;e1=nrm(np.cross(AX,[.1,1,.2]));e2=np.cross(AX,e1);th=np.linspace(0,2*np.pi,n_,endpoint=False);S_=np.concatenate([[cut+.10,cut+.03,cut-.005,cut],np.linspace(cut+.015,L_,90)]);V=[]
    for i,s in enumerate(S_):
        r=(.255+.085*min(1,(s-cut)/1.6)+.05*max(0,s-2))*wide*(.86 if i<2 else .96 if i==2 else 1.)
        f=1+(.035*np.sin(th*3+s*4.2)+.05*np.sin(s*9+1.8*np.sin(th+s))*np.exp(-((s-1.5)/1.1)**2)+.02*np.sin(s*17+th*2))*min(1,max(0,s-cut-.1)*3)
        V.append(wr+AX*(s+.05*np.sin(th+1.))[:,None]+(r*f)[:,None]*(np.cos(th)[:,None]*e1*1.0+np.sin(th)[:,None]*e2*1.0))
    F=[]
    for j in range(len(S_)-1):
        for i in range(n_):a,b=j*n_+i,j*n_+(i+1)%n_;F+=[(a,b,a+n_),(b,b+n_,a+n_)]
    m=trimesh.Trimesh(np.concatenate(V),np.array(F),process=False);m.fix_normals();IR,t,N,P=cast(m,R,np.asarray(c,float),ext,w,h);M=t>=0;A=ao(IR,t,N,P,.5,aon,1);L=nrm(np.array([-.48*lx,.60,.64]));X=P@R+c;al=(X-wr)@AX;gn=vn(X*np.array([1,1,1]),9,3)
    v=.08+.60*np.clip(N@L,0,1)*(.3+.7*A)+.17*A+.03*gn-.10*(np.abs(al-cut-.10)<.012);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=pal[np.clip(np.floor(np.clip(v,0,.99)*10+bb*.75),0,9).astype(int)];z=np.where(M,P[...,2],-9);e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)),borderValue=1)>0)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=M&(np.roll(z,(dy,dx),(0,1))-z>.07)
    im[e]=(24,16,44);return im.astype(np.uint8),M
GH=.86;GPR=[(.0,0),(.20,0),(.225,.02),(.225,.07),(.20,.13),(.165,.26),(.16,.34),(.175,.46),(.215,.62),(.245,.76),(.252,GH),(.236,GH),(.225,.74),(.195,.60),(.155,.45),(.140,.34),(.0,.32)]
PITCH=np.radians(24)
def glass(c2,ppm=PPM,w=120,h=140,lx=-1):
    """tea glass; c2 = pixel of its foot centre in the window. returns rgb,mask,z (view units)"""
    V,F=lathe(GPR);Rx=np.array([[1,0,0],[0,np.cos(PITCH),-np.sin(PITCH)],[0,np.sin(PITCH),np.cos(PITCH)]]);v=V@Rx.T
    m=trimesh.Trimesh(v,F,process=False);m.fix_normals();cen=np.array([(w/2-c2[0])/ppm,(c2[1]-h/2)/ppm,0]);IR,t,N,P=cast(m,np.eye(3),cen,h/ppm,w,h);M=t>=0;q=(P+cen)@Rx;y=q[...,1];r=np.hypot(q[...,0],q[...,2]);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    L=nrm(np.array([-.5*lx,.55,.65]));L=nrm(np.array([-.5,.55,.65]));H_=nrm(L+[0,0,1]);nx=N[...,0];sp=np.clip(N@H_,0,1)
    TEA=hx('2a0606 5a0e08 8c1c0a b8340e dc5a16 f48a2c ffbe5c ffe6a8');CL=hx('2a4458 4a6c80 7a9eae a8c6d0 d0e4e8 f0fafa ffffff ffffff')
    LV=.70;tea=M&(y<LV)&(y>.10);v=.30+.34*np.clip(nx*.9+.35,0,1)+.18*np.clip(1-abs(nx)*1.2,0,1)+.05*np.sin(y*22);im=np.zeros((h,w,3));ix=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+bb*.8),0,len(p)-1).astype(int)]
    c=ix(.40+.35*np.abs(nx)+.25*np.clip(-nx,0,1),CL);im[M]=c[M];im[tea]=ix(v,TEA)[tea]
    # tea surface ellipse seen through the open mouth
    inn=M&(y>GH-.012);X,Y=np.meshgrid(np.arange(w),np.arange(h));cx,cy=c2[0],c2[1]-LV*np.cos(PITCH)*ppm;e=((X-cx)/(.215*ppm))**2+((Y-cy)/(.215*ppm*np.sin(PITCH)))**2;s=(e<1)&M;im[s]=ix(.62+.20*(X-cx)/(.2*ppm)*-1+.1*bb,TEA)[s];ed=(e>=.82)&(e<1.08)&M;im[ed]=(255,214,130)
    cy=c2[1]-GH*np.cos(PITCH)*ppm;e=((X-cx)/(.245*ppm))**2+((Y-cy)/(.245*ppm*np.sin(PITCH)))**2;ri=np.abs(np.sqrt(e)-1)<.075;im[ri&M]=(236,186,74);im[ri&M&(X<cx)&(Y<cy)]=(255,240,170)
    b=M&(np.abs(y-.60)<.018)&~s;im[b]=(236,186,74)
    k=M&(np.abs(nx+.55)<.10)&(y<.80)&(y>.08);im[k]=np.clip(im[k]*.5+130,0,255);k=M&(np.abs(nx-.62)<.05)&(y<.80)&(y>.08);im[k]=np.clip(im[k]*.7+70,0,255)
    e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)),borderValue=1)>0);im[e]=(40,14,20);z=np.where(M,P[...,2],-9);return np.clip(im,0,255).astype(np.uint8),M,z,(cx,c2[1]-GH*np.cos(PITCH)*ppm)
def bake(p,R,slv='man',pal=None,aon=14,cut=.42,gl=False,kind='oa',w=SW,h=SH,ppm=PPM,c=CE):
    sl=sleeve2(SLV[slv],R,c,h/ppm,w,h,-1,cut=cut,aon=aon) if slv else None
    o=shotd(kind,R,c,h/ppm,w,h,aon,lx=-1,swk=0.,**p);im=paint(o,kind)
    if pal is not None:
        import handso as HO;a,b=HO.P_RA.copy(),HO.P_RAr.copy();HO.P_RA[:]=pal;im=paint(o,kind);HO.P_RA[:]=a
    if slv:o['m']&=~(((o['a'].astype(float))<-(cut+.02))&~sl[1])
    m=o['m'].copy()
    F_=lambda a:a[:,::-1].copy();px=lambda q:np.array([w-1-q[0],q[1]])
    d=dict(im=F_(im),m=F_(m),z=F_(o['z']),jp={f:[px(q) for q in v] for f,v in o['jp'].items()},wr=px(o['wr']))
    if slv:d['s'],d['sm']=F_(sl[0]),F_(sl[1])
    return d
def grab(d,R,p):
    """glass between thumb and index: returns the glass image in the sprite window + mask of the hand that stays in front"""
    a,b=d['jp'][1][3],d['jp'][2][3];cx=(a[0]+b[0])/2-1;top=(a[1]+b[1])/2-.02*PPM;fx,fy=int(round(cx)),int(round(top+GH*np.cos(PITCH)*PPM-.24*PPM));x0,y0=fx-60,fy-110
    im,M,z,_=glass((60,110));G=np.zeros((SH,SW,3),np.uint8);GM=np.zeros((SH,SW),bool);GZ=np.full((SH,SW),-9.);ys=slice(max(0,y0),min(SH,y0+140));xs=slice(max(0,x0),min(SW,x0+120));G[ys,xs]=im[ys.start-y0:ys.stop-y0,xs.start-x0:xs.stop-x0];GM[ys,xs]=M[ys.start-y0:ys.stop-y0,xs.start-x0:xs.stop-x0];GZ[ys,xs]=z[ys.start-y0:ys.stop-y0,xs.start-x0:xs.stop-x0]
    J=shotJ(p,R);zc=(J[1]+J[2])/2;GZ=np.where(GM,GZ+zc,-9);d['g'],d['gm']=G,GM;d['front']=GM&d['m']&(d['z']>GZ+.02);d['foot']=(fx,fy);return d
def shotJ(p,R):
    m,r,I=build(sub=0,**p);return {f:((np.asarray(I['jp'][f][3])-CE)@R.T)[2] for f in range(1,6)}
def comp(d,bg=(40,90,100)):
    i=np.full((*d['m'].shape,3),bg,np.uint8);i[d['m']]=d['im'][d['m']]
    if 'g' in d:i[d['gm']]=d['g'][d['gm']];i[d['front']]=d['im'][d['front']]
    if 's' in d:i[d['sm']]=d['s'][d['sm']]
    return i
def taps(o):
    import handso as HO;RT=Rv(nrm(u*.9+n*.35),nrm(lat*.98-n*.02));kw=dict(c=wr+u*.35,w=300,h=420,ppm=125.);sv=HO.shotd
    def br(*a,**k):q=sv(*a,**k);q['v']=q['v']*1.13+.02;return q
    globals()['shotd']=br
    for k,z in(('tap',dict(slv='man',kind='oa')),('tapo',dict(slv='her',kind=None,pal=P_HER))):o[k]=[bake(mixp(TAP0,TAP1,q),RT,**kw,**z) for q in np.linspace(0,1,12)];print(k,round(time.time()-t0),flush=True)
    globals()['shotd']=sv
if __name__=='__main__':
    A=sys.argv[1:]
    if A[0]=='t':
        d=bake(GLASS,V1(-12),aon=6);d=grab(d,V1(-12),GLASS);I=[comp(d),comp(bake(PILL[0],V1(),aon=6))];cv2.imwrite(OUT+'t/b1.png',np.concatenate(I,1)[...,::-1])
        I=[];RT=Rv(nrm(u*.9+n*.25),nrm(lat*.92+n*.28))
        for q in(0,.5,1.):I.append(comp(bake(mixp(TAP0,TAP1,q),RT,aon=5,c=wr+u*.35,w=300,h=400,ppm=125.)))
        cv2.imwrite(OUT+'t/b2.png',np.concatenate(I,1)[...,::-1]);print(time.time()-t0)
    if A[0]=='go':
        o={};N_=dict(man=dict(slv='man',kind='oa'),her=dict(slv='her',kind=None,pal=P_HER),oth=dict(slv='oth',kind=None))
        def put_(k,v):o[k]=v;print(k,round(time.time()-t0),flush=True)
        put_('pill',[bake(PILL[i],V1(),**N_['man']) for i in range(6)])
        rl=[0,-3,-7,-11,-13];L=[mixp(PILL[0],OPENR,k) for k in(.3,.65,1.)];r=[]
        for p,a in zip(L,(-4,-8,-11)):r.append(bake(p,V1(a),**N_['man']))
        r.append(bake(mixp(OPENR,GLASS,.6),V1(-12),**N_['man']));put_('reach',r)
        put_('hold',grab(bake(GLASS,V1(-12),**N_['man']),V1(-12),GLASS))
        put_('herh',grab(bake(GLASS,V1(-4),**N_['her']),V1(-4),GLASS))
        RL_=dict(curl={2:(24,30,14),3:(28,34,18),4:(32,36,20),5:(36,36,20),1:(4,8,12)},spr=SF,op=(20,-6),flex=-6)
        put_('rest',[bake(mixp(RL_,PILL[0],k),V1(-2),**N_['oth']) for k in(0,)])
        taps(o)
        put_('glass',glass((60,110)))
        pickle.dump(o,open(OUT+'a/hand.pkl','wb'),4)
        I=[comp(q) for q in o['reach']+[o['hold'],o['herh'],o['rest'][0]]];cv2.imwrite(OUT+'t/b1.png',np.concatenate([np.concatenate(I[:4],1),np.concatenate((I[4:]+[I[0]*0])[:4],1)],0)[...,::-1])
        I=[comp(q) for q in o['tap'][::4]+[o['tap'][-1]]+o['tapo'][::6]];cv2.imwrite(OUT+'t/b2.png',np.concatenate(I,1)[...,::-1])
    if A[0]=='tap':
        o=pickle.load(open(OUT+'a/hand.pkl','rb'));taps(o);pickle.dump(o,open(OUT+'a/hand.pkl','wb'),4);I=[comp(q) for q in o['tap'][::4]+[o['tap'][-1]]+o['tapo'][::6]];cv2.imwrite(OUT+'t/b2.png',np.concatenate(I,1)[...,::-1])
