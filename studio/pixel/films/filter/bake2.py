"""3/4 close-up of the neck with two gloved fingers that press the lump; razor in his own hand"""
import sys;sys.path.insert(0,'/home/claude/px/vid/filter')
from bake1 import *
GL=hx('06202a 0a3440 104c58 186874 228690 34a2a8 56bcbe 82d2d0 aee4e0 d6f4f0 ffffff')
PT=({1:(16,20,20),2:(4,18,14),3:(6,22,16),4:(52,66,40),5:(60,70,44)},{1:-18,2:2,3:0,4:-3,5:-6})
LP=np.array([.0775,.7010,.0165])                   # lump top in stretched body space
def press(k,yaw=-34,cam=None,aon=14,g=1.):
    m,I=G.hand(*PT);R=nview(yaw,2);u=np.array([-.66,.72,-.34])@R;dd=np.array([-.10,.30,.95])@R
    p,f=G.place(m,I,(0,0,0),u,dd,sc=.082);tip=(f(I['jp'][2][3])+f(I['jp'][3][3]))/2;n=np.array([.72,.0,.69]);tgt=LP+n*(.004+.045*(1-k))+np.array([-.007,.0245-.036*(1-k),0]);p.vertices=p.vertices+tgt-tip
    O._C['gh']=[('gh',p)];sl=G.sleeve(m,I,0,off=.05,a0=-.10);q,_=G.place(sl,I,(0,0,0),u,dd,sc=.082);q.vertices=q.vertices+tgt-tip;O._C['gs']=[('gs',q)]
    df=lambda v,n:v if n in('gh','gs') else neck(lump(v,g) if 'skin' in n.lower() else v)
    c=dict(w=320,h=540,ext=540/2700.,cen=(.030,.716,0.),yaw=yaw,pitch=2,aon=aon);c.update(cam or {})
    base=[('skinm','.',SK,'skin'),('hair','.','bone','smooth')];hand=[('gh','.',GL,'skin'),('gs','.',hx('30384a 4a5468 68748a 8894a8 a6b0c2 c0c8d6 d6dce6 e8ecf2 f6f8fa ffffff ffffff'),'skin')]
    a=sprite(base,deform=df,**c);b=sprite(base[:1],deform=df,**c)
    for q in(a,b):q['P']=unneck(q['P'])
    a['bald']=b;a=finish(a,True,HRP,SH_);h=sprite(base[:1]+hand,deform=df,**c);k_=h['pid']>=1;a['im'][k_]=h['im'][k_]
    # contact shade: skin where the full scene is darker than the bare one
    L=lambda q:q@np.array([.3,.59,.11]);d=(L(h['im'].astype(float))<L(b['im'].astype(float))-14)&~k_&a['m'];a['im'][d]=(a['im'][d]*.78).astype(np.uint8);e=(cv2.dilate(k_.astype(np.uint8),np.ones((3,3)))>0)&~k_;a['im'][e]=(24,8,14);a['m']|=k_;a['hand']=k_
    a['lp']=[float(np.ravel(q)[0]) for q in b['pix'](LP[None])];return a
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[press(0),press(1),press(1,-20),press(1,-50)];print(o[0]['lp']);show(o+[bust(w=340,h=560,ext=560/2400.,cen=(.02,.71,0.),yaw=-40,pitch=0)],'/home/claude/px/vid/filter/t/p.png',bg=(60,90,90),k=1)
