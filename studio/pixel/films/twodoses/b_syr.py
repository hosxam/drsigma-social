"""syringe, needle down-left along the axis, 12 plunger steps; and an upright one"""
from r3 import *
A_='/home/claude/px/vid/twodoses/a/'
MET=hx('28304a 4a5672 74849e a4b4c8 d0dce6 f0f6fa ffffff');GLS=hx('14304a 28546e 4a8098 7cb0c0 b0d8e0 dcf4f6 ffffff');GD=hx('5a2604 8c4406 c07010 e89c1e fcc440 ffe27c fff4be ffffff');BLK=hx('0a0a18 1a1a30 2e3050 4a4e72 74789a a8acc4');HUB=hx('3a0a34 6a1a5c a03488 cc5cb0 ec94d2 ffd0ee ffffff');WHT=hx('343c58 5a6480 8490aa aab4c8 ccd4e0 e6ebf2 f8fafc ffffff')
def syr(pl,rz,w,h,cx,cy,sc):
    """tip at origin, axis +y. pl 0 full .. 1 empty"""
    s=S();s.at(rotm(0,0,rz)@rotm(0,-20,0));L=2.6;b=2.1
    s.cone((0,.03,0),(0,1.62,0),.030,.042,1,0,0);s.cone((0,1.55,0),(0,1.80,0),.12,.17,5,1,.0);s.cone((0,1.80,0),(0,b,0),.20,.22,5,1,.03)
    s.cone((0,b+.12,0),(0,b+L,0),.42,.42,2,2,0);s.cone((0,b,0),(0,b+.14,0),.24,.40,2,2,.05);s.box((0,b+L+.03,0),(.74,.055,.42),.05,2,3,.02)
    top=b+.22+(L-.30)*(1-pl);s.cone((0,top,0),(0,top+L+.02,0),.13,.13,4,4,0);s.box((0,top+L+.05,0),(.40,.07,.40),.05,4,4,.02)
    o=s.render(w,h,cx,cy,sc,7,.45);Q=o['P']@(rotm(0,0,rz)@rotm(0,-20,0));x,y,z=Q[...,0],Q[...,1],Q[...,2];m=o['m'].copy();g=m==2;in_=g&(y>b+.10)&(y<b+L-.02)
    # radial place across the barrel in the picture plane
    c_,s_=math.cos(math.radians(rz)),math.sin(math.radians(rz));yy,xx=np.mgrid[0:h,0:w];wx=(xx-w/2)/sc+cx;wy=(h/2-yy)/sc+cy;u=(wx*c_+wy*s_)/.42;core=np.abs(u)<.84
    m[in_&core&(y<top)]=3;m[in_&core&(y>=top)&(y<top+.17)]=6;m[in_&(np.abs(u)<.34)&(y>=top+.17)]=4
    tick=in_&(np.abs((y*6.6)%1-.5)>.42)&(u>.18)&(u<.80);tint=np.zeros((h,w));bub=.05*np.sin(y*9+u*5)
    im,M=shade(dict(o,m=m),{1:(MET,.6,1.15),2:(GLS,.7,.95),3:(GD,.6,1.12),4:(WHT,.3,1.),5:(HUB,.5,1.05),6:(BLK,.5,1.1)},dz=.8,edge=.14,ol=(14,10,28),tint=bub*(m==3))
    im[tick]=(20,20,44);k=in_&(np.abs(u+.62)<.07);im[k]=(255,255,255);k=in_&(np.abs(u-.80)<.04)&(y<top);im[k]=(255,236,170)
    return im,M
if __name__=='__main__':
    O={};N=12
    # diagonal: tip in the middle of a 640x640 tile so it can be put anywhere
    O['dia']=[syr(i/(N-1),-34,460,640,2.6,3.9,64) for i in range(N)]        # tip pixel below
    O['dtip']=(460/2-2.6*64,640/2+3.9*64)
    O['up']=[syr(i/(N-1),0,130,420,0,3.6,44) for i in range(N)];O['utip']=(65,210+3.6*44)
    pickle.dump(O,open(A_+'syr.pkl','wb'));print(O['dtip'],O['utip']);show([rgba(*O['dia'][0]),rgba(*O['dia'][8]),rgba(*O['up'][0]),rgba(*O['up'][11])],'/home/claude/px/vid/twodoses/t/s.png',k=1,bg=(60,70,110))
