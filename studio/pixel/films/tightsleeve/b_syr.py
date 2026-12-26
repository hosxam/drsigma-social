"""a real syringe for the steroid: borrowed sculpt, milky fluid, 10 plunger steps"""
import sys,pickle;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/px/vid/twodoses')
import b_syr as B
from r3 import rgba
B.GD=B.hx('4a5478 7682a2 a2aec6 c6d0de e2e8ee f4f6f8 ffffff ffffff')
F=[B.syr(i/9,-46,300,300,2.6,2.6,33) for i in range(10)]
pickle.dump(dict(f=F,tip=(150-2.6*33,150+2.6*33)),open('/home/claude/px/vid/tightsleeve/a/syr.pkl','wb'))
import cv2;cv2.imwrite('/home/claude/px/vid/tightsleeve/w/syr.png',cv2.resize(rgba(*F[3])[...,[2,1,0,3]],None,fx=2,fy=2,interpolation=0))
