import sys;sys.path[:0]=['/home/claude/px/vid/rentpaid','/home/claude/px']
from world import *
def monitor():
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n));VI=hx('120816 22102a 361a42 4c285a 643a72 7e508a 966aa0 b08ab8 c8aace e0cce4 f6eef8')
    A(BX(-3,3,-2,3,-.75,-.7),VI,'wall','wall');A(cat(BX(-3,3,-.36,-.30,-.70,-.66),),K['cream'],'x','dado')
    A(BX(-3,3,-2,-.36,-.70,-.68),K['rust'],'wall','low')
    A(cat(rbox(-.42,.42,-.335,-.30,-.42,.16,.012,2)),K['steel'],'gloss','shelf')
    A(rbox(-.335,.335,-.285,.275,-.28,.0,.035,4),K['white'],'gloss','case');A(rbox(-.300,.300,-.215,.245,-.02,.010,.014,3),K['dark'],'gloss','bez');A(BX(-.282,.282,-.198,.228,.010,.012),K['dark'],'x','scr')
    A(cat(rbox(-.20,-.16,.26,.35,-.17,-.12,.012,2),rbox(.16,.20,.26,.35,-.17,-.12,.012,2),rbox(-.20,.20,.33,.365,-.175,-.115,.014,3)),K['steel'],'gloss','grip')
    A(cat(*[cyl((-.22+i*.075,-.25,-.0),(-.22+i*.075,-.25,.012),.017) for i in range(4)]),K['steel'],'gloss','knob');A(cyl((.24,-.25,0),(.24,-.25,.018),.024),K['red'],'gloss','rknob')
    A(cat(*[rbox(a,a+.05,-.31,-.28,-.2,-.05,.008,2) for a in(-.28,.23)]),K['dark'],'x','feet')
    A(cat(rbox(-3,3,-.60,-.55,.22,.27,.02,3),rbox(-3,3,-.80,-.76,.22,.27,.02,3),*[cyl((x,-.8,.245),(x,-.57,.245),.012) for x in np.arange(-1.2,1.3,.2)]),K['steel'],'gloss','rail')
    A(grid(lambda u,v:(lp(-1.2,1.2,u),-.80+.05*np.sin(u*11+v*3)*np.sin(v*7+u*4)+.02*np.sin(u*31-v*12)+.05*v,lp(.24,1.4,v)),120,90),K['ice'],'cloth','sheet')
    return P
def M_():
    cam=cam_(-5,9,352,(.0,-.03,0));d=render(monitor(),cam,aon=16,aol=.25,edge=.012,pls=[((-1.0,1.0,1.1),1.5,.15),((0,.02,.45),.42,.25)]);L=lay(d,(.46,.46,.70),(WARM,(.45,1.25,.80)),(1.15,1.0));L['pt']=[tuple(float(a) for a in proj(cam,np.array(q))[:2]) for q in((-.282,.228,.012),(.282,.228,.012),(.282,-.198,.012),(-.282,-.198,.012))];print(L['pt'])
    pickle.dump(L,open(OUT+'mon.pkl','wb'));return np.clip(L['n']+L['L'][0].astype(int)+L['L'][1],0,255).astype(np.uint8)
# ------------------------------------------------ paint helpers
sys.path.insert(0,'/home/claude/px')
from kit import noise,ramp,X_,Y_,polyd,bez
BT=np.tile(B8,(66,38))[:520,:300]
def rmp(v,p,b=.8):p=hx(p) if isinstance(p,str) else p;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+BT[:v.shape[0],:v.shape[1]]*b),0,len(p)-1).astype(int)]
def ring(k):
    """one small artery seen end-on. k 0 open .. 1 clamped"""
    cx,cy=150,250;dx,dy=X_-cx,Y_-cy;r=np.hypot(dx,dy*.96);th=np.arctan2(dy,dx);R0=lp(84,26,k);wv=lp(1.5,6.5,k);rl=R0+wv*np.sin(th*11+.4)+.5*wv*np.sin(th*17+1)
    A0=128.**2-84**2;ro=np.sqrt(R0**2+A0);q=(r**2-rl**2)/A0;n=noise(520,300,3,4);n2=noise(520,300,1.2,5);n3=noise(520,300,18,6)
    sh=-.10*(dx*.6+dy*.75)/np.maximum(r,1)            # light from upper left on the far wall
    im=rmp(.36+.10*n+.10*n3+.05*n2-.10*np.clip((r-ro)/200,0,1),'0c1026 16183c 24265a 363a7a 4e549a 6e78b8 98a4d4')
    v=polyd;b=.5+.5*np.sin(r*.22+n3*3+th*2);k_=(r>ro)&(b>.80);im[k_]=rmp(.5+.2*n,'3a3468 5c5490 8a80b8 b8b0dc')[k_]
    ad=(q>.90)&(q<1.12);im[ad]=rmp(.50+.18*np.sin(th*40+r*.4+n*2)+.1*n2+sh,'3a1a24 6a3a3a 9a6450 c49470 e6c49c')[ad]
    # muscle: spindle cells wound round and round, three to four layers
    L=5;u=np.clip(q,0,.899)/.9*L;j=np.floor(u);f=u-j;m=9;ph=th/(2*np.pi)*m+j*.5+.25*np.sin(j*7);c=ph-np.floor(ph);bw=.5*(1-np.abs(2*c-1)**2.2)+.02;d=np.abs(f-.5);mus=(q>=.05)&(q<=.90);cell=mus&(d<bw)
    vv=.56+.26*(1-(d/np.maximum(bw,.05))**2)+.10*np.sin(th*150+r*.1)*.6+.07*n2+sh*2.1+.10*k
    im[mus]=rmp(.12+.05*n,'22040e 3c0a18 5a1424')[mus];im[cell]=rmp(np.clip(vv-.12,0,.99),'4a0c1a 7a1a28 a62e34 c94e44 e27860 f2a688 fdd4b8')[cell]
    nu=cell&(np.abs(c-.5)<.085)&(d<.20);im[nu]=rmp(.45+.3*(.2-d)/.2+.1*n2,'2a1040 4a2468 6e4090 9a6cb8')[nu]
    e=mus&(np.abs(d-bw)<.05);im[e]=(40,6,16)
    el=(q>=-.0)&(q<.05);im[el]=rmp(.62+.2*np.sin(th*60)+sh*2,'8a5a2a c48c40 ecc46a fff0b0')[el]
    en=(r<rl)&(r>rl-7);g=np.abs(((th*11/(2*np.pi)*1.0)%1)-.5);im[en]=rmp(.55+.35*(r-rl+7)/7*0+.2*np.cos(g*6)+sh*2,'6a2438 a04458 d4748a f4b0b4')[en];nn=en&(g<.10);im[nn]=(92,40,110)
    lu=r<=rl-7;im[lu]=rmp(.62-.50*np.clip(1-r/np.maximum(rl,1),0,1)+.05*n,'14020a 24040e 3a0814 560e1c 781a26')[lu];im[(np.abs(r-rl+7)<1.1)]=(30,4,14)
    return im.astype(np.uint8),lu
def ulcer():
    """stomach wall in section: a crater that has reached a small artery"""
    X,Y=X_,Y_;n=noise(520,300,2.2,4);n2=noise(520,300,1.1,5);n3=noise(520,300,16,6);sf=168+3*np.sin(X*.11)+1.5*np.sin(X*.31);d=np.abs(X-150);cr=np.clip(1-(d/60)**2.6,0,1);rim=-15*np.exp(-((d-72)/14)**2);sf2=sf+rim+cr*112
    D=Y-sf;im=np.zeros((520,300,3))
    # cavity with folds of the far wall
    v=.34+.17*np.sin(Y*.115+1.6*np.sin(X*.021+1)+.9*n3)+.06*n;im[:]=rmp(v-.10*(Y<60),'14060c 2a0c14 44161c 642626 86382e a65440 c4785a')
    t=Y>=sf2
    # layers
    gl=np.sin(X*.62+1.2*np.sin(Y*.05)+.5*n3);mu=t&(D<62);im[mu]=rmp(.52+.24*gl+.10*n+.05*n2-.0022*D,'4a1030 7a2048 a83a5c cc5e70 e88c88 f8bca8 ffe4d0')[mu];pit=mu&(gl<-.86);im[pit]=(58,12,40);nu=mu&(gl>.2)&(np.sin(Y*.9+np.floor(X*.62/6.283)*2)>.72);im[nu]=(104,34,104)
    mm=t&(D>=62)&(D<74);im[mm]=rmp(.45+.25*np.sin(X*.25+Y*1.4+n*2)+.1*n2,'3a0a18 6a1a26 9a3034 c4544a e68a70')[mm]
    sm=t&(D>=74)&(D<196);w=np.sin((Y+7*np.sin(X*.045+n3)+4*n)*.55);im[sm]=rmp(.60+.17*w+.08*n+.05*n2-.0009*(D-74),'6a4030 946046 bc8860 dcb488 f2d8b0 fff2d6')[sm]
    ms=t&(D>=196);w=np.sin((Y+5*np.sin(X*.05)+3*n3)*.42);im[ms]=rmp(.46+.22*w+.08*np.sin(X*.35+Y*.1)+.07*n2-.0006*(D-196),'2a0610 540e1c 821c28 ae3434 d2584a ee8c70')[ms];im[t&(np.abs(D-196)<1.3)]=(60,14,20)
    # small vessels of the submucosa
    for cx,cy,r,p in((34,300,9,'0c1840 1e3a7a 3f66b0 86a8e0'),(58,322,6,'4a0a14 8c1a22 cc3c34 f08a6a'),(262,296,8,'4a0a14 8c1a22 cc3c34 f08a6a'),(240,326,10,'0c1840 1e3a7a 3f66b0 86a8e0')):
        q=np.hypot(X-cx,Y-cy);im[q<r+2]=(60,24,28);k=q<r;im[k]=rmp(.75-.5*np.hypot(X-cx+r*.4,Y-cy+r*.4)/r/1.4,p)[k]
    # the artery under the crater, its roof gone in the middle
    yc=316+4*np.sin(X*.03);q=Y-yc;R=27;hole=(d<15+1.5*np.sin(Y*.5))&(q<0)&(q>-60);wa=(np.abs(q)<R+13)&~hole;sh=-.10*q/R
    im[wa]=rmp(.50+.18*np.sin(X*.42+np.sign(q)*np.abs(q)*.5+n)+.08*n2+sh,'4a0c18 7e1c26 b03830 d6604c f09a78 fcd0ac')[wa]
    il=(np.abs(np.abs(q)-R-1)<1.7)&~hole;im[il]=rmp(.7+.2*np.sin(X*.8),'a06a30 e0b058 fff0b0')[il];oe=(np.abs(np.abs(q)-R-13)<1.2)&~hole;im[oe]=(48,8,20)
    lu=(np.abs(q)<R)|(hole&(q<=0)&(Y>sf2-1));im[lu]=rmp(.42-.010*np.abs(q)*0+.06*n+.10*(-q/R),'1c040c 340812 520e1a 741a22')[lu]
    for s in(-1,1):k=(np.abs((X-150)*s-15)<2.2)&(q<-R+2)&(q>-R-14);im[k]=(255,214,168)
    # crater coat: pale fibrin, then an inflamed band
    from scipy.ndimage import distance_transform_edt as edt
    di=edt(t);band=t&(d<78)&(cr>0)&~hole;k=band&(di<13);im[k]=np.clip(im[k]*np.array([.95,.45,.45])+np.array([40,0,4]),0,255);k=band&(di<6+1.5*n);im[k]=rmp(.62+.16*n2+.1*n,'8a5a30 c49a58 ecd08c fff4cc')[k];k=t&(di<1.6)&~hole;im[k]=(44,8,22)
    return im.astype(np.uint8),lu,~t
def tissue():
    """a capillary and the cells that live off it: (well fed, starving, masks)"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(12);S=np.array([(64,196),(178,188),(270,226),(20,300),(118,290),(216,318),(62,392),(168,404),(284,408),(110,488),(226,492),(6,470),(-20,210),(320,320)],float);n=noise(520,300,3,4);n2=noise(520,300,1.2,5);n3=noise(520,300,14,7)
    wx,wy=X_+3.5*noise(520,300,9,8),Y_+3.5*noise(520,300,9,9);D_,I_=cKDTree(S).query(np.stack([wx,wy],-1),k=2);g=D_[...,1]-D_[...,0];yb=126+3*np.sin(X_*.05);cel=(g>9)&(Y_>yb+17+0*g);out={}
    ed=np.minimum((g-9)/26,(Y_-yb-17)/16);sx,sy=S[I_[...,0],0],S[I_[...,0],1];lg=-((X_-sx)*.6+(Y_-sy)*.8)/70
    for nm,pal,bg,mt,nu in(('fed','0e3a3a 145450 1e7264 319478 55b48c 8ad2a6 c8f0cc','06141c 0c2430 163846','6a1e08 b8481a f08a34 ffd27a','2a1650 4a2c86 7650b8 aa8ae0'),('dim','10141e 181e2a 222c38 303c48 40505a 566870 748890','05080e 0a0f18 121a24','1c1a20 34303a 4e4a54 6e6a74','100e1c 1e1a32 302a4a 4a4468')):
        im=rmp(.4+.12*n,bg).astype(float);im[cel]=rmp(.44+.22*np.clip(ed,0,1)**.6*0+.20*lg+.07*n+.05*n2+.16*(ed<.18),pal)[cel];im[(g<=9)&(g>7.2)&(Y_>yb+17)]=(8,10,20);out[nm]=[im,mt,nu]
    mito=np.zeros((520,300),bool);R=np.random.default_rng(5);mc=[]
    for i,(a,b) in enumerate(S):
        for _ in range(60):
            q=R.uniform(0,6.28);rr=R.uniform(27,46);x,y=a+rr*np.cos(q),b+rr*np.sin(q)*.95
            if not(8<x<292 and 160<y<510) or not cel[int(y),int(x)] or ed[int(y),int(x)]<.35 or any(np.hypot(x-c[0],y-c[1])<19 for c in mc) :continue
            mc.append((x,y,R.uniform(0,3.14),i))
            if sum(c[3]==i for c in mc)>=6:break
    for nm in out:
        im,mt,nu=out[nm]
        for a,b in S:
            q=np.hypot(X_-a,(Y_-b)*1.08);k=q<20;im[k]=rmp(.62-.40*np.hypot(X_-a+7,Y_-b+7)/26+.10*n,nu)[k];im[(np.abs(q-20)<1.1)]=(12,6,24);q=np.hypot(X_-a-4,Y_-b-3);im[q<5]=hx(nu)[0]
        for x,y,q,_ in mc:
            u=(X_-x)*np.cos(q)+(Y_-y)*np.sin(q);w=-(X_-x)*np.sin(q)+(Y_-y)*np.cos(q);e=np.hypot(np.maximum(np.abs(u)-6,0),w);k=e<6.4;im[k]=(20,8,14);k=e<5.2;im[k]=rmp(.62-.09*w+.24*np.sign(np.sin(u*1.25+.6*np.sin(w)))*(np.abs(w)<3.4),mt)[k]
        # capillary on top, one cell thick
        q=Y_-yb+44;wa=(np.abs(q)<56)&(np.abs(q)>42);bump=9*np.exp(-(((X_-80)/20)**2))+9*np.exp(-(((X_-232)/20)**2));wa=(q<44+9+bump)&(q>44)|(q>-44-9-8*np.exp(-(((X_-150)/20)**2)))&(q<-44)
        lum=np.abs(q)<=44;im[lum]=rmp(.45+.08*n-.006*np.abs(q)*0+.12*(-q/44),'1e0812 340c1a 4e1424 6a2030')[lum];im[wa]=rmp(.52+.10*n-.010*q*0+.1*lg*0+.08*n2,'5a1c34 8c3a50 bc6070 e49496 fcc8bc' if nm=='fed' else '34202e 523646 745462 987a84 bca4a8')[wa]
        for x,s in((80,1),(232,1),(150,-1)):
            yy=(yb-44+s*50.5+ (3 if s>0 else -2));e=np.hypot((X_-x)/15,(Y_-yy)/4.6);im[e<1.15]=(20,6,20);k=e<1;im[k]=rmp(.7-.3*e,nu)[k]
        o=np.abs(np.abs(q)-44)<1.2;im[o]=(24,4,14);top=q<-53-8*np.exp(-(((X_-150)/20)**2));im[top]=rmp(.4+.12*n,'06141c 0c2430 163846' if nm=='fed' else '05080e 0a0f18 121a24')[top]
        im[(np.abs(q-53-bump)<1.2)]=(14,6,16);out[nm]=im.clip(0,255).astype(np.uint8)
    return out['fed'],out['dim'],cel,[(x,y) for x,y,_,_ in mc]
def hands():
    V='/home/claude/px/vid/';lum=lambda a:a@np.array([.3,.59,.11])
    MU=hx('2a1604 4a2808 70400e 965e18 ba7e24 d69c36 ecb850 f8d27c fce6ac fff6d8');TE=hx('061a26 0c2e40 14465c 1f617a 307f98 4a9cb2 70b8c8 9cd2dc c8e8ec f0fafa')
    def sleeve(a,k,p):l=np.clip(lum(a.astype(float))/205,0,.99);bb=np.tile(B8,(a.shape[0]//8+1,a.shape[1]//8+1))[:a.shape[0],:a.shape[1]];o=a.copy();o[k]=p[np.clip(np.floor(l*10+bb*.6),0,9).astype(int)][k];o[k&(l<.10)]=(20,8,6);return o
    d=pickle.load(open(V+'softscream/a/hand.pkl','rb'));a,m=d['im'],d['m'];h=a.astype(int);k=m&(h[...,2]>h[...,0]+4)&(X_g(a)>np.nonzero(m)[1].min()+130);A=sleeve(a,k,MU);sk=m&~k
    e=pickle.load(open(V+'deadtenants/a/hands.pkl','rb'))['open'];b,n=e['im'],e['m'];Y=np.mgrid[0:b.shape[0],0:b.shape[1]][0];h=b.astype(int);k2=n&(Y>365);sk2=n&~k2
    out=dict(arm=(A,m,sk),open=(sleeve(b,k2,MU),n,sk2),opent=(sleeve(b,k2,TE),n,sk2));return out
def X_g(a):return np.mgrid[0:a.shape[0],0:a.shape[1]][1]
def cold(a,sk,k,warm=0):
    """skin goes grey and slightly blue"""
    l=a.astype(float)@np.array([.3,.59,.11]);g=l[...,None]*np.array([.80,.86,.96])+np.array([4,8,16]);o=a.astype(float)
    if warm:g=l[...,None]*np.array([1.16,.80,.76])+np.array([34,4,6])
    o[sk]=(o*(1-k)+g*k)[sk];return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__':
    only=sys.argv[1:] or['mon','ring','ulcer','tissue','hands'];P_v=[]
    if 'mon' in only:P_v.append(M_())
    if 'ring' in only:R=[ring(k) for k in np.linspace(0,1,8)];pickle.dump(R,open(OUT+'ring.pkl','wb'));P_v+=[R[0][0],R[7][0]]
    if 'ulcer' in only:u=ulcer();pickle.dump(u,open(OUT+'ulcer.pkl','wb'));P_v.append(u[0])
    if 'tissue' in only:u=tissue();pickle.dump(u,open(OUT+'tissue.pkl','wb'));P_v+=[u[0],u[1]]
    if 'hands' in only:
        h=hands();pickle.dump(h,open(OUT+'hands.pkl','wb'))
        for q in(cold(h['open'][0],h['open'][2],.85),cold(h['opent'][0],h['opent'][2],.7,1),cold(h['arm'][0],h['arm'][2],.85)):q=q.copy();q=np.pad(q,((0,520-q.shape[0]),(0,0),(0,0)));P_v.append(q)
    cv2.imwrite(OUT+'../t/b2.png',np.concatenate(P_v,1)[...,::-1])
