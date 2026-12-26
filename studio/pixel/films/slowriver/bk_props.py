"""culture plate, test strip, tablets, antibiotic box, hospital by the river"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowriver')
from r3 import *
import time;t0=time.time();A=sys.argv[1:]
z=lambda q:(q[0],q[1]>0)
GLS=hx('1c4a5a 3c7484 6ca0aa a0c8cc cce6e6 eef8f6 ffffff');AGR=hx('06262c 0c3e46 125a60 1c787a 30968f 58b4a6 90d0be cdeadb');WHI=hx('5a5470 8a86a0 b6b4c6 d8d8e2 eeeef2 fafafa ffffff');MNT=hx('0a3a36 145a50 208070 34a68e 66c8ae a4e4ce dcf8ee');COR=hx('3a0a10 6a1c20 a83a34 d85e4c f28a70 fcb89e ffe2d4');YEL=hx('4a2c06 8a5810 c88a1c eab83c f8da78 fff2bc');BLU=hx('0a1444 162a74 2a4aa8 4a74d0 80a4ea bcd2f8 eef4ff')
def dish(R=112,tilt=48):
    s=S();s.at(rotm(tilt,0,0));n=72;c=lambda r,y:[(r*math.cos(a),y,r*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)]
    s.ell((0,-.05,0),(.97,.10,.97),1);s.chain(c(.96,.03),[.045]*(n+1),2,0,.02);s.chain(c(.96,.11),[.030]*(n+1),2,0,.02)
    o=s.render(2*R+24,int(2*R*.95)+24,0,0,R,5,.4);P=o['P']@rotm(tilt,0,0);im,m=shade(o,{1:(AGR,.35,1.0),2:(GLS,.5,1.0)},edge=.10,ol=(6,24,34),tint=.02*noise(*o['m'].shape,2,3)*(o['m']==1))
    return dict(im=im,m=m,P=P.astype(np.float32),ag=(o['m']==1)&(np.hypot(P[...,0],P[...,2])<.90))
def strip_():
    s=S();s.at(rotm(20,-16,0));s.box((0,0,0),(.17,1.5,.035),.03,1);C=(2,3,4,5,2)
    for i in range(5):s.box((0,1.25-.36*i,.05),(.14,.13,.035),.02,2+i,2+i)
    o=s.render(110,300,0,0,92,5,.4);return shade(o,{1:(WHI,.1,1.05),2:(YEL,.1,1.),3:(COR,.1,1.),4:(MNT,.1,1.),5:(BLU,.1,1.),6:(hx('2a0a3a 541c6c 8440a0 b070c8 d8a8e6 f4dcfa'),.1,1.)},edge=.06,ol=(20,12,30))
def tab(R,a=0,t=20):
    s=S();s.at(rotm(t,0,a));s.cone((-.52,0,0),(-.02,0,0),.40,.40,1);s.cone((.02,0,0),(.52,0,0),.375,.375,2);o=s.render(2*R+8,2*R+8,0,0,R,4,.3);return shade(o,{1:(MNT,.5,1.1),2:(WHI,.4,1.05)},edge=.3,ol=(8,24,34))
def box():
    from kit import VT,Image,ImageDraw
    R=rotm(18,-22,0);s=S();s.at(R);s.box((0,0,0),(1.10,.58,.30),.02,1);o=s.render(270,190,0,0,104,5,.4);P=o['P']@R;im,m=shade(o,{1:(WHI,.1,1.05)},edge=.2,ol=(12,22,34));fr=m&(P[...,2]>.29)
    w,h=228,120;I=Image.fromarray(np.zeros((h,w,3),np.uint8));d=ImageDraw.Draw(I);d.fontmode='1';d.text((w//2,44),'ANTIBIOTIC',font=VT(48),fill=(1,1,1),anchor='mm');T=np.array(I)[...,0]
    u=np.clip(((P[...,0]+1.10)/2.2*(w-1)).astype(int),0,w-1);v=np.clip(((.58-P[...,1])/1.16*(h-1)).astype(int),0,h-1);b=fr&(v>72);c=im[b]/255.;im[b]=np.clip(c*np.array([52,186,160])+8,0,255);b=fr&(v>72)&(v<76);im[b]=(16,90,84);k=fr&(T[v,u]>0);im[k]=(18,60,84);top=m&(P[...,1]>.57);im[top]=np.clip(im[top]*np.array([.80,.95,.93]),0,255);return im,m
if 'props' in A:
    O=dict(dish=dish(),strip=strip_(),tabs=[tab(24,a,t) for a,t in((0,50),(40,60),(80,30),(130,70),(170,45),(20,75))],tab=tab(54,20,46),box=box());pickle.dump(O,open(AD+'props.pkl','wb'));print(time.time()-t0)
    show([O['dish']['im'],O['strip'][0],O['tab'][0],O['tabs'][1][0],O['box'][0]],D+'t/pr.png',k=1.6,bg=(230,190,120))
if 'fet' in A:
    from womb import *
    w=womb(low=False);O=dict(ins=w['ins'],back=w['back'],pl=w['pl'],wall=w['wall'],F=[]);
    for k,b,r in((0,0,0),(.2,.6,.8),(.35,1,1.5),(.15,.4,.6)):q=fetus(k,b,33,154,222,rz=8+r);O['F'].append((q['im'],q['m'],tuple(q['navel'])))
    pickle.dump(O,open(AD+'womb.pkl','wb'));print(time.time()-t0);a=np.zeros((520,300,3),np.uint8)+20
    lay(a,O['back']);f=O['F'][0];a[f[1]]=f[0][f[1]];lay(a,O['pl']);lay(a,O['wall']);show([a],D+'t/fet.png',k=1.5)
