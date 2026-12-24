"""mother (saffron hijab, plum dress) holding the green bundle: at home by the evening window; walking to the hospital door"""
import sys;sys.path.insert(0,'/home/claude/px/vid/coldbaby')
from hbase import *
import hbase as HB_
GR=hx('06201a 0c3428 164c38 22684a 32865e 4aa476 70c096 9cd8b6 c8ecd4 ecfaf0 ffffff');SAF=hx('3a1604 642a06 924408 be640c e08618 f6a62c fec250 fed880 feeab2 fff6dc ffffff');PLM=hx('100a26 1c123e 2c1e58 3e2c74 523e90 6a56aa 8672c0 a694d4 c6b8e6 e4dcf4 f8f4fe')
WHO['M']=dict(sk=SKA,hj=SAF,dr=PLM,sc=.95,sx=.78)
def swad2(c,R0,s):
    L=swad(c,R0,s);return [(L[0][0],None,GR,'cloth','wrap'),(L[1][0],None,PK['ivory'],'cloth','rim'),L[2]]
def bface(d,im,cry=0.):
    A=d['A'];k=np.array(d['names']+[''])[d['pid']]=='bskin';x,y=A[...,0]+.055,A[...,1]-.004
    hr=k&(y>.036-6*x*x);im[hr]=(im[hr]*.42+np.array([20,8,6])).astype(np.uint8)
    for s_ in(-1,1):e=(x-s_*.022);im[k&(np.abs(e)<.0125)&(np.abs(y-.006+.35*np.maximum(0,.010-np.abs(e)))<.0020)]=(84,36,34);im[k&(np.abs(e)<.011)&(np.abs(y-.021)<.0014)]=(176,120,92)
    im[k&(np.hypot(x/.0062,(y+.008)/.0045)<1)]=(222,146,116);im[k&(np.abs(x)<.0095)&(np.abs(y+.0235-.5*np.abs(x)*.3)<.0026)]=(178,74,70);return im
def hold(root,ry,ph=None,amp=0.,neck=(16,-16,0)):
    b=base('M',root=root,rroot=(0,ry,0),waist=(3,0,0),neck=neck,shL=(-22,0,-8),shR=(-22,0,8),elL=(-70,0,0),elR=(-70,0,0));q=np.array(root)-np.array([-.02,F+.915*.95,-.35]);R1=rot(0,ry-6,0);pv=np.array([-.02,0,-.35]);m=lambda p:tuple((np.array(p)-pv)@R1.T+pv+q);d=lambda p:tuple(np.array(p,float)@R1.T)
    b=hands_(b,L=(m((-.02,.315,.33)),d((-.97,-.12,.05))),R=(m((.03,.245,.22)),d((.97,.05,.05))));L,PB=woman('M',b,ph,amp,extra=False);c=np.array(PB['root'])+np.array([-.105,.345,.20])@R1.T;R0=R1@rot(-24,0,0)@rot(0,-6,0)@rot(0,0,-13);return L+swad2(c,R0,1.02)
def home():
    CB=camera(-6,7,372,(-.03,.42,0));Z=-1.25;P=[(BX(-4,4,F-.05,F,Z,6),None,PK['oak'],'floor','floor')];x0,x1,y0,y1=.10,.92,.30,1.30
    P.append((cat(BX(-4,x0,-.02,2.6,Z-.06,Z),BX(x1,4,-.02,2.6,Z-.06,Z),BX(x0,x1,-.02,y0,Z-.06,Z),BX(x0,x1,y1,2.6,Z-.06,Z)),None,PK['blue2'],'wall','wall'));P.append((BX(-4,4,F,-.02,Z-.06,Z+.01),None,PK['ivory'],'wall','dado'))
    P.append((cat(BX(x0-.05,x0,y0-.05,y1+.05,Z-.05,Z+.03),BX(x1,x1+.05,y0-.05,y1+.05,Z-.05,Z+.03),BX(x0-.05,x1+.05,y1,y1+.05,Z-.05,Z+.03),BX(x0-.09,x1+.09,y0-.06,y0,Z-.05,Z+.12),BX((x0+x1)/2-.014,(x0+x1)/2+.014,y0,y1,Z-.05,Z-.01),BX(x0,x1,.82,.845,Z-.05,Z-.01)),None,PK['white'],'x','win'))
    cur=lambda a,b:grid(lambda u,v:(lp(a,b,u),lp(-.1,1.45,v),Z+.09+.03*np.sin(u*26)),70,14);P.append((cat(cur(x1-.02,x1+.40)),None,SAF,'cloth','cur'))
    # lamp on a chest of drawers
    P.append((cat(rbox(-1.05,-.52,F,-.12,Z,Z+.44,.01,2)),None,PK['oak'],'wood3','chest'));P.append((cat(cyl((-.72,-.12,Z+.24),(-.72,.14,Z+.24),.018)),None,PK['ivory'],'gloss','lst'))
    P.append((lathe([(.13,0),(.085,.19),(.078,.19),(.122,0)],36,None,(-.72,.13,Z+.24)),None,hx('8a4a10 c07a1c ecab3c fed070 fee8a8 fff6d4 ffffff'),'flatc','shade'))
    sk=np.zeros((HP,WP,3),np.uint8);yy,xx=np.mgrid[0:HP,0:WP].astype(float);sk[:]=K_.ramp(np.clip(.1+.8*yy/300+.05*noise(520,300,14,3),0,.99),hx('0c1040 1a1c5c 30307c 54449a 8658a6 c0709c ec9484'),.9);r=np.random.default_rng(5)
    for _ in range(26):sk[int(r.integers(5,130)),int(r.integers(0,300))]=(230,230,255)
    L=hold((-.02,F+.915*.95,-.35),6);o=[]
    for f in(dict(o=.62,brow=1.1),dict(o=.05,brow=1.1)):q=comp(P+L,CB,[((-.72,.42,-.9),1.5,.25),((-1.3,1.6,1.8),2.0,.2)],'ev',sk,12,f);o.append(bface(q['d'],q['im']))
    dump('home',dict(im=o));return o
def walk():
    CW=camera(-38,5,262,(0,.05,-.3));o=[]
    for i in range(8):
        L=hold((-.02,F+.915*.95,-.35),6,i/8,1.,(5,-6,0));q=comp(L,CW,[((-1.3,1.6,1.8),2.6,.2),((1.4,1.2,1.2),1.6,.2)],'am',None,9,dict(o=.75,brow=1.1));o.append(dict(im=bface(q['d'],q['im']),m=q['m']))
    dump('walk',o);b=[]
    for q in o[::3]:a=q['im'].copy();a[~q['m']]=(90,150,170);b.append(a)
    return b
if __name__=='__main__':
    L=globals()[sys.argv[1]]();cv2.imwrite('/home/claude/px/vid/coldbaby/t/m_%s.png'%sys.argv[1],cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
