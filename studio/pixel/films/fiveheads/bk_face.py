"""two close faces: the winner (coral scarf, teal dress) and a patient (cream scarf, plum dress)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/fiveheads')
import geope
from geope import *
from facepe import paint
import time;t0=time.time()
exec(open('/home/claude/px/vid/headcount/bk_ppl.py').read().split('def jaw')[1].join(['def jaw','']).split('def finger')[0])
CO=hx('300a10 541420 7c2430 a63a40 cc584e e67a62 f59c7c fcbc9c fed8be fff0e2 ffffff');TE=hx('04181c 08282e 0e3e44 16565c 227076 348a8c 50a4a2 78bcb6 a4d6cc ceebe2 f0faf6')
IV=hx('3a3040 5c5060 7e7078 a0908e beaea2 d6c8b6 e8dcca f4ecdc fcf7ec ffffff ffffff');PM=hx('140a22 241238 381c52 4e2a6c 663c86 8052a0 9a6cb8 b68ace d0ace2 e8d0f2 f8ecfc')
SKB=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff');SKC=hx('1c0a08 32160e 4c2618 683824 844e34 9e6648 b68060 cc9c7c e0ba9c f0d8c0 fcf0e4')
o=dict(W=face(SKB,CO,TE,hx('2a0c10 481820 6a2a30 8a3e40 a85450 c06c62 d48878 e4a692 f0c2ae f8dccc fff2e8'),1.0,-7),P=face(SKC,IV,PM,hx('241c2c 3c3244 564a5a 706470 8a7e86 a4989a beb2ae d4c8c0 e6dcd2 f4ece2 fffaf2'),1.05,8));pickle.dump(o,open('/home/claude/px/vid/fiveheads/a/face.pkl','wb'));print(time.time()-t0)
show([dict(im=paint(q['im'],q['P'],q['face'],.92,0,(0,0),1,0,.7 if i==0 else .1,0,.10),m=q['m']) for i,q in enumerate((o['W'],o['P']))],'/home/claude/px/vid/fiveheads/t/face.png',k=1.3,bg=(190,130,70))
