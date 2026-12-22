from geo import *
import time
t=time.time();c=dict(CC,aon=10)
bk=[('cage','ribback|vert','bone','bone'),('cage','disc','cart','cartilage')]
def comp(*L):
    im=np.zeros((520,300,3),np.uint8);z=np.full((520,300),-99.);
    for a,m,zz in L:
        k=m&(zz>z);im[k]=a[k];z[k]=zz[k]
    return dict(im=im,m=z>-99)
B=pk(sprite(bk,**c));o=[]
for k,s in((0,0),(.5,.2),(1,1)):
    organ._C['dia']=diaph(max(k*.5,s))
    R=pk(sprite([('lung','(?i)right.*segment','lung','lung')],deform=lambda v,n:shift(rlung(v,k),s,'heart') if k else v,**c));L=pk(sprite([('lung','(?i)left.*segment|lingul.*segment','lung','lung')],deform=lambda v,n:llung(v,s),**c))
    T=pk(sprite([('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('larynx','thyroid|cricoid','cart','cartilage')],deform=lambda v,n:shift(v,s,'air'),**c));D=pk(sprite([('dia','.',MUS,'tube'),('liver','lobe|seg','liver','lobe')],**c))
    hh=heartim(.1,s,CC);o.append(comp(B,D,L,R,T,hh));print(time.time()-t)
show(o,D_+'t.png',k=1.7)
