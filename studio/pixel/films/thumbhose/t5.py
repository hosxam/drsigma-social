import re
s=open('/home/claude/px/vid/steaksoup/oldman.py').read();s=s[:s.index("if __name__")]
s=s.replace('/home/claude/px/vid/steaksoup/a/','/home/claude/px/vid/thumbhose/a/').replace("['D']","['T']").replace("'D')","'T')").replace("2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc","2e120e 54241a 7e3e2a a45c3e c07a54 d6966e e6b088 f2c8a2 fadcc0 feecd8").replace("34323a 504e58 706e7a 94929e bcbac4","4a4a56 6e6e7c 9494a2 bcbcc8 e0e0e8").replace("2a2830 45434d 62606c 827f8c a3a0ac c6c3cd e6e4ea","484854 6c6c7a 9090a0 b0b0be cecedA e6e6ee fafafe".lower()).replace("early sixties, short grey beard, burgundy shirt. he chews","78, white beard, striped blue shirt")
open('oldman.py','w').write(s)
