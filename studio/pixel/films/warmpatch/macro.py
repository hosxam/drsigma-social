"""the clear window of the eye as a cut block: glassy curved surface, layered wall, crater. Lid + gauze slide over it."""
from kit import *
A_='/home/claude/px/vid/warmpatch/a/'
HB_,WB=600,300;AX,AY=150,330;K_=.0014;CP,SP=.80,.60;NS=11
YY,XX=np.mgrid[0:HB_,0:WB].astype(float);BB=np.tile(B8+.5,(HB_//8+1,WB//8+1))[:HB_,:WB]
drop=lambda x:K_*(np.asarray(x,float)-AX)**2*CP          # screen rows the cut edge lies below the apex
EPI=hx('1c1040 33205e 50337e 71509c 9270b6 b092cb cbb4dd e2d2ec f4eaf8 ffffff')
STR=hx('08222e 0e3a48 165563 22737f 38919a 5caeb2 88c8c8 b2dedb d8f0ec f6fdfb')
CRE=hx('4e4450 7e6e70 a89688 cdbc9e e6d8b4 f6eed0 fffbea ffffff')
AQ=hx('04101e 071c30 0c2c46 143f5e 1e5676 2e6f8e');TOPP=hx('241a4c 3a2e6c 56488e 7568aa 928cc4 a6b0da b8d0ea d0e6f4 eaf7fc ffffff')
def crater(x,z,k):
    """depth of the hole at stage 0..1"""
    R=20+26*k;d=12+92*k;r=np.sqrt((x-AX)**2+(z*1.0)**2);a=np.arctan2(z,x-AX+1e-6);r=r*(1+.07*np.sin(a*3+1)+.05*np.sin(a*7+k*2));q=np.clip(1-(r/R)**2.6,0,1);return d*q**.62,r/R
def cells(D,x,rows,seed):
    """layered brick cells. returns (row, local edge distance, nucleus, id-random)"""
    e=np.full(D.shape,9.);nu=np.zeros(D.shape);rn=np.zeros(D.shape);r=np.random.default_rng(seed);h0=0
    for h,w in rows:
        n=int(WB/w)+4;c=np.sort((np.arange(n)-1)*w+r.uniform(0,w)+r.uniform(-.22,.22,n)*w);m=(D>=h0)&(D<h0+h);i=np.clip(np.searchsorted(c,x[m]),1,n-1);a,b=c[i-1],c[i];u=(x[m]-a)/(b-a);v=(D[m]-h0)/h;ed=np.minimum(np.minimum(u,1-u)*(b-a),np.minimum(v,1-v)*h);e[m]=ed;nu[m]=(((u-.5)*(b-a)/max(2.2,w*.20))**2+((v-.55)*h/max(1.4,h*.24))**2)<1;rn[m]=r.random(n)[i];h0+=h
    return e,nu>0,rn
def bake(k):
    Zs=np.r_[np.arange(0,70,.5),np.arange(70,300,1.)];Yw=(AY-YY)/CP                 # world height of the pixel at z=0
    hit=np.full((HB_,WB),-1.);cr=np.zeros((HB_,WB));todo=np.ones((HB_,WB),bool)
    for z in Zs:
        y=(AY-YY-z*SP)/CP;S0=-K_*((XX-AX)**2+z*z);d,_=crater(XX,z,k);h=todo&(y<=S0-d);hit[h]=z;todo&=~h
    m=hit>=0;im=np.zeros((HB_,WB,3),np.uint8);D=-K_*(XX-AX)**2-(AY-YY)/CP      # depth under the old surface on the cut plane
    cut=m&(hit==0);n1=noise(HB_,WB,1.1,3);n2=noise(HB_,WB,5,4);n3=noise(HB_,WB,16,5);d0,_=crater(XX,0.,k)
    # wall
    rows=[(4,30),(4,27),(7,20),(8,16),(14,9)];e,nu,rn=cells(D,XX+2*np.sin(D/9),rows,5);v=.50+.20*np.clip(e/3,0,1)+.10*(rn-.5)+.04*n1-.004*D;c=ramp(np.clip(v,0,.99),EPI,.7);c[nu]=ramp(np.clip(.38+.06*n1,0,.99),hx('2a0c3c 56185e 8a2f84 b852a0 dc84c0'),.7)[nu];c[e<.8]=EPI[1]
    E=37.;im[cut]=c[cut];st=cut&(D>=E);w=D+3.2*np.sin(XX/31+D/40)+2.2*np.sin(XX/13+D/17+2)+1.4*n2;b=np.floor(w/8.5);f=w/8.5-b;hs=((b*7919)%13)/13;fib=np.where(b%2==0,np.sin(XX*1.05+D*.5+hs*9),np.sin(XX*.21+w*2.2))
    v=.47+.13*(f-.35)+.07*fib+.10*(hs-.5)+.03*n1+.05*n3-.0009*(D-E)-.0016*(XX-AX)*.4;v=np.where((f<.10),v-.20,v);c=ramp(np.clip(v,0,.93),STR,.8)
    r=np.random.default_rng(8)
    for i in range(46):                                   # flat resting cells between the sheets
        x=r.uniform(0,WB);dd=r.uniform(E+10,186);q=((XX-x)/r.uniform(8,13))**2+((D-dd-1.5*np.sin((XX-x)/6))/1.7)**2;c[q<1.5]=STR[1];c[q<.8]=hx('2a5a8c')[0];c[((XX-x+2)/3)**2+((D-dd+.4)/1)**2<1]=(120,170,214)
    im[st]=c[st];q=cut&(D>=E)&(D<E+4);im[q]=ramp(np.clip(.86+.05*n1,0,.99),STR,.6)[q];q=cut&(np.abs(D-E)<.7);im[q]=EPI[0]
    # inner lining + water behind
    T=192;q=cut&(D>=T)&(D<T+4);im[q]=ramp(np.clip(.84+.04*n1,0,.99),STR,.6)[q];e,nu,rn=cells(D-T-4,XX,[(10,17)],9);q=cut&(D>=T+4)&(D<T+14);v=.56+.2*np.clip(e/3,0,1)+.1*(rn-.5);cc=ramp(np.clip(v,0,.99),hx('3a1a10 6e3418 a45826 cf8440 ecb468 fbdc9c'),.7);cc[nu]=(110,44,60);cc[e<.8]=(44,18,20);im[q]=cc[q];q=cut&(D>=T+14);im[q]=ramp(np.clip(.55-.004*(D-T)+.10*n3+.04*n2,0,.99),AQ,.9)[q]
    # white patch : inflammatory cells gathered round the hole
    R=20+26*k;dep=12+92*k;rr=np.hypot((XX-AX)/(R+26+10*k),(D-dep*.25)/(dep+24));den=np.clip(1.25-rr,0,1)*(1.15);den=np.where(D<E*.8,den*.75,den);q=cut&(D<T)&(BB<np.clip(den*1.5-.12,0,.88));im[q]=(im*.18+ramp(np.clip(.62+.08*n2-.10*rr,0,.99),CRE,.7)*.82).astype(np.uint8)[q]
    r=np.random.default_rng(12)
    for i in range(int(60+150*k)):
        a=r.uniform(0,2*np.pi);u=r.uniform(.72,1.22);x=AX+np.cos(a)*u*(R+16+8*k);dd=dep*.25+np.sin(a)*u*(dep+14)
        if dd<3 or dd>T-8:continue
        dl=float(crater(np.array([x]),0.,k)[0][0])
        if dd<dl+4:continue
        X0,Y0=int(x),int(AY+(dd+K_*(x-AX)**2)*CP)
        if 4<X0<WB-5:cv2.circle(im,(X0,Y0),3,(96,80,84),-1);cv2.circle(im,(X0,Y0),2,(250,244,222),-1);im[Y0,X0]=(150,120,170);im[Y0-1,X0-1]=(255,255,255)
    # surface behind the cut
    s=m&(hit>0);z=hit;d,rr=crater(XX,z,k);h=1.;gx=(-2*K_*(XX-AX))-(crater(XX+h,z,k)[0]-crater(XX-h,z,k)[0])/2;gz=(-2*K_*z)-(crater(XX,z+h,k)[0]-crater(XX,z-h,k)[0])/2
    rg=np.random.default_rng(15);P=np.array([(i*17+8.5*(j%2)+rg.uniform(-4,4)-20,j*15+rg.uniform(-4,4)-10) for j in range(24) for i in range(22)]);from scipy.spatial import cKDTree
    dd,ii=cKDTree(P).query(np.stack([XX,z],-1)[s],k=2);ed=np.full((HB_,WB),9.);ed[s]=dd[:,1]-dd[:,0];ri=np.zeros((HB_,WB));ri[s]=rg.random(len(P))[ii[:,0]];pg=np.zeros((HB_,WB,2));pg[s]=(np.stack([XX,z],-1)[s]-P[ii[:,0]])/9
    nx,ny,nz=-gx+.10*pg[...,0],np.ones_like(gx),-gz+.10*pg[...,1];nn=np.sqrt(nx*nx+ny*ny+nz*nz);L=np.array([-.55,.72,.10]);df=np.clip((nx*L[0]+ny*L[1]+nz*L[2])/nn/.91,0,1);fr=np.clip(z/280,0,1)
    v=.18+.42*df+.30*fr**1.5+.10*(ri-.5)+.03*n1-.0011*(XX-AX);v=np.where(ed<1.6,v-.17,v);gl=np.exp(-(((XX-AX+52)/34)**2+((z-128)/26)**2));v=v+.42*gl*(ed>1.6);cs=ramp(np.clip(v,0,.99),TOPP,.75)
    hole=s&(d>1.0);dk=np.clip(d/(dep+1e-6),0,1);cv_=ramp(np.clip(.50+.36*df+.045*n2-.20*dk+.04*n1,0,.99),CRE,.8);cs[hole]=cv_[hole];lip=s&(rr>.93)&(rr<1.16);cs[lip]=ramp(np.clip(.55+.38*df+.04*n1,0,.99),CRE,.7)[lip];q=s&(np.abs(rr-1.0)<.05);cs[q]=(cs[q]*.6).astype(np.uint8);im[s]=cs[s]
    # outlines: cut edge light line, horizon
    for x in range(WB):
        y=np.flatnonzero(cut[:,x])
        if len(y):im[y[0],x]=(255,255,255);im[min(HB_-1,y[0]+1),x]=(208,236,244)
    ho=m&~np.roll(m,1,0);im[ho]=(236,248,255)
    # everything the green dye clings to : the raw floor of the hole
    dye=hole|(cut&(D-d0<5)&(d0>1.5));return dict(im=im,m=m,cut=cut,hit=hit.astype(np.float32),dye=dye,hole=hole,ed=ed.astype(np.float32),d0=d0[0].astype(np.float32))
# ------------------------------------------------ lid + gauze textures, [height above the gap, along the lid]
LW,LH,GH=520,78,58
def lidtex():
    h,u=np.mgrid[0:LH+GH,0:LW].astype(float);im=np.zeros((LH+GH,LW,3),np.uint8);m=np.zeros((LH+GH,LW),bool);n1=noise(LH+GH,LW,1.1,3);n2=noise(LH+GH,LW,5,4);n3=noise(LH+GH,LW,16,5)
    PK=hx('3a0a16 6a1a28 9a3440 c45a5c e08480 f2aaa0 fccdc0 ffe8de');MU=hx('3c0a10 6c1618 9c2c24 c44a36 e07252 f49c74');SK_=hx('5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc');TA=hx('6a4a34 98744e c09c6c dcc08e f0dcb2 fcf2d6')
    # round nose of the lid at u=0
    nose=np.where(h<LH,30-np.sqrt(np.clip(30**2-np.clip(np.abs(h-LH*.46)-LH*.46+30,0,30)**2,0,None)),0);lid=(h<LH)&(u>=nose+.5)
    v=.60+.05*n1+.06*n2-.02*np.abs(h-6);im[:]=ramp(np.clip(v,0,.99),PK,.7);e,nu=None,None
    q=(h>11)&(h<34);per=u%30;gl=(((per-15)/11)**2<1)&(np.abs(h-22.5)<9)&(np.sin(per*1.1)*3+np.abs(h-22.5)<8.5);im[q]=ramp(np.clip(.52+.06*n1+.05*n2,0,.99),TA,.7)[q];g=q&gl&(u>38);im[g]=ramp(np.clip(.80+.10*np.sin(per*1.2)*np.cos(h*.9)+.05*n1,0,.99),TA,.7)[g];ee=q&(u>38)&(np.abs(np.sin(per*1.1)*3+np.abs(h-22.5)-8.5)<.7)&(((per-15)/11.6)**2<1);im[ee]=TA[1]
    q=(h>=34)&(h<58);c=np.hypot((u+6*(np.floor(h/8)%2))%13-6.5,(h-34)%8-4);im[q]=ramp(np.clip(.78-.075*c+.04*n1,0,.99),MU,.7)[q];im[q&(c>6)]=MU[0]
    q=h>=58;im[q]=ramp(np.clip(.60+.012*(h-58)+.05*n1+.05*n2,0,.99),SK_,.8)[q];q=(np.abs(h-73-1.2*np.sin(u/7))<.9);im[q]=SK_[1]
    for hh in(11,34,58):im[np.abs(h-hh-.8*np.sin(u/11+hh))<.7]=PK[0]
    fr=lid&(u-nose<9);im[fr]=ramp(np.clip(.66+.03*(u-nose)-.004*h+.05*n1,0,.99),SK_,.7)[fr];q=lid&(h<7);im[q]=ramp(np.clip(.62+.06*n1+.05*(h),0,.99),PK,.7)[q]
    ed=lid&((u-nose<1.6)|(h<1)|(h>LH-1.6));im[ed]=(44,10,18);m|=lid
    # gauze pad lying on the closed lid
    GZ=hx('4a4660 767290 a29eb6 c6c4d4 e0dee6 f0eff2 fbfaf8 ffffff');g=h-LH;q=g>=0;a=g+1.6*np.sin(u/17);row=np.floor(a/9);ph=np.where(row%2==0,0,9);w=np.sin((u+ph)*2*np.pi/18);th=np.abs((a%9)-4.5);v=.62+.20*w*(1-th/6)-.07*th+.05*n1+.09*np.sin((u+a)*2.1)*.5;im[q]=ramp(np.clip(v,0,.99),GZ,.8)[q];gap=q&(w<-.62)&(th>1.5);im[gap]=GZ[1];q2=(g>GH-7);im[q2]=ramp(np.clip(.74+.05*n1+.05*np.sin(u/3),0,.99),GZ,.6)[q2];im[np.abs(g-(GH-7))<.6]=GZ[1];im[(g>=0)&(g<1.2)]=GZ[0];m|=q
    return im,m,lid
def load():
    f=A_+'macro.pkl'
    if not os.path.exists(f):
        o=dict(st=[bake(i/(NS-1)) for i in range(NS)],lid=lidtex());pickle.dump(o,open(f,'wb'))
    return pickle.load(open(f,'rb'))
if __name__=='__main__':
    import time;t=time.time();o=load();print(time.time()-t)
    R=[]
    for i in(0,4,10):a=o['st'][i]['im'].copy();a[~o['st'][i]['m']]=(200,140,110);R.append(a)
    a=np.zeros((HB_,520,3),np.uint8)+60;l=o['lid'];a[100:100+LH+GH][l[1][::-1]]=l[0][::-1][l[1][::-1]];R.append(a);cv2.imwrite('/home/claude/px/vid/warmpatch/t/mac.png',np.concatenate(R,1)[...,::-1])
