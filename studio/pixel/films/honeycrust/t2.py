from bake1 import *
import bake1 as B;B.AO=5
p=poses();o=[]
for g in(p['d'][0],p['d'][4],p['h']):ex,tip=crayon(g);o.append(gshot(g,HC,lid=OP,aon=5,extra=ex))
F0=dict(STP,rroot=(0,-4,0),neck=(4,0,-4),waist=(3,0,0),shR=(-18,0,12),elR=(-112,10,0),shL=(4,0,-14),elL=(-22,0,0),twR=-60)
for g in(F0,dict(F0,twR=60),dict(F0,rroot=(0,75,0))):ex,tip=crayon(g);o.append(gshot(g,HC,lid=OP,aon=5,extra=ex))
show_(o,'t2')
