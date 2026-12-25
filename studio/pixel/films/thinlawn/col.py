"""colours of this film: morning cabin, berry seats, moss carpet; lilac scarf, leaf-green tunic, periwinkle trousers"""
import numpy as np
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],np.uint8)
SKW=hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc ffffff')
SKD=hx('1e0a08 361812 52281c 703c2a 8e523a a86a4c c08664 d6a484 e8c2a6 f6e0cc ffffff')
HIJ=hx('1c0c38 2e1658 44267a 5c3a9a 7752b6 926ecc ac8ce0 c4aaee d8c6f8 ebe0fd faf6ff')
TUN=hx('06221a 0b3826 125234 1c6e42 2c8a50 46a45e 68bc72 90d08c b6e2ac d8f0ce f4fcee')
NAV=hx('141630 20244a 303668 424a86 5862a2 727cbc 8e98d2 acb4e2 c8ceef e2e6f9 f8faff')
SOCK=hx('302c40 4c4860 6a6680 8a86a0 aaa6bc c4c2d2 dadae4 ececf2 f8f8fa ffffff ffffff')
SHOE=hx('1c0a10 32121c 4e1e2a 6e2e3a 8c4450 a85e68 c07e84 d6a2a4 e8c6c6 f6e6e4 ffffff')
WALL=hx('2c3448 465068 646e86 848ea2 a2abba bcc4ce d2d8de e4e8ea f0f2f2 f9faf8 ffffff')
CREAM=hx('362a34 54444a 746062 968078 b4a090 cebcaa e2d4c2 f0e6d8 faf4ea ffffff ffffff')
SEATC=hx('200614 380c22 541434 721e44 902c52 ac4060 c65a70 da7a84 ea9e9e f6c6c0 fdeae4')
CARP=hx('0a1c14 12301e 1e462a 2e5e36 427642 5a8e50 76a464 94ba7e b2ce9e d0e2c2 eef6e4')
STL=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff')
GREEN=hx('0c1a0c 162c14 22441e 325e2a 467a38 60964c 7eb066 a0c888 c2deae e2f0d6 fafdf6')
GREY=hx('12141e 1e222e 2e3442 414858 566072 6e798c 8a95a6 a8b1be c6ccd6 e2e6ea fafbfc')
PLAID=hx('2e1206 52220a 7c380e a65414 c8741e e0942e f0b248 f8cc70 fce2a2 fff2d2 ffffff')
AMB=hx('7a4a14 a86c1c d8982c f4c04c ffe08a fff4c8 ffffff')
HAIRP=hx('060407 09070a 0d0a0e 120e12 181318 20191e 2a2126 362b30 453840 584a52 6e5e66')
BONEP=hx('241a2c 43324a 6a5268 8e7484 b0969a cdb8b0 e2d2c4 f0e6d8 faf4ec ffffff ffffff')
MUSP=hx('24060c 460c14 74161c 98242a b83a38 d2564a e47a66 f2a088 fcc8b2 ffe6d6 ffffff')
VEIN=hx('0a0c30 141a54 22307c 344aa4 4c68c4 6c8adc 90acec b4caf6 d6e4fc f2f8ff ffffff')
GOLDP=hx('3a1e08 6a3a0c 98600f c48a1c e6b338 fad062 ffe594 fff4c6 fffdf0 ffffff ffffff');AQUA=VEIN
# home, two days later: warm morning
HWAL=hx('2e1c14 503222 764e34 9c6c48 bc8a60 d4a67c e6c09a f2d6b6 faead2 fff8ec ffffff')
WOOD=hx('1a0a0c 2e1414 48221c 643426 824a34 9e6446 b8805c ce9e78 e2bc9a f2dac0 fcf0e2')
MINT=hx('061c1c 0c3030 164a48 226662 34827c 4c9e94 6cb8aa 94d0c0 bce4d6 e0f4ec ffffff')
LEM=GOLDP;DADO=SEATC;COAT=CREAM;MUST=PLAID;FLO=WOOD
