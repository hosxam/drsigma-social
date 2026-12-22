"""two colleagues in thick quilted jackets, hugging themselves"""
import sys;sys.path.insert(0,'/home/claude/px/vid/smokealarm')
from geo import *
OUT='/home/claude/px/vid/falsefire/'
sel=lambda c:(isarm(c)&(c[:,1]>.10))|(tors(c)&(c[:,1]>-.04)&(c[:,1]<.640-.03*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08)))
m=trimesh.Trimesh(SKN.vertices,SKN.faces,process=True)
q=shell(sel,.030,14);v=np.asarray(q.vertices).copy();n=np.asarray(q.vertex_normals);pf=.013*np.abs(np.sin(v[:,1]*np.pi/.058))**.6;RAW['h_puff']=trimesh.Trimesh(v+n*pf[:,None],q.faces,process=False)
th=np.linspace(0,2*np.pi,48,endpoint=False)
RAW['h_coll']=loft([np.stack([(.092+a)*np.sin(th),np.full(48,y)-.022*np.clip(np.cos(th),0,1)*(y<.65),(.098+a)*np.cos(th)-.028],1) for y,a in((.605,.004),(.625,.012),(.655,.013),(.680,.008),(.688,-.002),(.680,-.010),(.63,-.012))])
NV=hx('0c1420 141f30 1e2d44 2a3d5a 385072 48668a 6080a2 80a0bc a6c0d2 ccdee6 eef6f8');OL=hx('141806 222a0c 344014 48581e 60722c 7a8c3e 96a656 b2be78 ced6a0 e6eaca f8f8ec')
HUG=dict(shR=(-38,0,8),elR=(-84,95,0),twR=-45.,shL=(-30,0,-10),elL=(-72,-95,0),twL=45.,neck=(8,0,0),waist=(4,0,0))
def guy(P):return [pose('h_skinc',P,SKM,'skin','skin'),pose('h_hair',P,Q['hairp'],'hair','hair'),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_trou',P,Q['jean'],'cloth'),pose('h_puff',P,NV,'cloth','jk'),pose('h_coll',P,Q['terra'],'cloth','coll')]
def gal(P):
    P=dict(dict(sc=.95,sx=.88),**P);return [pose('f_skin',P,SKG,'skin','fskin'),pose('f_hijab',P,Q['mint'],'cloth','hijab'),armcut('h_skinc',P,SKG,'skin',lambda c:isarm(c)&(c[:,1]<.13)),robe(P),pose('h_puff',P,OL,'cloth','jk')]
def shot(who,P,yaw,aon=8):
    d=render((guy if who=='m' else gal)(P),camera(yaw,2,330,(0,.50,0)),w=200,h=300,aon=aon,edge=.02);faceit(d,1.,0.,0.,who='skin' if who=='m' else 'fskin');return dict(im=d['im'],m=d['m'])
if __name__=='__main__':
    o=dict(m=[shot('m',dict(HUG,waist=(4+3*k,0,0),neck=(8,-14+8*k,0)),18) for k in(0,.5,1)],f=[shot('f',dict(HUG,waist=(5+3*k,0,0),neck=(8,10-6*k,0)),-20) for k in(0,.5,1)])
    pickle.dump(o,open(OUT+'a/coll.pkl','wb'));show([(a['im'],a['m']) for a in o['m'][:2]+o['f'][:2]],OUT+'tmp/coll.png',2)
