import sys;sys.path.insert(0,'/home/claude/px/vid/fourdayskin')
from elb import *
import patch as PT
D_='/home/claude/px/vid/fourdayskin/';t0=time.time();T_='test' in sys.argv;ao_=4 if T_ else 14
YOU=hx('1c0c0a 341a14 4e2a1e 6a3e2a 865438 a06c48 b8845c cc9e76 deb894 eed2b4 ffffff');HIM=hx('3a1618 5e261f 86402e aa5c40 c67a56 da976e e8b088 f2c8a4 f9dcc0 ffeeda ffffff')
GRN_=hx('04201c 0a342c 104a3c 186450 247e64 389a7a 56b492 7ccaaa a6dec4 d0f0de f4fff8');VIO=hx('120a34 1e1450 2c206c 3e3090 5244b0 6a5cc8 887cda aaa0e8 c8c2f2 e4e0fa ffffff')
def crop_(d):return {k:d[k] for k in('im','m','pid','A','v','e','ppm')}
def mir(d):return {k:(v[:,::-1].copy() if isinstance(v,np.ndarray) else v) for k,v in d.items()}
def ar(fl,th,ro,ppm,w,h,cen,sk,cl,t1=.66,ti=0,wr_=1):
    m,rv=skin(fl,2);sl=sleeve(m,rv,t1);d=shoot(m,rv,sl,cam(th,cen,ppm,ti,ro),w,h,ao_,sk,cl)
    if wr_:PT.wrinkle(d,PT.geom(d,OLE,a_,LATE,ANT),(a_,LATE,ANT))
    return d
o={};TH_=(24,150,20,-.25)
W1,H1=360,520
d=ar(TH_[0],TH_[1],TH_[2],720,W1,H1,el+a_*1.30-LATE*TH_[3],YOU,GRN_);o['you']=crop_(mir(d));d=ar(TH_[0],TH_[1],TH_[2],720,W1,H1,el+a_*1.30-LATE*TH_[3],HIM,VIO);G=PT.geom(d,OLE,a_,LATE,ANT)
d['im'][~d['m']]=0;F=[PT.paint(d,G,*x) for x in [(0,0)]+[(min(1,i/3),max(0,(i-1.)/8)) for i in range(1,10)]];o['him']=F;o['himm']=d['m']
print('wide',time.time()-t0,flush=True)
d=ar(38,162,-8,2300,300,520,el-a_*.02,HIM,VIO,.56);G=PT.geom(d,OLE,a_,LATE,ANT)
o['cl']=[PT.paint(d,G,r,s) for r,s in((0,0),(.35,0),(.7,.0),(1,0),(1,.12),(1,.25),(1,.4),(1,.6),(1,.8),(1,1.))];o['clm']=d['m'];o['clsd']=np.where(d['m']&(d['pid']==0),G[1],9).astype(np.float32);o['clv']=d['v'].astype(np.float32);print('close',time.time()-t0,flush=True)
d=ar(38,162,-8,2300,300,520,el-a_*.02,YOU,GRN_,.56);o['ycl']=d['im'];o['yclm']=d['m']
d=ar(30,8,-10,1900,300,520,el-a_*.05,HIM,VIO,.52,8,0);o['fold']=d['im'];o['foldm']=d['m'];o['foldA']=((d['A']*10-el)@a_).astype(np.float32)
pickle.dump(o,open(D_+'a/arms.pkl','wb'));print(time.time()-t0)
bg=lambda a,m:(lambda z:(z.__setitem__(~m,(214,222,216)),z)[1])(a.copy())
L=[bg(o['you']['im'],o['you']['m'])]+[bg(o['him'][i],o['himm']) for i in(0,2,4,6,9)]
cv2.imwrite(D_+'t/a1.png',np.concatenate(L,1)[...,::-1]);cv2.imwrite(D_+'t/a2.png',np.concatenate([bg(o['cl'][i],o['clm']) for i in(0,3,5,9)]+[bg(o['ycl'],o['yclm']),bg(o['fold'],o['foldm'])],1)[...,::-1])
