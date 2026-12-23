from dad import *
HK=camera(-24,5,330,(-.30,.60,-.8))
K=kitch();P=dict(ST,root=(-.66,FL0+.87,-.58),rroot=(0,66,0));P1=ik(P,'L',(-.30,.50,-1.12),(.7,.3,-.7));print(time.time()-t0)
R=[]
for a,q in((30,P1),(72,dict(P1,neck=(-6,0,0)))):R.append(shotk(K+cdoor(a)+dad(q),HK,w=400,aon=8,faces=[('skin',dict(o=1. if a<50 else 0.))]));print(time.time()-t0)
c3=camera(-8,2,1350,(0,.76,0));d=render(dad(dict(ST,rroot=(0,8,0),neck=(0,0,0),waist=(0,0,0))),c3,w=300,h=400,aon=10,aol=.3,edge=.02,pls=KLS);mpaint(d);b=lit(d,c3,'day')
showim(R+[b],'t/k1.png',1.5)
