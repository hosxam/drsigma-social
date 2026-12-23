import sys;sys.dont_write_bytecode=True;sys.path[:0]=['/home/claude/px/vid/quietmanager','/home/claude/px']
import bppl as B
from bppl import *
ME='/home/claude/px/vid/sealedsoil/'
HJ=hx('2a2018 463828 68543c 8a7254 a88e6c c2aa86 d6c2a0 e6d6ba f2e8d4 faf4e8 ffffff');SC=hx('04160e 0a2a1c 123e2a 1c543a 2a6c4c 3e8462 589e7a 7ab898 a2d0b6 cce6d6 eefaf2')
SKW=hx('2e140e 52261a 7a4028 a05c3a c07a4e d69868 e6b486 f2cca2 fae0c0 fef0de ffffff')
d=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',SC,'skin',drape)],w=300,h=520,ext=.50,cen=(0,.690,0),yaw=8,pitch=0,aon=16,deform=lambda v,n:hijab(v,n)))
o=pk(d);o['pid']=d['pid'].astype(np.int16);o['names']=d['names'];pickle.dump(o,open(ME+'a/surg.pkl','wb'));print(d['names'],o['face'].sum());show([d],ME+'t.png',k=1)
