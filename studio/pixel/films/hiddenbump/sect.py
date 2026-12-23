"""long cut through the end of the bowel: exit (bottom), rectum, the bend, sigmoid. world 300 x 1040"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
HERE='/home/claude/px/vid/hiddenbump/'
SH=1040;Y2,X2=np.mgrid[0:SH,0:W].astype(float);BB=np.tile(B8+.5,(SH//8+1,W//8+1))[:SH,:W]
def smooth(P,k=4):
    P=np.array(P,float)
    for _ in range(k):P=np.concatenate([P[:1],np.stack([P[:-1]*.75+P[1:]*.25,P[:-1]*.25+P[1:]*.75],1).reshape(-1,2),P[-1:]])
    return P
CLN=smooth([(150,1010),(150,900),(146,800),(128,690),(112,580),(122,470),(168,400),(222,330),(214,230),(150,150),(100,60),(96,-60)])
LN=np.r_[0,np.cumsum(np.hypot(*np.diff(CLN,axis=0).T))];LT=LN[-1]
Q=np.linspace(0,LT,260);CLN=np.stack([np.interp(Q,LN,CLN[:,i]) for i in(0,1)],1)
def dist():
    """distance, arc length (px), side (+1 right of the way up)"""
    b=np.full(X2.shape,1e9);S_=np.zeros(X2.shape);sd=np.zeros(X2.shape)
    for i in range(len(CLN)-1):
        (ax,ay),(bx,by)=CLN[i],CLN[i+1];x0,x1=0,W;y0,y1=int(max(0,min(ay,by)-150)),int(min(SH,max(ay,by)+150))
        if y1<=y0:continue
        X,Y=X2[y0:y1],Y2[y0:y1];vx,vy=bx-ax,by-ay;q=np.clip(((X-ax)*vx+(Y-ay)*vy)/(vx*vx+vy*vy+1e-9),0,1);dx,dy=X-ax-vx*q,Y-ay-vy*q;d=np.hypot(dx,dy);u=d<b[y0:y1];b[y0:y1][u]=d[u];S_[y0:y1][u]=(Q[i]+q*(Q[i+1]-Q[i]))[u];sd[y0:y1][u]=np.sign(vx*dy-vy*dx)[u]
    return b,S_,sd
SA,SP,ST_=104.,0,0        # arc length where the anal canal ends
def Rad(s,sd):
    """half width of the hollow"""
    r=np.interp(s,[0,60,110,170,240,420,560,640,760,1200],[13,13,17,36,50,52,46,42,42,42]).astype(float)
    r=r-17*np.exp(-((s-268)/9.)**2)*(sd>0)-19*np.exp(-((s-372)/9.)**2)*(sd<0)-15*np.exp(-((s-470)/9.)**2)*(sd>0)
    z=np.clip((s-560)/50,0,1);q=(s-590)/62;fr=q-np.floor(q)-.5;return r-z*17*np.exp(-(fr/.16)**2)*(np.where((np.floor(q)%2)==0,1.,.55))
PS=150.;PSD=-1     # pile: arc length, side
TS=655.;TSD=-1     # bump
D,S0,SDD=pickle.load(open(HERE+'a/dist.pkl','rb')) if os.path.exists(HERE+'a/dist.pkl') else dist()
if not os.path.exists(HERE+'a/dist.pkl'):pickle.dump((D,S0,SDD),open(HERE+'a/dist.pkl','wb'))
def pt(s,off=0.):
    """arc length + sideways px -> world"""
    i=np.interp(s,Q,np.arange(len(Q)));a=CLN[int(min(i,len(Q)-2))];b=CLN[int(min(i,len(Q)-2))+1];k=i-int(min(i,len(Q)-2));p=a*(1-k)+b*k;v=(b-a)/np.linalg.norm(b-a);n=np.array([-v[1],v[0]]);return p+n*off
MU=hx('2a0810 541424 86283a b24450 d46a68 ec9484 f8bea8 ffe2d0');SUB=hx('5a2c1c 8a5030 b87c4c d8a670 eecb98 fbe8c6');MUS=hx('240608 4a0e14 741c20 9c3230 bc4c42 d87260 eea084');BACK=hx('12040a 260812 3e0f1c 5a1a28 762a34 924044 ae5c56');FAT=hx('2a1c06 503408 7a5614 a47c24 c6a040 e0c268 f2de98 fcf2ca')
VN=hx('14051e 2a0c3a 461a5c 66307e 8a4ca0 ae70c0 d0a0dc f0d6f4');RDB=hx('30040a 5c0810 8c1018 bc2028 e2403c ff7a60 ffc0a0')
OL=(20,3,10)
def world(pile=1.,bump=1.,ir=1.):
    n=noise(SH,W,2.2,3);n2=noise(SH,W,1.1,5);n3=noise(SH,W,16,7);n4=noise(SH,W,5,9);d,s,sd=D,S0,SDD;R=Rad(s,sd)
    vill=1.6*np.sin(s*.55+1.4*np.sin(s*.13))+.9*n;g=d-R-vill*.7          # <0 hollow
    # pile: bulge of the wall, cut open, full of veins
    c=pt(PS,PSD*20.);v=pt(PS+4,0)-pt(PS-4,0);v/=np.linalg.norm(v);a=(X2-c[0])*v[0]+(Y2-c[1])*v[1];b=((X2-c[0])*-v[1]+(Y2-c[1])*v[0])*PSD   # b + = outward
    pe=np.sqrt((a/46.)**2+((b-6)/27.)**2)-pile*(1+.05*np.sin(np.arctan2(b,a)*5));inP=(pe<0)&(pile>0)&(b<26)
    # bump on the wall
    R0=float(Rad(np.array(TS),np.array(TSD)));c2=pt(TS,TSD*(R0-27*bump));v2=pt(TS+4,0)-pt(TS-4,0);v2/=np.linalg.norm(v2);a2=(X2-c2[0])*v2[0]+(Y2-c2[1])*v2[1];b2=((X2-c2[0])*-v2[1]+(Y2-c2[1])*v2[0])*TSD;an=np.arctan2(b2,a2)
    lob=1+.09*np.sin(an*4+1)+ir*(.10*np.sin(an*7+2)+.07*np.sin(an*12))+.02*n;te=np.hypot(a2/(1.12+.25*ir),b2)-41*bump*lob;stalk=(np.abs(a2)<(17+14*ir)*bump+2*n)&(b2>0)&(b2<30+16*ir);inT=((te<0)|stalk)&(bump>.02)
    im=np.zeros((SH,W,3),np.uint8);mat=np.zeros((SH,W),np.uint8)
    # fat round about
    fa,_,gap=cells(SH,W,15,13,FAT,(40,22,6),seed=4,tone=-.16+.05*n3);im[:]=(fa*np.array([.58,.47,.62])).astype(np.uint8)
    li=np.clip(.5+.45*(-(X2-gf(X2,1)))*0,0,1)
    m=g<40;val=.42+.17*np.sin((g-14)*1.25+.7*n)+.06*n2+.10*np.sin(s*.10+n3);q=ramp(np.clip(val,0,.99),MUS,.8);im[m]=q[m]
    m=(g<24)&(g>=20);im[m]=ramp(np.clip(.25+.1*n2,0,.99),SUB,.7)[m]
    m=g<20;val=.62+.13*n+.10*n2-.02*(g-10)*.5;im[m]=ramp(np.clip(val,0,.99),SUB,.8)[m]
    ves=(np.abs(np.sin(s*.115+.6*n3))<.12)&(np.abs(g-14)<3.4)&(m);im[ves]=VN[4][None] if 0 else (120,56,150);ves=(np.abs(np.sin(s*.115+.8+.6*n3))<.10)&(np.abs(g-14)<2.6)&m;im[ves]=(196,44,44)
    m=g<9;cr=np.abs(np.sin(s*.62+.5*n4));val=.30+.055*g+.30*cr*np.clip((g-0)/6,0,1)+.05*n2;im[m]=ramp(np.clip(.78-.5*(1-cr)*np.clip(g/6,0,1)-.02*g+.05*n2,0,.99),MU,.8)[m]
    for e in(9,20,24,40):k=np.abs(g-e)<.75;im[k]=(im[k]*.35).astype(np.uint8)
    h=g<0;shd=np.clip((D/np.maximum(R,1)),0,1);fold=.5+.5*np.sin(s*.10*(1+0*s)+.7*n3);back=.30+.30*(1-shd**2)*0+.16*fold+.22*np.clip((X2-pt(500)[0])*0,0,1)+.035*n+.04*n2;L=np.where(sd*1.>0,.10,-.04)*shd;val=back+L*.0+.22*np.clip(1-np.abs(shd*sd*1.-.35),0,1)-.35*np.clip(shd-.72,0,1);im[h]=ramp(np.clip(val,0,.99),BACK,.85)[h];mat[h]=1
    vv=h&(np.abs(n4+.4*n)<.07);im[vv]=(im[vv]*.7).astype(np.uint8)
    # soft shadow the bodies throw on the back wall
    for q_,o in((inP,(8,12)),(inT,(8,12))):sh=np.roll(np.roll(q_,o[1],0),o[0],1)&h&~q_;im[sh]=(im[sh]*.45).astype(np.uint8)
    if pile>0:
        val=.66+.09*n+.05*n2-.0*b;im[inP]=ramp(np.clip(val-.25*np.clip((pe+.22)/.22,0,1),0,.99),hx('3c1030 6a2450 94406e b8648a d88ca6 f0b8c4 fde0e0'),.8)[inP]
        r=np.random.default_rng(6);pts=[(-27,4,8.5),(-12,-8,10.5),(6,-9,11.5),(23,-3,9),(-15,11,8),(1,9,9.5),(18,11,8.5),(-30,16,5),(32,10,5)]
        for (pa,pb,pr) in pts:
            pa,pb,pr=pa*pile,pb*pile+4,pr*pile;q=np.hypot(a-pa,(b-pb)*1.08)+.8*np.sin(np.arctan2(b-pb,a-pa)*3+pa);k=inP&(q<pr);zx=((X2-c[0])*0);l=.42+.35*(-(a-pa)*v[0]-(b-pb)*0-(Y2-(c[1]+pa*v[1]))*.6)/pr*.5-.25*np.clip(q/pr-.6,0,1)+.05*n;im[k]=ramp(np.clip(l,0,.99),VN,.8)[k];k=inP&(np.abs(q-pr)<1.);im[k]=(30,6,34)
            hx_=(c+v*pa+np.array([-v[1],v[0]])*PSD*pb);kk=np.hypot(X2-hx_[0]+pr*.35,Y2-hx_[1]+pr*.4)<max(1.2,pr*.17);im[kk&inP]=(250,226,250)
        k=(np.abs(pe)<.045)&(b<24);im[k]=OL;k=(pe<-.045)&(pe>-.12)&(b<20);im[k]=ramp(np.clip(.7+.1*n2-.010*(Y2-c[1]),0,.99),MU,.7)[k];mat[inP]=2
    if bump>.02:
        gl=np.sin(a2*.50+1.5*n4)*np.sin(b2*.46+1.3*np.sin(a2*.2)+n4);tidy=.56+.22*gl+.05*n2;wild=.42+.17*n+.12*n4+.08*n2;val=tidy*(1-ir)+(wild-.07)*ir-.012*(Y2-c2[1])-.006*(X2-c2[0]);P1=ramp(np.clip(val,0,.99),hx('4a0a14 7c1a22 ac3432 d25646 ec8464 fab692 ffe4c8'),.8);P2=ramp(np.clip(val,0,.99),hx('1c0408 3e0810 660f1c 8e1e2c b43640 d25c5a e8928a f8cfc0'),.9);P1[BB<ir]=P2[BB<ir];im[inT]=P1[inT]
        nec=inT&(ir>.5)&(n4>1.25);im[nec]=ramp(np.clip(.55+.2*n,0,.99),hx('4a3a38 7c685c a8947e ccbca0'),.8)[nec]
        k=(np.abs(te)<1.5)&(b2<18)&inT;im[k]=OL;k=(te>-4.2)&(te<-1.5)&(b2<14)&((X2-c2[0])*.6+(Y2-c2[1])<4);im[k]=(255,196,170);mat[inT]=3
    k=(np.abs(g)<.9)&~inP&~inT;im[k]=OL;k=(g>.9)&(g<2.4)&~inP&~inT&(BB<.75);im[k]=(255,206,190)
    # ring muscle at the exit
    for sx in(-1,1):
        q=((X2-(150+sx*50))/18)**2+((Y2-938)/56)**2;k=q<1;im[k]=ramp(np.clip(.5+.16*np.sin((Y2)*.55+np.abs(X2-150)*.25+n)+.05*n2-.2*q,0,.99),MUS,.8)[k];k=(q<1)&(q>.90);im[k]=OL
    o=Y2>996+3*np.sin(X2*.05);im[o]=(13,15,26);k=(Y2>992+3*np.sin(X2*.05))&~o&(g>0);im[k]=(188,110,84);k=(Y2>996+3*np.sin(X2*.05))&(Y2<998.5+3*np.sin(X2*.05));im[k]=OL;mat[o]=9
    return dict(im=im,mat=mat,tumc=c2,pilec=c)
if __name__=='__main__':
    o={}
    for n,a in(('full',(1,1,1)),('swell',(1.10,1,1)),('clean',(1,0,0))):o[n]=world(*a)
    pickle.dump(o,open(HERE+'a/sect.pkl','wb'),4);cv2.imwrite(HERE+'t/s.png',np.concatenate([o['full']['im'],o['clean']['im']],1)[...,::-1])
