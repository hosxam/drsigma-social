"""the clotting crew: grown men in overalls and helmets, passing a bucket from their right to their left, each turned to face the hole"""
from b_floor import *
boy.scb=lambda b,l=1,r=1:np.eye(3)*(1.10 if b=='head' or b in tod.HEADB else 1.)
import boy as _b
HELM=75;PAL[HELM]=hx('4a2a06 885208 c88a12 f2bc26 ffdc5a ffee9c fffbe0')
KS=.345                                    # crew size in floor units
TH=np.radians([184,153,122,90,58,27,-4]);RX,RZ=4.55,6.1
SPOT=[np.array([HO[0]+RX*np.cos(a),0,HO[2]+.2-RZ*np.sin(a)]) for a in TH]
def hands(s,idle=0.):
    """target of both hands in the body frame (unit: engine units, chest height) ; s -1 right .. 1 left"""
    return np.array([s*2.75,1.55-.55*(1-s*s)-idle*.55,2.45-1.05*s*s-idle*.7])
def ik(sh,tg,L1,L2,pole):
    d=tg-sh;D=min(np.linalg.norm(d),(L1+L2)*.995);u=nrm(d);a=(L1*L1-L2*L2+D*D)/(2*D);h=np.sqrt(max(0,L1*L1-a*a));p=nrm(np.array(pole,float)-u*(np.array(pole,float)@u));el=sh+u*a+p*h;return nrm(el-sh),nrm(sh+u*D-el)
def crewpose(s,idle=0.):
    P=dict(STAND);P['ulL']=(.11,-1,.05);P['ulR']=(-.11,-1,.05);P['llL']=(.10,-1,-.06);P['llR']=(-.10,-1,-.06);tw=s*34;P['spine']=(6+4*(1-abs(s)),tw,0);P['head']=(s*30,-12,0)
    V,I=boy.pose(P,SC=SCB());HD=I['HD'];h=hands(s,idle)+np.array([0,0,0]);
    for sd,x in(('L',1),('R',-1)):
        sh=HD['upperarm01.'+sd];el=HD['lowerarm01.'+sd];wr=HD['wrist.'+sd];g_=h+np.array([x*.30,.25,0]);a,b=ik(sh,g_,np.linalg.norm(el-sh),np.linalg.norm(wr-el),(x*.8,-1,-.3));P['ua'+sd]=a;P['la'+sd]=b;P['ha'+sd]=(nrm(b*.6+np.array([0,-.5,.2])),nrm(np.array([x*.9,.3,.1])));P['curl'+sd]=52
    return P,h
def helmet(S,I,M,T):
    Rh=I['RW']['head'];hh=I['HD']['head'];hp=BN['head'][0];e=trimesh.creation.icosphere(4);v=np.asarray(e.vertices).copy();f=e.faces;k=(v[f][:,:,1]>-.05).all(1);rg=1+.05*np.exp(-(v[:,0]/.13)**2);w=v*np.array([1.12,1.14,1.46])*rg[:,None]+np.array([0,7.64,.10])
    X=lambda q:((((q-hp)@Rh.T)*tod.HSC*1.0+hh)@M.T+T)*np.array([1,-1,1]);S.add(X(w),f[k],np.c_[v,np.zeros(len(v))],14);b,fb=sbox((0,7.62,.20),(1.18,.07,1.50),n=2.2);S.add(X(b),fb,np.c_[b,np.ones(len(b))],14)
SEQ=[(-1.,0),(-.6,0),(-.2,0),(.2,0),(.6,0),(1.,0),(0,1),(-.6,.5),(.6,.5)]      # 0-5 carry, 6 idle, 7 reach out, 8 let go
def person(j,s,idle,w=150,h=176):
    P,hp=crewpose(s,idle);S,I=kid(P);k=[i for i,m in enumerate(S.M) if m[0]!=6];keep=S.M;S.M=[np.where(m==6,99,m) for m in S.M];fy=I['V'][np.unique(boy.F_LEG)][:,1].min();return P,hp,S,I,fy
def castp(S,I,hp,fy,yaw,w=150,h=176):
    # turn the man about his own vertical axis, then look with the floor camera
    Ry=axr([0,1,0],yaw);c0=np.array([0,fy,0]);SS=Scene();SS.V=[((v*[1,-1,1]-c0)@Ry.T*KS)*[1,-1,1] for v in S.V];SS.F=S.F;SS.A=S.A;SS.M=S.M;setdim(w,h);cy=2.35;q=SS.cast(R=RF,c=(0,-cy,0),w=w,h=h,aon=12,aol=30,scale=SC,sel=[1,2,3,4,5,7,9,14])
    d=shadeB(q,SC*KS);pt=q['part'];pid=d['pid'];v=d['v'].astype(float)/255;b=light(q['N'],q['ao'],None,.35,.2,.56);k=pt==14;pid[k]=HELM;v[k]=b[k]
    sh=(pt==9);pid[sh]=BND;v[sh]=(b*.55)[sh]                                   # boots
    e=edges(q['P'],q['m'],.05*SC)&k;pid[e]=OUTL;o=ringm(q['m']);pid[o]=OUTL;v=np.clip(v,0,.99)
    R=RF;pj=lambda p:((((np.asarray(p,float)-c0)@Ry.T*KS)-[0,cy,0])@R.T*SC*[1,-1,1]+[w/2,h/2,0]);hd=pj(hp+[0,-.55,0]);ft=((-np.array([0,cy,0]))@R.T*SC*[1,-1,1]+[w/2,h/2,0]);ch=pj(I['HD']['spine01']+[0,-.6,.9])
    return dict(pid=pid.astype(np.uint8),v=(v*255).astype(np.uint8),m=(pid!=255),hand=hd,foot=ft,chest=ch)
def ringm(m):return (cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m
PC_=[('0a2c30 145054 1f7c78 34a898 6cd0b4 b4ecd2 e8fcf0',0),('1c0e40 361c70 5834a4 8258d0 b08cee d8c4fc f6f0ff',1),('4a1206 842408 c04410 ec6e24 ffa050 ffcc92 fff0dc',2),('4a2a04 8a5406 cc8a0c f6bc20 ffde5c fff2a8 fffce4',0),('0a1c4c 163684 2a5ec0 4a8cec 84b8fc c0dcff f0f8ff',2),('3c0826 701048 aa1e6c dc4494 f67ebc fcb8da fff0f8',1),('10300e 1e5418 348428 5cb43c 96d866 ccf2a4 f2fee0',0)]
SKT=['3e1814 662c1e 90472c b4663f cf8656 e4a576 f3c49a fcdfbe fff0da','220e0c 40201a 623426 844c34 a46a48 c08a62 d8aa82 ecccaa fbead4','4a1c18 7a3426 a85440 cc7656 e4966e f2b48c fccfa8 ffe4c6 fff4e2']
def paint(d,j):
    P=dict(PAL);P[HOOD]=hx(PC_[j][0]);P[SHO]=hx('0e1020 1c2038 303654 4c5476 7680a0 a8b0c8 dce0ee');P[HTR]=hx('8a8478 bab4a4 e0dac8 f6f2e4 ffffff');P[SK]=hx(SKT[PC_[j][1]]);P[BND]=hx('0c0a14 1c1828 322c44 504866 7a7090 a8a0b8');return dict(im=color(d['pid'],d['v']/255.,P),m=d['m'],hand=np.array(d['hand'])[:2],foot=np.array(d['foot'])[:2],chest=np.array(d['chest'])[:2])
def allcrew(seq,spots=range(7)):
    B=[person(0,s,i) for s,i in seq];o=[[None]*len(seq) for _ in range(7)]
    for j in spots:
        p=SPOT[j];f=nrm((HO-p)*[1,0,1]+[0,0,2.2]);yaw=np.degrees(np.arctan2(f[0],f[2]))
        for n,(P,hp,S,I,fy) in enumerate(B):
            helmet(S,I,np.eye(3),np.zeros(3)) if not hasattr(S,'hm') else 0;S.hm=1;o[j][n]=paint(castp(S,I,hp,fy,yaw),j)
        print('spot',j,round(yaw),time.time()-T0,flush=True)
    return o
if __name__=='__main__':
    FLR=pickle.load(open('a/floor.pkl','rb'))
    if sys.argv[1:]==['test']:
        n=2;o=allcrew([SEQ[0],SEQ[3],SEQ[6]]);r=[]
        for n in range(3):
            im=np.where(FLR['m'][...,None],FLR['im'],(60,10,26)).astype(np.uint8)
            for j in sorted(range(7),key=lambda j:SPOT[j][2]):
                d=o[j][n];p=pw(SPOT[j]+[0,GYf(SPOT[j][0])+.25,0]);x,y=int(p[0]-d['foot'][0]),int(p[1]-d['foot'][1]);h,w=d['m'].shape;x0,y0,x1,y1=max(0,x),max(0,y),min(300,x+w),min(520,y+h);m=d['m'][y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][m]=d['im'][y0-y:y1-y,x0-x:x1-x][m];cv2.circle(im,(int(x+d['hand'][0]),int(y+d['hand'][1])),2,(255,240,0),-1)
            r.append(im)
        cv2.imwrite('w/t7.png',cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:pickle.dump(allcrew(SEQ),open('a/crew.pkl','wb'));print('crew done',time.time()-T0)
