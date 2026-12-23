"""male pipes on the real pelvis and bladder; the ovary letting go of an egg"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller')
from anat import *
D='/home/claude/px/vid/bothnames/a/'
import time;t0=time.time()
W_,H_=300,520
BNB=hx('0a1430 10204a 183266 224684 305e9e 4678b2 6494c4 88b0d4 b0cce4 d8e6f2 f4f9fd')
VS=hx('0a2a26 12463e 1c665a 2a8a78 40aa94 62c6ae 8adcc6 b2ecdc d6f8ee f0fffa ffffff')
EP=hx('3e1c12 743a20 a6643a cc925c e6ba86 f6dab2 fff4e0 ffffff');TE=hx('3e1620 6c2c36 a05252 cc807a e6aa9e f6cdbe fee6da fffaf4')
PRO=hx('2a0e1c 4e1c30 763044 9c4a58 bc6a6c d48e86 e8b2a2 f6d2c2 fdeade ffffff');SV=hx('3a2408 66420e 946616 bc8c2a daae4c ecca78 f8e2aa fff4d8 ffffff')
BLA=hx('2a1420 4a2434 6e3a4a 925464 b0727e c8929a dcb2b6 ecd0d0 f8eae8 ffffff')
def vasp(s):return curve([(.0255*s,-.104,.012),(.022*s,-.119,.016),(.020*s,-.112,.006),(.024*s,-.085,.010),(.030*s,-.045,.036),(.040*s,.004,.056),(.056*s,.040,.060),(.069*s,.066,.050),(.074*s,.080,.028),(.066*s,.083,.004),(.050*s,.072,-.016),(.032*s,.050,-.030),(.016*s,.028,-.034),(.008*s,.012,-.026),(.003*s,-.002,-.014)],170,2.2)
def male():
    O._C['mk']=[];K=O._C['mk']
    for s,n in((1,'L'),(-1,'R')):
        P=vasp(s);r=np.interp(np.linspace(0,1,170),[0,.10,.16,.80,.92,1],[.0034,.0030,.0021,.0021,.0032,.0018]);K.append(('vas'+n,tube(P,r,16)))
        c=np.array([.024*s,-.093,.022]);K.append(('tes'+n,sph(c,(.0150,.0215,.0135),6*s,5,.02,3+s)))
        e=curve([c+np.array([.002*s,.021,.002]),c+np.array([.010*s,.019,-.006]),c+np.array([.0155*s,.004,-.009]),c+np.array([.0125*s,-.013,-.009]),c+np.array([.002*s,-.022,-.006])],50,1.5);K.append(('epi'+n,tube(e,np.interp(np.linspace(0,1,50),[0,.2,.6,1],[.0052,.0060,.0038,.0040])*(1+.07*np.sin(np.arange(50)*1.6)),12)))
        q=curve([(.006*s,.006,-.026),(.018*s,.020,-.034),(.034*s,.034,-.036)],40,1);K.append(('sv'+n,tube(q,.0058*(1+.16*np.sin(np.arange(40)*.9)),14)))
    K.append(('pro',sph((0,-.001,-.006),(.0205,.0150,.0140),0,5,.03,4)));K.append(('ure',tube(curve([(0,-.012,-.004),(0,-.024,-.002)],12,1),.0040,14)))
    V=dict(cen=[0,-.012,0],ext=.215*520/300,yaw=0,pitch=6);
    b=sprite([('pelvis','(?i)compact|sacrum|coccyx',BNB,'bone')],W_,H_,aon=16,**V)
    i=sprite([('mk','vas',VS,'smooth'),('mk','tes',TE,'wet'),('mk','epi',EP,'tube'),('mk','sv',SV,'lobe'),('mk','pro',PRO,'wet'),('mk','ure',PRO,'smooth')],W_,H_,aon=16,**V)
    l=sprite([('bladder','.',BLA,'wet')],W_,H_,aon=16,**V)
    k=l['m']&(~i['m']|(l['P'][...,2]>i['P'][...,2]));im=i['im'].copy();m=i['m'].copy();o=l['m']&~i['m'];im[o]=l['im'][o];g=k&i['m'];im[g]=(im[g]*.50+l['im'][g]*.50).astype(np.uint8);m|=l['m']
    # hidden by bone? keep organs in front so the whole pipe can be followed
    out=dict(b=b['im'],bm=b['m'],im=im,m=m,pL=np.stack(i['pix'](vasp(1)),1),pR=np.stack(i['pix'](vasp(-1)),1));pickle.dump(out,open(D+'male.pkl','wb'));print('male',time.time()-t0,flush=True)
def ov():
    c=np.array([.0605,.0705,-.026]);F=c+np.array([.0045,.0072,.0055]);V=dict(cen=[.070,.080,-.02],ext=.066*520/300,yaw=0,pitch=0);o=[]
    FO=hx('142a4a 204a74 3270a0 5098c4 7cbcdc a8d8ec d0ecf6 f0fbff');CR=hx('3a0410 640a1a 8c1826 b03038 cc5450 e48474 f6b8a4 ffe0d2')
    bp=sprite([('pelvis','(?i)compact|sacrum|coccyx',BNB,'bone')],W_,H_,aon=10,**V)
    for g in(0,.35,.7,1,1.15,-1):
        L=layers(0.)
        if g>=0:O._C['fo']=[('fol',sph(F+np.array([.001,.002,.001])*g,np.array([.0048,.0046,.0046])*(.75+.45*g),0,5,.01,3))];L=L+[('fo','.',FO,'wet')]
        else:O._C['fo']=[('fol',sph(F-np.array([.0005,.0014,.0006]),(.0044,.0030,.0040),-20,5,.10,3))];L=L+[('fo','.',CR,'lobe')]
        d=sprite(L,W_,H_,aon=14,**V);o.append(dict(im=d['im'],m=d['m']))
    fx=d['pix'](F+np.array([.001,.003,.001]));tp_=np.stack(d['pix'](tpath(1)),1);pickle.dump(dict(f=o,b=bp['im'],bm=bp['m'],fol=[float(x) for x in fx],tp=tp_),open(D+'ovu.pkl','wb'));print('ovu',time.time()-t0,flush=True)
male();ov()
