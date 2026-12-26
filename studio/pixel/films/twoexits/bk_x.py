from bk_w import *
from bgeo import NC,Y0,TX,Z1
if __name__=='__main__':
    o={w:one(w,1,hnd=False) for w in'ab'};dump('w_n',o)
    f=lambda x,y:(150+x*760,480-((y+.005)/1.045-.418)*760);print('nod',f(*NC[:2]),'isth',f(TX,Y0-.016),'node',f(TX+.047,Y0+.002));print([np.argwhere(one(w,2,aon=1)['hand']).min(0) for w in'a'])
