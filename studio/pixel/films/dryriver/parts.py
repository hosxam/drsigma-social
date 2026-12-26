import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
D_='/home/claude/px/vid/dryriver/';V_='/home/claude/px/vid/'
pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
MI=pk('mill');ROOM=pk('room');ROOM0=pk('room0');KI=pk('kid')
FI=pickle.load(open(V_+'kidneytap/a/filt.pkl','rb'));P_=pickle.load(open(V_+'kidneytap/a/props.pkl','rb'));HN=pickle.load(open(V_+'deadtenants/a/hands.pkl','rb'))['claw'];BAG=pickle.load(open(V_+'saltbrake/a/bag.pkl','rb'))
sys.path.append(V_+'strawgland');import sec as SC;SC.HERE=D_;SEC=SC.Sec('far')
X,Y=X_,Y_;T8=np.tile(B8+.5,(90,60));dc=lambda a:np.clip(a,0,255).astype(np.uint8)
N0=noise(H,W,9,42);N1=noise(H,W,1.3,43);N3=noise(H,W,4,44)
WA=hx('04222e 083e50 0e6276 188c9c 38b6bc 7cdcd8 c4f6f0 f4fffc');BLU=(30,140,170);RED=(206,40,56);GRN=(30,150,96);GOLD=(200,140,20);INK=(18,14,24)
def q8(v,pal,bb,d=.85):return pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+(bb-.5)*d),0,len(pal)-1).astype(int)]
def vw(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def P(im,k,x,y,sc=1.,rot=0,i=0,al=None,tint=None):
    a=P_[k] if isinstance(k,str) else k
    if isinstance(a,list):a=a[int(i)%len(a)]
    a,m=a;h,w=m.shape;r=int(max(h,w)*sc*.75)+3;xx,yy=int(round(x)),int(round(y));x0,y0=xx-r,yy-r;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(im.shape[1],xx+r+1),min(im.shape[0],yy+r+1)
    if X1<=X0 or Y1<=Y0:return
    A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=r+.5-w/2;A[1,2]+=r+.5-h/2;s=(2*r+1,2*r+1);b=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));aa=cv2.warpAffine(a,A,s,flags=0)[b];mm=(cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0)[b]
    if al is not None and al<1:mm=mm&(T8[Y0:Y1,X0:X1]<al)
    if tint is not None:aa=dc(aa*(1-tint[1])+np.array(tint[0])*tint[1])
    im[Y0:Y1,X0:X1][mm]=aa[mm]
def drop_(im,x,y,r=3,c=((4,20,34),(24,140,156),(110,220,220))):
    x,y=int(round(x)),int(round(y));cv2.circle(im,(x,y),int(r)+1,c[0],-1);cv2.circle(im,(x,y),int(r),c[1],-1);cv2.circle(im,(x,y+1),max(1,int(r)-2),c[2],-1)
    if 1<x<im.shape[1]-2 and 1<y<im.shape[0]-2:im[y-1:y+1,x-1:x+1]=(240,255,252)
WST=((44,34,4),(168,150,24),(222,212,84))
def waste(im,x,y,r=5):
    x,y=int(round(x)),int(round(y));cv2.circle(im,(x,y),r+1,WST[0],-1);cv2.circle(im,(x,y),r,WST[1],-1);cv2.circle(im,(x-1,y-1),max(1,r-2),WST[2],-1)
    for a,b in((2,1),(-1,2)):
        if 0<=y+b<im.shape[0] and 0<=x+a<im.shape[1]:im[y+b,x+a]=(110,92,10)
    if 1<x<im.shape[1]-1 and 1<y<im.shape[0]-1:im[y-2,x-2]=(255,252,200)
def along(Q,u):u=cl(u)*(len(Q)-1);i=int(u);j=min(len(Q)-1,i+1);return Q[i]*(1-u+i)+Q[j]*(u-i)
def halo(im,x,y,r,col,k):
    d=np.hypot(np.arange(im.shape[1])[None]-x,np.arange(im.shape[0])[:,None]-y)/r;q=(d<1)&(T8[:im.shape[0],:im.shape[1]]<k*(1-d**1.4));im[q]=dc(im[q]*.55+np.array(col)*.55)
# ================================================================= the river and its mill
def mill(n,t,lv,ang=0.,glow=0.,dust=1.):
    """lv 0 dry thread .. 1 full"""
    o=MI[n];im=o['im'].copy();L=lp(-.612,-.10,lv);XX=o['X'];Dm=np.abs(o['D']-.16*np.sin(o['U']*1.9));dep=L-(XX[...,1]+.26*np.minimum(Dm,.6)*(1-lv)**.6);bb=T8[:H,:W];U,D=o['U'],o['D']
    if lv<.9:             # wet mud beside the water
        k=(o['pid']<=0)&(dep>-.10)&(dep<=0)&(np.abs(D)<1.2);im[k]=dc(im[k]*np.array([.62,.60,.66]))
    k=(dep>0)&(np.abs(D)<1.5)&(o['pid']!=3);v=.36+.10*np.clip(1-dep/.4,0,1)+.13*np.sin(D*9+1.7*np.sin(U*1.1-t*1.5)+N0*2)*np.sin(U*2.6-t*(2+3*lv)+N0*3)+.05*N3;fo=(np.sin(U*5.2-t*(5+4*lv)+3.1*np.sin(D*7)+N3*1.4)>.93-.05*lv);v=v+.30*fo;w=q8(v,WA,bb);g=(o['im']@np.array([.3,.55,.15]))/255.;sh=np.where(o['sh']>.5,1.,.66)[...,None];im[k]=dc(w*sh*.9+im*.10)[k]
    e=k&(dep<.035);im[e]=(206,246,240)
    if 'wh' in o:
        b,i,m,y=o['wh'][int(ang)%6];s=im[b];u=(m&(y<L));i=i.copy();i[u]=dc(i[u]*.45+np.array([20,110,124])*.6);s[m]=i[m]
        if lv>.35:       # white water where the paddles bite
            ys,xs=np.nonzero(m&(np.abs(y-L)<.07));r=np.random.default_rng(int(t*15))
            if len(ys):
                for j in range(int(26*lv)):q=r.integers(len(ys));x=xs[q]+b[1].start+r.integers(-6,7);yy=ys[q]+b[0].start-int(r.uniform(0,16 if n=='mill' else 8)*lv);cv2.circle(im,(int(x),int(yy)),r.integers(0,2),(236,255,252),-1)
    if glow>0:
        k=o['kid']&(bb<glow*(.55+.15*math.sin(t*5)));im[k]=dc(im[k]*1.12+np.array([26,18,8]))
    if lv<.5:             # heat dust drifting over the dry ground
        r=np.random.default_rng(8)
        for j in range(22):
            x=(r.uniform(0,300)+t*r.uniform(12,34))%300;y=r.uniform(40,500)+4*math.sin(t*1.4+j);im[int(y),int(x):int(x)+2+j%3]=(255,240,206)
    return im
# ================================================================= the filter, opened
def _tis():a,_,_=cells(600,360,34,26,hx('1c0c12 2c141a 421f22 5c2f2a 774434 8e5a42'),(12,4,8),seed=5,nuc=(7,5,[(40,16,40),(70,34,60),(130,84,100)],.8));return dc(a*np.clip(1.08-.0011*np.hypot(*np.meshgrid(np.arange(360)-190,np.arange(600)-300)),.45,1.1)[...,None])
FBG=_tis();wp=lambda q:np.stack([180+100*np.asarray(q)[...,0],300-100*np.asarray(q)[...,1]],-1);AF,EF,TU=wp(FI['aff']),wp(FI['eff']),wp(FI['tub']);CUP=wp(FI['cup'])
def nrm(Q,u):a,b=along(Q,max(0,u-.02)),along(Q,min(1,u+.02));d=(b-a)/(np.linalg.norm(b-a)+1e-6);return np.array([-d[1],d[0]])
def filt(t,op=1.,fw=1.,out=1.,ws=0,glow=0.,over=None,seedt=0.):
    """op vessel width, fw blood flow, out filtrate, ws waste beads waiting in the blood"""
    i=int(np.argmin([abs(op-o) for o in FI['o']]));s=FI['fr'][i];im=FBG.copy();m=s['m'];sh=np.roll(np.roll(m,7,0),5,1)&~m;im[sh]=(im[sh]*.45).astype(np.uint8);im[m]=s['im'][m];rd=FI['rads'][i]*100;T=T8[:600,:360];k=s['pid']==3
    if fw<.6:q=k&(T<(.6-fw)*.75);im[q]=dc(im[q]*np.array([.80,.74,.84]))
    pu=.5+.5*math.sin(t*6.6);q=k&(T<.35*pu*fw+glow*.6);im[q]=dc(im[q]*1.16+np.array([16,14,8]))
    r=np.random.default_rng(7);n=int(6+30*fw);sp=lp(.05,.34,fw)
    for j in range(n):
        u=(j/n+t*sp+.02*math.sin(j*3))%1;p=along(AF,u*.93);z=rd[min(59,int(u*.93*59))];p=p+nrm(AF,u*.93)*r.uniform(-1,1)*max(0,z-7);P(im,'rbc',p[0],p[1],.70 if z>14 else .42,0,j+int(t*5+j)%3)
    for j in range(int(4+8*fw)):u=(j/(4+8*fw)+t*sp*.9)%1;p=along(EF,.12+u*.88);P(im,'rbc',p[0]+4*math.sin(j*2.4),p[1],.50,0,j)
    for j in range(ws):                                  # waste that cannot leave: it queues
        u=.70-.70*((j*.618)%1)*(.45+.55*min(1,ws/26))+.012*math.sin(t*2.2+j);p=along(AF,u);z=rd[min(59,int(max(0,u)*59))];p=p+nrm(AF,u)*(((j*j*.271+j*.43)%1)*2-1)*max(0,z-7);waste(im,p[0],p[1]+math.sin(t*3+j),5)
    for j in range(int(44*out+.5)):
        a=.15+2.84*((j*.618)%1);u=(j/44+t*.28)%1;st=CUP+np.array([math.cos(a),math.sin(a)*.9])*66;md=CUP+np.array([math.cos(a)*.65,1.])*84
        if u<.28:q=u/.28;p=st*(1-q)**2+2*q*(1-q)*md+q*q*TU[0]
        else:p=along(TU,(u-.28)/.72);p=p+nrm(TU,(u-.28)/.72)*(((j*.77)%1)*2-1)*14
        if j%5<2:P(im,'salt',p[0],p[1],.95,0,j+int(t*4))
        elif j%5==3:waste(im,p[0],p[1],3)
        else:drop_(im,p[0],p[1],3+j%2)
    if glow>0:halo(im,CUP[0],CUP[1],128,(255,196,110),.38*glow*(.85+.15*math.sin(t*5)))
    if over:over(im,rd)
    return im
# ================================================================= one pipe inside, beside the blood it gives back to
CX=lambda y:106+7*np.sin(y/62.);HWL=29;EPW=43;CAPX=lambda y:243+4*np.sin(y/50.+1)
def _tub():
    bb=T8[:H,:W];c=CX(Y);d=np.abs(X-c);sd=np.sign(X-c);A=q8(.30+.10*N0+.06*N3,hx('140a1e 22122e 341c40 48284e 5e3a5e 785070'),bb)
    f=np.sin(X*.21+Y*.05+3*N0)>.93;A[f]=A[f]*1.25+8
    # blood vessel
    e=np.abs(X-CAPX(Y));k=e<38;A[k]=q8(.62-.012*(X-CAPX(Y))+.06*N1+.10*np.sin(Y*.16+N0*2),hx('3a0c18 621a24 90303a b84c4c d87066 ee9c88 fcc8b0'),bb)[k];A[(e>=36.5)&(e<38)]=(24,4,14);k=e<31;A[k]=q8(.34-.16*(e/31)**2+.05*N0-.004*(X-CAPX(Y)),hx('28040c 48081a 6c1022 90182a b42834 d44440'),bb)[k];A[(e>=30)&(e<31.4)]=(40,4,16)
    for y in range(30,520,96):k=(((X-CAPX(Y)+35)/4)**2+((Y-y)/15)**2)<1;A[k]=q8(.5-.03*(X-CAPX(Y)+35)-.02*(Y-y),hx('1c0e34 3a2060 5e3c8c 8c68b4 c4a4dc'),bb)[k]
    # wall of cells
    off=np.where(sd>0,17,0);yy=Y+off+2.2*np.sin(d*.23)+1.5*N0;j=np.floor(yy/46);fy=yy/46-j;idx=(j*2+(sd>0)).astype(int);x=(d-HWL)/EPW;ep=(d>=HWL)&(d<HWL+EPW);li=.10*(-sd*(x-.5))
    def cell(p1,nu,dead):
        B=np.zeros((H,W,3));v=.56+li-.22*np.abs(fy-.45)**1.5+.07*N1+.05*N3-.10*np.clip(x-.7,0,1)*2+.09*(np.sin(yy*2.1+N3*2)>.4)*(x>.62);B[:]=q8(v,p1,bb)
        for q in range(26):                       # grains, power-houses
            gx,gy=((q*.618)%1)*.60+.22,((q*.381)%1)*.8+.1;k=(((x-gx)*EPW/3.4)**2+((fy-gy)*46/1.9)**2)<1;B[k]=q8(v+.20-.35*dead,p1,bb)[k]
        nx,ny=(x-.55)*EPW,(fy-.5)*46;rn=np.hypot(nx/(9.5-3*dead),ny/(11-4*dead));k=rn<1;B[k]=q8(.62-.03*(nx*sd+ny)+.10*N1,nu,bb)[k];k=(rn>=1)&(rn<1.16);B[k]=nu[0];k=np.hypot(nx+2,ny+1)<2.4;B[k]=nu[-1]
        bd=(np.minimum(fy,1-fy)*46<1.0);B[bd]=p1[0]*.8;return B
    LIV=cell(hx('4a1c1a 6e3022 96492e bc683e da8a54 eeae76 fad0a0 fff0d2'),hx('241440 40246a 643e96 9068bc c8a6e2'),0);DED=cell(hx('1c1210 2e1e18 443024 5a4232 705642 88705a a48c76 c0ae98'),hx('0c0808 181010 281c18 3c2c24 54423a'),1)
    br=ep&(x<.17);LIV[br]=q8(.72+.24*np.sin(yy*2.6)-.8*x,hx('5a2030 8a3c46 bc6660 e49c86 fcd0b0 fff0dc'),bb)[br]
    bm=(d>=HWL+EPW)&(d<HWL+EPW+3);A[bm]=(222,176,150);A[(d>=HWL+EPW+3)&(d<HWL+EPW+4.2)]=(30,8,20)
    lum=d<HWL;A[lum]=q8(.40-.012*(X-c)*.6+.10*N0-.25*(d/HWL)**3,hx('140a14 241420 3a2030 543042 704658'),bb)[lum];BAR=A.copy();BAR[ep]=q8(.40+.08*N0-.18*(1-x)+.05*N1,hx('24101a 3c1c26 583038 744850 946868'),bb)[ep]
    A[ep]=LIV[ep];ln=(d>=HWL-1)&(d<HWL+.4);A[ln]=(40,10,22);DD=A.copy();DD[ep]=DED[ep];gone=ep&np.isin(idx%7,(2,5));DD[gone]=BAR[gone];DD[ln]=(26,12,12)
    r=np.random.default_rng(3);th=r.uniform(.05,.95,400);return dc(A),dc(DD),ep,th[idx%400],lum
TA,TD,TEP,TTH,TLUM=_tub()
def cast(im,x,y,L,rot,sd):                              # muddy brown granular cast
    w,h=38,L;yy,xx=np.mgrid[0:h,0:w];d=np.hypot(np.maximum(np.abs(xx-w/2+2*np.sin(yy/9.+sd))-w*.24,0),np.maximum(np.abs(yy-h/2)-h/2+w*.24+2,0))/(w*.24);m=d<1;n=noise(H,W,1.6,70+sd)[:h,:w];n2=noise(H,W,4,80+sd)[:h,:w];v=.50-.012*(xx-w/2)-.004*(yy-h/2)+.17*n+.10*n2-.25*d**3;a=q8(v,hx('1a0c06 34190a 522c10 70401a 8e5828 ac743c c89458 e0b880'),T8[:h,:w]);a[(d>.86)&m]=(18,8,4);P(im,(dc(a),m),x,y,1.,rot)
def tub(t,keep=1.,fill=1.,burn=0.,t0=0.,ws=0):
    """keep: salt and water carried back into the blood; burn 0..1 cells die"""
    im=TA.copy()
    if burn>0:k=TEP&(TTH<burn);im[k]=TD[k]
    r=np.random.default_rng(11)
    for j in range(24):u=(j/24-t*.22)%1;y=540*u-10;P(im,'rbc',CAPX(y)+r.uniform(-20,20),y,.78,0,j+int(t*5+j)%3)
    for j in range(ws):y=(j*83.+17*math.sin(j)-t*26)%540-10;waste(im,CAPX(y)+22*math.sin(j*2.4),y,5)
    n=int(40*fill)
    for j in range(n):
        s=1 if j%3 else 1;yc=70+410*((j*.618)%1);u=((t-t0)*.36+j/n+.3)%1;a=.55
        if burn>.3:y=lp(-15,535,u);x=CX(y)+18*math.sin(j*2.4)
        elif u<a:y=lp(-20,yc,u/a);x=CX(y)+lp(18*math.sin(j*2.4),24,ss(u,a-.15,a))
        elif u<.80:q=(u-a)/.25;y=yc-10*math.sin(q*3.1);x=lp(CX(yc)+24,CAPX(yc)-14,q*q*(3-2*q))
        else:q=(u-.80)/.2;y=yc-150*q*q;x=CAPX(y)-14+10*q
        if j%5<2:P(im,'salt',x,y,1.0,0,j+int(t*4))
        else:drop_(im,x,y,4)
        if burn<.3 and a+.02<u<.78:cv2.line(im,(int(x)-9,int(y)),(int(x)-6,int(y)),(240,255,250),1)
    if burn>.45:
        for j,(y0,L) in enumerate(((60,74),(214,92),(372,66),(505,80))):y=y0+7*math.sin(t*1.3+j)+t*3%6;cast(im,CX(y)+2*math.sin(j*2),y,L,4*math.sin(j*3.),j)
        for j in range(12):q=(j*.37+t*.10)%1;y=540*q;cv2.circle(im,(int(CX(y)+20*math.sin(j*2.1)),int(y)),3+j%2,(20,12,8),-1);cv2.circle(im,(int(CX(y)+20*math.sin(j*2.1)),int(y)),2+j%2,(132,104,78),-1)
    return im
# ================================================================= the jug
def _jbg():
    a=ROOM['front'][0][0][0:260,6:156];a=cv2.GaussianBlur(cv2.resize(a,(300,520),interpolation=cv2.INTER_CUBIC),(0,0),6);im=dc(np.floor(a/255.*14+T8[:H,:W,None]*.9)/14*255);im=dc(im*np.array([.86,.84,.90]));Y0=296;d=np.maximum(0,(Y-Y0)/224)
    v=.62-.20*d+.05*np.sin(X*.10/(1+d)+2*np.sin(Y*.04))+.05*N0+.03*N1;w=q8(v,hx('0a2430 123848 1c5060 2c6c78 4a8c92 76aeb0 a8d0cc d6ece6'),T8[:H,:W]);k=Y>=Y0;im[k]=w[k];sh=k&((((X-206)/104)**2+((Y-352)/20)**2)<1);im[sh]=dc(im[sh]*.58);im[Y0-2:Y0]=(10,18,28);im[Y0:Y0+3]=dc(im[Y0:Y0+3]*1.3+12);return im
JBG=_jbg();JX,JT,JB=146,126,346;UD=hx('1c0a04 3c1806 642c08 8e460c b4661a d08a34 e8b462 fbe0a6');UP=hx('6c5a10 98821c c2ac34 e2d058 f2e684 fbf4b0 fffbd6 ffffee')
jr=lambda y:lp(63,52,(y-JT)/(JB-JT))
def jug(t,lev,pale=0.,stream=0.,drop=None,rip=0.):
    """clean measuring jug; lev 0..1; drop = 0..1 fall of one drop"""
    im=JBG.copy();u=(X-JX)/jr(Y);e=np.sqrt(np.clip(1-u*u,0,1));inn=(np.abs(u)<1)&(Y>JT)&(Y<JB-10+12*e);pal=UD*(1-pale)+UP*pale;bb=T8[:H,:W]
    # handle behind
    for w,c in((17,(16,40,54)),(13,(150,196,204)),(6,(226,246,246))):cv2.ellipse(im,(JX+58,JT+86),(44,62),0,-88,92,c,w)
    cv2.ellipse(im,(JX+58,JT+86),(44,62),0,-88,92,(120,172,184),3)
    im[inn]=dc(im[inn]*.76+np.array([44,58,62]));y0=lp(JB-6,JT+18,lev);ww=y0+rip*2*np.sin(X/6.+t*13);L=inn&(Y>ww);v=.40+.26*e+.12*np.exp(-((u+.55)/.13)**2)-.12*np.clip((Y-y0)/200,0,1)+.05*N0+.05*np.sin(X/11.+1.6*np.sin(Y/15.+t*1.4));im[L]=dc(q8(v,pal,bb))[L]
    r=jr(y0);d=((X-JX)/r)**2+((Y-y0)/(r*.17))**2;k=d<1;im[k]=dc(q8(.62+.14*np.sin(np.sqrt(d+1e-6)*12-t*13)*rip-.1*(X-JX)/r,pal,bb))[k];im[k&(d>.88)]=dc(pal[-2])
    for i in range(1,8):            # marks, no figures
        y=int(lp(JB-6,JT+18,i/8));w=20 if i%2==0 else 12;x0=int(JX+18);cv2.line(im,(x0,y+1),(x0+w,y+1),(236,250,250),1);cv2.line(im,(x0,y),(x0+w,y),(18,60,76),2)
    # clear drain tube above
    for w,c in((14,(16,40,54)),(11,(176,216,220))):cv2.line(im,(JX-10,0),(JX-10,70),c,w)
    cv2.line(im,(JX-10,0),(JX-10,70),dc(pal[3] if stream or drop is not None else np.array([190,214,214])).tolist(),5);cv2.line(im,(JX-14,0),(JX-14,68),(250,255,255),1)
    if stream>0:
        for y in range(72,int(y0)):h=stream*3*(1+.25*math.sin(y*.15-t*30));x=JX-10+math.sin(y*.05-t*9);a,b=int(round(x-h)),int(round(x+h));im[y,a-1:b+2]=pal[1];im[y,a:b+1]=pal[4];im[y,a:a+1]=pal[6]
    if drop is not None:
        y=72+(y0-72)*max(0,drop)**2 if drop>0 else 72;rr=6
        if drop<1:cv2.circle(im,(JX-10,int(y)),rr+1,(14,6,4),-1);cv2.circle(im,(JX-10,int(y)),rr,pal[2].tolist(),-1);cv2.ellipse(im,(JX-10,int(y)-6),(3,6),0,0,360,pal[2].tolist(),-1);cv2.circle(im,(JX-11,int(y)+1),3,pal[4].tolist(),-1);cv2.circle(im,(JX-13,int(y)-2),1,(255,240,210),-1)
        elif drop<2:
            q=drop-1
            for a in(1,.6):cv2.ellipse(im,(JX-10,int(y0)),(int(44*q*a)+2,int(8*q*a)+1),0,0,360,pal[6].tolist(),1)
            for j in range(7):s=(j-3)*11*q;cv2.circle(im,(int(JX-10+s),int(y0-34*q*(1.2-abs(j-3)*.2)+52*q*q)),1 if q>.5 else 2,pal[4].tolist(),-1)
    # glass
    cv2.ellipse(im,(JX,JT),(63,11),0,0,360,(18,44,58),4);cv2.ellipse(im,(JX,JT),(63,11),0,0,360,(232,250,250),2);a=np.array([(JX-62,JT-3),(JX-78,JT-9),(JX-62,JT+12)],np.int32);cv2.fillPoly(im,[a],(200,230,232));cv2.polylines(im,[a],True,(18,44,58),1)
    for s in(-1,1):p=[np.array([(JX+s*jr(y),y) for y in range(JT,JB,6)]).round().astype(np.int32)];cv2.polylines(im,p,False,(18,44,58),4);cv2.polylines(im,p,False,(206,236,238),2)
    cv2.ellipse(im,(JX,JB-8),(52,12),0,0,180,(18,44,58),5);cv2.ellipse(im,(JX,JB-8),(52,12),0,0,180,(220,244,244),2);k=(np.abs(u+.80)<.04)&(Y>JT+20)&(Y<JB-26);im[k]=dc(im[k]*.4+150);return im
# ================================================================= signpost
def _plank(txt_,seed,left):
    w,h=212,62;yy,xx=np.mgrid[0:h,0:w].astype(float);x=w-1-xx if left else xx;tip=w-8-np.abs(yy-h/2)*.95;m=(x>5)&(yy>5+1.2*np.sin(x/9.+seed))&(yy<h-6+1.2*np.sin(x/7.+seed))&(x<np.minimum(tip,w-9+0*x));n=noise(H,W,5,30+seed)[:h,:w];n1=noise(H,W,1.3,31+seed)[:h,:w]
    v=.60-.10*(yy/h-.5)+.08*np.sin(yy*.85+2.4*n+x*.012)+.04*n1;v=v+.16*(yy<9)-.18*(yy>h-11);a=q8(v,hx('24100a 40200e 623616 865024 a87038 c69254 deb47a f2d6a6 fff0d0'),T8[:h,:w]);cr=(np.abs(yy-h*.66-3*np.sin(x/15.+seed))<.7)&(x>120)&(x<176);a[cr]=(40,18,10);ed=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);a=dc(a);a[ed]=(26,10,8)
    for nx in(w//2-5,w//2+5):cv2.circle(a,(nx,12),2,(40,36,44),-1);a[11,nx]=(220,220,230)
    f=VT(32);d=ImageDraw.Draw(Image.new('1',(1,1)));tw=d.textlength(txt_,font=f);x0=int(w/2-tw/2-18+(8 if left else -4));txt(a,(x0+1,h//2+2),txt_,f,(255,232,190),'lm');txt(a,(x0,h//2+1),txt_,f,(38,14,10),'lm');return a,m,int(x0+tw+24)
def icon(a,x,y,k):
    c=(38,14,10)
    if k==0:                                         # an empty, cracked drop
        p=[(x+13*math.sin(q)*(1 if math.cos(q)<0 else (1-math.cos(q)**2*.75)),y+4-13*math.cos(q)*(1.35 if math.cos(q)>0 else 1)) for q in np.linspace(0,6.28,30)];p=np.array(p).round().astype(np.int32);cv2.fillPoly(a,[p],(236,214,176));cv2.polylines(a,[p],True,c,2);cv2.polylines(a,[np.array([(x-1,y-5),(x+3,y+1),(x-3,y+6),(x+2,y+14)])],False,c,1);cv2.line(a,(x+3,y+1),(x+9,y+3),c,1)
    if k==1:                                         # a medicine: capsule with a flame
        for r,col in((15,(150,28,14)),(12,(230,92,24)),(7,(255,206,84))):
            p=np.array([(x+r*.72*math.sin(q)*(1+.18*math.sin(3*q)),y-3-r*(1.15 if math.cos(q)>0 else .8)*math.cos(q)) for q in np.linspace(0,6.28,26)]).round().astype(np.int32);cv2.fillPoly(a,[p],col)
        for w,col in((13,c),(10,(246,244,240))):cv2.line(a,(x-9,y+13),(x+9,y+7),col,w)
        cv2.line(a,(x-9,y+13),(x-1,y+10),(60,110,200),10);cv2.line(a,(x-8,y+10),(x+7,y+5),(255,255,255),1)
    if k==2:                                         # a pipe with a stone in it
        cv2.rectangle(a,(x-9,y-18),(x+9,y+18),c,-1);cv2.rectangle(a,(x-6,y-18),(x+6,y+18),(250,206,170),-1);cv2.rectangle(a,(x-6,y-18),(x+6,y-3),(240,176,44),-1);cv2.circle(a,(x,y+1),9,c,-1);cv2.circle(a,(x,y+1),7,(150,136,126),-1);cv2.circle(a,(x-2,y-1),3,(214,204,192),-1)
PLK=[]
for i,(s,lf) in enumerate((('STARVED',0),('BURNED',1),('BLOCKED',0))):
    a,m,xi=_plank(s,i,lf);icon(a,xi if not lf else xi,31,i);PLK.append((a,m))
SBG=dc(MI['bed']['im']*np.array([.74,.66,.74]))
def signpost(t,q,hot=None):
    """q: three times since each arm was nailed on (negative = not yet)"""
    im=SBG.copy();g=.5+.5*math.sin(t*2);x0,x1=139,161;k=(X>=x0)&(X<x1)&(Y>74+.4*np.abs(X-150))&(Y<470);v=.66-.030*(X-x0)+.06*np.sin(X*1.3+N0*2+Y*.02)+.05*N3;sh=(X>x1-2)&(X<x1+9)&(Y>90)&(Y<470);im[sh]=dc(im[sh]*.6);im[k]=dc(q8(v,hx('1c0c0a 34180e 522a14 703e1e 90562c ae7440 cc985e e6c088'),T8[:H,:W]))[k];e=((X==x0)|(X==x1-1))&(Y>80)&(Y<470);im[e]=(26,10,8)
    for i,(a,m) in enumerate(PLK):
        if q[i]<0:continue
        k=cl(q[i]/.16);y=132+i*82;rot=(-16*(1-k)+3*math.exp(-q[i]*5)*math.sin(q[i]*34))*(1 if i%2 else -1)+(1.6,-1.8,1.2)[i];x=150+(18,-18,18)[i];b=a if hot is None or hot==i else dc(a*np.array([.50,.44,.56]));s=lp(1.5,1.,k)
        put(im,a*0,m,x+4,y+6,s,rot,al=.55);put(im,b,m,x,y,s,rot)
        if 0<q[i]-.14<.4:
            z=q[i]-.14;r=np.random.default_rng(i)
            for j in range(18):an=r.uniform(0,6.28);d=(60+90*r.random())*z;cv2.circle(im,(int(x+90*math.cos(an)*.9+d*math.cos(an)),int(y+26*math.sin(an)+d*math.sin(an)*.6)),max(1,int(3-6*z)),(244,214,164),-1)
    return im
