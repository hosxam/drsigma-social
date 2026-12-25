"""nerve cells with Lewy bodies inside, the gap with its cups, the tablets"""
from r3 import *
import time;t0=time.time();T_=D+'t/'
CORT=hx('1a0826 34103e 561c52 7e2c60 a8426a cc5e70 e88478 f6ac88 fccfa6 ffeccc ffffff')
NIGR=hx('08142a 102444 1a3a62 285684 3a76a4 5698c0 7ebad6 a8d6e6 d0ecf2 eefafc ffffff');PIG=hx('0a0408 160a0e 241216 36201e 4a302a 6a4a3c 947060')
LEW=hx('4a2a5a 7a4a86 a874aa cc9ec6 e6c4dc f6e0ec fff4f8 ffffff');HAL=hx('8a5a94 b080b4 d0a6cc e6c8e0 f4e0ee fff4fa');INS=hx('140418 260a28 3e1438 5a224a 7a345c 9a4c6c ba6a7e');NUC=hx('2a1450 44247a 623aa0 8458c0 a880d8 c8a8ea e4d0f8 f8f0ff')
INB=hx('040a18 0a1630 12264a 1c3a66 2a5282 3e6e9e 5c8eb8')
def neuron(kind,n,w=300,h=520,sc=66.,cy=0.,seed=5,grow=1.):
    """cut-open cell body: n Lewy bodies inside. kind c pyramid cell of the cortex, m movement cell with dark pigment"""
    r=np.random.default_rng(seed);s=S();c=kind=='c'
    if c:
        s.ell((0,0,0),(1.28,1.45,.95),1,1,.30);s.chain([(0,1.0,0),(.05,2.0,0),(-.05,3.0,.05),(.1,4.6,0)],[.62,.34,.25,.20],1,1,.35)
        B=[(-60,2.6),(205,2.7),(228,2.6),(-28,2.5),(172,2.2)]
    else:
        s.ell((0,0,0),(1.50,1.22,.95),1,1,.30,0,(0,0,12));B=[(35,2.7),(78,2.5),(140,2.7),(188,2.6),(-22,2.6),(236,2.4)]
    for i,(a,L) in enumerate(B):
        a=np.radians(a);nn=10;u=np.linspace(0,1,nn);bd=r.uniform(-.5,.5);p=np.stack([np.cos(a+bd*u)*(.8+L*u),np.sin(a+bd*u)*(.8+L*u),r.uniform(-.4,.2)*u],1);s.chain([tuple(q) for q in p],list(np.interp(u,[0,.2,1],[.50,.27,.10])),1,1,.22)
        for f,sg in((5,1),(7,-1)):
            d=p[f]-p[f-1];d/=np.linalg.norm(d);e=np.array([-d[1],d[0],0])*sg;s.chain([tuple(p[f]+(d*.7+e*.8)*L*.34*t) for t in np.linspace(0,1,5)],list(np.linspace(.15,.05,5)),1,1,.10)
    s.chain([(0,-1.0,0),(.15,-2.0,.05),(-.05,-3.2,.05),(.1,-4.8,0)],[.36,.17,.14,.14],1,1,.20)
    # window cut in the front wall, then the inside
    s.ell((0,-.02,1.05),(.98,1.06,.72) if c else (1.16,.88,.72),5,1,.06,1)
    rx,ry_=((.98,1.06) if c else (1.16,.88));fl=lambda x,y:1.05-.72*np.sqrt(max(0,1-(x/rx)**2-((y+.02)/ry_)**2))
    zn=fl(.42,.42)+.12;s.ell((.42,.42,zn),(.38,.36,.30),3,2);s.ell((.50,.50,zn+.25),(.12,.11,.10),4,2)
    P=[(-.40,-.34,.44,.36),(.42,-.50,.42,.27),(-.46,.46,.36,.22),(.02,-.02,.44,.15)][:n]
    for x,y,z,rd in P:s.ell((x,y,fl(x,y)+rd*grow*.75),(rd*grow,rd*grow,rd*grow),6,3)
    if not c:
        for i in range(130):
            a=r.uniform(0,6.283);b=np.sqrt(r.uniform(.05,.95));x,y=1.02*b*np.cos(a),.74*b*np.sin(a)
            if min([np.hypot(x-.42,y-.42)-.40]+[np.hypot(x-q[0],y-q[1])-q[3]*1.12 for q in P])<.03:continue
            s.ell((x,y,fl(x,y)+.015),(.062,.062,.055),7,3)
    o=s.render(w,h,0,cy,sc,6,.6);m=o['m'];X,Y=o['P'][...,0],o['P'][...,1]
    # palettes; halo ring round each body
    pal=CORT if c else NIGR;ti=.05*noise(h,w,3,seed)+.03*noise(h,w,1,seed+1)
    im,mk=shade(o,{1:(pal,.35,1.),5:(INS if c else INB,.2,1.),3:(NUC,.4,1.),4:(LEW,.5,1.),6:(LEW,.75,1.12),7:(PIG,.5,1.)},dz=.85,edge=.16,ol=(16,4,24) if c else (4,8,26),tint=ti,rim=.34)
    px=[(w/2+x*sc,h/2-(y-cy)*sc,rd*sc) for x,y,z,rd in P];yy,xx=np.mgrid[0:h,0:w];bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    for x,y,rd in px:
        q=np.hypot(xx-x,yy-y)/rd;k=(m!=6)&(m>0)&(q<1.24*max(grow,.5))&(q>.95*grow)&(m!=3)&(m!=4);im[k&(bb<.62)]=(244,206,232);k=(m==6)&(q>.62*grow)&(q<.70*grow)&(bb<.6);im[k]=(196,140,190);k=(m==6)&(np.abs(np.sin(np.arctan2(yy-y,xx-x)*9))<.22)&(q>.72*grow)&(q<.95*grow)&(bb<.6);im[k]=(214,164,208)
    return dict(im=im,m=mk,px=px)
GLD=hx('3a1a04 663008 96500c c07416 de9a26 f0be44 fadb74 fef0b0 fffbe0');CUPP=hx('04141e 08283a 0e4258 166078 228096 3aa2b0 62c2c6 96dcd8 c8f0ea f0fcfa');MEMB=hx('220a30 3c144a 5a2262 7c347a a04c90 c06aa2 da90b4 eeb8ca fadce2 fff4f4')
def cups(w=300,h=250,sc=40.):
    """next cell: bumpy surface with four cups standing in it"""
    s=S();s.at(rotm(20,0,0));s.box((0,-2.2,0),(4.6,1.0,1.8),.5,1);r=np.random.default_rng(4)
    for i in range(46):x,z=r.uniform(-4,4),r.uniform(-1.,1.75);s.ell((x,-1.25,z),(r.uniform(.25,.55),.16,r.uniform(.2,.4)),1,1,.18)
    X=(-2.1,-.7,.7,2.1)
    for x in X:
        s.cone((x,-1.4,.7),(x,-.55,.7),.22,.20,2,2,.05);s.cone((x,-.50,.7),(x,.42,.7),.40,.66,2,2,.12);s.cone((x,-.12,.7),(x,1.05,.7),.32,.60,3,2,.04,1)
    o=s.render(w,h,0,-.55,sc,6,.5);im,m=shade(o,{1:(MEMB,.3,1.),2:(CUPP,.5,1.),3:(CUPP,.2,.55)},dz=.85,edge=.12,ol=(10,4,22),tint=.04*noise(h,w,2,3),rim=.3);R=rotm(20,0,0);q=[R@np.array([x,.42,.7]) for x in X];return dict(im=im,m=m,top=[(w/2+p[0]*sc,h/2-(p[1]+.55)*sc) for p in q],bot=[(w/2+x*sc,h/2-((R@np.array([x,-.25,.7]))[1]+.55)*sc) for x in X],sc=sc)
def end_(w=300,h=210,sc=40.):
    """end of the dopamine cell, a rounded foot hanging from the top"""
    s=S();s.chain([(0,3.6,0),(.05,2.4,0),(0,1.5,0)],[.55,.62,.95],1,1,.4);s.ell((0,.25,0),(2.75,1.05,1.0),1,1,.75);s.ell((0,.15,1.05),(2.1,.66,.55),2,1,.10,1)
    r=np.random.default_rng(8);V=[(-1.35,.15),(-.55,.38),(.25,.02),(1.1,.32),(-.6,-.22),(1.55,-.08)]
    for x,y in V:s.ell((x,y,.62),(.30,.28,.26),3,2)
    o=s.render(w,h,0,1.35,sc,6,.5);im,m=shade(o,{1:(NIGR,.35,1.),2:(INB,.1,1.),3:(hx('2a3a5a 4a6484 7492ac a4c0d0 d2e4ea f6fcfc'),.5,1.)},dz=.85,edge=.12,ol=(4,8,26),tint=.04*noise(h,w,2,5),rim=.3);return dict(im=im,m=m,ves=[(w/2+x*sc,h/2-(y-1.35)*sc) for x,y in V])
exec('def disc('+open('/home/claude/px/vid/burningtoes/bk_props.py').read().split('def disc(')[1].split('def bead')[0].replace('pal is WHT','1'))
WHT=hx('4a4a62 74748c 9c9cb2 c0c0d0 dcdce6 f0f0f4 ffffff ffffff')
if __name__=='__main__':
    qk='q' in sys.argv;o={}
    o['c']=[neuron('c',4,grow=g) for g in((1.,) if qk else (.35,.55,.75,.9,1.))];print(time.time()-t0,flush=True);o['m']=[neuron('m',4,grow=g) for g in((1.,) if qk else (.5,1.))];o['cups']=cups();o['end']=end_();o['tab']=[disc(80,80,28,a,b,r_,WHT) for a,b,r_ in((-66,0,0),(-50,0,-24),(-40,10,30),(-30,0,60),(-60,-10,-40),(-20,0,90))];print(time.time()-t0)
    pickle.dump(o,open(D+'a/cells.pkl','wb'),4);show([rgba(o['c'][-1]['im'],o['c'][-1]['m']),rgba(o['m'][-1]['im'],o['m'][-1]['m']),rgba(o['cups']['im'],o['cups']['m']),rgba(o['end']['im'],o['end']['m'])]+[rgba(q['im'],q['m']) for q in o['tab'][:3]],T_+'cells.png',1.5,bg=(8,40,44))
