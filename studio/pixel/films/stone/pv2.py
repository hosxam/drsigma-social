from pv import *
x=L('scan');b=L('bust');bb=c(b['im'],b['m'])[:520]
cv2.imwrite('p6.png',np.concatenate([d['im'] for d in x[::3]]+[bb],1)[...,::-1])
