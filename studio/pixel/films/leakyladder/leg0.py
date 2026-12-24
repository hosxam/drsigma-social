"""adult left ankle: MakeHuman skin, HRA tibia+fibula, sculpted foot bones, doctor's hand. raw MakeHuman units (1 = .108 m), one shared camera so every layer lines up"""
import sys;sys.path.insert(0,'/home/claude/px/vid/leakyladder/lib')
from cot import *
import bones as BN_,rend
D='/home/claude/px/vid/leakyladder/';U=1/.10805035
for b in list(SCA):SCA[b]=np.eye(3)*1.0
BONE,SOCK,SOCKS,BRC,BRS,STRP,PUR,CAST_,BOOT,SOLE,GLV,PINK=70,71,72,73,74,75,76,77,78,79,80,81
PAL[SK]=hx('30150e 502416 743a22 985634 b8724a d09066 e4ae86 f2caa6 fbe2c6')
PAL[PUR]=hx('14061e 2a0c3a 461458 641e74 82308c 9e4aa0 b86cb0 d298c4 ecc8dc')
PAL[PINK]=hx('30101c 561c2e 822e44 aa4658 c8606a dc8480 ecaa9c f6cebc fce8dc');PAL[BONE]=hx('2a2230 4c4250 76687a a0909c c4b4b4 dfd0c4 f0e6d4 faf5e8 ffffff ffffff')
PAL[SOCK]=hx('5a3404 8a5a08 bc8410 e2ac1c f8cc38 ffe168 fff0a4 fffad8');PAL[SOCKS]=hx('0c1430 182450 28387a 3c50a0 5c74c0 88a0dc c0d0f4')
PAL[BRC]=hx('0a0e16 161c2a 262f42 3a465e 54627e 7686a2 a2b0c6 d2dbe8');PAL[STRP]=hx('0a3a3a 105a56 1a827a 30aa9c 62cebc a4eadc e0fcf4');PAL[BRS]=hx('8a94a4 c0c8d4 eef2f8 ffffff')
PAL[CAST_]=hx('4c5468 767e94 a2aabc c8cedc e4e8f0 f6f8fc ffffff');PAL[BOOT]=hx('060a12 101826 1c283c 2e3e58 485c7c 6c84a6 a0b6d0 e0ecf6');PAL[SOLE]=hx('5a1408 922410 cc3c18 f06028 ff9050 ffc498')
PAL[SKA]=hx('06222e 0c3a4c 145870 1e7c98 30a0ba 58c0d0 8edae2 c4f0f0 f2fefc');PAL[NAIL]=PAL[SKA];PAL[SLV]=hx('46546a 7486a0 a2b2c8 c8d4e2 e2eaf2 f4f8fc ffffff')
# ---- skin
def _leg():
    f=FBODY[(V0[FBODY].mean(1)[:,0]>.28)&(V0[FBODY].mean(1)[:,1]<-3.4)];v,f,a=sub(V0,f,np.c_[V0,np.zeros(len(V0))],2);y=v[:,1]/U;cx=np.interp(y,[-.80,-.40],[.243,.188])*U;cz=np.interp(y,[-.80,-.40],[.004,.030])*U;q=1-.15*np.clip((y+.78)/.12,0,1);v=v.copy();v[:,0]=cx+(v[:,0]-cx)*q;v[:,2]=cz+(v[:,2]-cz)*q;return v,f,a
LV,LF,LA=_leg();_nm=lambda v,f:np.asarray(trimesh.Trimesh(v,f,process=False).vertex_normals)
LN=_nm(LV,LF);M_LAT=np.array([.2745,-.822,-.014])*U;M_MED=np.array([.206,-.812,.004])*U
def g3(v,c,s):return np.exp(-(((v-np.array(c))/np.array(s))**2).sum(1))
_lat=LV[:,0]>2.27
LV=LV+LN*(.125*g3(LV,M_LAT+[.05,0,0],(.4,.20,.15))*_lat+.105*g3(LV,M_MED,(.4,.20,.17))*(~_lat)+.045*g3(LV,np.array([.279,-.868,.066])*U,(.3,.14,.17))*_lat+.05*g3(LV,np.array([.2035,-.851,.055])*U,(.3,.13,.15))*(~_lat))[:,None]
def pur(P):
    """bruise map 0..1 from metres: outer side, below and in front of the lateral malleolus, tracking to the heel"""
    p=P/U;x,y,z=p[...,0],p[...,1],p[...,2];s=ss(x,.232,.256);n=vn(P+7,3.2,5)*.5+vn(P+7,8.,6)*.25;k=np.exp(-((y+.834)/.036)**2-((z-.014)/.050)**2)*1.45+.75*np.exp(-((y+.872)/.016)**2-((z+.004)/.060)**2);return np.clip((k+n*.42*np.clip(k*3,0,1))*s,0,1)
_SN=LN.copy()
for _ in range(40):
    _a=np.zeros_like(_SN);[np.add.at(_a,LF[:,i],_SN[LF[:,(i+1)%3]]+_SN[LF[:,(i+2)%3]]) for i in range(3)];_SN=_a/(np.linalg.norm(_a,axis=1,keepdims=True)+1e-9)
def _smf(a,n=60):
    c=np.zeros(len(a));[np.add.at(c,LF[:,i],2.) for i in range(3)]
    for _ in range(n):
        o=np.zeros_like(a)
        for i in range(3):np.add.at(o,LF[:,i],a[LF[:,(i+1)%3]]+a[LF[:,(i+2)%3]])
        a=o/c
    return a
_SW=None
def swell(sw):
    global _SW
    if _SW is None:_SW=_smf(_swf())
    return LV+_SN*(_SW*U*sw*1.3)[:,None]
def _swf():
    v=LV/U;s=ss(v[:,0],.224,.262);a=.0230*np.exp(-((v[:,1]+.836)/.034)**2-((v[:,2]-.012)/.044)**2)*s+.0185*np.exp(-((v[:,1]+.822)/.046)**2-((v[:,2]-.012)/.085)**2)*(.30+.70*s);return a
# ---- bones
def _bones():
    o=pickle.load(open(BN_.A_+'bones.pkl','rb'))['foot'];o=dict(o);sm=BN_.smin;cp=BN_.cap
    b,h=np.array([.2700,-.864,.0760]),np.array([.2815,-.869,.1275]);r=.0062;m=(b+h)/2+[0,.003,0];rs=.0040
    f=lambda P:sm(sm(sm(sm(BN_.box(P,b,(r*1.0,r*1.15,.006),.0035),cp(P,b,m,r*.8,rs),.005),cp(P,m,h,rs,r*.72),.004),BN_.ell(P,h,(r,r,r)),.004),cp(P,b+[.002,-.001,0],(.2785,-.8675,.0600),.0052,.0026),.004)      # tuberosity points back and outwards
    o['mt5']=BN_.mc(f,(.255,-.890,.050),(.300,-.845,.142),g=.0007,seed=4)
    nv=lambda P:sm(np.maximum(BN_.ell(P,(.2245,-.843,.0565),(.0175,.0130,.0090)),-(np.linalg.norm(P-np.array([.229,-.841,.043]),axis=-1)-.0125)),BN_.ell(P,(.2065,-.8495,.0555),(.0055,.0060,.0060)),.005)          # with its inner tuberosity
    o['navicular']=BN_.mc(nv,(.190,-.865,.038),(.25,-.825,.074),g=.0007);o['tib']=BN_.TIB;o['fib']=BN_.FIB;return o
_bf=D+'a/bn.pkl'
import os
if not os.path.exists(_bf):pickle.dump({k:(np.asarray(m.vertices),np.asarray(m.faces)) for k,m in _bones().items()},open(_bf,'wb'))
BNS=pickle.load(open(_bf,'rb'));BK_=['tib','fib','talus','calcaneus','navicular','cuboid','cun1','cun2','cun3']+[f'mt{i}' for i in range(1,6)];BK_+=[k for k in BNS if k not in BK_];BID={k:100+i for i,k in enumerate(BK_)}
# ---- inversion: foot turns under the leg about the subtalar / ankle axis
def invert(P,a,full=1.,plant=0.):
    """P raw; a degrees sole turns inwards (left foot: sole faces +x->medial)."""
    c=np.array([.243,-.832,.004])*U;R=axr([0,0,1],-a)@axr([1,0,0],plant);return (P-c)@R.T+c
def inv_w(v):y=v[:,1]/U;z=v[:,2]/U;return ss(-y-.10*np.clip(z-.02,0,1),.800,.848)
YL,YM=-76,72
CAM=dict(L=(rot(YL,5),np.array([.245,-.752,.016])*U,140),M=(rot(YM,5),np.array([.232,-.752,.020])*U,140))
def proj(cam,p):R,c,s=cam;q=(np.asarray(p,float)*U-c)@R.T*s*[1,-1,1]+[150,260,0];return q[...,0],q[...,1]
def cast(S,cam,aon=14,w=300,h=520,sel=None):
    R,c,s=cam;setdim(w,h);return S.cast(R=R,c=(c[0],-c[1],c[2]),w=w,h=h,aon=aon,aol=1.*s,scale=s,sel=sel)
fl_=np.array([1,-1,1])
def add(S,v,f,a,m):S.add(np.asarray(v)*fl_,f,a if a.shape[1]==4 else np.c_[a,np.zeros((len(a),4-a.shape[1]))],m)
def shade(q,s,pu=0.,flat=False):
    d=shadeT(q,s);d=shadeA(d,q,s);pt,A=q['part'],q['A'];pid=d['pid'];v=d['v'].astype(float)/255;Pw=q['P']/s
    k=pt==9;n=vn(A[...,:3],2.6,3);nn=vn(A[...,:3],20.,3)
    if pu>0:
        b=light(q['N'],q['ao'],.0016*s*nn,.22,.16,.56);m=pur(A[...,:3])*pu;bb=np.tile(B8,(66,38))[:m.shape[0],:m.shape[1]];c=k&(m+bb*.40>.24);pid[c]=PINK;v[c]=np.clip(b+.03+.04*n,0,.99)[c];c=k&(m+bb*.55>.62);pid[c]=PUR;v[c]=np.clip(b*1.0+.10-.20*np.clip(m-.6,0,1)+.05*n,0,.99)[c]
    for m,bump,gl,am,di in((SOCK,.05,.02,.2,.55),(SOCKS,.05,.02,.2,.55),(BRC,.02,.10,.16,.5),(STRP,.02,.06,.2,.55),(BRS,.01,.2,.2,.55),(CAST_,.03,.03,.26,.52),(BOOT,.01,.5,.12,.5),(SOLE,.01,.2,.16,.55)):
        c=pt==m
        if not c.any():continue
        x,y,z=A[...,0],A[...,1],A[...,2]
        if m in(SOCK,SOCKS):ht=np.sin(np.arctan2(x-2.27,z-.05)*46)*.35+.4*vn(A[...,:3],3.,8)+.2*vn(A[...,:3],14.,9)
        elif m==CAST_:ht=((y*3.1+.55*z)%1)*.8+.3*vn(A[...,:3],14.,4)
        else:ht=.5*vn(A[...,:3],16.,4)+.6*vn(A[...,:3],3.,8)
        Y_,Z_=y/U,z/U;w_=-Y_+Z_*ss(-Y_,.70,.86);X_=x/U
        if m==BRC:
            t=(np.abs((Y_+.800)+.85*(Z_-.012))<.0105)|(np.abs((Y_+.826)-.75*(Z_-.026))<.0105)|(np.abs(Y_+.704)<.0065);lc=(Z_>.030)&(np.abs(X_-.236)<.013)&~t;ht=np.where(t,ht*.4+3.,ht+.8*np.sin(Y_*2400)*.4);ht=np.where(lc&(np.abs(((w_*95+(X_-.236)*30*np.sign(np.sin(w_*300)))%1)-.5)<.16),4.,ht)
        b=light(q['N'],q['ao'],bump*s*ht*.5,gl,am,di);
        if m==BRC:pid[c]=BRC;pid[c&t]=STRP;pid[c&lc]=BRS;v[c&lc]=(b*np.where(np.abs(((w_*95)%1)-.5)<.22,1.,.45))[c&lc];v[c&~lc]=np.clip(b,0,.99)[c&~lc];continue
        if m==SOCK:t=c&((np.abs(w_-.650)<.0075)|(np.abs(w_-.674)<.0075));pid[c]=SOCK;pid[t]=SOCKS;v[c]=np.clip(b,0,.99)[c];continue
        if m==BOOT:
            pid[c]=BOOT;v[c]=np.clip(b,0,.99)[c];t=c&(Y_<-.8795);pid[t]=SOLE;t=c&(np.abs(((Z_-Y_*.55)*30)%1-.5)<.19)&(Z_<.062)&(Z_>-.012)&(Y_<-.838)&(Y_>-.8795);pid[t]=SOCK;t=c&(Z_>.040)&(Z_<.112)&(np.abs(X_-.243)<.017)&(np.abs((Z_*75)%1-.5)<.20)&(q['N'][...,2]>-1)&(Y_>-.862);pid[t]=BRS;continue
        if m==CAST_:b=b-.12*(((y*3.1+.55*z)%1)<.10)
        pid[c]=m;v[c]=np.clip(b,0,.99)[c]
    c=pt>=100
    if c.any():b=light(q['N'],q['ao'],s*(.010*vn(Pw+30,5.,4)+.004*vn(Pw+30,18.,5)),.10,.20,.56);pid[c]=BONE;v[c]=np.clip(b*1.03+.02,0,.99)[c]
    e=edges(q['P'],q['m'],.07*s)&(pt>=70);pid[e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);im=color(pid,d['v']/255.,PAL)
    if pu>0:pass
    return dict(im=im,m=pid!=255,part=pt.astype(np.int16),nz=np.where(q['m'],q['N'][...,2],1).astype(np.float16),A=A[...,:3].astype(np.float16),z=np.where(q['m'],Pw[...,2],-99).astype(np.float16))
def skin(S,sw=0.,keep=None):
    v=swell(sw);f=LF if keep is None else LF[keep[LF].all(1)];add(S,v,f,LA,9);return v
GAP=np.array([-.004,-.003,.006])*U/28
def bonesS(S,inv=0.,plant=0.):
    for k in BK_:
        v,f=BNS[k];p=v*U
        if k not in('tib','fib') and (inv or plant):p=invert(p,inv*(.62 if k=='talus' else 1.),plant=plant)+GAP*inv
        add(S,p,f,p,BID[k])
    return S
def cw(cam,r,u,z):R=cam[0];return nrm(R[0]*r+R[1]*u+R[2]*z)
def surf(cam,p,v,f):
    """skin point under metre point p along the camera ray"""
    R,c,s=cam;q=np.asarray(p,float)*U;I=RayMeshIntersector(trimesh.Trimesh(v,f,process=False));l,_,t=I.intersects_location([q+R[2]*3],[-R[2]],multiple_hits=False);return l[0]
# the four places, in metres on the bones themselves
def spots():
    v=BNS['fib'][0];k=np.abs(v[:,1]+.808)<.003;q=v[k];lb=q[(q[:,2]-.35*q[:,0]).argmin()];lt=v[v[:,1].argmin()];v=BNS['tib'][0];k=np.abs(v[:,1]+.800)<.003;q=v[k];q=q[q[:,0]<.222];mb=q[(q[:,2]+.45*q[:,0]).argmin()];mt=v[v[:,1].argmin()];return dict(latb=lb,latt=lt,medb=mb,medt=mt,mt5=np.array([.2780,-.8655,.0650]),nav=np.array([.2030,-.8495,.0555]))
SP=spots()
def hand(S,cam,p,v,off=0.,dr=(-.80,.10,-.55),la=(.75,-.25,.35),dor=(.1,.75,.65),sd='R',curl=(20,16,62,70,74),slide=(0,0)):
    t=surf(cam,p,v,LF);R=cam[0];at=t+R[2]*(.04+off*.5)-cw(cam,*dr)*off*.9-cw(cam,*dr)*.0;ahand(S,sd,at,f'finger2-3.{sd}',cw(cam,*dr),cw(cam,*dor),cw(cam,*la),curl=list(curl),sleeve=.62)
# ---- things worn. W = path coordinate running down the shin and out along the foot
_v=LV/U;WC=-_v[:,1]+_v[:,2]*ss(-_v[:,1],.70,.86)
GA=_v*U
def worn(S,r,off,mid,it=4,base=None,tf=None):
    """shell over the leg where r>0; the border triangles are snapped to r=0 so the hem is a clean line"""
    v=LV if base is None else base;o=(np.full(len(v),off) if np.isscalar(off) else off)[:,None];p=v+_SN*.3*o+_nm(v,LF)*.7*o;a=GA.copy();ins=r>0;F_=LF[ins[LF].any(1)];best=np.full(len(v),-1e9);who=np.full(len(v),-1)
    for x,y in((0,1),(1,2),(2,0),(1,0),(2,1),(0,2)):
        i,j=F_[:,x],F_[:,y];k=~ins[i]&ins[j];i,j=i[k],j[k];od=np.argsort(r[j]);i,j=i[od],j[od];g=r[j]>best[i];best[i[g]]=r[j[g]];who[i[g]]=j[g]
    k=who>=0;h=who[k];t=(-r[k]/(r[h]-r[k]+1e-9))[:,None];p2=p.copy();p2[k]=p[k]+(p[h]-p[k])*t;a[k]=a[k]+(a[h]-a[k])*t;u,i=np.unique(F_,return_inverse=True);m=trimesh.Trimesh(p2[u],i.reshape(-1,3),process=False)
    if it:trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=it)
    q=np.asarray(m.vertices);add(S,tf(q) if tf else q,m.faces,a[u],mid)
def sock(S,w0,base=None,tf=None,low=None):
    r=WC-w0;wr=1+.22*np.sin(np.arctan2(LV[:,0]-2.25,LV[:,2]-.1)*9+r*160);b=np.clip((w0-.61)/.12,0,1);o=.045+.03*np.sin(r*330)*np.exp(-r/.035)*b*wr+(.11*b+.02)*np.exp(-((r-.010)/.013)**2)*wr
    worn(S,r if low is None else np.minimum(r,_v[:,1]-low),np.maximum(o,.02),SOCK,2,base,tf)
def sm3(*a):return np.minimum.reduce(a)
def brace(S,tf=None,base=None):
    y,z=_v[:,1],_v[:,2];r=sm3(-.690-y,.945-WC,np.maximum(y+.862,z+.024));worn(S,r,.075,BRC,2,base,tf)
def castw(S,base=None):worn(S,sm3(WC-.60,1.015-WC),.15+.03*np.exp(-((WC-.61)/.01)**2),CAST_,14,base)
_bm=None
def bootm():
    global _bm
    if _bm is None:
        sm=BN_.smin;cp=BN_.cap;el=BN_.ell
        def f(P):
            d=sm(cp(P,(.2445,-.858,-.028),(.243,-.852,.055),.033,.035),el(P,(.243,-.868,.120),(.049,.030,.055)),.018);d=sm(d,el(P,(.236,-.871,.163),(.041,.024,.040)),.018);d=sm(d,cp(P,(.2445,-.855,-.004),(.2430,-.800,-.002),.040,.046),.020);d=np.maximum(d,P[...,1]+.808+.10*(P[...,2]+.0));return np.maximum(d,-(P[...,1]+.889))
        m=BN_.mc(f,(.17,-.90,-.09),(.32,-.79,.22),g=.0022,rough=0);_bm=[(np.asarray(m.vertices),np.asarray(m.faces),BOOT)]
        for x,z in((.222,.125),(.270,.118),(.214,.160),(.260,.155),(.230,-.035),(.258,-.035)):e=trimesh.creation.cylinder(.0075,.014,sections=16);e.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]));e=e.subdivide();_bm.append((np.asarray(e.vertices)+np.array([x,-.894,z]),np.asarray(e.faces),SOLE))
    return _bm
def boot(S,tf=None):
    for v,f,m in bootm():p=v*U;add(S,tf(p) if tf else p,f,p,m)
# ---- cameras for the roll and the strap
CAM['F']=(rot(-14,4),np.array([.250,-.740,.05])*U,150)
CAM['A']=(rot(-54,6),np.array([.262,-.842,.012])*U,400)
def rolltf(a,shift=True):
    def f(p):
        w=inv_w(p)[:,None];q=p*(1-w)+invert(p,a,plant=a*.30)*w;L=axr([0,0,1],-a*.22);c=np.array([.243,-.832,.004])*U;return (q-c)@L.T+c
    return f
ATF=(np.array([.2725,-.8195,-.0015]),np.array([.2485,-.8330,.0245]));CFL=(np.array([.2735,-.8285,-.0165]),np.array([.2640,-.8590,-.0265]))
def ligpts(a,plant):
    o=[]
    for p,q,k in((ATF[0],ATF[1],.62),(CFL[0],CFL[1],1.)):o.append((p*U,invert(q*U,a*k,plant=plant)+GAP*a))
    return o
P_LATB=dict(dr=(-.78,-.12,-.60),la=(-0.8,-0.1,-0.45),dor=(.0,.85,.55));P_LATT=dict(dr=(-.70,.42,-.58),la=(-0.75,0.55,-0.35),dor=(.35,.75,.55))
P_MT5=dict(dr=(-.45,.66,-.60),la=(-0.62,0.7,-0.3),dor=(.55,.55,.62));P_MEDB=dict(dr=(.78,-.12,-.60),la=(0.8,-0.1,-0.45),dor=(.0,.85,.55),sd='L');P_MEDT=dict(dr=(.70,.42,-.58),la=(0.75,0.55,-0.35),dor=(-.35,.75,.55),sd='L');P_NAV=dict(dr=(.45,.66,-.60),la=(0.62,0.7,-0.3),dor=(-.55,.55,.62),sd='L')
PR=dict(latb=P_LATB,latt=P_LATT,mt5=P_MT5,medb=P_MEDB,medt=P_MEDT,nav=P_NAV)
def side(k):return 'L' if k in('latb','latt','mt5') else 'M'
def pressed(k,off=0.,sw=1.,aon=14,pu=1.,sk=True,sel=None):
    cam=CAM[side(k)];S=Scene();v=swell(sw)
    if sk:add(S,v,LF,LA,9)
    hand(S,cam,SP[k],v,off,**PR[k]);return shade(cast(S,cam,aon),cam[2],pu)
def bgp(d,c=90):return np.where(d['m'][...,None],d['im'],c).astype(np.uint8)
def show(L,n=6):
    r=[np.concatenate((L[i:i+n]+[L[0]*0]*n)[:n],1) for i in range(0,len(L),n)];cv2.imwrite(D+'p.png',np.concatenate(r,0)[...,::-1])
if __name__=='__main__' and sys.argv[1]=='t2':
    show([bgp(pressed(k,aon=5)) for k in PR])
if __name__=='__main__' and sys.argv[1]=='t3':
    R=[];c=CAM['L'];V1=swell(.6)
    for f in(lambda S:sock(S,.60,V1),lambda S:sock(S,.76,V1),lambda S:sock(S,.86,V1),lambda S:brace(S,None,V1),lambda S:castw(S,V1)):S=Scene();skin(S,.6);f(S);R.append(bgp(shade(cast(S,c,5),c[2],1.)))
    c=CAM['F']
    for a in(0,20,38):S=Scene();tf=rolltf(a);sock(S,.60,None,tf,-.802);boot(S,tf);R.append(bgp(shade(cast(S,c,5),c[2])))
    c=CAM['A']
    for a in(0,14,28):
        S=Scene();bonesS(S,a,a*.5);x=bgp(shade(cast(S,c,5),c[2]))
        for (p,q),cc in zip(ligpts(a,a*.5),((255,0,0),(0,160,0))):P=[tuple(int(e) for e in proj(c,np.array(w)/U)) for w in(p,q)];cv2.line(x,*P,cc,3);print(a,np.linalg.norm(p-q)/U)
        R.append(x)
    show(R,6)

def movetf(a,pl):
    def f(p):w=inv_w(p)[:,None];return p*(1-w)+invert(p,a,plant=pl)*w
    return f
def slim(d,keep=()):
    o=dict(im=d['im'],m=d['m'])
    for k in keep:o[k]=d[k]
    return o
if __name__=='__main__' and sys.argv[1]=='bake':
    import time;t0=time.time();N=14;want=sys.argv[2:] or ['skin','bone','sock','press','brace','roll','lig'];sv=lambda n,o:(pickle.dump(o,open(D+f'a/{n}.pkl','wb')),print(n,round(time.time()-t0),flush=True))
    cL,cM,cF,cA=[CAM[k] for k in 'LMFA'];one=lambda c,pu,*fs,aon=N,keep=():(lambda S:([f(S) for f in fs],slim(shade(cast(S,c,aon),c[2],pu),keep))[1])(Scene())
    V1=swell(1.)
    if 'skin' in want:sv('skin',dict(L=[one(cL,w,lambda S:skin(S,w),keep=('nz',)) for w in np.linspace(0,1,7)],M=[one(cM,w,lambda S:skin(S,w),keep=('nz',)) for w in(0,1)]))
    if 'bone' in want:sv('bone',{k:one(CAM[k],0,bonesS,aon=20,keep=('part','z')) for k in 'LM'})
    if 'sock' in want:sv('sock',dict(on=[one(cL,1.,lambda S:skin(S,1.),lambda S:sock(S,w,V1)) for w in(.60,.67,.74,.80,.86,.91,.96,1.01)],thin=[one(cL,0,lambda S:skin(S,0),lambda S:sock(S,w)) for w in(.60,.74,.86,.96)]))
    if 'press' in want:sv('press',{k:[slim(pressed(k,o,aon=N),('part',)) for o in(1.1,.45,0,-.045)] for k in PR})
    if 'brace' in want:
        r=[]
        for i in range(10):
            q=i/10*2*np.pi;tf=movetf(7*np.cos(q)-2,13*np.sin(q)+2)
            def f(S,tf=tf):v=swell(.45);add(S,tf(v),LF,LA,9);brace(S,tf,v)
            r.append(one(cL,.75,f))
        sv('brace',dict(mv=r,cast=one(cL,.7,lambda S:skin(S,.7),lambda S:castw(S,swell(.7)))))
    if 'roll' in want:
        r=[]
        for a in np.linspace(0,46,9):
            tf=rolltf(a)
            def f(S,tf=tf):sock(S,.60,None,tf,-.802);boot(S,tf)
            S=Scene();f(S);yl=max(v[:,1].max() for v in S.V);d=slim(shade(cast(S,cF,N),cF[2]));d['low']=260+(np.array([0,-yl,0])-[0,cF[1][1],0])@cF[0].T[:,1]*-cF[2];d['ys']=int(np.flatnonzero(d['m'].any(1))[-1]);r.append(d)
        sv('roll',r)
    if 'lig' in want:
        r=[]
        for a in np.linspace(0,28,9):d=one(cA,0,lambda S:bonesS(S,a,a*.5),aon=18,keep=('part',));d['pts']=[[tuple(float(e) for e in proj(cA,w/U)) for w in pq] for pq in ligpts(a,a*.5)];r.append(d)
        sv('lig',r)
if __name__=='__main__' and sys.argv[1]=='turn':
    r=[];c0=np.array([.243,-.800,.020])*U
    for yw in np.linspace(-100,-8,16):
        c=(rot(yw,6),c0,175);S=Scene();v=swell(1.);add(S,v,LF,GA,9);q=cast(S,c,1);p=pur(q['A'][...,:3])*(q['part']==9);S=Scene();bonesS(S);b=shade(cast(S,c,16),c[2]);r.append(dict(im=b['im'],m=b['m'],part=b['part'],sm=q['m'],nz=np.where(q['m'],q['N'][...,2],1).astype(np.float16),pu=(p*255).astype(np.uint8)))
    pickle.dump(r,open(D+'a/turn.pkl','wb'))
