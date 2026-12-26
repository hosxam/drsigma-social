"""what is inside her, on the same long camera: ribs, spine, pelvis, lungs, big veins"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe');sys.path.insert(0,'/home/claude/px')
from geochest import *
import organ,time,pickle
A='/home/claude/px/vid/twoexits/a/';t0=time.time();CW=dict(w=300,h=960,ext=960/760.,cen=(0,.418,0),yaw=0,pitch=0)
def inv(v,n=''):v=np.array(v,float);v[:,1]=(v[:,1]+.005)/1.045;return v
BV='/home/claude/px/mesh/bv.glb';VEN=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 aec6e6 d0e0f2 eaf4fb ffffff')
kn=[(n,m) for n,m in organ._load('knee') if len(m.faces)>800]
def mir(L):return [(n+'m',trimesh.Trimesh(np.asarray(m.vertices)*[-1,1,1],np.asarray(m.faces)[:,::-1],process=False)) for n,m in L]
organ._C['legb']=kn+mir(kn);AO=4 if 'test' in sys.argv else 10;o={}
print([n for n in organ.names('/home/claude/px/mesh/bv.glb')][:60])
def go(n,L):d=sprite(L,aon=AO,**CW);o[n]={k:d[k] for k in('im','m','view')};o[n]['pid']=d['pid'].astype(np.int16);o[n]['names']=d['names'];print(n,round(time.time()-t0,1),d['m'].sum(),flush=True)
go('bone',[('legb','.','bone','bone',inv),('pelvis','(?i)compact|sacrum|coccyx','bone','bone',inv),('cage','ribback|vert','bone','bone',inv),('cage','disc','cart','cartilage',inv)])
go('lung',[('lung','(?i)segment','lung','lung',inv)])
go('vein',[(BV,'(?i)common_iliac_vein|external_iliac_vein|inferior_vena|superior_vena|brachioceph.*vein|jugular',VEN,'wet',inv)])
go('art',[(BV,'(?i)aort|common_iliac_artery|external_iliac_artery','artery','wet',inv)])
pickle.dump(o,open(A+'body.pkl','wb'))
