from geo import *
import time;t=time.time();cloth()
W=[('skinf','.','skin','skin'),('hijab','.',HJ,'smooth'),(D+'tunic.glb','.',TU,'smooth')]
a=sprite(W,300,520,ext=.368,cen=(0.0,.705,0),yaw=8,pitch=0,aon=10,deform=hijab)
b=sprite([(D+'tunic.glb','.',TU,'smooth'),(D+'trous.glb','.',TR,'smooth')]+W[:2],300,520,ext=1.75,cen=(0,.0,0),yaw=20,pitch=0,aon=10,deform=hijab)
print(time.time()-t);show([a,b],'/tmp/an/t1.png',k=2)
