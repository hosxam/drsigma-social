"""our baby: same infant head as the sock film, own suit colours, small smile, face turned to the mother"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sockbowel')
src=open('/home/claude/px/vid/sockbowel/bake_baby.py').read().split("if __name__=='__main__'")[0]
src=src.replace("sm=h&(np.abs(y-my)<.011)","sm=h&(np.abs(y-my-SMI*x*x)<.011)").replace("up=.125*","up=SMI*x*x+.125*").replace("lo=-.105*","lo=SMI*x*x-.105*")
SMI=.45
exec(src)
OUT='/home/claude/px/vid/stuckgate/a/'
PAL[SUIT]=hx('4a2208 7c3e0c b06214 d88a24 f0ac3c fac866 fee09a fff4d0');PAL[TRIM]=hx('5c1a10 94341c c8582e e88650 f8b484 ffe0c4')
def sc(w,h_,**k):
    global W,H
    W,H=w,h_;return k

RV=[np.eye(3)];_c=Scene.cast
def cast(s,**k):k['R']=RV[0];return _c(s,**k)
Scene.cast=cast
_e=edges;EF=[1.]
def edges(P,m,th):return _e(P,m,th*EF[0])
def collar(S):
    a=np.linspace(0,2*np.pi,49);b=np.linspace(0,2*np.pi,13);A,B=np.meshgrid(a,b,indexing='ij');r=.60+.15*np.cos(B);P=np.stack([r*np.cos(A)*1.04,-(6.02+.13*np.sin(B)-.10*np.sin(A)),r*np.sin(A)*.92-.02],-1);Q=np.zeros(P.shape[:2]+(4,));Q[...,0]=P[...,0]+2.;Q[...,1]=5.77+.02*np.sin(B);Q[...,2]=P[...,2];S.grid(P,Q,1);return S
def shot(a,scale,c,view=(0,0,0),gaze=(0,0),aon=10):
    EF[0]=2.6 if view[0] else 1.;RV[0]=rot(*view);d=shade(collar(scene(*a)),scale,c,gaze=gaze,aon=aon,cry=1. if a[0]>.4 else 0.,lid=a[1]);d.pop('cheek');return d
if __name__=='__main__':
    def crop(d,x0,y0,x1,y1):return dict(pid=d['pid'][y0:y1,x0:x1],v=d['v'][y0:y1,x0:x1])
    o={}
    # small, in mother's lap, side on: 0..3 calm to full heave, plus open eyes / asleep
    V=(-62,0,14);S=dict(scale=22.5,c=(0,4.6))
    o['side']=[shot(a,view=V,aon=12,**S) for a in((0,0,.45),(0,1,.45),(.45,1,.5,.1,.6,0,-4),(.8,1,.55,.2,.8,0,-10),(1.,1,.6,.3,1.,0,-16))];print('side',flush=True)
    o['sideB']=[shot(a,view=(-62,0,14),aon=14,scale=72,c=(-.35,6.4)) for a in((.8,1,.4,.2,.6,0,-10),(1.,1,.4,.3,1.,0,-16),(0,0,.4),(0,1,.4))];print('sideB',flush=True)
    o['cry']=[]
    for i in range(8):
        f=i/8;j=.5+.5*np.sin(f*2*np.pi);o['cry'].append(shot((.62+.33*j,1,.25+.1*j,f,1.3,12+7*np.sin(f*2*np.pi),-3+3*np.cos(f*2*np.pi),4*np.sin(f*2*np.pi+1)),64,(0,5.75)))
    print('cry',flush=True)
    o['want']=[shot((.45,0,.25,i/4,1.3,16,2,3),64,(0,5.75),gaze=(.22,-.10)) for i in range(4)]
    o['wide']=[shot((0,l,.1,i/4,.5,0,0,0),64,(0,5.0)) for i in range(4) for l in(0,1)];print('wide',flush=True)
    o['face']=[shot((0,l,0),92,(0,6.95),aon=14) for l in(0,.55,1)]
    SMI=1.3
    o['happy']=[shot((0,l,.1,.3*i,.4,0,0,0),92,(0,6.95),aon=14) for i,l in enumerate((0,.55,1))]
    o['sideH']=[shot((0,l,.45),view=V,aon=12,**S) for l in(0,1)]
    o['PAL']=PAL;pickle.dump(o,open(OUT+'baby.pkl','wb'));print('ok')
