"""him as a baby: cot, rash from years ago, his mother's hand; portraits at three ages"""
import kidm as K2, tod
from tod import ahand,shadeA,Scene
from rend import *
import pickle,time,sys;t0=time.time()
D_='/home/claude/px/vid/sleepvirus/';A_=D_+'a/';T_='t' in sys.argv;AO=5 if T_ else 18
SKN_=hx('32140e 542618 7c3e26 a05a38 be7a50 d69a6e e8ba90 f4d6b4 fcecd6')
K2.PAL.update({k:v for k,v in tod.PAL.items() if k in(tod.SLV,tod.SKA,tod.NAIL)});K2.PAL[K2.SK]=SKN_;K2.PAL[tod.SKA]=hx('32140e 562a1a 82462c a8643e c68656 deaa7a f0cc9e fae2c2 fff2e0');K2.PAL[tod.SLV]=hx('2a0a24 4a1440 6e2460 963c84 ba5ca4 d684c0 ecb0d8 fadcf0')
K2.SUITS['boy']=hx('06280f 0c3e1a 14602a 22883e 3cb25c 74d28a b0eabc e6fcea');K2.TRIMS['boy']=hx('70809a a8b4c8 d0d8e4 ecf0f6 fafcff ffffff')
_src=open(D_+'kidm.py').read();_src=_src[_src.index('def hairmesh(V):'):_src.index('def girl(')].replace('off=(.07+.12*ss(y,7.1,8.0)+.065*cu)','off=HK_*(.07+.12*ss(y,7.1,8.0)+.065*cu)').replace('(.030*vn','(HK_*.030*vn')
K2.HK_=1.;exec(_src,K2.__dict__);HL0=[7.92,7.90,7.82,7.66,7.30,7.24,7.02,6.78]
def lash(q,op):
    e0=op['eye']
    for x in np.flatnonzero(e0.any(0)):
        yy=np.flatnonzero(e0[:,x]);Y=int(round(yy.min()*.25+yy.max()*.75))
        if not q['hand'][Y,x]:q['im'][Y:Y+2,x]=(40,12,16)
    return q
K2.PAL[K2.EYE]=hx('5a2c34 946066 c8a09c ecd4cc faf0ea ffffff')
def one(lid=0.,sm=0.,hand=None,turn=0,nod=0,roll=0,scale=112,c=(0,6.95),ka=.78,gaze=(0,0),hair=1.):
    K2.WHO='boy';K2.JAW=0;K2.KA=ka;K2.HK_=.66 if ka>.5 else .75 if ka>.2 else 1.;K2.HL['boy']=(K2.HL['boy'][0],[v+(.07 if ka>.5 else 0) for v in HL0]);K2.PAL[K2.SUIT]=K2.SUITS['boy'];K2.PAL[K2.TRIM]=K2.TRIMS['boy'];K2.PAL[K2.HAIR]=K2.HAIRS['boy'];h0=K2.head
    def hd(cry,l,*a):
        V=h0(cry,l,*a);x,y,z=K2.V0.T;q=np.exp(-((np.abs(x)-.25)/.09)**2-((y-6.61)/.10)**2)*(z>1.);V[:,1]+=.060*sm*q;return V
    K2.head=hd
    try:
        S=K2.girl(0.,lid,turn,nod,roll);q0=None
        if hand is not None:
            dx,dy,dz=hand;n=tod.nrm;ahand(S,'L',(-.62+dx,7.50+dy,1.62+dz),'finger3-3.L',n((-.94,-.10,-.30)),n((-.10,.52,.85)),n((-.80,-.52,-.12)),curl=[4,10,9,10,12],n=2,sleeve=.55)
        cast=S.cast
        def cc(**k):
            nonlocal q0;q0=cast(**k);return q0
        S.cast=cc;d=K2.shade2(S,scale,c,0.,lid,AO,gaze)
        if hand is not None:d=dict(d,**{k:v for k,v in shadeA(d,q0,scale).items() if k in('pid','v')});d['ry']=np.where(np.isin(q0['part'],(10,11)),-9,d['ry']);d['cheek']=np.where(np.isin(q0['part'],(10,11)),0,d['cheek'])
        d['rim']=d['rim']*0;d['cheek']=(d['cheek']*.6).astype(np.uint8);d['pid'][d['pid']==K2.RED]=K2.EYE;im=K2.tint(d);sk_=(d['pid']==K2.SK)&(d['ry']>7.4);bb=np.tile(K2._b,(1,1));g_=np.clip((d['ry']-7.70)/.20,0,1);k_=sk_&(bb<g_);im[k_]=(im[k_]*.30+np.array([14,8,8])).astype(np.uint8);return dict(im=im,m=d['pid']!=255,ry=d['ry'],rn=d['rn'],hand=np.isin(q0['part'],(10,11)),sk=(d['pid']==K2.SK),eye=q0['part']==5)
    finally:K2.head=h0
def main():
    o={};L=dict(turn=-6,nod=4,roll=7)
    for i in range(4):o['h%d'%i]=one(1.,0.,(.10*i/3,.03*i/3,.0),**L)
    o['n0']=one(1.,0.,None,**L);o['o']=one(.0,0.,None,**L);o['s']=one(.0,1.,None,**L)
    [lash(o[k],o['o']) for k in('h0','h1','h2','h3','n0')]
    # portraits: baby, about four, now
    P=dict(scale=82,c=(0,6.75));o['p0']=one(-.1,1.,ka=.78,**P);o['p1']=one(-.1,1.,ka=.36,turn=-8,**P);o['p2']=one(-.1,1.,ka=.10,turn=6,**P)
    pickle.dump(o,open(A_+'baby.pkl','wb'));print(time.time()-t0)
    r=[]
    for k in('h0','h3','o','s','p0','p1','p2'):q=o[k];a=q['im'].copy();a[~q['m']]=(120,150,190);r.append(a)
    cv2.imwrite(D_+'t/baby.png',np.concatenate(r,1)[...,::-1])
if __name__=='__main__':main()
