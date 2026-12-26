"""red cells, dividing rods, grown-up guards (amber, armed), brand-new guards (small, pale, smooth), sugar, props"""
import sys;sys.path.insert(0,'/home/claude/px/vid/nobarking')
from r3 import *
RBC=hx('30040e 5e0a18 921624 c42a34 e44e48 f4826c fcb49c ffe0d0');BAC=hx('0e2408 1e4a10 3a7a1c 62a82c 94d048 c6ec80 ecfcc4 ffffff');BAD=hx('0a1c14 14402c 1e6440 2e8c54 54b870')
AM=hx('3a1204 6e2a06 a84c0a dc7a18 f8a83a fed070 feeab4 fffaea ffffff');NUC=hx('2a0a3a 4e1a66 7a3096 a854bc cc88d4 ecc4ee fff0ff')
PA=hx('283450 44587a 6884a4 94b0c8 bcd4e2 dceaf2 f2f9fc ffffff');NP=hx('38305e 564c86 7a70aa a49ccb ccc6e4 eeeaf8')
GOL=hx('5a2c02 965408 d08a14 f6bc34 ffe070 fff6b8 ffffff')
def fib(n):i=np.arange(n)+.5;p=np.arccos(1-2*i/n);t=np.pi*(1+5**.5)*i;return np.stack([np.cos(t)*np.sin(p),np.sin(t)*np.sin(p),np.cos(p)],1)
def rbc(sc,R):
    z=int(sc*2.5)|1;s=S();s.at(R)
    for i in range(18):a=i/18*2*math.pi;s.ell((.68*math.cos(a),.68*math.sin(a),0),(.32,.32,.27),1,0,.10)
    s.ell((0,0,0),(.62,.62,.13),1,0,.16);o=s.render(z,z,0,0,sc,3,.5);return rgba(*shade(o,{1:(RBC,.25,1.05)},dz=.6,edge=.3,ol=(30,2,10)))
def rod(sc,q,ph,dead=0.):
    """q 0 one rod .. 1 two rods just apart; lies along x"""
    h=int(sc*3.0)|1;w=int(sc*5.6)|1;s=S();s.at(rotm(14+8*math.sin(ph),0,0));L=.62+.62*q;gap=max(0,q-.72)/.28
    for g in(-1,1):s.cone((g*(.10*gap+.42*max(0,q-.5)*2*.9 if q>.5 else 0),0,0),(g*L*1.12,.05*math.sin(ph+g),0),.44-(.20*max(0,q-.45)/.55 if q>.45 else 0) if gap<.02 else .40,.44,1,0 if gap<.02 else (1 if g>0 else 2),.12)
    for g in(-1,1):s.ell((g*L*.66,.02,0),(.42,.455,.455),1,0 if gap<.02 else (1 if g>0 else 2),.1)
    r=np.random.default_rng(3)
    for i in range(26):
        x=r.uniform(-L*1.4,L*1.4);a=r.uniform(-1.5,1.5)+math.pi/2*(1 if i%2 else -1);p=np.array([x,.40*math.sin(a)*1.0,.40*math.cos(a)]);s.cone(p,p*np.array([1,1.75,1.75])+np.array([.05*math.sin(ph+i),0,0]),.030,.018,2,5,.02)
    o=s.render(w,h,0,0,sc,3,.4);n=noise(h,w,1.5,2);return rgba(*shade(o,{1:(BAC,.4,1.08),2:(BAC[1:6],.1,1.)},dz=.6,edge=.4,tint=.05*n,ol=(8,24,10)))
def guard(sc,ph):
    z=int(sc*3.1)|1;s=S();s.at(rotm(8,-10,4*math.sin(ph)));s.ell((0,0,0),(.92,.88,.80),1,0)
    for i,q in enumerate(fib(46)):s.ell(q*(.84+.10*math.sin(ph+i*1.7))*np.array([1,.96,.86]),(.19,.19,.19),1,0,.14)
    for g,a in enumerate((20,95,170,240,310)):
        a=math.radians(a+7*math.sin(ph+g));d=np.array([math.cos(a),math.sin(a),.1]);s.cone(d*.8,d*(1.18+.10*math.sin(ph*1+g*2)),.24,.12,1,0,.14)
    s.ell((.04,-.02,.86),(.62,.56,.46),3,0,.04,1)
    for p,r in(((-.24,.14,.28),.27),((.12,.22,.30),.25),((.28,-.10,.28),.26),((-.02,-.24,.26),.22)):s.ell(p,(r,r,r),2,6,.12)
    o=s.render(z,z,0,0,sc,4,.5);return rgba(*shade(o,{1:(AM,.25,1.0),2:(NUC,.3,1.05),3:(AM*.8,.05,.95)},dz=.7,edge=.14,tint=.04*noise(z,z,2,5),ol=(40,12,6)))
def newg(sc,ph):
    """small, smooth, big plain nucleus, two dot-like closed creases: still asleep"""
    z=int(sc*2.6)|1;s=S();s.at(rotm(8,-10,5*math.sin(ph)));s.ell((0,0,0),(.92+.02*math.sin(ph),.92-.02*math.sin(ph),.85),1,0);s.ell((.02,.0,.90),(.70,.66,.50),3,0,.05,1);s.ell((.02,-.02,.22),(.58,.55,.42),2,6)
    o=s.render(z,z,0,0,sc,4,.5);return rgba(*shade(o,{1:(PA,.35,1.0),2:(NP,.3,1.05),3:(PA*.9,.05,.95)},dz=.7,edge=.14,ol=(24,30,56)))
def cube(sc,R):
    z=int(sc*2.6)|1;s=S();s.at(R);s.box((0,0,0),(.62,.62,.62),.10,1,0);o=s.render(z,z,0,0,sc,3,.4);return rgba(*shade(o,{1:(GOL,.6,1.15)},dz=.6,edge=.4,ol=(70,34,4)))
GLS=hx('1c3448 34586e 5a8aa0 8cb8c8 bcdce4 e4f6f8 ffffff');BLD=hx('2a020c 560818 8c1024 b81e30 da4246 f47a6c');RUB=hx('0a2440 124078 1c62b0 3c8cdc 80bcf4 d0e8fe ffffff');WHT=hx('5a6078 8a90a8 b4bac8 d6dae4 eef0f6 ffffff ffffff');BRO=hx('5a3a08 946414 c89430 eabf58 fae49c fff8d8 ffffff')
def bottle(sc,fill,w=120,h=230):
    """culture bottle: clear shoulders, amber broth, blue cap; fill = blood in it 0..1"""
    s=S();s.at(rotm(8,0,0));s.cone((0,-1.5,0),(0,.35,0),.80,.80,1,0);s.ell((0,.42,0),(.80,.50,.80),1,0,.06);s.cone((0,.7,0),(0,1.22,0),.33,.33,1,0,.12);s.cone((0,1.24,0),(0,1.52,0),.43,.43,2,1);s.cone((0,1.50,0),(0,1.58,0),.24,.24,3,2)
    s.box((0,-2.36,0),(3,.55,3),.02,1,0,.0,1);o=s.render(w,h,0,-.18,sc,4,.4);Q=o['P'];x,y=Q[...,0],Q[...,1];m=o['m'].copy();b=m==1;lv=-.10+.22*fill;m[b&(y<lv)]=4;red=b&(y<lv)&(noise(h,w,7,4)*.35+(lv-y)*.35<fill*1.3-.12);m[red]=5;lab=b&(y>-1.42)&(y<-.62)&(np.abs(x)<.62);m[lab]=6
    im,M=shade(dict(o,m=m),{1:(GLS,.6,1.1),2:(RUB,.4,1.1),3:(WHT[:4],.1,.9),4:(BRO,.5,1.05),5:(BLD,.5,1.1),6:(WHT,.1,1.05)},dz=.6,edge=.15,ol=(16,16,34))
    k=b&(np.abs(x+.50)<.05)&(y>-1.4)&(y<.35);im[k]=(255,255,255)
    for i,yy in enumerate((-.82,-1.0,-1.18)):k=lab&(np.abs(y-yy)<.030)&(np.abs(x+.08*i)<.42-.08*i);im[k]=(110,120,150)
    return rgba(im,M)
def bag(sc,w=130,h=190):
    s=S();s.at(rotm(4,-8,0));s.box((0,0,0),(.92,1.35,.20),.18,1,0);s.ell((0,-.15,.02),(.86,1.10,.42),1,0,.25);s.box((0,1.42,0),(.55,.14,.08),.06,1,0,.08);s.ell((0,1.44,0),(.16,.08,.4),1,0,.02,1);s.cone((0,-1.35,0),(0,-1.75,0),.12,.10,3,2);s.cone((.42,-1.35,0),(.42,-1.55,0),.09,.09,2,3)
    o=s.render(w,h,0,-.12,sc,4,.4);Q=o['P'];x,y=Q[...,0],Q[...,1];m=o['m'].copy();b=m==1;m[b&(y<.82)]=4;lab=b&(np.abs(y+.08)<.50)&(np.abs(x+.02)<.66);m[lab]=6
    im,M=shade(dict(o,m=m),{1:(GLS,.6,1.1),2:(RUB,.4,1.),3:(WHT,.3,1.1),4:(hx('0e4a56 187888 34a6ae 6cd0cc aeeee4 e6fffa ffffff'),.6,1.1),6:(WHT,.1,1.05)},dz=.6,edge=.15,ol=(14,20,38));k=lab&(y>.26);im[k]=(20,150,138);return rgba(im,M)
def chamber(sc,w=60,h=130):
    s=S();s.at(rotm(8,0,0));s.cone((0,.9,0),(0,-.8,0),.42,.42,1,0);s.cone((0,1.2,0),(0,.95,0),.16,.40,2,1);s.cone((0,-.8,0),(0,-1.15,0),.40,.14,2,2);o=s.render(w,h,0,0,sc,4,.4);y=o['P'][...,1];m=o['m'].copy();m[(m==1)&(y<-.25)]=4;return rgba(*shade(dict(o,m=m),{1:(GLS,.6,1.1),2:(WHT,.3,1.05),4:(hx('0e4a56 187888 34a6ae 6cd0cc aeeee4 e6fffa ffffff'),.6,1.1)},dz=.6,edge=.15,ol=(14,20,38)))
def feed(sc,bub,w=170,h=290):
    """feeding bottle seen from the side, teat at the bottom left; turned in the film"""
    s=S();s.cone((0,-.2,0),(0,2.6,0),.62,.62,1,0);s.ell((0,2.62,0),(.62,.22,.62),1,0,.1);s.box((0,-.42,0),(.72,.24,.72),.14,2,1);s.ell((0,-.70,0),(.52,.32,.52),3,2,.05);s.cone((0,-.90,0),(0,-1.42,0),.27,.17,3,2,.20)
    o=s.render(w,h,0,.85,sc,4,.4);Q=o['P'];x,y=Q[...,0],Q[...,1];m=o['m'].copy();b=m==1;m[b&(y<2.0+.10*x)]=4
    im,M=shade(dict(o,m=m),{1:(GLS,.6,1.1),2:(hx('4a1c4e 74307a a04ca6 c878ca e6aee6 fae0fa ffffff'),.4,1.05),3:(hx('6a3a20 a06a3c cc985c ecc48c fce6c0 fffaf0'),.4,1.05),4:(WHT,.3,1.05)},dz=.6,edge=.15,ol=(24,14,36))
    for i in range(6):k=b&(np.abs(y-.3*i-.2)<.022)&(x>.12)&(x<.42);im[k]=(200,90,160)
    r=np.random.default_rng(9)
    for i in range(9):
        cx,p=r.uniform(-.42,.42),(r.uniform()+bub)%1
        if bub>=0:k=(m==4)&(np.abs(np.hypot(x-cx,y-(-.1+2.05*p))-.10)<.032);im[k]=(120,160,210)
    return rgba(im,M)
if __name__=='__main__' and 'feed' in sys.argv:
    O=pickle.load(open(AD+'mic.pkl','rb'));O['feed']=[feed(44,i/8) for i in range(8)]+[feed(44,-1)];pickle.dump(O,open(AD+'mic.pkl','wb'));show([O['feed'][0]],D+'t/feed.png');sys.exit()
if __name__=='__main__':
    O={};n=8;T=2*math.pi/n
    if 't' in sys.argv:
        show([rbc(14,rotm(50,20,0)),*[rod(12,q,0) for q in(0,.35,.6,.8,1)],guard(40,0),newg(22,0),cube(10,rotm(30,40,10)),bottle(52,0),bottle(52,.9),bag(52),chamber(36),feed(44,.2)],D+'t/mic.png',1.4,bg=(110,30,50),cols=7);sys.exit()
    O['r']={s_:[rbc(s_,rotm(60*math.sin(i*T)+20,50*math.cos(i*T),i*45)) for i in range(n)] for s_ in(7,10,14)}
    O['b']=[[rod(11,q,i*math.pi/2) for i in range(4)] for q in np.linspace(0,1,9)];O['B']=[[rod(26,q,i*math.pi/2) for i in range(4)] for q in np.linspace(0,1,9)]
    O['g']={s_:[guard(s_,i*T) for i in range(n)] for s_ in(18,27)};O['n']=[newg(17,i*T) for i in range(n)];O['c']={s_:[cube(s_,rotm(30+20*math.sin(i*T),i*45,20)) for i in range(n)] for s_ in(6,9)}
    O['bot']=[bottle(56,q) for q in np.linspace(0,1,8)];O['bag']=bag(50);O['ch']=chamber(40);O['feed']=[feed(44,i/8) for i in range(8)]+[feed(44,-1)]
    pickle.dump(O,open(AD+'mic.pkl','wb'));print('ok')
