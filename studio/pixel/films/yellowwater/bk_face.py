import geope;from geope import *
HJ=hx('06180e 0c2c1a 144428 1e5e36 2c7a48 429660 66b080 90c8a2 bcdec4 e2f2e4 ffffff');geope.TUc=hx('040c08 081a10 0e2a1a 163c26 205034 2e6646 44805c 649a78 8eb89c bcd6c4 e8f2ea')
TU=hx('101218 1c2028 2c323c 3e4652 525c6a 687484 828e9e 9eaab8 bcc6d0 dae0e6 f4f6f8')
pk=lambda d:dict(im=d['im'],m=d['m'],face=d.get('face'),pid=d['pid'],P=d['P'].astype(np.float32),view=d['view'],names=d['names'])
def go(ext,cy,yaw,cx=-.004,w=300):return fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n),w=w,h=520,aon=18,ext=ext,cen=(cx,cy,0),yaw=yaw,pitch=0))
o=[go(.40,.690,10),go(.40,.690,-22)]
pickle.dump([pk(d) for d in o],open(D+'face.pkl','wb'));show(o,'/home/claude/px/vid/yellowwater/v/f.png',k=1)
