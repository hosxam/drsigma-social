from scen import *
def S(fs,n):cv2.imwrite(HERE+'ref/'+n,np.concatenate(fs,1)[...,::-1])
f=close(FC,1.,20,(.03,.03));x,y=FC.px(0,0,2);ice(f,1.,x,y,1.,1.)
S([junction(1.,[(1.-.45,range(9),[])],flash_=1),f,tube(1,1,0,0),throat(1.,1)[0],door(1,.6,0)],'m.png')
