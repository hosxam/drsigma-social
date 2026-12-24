"""MakeHuman base mesh reshaped into an infant head; jaw/lid bones used for crying"""
from rend import *
import json
M_='/home/claude/px/mesh/'
def loadmh():
    V=[];F=[];FG=[];g=''
    for l in open(M_+'mh.obj'):
        if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
        elif l[:2]=='g ':g=l.split()[1]
        elif l[:2]=='f ' and g in('body','helper-tongue'):
            q=[int(x.split('/')[0])-1 for x in l.split()[1:]];T=[[q[0],q[1],q[2]]]+([[q[0],q[2],q[3]]] if len(q)==4 else []);F+=T;FG+=[g]*len(T)
    V=np.array(V);S=json.load(open(M_+'default.mhskel'));WT=json.load(open(M_+'default_weights.mhw'))['weights'];J=lambda n:V[S['joints'][n]].mean(0);B={n:(J(b['head']),J(b['tail'])) for n,b in S['bones'].items()};return V,np.array(F),np.array(FG),S,WT,B
