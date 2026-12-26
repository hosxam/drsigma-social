"""our girl: newborn wrapped in a raspberry blanket, white knitted hat; front, close and from the side; bottle"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loanedshield')
src=open('/home/claude/px/vid/loanedshield/bk_baby.py').read().split("if __name__=='__main__'")[0]
src=src.replace('mm=m.copy()','m[(m==2)&((np.abs(x)/.185)**2+((y+.618)/.082)**2>1)]=1;mm=m.copy()',1)
exec(src)
OUT='/home/claude/px/vid/blindpouch/a/'
BLK=hx('3a0620 640c34 921a4c bc3264 dc5680 f084a0 fab0c0 ffd6dc fff0f0 ffffff')
HEM=hx('3a4a60 5e7488 8a9eb0 b2c4d0 d2e0e6 eaf2f4 fafdfd ffffff')
HAT=hx('3c4a62 62748c 90a2b6 b8c8d4 d6e2e8 ecf3f4 fafcfc ffffff ffffff')
BAND=hx('4a0c2c 80183f b02c58 d85078 f284a0 fcb8c4 ffe6ea')
LIPP=hx('8a3438 b0545a cc7274 e08e88 f0aa9e fac4b4 fedaca ffe8dc')
STAR=hx('8a5a70 c890a4 f0c4d0 ffe8ec ffffff ffffff')
FC=dict(sc=168,cx=0.,cy=-.50,roll=-5,turn=-7,rx=6)
def bottle(w=130,h=230,rot=0,milk=.72):
    s=S();s.at(rotm(8,18,rot));s.cone((0,-1.5,0),(0,.7,0),.52,.50,1,0,0);s.cone((0,.7,0),(0,.95,0),.50,.36,1,0,.1);s.cone((0,1.0,0),(0,1.24,0),.42,.40,2,1,.02);s.cone((0,1.26,0),(0,1.40,0),.30,.16,3,2,.06);s.cone((0,1.40,0),(0,1.72,0),.12,.10,3,2,.08)
    o=s.render(w,h,0,0,h/4.1,6,.5);R=rotm(8,18,rot);Q=o['P']@R;m=o['m'].copy();y=Q[...,1];m[(m==1)&(y<-1.5+2.3*milk)]=4;t=np.zeros(m.shape)-.16*((m==1)|(m==4))*((y*4.2%1)<.10)*(Q[...,0]>.02);b=np.where(m==2,.012*np.sin(np.arctan2(Q[...,0],Q[...,2])*30),0)
    im,M=shade(dict(o,m=m),{1:(hx('3a5a78 6a90ac 9cc0d2 c8e2ea eaf8fa ffffff'),.5,1.),2:(hx('0c4a50 187880 34a8a8 74d0c8 b8f0e4'),.2,1.),3:(hx('7a3a28 b06a48 dc9c70 f4c8a0 ffe8d0'),.3,1.05),4:(hx('8a8494 b8b4bc dcdad8 f4f2ea fffdf6 ffffff'),.4,1.05)},ol=(20,18,34),tint=t,bump=b);return rgba(im,M)
if __name__=='__main__':
    P=lambda i,n:.5-.5*math.cos(i/n*2*math.pi)
    if sys.argv[1]=='t':
        L=[baby('swad'),baby('swad',**FC),baby('swad',ry=-90,sc=88,cy=-1.65,roll=0,rx=0)];show([rgba(d['im'],d['m']) for d in L]+[bottle()],'/home/claude/px/vid/blindpouch/t/b1.png',1.6)
        print([{k:v for k,v in d.items() if k not in('im','m')} for d in L])
    else:
        O=dict(wide=[baby('swad',P(i,8)) for i in range(8)],face=[baby('swad',P(i,8),**FC) for i in range(8)],side=baby('swad',ry=-90,sc=88,cy=-1.65,roll=0,rx=0),cot=[baby('swad',P(i,4),w=190,h=300,sc=36,cy=-1.75,roll=0,ry=-90) for i in range(4)],bot=bottle(),botd=bottle(230,230,118))
        pickle.dump(O,open(OUT+'baby.pkl','wb'));print('ok')
