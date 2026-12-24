"""her room at night, window over the city: lying in bed (big belly, blanket, scarf); later standing with her wrapped newborn"""
import sys;sys.path.insert(0,'/home/claude/px/vid/powercut')
from pset import *
import pset,sr,time
from bedr import *
from sr import patient,drape_,legs_,LIE,VS,hold
import geo
t0=time.time();q_='q' in sys.argv
NAV=hx('0a0c22 121632 1c2248 2a3260 3a447a 4c5892 6470a8 828ebe a4aed2 c8d0e6 eef2fa');AMB=hx('3a1404 5e2606 8c420c ba6414 dc8a24 f2ac40 fcc868 fee096 fff0c4 fffae8 ffffff')
AQ=hx('3a0a20 5e1430 8a2444 b43c58 d45c6e ea8088 f4a4a6 fac4c4 fee0de fff2f0 ffffff');PLU=hx('04102e 0a1e4c 12306e 1c4892 2c64b4 4682ce 6ca2e0 98c2ee c0dcf8 e2f0fe ffffff')
SKW=hx('3a1814 5e2c20 844632 aa6448 ca8866 e0a684 eec0a0 f8d6bc fee8d6 fff6ec ffffff')
PL_['plum'][:]=NAV;PL_['sea'][:]=hx('1a0c30 2c184a 422868 5c3c86 7852a0 946eb8 b08ece caaee0 e0ceee f2e8f8 ffffff')
for k,v in dict(gown=PLU,scarf=AQ,blank=hx('062428 0c3a40 145660 207680 34969c 54b2b2 80ccc6 ace0d8 d2f0e8 eefaf6 ffffff')).items():VS[k][:]=v[:len(VS[k])]
import bedr,room
sr.SKM[:]=SKW[:len(sr.SKM)]
WHO['M']=dict(sk=SKW,hj=AQ,dr=PLU,sc=.95,sx=.78)
def lampset():
    nx,nz=.80,-.90;return [(lathe([(.001,0),(.075,0),(.08,.015),(.02,.04),(.016,.20),(.001,.21)],30,None,(nx,-.10,nz)),None,P2['brass'],'gloss','lb'),(lathe([(.135,.17),(.085,.37),(.080,.37),(.130,.17)],36,None,(nx,-.10,nz)),None,AMB,'x','shade')]
def base_(cur=True):return [p for p in room3() if p[4] not in('clk','cface')]+lampset()
def mlit2(d,mood):
    A,B,C=dict(night=((.34,.38,.62),(.34,.40,.66),(1.15,.74,.36)),dawn=((.56,.52,.62),(.62,.46,.34),(1.0,.62,.36)))[mood];e=d['e'];L0=np.minimum(d['PL'][0]*1.4,1.3);L1=np.minimum(d['PL'][1]*1.7,1.4);a=pal_(d,.14+.64*d['v']+.18*np.minimum(L0,1)+.14*np.minimum(L1,1));a=a*(np.array(A)+q8(L0)*np.array(B)+q8(L1)*np.array(C));a[e]=a[e]*.1+np.array([6,5,18]);nm=np.array(d['names']+['']);p=nm[d['pid']]
    k=p=='shade';a[k]=np.clip(AMB[np.clip((6+d['v']*5+pfb(d)),0,10).astype(int)][k]*1.05,0,255);return np.clip(a,0,255).astype(np.uint8),(p=='tsky')|~d['m'],p
def pfb(d):h,w=d['pid'].shape;return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def shot(P,cam,pls,mood,f,w=300,h=520):
    d=render(P,cam,w=w,h=h,aon=4 if q_ else 12,aol=.3,edge=.02,pls=pls);paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False),**f),who='fskin');im,sky,p=mlit2(d,mood);return d,im,sky,p
def bbed():
    cam=camera(34,27,236,(-.02,.10,-.34));o=[]
    for i,f in enumerate((dict(o=.95,brow=.7),dict(o=.05,brow=.7))):
        for br in((0,) if q_ or i else (0,1.)):
            P=dict(LIE,neck=(30,-40,0));R=patient(P,big=.62);D_=drape_([r[0] for r in R if r[4] in('top','h_skinc','m_slv')]+legs_(P),-.34,k=br*.6,puff=.005*br)
            d,im,sky,p=shot(base_()+bedp()+R+D_,cam,[((-1.3,1.9,1.5),1.9,.3),((.80,.12,-.80),1.1,.12)],'night',f);o.append(dict(im=im,sky=sky));print('bed',time.time()-t0,flush=True)
    return o
BUT=hx('04342e 0a5044 147060 24907a 42ae94 6ac8ac 94dcc2 bceed8 dcf8ea f0fdf6 ffffff');IVO=hx('4a4460 6c6684 9490a8 b8b4c6 d2d0dc e6e4ec f4f2f6 fcfcfc ffffff ffffff ffffff')
def swad(c,R0,s=1.):
    """newborn wrapped in a blanket, only the calm sleeping face shows. x along the body, z where the face looks"""
    T=lambda m:trimesh.Trimesh((np.asarray(m.vertices)*s)@R0.T+np.array(c),m.faces,process=False)
    def wrap(u,v):a=u*2*math.pi;x=lp(-.10,.34,v);r=np.interp(v,[0,.08,.25,.5,.8,.95,1],[.05,.080,.092,.092,.070,.040,.002]);f=1+.03*math.sin(a+v*16)+.018*math.sin(a*3-v*24);return (x,r*f*math.cos(a)*.95-.01,r*f*math.sin(a)-.02)
    def fold(u,v):w=lp(-.016,.016,v);t=lp(-1.25,1.25,u);x=.02+.19*u;return (x+w,.092*math.sin(t)-.01,.099*math.cos(t)*np.interp(x,[0,.1,.25],[1.,.98,.90])-.018+.006*math.cos(v*3.14-1.57))
    hood=ball((-.055,.006,-.030),(.092,.090,.075));rim=grid(lambda u,v:(-.055+(.070+.014*math.cos(v*6.2832))*math.cos(u*6.2832),.004+(.072+.014*math.cos(v*6.2832))*math.sin(u*6.2832),.014+.014*math.sin(v*6.2832)),60,12);hd=ball((-.055,.004,.004),(.066,.066,.056))
    return [(T(cat(grid(wrap,60,50),hood)),None,BUT,'cloth','wrap'),(T(cat(rim,grid(fold,40,6))),None,IVO,'cloth','rim'),(T(hd),np.asarray(hd.vertices),SKW,'skin','bskin')]
def bbaby():
    cam=camera(-6,7,392,(-.02,.44,0));o=[];F_=FL0
    b=base('M',root=(-.02,F_+.915*.95,-.35),rroot=(0,6,0),waist=(3,0,0),neck=(16,-16,0),shL=(-22,0,-8),shR=(-22,0,8),elL=(-70,0,0),elR=(-70,0,0));b=hands_(b,L=((-.02,.315,.33),(-.97,-.12,.05)),R=((.03,.245,.22),(.97,.05,.05)))
    L,PB=woman('M',b,extra=False);c=np.array(PB['root'])+np.array([-.105,.345,.20]);R0=rot(-24,0,0)@rot(0,-6,0)@rot(0,0,-13)
    for f in(dict(o=.62,brow=.4),dict(o=.05,brow=.4)):
        d,im,sky,p=shot(base_()+L+swad(c,R0,.98),cam,[((-1.0,1.5,2.2),2.6,.30),((.35,1.25,-.75),1.3,.25)],'dawn',f);A=d['A'];k=p=='bskin';x,y=A[...,0]+.055,A[...,1]-.004
        for s_ in(-1,1):e=(x-s_*.022);im[k&(np.abs(e)<.0125)&(np.abs(y-.006+.35*np.maximum(0,.010-np.abs(e)))<.0020)]=(84,36,34);im[k&(np.abs(e)<.011)&(np.abs(y-.021)<.0014)]=(176,120,92)
        im[k&(np.hypot(x/.0062,(y+.008)/.0045)<1)]=(222,146,116);im[k&(np.abs(x)<.0095)&(np.abs(y+.0235-.5*np.abs(x)*.3)<.0026)]=(178,74,70)
        for s_ in(-1,1):m=k&(np.hypot((x-s_*.034)/.011,(y+.012)/.009)<1)&(pfb(d)<.45);im[m]=(232,140,120)
        o.append(dict(im=im,sky=sky,her=~np.isin(p,['wall','win','tsky','cur','rail','floor','gap','ntab','knob','lb','shade','rug','face','']),bab=np.isin(p,['wrap','rim','bskin'])));print('baby',time.time()-t0,flush=True)
        if q_:break
    return o
if __name__=='__main__':
    o={}
    if 'bed' in sys.argv:o['bed']=bbed()
    if 'baby' in sys.argv:o['baby']=bbaby()
    v=[]
    for k,L in o.items():
        if not q_:pickle.dump(L,open(A_+k+'.pkl','wb'))
        for a in L:b=a['im'].copy();b[a['sky']]=(40,40,120);v.append(b)
    cv2.imwrite(HERE+'t/ppl.png',np.concatenate(v,1)[...,::-1])
