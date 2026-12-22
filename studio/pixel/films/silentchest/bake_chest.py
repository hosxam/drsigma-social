"""glass body with her lungs in place, front view"""
import sys;sys.path.insert(0,'/home/claude/px/vid/silentchest')
from hergeo import *
VW_=dict(w=300,h=520,ext=.50,cen=(.0,.528,.0),yaw=-6,pitch=2)
def fit(v,k=0.):
    v=np.array(v,float);v[:,0]*=.92;v[:,1]=.60+(v[:,1]-.60)*.94-.045;v[:,2]=v[:,2]*.9-.01
    w=np.clip((.55-v[:,1])/.16,0,1);v[:,1]-=.030*k*w;v[:,0]*=1+.085*k*(.4+.6*w);v[:,2]+=.015*k*w;return v
if __name__=='__main__':
    a=8 if 'test' in sys.argv else 18;t=lambda d:{q:d[q] for q in('im','m','view','pid','names')}
    o=dict(skin=t(sprite([('skinf','.','skin','skin',tuck),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n) if n=='hijab' else v,aon=a,**VW_)))
    o['tube']=t(sprite([('trachea','.','cart','tube',fit),('bronchus','.','cart','tube',fit),('larynx','.','cart','cartilage',fit)],aon=a,**VW_))
    o['lung']=[t(sprite([('lung','.','lung','lung',lambda v,k=k:fit(v,k))],aon=a,**VW_)) for k in (np.linspace(0,1,8) if a>8 else (0,1))]
    if a>8:pickle.dump(o,open(D+'chest.pkl','wb'))
    show([o['skin'],o['tube'],o['lung'][0],o['lung'][-1]],'/tmp/sil/chest.png',k=1)
