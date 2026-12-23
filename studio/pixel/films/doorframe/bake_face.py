"""his big face (front), pointing finger, back of his head, props"""
import sys,re
D='/home/claude/px/vid/doorframe/'
s=open('/home/claude/px/vid/eyebrow/bake.py').read().replace('/home/claude/px/vid/eyebrow/',D)
sys.argv=['x','C']
s=s.replace("MEN=dict(","MEN=dict(C=(hx('2c1010 4e2018 743524 9a4c32 b86845 d08860 e2a680 f0c2a0 f8dabe ffeede ffffff'),hx('060508 0b080b 120e11 1b1518 251d20 31272a 3f3437 544a4c 787072 a49e9e dcd8d8'),hx('041a12 08301f 0e4a2e 166440 208054 34986a 54b084 7cc6a0 a6dabe d0eedc f6fff8')),")
exec(s)
