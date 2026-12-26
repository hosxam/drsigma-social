from ward import *
t=time.time()
D1,_=dict(root=(.66,-.01,-.42),rroot=(0,-52,0),waist=(6,0,0),neck=(10,4,0),shL=(-18,0,-10),shR=(-18,0,10),elL=(-70,0,0),elR=(-70,0,0)),0
c,_c=clipm(LY)
o,d=shoot(P+him(LY)+c+doc(D1)[0],CM['wide'],aon=5,df={});q,_=shoot(P+him(LY)+c,CM['mid'],[(.6,.8)],aon=5)
print(time.time()-t);shw('w1.png',o[0],q[0])
