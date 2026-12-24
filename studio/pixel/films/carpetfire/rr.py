"""my own copy of the scene renderer with extra tissue surfaces, plus the night ward palettes"""
import sys;sys.path.insert(0,'/home/claude/px/vid/carpetfire')
import re as _re
from geo import *
import geo
_src=open('/home/claude/px/vid/carpetfire/geo.py').read();_s=_src[_src.index('def render('):_src.index('def light(')]
_s=_s.replace("elif s=='flatc':tint[k]=.25","""elif s=='flatc':tint[k]=.25
        elif s=='sheet':ht[k]=(.0045*vn(A*np.array([1,.35,.8]),11,8)+.0012*vn(A*np.array([.6,1,1.]),36,2))[k]
        elif s=='leg':tint[k]=(.022*n1+.03*n0-.13*(vn(A*np.array([1.,.16,1.]),900,6)>1.05)*np.clip((A[...,2]+.12)*14,0,1))[k];gl[k]=.06
        elif s=='fat':
            w_=worley(A,k,.0085);ht[k]=(.0034*np.sqrt(np.clip(w_,0,1)))[k];tint[k]=(-.22*(w_<.10)+.05*n1)[k];gl[k]=.40
        elif s=='fascia':
            q=A@FIB;tint[k]=(.075*np.sin(q*1500+2.*n1)+.05*np.sin((A@FIB2)*900+1.5*n1)+.05*n1)[k];gl[k]=.50
        elif s=='muscle':
            q=A@FIB2;ht[k]=(.0011*np.abs(np.sin(q*420+1.2*n0)))[k];tint[k]=(.10*np.sin(q*1750+2.*n1)-.16*(np.abs(np.sin(q*210+.6*n0))<.13)+.03*n1)[k];gl[k]=.34""")
FIB=np.array([.35,.9,.2]);FIB2=np.array([.9,-.12,.40])
def worley(A,k,s):
    """distance to cell borders, 0 = septum (fat lobules)"""
    P=A[k]/s;i=np.floor(P).astype(int);d1=np.full(len(P),9.);d2=np.full(len(P),9.)
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                j=i+[a,b,c];h=(j[:,0]*73856093)^(j[:,1]*19349663)^(j[:,2]*83492791);r=np.stack([((h*q)&0xffff)/65535. for q in(2654435761,1597334677,3812015801)],1);d=np.linalg.norm(j+.15+.7*r-P,axis=1);n=d<d1;d2=np.where(n,d1,np.minimum(d2,d));d1=np.where(n,d,d1)
    o=np.zeros(A.shape[:2]);o[k]=d2-d1;return o
exec(compile(_s,'rr_render','exec'))
from room import pal_,q8,P2,paint,BBt
C_=dict(sheet=hx('1c2436 2c384e 40506a 586a86 7286a0 8ea2b8 a8bacc c2d0de d8e2ec ecf2f8 ffffff'),trou=hx('060a24 0c143c 142258 1e3478 2c4a9a 3e64b8 5882d0 7aa2e2 a0c0ee c8dcf8 eef6ff'),trou2=hx('04180e 08281a 0e3e2a 185a3e 247654 38906a 54a884 7cc2a2 a6d8c0 d0ece0 f2fcf8'),
 rail=hx('141c30 22304a 364a68 4e6688 6a86a6 88a4c0 a6bed4 c2d4e4 dce8f0 f0f6fa ffffff'),floor=hx('080c1c 0e162c 16223e 203052 2c4068 3a5280 4c6898 6482b0 86a0c6 b0c2dc dce6f2'),wall=hx('0a1024 101a36 18284a 223860 2e4a78 3c5e90 5076a6 6a90ba 8eaece b8cee2 e2ecf6'),
 skA=hx('2c1010 522219 7e3e2a a45c3c c27a50 da9868 ecb688 f7cfa6 fde3c4 fff2dc fffaf0'),skB=hx('180a08 301610 4a261a 663a26 825034 9c6846 b4825c ca9e78 dfbc9a f0d8be fcf0e2'),
 fat=hx('3a1c06 6a3a0c 9a5e16 c48426 e0a63a f0c258 f8d87c fce8a2 fff4c8 fffae4 ffffff'),fas=hx('3a3a5c 5a5c84 7e82a6 a0a6c2 bec4d8 d4dae8 e6eaf2 f2f5fa fafcfe ffffff ffffff'),mus=hx('20040c 3e0a14 60121e 84202a a63238 c24c48 d86c5e e89080 f4b6a4 fcd8ca fff0ea'),der=hx('4a1a1e 7a322e a65246 c87662 e09c82 f0bea2 f8d8c2 fdeadc fff6ee ffffff ffffff'))
