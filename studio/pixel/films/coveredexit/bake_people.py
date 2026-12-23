"""her: lying on her side under a blanket (sculpted). midwife, face: recoloured from earlier films"""
import sys;sys.path.insert(0,'/home/claude/px/vid/coveredexit')
from r3 import *
import film3 as F3
from film3 import ramp
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);OL=(20,12,26)
P_=dict(gold=hx('2a1408 4c260c 744012 9c5e1c c4822c dca444 ecc06a f6d892 fcecc0 fff8e6'),cream=hx('4a3440 745460 9c7c80 c0a49c dcc4b0 eed8c0 f8e8d2 fdf3e2 fffaf0 ffffff'),emer=hx('06200e 0c3a1c 14562c 207240 388e58 5caa76 8cc49c bcdec4 e2f4e6 ffffff'),coral=hx('3a0c14 641a20 922e2c b84a3c d66c54 e89074 f4b498 fcd4be fff0e2 ffffff'))
MSK=hx('3a1610 5e281c 86402c a85c3e c67c54 dc9c70 ecbc92 f8dcba fff0da');LIN=hx('4a5078 6e76a0 98a2c4 c0c8de e0e6f2 fafcff ffffff')
bb=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def rec(im,k,pal,ga=1.,off=0.):
    g=(im.astype(float)@np.array([.3,.59,.11]))/255.*ga+off;h,w=g.shape;q=pal[np.clip(np.floor(np.clip(g,0,.999)*len(pal)+bb(h,w)*.7),0,len(pal)-1).astype(int)];out=im.copy();out[k]=q[k];return out.astype(np.uint8)
def dress(im,m,hij,cl,fg=1.25,cg=1.02):
    a=im.astype(int);r,g,b=a[...,0],a[...,1],a[...,2];dark=a.sum(-1)<70;pink=m&~dark&(r>b)&(b>g-2);blue=m&~dark&(b>r+4)
    pink=cv2.medianBlur(pink.astype(np.uint8),3)>0;blue=(cv2.medianBlur(blue.astype(np.uint8),3)>0)&~pink;pink&=m&~dark;blue&=m&~dark;o=rec(im,pink,P_[hij],fg);return rec(o,blue,P_[cl],cg)
RB=rotm(16,0,0)
def side(br=0.):
    """on her left side, facing us, head on the pillow at the left; long sleeved gown, blanket from the waist down"""
    s=S();s.at(RB)
    s.ell((-2.05,.02,-.05),(.72,.20,.62),4,0,0);s.ell((-1.95,.10,0),(.58,.16,.5),4,0,.1)
    # blanket: hips on top of each other, knees bent towards us
    s.chain([(-.02,.34,.0),(.45,.42,-.02),(.80,.44,-.04)],[.38,.43,.46],5,1,.3);s.chain([(.80,.40,.0),(1.35,.28,.42),(1.62,.22,.58)],[.45,.36,.31],5,1,.35);s.chain([(1.62,.22,.56),(2.15,.14,.15),(2.55,.10,-.05)],[.31,.24,.19],5,1,.3)
    s.ell((.12,.20,.44),(.44,.36+.02*br,.42+.02*br),5,1,.30)          # the bump, resting on the bed
    # gown: chest and top shoulder
    s.chain([(-.02,.40,0),(-.45,.42,0),(-.86,.40,-.02)],[.40,.40+.01*br,.36],1,2,.22)
    # top arm: over the chest, hand resting on the bump
    s.chain([(-.88,.58,.10),(-.52,.42,.52),(-.02,.40,.86)],[.20,.17,.125],1,3,.10);s.ell((.13,.38,.92),(.16,.085,.12),3,3,.05)
    for i in range(4):s.cone((.20,.44-.05*i,.95),(.38,.41-.055*i,.95-.01*i),.045,.036,3,3,.03)
    # under arm: hand by the pillow
    s.chain([(-.80,.10,.30),(-1.12,.05,.78),(-1.50,.10,.72)],[.17,.15,.11],1,4,.1);s.ell((-1.64,.12,.68),(.14,.075,.10),3,4,.05)
    # head
    s.ell((-1.62,.50,.02),(.42,.38,.42),2,5,0);s.chain([(-1.42,.46,.04),(-1.08,.42,.06)],[.36,.37],2,5,.2);s.ell((-1.24,.24,.22),(.30,.20,.22),2,5,.18)
    s.ell((-1.66,.50,.27),(.25,.225,.22),3,6,0);s.ell((-1.60,.505,.50),(.055,.042,.05),3,6,.05)
    sc=62;o=s.render(W,H,.16,1.42,sc,6,.5);Q=o['P']@RB;x,y,z=Q[...,0],Q[...,1],Q[...,2];fold=.020*np.sin(x*7+1.5*np.sin(z*3)+nz(40,4)*1.2)+.0015*nz(1.5,6)+np.where(o['m']==5,.018*np.sin(x*4-z*5+nz(30,9)*1.6),0)
    im,M=shade(o,{1:(P_['cream'],.05,.95),2:(P_['gold'],.12,1.02),3:(MSK,.1,1.),4:(LIN,0,1.),5:(P_['coral'],.05,1.)},dz=.8,edge=.12,ol=OL,bump=np.where(np.isin(o['m'],(1,2,5)),fold,0))
    hem=(o['m']==5)&(np.abs(x+.36-.10*np.sin(z*3))<.045);im[(o['m']==5)&(np.abs(x-2.30)<.05)]=(255,240,226);im[(o['m']==5)&(np.abs(x-2.16)<.02)]=(255,240,226);im[hem]=(255,240,226)
    f=(o['m']==3)&(x<-1.35)&(z>.30);# face turned on its side: her 'up' runs to the left
    fx,fy=-(x+1.62),(y-.505)
    for e in(-.105,.105):im[f&(np.abs(fy-e)<.055)&(np.abs(fx-.075+.9*(np.abs(fy-e))**2*6)<.014)]=(40,18,22);im[f&(np.abs(fy-e)<.06)&(np.abs(fx-.145)<.012)]=(66,36,30)
    im[f&(np.abs(fy)<.055)&(np.abs(fx+.115)<.013)]=(130,44,48);return im,M
if __name__=='__main__':
    PE='/home/claude/px/vid/pe/a/';b=pickle.load(open(PE+'body.pkl','rb'));O={};O['her']=[side(k) for k in(0,.5,1)]
    fl=lambda a,m:(a[:,::-1].copy(),m[:,::-1].copy());O['mid']=[fl(dress(a,m,'cream','emer',1.2,1.1),m) for a,m in b['st']]
    q=pickle.load(open('/home/claude/px/vid/slowdoor/a/people.pkl','rb'))['face'][0];im,m,fc,P=q['ims']['rose'],q['m'],q['face'],q['P'];a=im.astype(int);bl=m&(a[...,2]>a[...,0]+4)&(P[...,1]<.62);bl=cv2.medianBlur(bl.astype(np.uint8),5)>0;sc=m&~fc&~bl;dk=a.sum(-1)>70
    z=rec(im,sc&dk,P_['gold'],1.12,.0);z=rec(z,bl&dk,P_['cream'],.95);O['face']=dict(im=z,m=m,face=fc,P=P);pickle.dump(O,open(AD+'people.pkl','wb'));print(len(b['st']),O['mid'][0][1].shape)
    show([rgba(*O['her'][0]),rgba(*O['mid'][2]),rgba(*O['mid'][5]),rgba(z,m)],D+'tmp/p.png',k=1.5,bg=(70,84,120))
