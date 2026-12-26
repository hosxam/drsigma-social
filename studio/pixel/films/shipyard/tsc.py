import sys;sys.path.insert(0,'/home/claude/px/vid/shipyard')
from scen import *
im=[]
im.append(street(0,0));im.append(street(1,man=1,rise=1.));a=PLT.copy();b=ramp(np.clip(.8-Y_/600,0,.99),hx('0c2434 205466 4a929a f0c090'),.9).astype(np.uint8);lungs(b,0,1.);porthole(a,150,240,118,b);im.append(a)
im.append(wall(1,0,.25)[0]);x=wall(1,.5)[0];mac(x,150,150,0);fibro(x,80,240,.2,0);needle(x,220,120,.5,120,3);im.append(x);im.append(wall(1,1.,2.6)[0]);im.append(tunnel(0,.5));im.append(xray(0,1.));z=PLT.copy();lungs(z,0,0,tree=.8);im.append(z)
v,_=view(wall(1,.5)[0],150,250,1.1);score(v,9,12,.5);im.append(np.pad(v,((0,40),(0,30),(0,0))))
cv2.imwrite(D_+'t/sc.png',np.concatenate([np.concatenate(im[:5],1),np.concatenate(im[5:],1)])[...,::-1])
