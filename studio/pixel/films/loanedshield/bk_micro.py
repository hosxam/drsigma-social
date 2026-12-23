"""virus (whole + cut open), the harmless surface piece, antibodies silver/gold, guards awake/asleep, syringes"""
from r3 import *
VENV=hx('14220a 2a4410 48701a 6e9c26 98c43a c2e060 e0f498 f6fed8 ffffff');KNOB=hx('4a0a30 86164e c22c6c ec5a8c fc92aa fecbd0 fff2f2')
CORE=hx('1c0c44 38207a 5c3cb4 8a68e0 b89cf6 dccefe f8f4ff');DNA=hx('5a3204 a86a10 e8a828 ffd85c fff2b0 ffffff');MEMB=hx('5a3a14 9a6c24 d2a040 f0cc74 fcecb4 ffffff')
SILV=hx('16203a 2e4062 526a92 7e98bc aac0da d0e0f0 eef6fc ffffff');GOLDA=hx('3c1c02 6e3c04 a86808 dc9a18 fcc83c ffe686 fffadc ffffff')
def fib(n):
    i=np.arange(n)+.5;p=np.arccos(1-2*i/n);t=np.pi*(1+5**.5)*i;return np.stack([np.cos(t)*np.sin(p),np.sin(t)*np.sin(p),np.cos(p)],1)
def virus(z,sc,R,n=42,kn=.13,cut=False):
    s=S();s.at(R)
    if not cut:
        s.ell((0,0,0),(.86,.86,.86),1,0)
        for q in fib(n):s.cone(q*.84,q*.97,.07,.07,2,1,.03);s.ell(q*1.02,(kn,kn,kn),2,1,.04)
    else:
        s.ell((0,0,0),(.90,.90,.90),1,0)
        for q in fib(n):
            if q[2]<.45:s.cone(q*.86,q*.99,.05,.05,2,1,.03);s.ell(q*1.04,(kn,kn,kn),2,1,.04)
        s.at(np.eye(3));s.box((0,0,1.05),(3,3,.75),.02,1,2,0,1)
        o=s.render(z,z,0,0,sc,4,.5);a=shade(o,{1:(VENV,.35,1.05),2:(KNOB,.4,1.15)},dz=.55,edge=.10,ol=(16,10,22))[0].astype(float)
        Yy,Xx=np.mgrid[0:z,0:z];X=(Xx-z/2)/sc;Y_=(z/2-Yy)/sc;rr=np.hypot(X,Y_);th=np.arctan2(Y_,X)+R[1,0]*2;cut_=(o['m']==1)&(o['P'][...,2]>.24);bb=np.tile(B8,(z//8+1,z//8+1))[:z,:z];lit=(-X*.5+Y_*.6)
        def put(k,v,p):q=p[np.clip((np.clip(v,0,.99)*len(p)+bb*.7).astype(int),0,len(p)-1)];a[k]=q[k]
        k=cut_;put(k&(rr>.66),.62+.22*np.cos(th*52)*(np.abs(rr-.76)>.03)-.45*(np.abs(rr-.76)<.022)+.12*lit,MEMB);put(k&(rr<=.66),.20+.10*noise(z,z,2,3)+.1*lit,hx('12200a 22380e 3a5a18 5a8226 84ac3c'))
        cr=.555+.020*np.cos(th*20);w=rr/np.maximum(cr,.1);put(k&(rr<cr),np.where(rr>cr-.12,.58+.24*np.cos(th*20)*((cr-rr)/.12)+.25*lit,.16+.1*lit+.05*noise(z,z,2,4)),CORE);e=k&(np.abs(rr-cr)<.012);a[e]=(20,8,44);e=k&(np.abs(rr-cr+.12)<.010);a[e]=(20,8,44)
        for tw in(0,1):
            q=.27+.040*np.cos(th*11+tw*math.pi);f=np.sin(th*11+tw*math.pi)>0;kk=k&(np.abs(rr-q)<.024)&((th%6.283)<(4.9 if tw else 7));put(kk,.45+.35*f+.3*lit,DNA)
        kk=k&(np.abs(rr-.27)<.04)&(np.abs(np.cos(th*22))<.16)&((th%6.283)<4.9);a[kk]=(255,214,120);return rgba(np.clip(a,0,255).astype(np.uint8),o['m']>0)
    o=s.render(z,z,0,0,sc,4,.5);return rgba(*shade(o,{1:(VENV,.35,1.05),2:(KNOB,.4,1.15),3:(MEMB,.1,1.),4:(CORE,.3,1.05),5:(CORE*.5,.1,.8),6:(DNA,.4,1.2)},dz=.55,edge=.16 if z<60 else .10,ol=(16,10,22)))
def piece(z,sc,R):
    s=S();s.at(R)
    for q in fib(11):s.ell(q*.52,(.36,.36,.36),2,0,.10)
    o=s.render(z,z,0,0,sc,4,.5);return rgba(*shade(o,{2:(KNOB,.4,1.15)},dz=.55,edge=.2,ol=(40,6,30)))
def Y(sc,z,pal,ang,fat=1.):
    s=S();s.at(rotm(12,-14,ang))
    for sg in(-1,1):
        s.chain([(sg*.10,.02,0),(sg*.34,.36,.04),(sg*.62,.80,.06)],[.13*fat,.18*fat,.20*fat],1,0,.10);s.ell((sg*.30,.52,.06),(.15*fat,.24*fat,.15*fat),1,0,.06,rot=(0,0,-sg*38));s.ell((sg*.66,.86,.05),(.17*fat,.17*fat,.17*fat),2,0,.05)
        s.chain([(sg*.09,-.06,0),(sg*.11,-.45,0),(sg*.10,-.88,0)],[.12*fat,.17*fat,.18*fat],1,0,.10)
    o=s.render(z,z,0,0,sc,4,.4);return rgba(*shade(o,{1:(pal,.4,1.1),2:(pal[1:],.4,1.3)},dz=.55,edge=.2,ol=tuple(int(c*.5) for c in pal[0])))
def guard(z,sc,ph,awake,cut=True):
    """white cell: ruffled coat, cut front shows the lobed nucleus. asleep: smooth, receptors folded flat, dim"""
    CO=hx('0c2030 163a50 245e74 3a869a 5cb0ba 90d4d0 c4f0e4 f0fffa ffffff') if awake else hx('0c1428 18243e 283a58 3c5474 54708e 748ea6 9cb2c2 c8d6de eaf2f4')
    NU=hx('16083a 2a1466 482a9a 6e4ecb 9a80ea c8b8fa f0eaff') if awake else hx('10082a 1e1444 32265f 4a3e7e 685e9c 9088ba c0bcd8')
    s=S();s.at(rotm(8,-10,3*math.sin(ph)));am=.055 if awake else .018
    s.ell((0,0,0),(.92,.88 if awake else .82,.80),1,0)
    for i,q in enumerate(fib(54)):r=.86+am*math.sin(ph+i*1.7);s.ell(q*r*np.array([1,.96 if awake else .90,.86]),(.17,.17,.17),1,0,.12)
    if cut:s.ell((.04,-.02,.86),(.66,.60,.50),3,0,.04,1);
    s.ell((.02,-.02,.22),(.42,.40,.34),2,6,.0)
    for q in fib(16):s.ell(np.array([.02,-.02,.22])+q*[.37,.35,.30],(.11,.11,.11),2,6,.08)
    q=fib(26)
    for i,p in enumerate(q):
        if p[2]<-.35 or p[2]>.62:continue
        t=np.cross(p,[0,0,1.]);t/=np.linalg.norm(t)+1e-6;b=np.cross(p,t)
        if awake:a0,a1=p*.94,p*1.22;s.cone(a0,a1,.045,.045,4,5,.02);[s.cone(a1,a1+p*.13+t*g*.13,.045,.055,4,5,.02) for g in(-1,1)]
        else:a0=p*.92*np.array([1,.94,.9]);a1=a0+b*.14+p*.05;s.cone(a0,a1,.04,.04,4,5,.02)
    o=s.render(z,z,0,0,sc,4,.5);m=o['m'];n=noise(z,z,2.2,5);return rgba(*shade(o,{1:(CO,.25,1.0),2:(NU,.25,1.05),3:(CO*.72,.05,.95),4:(GOLDA if awake else CO,.3,1.1)},dz=.7,edge=.14,tint=.03*n,ol=(6,12,24)))
def syr(fl,ang,full=1.,cap=False,sc=54,w=300,h=300):
    """tip points left before turning by ang; fluid colour palette fl"""
    GL=hx('2a4458 4a6e84 78a0b2 a6c8d2 cfe6ea eefafa ffffff');ME=hx('2a3040 566072 8894a4 bcc8d2 e6eef2 ffffff');PLU=hx('5a6678 8a98a8 b4c0cc d8e2e8 f4f8fa ffffff');RU=hx('0c0e18 1c2030 343a4e 565e74 868ea4')
    s=S();R=rotm(0,0,ang)@rotm(-18,0,0);s.at(R)
    s.cone((-2.35,0,0),(-1.42,0,0),.012,.026,3,0) if not cap else s.cone((-2.30,0,0),(-1.40,0,0),.09,.13,6,0)
    s.cone((-1.48,0,0),(-1.18,0,0),.09,.15,6,1);s.cone((-1.12,0,0),(1.10,0,0),.27,.27,1,2);s.ell((-1.08,0,0),(.16,.27,.27),1,2,.05)
    s.box((1.18,0,0),(.05,.52,.24),.04,4,3);e=-1.0+2.0*full;s.cone((e,0,0),(e+1.55,0,0),.10,.10,4,4) if e+1.5>1.2 else 0;s.ell((e+1.58,0,0),(.07,.34,.34),4,5)
    o=s.render(w,h,0,0,sc,5,.4);Q=o['P']@R;x,y=Q[...,0],Q[...,1];m=o['m'];b=m==1;m[b&(x<e)&(x>-1.12)]=2;m[b&(np.abs(x-e-.07)<.09)]=5
    tk=b&(np.abs(((x+1.0)*4)%1-.5)<.10)&(y<-.02)&(y>-.22);im,M=shade(o,{1:(GL,.5,1.1),2:(fl,.6,1.15),3:(ME,.5,1.3),4:(PLU,.3,1.1),5:(RU,.2,1.),6:(fl[1:],.4,1.1)},dz=.6,edge=.12,ol=(14,16,34));im[tk]=(20,30,50);return rgba(im,M)
if __name__=='__main__':
    if sys.argv[1]=='t':
        show([virus(151,62,rotm(20,30,0)),virus(201,86,rotm(10,-12,0),60,.10,True),virus(31,11.5,rotm(20,30,0),20,.2),virus(47,18,rotm(20,30,0),30,.16),piece(61,26,rotm(10,20,0)),Y(22,59,SILV,10),Y(22,59,GOLDA,-20),guard(141,54,0,1),guard(141,54,0,0),guard(61,22,0,1),syr(GOLDA,20,.9),syr(SILV,160,.9)],D+'w/mic.png',1,cols=6)
    else:
        O={};n=8;T=2*math.pi/n
        O['v']={r:[virus(int(2.62*r)|1,r,rotm(20+20*math.sin(i*T),40*math.cos(i*T),i*45),k,q) for i in range(n)] for r,k,q in((7,14,.24),(11.5,20,.20),(18,30,.16),(30,38,.14))};O['V']=[virus(201,72,rotm(14+6*math.sin(i*T),18+9*math.cos(i*T),4*math.sin(i*T)),46,.125) for i in range(n)];O['VC']=[virus(201,72,rotm(4*math.sin(i*T),4*math.cos(i*T),2*math.sin(i*T)),60,.105,True) for i in range(n)]
        O['p']={r:[piece(int(2.4*r)|1,r,rotm(20*math.sin(i*T),40*math.cos(i*T),i*45)) for i in range(n)] for r in(7,13,26)}
        for nm,p in(('s',SILV),('g',GOLDA)):O['y'+nm]={sc:[Y(sc,z,p,i*22.5,f) for i in range(16)] for sc,z,f in((7.5,21,1.15),(12,33,1.05),(22,59,1.))}
        O['G']={(a,sc):[guard(int(2.8*sc)|1,sc,i*T,a) for i in range(n)] for a in(0,1) for sc in(20,34,62)}
        O['syr']={k:{a:[syr(p,a,f) for f in fs] for a in an} for k,p,an,fs in(('g',GOLDA,(0,28,180-28,90,62),(.95,.5,.08)),('s',SILV,(0,28,180-28,90,118),(.95,.5,.08)))}
        pickle.dump(O,open(AD+'mic.pkl','wb'))
