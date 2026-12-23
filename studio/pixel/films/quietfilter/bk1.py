"""clinic: boy of six on a green couch, marigold wall. wide + legs close-up (with rest coordinates for the spots)"""
from byk import *
import time;t0=time.time();D_='/home/claude/px/vid/quietfilter/'
WAL,WAI,COU,PAP,CAB,FLO,FRA,PIC,TIS,TISB,KNB=range(80,91)
PAL.update({HOOD:hx('4a5070 7a82a4 a6aeca ccd2e4 e6eaf4 f6f8fc ffffff ffffff'),HTR:hx('4a0a10 861420 c02a2c e8503c fc8660 ffc4a0'),SHO:hx('08163a 0e2660 183e90 2a5cbe 4a82dc 7eaaf0 b4d0fa e0ecff'),
 WAL:hx('6a3a08 96580e c07c18 e0a02a f2be44 fad468 fee694 fff4c4'),WAI:hx('6e5a4a 98846c c2ae92 e0d2b8 f4ead6 fffaf0'),COU:hx('04140e 08281a 0e4028 165c3a 22784c 3c9a66 6cbe8c a8dcb8'),PAP:hx('7a86a0 a4b0c6 c8d2e2 e4eaf4 f8fafd ffffff'),
 CAB:hx('4a2a18 744628 9c663c c08a56 dcae7a f0d0a2 fcecd0'),FLO:hx('3a4452 566474 76879a 98aabc bccbd8 dce6ee'),FRA:hx('2a1a12 4c3020 744c30 9c6c46 c49468 e6c096'),PIC:hx('0c4a5a 14707e 2498a0 54bcbc 94dcd4 d4f4ea'),TIS:hx('5c6a90 8e9cbe bcc8de e0e8f4 f8fbff ffffff'),TISB:hx('0c4458 146c86 2294b0 50bad0 92dae6 d2f4f8'),KNB:hx('2a3040 566072 8e9aac c4ced8 f4f8fa')})
PAL[HAIR]=hx('060408 100a10 1c1218 2e1e20 46302a 644838 8c6c50')
def sitQ(ph=0.,hd=(0,10,0),lean=6,cuffarm=False):
    """ph: 0..1 swing phase of the dangling legs"""
    a=np.sin(2*np.pi*ph)*.30;b=np.sin(2*np.pi*ph+np.pi*.92)*.30
    L=A((.17,-.10,1),(.05,-1,.06+a),(.12,-.30+a*.5,1),(0,1,.30));R=A((.17,-.10,1),(.05,-1,.06+b),(.12,-.30+b*.5,1),(0,1,.30));P=mk(L,R,(.42,-.88,-.12),(.16,-.98,.06),lean,hd,curl=14)
    P['haL']=((.10,-.42,.90),(.10,.92,.40));P['haR']=((-.10,-.42,.90),(-.10,.92,.40))
    if cuffarm:P['uaL']=nrm(np.array([.62,-.72,.40]));P['laL']=nrm(np.array([.30,-.22,.95]));P['haL']=(nrm(np.array([.18,-.12,1.])),nrm(np.array([-.2,1.,.1])));P['curlL']=20
    return P
S0,I0=boyscene(sitQ(),shoe=False,rolled=.62);rt=I0['HD']['root'];kn=(I0['HD']['lowerleg01.L']+I0['HD']['lowerleg01.R'])/2;an=(I0['HD']['foot.L']+I0['HD']['foot.R'])/2
v=np.concatenate([a for a,m in zip(S0.V,S0.M) if m[0]==1]);seat=rt[1]-.80
ze=kn[2]-.62;zw=rt[2]-2.6
print('root',rt,'kn',kn,'an',an,'seat',seat)
def bx(S,x0,x1,y0,y1,z0,z1,mid,n=26,nz=0.):v,f=sbox(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),n=n,nz=nz);addw(S,v,f,mid)
def room():
    S=Scene();fl=an[1]-3.4
    # padded top, paper strip, cabinet front
    bx(S,-9.5,9.5,seat-1.05,seat,zw+.2,ze+.35,COU,12);bx(S,-1.75,1.75,seat-.98,seat+.035,zw+.25,ze+.42,PAP,14)
    bx(S,-9,9,fl+.6,seat-1.0,zw,ze-.25,COU,60)
    for x in(-6.1,0.,6.1):bx(S,x-2.85,x+2.85,fl+1.1,seat-1.45,ze-1.,ze-.12,COU,40);e=trimesh.creation.icosphere(3,.17);addw(S,np.asarray(e.vertices)+[x+(2.3 if x<=0 else -2.3),seat-2.5,ze+.02],e.faces,KNB)
    bx(S,-9,9,fl,fl+.6,zw,ze-.6,FRA,60);bx(S,-40,40,fl-2,fl,-20,30,FLO,60)
    # wall
    bx(S,-30,30,seat+3.0,seat+30,zw-1,zw,WAL,80);bx(S,-30,30,fl,seat+3.0,zw-1,zw+.10,WAI,80);bx(S,-30,30,seat+2.9,seat+3.25,zw-1,zw+.30,WAI,40)
    # framed picture (a whale), height chart
    bx(S,-6.6,-2.6,seat+5.6,seat+9.8,zw-.2,zw+.22,FRA,40);bx(S,-6.25,-2.95,seat+5.95,seat+9.45,zw-.2,zw+.30,PIC,60)
    bx(S,3.6,4.75,seat+3.4,seat+11.4,zw-.2,zw+.10,PAP,60)
    # tissue box on the couch
    b=np.array([-3.55,seat,ze-1.1]);bx(S,b[0]-.95,b[0]+.95,b[1],b[1]+.95,b[2]-.6,b[2]+.6,TISB,16)
    n=40;U,V_=np.meshgrid(np.linspace(0,2*np.pi,n),np.linspace(0,1,24),indexing='ij');r=.10+.42*V_*(1+.35*np.sin(3*U+2*V_)+.18*np.sin(7*U));P=np.stack([b[0]+r*np.cos(U)*1.1,b[1]+.92+V_*(.85+.22*np.sin(2*U+1)),b[2]+r*np.sin(U)*.6],-1);S.grid(P*[1,-1,1],np.concatenate([P,P[...,:1]*0],-1),TIS);S.grid(P[::-1]*[1,-1,1],np.concatenate([P,P[...,:1]*0],-1),TIS)
    for x,y,z,s in((-2.35,.22,.35,.28),(-4.9,.20,.2,.25)):
        e=trimesh.creation.icosphere(4);w=np.asarray(e.vertices);w=w*(1+.38*vn(w+9,2.2,3)+.22*vn(w+9,5.,5))[:,None]*s;addw(S,w+[x,seat+y,ze-1.+z],e.faces,TIS)
    return S
def shadeR(q,scale):
    pt,A_,N,ao=q['part'],q['A'],q['N'],q['ao'];x,y,z=A_[...,0],A_[...,1],A_[...,2];P=np.stack([x,y,z],-1)+60;n1=vn(P,.35,3);n2=vn(P,1.4,5);n3=vn(P,5.,6);n4=vn(P,14.,7);pid=np.where(pt<0,255,pt)
    v=light(N,ao,.03*scale*(n3+.6*n4)*.30,.04,.24,.50)+.03*n1+.03*n2+.02*n4
    k=pt==WAL;v[k]+=.12;st=k&(((x*.55)%1)<.5);v[st]+=.055;dt=k&(np.hypot(((x*.55)%.5)-.25,((y*.55+.5*(np.floor(x*1.1)%2))%1-.5))<.045);v[dt]+=.10
    k=pt==WAI;v[k]+=.06;j=k&(((x*.42)%1)<.03);v[j]-=.22
    k=pt==COU;v[k]=v[k]*.92+.02*n3[k]+.05;st=k&(y>seat-1.2)&(np.abs(y-(seat-.52))<.05)&(N[...,2]>.5);v[st]=np.clip(v[st]-.16,0,1)
    k=pt==PIC;yy=(y-seat-7.7)/1.75;xx=(x+4.6)/1.65;v[k]=(.42+.22*yy+.05*n2)[k]
    w=k&(np.hypot(xx/.62,(yy+.10)/.36)<1);v[w]=.10+.12*(yy[w]);w2=k&(np.hypot((xx+.62)/.30,(yy-.22)/.16)<1);v[w2]=.12;bl=k&(np.hypot(xx/.60,(yy+.34)/.17)<1)&w;v[bl]=.93;ey=k&(np.hypot((xx-.34),(yy+.04))<.05);v[ey]=.98
    for i in range(5):s=k&(np.hypot(xx-.15-.10*(i-2)*(1),yy-.42-.10*(2-abs(i-2)))<.06);v[s]=.98
    k=pt==PAP;tick=k&(z<zw+.4)&(x>3.5)&(((y*2.2)%1)<.16)&(x<4.0+.35*((np.floor(y*2.2)%5)==0));v[tick]=.02;cr=k&(z>zw+.4);v[cr]+=.05*np.sin(y*6+3*n1)[cr]
    k=pt==FLO;v[k]+=.05;j=k&((((x*.30)%1)<.02)|(((z*.30)%1)<.02));v[j]-=.2
    k=pt==TISB;s=k&(((x*1.6+y*1.6)%1)<.3);v[s]+=.25
    ed=edges(q['P'],q['m'],.13*scale)&~np.isin(pt,(FLO,WAL,WAI))&~(np.isin(pt,(COU,PAP))&(N[...,1]>.55));pid[ed]=OUTL;e2=edges(q['P'],q['m'],.4*scale)&np.isin(pt,(FLO,WAL,WAI));v[e2]-=.25
    return color(pid,np.clip(v,0,.99),PAL)
RM=rot(-24,9);SCW,CW=27.5,rt+np.array([.1,.15,1.5]);RL_=rot(-18,7);SCL,CL=68,np.array([kn[0]-.05,-2.15,kn[2]])
def cast_(S,sc,c,R,aon=14):setdim(300,520);return S.cast(R=R,c=(c[0],-c[1],c[2]),w=300,h=520,aon=aon,aol=2.*sc,scale=sc)
def boyw(ph,lid=0.,smile=1.,hd=(14,-3,0),cuff=False,sc=SCW,c=CW,R=RM,aon=12,leg=True):
    S,I=boyscene(sitQ(ph,hd,cuffarm=cuff),0,lid=lid,smile=smile,shoe=False,rolled=.62);setdim(300,520);q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=300,h=520,aon=aon,aol=1.0*sc,scale=sc);d=shadeK(q,sc,0,lid=lid,smile=smile)
    f=(q['part']==3)&(d['pid']==SK);w_=d['v'].astype(float);w_[f]=w_[f]*.80+58;d['v']=np.clip(w_,0,254).astype(np.uint8);a=rgbk(d,0);a['pj']=lambda p:((np.asarray(p,float)-np.array(c))@R.T*sc*[1,-1,1]+[150,260,0])
    o=dict(im=a['im'],m=a['m'],pt=a['pt']);
    if leg:o['A']=np.where((q['part']==9)[...,None],q['A'][...,:3],99).astype(np.float16)
    if cuff:h=I['HD'];o['el']=a['pj'](h['lowerarm01.L'])[:2];o['sh']=a['pj'](h['upperarm01.L'])[:2];o['cA']=q['A'][...,:3].astype(np.float16);o['cp']=(q['part']==1)
    o['hd']=a['pj'](I['HD']['head'])[:2];return o
if __name__=='__main__':
    what=sys.argv[1:]
    if what==['t']:
        o=[];q=cast_(room(),SCW,CW,RM,8);b=shadeR(q,SCW);a=boyw(.2);o.append(np.where(a['m'][...,None],a['im'],b));q=cast_(room(),SCL,CL,RL_,8);b=shadeR(q,SCL);a=boyw(.2,sc=SCL,c=CL,R=RL_);o.append(np.where(a['m'][...,None],a['im'],b));c=rt+np.array([1.2,3.4,.9]);R=rot(-14,6);sc=47;b=shadeR(cast_(room(),sc,c,R,8),sc);a=boyw(0,cuff=True,sc=sc,c=c,R=R,hd=(-14,17,0));o.append(np.where(a['m'][...,None],a['im'],b))
        cv2.imwrite(D_+'t/b1.png',cv2.resize(np.concatenate(o,1)[...,::-1].astype(np.uint8),None,fx=1.9,fy=1.9,interpolation=0));print(time.time()-t0)
    if 'wide' in what:
        r=room();o=dict(bg=shadeR(cast_(r,SCW,CW,RM,22),SCW),sw=[boyw(i/12) for i in range(12)],bl=[boyw(i/12,lid=1) for i in range(12)],ill=None);pickle.dump(o,open(D_+'a/wide.pkl','wb'));print('wide',time.time()-t0,flush=True)
        if 'legs' in what:
          o=dict(bg=shadeR(cast_(r,SCL,CL,RL_,22),SCL),sw=[boyw(i/12,sc=SCL,c=CL,R=RL_) for i in range(12)]);pickle.dump(o,open(D_+'a/legs.pkl','wb'));print('legs',time.time()-t0,flush=True)
    if 'cuff' in what:
        c=rt+np.array([1.2,3.4,.9]);R=rot(-14,6);sc=47;o=dict(bg=shadeR(cast_(room(),sc,c,R,18),sc),sw=[boyw(0,cuff=True,sc=sc,c=c,R=R,lid=l,hd=h,smile=1.-l) for l,h in((0,(10,0,0)),(1,(9,11,4)))]);pickle.dump(o,open(D_+'a/cuff.pkl','wb'));print('cuff',time.time()-t0,flush=True)
