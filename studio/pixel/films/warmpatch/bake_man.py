import sys;sys.path.insert(0,'/home/claude/px/mesh')
s=open('/home/claude/px/vid/vertigo/body.py').read();exec(s)
D='/home/claude/px/vid/warmpatch/a/'
GR=hx('04160e 08281a 0e3e28 16573a 20724c 2f8f60 4bab78 74c596 a0dcb6 cef0d8 f2fcf4')
HR=hx('050308 0a070c 100c12 18121a 211a24 2c2430 3a3040 4c4252 645a6a 82788a a8a0b0')
kw=dict(pal=GR,hair=HR)
o={}
o['front']=person(E3,Ry(0),E3,300,520,.36,(0,.775,0),aon=16,**kw)
o['q']=person(Ry(6),Ry(22),Rx(4),300,520,.36,(0,.775,0),aon=14,**kw)
o['bed']=person(bedR(14*.86),bedR(18),E3,400,300,.36,tuple(NK+[.022,.012,0]),aon=14,**kw)
o['prof']=person(E3,E3,Ry(90),300,340,.36,tuple(NK+[0,.045,0]),aon=14,**kw)
o['close']=person(Ry(6),Ry(20),Rx(4),300,520,.150,(-.002,.800,0),aon=16,**kw)
pickle.dump(o,open(D+'man.pkl','wb'))
