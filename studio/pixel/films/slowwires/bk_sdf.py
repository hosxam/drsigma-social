"""day box, tablet, nerve cells, pump, receptor, signpost"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowwires')
from r3 import *
import film3 as F3,time
from PIL import Image,ImageDraw
exec(open('/home/claude/px/vid/burningtoes/bk_props.py').read().split('def sp(')[1].join(['def sp(','']).split('def tablet')[0])
exec('def disc('+open('/home/claude/px/vid/burningtoes/bk_props.py').read().split('def disc(')[1].split('def bead')[0].replace('pal is WHT','1'))
SAGE=hx('0c2420 143a34 1e524a 2c6c60 40887a 5ea494 82beae a8d6c6 cceade ecfaf4 ffffff');IV=hx('3a2c30 5c4848 806860 a48a7c c4ac98 dcc8b2 eee0cc faf2e4 ffffff ffffff');APR=hx('5a2414 8a3c1e b85a2e da7e46 f0a068 fabe8c fed8b4 ffeed8 ffffff ffffff')
CEA=hx('1a0a3a 2e1458 48227a 66369a 8650b4 a472ca c098dc d8bcea eedcf6 fdf6ff');CEB=hx('3a0a24 5e1434 882446 b03c56 d05c68 e6847e f4aa9a fccebc ffeae0 ffffff');TLP=hx('03202c 063644 0c5260 18727e 30949a 58b4b0 8cd2c8 bceade e4faf4 ffffff')
A_='/home/claude/px/vid/slowwires/a/';T_='/home/claude/px/vid/slowwires/t/';t0=time.time()
SC=61;TI=-40;RB=rotm(TI,0,0);CP=1.70;RP=1.0
cell=lambda n:((-CP/2 if n<=7 else CP/2),3.0*RP-((n-1)%7)*RP)
def box():
    s=S();s.at(RB);s.box((0,0,-.32),(CP+.10,3.72,.40),.16,1)
    for n in range(1,15):x,y=cell(n);s.box((x,y,.0),(.72,.39,.52),.10,1,0,.0,1)
    for n in range(1,15):x,y=cell(n);s.box((x,y,-.56),(.72,.39,.04),.02,2,1)
    o=s.render(300,520,0,-.46,SC,9,.5);im,m=shade(o,{1:(IV,.35,1.0),2:(IV,.0,.52)},dz=.8,edge=.12,tint=.015*noise(520,300,1.2,3));return dict(im=im,m=m)
def digit(n):
    I=Image.new('L',(120,64),0);d=ImageDraw.Draw(I);d.text((60,33),str(n),font=F3.VT(64),fill=255,anchor='mm');return np.array(I)>100
def lid(n,a):
    """n number, a degrees open; hinge at the far edge"""
    s=S();h=np.array([0,.43,.10]);Q=rotm(-a,0,0);s.at(RB@Q,RB@(h-Q@h) );s.box((0,0,.12),(.79,.455,.07),.06,1);s.box((0,-.47,.10),(.16,.05,.05),.03,1,0,.03);s.cone((-.6,.45,.08),(.6,.45,.08),.055,.055,1,0,.03)
    o=s.render(150,190,0,.3,SC,6,.4);R_=RB@Q;T=RB@(h-Q@h);q=(o['P']-T)@R_;D=digit(n);u=((q[...,0]/.95)*60+60).astype(int).clip(0,119);v=(32-(q[...,1]/.50)*32).astype(int).clip(0,63);top=(o['m']>0)&(q[...,2]>.17);im,m=shade(o,{1:(SAGE,.30,.70)},dz=.8,edge=.12,ol=(8,20,22));k=top&D[v,u]&(np.abs(q[...,0])<.9);im[k]=(255,246,220);k2=top&np.roll(D,2,0)[v,u]&~k;im[k2]=(im[k2]*.55).astype(np.uint8);return dict(im=im,m=m)
# ------------------------------------------------ two nerve cells
def cells2(u):
    """u 0..5 : how many extra contacts have grown"""
    s=S();r=np.random.default_rng(8)
    def twig(p,q,ra,rb,mat,g,k=.10,w=.10,n=9,sd=0):
        rr=np.random.default_rng(sd);p,q=np.array(p,float),np.array(q,float);t=np.linspace(0,1,n)[:,None];c=p*(1-t)+q*t;o=gaussian_filter(rr.standard_normal((n,3)),(1.3,0))*w*3*np.sin(np.pi*t);c=c+o;s.chain(c,np.linspace(ra,rb,n),mat,g,k);return c
    # sending cell, up left
    s.ell((-1.05,2.65,0),(.62,.56,.5),1,0,.35)
    for i,(q,a) in enumerate((((-2.5,3.4,-.3),.17),((-2.3,2.1,.2),.15),((-1.5,3.9,.1),.16),((-.2,3.8,-.3),.15),((-2.4,1.2,-.4),.12))):
        c=twig((-1.05,2.65,0),q,a+.10,.05,1,0,.18,.10,9,i);twig(c[5],np.array(c[5])+np.array([(-.5,.6,.1),(-.6,-.5,.1),(.5,.5,0),(.8,.1,.1),(.3,-.6,0)][i]),.07,.03,1,0,.08,.05,7,40+i)
    ax=twig((-.75,2.30,.1),(-.10,.52,.35),.20,.10,1,0,.16,.05,12,20);s.ell((-.08,.34,.36),(.34,.26,.28),1,0,.16)
    # receiving cell, down right
    s.ell((1.0,-2.55,0),(.68,.60,.55),2,1,.35)
    D={}
    for i,(q,a) in enumerate((((-.30,-.52,.30),.20),((1.25,-.10,.0),.18),((2.5,-1.5,-.2),.17),((2.4,-3.5,.1),.16),((.2,-3.9,-.2),.17),((-1.2,-2.2,.0),.17))):D[i]=twig((1.0,-2.55,0),q,a+.10,.075,2,1,.20,.09,11,60+i)
    s.ell((-.12,-.22,.36),(.26,.17,.22),2,1,.12);s.chain([D[0][-1],(-.2,-.38,.33)],[.08,.09],2,1,.08)
    # new contacts: a twig from the sender and a spine from the receiver meet
    N=[(ax[8],D[1][8],.0),(ax[6],D[1][10],.1),(ax[9],D[5][8],.0),(ax[4],D[5][10],-.05),(ax[7],D[2][7],.15)]
    G=[]
    for i,(a,b,z) in enumerate(N):
        k=min(1,max(0,u-i))
        if k<=0:continue
        a,b=np.array(a),np.array(b);d=b-a;L=np.linalg.norm(d);d/=L;e=a+d*(L*(1-.0)-.42)*k+np.array([0,.10*np.sin(np.pi*k),z*k]);tw=twig(a,e,.085,.055,1,0,.08,.13,10,90+i);s.ell(e,(.17*k+.03,.15*k+.03,.15*k+.03),1,0,.07)
        f=b-d*.20*k;s.chain([b,f],[.05,.05],2,1,.05);s.ell(f,(.13*k+.02,.11*k+.02,.12*k+.02),2,1,.05);G.append((e+f)/2)
    o=s.render(300,520,0,0,60,7,.55);n=noise(520,300,1.1,5);im,m=shade(o,{1:(CEA,.35,1.),2:(CEB,.35,1.)},dz=.85,edge=.16,ol=(12,4,24),tint=.030*n,rim=.34);px=lambda p:(150+p[0]*60,260-p[1]*60);return dict(im=im,m=m,gap=px((-.10,.04)),new=[px(q) for q in G],soma=[px((-1.05,2.65)),px((1.,-2.55))],ax=[px(q) for q in ax],de=[px(q) for q in D[0]])
def pump(k,w=62,h=86,sc=21,a_=13):
    """serotonin transporter, twelve helices round one pocket. k -1 open to the gap (down) .. +1 open to the inside (up). front helices left out so the pocket shows"""
    s=S();a=k*a_
    for sd in(-1,1):
        s.at(rotm(0,0,-sd*a),(sd*.0,0,0));
        for i,(x,z,t) in enumerate(((.40,.42,4),(.78,.10,-5),(.74,-.40,6),(.34,-.62,-4),(.98,-.18,3),(.62,.52,-8))):
            if i==0:z=.30;x=.50
            p0=np.array([sd*x-sd*.02*t,-1.45,z]);p1=np.array([sd*x+sd*.02*t,1.45,z]);ts=np.linspace(0,1,24);c=p0+(p1-p0)*ts[:,None];ph=ts*2*np.pi*5+i;c=c+np.stack([.06*np.cos(ph),0*ph,.06*np.sin(ph)],1);s.chain(c,[.19]*24,1 if i%2 else 3,0,.05)
        for y in(-1.45,1.45):s.chain([(sd*.40,y,.30),(sd*.70,y*1.13,.35),(sd*.80,y,.05)],[.10,.10,.10],2,0,.06);s.chain([(sd*.74,y,-.4),(sd*.6,y*1.15,-.5),(sd*.34,y,-.6)],[.10,.10,.10],2,0,.06)
    o=s.render(w,h,0,0,sc,6,.5);im,m=shade(o,{1:(TLP,.45,1.),2:(TLP,.2,1.25),3:(TLP,.35,.86)},dz=.8,edge=.10,ol=(3,14,26));return dict(im=im,m=m)
def recep():
    s=S();s.at(rotm(24,0,0))
    for i in range(5):a=2*np.pi*i/5+.3;s.cone((.42*np.cos(a),-1.0,.42*np.sin(a)),(.50*np.cos(a),.9,.50*np.sin(a)),.24,.30,1,0,.06)
    s.cone((0,.3,0),(0,1.6,0),.20,.30,1,0,.05,1);o=s.render(46,64,0,0,17,6,.5);im,m=shade(o,{1:(hx('3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff6dc'),.45,1.)},dz=.8,edge=.12,ol=(30,8,10));return dict(im=im,m=m)
def post():
    s=S();s.cone((0,-4.6,0),(0,2.35,0),.22,.19,1);s.at(rotm(0,-8,2),(0,1.35,0));s.box((.1,0,.24),(2.25,.72,.09),.08,2,1);o=s.render(130,170,0,-1.05,24,6,.5);P=o['P'];g=.05*np.sin(P[...,1]*13+3*np.sin(P[...,0]*1.2)+3*noise(170,130,6,2));WD=hx('2a120a 4a2412 6c3a1e 90542e b07444 cc9862 e4bc8a f4dcb8 fff4e0 ffffff');im,m=shade(o,{1:(WD,.05,.80),2:(WD,.05,1.05)},dz=.8,edge=.10,tint=.02*noise(170,130,1.,4)+g,ol=(26,10,10));y=int(85-(1.35+1.05)*24);F3.txt(im,(68,y+1),'WEEK 6',F3.VT(32),(60,24,20),'mm');return dict(im=im,m=m)
from scipy.ndimage import gaussian_filter
if __name__=='__main__':
    A=sys.argv[1:]
    if 'box' in A:
        o=dict(box=box(),cells=[(150+cell(n)[0]*SC,260-(RB@np.array([*cell(n),0.]))[1]*SC-.46*SC) for n in range(1,15)]);print(time.time()-t0,flush=True);AN=[0,8,18,32,48,66,84,100];o['an']=AN;o['lid']={n:[lid(n,a) for a in AN] for n in range(1,15)};print(time.time()-t0,flush=True)
        o['tab']=[disc(74,74,23,-44+0*i,0,0,APR) for i in(0,)][0];o['spin']=[disc(74,74,23,-44+45*i,12*np.sin(i),i*9,APR) for i in range(8)];o['big']=disc(150,150,58,-40,0,-12,APR)
        pickle.dump(o,open(A_+'box.pkl','wb'));c=o['box']['im'].copy();c[~o['box']['m']]=(90,70,60)
        for n in(1,2,3,4,8,9,10,11,12,13,14):
            x,y=o['cells'][n-1];d=o['lid'][n][4 if n==9 else 7 if n==10 else 0];a,b=int(x-75),int(y-95-.3*SC);yy,xx=np.nonzero(d['m']);Yy=yy+b-int(-.3*SC)*0;Xx=xx+a;k=(Yy>=0)&(Yy<520)&(Xx>=0)&(Xx<300);c[Yy[k],Xx[k]]=d['im'][yy[k],xx[k]]
        show([c,rgba(o['tab']['im'],o['tab']['m']),rgba(o['big']['im'],o['big']['m'])]+[rgba(q['im'],q['m']) for q in o['spin'][:3]],T_+'box.png',1.6)
    if 'cells' in A:
        U=np.arange(0,5.01,.25) if 'q' not in A else (0,5);o=[]
        for u in U:o.append(cells2(float(u)));print(u,time.time()-t0,flush=True)
        if 'q' not in A:pickle.dump(o,open(A_+'cells.pkl','wb'))
        show([rgba(o[0]['im'],o[0]['m']),rgba(o[len(o)//2]['im'],o[len(o)//2]['m']),rgba(o[-1]['im'],o[-1]['m'])],T_+'cells.png',1.6,bg=(16,12,40))
    if 'pump' in A:
        o=dict(pump=[pump(k) for k in np.linspace(-1,1,9)],big=[pump(k,200,230,58) for k in np.linspace(-1,1,13)],rec=recep(),post=post());pickle.dump(o,open(A_+'syn.pkl','wb'));show([rgba(q['im'],q['m']) for q in(o['pump'][0],o['big'][4],o['pump'][8],o['rec'],o['post'])],T_+'pump.png',3,bg=(16,12,40));print(time.time()-t0)
