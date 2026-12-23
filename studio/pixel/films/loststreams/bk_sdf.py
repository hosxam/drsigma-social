"""placenta cells, vesicles, grapes, the opened womb (10 sizes), drip"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loststreams')
from r3 import *
import film3 as F3,time
ramp=F3.ramp;lp=lambda a,b,k:a+(b-a)*k;t0=time.time();HERE_='/home/claude/px/vid/loststreams/t/'
def dump(n,o):pickle.dump(o,open(AD+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
VI=hx('1a0838 30105c 4a1c84 6630aa 844ccc a06ee4 bc94f4 d8bcfc f0e2ff ffffff');NU=hx('10041e 220a3a 38145a 542480 743ca4');GN=hx('0c0a1a 1e1a34 34304e 4e4a68 6c6886 8a88a2 aaa8bc cac8d4 e6e4ea ffffff')
def cell(sz,sc,ph,feet=1.,rot=0,seed=1,pal=VI):
    """round body, big nucleus, short crawling feet"""
    s=S();s.at(rotm(0,0,rot));r=np.random.default_rng(seed);s.ell((0,0,0),(1,.94,.9),1,0)
    for i in range(9):a=r.uniform(0,6.28);b=r.uniform(-.9,.9);s.ell((.72*math.cos(a)*math.cos(b),.70*math.sin(a)*math.cos(b),.62*math.sin(b)),(.42,.40,.40),1,0,.25)
    if feet>0:
        for i,a0 in enumerate((-.25,.75,2.0,3.05,4.15,5.1)):
            a=a0+.10*math.sin(ph+i*2);L=feet*(.20+.12*math.sin(ph+i*1.9))*(1.9 if i==4 else 1);u=np.array([math.cos(a),math.sin(a),0]);t=np.array([-u[1],u[0],0]);w=.16*math.sin(ph*1+i*1.3);s.chain([u*.75,u*(1+L*.5)+t*w*.5,u*(1.02+L)+t*w],[.36,.24,.17],1,0,.22);s.ell(u*(1.04+L)+t*w,(.20,.20,.17),1,0,.12)
    o=s.render(sz,sz,0,0,sc,4,.5);P=o['P']@rotm(0,0,rot);n=noise(sz,sz,max(1.1,sc/9),4,2);im,m=shade(o,{1:(pal,.75,1.10)},dz=.7,edge=9,ol=(16,4,30),tint=.05*n)
    d=np.hypot((P[...,0]+.06)/.52,(P[...,1]+.04)/.48);k=m&(d<1.14);im[k]=pal[2];k=m&(d<1);v=.62-.30*P[...,1]*0-.38*d+.10*(-P[...,0]+P[...,1])+.10*n;im[k]=ramp(np.clip(v,0,.99),NU,.7)[k]
    if sc>7:k=m&(np.hypot(P[...,0]-.10,P[...,1]-.02)<.15);im[k]=(214,150,250);k=m&(np.hypot(P[...,0]+.26,P[...,1]+.16)<.10);im[k]=(150,96,206)
    if sc>4:k=m&(((P[...,0]+.50)/.22)**2+((P[...,1]-.58)/.12)**2<1);im[k]=(255,250,255)
    return rgba(im,m)
def ves(R,kind,seed=0):
    """clear bubble (kind 0) or real grape (1) with bloom"""
    n=int(R*2+5)|1;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y)/R;z=np.sqrt(np.clip(1-d*d,0,1));lt=np.clip((-.50*x/R-.62*y/R+.60*z),0,1);q=noise(n,n,max(1.,R/7),seed+3,2)
    if kind==0:v=.30+.42*lt+.34*np.clip(d-.62,0,1)**1.0*1.2+.30*np.clip((x+y)/R*.7-.25,0,1)+.03*q;p=hx('5a1e34 8a3c50 b4667a d294a0 e8bcc0 f6dcd8 fff2ea ffffff')
    else:v=.10+.78*lt+.22*np.clip((x+y)/R*.7-.35,0,1)+.05*q;p=hx('16220a 2c4412 48701c 6c9c2a 98c440 c4e06c e8f4a8 fcfce0')
    im=ramp(np.clip(v,0,.99),p,.7);m=d<=1;im[m&(d>1-1.3/R)]=(70,16,40) if kind==0 else (18,30,8);k=np.hypot((x+R*.40)/(R*.24),(y+R*.46)/(R*.15))<1;im[k&m]=(255,255,255)
    if R>8:k=np.hypot((x-R*.42)/(R*.10),(y-R*.48)/(R*.10))<1;im[k&m]=(255,246,240) if kind==0 else (226,250,170)
    return rgba(im,m)
UT=hx('240a10 461620 6e2630 963c40 ba5a50 d47c64 e8a07e f6c4a0 fee0c6 fff4e6 ffffff');CUT=hx('38101a 641e2c 8e343c b25050 cc7062 e09480 f0b6a0 fad4be ffeadc fffaf4');CAV=hx('18060e 2e0c1a 48142a 661f38 86304a a84a60 c86c78 e49a98 f8ccc0')
def womb(k):
    """k 1 = stretched by the mole, 0 = its normal size, emptied"""
    s=S();rx,ry=lp(1.36,2.55,k),lp(1.12,2.35,k);cy=lp(.55,1.10,k);s.ell((0,cy,0),(rx,ry,lp(.95,2.0,k)),1,0);s.cone((0,cy-ry*.35,0),(0,-1.35,0),lp(1.02,1.75,k),.62,1,0,.6);s.cone((0,-1.3,0),(0,-2.25,0),.60,.74,1,0,.35);s.ell((0,-2.5,0),(.78,.36,.68),1,0,.2)
    for g in(-1,1):
        yy=cy+ry*.52;x0=rx*.80;s.chain([(g*x0,yy,-.05),(g*(x0+.45),yy+.28,-.1),(g*(x0+.95),yy+.30,-.15),(g*(x0+1.5),yy+.02,-.2),(g*(x0+1.75),yy-.45,-.2)],[.30,.18,.16,.19,.24],1,0,.2)
        r=np.random.default_rng(15+g)
        for i in range(8):a=-1+2*i/7;s.chain([(g*(x0+1.75+.12*a),yy-.45,-.2),(g*(x0+1.77+.28*a),yy-.72,-.15+.1*(i%2)),(g*(x0+1.75+.38*a),yy-.93+.1*r.random(),-.1)],[.12,.09,.06],4,0,.06)
        s.ell((g*(x0+.92),yy-.62,-.42),(.52,.34,.34),5,0,0,0,(0,0,18*g))
    s.box((0,0,2.),(6,6,2.0),.02,1,0,0,1)
    cx,cyy=lp(.66,1.92,k),lp(.70,1.72,k);s.ell((0,lp(.72,1.12,k),0),(lp(.30,1.92,k),lp(.55,1.72,k),lp(.30,1.3,k)),1,0,0,1);h_=min(1,k*3);[s.cone((g*lp(.66,.9,h_),lp(1.20,1.3,h_),0),(0,-.35,0),.15,.17,1,0,.05,1) for g in(-1,1)];s.cone((-.6,1.18,0),(.6,1.18,0),.16,.16,1,0,.12,1);s.cone((0,1.1,0),(0,0,0),.40,.18,1,0,.12,1);s.cone((0,lp(.4,.2,k),0),(0,-1.2,0),lp(.34,1.0,k),.13,1,0,.2,1);s.cone((0,-1.1,0),(0,-3.2,0),.12,.14,1,0,.08,1)
    o=s.render(300,520,0,-.05,46,7,.6);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(520,300,1.3,3,3.);n2=noise(520,300,8,5);n3=noise(520,300,2.6,7)
    flat=(z>-.035)&(o['N'][...,2]>.93);face=(m==1)&flat;w_=np.where(y>-.9,lp(.80,2.1,k)*np.sqrt(np.clip(1-((y-lp(.72,1.12,k))/lp(.95,2.4,k))**2,.02,1))+.12,.30);w_=np.maximum(w_,np.where(y>-.9,.28+.62*np.clip((y+.4)/1.6,0,1),0));cav=(m==1)&~face&(z<0)&(np.abs(x)<w_)&(y<lp(1.5,2.95,k));cav|=(m==1)&(np.abs(x)<.17)&(y<-1.0)&~face
    m2=m.copy();m2[face]=2;m2[cav]=3;o['m']=m2;e=np.sqrt((x/rx)**2+((y-cy)/ry)**2);a=np.arctan2(y-cy,x);ti=.075*np.sin(e*rx*17+1.6*np.sin(a*6)+n2*.9)+.03*np.sin(a*34+e*9)+.04*n1;ti=np.where(y<-1.2,.05*np.sin(np.abs(x)*40+n2)+.03*n1,ti)
    im,M=shade(o,{1:(UT,.40,1.0),2:(CUT,0,.78),3:(CAV,.35,1.0),4:(UT,.5,1.05),5:(hx('3a2c30 60525a 8a7880 b0a09e ccbeb4 e4d8ca f4ece0 ffffff'),.3,.95)},dz=.8,edge=.25,bump=np.where(cav,.014*n3+.010*np.sin(x*9+n2*1.2),0),tint=np.where(face,ti,np.where(cav,.05*n3,.03*np.sin(x*9+n2))))
    dc=cv2.distanceTransform((~cav).astype(np.uint8),cv2.DIST_L2,3);lin=face&(dc<4.4);im[lin]=ramp(np.clip(.70-.06*dc+.08*n1,0,.99),hx('8a2444 c04c60 e88088 fab0a8 ffd8cc fff2ea'),.8)[lin];q=face&(np.abs(dc-5)<.7);im[q]=(96,22,44)
    c=dict(im=rgba(im,M),cav=cav,c=(150,260-(lp(.72,1.12,k)+.05)*46),r=(cx*46,cyy*46),os=(150,260+2.2*46));return c
SV=hx('0c1420 1c2c40 344c66 54748e 7c9cb0 a8c2ce d2e2e6 f4fafa ffffff ffffff')
def bag():
    s=S();s.box((0,0,0),(1.28,1.75,.42),.34,1,0);s.box((0,2.0,0),(.62,.30,.12),.10,1,0,.25);s.cone((0,2.08,.5),(0,2.08,-.5),.15,.15,1,0,0,1);s.cone((0,-1.75,0),(0,-2.35,0),.20,.15,2,1);s.cone((-.55,-1.7,0),(-.55,-2.1,0),.15,.13,2,1)
    o=s.render(190,270,0,0,56,4,.5);P=o['P'];x,y=P[...,0],P[...,1];liq=y<1.05;n=noise(270,190,7,4);im,m=shade(o,{1:(SV,.9,.95),2:(hx('10202c 204456 387088 5c9cb0 90c8d2 c8ecee ffffff'),.8,1.)},dz=.7,edge=.2,ol=(8,14,26),tint=.05*n)
    k=m&(o['m']==1)&liq;a=ramp(np.clip(.34+.42*np.clip(o['N']@LK,0,1)+.05*n+.18*np.exp(-((x+.95)/.12)**2),0,.99),hx('3a2404 6e4a0a a87812 d8a626 f4cc50 fce68e fffad0'),.8);im[k]=a[k];q=m&(np.abs(y-1.05)<.035)&(o['m']==1);im[q]=(255,250,210)
    q=m&(np.abs(x)<.72)&(np.abs(y-.02)<.60)&(o['m']==1);im[q]=(246,244,234);q2=q&((np.abs(x)>.69)|(np.abs(y-.02)>.57));im[q2]=(40,50,70);q=q&(y>.32)&~q2;im[q]=(102,48,170)
    for i,yy in enumerate((.10,-.10,-.30)):q=m&(np.abs(x)<(.52,.40,.46)[i])&(np.abs(y-yy)<.03);im[q]=(150,150,164)
    for i in range(7):q=m&(x>.92)&(x<(1.12 if i%2 else 1.02))&(np.abs(y-(.85-i*.36))<.022);im[q]=(60,40,30)
    return rgba(im,m)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'cell' in A:
        O=dict(big=[cell(181,44,i/12*2*np.pi) for i in range(12)],mid=[cell(75,17,i/12*2*np.pi) for i in range(12)],sml=[cell(41,9.2,i/12*2*np.pi) for i in range(12)],tin=[cell(19,5.,i/6*2*np.pi) for i in range(6)],rnd=cell(41,11,0,0),rmid=cell(61,18,0,0),dead=[cell(41,11*q,0,0,pal=GN) for q in(.95,.75,.5)],icon=cell(17,6.2,0,0),ghost=cell(17,6.2,0,0,pal=GN));dump('cell',O);show([O['big'][0],O['big'][6],O['mid'][0],O['mid'][4],O['sml'][0],O['tin'][0],O['rnd'],O['icon'],O['ghost'],O['dead'][0]],HERE_+'cell.png',k=2.4,bg=(44,38,18))
    if 'ves' in A:
        R=[2.5,3.5,5,7,9,12,16,21,28];O=dict(R=R,v=[[ves(r,k,i) for i,r in enumerate(R)] for k in(0,1)]);dump('ves',O);show(O['v'][0]+O['v'][1],HERE_+'ves.png',k=3,bg=(60,12,30))
    if 'womb' in A:
        O=[womb(k) for k in np.linspace(0,1,9)];dump('womb',O);show([O[0]['im'],O[4]['im'],O[8]['im']],HERE_+'womb.png',k=1.6,bg=(52,44,18))
    if 'bag' in A:O=bag();dump('bag',O);show([O],HERE_+'bag.png',k=2.4,bg=(52,44,18))
