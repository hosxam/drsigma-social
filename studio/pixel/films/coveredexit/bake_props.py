"""scan probe in a gloved fist, speculum, sleeping newborn in a wrap, drip, tubes, micro view of the open vessels, theatre"""
from womb import *
from bake_people import P_,MSK
from bake_room import relief,edge_
OL=(20,12,26)
WHT=hx('343c58 5a6480 8490aa aab4c8 ccd4e0 e6ebf2 f8fafc ffffff');BLK=hx('0a0c18 1a1e30 2e3448 4a5268 727c94 a4aec0');TEA=hx('04282e 0a4a50 147478 2aa09c 60c8bc b0ecdc f0fffa');CLR=hx('10344e 1c567a 3480a8 5cacce 90d0e6 c4ecf6 f2fdff ffffff')
def probe():
    """curved scan probe, face up, cable down"""
    s=S();s.at(rotm(8,-18,0));s.cone((0,-1.7,0),(0,.1,0),.36,.34,1,0,0);s.cone((0,.1,0),(0,.75,0),.36,.44,1,0,.2);s.ell((0,1.05,0),(.92,.52,.36),1,0,.25);s.ell((0,1.38,0),(.86,.34,.33),2,1,0)
    s.cone((0,-1.7,0),(0,-2.05,0),.27,.17,3,2,.05);s.chain(bez([(0,-2.0,0),(.0,-2.9,0),(.5,-3.6,0),(1.6,-4.3,0)],14),[.12]*14,3,2,.03);s.cone((0,-.02,0),(0,.05,0),.375,.375,4,3,0);s.ell((-.66,.98,.30),(.06,.12,.05),4,4,0)
    o=s.render(W,H,0,-1.1,56,5,.5);return shade(o,{1:(WHT,.3,1.0),2:(BLK,.5,1.1),3:(BLK,.2,1.),4:(TEA,.3,1.1)},dz=.7,edge=.12,ol=OL)
def speculum():
    """clear plastic, side view, blades closed"""
    s=S();s.at(rotm(10,-14,0))
    s.cone((-1.75,.16,0),(.45,.26,0),.13,.25,1,0,0);s.cone((-1.75,-.10,0),(.45,-.18,0),.12,.25,1,1,0)
    s.box((.62,.05,0),(.20,.52,.34),.10,1,2,.06);s.cone((.70,-.35,0),(1.02,-2.05,0),.19,.17,1,3,.06);s.box((1.04,-2.1,0),(.22,.12,.20),.06,1,3,.05)
    s.cone((.72,.50,0),(1.25,1.0,0),.12,.10,1,4,.05);s.ell((1.32,1.06,0),(.22,.09,.20),1,4,.05);s.cone((1.0,-.1,.05),(1.0,.85,.05),.06,.06,2,5,0);s.ell((1.0,.55,.05),(.17,.07,.17),2,5,0)
    o=s.render(W,H,-.2,-.4,66,5,.4);z=o['P'][...,1];return shade(o,{1:(CLR,.6,1.05),2:(WHT,.4,1.)},dz=.8,edge=.10,ol=(8,28,48),tint=.06*np.sin(o['P'][...,0]*5+z*3))
def newborn(br=0.):
    """wrapped, asleep, little cap: only the face shows"""
    s=S();s.at(rotm(8,-10,-24));b=1+.02*br
    s.chain([(0,.45,0),(0,-.2,0),(.02,-.95,0),(.05,-1.45,0)],[.76,.92*b,.72,.46],1,0,.2);s.ell((0,.05,.35),(.86*b,1.0,.72),1,0,.3)
    s.ell((0,1.32,.0),(.78,.80,.72),2,1,0);s.ell((0,1.22,.30),(.60,.64,.52),3,2,0);s.chain([(-.60,1.50,.25),(-.34,1.66,.56),(0,1.72,.66),(.34,1.66,.56),(.60,1.50,.25)],[.12,.13,.13,.13,.12],4,3,.04);s.ell((0,2.05,.0),(.34,.20,.30),2,1,.2)
    for x in(-.27,.27):s.ell((x,1.02,.62),(.22,.20,.18),3,2,.12)
    s.ell((0,1.10,.86),(.09,.075,.09),3,2,.05);s.ell((0,.90,.80),(.10,.036,.06),5,2,.03);s.ell((0,.76,.70),(.16,.11,.14),3,2,.10)
    # folds of the wrap crossing under the chin
    s.chain([(-.62,.78,.30),(-.30,.62,.72),(.25,.20,.98),(.55,-.5,.86)],[.15,.13,.10,.04],1,4,.16);s.chain([(.62,.78,.30),(.34,.62,.70),(.05,.42,.88)],[.15,.12,.04],1,5,.16)
    o=s.render(W,H,.1,.1,72,5,.5);R_=rotm(8,-10,-24);Q=o['P']@R_;x,y,z=Q[...,0],Q[...,1],Q[...,2];fo=.022*np.sin(x*6+y*7+nz(34,4)*1.4)+.002*nz(1.5,6);SK=hx('4a1c1c 7a3a30 a65a44 c67c5c de9c7c f0bc9c fad6bc ffecdc ffffff')
    im,M=shade(o,{1:(P_['cream'],.05,.98),2:(TEA,.05,.9),3:(SK,.12,1.02),4:(TEA,.05,1.05),5:(hx('8a3a3c b45a58 d88078 f0a89c'),.1,1.)},dz=.8,edge=.12,ol=OL,bump=np.where(o['m']==1,fo,0))
    k=(o['m']==1)&(np.abs(((x*1.0+y*.2)*2.4+.5)%1-.5)<.06);im[k]=(im[k]*.6+np.array([90,170,190])*.4).astype(np.uint8)
    f=(o['m']==3)&(z>.3)
    for e in(-.25,.25):u=(x-e)/.15;im[f&(np.abs(u)<1)&(np.abs(y-1.24+.045*(1-u*u))<.020)]=(60,24,28);im[f&(np.abs(u)<1)&(np.abs(y-1.42-.03*(1-u*u))<.014)]=(160,100,80)
    return im,M
def drip(lv=.8):
    """bag, chamber, line: one frame without the falling drop"""
    im=np.zeros((H,W,3),np.uint8);im[:]=(1,2,3);x0,x1,y0,y1=84,216,70,268
    def rr(a,b,c,d,r):return np.hypot(np.maximum(np.maximum(a+r-X,X-c+r),0),np.maximum(np.maximum(b+r-Y,Y-d+r),0))-r
    im[30:72,147:153]=OL;im[30:72,148:152]=(190,200,216);k=rr(x0,y0,x1,y1,22);im[k<2]=OL;v=.62-.0022*(X-x0)+.12*np.sin(Y/37+X/50)+.05*nz(16,3)-.18*(k>-6);im[k<0]=ramp(np.clip(v,0,.99),hx('3c5c80 6488ac 90b4d0 bcd8e8 e0f2f8 ffffff'),.8)[k<0]
    w=(k<-6)&(Y>y0+40+2*np.sin(X/14));im[w]=ramp(np.clip(v-.10,0,.99),hx('1c5a86 2c80b0 50a8d0 84ccea bce8f8 ecfcff'),.8)[w];q=rr(104,132,196,206,4);im[q<1.5]=OL;im[q<0]=(244,248,250);im[136:140,110:170]=(60,130,200);[im.__setitem__((slice(y,y+2),slice(110,150+(y*7)%34)),(150,160,184)) for y in(150,158,166,174,182,190)]
    im[(k<-10)&(np.abs(X-97)<2.2)&(Y<250)]=(255,255,255);im[268:290,140:160]=OL;im[268:288,142:158]=(220,230,240)
    k=rr(128,288,172,378,10);im[k<2]=OL;im[k<0]=ramp(np.clip(.52-.007*(X-128)+.03*nz(6,4),0,.99),hx('28507a 5488ac 8cbcd4 c0e2ee f0fcff'),.8)[k<0];w=(k<-3)&(Y>350);im[w]=(110,190,226);im[(k<-3)&(np.abs(Y-350)<1)]=(240,254,255);im[(k<-4)&(np.abs(X-134)<1.6)]=(255,255,255);im[288:304,146:154]=(210,224,236);im[378:520,145:155]=OL;im[378:520,147:153]=(160,214,236);im[378:520,148:149]=(255,255,255)
    return im,(im!=np.array([1,2,3])).any(-1)
def tubes():
    """two blood tubes on a rack, nothing written on them but a line"""
    L=[]
    for cap in((214,70,150),(226,60,70)):
        im=np.zeros((230,62,3),np.uint8);y,x=np.mgrid[0:230,0:62].astype(float);d=np.hypot(np.maximum(np.abs(x-31)-1,0),np.maximum(y-196,0)*1.);b=(d<21)&(y>40);u=(x-31)/21;v=.55-.35*u+.25*np.exp(-((u+.6)/.16)**2);g=ramp(np.clip(v,0,.99),hx('6a84a4 9cb8cc cce0ea f4fcff ffffff'),.7);im[b]=g[b];w=b&(y>84)&(d<19);im[w]=ramp(np.clip(v-.08,0,.99),hx('38040e 6a0c1a 9c1a28 c83438 f07a68'),.7)[w];im[b&(np.abs(y-84)<1.5)]=(240,130,120)
        q=b&(y>112)&(y<176)&(np.abs(x-31)<21);im[q]=(240,238,230);im[q&(y%9<2)&(x>17)&(x<44)&(y>120)&(y<166)]=(140,146,170);k=(np.abs(x-31)<25)&(y>6)&(y<50);c=np.array(cap)*(.62+.5*np.clip(.6-.5*u,0,1))[...,None]+30*(np.sin(x*1.6)>.2)[...,None]*(y>18)[...,None]*.5;im[k]=np.clip(c,0,255)[k];m=b|k;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=OL;im[b&(np.abs(x-16)<1.4)&(y>56)&(y<190)]=(255,255,255);L.append((im,o))
    return L
def theatre():
    v=.30+.45*np.exp(-(((X-150)/120)**2+((Y-190)/150)**2))+.03*nz(14,3);im=ramp(np.clip(v,0,.99),hx('062430 0c4250 1a6a74 3a9a9a 78c8bc c0ecdc f4fff6'),.95);k=((X%34<1)|(Y%34<1));im[k]=(im[k]*.86).astype(np.uint8)
    im[0:44,144:157]=OL;im[0:43,146:155]=(190,204,216)
    k=((X-150)/112)**2+((Y-66)/32)**2;im[k<1.07]=OL;im[k<1]=ramp(np.clip(.75-.003*(X-60)-.006*(Y-40),0,.99),WHT,.7)[k<1]
    for x,y in((84,66),(128,56),(172,56),(216,66),(106,80),(150,82),(194,80)):q=((X-x)/17)**2+((Y-y)/9.5)**2;im[q<1.25]=(214,180,100);im[q<1]=(255,250,220);im[q<.4]=(255,255,255)
    k=(Y>84)&(np.abs(X-150)<70+(Y-84)*.32)&(BB<.20*(1-(Y-84)/440));im[k]=np.minimum(255,im[k].astype(int)+[70,64,36]).astype(np.uint8);return im
def micro():
    """edge of the placenta over the wall. wall layer (with vessel mouths) + placenta layer (straightened; bent when drawn)"""
    yw=300+5*np.sin(X/31.)+2*np.sin(X/11.);d=Y-yw;v=.46+.13*np.sin(d/5.5+2*np.sin(X/37)+nz(20,3))+.07*np.sin(d/2.1+X/19)+.05*nz(1.3,5)-.0011*d;w=ramp(np.clip(v,0,.99),MYO,.85);k=(d>=0)&(d<26);c=F3.cells(H,W,13,10,hx('4a1626 7a3040 a85460 cc7c80 e6a8a0 f8d2c4 fff0e4'),(70,16,34),5)[0];w[k]=c[k];w[np.abs(d-26)<1.2]=(90,22,40);M_=[]
    for i,x0 in enumerate((52,112,172,236)):
        P=np.array([(x0,296),(x0+9,328),(x0-9,352),(x0+9,376),(x0-6,402),(x0+4,440),(x0,520)],float);P=bez([tuple(p) for p in P],10) if False else np.stack([np.interp(np.linspace(0,6,120),range(7),gaussian_filter(P[:,j],0.)) for j in(0,1)],1);P=gaussian_filter(P,(5,0),mode='nearest');P[0,1]=292
        q=cv2.polylines(np.zeros((H,W),np.uint8)+1,[P.round().astype(np.int32)],False,0,1);dt=cv2.distanceTransform(q,cv2.DIST_L2,5);r=11.+3.5*np.clip((330-Y)/40,0,1);k=(dt<r+5)&(d>-1);w[k]=(38,4,16);k=(dt<r+3.5)&(d>-1);w[k]=ramp(np.clip(.66-.05*(dt-r)+.1*np.sin(Y/2.5),0,.99),hx('7a1c28 a83438 d05a50 ee8c74 fcc4a8'),.8)[k];k=(dt<r)&(d>-2);w[k]=ramp(np.clip(.44-.03*dt+.08*nz(3,8),0,.99),hx('30040e 5a0a18 8a1420 b82830'),.8)[k];M_.append((P,x0))
    wm=(d>=0);w[(np.abs(d)<1.2)]=(60,8,24)
    pd=300-Y;lob=np.abs((((X+22*np.sin(pd/50.))/68.+.2)%1)-.5);co=F3.cells(H,W,17,14,PLC,(40,4,12),4)[0];g=ramp(np.clip(.42+.28*np.cos(lob*np.pi*.95)-.12+.05*nz(3,3)-.12*np.clip(1-pd/22,0,1),0,.99),PLC,.8).astype(float)*.5+co*.5
    for c0 in range(5):                                         # vessel trees inside each lobe
        x0=20.4+68*(c0)-34+20;r=np.random.default_rng(c0);
        def br(x,y,a,l,wd):
            if wd<1:return
            x2,y2=x+l*math.sin(a),y+l*math.cos(a);p=[np.array([(x,y),(x2,y2)]).round().astype(np.int32)];g_=g.astype(np.uint8).copy();cv2.polylines(g_,p,False,(60,8,24),int(wd)+2);cv2.polylines(g_,p,False,(226,104,92) if (c0+int(wd))%2 else (110,100,190),max(1,int(wd)));g[:]=g_
            for q in(-.5,.45):br(x2,y2,a+q*r.uniform(.7,1.3),l*.76,wd-1.3)
        br(x0,112,0,46,5.4)
    top=Y<112+4*np.sin(X/23.);k=top;g[k]=ramp(np.clip(.60+.10*np.sin(X/14.+Y/9)+.05*nz(2,3),0,.99),PLT,.8)[k];g[np.abs(Y-112-4*np.sin(X/23.))<1.2]=(70,24,40);k=Y<84+4*np.sin(X/23.);g[k]=ramp(np.clip(.30+.1*np.sin(Y/9+X/21),0,.99),WATR,.9)[k];g[np.abs(Y-84-4*np.sin(X/23.))<1.2]=(60,24,44)
    g[(lob>.478)&(Y>118)]=(40,4,14);bt=300-4*np.abs(np.sin(X/9.))-7*np.clip(lob-.38,0,1)/.12;pm=Y<bt;g[pm&(Y>bt-2.5)]=(34,4,12);return dict(wall=(w.astype(np.uint8),wm),plc=(g.clip(0,255).astype(np.uint8),pm),mouth=[p[1] for p in M_])
if __name__=='__main__':
    O=dict(probe=probe(),spec=speculum(),baby=[newborn(b) for b in(0,.5,1)],drip=drip(),tubes=tubes(),thea=theatre(),micro=micro());pickle.dump(O,open(AD+'props.pkl','wb'))
    m=O['micro'];a=m['wall'][0].copy();a[~m['wall'][1]]=(90,10,24);x,k=m['plc'];a[k]=x[k];t=O['thea'].copy();x,k=O['baby'][0];t[k]=x[k]
    show([rgba(*O['probe']),rgba(*O['spec']),t,rgba(*O['drip']),rgba(*O['tubes'][0]),a],D+'tmp/m.png',k=1.35,bg=(60,70,100))
