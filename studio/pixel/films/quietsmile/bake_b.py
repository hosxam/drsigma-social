import sys;sys.path.insert(0,'/home/claude/px/vid/quietsmile')
import baby as B,numpy as np,pickle,time,math
O='/home/claude/px/vid/quietsmile/a/baby.pkl';t=time.time()
B.PAL[B.SUIT]=B.hx('0c1440 16246a 223a96 3354be 4c74da 74a0ee a8c8f8 dcecff');B.PAL[B.TRIM]=B.hx('6a5a20 a89040 e0c860 fbe890 fff6c8 ffffff')
def sh(sm,jw,lid,ph,amp,turn,nod,roll,scale,c,gaze=(0,0),aon=14):
    B.SMILE=sm;B.JAW=jw;S=B.scene(0,lid,0,ph,amp,turn,nod,roll);d=B.shade(S,scale,c,gaze=gaze,aon=aon,lid=lid);return {k:d[k] for k in('pid','v','cheek')}
o={};H=dict(scale=84,c=(0,5.80));CL=dict(scale=126,c=(0,6.72));F=dict(scale=57,c=(0,4.75))
sm=[0,.25,.5,.75,.92,1.]
o['hm']=[sh(s,.20*max(0,s-.3)/.7,0,.0,0,0,0,0,**H) for s in sm];print('hm',time.time()-t,flush=True)
S2=math.sin;TP=2*math.pi
o['hl']=[sh(1.,.20+.06*S2(i/8*TP),0,i/8,1.,5*S2(i/8*TP),2*math.cos(i/8*TP),4*S2(i/8*TP+1),**H) for i in range(8)]
o['hb']=[sh(1.,.20,1,.0,0,0,0,0,**H)]
o['hf']=[sh(0,.10+.10*k,0,.2*k,.4,0,0,0,**H) for k in(0,1)];print('h',time.time()-t,flush=True)
o['cm']=[sh(s,.20*max(0,s-.3)/.7,0,0,0,0,0,0,**CL) for s in sm]
o['cl']=[sh(1.,.20+.06*S2(i/6*TP),0,i/6,.4,4*S2(i/6*TP),1.5*math.cos(i/6*TP),3*S2(i/6*TP+1),**CL) for i in range(6)]
o['cb']=[sh(1.,.20,1,0,0,0,0,0,**CL),sh(0,0,1,0,0,0,0,0,**CL)];print('c',time.time()-t,flush=True)
o['fl']=[sh(.8,.2,0,i/6,1.,3*S2(i/6*TP),0,3*S2(i/6*TP+1),**F) for i in range(6)]
o['fb']=[sh(.8,.2,1,0,0,0,0,0,**F)]
o['PAL']=B.PAL;pickle.dump(o,open(O,'wb'));print('ok',time.time()-t)
