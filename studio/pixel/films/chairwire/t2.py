from handrig import *
print('shoulder',B['upperarm01.L'],'el',el,'wr',wr,'u',u,'n',n,'lat',lat);
for k in B:
    if k.endswith('.L') and ('arm' in k or 'clav' in k or 'should' in k or 'wrist' in k or 'meta' in k):print(k,B[k][0].round(2),B[k][1].round(2))
print(V[F].reshape(-1,3).min(0),V[F].reshape(-1,3).max(0))
