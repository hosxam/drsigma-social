import sys;sys.path[:0]=['/home/claude/px/vid/flickerlamp']
from b_tab import *
from facepe import paint as fpaint
import types
_s=open(HERE+'face0.py').read();exec(_s[_s.index('def seg('):_s.index("if __name")])
o=shot_(sys.argv[1],5);im=np.clip(o['n']*.6+o['d']*.45+o['l']*.6,0,255).astype(np.uint8);f=o['f'];a,b,c,e=f['o'];q=fpaint(im[a:b,c:e],f['A'].astype(float),f['k'],.9,0,(0,0),1,0,.9);q=age(q,f['A'],f['k']);im2=im.copy();im2[a:b,c:e]=q;saveim([im,im2],'t1.png',1.6);saveim([q],'t1f.png',8)
