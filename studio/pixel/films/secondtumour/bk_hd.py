from dhands import *
GLV=hx('0c1040 1a2468 2c3c92 4258b8 5e78d4 7e98e6 a2b8f2 c6d6fa e4ecfe ffffff')
def stop(aon=16):
    """left hand flat, back of the hand up, fingers to the left, with a gown cuff"""
    o=shotd(None,Rv(lat*1.0+u*.10,D_+lat*-.15-u*.12),wr+u*.30,2.7,400,300,aon,sub=2,curl={2:(6,12,8),3:(6,12,8),4:(8,14,8),5:(10,16,10),1:(-6,2,6)},spr={2:9,3:2,4:-5,5:-12,1:14},op=(8,-6),flex=-4)
    h,w=o['m'].shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=GLV[np.clip(np.floor(np.clip(o['v']*.9,0,.999)*10+b*.62),0,9).astype(int)];im[o['e']]=(10,12,44);a=o['a'];CF=hx('0a2434 113648 1a4e62 26687c 348496 4a9eac 6cb6be 94ccd0 bce0e0 dcf0ee')
    cu=o['m']&(a<-.30);im[cu]=CF[np.clip(np.floor(np.clip(o['v']*.95+.03*np.sin(a*60),0,.999)*10+b*.62),0,9).astype(int)][cu];im[o['m']&(np.abs(a+.30)<.018)]=(10,30,40);im[o['m']&(np.abs(a+.24)<.012)]=(20,28,96);return dict(im=im.astype(np.uint8),m=o['m'],jp={f:[tuple(map(float,q)) for q in v] for f,v in o['jp'].items()},wr=tuple(map(float,o['wr'])))
