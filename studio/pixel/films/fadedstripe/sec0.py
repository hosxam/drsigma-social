import sys,time
sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
OUT='/home/claude/px/vid/fadedstripe/'
B=[(n.replace('Allen_',''),m) for n,m in O_] if 0 else [(n.replace('Allen_',''),m) for n,m in load('hra/brain.glb')]
if __name__=='__main__':
    tot=0
    for n,m in B:
        tot+=len(m.faces)
        if re.search('nigra|red_nuc|crus|colliculus|aqueduct|putamen|head_of_caud|subthal|midbrain_teg|third_vent|precentral|white_matter|thalamus_[LR]$|pallidus|pontine|basilar',n):print(n,m.is_watertight,len(m.faces),m.bounds.round(4).tolist())
    A=trimesh.util.concatenate([m for _,m in B]);print(tot,A.bounds.round(3).tolist())
