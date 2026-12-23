from anat import *
t0=time.time();B={};DK=lambda n:np.linspace(0,1,n)
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
KJ=dict(w=420,h=520,ext=2.55,cen=(.05,.02,0),pitch=-3,aol=.1,aon=9)
def jump():
    o=[]
    for i in range(14):u=i/13;o.append((sm(u*1.0)*1.0,.90*sm((u-.25)/.75),30))
    for i in range(1,19):u=i/18;o.append((1,.90+.05*u,30-36*sm(u)))
    ds=[shot([(HERO,hero(k)),(RIV,rival(k,e))],num=0,yaw=y,**KJ) for k,e,y in o];contact(ds,T_+'jump.png',n=11);dump('jump',[crp(d) for d in ds])
def close():
    K=dict(w=300,h=520,ext=.92,cen=(-.18,.57,0),yaw=-6,pitch=-3,aol=.08,aon=10);P=hero(1.);ds=[shot([(HERO,P),(RIV,rival(1.,.90+.10*u))],num=0,**K) for u in DK(8)];c,s=layers(P,K,1.)
    dump('close',dict(b=[crp(d) for d in ds],c=pz(c),s=pz(s),sp=tuple(float(q) for q in s['pix'](rigid(P)(np.array([.095,.36,0]))))));contact(ds,T_+'close.png');cv2.imwrite(T_+'close2.png',comp(np.full((520,300,3),30,np.uint8),pz(c),pz(s))[...,::-1])
STP=dict(shL=(-8,0,62),shR=(0,0,-2),elL=(-100,0,0),elR=(-14,0,0),neck=(2,6,0))
def stand():
    o=[]
    for i,u in enumerate(DK(12)):
        K=dict(w=300,h=520,ext=1.0,cen=(.03,.40,0),yaw=-38*sm(u),pitch=1,aol=.08,aon=9);b=shot([(HERO,STP)],num=0,**K);c,s=layers(STP,K,.0 if 0 else 1.);l=sprite([('liver','.','liver','lobe')],deform=rigid(STP),**K);n0=layers(STP,K,0.)[1] if i==11 else None;o.append(dict(b=pz(b),c=pz(c),s=pz(s),l=crp(l)));
        if n0 is not None:o[-1]['n']=pz(n0)
    dump('stand',o);cv2.imwrite(T_+'stand.png',np.concatenate([comp(np.where(q['b']['m'][...,None],q['b']['im']//3,30).astype(np.uint8),q['c'],q['s']) for q in o[::4]+o[-1:]]+[o[-1]['b']['im']],1)[...,::-1])
KS=dict(w=300,h=520,ext=.40,cen=(.070,.355,0),yaw=-38,pitch=1)
def swell():
    b=shot([(HERO,STP)],num=0,aol=.06,aon=10,**KS);c,s=layers(STP,dict(KS,aon=16),0);l=sprite([('liver','.','liver','lobe'),(KID,'capsule|outer_cortex',KP,'wet')],deform=rigid(STP),aon=12,**KS);S=[]
    for u in DK(18):S.append(pz(sprite([('spleen','.',SPL,'lobe')],deform=lambda v,n:rigid(STP)(spd(u)(v)),aon=16,**KS)))
    dump('swell',dict(b=pz(b),c=pz(c),l=pz(l),s=S));bg=np.where(b['m'][...,None],b['im']//3,30).astype(np.uint8);cv2.imwrite(T_+'swell.png',np.concatenate([comp(bg,pz(c),S[i]) for i in(0,6,12,17)],1)[...,::-1])
HILP=EC.gaussian_filter(np.stack([np.interp(np.linspace(0,6,90),range(7),q) for q in zip((-.045,.372,.03),(-.015,.385,.03),(.004,.368,.026),(.022,.382,.020),(.040,.366,.012),(.056,.374,.004),(.074,.370,-.010))],1),(4,0),mode='nearest')
def big():
    K=dict(w=300,h=520,ext=.30,cen=(.078,.352,0),yaw=0,pitch=0);r=np.linspace(.0085,.0065,90);reg('sart',EC.tube(HILP,r,r,18));o=[]
    for i in range(10):
        d=sprite([('spleen','.',SPL,'lobe')],deform=lambda v,n:spd(1.,.022,i/10*2*np.pi)(v),aon=16,**K);q=pz(d,True);q['P']=d['P'].astype(np.float32);o.append(q)
    a=sprite([('sart','.','artery','smooth')],aon=10,**K);dump('big',dict(s=o,a=pz(a),path=np.stack(a['pix'](HILP),-1)));im=np.full((520,300,3),30,np.uint8);im[a['m']]=a['im'][a['m']];im[o[0]['m']]=o[0]['im'][o[0]['m']];cv2.imwrite(T_+'big.png',im[...,::-1])
def bust():
    ds=[shot([(HERO,dict(neck=(1.5*math.cos(6.283*u),14+3*math.sin(6.283*u),0),waist=(1.*math.sin(6.283*u),0,0),shL=(0,0,-14),shR=(0,0,14)))],num=0,yaw=8,pitch=0,cen=(0,.60,.02),ext=.80,w=300,h=520,aol=.05,aon=14) for u in np.arange(8)/8];dump('bust',[crp(d) for d in ds]);contact(ds,T_+'bust.png',n=4)
KF_=dict(w=300,h=520,ext=2.1,cen=(.0,-.02,0),pitch=3,aol=.1,aon=9)
def jugg():
    o=[]
    for i in range(14):
        P=jug(i/14);d=shot([(HERO,P)],num=0,yaw=-24,**KF_);q=crp(d);q['sp']=tuple(float(a) for a in d['pix'](rigid(P)(np.array([.09,.36,.0]))));q['ft']=tuple(float(a) for a in d['pix'](poser(P)(np.array([[-.17,-.86,.10]]*2),'h_boot')[0]));o.append(q);
        if i==0:ds=[]
        ds.append(d)
    dump('jug',o);contact(ds,T_+'jug.png',n=7)
def slump():
    ds=[shot([(HERO,Lp(SITU,SLMP,sm(u)))],num=0,yaw=30,**dict(KF_,ext=1.75,cen=(.0,.12,.15))) for u in DK(12)];dump('slump',[crp(d) for d in ds]);contact(ds,T_+'slump.png',n=6)
def walkk():
    ds=[]
    for i in range(14):P=walk(i/14);c=(handc(P,1)+handc(P,-1))/2;ds.append(shot([(HTRK,P)],plate(c+[0,.03,.02]),num=0,yaw=38,**KF_))
    dump('walk',[crp(d) for d in ds]);contact(ds,T_+'walk.png',n=7)
def mates():
    ds=[]
    for i in range(12):
        u=i/11;k=math.sin(u*math.pi);ds.append(shot([(MATE,hero(k)),(RIV,rival(k,.35*k))],yaw=-14,**dict(KJ,aon=6)))
    dump('mates',[crp(d) for d in ds]);contact(ds,T_+'mates.png',n=6)
def props():
    KB=hx('0c0e16 181c28 262c3c 363e52 48526a 5c6884 7484a0 94a4bc b8c6d8 dce6f0 ffffff');s=trimesh.creation.icosphere(4,.10);s.apply_scale([1,.92,1]);a=np.linspace(0,np.pi,40);h=np.stack([.066*np.cos(a),.110+.062*np.sin(a),0*a],1);h=np.concatenate([[[.060,.045,0]],h,[[-.060,.045,0]]]);h=np.stack([np.interp(np.linspace(0,41,90),range(42),h[:,i]) for i in range(3)],1);t=EC.tube(h,.0155,.0155,14);b=trimesh.creation.cylinder(radius=.062,height=.02,sections=40);b.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]));b.apply_translation([0,-.088,0])
    reg('kbell',trimesh.util.concatenate([s,t,b]));k=sprite([('kbell','.',KB,'smooth')],w=200,h=240,ext=.36,cen=(0,.035,0),yaw=24,pitch=10,aol=.08,aon=20)
    f=poser(dict());
    st=[]
    for sg in(1,-1):
        for x,z in((-.02,.08),(.022,.085),(-.022,.045),(.024,.045),(-.016,-.075),(.016,-.075)):c=trimesh.creation.cylinder(radius=.0065,height=.022,sections=10);c.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]));c.apply_translation([sg*.185+x,-.928,z]);st.append(c)
    reg('studs',trimesh.util.concatenate(st))
    bo=sprite([('h_boot','.',CY_,'smooth'),('studs','.',WHT,'smooth')],w=260,h=170,ext=.40,cen=(0,-.85,.02),yaw=52,pitch=16,aol=.08,aon=20);
    X=bo['P'];y=X[...,1];z=X[...,2];x=np.abs(X[...,0])-.185;m=bo['m']&(bo['pid']==0);im=bo['im'];q=m&(y<-.898);im[q]=np.clip(im[q]*.25+np.array([236,240,248])*.72,0,255);q=m&(np.abs(y+.898)<.0016);im[q]=(8,30,44)
    q=m&(np.abs(x+.0)<.022)&(z>.015)&(z<.085)&(y>-.885)&(np.sin(z*520)>.35);im[q]=(248,250,255);q=m&(np.abs(y+.862-.30*(z-.02))<.006)&(np.abs(x)>.028)&(z>-.06);im[q]=(252,140,30);q=m&(y>-.785);im[q]=(im[q]*.55).astype(np.uint8)
    dump('props',dict(k=crp(k),b=crp(bo)));show([k,bo],T_+'props.png')
B=dict(props=props,bust=bust,big=big,swell=swell,stand=stand,close=close,jump=jump,slump=slump,walk=walkk,jug=jugg,mates=mates)
def standn():
    o=pickle.load(open(A_+'stand.pkl','rb'))
    for i,u in enumerate(DK(12)):
        K=dict(w=300,h=520,ext=1.0,cen=(.03,.40,0),yaw=-38*sm(u),pitch=1,aol=.08,aon=9);o[i]['s']=pz(layers(STP,K,0.)[1])
    dump('stand',o)
B['standn']=standn
if __name__=='__main__':
    for k in (sys.argv[1:] or B):B[k]()
