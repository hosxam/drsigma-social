import re
src_=open('/home/claude/px/vid/leaningpipe/hands.py').read().split("if __na"+"me__=='__main__'")[0];exec(src_)
BRN=hx('2a120c 4c2214 703820 945030 b46c42 cc8656 e0a274 eebc92 f8d6b2 fdeacc fffaf0').astype(np.uint8)
SLV=hx('3a3040 5c5058 847670 a89a88 c6b8a0 dccfb6 ebe1ca f5eedc fbf7ea fffdf6')
POINT=({2:(4,10,6),3:(62,74,40),4:(66,76,42),5:(68,74,40),1:(24,34,30)},{2:4,3:1,4:-3,5:-7,1:2})
o={}
s0=sleeve
if __name__=='__main__':
    t=shot(*POINT,w=300,h=520,ext=3.9,cen=(0,.18,0),aon=4);print({k:np.round(v,0).tolist() for k,v in t['J'].items()})
    tip=t['J'][2][3];cx=(tip[0]-150)*3.9/520*-1;cy=.18-(tip[1]-260)*3.9/520;print(cx,cy)
    t2=shot(*POINT,w=300,h=520,ext=1.25,cen=(-cx if 0 else cx,cy-.42,0),aon=14);print(t2['J'][2]);o['pt']=t2
    o['claw']=[shot(*CL(q),mir=-1,yaw=180,pitch=30,roll=75,w=420,h=380,ext=2.85,cen=(.35,.0,0),aon=12) for q in np.linspace(0,1,4)]
    sleeve=lambda m,y0=-1.75:s0(m,y0)
    o['arm']=shot(*OPEN,w=420,h=600,ext=3.6,cen=(0,-.62,0),yaw=0,pitch=0,aon=14)
    pickle.dump(o,open(HERE+'a/hands.pkl','wb'));show([t,o['pt'],o['claw'][0],o['claw'][3],o['arm']],HERE+'t/h.png',bg=(20,40,88),k=1)
