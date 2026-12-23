from bones import *
o=pickle.load(open(A_+'bones.pkl','rb'));C=P_['bone'];CY=hx('0c3a4c 1a6478 2e8ea4 54b4c4 88d2dc b8e8ec dcf6f6 f4fefe ffffff')
O._C if 0 else None
import organ
organ._C['ft']=[(k,m) for k,m in o['foot'].items()]
for n in('tib','fib','tibc'):organ._C[n]=[(n+k,m) for k,m in o[n].items()]
L=[('ft','.','bone','bone'),('tib','shaft|epi','bone','bone'),('tib','disc',CY,'cartilage'),('fib','shaft|epi','bone','bone'),('fib','disc',CY,'cartilage')]
q=[]
for y,p in((0,0),(-90,0),(-40,14),(90,0),(0,80)):q.append(sprite(L,250,460,ext=.33,cen=(.24,-.79,.06 if y else .04),yaw=y,pitch=p,aon=16))
q.append(sprite([('tibc','shaft|epi','bone','bone'),('tibc','disc',CY,'cartilage')],250,460,ext=.13,cen=(.236,-.775,0),yaw=0,aon=16))
show(q,D+'p.png',k=1)
