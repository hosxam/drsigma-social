import sys;sys.path.insert(0,'/home/claude/px/vid/slowdoor')
from r3 import *
from film3 import ramp
from bake_room import relief
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax)
def bag(im,name=None):
    im=im.copy();cx=150;d=X-cx;w=np.where(Y<92,46+(Y-66)*.75,66)-np.clip((Y-228)/40,0,1)**2*40;k=(np.abs(d)<w)&(Y>62)&(Y<268)
    im[(np.abs(d)<w+2.4)&(Y>59.6)&(Y<270.4)]=(12,14,40);u=d/66;v=.56-.26*u+.13*np.cos(u*3.4+1)+.04*nz(10,3,.4);g=ramp(np.clip(v,0,.99),hx('2c5a80 4886a8 78b4cc a8d8e4 d4f0f4 f4fdff ffffff'),.9);im[k]=g[k]
    a=k&(Y<100);im[a]=(im[a]*.55+np.array([210,226,240])*.45).astype(np.uint8);e=k&(np.abs(Y-100)<1.2);im[e]=(255,255,255);e=k&(np.abs(d+52)<3)&(Y>104)&(Y<226)&(BB<.8);im[e]=(255,255,255)
    q=(np.abs(d)<7)&(np.abs(Y-74)<4);im[q]=(12,14,40);k=(np.abs(d)<2.2)&(Y<72);im[k]=(190,200,226);im[(np.abs(d-1.6)<.8)&(Y<72)]=(90,96,140)
    for i in range(8):y=114+i*15;im[y:y+2,200-(12 if i%2 else 7):200]=(20,50,90)
    x0,x1,y0,y1=108,184,130,190;im[y0-2:y1+2,x0-2:x1+2]=(12,14,40);im[y0:y1,x0:x1]=(246,241,226);im[y0:y0+9,x0:x1]=(18,144,138);im[y1-4:y1,x0:x1]=(18,144,138)
    # port, chamber, line
    k=(np.abs(d)<9)&(Y>=268)&(Y<284);im[(np.abs(d)<11)&(Y>=268)&(Y<286)]=(12,14,40);im[k]=ramp(np.clip(.6-.05*d,0,.99),hx('0a3c3a 128070 34bca8 90ecd8'),.7)[k]
    k=(np.abs(d)<19)&(Y>=284)&(Y<372);im[(np.abs(d)<21)&(Y>=282)&(Y<374)]=(12,14,40);g=ramp(np.clip(.36-.012*d+.3*(np.abs(d)>15),0,.99),hx('16204c 26386e 44609a 7c9cc8 c0d8ec ffffff'),.8);im[k]=g[k];q=k&(Y>338);g=ramp(np.clip(.6-.014*d,0,.99),hx('2c5a80 4886a8 78b4cc a8d8e4 d4f0f4 ffffff'),.8);im[q]=g[q];im[(np.abs(d)<19)&(np.abs(Y-338)<1)]=(255,255,255);k=(np.abs(d)<4)&(Y>=374);im[(np.abs(d)<5.4)&(Y>=374)]=(12,14,40);im[k]=(168,210,226);im[k&(d<-1)]=(244,252,255)
    k=(np.abs(d+12)<1.6)&(Y>=290)&(Y<332);im[k]=(255,255,255);return im

R=pickle.load(open(AD+'room.pkl','rb'));Q=pickle.load(open('/home/claude/px/vid/pph/assets_local/props.pkl','rb'));HN=pickle.load(open('/home/claude/px/vid/pph/assets_local/hands.pkl','rb'))
w=R['wall_day'];w=cv2.resize(w[40:300,20:170],(W,H),interpolation=0);w=(w*.62).astype(np.uint8)
def chart():
    im=ramp(np.clip(.80+.04*nz(20,3)+.02*nz(1.3,4)+.10*np.exp(-((X-60)**2+(Y-120)**2)/30000),0,.99),hx('a89878 c8b896 e2d6b6 f2ead0 fbf6e4 fffdf4'),.8)
    x0,x1,y0,y1=62,276,165,345
    for i in range(0,11):
        y=int(y1-i*(y1-y0)/10);im[y,x0:x1]=(150,190,196) if i%5 else (84,140,152)
    for i in range(0,9):
        x=int(x0+i*(x1-x0)/8);im[y0:y1,x]=(150,190,196) if i%4 else (84,140,152)
    im[y0-4:y1+2,x0-1:x0+2]=(34,40,60);im[y1-1:y1+2,x0:x1+3]=(34,40,60);return im
if __name__=='__main__':
    O=dict(bag=bag(w),belly=Q['belly'],rub=(HN['rub']['im'],HN['rub']['m']),chart=chart());pickle.dump(O,open(AD+'misc.pkl','wb'));show([O['bag'],O['belly'],O['chart']],'/tmp/sd/m.png',k=1)
