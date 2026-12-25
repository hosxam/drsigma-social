import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
n=sorted({x for x,_ in load('hra/brain.glb')});print(len(n));print([x for x in n if any(k in x.lower() for k in('nigra','peduncle','pons','medulla','midbrain','atrium','ventric','cerebell','collic'))]);print([x for x in n if x.endswith('L')][:80])
