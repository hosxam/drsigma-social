import sys
D='/home/claude/px/vid/farend/a/'
s=open('/home/claude/px/vid/eyebrow/bake.py').read().replace('/home/claude/px/vid/eyebrow/assets_local/',D)
sys.argv=['x','C']
s=s.replace("MEN=dict(","MEN=dict(C=(hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda ffffff'),hx('08060a 0c080c 140f14 1c151a 261d22 32262c 40323a 54434a 6c585e 8a747a b4a0a4'),hx('060c2c 0c1648 142268 1c3288 2646aa 345ec8 4c7cde 6e9cec 98bcf6 c4dafc ecf4ff')),")
exec(s)
