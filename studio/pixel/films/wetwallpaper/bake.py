import sys;sys.path.insert(0,'/home/claude/px/vid/wetwallpaper')
from inside import *
import time
from multiprocessing import Pool
A=HERE+'a/'
V=VIEWS
J={}
for i in range(9):J['full',i]=('s','full',i/8,0,0,0,0,0,0)
for i,(g,p,tn) in enumerate([(1,0,0),(1,.35,0),(1,.7,0),(1,.8,.25),(1,1,.5),(1,1.1,.75),(1,1,1),(1,.7,1)]):J['rip',i]=('s','near',g,0,tn,p,0,0,0)
for i in range(10):J['flu',i]=('s','near',1,.13*(i/9)**.8+.0005,1,.6,i*.5,0,0)
for i in range(12):
    for p in range(3):J['mid',i,p]=('s','mid',1,.10+.75*i/11,1,.3,i*.35+p*2.09,0,0)
for i in range(5):J['off',i]=('s','mid',1,.85+.15*i/4,1,.3,3.9+i*.4,0,0)
for i in range(9):J['set',i]=('s','mid',1,.85,1,.0,3.9+i*.3,S3(np.float64(i/8)).item(),1)
for i in range(17):
    for p in range(3):J['in',i,p]=('i',i/16,i*.5+p*2.09,1,0)
J['in0']=('i',0,0,0,0)
for i in range(4):J['tear',i]=('i',0,0,(i+1)/4,0)
for i in range(18):J['seal',i]=('i',.85,6.8,1,(i+.5)/17)
for i in range(9):J['flat',i]=('i',.85*(1-i/8),6.8-i*.4,1-.55*i/8,1)
def run(k):
    j=J[k]
    if j[0]=='s':_,v,g,kk,tn,pl,ph,dry,sc=j;return k,make(*V[v],g,kk,tn,pl,ph,dry,sc)
    return k,make_in(j[1],j[2],j[3],j[4])
if __name__=='__main__':
    t=time.time();ks=[k for k in J if len(sys.argv)<2 or (k if isinstance(k,str) else k[0]) in sys.argv[1:]]
    try:o=pickle.load(open(A+'bk.pkl','rb')) if len(sys.argv)>1 else {}
    except Exception:o={}
    with Pool(2) as p:o.update(dict(p.imap_unordered(run,ks,4)))
    pickle.dump(o,open(A+'bk.pkl','wb'));print(len(o),time.time()-t)
