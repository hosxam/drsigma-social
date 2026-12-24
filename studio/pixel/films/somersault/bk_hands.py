import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
from hands import *
CUP=({2:(20,20,12),3:(18,22,12),4:(20,22,12),5:(24,22,14),1:(6,10,12)},{2:7,3:2,4:-3,5:-10,1:10})
SOFT=({2:(8,12,8),3:(9,13,9),4:(11,15,10),5:(14,16,11),1:(0,8,10)},{2:9,3:2,4:-4,5:-12,1:12})
if __name__=='__main__':
    A=sys.argv[1:]
    if 'q' in A:
        o=[shot(*SOFT,mir=m,w=260,h=420,ext=3.6,cen=(0,.2,0),aon=6,yaw=y,pitch=p) for m,y,p in((1,180,0),(-1,180,0),(1,180,35),(1,90,0),(1,270,0),(1,110,0),(1,250,0))]
        o+=[shot(*CUP,mir=1,w=260,h=420,ext=3.6,cen=(0,.2,0),aon=6,yaw=y,pitch=p) for y,p in((90,0),(270,0),(0,0),(130,0),(230,0))]
        show(o,HERE+'t/hq.png',bg=(20,90,70),k=.6)
