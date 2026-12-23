import re
src_=open('/home/claude/px/vid/loststreams/hands.py').read().split("if __na"+"me__=='__main__'")[0];exec(src_)
BRN=hx('2c100e 502420 7a3c30 a05842 c07858 d89672 eab08c f6c8a6 fcdec2 fff0de ffffff').astype(np.uint8)
SLV=hx('180a26 2a1440 40205e 58307c 72449a 8c5eb4 a67ccc c09ce0 d8bef0 ecdcfa ffffff')
s0=sleeve;o={}
o['claw']=[shot(*CL(q),mir=-1,yaw=180,pitch=30,roll=75,w=420,h=380,ext=2.85,cen=(.35,.0,0),aon=14) for q in np.linspace(0,1,4)]
sleeve=lambda m,y0=-1.75:s0(m,y0)
o['arm']=shot(*OPEN,w=420,h=600,ext=3.6,cen=(0,-.62,0),yaw=0,pitch=0,aon=14)
pickle.dump(o,open(HERE+'a/hands.pkl','wb'));show([o['claw'][0],o['claw'][3],o['arm']],HERE+'t/h.png',bg=(20,30,70),k=1)
