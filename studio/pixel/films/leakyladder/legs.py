"""his left lower leg (inner side to us): shoe, sock, trouser leg, swelling, brown skin map, patch map, bandage layers, cuff, veins + bones"""
import sys;sys.path.insert(0,'/home/claude/px/vid/leakyladder');sys.path.insert(0,'/home/claude/px/vid/leakyladder/lib')
from leg0 import *
import leg0 as G0;_v=G0._v;_nm=G0._nm
D='/home/claude/px/vid/leakyladder/'
TRO,HEM,SHO,WEL,LAC,SOK,SOS,PAD,BDG,CUF_,CUS,VEI,VES=110+np.arange(13)+40
MAT={TRO:('0a0f24 141c3e 20305e 304680 4662a2 6684c0 90aad8 c0d2ee',.03,.03),HEM:('0a0f24 182448 2a3c70 3e5894 587ab8 80a0d4 b0c8ec e0ecfa',.02,.03),SHO:('12040a 2a0a14 481420 6c2230 943642 b85a5c d88e84 f4cabc',.004,.55),WEL:('4a3420 7c5c38 b08c5a dcbc88 f4e2b8 fffae8',.01,.15),LAC:('1a0a10 3c1a20 6a3a3a',.0,.2),
 SOK:('2c3c40 4c6466 789492 a8c0b8 d2e2d6 f0f6ec ffffff',.03,.02),SOS:('0a3a3c 145c5a 24867e 48b0a2 88d6c6',.03,.02),PAD:('5a5a78 8686a4 b0b2ca d4d6e4 eceef4 fafbfd ffffff',.05,.0),BDG:('062c34 0c4a52 167078 28989a 50bcb4 8adacc c4f2e4 f0fffa',.03,.03),CUF_:('140a24 2a1844 44286a 623e90 8460b2 ac8cd2 d8c4ee',.02,.08),CUS:('8a94a8 c0c8d6 eef2f8 ffffff',.0,.2),
 VEI:('0c0a30 1c1a58 303088 4a50b4 6c7ad4 98aaec ccd8fa ffffff',.004,.5),VES:('0c0a30 1c1a58 303088 4a50b4 6c7ad4 98aaec ccd8fa ffffff',.004,.5)}
for k,(p,_,_) in MAT.items():PAL[k]=hx(p)
CAMS=dict(M=(rot(62,7),np.array([.236,-.752,.040])*U,140,300,520),W=(rot(58,7),np.array([.222,-.655,.035])*U,86,300,520))
yy=lambda P:P[...,1]/U
_cx=lambda y:np.interp(y,[-.80,-.40],[.243,.188]);_cz=lambda y:np.interp(y,[-.80,-.40],[.004,.030])
# --- swelling: whole gaiter area, back to normal at the calf and the toes
def _sw():
    v=LV/U;a=.0115*np.exp(-((v[:,1]+.785)/.060)**2)+.0060*np.exp(-((v[:,1]+.845)/.035)**2)*np.clip(1-(v[:,2]-.02)/.12,0,1);return a
_S0=None
def sw(k):
    global _S0
    if _S0 is None:_S0=G0._smf(_sw(),40)
    return LV+G0._SN*(_S0*U*k*1.15)[:,None]
UL_=np.array([-.7725,.0060])           # patch centre (y,z) on the inner side, just above the ankle bone
def maps(A,m):
    p=A[...,:3].astype(float)/U;y,z=p[...,1],p[...,2];s=ss(-p[...,0],-.262,-.236)*m;n=vn(p*U+7,3.4,5);n2=vn(p*U+7,9.,6)
    br=np.exp(-((y+.772)/.052)**2-((z-.008)/.060)**2)*1.15+.22*n+.12*n2;br=np.clip(br,0,1)*s*(np.abs(y+.775)<.10)
    d=np.hypot((y-UL_[0])*.86,(z-UL_[1]))/.0118+.16*n2+.12*n;ul=np.where(s>.3,d,9)
    q=np.maximum(np.abs(y-UL_[0])/.027,np.abs(z-UL_[1]-.002)/.024);dr=np.where(s>.2,q,9);return dict(br=(br*255).astype(np.uint8),ul=ul.astype(np.float16),dr=dr.astype(np.float16))
# --- trouser leg: loft round the leg, hem at height h
def trouser(S,h,roll=True,top=-.30,flare=.0):
    n=64;th=np.linspace(0,2*np.pi,n+1);ys=np.r_[np.linspace(top,h+.0001,60)];G=[];A=[]
    for y in ys:
        r0=np.interp(y,[-.89,-.80,-.70,-.55,-.40,-.3],[.082,.066,.056,.066,.072,.076]);d=y-h
        wr=(.0045*np.exp(-d/.10)+.0016)*np.sin(d*78+2.2*np.sin(th+1)+.8*np.sin(3*th));f=.006*np.exp(-d/.03)
        G.append(np.stack([_cx(y)+(r0+f+wr)*np.sin(th),np.full(n+1,y)+.004*np.sin(2*th+1)*np.exp(-d/.05),_cz(y)-.004+(r0*1.10+f+wr)*np.cos(th)],1));A.append(np.stack([th,np.full(n+1,d),np.full(n+1,h),0*th],1))
    S.grid(np.array(G)*U*fl_,np.array(A),TRO)
    if roll:         # turned-up cuff
        o=.0055;G=[];A=[]
        for k in np.linspace(0,1,14):
            y=h-.003+.034*k;r0=np.interp(y,[-.89,-.80,-.70,-.55,-.40,-.3],[.082,.066,.056,.066,.072,.076])+.006+o*np.sin(np.pi*min(1,k*1.02))**.4+.0012*np.sin(5*th+k*3);G.append(np.stack([_cx(y)+r0*np.sin(th),np.full(n+1,y)+.004*np.sin(2*th+1),_cz(y)-.004+r0*1.10*np.cos(th)],1));A.append(np.stack([th,np.full(n+1,k),np.full(n+1,h),1+0*th],1))
        S.grid(np.array(G)*U*fl_,np.array(A),HEM)
# --- low leather shoe
_bf2=D+'a/shoe.pkl'
def _shoe():
    sm=BN_.smin;cp=BN_.cap;el=BN_.ell
    def up(P):
        d=sm(cp(P,(.2445,-.858,-.028),(.243,-.852,.055),.034,.036),el(P,(.241,-.866,.125),(.050,.033,.060)),.02);d=sm(d,el(P,(.236,-.870,.178),(.042,.027,.048)),.02);d=sm(d,cp(P,(.2445,-.850,-.006),(.2435,-.815,-.004),.041,.044),.02);d=np.maximum(d,P[...,1]+.836-.16*np.clip(P[...,2]-.012,0,.05)*0+.30*np.clip(P[...,2]-.055,0,1)*0);return np.maximum(np.maximum(d-.0085,P[...,1]+.832),-(P[...,1]+.884))
    def so(P):
        q=P.copy();q[...,1]=-.866;d=np.minimum(cp(q,(.2445,-.866,-.026),(.243,-.866,.055),.0455,.047),np.minimum(el(q,(.241,-.866,.125),(.061,.05,.070)),el(q,(.236,-.866,.180),(.053,.05,.058))));return np.maximum(np.maximum(d,P[...,1]+.880),-(P[...,1]+.899))
    return [(np.asarray(m.vertices),np.asarray(m.faces),i) for m,i in((BN_.mc(up,(.17,-.90,-.09),(.32,-.80,.25),g=.0020,rough=0),SHO),(BN_.mc(so,(.17,-.91,-.09),(.32,-.87,.25),g=.0020,rough=0),WEL))]
if not os.path.exists(_bf2):pickle.dump(_shoe(),open(_bf2,'wb'))
SHOE=pickle.load(open(_bf2,'rb'))
def shoe(S):
    for v,f,i in SHOE:add(S,v*U,f,v*U,i)
def sock2(S,base,h=-.800):
    r=np.minimum(h-_v[:,1],.99-WC);o=.03+.03*np.exp(-((r-.007)/.007)**2);G0.SOCK_=G0.SOCK;worn(S,np.minimum(r,np.maximum(_v[:,1]+.862,.90-WC)),np.maximum(o,.02),SOK,2,base)
# --- bandage: wound from the toes to below the knee. s = turns since the start
TH=np.arctan2(LV[:,2]/U-_cz(LV[:,1]/U),-(LV[:,0]/U-_cx(LV[:,1]/U)));PATH=np.clip(1.000-WC,0,9)   # .0 at the ball of the foot ; about .60 below the knee
TURN=17.;SP=PATH*TURN+TH/(2*np.pi)
SMAX=PATH.max()
def wrap(S,base,prog,off,mid,lo=-.455):
    """prog in turns"""
    r=np.minimum(np.minimum((prog-SP)/TURN,0.985-WC),_v[:,1]*-1+lo);fr=SP%1;o=off+.030*(1-fr)
    A0=G0.GA;G0.GA=np.c_[LV/U*U];worn(S,r,o,mid,1,base);G0.GA=A0
PAL[NAIL]=hx('6a3428 9c6050 c88c78 e6b8a4 f6d8c8 fff0e6')
def cuffband(S,base,puff=0.):
    y=_v[:,1];r=np.minimum(-.655-y,y+.745);worn(S,r,.07+(.10+.10*puff)*np.clip(np.minimum(-.655-y,y+.745)/.022,0,1)**.5,CUF_,14,base)
# --- veins (inner side): deep vein behind the shin bone, the long skin vein in front of the ankle bone
def path(P,n=60):P=np.array(P,float);t=np.linspace(0,1,len(P));from scipy.interpolate import CubicSpline;return CubicSpline(t,P)(np.linspace(0,1,n))
DEEP=path([(.232,-.868,.045),(.215,-.848,.006),(.2165,-.818,-.020),(.226,-.76,-.020),(.222,-.66,-.022),(.206,-.55,-.020),(.192,-.45,-.012),(.180,-.36,-.008)],90)
DEEP2=DEEP+np.array([.004,0,-.0095])*np.minimum(1,np.linspace(0,5,90))[:,None]*np.minimum(1,np.linspace(4,0,90))[:,None]
SKV=path([(.214,-.868,.085),(.2085,-.842,.045),(.2055,-.812,.026),(.2060,-.76,.024),(.190,-.66,.026),(.158,-.55,.024),(.142,-.45,.014),(.134,-.36,.010)],90)
def veins(S,k=1.):
    for P,r,i in((DEEP,.0052,VEI),(DEEP2,.0040,VEI),(SKV,.0040,VES)):S.tube(P*U*fl_,r*U*k*(1+.10*np.sin(np.arange(90)*.55)),i,k=12)
    for a,b in((26,34),(40,46),(54,60)):S.tube(path([DEEP[a],(DEEP[a]+SKV[b])/2+[-.004,-.004,0],SKV[b]],14)*U*fl_,.0020*U,VES,k=8)
def shd(q,cam,extra=0):
    s=cam[2];d=shadeT(q,s);d=shadeA(d,q,s);pt,A=q['part'],q['A'];pid=d['pid'];v=d['v'].astype(float)/255;Pw=q['P']/s
    for i,(p,bump,gl) in MAT.items():
        c=pt==i
        if not c.any():continue
        a0,a1,a2=A[...,0],A[...,1],A[...,2];n1=vn(Pw+40,2.2,3);n2=vn(Pw+40,9.,4)
        if i in(TRO,HEM):ht=.7*n1+.25*n2
        elif i in(SOK,SOS):ht=np.sin(np.arctan2(a0-2.27,a2-.05)*44)*.4
        elif i in(PAD,BDG):
            p=A[...,:3]/U;y,z=p[...,1],p[...,2];wc=-y+z*ss(-y,.70,.86);th=np.arctan2(z-_cz(y),-(p[...,0]-_cx(y)));u=(1.000-wc)*TURN+th/(2*np.pi);f=u%1;ht=(.8*vn(A[...,:3],3.,8)+.4*vn(A[...,:3],14.,9)) if i==PAD else .5*np.sin(th*70)*np.sin(u*2*np.pi*7)
        else:ht=.5*n1+.5*n2
        b=light(q['N'],q['ao'],bump*s*ht,gl,.20 if i!=SHO else .14,.55)
        if i in(PAD,BDG):
            b=b-.24*(f<.10)-.08*((f>=.10)&(f<.2))+.07*(f>.86)
            if i==BDG:b=b-.09*(np.abs(f-.55)<.05)
        if i==TRO:b=b-.05*((a0*9)%1<.12)                      # fine stripe
        if i==HEM:b=b-.18*(np.abs(a1-.86)<.05)
        if i==WEL:b=b-.12*(((a2/U*150)%1)<.18)*(a1/U>-.886)
        if i==SHO:
            y,z,x=a1/U,a2/U,a0/U;w=vn(A[...,:3],1.5,5);b=b-.16*(np.abs(z-.118-.30*(y+.86))<.0016)-.16*(np.abs(z+.012+.15*(y+.86))<.0014)-.12*(np.abs(z-.121-.30*(y+.86))<.0010)
        pid[c]=i;v[c]=np.clip(b,0,.99)[c]
        if i==CUF_:t=c&(np.abs(a1/U+.700)<.004);pid[t]=CUS
        if i==SOK:t=c&(np.abs(a1/U+.812)<.0045);pid[t]=SOS
    c=(pt>=100)&(pt<140)
    if c.any():b=light(q['N'],q['ao'],s*(.010*vn(Pw+30,5.,4)+.004*vn(Pw+30,18.,5)),.10,.20,.56);pid[c]=BONE;v[c]=np.clip(b*1.03+.02,0,.99)[c]
    e=edges(q['P'],q['m'],.07*s)&(pt>=70);pid[e]=OUTL;im=color(pid,np.clip(v,0,1),PAL);return dict(im=im,m=pid!=255,part=pt.astype(np.int16),nz=np.where(q['m'],q['N'][...,2],1).astype(np.float16),**maps(np.where((pt==9)[...,None],A[...,:3],99),pt==9))
def shot(cam,fs,aon=14):
    S=Scene();[f(S) for f in fs];c=CAMS[cam];q=S.cast(R=c[0],c=(c[1][0],-c[1][1],c[1][2]),w=c[3],h=c[4],aon=aon,aol=1.*c[2],scale=c[2]) if setdim(c[3],c[4]) is None else 0;return shd(q,c)
sk=lambda k:(lambda S:add(S,sw(k),LF,LA,9))
_in=(_v[:,1]>-.842)&(WC<.90)
skh=lambda k:(lambda S:add(S,sw(k),LF[_in[LF].all(1)],LA,9))
def bake(what,aon=14):
    import time;t0=time.time();sv=lambda n,o:(pickle.dump(o,open(D+f'a/{n}.pkl','wb')),print(n,round(time.time()-t0),flush=True))
    HS=np.linspace(-.850,-.655,7)
    if 'hem' in what:sv('hem',[shot('M',[skh(.8),lambda S:sock2(S,sw(.8)),shoe,lambda S,h=h:trouser(S,h)],aon) for h in HS])
    if 'sw' in what:sv('sw',[shot('M',[skh(k),lambda S:sock2(S,sw(k)),shoe,lambda S:trouser(S,HS[-1])],aon) for k in(0,.25,.5,.8,1.05)])
    if 'hem0' in what:sv('hem0',[shot('M',[skh(0),lambda S:sock2(S,sw(0)),shoe,lambda S,h=h:trouser(S,h)],aon) for h in HS[1:-1]])
    tr=lambda S:trouser(S,-.445,top=-.33)
    if 'wide' in what:
        o=dict(sw=[shot('W',[sk(k),tr],aon) for k in(0,.8)],nz=None);S=lambda S:(bonesS(S),veins(S));o['in']=shot('W',[S],aon);o['skin']=shot('W',[sk(.0)],2);o['skin8']=shot('W',[sk(.8)],2);sv('wide',o)
    if 'inm' in what:o=dict(b=shot('M',[lambda S:(bonesS(S),veins(S))],aon),s=shot('M',[sk(.8)],2));sv('inm',o)
    if 'cuff' in what:sv('cuff',[shot('W',[sk(.3),tr,lambda S,k=k:cuffband(S,sw(.3),k)],aon) for k in(0,.5,1)])
    if 'wrap' in what:
        T=np.linspace(1.2,11.6,9);sv('wrap',dict(p=[shot('W',[sk(.6),tr,lambda S,t=t:wrap(S,sw(.6),t,.05,PAD)],aon) for t in T],b=[shot('W',[sk(.5),tr,lambda S:wrap(S,sw(.5),99,.05,PAD),lambda S,t=t:wrap(S,sw(.5),t,.10,BDG,-.462)],aon) for t in T]))
def prj(cam,P):
    R,c,s,w,h=CAMS[cam];q=(np.asarray(P,float)*U-c)@R.T*s;return np.stack([q[...,0]+w/2,h/2-q[...,1]],-1)
if __name__=='__main__':
    if sys.argv[1]=='test':
        x=[shot('M',[skh(.8),lambda S:sock2(S,sw(.8)),shoe,lambda S:trouser(S,-.655)],4),shot('M',[skh(0),lambda S:sock2(S,sw(0)),shoe,lambda S:trouser(S,-.868)],4),shot('W',[lambda S:(bonesS(S),veins(S))],4),shot('W',[sk(.6),lambda S:trouser(S,-.445,top=-.33),lambda S:wrap(S,sw(.6),6,.05,PAD)],4),shot('W',[sk(.5),lambda S:trouser(S,-.445,top=-.33),lambda S:wrap(S,sw(.5),99,.05,PAD),lambda S:wrap(S,sw(.5),7,.10,BDG,-.462)],4),shot('W',[sk(.3),lambda S:trouser(S,-.445,top=-.33),lambda S:cuffband(S,sw(.3),1)],4)]
        r=[]
        for d in x:
            a=bgp(d,120);k=(d['br']>90)&(d['br']<255*2);a[k]=(a[k]*.7).astype(np.uint8);a[d['ul']<1]=(250,200,180);a[(d['dr']<1)&(d['dr']>.9)]=(255,255,255);r.append(a)
        cv2.imwrite(D+'t/p.png',np.concatenate(r,1)[...,::-1])
        print('path max',SMAX,SP.max(),'len')
    else:bake(sys.argv[2:],int(sys.argv[1]))
