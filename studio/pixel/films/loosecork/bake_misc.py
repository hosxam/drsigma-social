"""knees-and-chest pose (fully clothed, covered), upside-down bottle, baby leg as a stopper, theatre doors"""
from r3 import *
from fet import SKN
from bake_people import P_
from film3 import ramp
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);OL=(22,14,30)
BUT=hx('5c3410 8c5818 b88026 dca83c f0c85c fae088 fef0b8 fffae4');MSK=hx('3a1610 5e281c 86402c a85c3e c67c54 dc9c70 ecbc92 f8dcba fff0da')
def kneel(br=0.):
    """side view, head to the left on a pillow. long gown, hijab, sheet over hips and legs"""
    s=S();s.at(rotm(8,-16,0))
    s.ell((-1.95,.16,0),(.80,.24,.75),4,0,0);s.ell((-1.80,.24,.1),(.62,.16,.6),4,0,.1,1)
    # sheet over hips, thighs and lower legs : one loose drape
    s.chain([(1.02,1.42,0),(1.10,.75,0),(1.16,.30,0)],[.62,.60,.56],5,1,.25);s.chain([(1.1,.32,0),(1.9,.26,0),(2.45,.20,0)],[.50,.42,.34],5,1,.3)
    s.chain([(1.0,1.42,0),(.52,1.22,0)],[.62,.58],5,1,.2)
    # gown
    s.chain([(.70,1.28,0),(.15,1.05,0),(-.45,.74,0),(-.92,.50,0)],[.53,.52,.47,.40],1,2,.25);s.ell((.10,.72-.02*br,0),(.62,.46+.02*br,.50),1,2,.25)
    # arms: upper arm down, forearm flat, towards the pillow
    for z,g in((.46,3),(-.46,4)):s.chain([(-.86,.56,z*.9),(-.98,.18,z*1.25),(-1.62,.10,z*1.15)],[.23,.20,.14],1,g,.12);s.ell((-1.76,.10,z*1.1),(.15,.085,.11),3,g,.05)
    # head on its side, face to the viewer, scarf
    s.ell((-1.52,.62,.06),(.42,.40,.42),2,5,0);s.chain([(-1.30,.62,0),(-.95,.58,0)],[.36,.40],2,5,.18)
    s.ell((-1.60,.58,.34),(.23,.26,.20),3,6,0);s.ell((-1.66,.56,.54),(.045,.05,.05),3,6,.05)
    sc=58;o=s.render(W,H,.18,.6,sc,6,.5);fold=.022*np.sin(o['P'][...,0]*7+1.5*np.sin(o['P'][...,1]*2.4)+nz(40,4)*1.2)+.0015*nz(1.5,6)
    im,M=shade(o,{1:(P_['lilac'],.05,.95),2:(P_['rose'],.12,1.05),3:(MSK,.1,1.),4:(hx('6e76a0 98a2c4 c0c8de e0e6f2 fafcff ffffff'),0,1.),5:(BUT,.05,1.)},dz=.8,edge=.12,ol=OL,bump=np.where(np.isin(o['m'],(1,2,5)),fold,0))
    P=o['P']@rotm(8,-16,0);x,y,z=P[...,0],P[...,1],P[...,2];f=(o['m']==3)&(z>.40)&(x<-1.3)&(y>.3)
    for ex in(-1.70,-1.52):im[f&(np.abs(x-ex)<.055)&(np.abs(y-.64-.35*(x-ex)**2*8)<.014)]=(40,18,22);im[f&(np.abs(x-ex)<.06)&(np.abs(y-.715)<.012)]=(66,36,30)
    im[f&(np.abs(x+1.62)<.055)&(np.abs(y-.44)<.013)]=(120,40,46);return im,M
def leg():
    s=S();s.at(rotm(-4,-22,0));s.chain([(0,1.9,0),(.10,.9,0),(.06,.4,0),(-.05,-.75,0)],[.44,.32,.27,.165],1,0,.14);s.chain([(-.05,-.75,0),(.11,-.93,0),(.36,-.98,0)],[.175,.16,.13],1,0,.08);s.ell((-.11,-.86,0),(.14,.14,.14),1,0,.06)
    for i in range(5):s.ell((.46-.015*i,-1.0,-.10+.06*i),(.07,.055,.05),1,0,.02)
    o=s.render(W,H,0,0,64,5,.4);return shade(o,{1:(SKN,.12,1.02)},dz=.8,edge=.10,ol=(34,10,22),tint=.018*noise(H,W,5,2))
# upside-down bottle: half width as a function of y
def hw(y):return np.interp(y,[-40,196,214,234,254,270,284,300,392,394,398,412,416],[104,104,101,92,76,58,44,37,35,40,43,43,40])
def bottle():
    w=hw(Y);u=(X-150)/w;k=(np.abs(u)<1)&(Y<416);v=.34-.22*u+.30*np.exp(-((u+.72)/.10)**2)+.16*np.exp(-((u-.80)/.07)**2)+.03*nz(12,3)
    wat=ramp(np.clip(v+.06*np.sin(Y/13+X/37+nz(20,5)*2),0,.99),hx('0a2c5c 124a84 1e6eac 3496cc 62bce2 a4e0f4 e6faff'),.9);air=ramp(np.clip(v*.8-.05,0,.99),hx('241c5c 3a3080 5a50a4 8a86c8 c4c6ea ffffff'),.9)
    e=k&((1-np.abs(u))*w<2.2);g=k&(np.abs(u+.80)<.045)&(Y>24)&(Y<200);rim=k&(Y>393)
    return dict(wat=wat,air=air,m=k,e=e|(k&(np.abs(Y-393)<1)),g=g,rim=rim)
def cork():
    w=np.interp(Y,[326,392,432],[34,37,42]);a=X-150;top=326-6*np.sqrt(np.clip(1-(a/34)**2,0,1))*0;bot=428+7*np.sqrt(np.clip(1-(a/42)**2,0,1));m=(np.abs(a)<w)&(Y>top)&(Y<bot);u=a/w;n=nz(2.2,3);n2=nz(6,9)
    v=.60-.30*u-.25*np.clip(np.abs(u)-.7,0,1)-.20*(n>1.1)-.09*(n2>1.)+.03*n;im=ramp(np.clip(v,0,.99),hx('4a240c 744016 9c6228 c08842 daac64 eecc90 fae6ba fff6de'),.8);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(36,14,10);return im,m
DR=hx('123a5c 1c5a80 2c80a0 48a8b8 80d0cc c4f0e0 f2fff6')
def leaf():
    h,w=330,112;y,x=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,2,6);v=.56-.0012*y+.05*n-.10*(x>w-8)+.10*(x<5);im=ramp(np.clip(v,0,.99),DR,.8);im[:2]=im[-2:]=OL;im[:,:2]=im[:,-2:]=OL
    im[236:276,2:-2]=ramp(np.clip(.6-.012*(y-236)+.05*n,0,.99),hx('4a5464 78849a a8b4c4 d6dee6 ffffff'),.8)[236:276,2:-2];im[235:236,2:-2]=OL;q=(np.abs(x-58)<26)&(np.abs(y-92)<40);im[(np.abs(x-58)<29)&(np.abs(y-92)<43)]=OL;im[(np.abs(x-58)<28)&(np.abs(y-92)<42)]=(206,216,226);g=ramp(np.clip(.95-.008*(x+y-90),0,.99),hx('6ab8c8 a0dce4 d8f6f4 ffffff'),.8);im[q]=g[q];im[q&(np.abs(x-y+34)<3)]=(255,255,255);im[160:206,10:15]=(230,236,240);im[160:206,15:17]=(60,80,90);return im
def hall():
    v=.42+.04*nz(20,3)+.20*np.exp(-(((X-150)/90)**2+((Y-120)/90)**2));im=ramp(np.clip(v,0,.99),hx('2a1c4c 44306c 64508e 8a7cb2 b8b0d6 e4e2f4'),.9);f=Y>404;q=ramp(np.clip(.44+.10*np.sin((X-150)/(np.abs(Y-330)+1)*22)+.03*nz(3,5),0,.99),hx('241c34 40345a 625482 8a7eaa b8b0d0'),.9);im[f]=q[f];im[402:406]=OL;return im
def theatre():
    r=np.hypot((X-150)/1.2,Y-150);v=.30+.50*np.exp(-(r/95)**2)+.03*nz(14,3);im=ramp(np.clip(v,0,.99),hx('0c2c44 14506a 24809a 54b4bc a0e0d8 e4fcf0 ffffff'),.95)
    im[(X%26<1)|(Y%26<1)]=(im[(X%26<1)|(Y%26<1)]*.88).astype(np.uint8);k=((X-150)/70)**2+((Y-150)/20)**2;im[k<1.12]=OL;im[k<1]=(220,232,238)
    for x in(108,136,164,192):q=((X-x)/12)**2+((Y-152)/9)**2;im[q<1.2]=(230,190,90);im[q<1]=(255,252,226)
    im[60:131,147:153]=(200,212,222);im[60:131,152:154]=OL;return im
if __name__=='__main__':
    O=dict(kneel=[kneel(b) for b in(0,.5,1)],leg=leg(),bot=bottle(),cork=cork(),leaf=leaf(),hall=hall(),thea=theatre());pickle.dump(O,open(AD+'misc.pkl','wb'))
    b=O['bot'];t=np.zeros((H,W,3),np.uint8)+np.uint8([30,26,80]);t[b['m']]=b['wat'][b['m']];t[b['e']]=OL;t[b['g']]=255
    show([rgba(*O['kneel'][0]),rgba(*O['leg']),t,rgba(*O['cork']),O['hall'],O['leaf'],O['thea']],D+'tmp/m.png',k=1.2)
