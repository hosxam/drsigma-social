import film as F
with open('/home/claude/px/vid/seedwind/w/seg.rgb','wb') as f:
    for i in range(1388,1530):f.write(F.frame(i/30).tobytes())
