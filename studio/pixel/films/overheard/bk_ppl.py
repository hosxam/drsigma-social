"""the patient (ivory scarf, cobalt blouse), the doctor's pointing hand, her own hand at her neck, her head as glass with the brain"""
import sys;sys.path.insert(0,'/home/claude/px/vid/overheard')
from oorg import *
import ogeo as geo
A_='/home/claude/px/vid/overheard/a/';D=geo.D
IV=hx('2a2030 4a3c4c 6e5e68 948488 b4a6a2 d0c4b8 e4dac8 f2ead8 faf5e8 fffdf6 ffffff');CB=hx('060a24 0c143c 142258 1c3478 264a9a 3664b8 5080cc 78a0dc a4c0ea d0dff6 f2f7ff');geo.TUc=hx('140c20 241834 36264a 4a3660 604a78 786090 947caa b09cc2 ccbed8 e6deee faf8fc')
SKP=hx('2a120e 4c241a 703a28 965436 b87048 d28e62 e4aa80 f0c49e f8dabc feeedc ffffff');SKDOC=hx('1e0e0a 381c12 562e1e 74442c 925c3c ae7850 c6946a dab08a eaccac f6e4d0 ffffff')
COAT=hx('20283a 3c4860 5e6c88 8492ac a6b2c8 c2ccdc d8e0ea e8eef4 f4f8fa ffffff ffffff')
PT=({1:(30,34,24),2:(2,3,3),3:(62,70,40),4:(68,74,44),5:(72,78,46)},{1:-10,2:2,3:1,4:-2,5:-5})
PN=({1:(6,6,14),2:(18,30,16),3:(20,32,18),4:(26,40,22),5:(30,44,24)},{1:-26,2:3,3:1,4:-2,5:-5});DN=({1:(10,2,8),2:(14,16,10),3:(16,20,12),4:(18,24,14),5:(20,26,16)},{1:-20,2:5,3:1,4:-3,5:-7})
KY=[(DN,(.185,.440,.110),(-.50,.70,-.1),(.05,-.35,.95)),(DN,(.150,.520,.125),(-.75,.62,-.12),(.05,-.22,.97)),(PN,(.128,.566,.118),(-.95,.26,-.16),(.02,.12,.98))]
CAM=dict(w=300,h=520,ext=.40,cen=(0.0,.684,0),pitch=0)
WOM=[('skinf','.',SKP,'skin'),('hijab','.',IV,'x'),(D+'tunic.glb','.',CB,'skin',drape)]
def pk(d):return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),hand=np.isin(np.array(d['names']+[''])[d['pid']],['hand','sleeve']),tip=d.get('tip'),view=d['view'],neck=tuple(float(a) for a in d['pix'](np.array([0,.602,.05]))))
def own(k,yaw=-10,aon=14):
    i=min(1,int(k));q=k-i;A,B=KY[i],KY[i+1];lp=lambda a,b:tuple(np.array(a)*(1-q)+np.array(b)*q);m,I=hand(*mixp(A[0],B[0],q));wr,u,dd=lp(A[1],B[1]),lp(A[2],B[2]),lp(A[3],B[3]);p,f=place(m,I,wr,u,dd);h=write('h_t',p);s,_=place(sleeve(m,I,0),I,wr,u,dd);sl=write('s_t',s)
    d=sprite(WOM+[(h,'.',SKP,'skin'),(sl,'.',CB,'skin')],deform=lambda v,n:hijab(v,n),yaw=yaw,aon=aon,**CAM);d['names'][2:]=['tunic','hand','sleeve'];return fix(d)
def b_own():
    o=[]
    for i in range(8):o.append(pk(own(2*i/7)));print(i,round(time.time()-t0,1),flush=True)
    dump('own',o);return [o[0],o[4],o[7]]
def b_bust():
    o=[pk(fix(sprite(WOM,deform=lambda v,n:hijab(v,n),yaw=y,aon=16,**CAM))) for y in(14,)];dump('bust',o[0]);return o
def b_point():
    """doctor's hand and white sleeve, index finger out, pointing left"""
    m,I=hand(*PT);wr,u,dd=(.075,0,0),(-1,.10,.05),(.05,.55,.80);p,f=place(m,I,wr,u,dd);h=write('h_p',p);s,_=place(sleeve(m,I,0),I,wr,u,dd);sl=write('s_p',s)
    d=sprite([(h,'.',SKDOC,'skin'),(sl,'.',COAT,'skin')],w=340,h=200,ext=.160,cen=(.036,0,0),yaw=0,pitch=0,aon=20,aol=.02);d['tip']=tuple(float(a) for a in d['pix'](f(I['jp'][2][3])));o=KEEP(d);o['tip']=d['tip'];dump('point',o);print(o['tip']);return [o]
def b_head():
    """profile facing left"""
    cam=dict(w=300,h=520,ext=.36,cen=(0,.735,-.030),yaw=-90,pitch=0);g=fix(sprite(WOM,aon=12,deform=lambda v,n:hijab(v,n),**cam));s=.93;c0=np.array([0,.835,0]);t=np.array([0,.790,-.052]);T=lambda v:(np.asarray(v)-c0)*s+t
    rx='^(?!.*atrium).*(_L$|chiasm)';br=sprite([('brain',rx,'brain','brain',T)],aon=18,**dict(cam,aol=.012,edge=.003));q=T(np.array([[0,.8035,.019]]))[0];pt=tuple(float(a) for a in br['pix'](q));dump('head',dict(g=pk(g),b=KEEP(br),pt=pt))
    cl_=dict(w=460,h=420,ext=.0751,cen=tuple(T(np.array([[0,.822,.006]]))[0]+np.array([0,0,.0214])),yaw=-90,pitch=0,aol=.012,edge=.004);b2=sprite([('brain',rx,'brain','brain',T)],aon=18,**cl_);dump('base',dict(b=KEEP(b2),pt=tuple(float(a) for a in b2['pix'](q))));print(pt,b2['pix'](q));return [g,br,b2]
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R+=dict(own=b_own,bust=b_bust,point=b_point,head=b_head)[k]()
    show(R,A_+'../p_ppl.png',k=1)
