"""colours of this film: night cabin (ink blue, sea-green seats, amber reading light), coral scarf, ice-blue tunic, cobalt trousers"""
import numpy as np
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],np.uint8)
SKW=hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc ffffff')
SKD=hx('1e0a08 361812 52281c 703c2a 8e523a a86a4c c08664 d6a484 e8c2a6 f6e0cc ffffff')
HIJ=hx('2c0610 4c0c1a 741628 9c2436 c03844 d8545a e87874 f29c94 f8c0b8 fce0da fff6f4')
TUN=hx('142238 20344e 304c6c 44688c 5e86a8 7ca4c2 9cbfd6 bcd6e6 d8e8f2 eef6fa ffffff')
NAV=hx('060a20 0a1238 121e58 1c2e7c 2a429e 3e5cba 5a7ad0 7e9ae0 a6bcee ccdaf8 f2f6fe')
SOCK=hx('302c40 4c4860 6a6680 8a86a0 aaa6bc c4c2d2 dadae4 ececf2 f8f8fa ffffff ffffff')
SHOE=hx('1c0a10 32121c 4e1e2a 6e2e3a 8c4450 a85e68 c07e84 d6a2a4 e8c6c6 f6e6e4 ffffff')
WALL=hx('0e1426 18213a 242f50 323f68 445482 5a6c9a 7488b2 94a6c8 b6c4dc d8e0ee f6f8fc')
CREAM=hx('362a34 54444a 746062 968078 b4a090 cebcaa e2d4c2 f0e6d8 faf4ea ffffff ffffff')
SEATC=hx('03141a 062228 0b343a 124a4e 1c6264 2a7c7a 429690 66b0a6 92cabe c0e2d8 eef8f4')
CARP=hx('0c0a1e 141030 1e1846 2a225c 393072 4c4288 645a9e 8078b2 a29cc8 c8c4de f0eef8')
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
