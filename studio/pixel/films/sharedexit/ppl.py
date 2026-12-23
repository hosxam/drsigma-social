"""live faces: H = the man (dark hair, short beard, violet jumper), P = an older man, wife = a woman in a coral scarf"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sharedexit')
src=open('/home/claude/px/vid/sharedexit/lp_people.py').read().split("if __name__")[0].replace("s.who=='K'","s.who in 'KH'").replace("if who=='P':","if who=='P':",1);exec(src)
FA.PAL['H']=dict(SK=hx('240e0a 421c12 62301c 844628 a45e38 c0784c d69464 e6b082 f2caa0 fae0c0'),LIP=hx('300e10 562022 7c3a36 9a5248 b46c60 cc8a7c e4b0a0'),IR=hx('140a06 2c180c 4a2a14 6a401e 8a5a2e a87a48 cca878'),BR=hx('0a0607 140c0e 221617 34262a 54424a'))
