"""our man, 78: white hair and beard, striped blue house shirt. bust, chest close-up, stairs"""
import re
s=open('/home/claude/px/vid/steaksoup/bakeman.py').read().replace('/home/claude/px/vid/steaksoup/a/','/home/claude/px/vid/thumbhose/a/')
s=s[:s.index("for M_ in 'D'")]
exec(s)
MEN['T']=(hx('2e120e 54241a 7e3e2a a45c3e c07a54 d6966e e6b088 f2c8a2 fadcc0 feecd8 fffaf2'),hx('2c2c36 4a4a56 6a6a78 888896 a4a4b0 bcbcc8 d0d0da e0e0e8 eeeef2 f8f8fa ffffff'),hx('0a1230 142250 22366e 344e8c 4a68a6 6484bc 82a0ce a2bcde c4d6ec e0eaf6 f8fbfe'))
sk,ha,sh=MEN['T'];LY=[('skinm','.',sk,'skin'),('hair','.','bone','smooth')]
for n,kw in(('bust',dict(w=380,h=600,ext=600/1100,cen=(0,.68,0.),yaw=0,pitch=0)),):
    D_=sprite(LY,**kw);D_['bald']=sprite(LY[:1],**kw);D_=finish(D_,True,ha,sh);D_.pop('bald');D_.pop('pid')
    P=D_.pop('P');x,y=P[...,0],P[...,1];col=.655+1.15*np.abs(x)**1.35-.03*np.exp(-(x/.03)**2)
    c=D_['m']&(y<col-.014);im=D_['im'];st=c&(np.abs(((x+.004*np.sin(y*40))/.017)%1-.5)<.10);im[st]=np.clip(im[st]*.62+np.array([40,30,60])*.3,0,255).astype(np.uint8)
    im[c&(np.abs(np.abs(x)-.012)<.0009)]=(30,44,90)
    for yb in(.60,.53,.46):k=c&(np.hypot(x,y-yb)<.0052);im[k]=(240,236,224);k=c&(np.abs(np.hypot(x,y-yb)-.0056)<.0008);im[k]=(24,30,66)
    sv(n+'T',D_)
