import geope;from geope import *
HJ=hx('080c2c 101a4c 1a2c74 2846a0 3c66c4 5a88dc 82aaea aac8f4 cde0fa e8f2fe ffffff');geope.TUc=hx('0a0a1e 141434 20204c 2e2e66 40427e 565a98 7276b0 9296c6 b4b8da d4d8ec f0f2fa')
TU=hx('1c0618 360c2c 541442 721e58 90306c ac4a82 c46a9a d890b4 eab8d0 f8e0ec ffffff')
SIS=(P_['skin'].astype(float)*.45+P_['skindark']*.55).astype(np.uint8);HS_=hx('0a1c14 123024 1c4a36 2a664a 3e8460 5ca27c 84be9c aed6bc d2eada ecf8f0 ffffff');TS=hx('2a1606 4c2a0c 744414 9c6020 c07e30 d89c4c eab878 f6d4a6 fcead0 fff8ee ffffff')
pk=lambda d:dict(im=d['im'],m=d['m'],face=d.get('face'),pid=d['pid'],P=d['P'].astype(np.float32),view=d['view'],names=d['names'])
def go(ext,cy,yaw,sk='skin',hj=HJ,tu=TU,cx=-.004,w=300):return fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),(D+'tunic.glb','.',tu,'skin',drape)],deform=lambda v,n:hijab(v,n),w=w,h=520,aon=18,ext=ext,cen=(cx,cy,0),yaw=yaw,pitch=0))
o=[go(.40,.690,-8),go(.62,.590,-6,w=440)];geope.TUc=hx('081410 10241c 183829 244e3a 34664c 4c8064 6a9a80 8eb4a0 b4cec0 d4e4da eef6f2');o.append(go(.62,.590,26,SIS,HS_,TS,w=440))
pickle.dump([pk(d) for d in o],open(D+'face.pkl','wb'));show(o,'/home/claude/px/vid/mutedbleed/v/f.png',k=1)
